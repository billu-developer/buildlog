import { create } from 'zustand'
import { persist } from 'zustand/middleware'

const useStore = create(
  persist(
    (set, get) => ({
      // Navigation
      currentScreen: 'home',
      selectedProjectId: null,
      showOnboarding: !localStorage.getItem('onboarding_completed'),
      
      setScreen: (screen) => set({ currentScreen: screen }),
      setSelectedProject: (id) => set({ selectedProjectId: id, currentScreen: 'project' }),
      completeOnboarding: () => {
        localStorage.setItem('onboarding_completed', 'true')
        set({ showOnboarding: false })
      },

      // Projects
      projects: [],
      
      addProject: (project) => {
        const newProject = {
          id: Date.now(),
          ...project,
          createdAt: new Date().toISOString(),
          updatedAt: new Date().toISOString(),
          progress: []
        }
        set((state) => ({ projects: [...state.projects, newProject] }))
        get().checkAchievements()
        return newProject.id
      },

      updateProject: (id, updates) => {
        set((state) => ({
          projects: state.projects.map((p) =>
            p.id === id ? { ...p, ...updates, updatedAt: new Date().toISOString() } : p
          ),
        }))
      },

      deleteProject: (id) => {
        set((state) => ({
          projects: state.projects.filter((p) => p.id !== id),
        }))
      },

      addProgress: (projectId, percent, note = '') => {
        const entry = {
          id: Date.now(),
          percent,
          note,
          createdAt: new Date().toISOString(),
        }
        
        set((state) => ({
          projects: state.projects.map((p) =>
            p.id === projectId
              ? { ...p, progress: [...p.progress, entry], updatedAt: new Date().toISOString() }
              : p
          ),
        }))
        
        get().updateStreak()
        get().checkAchievements()
      },

      // Achievements
      achievements: {
        first_project: { id: 'first_project', title: 'Getting Started', description: 'Created your first project', icon: '🎯', unlocked: false },
        ten_projects: { id: 'ten_projects', title: 'Project Master', description: 'Created 10 projects', icon: '🏆', unlocked: false },
        streak_7: { id: 'streak_7', title: 'Week Warrior', description: '7-day logging streak', icon: '🔥', unlocked: false },
        streak_30: { id: 'streak_30', title: 'Consistency King', description: '30-day logging streak', icon: '👑', unlocked: false },
        progress_100: { id: 'progress_100', title: 'Completionist', description: 'Logged 100% progress', icon: '✨', unlocked: false },
      },
      unlockedAchievement: null,

      unlockAchievement: (id) => {
        const achievement = get().achievements[id]
        if (achievement && !achievement.unlocked) {
          set((state) => ({
            achievements: {
              ...state.achievements,
              [id]: { ...achievement, unlocked: true, unlockedAt: new Date().toISOString() }
            },
            unlockedAchievement: { ...achievement, unlocked: true }
          }))
        }
      },

      clearUnlockedAchievement: () => set({ unlockedAchievement: null }),

      checkAchievements: () => {
        const state = get()
        const projectCount = state.projects.length
        
        // First project
        if (projectCount >= 1 && !state.achievements.first_project.unlocked) {
          state.unlockAchievement('first_project')
        }
        
        // Ten projects
        if (projectCount >= 10 && !state.achievements.ten_projects.unlocked) {
          state.unlockAchievement('ten_projects')
        }
        
        // Check for 100% progress
        const has100Percent = state.projects.some(p => 
          p.progress.some(entry => entry.percent === 100)
        )
        if (has100Percent && !state.achievements.progress_100.unlocked) {
          state.unlockAchievement('progress_100')
        }
        
        // Check streaks
        const streak = state.currentStreak
        if (streak >= 7 && !state.achievements.streak_7.unlocked) {
          state.unlockAchievement('streak_7')
        }
        if (streak >= 30 && !state.achievements.streak_30.unlocked) {
          state.unlockAchievement('streak_30')
        }
      },

      // Streaks
      streakDates: [],
      currentStreak: 0,

      updateStreak: () => {
        const today = new Date().toISOString().split('T')[0]
        set((state) => {
          if (!state.streakDates.includes(today)) {
            const newDates = [...state.streakDates, today].sort()
            const streak = calculateStreak(newDates)
            return { streakDates: newDates, currentStreak: streak }
          }
          return state
        })
      },

      // Settings
      settings: {
        notifications: true,
        sounds: true,
        haptics: true,
      },

      updateSettings: (updates) => {
        set((state) => ({
          settings: { ...state.settings, ...updates }
        }))
      },
    }),
    {
      name: 'buildlog-storage',
    }
  )
)

// Helper function to calculate streak
function calculateStreak(dates) {
  if (dates.length === 0) return 0
  
  let streak = 1
  for (let i = dates.length - 1; i > 0; i--) {
    const current = new Date(dates[i])
    const previous = new Date(dates[i - 1])
    const diffDays = Math.floor((current - previous) / (1000 * 60 * 60 * 24))
    
    if (diffDays === 1) {
      streak++
    } else {
      break
    }
  }
  return streak
}

export { useStore }
