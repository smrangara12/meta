"""
Emotes System - Nonverbal communication for mobile players
"""
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout

class EmoteButton(Button):
    def __init__(self, emote_text, emote_name, **kwargs):
        super().__init__(**kwargs)
        self.emote_text = emote_text
        self.emote_name = emote_name
        self.text = emote_text
        self.font_size = '28sp'
        self.size_hint = (None, None)
        self.size = (60, 60)
        self.background_color = (0.3, 0.5, 0.7, 1)

class EmoteMenu(Popup):
    def __init__(self, on_emote_selected=None, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Emotes'
        self.size_hint = (0.8, 0.6)
        self.on_emote_selected = on_emote_selected
        
        # Available emotes
        self.emotes = [
            ('👋', 'Wave'),
            ('👍', 'Thumbs Up'),
            ('❤️', 'Heart'),
            ('🎉', 'Celebrate'),
            ('😊', 'Happy'),
            ('🎯', 'Target'),
            ('⚡', 'Energy'),
            ('🔥', 'Fire'),
            ('💪', 'Strong'),
            ('🎮', 'Game'),
            ('✅', 'Ready'),
            ('🎊', 'Party')
        ]
        
        self.build_ui()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Grid of emotes
        grid = GridLayout(cols=4, spacing=10, size_hint_y=0.9)
        
        for emote_text, emote_name in self.emotes:
            btn = EmoteButton(emote_text, emote_name)
            btn.bind(on_press=self.select_emote)
            grid.add_widget(btn)
        
        layout.add_widget(grid)
        
        # Close button
        close_btn = Button(
            text='Close',
            size_hint_y=0.1,
            background_color=(0.5, 0.5, 0.5, 1)
        )
        close_btn.bind(on_press=self.dismiss)
        layout.add_widget(close_btn)
        
        self.content = layout
    
    def select_emote(self, instance):
        if self.on_emote_selected:
            self.on_emote_selected(instance.emote_text, instance.emote_name)
        self.dismiss()

