"""Integer proof of the two fourth-vertex inequalities. All fixed-point bounds have scale Q.
Input x,y in [0,1] and z=s^2−1+x(1−x)+y(1−y)−16xy/9 in [0,10]."""
from math import isqrt
Q=1<<34
def down(x): return isqrt(Q*x)
def up(x): return 1+down(x)
def r2(a,b):
    return 3*Q//4+max(a-Q//2,Q//2-b,0)**2//Q
def pair(c,d):
    # lower bound on cos of a sum of two bounding angles, each in [0,pi/2]
    return max(-Q,(c*d-up(Q-c*c//Q)*up(Q-d*d//Q))//Q)
def cap(a,b,c,d,S,U,z,zh,low,high):
    # x in [a,b], y in [c,d], S <= s^2 <= U.
    r=r2(a,b)
    # cosine lower bound on angle(c,b,V1)
    yy=(d*d+Q-1)//Q
    p=min(U,max(S,r-yy))  # worst s^2 after enlarging side to d
    if p>=r+yy:
        H=down((p-yy)*Q//p)
    else:
        H=(p+r-yy)*Q//(2*up(p)*up(r)//Q+2)
    T=Q-(Q*Q+2*r-1)//(2*r)
    assert 0<=H<=Q and 0<=T<=Q
    # positive lower bound on 2(1−x)w, unless the clipping bound is inconclusive
    de=(16*b*d+9*Q-1)//(9*Q)+zh
    t=0
    if de*Q<a*(Q//2+down(3*(r2(c,d)-Q//4))):
        # polynomial (1−x)(1−2x) is convex
        f=max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b))
        t=max(0,(16*c*Q//9-de*Q-f)//up(U))
    if low and a>0:
        # Lower bound Delta(1,y) - Delta = (1−x)/x (Delta - Delta(0,y))
        # valid when Delta(0,y) <= cut
        m=16*a*c//(9*Q)+z-cut
        if m>0:
            f=max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b))
            t=max(t,((Q-b)*m*Q//b-f)//up(U))
    j=0
    if t>0:
        for _ in range(5):
            j=min(Q,max(0,(t*down(r-Q//4+j)-f)//Q))
    def cost(j):
        return (2*r+j-Q)*Q//(2*up(r)*up(r+j)//Q+2)
    def auxiliary(L,M):
        if d>Q//2 or b>=Q or M>Q or de*Q>=a*(Q//2+down(3*(r2(c,d)-Q//4))):return -Q
        P=down(r2(c,d))*max(0,down(Q-yy)-up(3*Q)*d//Q-1)//(2*Q)
        w=16*c//9-de-M-2*((Q-a)*(Q-a)//Q+1)
        P+=(a*w//(2*(Q-a)) if w>=0 else b*w//(2*(Q-b)))
        if P>=0:return min(Q,P*Q//(up(U)*up(Q+M)//Q+1))
        return max(-Q,P*Q//(down(S)*down(r+L)//Q))
    def result(L,M):
        i=max(pair(H,cost(max(L,cut if high else 0))),auxiliary(L,M))
        k=pair(T,cost(max(L,j)))
        if i+k>0:return None
        sine=down(max(0,Q-(i*i+Q-1)//Q))*down(max(0,Q-(k*k+Q-1)//Q))
        return (sine-i*k)*down(r)//(Q*Q) if sine>=i*k else -Q
    levels=[0,Q//25,Q//12,Q//7,2*Q]
    out=[]
    for L,M in zip(levels,levels[1:]):
        v=result(L,M)
        if v is not None:out.append(v)
    return min(out) if out else None
def trial(a,b,c,d,z,w):
    S=r2(a,b)+r2(c,d)-Q+16*a*c//(9*Q)+z
    U=Q+max(a*(a-Q),b*(b-Q))//Q+max(c*(c-Q),d*(d-Q))//Q+(16*b*d+9*Q-1)//(9*Q)+w+2
    for low,high in [(False,False),(False,True),(True,False),(True,True)]:
        i=cap(a,b,c,d,S,U,z,w,low,high)
        if i is None:continue
        k=cap(c,d,a,b,S,U,z,w,not high,not low)
        if k is None:continue
        if min(i,k)<0 or down(S)+i+k<=2*Q:return 0
    return 2
cut=Q//10
def run():
    stack=[(0,Q,0,Q,0,10*Q,0)]
    counts=[0,0,0,0]
    deepest=0
    while stack:
        a,b,c,d,z,w,n=stack.pop()
        deepest=max(n,deepest)
        if a>d:
            counts[3]+=1
            continue
        v=trial(a,b,c,d,z,w)
        counts[v]+=1
        if v:continue
        if n>71 or counts[0]>3000000:
            print('unresolved',*[t/Q for t in [a,b,c,d,z,w]],counts,deepest,flush=True)
            raise SystemExit(1)
        if b-a>=max(d-c,w-z):
            m=(a+b)//2
            stack.extend([(a,m,c,d,z,w,n+1),(m,b,c,d,z,w,n+1)])
        elif d-c>=w-z:
            m=(c+d)//2
            stack.extend([(a,b,c,m,z,w,n+1),(a,b,m,d,z,w,n+1)])
        else:
            m=(z+w)//2
            stack.extend([(a,b,c,d,z,m,n+1),(a,b,c,d,m,w,n+1)])
    assert counts[0]+1==sum(counts[1:])
    print("PASS",counts,"maxdepth",deepest)
if __name__=='__main__':run()
