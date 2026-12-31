"""Exact unrounded check of the two most sensitive endpoint orbit sums.
Push a sparse distribution on partitions inwards one vertex at a time.
No external package, recurrence table or C++ oracle is used.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import sys
Q=10**8
D=Q**3
def require(v):
    if not v:raise ValueError('spot check failed')
def adj(a):
    x,y=a
    t=1 if x%3==1 else -1
    return [(x+t*i,y+t*j) for i,j in [(1,1),(1,-2),(-2,1)]]
def edge(a,b):return tuple(sorted([a,b]))
hexagon={(1,1),(-1,-1),(1,-2),(-1,2),(-2,1),(2,-1)}
S={(x+3*a,y+3*b) for a in range(3) for b in range(-a,1) for x,y in hexagon}
T={v for v in S if (v[0]-3,v[1]) in S}
g=(4,-2)
def ports(V,outs):
    C={v:edge(v,u) for u in V for v in adj(u) if v not in V}
    require(set(C)==set(outs) and len(C)==sum(v not in V for u in V for v in adj(u)))
    return [C[z] for z in outs]
extr=ports(S,[(-4,2),(-2,4),(1,4),(4,4),(8,2),(10,-2),(10,-5),(10,-8),(8,-10),(4,-8),(1,-5),(-2,-2)])
intr=ports(T,[(-1,2),(1,4),(4,4),(8,2),(10,-2),(10,-5),(10,-8),(7,-8),(4,-5),(1,-2)])
def canon(t):
    label={};a=[];mark=0;unused=2
    for x in t:
        if x not in label:
            if x in (0,1):label[x]=mark;mark+=1
            else:label[x]=unused;unused+=1
        a.append(label[x])
    return tuple(a) if mark==2 else None
def code(w):
    return sum(a<<(4*i) for i,a in enumerate(w))
def unpack(k,n):return tuple(k>>(4*i)&15 for i in range(n))
def reflect(w):return canon(w[(3-i)%10] for i in range(10))
def detach(v,pos):
    w=list(v);w[pos]=70
    return canon(w)
def push(values,cut,region,leave,side):
    while region!=leave:
        # Prefer as many current exterior legs as possible. The choices
        # within a tie are independent of either full verifier's order.
        a=max(region-leave,key=lambda z:(sum(x not in region for x in adj(z)),z[1],-z[0]))
        legs=[edge(a,z) for z in adj(a)]
        ii=[i for i,e in enumerate(cut) if e in legs]
        keep=[i for i,e in enumerate(cut) if e not in legs]
        new=[e for e in legs if e not in cut]
        require(len(ii)+len(new)==3 and ii)
        u,v=laws[side if a[0]%3==1 else 1]
        z=defaultdict(int)
        for w,weight in values.items():
            links=[w[i] for i in ii]+[40,41,42][:len(new)]
            output=[w[i] for i in keep]+links[len(ii):]
            options=[((),D-3*u+2*v),(links,v)]
            options.extend(((links[j],links[(j+1)%3]),u-v) for j in range(3))
            for group,prob in options:
                if 0 in group and 1 in group:continue
                leader=min(group,default=80)
                b=canon(leader if x in group else x for x in output)
                if b is not None:z[b]+=weight*prob
        cut=[cut[i] for i in keep]+new
        region=region-{a};values=z
        print(len(region),len(cut),len(values),flush=True)
    return values,cut
def test(k,side,expected):
    w=unpack(k,12)
    orbit={canon(w[(offset+sign*i)%12] for i in range(12)) for offset in (0,4,8) for sign in (-1,1)}
    require(None not in orbit and len(orbit) in (3,6))
    state=defaultdict(int)
    for key in orbit:
        for bmask in range(64):
            v=key;weight=1
            for l in range(6):
                c=4*(l//2)+2
                end=c+(1 if l%2 else -1)
                mark=key[c]
                eligible=(mark<2 or key.count(mark)>1) and mark not in (key[c-1],key[c+1])
                bit=(bmask>>l)&1
                weight*=11 if bit else 389
                if eligible and bit:
                    i,m=sorted((v[c],v[end]))
                    if (i,m)==(0,1):break
                    v=canon(i if x==m else x for x in v)
                    require(v is not None)
            else:state[v]+=weight
    # Draw the six optional joins on the raw word before sampling the spokes.
    for j in (6,10,1,5,2,9):
        z=defaultdict(int)
        for w,count in state.items():
            end=w[j if j%4==1 else j+1]
            rate=q if end>=2 and w.count(end)==1 else 3160
            z[w]+=(10000-rate)*count
            i,k1=sorted(w[j:j+2])
            if (i,k1)!=(0,1):
                m=canon(i if c==k1 else c for c in w)
                require(m is not None)
                z[m]+=rate*count
        state=z
    for j in range(12):
        u,v=laws[1 if j%4==0 else side]
        z=defaultdict(int)
        for w,count in state.items():
            z[w]+=3*v*count
            a=detach(w,j)
            if a is not None:z[a]+=3*(u-v)*count
        state=z
    state,cut=push(state,extr,S,T,side)
    ind=[cut.index(e) for e in intr]
    correction=0
    for w,wgt in state.items():
        word=canon(w[j] for j in ind)
        if code(word) in co:val=co[code(word)][side]
        elif code(reflect(word)) in co:val=-co[code(reflect(word))][side]
        else:
            require(word==reflect(word));val=0
        correction+=val*wgt
    state,cut=push(state,cut,T,{g},side)
    du=laws[1][0]-laws[0][0];dv=laws[1][1]-laws[0][1]
    derivative=sum(c*(2*du-dv if len(set(w))==2 else du) for w,c in state.items())
    num=(1 if P>52440500 else -1)*derivative*M+correction*dv*D**13
    den=400**6*10000**6*(2*D)**12*D**22*M
    ans=Fraction(num,den)
    print('EXACT',hex(k),side,len(orbit),ans,flush=True)
    floor=10**12*num//den
    print('floor',floor,'directed',expected,flush=True)
    require(expected<=floor<expected+500)
with Path(sys.argv[1]).open() as f:
    P,R,q,M,N=map(int,next(f).split())
    require(52435000<=P<=52449000 and 80780000<=R<=80800000 and (q,M,N)==(2875,10**9,109023))
    laws=[(R*R*Q,R**3),(P*Q*Q+P*P*(Q-P),P*P*(3*Q-2*P))]
    co={}
    for row in f:
        k,a,b,c=row.split();co[int(k,16)]=(int(a),int(c))
    require(len(co)==N)
require(len(sys.argv)==6)
for side in range(2):
    test(int(sys.argv[2+side*2],16),side,int(sys.argv[3+side*2]))
print('SPOTS PASS')
