"""Alternative rational checks for Spectrum.md and Geometry.md using the supplied cap."""
import sys
from fractions import Fraction as F
from math import comb,isqrt
p,q,m,T=725,281,128,3960
u=F(565788,10**6)
a=F(34593422,10**8)
v=a/(1-a)
L=16850076694*(1-a)
Z=F(121,25)
def need(b):
    if not b: raise ArithmeticError('comparison failed')
def G(n,x):
    return F(n,n+x)**128
def K(x):
    return G(q,x)*(1+F(256*x,q+x))
def row(x):
    return 1-u*G(p,x)-(1-u)*K(x)
need(row(1)<0)
need((1-u)*2*F(257,258)**131/q**2>u/p**2)
need(row(Z)<F(53,100))
tail=[(22910,F(25211532,10**8),1998059070),(23552,F(25205756,10**8),4975406960)]
cost=F(53,100)*L+sum(w*max(0,1-a-G(q,Z)+a*G(q,4*Z)) for q,a,w in tail)
need(cost<19725641835-13187485233)
al=1-F(535,p)
be=F(535,q)-1
c=be+F(256*535,q)
r=F(2*c-130*be,128*be*c)
s=F(19,1000)
l=Z/(535+Z)
def A(y):return u*(1-al*y)**-128
def B(y):return (1-u)*(1+c*y)*(1+be*y)**-129
def DA(y):return A(y)*128*al/(1-al*y)
def DB(y):return B(y)*(c/(1+c*y)-129*be/(1+be*y))
need(0<l<r<s<1)
for x in (l,r):
    need(A(r)+DA(r)*(x-r)+B(x)>F(156,100))
need(DA(s)+DB(s)>0)
need(A(s)+B(s)+(DA(s)+DB(s))*(r-s)>F(155,100)>1+v)
k=F(26999,27000)
for x,y,b in ((16,32,226000),(32,3952,181000)):
    for t in (x,y):
        credit=-k*L*row(F(t*t,T*T))
        print('negative credit',t,int(credit))
        need(credit+b>=240000)
need((1-k)*(19725641835-13187485233)>240000)
# Verify the actual lags using outward radical intervals.
class Interval:
    def __init__(self,l,h):self.l,self.h=l,h
    def __sub__(self,b):
        if isinstance(b,int):b=Interval(b,b)
        return Interval(self.l-b.h,self.h-b.l)
    def __rsub__(self,b):return Interval(b,b)-self
    def __rmul__(self,b):return Interval(b*self.l,b*self.h)
    def __truediv__(self,b):return Interval(self.l/b,self.h/b)
def root(n):
    den=10**12
    i=isqrt(n*den**2)
    return Interval(F(i,den),F(i+1,den))
c0=root(3)/3
w0,w1,w2=root(290)/32,root(1153)/100,root(37)/48
a0,b0=11*root(2)/32,13*root(2)/32
a1,b1=16*root(3)/100,23*root(3)/100
a2,b2=3*root(3)/48,4*root(3)/48
gaps=[(1,c0-w0),(1,b0-w0),(1,a0-w1-w2),(1,1-c0-w1),
      (2,b1-w1),(2,a1-2*w2),(5,a2),(5,b2-w2)]
need(all(z.l>F(1,70) for n,z in gaps))
g=F(13*771,725*T*T)
need(g/(1-4900*g)<F(9,10**7))
cost=sum(n*(z.h+F(9,10**7)/z.l) for n,z in gaps)
need(cost<F(985302,10**6))
print('total budget upper',float(cost))
def moment(n):
    root=F(isqrt(n*10**20)+1,10**10)
    return F(2,3)*F(314159265,10**8)*comb(256,128)*128/(4**128*T*root)/(1-F(14698,10**6))
gain=L*u*moment(p)+sum(w*(1-2*a)*moment(q) for q,a,w in tail)
need(3*gain/8<43196739 and gain<1589462319 and 5*gain/2<1626681822)
M=980274358168+240000+int(gain*k)
C=869878-240000
N=10**12
need(gain>870129 and M==980275468265)
for cap in map(int,sys.argv[1:]):
    n=(isqrt((M*N)**2+4*C*cap*N*N)-M*N)//(2*C)+1
    def P(t):return C*t*t+M*t*N-cap*N*N
    need(P(n-1)<0<P(n))
    print('binomial',int(gain*k),'C',C,'M',M,'cap',cap,'endpoint',n,'signs',P(n-1),P(n))
