"""Exclude an essential alternating quadrisecant with three direct vertices.
Standalone integer proof for the remaining case p on ad. All intervals closed.
Distance and squared-distance scale Q. Angle scale H (radians).
"""
from math import isqrt, factorial
from bisect import bisect_left
Q=10**8
H=10000
pi=31415 # floor(pi H)
def cosine(k): # floor(Q times degree-20 upper Taylor sum)
    t=1
    a=k*k
    for i in range(20,0,-2):
        t=t*a+(-1)**(i//2-1)*(factorial(20)//factorial(i-2))*H**(22-i)
    return t*Q//(factorial(20)*H**20)
# negative upper bound
tab=[-cosine(i)-1 for i in range(pi+1)]
assert all(a<=b for a,b in zip(tab,tab[1:]))
assert tab[0]==-Q-1 and tab[-1]>=Q-2
assert pi*5<16*H and Q*16**22<5**22*factorial(22)
def down(x):return isqrt(Q*x)
def up(x):return down(x)+1
def angle(a,b,t): # lower squared radii and upper squared chord
    if a>b:a,b=b,a
    if b>a+t:
        p=down((b-t)*Q//b)
    else:
        n=(a+b-t)*Q*Q
        d=2*(isqrt(a*b*Q*Q)+(n>=0))
        p=max(-Q,min(Q,n//d))
    return bisect_left(tab,-p)
def small(a,b,w): # square of side opposite angle >= w, both squared radii bounded below
    if w<=0:return 0
    if w>pi:return 99*Q
    if a>b:a,b=b,a
    C=-tab[w]
    if C>0 and C*C*b>=a*Q*Q:return max(0,b*(Q*Q-C*C)//(Q*Q))
    return a+b-2*((isqrt(a*b)+(C>0))*C//Q+1)
def r2(a,b):return 3*Q//4+max(0,a-Q//2,Q//2-b)**2//Q
def uu(a):return (a*a+Q-1)//Q
def test(a,b,c,d,i,j,short):
    # x in [a,b], y in [c,d], z in [i,j]
    x=r2(a,b);y=r2(c,d);z=r2(i,j)
    tx=angle(x,x,Q);ty=angle(y,y,Q);tz=angle(z,z,Q)
    B=z+x-Q;C=z+y-Q;S=Q//2
    for it in range(16):
        f=angle(B,z,uu(Q-a))+angle(C,z,uu(Q-c))+2*tz-pi
        if f<0:return 1
        k=max(0,-tab[(f+1)//2]-2)
        S=max(S,4*down(B)*down(C)*k*k//Q**3)
        # Angular costs through the second vertex then to the ends of p's edge
        W=2*pi-min(angle(S,x,uu(Q+d)),angle(S,x,uu(d))+tx)-(2 if short else 3)*tx
        V=0 if short else 2*pi-min(angle(S,y,uu(Q+b)),angle(S,y,uu(b))+ty)-4*ty
        A=max(0,W-angle(x,B,uu(j)))
        D=max(0,V-angle(y,C,uu(Q-i)))
        if A+D>f:return 2
        # V and W also constrain the two radii at p
        B1=max(B,z+x-Q+i*max(0,small(S,y,V)-x)//Q)
        C1=max(C,z+y-Q+(Q-j)*max(0,small(S,x,W)-y)//Q)
        if B1==B and C1==C:break
        B,C=B1,C1
    return 0
def cover(short):
    stack=[([0,Q,0,Q,0,Q],0)]
    ctr=[0,0,0];depth=0
    while stack:
        coords,n=stack.pop()
        k=test(*coords,short)
        ctr[k]+=1
        depth=max(n,depth)
        if k:continue
        if n>=60 or ctr[0]>350000:
            print('undecided',short,[x/Q for x in coords],n,ctr,flush=True)
            return False
        i=max((0,2,4),key=lambda t:coords[t+1]-coords[t])
        mid=(coords[i]+coords[i+1])//2
        left=coords[:];left[i+1]=coords[i]=mid
        stack.append((coords,n+1));stack.append((left,n+1))
    print('passed',short,'splits and cuts',ctr,'depth',depth,flush=True)
    return True
if __name__=='__main__':
    assert all([cover(True),cover(False)])
