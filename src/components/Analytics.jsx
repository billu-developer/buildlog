import { motion } from 'framer-motion'
import { ArrowLeft, TrendingUp, Calendar, Target } from 'lucide-react'
import { useStore } from '../store/useStore'
import GlassCard from './GlassCard'

export default function Analytics() {
  const { projects, setScreen, currentStreak } = useStore()

  // Calculate analytics
  const totalProjects = projects.length
  const totalUpdates = projects.reduce((sum, p) => sum + p.progress.length, 0)
  
  const avgProgress = projects.length > 0
    ? Math.round(
        projects.reduce((sum, p) => {
          const avg = p.progress.length > 0
            ? p.progress.reduce((s, pr) => s + pr.percent, 0) / p.progress.length
            : 0
          return sum + avg
        }, 0) / projects.length
      )
    : 0

  // Most productive day
  const dayCount = {}
  projects.forEach(p => {
    p.progress.forEach(pr => {
      const day = new Date(pr.createdAt).toLocaleDateString('en-US', { weekday: 'long' })
      dayCount[day] = (dayCount[day] || 0) + 1
    })
  })
  const mostProductiveDay = Object.keys(dayCount).length > 0
    ? Object.entries(dayCount).sort((a, b) => b[1] - a[1])[0][0]
    : 'Not enough data'

  // Motivational message
  const getMessage = () => {
    if (totalUpdates === 0) return "Ready to log some progress? 📝"
    if (currentStreak >= 7) return "You're on fire! 🔥"
    if (totalUpdates >= 20) return "You're crushing it! 🚀"
    if (totalUpdates >= 10) return "Keep up the great work! 💪"
    return "Great start! Keep building! 🎯"
  }

  // Heatmap data (last 30 days)
  const heatmapData = []
  for (let i = 29; i >= 0; i--) {
    const date = new Date()
    date.setDate(date.getDate() - i)
    const dateStr = date.toISOString().split('T')[0]
    
    const count = projects.reduce((sum, p) => {
      return sum + p.progress.filter(pr => 
        pr.createdAt.split('T')[0] === dateStr
      ).length
    }, 0)
    
    heatmapData.push({ date: dateStr, count })
  }

  const getHeatColor = (count) => {
    if (count === 0) return 'bg-gray-200'
    if (count === 1) return 'bg-orange-200'
    if (count === 2) return 'bg-orange-300'
    if (count === 3) return 'bg-orange-400'
    return 'bg-primary-orange'
  }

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
        <h1 className="text-2xl font-bold text-gray-800">Analytics</h1>
        <div className="w-20"></div>
      </div>

      {/* Motivational Message */}
      <GlassCard variant="orange" className="mb-6 text-center">
        <p className="text-2xl font-bold text-gray-800">{getMessage()}</p>
      </GlassCard>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <GlassCard>
          <div className="flex items-center gap-3">
            <Target className="w-8 h-8 text-primary-orange" />
            <div>
              <div className="text-2xl font-bold text-gray-800">{avgProgress}%</div>
              <div className="text-sm text-gray-600">Avg Progress</div>
            </div>
          </div>
        </GlassCard>

        <GlassCard>
          <div className="flex items-center gap-3">
            <TrendingUp className="w-8 h-8 text-primary-orange" />
            <div>
              <div className="text-2xl font-bold text-gray-800">{totalUpdates}</div>
              <div className="text-sm text-gray-600">Total Updates</div>
            </div>
          </div>
        </GlassCard>

        <GlassCard>
          <div className="flex items-center gap-3">
            <Calendar className="w-8 h-8 text-primary-orange" />
            <div>
              <div className="text-lg font-bold text-gray-800">{mostProductiveDay}</div>
              <div className="text-sm text-gray-600">Most Productive</div>
            </div>
          </div>
        </GlassCard>
      </div>

      {/* Activity Heatmap */}
      <GlassCard>
        <h2 className="text-xl font-bold text-gray-800 mb-4">Activity Last 30 Days</h2>
        <div className="grid grid-cols-10 gap-2">
          {heatmapData.map((day, i) => (
            <motion.div
              key={i}
              initial={{ scale: 0 }}
              animate={{ scale: 1 }}
              transition={{ delay: i * 0.01 }}
              className={`aspect-square rounded ${getHeatColor(day.count)} cursor-pointer hover:scale-110 transition`}
              title={`${day.date}: ${day.count} updates`}
            />
          ))}
        </div>
        <div className="flex items-center justify-between mt-4 text-sm text-gray-600">
          <span>Less</span>
          <div className="flex gap-1">
            <div className="w-4 h-4 rounded bg-gray-200"></div>
            <div className="w-4 h-4 rounded bg-orange-200"></div>
            <div className="w-4 h-4 rounded bg-orange-300"></div>
            <div className="w-4 h-4 rounded bg-orange-400"></div>
            <div className="w-4 h-4 rounded bg-primary-orange"></div>
          </div>
          <span>More</span>
        </div>
      </GlassCard>
    </div>
  )
}
