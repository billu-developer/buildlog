import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Mic, MicOff } from 'lucide-react'
import SpeechRecognition, { useSpeechRecognition } from 'react-speech-recognition'
import toast from 'react-hot-toast'

export default function VoiceInput({ onTranscript, placeholder = "Speak..." }) {
  const [isListening, setIsListening] = useState(false)
  const {
    transcript,
    listening,
    resetTranscript,
    browserSupportsSpeechRecognition
  } = useSpeechRecognition()

  useEffect(() => {
    if (transcript && !listening) {
      onTranscript(transcript)
      resetTranscript()
    }
  }, [transcript, listening])

  const toggleListening = () => {
    if (!browserSupportsSpeechRecognition) {
      toast.error('Voice input not supported in this browser')
      return
    }

    if (listening) {
      SpeechRecognition.stopListening()
      setIsListening(false)
    } else {
      resetTranscript()
      SpeechRecognition.startListening({ continuous: false })
      setIsListening(true)
      toast.success('Listening...')
    }
  }

  if (!browserSupportsSpeechRecognition) {
    return null
  }

  return (
    <div className="relative">
      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        onClick={toggleListening}
        className={`p-3 rounded-xl transition ${
          listening 
            ? 'bg-red-500 text-white animate-pulse' 
            : 'glass-card hover:glass-orange'
        }`}
      >
        {listening ? <MicOff className="w-5 h-5" /> : <Mic className="w-5 h-5 text-primary-orange" />}
      </motion.button>

      <AnimatePresence>
        {listening && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 10 }}
            className="absolute top-full mt-2 left-1/2 transform -translate-x-1/2 whitespace-nowrap glass-card px-4 py-2"
          >
            <p className="text-sm text-gray-700">
              {transcript || placeholder}
            </p>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}
