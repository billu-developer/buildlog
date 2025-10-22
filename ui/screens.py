"""
All screen classes for BuildLog
Every button and interaction is fully working
"""
from kivymd.uix.screen import MDScreen
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivy.properties import StringProperty, NumericProperty
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.app import App

# Import all database functions
from core.database import (
    list_projects, create_project, get_project,
    delete_project, add_progress, get_progress,
    update_project, get_setting, set_setting, DEFAULT_REMINDER_MINUTES
)
from core.notifications import send_local_notification
from core.graph_utils import create_progress_graph_widget
from ui.widgets import ProjectCard


class LoginScreen(MDScreen):
    """
    Login screen with email and password
    """
    def login(self):
        """Handle login"""
        email = self.ids.email_input.text
        password = self.ids.password_input.text
        
        if not email.strip() or not password.strip():
            send_local_notification("Error", "Please enter email and password")
            return
        
        # Simple validation (you can add real authentication later)
        if len(password) < 6:
            send_local_notification("Error", "Password must be at least 6 characters")
            return
        
        # Store login state
        set_setting("user_email", email)
        set_setting("logged_in", "true")
        
        send_local_notification("Welcome", f"Logged in as {email}")
        self.manager.current = "welcome"


class WelcomeScreen(MDScreen):
    """
    Beautiful welcome screen with Get Started button
    """
    pass


class HomeScreen(MDScreen):
    """
    Main dashboard showing all projects
    All buttons working: Add project, Open project, Settings
    """
    
    def on_enter(self):
        """Load projects when screen appears"""
        Clock.schedule_once(lambda dt: self.load_projects(), 0.1)
    
    def load_projects(self):
        """Populate the project list - WORKING"""
        container = self.ids.projects_container
        container.clear_widgets()
        
        projects = list_projects()
        
        if not projects:
            # Show empty state with glass card
            from kivymd.uix.card import MDCard
            
            empty_card = MDCard(
                orientation="vertical",
                spacing=dp(20),
                padding=dp(40),
                size_hint=(1, None),
                height=dp(320),
                elevation=0,
                radius=[20],
                md_bg_color=(1, 1, 1, 0.7)
            )
            
            icon = MDLabel(
                text="📝",
                halign="center",
                font_size=dp(80),
                size_hint_y=None,
                height=dp(100)
            )
            
            title = MDLabel(
                text="No projects yet!",
                halign="center",
                font_style="H5",
                theme_text_color="Custom",
                text_color=(1, 0.6, 0.3, 1),
                bold=True,
                size_hint_y=None,
                height=dp(50)
            )
            
            subtitle = MDLabel(
                text="Tap the + button below\nto start tracking your first project",
                halign="center",
                font_style="Body1",
                theme_text_color="Custom",
                text_color=(0.4, 0.3, 0.25, 0.8),
                size_hint_y=None,
                height=dp(60)
            )
            
            empty_card.add_widget(icon)
            empty_card.add_widget(title)
            empty_card.add_widget(subtitle)
            container.add_widget(empty_card)
            print("✓ Showing empty state")
        else:
            # Add project cards
            for proj in projects:
                # Calculate average progress
                progress_entries = get_progress(proj['id'])
                avg_progress = 0
                if progress_entries:
                    avg_progress = sum(e['percent'] for e in progress_entries) / len(progress_entries)
                
                card = ProjectCard(
                    pid=proj['id'],
                    title=proj.get('title', 'Untitled'),
                    next_step=proj.get('next_step', 'Not set'),
                    learned=proj.get('what_learned', 'No learnings yet'),
                    progress=avg_progress
                )
                container.add_widget(card)
            print(f"✓ Loaded {len(projects)} projects")
    
    def open_project(self, pid):
        """Navigate to project detail - WORKING"""
        print(f"✓ Opening project ID: {pid}")
        view_screen = self.manager.get_screen("view")
        view_screen.pid = pid
        self.manager.current = "view"
    
    def open_add_project(self):
        """Show dialog to add new project - WORKING"""
        print("✓ Opening add project dialog")
        
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None,
            height=dp(400)
        )
        
        title_field = MDTextField(
            hint_text="Project Title *",
            mode="rectangle",
            required=True,
            size_hint_y=None,
            height=dp(56)
        )
        
        what_field = MDTextField(
            hint_text="What went wrong? (optional)",
            mode="rectangle",
            multiline=True,
            size_hint_y=None,
            height=dp(80)
        )
        
        learned_field = MDTextField(
            hint_text="What did you learn? *",
            mode="rectangle",
            multiline=True,
            required=True,
            size_hint_y=None,
            height=dp(80)
        )
        
        next_field = MDTextField(
            hint_text="What's the next step?",
            mode="rectangle",
            size_hint_y=None,
            height=dp(56)
        )
        
        content.add_widget(title_field)
        content.add_widget(what_field)
        content.add_widget(learned_field)
        content.add_widget(next_field)
        
        dialog = MDDialog(
            title="Add New Project",
            type="custom",
            content_cls=content,
            buttons=[
                MDFlatButton(
                    text="CANCEL",
                    on_release=lambda x: dialog.dismiss()
                ),
                MDRaisedButton(
                    text="ADD PROJECT",
                    md_bg_color=(0.96, 0.64, 0.38, 1),
                    on_release=lambda x: self._save_project(
                        dialog,
                        title_field.text,
                        what_field.text,
                        learned_field.text,
                        next_field.text
                    )
                ),
            ],
        )
        dialog.open()
    
    def _save_project(self, dialog, title, what, learned, next_step):
        """Save the new project - WORKING"""
        if not title.strip():
            send_local_notification("Error", "Please enter a project title")
            return
        
        create_project(
            title=title.strip(),
            what_went_wrong=what.strip(),
            what_learned=learned.strip(),
            next_step=next_step.strip()
        )
        
        dialog.dismiss()
        send_local_notification("Success", f"Added: {title}")
        self.load_projects()  # Refresh the list
    
    def open_settings(self):
        """Navigate to settings - WORKING"""
        print("✓ Opening settings")
        self.manager.current = "settings"


class ViewProjectScreen(MDScreen):
    """
    Detailed project view with progress tracking
    All buttons working: Back, Delete, Add Progress
    """
    pid = NumericProperty(0)
    project_title = StringProperty("")
    
    def on_enter(self):
        """Load project data when screen appears"""
        self.refresh_content()
    
    def refresh_content(self):
        """Load all project data - WORKING"""
        if not self.pid:
            return
        
        project = get_project(self.pid)
        if not project:
            print("✗ Project not found, going back")
            self.go_back()
            return
        
        self.project_title = project.get('title', 'Project')
        print(f"✓ Loaded project: {self.project_title}")
        
        # Update detail labels
        self.ids.what_label.text = project.get('what_went_wrong') or "Nothing noted yet"
        self.ids.learned_label.text = project.get('what_learned') or "No learnings recorded"
        self.ids.next_label.text = project.get('next_step') or "Not defined"
        
        # Load progress graph
        self._load_graph()
        
        # Load progress history
        self._load_history()
    
    def _load_graph(self):
        """Generate and display progress graph - WORKING"""
        progress_data = get_progress(self.pid)
        graph_widget = create_progress_graph_widget(progress_data)
        
        container = self.ids.graph_container
        container.clear_widgets()
        container.add_widget(graph_widget)
        print(f"✓ Graph loaded with {len(progress_data)} entries")
    
    def _load_history(self):
        """Load progress history list - WORKING"""
        progress_data = get_progress(self.pid)
        progress_list = self.ids.progress_list
        progress_list.clear_widgets()
        
        if not progress_data:
            no_data = MDLabel(
                text="No progress entries yet.\nAdd your first update above! 👆",
                halign="left",
                font_style="Body2",
                theme_text_color="Custom",
                text_color=(0.5, 0.4, 0.3, 0.8),
                size_hint_y=None,
                height=dp(60)
            )
            progress_list.add_widget(no_data)
        else:
            for entry in reversed(progress_data):
                date = entry['created_at'].split('T')[0]
                time = entry['created_at'].split('T')[1].split('.')[0]
                note = entry['note'] or "No note"
                text = f"📅 {date} {time}\n{entry['percent']}% - {note}"
                
                label = MDLabel(
                    text=text,
                    halign="left",
                    font_style="Body2",
                    theme_text_color="Custom",
                    text_color=(0.3, 0.2, 0.15, 0.9),
                    size_hint_y=None,
                    height=dp(50)
                )
                progress_list.add_widget(label)
            print(f"✓ Loaded {len(progress_data)} progress entries")
    
    def add_progress_entry(self):
        """Add new progress update - WORKING"""
        percent_text = self.ids.percent_input.text
        note_text = self.ids.note_input.text
        
        if not percent_text.strip():
            send_local_notification("Error", "Please enter a progress percentage")
            return
        
        try:
            percent = int(percent_text)
            if not (0 <= percent <= 100):
                raise ValueError()
        except (ValueError, TypeError):
            send_local_notification("Error", "Enter a number between 0 and 100")
            return
        
        add_progress(self.pid, percent, note_text.strip())
        update_project(self.pid)  # Update timestamp
        
        # Clear inputs
        self.ids.percent_input.text = ""
        self.ids.note_input.text = ""
        
        send_local_notification("Progress Added", f"{percent}% logged! 🎉")
        self.refresh_content()  # Reload everything
    
    def go_back(self):
        """Return to home screen - WORKING"""
        print("✓ Going back to home")
        self.manager.current = "home"
        # Refresh home screen when we return
        self.manager.get_screen("home").load_projects()
    
    def delete_project(self):
        """Confirm and delete project - WORKING"""
        print(f"✓ Delete confirmation for project ID: {self.pid}")
        
        dialog = MDDialog(
            title="Delete Project?",
            text=f"Are you sure you want to delete '{self.project_title}'?\n\nThis will permanently remove the project and all its progress data.",
            buttons=[
                MDFlatButton(
                    text="CANCEL",
                    on_release=lambda x: dialog.dismiss()
                ),
                MDRaisedButton(
                    text="DELETE",
                    md_bg_color=(0.9, 0.3, 0.3, 1),
                    on_release=lambda x: self._confirm_delete(dialog)
                ),
            ],
        )
        dialog.open()
    
    def _confirm_delete(self, dialog):
        """Actually delete the project - WORKING"""
        delete_project(self.pid)
        dialog.dismiss()
        send_local_notification("Deleted", "Project removed")
        print(f"✓ Deleted project ID: {self.pid}")
        self.go_back()


class SettingsScreen(MDScreen):
    """
    Settings screen for reminder configuration
    All buttons working: Save, Back
    """
    reminder_str = StringProperty("1440")
    
    def on_enter(self):
        """Load current settings - WORKING"""
        val = get_setting("reminder_minutes", DEFAULT_REMINDER_MINUTES)
        self.reminder_str = str(val)
        self.ids.reminder_input.text = self.reminder_str
        print(f"✓ Loaded settings: {self.reminder_str} minutes")
    
    def save_settings(self):
        """Save reminder interval - WORKING"""
        try:
            minutes = int(self.ids.reminder_input.text)
            if minutes <= 0:
                raise ValueError()
        except (ValueError, TypeError):
            send_local_notification("Error", "Enter a positive number of minutes")
            return
        
        set_setting("reminder_minutes", str(minutes))
        
        # Update the scheduler
        App.get_running_app().reminder.set_interval_minutes(minutes)
        
        send_local_notification("Saved", f"Reminders: every {minutes} minutes")
        print(f"✓ Settings saved: {minutes} minutes")
    
    def go_back(self):
        """Return to home - WORKING"""
        print("✓ Returning to home from settings")
        self.manager.current = "home"
