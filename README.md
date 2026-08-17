# SPECK — Absorb the Boredom

A small, cozy arcade game made with Pygame. You control a glowing "speck" and absorb red "boredom blobs" to score points. Each round is timed to add a bit of pressure and replayability.

## Features
- Smooth, soft-glow visuals with particle bursts on absorption
- Timed rounds (default 60 seconds)
- Increasing enemy pressure over time
- Simple controls and instant restart after a round ends

## Requirements
- Python 3.8 or newer
- Pygame

Install dependencies:

```bash
pip install pygame
```

## Run

From the project folder run:

```bash
python speck.py
```

## Controls
- Move: `WASD` or Arrow keys
- Restart (after time's up): `Space`
- Quit: Close the game window

## Gameplay
- Absorb red blobs to increase your score.
- Each round lasts a fixed amount of time (`GAME_DURATION` in `speck.py`).
- Enemy spawn rate and speed scale slightly during the round to increase pressure.

## Customization
Open `speck.py` and tweak these variables near the top of the file:

- `GAME_DURATION` — seconds per round (default 60)
- `player_speed` — how fast the player moves
- `player_radius` — player size
- `ENEMY_SPAWN_RATE` — lower values spawn enemies more frequently

## Contributing
Improvements are welcome. Open an issue or a pull request with changes.

## License
This project is provided under the MIT License. Feel free to reuse and modify.

---

Enjoy! If you want, I can also add a high-score table, sound effects, or an optional endless mode.