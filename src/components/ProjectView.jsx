import { useState } from 'react'
import { motion } from 'framer-motion'
import { ArrowLeft, Trash2, Share2, Plus, Mic } from 'lucide-react'
import { Toaster } from 'react-hot-toast'
import { useStore } from '../store/useStore'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'
import { format } from 'date-fns'
import GlassCard from './GlassCard'
import ShareCard from './ShareCard'
import VoiceInput from './VoiceInput'

export default function ProjectView() {
  const { projects, selectedProjectId, setScreen, deleteProject, addProgress } = useStore()
  const [percent, setPercent] = useState('')
  const [note, setNote] = useState('')
  const [showShare, setShowShare] = useState(false)

  const project = projects.find(p => p.id === selectedProjectId)

  if (!project) {
    setScreen('home')
    return null
  }

  const handleAddProgress = (e) => {
    e.preventDefault()
    const percentNum = parseInt(percent)
    if (percentNum >= 0 && percentNum <= 100) {
      addProgress(project.id, percentNum, note)
      setPercent('')
      setNote('')
    }
  }

  const handleDelete = () => {
    if (window.confirm(`Delete "${project.title}"? This cannot be undone.`)) {
      deleteProject(project.id)
      setScreen('home')
    }
  }

  const chartData = project.progress.map(p => ({
    date: format(new Date(p.createdAt), 'MMM d'),
    percent: p.percent,
  }))

  return (
    <div className="max-w-4xl mx-auto">
      <Toaster position="top-center" />
      
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <button
          onClick={() => setScreen('home')}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-800 transition"
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Back</span>
        </button>

        <div className="flex gap-2">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setShowShare(true)}
            className="p-2 glass-card hover:glass-orange transition"
          >
            <Share2 className="w-5 h-5 text-primary-orange" />
          </motion.button>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={handleDelete}
            className="p-2 glass-card hover:bg-red-100 transition"
          >
            <Trash2 className="w-5 h-5 text-red-500" />
          </motion.button>
        </div>
      </div>

      {/* Project Details */}
      <GlassCard className="mb-6">
        <h1 className="text-3xl font-bold text-gray-800 mb-4">{project.title}</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <div>
            <p className="text-sm font-semibold text-gray-500 mb-1">What went wrong</p>
            <p className="text-gray-700">{project.whatWentWrong || 'Nothing noted'}</p>
          </div>
          <div>
            <p className="text-sm font-semibold text-gray-500 mb-1">What I learned</p>
            <p className="text-gray-700">{project.whatLearned || 'No learnings yet'}</p>
          </div>
          <div>
            <p className="text-sm font-semibold text-gray-500 mb-1">Next step</p>
            <p className="text-gray-700">{project.nextStep || 'Not defined'}</p>
          </div>
        </div>
      </GlassCard>

      {/* Add Progress */}
      <GlassCard variant="orange" className="mb-6">
        <h2 className="text-xl font-bold text-gray-800 mb-4">Add Progress Update</h2>
        <form onSubmit={handleAddProgress} className="flex gap-3">
          <input
            type="number"
            min="0"
            max="100"
            value={percent}
            onChange={(e) => setPercent(e.target.value)}
            placeholder="Progress %"
            className="w-24 px-4 py-2 rounded-xl bg-white/50 border border-white/20 focus:outline-none focus:ring-2 focus:ring-primary-orange"
            required
          />
          <input
            type="text"
            value={note}
            onChange={(e) => setNote(e.target.value)}
            placeholder="Note (optional)"
            className="flex-1 px-4 py-2 rounded-xl bg-white/50 border border-white/20 focus:outline-none focus:ring-2 focus:ring-primary-orange"
          />
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            type="submit"
            className="px-6 py-2 rounded-xl bg-primary-orange text-white font-semibold hover:bg-primary-deep transition flex items-center gap-2"
          >
            <Plus className="w-5 h-5" />
            Add
          </motion.button>
        </form>
      </GlassCard>

      {/* Progress Chart */}
      {project.progress.length > 0 && (
        <GlassCard className="mb-6">
          <h2 className="text-xl font-bold text-gray-800 mb-4">Progress Over Time</h2>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.1)" />
              <XAxis dataKey="date" stroke="#666" />
              <YAxis stroke="#666" />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'rgba(255,255,255,0.9)', 
                  border: 'none', 
                  borderRadius: '12px',
                  boxShadow: '0 4px 6px rgba(0,0,0,0.1)'
                }}
              />
              <Line 
                type="monotone" 
                dataKey="percent" 
                stroke="#F5A361" 
                strokeWidth={3}
                dot={{ fill: '#F5A361', r: 5 }}
                activeDot={{ r: 7 }}
              />
            </LineChart>
          </ResponsiveContainer>
        </GlassCard>
      )}

      {/* Progress History */}
      <GlassCard>
        <h2 className="text-xl font-bold text-gray-800 mb-4">Progress History</h2>
        {project.progress.length === 0 ? (
          <p className="text-gray-600 text-center py-8">
            No progress entries yet. Add your first update above! 👆
          </p>
        ) : (
          <div className="space-y-3">
            {[...project.progress].reverse().map((entry) => (
              <motion.div
                key={entry.id}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                className="flex items-center gap-4 p-3 rounded-xl bg-white/30"
              >
                <div className="text-2xl font-bold text-primary-orange w-16">
                  {entry.percent}%
                </div>
                <div className="flex-1">
                  <p className="text-gray-700">{entry.note || 'No note'}</p>
                  <p className="text-sm text-gray-500">
                    {format(new Date(entry.createdAt), 'MMM d, yyyy h:mm a')}
                  </p>
                </div>
              </motion.div>
            ))}
          </div>
        )}
      </GlassCard>
    </div>
  )
}
