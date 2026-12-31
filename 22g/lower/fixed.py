"""Closed rational enclosures. All endpoints are signed integers in units 10^-14.
No floating point operation belongs to this module.
"""
from math import isqrt
from functools import lru_cache

Q = 10**14

def up(n,d):
    return -((-n)//d)

class I:
    __slots__ = ('l','u')
    def __init__(self,lo,hi):
        assert type(lo) is int and type(hi) is int and lo<=hi
        self.l,self.u = lo,hi
    def __neg__(self):
        return I(-self.u,-self.l)
    def __add__(self,b):
        if type(b) is int:
            return I(self.l+Q*b,self.u+Q*b)
        return I(self.l+b.l,self.u+b.u)
    __radd__ = __add__
    def __sub__(self,b):
        if type(b) is int:
            return I(self.l-Q*b,self.u-Q*b)
        return I(self.l-b.u,self.u-b.l)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        if type(b) is int:
            if b>=0:
                return I(self.l*b,self.u*b)
            return I(self.u*b,self.l*b)
        if self.l>=0 and b.l>=0:
            return I(self.l*b.l//Q,up(self.u*b.u,Q))
        v=(self.l*b.l,self.l*b.u,self.u*b.l,self.u*b.u)
        return I(min(v)//Q,up(max(v),Q))
    __rmul__ = __mul__
    def __truediv__(self,b):
        if type(b) is int:
            assert b>0
            return I(self.l//b,up(self.u,b))
        assert b.l>0
        return I((Q*self.l)//(b.u if self.l>=0 else b.l),
                 up(Q*self.u,b.l if self.u>=0 else b.u))
    def __repr__(self):
        return 'I(%d,%d)'%(self.l,self.u)

def point(z):
    return I(z,z)

def R(n,d=1):
    assert d>0
    return I(Q*n//d,up(Q*n,d))

def lo(x):
    return point(x.l)
def hi(x):
    return point(x.u)
def absolute(x):
    return I(0 if x.l<=0<=x.u else min(abs(x.l),abs(x.u)),max(abs(x.l),abs(x.u)))
def positive(x):
    return I(max(x.l,0),max(x.u,0))
def sq(x):
    if x.l>=0:
        return I((x.l*x.l)//Q,up(x.u*x.u,Q))
    return absolute(x)*absolute(x)
def root(x):
    assert x.l>=0
    return I(isqrt(x.l*Q),isqrt(x.u*Q)+1)
def maxiv(a,b):
    return I(max(a.l,b.l),max(a.u,b.u))
def miniv(a,b):
    return I(min(a.l,b.l),min(a.u,b.u))

PI=I(314159265358979,314159265358980)
HALF=PI/2
ZERO=point(0)
ONE=point(Q)

@lru_cache(maxsize=18000)
def at(z):
    """sin and cos at one rational, 0 <= z/Q <= 1.571.
    Horner through degree 23 resp. 22. The next term is bounded by
    2^24/24! < 10^-14, also sufficient for 2^25/25!.
    """
    assert 0<=z<=157100000000000
    x=point(z)
    y=sq(x)
    s=c=ONE
    for j in range(22,0,-2):
        s=1-y*s/(j*(j+1))
        c=1-y*c/(j*(j-1))
    err=I(-1,1)
    return x*s+err,c+err

def sin(x):
    a=at(x.l)[0]
    if x.u==x.l:
        return a
    b=at(x.u)[0]
    return I(min(a.l,b.l),Q if x.u>=HALF.l else b.u)

def cos(x):
    return I(at(x.u)[1].l,at(x.l)[1].u)

def defect(x):
    """x-sin x is nondecreasing."""
    return I(x.l-at(x.l)[0].u,x.u-at(x.u)[0].l)

@lru_cache(maxsize=10000)
def atanh_at(z):
    """Odd series through degree 39 with geometric upper remainder."""
    assert 0<=z<=Q//2
    x=point(z)
    t=sq(x)
    acc=ZERO
    for j in range(39,0,-2):
        acc=R(1,j)+t*acc
    # sum of terms n>=41 bounded by 2^-41 * 4/(3*41) < 2/Q
    return x*acc+I(0,2)

def atanh(x):
    return I(atanh_at(x.l).l,atanh_at(x.u).u)
