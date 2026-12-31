"""Verify a nonnegative residual exterior law by exact polynomial arithmetic."""
from pathlib import Path
from runpy import run_path
mod=run_path(str(Path(__file__).with_name("branch.py")))
tables,check=mod["tables"],mod["check"]
import sys
for name in sys.argv[1:]:
    with open(name) as f:
        p,r,eta,m,n=map(int,next(f).split())
    if not (52435000<=p<=52449000 and 80780000<=r<=80800000 and eta==2875):
        raise ValueError('parameter range')
    z=tables(p,r)
    if len(z)!=100:raise ValueError('branch count')
    y=check(z,eta,3160)
    if min(min(a) for a in y.values())<=0:raise ValueError('end inverse')
    result=mod['ok'](y,275)
    if result[0]<=0:raise ValueError(result)
    print(name,'end and centre residual positive on 100 states, all 7 coefficients. Strong rate 3160, free rate',eta)
