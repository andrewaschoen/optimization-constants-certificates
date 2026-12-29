"""Local cancellation certificate for A=232/25 (also bounds A=8.84562) and g=0.

Usage: python3 -I -B check_local.py
The multiplier on the pair integral of S is A times 4/(3 pi).
"""
from fractions import Fraction as F
from math import factorial, isqrt


D = 1 << 160

class I:
    """Endpoints are integers in units of 1/D. Arithmetic rounds out."""
    __slots__ = ('lo','hi')
    def __init__(self, lo, hi):
        if lo > hi: raise ArithmeticError("empty interval")
        self.lo, self.hi = lo, hi
    def __neg__(x): return I(-x.hi,-x.lo)
    def __add__(x,y):
        y = iv(y)
        return I(x.lo+y.lo,x.hi+y.hi)
    __radd__ = __add__
    def __sub__(x,y): return x+(-iv(y))
    def __rsub__(x,y): return iv(y)+(-x)
    def __mul__(x,y):
        y = iv(y)
        z = (x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi)
        return I(min(z)//D,-((-max(z))//D))
    __rmul__ = __mul__
    def __truediv__(x,y):
        y = iv(y)
        if y.lo <= 0: raise ArithmeticError("nonpositive denominator")
        return x*I(D*D//y.hi,-((-D*D)//y.lo))
    def __rtruediv__(x,y): return iv(y)/x
    def __pow__(x,n):
        if n<0: return 1/(x**(-n))
        if n==0: return iv(1)
        if n==1: return x
        v=x**(n//2)
        return v*v if n%2==0 else v*v*x
    def upper(x): return I(x.hi,x.hi)
    def lower(x): return I(x.lo,x.lo)
    def __str__(x):
        def fmt(z):
            a,b=divmod(abs(z),10**12)
            return ("-" if z<0 else "") + str(a)+"."+str(b).zfill(12)
        return "["+fmt(x.lo*10**12//D)+","+fmt(-((-x.hi*10**12)//D))+"]"

def iv(x):
    if isinstance(x,I): return x
    if type(x) is int: return I(x*D,x*D)
    v=F(x)*D
    return I(v.numerator//v.denominator,-((-v.numerator)//v.denominator))

def require(p,msg):
    if not p: raise ArithmeticError(msg)

def atan_recip(m):
    v=sum((F((-1)**i,(2*i+1)*m**(2*i+1)) for i in range(44)),F(0))
    return iv(v) + I(0,iv(F(1,89*m**89)).hi)

pi=16*atan_recip(5)-4*atan_recip(239)
pi2=pi*pi
norm=4/(3*pi)
ONE=iv(1)
ZERO=iv(0)
def horner(p,x):
    y=ZERO
    for b in reversed(p): y=y*x+b
    return y

# sin on [0,pi/2], alternating next term bounds the error.
sin_coef=[iv(F((-1)**n,factorial(2*n+1))) for n in range(24)]
def sin_small(x):
    require(0<=x.lo<=x.hi<=2*D,"sin domain")
    return x*horner(sin_coef,x*x)+I(0,iv(F(2**49,factorial(49))).hi)

# X-ray of S is overlap/π² of two unit disks. The two positive-tail
# series give rigorous lower bounds, one on each side of d=2.
def psi_tables(N=36):
    near, far=[],[]
    b=F(1)
    sin_moment=F(2,3)     # integral sin^(2n+3) on [0, pi/2]
    root_moment=F(64,15)  # integral r^(2n+3) sqrt(4-r²) on [0,2]
    for n in range(N):
        near.append(iv(8*b*sin_moment/((2*n-1)*(2*n+1)*4**n))/pi2)
        far.append(iv(4*b*root_moment/(2*n+3))/pi2)
        sin_moment*=F(2*n+4,2*n+5)
        root_moment*=F(8*(n+2),2*n+7)
        b*=F(2*n+1,2*n+2)
    return near,far

near,far=psi_tables()
def psi_lower(d):
    # monotone in d, so using upper endpoint is safe
    d=d.upper()
    if d.hi<=2*D: return (1+d*horner(near,d*d)).lower()
    v=1/d
    return (v**3*horner(far,v*v)).lower()

def circle_excess(N=4096):
    # b_n=binom(2n,n)/4^n <= 1/sqrt(3n+1). The omitted sum
    # is at most 2/(9 sqrt(3) N^(3/2)).
    b=ONE
    v=ZERO
    for n in range(1,N+1):
        b=b*(2*n-1)/(2*n)
        v=v+b**3/(n+1)
    return (v+I(0,iv(F(2,9*N*isqrt(3*N))).hi))/pi

def check(N=4096):
    A=iv(F(232,25))
    step=pi/N
    u=[i*step for i in range(N+1)]
    q=[v*v for v in u]
    chord=[2*sin_small(v/2) for v in u]
    chord2=[t*t for t in chord]

    # K_S upper bound from -S'(sqrt(q))/(2 sqrt(q)) at q=chord².
    # For u>2 we also have an independent secant estimate.
    K=[None]
    for i in range(1,N):
        r=chord[i]
        v=chord2[i]
        L=(1-v/4+pi*r/4)/(pi**3*v)
        if u[i].lo > 2*D:
            B=(4-v)/(4*pi2*r*(q[i]-v))
            if B.hi<L.hi: L=B
        K.append((norm*(A*L)).upper())
    tail0=ZERO
    tail1=ZERO
    raw=ZERO
    worst=0
    for i in range(N-1,-1,-1):
        lo,hi=u[i],u[i+1]
        if i:
            tail0=tail0+step*K[i]
            tail1=tail1+step*K[i]*(lo+hi)/2
            if i==N-1:
                # tan(h/2) <= 2/(pi-h)
                exc=4*step*K[i]
            else:
                tan_bound=chord[i+1]/chord[N-i-1]
                exc=4*tan_bound*(tail1-lo*tail0)
        else:
            # On this bin tan(h/2)<=h, K_S(v)<=1/(7v²).
            # h integral_h^step (v-h)/v² dv <= step.
            exc=4*step*(tail1+norm*(A/7))
        psi=psi_lower(hi)
        require(psi.lo>0 and exc.hi<2*psi.lo,
                "self term insufficient on bin "+str(i)+" ratio "+str(exc/(2*psi)))
        worst=max(worst,(exc/(2*psi)).hi)
        # cos(lo)-cos(hi) from the half-chord table
        raw=raw+psi*(chord2[i+1]-chord2[i])
    circ=circle_excess()
    fm=raw-norm*(A*circ)
    print("Grid",N)
    print("Upper bound for local ratio E/(2 Psi)",I(worst,worst))
    print("Lower bound for 2 integral Psi(h) sin(h) dh",raw.lower())
    print("Enclosed circle excess",circ)
    print("Lower bound for C_FM",fm.lower())
    require(fm.lo>=iv(F(103759,100000)).hi,"target missed")

if __name__=='__main__':
    check()
