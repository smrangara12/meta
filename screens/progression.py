"""
Progression Screen - Shows player progress, unlocks, and stats
"""
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle

class ProgressionScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.content_area = None
        self.build_ui()
    
    def build_ui(self):
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Background
        with main_layout.canvas.before:
            Color(0.1, 0.1, 0.2, 1)
            self.bg_rect = RoundedRectangle(size=main_layout.size, pos=main_layout.pos)
        
        main_layout.bind(size=self.update_bg, pos=self.update_bg)
        
        # Header
        header = Label(
            text='[b]Your Progress[/b]',
            font_size='28sp',
            markup=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=60,
            bold=True
        )
        main_layout.add_widget(header)
        
        # Scrollable content
        scroll = ScrollView()
        self.content_area = BoxLayout(orientation='vertical', spacing=20, size_hint_y=None)
        self.content_area.bind(minimum_height=self.content_area.setter('height'))
        
        scroll.add_widget(self.content_area)
        main_layout.add_widget(scroll)
        
        # Back button
        back_btn = Button(
            text='Back to Menu',
            font_size='20sp',
            size_hint_y=None,
            height=60,
            background_color=(0.3, 0.5, 0.8, 1)
        )
        back_btn.bind(on_press=self.go_back)
        main_layout.add_widget(back_btn)
        
        self.add_widget(main_layout)
    
    def update_bg(self, instance, value):
        self.bg_rect.pos = instance.pos
        self.bg_rect.size = instance.size
    
    def create_stat_box(self, label_text, value_text, emoji):
        box = BoxLayout(orientation='horizontal', size_hint_y=None, height=70, padding=10, spacing=15)
        
        emoji_label = Label(
            text=emoji,
            font_size='32sp',
            size_hint_x=0.2
        )
        box.add_widget(emoji_label)
        
        text_layout = BoxLayout(orientation='vertical', size_hint_x=0.8)
        
        label = Label(
            text=label_text,
            font_size='16sp',
            color=(0.8, 0.8, 0.8, 1),
            halign='left',
            size_hint_y=0.5
        )
        text_layout.add_widget(label)
        
        value = Label(
            text=value_text,
            font_size='20sp',
            color=(1, 1, 1, 1),
            bold=True,
            halign='left',
            size_hint_y=0.5
        )
        text_layout.add_widget(value)
        
        box.add_widget(text_layout)
        
        # Background for box
        with box.canvas.before:
            Color(0.2, 0.2, 0.3, 1)
            RoundedRectangle(size=box.size, pos=box.pos, radius=[10])
        
        box.bind(size=self.update_box_bg, pos=self.update_box_bg)
        
        return box
    
    def update_box_bg(self, instance, value):
        # Update background rectangle for stat boxes
        pass  # Simplified for now
    
    def create_item_box(self, item_name):
        box = BoxLayout(orientation='horizontal', size_hint_y=None, height=60, padding=10)
        
        label = Label(
            text=f'✓ {item_name}',
            font_size='18sp',
            color=(0.3, 1, 0.5, 1),
            halign='left'
        )
        box.add_widget(label)
        
        return box
    
    def go_back(self, instance):
        self.manager.current = 'main_menu'
    
    def on_enter(self):
        # Refresh data when entering
        app = App.get_running_app()
        if not app or not self.content_area:
            return
        
        # Clear existing content
        self.content_area.clear_widgets()
        
        player_data = app.player_data
        
        # Level info
        level_box = self.create_stat_box(
            'Level',
            f"{player_data['level']}",
            '⭐'
        )
        self.content_area.add_widget(level_box)
        
        # XP progress
        xp_needed = player_data['level'] * 100
        xp_current = player_data['xp']
        xp_box = self.create_stat_box(
            'Experience',
            f"{xp_current} / {xp_needed} XP",
            '📈'
        )
        self.content_area.add_widget(xp_box)
        
        # Coins
        coins_box = self.create_stat_box(
            'Coins',
            f"{player_data['coins']}",
            '💰'
        )
        self.content_area.add_widget(coins_box)
        
        # High Score
        high_score_box = self.create_stat_box(
            'High Score',
            f"{player_data['high_score']}",
            '🏆'
        )
        self.content_area.add_widget(high_score_box)
        
        # Games Played
        games_box = self.create_stat_box(
            'Games Played',
            f"{player_data['total_games_played']}",
            '🎮'
        )
        self.content_area.add_widget(games_box)
        
        # Unlockables section
        unlocks_header = Label(
            text='[b]Unlockables[/b]',
            font_size='22sp',
            markup=True,
            color=(1, 0.8, 0, 1),
            size_hint_y=None,
            height=50,
            halign='left'
        )
        self.content_area.add_widget(unlocks_header)
        
        # Show unlockables
        unlocked_items = player_data.get('unlocked_items', [])
        if not unlocked_items:
            no_unlocks = Label(
                text='Play more to unlock items!',
                font_size='16sp',
                color=(0.7, 0.7, 0.7, 1),
                size_hint_y=None,
                height=40
            )
            self.content_area.add_widget(no_unlocks)
        else:
            for item in unlocked_items:
                item_box = self.create_item_box(item)
                self.content_area.add_widget(item_box)

