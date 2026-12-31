"""Small exact and adversarial tests. This is a check of the proof, not an exclusion algorithm."""
from high import *
from low import arm,crossing
from fractions import Fraction as F
from math import factorial
def series(x,n):
    return sum((-1)**(i//2)*x**i/factorial(i) for i in range(n%2,n+1,2))
def f(s):return F(s,10000)
def testcos(u,v):
    r=f(u);r2=f(v)
    return (r+r2-1)**2>4*r*r2*series(f(9850),12)**2
r=f(7851);h=f(7775)
a,b,c,d=map(f,(3124,3126,3336,3339))
assert 1-b+b*b>r and 1-d+d*d>h
M=f(12001)**2+1-r-h
assert M<F(87765,100000)
assert (f(5851)-a*F(5,4))/(1-b)<f(2840)
assert (M-(1-b)*f(6046))/a<f(14800)
assert (M-(1-d)*f(5847))/c<f(14650)
assert (f(14650)-(1-b)*F(5,4))/a<f(19400)
assert f(12001)**2-2< -f(5500)
assert f(14800)+f(14650)-2-a-c<2*f(1500)
assert f(1500)**2<f(5500)*f(600)
assert d<f(12000)*series(f(2830),11) and b<f(12000)*series(f(2640),11)
assert testcos(7851+5847,7851) and testcos(7775+6046,7775)
assert 1-F(1,2)/h>series(f(12070),12)
for w,z in [(36820,2460),(36630,2370)]:
    co=series(f(w)-F(314159,100000),14)
    assert co>0 and co*co*h>(1-f(z))**2
assert (1-a)*f(11340)+a*f(1340)+d-a==f(8431)
for K,goal in [(F(1,8),3),(F(42,100),F(7,2))]:
    assert (goal-F(3,2)-K)**2*27**2<46**2*F(3,4)*(F(3,4)+K)
print('rational hand bounds pass')
# The sufficient slide test must decline when the initial gap is too large.
assert cutoff(13*Q//10,-Q,False)==5*Q//4
assert cutoff(15*Q//10,-Q,False)==0
assert cutoff(17*Q//10,Q,False)==0
# Some near-equalities from a regular tetrahedron, and the sharp closing case.
assert angle(3*Q//4,3*Q//4,Q)==12310
assert angle(Q,Q,Q)==10472
assert angle(Q,2*Q,Q)==7854
assert upper_axis(47124,Q)>=0
assert crossing(3*Q//4,3*Q//4,Q)<-28*Q//100
assert crossing(3*Q//4,3*Q//4,Q)>=-29*Q//100
print('boundary controls pass')
x=(3124*Q//10000,3126*Q//10000);y=(3336*Q//10000,3339*Q//10000)
s=(12000*Q//10000,12001*Q//10000)
p=(6046*Q//10000,6049*Q//10000);q=(5847*Q//10000,5851*Q//10000)
D=s[0]**2//Q+Q-Rhi(*x)-Rhi(*y);M=uu(s[1])+Q-r2(*x)-r2(*y)
A=5*Q//4;C=cutoff(s[1],x[0]+y[0]-Q,True)
u,e=arm(x,y,s,p,q,D,M,A,C);v,k=arm(y,x,s,q,p,D,M,A,C)
print('hand box arm caps',u(0),v(0),'escape',e,k)
assert u(0)+v(0)<483*Q//1000
assert u(Q//4)<=u(0) and v(Q//4)<=v(0)
print('support test passes')
