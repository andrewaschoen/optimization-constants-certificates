"""A check of attainment. The coordinates are in units of 1/sqrt(2)."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError("assertions required")
P=[(0,0,0),(1,-1,0),(1,-2,-1),(1,-1,-2),(0,0,-2),
   (0,1,-1),(-1,1,0),(-2,0,0),(-1,-1,0),(0,-1,-1),
   (1,0,-1),(1,1,-2),(0,1,-3),(-1,1,-2),(-1,0,-1)]
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def norm2(a):return sum(x*x for x in a)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def at(i,t):return tuple(x+t*(y-x) for x,y in zip(P[i],P[(i+1)%15]))
def project(v):
    x,y,z=v
    return 17*x-11*z,17*y-13*z
V=list(map(project,P))
assert len(set(V))==15
W=[sub(V[(i+1)%15],V[i]) for i in range(15)]
hits=[]
for i in range(15):
    assert det(W[i-1],W[i])!=0
    for j in range(i+1,15):
        r=norm2(sub(P[i],P[j]))
        assert r>=2
        if j-i in (1,14):
            assert r==2
            continue
        q=sub(V[j],V[i])
        D=det(W[i],W[j])
        if D==0:
            # Parallel straight lines. Exclude a common line.
            assert det(q,W[i])!=0
            continue
        t,u=F(det(q,W[j]),D),F(det(q,W[i]),D)
        if 0<=t<=1 and 0<=u<=1:
            assert 0<t<1 and 0<u<1
            p=at(i,t)
            difference=sub(p,at(j,u))
            assert project(difference)==(0,0) and difference[2]!=0
            hits.append((i,j,41*t,41*u,41*difference[2]/17,project(p)))
assert len(set(h[5] for h in hits))==len(hits)
assert [h[:5] for h in hits]==[(0,8,15,34,2),(3,10,22,7,-2),(5,13,19,26,2)]
print('15 vertices, 105 separations, 15 edges, 3 regular crossings, alternating ABCABC')
