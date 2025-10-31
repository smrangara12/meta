"""
Mobile Genre Showdown - A mobile-optimized game following Meta Horizon design guidelines
"""
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.config import Config

# Configure for mobile
Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')
Config.set('graphics', 'resizable', '0')

from screens.main_menu import MainMenuScreen
from screens.onboarding import OnboardingScreen
from screens.game import GameScreen
from screens.progression import ProgressionScreen

class GameApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.sm = ScreenManager()
        self.player_data = {
            'level': 1,
            'xp': 0,
            'coins': 0,
            'completed_tutorial': False,
            'unlocked_items': [],
            'high_score': 0,
            'total_games_played': 0
        }
    
    def build(self):
        # Set up screen manager
        self.sm.add_widget(MainMenuScreen(name='main_menu'))
        self.sm.add_widget(OnboardingScreen(name='onboarding'))
        self.sm.add_widget(GameScreen(name='game'))
        self.sm.add_widget(ProgressionScreen(name='progression'))
        
        # Check if tutorial is needed
        if not self.player_data['completed_tutorial']:
            self.sm.current = 'onboarding'
        else:
            self.sm.current = 'main_menu'
        
        return self.sm

if __name__ == '__main__':
    GameApp().run()

