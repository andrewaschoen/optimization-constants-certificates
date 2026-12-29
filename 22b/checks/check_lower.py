"""Rational inequalities for Section 14 of Alternating crossings without a slab."""
from fractions import Fraction as F
from math import isqrt

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def lower_root(x):
    # The exact floor of 10^12 sqrt(x) is isqrt(floor(10^24 x)).
    return F(isqrt((10**24 * x.numerator) // x.denominator), 10**12)

def upper_root(x):
    return lower_root(x) + F(1, 10**12)

def atan_part(d, terms):
    return sum(F((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(terms))

pi = F('3.14159')
require(16*atan_part(5,6)-4*atan_part(239,3) > pi, "Machin lower")
a, B, r, T, k = map(F, ('1.75360', '1.9234', '.32861', '7.9', '1.77'))
m = a/2
d = m-r
require(a*a + B*B/4 < 4, "fine diameter")
require(d*d + B*B < 4 and d > 0, "horizontal gap")
require((m+r)**2 + (B-r)**2 < 4, "switch wall strip")
require(0 < a*a + r*r < 4, "short chord")
height = 1 - lower_root(1-(a*a+r*r)/4)
require(B*B + height**2 < 4, "switch height")
U = F('.114')
require(m*m+B*B < (2+U)**2, "angle range")
require((2+U)**2 + k*U*(4+U)**2 < T and 4*U < 1, "partner sublevel")
require(T/(1+k) < pi*pi and m*m/4 < F(2,3), "arc exclusion and convexity")
C = 1 + k/2
moment = (F(8,15)*(T+C)**2*upper_root(T+C) - F(4,3)*T*lower_root(T))
moment /= (T-4)*lower_root(1+k)
require(moment < F('20.05'), "partner budget")
print("Moment upper", moment)

# For e=0 and e=1 bound the two endpoint integrands. For all u in
# [lo, hi], both x=h(u) and x=m use the same lower bound on D.
N = 50000
require((U*N).denominator == 1, "mesh")
cap = F('.07920')
for e in (0, 1):
    b = (1-e)/pi + F(e,2)
    c = 2/pi-b
    worst = (F(0),-1)
    for i in range(int(U*N)):
        lo, hi = F(i,N), F(i+1,N)
        D = 2+lo
        h0 = lower_root(D*D-B*B)
        h1 = upper_root((2+hi)**2-B*B)
        length = max(F(0), m-h0)
        if not length:
            continue
        root = lower_root(1-4*hi)
        flat = 4*upper_root(hi)/(pi*D)
        def integrand(x0,x1,y0,y1):
            return max(flat, (b*x1/y0 + 4*c*hi*y1/(x0*root))/D)
        left = integrand(h0,h1,B,B)
        right = integrand(m,m,lower_root(D*D-m*m),upper_root((2+hi)**2-m*m))
        budget = (T-(2+hi)**2-k*hi*(4+hi)**2+k*e/4)/(T-4)
        require(budget > 0, "positive budget")
        ratio = (length/r)**2*(2*left+right)/(3*budget)
        require(ratio < cap, ("angular estimate",e,i,ratio))
        worst = max(worst,(ratio,i))
    print("e =",e,"maximum majorant on index",worst[1],"below",
          F(int(worst[0]*10**8)+1,10**8))
rate = 1/(2*a)+1/(2*B)+F('20.05')*cap*r*r/(4*pi*a*B)
require(1/rate > F('1.82106'), "lower bound")
print("PASS. Reciprocal cost lower", 1/rate, "> 1.82106")

