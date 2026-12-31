"""Directed integer enclosures for Annulus, Diagonal, Separation and Cap."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import constants
from fixed import I, R, Q, PI, HALF, ONE, sq, absolute, root, cos, sin
from fractions import Fraction

def r(t):
    a=Fraction(t)
    return R(a.numerator,a.denominator)
def positive(v): assert v.l>0,v
def small(v,s):positive(r(s)-v)
def big(v,s):positive(v-r(s))
def tan(x):return sin(x)/cos(x)
def cot(x):return cos(x)/sin(x)
def q(x):return cos(x)/(1+sin(x))
def main():
    constants.annulus(3361*Q//1000)
    T=r('3.361')
    k=2*root(R(3))/PI
    p=root(k-1)
    def ar(n,j):return constants.atan_partial(Fraction(n,Q),j)
    at=I(int(ar(p.l,16)*Q),1+int(ar(p.u,17)*Q))
    F=k*at-p
    m=root(R(3))-2*F
    K=2*T+4*F
    S0=K-root(R(3))-3*m
    S=K-4*m
    def h(t):return k*t+2*q(t)-m
    def hp(t):return k-1-sq(q(t))
    cap=r('.051754')
    small(S,'.051754')
    small(S0,'.008761')
    positive(h(r('1.50'))+h(r('.60'))-cap)
    positive(-hp(r('.60')));positive(hp(r('1.50')))
    positive(1-r('1.50')+PI/6);positive(1-HALF+r('.60'))
    big(2*cos(r('.50'))-T/2,'.07')
    positive(2*r('.07')-(k-1))
    def M(t):return 2*q(t)
    def hs(t):return k*t+2*cos(t)-ONE/(2*cos(t))-m
    # The two small-angle ranges.
    positive(cap-K+4*m)
    big(2*F,'.04299')
    big(2*cos(PI/12)+R(4)/root(R(3)),'4')
    big(2*m-2*F,'3.335')
    for l,xs in [(ONE,['0','.15']),(R(1,3),['.15','.40'])]:
        positive((1+l)-(1-l)*k)
        for text in xs:
            u=r(text)
            d=4*sq(cos(u))
            price=root(d-1)*root(sq(1+l)-sq(1-l)/d)+(1-l)*k*u+(1-l)*m
            print('small',text,l,price)
            big(price,'3.39')
    positive(hs(r('.40'))-2*F)
    positive(PI/6-r('.40'))
    positive(2*cos((r('1.20')-PI/6)/2)-k*(PI/6+r('1.20'))+2*F-S0)
    positive(r('3.39')+r('3.335')-2*T)
    # The extreme slot cannot be alone. A diagonal at the two nonextreme
    # edges handles u>=.10. For smaller u use opposite shears.
    positive(2*cos(r('.573'))-T/2)
    small(r('3.088')-HALF,'1.52')
    extreme=K-k*PI
    small(extreme,'3.345')
    big(2*M(r('1.52'))+2*m+hs(r('.10')),'3.345')
    big(2*M(r('1.52'))+2*m,'3.345')
    positive(2*root(4*sq(cos(r('.10')))-1)+2*m-2*T)
    # In an all-alternating pose at least two edges have maximum price >1.90.
    positive(2*cos(r('.72'))-r('1.50'))
    positive(k*r('1.44')-2*F-r('1.50'))
    positive(2*cos((r('1.77')-2*r('.573'))/2)-r('1.90'))
    positive(k*r('1.77')-2*F-r('1.90'))
    positive(2*cos(r('.573')/2)-r('1.90'))
    # Singular sector. New unconditional price for a restricted shear.
    lo,hi=r('.74'),r('1.20')
    positive(h(lo)-S0);positive(h(hi)-S0)
    positive(hp(hi));positive(-hp(lo))
    v=r('.17')
    big(q(hi),'.187');small(q(lo),'.442')
    positive(tan(HALF-hi)-q(hi)-v)
    positive(q(hi)-v)
    # cot(2t)<=0 for t>=pi/4, else q(t)>=q(pi/4).
    positive(q(PI/4)-v-cot(2*lo))
    kap=r('.327')
    positive(2*q(hi)/(1+sq(q(hi))+2*q(hi)*v)-kap)
    positive(kap*sq(v)-S0)
    positive(2*cos((hi-lo)/2)-S*tan(hi)/2-T/2)
    print("PASS acute selection, small angles, shear and budget", S0,S)
    # High pair, either order.
    t,lam,v=r('1.8'),r('1.7'),r('.9')
    rr=root(sq(1+lam)-sq(v))
    W=root(4-sq(t))+rr
    positive((1+lam)*cos(hi)-v)
    positive(5-t*tan(hi))
    positive(r('81.6')*r('.07')-46*(k-1))
    rhs=ONE/(2*(45-lam)*kap)
    small(rhs,'.036')
    positive(2*h(r('1.13'))-S0)
    positive(hp(r('1.13')))
    small(ONE/sq(cos(r('1.13'))),'5.5')
    big((r('43.3')/2-W)*cos(hi)-v,'3')
    big((r('43.3')/2-rr)*cos(hi)+v*sin(lo),'7.5')
    big(r('22.75')*cos(hi),'7.5')
    big(r('7.5')-2*t*sin(hi),'4.1')
    big(2*t*cos(hi),'1.30')
    small(sq(t*sin(hi)),'2.82')
    positive(r('4.1')*r('7.5')-9*r('2.82'))
    for l1,h1,mu in [(3,4,'1.83'),(4,5,'2.25'),(5,'5.5','2.59')]:
        positive(r('1.30')*root(r(l1)-1)-r(mu))
        for z in [r(l1),r(h1)]:
            positive(r('4.1')*(r('7.5')+r(mu)*z)-r('2.82')*sq(z))
    for direct,vals in [(True,('1.031','.970','.850')),(False,('1.031','.812','1.037'))]:
        b,c,d=map(r,vals)
        x,y=(c,d) if direct else (d,c)
        positive(x-y);positive(r('1.13')-y)
        Z=sin(x)+cos(x)*tan(y)
        zx,zy=cos(x)-sin(x)*tan(y),cos(x)/sq(cos(y))
        zc,zd=(zx,zy) if direct else (zy,zx)
        P=t*Z+W*cos(b)+rr*cos(c)+v*(sin(b)-sin(c))+q(d)+q(b)+root(R(3))+k*c-2*F-2*T-lam*(M(b)+M(c))
        J=P+45*(h(b)+h(c)+h(d)-S0)
        gradients=(-W*sin(b)+v*cos(b)+(lam-R(1,2))*(1+sq(q(b)))+45*hp(b),
            t*zc-rr*sin(c)-v*cos(c)+k+lam*(1+sq(q(c)))+45*hp(c),
            t*zd-(1+sq(q(d)))/2+45*hp(d))
        remainder=J
        for grad,z in zip(gradients,(b,c,d)):
            remainder=remainder-absolute(grad)*(hi-lo)
            positive(z-lo);positive(hi-z)
        print('PASS support',vals,J,gradients,remainder,rhs)
        big(remainder,'.13')

    s,v,g=r('.877'),r('.48'),r('7.5')
    positive(1-sq(s)-sq(v))
    small((K+g*r('.055'))/2,'3.610244')
    big(h(r('1.50')),'.03575')
    big(h(r('1.35')),'.020')
    positive(hp(r('1.35')))
    positive(cos(r('1.35'))-r('.055')/2)
    positive(s+g-v*tan(r('1.50')))
    positive(v*tan(r('1.50'))-s)
    negative=(g+1)*k-r('11.25')+r('3.75')-3*s+v
    positive(-negative)
    positive(s-v*tan(ONE));positive(v*tan(r('1.08'))-s)
    length=r('1.96')
    positive(sq(length)-1-sq(T/2))
    positive(r('3.75')-length*s)
    def phi(u):return k*u+g*h(u)
    def prime(u):return k+g*hp(u)
    w=r('1.45')
    val=root(R(3))+2*g*F+v+phi(w)+length*(s*cos(w)-v*sin(w))
    slope=prime(w)-length*(s*sin(w)+v*cos(w))
    positive(slope);big(val+slope*(1-w),'3.625')
    big((r('3.75')-s)*cos(r('1.08')),'1')
    rows=['1.164','1.425','1.634','1.812','1.970']
    for i,x0 in enumerate(['.910','.757','.677','.606','.550']):
        x=r(x0)
        y=R(i,4)
        V=phi(x)+s*cos(x)-v*sin(x)+2*v*y*tan(x)
        d=prime(x)-s*sin(x)-v*cos(x)+2*v*y/sq(cos(x))
        positive(V-sq(d)/2-r(rows[i]))
    big(root(R(3))+15*F+v,'2.53449')
    small((g+1)*k-g,'1.87260')
    for i,u in enumerate(['.389','.696','.781','.823']):
        y=r(u)
        h0=4*(r(rows[i+1])-r(rows[i]))
        H=h0+s
        a=r(rows[i])-R(i,4)*h0+r('2.53449')
        b=H-r('1.87260')
        c=-r('.24')
        d=r('.625')-H/6
        f=lambda z:a+z*(b+z*(c+d*z))
        fp=lambda z:b+z*(2*c+3*d*z)
        lo=y-r('.001');hi=y+r('.001')
        positive(d);positive(c+3*d*lo)
        positive(-fp(lo));positive(fp(hi))
        positive(f(lo)-r('.002')*absolute(fp(lo))-r('3.615'))
        big(a,'3.69')
    print('PASS simultaneous near exclusions, both lengths, five tangents and four cubics')
if __name__=='__main__':
    if not __debug__:raise SystemExit("assertions required")
    main()
