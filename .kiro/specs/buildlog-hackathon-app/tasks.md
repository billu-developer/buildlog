# Implementation Plan

- [ ] 1. Enhance database schema and operations
  - Add edit functionality to update_project() to accept all fields (title, what_went_wrong, what_learned, next_step)
  - Implement get_all_progress_entries() for aggregated graph data across all projects
  - Add get_projects_count() and get_total_progress_entries() for statistics
  - _Requirements: 1.1, 1.2, 1.3, 3.1, 3.2_

- [x] 2. Implement orange theme color constants


  - Create a new file ui/theme.py with color constants for the orange theme
  - Define PRIMARY_ORANGE, LIGHT_ORANGE, DEEP_ORANGE, BACKGROUND, TEXT_PRIMARY, TEXT_SECONDARY colors
  - Add helper functions to convert hex colors to Kivy RGBA format
  - _Requirements: 6.1, 6.2, 6.3, 6.4_

- [x] 3. Update MainScreen with orange theme


  - Apply orange theme colors to title label, add button, and project cards
  - Update button background_color to PRIMARY_ORANGE
  - Set background color to warm light background
  - _Requirements: 6.1, 6.2, 6.3, 2.1, 2.2_

- [ ] 4. Enhance ViewScreen with full project details
  - [ ] 4.1 Display all four project fields (title, what_went_wrong, what_learned, next_step)


    - Add scrollable labels for what_went_wrong, what_learned, and next_step fields
    - Apply orange theme to headers and buttons
    - _Requirements: 2.3, 3.1, 6.1_
  
  - [ ] 4.2 Implement edit project functionality
    - Add edit button to ViewScreen
    - Create edit popup using AddEditPopup widget with pre-filled data
    - Update database when user saves changes
    - Validate title is not empty before saving
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_
  
  - [ ] 4.3 Implement delete project with confirmation
    - Add delete button with DEEP_ORANGE color
    - Show confirmation popup before deletion
    - Call delete_project() and navigate back to MainScreen on confirmation
    - Update progress graph after deletion
    - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_
  
  - [ ] 4.4 Integrate progress graph into ViewScreen
    - Import create_progress_graph_widget from graph_utils
    - Display graph below project details
    - Update graph color to use PRIMARY_ORANGE
    - Handle empty data case with friendly message
    - _Requirements: 5.1, 5.2, 5.5, 6.5_

- [ ] 5. Create SettingsScreen for notification configuration
  - [ ] 5.1 Build SettingsScreen UI layout
    - Create new SettingsScreen class in ui/screens.py
    - Add back button, title, and settings options
    - Apply orange theme consistently
    - _Requirements: 4.1, 6.1, 6.3_
  
  - [ ] 5.2 Implement notification toggle
    - Add switch widget to enable/disable notifications
    - Store setting in database using set_setting()
    - Update ReminderScheduler based on toggle state
    - _Requirements: 4.1, 4.2_
  
  - [ ] 5.3 Implement notification frequency selector
    - Add dropdown/spinner with options: Daily, Every 2 Days, Weekly
    - Convert selections to minutes (1440, 2880, 10080)
    - Update reminder_minutes setting and restart scheduler
    - _Requirements: 4.3_
  
  - [ ] 5.4 Add navigation to SettingsScreen from MainScreen
    - Add settings button to MainScreen
    - Wire up navigation to SettingsScreen
    - Register SettingsScreen in BuildLogScreenManager
    - _Requirements: 4.1_

- [ ] 6. Create GraphScreen for full-screen progress visualization
  - [ ] 6.1 Build GraphScreen UI layout
    - Create new GraphScreen class in ui/screens.py
    - Add back button, title, and graph container
    - Apply orange theme
    - _Requirements: 5.1, 6.1, 6.3_
  
  - [ ] 6.2 Implement aggregated progress graph
    - Fetch all progress entries across all projects
    - Create graph showing entries over last 30 days by default
    - Use PRIMARY_ORANGE for graph line color
    - Display summary statistics (total projects, entries, average progress)
    - _Requirements: 5.1, 5.2, 5.3, 5.4_
  
  - [ ] 6.3 Add time range selector
    - Add buttons for 7 days, 30 days, and All Time
    - Filter progress data based on selected range
    - Refresh graph when range changes
    - _Requirements: 5.3_
  
  - [ ] 6.4 Add navigation to GraphScreen from MainScreen
    - Add graph/stats button to MainScreen
    - Wire up navigation to GraphScreen
    - Register GraphScreen in BuildLogScreenManager
    - _Requirements: 5.1_

- [ ] 7. Enhance AddEditPopup widget
  - Update AddEditPopup to support all four project fields
  - Add text inputs for what_went_wrong, what_learned, next_step
  - Implement validation to ensure title is not empty
  - Apply orange theme to buttons and inputs
  - Support both create and edit modes (pre-fill data for edit)
  - _Requirements: 3.1, 3.2, 3.4, 3.5, 6.1_

- [ ] 8. Update graph_utils.py with orange theme
  - Modify create_progress_graph_widget() to use PRIMARY_ORANGE for line color
  - Update graph styling to match orange theme
  - Ensure grid and labels are readable with theme colors
  - _Requirements: 5.4, 6.5_

- [ ] 9. Enhance notification messages
  - Update notification messages to be more motivational
  - Add variety to reminder messages (rotate between different encouraging phrases)
  - Ensure notification tap opens app to MainScreen
  - _Requirements: 4.4, 4.5_

- [ ] 10. Implement platform-specific notification permissions
  - [ ] 10.1 Add Android notification permission handling
    - Check for POST_NOTIFICATIONS permission on Android API 33+
    - Request permission at runtime if not granted
    - Handle permission denial gracefully
    - _Requirements: 4.5, 8.5_
  
  - [ ] 10.2 Add iOS notification permission handling
    - Request notification authorization on iOS
    - Handle user denial with settings prompt
    - _Requirements: 4.5, 8.5_

- [ ] 11. Update buildozer.spec for production
  - Update version to 1.0.0
  - Verify all required permissions are listed
  - Ensure package domain is set correctly
  - Add app icon and splash screen references
  - _Requirements: 8.1, 8.2, 8.5_

- [ ] 12. Create ProjectCard custom widget
  - Implement ProjectCard widget in ui/widgets.py
  - Display project title, last updated date, and latest progress percentage
  - Add orange accent border using canvas instructions
  - Make card tappable to navigate to ViewScreen
  - _Requirements: 2.2, 6.1, 6.2_

- [ ] 13. Implement empty state messages
  - Add welcome message to MainScreen when no projects exist
  - Add "No progress yet" message to ViewScreen graph area
  - Add "More entries needed" message to GraphScreen when insufficient data
  - Make messages encouraging and on-brand
  - _Requirements: 2.5, 5.5_

- [ ]* 14. Write integration tests
  - [ ]* 14.1 Test project lifecycle flow
    - Test create → view → edit → delete project flow
    - Verify data persistence across operations
    - _Requirements: 1.1, 1.2, 1.3, 3.1, 7.3_
  
  - [ ]* 14.2 Test progress tracking flow
    - Test adding progress entries
    - Verify graph updates correctly
    - Test progress data retrieval
    - _Requirements: 5.1, 5.2_
  
  - [ ]* 14.3 Test notification settings flow
    - Test toggling notifications on/off
    - Test changing notification frequency
    - Verify scheduler updates correctly
    - _Requirements: 4.1, 4.2, 4.3_

- [ ]* 15. Perform platform testing
  - [ ]* 15.1 Test on Android
    - Build APK using buildozer
    - Test on Android emulator (API 33)
    - Test on physical Android device
    - Verify notifications work correctly
    - Test different screen sizes
    - _Requirements: 8.2, 8.3, 8.4, 8.5_
  
  - [ ]* 15.2 Test on iOS
    - Build IPA using buildozer (requires macOS)
    - Test on iOS simulator
    - Test on physical iOS device
    - Verify notification permissions flow
    - _Requirements: 8.1, 8.3, 8.4, 8.5_

- [ ]* 16. Performance optimization
  - Profile app launch time (target < 2 seconds)
  - Optimize database queries for large datasets (100+ projects)
  - Test graph rendering performance with 100+ data points
  - Monitor memory usage during extended use
  - _Requirements: 1.3_
