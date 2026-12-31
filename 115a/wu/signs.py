"""Cross-check the eight-digit parameter line and Wu's equation, no floats."""
from fractions import Fraction as F
from pathlib import Path
import sys
def require(condition):
    if not condition:
        raise ValueError('parameter test failed')
def cells(p):
    return p+p**2-p**3,3*p**2-2*p**3
def W(p):
    u,v=cells(p)
    z=p/(1-p)
    a=3*u*u-v*v-1
    b=-1+3*p**2+6*p**3-12*p**4+6*p**5-p**6
    c=(1-p)**6*(z**6+6*z**5+9*z**4-2*z**3-12*z**2-6*z-1)
    require(a==b==c)
    return a
with Path(sys.argv[1]).open() as stream:
    P,R,Q,M,n=map(int,next(stream).split())
require((P,R,Q,M,n)==(52442970,80788494,8191,10**9,109023))
p,r,q=F(P,10**8),F(R,10**8),F(Q,10**4)
u,v=cells(p)
g=3*r*r*u-r**3*v-1
require(g>0 and 0<2*(u-r*r)<v-r**3)
print('positive martini sign',g)
for w,z in ((r**2,r**3),(u,v)):
    law=(1-w-2*(w-z)/q,w-z/q,(w-z)/q,(w-z)/q,z/q)
    require(min(law)>0 and sum(law)==1)
    require(law[1]+law[4]==w and q*(law[2]+law[4])==w and q*law[4]==z)
    print('smallest modified mass',min(law))
for a in range(52442970,52442973):
    t=F(a,10**8)
    numerator=W(t)*10**48
    require(numerator.denominator==1 and (numerator>0 if a==52442972 else numerator<0))
    print('W numerator',a,numerator)
print('EXACT PARAMETER PASS')
