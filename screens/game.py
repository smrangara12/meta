"""
Game Screen - Core gameplay with short rounds
"""
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Rectangle
from kivy.clock import Clock
from kivy.animation import Animation
import random
import math

# Import utils - using relative imports would be better, but this works for now
try:
    from utils.emotes import EmoteMenu
    from utils.rewards import RewardSystem
except ImportError:
    # Fallback for development
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from utils.emotes import EmoteMenu
    from utils.rewards import RewardSystem

class Target(Widget):
    def __init__(self, x, y, radius=30, **kwargs):
        super().__init__(**kwargs)
        self.size = (radius * 2, radius * 2)
        self.pos = (x - radius, y - radius)
        self.radius = radius
        self.active = True
        
        with self.canvas:
            Color(1, 0.3, 0.3, 1)  # Red target
            self.target_circle = Ellipse(pos=self.pos, size=self.size)
            Color(1, 1, 1, 1)
            self.inner_circle = Ellipse(
                pos=(self.pos[0] + self.radius * 0.3, self.pos[1] + self.radius * 0.3),
                size=(self.radius * 1.4, self.radius * 1.4)
            )
    
    def update_pos(self, new_pos):
        self.pos = (new_pos[0] - self.radius, new_pos[1] - self.radius)
        self.target_circle.pos = self.pos
        self.inner_circle.pos = (self.pos[0] + self.radius * 0.3, self.pos[1] + self.radius * 0.3)
    
    def check_hit(self, touch_pos):
        center_x = self.pos[0] + self.radius
        center_y = self.pos[1] + self.radius
        distance = math.sqrt((touch_pos[0] - center_x)**2 + (touch_pos[1] - center_y)**2)
        return distance <= self.radius and self.active
    
    def destroy(self):
        self.active = False
        self.canvas.clear()
        self.parent.remove_widget(self)

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0
        self.game_time = 60  # 60 second rounds (adjustable for 2-5 min sessions)
        self.targets = []
        self.combo = 0
        self.max_combo = 0
        self.round_active = False
        self.reward_system = None
        self.build_ui()
    
    def build_ui(self):
        # Main layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Background
        with main_layout.canvas.before:
            Color(0.05, 0.1, 0.2, 1)
            self.bg_rect = Rectangle(size=main_layout.size, pos=main_layout.pos)
        
        main_layout.bind(size=self.update_bg, pos=self.update_bg)
        
        # Top HUD
        hud_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=60, spacing=15)
        
        self.score_label = Label(
            text='Score: 0',
            font_size='20sp',
            color=(1, 1, 1, 1),
            bold=True,
            halign='left',
            size_hint_x=0.4
        )
        hud_layout.add_widget(self.score_label)
        
        self.time_label = Label(
            text='60s',
            font_size='20sp',
            color=(1, 0.8, 0, 1),
            bold=True,
            size_hint_x=0.3
        )
        hud_layout.add_widget(self.time_label)
        
        self.combo_label = Label(
            text='',
            font_size='18sp',
            color=(0.3, 1, 0.5, 1),
            size_hint_x=0.3
        )
        hud_layout.add_widget(self.combo_label)
        
        main_layout.add_widget(hud_layout)
        
        # Game area
        self.game_area = Widget(size_hint_y=1)
        main_layout.add_widget(self.game_area)
        
        # Bottom controls
        bottom_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=80, spacing=10)
        
        # Emote button (nonverbal communication)
        emote_btn = Button(
            text='😊',
            font_size='24sp',
            size_hint_x=0.2,
            background_color=(0.4, 0.6, 0.8, 1)
        )
        emote_btn.bind(on_press=self.show_emotes)
        bottom_layout.add_widget(emote_btn)
        
        # Pause button
        pause_btn = Button(
            text='⏸',
            font_size='24sp',
            size_hint_x=0.3,
            background_color=(0.5, 0.5, 0.5, 1)
        )
        pause_btn.bind(on_press=self.pause_game)
        bottom_layout.add_widget(pause_btn)
        
        # Start/Resume button
        self.start_btn = Button(
            text='START',
            font_size='22sp',
            size_hint_x=0.5,
            background_color=(0.2, 0.7, 0.3, 1),
            bold=True
        )
        self.start_btn.bind(on_press=self.start_round)
        bottom_layout.add_widget(self.start_btn)
        
        main_layout.add_widget(bottom_layout)
        
        # Feedback label (for rewards/feedback)
        self.feedback_label = Label(
            text='',
            font_size='24sp',
            color=(1, 1, 0, 1),
            size_hint_y=None,
            height=50,
            opacity=0
        )
        main_layout.add_widget(self.feedback_label)
        
        self.add_widget(main_layout)
        
        # Game clock
        self.game_clock = None
        self.timer_event = None
    
    def show_emotes(self, instance):
        """Show emote menu for nonverbal communication"""
        def on_emote_selected(emote_text, emote_name):
            # Show emote feedback
            self.show_feedback(emote_text, (self.game_area.center_x, self.game_area.center_y + 100))
        
        emote_menu = EmoteMenu(on_emote_selected=on_emote_selected)
        emote_menu.open()
    
    def update_bg(self, instance, value):
        self.bg_rect.pos = instance.pos
        self.bg_rect.size = instance.size
    
    def start_round(self, instance):
        if self.round_active:
            return
        
        self.round_active = True
        self.score = 0
        self.combo = 0
        self.game_time = 60
        self.targets = []
        
        self.start_btn.text = 'PLAYING...'
        self.start_btn.disabled = True
        
        # Start timer
        self.timer_event = Clock.schedule_interval(self.update_timer, 1.0)
        
        # Start spawning targets
        self.game_clock = Clock.schedule_interval(self.spawn_target, 1.5)
        Clock.schedule_once(lambda dt: self.spawn_target(), 0.5)
    
    def spawn_target(self, dt=None):
        if not self.round_active:
            return
        
        # Random position (avoid edges)
        margin = 60
        x = random.randint(margin, int(self.game_area.width - margin))
        y = random.randint(margin, int(self.game_area.height - margin))
        
        # Adjust for game area position
        x += self.game_area.x
        y += self.game_area.y
        
        target = Target(x, y)
        self.targets.append(target)
        self.game_area.add_widget(target)
        
        # Auto-remove target after 3 seconds if not hit
        Clock.schedule_once(lambda dt, t=target: self.remove_target(t), 3.0)
    
    def remove_target(self, target):
        if target in self.targets and target.active:
            target.destroy()
            self.targets.remove(target)
    
    def on_touch_down(self, touch):
        # Check if touch is within game area bounds
        if self.game_area.collide_point(*touch.pos):
            if not self.round_active:
                return False
            
            # Check if touch hits any target
            for target in self.targets[:]:
                if target.check_hit(touch.pos):
                    self.hit_target(target, touch.pos)
                    return True
        
        # Let other widgets handle the touch if not in game area
        return super().on_touch_down(touch)
    
    def hit_target(self, target, touch_pos):
        if not target.active:
            return
        
        # Remove target
        target.destroy()
        if target in self.targets:
            self.targets.remove(target)
        
        # Update score and combo
        self.combo += 1
        points = 10 * self.combo  # Combo multiplier
        self.score += points
        
        # Update max combo
        if self.combo > self.max_combo:
            self.max_combo = self.combo
        
        # Update labels
        self.score_label.text = f'Score: {self.score}'
        if self.combo > 1:
            self.combo_label.text = f'x{self.combo} COMBO!'
            # Animate combo text
            anim = Animation(opacity=1, duration=0.2) + Animation(opacity=0.5, duration=0.3)
            anim.start(self.combo_label)
        else:
            self.combo_label.text = ''
        
        # Show feedback
        self.show_feedback(f'+{points}', touch_pos)
        
        # Reset combo after delay if no hits
        Clock.unschedule(self.reset_combo)
        Clock.schedule_once(lambda dt: self.reset_combo(), 2.0)
    
    def reset_combo(self, dt=None):
        self.combo = 0
        self.combo_label.text = ''
    
    def show_feedback(self, text, pos):
        self.feedback_label.text = text
        self.feedback_label.pos = (pos[0] - 50, pos[1])
        self.feedback_label.opacity = 1
        
        # Animate feedback
        anim = Animation(opacity=1, y=pos[1] + 50, duration=0.5) + Animation(opacity=0, duration=0.1)
        anim.start(self.feedback_label)
    
    def update_timer(self, dt):
        if not self.round_active:
            return
        
        self.game_time -= 1
        self.time_label.text = f'{self.game_time}s'
        
        if self.game_time <= 0:
            self.end_round()
    
    def pause_game(self, instance):
        if not self.round_active:
            return
        
        self.round_active = False
        if self.timer_event:
            self.timer_event.cancel()
        if self.game_clock:
            self.game_clock.cancel()
        
        self.start_btn.text = 'RESUME'
        self.start_btn.disabled = False
    
    def end_round(self):
        self.round_active = False
        
        # Cancel timers
        if self.timer_event:
            self.timer_event.cancel()
        if self.game_clock:
            self.game_clock.cancel()
        
        # Clear targets
        for target in self.targets[:]:
            target.destroy()
        self.targets = []
        
        # Calculate rewards
        self.calculate_rewards()
        
        # Show end screen or return to menu
        self.start_btn.text = 'PLAY AGAIN'
        self.start_btn.disabled = False
    
    def calculate_rewards(self):
        app = App.get_running_app()
        if not app:
            return
        player_data = app.player_data
        
        # Initialize reward system
        if not self.reward_system:
            self.reward_system = RewardSystem(player_data)
        
        # Calculate XP (based on score and combo)
        xp_gained = max(10, self.score // 10)
        player_data['xp'] += xp_gained
        
        # Calculate coins (based on score)
        coins_gained = max(5, self.score // 20)
        player_data['coins'] += coins_gained
        
        # Check level up
        xp_needed = player_data['level'] * 100
        if player_data['xp'] >= xp_needed:
            player_data['level'] += 1
            player_data['xp'] = 0
        
        # Update high score
        if self.score > player_data['high_score']:
            player_data['high_score'] = self.score
        
        player_data['total_games_played'] += 1
        
        # Check for new unlocks
        new_unlocks = self.reward_system.check_unlocks()
        
        # Show reward feedback
        reward_text = f'Round Complete!\n+{xp_gained} XP\n+{coins_gained} Coins'
        if new_unlocks:
            unlock_msg = self.reward_system.get_reward_message(new_unlocks)
            reward_text += f'\n\n{unlock_msg}'
        
        self.show_feedback(
            reward_text,
            (self.game_area.center_x, self.game_area.center_y)
        )
    
    def on_leave(self):
        # Clean up when leaving screen
        if self.timer_event:
            self.timer_event.cancel()
        if self.game_clock:
            self.game_clock.cancel()
        self.round_active = False

