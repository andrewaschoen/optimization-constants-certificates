"""Adversarial checks. Use only with the two pinned paper scripts and exact input."""
import runpy, sys
from fractions import Fraction as Q
from pathlib import Path
x=runpy.run_path(str(Path(__file__).with_name('check.py')))
y=runpy.run_path(str(Path(__file__).with_name('alternate.py')))
p=x['getP'](sys.argv[1])
q,_=y['coefficients'](sys.argv[1])
def need(b,why):
    if not b: raise ArithmeticError(why)
need(p=={e:-v for e,v in q.items()},'monomial mismatch')
print('independent polynomial agreement',len(p))
# A falsely strengthened overlap requirement must fail already at a square contact.
# For (2,1/3,1/3), r^2=38/9, so r<21/10. Use exp(x)>=sum to order 10.
r2=Q(38,9)
h=(1-Q(21,48))**2*(1+Q(21,96))
u=x['s']**2*r2
E=Q(1)
for i in range(10,0,-1): E=1+E*u/i
r=Q(64,81)
val=sum(c*(4*r)**i*(r/9)**(j+k) for (i,j,k),c in p.items())/p[0,0,0]
need(0 < -val < Q(1,10**6)*h*E,'false 1e-6 correction accepted')
print('rejected exaggerated overlap at a contact')
need((6-7)*(6-8)>=0 and 7*6<15*7-56,'integer comparison control')
print('rejected 15m-56 at m=7')
# Refuse to accept any test that would make the positive diagonal a permitted pair.
need(p[0,0,0]>0 and x['expense'](Q(0),Q(0))>0,'diagonal sign')
print('rejected diagonal in exterior')
# The sample polynomial is at least +1 throughout. A verifier with
# reversed sign or no leaf test must not accept it on either compact chart.
for name in ('cubetest','simtest'):
    bad={(i,j,k):1 for i,j,k in p}
    try: x[name](bad)
    except ValueError as err:
        need('box fail' in str(err) or 'simplex failed' in str(err),'wrong rejection')
        print('rejected all-positive polynomial on',name)
    else: raise ArithmeticError(name+' negative control failed')
