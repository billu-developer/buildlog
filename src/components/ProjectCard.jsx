import { motion } from 'framer-motion'
import { TrendingUp, Calendar } from 'lucide-react'
import { useStore } from '../store/useStore'
import { formatDistanceToNow } from 'date-fns'

export default function ProjectCard({ project, index }) {
  const { setSelectedProject } = useStore()
  
  const avgProgress = project.progress.length > 0
    ? Math.round(project.progress.reduce((sum, p) => sum + p.percent, 0) / project.progress.length)
    : 0

  const lastUpdate = project.progress.length > 0
    ? project.progress[project.progress.length - 1].createdAt
    : project.createdAt

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      whileHover={{ y: -8, scale: 1.02 }}
      onClick={() => setSelectedProject(project.id)}
      className="glass-card cursor-pointer group"
    >
      {/* Progress Ring */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <h3 className="text-xl font-bold text-gray-800 mb-2 group-hover:text-primary-orange transition">
            {project.title}
          </h3>
          <p className="text-sm text-gray-600 line-clamp-2">
            {project.whatLearned || 'No learnings yet'}
          </p>
        </div>
        
        <div className="relative w-16 h-16 ml-4">
          <svg className="w-16 h-16 transform -rotate-90">
            <circle
              cx="32"
              cy="32"
              r="28"
              stroke="currentColor"
              strokeWidth="4"
              fill="none"
              className="text-gray-200"
            />
            <circle
              cx="32"
              cy="32"
              r="28"
              stroke="currentColor"
              strokeWidth="4"
              fill="none"
              strokeDasharray={`${2 * Math.PI * 28}`}
              strokeDashoffset={`${2 * Math.PI * 28 * (1 - avgProgress / 100)}`}
              className="text-primary-orange transition-all duration-500"
              strokeLinecap="round"
            />
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <span className="text-sm font-bold text-gray-800">{avgProgress}%</span>
          </div>
        </div>
      </div>

      {/* Stats */}
      <div className="flex items-center justify-between text-sm text-gray-600">
        <div className="flex items-center gap-1">
          <TrendingUp className="w-4 h-4" />
          <span>{project.progress.length} updates</span>
        </div>
        <div className="flex items-center gap-1">
          <Calendar className="w-4 h-4" />
          <span>{formatDistanceToNow(new Date(lastUpdate), { addSuffix: true })}</span>
        </div>
      </div>

      {/* Next Step Preview */}
      {project.nextStep && (
        <div className="mt-3 pt-3 border-t border-white/20">
          <p className="text-xs text-gray-500 mb-1">Next Step:</p>
          <p className="text-sm text-gray-700 line-clamp-1">{project.nextStep}</p>
        </div>
      )}
    </motion.div>
  )
}
