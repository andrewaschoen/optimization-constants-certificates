"""Finite-range rearrangement certificate. Python 3.10+, no dependencies."""
from math import factorial, comb, isqrt
from fractions import Fraction as F
import runpy
from pathlib import Path
base=Path(__file__).parent
angle=runpy.run_path(str(base/'weights.py'))
pkg=angle['pkg']
D=10**130
N=344
B=F(6)
def req(ok,*why):
    if not ok: raise ArithmeticError(str(why))
def val(a):
    if isinstance(a,V): return a
    x=F(a)*D
    return V(x.numerator//x.denominator,-(-x.numerator//x.denominator))
class V:
    __slots__=('l','r')
    def __init__(s,l,r):
        req(l<=r,'bad interval')
        s.l,s.r=l,r
    def __repr__(s):
        def out(x):
            return ('-' if x<0 else '')+str(abs(x)//10**13)+'.'+str(abs(x)%10**13).zfill(13)
        return '['+out(s.l*10**13//D)+','+out(-(-s.r*10**13//D))+']'
    def __add__(s,b):
        b=val(b)
        return V(s.l+b.l,s.r+b.r)
    __radd__=__add__
    def __neg__(s): return V(-s.r,-s.l)
    def __sub__(s,b):return s+-val(b)
    def __rsub__(s,b):return val(b)+-s
    def __mul__(s,b):
        if type(b)==int:
            return V(s.l*b,s.r*b) if b>=0 else V(s.r*b,s.l*b)
        b=val(b)
        a=(s.l*b.l,s.l*b.r,s.r*b.l,s.r*b.r)
        return V(min(a)//D,-(-max(a)//D))
    __rmul__=__mul__
    def __truediv__(s,b):
        if type(b)==int and b>0:return V(s.l//b,-(-s.r//b))
        b=val(b)
        req(b.l>0,'div')
        return s*V(D*D//b.r,-(-D*D//b.l))
    def __rtruediv__(s,b):return val(b)/s
    def __pow__(s,n):
        if n==0:return val(1)
        if n<0:return 1/s**(-n)
        a=s**(n//2)
        return a*a*s if n%2 else a*a
    def sqrt(s):return V(isqrt(D*s.l),isqrt(D*s.r)+1)
    def mag(s):return max(-s.l,s.r)
def atan(x):
    v=val(sum(F((-1)**i,x**(2*i+1)*(2*i+1)) for i in range(100)))
    return V(v.l,v.r+val(F(1,x**201*201)).r)
pi=16*atan(5)-4*atan(239)
zero=val(0)
def empty():return [zero]*(N+1)
def add(P,Q,c=1):return [u+c*v for u,v in zip(P,Q)]
def sumat(p,v):
    q=zero
    for t in reversed(p):q=q*v+t
    return q
def moment(P,v): # int_0^v p(s^2/B) w(s) ds
    ans=zero
    x=v*v/B
    for i in range(N,-1,-1):
        ans=ans*x+P[i]*(3*v**3/(2*i+3)-9*v**4/(4*(2*i+4))+3*v**6/(16*(2*i+6)))
    return ans
def berncheck(p,L,U,tgt):
    # exact lower polynomial for 0<=x<=1, Bernstein over [L,U]
    # shift using integer coefficients for x=(l + m*y)/d
    n=len(p)-1
    d=L.denominator*U.denominator
    l=int(L*d); m=int(U*d)-l
    a=[v.l*d**(n-i) for i,v in enumerate(p)]
    a[0]-=val(tgt).r*d**n
    # Taylor shift by l. Homogeneous integer Bernstein numerators up to factorial.
    for k in range(n):
        for j in range(n-1,k-1,-1): a[j]+=l*a[j+1]
    a=[z*m**i*factorial(i)*factorial(n-i) for i,z in enumerate(a)]
    b=[sum(a[j]*comb(i,j) for j in range(i+1)) for i in range(n+1)]
    stack=[(b,0,L,U)]
    while stack:
        b,j,l,u=stack.pop()
        if min(b)>0:continue
        req(j<18 and min(b[0],b[-1])>0,'sign',l,u)
        left=[];right=[]
        for k in range(n+1):
            left.append(b[0]<<(n-k));right.append(b[-1]<<(n-k))
            b=[x+y for x,y in zip(b,b[1:])]
        stack.extend([(left,j+1,l,(l+u)/2),(right[::-1],j+1,(l+u)/2,u)])
def build(pkg):
    R=pkg['R_min']; alpha=pkg['alpha_th']
    G=empty(); Gk=empty()
    H=[empty(),empty()]
    L=zero
    tail=0
    for j in (1,2):
        aa=pkg['a'+str(j)]; cc=pkg['c'+str(j)]
        m=2*j+1
        for i,(a,c) in enumerate(zip(aa,cc)):
            for b,d in zip(aa[:i+1],cc[:i+1]):
                y=a*b/(a+b)
                mult=1 if b==a else 2
                pre=((128*pi**2/5) if j==1 else (128*pi**2/21))*val(c*d*mult*y**(m+1))/val(a*b)**(j+1)/val(a*b).sqrt()
                for p,wt,g in [(m,pre,G),(m+1,pre*4*y,Gk)]:
                    L=L+(1 if p==m else alpha/R**2)*wt*val(F(factorial(2*p),4**p*factorial(p)))*pi.sqrt()/(2*val(y).sqrt())
                    term=wt*factorial(p)
                    for l in range(N+1):
                        g[l]=g[l]+term
                        term=term*(-4*y.numerator*B.numerator*(p+l+1))/(y.denominator*B.denominator*(2*l+2)*(2*l+3))
                    req(y*B<=50,'G range')
                    tail+=term.mag()
            for branch in range(2):
                poly=([1,-2] if j==1 else ([1,F(-8,3),F(4,3)]))
                req(a*B<=100,'H range')
                term=(16*pi/5 if j==1 else 8*pi/7)*c
                x=a*B
                for n in range(N+1):
                    for r,k in enumerate(poly):
                        t=term*val(k*x**r)
                        if n+r<=N: H[branch][n+r]=H[branch][n+r]+t
                        else:tail+=t.mag()
                    term=term*(-x.numerator)/(x.denominator*(n+1))
                tail+=term.mag()*sum(abs(k*x**r) for r,k in enumerate(poly))
    req(tail*10**20<D,'truncation',tail)
    print('Tail sinc coefficient',L)
    req(L.r<val(F(70,1000)).l,'frequency moment')
    v=val(F(5,2)).sqrt()
    m0=16/(3*pi)+16* (moment(add(G,H[1],-1),val(2))+moment(add(H[1],H[0],-1),v))/9
    m2=16*moment(Gk,val(2))/9
    print('Ball',m0,m2)
    return G,Gk,H,m0,m2
def radial(pkg):
    G,Gk,H,m0,m2=build(pkg)
    # u=s^2, x=u/B. Kernel pressure -(s^3 K')=8phi/3pi+2B x^2 (H'-G').
    for k in [0,pkg['alpha_th']/pkg['R_min']**2]:
        for l,r,f,i in [(F(0),F(1,24),F(55,1000),0),(F(1,24),F(35,100),F(963,1000),0),(F(35,100),F(5,12),F(963,1000),0),(F(5,12),F(1),F(963,1000),1)]:
            p=add(add(H[i],G,-1),Gk,-k)
            A=[8*f/(3*pi),zero]+[val(2*B)*j*p[j] for j in range(1,N+1)]
            berncheck(A,l,r,F(34,1000) if r<=F(35,100) else F(1,2000))
            if i:
                K=1/(3*pi)-sumat(p,val(4/B))
                print('Core edge before Gaussian, beta',k,K)
                req(K.l>val(F(162,1000)).r,'core value')
    return m0,m2
if __name__=='__main__': radial(pkg)
