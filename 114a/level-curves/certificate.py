"""Exact arithmetic for Curvature.md. Standard library. No searches or transcendental evaluation."""
from fractions import Fraction as F
from math import comb, factorial

def verify(claim):
    if not claim:
        raise ArithmeticError("failed exact bound")

def bessel_partial(x,k):
    return sum((-x*x/4)**i/factorial(i)**2 for i in range(k+1))

def polynomial_product(p,q):
    t=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            t[i+j]+=x*y
    return t

def bernstein(p,x,y):
    # Substitute r=x+(y-x)t and convert from powers of t to degree n Bernstein form.
    n=len(p)-1
    mono=[sum(p[i]*comb(i,j)*x**(i-j)*(y-x)**j for i in range(j,n+1)) for j in range(n+1)]
    return [sum(mono[j]*F(comb(k,j),comb(n,j)) for j in range(k+1)) for k in range(n+1)]

def bound(p,cap):
    for i in range(8):
        verify(max(bernstein(p,F(i,8),F(i+1,8)))<cap)

lo,hi=F(24048255,10**7),F(2405,1000)
verify(bessel_partial(lo,11)>0 and bessel_partial(hi,12)<0 and hi**2<8)
e,d=F(1,400),F(2,5)
z=hi*d/2
c=hi**2/4
k=2*d/hi
a=F(7,25)
verify(F(1,4)<lo*d/2<z<F(1,2))
verify(a*(1+k*(1-z))<=k)
m0=2/hi**2
m1=m0*k*(F(1,2)-z/3)
m2=m0*19*k*k/144
m=m0+m1+m2
verify(m>F(3898,10000))
P=[m-F(1,2)+d*d/12,0,F(1,2),0,-m0-d*d/12,-m1,-m2]
H=[sum(P[:i+1]) for i in range(6)]
verify(sum(P)==0 and polynomial_product(H,[1,-1])==P)
bound(H,F(67,100))
bound(polynomial_product(P,H),F(23,1000))
bound([F(1,4),F(1,4),F(5,4),F(-1,4),F(-1,4),F(-1,4)],F(101,100))
LP=F(124,10000)-F(67,100)*e
verify(LP>0 and LP**2>2*F(23,1000)*e)
LZ=F(774,10000)-F(5,2)*e
verify(LZ>0 and LZ**2>2*F(101,100)*e)
tr=k*(F(7,15)-2*z/15)*(1-8*e)
grad=(1-a*(F(1,3)-z/6))**2-(1-a*(1-z))**2*tr
verify(grad>0 and F(124,1000)**2>d**2*2*grad/16)
verify(d**4*c/12+hi*d**3/48<F(63,10000))
T=3*c*z
Y=3*c/4
verify(F(2043,1000)**2>2*T)
verify(F(159,100)**2>z+F(2043,1000))
R=(1+F(159,100))/(2*d)
verify(F(1652,10000)**2>e*(R**2+Y/(16*d*d)))
verify(3898-124-774-1240-63-1652==45)
verify(4*(1-e)/lo**2<F(689932,10**6)<F(8645081,12500000))
print("Contradiction gap > 45/10000. Upper bound < 0.689932.")
