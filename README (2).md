# BuildLog - Celebrating the Process of Creation

BuildLog is a Python-based mobile application that helps creators, students, and developers maintain motivation and track their creative journey by documenting both successes and setbacks.

## Features

- **Personal Project Logs**: Create and manage project logs to track your creative journey
- **Structured Reflection**: Document what went wrong, what was learned, and next steps
- **Offline Mode**: Full functionality with local SQLite database
- **Search & Filter**: Quickly find specific projects or entries
- **Statistics Dashboard**: View your progress and activity at a glance

## Tech Stack

- **Python 3.8+**
- **BeeWare/Toga**: Cross-platform native GUI framework
- **SQLite**: Local database for offline storage
- **Briefcase**: Package and deploy to mobile platforms

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd buildlog
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python -m buildlog
```

## Building Android APK

### Quick Build (Recommended)

Simply run the automated build script:

```bash
python build_android.py
```

This will:
- ✅ Check and install dependencies
- ✅ Create Android project structure
- ✅ Build the APK
- ✅ Package for distribution

Your APK will be in the `android/` folder!

### Manual Build Steps

If you prefer manual control:

1. Install Briefcase:
```bash
pip install briefcase
```

2. Create Android project:
```bash
briefcase create android
```

3. Build APK:
```bash
briefcase build android
```

4. Package for distribution:
```bash
briefcase package android
```

5. Install on device/emulator:
```bash
briefcase run android
```

### Requirements for Android Build

- Python 3.8+
- Java JDK 11 or higher
- Android SDK (will be downloaded automatically by Briefcase)
- At least 4GB free disk space

### iOS (macOS only)

1. Create iOS project:
```bash
briefcase create iOS
```

2. Build and run:
```bash
briefcase build iOS
briefcase run iOS
```

## Project Structure

```
buildlog/
├── src/
│   └── buildlog/
│       ├── __init__.py
│       ├── __main__.py
│       ├── app.py              # Main application
│       ├── database.py         # SQLite database manager
│       └── screens/            # UI screens
│           ├── dashboard.py
│           ├── project_list.py
│           ├── project_detail.py
│           ├── entry_form.py
│           └── settings.py
├── pyproject.toml              # Project configuration
├── requirements.txt            # Python dependencies
└── README.md
```

## Usage

### Creating a Project

1. From the dashboard, click "View All Projects"
2. Click "+ Create New Project"
3. Enter a project title
4. Start adding entries!

### Adding Entries

1. Open a project
2. Click "+ Add Entry"
3. Fill in at least one of the three reflection fields:
   - What Went Wrong
   - What Was Learned
   - Next Steps
4. Click "Save"

### Viewing Statistics

The dashboard shows:
- Total number of projects
- Total number of entries
- Active projects (with entries in last 30 days)
- Recent activity

## Development

### Running in Development Mode

```bash
python -m buildlog
```

### Database Location

The SQLite database is stored as `buildlog.db` in the application directory.

## Contributing

This is a SIH (Smart India Hackathon) project. Contributions are welcome!

## License

Private - SIH Project

## Future Enhancements

- Cloud sync and multi-device access
- Community sharing of progress logs
- AI-based insights and recommendations
- Progress visualization with charts
- Export functionality (PDF, CSV)

## Support

For issues and questions, please open an issue in the repository.
