# 🐍 Snake Game

A classic Snake game implemented in Python using Pygame. Control the snake to eat food, grow longer, and avoid collisions!

## 📋 Features

- **Snake Movement**: Control with arrow keys or WASD
- **Food System**: Randomly spawning food items
- **Growth Mechanics**: Snake grows when eating food
- **Collision Detection**: Game ends when hitting walls or self
- **Score Tracking**: Points awarded for each food consumed
- **Game Over Screen**: Restart option with spacebar
- **Customizable Settings**: Modify colors, speed, and window size
- **Smooth Graphics**: Clean visual design with Pygame

## 🎮 How to Play

### Controls
- **Arrow Keys** or **WASD**: Control snake movement
  - `↑` or `W`: Move Up
  - `↓` or `S`: Move Down
  - `←` or `A`: Move Left
  - `→` or `D`: Move Right

### Game Over Controls
- **Spacebar**: Restart the game
- **Escape**: Quit the game

### Objective
- Guide the snake to eat the red food items
- Each food item increases your score by 10 points
- Avoid hitting the walls or the snake's own body
- Try to achieve the highest score possible!

## 🚀 Installation & Setup

### Prerequisites
- Python 3.x installed on your system
- pip (Python package manager)

### Installation Steps
1. **Clone or download** this project to your computer
2. **Navigate** to the project directory in terminal/command prompt
3. **Install Pygame**:
   ```
   pip install pygame
   ```

## ▶️ Running the Game

1. **Open terminal/command prompt** in the project directory
2. **Run the game**:
   ```
   python snake_game.py
   ```
3. **Enjoy playing!**

## ⚙️ Customization

You can customize the game by editing the `config.py` file:

### Available Settings

#### Window & Game Settings
- `WINDOW_WIDTH` / `WINDOW_HEIGHT`: Game window size
- `GRID_SIZE`: Size of each grid cell (affects snake/food size)
- `GAME_SPEED`: Game speed (1-20, higher = faster)

#### Colors (RGB values)
- `BACKGROUND_COLOR`: Game background
- `SNAKE_COLOR`: Snake body color
- `SNAKE_BORDER_COLOR`: Snake border color
- `FOOD_COLOR`: Food color
- `TEXT_COLOR`: Score and text color
- `GAME_OVER_COLOR`: Game over text color

#### Game Mechanics
- `SCORE_PER_FOOD`: Points awarded per food item
- `INITIAL_SNAKE_LENGTH`: Starting snake length

### Color Themes
The config file includes several pre-defined color themes you can uncomment to use:
- **Classic Green** (default)
- **Blue Theme**
- **Purple Theme**

### Example Customization
To make the game faster and change to blue theme:
```python
GAME_SPEED = 15  # Increase speed
SNAKE_COLOR = (0, 100, 255)  # Blue snake
FOOD_COLOR = (255, 165, 0)   # Orange food
```

## 📁 Project Structure

```
Snake Game/
├── snake_game.py    # Main game file
├── config.py        # Game configuration
└── README.md        # This documentation
```

## 🎯 Game Mechanics

### Snake Movement
- Snake moves continuously in the current direction
- Direction changes only when valid keys are pressed
- Snake cannot reverse directly into itself

### Food System
- Food spawns randomly on the grid
- Food never spawns on the snake's body
- New food appears immediately after consumption

### Collision Detection
- **Wall Collision**: Game ends if snake hits any border
- **Self Collision**: Game ends if snake head touches its body
- **Food Collision**: Snake grows and score increases

### Scoring
- Default: 10 points per food item
- Score is displayed in the top-left corner
- Final score shown on game over screen

## 🔧 Troubleshooting

### Common Issues

**"pygame not found" error:**
- Make sure Pygame is installed: `pip install pygame`
- Try: `pip install --user pygame` if permission issues occur

**Game runs too fast/slow:**
- Modify `GAME_SPEED` in `config.py` (1-20 range recommended)

**Colors not changing:**
- Make sure to restart the game after modifying `config.py`
- Check RGB values are in format `(red, green, blue)` with values 0-255

**Game window doesn't appear:**
- Check if your system supports Pygame
- Try running the game from command line to see error messages

## 🎉 Enjoy the Game!

Have fun playing Snake! Try to beat your high score and experiment with different settings to create your perfect Snake game experience.

---
**Created with Python & Pygame** 🐍🎮