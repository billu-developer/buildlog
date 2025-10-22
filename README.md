# BuildLog - Hackathon MVP 🏆

A stunning project tracking app with glassmorphism UI, achievements, analytics, and beautiful animations.

## 🚀 Features

- **Glassmorphism UI** - Modern frosted glass effects with blur and translucency
- **Achievement System** - Unlock badges, build streaks, celebrate wins with confetti
- **Smart Analytics** - Heatmap calendar, productivity insights, motivational messages
- **Beautiful Charts** - Animated progress visualization with Recharts
- **Share Cards** - Export beautiful progress cards (coming soon)
- **Smooth Animations** - Framer Motion powered spring animations
- **Responsive Design** - Works on desktop, tablet, and mobile

## 📦 Tech Stack

- **React 18** - Modern React with hooks
- **Vite** - Lightning fast build tool
- **Tailwind CSS** - Utility-first styling
- **Framer Motion** - Smooth animations
- **Zustand** - Lightweight state management
- **Recharts** - Beautiful charts
- **Lucide React** - Clean icon library
- **React Confetti** - Celebration effects

## 🛠️ Setup

### Prerequisites

- Node.js 18+ and npm

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

The app will open at `http://localhost:3000`

## 🎯 Usage

1. **Create Projects** - Click the + button to add a new project
2. **Track Progress** - Add progress updates with percentages and notes
3. **Earn Achievements** - Unlock badges by hitting milestones
4. **View Analytics** - See your productivity patterns and insights
5. **Build Streaks** - Log progress daily to build your streak

## 🏆 Achievements

- 🎯 **Getting Started** - Create your first project
- 🏆 **Project Master** - Create 10 projects
- 🔥 **Week Warrior** - 7-day logging streak
- 👑 **Consistency King** - 30-day logging streak
- ✨ **Completionist** - Log 100% progress on a project

## 📱 Features Showcase

### Glassmorphism UI
Beautiful frosted glass cards with blur effects and translucent layers create a modern, premium feel.

### Achievement System
Unlock achievements with animated celebrations and confetti. Track your progress toward each badge.

### Analytics Dashboard
- Activity heatmap showing last 30 days
- Most productive day of the week
- Average progress across all projects
- Motivational messages based on activity

### Smooth Animations
- Spring-based button interactions
- Fade-in screen transitions
- Animated progress bars
- Particle effects for celebrations

## 🎨 Design System

### Colors
- Primary Orange: `#F5A361`
- Light Orange: `#FFD9B3`
- Deep Orange: `#E8743B`
- Glass White: `rgba(255, 255, 255, 0.15)`
- Glass Orange: `rgba(245, 163, 97, 0.25)`

### Typography
- System font stack for optimal performance
- Bold headings for hierarchy
- Readable body text

## 📂 Project Structure

```
buildlog/
├── src/
│   ├── components/
│   │   ├── GlassCard.jsx          # Reusable glass card component
│   │   ├── Home.jsx                # Main dashboard
│   │   ├── ProjectCard.jsx         # Project card with progress ring
│   │   ├── ProjectView.jsx         # Project details and progress
│   │   ├── Analytics.jsx           # Analytics dashboard
│   │   ├── Achievements.jsx        # Achievement showcase
│   │   ├── Settings.jsx            # App settings
│   │   ├── Onboarding.jsx          # Tutorial flow
│   │   ├── AchievementPopup.jsx    # Achievement unlock popup
│   │   └── AddProjectModal.jsx     # Add project form
│   ├── store/
│   │   └── useStore.js             # Zustand state management
│   ├── App.jsx                     # Main app component
│   ├── main.jsx                    # Entry point
│   └── index.css                   # Global styles
├── index.html
├── package.json
├── tailwind.config.js
├── vite.config.js
└── README.md
```

## 🚀 Deployment

### Vercel (Recommended)
```bash
npm run build
# Deploy the dist/ folder to Vercel
```

### Netlify
```bash
npm run build
# Deploy the dist/ folder to Netlify
```

### GitHub Pages
```bash
npm run build
# Deploy the dist/ folder to GitHub Pages
```

## 🎯 Hackathon Highlights

This project demonstrates:

1. **Modern Design** - Glassmorphism UI that stands out
2. **Smooth UX** - Framer Motion animations throughout
3. **Gamification** - Achievement system keeps users engaged
4. **Data Visualization** - Charts and heatmaps for insights
5. **Clean Code** - Well-organized, maintainable codebase
6. **Performance** - Fast load times with Vite
7. **Responsive** - Works on all screen sizes

## 📝 License

MIT License - feel free to use this for your hackathon!

## 🙏 Credits

Built with ❤️ for hackathons

---

**Made with React, Tailwind, and lots of ☕**
