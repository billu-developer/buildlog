"""
Notification system for BuildLog
Works on desktop and Android
"""
from kivy.clock import Clock
from core.database import get_setting, set_setting, DEFAULT_REMINDER_MINUTES

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    notification = None
    PLYER_AVAILABLE = False
    print("⚠ Plyer not available - notifications will print to console")

def send_local_notification(title, message):
    """Send a notification"""
    if PLYER_AVAILABLE and notification:
        try:
            notification.notify(
                title=title,
                message=message,
                app_name="BuildLog",
                timeout=10
            )
            print(f"✓ Notification sent: {title} - {message}")
            return True
        except Exception as e:
            print(f"✗ Notification failed: {e}")
    else:
        print(f"[NOTIFICATION] {title}: {message}")
    return False

class ReminderScheduler:
    """Schedule periodic reminders"""
    
    def __init__(self):
        self.event = None
        self.interval_minutes = int(get_setting("reminder_minutes", DEFAULT_REMINDER_MINUTES))
        self.is_running = False
    
    def start(self):
        """Start the reminder scheduler"""
        self.stop()  # Stop any existing schedule
        
        seconds = self.interval_minutes * 60
        self.event = Clock.schedule_interval(self._send_reminder, seconds)
        self.is_running = True
        print(f"✓ Reminders started: every {self.interval_minutes} minutes")
    
    def stop(self):
        """Stop the reminder scheduler"""
        if self.event:
            try:
                Clock.unschedule(self.event)
            except:
                pass
            self.event = None
        self.is_running = False
        print("✓ Reminders stopped")
    
    def _send_reminder(self, dt):
        """Send a reminder notification"""
        send_local_notification(
            "BuildLog Reminder",
            "Time to update your projects! 🚀"
        )
        return True  # Keep scheduling
    
    def set_interval_minutes(self, minutes):
        """Change the reminder interval"""
        self.interval_minutes = minutes
        set_setting("reminder_minutes", str(minutes))
        if self.is_running:
            self.start()  # Restart with new interval
        print(f"✓ Reminder interval set to {minutes} minutes")
