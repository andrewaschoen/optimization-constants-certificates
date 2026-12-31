"""Cross-check the two angular integrations and arithmetic in the weighted proof."""
from fractions import Fraction as F
from pathlib import Path
import runpy,sys
def need(b,msg):
    if not b: raise ArithmeticError(msg)
H=Path(__file__).resolve().parent
x=runpy.run_path(str(H/'weighted.py'))
y=runpy.run_path(str(H/'odd_check.py'))
p=x['getP'](sys.argv[1])
q,_=y['coefficients'](sys.argv[1])
need(p=={e:-v for e,v in q.items()},'monomial mismatch')
need(x['rows']==y['rows'],'profiles')
_,pieces=y['radial_system'](y['rows'],x['scale'])
need(len(pieces)==len(x['Q']),'support')
for A,B in zip(x['Q'],pieces):
    need(A==tuple(4*v for v in B),'correlation polynomial')
print('exact agreement on',len(p),'monomials and',len(pieces),'radial polynomials')
def value(r):
    i=(10*r).__floor__()
    a,b,c=pieces[i]
    t=10*r-i
    return (a+b*t+c*t*t)/(200*r*x['W']**2)
# Oversizing all profiles by 100 must violate the compact comparison.
r2=F(38,9)
s=x['s']
r=F(64,81)
val=sum(c*(4*r)**i*(r/9)**(j+k) for (i,j,k),c in p.items())/p[0,0,0]
a,b,c=pieces[20]
lower=min(a,a+b+c,a+F(b,2))/(200*F(21,10)*x['W']**2)
need(0 < -val < lower*10000*x['alpha'],'exaggerated profile')
print('rejected oversized profiles at the axial lattice contact')
for name in ('cubetest','simtest'):
    bad={k:1 for k in p}
    try: x[name](bad)
    except ValueError as err:
        need('box fail' in str(err) or 'simplex failed' in str(err),'wrong rejection')
        print('rejected all-positive polynomial on',name)
    else: raise ArithmeticError(name+' negative control failed')
