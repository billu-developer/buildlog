"""
Custom widgets for BuildLog
"""
from kivymd.uix.card import MDCard
from kivy.properties import NumericProperty, StringProperty

class ProjectCard(MDCard):
    """
    Beautiful project card with progress bar
    """
    pid = NumericProperty(0)
    title = StringProperty("")
    next_step = StringProperty("")
    learned = StringProperty("")
    progress = NumericProperty(0)
