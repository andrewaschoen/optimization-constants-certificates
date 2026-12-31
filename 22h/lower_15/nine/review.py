"""Second implementation. Angles are measured in units of 2 arctan(1/16000).
Distance scale D. Squared distances have scale D throughout.
"""
from math import isqrt
from bisect import bisect_left
D=10**7
L=D*D
def trig():
    # Fixed-point rotation. At most two units of Euclidean error added per step.
    X=10**18
    k=16000
    c,s=X,0
    table=[]
    for i in range(30000):
        if s< -2*i:break
        assert i==0 or s>2*i
        table.append(-((D*(c+2*i))//X+1))
        c,s=((k*k-1)*c-2*k*s)//(k*k+1),((k*k-1)*s+2*k*c)//(k*k+1)
    assert 25130<len(table)<25135 and all(u<=v for u,v in zip(table,table[1:]))
    return table
J=trig()
N=len(J)-1
from functools import lru_cache
def ceil(a,b):return -(-a//b)
@lru_cache(maxsize=65536)
def ang(a,b,t=D):
    # Lower bound for cosine by an integer square root of the squared quotient.
    if abs(a-b)>t:
        h=max(a,b)
        c=isqrt(L*(h-t)//h)
    else:
        c=isqrt(L*(a+b-t)**2//(4*a*b))
        if a+b<t:c= -c-1
    return bisect_left(J,-c)
def rho(I):
    a,b=I
    return (3*D//4+max(0,a-D//2,D//2-b)**2//D,
        D-min(a*(D-a),b*(D-b))//D)
def height(theta,u):
    return -max(0,J[2*N-theta])*isqrt(u*D)//D+1
def terminal(k,u,H,axis,x):
    if k<N:return -8*D
    if 2*k>3*N:return 5*D
    X=height(k,u)
    if H<0:return D+X
    # Circle support at prescribed final squared radius. Use a direct algebraic upper bound.
    def at(m):
        if u+D+2*X>=m:return X+D
        co=max(0,J[2*N-k])
        si=isqrt(L-co*co)+1
        if m<=D+u:
            w=(u+m-D)*D//(2*(isqrt(u*D)+1))
            tr=isqrt(max(0,m*D-w*w))+1
        else:
            w=isqrt((m-D)*D)
            tr=D
        return min(D+X,ceil(tr*si-co*w,D))
    upper=at(D+(D-x)**2//D)
    if x==D:return upper
    B=ceil(D*H,D-x)
    g=axis-X
    if B>=2*D or 2*g<=B:return upper
    M=(D+B)*D
    if g*g>=M:lam=50*D
    else:
        # Any nonnegative multiplier gives a bound. Approximate the minimizing one.
        f=isqrt((M-g*g)*L//(4*M-B*B))
        lam=max(0,(g*D-B*f)*D//M)
    cost=L*L-2*lam*g*L+lam*lam*M
    last=-8*D if cost<0 else X+ceil(2*isqrt(cost)+2+lam*B,2*D)
    return min(upper,max(last,at(9*D//4)))
def arm(x,y,z,p,q,r,s,S):
    l,h=x;d,y1=y
    # r is a lower squared bead radius, s and S enclose the actual distance bc.
    sq=ceil(y1*y1,D)
    init=ang(s*s//D,r+q[0],sq)
    whole=ang(r,r)
    left=ang(r,r+q[0])
    C=ang(r,9*D//4)
    bad=max(terminal(init+2*C+whole,r,-1,0,h),
            terminal(ang(s*s//D,9*D//4,sq)+C+2*whole,r,-1,0,h),
            terminal(init+left+whole+C,9*D//4,-1,0,h))
    u=l*d//D+z[0]-p[1]
    v=d-ceil(h*y1,D)-z[1]
    if u>0 and h:v=max(v,u*(D-h)//h)
    F=ceil(max((D-l)*(D-2*l),(D-h)*(D-2*h)),D)
    j=0
    if v>F:
        for _ in range(8):
            j=max(0,(v-F)*isqrt(D*(r+j-D//4))//S-F)
    xx=min(h,max(l,D//4))
    a=u-ceil(xx*(D-2*xx),D)
    axis=max(-h,a*D//(2*(s if a<0 else S)))
    if v>F and l<D:axis=max(axis,(v-F)*l*D//(2*S*(D-l)))
    base=ang(r,r+j)
    def reach(t):return min(init+ang(r+q[0],r+t),ang(s*s//D,r+t,ceil((D+y1)**2,D)))
    R=reach(0)
    early=reach(j)+base
    def step(a,b,K):
        k=R+base+ang(r+j,r+a)
        if early>=N:k=max(k,early+ang(r,r+a))
        lim=terminal(k,r+a,b,axis,h)
        if j<=0 or b<j:return lim
        lo=max(j,a)
        best=-1
        for i in reversed(range(K)):
            level=j*i//K
            angle=R+ang(r,r+level)+ang(r+level,r+lo)
            if angle<N:continue
            stop=ceil(j*(i+1),K)
            if stop<j:
                length=ceil((b-j)*D,b-stop)
                c=isqrt(max(0,L-ceil(length*length*D,r+lo)))
                angle=min(angle,N+1+bisect_left(J,-c))
            best=max(best,angle)
        return max(lim,terminal(best,r+lo,b,axis,h))
    hi=step(0,3*D//2,3)
    if h-l+y1-d<D//6 and hi>D//6:
        grid=[D*i//1000 for i in [0,25,60,105,160,235,315,430,585,770,1050,1500]]
        hi=max(step(i,k,6) for i,k in zip(grid,grid[1:]))
    if hi>D//4 and h-l+y1-d<D//180:
        hi=max(step(i*D//60,(i+1)*D//60,16) for i in range(90))
    return max(hi,bad)
def prove():
    stack=[(((0,D),(0,D),(0,5*D//4),(0,5*D),(0,5*D)),0)]
    n=md=0;gap=D
    while stack:
        W,dep=stack.pop()
        n+=1;md=max(md,dep)
        x,y,z,p,q=W
        a,b=x;c,d=y
        r,R=rho(x);t,T=rho(y)
        low=(r+t-D+z[0])*D+a*c
        if 100*low>169*L:continue
        s=isqrt(low);S=isqrt((R+T-D+z[1])*D+b*d)+1
        p=(p[0],min(p[1],ceil(z[1]*D,D-b))) if b<D else p
        q=(q[0],min(q[1],ceil(z[1]*D,D-d))) if d<D else q
        if p[0]>p[1] or q[0]>q[1]:continue
        A=arm(x,y,z,p,q,r,s,S)
        B=arm(y,x,z,q,p,t,s,S)
        if s-A-B>200:
            gap=min(gap,s-A-B);continue
        if dep>80 or n>220000:raise ArithmeticError((W,n,dep,s,A,B))
        W=(x,y,z,p,q)
        j=max(range(5),key=lambda k:(W[k][1]-W[k][0])*(12,11,8,2,2)[k])
        a,b=W[j]
        m=(a+b)//2
        assert a<m<b
        for sub in ((a,m),(m,b)):stack.append((W[:j]+(sub,)+W[j+1:],dep+1))
    print("independent nine full square",n,"nodes",md,"depth",gap,"margin units")
if __name__=='__main__':prove()
