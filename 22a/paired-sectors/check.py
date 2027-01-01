"""Independent, tiny rational substitutions. No upstream proof is asserted."""
from fractions import Fraction as F
from math import factorial
# Scalar cross-check, Endpoints.md §3. Derive P and derivative directly, not from printed integer coefficients.
m,b,t,d,e,I,a=map(F,'1.635843697 .076970327 1.018564514 1.28960161 .0058 15.56035 .9298'.split())
D=d-e
for row in '''0 125/478 1646853956994 -595220070270
1.004 10000/38567 1647276775601 -75449993064
1.02142 1/4 1646798037808 -64948892484
1.026101 10/41 1646879426925 -55505525070
.968 531/2500 1647279184216 -19844881
.971 4/21 1647181580412 20403533549
1 10/61 1647218608888 48407492210'''.splitlines():
 q,y,v,s=map(F,row.split());P={0:m,1:b,2:t,4:-D}
 if q==0:P[4]-=I
 elif q>1:
  P[2]-=q;P[4]-=F('.0362')*I;P[7]=-F('14.657')
 else:
  for j in range(3):P[2+3*j]=P.get(2+3*j,0)-F('1.026101')*a**j/q
 p=sum(c*y**j for j,c in P.items())
 g=sum(j*c*y**(j-1) for j,c in P.items())
 assert int(p*10**12)==v and int(g*10**12)==s,(q,p,g)
 assert p+(-g*F('.022') if q==F('.968') else 0)<F('1.647281')
assert sum(F('5.3')**j/factorial(j) for j in range(14))>200
assert F('6.12025')**4*F('1.647286')**3<F('6271.678')<F('6271.689')<F(4,3)**4*(4*F('3.14159265'))**3
print('Endpoints.md seven pairs, Gaussian series and final separation passed')
