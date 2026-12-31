"""Separate rational-interval replay. No imports from the first checker.
Use rational Taylor polynomials at the midpoint and a Lipschitz allowance.
Derive the last supporting planes by differentiating the value expression.
"""
from fractions import Fraction as F
from math import isqrt, factorial
from functools import lru_cache

N=10**23
class Box:
    def __init__(self,x,y=None):
        a=F(x)
        b=a if y is None else F(y)
        assert a<=b
        self.a=F((a*N)//1,N)
        self.b=F(-((-b*N)//1),N)
    def __repr__(self):
        return f"[{int(self.a*N)}, {int(self.b*N)}] / 10^23"
    def __neg__(self):
        return Box(-self.b,-self.a)
    def __add__(self,z):
        if isinstance(z,Jet): return NotImplemented
        z=box(z)
        return Box(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return -self+z
    def __mul__(self,z):
        if isinstance(z,Jet): return NotImplemented
        z=box(z)
        p=[x*y for x in (self.a,self.b) for y in (z.a,z.b)]
        return Box(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,z):
        if isinstance(z,Jet): return NotImplemented
        z=box(z)
        assert z.a>0
        return self*Box(1/z.b,1/z.a)
    def __rtruediv__(self,z):return box(z)/self
    def __pow__(self,n):
        assert n==2
        return self*self

def box(x):return x if isinstance(x,Box) else Box(x)
def gt(x,y=0):
    assert box(x).a>box(y).b,(x,y)
def mag(x):return Box(max(abs(x.a),abs(x.b)))
def sqrt(x):
    z=box(x)
    assert z.a>=0
    return Box(F(isqrt((z.a*N*N)//1),N),F(isqrt((z.b*N*N)//1)+1,N))

@lru_cache(None)
def series(a,b,kind):
    z=(a+b)/2
    assert abs(z)<3
    if kind==2:
        assert abs(z)<=F(1,2)
        p=sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(42))
        error=abs(z)**85/85
    else:
        p=sum((-1)**i*z**(2*i+kind)/factorial(2*i+kind) for i in range(21))
        error=abs(z)**(42+kind)/factorial(42+kind)
    r=(b-a)/2+error
    return Box(p-r,p+r)

class Jet:
    def __init__(self,x,g=(0,0,0)):
        self.x=box(x)
        self.g=tuple(map(box,g))
    def __add__(self,z):
        z=jet(z)
        return Jet(self.x+z.x,[a+b for a,b in zip(self.g,z.g)])
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,[-a for a in self.g])
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return z+(-self)
    def __mul__(self,z):
        z=jet(z)
        return Jet(self.x*z.x,[a*z.x+self.x*b for a,b in zip(self.g,z.g)])
    __rmul__=__mul__
    def __truediv__(self,z):
        z=jet(z)
        val=self.x/z.x
        return Jet(val,[(a-val*b)/z.x for a,b in zip(self.g,z.g)])
    def __rtruediv__(self,z):return jet(z)/self

def jet(z):return z if isinstance(z,Jet) else Jet(z)
def c(x):
    if isinstance(x,Jet):return Jet(c(x.x),[-s(x.x)*a for a in x.g])
    return series(x.a,x.b,0)
def s(x):
    if isinstance(x,Jet):return Jet(s(x.x),[c(x.x)*a for a in x.g])
    return series(x.a,x.b,1)
def at(x):return series(x.a,x.b,2)
def tan(x):return s(x)/c(x)
def q(x):return tan((half-x)/2)
def h(x):return k*x+2*q(x)-m
def phi(x):return k*x+g*h(x)
def variable(x,i):return Jet(x,[int(i==j) for j in range(3)])

r=Box
half=2*(at(r(1)/2)+at(r(1)/3))
k=sqrt(3)/half
F0=k*at(sqrt(k-1))-sqrt(k-1)
T=r('3.363')
m=sqrt(3)-2*F0
K=2*T+4*F0
S=K-4*m
S0=S-2*F0
g=r('7.5')
sig=r('.877')
rho=r('.48')
lo=r('.70')
hi=r('1.25')

def selection():
    gt(2*sqrt(3),T)
    gt(r('3.09')*k,T+2*F0)
    gt(half+r('1.52'),'3.09')
    gt(r('1.96'),sqrt(1+(T/2)**2))
    gt(2*c(r('.570')),T/2)
    def star(z):return k*z+2*c(z)-1/(2*c(z))-m
    gt('3.350',K-2*sqrt(3))
    for adj in (0,star(r('.10'))):gt(4*q(r('1.52'))+2*m+adj,'3.350')
    gt(2*sqrt(4*c(r('.10'))**2-1)+2*m,2*T)
    for a,b,d in [('1.44','1.44','1.50'),('1.77','.630','1.90')]:
        gt(2*c(r(b)/2),d)
        gt(k*r(a)-2*F0,d)
    gt(2*c(r('.570')/2),'1.90')
    gt(star(r('.40')),2*F0)
    gt(2*F0,'.04299')
    gt(2*c(half/6)+4/sqrt(3),4)
    gt(2*m-2*F0,'3.335')
    gt(r('3.335')+r('3.40'),2*T)
    for lam,a,b in [(r(1),'0','.15'),(r(1)/3,'.15','.40')]:
        gt(1+lam,k*(1-lam))
        for x in [r(a),r(b)]:
            f=2*c(x)
            gt(sqrt((f**2-1)*((1+lam)**2-((1-lam)/f)**2))+(1-lam)*(k*x+m),'3.40')
    z=2*c(r('.40'))
    p=r('.36')
    gt(1/z,'.534')
    gt('3.5',sqrt(z**2*(1+p**2)-1)+p+z-1/z)
    gt(2*(r('.534')-p)**2/r('3.5'),S0)
    gt(sqrt(1+p**2),'1.062')
    gt(k,'1.031')
    gt(r('2.062')*c((hi-half/3)/2)+2*F0,k*(hi+half/3)+S0)
    gt('.055754',S)
    gt('.012761',S0)
    gt(h(r('1.50'))+h(r('.60')),'.055754')
    gt(1+half/3,'1.50')
    gt('1.60',half)
    gt(2*c(r('.50'))-T/2,'.07')
    gt('.14',k-1)
    print('PASS selection, crossing groups and depth',S,S0)

def near():
    gt(1,sig**2+rho**2)
    gt('3.615071',(K+g*r('.055754'))/2)
    gt(h(r('1.50')),'.03575')
    gt(h(r('1.35')),'.020004')
    gt(c(r('1.35')),r('.055754')/2)
    gt(sig+g,rho*tan(r('1.50')))
    gt(rho*tan(r('1.08')),sig)
    gt(sig,rho*tan(r(1)))
    gt(r('11.25'),(1+g)*k+rho+r('3.75')-3*sig)
    gt(r('3.75'),r('1.96')*sig)
    z=variable('1.45',0)
    neg=phi(half)+rho+phi(z)+r('1.96')*(sig*c(z)-rho*s(z))
    gt(neg.g[0])
    gt(neg.x-neg.g[0]*r('.45'),'3.625')
    gt((r('3.75')-sig)*c(r('1.08')),1)
    table=['1.164','1.425','1.634','1.812','1.970']
    for j,y in enumerate(['.910','.757','.677','.606','.550']):
        t=variable(y,0)
        V=phi(t)+sig*c(t)-rho*s(t)+rho*j*tan(t)/2
        gt(V.x-V.g[0]**2/2,table[j])
    gt(sqrt(3)+15*F0+rho,'2.53449')
    gt('1.87260',(g+1)*k-g)
    rows=[('1.164','1.921','.389'),('1.216','1.713','.696'),
          ('1.278','1.589','.781'),('1.338','1.509','.823')]
    for i,row in enumerate(rows):
        I,H,y=map(F,row)
        for j in (i,i+1):assert I+(H-F('.877'))*j/4==F(table[j])
        a,b,d,e=I+F('2.53449'),H-F('1.87260'),-F('.24'),F('.625')-H/6
        l,u=y-F('.001'),y+F('.001')
        def deriv(t):return b+2*d*t+3*e*t*t
        assert e>0 and d+3*e*l>0 and deriv(l)<0<deriv(u)
        assert a>F('3.69') and a+b*l+d*l*l+e*l**3+deriv(l)*(u-l)>F('3.616')
    print('PASS signed alternatives, rational cubic minima')

def cap():
    for z in [lo,hi]:gt(h(z),S0)
    gt(q(lo)**2,k-1)
    gt(k-1,q(r('1.16'))**2)
    gt(2*h(r('1.16')),S0)
    gt(2*c((hi-lo)/2),S*tan(hi)/2+T/2)
    gt(1-2*q(lo),S0)
    gt(F0,S0)
    gt(q(lo)-1/tan(2*lo),'.292')
    gt(tan(lo),q(lo)+r('.22'))
    gt(q(hi),'.161')
    kap=r('.29')
    gt(2*q(hi)/(1+q(hi)**2+r('.44')*q(hi)),kap)
    gt(kap*r('.22')**2,S0)
    t,L,v=r('1.8'),r('1.7'),r('.9')
    R=sqrt((1+L)**2-v**2)
    W=sqrt(4-t**2)+R
    a1,a2=r('2.15'),r('1.90')
    for z in (lo,hi):
        gt(t*(s(z)+c(z)*tan(lo)),a1)
        gt(W*c(z)+v*s(z),a2)
    gt('.085',sum(a-sqrt(a**2-r('.4')**2) for a in [a1,a2]))
    gt(R*c(hi)-v*s(hi),'-.052')
    gt(R*c(r('1.16'))-v*s(r('1.16')))
    gt('5.5',t*tan(hi))
    gt((2*(45-L)-r('5.5'))*r('.07'),46*(k-1))
    gt('.063',(1+r('1.4')**2+r('.4')**2)/(4*(45-L)*kap))
    gt('6.3',1/c(r('1.16'))**2)
    gt(((45-L)/2-W)*c(hi)-v)
    gt((45-L)/2-R,'19.10')
    gt(r('19.10')*c(r('1.16'))+v*s(lo),8)
    gt(r('22.75')*c(r('1.16')),8)
    gt('2.92',(t*s(hi))**2)
    for a,b,x,A,C,f in [('1','3','1.25','3.45','0',None),
            ('3','4','1.25','3.45','1.59',None),
            ('4','4.8','1.23','3.80','2.07',half*2/3),
            ('4.8','5.5','1.21','4.20','2.47',r('1.09')),
            ('5.5','6.3','1.18','4.77','2.90',r('1.13'))]:
        if f is not None:
            if a!='4':gt(r(a),1/c(f)**2)
            gt(k-1,q(f)**2)
            gt(h(f)+h(r(x)),'.012761')
        gt(r('19.10')*c(r(x))-r('2.7')*s(r(x)),A)
        gt(r('22.75')*c(r(x))-2*t*s(r(x)),A)
        if a!='1':gt(2*t*c(r(x))*sqrt(r(a)-1),C)
        for z in (r(a),r(b)):gt(r(A)*(8+r(C)*z),r('2.92')*z**2)
    for dim,xyz in [(2,('1.052','.992','.854')),(1,('1.052','.815','1.058'))]:
        for z in xyz:gt(z,lo);gt(hi,z)
        gt('1.16',xyz[dim])
        gt(xyz[3-dim],xyz[dim])
        gt('.012761',h(r(xyz[1]))+h(r(xyz[2])))
        b,c1,d=[variable(z,i) for i,z in enumerate(xyz)]
        Z=s(c1+d)/c((b,c1,d)[dim])
        J=(t*Z+W*c(b)+R*c(c1)+v*(s(b)-s(c1))+q(d)+q(b)+m+k*c1
           -2*T-2*L*(q(b)+q(c1))+45*(h(b)+h(c1)+h(d)-S0)
           +r('.4')*(q(b)+q((b,c1,d)[3-dim]))-r('.085'))
        rem=J.x-sum(mag(z) for z in J.g)*(hi-lo)
        gt(rem,'.2570' if dim==2 else '.0770')
        print('PASS independently differentiated plane',xyz,rem)

if __name__=='__main__':
    if not __debug__:raise SystemExit('assertions required')
    selection()
    near()
    cap()
