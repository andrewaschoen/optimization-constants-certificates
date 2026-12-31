"""Independent geometry and mass check. Box coordinates in thousandths."""
from fractions import Fraction as F
from math import prod, factorial
assert __debug__
A=(-500,-500,0,0)
B=(500,500,0,0)
q=(-1450,-1070,-100,-10)
w=(-1490,-1385,720,800)
j=(-778,-680,1070,1270)
p=(60,136,868,890)
d=(-600,-510,0,30)
e=(560,1300,-500,0)
def area(u):
    return F((u[1]-u[0])*(u[3]-u[2]),10**6)
def near(u,v):
    return sum(max(0,u[i]-v[i+1],v[i]-u[i+1])**2 for i in (0,2))
def far(u,v):
    return sum(max(abs(u[i]-v[i+1]),abs(v[i]-u[i+1]))**2 for i in (0,2))
chain=[A,q,w,j,p,B]
distances=[far(u,v) for u,v in zip(chain,chain[1:])]
assert distances==[912500,986400,958600,997000,985700]
assert max(distances)<10**6
for u in (q,d):
    assert far(u,A)<10**6<near(u,B)
for u in (p,e):
    assert far(u,B)<10**6<near(u,A)
for u in (w,j):
    assert min(near(u,A),near(u,B))>10**6
assert 10**2<=near(A,d)<=far(A,d)<105**2
assert far(B,e)<950**2
assert min(near(d,u) for u in (w,j,p))>10**6
assert near(e,q)>10**6
points=[q,w,j,p,d,e]
assert all(near(x,y)>0 for k,x in enumerate(points) for y in points[k+1:])
U=F(22,7)*(1+F(1105**2+1950**2-2*1000**2,2*10**6))+sum(map(area,[q,w,j,p]))
V=prod(map(area,points))
assert U<8 and V==F('0.000000000009405095825664')
# exp(1)<68/25 and exp(3.92)<exp(4).
assert sum(F(1,factorial(i)) for i in range(5))+F(1,120)*F(6,5)<F(68,25)
assert min(F(49,100)**6*F(25,68)**4,F(25,68)**8)>F(1,4000)
credit=3*V*F(51,100)*F(7,100)/4000
assert credit>F(250,10**18)
print('squared distances (millionths)',distances)
print('box credit floor (1e-18)',credit*10**18//1)
assert F('0.644851684142758830')+F(250,10**18)==F('0.644851684142759080')
assert F('0.644852508451227287543625425')+F(250,10**18)==F('0.644852508451227537543625425')
assert F('0.644852508451227537')-F('0.644851684142758830')==F('0.000000824308468707')
print('combined lower floor 0.644852508451227537')
