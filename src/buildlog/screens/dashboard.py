"""
Dashboard screen for BuildLog.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from datetime import datetime

# Orange theme colors
ORANGE_PRIMARY = '#FF6B35'      # Vibrant orange
ORANGE_SECONDARY = '#FF8C42'    # Light orange
ORANGE_ACCENT = '#FFA500'       # Standard orange
ORANGE_LIGHT = '#FFE5D9'        # Very light orange
ORANGE_DARK = '#D84315'         # Dark orange
TEXT_DARK = '#2C2C2C'           # Dark text
TEXT_LIGHT = '#FFFFFF'          # White text


class DashboardScreen:
    def __init__(self, app):
        self.app = app

    def build(self):
        """Build the dashboard screen."""
        # Get statistics
        stats = self.app.db.get_overall_stats()
        recent_activity = self.app.db.get_recent_activity(5)
        
        # Main container with orange background
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0, background_color=ORANGE_LIGHT))
        
        # Header section with gradient-like effect
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=20, background_color=ORANGE_PRIMARY))
        
        header = toga.Label(
            '🔥 BuildLog',
            style=Pack(margin=5, font_size=28, font_weight='bold', color=TEXT_LIGHT)
        )
        subtitle = toga.Label(
            'Celebrating the Process of Creation',
            style=Pack(margin=5, font_size=14, color=TEXT_LIGHT)
        )
        
        header_box.add(header)
        header_box.add(subtitle)
        main_box.add(header_box)
        
        # Statistics cards with orange theme
        stats_container = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        stats_title = toga.Label(
            '📊 Your Progress',
            style=Pack(margin=10, font_size=18, font_weight='bold', color=ORANGE_DARK)
        )
        stats_container.add(stats_title)
        
        stats_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        # Projects stat card
        projects_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color=ORANGE_SECONDARY))
        projects_num = toga.Label(
            str(stats['total_projects']),
            style=Pack(margin=5, font_size=32, font_weight='bold', color=TEXT_LIGHT)
        )
        projects_label = toga.Label(
            "Projects",
            style=Pack(margin=2, font_size=12, color=TEXT_LIGHT)
        )
        projects_box.add(projects_num)
        projects_box.add(projects_label)
        
        # Entries stat card
        entries_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color=ORANGE_ACCENT))
        entries_num = toga.Label(
            str(stats['total_entries']),
            style=Pack(margin=5, font_size=32, font_weight='bold', color=TEXT_LIGHT)
        )
        entries_label = toga.Label(
            "Entries",
            style=Pack(margin=2, font_size=12, color=TEXT_LIGHT)
        )
        entries_box.add(entries_num)
        entries_box.add(entries_label)
        
        # Active stat card
        active_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color=ORANGE_DARK))
        active_num = toga.Label(
            str(stats['active_projects']),
            style=Pack(margin=5, font_size=32, font_weight='bold', color=TEXT_LIGHT)
        )
        active_label = toga.Label(
            "Active",
            style=Pack(margin=2, font_size=12, color=TEXT_LIGHT)
        )
        active_box.add(active_num)
        active_box.add(active_label)
        
        stats_box.add(projects_box)
        stats_box.add(entries_box)
        stats_box.add(active_box)
        
        stats_container.add(stats_box)
        main_box.add(stats_container)
        
        # Quick Actions with orange buttons
        actions_container = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        actions_label = toga.Label(
            '⚡ Quick Actions',
            style=Pack(margin=10, font_size=18, font_weight='bold', color=ORANGE_DARK)
        )
        actions_container.add(actions_label)
        
        view_projects_btn = toga.Button(
            '📂 View All Projects',
            on_press=lambda widget: self.app.show_project_list(),
            style=Pack(margin=10, background_color=ORANGE_PRIMARY, color=TEXT_LIGHT, font_size=16)
        )
        
        account_btn = toga.Button(
            '👤 Account Center',
            on_press=lambda widget: self.app.show_account_center(),
            style=Pack(margin=10, background_color=ORANGE_ACCENT, color=TEXT_LIGHT, font_size=16)
        )
        
        settings_btn = toga.Button(
            '⚙️ Settings',
            on_press=lambda widget: self.app.show_settings(),
            style=Pack(margin=10, background_color=ORANGE_SECONDARY, color=TEXT_LIGHT, font_size=16)
        )
        
        actions_container.add(view_projects_btn)
        actions_container.add(account_btn)
        actions_container.add(settings_btn)
        main_box.add(actions_container)
        
        # Recent Activity with orange theme
        if recent_activity:
            activity_container = toga.Box(style=Pack(direction=COLUMN, margin=15))
            
            activity_label = toga.Label(
                '🕐 Recent Activity',
                style=Pack(margin=10, font_size=18, font_weight='bold', color=ORANGE_DARK)
            )
            activity_container.add(activity_label)
            
            for activity in recent_activity:
                date_str = datetime.fromtimestamp(activity['created_at']).strftime('%Y-%m-%d')
                activity_btn = toga.Button(
                    f"📝 {activity['project_title']} - {date_str}",
                    on_press=lambda widget, pid=activity['project_id']: 
                        self.app.show_project_detail(pid),
                    style=Pack(margin=8, background_color=ORANGE_LIGHT, color=TEXT_DARK, font_size=14)
                )
                activity_container.add(activity_btn)
            
            main_box.add(activity_container)
        
        # Motivational message with orange background
        motivation_box = toga.Box(style=Pack(direction=COLUMN, margin=20, background_color=ORANGE_ACCENT))
        motivation = toga.Label(
            '🚀 "Every entry is a step forward. Keep building!"',
            style=Pack(margin=10, font_size=14, font_style='italic', color=TEXT_LIGHT)
        )
        motivation_box.add(motivation)
        main_box.add(motivation_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1, background_color=ORANGE_LIGHT)
        )
        
        return scroll_container
