"""Run with python3 -IB replay.py. Requires only the Python standard library."""
import sys
import runpy
from pathlib import Path
if not __debug__:
    raise SystemExit('Assertions must be enabled')
sys.path.insert(0, str(Path(__file__).resolve().parent))
for name in ('verify_class_ab_mobius_3308', 'verify_mobius_3308', 'verify_annulus_audit'):
    runpy.run_module(name,run_name='__main__')
import check_annulus as a
import check_constants as c
c.annulus(a.target, a.radius)
print('PASS annulus cutoff constants')
assert a.check()
assert sum(a.stats)==232254 and a.depth==47
print('PASS both finite exclusions')
