import { useState } from 'react'
import { motion } from 'framer-motion'
import { Plus, TrendingUp, Trophy, Settings, BarChart3, Sparkles } from 'lucide-react'
import { Toaster } from 'react-hot-toast'
import { useStore } from '../store/useStore'
import GlassCard from './GlassCard'
import ProjectCard from './ProjectCard'
import AddProjectModal from './AddProjectModal'
import AIInsights from './AIInsights'
import ThemeToggle from './ThemeToggle'
import DragDropProjects from './DragDropProjects'

export default function Home() {
  const { projects, setScreen, currentStreak, achievements, updateProjects } = useStore()
  const [showAddModal, setShowAddModal] = useState(false)
  const [showAI, setShowAI] = useState(false)

  const unlockedCount = Object.values(achievements).filter(a => a.unlocked).length

  const handleReorder = (newProjects) => {
    updateProjects(newProjects)
  }

  return (
    <div className="max-w-6xl mx-auto">
      <Toaster position="top-center" />
      
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8"
      >
        <div className="flex items-center justify-between mb-6">
          <div>
            <h1 className="text-4xl font-bold text-gray-800 mb-2">BuildLog Pro</h1>
            <p className="text-gray-600">Next-gen project tracking with AI insights</p>
          </div>
          
          <div className="flex gap-3">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setShowAI(!showAI)}
              className="p-3 glass-card hover:glass-orange transition"
            >
              <Sparkles className="w-6 h-6 text-primary-orange" />
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setScreen('analytics')}
              className="p-3 glass-card hover:glass-orange transition"
            >
              <BarChart3 className="w-6 h-6 text-primary-orange" />
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setScreen('achievements')}
              className="p-3 glass-card hover:glass-orange transition relative"
            >
              <Trophy className="w-6 h-6 text-primary-orange" />
              {unlockedCount > 0 && (
                <span className="absolute -top-1 -right-1 bg-primary-orange text-white text-xs w-5 h-5 rounded-full flex items-center justify-center">
                  {unlockedCount}
                </span>
              )}
            </motion.button>
            <ThemeToggle />
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setScreen('settings')}
              className="p-3 glass-card hover:glass-orange transition"
            >
              <Settings className="w-6 h-6 text-primary-orange" />
            </motion.button>
          </div>
        </div>

        {/* Stats Row */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard variant="orange">
            <div className="flex items-center gap-3">
              <div className="text-4xl">📝</div>
              <div>
                <div className="text-2xl font-bold text-gray-800">{projects.length}</div>
                <div className="text-sm text-gray-600">Projects</div>
              </div>
            </div>
          </GlassCard>

          <GlassCard variant="orange">
            <div className="flex items-center gap-3">
              <div className="text-4xl">🔥</div>
              <div>
                <div className="text-2xl font-bold text-gray-800">{currentStreak}</div>
                <div className="text-sm text-gray-600">Day Streak</div>
              </div>
            </div>
          </GlassCard>

          <GlassCard variant="orange">
            <div className="flex items-center gap-3">
              <div className="text-4xl">🏆</div>
              <div>
                <div className="text-2xl font-bold text-gray-800">{unlockedCount}/5</div>
                <div className="text-sm text-gray-600">Achievements</div>
              </div>
            </div>
          </GlassCard>
        </div>
      </motion.div>

      {/* AI Insights */}
      {showAI && projects.length > 0 && (
        <motion.div
          initial={{ opacity: 0, height: 0 }}
          animate={{ opacity: 1, height: 'auto' }}
          exit={{ opacity: 0, height: 0 }}
          className="mb-6"
        >
          <AIInsights projects={projects} />
        </motion.div>
      )}

      {/* Projects Grid */}
      {projects.length === 0 ? (
        <GlassCard className="text-center py-12">
          <div className="text-6xl mb-4">📝</div>
          <h2 className="text-2xl font-bold text-gray-800 mb-2">No projects yet!</h2>
          <p className="text-gray-600 mb-6">
            Tap the + button below to start tracking your first project
          </p>
        </GlassCard>
      ) : (
        <DragDropProjects projects={projects} onReorder={handleReorder} />
      )}

      {/* Floating Add Button */}
      <motion.button
        whileHover={{ scale: 1.1, rotate: 90 }}
        whileTap={{ scale: 0.9 }}
        onClick={() => setShowAddModal(true)}
        className="fixed bottom-8 right-8 w-16 h-16 bg-primary-orange hover:bg-primary-deep text-white rounded-full shadow-2xl flex items-center justify-center transition"
      >
        <Plus className="w-8 h-8" />
      </motion.button>

      {/* Add Project Modal */}
      {showAddModal && <AddProjectModal onClose={() => setShowAddModal(false)} />}
    </div>
  )
}
