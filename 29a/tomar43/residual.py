"""Exact l1 errors on every Gram matrix entry cube and cardinality contradiction."""
import os,json,gzip,math
from pathlib import Path
from fractions import Fraction as F
if not __debug__:raise RuntimeError
root=Path(os.environ.get("MINI_RESULTS_DIR","."))
def load(src):
    with gzip.open(root/(src+'.json.gz'),'rt') as f:return json.load(f)
Z,V=load('zon')
S,U=load('sos')
assert S>0 and Z>0
base=F(4399,100)
total=base
for k in range(1,5):
    z=V[str(k)];s=U[str(k)]
    r=[z.get(key,0)*S+s.get(key,0)*Z for key in z.keys()|s.keys()]
    err=F(sum(map(abs,r)),S*Z)
    total+=math.comb(44,k)*err
    print(k,len(r),'l1',err,'approx',float(err),'nonzero',sum(t!=0 for t in r))
print('Upper bound for any 44-subcode:',total,'approx',float(total))
assert total<44
print('PASS residual budget at cardinality 44.')
