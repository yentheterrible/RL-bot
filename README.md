# RL-bot

A small Rocket League bot experiment using Python and RLBot 1.x. The main areas of interest are ball prediction and steering.

## Running locally

On Windows, `setup.bat` creates `.venv` and installs the dependencies:

```bat
setup.bat
.venv\Scripts\python.exe run_gui.py
```

For manual setup, use a Python version compatible with RLBot 1.x, activate a virtual environment and install `requirements.txt`.

The RLBot GUI can be used to set up local matches. `python run.py` starts the match configured in `rlbot.cfg`. Neither runner nor bot installs packages during a match. This project is for offline or otherwise permitted bot environments.

The bot and its strategy are in [src/](src/), with match configuration in [rlbot.cfg](rlbot.cfg) and training material in [training/](training/).

## Tests

The math tests run without Rocket League or RLBot installed. CI checks them with Python 3.12:

```sh
cd src
python -m unittest discover -s ../tests
```

The training exercises need a local game and RLBot. Current game compatibility has not been checked recently.

[MIT license](LICENSE)
