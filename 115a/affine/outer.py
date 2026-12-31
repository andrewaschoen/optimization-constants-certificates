from pathlib import Path
from runpy import run_path
import sys
check=run_path(str(Path(__file__).with_name("ramp.py")))["calc"]
for f in sys.argv[1:]:
    p,r,rate,m,n=map(int,open(f).readline().split())
    if not (52435000<=p<=52449000 and 80780000<=r<=80800000 and rate==3300):raise ValueError('header')
    if not check(p,r):raise ValueError('affine inverse')
