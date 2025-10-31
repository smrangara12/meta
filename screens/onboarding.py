"""
Onboarding/Tutorial Screen - Progressive skill teaching
"""
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle
from kivy.animation import Animation

class OnboardingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_step = 0
        self.skipped_steps = []
        self.build_ui()
    
    def build_ui(self):
        # Main container
        self.main_layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        # Background
        with self.main_layout.canvas.before:
            Color(0.1, 0.1, 0.2, 1)
            self.bg_rect = RoundedRectangle(size=self.main_layout.size, pos=self.main_layout.pos)
        
        self.main_layout.bind(size=self.update_bg, pos=self.update_bg)
        
        # Tutorial content area
        self.content_area = BoxLayout(orientation='vertical', size_hint_y=0.7, spacing=15)
        self.main_layout.add_widget(self.content_area)
        
        # Instruction label - high contrast
        self.instruction_label = Label(
            text='',
            font_size='22sp',
            color=(1, 1, 1, 1),
            text_size=(None, None),
            halign='center',
            valign='middle',
            size_hint_y=0.4
        )
        self.content_area.add_widget(self.instruction_label)
        
        # Visual guide area
        self.visual_area = BoxLayout(orientation='vertical', size_hint_y=0.6)
        self.content_area.add_widget(self.visual_area)
        
        # Buttons
        button_layout = BoxLayout(orientation='horizontal', size_hint_y=0.15, spacing=10)
        
        # Skip button (always visible)
        self.skip_btn = Button(
            text='Skip Tutorial',
            font_size='16sp',
            background_color=(0.6, 0.6, 0.6, 1),
            size_hint_x=0.4
        )
        self.skip_btn.bind(on_press=self.skip_tutorial)
        button_layout.add_widget(self.skip_btn)
        
        # Next/Complete button
        self.next_btn = Button(
            text='Next',
            font_size='18sp',
            background_color=(0.2, 0.7, 0.3, 1),
            size_hint_x=0.6,
            bold=True
        )
        self.next_btn.bind(on_press=self.next_step)
        button_layout.add_widget(self.next_btn)
        
        self.main_layout.add_widget(button_layout)
        
        # Step indicator
        self.step_indicator = Label(
            text='',
            font_size='14sp',
            color=(0.7, 0.7, 0.7, 1),
            size_hint_y=0.05
        )
        self.main_layout.add_widget(self.step_indicator)
        
        self.add_widget(self.main_layout)
        
        # Tutorial steps
        self.tutorial_steps = [
            {
                'instruction': 'Welcome to Genre Showdown!\n\nTap targets to score points.',
                'visual': 'target',
                'action': None
            },
            {
                'instruction': 'Hit targets quickly!\n\nEach target gives you points and XP.',
                'visual': 'speed',
                'action': None
            },
            {
                'instruction': 'Earn coins to unlock\nnew items and abilities.',
                'visual': 'coins',
                'action': None
            },
            {
                'instruction': 'Level up to unlock\nnew content and challenges!',
                'visual': 'level',
                'action': None
            },
            {
                'instruction': "Ready to play?\n\nLet's start your first game!",
                'visual': 'ready',
                'action': 'complete'
            }
        ]
        
        self.show_step(0)
    
    def update_bg(self, instance, value):
        self.bg_rect.pos = instance.pos
        self.bg_rect.size = instance.size
    
    def show_step(self, step_index):
        if step_index >= len(self.tutorial_steps):
            self.complete_tutorial()
            return
        
        self.current_step = step_index
        step = self.tutorial_steps[step_index]
        
        # Update instruction
        self.instruction_label.text = step['instruction']
        
        # Update visual (simplified - just show icons as text for now)
        self.visual_area.clear_widgets()
        visual_label = Label(
            text=self.get_visual_symbol(step['visual']),
            font_size='48sp',
            color=(1, 0.8, 0, 1)
        )
        self.visual_area.add_widget(visual_label)
        
        # Update button
        if step_index == len(self.tutorial_steps) - 1:
            self.next_btn.text = 'Start Playing!'
        else:
            self.next_btn.text = 'Next'
        
        # Update step indicator
        self.step_indicator.text = f"Step {step_index + 1} of {len(self.tutorial_steps)}"
    
    def get_visual_symbol(self, visual_type):
        symbols = {
            'target': '🎯',
            'speed': '⚡',
            'coins': '💰',
            'level': '⭐',
            'ready': '🚀'
        }
        return symbols.get(visual_type, '✨')
    
    def next_step(self, instance):
        self.show_step(self.current_step + 1)
    
    def skip_tutorial(self, instance):
        # Mark tutorial as completed even if skipped
        app = App.get_running_app()
        if app:
            app.player_data['completed_tutorial'] = True
            if self.manager:
                self.manager.current = 'main_menu'
    
    def complete_tutorial(self):
        app = App.get_running_app()
        if app:
            app.player_data['completed_tutorial'] = True
            if self.manager:
                self.manager.current = 'main_menu'

