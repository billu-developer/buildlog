"""
Entry form screen for BuildLog - Enhanced Award-Winning Version.
"""
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from datetime import datetime


class EntryFormScreen:
    def __init__(self, app, project_id, entry_id=None):
        self.app = app
        self.project_id = project_id
        self.entry_id = entry_id
        self.what_went_wrong_input = None
        self.what_was_learned_input = None
        self.next_steps_input = None

    def build(self):
        """Build the enhanced entry form screen."""
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=0))
        
        # Stylish header
        header_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#6366F1'))
        
        back_btn = toga.Button(
            '← Back',
            on_press=lambda widget: self.app.show_project_detail(self.project_id),
            style=Pack(margin=5, background_color='#4F46E5', color='white')
        )
        header_box.add(back_btn)
        
        header_text = '✏️ Edit Entry' if self.entry_id else '✨ New Entry'
        header = toga.Label(
            header_text,
            style=Pack(margin=10, font_size=22, font_weight='bold', color='white')
        )
        header_box.add(header)
        
        # Date with icon
        date_label = toga.Label(
            f'📅 {datetime.now().strftime("%A, %B %d, %Y")}',
            style=Pack(margin=5, font_size=13, color='#E0E7FF')
        )
        header_box.add(date_label)
        
        main_box.add(header_box)
        
        # Content area
        content_box = toga.Box(style=Pack(direction=COLUMN, margin=15))
        
        # Motivational message
        motivation_box = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#FEF3C7'))
        motivation_label = toga.Label(
            '💪 Remember: Every reflection is a step toward growth!',
            style=Pack(margin=5, font_size=12, color='#92400E', font_style='italic')
        )
        motivation_box.add(motivation_label)
        content_box.add(motivation_box)
        
        # Load existing entry if editing
        entry_data = None
        if self.entry_id:
            entry_data = self.app.db.get_entry(self.entry_id)
        
        # What Went Wrong Section
        wrong_section = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#FEE2E2'))
        wrong_label = toga.Label(
            '❌ What Went Wrong',
            style=Pack(margin=5, font_size=14, font_weight='bold', color='#991B1B')
        )
        wrong_hint = toga.Label(
            'Be honest about challenges - that\'s where real learning happens!',
            style=Pack(margin=3, font_size=10, font_style='italic', color='#7F1D1D')
        )
        self.what_went_wrong_input = toga.MultilineTextInput(
            placeholder='Describe what didn\'t go as planned, mistakes made, or obstacles faced...',
            value=entry_data['what_went_wrong'] if entry_data else '',
            style=Pack(margin=5, height=100)
        )
        
        wrong_section.add(wrong_label)
        wrong_section.add(wrong_hint)
        wrong_section.add(self.what_went_wrong_input)
        content_box.add(wrong_section)
        
        # What Was Learned Section
        learned_section = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#D1FAE5'))
        learned_label = toga.Label(
            '💡 What Was Learned',
            style=Pack(margin=5, font_size=14, font_weight='bold', color='#065F46')
        )
        learned_hint = toga.Label(
            'Capture insights, lessons, and "aha!" moments from this experience',
            style=Pack(margin=3, font_size=10, font_style='italic', color='#064E3B')
        )
        self.what_was_learned_input = toga.MultilineTextInput(
            placeholder='What did you learn? What insights did you gain? What would you do differently?',
            value=entry_data['what_was_learned'] if entry_data else '',
            style=Pack(margin=5, height=100)
        )
        
        learned_section.add(learned_label)
        learned_section.add(learned_hint)
        learned_section.add(self.what_was_learned_input)
        content_box.add(learned_section)
        
        # Next Steps Section
        steps_section = toga.Box(style=Pack(direction=COLUMN, margin=10, background_color='#DBEAFE'))
        steps_label = toga.Label(
            '🎯 Next Steps',
            style=Pack(margin=5, font_size=14, font_weight='bold', color='#1E40AF')
        )
        steps_hint = toga.Label(
            'Plan specific, actionable steps to move forward',
            style=Pack(margin=3, font_size=10, font_style='italic', color='#1E3A8A')
        )
        self.next_steps_input = toga.MultilineTextInput(
            placeholder='What will you do next? What actions will you take? What will you try differently?',
            value=entry_data['next_steps'] if entry_data else '',
            style=Pack(margin=5, height=100)
        )
        
        steps_section.add(steps_label)
        steps_section.add(steps_hint)
        steps_section.add(self.next_steps_input)
        content_box.add(steps_section)
        
        # Validation note
        validation_note = toga.Label(
            '📝 Note: Fill in at least one section to save your entry',
            style=Pack(margin=10, font_size=11, color='#6B7280', font_style='italic')
        )
        content_box.add(validation_note)
        
        # Action buttons
        buttons_box = toga.Box(style=Pack(direction=ROW, margin=10))
        
        cancel_btn = toga.Button(
            '❌ Cancel',
            on_press=lambda widget: self.app.show_project_detail(self.project_id),
            style=Pack(margin=5, flex=1, background_color='#F3F4F6')
        )
        save_btn = toga.Button(
            '💾 Save Entry',
            on_press=self.save_entry,
            style=Pack(margin=5, flex=1, background_color='#10B981', color='white')
        )
        
        buttons_box.add(cancel_btn)
        buttons_box.add(save_btn)
        content_box.add(buttons_box)
        
        main_box.add(content_box)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=main_box,
            style=Pack(flex=1)
        )
        
        return scroll_container

    async def save_entry(self, widget):
        """Save the entry with AI analysis and enhanced feedback."""
        what_went_wrong = self.what_went_wrong_input.value.strip()
        what_was_learned = self.what_was_learned_input.value.strip()
        next_steps = self.next_steps_input.value.strip()
        
        # Validate
        if not any([what_went_wrong, what_was_learned, next_steps]):
            await self.app.main_window.error_dialog(
                '⚠️ Validation Error',
                'Please fill in at least one section to save your entry.\n\nEvery reflection counts - even small ones!'
            )
            return
        
        try:
            # AI Analysis for negative content
            ai_analysis = self.app.ai_helper.analyze_entry(
                what_went_wrong,
                what_was_learned,
                next_steps
            )
            
            if self.entry_id:
                # Update existing entry
                self.app.db.update_entry(
                    self.entry_id,
                    what_went_wrong,
                    what_was_learned,
                    next_steps
                )
                message = '✅ Entry updated successfully!\n\nYour progress has been saved.'
            else:
                # Create new entry
                user_id = self.app.current_user['id'] if self.app.current_user else 1
                self.app.db.create_entry(
                    self.project_id,
                    what_went_wrong,
                    what_was_learned,
                    next_steps
                )
                
                # If negative content detected, show AI encouragement
                if ai_analysis['has_negative_content']:
                    # Show AI encouragement window
                    self.show_ai_encouragement(ai_analysis)
                    
                    # Send email with suggestions if user is logged in
                    if self.app.current_user:
                        project = self.app.db.get_project(self.project_id)
                        email_content = self.app.ai_helper.generate_email_content(
                            self.app.current_user['username'],
                            project['title'],
                            ai_analysis
                        )
                        self.app.email_service.send_ai_suggestions(
                            self.app.current_user['email'],
                            f"🤖 AI Suggestions for {project['title']}",
                            email_content
                        )
                else:
                    # Random motivational messages
                    motivational_messages = [
                        '🎉 Awesome! Every entry is a step forward!',
                        '🚀 Great job! You\'re building momentum!',
                        '💪 Well done! Consistency is key to growth!',
                        '✨ Fantastic! Your journey is taking shape!',
                        '🌟 Excellent! Keep up the amazing work!',
                        '🔥 Outstanding! You\'re on fire!',
                        '💡 Brilliant! Learning through reflection!',
                        '🎯 Perfect! You\'re making real progress!'
                    ]
                    import random
                    message = random.choice(motivational_messages) + '\n\nYour entry has been saved successfully.'
                    await self.app.main_window.info_dialog('🎊 Success!', message)
            
            self.app.show_project_detail(self.project_id)
            
        except Exception as e:
            await self.app.main_window.error_dialog(
                '❌ Error',
                f'Failed to save entry:\n{str(e)}\n\nPlease try again.'
            )
    
    def show_ai_encouragement(self, analysis):
        """Show AI encouragement window with suggestions."""
        ai_window = toga.Window(title='🤖 AI Assistant')
        
        ai_box = toga.Box(style=Pack(direction=COLUMN, margin=20))
        
        # Header
        header = toga.Label(
            '🤖 AI-Powered Encouragement',
            style=Pack(margin=10, font_size=20, font_weight='bold', color='#6366F1')
        )
        ai_box.add(header)
        
        # Encouragement message
        encouragement_box = toga.Box(style=Pack(direction=COLUMN, margin=15, background_color='#FEF3C7'))
        encouragement = toga.Label(
            analysis['encouragement'],
            style=Pack(margin=10, font_size=14, color='#92400E')
        )
        encouragement_box.add(encouragement)
        ai_box.add(encouragement_box)
        
        # Suggestions
        suggestions_label = toga.Label(
            '💡 AI Suggestions:',
            style=Pack(margin=10, font_size=16, font_weight='bold')
        )
        ai_box.add(suggestions_label)
        
        for suggestion in analysis['suggestions']:
            suggestion_label = toga.Label(
                f'• {suggestion}',
                style=Pack(margin=5, font_size=12)
            )
            ai_box.add(suggestion_label)
        
        # Next steps
        steps_label = toga.Label(
            '🎯 Recommended Next Steps:',
            style=Pack(margin=10, font_size=16, font_weight='bold')
        )
        ai_box.add(steps_label)
        
        for step in analysis['next_step_ideas']:
            step_label = toga.Label(
                f'• {step}',
                style=Pack(margin=5, font_size=12)
            )
            ai_box.add(step_label)
        
        # Email notification
        if self.app.current_user:
            email_note = toga.Label(
                f'📧 These suggestions have been emailed to {self.app.current_user["email"]}',
                style=Pack(margin=15, font_size=11, color='#6B7280', font_style='italic')
            )
            ai_box.add(email_note)
        
        # Close button
        close_btn = toga.Button(
            '✅ Got it, thanks!',
            on_press=lambda widget: ai_window.close(),
            style=Pack(margin=10, background_color='#10B981', color='white')
        )
        ai_box.add(close_btn)
        
        # Wrap in scroll container
        scroll_container = toga.ScrollContainer(
            content=ai_box,
            style=Pack(flex=1)
        )
        
        ai_window.content = scroll_container
        ai_window.show()
