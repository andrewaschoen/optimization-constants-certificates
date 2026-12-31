"""Positive sum-of-squares side. Check every multiplier and expand exactly."""
from parse import *
from fractions import Fraction
from collections import defaultdict
from itertools import combinations,permutations
from functools import cache
import subprocess,sys,os,json
def add(t,v,f=1):
    for w,c in v.items():t[w]+=c*f
def mul(a,b):
    d=defaultdict(int)
    for i,u in a.items():
        for j,v in b.items(): d[i+j]+=u*v
    return {i:c for i,c in d.items() if c}
def prod(arr):
    z={0:1}
    for a in arr:z=mul(z,a)
    return z
@cache
def weights(k):
    ind={p:1<<(5*i) for i,p in enumerate(combinations(range(k),2))}
    def det(verts):
        d=defaultdict(int)
        for p in permutations(verts):
            s=sum(ind[tuple(sorted((i,j)))] for i,j in zip(verts,p) if i!=j)
            d[s]+=(-1)**sum(a>b for a,b in combinations(p,2))
        return {i:c for i,c in d.items() if c}
    def elementary(v):
        for i in range(1,len(v)+1):
            d=defaultdict(int)
            for subset in combinations(v,i):add(d,prod(subset))
            yield {w:c for w,c in d.items() if c}
    yield_list=[{0:1}]
    if k>=3:yield_list.append(det(tuple(range(k))))
    yield_list+=list(elementary([{0:1,q:-1,2*q:-2} for q in ind.values()]))
    if k==4:yield_list+=list(elementary([det(v) for v in combinations(range(4),3)]))
    return yield_list
def check_pre(k,P):
    for ix,Q in enumerate(weights(k)):
        if P.keys()!=Q.keys(): continue
        w=next(iter(P))
        if P[w]*Q[w]>0 and all(P[a]*Q[w]==Q[a]*P[w] for a in P):return ix
    raise RuntimeError((k,len(P),list(P.items())[:4]))
def slow(M,V):
    dest=defaultdict(int)
    for i,row in enumerate(M):
        for j,c in enumerate(row,i):
            c*=1+(j!=i)
            for e,x in V[i]:
                f=c*x
                for h,y in V[j]:dest[e+h]+=f*y
    return {w:v for w,v in dest.items() if v}
def quad(M,V):
    size=sum(map(len,V))
    if size<400 or max(abs(c) for v in V for e,c in v)>=10**6:return slow(M,V)
    parts=[str(len(V))]
    for v in V:
        parts.append(str(len(v))+' '+' '.join(f'{e} {x}' for e,x in v))
    for row in M:
        parts.append(' '.join(f'{x%BASE} {x//BASE}' for x in row))
    output=subprocess.check_output([sys.argv[1]],input=('\n'.join(parts)+'\n').encode())
    d={}
    for a in output.splitlines():
        w,x,y=map(int,a.split()); assert w not in d
        if x+y*BASE:d[w]=x+y*BASE
    if size<=1500:assert slow(M,V)==d
    # Verify two evaluations of every large multiplication as a guard against indexing errors.
    for base in (1,3):
        mod=1000000007
        Y=[sum(c*pow(base,e,mod) for e,c in v)%mod for v in V]
        raw=sum(y*Y[i]*Y[j]*(1+(i!=j)) for i,row in enumerate(M) for j,y in enumerate(row,i))%mod
        assert sum(u*pow(base,w,mod) for w,u in d.items())%mod==raw
    return d
BASE=1<<72
def sos():
    D=1
    groups={}
    for p in files('S'):
        k=int(p.name[5])
        text=read(p);M=matrix(text)
        n=len(M)
        for t,(pre,v) in enumerate(polynomials(text,n)):
            sp,[pp]=integer([pre])
            P=dict(pp)
            assert len(P)==len(pp)>0
            ix=check_pre(k,P)
            sv,V=integer(v)
            assert max(map(deg,P))+2*max(deg(e) for r in V for e,c in r)<=20
            assert all(e<1<<(5*math.comb(k,2)) for r in V for e,c in r)
            sc=sp*sv*sv
            D=math.lcm(D,sc)
            key=(k,ix,tuple(sorted(P.items())))
            if key not in groups:groups[key]=(1,defaultdict(int))
            old,T=groups[key]
            l=math.lcm(old,sc)
            if old!=l:
                for w in T:T[w]*=l//old
            H=quad(M,V)
            add(T,H,l//sc)
            groups[key]=l,T
        print('SOS',k,p.name,n,ix,flush=True)
    results={k:defaultdict(int) for k in range(1,5)}
    for (k,ix,items),(l,T) in groups.items():
        print('product',k,ix,len(items),len(T),flush=True)
        add(results[k],mul(dict(items),T),D//l)
    return D*K,results
if __name__=='__main__':
    scale,rows=sos()
    print('SCALE',scale,'constant',dict(rows[1]),flush=True)
    with gzip.open(Path(os.environ['MINI_RESULTS_DIR'])/'sos.json.gz','wt',compresslevel=1) as f:json.dump([scale,rows],f)
