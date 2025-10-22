import { motion } from 'framer-motion'
import { useEffect } from 'react'
import Confetti from 'react-confetti'
import { Trophy } from 'lucide-react'
import GlassCard from './GlassCard'

export default function AchievementPopup({ achievement, onClose }) {
  useEffect(() => {
    const timer = setTimeout(onClose, 5000)
    return () => clearTimeout(timer)
  }, [onClose])

  return (
    <>
      <Confetti
        width={window.innerWidth}
        height={window.innerHeight}
        recycle={false}
        numberOfPieces={200}
        gravity={0.3}
      />
      
      <motion.div
        initial={{ opacity: 0, scale: 0.5, y: 50 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        exit={{ opacity: 0, scale: 0.5, y: 50 }}
        transition={{ type: 'spring', stiffness: 200, damping: 20 }}
        className="fixed top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 z-50 w-full max-w-sm px-4"
      >
        <GlassCard variant="orange" className="text-center">
          <motion.div
            initial={{ scale: 0, rotate: -180 }}
            animate={{ scale: 1, rotate: 0 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
            className="text-6xl mb-4"
          >
            {achievement.icon}
          </motion.div>
          
          <div className="flex items-center justify-center gap-2 mb-2">
            <Trophy className="w-5 h-5 text-primary-orange" />
            <h3 className="text-sm font-semibold text-primary-orange uppercase tracking-wide">
              Achievement Unlocked!
            </h3>
          </div>
          
          <h2 className="text-2xl font-bold text-gray-800 mb-2">
            {achievement.title}
          </h2>
          
          <p className="text-gray-600">
            {achievement.description}
          </p>

          <button
            onClick={onClose}
            className="mt-6 py-2 px-6 rounded-xl bg-primary-orange text-white font-semibold hover:bg-primary-deep transition"
          >
            Awesome!
          </button>
        </GlassCard>
      </motion.div>
    </>
  )
}
