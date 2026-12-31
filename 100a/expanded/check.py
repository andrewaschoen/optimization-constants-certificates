"""Verify the pattern transfers, pair reduction and integer clearing.
Invoke with a precompiled check.cpp executable and the pinned input file.
The radial proof is checked separately by radial.py on the same input.
"""
import gzip
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib, json, subprocess, sys

PIN = 'f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f'
A = -19725641835
HERE = Path(__file__).resolve().parent
# Each of these permutations is checked against every pair distance.
FLIP = [
 [10,1,7,13,11,5,9,2,8,6,0,4,12,3,25,26,27,28,29,30,31,32,33,34,35,14,15,16,17,18,19,20,21,22,23,24],
 [5,7,8,9,6,0,4,1,2,3,23,24,25,26,27,28,29,30,31,32,33,34,35,10,11,12,13,14,15,16,17,18,19,20,21,22],
 [3,1,2,0,4,19,20,21,22,23,24,25,26,27,28,29,30,31,32,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
]
def need(b, msg):
    if not b: raise ValueError(msg)

def integer(x):
    return type(x) is int

def D(p,q):
    a,b,c,d = [x-y for x,y in zip(p,q,strict=True)]
    return Q(a*a+33*b*b+3*c*c+99*d*d,1296), Q(a*b+3*c*d,648)

def radius_squared(key):
    k,a,b=key
    if k=='rat':return Q(a*a,b*b),0
    if k=='sqrt_rat':return Q(a,b),0
    need(k=='q33','wrong radius type')
    return Q(a,1296),Q(b,1296)

def prepare(c,add):
    probes=c['probes']
    need(len(probes)==3,'number of probes')
    dm=[]; tris=[]; W=Counter(); K=0
    base=[[] for _ in probes]; extra=[[] for _ in probes]
    for i,p in enumerate(probes):
        n=p['n']; pts=p['coords']
        need(n==len(pts)==len(p['sing']) and 0<n<=36,'dimensions')
        need(0<p['nC']<p['nC']+p['nL']<n,'partition')
        d=[[D(a,b) for b in pts] for a in pts]
        dm.append(d)
        need(all(d[a][b]!=(0,0) for a,b in combinations(range(n),2)),'distinctness')
        need(sorted(FLIP[i])==list(range(n)) and
             all(d[a][b]==d[FLIP[i][a]][FLIP[i][b]] for a,b in combinations(range(n),2)),'flip')
        tris.append([sum(1<<a for a in t) for t in combinations(range(n),3)
                     if all(d[a][b]==(1,0) for a,b in combinations(t,2))])
        K+=sum(p['sing'])
        for a,s in enumerate(p['sing']):base[i].append(([a],[1],[s],1))
        for a,b,w in p['pairs']:
            W[d[a][b]]+=w
            base[i].append(([a,b],[3],[w],1))

    def shape(i,u):
        need(integer(i) and 0<=i<3 and len(set(u))==len(u) and
             all(integer(j) and 0<=j<len(dm[i]) for j in u),'ordered sites')
        return tuple(dm[i][a][b] for a,b in combinations(u,2))
    def install(dest,sides,keys,values):
        need(len(keys)==len(values) and 0<len(keys)<2**30 and len(set(keys))==len(keys),'table')
        need(all(map(integer,values)),'weights')
        i0,x0,_=sides[0]
        k=len(x0); template=shape(i0,x0)
        need(0<k<=(30 if dest is extra else 20),'projection size')
        need(all(integer(j) and 0<=j<1<<k for j in keys),'pattern index')
        need(sum(s for i,x,s in sides)==0,'unbalanced')
        for i,x,s in sides:
            need(len(x)==k and shape(i,x)==template,'distance mismatch')
            dest[i].append((x,keys,values,s))
    for t in c['transfers']:
        sides=[(t['pa'],x,t['w_u']) for x in t['u_list']]
        sides+=[(t['pb'],y,-t['w_v']) for y in t['v_list']]
        v=t['entries_flat']
        install(base,sides,v[::2],v[1::2])
    for i,j,x,y,keys,values in add:
        shape(i,x);shape(j,y)
        sides=[]
        # A positive entry increases the GAP on x, hence DECREASES its score.
        for t,u,s in ((i,x,-1),(j,y,1)):
            sides.extend([(t,u,s),(t,[FLIP[t][a] for a in u],s)])
        install(extra,sides,keys,values)
    for i in range(3):
        budget=sum(abs(s)*max(map(abs,v)) for x,k,v,s in base[i]+extra[i])
        need(budget<2**60,'int64 budget')
        print('Probe',i,'triangles',len(tris[i]),'absolute budget',budget)
    print('Transfers',len(c['transfers']),'+',len(add),'new entries',sum(len(t[4]) for t in add))

    for h in c['aux_ineqs']:
        b=h['b_vec'];lam=h['lam'];z=h['den']
        need(all(x in (-1,1) for x in b) and lam>0 and z>0,'hypermetric parameters')
        if h['kind']=='grid2d_hm':
            pts=h['pts'];metric=1
        else:
            need(h['kind']=='tri7_hm','auxiliary kind')
            pts=[(0,0)]+[(a*r,d*r) for r in (h['r1'],h['r2']) for a,d in ((2,0),(-1,1),(-1,-1))]
            z*=2;metric=3
        need(len(b)==len(pts),'hypermetric sizes')
        K-=b.count(-1)*lam
        for i,j in combinations(range(len(b)),2):
            x,y=pts[i];u,v=pts[j]
            W[Q((x-u)**2+metric*(y-v)**2,z*z),0]-=b[i]*b[j]*lam
    stated=Counter()
    for r,w in zip(c['bessel_radii'],c['bessel_weights'],strict=True):
        stated[radius_squared(r)]+=w
    need({k:v for k,v in W.items() if v}=={k:v for k,v in stated.items() if v},'spectral coefficients')
    G=sum(W.values())
    need((K,G)==(1000000000003,-19724771957),'totals')
    print('K',K,'G',G,'A',A,'spectral terms',len(c['bessel_weights']),flush=True)
    return base,extra,tris,K,G

def clearing(claim,K,G):
    B=sum(claim['maxima'])
    n=claim['numerator'];q=claim['denominator']
    need(all(integer(x) for x in [n,q,*claim['maxima']]) and 0<n<q and
         len(claim['maxima'])==3 and all(0<x<2**60 for x in claim['maxima']),'claim syntax')
    M=(G-A)*n*n+(K+A)*n*q-B*q*q
    need(G>=A and K+A>0 and M>0,'clearing')
    print('B',B,'bound',n,'/',q,'margin numerator',M,flush=True)

def finite(exe,c,claim,base,extra,tris):
    proc=subprocess.Popen([str(Path(exe).resolve())],stdin=subprocess.PIPE,text=True)
    try:
        for i,p in enumerate(c['probes']):
            print(p['n'],p['nC'],p['nL'],claim['maxima'][i],len(tris[i]),*tris[i],file=proc.stdin)
            for group in (base[i],extra[i]):
                print(len(group),file=proc.stdin)
                for x,keys,values,s in group:
                    print(len(x),*x,len(keys),file=proc.stdin)
                    proc.stdin.write(' '.join(f'{k} {s*v}' for k,v in zip(keys,values,strict=True))+'\n')
    finally:
        proc.stdin.close()
        need(proc.wait()==0,'maximization failed')

if __name__=='__main__':
    source=Path(sys.argv[2]).read_bytes()
    need(hashlib.sha256(source).hexdigest()==PIN,'Tir v4 hash mismatch')
    c=json.loads(source); add=json.loads(gzip.open(HERE/'overlaps.json.gz').read())
    claim=json.loads((HERE/'claim.json').read_bytes())
    base,extra,tris,K,G=prepare(c,add)
    clearing(claim,K,G)
    finite(sys.argv[1],c,claim,base,extra,tris)
    print('PASS finite and clearing. Check radial.py separately.')
