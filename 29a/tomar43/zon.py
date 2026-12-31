"""Accumulate the invariant-kernel contributions as sparse polynomials."""
from parse import *
from itertools import combinations, combinations_with_replacement
from functools import cache
from collections import defaultdict
import tarfile
from fractions import Fraction
@cache
def pm(a,b):
    # (1+t)^a(1-t)^b, ordered by exponent
    v=[1]
    for sign in [1]*a+[-1]*b:
        v=[x+sign*y for x,y in zip(v+[0],[0]+v)]
    return [(i,c) for i,c in enumerate(v) if c]
def table():
    tab={}
    with tarfile.open('zonal_5.tgz') as f:
        for p in f:
            if not p.isfile():continue
            a,b,i,j=map(int,re.findall(r'\d+',p.name)[-4:])
            if a+b>14:continue
            terms=[]
            for line in f.extractfile(p):
                if not line.strip(): continue
                *ee,frac=line.decode().split()
                m,n,p1,q=map(int,ee)
                t=(a-i-m-p1,b+i-n-q,a-j-m-n,b+j-p1-q)
                assert all(x>=0 and x%2==0 for x in t)
                s=Fraction(frac.replace('//','/'))
                terms.append((m,n,p1,q,*(x//2 for x in t),s))
            assert (a,b,i,j) not in tab
            tab[a,b,i,j]=terms
            if i!=j:
                tab[a,b,j,i]=[(m,p1,n,q,C,D,A,B,s) for m,n,p1,q,A,B,C,D,s in terms]
            else:
                assert sorted(terms)==sorted((m,p1,n,q,C,D,A,B,s) for m,n,p1,q,A,B,C,D,s in terms)
    return tab
def change(F,i,j):
    # Homogeneous change of variables Xi->Xi+Xj, Xj->Xi-Xj.
    G=defaultdict(int)
    for w,u in F.items():
        if not u:continue
        a,b=(w>>i)&31,(w>>j)&31
        v=w-(a<<i)-(b<<j)
        for t,c in pm(a,b):
            G[v+((a+b-t)<<i)+(t<<j)]+=c*u
    return G
def build():
    tab=table()
    den=math.lcm(*(r[-1].denominator for rows in tab.values() for r in rows))
    scale=den*K
    F={(x,y):defaultdict(int) for x in range(3) for y in range(x,3) if y}
    seen=set()
    for p in files('Z'):
        a,b=map(int,p.name.split('.')[0].split('_')[1:])
        seen.add((a,b))
        mat=matrix(read(p))
        if a==b==0:assert mat[0][0]*100==4399*K
        ix=defaultdict(list)
        idx=0
        for size in range(3):
            for j in range((20-a-b)//2+1):
                for k in range(a-b+1):
                    if (b+k)%2 or size<2 and (k or j or b or size==0 and a):continue
                    ix[size,k].append((j,idx));idx+=1
        assert idx==len(mat)
        for (u,i),rows in ix.items():
            for (v,j),cols in ix.items():
                if u>v or not v:continue
                G=F[u,v]
                Q=[(x+32*y,mat[min(r,s)][abs(r-s)]) for x,r in rows for y,s in cols]
                for e,f,g,h,A,B,C,D,q in tab[a,b,i,j]:
                    const=(q.numerator*(den//q.denominator))<<(A+B+C+D)
                    w=expt([0,0,e,f,g,h])
                    for l,s in pm(A,B):
                        for m,t in pm(C,D):
                            fac=const*s*t
                            offset=w+l+32*m
                            for z,coef in Q:G[offset+z]+=fac*coef
    assert seen=={(a,b) for a in range(15) for b in range(min(a,14-a)+1) if a!=b or a%2==0}
    for pair in F:
        g=F[pair]
        for i,j in [(10,15),(20,25),(10,20),(15,25)]:
            g=change(g,i,j)
        F[pair]=[(tuple((w>>i)&31 for i in (0,5,10,20,15,25)),value) for w,value in g.items() if value]
        print('symbolic',pair,len(F[pair]),flush=True)
    result={}
    for k in range(1,5):
        R=defaultdict(int)
        R[0]=scale if k==1 else 0
        ids={p:t for t,p in enumerate(combinations(range(k),2))}
        subsets=[s for n in range(3) for s in combinations(range(k),n)]
        for U,V in combinations_with_replacement(subsets,2):
            if len(set(U+V))!=k:continue
            a,b=(U[0],U[-1]) if U else (None,None)
            c,d=(V[0],V[-1]) if V else (None,None)
            val=lambda x,y: 0 if x==y or None in (x,y) else 1<<(5*ids[min(x,y),max(x,y)])
            A,B,C,D,E,H=[val(x,y) for x,y in ((a,b),(c,d),(a,c),(a,d),(b,c),(b,d))]
            f=1 if U==V else 2
            for (i,j,l,m,n,o),s in F[len(U),len(V)]:
                R[i*A+j*B+l*C+m*D+n*E+o*H]+=s*f
        result[k]={w:c for w,c in R.items() if c}
        print('family',k,len(result[k]),flush=True)
    return scale,result
if __name__=='__main__':
    import json,os
    S,T=build()
    with gzip.open(Path(os.environ['MINI_RESULTS_DIR'])/'zon.json.gz','wt',compresslevel=1) as g:json.dump([S,T],g)
    print(S,T[1])
