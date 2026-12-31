"""Only rational arithmetic for STAR.md. No geometry or numerical integration."""
from fractions import Fraction as F
from math import factorial

def C(n, x):
    return sum((-1)**j * x**(2*j)/factorial(2*j) for j in range(n//2 + 1))

def f(t, n, pi):
    return 2-2*C(n,(120-t)*pi/360)

lo, hi = F('3.14159'), F('3.14160')
a, R = F('1.04'), F('3.54')
assert C(8,62*lo/180) < 1/(2*a)
assert f(69,8,lo) > F('0.1945')
assert a*f(66,6,hi) < F('0.227')
assert f(64,8,lo) > F('0.234')
s, t = F('1.73205'), F('2.4453')
assert s**2 < 3 and t**2 < F('2.50')**2-a*a/4
assert a*(2-s) < F('0.279')
assert (1-s/2)*a+F('2.50')-t < F('0.1941')
h = (a*a-1)/2
value = 4*h**3*2*105/(10*60**2*90*32*R**9)
assert value > F(6,10**15)
print('All-scale strict lower bound', value)
# Restrict to (1/4,1/3). pi*R^2/9 < 5, exp(5)<3^5.
assert hi*R**2/9 < 5
bounded = F(4,10)*h**3*2*lo**4/(60**2*90) * F(1,12*4**8*3**5)
print('Fixed-radius strict lower bound', bounded, float(bounded))
