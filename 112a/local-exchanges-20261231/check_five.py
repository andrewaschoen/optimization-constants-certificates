from fractions import Fraction as F
from math import comb
lo, hi = F('3.14159'), F('3.14160')
assert (F('1.8')-F('.135'))**2 > F('1.64')+F('.8')*F('1.4143')
assert F('1.73205')**2 < 3 and F('1.4143')**2 > 2
assert 1-F('1.73205')/2+F(1,4*(128+127)) < F('.135')
def J(n):
    return (1-F('.8')**(n+1))/(n+1)
M = sum(comb(3,i)*(-F('.252'))**(3-i)*(J(i+2)-2*J(i+4)+J(i+6))/2**i for i in range(4))
assert M == F(365948247,9765625000000)
print('Shape integral', M)
K2 = (4*lo*F('.135')*105/32)**2*lo/(hi+8)**9
for fraction in [F('.54625'), F('.0925')/3, F('.54625')+F('.0925')/3]:
    value2 = K2*(F(3,4*6)*fraction*M)**2
    print('Diagnostic square root',float(value2)**.5)
assert value2 > F(51,10**11)**2
