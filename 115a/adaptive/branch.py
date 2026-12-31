"""Second proof of the 7-terminal identity. Sum branches at integer ray
samples, undo the joins by direct triangular solve, recover power coefficients
by exact finite differences. X=t, Y=1 are homogeneous arguments."""
from itertools import product
from math import factorial
import sys
D=10**24
def interp(v):
    out=[0]*7
    poly=[1]
    for k in range(7):
        c,r=divmod(v[0],factorial(k))
        assert r==0
        for i,z in enumerate(poly):out[i]+=c*z
        poly=[a-k*b for a,b in zip([0]+poly,poly+[0])]
        v=[b-a for a,b in zip(v,v[1:])]
    return out

def tables(P,R,a=8200,b=8200):
    u=P*10**16+P**2*(10**8-P);v=P*P*(3*10**8-2*P)
    series=[]
    for t in range(7):
        U=R**2*10**8*t+u;V=R**3*t+v
        # Modified A law on the two outgoing indicators.
        M=[[D*(t+1)*V-2*U**2+U*V,(U-V)*U],[(U-V)*U,U*V]]
        assert min(map(min,M))>=0
        # Join probabilities on one side with outer indicator i and central link m.
        def one(i,m):
            r=[0]*5
            for k in (0,1):
                L=(a*M[1][k] if i else 10000*M[0][k]+(10000-a)*M[1][k])
                ac=m*k*(10000*u-b*v)
                az=k*b*(u-m*v);cz=m*b*(u-k*v)
                full=m*k*b*v;idle=10000*D-ac-az-cz-full
                for h,w in enumerate([idle,ac,az,cz,full]):r[h]+=L*w
            return r
        f=[[one(i,m) for m in (0,1)] for i in (0,1)]
        vec={}
        for i,j,l,r in product(range(2),range(2),range(5),range(5)):
            vec[i,j,l,r]=sum(M[m][n]*f[i][m][l]*f[j][n][r] for m,n in product(range(2),repeat=2))
        assert sum(vec.values())==(D*(t+1)*V)**3*(D*10**8)**2
        series.append(vec)
    return {w:interp([z[w] for z in series]) for w in series[0]}
def check(z,weak,strong):
    for side in [2,3]:
        y={}
        # common scale (10000-weak)(10000-strong) on inverse law
        for w,u in z.items():
            i=w[side-2]
            j=w[side]
            def mul(k):
                return (10000-weak) if i or k==2 else (10000-strong)
            if j not in (1,4):
                y[w]=[10000*mul(j)*x for x in u]
            else:
                src=[(k,w[:side]+(k,)+w[side+1:]) for k in ([0] if j==1 else [2,3])]
                y[w]=[(10000-weak)*(10000-strong)*x-sum(mul(k)*(strong if i or k==2 else weak)*z[l][h] for k,l in src) for h,x in enumerate(u)]
        z=y
    return z

def ok(z,t,d=10000,independent=True):
    # t is the marginal for each arm in either case
    N=(d-t)**2 if independent else d-2*t
    y={w:[N*a for a in v] for w,v in z.items()}
    for (i,j,a,b),v in z.items():
        if 3 not in (a,b) or a in (1,4) or b in (1,4):continue
        A=1 if a==0 else 4;B=1 if b==0 else 4
        y[i,j,a,b]=[s*(d**2 if independent else d) for s in v]
        def take(c,e,r):
            y[i,j,c,e]=[u-r*x for u,x in zip(y[i,j,c,e],v)]
        take(A,b,t*(d-t) if independent else t)
        take(a,B,t*(d-t) if independent else t)
        take(A,B,t**2 if independent else 0)
    assert [sum(v[k] for v in y.values()) for k in range(7)]==[N*sum(v[k] for v in z.values()) for k in range(7)]
    return min((x,w,i) for w,v in y.items() for i,x in enumerate(v))
