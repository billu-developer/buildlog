# BuildLog Design Document

## Overview

BuildLog is a cross-platform mobile application built using React Native for the frontend and SQLite for local data persistence. The application follows a modular architecture with clear separation between UI components, business logic, and data access layers. The design emphasizes offline-first functionality, smooth user experience, and motivational design patterns to encourage consistent usage.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────┐
│         UI Layer (React Native)      │
│  - Screens                           │
│  - Components                        │
│  - Navigation                        │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│       Business Logic Layer           │
│  - Services                          │
│  - State Management (Context/Redux)  │
│  - Notification Manager              │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│       Data Access Layer              │
│  - Database Manager                  │
│  - Repository Pattern                │
│  - SQLite Database                   │
└─────────────────────────────────────┘
```

### Technology Stack

- **Frontend Framework**: React Native (cross-platform mobile development)
- **Database**: SQLite (via react-native-sqlite-storage)
- **Navigation**: React Navigation
- **Notifications**: @react-native-community/push-notification-ios and react-native-push-notification
- **Charts**: react-native-chart-kit or Victory Native
- **State Management**: React Context API (with potential for Redux if complexity increases)
- **Date Handling**: date-fns

## Components and Interfaces

### UI Components

#### Screens

1. **DashboardScreen**
   - Displays recent activity
   - Quick access to active projects
   - Summary statistics
   - Navigation to all projects

2. **ProjectListScreen**
   - List of all project logs
   - Search and filter functionality
   - Create new project button
   - Sort options (date, name, activity)

3. **ProjectDetailScreen**
   - Project title and metadata
   - List of all entries for the project
   - Add new entry button
   - View progress graph button
   - Edit/delete project options

4. **EntryFormScreen**
   - Input fields for "What Went Wrong", "What Was Learned", "Next Steps"
   - Save and cancel buttons
   - Timestamp display
   - Validation feedback

5. **ProgressGraphScreen**
   - Visual chart showing entries over time
   - Toggle between project-specific and all-projects view
   - Date range selector
   - Activity indicators

6. **SettingsScreen**
   - Notification preferences
   - Notification frequency settings
   - App theme options
   - About information

#### Reusable Components

1. **ProjectCard**: Displays project summary with title, last updated, entry count
2. **EntryCard**: Shows individual entry with reflection fields and timestamp
3. **MotivationalMessage**: Displays encouraging messages after actions
4. **SearchBar**: Reusable search input with filtering
5. **ConfirmDialog**: Modal for delete confirmations
6. **EmptyState**: Placeholder for empty lists with call-to-action

### Service Layer

#### DatabaseService

```typescript
interface DatabaseService {
  initDatabase(): Promise<void>;
  executeQuery(query: string, params?: any[]): Promise<any>;
  closeDatabase(): Promise<void>;
}
```

#### ProjectService

```typescript
interface ProjectService {
  createProject(title: string): Promise<Project>;
  getProject(id: string): Promise<Project>;
  getAllProjects(): Promise<Project[]>;
  updateProject(id: string, title: string): Promise<void>;
  deleteProject(id: string): Promise<void>;
  searchProjects(query: string): Promise<Project[]>;
}
```

#### EntryService

```typescript
interface EntryService {
  createEntry(projectId: string, entry: EntryData): Promise<Entry>;
  getEntry(id: string): Promise<Entry>;
  getEntriesByProject(projectId: string): Promise<Entry[]>;
  updateEntry(id: string, entry: EntryData): Promise<void>;
  deleteEntry(id: string): Promise<void>;
  searchEntries(query: string): Promise<Entry[]>;
}
```

#### NotificationService

```typescript
interface NotificationService {
  scheduleNotification(projectId: string, delay: number): Promise<void>;
  cancelNotification(notificationId: string): Promise<void>;
  checkAndScheduleReminders(): Promise<void>;
  getNotificationSettings(): Promise<NotificationSettings>;
  updateNotificationSettings(settings: NotificationSettings): Promise<void>;
}
```

#### AnalyticsService

```typescript
interface AnalyticsService {
  getProjectStats(projectId: string): Promise<ProjectStats>;
  getAllProjectsStats(): Promise<OverallStats>;
  getEntriesOverTime(projectId?: string, dateRange?: DateRange): Promise<ChartData>;
}
```

## Data Models

### Database Schema

#### Projects Table

```sql
CREATE TABLE projects (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);
```

#### Entries Table

```sql
CREATE TABLE entries (
  id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL,
  what_went_wrong TEXT,
  what_was_learned TEXT,
  next_steps TEXT,
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL,
  FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);
```

#### Settings Table

```sql
CREATE TABLE settings (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
```

### TypeScript Interfaces

```typescript
interface Project {
  id: string;
  title: string;
  createdAt: number;
  updatedAt: number;
  entryCount?: number;
}

interface Entry {
  id: string;
  projectId: string;
  whatWentWrong: string;
  whatWasLearned: string;
  nextSteps: string;
  createdAt: number;
  updatedAt: number;
}

interface EntryData {
  whatWentWrong: string;
  whatWasLearned: string;
  nextSteps: string;
}

interface NotificationSettings {
  enabled: boolean;
  frequency: number; // days
  quietHoursStart?: number; // hour (0-23)
  quietHoursEnd?: number; // hour (0-23)
}

interface ProjectStats {
  totalEntries: number;
  firstEntryDate: number;
  lastEntryDate: number;
  averageEntriesPerWeek: number;
}

interface ChartData {
  labels: string[];
  datasets: {
    data: number[];
  }[];
}
```

## Error Handling

### Error Types

1. **DatabaseError**: Issues with SQLite operations
2. **ValidationError**: Invalid user input
3. **NotFoundError**: Requested resource doesn't exist
4. **NotificationError**: Issues with notification scheduling

### Error Handling Strategy

- All service methods return Promises that reject with typed errors
- UI layer catches errors and displays user-friendly messages
- Database errors are logged for debugging
- Validation errors show inline feedback in forms
- Network-independent design eliminates connectivity errors

### User Feedback

- Toast messages for successful operations
- Error alerts for failures with actionable messages
- Loading indicators during async operations
- Optimistic UI updates where appropriate

## Testing Strategy

### Unit Tests

- Service layer methods (ProjectService, EntryService, etc.)
- Data validation functions
- Date formatting utilities
- Chart data transformation logic

### Integration Tests

- Database operations with SQLite
- Navigation flows between screens
- State management updates
- Notification scheduling

### Component Tests

- React Native component rendering
- User interaction handling
- Form validation
- Search and filter functionality

### End-to-End Tests

- Complete user flows (create project → add entry → view graph)
- Offline functionality
- Notification delivery
- Data persistence across app restarts

### Testing Tools

- Jest for unit and integration tests
- React Native Testing Library for component tests
- Detox for end-to-end tests (optional)

## Performance Considerations

- Lazy loading for project lists with pagination
- Debounced search input to reduce database queries
- Memoization of chart data calculations
- Efficient SQLite queries with proper indexing
- Image optimization for motivational graphics
- Minimal re-renders using React.memo and useMemo

## Security Considerations

- Local data storage only (no cloud sync in MVP)
- No user authentication required
- SQLite database stored in app's private directory
- Input sanitization to prevent SQL injection
- Validation of all user inputs

## Accessibility

- Screen reader support for all interactive elements
- Sufficient color contrast ratios
- Touch targets minimum 44x44 points
- Alternative text for images
- Keyboard navigation support where applicable