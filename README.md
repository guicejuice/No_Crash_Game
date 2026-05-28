# No Crash

A simple arcade-style dodge game built in Python with Pygame. Move your car left and right to avoid falling obstacles that get faster and bigger as your score increases.

## Installation

1. **Clone the repo:**
```bash
   git clone https://github.com/yourusername/no-crash-game.git
   cd no-crash-game
```

2. **Install dependencies:**
```bash
   pip install -r requirements.txt
```

3. **Run the game:**
```bash
   python no_crash.py
```

## Controls

- **Left Arrow** — Move car left
- **Right Arrow** — Move car right
- **Close window** — Quit game

## How to Play

- Dodge the falling blue blocks to stay alive
- Each block you dodge increases your score and speed
- Hit the edge of the screen or collide with a block = crash
- Blocks grow wider as your dodged count goes up

## Game Over

When you crash, the game displays "You Crashed" for 2 seconds, then restarts automatically.

## Files

- `no_crash.py` — Main game script
- `car.png` — Car sprite image (required to run)
- `requirements.txt` — Python dependencies

## Requirements

- Python 3.7+
- Pygame

## Known Issues

Collision detection uses basic rectangle overlap; edge cases at high speeds may feel inconsistent. Consider upgrading to circle-based collision or adding a buffer zone for smoother gameplay.

## License

Open to use and modify.