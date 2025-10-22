"""
Project list screen for BuildLog - Enhanced Award-Winning Version.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from datetime import datetime


class ProjectListScreen:
    def __init__(self, app):
        self.app = app
        self.search_input = None
        self.projects_box = None

    def build(self):
        """Build the enhanced project list screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Stylish header section with gradient-like effect
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#6366F1'))
        
        back_btn = toga.Button(
            '← Dashboard',
            on_press=lambda widget: self.app.show_dashboard(),
            style=Pack(margin=5, background_color='#4F46E5', color='white')
        )
        header_box.add(back_btn)
        
        header = toga.Label(
            '📂 My Projects',
            style=Pack(margin=10, font_size=24, font_weight='bold', color='white')
        )
        subtitle = toga.Label(
            'Manage and track all your creative projects',
            style=Pack(margin=5, font_size=12, color='#E0E7FF')
        )
        header_box.add(header)
        header_box.add(subtitle)
        main_box.add(header_box)
        
        # Content area
        content_box = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        # Enhanced search bar with icon
        search_container = toga.Box(style=Pack(direction=COLUMN, margin=10))
        search_label = toga.Label(
            '🔍 Search Projects',
            style=Pack(margin=5, font_weight='bold')
        )
        self.search_input = toga.TextInput(
            placeholder='Type to search by project name...',
            on_change=self.on_search,
            style=Pack(flex=1, margin=5)
        )
        search_container.add(search_label)
        search_container.add(self.search_input)
        content_box.add(search_container)
        
        # Stats summary
        projects = self.app.db.get_all_projects()
        total_entries = sum(p['entry_count'] for p in projects)
        
        stats_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        total_label = toga.Label(
            f'📊 Total: {len(projects)} projects',
            style=Pack(margin=5, flex=1, font_size=11)
        )
        entries_label = toga.Label(
            f'📝 {total_entries} total entries',
            style=Pack(margin=5, flex=1, font_size=11)
        )
        
        stats_box.add(total_label)
        stats_box.add(entries_label)
        content_box.add(stats_box)
        
        # Create project button - more prominent
        create_btn = toga.Button(
            '✨ Create New Project',
            on_press=self.create_project_dialog,
            style=Pack(margin=10, background_color='#10B981', color='white')
        )
        content_box.add(create_btn)
        
        # Divider
        divider = toga.Label(
            '─' * 50,
            style=Pack(margin=5)
        )
        content_box.add(divider)
        
        # Projects list with enhanced cards
        self.projects_box = toga.Box(style=Pack(direction=COLUMN, margin=5))
        self.load_projects()
        content_box.add(self.projects_box)
        
        main_box.add(content_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    def load_projects(self, search_query=None):
        """Load and display projects with enhanced cards."""
        self.projects_box.clear()
        
        if search_query:
            projects = self.app.db.search_projects(search_query)
        else:
            projects = self.app.db.get_all_projects()
        
        if not projects:
            # Enhanced empty state
            empty_box = toga.Box(style=Pack(direction=COLUMN, margin=30, alignment='center'))
            empty_icon = toga.Label(
                '📁',
                style=Pack(margin=10, font_size=48)
            )
            empty_title = toga.Label(
                'No Projects Yet',
                style=Pack(margin=5, font_size=18, font_weight='bold')
            )
            empty_msg = toga.Label(
                'Start your creative journey by creating your first project!\nEvery great achievement starts with a single step.',
                style=Pack(margin=10, font_size=12)
            )
            empty_box.add(empty_icon)
            empty_box.add(empty_title)
            empty_box.add(empty_msg)
            self.projects_box.add(empty_box)
        else:
            # Sort projects by update time
            projects.sort(key=lambda p: p['updated_at'], reverse=True)
            
            for idx, project in enumerate(projects):
                project_card = self.create_enhanced_project_card(project, idx)
                self.projects_box.add(project_card)

    def create_enhanced_project_card(self, project, index):
        """Create an enhanced project card with better visuals."""
        # Card container with border effect
        card_box = toga.Box(style=Pack(direction=COLUMN, margin=12))
        
        # Card header with project number
        header_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        number_label = toga.Label(
            f'#{index + 1}',
            style=Pack(margin=5, font_weight='bold', color='#6366F1')
        )
        title_label = toga.Label(
            f'📌 {project["title"]}',
            style=Pack(margin=5, flex=1, font_size=14, font_weight='bold')
        )
        
        header_box.add(number_label)
        header_box.add(title_label)
        card_box.add(header_box)
        
        # Project metadata
        meta_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        date_str = datetime.fromtimestamp(project['updated_at']).strftime('%b %d, %Y')
        entries_badge = toga.Label(
            f'📝 {project["entry_count"]} entries',
            style=Pack(margin=3, font_size=11, color='#059669')
        )
        date_label = toga.Label(
            f'🕒 Updated: {date_str}',
            style=Pack(margin=3, font_size=11, color='#6B7280')
        )
        
        meta_box.add(entries_badge)
        meta_box.add(date_label)
        card_box.add(meta_box)
        
        # Progress indicator
        if project['entry_count'] > 0:
            progress_text = '🔥 Active' if project['entry_count'] >= 5 else '🌱 Growing'
            progress_label = toga.Label(
                progress_text,
                style=Pack(margin=5, font_size=10, color='#F59E0B')
            )
            card_box.add(progress_label)
        
        # Action button
        view_btn = toga.Button(
            '👁️ View Project →',
            on_press=lambda widget, pid=project['id']: 
                self.app.show_project_detail(pid),
            style=Pack(margin=5, background_color='#EEF2FF')
        )
        card_box.add(view_btn)
        
        # Separator
        separator = toga.Label(
            '─' * 50,
            style=Pack(margin=5, color='#E5E7EB')
        )
        card_box.add(separator)
        
        return card_box

    def on_search(self, widget):
        """Handle search input changes with instant feedback."""
        query = widget.value.strip()
        self.load_projects(query if query else None)

    def create_project_dialog(self, widget):
        """Show dialog to create a new project with input field."""
        # Create a new window for project creation
        dialog_window = toga.Window(title='Create New Project')
        
        dialog_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Header
        title_label = toga.Label(
            '✨ Create New Project',
            style=Pack(margin=10, font_size=18, font_weight='bold')
        )
        dialog_box.add(title_label)
        
        # Hint
        hint_label = toga.Label(
            'Give your project a meaningful name that inspires you!',
            style=Pack(margin=5, font_size=11)
        )
        dialog_box.add(hint_label)
        
        # Input field
        title_input = toga.TextInput(
            placeholder='e.g., My Awesome App, Learning Python, etc.',
            style=Pack(margin=10)
        )
        dialog_box.add(title_input)
        
        # Error message label (initially hidden)
        error_label = toga.Label(
            '',
            style=Pack(margin=5, color='#EF4444')
        )
        dialog_box.add(error_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            dialog_window.close()
        
        def save_project(widget):
            title = title_input.value.strip()
            if not title:
                error_label.text = '⚠️ Please enter a project title!'
                return
            
            try:
                # Get user_id from current user or default to 1
                user_id = self.app.current_user['id'] if self.app.current_user else 1
                self.app.db.create_project(title, user_id)
                dialog_window.close()
                self.load_projects()
                # Show success message
                self.show_success_message(f'Project "{title}" created successfully!')
            except Exception as e:
                error_label.text = f'❌ Error: {str(e)}'
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        save_btn = toga.Button(
            '💾 Create Project',
            on_press=save_project,
            style=Pack(margin=5, flex=1)
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(save_btn)
        dialog_box.add(buttons_box)
        
        dialog_window.content = dialog_box
        dialog_window.show()
    
    def show_success_message(self, message):
        """Show a success message to the user."""
        # Create a temporary success box
        success_box = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#D1FAE5'))
        success_label = toga.Label(
            f'✅ {message}',
            style=Pack(margin=10, color='#065F46')
        )
        success_box.add(success_label)
        
        # Add to the top of projects box temporarily
        self.projects_box.insert(0, success_box)
