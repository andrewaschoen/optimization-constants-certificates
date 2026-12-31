"""Exact rational check for the five-point bridge. No quadrature."""
from fractions import Fraction as F
from math import comb
lo,hi = F('3.14159'),F('3.14160')
L=lo/6
q=F('1.35')

assert F('.5')-(hi/6)**2/24 > F('.488')
assert F('.5')-(hi/6+F('.5'))**2/24 > F('.456')
assert F('1.7724')**2<lo
# Combined angular integral, common 2*pi (rotation), 2 (A side), pi/3 (P)
# and pi/3 (D) and 1/3 (integrating deficits squared) outside.
def j(k):
    return (F(40,3+k)-F(16,4+k))/49
def old(k):
    return F(9,4)*F('.488')*L**3*j(k)+F(3,2)*F('.456')*sum(comb(3,i)*L**(3-i)*j(k+i)/2**i for i in [1,2,3])
def w(k):
    # Extra aperture e = a/2 - max(0, pi/2-theta) for delta in [-60,30].
    plus = F('.488')*L**3*j(k+1)/2
    plus += 3*F('.456')*sum(comb(2,i)*L**(2-i)*j(k+2+i)/(2**(2+i)*(i+1)*(i+2)) for i in range(3))
    return old(k) + F(3,2)/(2*L)*plus
R=w(0)
mu=w(1)/R
U=hi+2*(1+mu+F(4,3))-(1+w(3)/R+F(4,5))/12
W=2*mu+F('.586')*(mu+F(2,3))
Y=U+hi*(q*q-1)/6+hi*W*(q-1)/6
T=lo*q*q+U/2
c=F(1,6)+F(3,40)*W/q
print('mass, a, U, Y, T, roots',*(float(z) for z in [R,mu,U,Y,T]),float(Y)**.5,float(T)**.5)
A=4*lo*(lo/3)**2/3*R/4 *105*F('1.7724')/32
print('diagnostic',float(A)*(float(Y)**(-4.5)-float(c)*float(T)**(-4.5)))
# Independent direct primitive for both angular boxes, no aperture decomposition.
def direct(k):
    A=sum(comb(3,i)*L**(3-i)/2**i*(3*L*j(k+i)/4+j(k+i+1)/24) for i in range(4))
    B=L**3*(3*L*j(k)/4+j(k+1)/6)
    return 3*L*(F('.456')*A+F('.032')*B)+F('.488')*3*L**5*j(k)/4
for k in (0,1,3):
    assert direct(k)==(2*L)**2*w(k)/3
assert F('1.414')**2 < 2
assert F('3.1724')**2>Y and F('3.2124')**2<T
vmax=hi+8
assert vmax+hi*(q*q-1+4*(q-1))/6 < F('1.1')*(lo*q*q+vmax/2)
assert (F(1,6)+F(3,40)*4/q)*F('1.1')**7 < 1
G=1/(Y**4*F('3.1724')) - c/(T**4*F('3.2124'))
value=4*lo*direct(0)/4*105*F('1.7724')/32*G
print('Certified lower expression (decimal display)',float(value))
assert value>F(1870,10**8)
assert F('.656894')-F('.0072697')-F(1870+601+10,10**8)==F('.64959949')
