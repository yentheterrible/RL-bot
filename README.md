# RL-bot

A Python experiment in autonomous Rocket League bot behavior using the RLBot framework. The bot configuration describes predictive intercept mathematics and steering control as areas of development.

## Requirements

- Python compatible with RLBot 1.x
- Rocket League and a supported local RLBot environment
- Dependencies in [requirements.txt](requirements.txt)

## Local development

Use a dedicated virtual environment, then install the dependencies:

```sh
python -m pip install -r requirements.txt
python run_gui.py
```

The GUI supports arranging local bot matches. Use the project only in supported offline or explicitly permitted bot environments.

## Structure

| Path | Purpose |
| :--- | :--- |
| `src/bot.py` | Bot implementation. |
| `src/strategy.py` | Strategy logic. |
| `src/math_helpers.py` | Mathematical utilities. |
| `src/bot.cfg` | Bot metadata and configuration. |
| `rlbot.cfg` | Local match configuration. |
| `training/` | Training materials. |
| `run_gui.py` | RLBot GUI entry point. |
| `run.py` | Runner with dependency upgrade logic. |

## Status

Experimental. Match performance and current runtime compatibility have not been independently revalidated.

See [LICENSE](LICENSE) for usage terms.
