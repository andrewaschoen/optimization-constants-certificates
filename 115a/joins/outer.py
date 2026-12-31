"""Verify a nonnegative residual exterior law by exact polynomial arithmetic."""
from pathlib import Path
from runpy import run_path
mod=run_path(str(Path(__file__).with_name("branch.py")))
tables,check=mod["tables"],mod["check"]
import sys
for name in sys.argv[1:]:
    with open(name) as f:
        p,r,eta,m,n=map(int,next(f).split())
    if not (52435000<=p<=52449000 and 80780000<=r<=80800000 and 0<eta<10000):
        raise ValueError('parameter range')
    z=tables(p,r)
    if len(z)!=100:raise ValueError('branch count')
    result=check(z,eta)
    if result[0]<=0:raise ValueError(result)
    print(name,'two-join residual positive on 100 states, all 7 coefficients. Join numerator',eta)
