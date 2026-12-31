"""Exact homogeneous coefficient check of a two-join channel on seven ports."""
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
    # Apply the inverse at each end on the actual seven-contact words.
    assert len(d)==100
    weak,strong=2875,3160
    scale=(10000-weak)*(10000-strong)
    z=d.copy()
    def rate(w,i):
        return weak if w.count(w[i])==1 else strong
    for i in (2,0):
        out={w:tuple(v*scale for v in a) for w,a in z.items()}
        for w,x in z.items():
            y=join(w,i,1)
            if y==w:continue
            r=rate(w,i)
            shift=r*(scale//(10000-r))
            out[w]=add(out[w],x,shift)
            out[y]=add(out[y],x,-shift)
        z=out
    assert all(min(x)>0 for x in z.values())
    old=z
    t=275
    k=10000-t
    def allowed(w):return w.count(w[1])>1 and w[1]!=w[0] and w[1]!=w[2]
    z={w:tuple(k*k*v for v in a) for w,a in old.items()}
    for w,vec in old.items():
        if not allowed(w):continue
        left=join(w,0,1);right=join(w,1,2)
        both=join(left,1,2)
        z[w]=tuple(10000**2*x for x in vec)
        for u,cost in ((left,t*k),(right,t*k),(both,t*t)):
            assert not allowed(u)
            z[u]=add(z[u],vec,-cost)
    assert len(z)==100 and all(min(x)>0 for x in z.values())
    # Reconstruct all output words using independent coin pairs.
    out=defaultdict(lambda:(0,)*7)
    for w,v in z.items():
        for a,b in product([0,1],repeat=2):
            y=w
            if allowed(w):
                if a:y=join(y,1,0)
                if b:y=join(y,2,1)
            out[y]=add(out[y],v,(t if a else k)*(t if b else k))
    assert out=={w:tuple((k*10000)**2*x for x in v) for w,v in old.items()}
    z=out
    scale*=k*10000
    for i in (0,2):
        out=defaultdict(lambda:(0,)*7)
        for w,x in z.items():
            y=join(w,i,1)
            r=rate(w,i)
            out[w]=add(out[w],x,10000-r)
            out[y]=add(out[y],x,r)
        z=out
    assert z=={w:tuple(v*(10000*scale)**2 for v in a) for w,a in d.items()}
    print('Seven terminals, exact middle and two-rate inversion and reconstruction passed',P,R)
if __name__=='__main__':
    for pair in sys.argv[1:]:calc(*map(int,pair.split(':')))
