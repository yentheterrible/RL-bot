# RL-bot

A small Rocket League bot experiment using Python and RLBot 1.x. The main areas of interest are ball prediction and steering.

## Running locally

Use a virtual environment with a compatible Python version.

```sh
python -m pip install -r requirements.txt
python run_gui.py
```

The RLBot GUI can be used to set up local matches. This project is for offline or otherwise permitted bot environments.

The bot and its strategy are in [src/](src/), with match configuration in [rlbot.cfg](rlbot.cfg) and training material in [training/](training/).

Current Rocket League and RLBot compatibility hasn't been checked recently.

[MIT license](LICENSE)
