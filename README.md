# RL-bot

A small Rocket League bot experiment using Python and RLBot 1.x. The main areas of interest are ball prediction and steering.

## Running locally

Create and activate a virtual environment with a Python version compatible with RLBot 1.x. On Windows, `setup.bat` creates `.venv` and installs dependencies.

```sh
python -m pip install -r requirements.txt
python run_gui.py
```

The RLBot GUI can be used to set up local matches. `python run.py` starts the match configured in `rlbot.cfg`. Neither runner nor bot installs packages during a match. This project is for offline or otherwise permitted bot environments.

The bot and its strategy are in [src/](src/), with match configuration in [rlbot.cfg](rlbot.cfg) and training material in [training/](training/).

## Tests

The math tests run without Rocket League or RLBot installed:

```sh
cd src
python -m unittest discover -s ../tests
```

The training exercises need a local game and RLBot. Current game compatibility has not been checked recently.

[MIT license](LICENSE)
