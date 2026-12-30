"""Rational Hermite minorants of 1/sqrt(z) applied to the Fejer moment enclosures."""
import math,json,sys,hashlib
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
raw=(root/'mini-input/upper.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935'
obj=json.loads(raw)
t=[[1],[1,-2]]
for _ in range(2,len(obj['f_int'])):
    p=[2*c for c in t[-1]]+[0]
    for j,c in enumerate(t[-1]):p[j+1]-=4*c
    for j,c in enumerate(t[-2]):p[j]-=c
    t.append(p)
v=Q(8,obj['D'])*sum(a*sum(Q(2*b,(2*j+3)*(2*j+5)) for j,b in enumerate(p)) for a,p in zip(obj['f_int'],t,strict=True))
def arc(q,n):return sum(Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
pi_hi=16*arc(5,41)-4*arc(239,40)
def ceiling(h,n=17):
    if h<=0:return 'inconclusive (nonpositive lower bound)'
    z=12*pi_hi*v**4*10**(4*n)/h**3
    k=math.isqrt(math.isqrt(z.numerator//z.denominator))+1
    assert (k-1)**4<=z<k**4
    return str(k//10**n)+'.'+str(k%10**n).zfill(n)
def sub(a,b):
    z=[Q(0)]*max(len(a),len(b))
    for i,t in enumerate(a):z[i]+=t
    for i,t in enumerate(b):z[i]-=t
    return z
def times(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return r
def ev(p,x):
    z=Q(0)
    for c in p[::-1]:z=z*x+c
    return z
def hermite(s):
    assert min(s)>0 and len(set(s))==len(s)
    a=[u*u-1 for u in s]
    p=[Q(0)]
    for i,x in enumerate(a):
        ell=[Q(1)]; d=Q(0)
        for j,y in enumerate(a):
            if i==j: continue
            ell=times(ell,[-y/(x-y),1/(x-y)])
            d+=1/(x-y)
        val=1/s[i]; slope=-1/(2*s[i]**3)-2*d*val
        p=sub(p,times(times(ell,ell),[-val+x*slope,-slope]))
    dp=[k*p[k] for k in range(1,len(p))]
    assert len(p)==2*len(s)
    for x,u in zip(a,s):
        assert ev(p,x)==1/u and ev(dp,x)==-1/(2*u**3)
    return p

if __name__=='__main__':
    a=json.loads(Path(sys.argv[1]).read_text())
    scale=a['B'];m=len(a['moments'])-1
    assert a['grid']==[409+463*m,147+186*m] and scale==1<<148
    bounds=[(Q(l,scale),Q(u,scale)) for l,u in a['moments']]
    assert all(l<=u for l,u in bounds)
    M=[(l+u)/2 for l,u in bounds]
    def integral(p):return sum(u*x for u,x in zip(p,M))
    def lower(p):
        assert len(p)<=len(bounds)
        return sum(c*(l if c>=0 else u) for c,(l,u) in zip(p,bounds))
    h0=lower(hermite([Q(1)]))
    assert h0*10**18//1==150047513794468663
    print('v1 h0 floor at scale 10^18:', h0*10**18//1,'ceiling',ceiling(h0))
    print('sample z enclosure, diagnostic only',a['minz']/scale,a['maxz']/scale)
    for j,(l,u) in enumerate(bounds):print('moment',j,'approx.',float(l),'width',float(u-l))
    print('Taylor polynomial of degree',m,'ceiling',ceiling(lower([Q((-1)**j*math.comb(2*j,j),4**j) for j in range(m+1)])))
    # Midpoint orthogonality is ONLY a way to suggest interpolation nodes.
    # Correctness depends on the checked Hermite constraints, not the root solver.
    orth=[[Q(1)]]; roots=[]
    for n in range(1,(m+1)//2+1):
        p=[Q(0)]*n+[Q(1)]
        for q in orth:
            den=integral(times(q,q));assert den>0
            p=sub(p,times(q,[integral(times(p,q))/den]))
        orth.append(p)
        right=max([Q(1)]+[r+1 for r in roots])
        while ev(p,right)<=0:right*=2
        edges=[Q(-1)]+roots+[right]
        roots=[]
        for l,r in zip(edges,edges[1:]):
            L=ev(p,l)
            assert L*ev(p,r)<0
            for j in range(108):
                z=(l+r)/2
                if L*ev(p,z)>0:l=z
                else:r=z
            roots.append((r+l)/2)
        factor=10**11
        si=[math.isqrt((1+r)*factor**2//1) for r in roots]
        h=lower(hermite([Q(u,factor) for u in si]))
        print('order',n,'sqrt_nodes/10^11',si,'H_lo/pi * 10^30 floor',h*10**30//1,'ceiling',ceiling(h))
