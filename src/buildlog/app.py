"""
Main application module for BuildLog.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from buildlog.database import DatabaseManager
from buildlog.screens.login import LoginScreen
from buildlog.screens.register import RegisterScreen
from buildlog.screens.dashboard import DashboardScreen
from buildlog.screens.project_list import ProjectListScreen
from buildlog.screens.project_detail import ProjectDetailScreen
from buildlog.screens.entry_form import EntryFormScreen
from buildlog.screens.settings import SettingsScreen
from buildlog.screens.account_center import AccountCenterScreen
from buildlog.ai_helper import AIHelper
from buildlog.email_service import EmailService


class BuildLogApp(toga.App):
    def __init__(self):
        super().__init__(
            'BuildLog',
            'com.buildlog.app',
            description='Celebrating the Process of Creation'
        )
        self.db = None
        self.current_screen = None
        self.current_user = None
        self.ai_helper = AIHelper()
        self.email_service = EmailService()

    def startup(self):
        """Initialize the application."""
        # Initialize database
        self.db = DatabaseManager()
        self.db.initialize()
        
        # Create main window
        self.main_window = toga.MainWindow(title=self.formal_name)
        
        # Show login screen
        self.show_login()
        
        self.main_window.show()
    
    def show_login(self):
        """Display the login screen."""
        self.current_screen = LoginScreen(self)
        self.main_window.content = self.current_screen.build()
    
    def show_register(self):
        """Display the register screen."""
        self.current_screen = RegisterScreen(self)
        self.main_window.content = self.current_screen.build()

    def show_dashboard(self):
        """Display the dashboard screen."""
        self.current_screen = DashboardScreen(self)
        self.main_window.content = self.current_screen.build()

    def show_project_list(self):
        """Display the project list screen."""
        self.current_screen = ProjectListScreen(self)
        self.main_window.content = self.current_screen.build()

    def show_project_detail(self, project_id):
        """Display project detail screen."""
        self.current_screen = ProjectDetailScreen(self, project_id)
        self.main_window.content = self.current_screen.build()

    def show_entry_form(self, project_id, entry_id=None):
        """Display entry form screen."""
        self.current_screen = EntryFormScreen(self, project_id, entry_id)
        self.main_window.content = self.current_screen.build()

    def show_settings(self):
        """Display settings screen."""
        self.current_screen = SettingsScreen(self)
        self.main_window.content = self.current_screen.build()
    
    def show_account_center(self):
        """Display account center screen."""
        self.current_screen = AccountCenterScreen(self)
        self.main_window.content = self.current_screen.build()


def main():
    return BuildLogApp()
