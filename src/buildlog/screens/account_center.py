"""
Account Center screen for BuildLog - Manage profile and account settings.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from datetime import datetime


class AccountCenterScreen:
    def __init__(self, app):
        self.app = app

    def build(self):
        """Build the account center screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Header with user info
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=20, background_color='#FF6B35'))
        
        # Profile icon
        profile_icon = toga.Label(
            '👤',
            style=Pack(margin=10, font_size=64)
        )
        header_box.add(profile_icon)
        
        # User info
        if self.app.current_user:
            username_label = toga.Label(
                self.app.current_user['username'],
                style=Pack(margin=5, font_size=24, font_weight='bold', color='white')
            )
            email_label = toga.Label(
                self.app.current_user['email'],
                style=Pack(margin=5, font_size=14, color='white')
            )
            
            # Member since
            created_date = datetime.fromtimestamp(self.app.current_user['created_at']).strftime('%B %d, %Y')
            member_label = toga.Label(
                f'Member since {created_date}',
                style=Pack(margin=5, font_size=12, color='#FFE5D9')
            )
            
            header_box.add(username_label)
            header_box.add(email_label)
            header_box.add(member_label)
        
        main_box.add(header_box)
        
        # Content area
        content_box = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        # Back button
        back_btn = toga.Button(
            '← Back to Dashboard',
            on_press=lambda widget: self.app.show_dashboard(),
            style=Pack(margin=5, background_color='#6366F1', color='white')
        )
        content_box.add(back_btn)
        
        # Account Statistics
        stats_section = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#F3F4F6'))
        
        stats_title = toga.Label(
            '📊 Your Statistics',
            style=Pack(margin=10, font_size=18, font_weight='bold', color='#FF6B35')
        )
        stats_section.add(stats_title)
        
        # Get user stats
        stats = self.app.db.get_overall_stats()
        
        stats_grid = toga.Box(style=Pack(direction=ROW, margin=10))
        
        # Projects stat
        projects_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color='#DBEAFE'))
        projects_num = toga.Label(
            str(stats['total_projects']),
            style=Pack(margin=5, font_size=28, font_weight='bold', color='#1E40AF')
        )
        projects_label = toga.Label(
            'Projects',
            style=Pack(margin=2, font_size=12, color='#1E3A8A')
        )
        projects_box.add(projects_num)
        projects_box.add(projects_label)
        
        # Entries stat
        entries_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color='#D1FAE5'))
        entries_num = toga.Label(
            str(stats['total_entries']),
            style=Pack(margin=5, font_size=28, font_weight='bold', color='#065F46')
        )
        entries_label = toga.Label(
            'Entries',
            style=Pack(margin=2, font_size=12, color='#064E3B')
        )
        entries_box.add(entries_num)
        entries_box.add(entries_label)
        
        # Active stat
        active_box = toga.Box(style=Pack(direction=COLUMN, margin=10, flex=1, background_color='#FEE2E2'))
        active_num = toga.Label(
            str(stats['active_projects']),
            style=Pack(margin=5, font_size=28, font_weight='bold', color='#991B1B')
        )
        active_label = toga.Label(
            'Active',
            style=Pack(margin=2, font_size=12, color='#7F1D1D')
        )
        active_box.add(active_num)
        active_box.add(active_label)
        
        stats_grid.add(projects_box)
        stats_grid.add(entries_box)
        stats_grid.add(active_box)
        
        stats_section.add(stats_grid)
        content_box.add(stats_section)
        
        # Account Management Section
        management_title = toga.Label(
            '⚙️ Account Management',
            style=Pack(margin=15, font_size=18, font_weight='bold')
        )
        content_box.add(management_title)
        
        # Edit Profile Button
        edit_profile_btn = toga.Button(
            '✏️ Edit Profile',
            on_press=self.show_edit_profile,
            style=Pack(margin=10, background_color='#6366F1', color='white')
        )
        content_box.add(edit_profile_btn)
        
        # Change Password Button
        change_password_btn = toga.Button(
            '🔒 Change Password',
            on_press=self.show_change_password,
            style=Pack(margin=10, background_color='#F59E0B', color='white')
        )
        content_box.add(change_password_btn)
        
        # Notification Settings Button
        notification_btn = toga.Button(
            '🔔 Notification Settings',
            on_press=lambda widget: self.app.show_settings(),
            style=Pack(margin=10, background_color='#8B5CF6', color='white')
        )
        content_box.add(notification_btn)
        
        # Divider
        divider = toga.Label(
            '─' * 50,
            style=Pack(margin=15)
        )
        content_box.add(divider)
        
        # Danger Zone
        danger_title = toga.Label(
            '⚠️ Danger Zone',
            style=Pack(margin=10, font_size=16, font_weight='bold', color='#EF4444')
        )
        content_box.add(danger_title)
        
        # Logout Button
        logout_btn = toga.Button(
            '🚪 Logout',
            on_press=self.handle_logout,
            style=Pack(margin=10, background_color='#EF4444', color='white')
        )
        content_box.add(logout_btn)
        
        # Delete Account Button
        delete_btn = toga.Button(
            '🗑️ Delete Account',
            on_press=self.show_delete_account,
            style=Pack(margin=10, background_color='#7F1D1D', color='white')
        )
        content_box.add(delete_btn)
        
        # App Info
        info_box = toga.Box(style=Pack(direction=COLUMN, margin=20, background_color='#FEF3C7'))
        info_label = toga.Label(
            '💡 Tip: Your data is stored locally and securely on your device.',
            style=Pack(margin=5, font_size=11, color='#92400E')
        )
        info_box.add(info_label)
        content_box.add(info_box)
        
        main_box.add(content_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    def show_edit_profile(self, widget):
        """Show edit profile dialog."""
        edit_window = toga.Window(title='Edit Profile')
        
        edit_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Header
        title = toga.Label(
            '✏️ Edit Profile',
            style=Pack(margin=10, font_size=20, font_weight='bold')
        )
        edit_box.add(title)
        
        # Username field
        username_label = toga.Label(
            '👤 Username',
            style=Pack(margin=5, font_weight='bold')
        )
        username_input = toga.TextInput(
            value=self.app.current_user['username'],
            style=Pack(margin=5)
        )
        edit_box.add(username_label)
        edit_box.add(username_input)
        
        # Email field
        email_label = toga.Label(
            '📧 Email',
            style=Pack(margin=5, font_weight='bold')
        )
        email_input = toga.TextInput(
            value=self.app.current_user['email'],
            style=Pack(margin=5)
        )
        edit_box.add(email_label)
        edit_box.add(email_input)
        
        # Message label
        message_label = toga.Label(
            '',
            style=Pack(margin=10)
        )
        edit_box.add(message_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            edit_window.close()
        
        def save_action(widget):
            new_username = username_input.value.strip()
            new_email = email_input.value.strip()
            
            if not new_username or not new_email:
                message_label.text = '⚠️ All fields are required'
                message_label.style.color = '#EF4444'
                return
            
            try:
                # Update user in database
                cursor = self.app.db.conn.cursor()
                cursor.execute(
                    "UPDATE users SET username = ?, email = ? WHERE id = ?",
                    (new_username, new_email, self.app.current_user['id'])
                )
                self.app.db.conn.commit()
                
                # Update current user
                self.app.current_user['username'] = new_username
                self.app.current_user['email'] = new_email
                
                message_label.text = '✅ Profile updated successfully!'
                message_label.style.color = '#10B981'
                
                # Refresh account center
                edit_window.close()
                self.app.show_account_center()
                
            except Exception as e:
                message_label.text = f'❌ Error: {str(e)}'
                message_label.style.color = '#EF4444'
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        save_btn = toga.Button(
            '💾 Save Changes',
            on_press=save_action,
            style=Pack(margin=5, flex=1, background_color='#10B981')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(save_btn)
        edit_box.add(buttons_box)
        
        edit_window.content = edit_box
        edit_window.show()

    def show_change_password(self, widget):
        """Show change password dialog."""
        password_window = toga.Window(title='Change Password')
        
        password_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Header
        title = toga.Label(
            '🔒 Change Password',
            style=Pack(margin=10, font_size=20, font_weight='bold')
        )
        password_box.add(title)
        
        # Current password
        current_label = toga.Label(
            'Current Password',
            style=Pack(margin=5, font_weight='bold')
        )
        current_input = toga.PasswordInput(
            placeholder='Enter current password',
            style=Pack(margin=5)
        )
        password_box.add(current_label)
        password_box.add(current_input)
        
        # New password
        new_label = toga.Label(
            'New Password',
            style=Pack(margin=5, font_weight='bold')
        )
        new_input = toga.PasswordInput(
            placeholder='Enter new password',
            style=Pack(margin=5)
        )
        password_box.add(new_label)
        password_box.add(new_input)
        
        # Confirm password
        confirm_label = toga.Label(
            'Confirm New Password',
            style=Pack(margin=5, font_weight='bold')
        )
        confirm_input = toga.PasswordInput(
            placeholder='Re-enter new password',
            style=Pack(margin=5)
        )
        password_box.add(confirm_label)
        password_box.add(confirm_input)
        
        # Message label
        message_label = toga.Label(
            '',
            style=Pack(margin=10)
        )
        password_box.add(message_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            password_window.close()
        
        def save_action(widget):
            import hashlib
            
            current = current_input.value.strip()
            new = new_input.value.strip()
            confirm = confirm_input.value.strip()
            
            if not current or not new or not confirm:
                message_label.text = '⚠️ All fields are required'
                message_label.style.color = '#EF4444'
                return
            
            # Verify current password
            hashed_current = hashlib.sha256(current.encode()).hexdigest()
            if hashed_current != self.app.current_user['password']:
                message_label.text = '❌ Current password is incorrect'
                message_label.style.color = '#EF4444'
                return
            
            if len(new) < 6:
                message_label.text = '⚠️ New password must be at least 6 characters'
                message_label.style.color = '#EF4444'
                return
            
            if new != confirm:
                message_label.text = '⚠️ New passwords do not match'
                message_label.style.color = '#EF4444'
                return
            
            try:
                # Update password
                hashed_new = hashlib.sha256(new.encode()).hexdigest()
                cursor = self.app.db.conn.cursor()
                cursor.execute(
                    "UPDATE users SET password = ? WHERE id = ?",
                    (hashed_new, self.app.current_user['id'])
                )
                self.app.db.conn.commit()
                
                message_label.text = '✅ Password changed successfully!'
                message_label.style.color = '#10B981'
                
                # Close after 2 seconds
                password_window.close()
                
            except Exception as e:
                message_label.text = f'❌ Error: {str(e)}'
                message_label.style.color = '#EF4444'
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        save_btn = toga.Button(
            '💾 Change Password',
            on_press=save_action,
            style=Pack(margin=5, flex=1, background_color='#10B981')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(save_btn)
        password_box.add(buttons_box)
        
        password_window.content = password_box
        password_window.show()

    def handle_logout(self, widget):
        """Handle logout."""
        # Show confirmation
        confirm_window = toga.Window(title='Logout')
        
        confirm_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Icon and message
        icon = toga.Label(
            '🚪',
            style=Pack(margin=10, font_size=48)
        )
        confirm_box.add(icon)
        
        title = toga.Label(
            'Logout Confirmation',
            style=Pack(margin=10, font_size=18, font_weight='bold')
        )
        confirm_box.add(title)
        
        message = toga.Label(
            'Are you sure you want to logout?\n\nYour data will be saved and you can login again anytime.',
            style=Pack(margin=10, font_size=13)
        )
        confirm_box.add(message)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            confirm_window.close()
        
        def logout_action(widget):
            # Clear current user
            self.app.current_user = None
            
            # Close window
            confirm_window.close()
            
            # Go to login screen
            self.app.show_login()
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1)
        )
        
        logout_btn = toga.Button(
            '🚪 Logout',
            on_press=logout_action,
            style=Pack(margin=5, flex=1, background_color='#EF4444', color='white')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(logout_btn)
        confirm_box.add(buttons_box)
        
        confirm_window.content = confirm_box
        confirm_window.show()

    def show_delete_account(self, widget):
        """Show delete account confirmation."""
        delete_window = toga.Window(title='Delete Account')
        
        delete_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Warning icon
        icon = toga.Label(
            '⚠️',
            style=Pack(margin=10, font_size=64)
        )
        delete_box.add(icon)
        
        # Title
        title = toga.Label(
            'Delete Account Permanently?',
            style=Pack(margin=10, font_size=20, font_weight='bold', color='#EF4444')
        )
        delete_box.add(title)
        
        # Warning message
        warning = toga.Label(
            'This action CANNOT be undone!\n\nDeleting your account will:\n• Remove all your projects\n• Delete all your entries\n• Erase your account data\n\nAre you absolutely sure?',
            style=Pack(margin=15, font_size=13)
        )
        delete_box.add(warning)
        
        # Confirmation input
        confirm_label = toga.Label(
            'Type "DELETE" to confirm:',
            style=Pack(margin=5, font_weight='bold')
        )
        delete_box.add(confirm_label)
        
        confirm_input = toga.TextInput(
            placeholder='Type DELETE here',
            style=Pack(margin=5)
        )
        delete_box.add(confirm_input)
        
        # Message label
        message_label = toga.Label(
            '',
            style=Pack(margin=10)
        )
        delete_box.add(message_label)
        
        # Buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        def cancel_action(widget):
            delete_window.close()
        
        def delete_action(widget):
            if confirm_input.value.strip() != 'DELETE':
                message_label.text = '⚠️ Please type DELETE to confirm'
                message_label.style.color = '#EF4444'
                return
            
            try:
                # Delete user and all associated data
                cursor = self.app.db.conn.cursor()
                cursor.execute("DELETE FROM users WHERE id = ?", (self.app.current_user['id'],))
                self.app.db.conn.commit()
                
                # Clear current user
                self.app.current_user = None
                
                # Close window
                delete_window.close()
                
                # Go to login screen
                self.app.show_login()
                
            except Exception as e:
                message_label.text = f'❌ Error: {str(e)}'
                message_label.style.color = '#EF4444'
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=cancel_action,
            style=Pack(margin=5, flex=1, background_color='#6B7280')
        )
        
        delete_btn = toga.Button(
            '🗑️ Delete Forever',
            on_press=delete_action,
            style=Pack(margin=5, flex=1, background_color='#7F1D1D', color='white')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(delete_btn)
        delete_box.add(buttons_box)
        
        delete_window.content = delete_box
        delete_window.show()
