"""Fixed rational endpoints for the two-successor proof, including its mixed rank bound."""
from fractions import Fraction as F
def f(*v):
    return (F(str(i)) for i in v)
q=F(123,400)
c=1-q
Q=q/c
L=1-2*Q
def G(i,x):
    return sum((i-j)*(1-x)**j for j in range(i))
def caps(h,k):
    C=Q*h
    U=(1-h)*(L-C)/C
    T=2*L-C
    Z=2*C*(2-h)-Q+L
    return (2*k*h*Q-Z)/((1+2*k*h)*T+2*h*L),(k*Q+Q*(h-U))/(k*T+L+Q)
def bounds(h,a,right,k):
    C=Q*h
    T=2*L-C
    m=a*T
    d=2-h-(Q-L-m)/(2*C)
    u=h+d-a
    ub=(1-right)*(L-Q*right)/(Q*right)
    x=(9*u+ub)/10 if right<=F('.225') else u
    h4=2+c*(2*Q*(7-h*G(6,x))+Q-m+C*a*(2*G(5,x)-3*G(3,x))+F('5.4')*(1-k)*F('.339'))
    E=14*Q-4*m-2+5*Q*d-6*a*L+C*(-15-16*a-5*a*a+(2+14*a)*u-(2+3*a)*u*u)+5*a*(L-C)
    D=2*C+a*C-(2+3*a)*C*u
    h5=7-8*q+c*(E-D*D/Q)
    return h4,h5,h*a/d
# Every endpoint below is an explicit proof parameter. No search or subdivision.
rows=[(211,215,7007,6279),(215,220,7203,6476),(220,225,7393,6665),
      (225,230,7577,6740),(230,240,7631,6631),(240,250,7487,6420),
      (250,260,7355,6218),(260,270,7234,6024),(270,280,7125,5839),
      (280,285,7027,5662),(285,290,6982,5576)]
def row(l,r,a,k):
    limit=min(caps(l,k)[0],caps(r,k)[1])
    assert limit<a
    h4,h5,g=zip(bounds(l,a,r,k),bounds(r,a,r,k))
    return min(h4),min(h5),max(g),a-limit
for left,right,na,nb in rows:
    l,r=F(left,1000),F(right,1000)
    a,b=F(na,10000),F(nb,10000)
    h4,h5,g,sa=row(l,r,a,1)
    special,_,_,sb=row(l,r,b,F('.863'))
    assert h4>F('4.43') and h5>F('5.59') and special>F('4.64') and g<F('.30')
    print(left,right,na,nb,*(v*10000//1 for v in (h4,h5,special)),-(-g*10000//1),min(sa,sb)*10**7//1)
for left,right,na in [(211,225,6946),(225,230,7115),(230,240,7019),(240,260,6834),(260,280,6494),(280,290,6191)]:
    l,r=F(left,1000),F(right,1000)
    a=F(na,10000)
    _,h5,_,sa=row(l,r,a,F('.915'))
    assert h5>F('5.72')
    print(left,right,na,h5*10000//1,sa*10**7//1)
