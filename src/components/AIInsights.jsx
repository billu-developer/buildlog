import { motion } from 'framer-motion'
import { Sparkles, TrendingUp, Target, Zap } from 'lucide-react'
import GlassCard from './GlassCard'

export default function AIInsights({ projects }) {
  // AI-powered insights
  const generateInsights = () => {
    const insights = []
    
    // Completion rate insight
    const completedProjects = projects.filter(p => 
      p.progress.some(pr => pr.percent === 100)
    ).length
    const completionRate = projects.length > 0 
      ? Math.round((completedProjects / projects.length) * 100)
      : 0
    
    if (completionRate > 50) {
      insights.push({
        icon: <Target className="w-6 h-6 text-green-500" />,
        title: 'High Completion Rate',
        description: `You complete ${completionRate}% of your projects. Keep it up!`,
        color: 'green'
      })
    }
    
    // Momentum insight
    const recentUpdates = projects.reduce((sum, p) => {
      const recent = p.progress.filter(pr => {
        const daysSince = (Date.now() - new Date(pr.createdAt)) / (1000 * 60 * 60 * 24)
        return daysSince <= 7
      })
      return sum + recent.length
    }, 0)
    
    if (recentUpdates > 5) {
      insights.push({
        icon: <Zap className="w-6 h-6 text-yellow-500" />,
        title: 'Strong Momentum',
        description: `${recentUpdates} updates this week! You're on fire! 🔥`,
        color: 'yellow'
      })
    }
    
    // Growth insight
    if (projects.length >= 5) {
      insights.push({
        icon: <TrendingUp className="w-6 h-6 text-blue-500" />,
        title: 'Consistent Builder',
        description: `${projects.length} projects tracked. You're building a strong portfolio!`,
        color: 'blue'
      })
    }
    
    // Recommendation
    const avgProgressPerProject = projects.reduce((sum, p) => {
      const avg = p.progress.length > 0
        ? p.progress.reduce((s, pr) => s + pr.percent, 0) / p.progress.length
        : 0
      return sum + avg
    }, 0) / (projects.length || 1)
    
    if (avgProgressPerProject < 50) {
      insights.push({
        icon: <Sparkles className="w-6 h-6 text-purple-500" />,
        title: 'Focus Opportunity',
        description: 'Consider focusing on fewer projects to increase completion rate.',
        color: 'purple'
      })
    }
    
    return insights
  }

  const insights = generateInsights()

  if (insights.length === 0) {
    return (
      <GlassCard variant="orange">
        <div className="text-center py-8">
          <Sparkles className="w-12 h-12 text-primary-orange mx-auto mb-4" />
          <h3 className="text-xl font-bold text-gray-800 mb-2">AI Insights Coming Soon</h3>
          <p className="text-gray-600">
            Add more projects and progress to unlock personalized insights!
          </p>
        </div>
      </GlassCard>
    )
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2 mb-4">
        <Sparkles className="w-6 h-6 text-primary-orange" />
        <h2 className="text-2xl font-bold text-gray-800">AI Insights</h2>
      </div>
      
      {insights.map((insight, index) => (
        <motion.div
          key={index}
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: index * 0.1 }}
        >
          <GlassCard>
            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-white/50">
                {insight.icon}
              </div>
              <div className="flex-1">
                <h3 className="text-lg font-bold text-gray-800 mb-1">
                  {insight.title}
                </h3>
                <p className="text-gray-600">
                  {insight.description}
                </p>
              </div>
            </div>
          </GlassCard>
        </motion.div>
      ))}
    </div>
  )
}
