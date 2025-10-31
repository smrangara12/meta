"""
Main Menu Screen - Entry point after onboarding
"""
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle
from kivy.clock import Clock

class MainMenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Title with high contrast
        title = Label(
            text='[b]Genre Showdown[/b]',
            font_size='32sp',
            markup=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=80
        )
        layout.add_widget(title)
        
        # Player stats (compact) - will be updated in on_enter
        stats_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=60, spacing=10)
        
        self.level_label = Label(
            text="Level 1",
            font_size='18sp',
            color=(1, 0.8, 0, 1),
            bold=True
        )
        
        self.coins_label = Label(
            text="💰 0",
            font_size='18sp',
            color=(1, 0.9, 0.3, 1)
        )
        
        stats_layout.add_widget(self.level_label)
        stats_layout.add_widget(self.coins_label)
        layout.add_widget(stats_layout)
        
        # Spacer
        layout.add_widget(Label(size_hint_y=1))
        
        # Play button - large and clear
        play_btn = Button(
            text='[b]PLAY[/b]',
            font_size='28sp',
            markup=True,
            size_hint_y=None,
            height=80,
            background_color=(0.2, 0.7, 0.3, 1),
            bold=True
        )
        play_btn.bind(on_press=self.start_game)
        layout.add_widget(play_btn)
        
        # Progression button
        progression_btn = Button(
            text='Progression',
            font_size='20sp',
            size_hint_y=None,
            height=60,
            background_color=(0.3, 0.5, 0.8, 1)
        )
        progression_btn.bind(on_press=self.show_progression)
        layout.add_widget(progression_btn)
        
        # Tutorial replay button
        tutorial_btn = Button(
            text='Replay Tutorial',
            font_size='18sp',
            size_hint_y=None,
            height=50,
            background_color=(0.5, 0.5, 0.5, 1)
        )
        tutorial_btn.bind(on_press=self.replay_tutorial)
        layout.add_widget(tutorial_btn)
        
        # Background color for visibility
        with layout.canvas.before:
            Color(0.15, 0.15, 0.25, 1)
            self.rect = RoundedRectangle(size=layout.size, pos=layout.pos)
        
        layout.bind(size=self.update_rect, pos=self.update_rect)
        
        self.add_widget(layout)
    
    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def start_game(self, instance):
        self.manager.current = 'game'
    
    def show_progression(self, instance):
        self.manager.current = 'progression'
    
    def replay_tutorial(self, instance):
        self.manager.current = 'onboarding'
    
    def on_enter(self):
        # Refresh stats when entering
        app = App.get_running_app()
        if app:
            self.level_label.text = f"Level {app.player_data['level']}"
            self.coins_label.text = f"💰 {app.player_data['coins']}"

