 # 🐦 Flappy Bird — Colorful Edition

**Author:** Manan Verma

**Project Type:** Game Development — Python / Pygame

## About

This is a fully playable Flappy Bird clone built from scratch using Python and Pygame. It recreates the classic one-button gameplay with a colorful visual twist — featuring a vivid gradient sky, animated bird with wing movement and body rotation, color-cycling pipes, particle explosion effects on death, and a scrolling ground. Everything is drawn programmatically using Pygame's drawing primitives, with no external image assets required.

The project is a clean, well-structured single-file implementation, making it easy to read, modify, and extend.

## Gameplay

- Press **SPACE**, **↑**, **W**, or **Click** to flap
- Navigate the bird through the gaps between pipes
- Each pipe successfully passed earns 1 point
- The game ends if the bird hits a pipe or the ground
- Your best score is tracked across rounds

## Features

- Gradient sky background (blue to light blue)
- Animated bird with wing flap, body tilt, eye, beak, and pupil
- Color-cycling pipes (red, green, blue, purple, amber)
- Particle burst explosion on collision
- Scrolling ground with animated dashes
- Static fluffy clouds
- Score display with drop shadow
- High score tracking within the session
- Menu screen and Game Over screen with semi-transparent panels

## Project Structure

```
flappy-bird/
│
├── flappy_bird.py      # Complete game — single file
└── README.md           # Project documentation
```

## Requirements

- Python 3.x
- Pygame

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/flappy-bird.git
cd flappy-bird
```

**2. Install Pygame**
```bash
pip install pygame
```

**3. Run the game**
```bash
python flappy_bird.py
```

## Controls

| Key / Action | Effect |
|---|---|
| `SPACE` | Flap / Start / Retry |
| `↑` Arrow | Flap |
| `W` | Flap |
| Mouse Click | Flap / Start / Retry |

## Game Configuration

Key constants can be adjusted at the top of `flappy_bird.py` to tweak difficulty:

| Constant | Default | Description |
|---|---|---|
| `GRAVITY` | 0.45 | Downward pull per frame |
| `FLAP_POWER` | -8.5 | Upward velocity on flap |
| `PIPE_SPEED` | 3.5 | Horizontal pipe movement speed |
| `PIPE_GAP` | 160 | Vertical gap between pipes |
| `PIPE_FREQ` | 90 | Frames between each new pipe |
| `FPS` | 60 | Frames per second |

## Tools and Technologies

- Python
- Pygame
