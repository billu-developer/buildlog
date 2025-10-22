import { motion } from 'framer-motion'

export default function GlassCard({ children, className = '', variant = 'default', onClick, ...props }) {
  const variants = {
    default: 'glass-card',
    orange: 'glass-orange',
    dark: 'glass-dark',
  }

  return (
    <motion.div
      className={`${variants[variant]} p-6 ${onClick ? 'cursor-pointer' : ''} ${className}`}
      whileHover={onClick ? { scale: 1.02, y: -4 } : {}}
      whileTap={onClick ? { scale: 0.98 } : {}}
      onClick={onClick}
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      {...props}
    >
      {children}
    </motion.div>
  )
}
