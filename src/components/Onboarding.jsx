import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Sparkles, TrendingUp, Trophy, Share2, ArrowRight } from 'lucide-react'
import GlassCard from './GlassCard'

export default function Onboarding({ onComplete }) {
  const [step, setStep] = useState(0)

  const slides = [
    {
      icon: <Sparkles className="w-20 h-20 text-primary-orange" />,
      title: 'Welcome to BuildLog',
      subtitle: 'Track your projects, celebrate your progress',
      particles: true,
    },
    {
      icon: <TrendingUp className="w-16 h-16 text-primary-orange" />,
      title: 'Visualize Progress',
      subtitle: 'Beautiful charts and insights',
    },
    {
      icon: <Trophy className="w-16 h-16 text-primary-orange" />,
      title: 'Earn Achievements',
      subtitle: 'Unlock badges and build streaks',
    },
    {
      icon: <Share2 className="w-16 h-16 text-primary-orange" />,
      title: 'Share Your Wins',
      subtitle: 'Create beautiful progress cards',
    },
  ]

  const handleNext = () => {
    if (step < slides.length - 1) {
      setStep(step + 1)
    } else {
      onComplete()
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="max-w-md w-full">
        <AnimatePresence mode="wait">
          <motion.div
            key={step}
            initial={{ opacity: 0, x: 100 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -100 }}
            transition={{ duration: 0.3 }}
          >
            <GlassCard className="text-center">
              <motion.div
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
                className="mb-8 flex justify-center"
              >
                {slides[step].icon}
              </motion.div>

              <h1 className="text-3xl font-bold text-gray-800 mb-4">
                {slides[step].title}
              </h1>
              <p className="text-lg text-gray-600 mb-8">
                {slides[step].subtitle}
              </p>

              {/* Progress dots */}
              <div className="flex justify-center gap-2 mb-8">
                {slides.map((_, i) => (
                  <div
                    key={i}
                    className={`h-2 rounded-full transition-all ${
                      i === step ? 'w-8 bg-primary-orange' : 'w-2 bg-gray-300'
                    }`}
                  />
                ))}
              </div>

              <div className="flex gap-4">
                {step > 0 && (
                  <button
                    onClick={() => setStep(step - 1)}
                    className="flex-1 py-3 px-6 rounded-xl bg-white/50 text-gray-700 font-semibold hover:bg-white/70 transition"
                  >
                    Back
                  </button>
                )}
                <button
                  onClick={handleNext}
                  className="flex-1 py-3 px-6 rounded-xl bg-primary-orange text-white font-semibold hover:bg-primary-deep transition flex items-center justify-center gap-2"
                >
                  {step === slides.length - 1 ? 'Get Started' : 'Next'}
                  <ArrowRight className="w-5 h-5" />
                </button>
              </div>

              {step === 0 && (
                <button
                  onClick={onComplete}
                  className="mt-4 text-gray-500 hover:text-gray-700 transition"
                >
                  Skip tutorial
                </button>
              )}
            </GlassCard>
          </motion.div>
        </AnimatePresence>
      </div>
    </div>
  )
}
