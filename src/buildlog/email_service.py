"""
Email service for BuildLog - Sends AI suggestions to users.
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional


class EmailService:
    """Service for sending emails to users."""
    
    def __init__(self):
        # Email configuration (you can change these)
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "buildlog.app@gmail.com"  # Change this
        self.sender_password = ""  # Set this in production
        
    def send_ai_suggestions(self, recipient_email: str, subject: str, html_content: str) -> bool:
        """Send AI suggestions email to user."""
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = f"BuildLog AI Assistant <{self.sender_email}>"
            message["To"] = recipient_email
            
            # Add HTML content
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # For demo purposes, we'll just print the email
            # In production, uncomment the SMTP code below
            print("\n" + "="*60)
            print("📧 EMAIL WOULD BE SENT:")
            print(f"To: {recipient_email}")
            print(f"Subject: {subject}")
            print("="*60)
            print(html_content[:500] + "...")
            print("="*60 + "\n")
            
            # Uncomment this for actual email sending:
            """
            # Connect to SMTP server
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
            """
            
            return True
            
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False
    
    def send_welcome_email(self, recipient_email: str, username: str) -> bool:
        """Send welcome email to new user."""
        subject = "🎉 Welcome to BuildLog!"
        
        html_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF8C42 100%); padding: 20px; text-align: center;">
                <h1 style="color: white; margin: 0;">🔥 Welcome to BuildLog!</h1>
            </div>
            
            <div style="padding: 20px;">
                <h2>Hi {username}! 👋</h2>
                
                <p>Welcome to BuildLog - your personal companion for celebrating the process of creation!</p>
                
                <p>With BuildLog, you can:</p>
                <ul>
                    <li>📝 Document your creative journey</li>
                    <li>💡 Reflect on what you learned</li>
                    <li>🎯 Plan your next steps</li>
                    <li>🤖 Get AI-powered encouragement and suggestions</li>
                    <li>📊 Track your progress over time</li>
                </ul>
                
                <div style="background: #FEF3C7; padding: 15px; border-radius: 8px; margin: 20px 0;">
                    <p style="margin: 0; color: #92400E;"><strong>💪 Remember:</strong> Every entry is a step forward. Start documenting your journey today!</p>
                </div>
                
                <p style="text-align: center; margin-top: 30px;">
                    <a href="#" style="background: #FF6B35; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">Get Started</a>
                </p>
            </div>
        </body>
        </html>
        """
        
        return self.send_ai_suggestions(recipient_email, subject, html_content)
