# Design Document

## Overview

BuildLog is a cross-platform mobile application built with Python and Kivy framework that helps users track in-progress projects by recording failures, learnings, and next steps. The application emphasizes offline-first functionality with SQLite storage, motivational notifications, and visual progress tracking through graphs.

### Technology Stack

- **Framework**: Kivy 2.3.0 (Python-based cross-platform UI framework)
- **Database**: SQLite3 (embedded, offline-first storage)
- **Notifications**: Plyer (cross-platform notification library)
- **Graphing**: Kivy Garden Graph (data visualization)
- **Build Tool**: Buildozer (for iOS and Android packaging)
- **Target Platforms**: iOS 12.0+, Android 5.0+ (API 21+)

### Design Principles

1. **Offline-First**: All data stored locally; no internet dependency
2. **Modular Architecture**: Clear separation between UI, business logic, and data layers
3. **Motivational UX**: Friendly messaging and visual progress to encourage persistence
4. **Orange Theme**: Consistent Hacktober-inspired color scheme throughout
5. **Cross-Platform Consistency**: Identical functionality on iOS and Android

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────┐
│              BuildLog Application               │
├─────────────────────────────────────────────────┤
│  ┌──────────────┐      ┌──────────────┐       │
│  │  UI Layer    │◄────►│ Core Layer   │       │
│  │  (screens.py)│      │ (business    │       │
│  │  (widgets.py)│      │  logic)      │       │
│  └──────────────┘      └──────┬───────┘       │
│                               │                │
│                               ▼                │
│                    ┌──────────────────┐        │
│                    │  Data Layer      │        │
│                    │  (datatbase.py)  │        │
│                    └────────┬─────────┘        │
│                             │                  │
│                             ▼                  │
│                    ┌──────────────────┐        │
│                    │  SQLite Database │        │
│                    └──────────────────┘        │
└─────────────────────────────────────────────────┘
```

### Module Structure

```
buildlog/
├── main.py                    # Application entry point
├── core/                      # Business logic layer
│   ├── datatbase.py          # Database operations
│   ├── notifications.py      # Notification system
│   └── graph_utils.py        # Progress graphs
├── ui/                        # User interface layer
│   ├── screens.py            # Screen definitions
│   ├── widgets.py            # Custom widgets
│   └── buildlog.kv           # Kivy UI (optional)
└── buildozer.spec            # Build configuration
```

## Components and Interfaces

### 1. Main Application (main.py)

**Responsibility**: Application lifecycle management and coordination

**Interface**:
```python
class BuildLogApp(App):
    def build() -> Widget
    def on_stop() -> None
    def show_project(pid: int) -> None
    def confirm_delete_project(pid: int) -> None
```

### 2. Data Layer (core/datatbase.py)

**Responsibility**: All database operations and data persistence

**Database Schema**:
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    what_went_wrong TEXT,
    what_learned TEXT,
    next_step TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
)

CREATE TABLE progress_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    percent INTEGER NOT NULL,
    note TEXT,
    created_at TEXT NOT NULL,
    FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE
)

CREATE TABLE settings (
    key TEXT PRIMARY KEY,
    value TEXT
)
```

**Interface**:
```python
# Project operations
def create_project(title, what_went_wrong, what_learned, next_step) -> int
def update_project(pid, title, what_went_wrong, what_learned, next_step) -> None
def delete_project(pid) -> None
def get_project(pid) -> dict | None
def list_projects() -> list[dict]

# Progress tracking
def add_progress(project_id, percent, note) -> None
def get_progress(project_id) -> list[dict]

# Settings
def set_setting(key, value) -> None
def get_setting(key, default) -> str
```

### 3. Notification System (core/notifications.py)

**Responsibility**: Scheduling and sending reminder notifications

**Interface**:
```python
def send_local_notification(title: str, message: str) -> None

class ReminderScheduler:
    def start() -> None
    def stop() -> None
    def set_interval_minutes(minutes: int) -> None
```

**Notification Messages**:
- "Time to update a project! Even small steps matter."
- "Progress updated to X%"
- "Project deleted."

### 4. Graph Utilities (core/graph_utils.py)

**Responsibility**: Generate visual progress graphs

**Interface**:
```python
def create_progress_graph_widget(progress_data: list[dict]) -> Widget
```

**Graph Configuration**:
- X-axis: Entry number (chronological)
- Y-axis: Progress percentage (0-100)
- Line color: Orange theme
- Grid: Enabled
- Height: 250dp

### 5. UI Layer - Screens (ui/screens.py)

**Key Screens**:

#### MainScreen
- Displays list of all projects (sorted by updated_at DESC)
- "Add Project" button
- Project cards with title and creation date
- Tapping navigates to ViewScreen

**Interface**:
```python
class MainScreen(Screen):
    def build_ui() -> None
    def on_enter() -> None
    def add_project(instance) -> None
    def show_add_project_popup() -> None
    def refresh_projects() -> None
    def show_project(pid: int) -> None
```

#### ViewScreen
- Shows detailed project information (all four fields)
- Edit button to modify project
- Delete button with confirmation
- Progress graph visualization
- Add progress entry section

**Interface**:
```python
class ViewScreen(Screen):
    pid: int
    def build_ui() -> None
    def on_enter() -> None
    def go_back(instance) -> None
    def refresh_content() -> None
    def edit_project(instance) -> None
    def delete_project(instance) -> None
    def add_progress(instance) -> None
```

#### SettingsScreen (New)
- Toggle notifications on/off
- Set notification frequency (daily, every 2 days, weekly)
- App version and info

**Interface**:
```python
class SettingsScreen(Screen):
    def build_ui() -> None
    def toggle_notifications(instance, value: bool) -> None
    def set_frequency(frequency: str) -> None
```

#### GraphScreen (New)
- Full-screen progress graph
- Aggregated data across all projects
- Time range selector (7, 30 days, all time)
- Summary statistics

**Interface**:
```python
class GraphScreen(Screen):
    def build_ui() -> None
    def refresh_graph() -> None
    def set_time_range(days: int) -> None
```

### 6. UI Layer - Widgets (ui/widgets.py)

#### ProjectCard
- Displays project summary
- Orange accent border
- Shows title, date, progress indicator

**Interface**:
```python
class ProjectCard(BoxLayout):
    pid: NumericProperty
    title: StringProperty
    last_updated: StringProperty
```

#### AddEditPopup
- Modal for creating/editing projects
- Four text inputs (title, what went wrong, learned, next steps)
- Save and Cancel buttons
- Validation (title required)

**Interface**:
```python
class AddEditPopup(BoxLayout):
    def save() -> None
    def cancel() -> None
    def validate_inputs() -> bool
```

#### ProgressInputWidget (New)
- Percentage slider (0-100)
- Optional note input
- "Add Progress" button

**Interface**:
```python
class ProgressInputWidget(BoxLayout):
    project_id: NumericProperty
    def add_progress() -> None
```

## Data Models

### Project Entity
```python
{
    'id': int,
    'title': str,                 # Required, max 200 chars
    'what_went_wrong': str,       # Optional, multiline
    'what_learned': str,          # Optional, multiline
    'next_step': str,             # Optional, multiline
    'created_at': str,            # ISO 8601 datetime
    'updated_at': str             # ISO 8601 datetime
}
```

### Progress Entry Entity
```python
{
    'id': int,
    'project_id': int,
    'percent': int,               # 0-100
    'note': str,                  # Optional
    'created_at': str             # ISO 8601 datetime
}
```

### Settings Entity
```python
{
    'key': str,                   # e.g., 'reminder_minutes'
    'value': str
}
```

**Common Settings**:
- `reminder_minutes`: Notification interval (default: 1440 = 24 hours)
- `notifications_enabled`: "true" or "false"

## Error Handling

### Database Errors
**Strategy**: Graceful degradation with user notification

```python
try:
    create_project(title, ...)
except sqlite3.Error as e:
    send_local_notification("Error", "Failed to save. Please try again.")
    log_error(f"Database error: {e}")
```

**Scenarios**:
- Database locked → Retry with backoff
- Disk full → Notify user
- Corrupted database → Attempt recovery

### Notification Errors
**Strategy**: Silent failure (non-critical feature)

```python
try:
    notification.notify(...)
except Exception as e:
    print(f"Notification failed: {e}")
```

### Input Validation
**Strategy**: Immediate user feedback

**Rules**:
- Project title: Required, 1-200 characters
- Progress: Integer, 0-100 range

**Messages**:
- "Project title is required."
- "Please enter a percentage between 0 and 100."

### Graph Rendering
**Strategy**: Display fallback message

```python
if not GRAPH_AVAILABLE:
    return Label(text="Graph library not found.")

if not progress_data:
    return Label(text="No progress yet. Add your first entry!")
```

### Platform-Specific Errors
**iOS**: Notification permissions → Show settings prompt
**Android**: POST_NOTIFICATIONS permission (API 33+) → Request at runtime

## Testing Strategy

### Unit Testing
**Framework**: pytest with pytest-kivy

**Coverage**:
1. **Database Operations** (core/datatbase.py)
   - CRUD operations for projects
   - Progress entry creation/retrieval
   - Settings operations
   - Foreign key constraints

2. **Notification System** (core/notifications.py)
   - Reminder scheduling
   - Interval updates
   - Start/stop functionality

3. **Graph Utilities** (core/graph_utils.py)
   - Graph creation with valid data
   - Empty data handling
   - Library unavailable scenario

### Integration Testing
**Focus**: Screen navigation and data flow

**Scenarios**:
1. Create → View → Edit → Delete project
2. Add progress → View graph → Verify accuracy
3. Change settings → Verify scheduler updates
4. App restart → Verify persistence

### UI Testing
**Framework**: Kivy Test (manual for mobile)

**Cases**:
- All buttons respond to touch
- Text inputs work correctly
- Smooth scrolling with many projects
- Popups display/dismiss correctly
- Navigation works
- Orange theme consistent

### Platform Testing
**iOS**: Simulator + physical device, notification permissions
**Android**: Emulator + physical device, API 33+ permissions, screen sizes

### Performance Testing
**Metrics**:
- App launch: < 2 seconds
- Database queries: < 100ms
- Screen transitions: < 300ms
- Graph rendering: < 500ms for 100 points

**Load Testing**:
- 100+ projects
- 1000+ progress entries
- Memory usage monitoring
- Battery impact

## Orange Theme Implementation

### Color Palette

**Primary Colors**:
- Primary Orange: `#FF8C00` - Buttons, headers, accents
- Light Orange: `#FFA500` - Hover states
- Deep Orange: `#FF6347` - Error states

**Secondary Colors**:
- Background: `#FFF5E6` - Light warm background
- Text Primary: `#2C2C2C` - Main text
- Text Secondary: `#666666` - Secondary text
- White: `#FFFFFF` - Cards, popups

**Accent Colors**:
- Success: `#4CAF50` - Success messages
- Warning: `#FFC107` - Warnings
- Graph Line: `#FF8C00` - Progress line

### Theme Application

**Buttons**:
```python
Button(
    background_color=(1, 0.55, 0, 1),  # #FF8C00 in RGBA
    color=(1, 1, 1, 1),                # White text
    background_normal='',
)
```

**Headers**:
```python
Label(
    color=(1, 0.55, 0, 1),
    font_size='24sp',
    bold=True
)
```

**Cards**:
```python
BoxLayout(
    canvas.before={
        'Color': (1, 0.55, 0, 0.1),
        'Rectangle': {'pos': self.pos, 'size': self.size}
    }
)
```

### Accessibility
- Text contrast ratio ≥ 4.5:1 (WCAG AA)
- White text on orange backgrounds
- Dark text on light backgrounds
- Visual feedback for interactions
- Support larger text sizes

## Build Configuration

### Buildozer Specification

```ini
[app]
title = BuildLog
package.name = buildlog
package.domain = org.buildlog
version = 1.0.0
requirements = python3,kivy==2.3.0,plyer,kivy_garden.graph
orientation = portrait

# Android
android.api = 33
android.minapi = 21
android.permissions = POST_NOTIFICATIONS,VIBRATE
android.enable_androidx = True

# iOS
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.codesign.allowed = true
```

### Dependencies

**Python Packages**:
- `kivy==2.3.0`: UI framework
- `plyer`: Cross-platform notifications
- `kivy_garden.graph`: Graph visualization
- `pyjnius` (Android): Java bridge
- `pyobjus` (iOS): Objective-C bridge

**Installation**:
```bash
pip install kivy==2.3.0 plyer
pip install kivy_garden.graph
```

### Build Commands

**Android**:
```bash
buildozer android debug
buildozer android release
```

**iOS** (requires macOS):
```bash
buildozer ios debug
buildozer ios release
```

## Design Decisions and Rationales

### Why Kivy?
- **Cross-platform**: Single codebase for iOS and Android
- **Python**: Accessible for rapid development
- **Mature**: Stable with good mobile support
- **Offline-first**: No web dependencies

### Why SQLite?
- **Embedded**: No server setup
- **Reliable**: ACID-compliant
- **Fast**: Excellent mobile performance
- **Standard**: Built into Python

### Why Offline-First?
- **Reliability**: Works without internet
- **Privacy**: Data stays on device
- **Performance**: No network latency
- **Simplicity**: No backend needed

### Screen Structure
- **MainScreen**: Quick overview and access
- **ViewScreen**: Detailed project view
- **SettingsScreen**: Centralized configuration
- **GraphScreen**: Dedicated visualization space

### Progress Tracking
- **Percentage-based**: Simple, universal metric
- **Time-series**: Shows improvement over time
- **Optional notes**: Context without complexity
- **Visual graph**: Motivational feedback

## Future Enhancements

### Phase 2
- Cloud sync (optional) with Firebase/Supabase
- Project categories and tags
- Export to PDF/Markdown
- Share projects
- Dark mode

### Phase 3
- Collaborative projects
- Project templates
- AI-powered insights
- GitHub/GitLab integration
- Voice input
- Home screen widget
