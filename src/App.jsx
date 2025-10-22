import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { useStore } from './store/useStore'
import Onboarding from './components/Onboarding'
import Home from './components/Home'
import ProjectView from './components/ProjectView'
import Analytics from './components/Analytics'
import Achievements from './components/Achievements'
import Settings from './components/Settings'
import AchievementPopup from './components/AchievementPopup'

function App() {
  const { 
    currentScreen, 
    showOnboarding, 
    completeOnboarding,
    unlockedAchievement,
    clearUnlockedAchievement 
  } = useStore()

  useEffect(() => {
    // Check if first time user
    const hasSeenOnboarding = localStorage.getItem('onboarding_completed')
    if (!hasSeenOnboarding) {
      // Show onboarding
    }
  }, [])

  const renderScreen = () => {
    switch (currentScreen) {
      case 'home':
        return <Home />
      case 'project':
        return <ProjectView />
      case 'analytics':
        return <Analytics />
      case 'achievements':
        return <Achievements />
      case 'settings':
        return <Settings />
      default:
        return <Home />
    }
  }

  if (showOnboarding) {
    return <Onboarding onComplete={completeOnboarding} />
  }

  return (
    <div className="min-h-screen p-4 md:p-8">
      <AnimatePresence mode="wait">
        <motion.div
          key={currentScreen}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.3 }}
        >
          {renderScreen()}
        </motion.div>
      </AnimatePresence>

      {/* Achievement Popup */}
      <AnimatePresence>
        {unlockedAchievement && (
          <AchievementPopup 
            achievement={unlockedAchievement}
            onClose={clearUnlockedAchievement}
          />
        )}
      </AnimatePresence>
    </div>
  )
}

export default App
