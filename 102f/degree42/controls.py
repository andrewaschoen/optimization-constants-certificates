"""Cross-check signed coefficients and every radial polynomial."""
import runpy
from fractions import Fraction as F
from math import factorial
from pathlib import Path
a=runpy.run_path('verify_profile_grok.py')
b=runpy.run_path('ordered.py')
def need(ok,why):
    if not ok: raise ValueError(why)
w,digest,D,s,p=a['load_P']('witness.json')
k,p0=b['coefficients']('witness.json')
need(set(k)==set(p) and all(p[e]==-k[e] for e in k),'spatial reconstruction')
need(a['ROWS']==b['rows'] and a['W_SCALE']==100000,'different rows')
r=a['build_profile'](a['ROWS'])
_,u=b['radial_system'](b['rows'],F(97,100))
need(len(r)==len(u)==72 and all(i==tuple(4*x for x in j) for i,j in zip(r,u)),'radial mismatch')
print('exact agreement',len(k),'monomials and',len(u),'quadratics')
# Independently check admissibility at the seams and vertices, with rigorous exponential upper bounds.
for x,y,z in [(F(2),0,0),(F(2),F(1,3),F(1,3)),(2,1,1),(2,2,0),(2,2,2),(F(4,3),)*3,(F(36,5),0,0)]:
    t=F(x*x+y*y+z*z)
    need(max(x,y,z)>=2 or x+y+z>=4,'admissibility')
    num=sum(v*(x*x*s*s)**i*(y*y*s*s)**j*(z*z*s*s)**l for (i,j,l),v in k.items())
    need(num>0,'sign at boundary')
    corr=b['radial_system'](b['rows'],F(97,100))[0](t,t)
    need(num>=p0*corr*b['exponential'](b['ceil'](1024*t*s*s)),'failed seam')
print('seven direct point checks passed')
# Direct counterexample to alpha=98/10^9. Bound J below without transcendental operations.
x,y,z=F(2),F(421,1250),F(421,1250)
t=x*x+y*y+z*z
P=sum(v*(x*x*s*s)**i*(y*y*s*s)**j*(z*z*s*s)**l for (i,j,l),v in k.items())
N=10**16
lo=b['isqrt'](int(t*N*N))
hi=lo+1
i=10*lo//N
need(i==10*hi//N,'knot')
A,B,C=u[i]
l,h=F(10*lo,N)-i,F(10*hi,N)-i
mini=min(A+B*l+C*l*l,A+B*h+C*h*h,A+B*(l+h)/2+C*l*h)
lower=mini/(200*F(hi,N)*10**10)
e=F(1)
for j in range(48,0,-1):e=1+e*s*s*t/j
need(0<P/p0<e*lower*F(98,10**9),'inflated correction')
print('alpha=98/10^9 falsified at an allowed square-face displacement')
