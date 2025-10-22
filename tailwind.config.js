/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        glass: {
          white: 'rgba(255, 255, 255, 0.15)',
          orange: 'rgba(245, 163, 97, 0.25)',
          dark: 'rgba(26, 20, 15, 0.3)',
        },
        primary: {
          orange: '#F5A361',
          light: '#FFD9B3',
          deep: '#E8743B',
        },
        gradient: {
          start: '#FFD9B3',
          end: '#FFF2E6',
        }
      },
      backdropBlur: {
        xs: '2px',
      },
      animation: {
        'spring-in': 'springIn 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55)',
        'fade-in': 'fadeIn 0.3s ease-out',
        'slide-up': 'slideUp 0.4s ease-out',
        'particle': 'particle 2s ease-out forwards',
      },
      keyframes: {
        springIn: {
          '0%': { transform: 'scale(0.95)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        particle: {
          '0%': { transform: 'translateY(0) scale(1)', opacity: '1' },
          '100%': { transform: 'translateY(-100px) scale(0)', opacity: '0' },
        },
      },
    },
  },
  plugins: [],
}
