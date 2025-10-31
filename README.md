# Mobile Genre Showdown

A mobile-optimized game application built with Python and Kivy, following Meta Horizon's design guidelines for mobile gaming worlds.

## Features

### Core Gameplay
- **Quick Sessions**: 60-second rounds designed for 2-5 minute play sessions
- **Simple Controls**: Intuitive tap-to-hit gameplay
- **Short Rounds**: Fast-paced target-hitting game with immediate gratification
- **Combo System**: Build combos for higher scores and rewards

### Progressive Onboarding
- **Skipable Tutorial**: Detailed onboarding with option to skip
- **Progressive Learning**: Introduces one skill at a time
- **Replayable**: Tutorial can be replayed from the menu anytime
- **Quick Start**: Get into gameplay within seconds

### Progression System
- **Experience Points (XP)**: Gain XP by playing games
- **Leveling Up**: Level up to unlock new content
- **In-Game Currency**: Earn coins through gameplay
- **Unlockables**: Unlock new abilities, cosmetics, and achievements as you progress

### Mobile-Optimized Design
- **High Contrast Colors**: Easy to see on small screens
- **Clear UI**: Large, readable buttons and text
- **Touch-Friendly**: Optimized for touch input
- **One-Hand Playable**: Can be played with one hand

### Communication Features
- **Emote System**: Nonverbal communication through 12+ emotes
- **Visual Feedback**: Clear feedback for all actions
- **Status Indicators**: Show combo, score, and progress clearly

### Balanced Challenge
- **Progressive Difficulty**: Game adapts to player skill
- **Earned Rewards**: Wins feel meaningful and earned
- **Avoids Repetition**: Dynamic target spawning and combo system

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

## Mobile Deployment

To deploy to mobile devices:

### Android
1. Install Buildozer:
   ```bash
   pip install buildozer
   ```

2. Create buildozer.spec configuration file (create one based on Kivy documentation)

3. Build APK:
   ```bash
   buildozer android debug
   ```

### iOS
1. Install Kivy iOS toolchain
2. Follow Kivy iOS deployment guide

## Project Structure

```
Meta/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── screens/               # Screen components
│   ├── __init__.py
│   ├── main_menu.py       # Main menu screen
│   ├── onboarding.py      # Tutorial/onboarding
│   ├── game.py            # Core gameplay screen
│   └── progression.py     # Progress/unlocks screen
└── utils/                 # Utility modules
    ├── __init__.py
    ├── emotes.py          # Emote system
    └── rewards.py         # Reward/unlock system
```

## Design Principles Implemented

### Quickly Reach the Fun
- ✅ Brief onboarding (can be skipped)
- ✅ Simple tap controls
- ✅ 60-second rounds for quick sessions
- ✅ Immediate feedback and rewards
- ✅ Progression system motivates return visits

### Effective Onboarding
- ✅ Progressive skill teaching (one at a time)
- ✅ Skipable tutorial
- ✅ Replayable from menu
- ✅ Clear visual and text guidance

### Balanced Challenge
- ✅ Combo system for skilled players
- ✅ Targets auto-remove to prevent frustration
- ✅ Progressive difficulty through unlocks
- ✅ Varied gameplay through combos and rewards

### Progression System
- ✅ XP and leveling
- ✅ In-game currency (coins)
- ✅ Unlockable achievements and abilities
- ✅ Visible progress tracking

### Mobile Considerations
- ✅ High contrast colors for visibility
- ✅ Large, clear UI elements
- ✅ Touch-optimized controls
- ✅ Emote system for nonverbal communication
- ✅ Pause/resume functionality
- ✅ Compact information display

## Game Mechanics

### Scoring
- Base points: 10 points per target
- Combo multiplier: Points × combo count
- Example: 3rd hit in combo = 10 × 3 = 30 points

### Rewards
- **XP**: Score ÷ 10 (minimum 10 XP per round)
- **Coins**: Score ÷ 20 (minimum 5 coins per round)
- **Leveling**: 100 XP × current level to reach next level

### Unlocks
Unlockables are automatically granted when reaching milestones:
- Level-based unlocks (Speed Boost, Multi-Target, etc.)
- Coin-based achievements (Coin Collector, Wealthy)
- Score-based achievements (Score Master)
- Play-time achievements (Veteran, Dedicated)

## Controls

- **Tap**: Hit targets to score points
- **Emote Button**: Open emote menu for nonverbal communication
- **Pause Button**: Pause/resume gameplay
- **Start/Resume**: Begin or continue a round

## Future Enhancements

Potential additions based on design guidelines:
- Skill trees and ability customization
- More cosmetic unlocks
- Social features (leaderboards, multiplayer)
- Spectator mode support
- Custom avatar animations
- Audio optimizations for mobile devices
- Additional game modes

## License

This project is created as a demonstration of mobile game design principles.

## Notes

- Player data is stored in memory (can be extended to file storage)
- Audio implementation can be added for sound effects and music
- Network features can be added for multiplayer/social features
- Additional game modes can be implemented following the same design principles

