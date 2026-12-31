"""Secondary cover. Reuses the earlier arc prices and fixed-point primitives.
All three additional tests are implemented here independently of their primary code.
"""
import check_annulus as a
from fixed import Q, HALF, at
from math import isqrt
from functools import lru_cache

T = 334*Q//100
L = T//2
coef = 110265779*Q//100000000
floor = 1689*Q//1000

def ceil(x,y): return -(-x//y)
def hyp(x,y): return isqrt(x*x+y*y)
def room(x): return isqrt(L*L-x*x)+1

@lru_cache(None)
def support(lo,hi):
    # h is convex. Evaluate a supporting tangent at the midpoint.
    t=(lo+hi)//2
    if t>=HALF.l: return max(floor,coef*lo//Q)
    sn,cs=at(t)
    h=2*cs.l*Q//(Q+sn.u)+coef*t//Q
    dl=coef-ceil(2*Q*Q,Q+sn.l)
    du=coef-2*Q*Q//(Q+sn.u)
    return max(floor,h+min(du*(lo-t),dl*(hi-t))//Q)

def boxes(data):
    chosen=[]
    for i,(lo,hi) in enumerate(data):
        if lo>=0: sign=1
        elif hi<=0: sign=-1
        else: return 0
        u,v=sorted((abs(lo),abs(hi)))
        if v>=HALF.l:
            chosen.append((sign,u,v,0,Q,0,Q))
            continue
        sl,cl=at(u)
        sr,cr=at(v)
        chosen.append((sign,u,v,sl.l,sr.u,cr.l,cl.u))
    sign,lo,hi,s,S,c,C=map(list,zip(*chosen))
    edges=[(0,1),(1,2),(2,3),(3,0)]
    pairs=[(0,2),(1,3)]
    K=[a.link(data[i],data[j])[0] for i,j in edges]
    cross=[h for h,(i,j) in enumerate(edges) if sign[i]!=sign[j]]
    if len(cross)==2:
        score=0
        mult=[0]*4
        for h,(i,j) in enumerate(edges):
            if h in cross:
                mult[i]+=1
                mult[j]+=1
            else:
                mult[i]-=1
                mult[j]-=1
                x=lo[i]+lo[j]
                line=coef*x//Q
                score+=max(K[h]+line,min(x+line-2*a.excess(min(lo[i],lo[j])),
                                          support(lo[i],hi[i])+support(lo[j],hi[j])))
        # The canonical ordering makes the surplus nonnegative.
        surplus=sum(m*(lo[t] if m>=0 else hi[t]) for t,m in enumerate(mult))
        if score+coef*max(0,surplus)//Q>=2*T+8598565*Q//100000000:return 1

    if min(c)<=0:return 0
    normals=[c[0]+c[2],c[1]+c[3]]
    B=0
    for _ in range(13):
        if max(normals)+B>L:return 2
        D=[room(w+B) for w in normals]
        need=0
        for z,(i,j) in enumerate(pairs):
            if sign[i]==sign[j]:continue
            # 1/max(tan) is a lower bound on both cotangents.
            r=min(c[i]*Q//S[i] if S[i] else 100*Q,c[j]*Q//S[j] if S[j] else 100*Q)
            near=min(s[i]+c[i]*s[j]//C[j],s[j]+c[j]*s[i]//C[i])
            need+=max(0,min(s[i]+s[j]-D[z],near-D[1-z]))*r//Q
        if need<=B:break
        B=need
    if max(normals)+B>L:return 2
    D=[room(w+B) for w in normals]
    for h in cross:
        i,j=edges[h]
        p,q=edges[(h+2)%4]
        remain=sum(K)-K[h]-K[(h+2)%4]
        # Compare squared lengths in each of the two branches.
        y=s[i]+s[j]
        free=2*T-remain
        req1=free-lo[p]-lo[q]+2*a.excess(min(lo[p],lo[q]))
        req2=free-a.cost(hi[p])-a.cost(hi[q])
        if max(0,req1)**2<=(c[i]+c[j])**2+y*y and max(0,req2)**2<=(c[i]+c[j]+2*B)**2+y*y:
            return 3
    for i in range(4):
        j,k,h=(i+1)%4,(i+2)%4,(i+3)%4
        if sign[j]!=sign[h] or sign[j]==sign[i]: continue
        z=i%2
        u=max(0,s[i]+s[k]-D[z]) if sign[i]!=sign[k] else 0
        if u>D[1-z] or u>L:return 4
        # Required shear from the arc bound, then compare its normal price.
        b=normals[1-z]
        tang=max(0,2*s[i]+s[j]+s[h]-2*D[1-z])
        shear=max(0,hyp(2*(B+c[i]),tang)+b-T)
        cost=b+B+(hyp(2*Q,shear)-2*Q)*min(c[j],c[h])//Q
        if cost**2+u**2>L**2:return 4
    return 0

def main():
    assert a.target==T
    rad=a.radius
    queue=[(0,2*rad,-2*rad,2*rad,0,rad,-rad,rad)]
    seen=0
    counts=[0]*5
    while queue:
        seen+=1
        assert seen<=1500000
        box=a.stop(queue.pop(),supplement=False)
        if box is None:
            counts[0]+=1
            continue
        l,r,b,B,c,C,d,D=box
        reason=boxes([(-r,-l),(-D,-d),(b,B),(c,C)])
        if reason:
            counts[reason]+=1
            continue
        h=max((6,4,2,0),key=lambda t:box[t+1]-box[t])
        mid=(box[h]+box[h+1])//2
        assert box[h]<mid<box[h+1],box
        queue.extend([box[:h]+(box[h],mid)+box[h+2:],box[:h]+(mid,box[h+1])+box[h+2:]])
    assert seen==2*sum(counts)-1
    print("PASS alternate annulus",seen,counts)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    main()
