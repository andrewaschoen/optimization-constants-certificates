"""Check exact Gram realizations of every input kernel on two orthogonal frames.
The harmonic feature candidates follow A. Houlberg et al. We independently test
the three trace equations and the Fischer inner products symbolically.
"""
from fractions import Fraction as F
from collections import defaultdict
from functools import cache
from itertools import product
from math import comb, factorial as fact, lcm
import re,tarfile
if not __debug__: raise RuntimeError
# u=a.x, v=b.x, w=a.y, z=b.y, R=x.x, S=x.y, T=y.y
# where a,b are orthonormal vectors in R^5.
u,v,w,z,R,S,T=range(7)
# (first derivative, second derivative or None, factor variable or None, coefficient)
xx=[(u,u,None,1),(v,v,None,1),(u,R,u,4),(v,R,v,4),(u,S,w,2),(v,S,z,2),
    (R,R,R,4),(R,S,S,4),(S,S,T,1),(R,None,None,10)]
flip=[w,z,u,v,T,S,R,None]
yy=[(flip[i],None if j is None else flip[j],None if m is None else flip[m],c) for i,j,m,c in xx]
xy=[(u,w,None,1),(v,z,None,1),(u,S,u,1),(v,S,v,1),(u,T,w,2),(v,T,z,2),
    (R,w,u,2),(R,z,v,2),(S,w,w,1),(S,z,z,1),(R,S,R,2),(R,T,S,4),(S,S,S,1),
    (S,T,T,2),(S,None,None,5)]
def diff(P,ops):
    out=defaultdict(int)
    for e,x in P.items():
        for i,j,m,c in ops:
            if not e[i]:continue
            k=list(e);t=c*k[i];k[i]-=1
            if j is not None:
                if not k[j]:continue
                t*=k[j];k[j]-=1
            if m is not None:k[m]+=1
            out[tuple(k)]+=x*t
    return {e:q for e,q in out.items() if q}
def harmonic(a,b,i):
    Q={(a-i-h,i+h,h,b-h,0,0,0):(-1)**h*comb(b,h) for h in range(b+1)}
    H=Q.copy()
    for op,var,n,mult in [(yy,T,b//2,lambda k:2*k*(2*b+1-2*k)),(xy,S,b,lambda k:k*(a+b+2-k)),(xx,R,a//2,lambda k:2*k*(2*a+3-2*k))]:
        P=H;G=defaultdict(F,H);scale=F(1)
        for k in range(1,n+1):
            P=diff(P,op)
            scale=-scale/mult(k)
            for d,c in P.items():
                e=list(d);e[var]+=k;G[tuple(e)]+=scale*c
        H={k:q for k,q in G.items() if q}
    assert {e:c for e,c in H.items() if not any(e[4:])}==Q
    assert all(not diff(H,op) for op in (xx,xy,yy)),(a,b,i)
    return H
@cache
def radial(r,s,t):
    # x=A c+B d, y=C c+D d. Return exponents of A,C and coefficient.
    return [(2*i+j,2*k+j,comb(r,i)*comb(s,j)*comb(t,k)) for i in range(r+1)
            for j in range(s+1) for k in range(t+1)]
def gram(a,b,i,H):
    den=lcm(*(q.denominator for q in H.values()))
    G=defaultdict(int)
    for (U,V,W,Z,r,s,t),coef in H.items():
        m=int(coef*den)
        for h,k,l,o in product(range(U+1),range(V+1),range(W+1),range(Z+1)):
            val=m*comb(U,h)*comb(V,k)*comb(W,l)*comb(Z,o)
            exp=(h+l,k+o,U+W-h-l,V+Z-k-o)
            for dx,dy,c in radial(r,s,t):
                A=h+k+dx
                C=l+o+dy
                B,D=a-A,b-C
                j=B-C
                if not (0<=j<=i and (j+b)%2==0):continue
                assert A==a-j-C and B==j+C and 0<=C<=b
                G[j,exp]+=val*c*fact(A)*fact(B)*fact(C)*fact(D)*(-1)**C*comb(b,C)
    return {key:F(val,den) for key,val in G.items() if val}
table={}
with tarfile.open('zonal_5.tgz') as tar:
    for f in tar:
        if not f.isfile():continue
        a,b,i,j=map(int,re.findall(r'\d+',f.name)[-4:])
        if a+b>14:continue
        assert (a,b,i,j) not in table
        d={}
        for line in tar.extractfile(f):
            if not line.strip():continue
            *digits,raw=line.decode().split()
            e=tuple(map(int,digits))
            assert e not in d and len(e)==4
            d[e]=F(raw.replace('//','/'))
            m,n,p,q=e
            fa=(a-i-m-p,b+i-n-q,a-j-m-n,b+j-p-q)
            assert all(t>=0 and t%2==0 for t in fa)
        table[a,b,i,j]=d
seen=set();blocks=0
for a in range(15):
    for b in range(min(a,14-a)+1):
        indices=[i for i in range(a-b+1) if (i+b)%2==0]
        if not indices:continue
        mult=None
        for i in indices:
            g=gram(a,b,i,harmonic(a,b,i))
            exp={}
            for j in indices:
                if j>i:continue
                key=a,b,i,j;seen.add(key)
                exp.update({(j,t):q for t,q in table[key].items()})
            assert g.keys()==exp.keys(),(a,b,i,len(g),len(exp))
            if mult is None:
                key=next(iter(g));mult=exp[key]/g[key]
                assert mult>0
            assert all(exp[key]==mult*q for key,q in g.items()),(a,b,i)
        print('Gram',a,b,mult,flush=True);blocks+=1
assert blocks==60 and seen==set(table) and len(seen)==490
assert sum(map(len,table.values()))==22622
print('PASS 60 harmonic Gram representations, 490 polynomials, 22622 terms')
