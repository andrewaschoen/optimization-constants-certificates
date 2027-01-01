"""Exact arithmetic for GLOBAL.md. Only the fixed formulas printed in the proof."""
from fractions import Fraction as F
def f(*v):
    return (F(str(i)) for i in v)
def show(label,vals):
    print(label,' '.join(str((v*10**6)//1) for v in vals))
def logup(x):
    z=(x-1)/(x+1)
    return 2*sum(z**j/j for j in range(1,26,2))+2*z**27/(27*(1-z*z))
q,D,X,tau,M=f(.3075,.83,.17,.322,.716)
c=1-q
def L(k,l):
    return k-q*l*(1+1/l)**k
def C(k,l):
    return q*l-c+k*q/l-L(k,l)
def H(k,l):
    return C(k,l)-q*l+(k-1)*q/l**2
def U(d,l,second):
    r=1-1/l
    return 3*d-8*c+(q*(l+1)/l**2 if second else c/2)+q*(5*(l+1/l)+3+r**4/(1-r**3))
u,b=f(1.56,4.92)
eta=1/(1+b)
target=D-eta*(D+u)
v=[u+b*(d-D)-U(d,l,d!=D) for l,d in [(F('1.5'),D),(F('1.5'),L(3,F('1.5'))),(F('1.7'),L(3,F('1.7')))]]
assert min(v)>0
show('rank surplus',v)
def mean(l,err):
    return 1/logup(1+1/l)-l-eta*(F(1,2)-q/(1-eta))-(q*F('2.71829')/(1-eta)-1)*(l+F(1,2))-err
err=F('.385')/2*(F('.40547')/2)**2/6/F('.993')
assert logup(F('1.5'))<F('.40547') and err<F('.00134')
v=[mean(l,0) for l in f(1.7,2)]+[mean(l,F('.00134')) for l in f(2,5.1)]
assert min(v)>target
show('sinh, target',v+[target])
assert L(4,F('2.3'))>1 and L(4,F('3.1'))>1
for k,a,r in [(2,1,1.6),(3,1.6,2.1)]:
    assert max(C(k,l) for l in f(a,r))<-F('.512')
for k,a,r in [(3,2.1,2.48),(4,2.48,3.35),(5,3.35,4.15),(6,4.15,4.9),(7,4.9,5.75),(8,5.75,6.6),
              (9,6.6,7.36),(10,7.36,8.1),(11,8.1,9),(12,9,9.6)]:
    assert max(C(k,l)+H(k,l)/2 for l in f(a,r))<-F('.895')
    if k<=7:
        assert max(C(k,l)+H(k,l) for l in f(a,r))<-F('1.564')
def M1(d,l):
    return F('.62')*d-F('.7241')+tau/l
def low(i,l):
    return L(i,l) if i else D
for a,r,i in [(1,1.5,0),(1.5,2.09,3),(2.09,2.3,4)]:
    v=[M1(low(i,l),l) for l in f(a,r)]
    assert min(v)>0
    show('first base',v)
for a,r,i,k,nu in [(1,1.5,0,2,0),(1.5,1.6,3,2,0),(1.6,1.85,3,3,0),(1.85,2.3,0,3,1)]:
    v=[]
    for l in f(a,r):
        d=1 if nu else low(i,l)
        v.append(M1(d,l)-(d+C(k,l)+nu*(d+H(k,l))-tau)/k)
        if nu:
            assert q*l+H(k,l)<-F('.36')
    assert min(v)>0
    show('first cap',v)
a,h,o,p=f(1.622,5.10,.35,1.5)
assert (F('.836')*D-F('.428'))/F('.164')<a and F('.836')/F('.164')<h
assert a+h*9*X/2-7*D-tau<0 and h*X/2<D
assert o+4*p*X<3*D+tau and p*X<D
assert a+5*h*X/2-3*D-tau==F('.9775')
assert a-o+5*h*X/2-4*p*X==F('2.4195')
def delta(label,A,B,C):
    value=4*A*C-B*B
    assert A>0 and value>0
    show(label,[value])
d=F('.32')
delta('early tail',d*(h-p),d*(a-o)-q*h,q*(3*D+tau-a))
assert q*F('3.55')/(F('2.4195')-F('1.05')*F('.276'))<F('.513')
assert F('.513')*F('.276')/F('.34')<F('.42')
T,S=f(.17,.451)
for A,G in [(F('1.242'),F('3.92')),(F('1.464'),F('2.92'))]:
    zmax = F('.222') if G>3 else F('.34')
    m=q*(b*A+G*F('.422'))/(A+G*zmax)**2
    assert m>F('.42')
    show('min derivative',[m])
    den=A+G*F('.34')
    slope=G/2
    delta('F3 tangent',S*slope,q*F('3.46')-T*slope-S*den,T*den-q*F('1.2508'))
    for x in [0,X]:
        j=M-F('.42')-F('.62')*x-T+S*x
        delta('F2 with tangent',S*G,j*G+S*A-q*b,j*A-q*(F('.408')-x))
    delta('F2 alone',F('.62')*G,F('.0852')*G+F('.62')*A-q*F('5.92'),F('.0852')*A-q*F('.068'))
