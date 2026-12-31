"""Independent coefficient proof of the Gram identity. No interpolation or symmetry test."""
from math import isqrt, factorial
from collections import defaultdict
from functools import cache
from itertools import permutations,product
from pathlib import Path
from hashlib import sha256
import json

def must(ok,reason):
    if not ok: raise ArithmeticError(reason)

def basis():
    # Explicit Hermite rows in the upstream format. No representation theorem is required.
    def cols(*weights):
        return [(w,[]) for w in weights]
    B={}
    for parity,tag in enumerate('gu'):
        A=B['A1'+tag]=cols(1)
        D=B['A2'+tag]=cols(1)
        E=B['E'+tag]=cols(3,1)
        for a,b,c in product(range(parity,22,2),repeat=3):
            if a<b or b<c or a+b+c>21: continue
            A[0][1].append([(t,1) for t in sorted(set(permutations((a,b,c))))])
            if a==c: continue
            if a==b or b==c:
                u,v=(a,b) if b==c else (c,a)
                seq=[(u,v,v),(v,u,v),(v,v,u)]
                weights=[((1,-1,0),(1,1,-2))]
            else:
                seq=[(c,a,b),(c,b,a),(a,c,b),(b,c,a),(a,b,c),(b,a,c)]
                D[0][1].append(list(zip(seq,(1,-1,-1,1,1,-1))))
                weights=[((1,1,-1,-1,0,0),(1,1,1,1,-2,-2)),((1,-1,-1,1,-2,2),(-3,3,-3,3,0,0))]
            for pair in weights:
                for (_,rows),w in zip(E,pair):
                    rows.append([(t,k) for t,k in zip(seq,w) if k])
    for p,pos,neg in [(1,'T1u','T2u'),(0,'T2g','T1g')]:
        for name,sgn in ((pos,1),(neg,-1)):
            B[name]=cols(1,1,1)
            for a,b,c in product(range(p,22,2),range(1-p,22,2),range(1-p,22,2)):
                if a+b+c>21 or b<c or (b==c and sgn<0): continue
                for j,(_,rows) in enumerate(B[name]):
                    row=[((a,b,c),1)]
                    if b!=c: row.append(((a,c,b),sgn))
                    rows.append([(t[-j:]+t[:-j],v) for t,v in row])
    return B

def positive(M):
    n=len(M)
    must(n and all(len(r)==n and all(type(x)==int for x in r) for r in M),'square integer block')
    must(all(list(r)==v for r,v in zip(zip(*M),M)),'symmetry')
    # Independent approximant, arbitrary if the residual check passes.
    K=1<<160
    R=[]
    for i in range(n):
        r=[]
        for j,s in enumerate(R):
            r.append((K*M[i][j]-sum(x*y for x,y in zip(r,s)))//s[-1])
        t=K*M[i][i]-sum(x*x for x in r)-(1<<115)
        must(t>0,'nonpositive pivot')
        R.append(r+[isqrt(t)])
    diag=[0]*n
    for i,r in enumerate(R):
        for j in range(i+1):
            diff=M[i][j]*K-sum(x*y for x,y in zip(r,R[j]))
            if i==j:diag[i]+=diff
            else:
                diag[i]-=abs(diff)
                diag[j]-=abs(diff)
    must(min(diag)>0,'residual')
    return min(diag)

@cache
def H(n):
    # Coefficients of the physicists' H_n at x^j.
    return [(n-2*j,(-1)**j*factorial(n)*2**(n-2*j)//(factorial(j)*factorial(n-2*j))) for j in range(n//2+1)]
@cache
def conv(a,b):
    d=defaultdict(int)
    for i,u in H(a):
        for j,v in H(b):
            must((i+j)%2==0,'odd product')
            d[(i+j)//2]+=u*v
    return list(d.items())

def gram(w):
    q=defaultdict(int)
    b=basis()
    must(set(b)==set(w['W_int'])==set(w['exps']),'keys')
    e=max(max(r) for r in w['exps'].values())
    for name,parts in b.items():
        M=w['W_int'][name]
        scale=w['exps'][name]
        must(len(M)==len(scale) and all(type(t)==int and t>=0 for t in scale),'exps')
        margin=positive(M)
        print('PSD',name,len(M),'residual lower',margin)
        for mult,rows in parts:
            must(len(rows)==len(M) and mult>0,'basis')
            for i,row in enumerate(rows):
                for j in range(i+1):
                    value=(mult*M[i][j])<<(2*e-scale[i]-scale[j]+int(i!=j))
                    if not value: continue
                    for u,a in row:
                        for v,c in rows[j]:
                            keys=tuple((l,r) if l<r else (r,l) for l,r in zip(u,v))
                            q[keys]+=value*a*c
    # Linear contraction in each coordinate separately.
    for axis in range(3):
        out=defaultdict(int)
        for key,value in q.items():
            if value:
                for i,c in conv(*key[axis]):
                    out[key[:axis]+(i,)+key[axis+1:]]+=c*value
        q=out
    return q,1<<(2*e+w['S_W_bits'])
def check(w):
    q,den=gram(w)
    h=defaultdict(int)
    for *orb,v in w['q_int']:
        for a,b,c in set(permutations(orb)):
            for ijk in product(H(2*a),H(2*b),H(2*c)):
                (i,A),(j,B),(k,C)=ijk
                h[i//2,j//2,k//2]+=v*A*B*C*2**((i+j+k)//2)
    must(len(h)==2024 and all(q[k]*w['D_Q']==h[k]*den for k in set(q)|set(h)),'coefficient identity')
    print('Gram/Hermite identity in all',len(h),'squared monomials')
if __name__=='__main__':
    raw=Path('witness.json').read_bytes()
    must(sha256(raw).hexdigest()=='756dd860576395f1256514e0d889ddd025102db5537669537131870f574c444e','digest')
    check(json.loads(raw))
