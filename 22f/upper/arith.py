"""Outward fixed-point arithmetic and sparse second-order Taylor coefficients."""
from math import isqrt
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('enable checks')
S=1<<160
def fl(n,d):return n//d
def ce(n,d):return -((-n)//d)
class Iv:
    __slots__=('a','b')
    def __init__(self,a,b):
        assert type(a)==type(b)==int and a<=b
        self.a,self.b=a,b
    def __repr__(self):
        return f'[{self.a/S:.12g},{self.b/S:.12g}]'
    def report(self,n=24):
        return (self.a*10**n//S,ce(self.b*10**n,S))
    def mid(self):return Q(self.a+self.b,2*S)
    def widen(self,t):
        h=iv(t).b
        assert h>=0
        return Iv(self.a-h,self.b+h)
    def inside(self,T):return self.a>T.a and self.b<T.b
    def __bool__(self):return bool(self.a or self.b)
    def __neg__(self):return Iv(-self.b,-self.a)
    def __abs__(self):return Iv(0 if self.a<=0<=self.b else min(abs(self.a),abs(self.b)),max(abs(self.a),abs(self.b)))
    def __add__(self,v):
        if type(v)==Jet:return NotImplemented
        v=iv(v)
        return Iv(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __sub__(self,v):return self+(-v)
    def __rsub__(self,v):return -self+v
    def __mul__(self,v):
        if type(v)==Jet:return NotImplemented
        if type(v)==int:
            if v>=0:return Iv(v*self.a,v*self.b)
            return Iv(v*self.b,v*self.a)
        v=iv(v)
        a,b,c,d=self.a,self.b,v.a,v.b
        nums=(a*c,a*d,b*c,b*d)
        return Iv(min(nums)//S,ce(max(nums),S))
    __rmul__=__mul__
    def inv(self):
        assert self.a>0 or self.b<0
        return Iv(S*S//self.b,ce(S*S,self.a))
    def __truediv__(self,v):
        if type(v)==Jet:return NotImplemented
        if type(v)==int and v>0:return Iv(self.a//v,ce(self.b,v))
        return self*iv(v).inv()
    def __rtruediv__(self,v):return self.inv()*v
    def sqrt(self):
        assert self.a>0
        return Iv(isqrt(self.a*S),1+isqrt(self.b*S))
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        return powi(self,n)
def iv(a):
    if type(a)==Iv:return a
    if type(a)==int:return Iv(a*S,a*S)
    assert type(a) in (str,Q)
    q=Q(a)
    return Iv(q.numerator*S//q.denominator,ce(q.numerator*S,q.denominator))
Z=iv(0)
U=iv(1)
def span(a,b):return Iv(iv(a).a,iv(b).b)
def hull(a,b):return Iv(min(a.a,b.a),max(a.b,b.b))
def powi(x,n):
    assert type(n)==int and n>=0
    if not n:return U
    if n==1:return x
    t=powi(x,n//2)
    return t*t if n%2==0 else t*t*x
# Jet uses unscaled polynomial coefficients. Repeated-index second
# coefficients must be doubled to extract true diagonal derivatives.
class Jet:
    __slots__=('q',)
    def __init__(self,q):
        self.q={k:v for k,v in q.items() if v}
    def val(self):return self.q.get((),Z)
    def grad(self,n):return [self.q.get((i,),Z) for i in range(n)]
    def hess(self,n):return [[self.q.get((min(i,j),max(i,j)),Z)*(2 if i==j else 1) for j in range(n)] for i in range(n)]
    def __neg__(self):return Jet({k:-v for k,v in self.q.items()})
    def __add__(self,x):
        q=self.q.copy()
        if type(x)==Jet:
            for k,v in x.q.items():q[k]=q.get(k,Z)+v
        else:q[()]=q.get((),Z)+x
        return Jet(q)
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if type(x)!=Jet:return Jet({k:v*x for k,v in self.q.items()})
        q={}
        for a,b in self.q.items():
            for c,d in x.q.items():
                if len(a)+len(c)>2:continue
                k=a+c if not a or not c or a<=c else c+a
                q[k]=q.get(k,Z)+b*d
        return Jet(q)
    __rmul__=__mul__
    def compose(self,f,df,d2):
        u=Jet({k:v for k,v in self.q.items() if k})
        return f+df*u+(d2/2)*(u*u)
    def inv(self):
        b=self.val().inv()
        return self.compose(b,-b*b,2*b*b*b)
    def sqrt(self):
        b=self.val().sqrt()
        f=b.inv()
        return self.compose(b,f/2,-(f**3)/4)
    def __truediv__(self,v):
        if type(v)==int:return Jet({k:t/v for k,t in self.q.items()})
        if type(v)==Jet:return self*v.inv()
        return self*iv(v).inv()
    def __rtruediv__(self,v):return self.inv()*v
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        return powi(self,n)
    def inside(self,t):
        return all(self.q.get(k,Z).inside(t.q.get(k,Z)) for k in set(self.q)|set(t.q))
    def inflate(self,t):
        q={}
        for k in set(self.q)|set(t.q):
            if t.q.get(k,Z).inside(self.q.get(k,Z)):
                q[k]=self.q.get(k,Z)
                continue
            b=hull(self.q.get(k,Z),t.q.get(k,Z))
            h=(b.b-b.a)//6+16
            q[k]=Iv(b.a-h,b.b+h)
        return Jet(q)
def var(x,i):return Jet({():iv(x),(i,):U})
J0=Jet({})
def atanf(v):
    """arctan(sqrt(a))/sqrt(a), via adjacent sums and exact derivatives."""
    a=v.val()
    assert 0<a.a and a.b*4<S
    t=U
    s=Z
    for j in range(71):s=s+t/(2*j+1);t=-t*a
    f=hull(s,s+t/143)
    g=(1+a).inv()
    df=(g-f)/(2*a)
    d2=(-g*g-3*df)/(2*a)
    return v.compose(f,df,d2)
