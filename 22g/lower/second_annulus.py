"""Secondary cover. Reuses the earlier arc prices and fixed-point primitives.
The added tests are recomputed with different supporting lines and splitting choices.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import check_annulus as a
from fixed import Q, HALF, at
from math import isqrt
from functools import lru_cache

T = 335*Q//100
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

# Additional lower bound via a common phase maximum.
@lru_cache(140000)
def lines(t,z):
    sn,cs=at(t)
    floor=cs.l
    output=[(floor,0)]
    top=(HALF.l-t)//2
    if top<=0 or floor<=0:return output
    sz=at(z)[0].l
    def tangent(v):
        sv,cv=at(v)
        if cv.l<=0:return None
        high=ceil(Q*floor*sv.u,cv.l**2)
        if high*at(t+v-z)[1].u>sz*Q:return None
        low=max(0,Q*floor*sv.l//cv.u**2)
        return (floor*Q//cv.u-ceil((t+v)*high,Q),low)
    v=top
    item=tangent(v)
    if item is None:
        a0,a1=0,v
        for _ in range(15):
            v=(a0+a1)//2
            if tangent(v):a0=v
            else:a1=v
        item=tangent(a0)
    if item and item[1]>0:output.append(item)
    return output

def quotient(q,p):
    # Certify a coefficient m directly by tangent upper bounds for sine.
    if q<=0 or p<=0:return max(0,q)
    low,high=0,HALF.l
    best=q
    for _ in range(16):
        w=(low+high)//2
        sw,cw=at(w)
        slope=cw.u
        intercept=sw.u-w*cw.l//Q
        if min(intercept,slope)<=0:break
        m1=q*Q//intercept
        m2=p*Q//slope
        best=max(best,min(m1,m2))
        if m1>m2:low=w
        else:high=w
    return best

def turn(x):
    return max(x,(coef*x-8598565*Q*Q//100000000)//Q)

@lru_cache(180000)
def extra(l,r,n,o):
    upper=min(l,n)*4000//Q
    if max(r,o)>=HALF.l or upper<2:return 0
    left,right=1,upper-1
    result=0
    while left<=right:
        i=(left+right)//2
        z=i*Q//4000
        assert 0<z<min(l,n)
        val=max(quotient(b+d,u+v) for b,u in lines(r,z) for d,v in lines(o,z))
        change=turn(l+n-2*z)
        result=max(result,min(change,val))
        if val<change:left=i+1
        else:right=i-1
    return result

@lru_cache(60000)
def shift(l,r):
    # tangent lower bound for the convex cotangent plus linear term.
    if l<=0 or r>=HALF.l:return 0
    m=(l+r)//2
    s,c=at(m)
    if s.l<=0:return 0
    lo=coef-ceil(Q**3,s.l*s.l)
    hi=coef-Q**3//(s.u*s.u)
    return c.l*Q//s.u+coef*m//Q+min(lo*(r-m),hi*(l-m))//Q

def common(x,X,y,Y,old):
    if x<=0 or y<=0 or max(X,Y)>=HALF.l:return old
    s,c=at(x)
    if s.l<=0:return old
    cut=max(a.excess(y),ceil(Q*c.u**3,s.l**3))
    if cut>=min(x,y):return old
    return max(old,min(turn(x+y-2*cut)+coef*(x+y)//Q,shift(x,X)+support(y,Y)))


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
        costs={}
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
                costs[h]=max(K[h]+line,min(line+turn(x-2*a.excess(min(lo[i],lo[j]))),
                                          support(lo[i],hi[i])+support(lo[j],hi[j])))
        score=sum(costs.values())
        common_idx=set.intersection(*(set(edges[edge]) for edge in costs))
        if common_idx:
            t=next(iter(common_idx))
            increases=[]
            for edge,val in costs.items():
                m=sum(edges[edge])-t
                increases.append(common(lo[t],hi[t],lo[m],hi[m],val)-val)
            score+=min(increases)
        # The canonical ordering makes the surplus nonnegative.
        surplus=sum(m*(lo[t] if m>=0 else hi[t]) for t,m in enumerate(mult))
        if score+coef*max(0,surplus)//Q>=2*T+8598565*Q//100000000:return 1

    def peak_test():
        if sum(max(K[e], extra(lo[i],hi[i],lo[j],hi[j])) if e not in cross else K[e]
               for e,(i,j) in enumerate(edges))>=2*T:return 5
        return 0
    if min(c)<=0:return peak_test()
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
        shear=0
        for _ in range(11):
            normal=b+(hyp(2*Q,shear)-2*Q)*min(c[j],c[h])//Q
            if (normal+B)**2+u**2>L**2:return 4
            allowed=isqrt((T-normal)**2-(normal+2*B)**2)+1
            dx=max(0,2*s[i]+s[j]+s[h]-allowed)
            new=max(0,hyp(2*(B+c[i]),dx)+normal-T)
            if new<=shear:break
            shear=new
    return peak_test()

def main():
    assert a.target==T
    a.signal.alarm(420)
    rad=a.radius
    queue=[(0,2*rad,-2*rad,2*rad,0,rad,-rad,rad)]
    seen=0
    counts=[0]*6
    while queue:
        seen+=1
        assert seen<=2400000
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
    assert seen==286971
    print("PASS alternate annulus",seen,counts)
    a.signal.alarm(0)
    # A box left by the angular excursion version at T=3.35.
    residual=(146449333190917,146449626922606,146449333190917,146449626922606,
              112103874206542,112104167938231,-40863952636719,-40863658905030)
    assert a.stop(residual,supplement=False) is not None
    assert a.stop(residual) is None
    print("PASS annular residual control")

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    main()
