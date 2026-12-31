"""Whole-edge improvement at the middle vertex of an isolated triple."""
from fractions import Fraction as F
from math import comb
lo,hi=F('3.14159'),F('3.14160')
L=lo/6
q=F(27,20)
k=F(13,6)
assert F('.5')-(hi/6)**2/24>F('.488')
assert F('.5')-(hi/6+F('.5'))**2/24>F('.456')
assert F('.5')-(hi/6)**2/12>F('.476')
assert F('.5')-(hi/6+F('.5'))**2/12>F('.41')
def j(i):
    return (F(40,i+3)-F(16,i+4))/49
def J(i):
    base = (2*F('.488')+F(2,3)*F('.476'))*L**5*j(i)
    square = sum(comb(2,h)*L**(2-h)*j(i+h+1)/(2**(h+1)*(h+1)) for h in range(3))
    weighted = sum(comb(2,h)*L**(2-h)*j(i+h+2)/(2**(h+2)*(h+2)) for h in range(3))
    return base+3*L*(F('.456')*(2*L*square+weighted)+F('.41')*(L*square-L**3*j(i+1)/6))
R=J(0)
mu=J(1)/R
U=hi+2*(1+mu+F(4,3))-(1+J(3)/R+F(4,5))/12
W=2*mu+F(2,3)*(mu+F(2,3))
Y=U+hi*k*(q*q-1)/12+hi*W*(q-1)/6
T=lo*q*q+U/2
c=k/12+F(3,40)*W/q
A=4*lo*R/4*105*F('1.7724')/32
print('R, mean, area upper, Y, T, roots',*(float(z) for z in [R,mu,U,Y,T]),float(Y)**.5,float(T)**.5)
print('diagnostic',float(A)*(float(Y)**(-4.5)-float(c)*float(T)**(-4.5)))
assert F('1.7724')**2<lo
assert F('3.1844')**2>Y and F('3.2135')**2<T
umax=hi+8
wmax=F(10,3)
assert umax+hi*k*(q*q-1)/12+hi*wmax*(q-1)/6 < F('1.1')*(lo*q*q+umax/2)
assert (k/12+F(3,40)*wmax/q)*F('1.1')**7 < 1
G=1/(Y**4*F('3.1844'))-c/(T**4*F('3.2135'))
print('Certified lower expression (decimal display)',float(A*G))
assert A*G>F(2060,10**8)
assert F('.656894')-F('.0072697')-F(2060+1870+601+10,10**8)==F('.64957889')
# Pre-averaging in the angular variable permits larger k and w.
assert umax+hi*3*(q*q-1)/12+hi*4*(q-1)/6 < F('1.11')*(lo*q*q+umax/2)
assert (F(3,12)+F(3,40)*4/q)*F('1.11')**7 < 1
