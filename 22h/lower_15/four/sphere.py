"""Four-step spherical escape proof. All intervals closed.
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
# The last endpoint is Z. Rows 0..3 penalize one of the first four vertices.
def cut(a,b,l,h):
    r=r2(a,b)
    z=max(r,((Q-b)*l+a*a)//Q)
    d=min(a,Q-b)
    for i in range(6):
        P=[r]*4+[z]
        if i==5:P[4]=max(z,r+2*(Q-b))
        elif i==4:P[4]+=a
        else:P[i]+=d
        f=angle(P[0],P[4],h)
        for j in range(4):
            f+=angle(P[j],P[j+1],Q)
        if f>=2*pi:return False
    return True
def cover():
    n=0;D=0
    stack=[(0,Q,Q,9*Q//4,0)]
    while stack:
        a,b,l,h,k=stack.pop()
        if cut(a,b,l,h):n+=1;D=max(D,k);continue
        if k>49 or n>200000:
            raise ArithmeticError((a,b,l,h,k,n))
        if (b-a)*2>=h-l:
            m=(a+b)//2
            stack.extend([(a,m,l,h,k+1),(m,b,l,h,k+1)])
        else:
            m=(l+h)//2
            stack.extend([(a,b,l,m,k+1),(a,b,m,h,k+1)])
    print('spherical escape cuts',n,D)
if __name__=='__main__':cover()
