"""Run both checks and deliberately invalidate four separate comparisons."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Checks require assertions")
sys.path.insert(0,str(Path(__file__).resolve().parent))
import radial
import second

radial.selection()
radial.shear()
radial.hessian()
radial.plane(True)
radial.plane(False)
second.selection()
second.near()
second.cap()

def reject(fn, name, bad):
    saved=getattr(second,name)
    try:
        setattr(second,name,bad)
        fn()
    except AssertionError:
        print("REJECT",name)
    else:
        raise RuntimeError("Missed control "+name)
    finally:
        setattr(second,name,saved)

reject(second.selection,"T",second.Box("3.37"))
reject(second.near,"rho",second.Box(".50"))
reject(second.cap,"S0",second.Box(".015"))
reject(second.cap,"variable",lambda z,i: second.Jet(z,[10**4*int(i==j) for j in range(3)]))
print("PASS both scalar checks and four rejection controls")
