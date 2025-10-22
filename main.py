"""
BuildLog - Beautiful Orange Theme
Complete working version with all buttons functional
"""
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window

# Import database and notification systems
from core.database import init_db
from core.notifications import ReminderScheduler


class BuildLogApp(MDApp):
    def build(self):
        # Set the gorgeous orange theme
        self.theme_cls.primary_palette = "DeepOrange"
        self.theme_cls.primary_hue = "400"
        self.theme_cls.accent_palette = "Amber"
        self.theme_cls.accent_hue = "300"
        self.theme_cls.theme_style = "Light"
        
        self.title = "BuildLog"
        self.reminder = ReminderScheduler()
        
        # Initialize database
        init_db()
        
        # Load UI
        return Builder.load_file('ui/buildlog.kv')
    
    def on_start(self):
        """Start reminders and request permissions"""
        self.reminder.start()
        
        try:
            from android.permissions import request_permissions, Permission
            request_permissions([
                Permission.POST_NOTIFICATIONS,
                Permission.VIBRATE
            ])
        except:
            pass
    
    def on_stop(self):
        """Clean shutdown"""
        self.reminder.stop()


if __name__ == "__main__":
    # Desktop testing window
    Window.size = (360, 760)
    BuildLogApp().run()
