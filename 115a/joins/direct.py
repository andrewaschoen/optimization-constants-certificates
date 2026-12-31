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
    data=[]
    for i,j in ((0,1),(1,2),(0,2)):
        z=defaultdict(lambda:(0,)*7)
        for w,x in d.items():
            v=join(w,i,j) if (i,j)!=(0,2) else join(join(w,0,1),1,2)
            z[v]=add(z[v],x)
        assert set(z)<=set(d)
        data.append(z)
    print('patch',P,R,'words',len(d))
    def feasible(r,den=10000):
        for w,x in d.items():
            a,b,c=(z[w] for z in data)
            for k in range(7):
                if x[k]*den**2-(a[k]+b[k])*r*den+c[k]*r*r<0:return w,k
        return None
    lo,hi=0,10000
    while lo+1<hi:
        mid=(lo+hi)//2
        if feasible(mid) is None:lo=mid
        else:hi=mid
    print('valid retention',lo,'/10000, invalid at',hi,feasible(hi))
    assert not feasible(lo)
if __name__=='__main__':
    for pair in sys.argv[1:]:calc(*map(int,pair.split(':')))
