import { motion } from 'framer-motion'
import { ArrowLeft, Lock } from 'lucide-react'
import { useStore } from '../store/useStore'
import { format } from 'date-fns'
import GlassCard from './GlassCard'

export default function Achievements() {
  const { achievements, setScreen } = useStore()

  const achievementList = Object.values(achievements)
  const unlockedCount = achievementList.filter(a => a.unlocked).length

  return (
    <div className="max-w-4xl mx-auto">
      <div className="flex items-center justify-between mb-6">
        <button
          onClick={() => setScreen('home')}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-800 transition"
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Back</span>
        </button>
        <h1 className="text-2xl font-bold text-gray-800">Achievements</h1>
        <div className="w-20"></div>
      </div>

      {/* Progress */}
      <GlassCard variant="orange" className="mb-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold text-gray-800">
              {unlockedCount} / {achievementList.length}
            </h2>
            <p className="text-gray-600">Achievements Unlocked</p>
          </div>
          <div className="text-5xl">🏆</div>
        </div>
        <div className="mt-4 h-3 bg-white/30 rounded-full overflow-hidden">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${(unlockedCount / achievementList.length) * 100}%` }}
            transition={{ duration: 1, ease: 'easeOut' }}
            className="h-full bg-primary-orange"
          />
        </div>
      </GlassCard>

      {/* Achievement Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {achievementList.map((achievement, index) => (
          <motion.div
            key={achievement.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <GlassCard
              className={`${
                achievement.unlocked ? '' : 'opacity-60'
              }`}
            >
              <div className="flex items-start gap-4">
                <div className={`text-5xl ${achievement.unlocked ? '' : 'grayscale'}`}>
                  {achievement.unlocked ? achievement.icon : <Lock className="w-12 h-12 text-gray-400" />}
                </div>
                <div className="flex-1">
                  <h3 className="text-xl font-bold text-gray-800 mb-1">
                    {achievement.title}
                  </h3>
                  <p className="text-sm text-gray-600 mb-2">
                    {achievement.description}
                  </p>
                  {achievement.unlocked && achievement.unlockedAt && (
                    <p className="text-xs text-primary-orange font-semibold">
                      Unlocked {format(new Date(achievement.unlockedAt), 'MMM d, yyyy')}
                    </p>
                  )}
                  {!achievement.unlocked && (
                    <p className="text-xs text-gray-500">
                      🔒 Locked
                    </p>
                  )}
                </div>
              </div>
            </GlassCard>
          </motion.div>
        ))}
      </div>
    </div>
  )
}
