"""
Reward System - Handles unlocks, achievements, and rewards
"""
import json
import os

class RewardSystem:
    def __init__(self, player_data):
        self.player_data = player_data
        self.unlock_thresholds = {
            'level_5': {'level': 5, 'name': 'Speed Boost', 'type': 'ability'},
            'level_10': {'level': 10, 'name': 'Multi-Target', 'type': 'ability'},
            'level_15': {'level': 15, 'name': 'Golden Target', 'type': 'cosmetic'},
            'coins_100': {'coins': 100, 'name': 'Coin Collector', 'type': 'achievement'},
            'coins_500': {'coins': 500, 'name': 'Wealthy', 'type': 'achievement'},
            'score_1000': {'score': 1000, 'name': 'Score Master', 'type': 'achievement'},
            'games_10': {'games': 10, 'name': 'Veteran', 'type': 'achievement'},
            'games_50': {'games': 50, 'name': 'Dedicated', 'type': 'achievement'}
        }
    
    def check_unlocks(self):
        """Check if player has unlocked any new items"""
        new_unlocks = []
        unlocked = self.player_data.get('unlocked_items', [])
        
        # Check level-based unlocks
        for key, unlock in self.unlock_thresholds.items():
            if 'level' in unlock:
                if self.player_data['level'] >= unlock['level']:
                    if unlock['name'] not in unlocked:
                        new_unlocks.append(unlock['name'])
                        unlocked.append(unlock['name'])
        
        # Check coin-based unlocks
        for key, unlock in self.unlock_thresholds.items():
            if 'coins' in unlock:
                if self.player_data['coins'] >= unlock['coins']:
                    if unlock['name'] not in unlocked:
                        new_unlocks.append(unlock['name'])
                        unlocked.append(unlock['name'])
        
        # Check score-based unlocks
        for key, unlock in self.unlock_thresholds.items():
            if 'score' in unlock:
                if self.player_data['high_score'] >= unlock['score']:
                    if unlock['name'] not in unlocked:
                        new_unlocks.append(unlock['name'])
                        unlocked.append(unlock['name'])
        
        # Check games-played unlocks
        for key, unlock in self.unlock_thresholds.items():
            if 'games' in unlock:
                if self.player_data['total_games_played'] >= unlock['games']:
                    if unlock['name'] not in unlocked:
                        new_unlocks.append(unlock['name'])
                        unlocked.append(unlock['name'])
        
        self.player_data['unlocked_items'] = unlocked
        return new_unlocks
    
    def get_reward_message(self, unlocks):
        """Generate message for new unlocks"""
        if not unlocks:
            return None
        
        if len(unlocks) == 1:
            return f"🎉 Unlocked: {unlocks[0]}!"
        else:
            return f"🎉 Unlocked {len(unlocks)} items!"

