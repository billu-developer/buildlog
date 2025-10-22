"""
AI Helper for BuildLog - Provides encouragement and suggestions.
"""
import re
from typing import Dict, List


class AIHelper:
    """AI-powered helper for analyzing entries and providing encouragement."""
    
    def __init__(self):
        self.negative_keywords = [
            'failed', 'failure', 'mistake', 'error', 'wrong', 'bad', 'terrible',
            'awful', 'horrible', 'disaster', 'mess', 'broken', 'stuck', 'frustrated',
            'confused', 'lost', 'hopeless', 'impossible', 'can\'t', 'couldn\'t',
            'didn\'t work', 'gave up', 'quit', 'stopped', 'problem', 'issue',
            'bug', 'crash', 'difficult', 'hard', 'struggle', 'struggling'
        ]
        
        self.encouragements = [
            "🌟 Every mistake is a stepping stone to success!",
            "💪 You're learning and growing - that's what matters!",
            "🚀 Failure is just feedback. You're on the right path!",
            "✨ The fact that you're reflecting shows real growth!",
            "🎯 Challenges make you stronger. Keep pushing forward!",
            "💡 Every expert was once a beginner who didn't give up!",
            "🔥 Your persistence will pay off. Stay committed!",
            "🌈 After every storm comes a rainbow. Keep going!",
            "⭐ You're building resilience with every challenge!",
            "🎨 Creativity comes from trying, failing, and trying again!"
        ]
    
    def analyze_entry(self, what_went_wrong: str, what_was_learned: str, next_steps: str) -> Dict:
        """Analyze an entry and provide AI-powered suggestions."""
        result = {
            'has_negative_content': False,
            'encouragement': '',
            'suggestions': [],
            'next_step_ideas': [],
            'sentiment_score': 0
        }
        
        # Check for negative content
        text_lower = what_went_wrong.lower()
        negative_count = sum(1 for keyword in self.negative_keywords if keyword in text_lower)
        
        if negative_count > 0:
            result['has_negative_content'] = True
            result['sentiment_score'] = -negative_count
            
            # Provide encouragement
            import random
            result['encouragement'] = random.choice(self.encouragements)
            
            # Generate suggestions based on content
            result['suggestions'] = self._generate_suggestions(what_went_wrong, what_was_learned)
            
            # Generate next step ideas
            result['next_step_ideas'] = self._generate_next_steps(what_went_wrong, what_was_learned, next_steps)
        
        return result
    
    def _generate_suggestions(self, what_went_wrong: str, what_was_learned: str) -> List[str]:
        """Generate helpful suggestions based on the problem."""
        suggestions = []
        text_lower = what_went_wrong.lower()
        
        # Code/Programming related
        if any(word in text_lower for word in ['code', 'bug', 'error', 'syntax', 'programming']):
            suggestions.extend([
                "💻 Try breaking down the problem into smaller parts",
                "🔍 Use debugging tools to identify the exact issue",
                "📚 Search for similar problems on Stack Overflow",
                "👥 Consider asking for help from the community",
                "📝 Write test cases to understand the behavior"
            ])
        
        # Learning related
        if any(word in text_lower for word in ['learn', 'understand', 'confused', 'difficult']):
            suggestions.extend([
                "📖 Try learning from multiple sources (videos, articles, tutorials)",
                "✍️ Practice by building small projects",
                "🎯 Focus on one concept at a time",
                "👨‍🏫 Find a mentor or study group",
                "🔄 Review the basics before moving to advanced topics"
            ])
        
        # Time management related
        if any(word in text_lower for word in ['time', 'deadline', 'late', 'rushed']):
            suggestions.extend([
                "⏰ Break tasks into smaller, manageable chunks",
                "📅 Use time-blocking techniques",
                "🎯 Prioritize the most important tasks first",
                "🚫 Eliminate distractions during work sessions",
                "⏸️ Take regular breaks to maintain focus"
            ])
        
        # Motivation related
        if any(word in text_lower for word in ['gave up', 'quit', 'motivation', 'tired']):
            suggestions.extend([
                "🎯 Remember your 'why' - your original motivation",
                "🏆 Celebrate small wins along the way",
                "👥 Connect with others working on similar goals",
                "📊 Track your progress visually",
                "🌟 Set smaller, achievable milestones"
            ])
        
        # General suggestions if nothing specific
        if not suggestions:
            suggestions = [
                "🔄 Try a different approach to the problem",
                "📚 Research best practices in this area",
                "💭 Take a break and come back with fresh eyes",
                "📝 Document what you've tried so far",
                "🎯 Focus on progress, not perfection"
            ]
        
        return suggestions[:5]  # Return top 5 suggestions
    
    def _generate_next_steps(self, what_went_wrong: str, what_was_learned: str, next_steps: str) -> List[str]:
        """Generate actionable next steps."""
        steps = []
        text_lower = (what_went_wrong + " " + what_was_learned).lower()
        
        # If user already has next steps, enhance them
        if next_steps.strip():
            steps.append(f"✅ Continue with your plan: {next_steps[:100]}")
        
        # Add specific next steps based on content
        if 'error' in text_lower or 'bug' in text_lower:
            steps.append("🐛 Debug systematically: isolate the problem, test hypotheses")
        
        if 'learn' in text_lower or 'understand' in text_lower:
            steps.append("📚 Dedicate 30 minutes daily to focused learning")
        
        if 'practice' in text_lower or 'skill' in text_lower:
            steps.append("💪 Build a small project to apply what you learned")
        
        # General next steps
        steps.extend([
            "📝 Write down 3 specific actions you'll take tomorrow",
            "🎯 Set a clear, measurable goal for this week",
            "👥 Share your progress with someone for accountability"
        ])
        
        return steps[:4]  # Return top 4 steps
    
    def generate_email_content(self, username: str, project_title: str, analysis: Dict) -> str:
        """Generate email content with AI suggestions."""
        email_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF8C42 100%); padding: 20px; text-align: center;">
                <h1 style="color: white; margin: 0;">🔥 BuildLog AI Assistant</h1>
                <p style="color: white; margin: 5px 0;">Celebrating the Process of Creation</p>
            </div>
            
            <div style="padding: 20px;">
                <h2 style="color: #FF6B35;">Hi {username}! 👋</h2>
                
                <p>We noticed you're working on <strong>{project_title}</strong> and facing some challenges. That's completely normal and part of the learning process!</p>
                
                <div style="background: #FEF3C7; padding: 15px; border-left: 4px solid #F59E0B; margin: 20px 0;">
                    <h3 style="color: #92400E; margin-top: 0;">💪 {analysis['encouragement']}</h3>
                </div>
                
                <h3 style="color: #FF6B35;">📋 AI-Powered Suggestions:</h3>
                <ul style="background: #F3F4F6; padding: 20px; border-radius: 8px;">
        """
        
        for suggestion in analysis['suggestions']:
            email_body += f"<li style='margin: 10px 0;'>{suggestion}</li>"
        
        email_body += """
                </ul>
                
                <h3 style="color: #FF6B35;">🎯 Recommended Next Steps:</h3>
                <ol style="background: #DBEAFE; padding: 20px; border-radius: 8px;">
        """
        
        for step in analysis['next_step_ideas']:
            email_body += f"<li style='margin: 10px 0;'>{step}</li>"
        
        email_body += """
                </ol>
                
                <div style="background: #D1FAE5; padding: 15px; border-radius: 8px; margin: 20px 0;">
                    <p style="margin: 0; color: #065F46;"><strong>💡 Remember:</strong> Every expert was once a beginner. Your willingness to reflect and learn is what sets you apart!</p>
                </div>
                
                <p style="text-align: center; margin-top: 30px;">
                    <a href="#" style="background: #FF6B35; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">Open BuildLog App</a>
                </p>
                
                <hr style="border: none; border-top: 1px solid #E5E7EB; margin: 30px 0;">
                
                <p style="text-align: center; color: #6B7280; font-size: 12px;">
                    Keep building, keep learning! 🚀<br>
                    BuildLog - Your Personal Growth Companion
                </p>
            </div>
        </body>
        </html>
        """
        
        return email_body
