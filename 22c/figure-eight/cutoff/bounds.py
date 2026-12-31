"""Fixed-point arithmetic rounded outwards. Every scalar denotes an integer multiple of 1/N."""
from math import isqrt
from functools import lru_cache
N = 1<<42
def dn(a,b): return a//b
def up(a,b): return -((-a)//b)
def L(n,d=1): return n*N//d
def U(n,d=1): return up(n*N,d)
def ml(x,y): return x*y//N
def mu(x,y): return up(x*y,N)
def sl(x): return ml(x,x)
def su(x): return mu(x,x)
def rl(x): return isqrt(x*N)
def ru(x): return isqrt(x*N)+1
def al(x): # lower atan for 0<=x<=1
    assert 0<=x<=N
    y=L(x,N+ru(N+su(x)))
    z=L(y,N+ru(N+su(y)))
    assert 0<=z<=N//5
    return 4*sum(((-1)**k*z**(2*k+1))//((2*k+1)*N**(2*k)) for k in range(10))
def au(x): # upper atan
    assert 0<=x<=N
    y=U(x,N+rl(N+sl(x)))
    z=U(y,N+rl(N+sl(y)))
    assert 0<=z<=N//5
    return 4*sum(up((-1)**k*z**(2*k+1),(2*k+1)*N**(2*k)) for k in range(11))
pl=4*al(N)
pu=4*au(N)
@lru_cache(maxsize=65536)
def il(x): # lower arcsin for 0<=x<=1
    assert 0<=x<=N
    return 2*al(L(x,N+isqrt(N*N-x*x)+1))
@lru_cache(maxsize=65536)
def iu(x):
    assert 0<=x<=N
    return 2*au(U(x,N+isqrt(N*N-x*x)))
@lru_cache(maxsize=65536)
def E(x): # lower E(x)
    assert x>=N
    return max(0,rl(sl(x)-N)-pu//2+il(L(N,x)))
def eup(x):
    assert x>=N
    return ru(su(x)-N)-pl//2+iu(U(N,x))
def sinl(x):
    assert 0<=x<=2*N
    return sum(((-1)**k*x**(2*k+1))//(factorial(2*k+1)*N**(2*k)) for k in range(10))
def cosl(x):
    assert 0<=x<=2*N
    return sum(((-1)**k*N*x**(2*k))//(factorial(2*k)*N**(2*k)) for k in range(10))
def cosu(x):
    assert 0<=x<=2*N
    return sum(up((-1)**k*N*x**(2*k),factorial(2*k)*N**(2*k)) for k in range(11))
from math import factorial
def box(name, initial, ok, limit=1000000, minw=256):
    st=[tuple(initial)]; n=0
    while st:
        b=st.pop()
        n+=1
        if n>limit:
            print(name,'UNCERTIFIED (box limit)',b)
            return False
        if ok(*b):continue
        i=max(range(len(b)),key=lambda j:b[j][1]-b[j][0])
        lo,hi=b[i]; m=(lo+hi)//2
        if hi-lo<minw:
            print(name,'UNCERTIFIED at',b,[(l/N,h/N) for l,h in b])
            return False
        st.extend((b[:i]+(r,)+b[i+1:]) for r in [(lo,m),(m,hi)])
    print(name,n,'boxes PASS')
    return True
