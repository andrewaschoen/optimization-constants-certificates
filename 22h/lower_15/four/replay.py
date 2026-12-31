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
def run():
    q=[(0,D,L,9*L//4,0)]; n=deep=0
    while q:
        a,b,e,f,h=q.pop()
        R=sq((a,b))
        S=R+(D-b)*(e-L)//D
        G=R+D*min(a,D-b)
        T=S+a*D
        O=max(S,R+2*(D-b)*D)
        cost=theta(R,R,D)
        root=isqrt(f)+1
        if max(3*cost+theta(R,G,D)+theta(G,S,root),
               2*cost+2*theta(R,G,D)+theta(R,S,root),
               2*cost+theta(R,G,D)+theta(G,S,D)+theta(R,S,root),
               3*cost+theta(R,O,D)+theta(R,O,root),
               3*cost+theta(R,T,D)+theta(R,T,root))<2*N:
            deep=max(deep,h);n+=1
            continue
        if h>40:raise ValueError((a,b,e,f,h))
        if (b-a)*D>=f-e:
            m=(a+b)//2;q.extend([(a,m,e,f,h+1),(m,b,e,f,h+1)])
        else:
            m=(e+f)//2;q.extend([(a,b,e,m,h+1),(a,b,m,f,h+1)])
    print('independent spherical cover',n,deep)
if __name__=='__main__':run()
