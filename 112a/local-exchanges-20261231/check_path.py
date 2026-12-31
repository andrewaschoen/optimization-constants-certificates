"""Tiny rational checks for PATH.md. No external packages or quadrature."""
from fractions import Fraction as F
from math import comb

lo, hi = F('3.14159'), F('3.14160')
s2, S2, s3 = F('1.4142'), F('1.4143'), F('1.73205')
assert s2*s2 < 2 < S2*S2 and s3*s3 < 3
m0, q = F('.8'), F(1,4)
khi = 1-s3/2
assert (1+m0-khi)**2 > 1+m0**2+m0*S2
assert m0-F('.5') > 2-s3
for b in (m0, F(1)):
    assert 1+b*b-b/2 < s3*b
assert (F('.0396')+F('1.5')-q)**2 > F('1.5')**2-F(3,8)*s3+q*q
assert (m0+q-F('.0572'))**2 > m0*m0+q*q+m0*q*S2
assert m0*q*s2/2/(m0+q) > F('.134')
h = F('1.707')
assert h*h > 1+6/lo and h < F(16,9)
assert 7/(4*h*h)*(9*h/8-1) < F('.554')
K2 = (6*lo*F('.446')*15/16)**2*lo/(hi+6)**7
assert K2 > F('.006')**2
assert m0**3/48-hi/12 > -F('.252')
def moment(j):
    def J(i):
        return (1-m0**(i+1))/(i+1)
    return sum(comb(j,i)*(-F('.252'))**(j-i)*(J(i+2)-J(i+4))/2**i for i in range(j+1))
I = F('.0175')*moment(2)+F('.134')/3*moment(3)
print('Shape factor', I)
print('Certified increment using 0.006 prefactor', F('.006')*I, float(F('.006')*I))
assert F('.006')*I > F(15,10**8)
