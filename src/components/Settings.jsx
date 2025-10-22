import { motion } from 'framer-motion'
import { ArrowLeft, Bell, Volume2, Smartphone, RotateCcw } from 'lucide-react'
import { useStore } from '../store/useStore'
import GlassCard from './GlassCard'

export default function Settings() {
  const { settings, updateSettings, setScreen, completeOnboarding } = useStore()

  const toggleSetting = (key) => {
    updateSettings({ [key]: !settings[key] })
  }

  const viewTutorial = () => {
    localStorage.removeItem('onboarding_completed')
    window.location.reload()
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="flex items-center justify-between mb-6">
        <button
          onClick={() => setScreen('home')}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-800 transition"
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Back</span>
        </button>
        <h1 className="text-2xl font-bold text-gray-800">Settings</h1>
        <div className="w-20"></div>
      </div>

      <div className="space-y-4">
        {/* Notifications */}
        <GlassCard>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Bell className="w-6 h-6 text-primary-orange" />
              <div>
                <h3 className="font-semibold text-gray-800">Notifications</h3>
                <p className="text-sm text-gray-600">Get reminded to log progress</p>
              </div>
            </div>
            <button
              onClick={() => toggleSetting('notifications')}
              className={`relative w-14 h-8 rounded-full transition ${
                settings.notifications ? 'bg-primary-orange' : 'bg-gray-300'
              }`}
            >
              <motion.div
                animate={{ x: settings.notifications ? 24 : 2 }}
                className="absolute top-1 w-6 h-6 bg-white rounded-full shadow"
              />
            </button>
          </div>
        </GlassCard>

        {/* Sounds */}
        <GlassCard>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Volume2 className="w-6 h-6 text-primary-orange" />
              <div>
                <h3 className="font-semibold text-gray-800">Sound Effects</h3>
                <p className="text-sm text-gray-600">Play sounds for achievements</p>
              </div>
            </div>
            <button
              onClick={() => toggleSetting('sounds')}
              className={`relative w-14 h-8 rounded-full transition ${
                settings.sounds ? 'bg-primary-orange' : 'bg-gray-300'
              }`}
            >
              <motion.div
                animate={{ x: settings.sounds ? 24 : 2 }}
                className="absolute top-1 w-6 h-6 bg-white rounded-full shadow"
              />
            </button>
          </div>
        </GlassCard>

        {/* Haptics */}
        <GlassCard>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Smartphone className="w-6 h-6 text-primary-orange" />
              <div>
                <h3 className="font-semibold text-gray-800">Haptic Feedback</h3>
                <p className="text-sm text-gray-600">Vibrate on interactions</p>
              </div>
            </div>
            <button
              onClick={() => toggleSetting('haptics')}
              className={`relative w-14 h-8 rounded-full transition ${
                settings.haptics ? 'bg-primary-orange' : 'bg-gray-300'
              }`}
            >
              <motion.div
                animate={{ x: settings.haptics ? 24 : 2 }}
                className="absolute top-1 w-6 h-6 bg-white rounded-full shadow"
              />
            </button>
          </div>
        </GlassCard>

        {/* View Tutorial */}
        <GlassCard>
          <button
            onClick={viewTutorial}
            className="w-full flex items-center gap-3 text-left"
          >
            <RotateCcw className="w-6 h-6 text-primary-orange" />
            <div>
              <h3 className="font-semibold text-gray-800">View Tutorial</h3>
              <p className="text-sm text-gray-600">Replay the onboarding flow</p>
            </div>
          </button>
        </GlassCard>

        {/* About */}
        <GlassCard variant="orange" className="text-center">
          <h3 className="text-xl font-bold text-gray-800 mb-2">BuildLog</h3>
          <p className="text-gray-600 mb-1">Version 1.0.0</p>
          <p className="text-sm text-gray-500">
            Track your projects, celebrate your progress
          </p>
        </GlassCard>
      </div>
    </div>
  )
}
