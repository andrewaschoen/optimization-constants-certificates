"""Tiny exact moment and bound checks. Fractions only, no quadrature."""
from fractions import Fraction as F
from math import comb
lo, hi = F('3.14159'), F('3.14160')
q = F('1.2')
assert F('.95')*hi < 3
assert (hi/6)**2/30 < F('.01') and F(1,2)-(hi/6)**2/24 > F('.488')
assert F('1.733')**2 > 3
# 1+m-(.82-.09m)(1+sqrt(3)m) is positive using sqrt(3)<1.733.
s = F('1.733')
assert 2*F('.09')*s + 1+F('.09')-F('.82')*s < 0
assert 2-F('.73')*(1+s)>0
def P(i):
    return F(1,(3+i)*(4+i))
def Q(i):
    return F('.82')*P(i)-F('.09')*P(i+1)
def R(i):
    square = sum(comb(4,j)*F('.95')**j*Q(i+j) for j in range(5))
    strip = sum(comb(3,j)*F('.525')**(3-j)*F('1.425')**j*(Q(i+j)-Q(i+j+1)) for j in range(4))
    mixed=F('.495')*P(i+1)+F('.475')*sum((-1)**(j+1)*comb(4,j)*P(i+j) for j in range(1,5))
    return P(i)+mixed+(square+F('1.9')*strip)/8
mass=R(0)
mu=R(1)/mass
nu=F(2,3)*(1+mu/2-(mu-R(2)/mass)/4)
m2,m3=R(2)/mass,R(3)/mass
# Conditional M mean via 1/(1+m) = 1 - m/2 - m(1-m)/(2(1+m)).
# The reciprocal is at least 1/2+(1-m)/4 on the unit interval.
nu -= (mu-2*m2+m3)/12
cubic = (1+m3+((1+m2)/2)**2/nu)/12
U = hi + 2*(1+mu+nu) - cubic
Y = U + hi*(q*q-1)/6+hi*nu*(q-1)/3
T = lo*q*q + U/2
print('mass, means, cube allowance, areas, roots',*(float(x) for x in (mass,mu,nu,cubic,U,Y,T)),float(Y)**.5,float(T)**.5)
c = F(1,6)+7*nu/(48*q)
assert F('2.886')**2 > Y and F('2.9129')**2 < T
assert F('1.7724')**2 < lo
assert F('.95') < 3/hi
# 1.9 J^3 <= 1.5 T^4. J/T increases, so split at m=0.3.
assert F('1.9') < F('1.5')*(1+F('.95')*F('.3'))
assert F('1.9')*(F('.525')+F('1.425')*F('.3'))**3 < F('1.5')*(1+F('.95')*F('.3'))**3
K=hi*(q*q+2*q-3)/6
cmax=F(1,6)+F(7,48)/q
assert hi+6 < F('9.15')
assert F('9.15')+K < F('1.06')*(lo*q*q+F('9.15')/2)
assert cmax*F('1.06')**6 < 1
G=1/(Y**3*F('2.886')) - c/(T**3*F('2.9129'))
saving=2*lo*15*F('1.7724')/16*G*mass*F('.488')*(lo/6)**4/6
print('Certified lower expression (decimal display)',float(saving))
assert saving > F(601,10**8)
assert F('.656894')-F('.0072697')-F(601+10,10**8) == F('.64961819')
assert saving > F(6017,10**9)
