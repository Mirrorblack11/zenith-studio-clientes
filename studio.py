"""Launcher for the Zenith Studio kit. Run from an extracted package."""
import runpy
import sys
from pathlib import Path

if sys.version_info < (3, 11):
    raise SystemExit("Zenith Studio requiere Python 3.11 o superior. Recomendado: 3.12.")
runpy.run_path(str(Path(__file__).resolve().parent / "skills/zenith-studio/scripts/kit.py"), run_name="__main__")
