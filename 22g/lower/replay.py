"""Run with python3 -IB replay.py. Requires the standard library only."""
import runpy
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions must be enabled")
sys.path.insert(0, str(Path(__file__).resolve().parent))
for name in ("height_integer", "height_decimal", "sector", "sector_alt", "check_annulus", "second_annulus"):
    runpy.run_module(name, run_name="__main__")
print("PASS both finite exclusions")
