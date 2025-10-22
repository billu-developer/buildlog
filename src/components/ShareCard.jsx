import { useRef } from 'react'
import { motion } from 'framer-motion'
import { Download, Share2, X } from 'lucide-react'
import { toPng } from 'html-to-image'
import { jsPDF } from 'jspdf'
import toast from 'react-hot-toast'
import GlassCard from './GlassCard'

export default function ShareCard({ project, onClose }) {
  const cardRef = useRef(null)

  const avgProgress = project.progress.length > 0
    ? Math.round(project.progress.reduce((sum, p) => sum + p.percent, 0) / project.progress.length)
    : 0

  const downloadImage = async () => {
    if (!cardRef.current) return
    
    try {
      const dataUrl = await toPng(cardRef.current, { 
        quality: 1.0,
        pixelRatio: 2,
        backgroundColor: '#FFD9B3'
      })
      
      const link = document.createElement('a')
      link.download = `${project.title}-progress.png`
      link.href = dataUrl
      link.click()
      
      toast.success('Image downloaded!')
    } catch (err) {
      toast.error('Failed to download image')
    }
  }

  const downloadPDF = async () => {
    if (!cardRef.current) return
    
    try {
      const dataUrl = await toPng(cardRef.current, { 
        quality: 1.0,
        pixelRatio: 2,
        backgroundColor: '#FFD9B3'
      })
      
      const pdf = new jsPDF({
        orientation: 'portrait',
        unit: 'px',
        format: [600, 800]
      })
      
      pdf.addImage(dataUrl, 'PNG', 0, 0, 600, 800)
      pdf.save(`${project.title}-progress.pdf`)
      
      toast.success('PDF downloaded!')
    } catch (err) {
      toast.error('Failed to download PDF')
    }
  }

  const shareNative = async () => {
    if (!cardRef.current) return
    
    try {
      const dataUrl = await toPng(cardRef.current, { 
        quality: 1.0,
        pixelRatio: 2,
        backgroundColor: '#FFD9B3'
      })
      
      const blob = await (await fetch(dataUrl)).blob()
      const file = new File([blob], `${project.title}-progress.png`, { type: 'image/png' })
      
      if (navigator.share) {
        await navigator.share({
          title: `${project.title} Progress`,
          text: `Check out my progress on ${project.title}! 🚀`,
          files: [file]
        })
        toast.success('Shared successfully!')
      } else {
        toast.error('Sharing not supported on this device')
      }
    } catch (err) {
      console.error(err)
      toast.error('Failed to share')
    }
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4 z-50"
      onClick={onClose}
    >
      <motion.div
        initial={{ scale: 0.9, y: 20 }}
        animate={{ scale: 1, y: 0 }}
        exit={{ scale: 0.9, y: 20 }}
        onClick={(e) => e.stopPropagation()}
        className="w-full max-w-2xl"
      >
        <div className="mb-4 flex justify-end gap-2">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={downloadImage}
            className="px-4 py-2 glass-card hover:glass-orange transition flex items-center gap-2"
          >
            <Download className="w-4 h-4" />
            PNG
          </motion.button>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={downloadPDF}
            className="px-4 py-2 glass-card hover:glass-orange transition flex items-center gap-2"
          >
            <Download className="w-4 h-4" />
            PDF
          </motion.button>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={shareNative}
            className="px-4 py-2 glass-card hover:glass-orange transition flex items-center gap-2"
          >
            <Share2 className="w-4 h-4" />
            Share
          </motion.button>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={onClose}
            className="px-4 py-2 glass-card hover:bg-red-100 transition"
          >
            <X className="w-4 h-4" />
          </motion.button>
        </div>

        {/* Share Card */}
        <div 
          ref={cardRef}
          className="w-full aspect-[3/4] bg-gradient-to-br from-gradient-start via-gradient-end to-primary-light p-12 rounded-3xl shadow-2xl"
        >
          <div className="h-full flex flex-col">
            {/* Header */}
            <div className="mb-8">
              <div className="flex items-center gap-3 mb-4">
                <div className="text-4xl">📝</div>
                <h1 className="text-3xl font-bold text-gray-800">BuildLog</h1>
              </div>
              <div className="h-1 w-20 bg-primary-orange rounded-full"></div>
            </div>

            {/* Project Title */}
            <h2 className="text-4xl font-bold text-gray-800 mb-8 leading-tight">
              {project.title}
            </h2>

            {/* Progress Circle */}
            <div className="flex-1 flex items-center justify-center">
              <div className="relative">
                <svg className="w-48 h-48 transform -rotate-90">
                  <circle
                    cx="96"
                    cy="96"
                    r="88"
                    stroke="rgba(0,0,0,0.1)"
                    strokeWidth="12"
                    fill="none"
                  />
                  <circle
                    cx="96"
                    cy="96"
                    r="88"
                    stroke="#F5A361"
                    strokeWidth="12"
                    fill="none"
                    strokeDasharray={`${2 * Math.PI * 88}`}
                    strokeDashoffset={`${2 * Math.PI * 88 * (1 - avgProgress / 100)}`}
                    strokeLinecap="round"
                  />
                </svg>
                <div className="absolute inset-0 flex items-center justify-center">
                  <div className="text-center">
                    <div className="text-6xl font-bold text-gray-800">{avgProgress}%</div>
                    <div className="text-lg text-gray-600">Complete</div>
                  </div>
                </div>
              </div>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-4 mt-8">
              <div className="text-center">
                <div className="text-3xl font-bold text-gray-800">{project.progress.length}</div>
                <div className="text-sm text-gray-600">Updates</div>
              </div>
              <div className="text-center">
                <div className="text-3xl">🔥</div>
                <div className="text-sm text-gray-600">On Fire</div>
              </div>
              <div className="text-center">
                <div className="text-3xl">🏆</div>
                <div className="text-sm text-gray-600">Winning</div>
              </div>
            </div>

            {/* Footer */}
            <div className="mt-8 text-center">
              <p className="text-sm text-gray-600">
                Track your progress at buildlog.app
              </p>
            </div>
          </div>
        </div>
      </motion.div>
    </motion.div>
  )
}
