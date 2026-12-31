"""Exact homogeneous coefficient check of the affine channel on seven ports."""
from itertools import product
from collections import defaultdict
from math import comb
import sys
def prod(u,v):
    out=[0]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):
            out[i+j]+=a*b
    return tuple(out)
def add(u,v,f=1):
    return tuple(a+f*b for a,b in zip(u,v))
def join(w,i,j):
    x,y=sorted([w[i],w[j]])
    return tuple(x if a==y else a for a in w)
def cell(w,k,t):
    a,b,c=[(0,3,7),(1,8,9),(2,10,6),(4,7,8),(5,9,10)][k]
    if t==0:return w
    if t==1:return join(w,b,c)
    if t in (2,4):w=join(w,a,b)
    if t in (3,4):w=join(w,a,c)
    return w
def calc(P,R):
    D=10**24
    u=P*10**16+P**2*(10**8-P)
    v=P*P*(3*10**8-2*P)
    B=[D-3*u+2*v,u-v,u-v,u-v,v]
    U=(R*R*10**8,u);V=(R**3,v)
    total=prod((D,D),V)
    pair=prod(add(U,V,-1),U)
    full=prod(U,V)
    A=[add(add(total,full,-1),pair,-2),(0,)*3,pair,pair,full]
    assert min(min(a) for a in A)>=0 and min(B)>0
    d=defaultdict(lambda:(0,)*7)
    for ts in product((0,2,3,4),(0,2,3,4),(0,2,3,4),range(5),range(5)):
        w=tuple(range(11));x=(B[ts[3]]*B[ts[4]],)
        for k,t in enumerate(ts):
            w=cell(w,k,t)
            if k<3:x=prod(x,A[t])
        w=w[:7];d[w]=add(d[w],x)
    orbit=d
    for pos in (3,4,5,6):
        nxt=defaultdict(lambda:(0,)*7)
        for w,x in orbit.items():
            raw=list(w);raw[pos]=20
            y=tuple(raw.index(c) for c in raw)
            nxt[w]=add(nxt[w],x,82)
            nxt[y]=add(nxt[y],x,18)
        orbit=nxt
    d=orbit
    assert tuple(map(sum,zip(*d.values())))==prod(prod(prod(total,total),total),(D**2*100**4,))
    # Solve the triangular system on literal seven-terminal partitions.
    # Y counts the triangle degree. No grouping by side labels.
    assert len(d)==100
    b=(1000,1000)
    rates=[(330,r) for r in (288,316,316,347)]
    N=(1,)
    for h in rates:N=prod(N,prod(add(b,h,-1),add(b,h,-1)))
    rhs={w:prod(a,prod(N,prod(b,b))) for w,a in d.items()}
    solved={}
    for w in sorted(d,key=lambda w:-len(set(w))):
        eligible=w.count(w[1])>1 and w[1] not in (w[0],w[2])
        q=[rates[2*eligible+(w.count(w[j])>1)] for j in (0,2)]
        terms=defaultdict(lambda:(0,0,0))
        for mask in range(4):
            v=w;x=(1,)
            for i in range(2):
                if mask>>i&1:
                    x=prod(x,q[i]);v=join(v,i,i+1)
                else:x=prod(x,add(b,q[i],-1))
            assert v in d
            terms[v]=add(terms[v],x)
        assert tuple(map(sum,zip(*terms.values())))==prod(b,b)
        diag=terms.pop(w)
        temp=list(rhs[w]);y=[]
        for j in range(15):
            t,e=divmod(temp[j],diag[0])
            assert e==0 and t>0
            y.append(t)
            for k,h in enumerate(diag):temp[j+k]-=t*h
        assert not any(temp)
        solved[w]=tuple(y)
        for v,coef in terms.items():
            assert v not in solved
            rhs[v]=add(rhs[v],prod(y,coef),-1)
    assert tuple(map(sum,zip(*solved.values())))==prod(N,tuple(map(sum,zip(*d.values()))))
    print('DIRECT PASS',P,R,len(solved),'words, 15 positive coefficients each')
if __name__=='__main__':
    for pair in sys.argv[1:]:calc(*map(int,pair.split(':')))
