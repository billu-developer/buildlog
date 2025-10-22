"""
Project detail screen for BuildLog - Enhanced Award-Winning Version.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from datetime import datetime


class ProjectDetailScreen:
    def __init__(self, app, project_id):
        self.app = app
        self.project_id = project_id
        self.entries_box = None

    def build(self):
        """Build the enhanced project detail screen."""
        project = self.app.db.get_project(self.project_id)
        
        if not project:
            error_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
            error_icon = toga.Label('❌', style=Pack(margin=10, font_size=48))
            error_label = toga.Label(
                'Project not found',
                style=Pack(margin=10, font_size=16, font_weight='bold')
            )
            back_btn = toga.Button(
                '← Back to Projects',
                on_press=lambda widget: self.app.show_project_list(),
                style=Pack(margin=10, background_color='#6366F1')
            )
            error_box.add(error_icon)
            error_box.add(error_label)
            error_box.add(back_btn)
            return error_box
        
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Stylish header with project info
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#6366F1'))
        
        back_btn = toga.Button(
            '← Projects',
            on_press=lambda widget: self.app.show_project_list(),
            style=Pack(margin=5, background_color='#4F46E5', color='white')
        )
        header_box.add(back_btn)
        
        title_label = toga.Label(
            f'📌 {project["title"]}',
            style=Pack(margin=10, font_size=22, font_weight='bold', color='white')
        )
        header_box.add(title_label)
        
        # Project stats
        stats_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        entry_count_label = toga.Label(
            f'📝 {project["entry_count"]} entries',
            style=Pack(margin=5, font_size=13, color='#E0E7FF')
        )
        
        created_date = datetime.fromtimestamp(project['created_at']).strftime('%b %d, %Y')
        created_label = toga.Label(
            f'🗓️ Created: {created_date}',
            style=Pack(margin=5, font_size=13, color='#E0E7FF')
        )
        
        stats_box.add(entry_count_label)
        stats_box.add(created_label)
        header_box.add(stats_box)
        
        main_box.add(header_box)
        
        # Content area
        content_box = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        # Quick actions with icons
        actions_label = toga.Label(
            '⚡ Quick Actions',
            style=Pack(margin=10, font_size=16, font_weight='bold')
        )
        content_box.add(actions_label)
        
        actions_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        add_entry_btn = toga.Button(
            '✨ Add New Entry',
            on_press=lambda widget: self.app.show_entry_form(self.project_id),
            style=Pack(margin=5, flex=1, background_color='#10B981', color='white')
        )
        edit_btn = toga.Button(
            '✏️ Edit',
            on_press=self.edit_project_dialog,
            style=Pack(margin=5, background_color='#F59E0B')
        )
        delete_btn = toga.Button(
            '🗑️ Delete',
            on_press=self.delete_project_dialog,
            style=Pack(margin=5, background_color='#EF4444')
        )
        
        actions_box.add(add_entry_btn)
        actions_box.add(edit_btn)
        actions_box.add(delete_btn)
        content_box.add(actions_box)
        
        # Divider
        divider = toga.Label(
            '─' * 50,
            style=Pack(margin=10)
        )
        content_box.add(divider)
        
        # Entries section with enhanced header
        entries_header_box = toga.Box(style=Pack(direction=ROW, margin=5))
        entries_label = toga.Label(
            '📚 Project Entries',
            style=Pack(margin=5, font_size=18, font_weight='bold', flex=1)
        )
        entries_count = toga.Label(
            f'Total: {project["entry_count"]}',
            style=Pack(margin=5, font_size=12, color='#6B7280')
        )
        entries_header_box.add(entries_label)
        entries_header_box.add(entries_count)
        content_box.add(entries_header_box)
        
        # Motivational tip
        if project['entry_count'] == 0:
            tip_box = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#FEF3C7'))
            tip_label = toga.Label(
                '💡 Tip: Start by documenting what you learned today!',
                style=Pack(margin=5, font_size=12, color='#92400E')
            )
            tip_box.add(tip_label)
            content_box.add(tip_box)
        
        self.entries_box = toga.Box(style=Pack(direction=COLUMN, margin=5))
        self.load_entries()
        content_box.add(self.entries_box)
        
        main_box.add(content_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    def load_entries(self):
        """Load and display entries with enhanced cards."""
        self.entries_box.clear()
        
        entries = self.app.db.get_entries_by_project(self.project_id)
        
        if not entries:
            # Enhanced empty state
            empty_box = toga.Box(style=Pack(direction=COLUMN, margin=30, alignment='center'))
            empty_icon = toga.Label(
                '📝',
                style=Pack(margin=10, font_size=48)
            )
            empty_title = toga.Label(
                'No Entries Yet',
                style=Pack(margin=5, font_size=16, font_weight='bold')
            )
            empty_msg = toga.Label(
                'Start documenting your journey!\nReflect on what you learned, challenges faced, and next steps.',
                style=Pack(margin=10, font_size=12)
            )
            empty_box.add(empty_icon)
            empty_box.add(empty_title)
            empty_box.add(empty_msg)
            self.entries_box.add(empty_box)
        else:
            for idx, entry in enumerate(entries):
                entry_card = self.create_enhanced_entry_card(entry, idx)
                self.entries_box.add(entry_card)

    def create_enhanced_entry_card(self, entry, index):
        """Create an enhanced entry card with better visuals."""
        card_box = toga.Box(style=Pack(direction=COLUMN, margin=12, background_color='#F9FAFB'))
        
        # Card header with entry number and date
        header_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        entry_number = toga.Label(
            f'Entry #{len(self.app.db.get_entries_by_project(self.project_id)) - index}',
            style=Pack(margin=3, font_weight='bold', color='#6366F1')
        )
        
        date_str = datetime.fromtimestamp(entry['created_at']).strftime('%b %d, %Y at %H:%M')
        date_label = toga.Label(
            f'🕒 {date_str}',
            style=Pack(margin=3, font_size=10, color='#6B7280', flex=1)
        )
        
        header_box.add(entry_number)
        header_box.add(date_label)
        card_box.add(header_box)
        
        # Content sections with icons and colors
        if entry['what_went_wrong']:
            wrong_box = toga.Box(style=Pack(direction=COLUMN, margin=8, background_color='#FEE2E2'))
            wrong_header = toga.Label(
                '❌ What Went Wrong',
                style=Pack(margin=3, font_size=11, font_weight='bold', color='#991B1B')
            )
            wrong_content = toga.Label(
                entry['what_went_wrong'][:150] + ('...' if len(entry['what_went_wrong']) > 150 else ''),
                style=Pack(margin=3, font_size=11, color='#7F1D1D')
            )
            wrong_box.add(wrong_header)
            wrong_box.add(wrong_content)
            card_box.add(wrong_box)
        
        if entry['what_was_learned']:
            learned_box = toga.Box(style=Pack(direction=COLUMN, margin=8, background_color='#D1FAE5'))
            learned_header = toga.Label(
                '💡 What Was Learned',
                style=Pack(margin=3, font_size=11, font_weight='bold', color='#065F46')
            )
            learned_content = toga.Label(
                entry['what_was_learned'][:150] + ('...' if len(entry['what_was_learned']) > 150 else ''),
                style=Pack(margin=3, font_size=11, color='#064E3B')
            )
            learned_box.add(learned_header)
            learned_box.add(learned_content)
            card_box.add(learned_box)
        
        if entry['next_steps']:
            steps_box = toga.Box(style=Pack(direction=COLUMN, margin=8, background_color='#DBEAFE'))
            steps_header = toga.Label(
                '🎯 Next Steps',
                style=Pack(margin=3, font_size=11, font_weight='bold', color='#1E40AF')
            )
            steps_content = toga.Label(
                entry['next_steps'][:150] + ('...' if len(entry['next_steps']) > 150 else ''),
                style=Pack(margin=3, font_size=11, color='#1E3A8A')
            )
            steps_box.add(steps_header)
            steps_box.add(steps_content)
            card_box.add(steps_box)
        
        # Action buttons
        actions_box = toga.Box(style=Pack(direction=ROW, margin=5))
        
        edit_btn = toga.Button(
            '✏️ Edit Entry',
            on_press=lambda widget, eid=entry['id']: 
                self.app.show_entry_form(self.project_id, eid),
            style=Pack(margin=3, flex=1, background_color='#EEF2FF')
        )
        
        actions_box.add(edit_btn)
        card_box.add(actions_box)
        
        # Separator
        separator = toga.Label(
            '─' * 50,
            style=Pack(margin=5, color='#E5E7EB')
        )
        card_box.add(separator)
        
        return card_box

    def edit_project_dialog(self, widget):
        """Show dialog to edit project title."""
        project = self.app.db.get_project(self.project_id)
        
        # Create edit window
        edit_window = toga.Window(title='Edit Project')
        
        edit_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Header
        title_label = toga.Label(
            '✏️ Edit Project Title',
            style=Pack(margin=10, font_size=18, font_weight='bold')
        )
        edit_box.add(title_label)
        
        # Current title
        current_label = toga.Label(
            f'Current: {project["title"]}',
            style=Pack(margin=5, font_size=12)
        )
        edit_box.add(current_label)
        
        # Input field
        title_input = toga.TextInput(
            value=project['title'],
            style=Pack(margin=10)
        )
        edit_box.add(title_input)
        
        # Error label
        error_label = toga.Label(
            '',
            style=Pack(margin=5, color='#EF4444')
        )
        edit_box.add(error_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            edit_window.close()
        
        def save_action(widget):
            new_title = title_input.value.strip()
            if not new_title:
                error_label.text = '⚠️ Title cannot be empty!'
                return
            
            try:
                self.app.db.update_project(self.project_id, new_title)
                edit_window.close()
                self.app.show_project_detail(self.project_id)
            except Exception as e:
                error_label.text = f'❌ Error: {str(e)}'
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        save_btn = toga.Button(
            '💾 Save',
            on_press=save_action,
            style=Pack(margin=5, flex=1)
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(save_btn)
        edit_box.add(buttons_box)
        
        edit_window.content = edit_box
        edit_window.show()

    def delete_project_dialog(self, widget):
        """Show confirmation dialog to delete project."""
        # Create confirmation window
        confirm_window = toga.Window(title='Delete Project')
        
        confirm_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Warning icon and title
        warning_label = toga.Label(
            '⚠️ Delete Project?',
            style=Pack(margin=10, font_size=18, font_weight='bold', color='#EF4444')
        )
        confirm_box.add(warning_label)
        
        # Warning message
        message_label = toga.Label(
            'Are you sure you want to delete this project?\n\nAll entries will be permanently removed.\nThis action cannot be undone!',
            style=Pack(margin=10, font_size=12)
        )
        confirm_box.add(message_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            confirm_window.close()
        
        def delete_action(widget):
            try:
                self.app.db.delete_project(self.project_id)
                confirm_window.close()
                self.app.show_project_list()
            except Exception as e:
                # Show error in the window
                error_label = toga.Label(
                    f'❌ Error: {str(e)}',
                    style=Pack(margin=5, color='#EF4444')
                )
                confirm_box.add(error_label)
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        delete_btn = toga.Button(
            '🗑️ Delete Forever',
            on_press=delete_action,
            style=Pack(margin=5, flex=1, background_color='#EF4444', color='white')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(delete_btn)
        confirm_box.add(buttons_box)
        
        confirm_window.content = confirm_box
        confirm_window.show()
