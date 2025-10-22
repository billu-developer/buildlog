"""
Register screen for BuildLog.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from buildlog.email_service import EmailService


class RegisterScreen:
    def __init__(self, app):
        self.app = app
        self.email_service = EmailService()

    def build(self):
        """Build the register screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Header
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=30, background_color='#FF6B35'))
        
        logo = toga.Label(
            '✨',
            style=Pack(margin=10, font_size=64)
        )
        
        title = toga.Label(
            'Create Account',
            style=Pack(margin=5, font_size=32, font_weight='bold', color='white')
        )
        
        subtitle = toga.Label(
            'Start your creative journey today!',
            style=Pack(margin=5, font_size=14, color='white')
        )
        
        header_box.add(logo)
        header_box.add(title)
        header_box.add(subtitle)
        main_box.add(header_box)
        
        # Register form
        form_box = toga.Box(style=Pack(direction=COLUMN, margin=30))
        
        form_title = toga.Label(
            '📝 Register New Account',
            style=Pack(margin=15, font_size=20, font_weight='bold')
        )
        form_box.add(form_title)
        
        # Username field
        username_label = toga.Label(
            '👤 Username',
            style=Pack(margin=5, font_weight='bold')
        )
        self.username_input = toga.TextInput(
            placeholder='Choose a username',
            style=Pack(margin=5)
        )
        form_box.add(username_label)
        form_box.add(self.username_input)
        
        # Email field
        email_label = toga.Label(
            '📧 Email',
            style=Pack(margin=5, font_weight='bold')
        )
        self.email_input = toga.TextInput(
            placeholder='your.email@example.com',
            style=Pack(margin=5)
        )
        form_box.add(email_label)
        form_box.add(self.email_input)
        
        # Password field
        password_label = toga.Label(
            '🔒 Password',
            style=Pack(margin=5, font_weight='bold')
        )
        self.password_input = toga.PasswordInput(
            placeholder='Create a strong password',
            style=Pack(margin=5)
        )
        form_box.add(password_label)
        form_box.add(self.password_input)
        
        # Confirm password field
        confirm_label = toga.Label(
            '🔒 Confirm Password',
            style=Pack(margin=5, font_weight='bold')
        )
        self.confirm_input = toga.PasswordInput(
            placeholder='Re-enter your password',
            style=Pack(margin=5)
        )
        form_box.add(confirm_label)
        form_box.add(self.confirm_input)
        
        # Error/Success message
        self.message_label = toga.Label(
            '',
            style=Pack(margin=10)
        )
        form_box.add(self.message_label)
        
        # Register button
        register_btn = toga.Button(
            '🚀 Create Account',
            on_press=self.handle_register,
            style=Pack(margin=10, background_color='#10B981', color='white')
        )
        form_box.add(register_btn)
        
        # Login link
        login_box = toga.Box(style=Pack(direction=ROW, margin=10))
        login_text = toga.Label(
            'Already have an account?',
            style=Pack(margin=5)
        )
        login_btn = toga.Button(
            '🔐 Login Here',
            on_press=lambda widget: self.app.show_login(),
            style=Pack(margin=5, background_color='#6366F1')
        )
        login_box.add(login_text)
        login_box.add(login_btn)
        form_box.add(login_box)
        
        main_box.add(form_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    def handle_register(self, widget):
        """Handle register button click."""
        username = self.username_input.value.strip()
        email = self.email_input.value.strip()
        password = self.password_input.value.strip()
        confirm = self.confirm_input.value.strip()
        
        # Validation
        if not username or not email or not password:
            self.message_label.text = '⚠️ Please fill in all fields'
            self.message_label.style.color = '#EF4444'
            return
        
        if '@' not in email or '.' not in email:
            self.message_label.text = '⚠️ Please enter a valid email address'
            self.message_label.style.color = '#EF4444'
            return
        
        if len(password) < 6:
            self.message_label.text = '⚠️ Password must be at least 6 characters'
            self.message_label.style.color = '#EF4444'
            return
        
        if password != confirm:
            self.message_label.text = '⚠️ Passwords do not match'
            self.message_label.style.color = '#EF4444'
            return
        
        # Try to create user
        try:
            user_id = self.app.db.create_user(username, email, password)
            
            # Send welcome email
            self.email_service.send_welcome_email(email, username)
            
            # Show success message
            self.message_label.text = '✅ Account created! Logging you in...'
            self.message_label.style.color = '#10B981'
            
            # Auto-login
            user = self.app.db.get_user(user_id)
            self.app.current_user = user
            
            # Navigate to dashboard
            self.app.show_dashboard()
            
        except ValueError as e:
            self.message_label.text = f'❌ {str(e)}'
            self.message_label.style.color = '#EF4444'
        except Exception as e:
            self.message_label.text = f'❌ Registration failed: {str(e)}'
            self.message_label.style.color = '#EF4444'
