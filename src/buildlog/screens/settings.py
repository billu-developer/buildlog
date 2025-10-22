"""
Settings screen for BuildLog - Enhanced Award-Winning Version.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
import json


class SettingsScreen:
    def __init__(self, app):
        self.app = app

    def build(self):
        """Build the enhanced settings screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Stylish header
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#6366F1'))
        
        back_btn = toga.Button(
            '← Dashboard',
            on_press=lambda widget: self.app.show_dashboard(),
            style=Pack(margin=5, background_color='#4F46E5', color='white')
        )
        header_box.add(back_btn)
        
        header = toga.Label(
            '⚙️ Settings',
            style=Pack(margin=10, font_size=22, font_weight='bold', color='white')
        )
        subtitle = toga.Label(
            'Customize your BuildLog experience',
            style=Pack(margin=5, font_size=12, color='#E0E7FF')
        )
        header_box.add(header)
        header_box.add(subtitle)
        main_box.add(header_box)
        
        # Content area
        content_box = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        # Notifications section
        notif_section = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#F3F4F6'))
        
        notif_header = toga.Label(
            '🔔 Notifications',
            style=Pack(margin=10, font_size=16, font_weight='bold', color='#6366F1')
        )
        notif_section.add(notif_header)
        
        # Get current settings
        notif_settings = self.get_notification_settings()
        
        # Enable notifications switch
        notif_box = toga.Box(style=Pack(direction=ROW, margin=5))
        notif_label = toga.Label(
            'Enable Notifications',
            style=Pack(margin=5, flex=1, font_size=13)
        )
        notif_switch = toga.Switch(
            'Enabled',
            value=notif_settings['enabled'],
            on_change=self.toggle_notifications,
            style=Pack(margin=5)
        )
        notif_box.add(notif_label)
        notif_box.add(notif_switch)
        notif_section.add(notif_box)
        
        notif_desc = toga.Label(
            'Receive reminders to update your projects',
            style=Pack(margin=5, font_size=10, font_style='italic', color='#6B7280')
        )
        notif_section.add(notif_desc)
        
        # Frequency selection
        freq_label = toga.Label(
            f"⏰ Reminder Frequency: Every {notif_settings['frequency']} days",
            style=Pack(margin=10, font_size=13, font_weight='bold')
        )
        notif_section.add(freq_label)
        
        freq_buttons_box = toga.Box(style=Pack(direction=ROW, margin=5))
        for days in [1, 3, 7, 14]:
            btn = toga.Button(
                f'{days} days',
                on_press=lambda widget, d=days: self.set_frequency(d),
                style=Pack(margin=3, flex=1)
            )
            freq_buttons_box.add(btn)
        notif_section.add(freq_buttons_box)
        
        # Add notification section to content
        content_box.add(notif_section)
        
        # About section
        about_section = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#EEF2FF'))
        
        about_header = toga.Label(
            '📱 About BuildLog',
            style=Pack(margin=10, font_size=16, font_weight='bold', color='#6366F1')
        )
        about_section.add(about_header)
        
        app_name = toga.Label(
            'BuildLog',
            style=Pack(margin=5, font_size=18, font_weight='bold')
        )
        tagline = toga.Label(
            'Celebrating the Process of Creation',
            style=Pack(margin=3)
        )
        version = toga.Label(
            'Version 1.0.0',
            style=Pack(margin=3, font_size=10)
        )
        
        about_section.add(app_name)
        about_section.add(tagline)
        about_section.add(version)
        
        description = toga.Label(
            'BuildLog helps you track your creative journey by documenting '
            'both successes and setbacks. Every entry is a step forward in '
            'your learning process.',
            style=Pack(margin=10)
        )
        about_section.add(description)
        content_box.add(about_section)
        
        # Tips section
        tips_section = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        tips_header = toga.Label(
            '💡 Tips & Tricks',
            style=Pack(margin=10, font_size=16, font_weight='bold', color='#6366F1')
        )
        tips_section.add(tips_header)
        
        tips = [
            '💡 Be honest about what went wrong - that\'s where the real learning happens!',
            '🎯 Make your "Next Steps" specific and actionable for better results.',
            '📈 Review your entries regularly to see how far you\'ve come!'
        ]
        
        for tip in tips:
            tip_label = toga.Label(
                tip,
                style=Pack(margin=5)
            )
            tips_section.add(tip_label)
        
        content_box.add(tips_section)
        
        # Add content to main box
        main_box.add(content_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    def get_notification_settings(self):
        """Get notification settings from database."""
        settings_json = self.app.db.get_setting('notifications', '{}')
        try:
            settings = json.loads(settings_json)
        except:
            settings = {}
        
        return {
            'enabled': settings.get('enabled', True),
            'frequency': settings.get('frequency', 3),
            'quiet_hours_start': settings.get('quiet_hours_start', 22),
            'quiet_hours_end': settings.get('quiet_hours_end', 8)
        }

    def save_notification_settings(self, settings):
        """Save notification settings to database."""
        settings_json = json.dumps(settings)
        self.app.db.set_setting('notifications', settings_json)

    def toggle_notifications(self, widget):
        """Toggle notifications on/off."""
        settings = self.get_notification_settings()
        settings['enabled'] = widget.value
        self.save_notification_settings(settings)

    def set_frequency(self, days):
        """Set notification frequency."""
        settings = self.get_notification_settings()
        settings['frequency'] = days
        self.save_notification_settings(settings)
        
        # Refresh the screen
        self.app.show_settings()
