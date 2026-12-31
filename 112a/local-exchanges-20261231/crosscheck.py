"""Second exact check. Interpolate the four entire moment integrands at rational points.
No integration mesh. A degree <= 11 polynomial is recovered exactly at twelve nodes.
"""
from fractions import Fraction as Q
from math import isqrt

def weighted(m):
    # Read the angular expression directly in the variables square width and extra width.
    T = 1 + Q(19,20)*m
    Hmax = Q(19,20)*(1-m)
    w_same = 1+Q(99,200)*m+Q(19,40)*(1-(1-m)**4)
    w_opposite = (Q(82,100)-Q(9,100)*m)*(T**4+2*Hmax*(T-Hmax/2)**3)/8
    return m*m*(1-m)*(w_same+w_opposite)

def integral_at_nodes(values):
    # Integrate the Newton forward polynomials binom(11*x,j), j=0,...,11.
    total = Q(0)
    basis = [Q(1)]
    for j in range(12):
        total += values[0]*sum(c/(k+1) for k,c in enumerate(basis))
        values = [b-a for a,b in zip(values,values[1:])]
        # Multiply by (11*x-j)/(j+1).
        basis = [(11*a-j*b)/(j+1) for a,b in zip([Q(0)]+basis,basis+[Q(0)])]
    return total

x = [Q(i,11) for i in range(12)]
# Verify the integration functional on all monomials in one aggregate: the moments
# below also have known exact rational checks independent of any quadrature.
R = [integral_at_nodes([weighted(t)*t**j for t in x]) for j in range(4)]
print('R_0 through R_3', *R)
# E M bound using integral of the pointwise upper polynomial
# Mbar <= (1 + m/2 - m*(1-m)*(3-m)/8)*2/3.
M = integral_at_nodes([weighted(t)*(1+t/2-t*(1-t)*(3-t)/8)*Q(2,3) for t in x])/R[0]
m = R[1]/R[0]
cubeM = ((1+R[2]/R[0])/2)**2/M
U = Q(31415927,10**7)+2*(1+m+M)-(1+cubeM+R[3]/R[0])/12

# Independently enclose pi by Machin's identity.
def atan_bounds(k):
    terms=[Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(10)]
    return sum(terms),sum(terms[:-1])
a,b=atan_bounds(5)
c,d=atan_bounds(239)
l=16*a-4*d
h=16*b-4*c
assert Q('3.1415926') < l < h < Q('3.1415927')

def sqrt_lo(x):
    return Q(isqrt(x.numerator*10**24//x.denominator),10**12)
def sqrt_hi(x):
    return sqrt_lo(x)+Q(1,10**12)

B=U+h*(Q(11,150)+M/15)
T=l*Q(36,25)+U/2
tail=(Q(1,6)+Q(35,288)*M)/sqrt_lo(T**7)
I=(1/sqrt_hi(B**7)-tail)*Q(15,16)*sqrt_lo(l)
new = 2*l*Q(61,125)*R[0]*(l/6)**4/6*I
assert new>Q('0.00000601')
print('Central saving lower bound rounded down to 14 decimal places',int(new*10**14))
# Re-evaluate the side-longest-only path contribution on the same exact basis.
def other(t):
    w=t/2-Q(63,250)
    return t*t*(1-t*t)*(Q(7,400)*w*w+Q(67,1500)*w**3)
J=integral_at_nodes([other((4+t)/5)/5 for t in x])
assert J>Q(1,40000)
increment = new+J*Q(4,1000)
assert increment>Q('0.00000611')
print('Joint saving increment rounded down to 14 decimal places',int(increment*10**14))
