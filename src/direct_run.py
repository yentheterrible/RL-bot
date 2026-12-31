"""Compatibility entry point; use run.py from the repository root."""
import os
from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    os.chdir(root)
    run_path(str(root / "run.py"), run_name="__main__")
