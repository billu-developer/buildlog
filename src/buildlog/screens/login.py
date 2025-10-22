"""
Login screen for BuildLog.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW


class LoginScreen:
    def __init__(self, app):
        self.app = app

    def build(self):
        """Build the login screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN))
        
        # Header with gradient
        header_box = toga.Box(style=Pack(direction=COLUMN, background_color='#FF6B35'))
        
        logo = toga.Label(
            '🔥',
            style=Pack(font_size=64)
        )
        
        title = toga.Label(
            'BuildLog',
            style=Pack(font_size=32, font_weight='bold', color='white')
        )
        
        subtitle = toga.Label(
            'Celebrating the Process of Creation',
            style=Pack(margin=5, font_size=14, color='white')
        )
        
        header_box.add(logo)
        header_box.add(title)
        header_box.add(subtitle)
        main_box.add(header_box)
        
        # Login form
        form_box = toga.Box(style=Pack(direction=COLUMN, margin=30))
        
        form_title = toga.Label(
            '🔐 Login to Your Account',
            style=Pack(margin=15, font_size=20, font_weight='bold')
        )
        form_box.add(form_title)
        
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
            placeholder='Enter your password',
            style=Pack(margin=5)
        )
        form_box.add(password_label)
        form_box.add(self.password_input)
        
        # Error message
        self.error_label = toga.Label(
            '',
            style=Pack(margin=10, color='#EF4444')
        )
        form_box.add(self.error_label)
        
        # Login button
        login_btn = toga.Button(
            '🚀 Login',
            on_press=self.handle_login,
            style=Pack(margin=10, background_color='#10B981', color='white')
        )
        form_box.add(login_btn)
        
        # Register link
        register_box = toga.Box(style=Pack(direction=ROW, margin=10))
        register_text = toga.Label(
            'Don\'t have an account?',
            style=Pack(margin=5)
        )
        register_btn = toga.Button(
            '✨ Register Here',
            on_press=lambda widget: self.app.show_register(),
            style=Pack(margin=5, background_color='#6366F1')
        )
        register_box.add(register_text)
        register_box.add(register_btn)
        form_box.add(register_box)
        
        # Demo account info
        demo_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#FEF3C7'))
        demo_label = toga.Label(
            '💡 Demo: Use any email/password to test (will auto-create account)',
            style=Pack(margin=5, font_size=11, color='#92400E')
        )
        demo_box.add(demo_label)
        form_box.add(demo_box)
        
        main_box.add(form_box)
        
        return main_box

    def handle_login(self, widget):
        """Handle login button click."""
        email = self.email_input.value.strip()
        password = self.password_input.value.strip()
        
        # Validation
        if not email or not password:
            self.error_label.text = '⚠️ Please enter both email and password'
            return
        
        if '@' not in email:
            self.error_label.text = '⚠️ Please enter a valid email address'
            return
        
        # Try to login
        user = self.app.db.login_user(email, password)
        
        if user:
            # Login successful
            self.app.current_user = user
            self.app.show_dashboard()
        else:
            self.error_label.text = '❌ Invalid email or password. Try registering first!'
