"""Second implementation. Angles are measured in units of 2 arctan(1/16000).
Distance scale D. Squared distances have scale D^2 throughout.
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
def opt(A,B,end):
    # minimum squared chord at cosine <= end/D, both radii enlarged if needed
    A,B=sorted((A,B))
    if end>0 and A*L<=B*end*end:return max(0,B*(L-end*end)//L)
    t=isqrt(A*B*L)
    return max(0,A+B-((2*end*(t+(end>0))+L-1)//L))
def theta(A,B,side):
    # independent inversion by a search on possible angular grid values
    low,high=0,N+1
    while high-low>1:
        mid=(low+high)//2
        if opt(A,B,-J[mid])>side*side:high=mid
        else:low=mid
    return high
def sq(x):return 3*L//4+max(0,x[0]-D//2,D//2-x[1])**2
def pair(x,y,K):
    return theta(x,y,K)
def compare(x,y,z,l):
    P,Q,M=map(sq,(x,y,z))
    h,k,w=theta(P,P,D),theta(Q,Q,D),theta(M,M,D)
    b,c=M+P-L,M+Q-L
    for _ in range(12):
        arc=2*w+theta(b,M,D-x[0])+theta(c,M,D-y[0])-N
        if arc<0:return True
        ratio=max(0,-J[(arc+1)//2]-3)
        dist=max(L//2,4*isqrt(b*c)*ratio**2//L)
        # deliberately omit the sum of partial and first step if not needed later
        lower=2*N-(l-1)*h-min(theta(P,dist,D+y[1]),h+theta(P,dist,y[1]))
        upper=2*N-(8-l)*k-min(theta(Q,dist,D+x[1]),k+theta(Q,dist,x[1]))
        a1=max(0,lower-theta(P,b,z[1]))
        a2=max(0,upper-theta(Q,c,D-z[0]))
        if a1+a2>arc:return True
        def piece(a,d,n):
            if n<=0:return 0
            return opt(a,d,-J[min(N,n)])
        bnew=M+P-L+z[0]*max(0,piece(Q,dist,upper)-P)//D
        cnew=M+Q-L+(D-z[1])*max(0,piece(P,dist,lower)-Q)//D
        if bnew<=b and cnew<=c:return False
        b,c=max(b,bnew),max(c,cnew)
    return False
def run(l):
    stack=[(((0,D),)*3,0)]
    count=0;depth=0
    while stack:
        xyz,n=stack.pop()
        if compare(*xyz,l):
            count+=1;depth=max(depth,n);continue
        if n>54 or count>120000:raise Exception((xyz,n,count))
        k=max(range(3),key=lambda j:(xyz[j][1]-xyz[j][0])*(4,5,6)[j])
        a,b=xyz[k]
        m=(a+b)//2
        for box in [(a,m),(m,b)]:
            stack.append((xyz[:k]+(box,)+xyz[k+1:],n+1))
    print('independent',l,count,depth,flush=True)
if __name__=='__main__':
    for l in (4,3,2):run(l)
