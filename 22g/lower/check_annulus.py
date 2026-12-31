"""Rigorous four-angle alternating pose check for unit-width strict annuli.
Integer interval replay at L = 3.350. See est/ANNULUS.md for the reduction.
See also the depth inequalities in the accompanying notes.
"""
import signal,sys
from functools import lru_cache
from math import isqrt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from fixed import PI,HALF,Q,at,up
from time import monotonic
signal.alarm(300)
start=monotonic()
target=3350*Q//1000
radius=1540*Q//1000
span=2*radius
N=16
rates=(3,5,1,7,2,4,6)
stats=[0]*13
boxlimit=1100000
depth=0

def phase_test(s,S,c,C,t,m):
    # Lower integer coefficients of cos(x) times the phase cubic.
    # s,S,c,C,t,m have units Q; coefficients have units Q^3.
    a=-C*C*S
    b=(Q*Q+c*c)*c
    j=m*m-C*C
    g=j*(s if j>=0 else S)-m*C*Q
    k=Q*Q+c*c-m*m
    d=k*(c if k>=0 else C)-m*S*Q
    if d<=0 or ((a*t+b*Q)*t+g*Q*Q)*t+d*Q**3<=0:
        return False
    if g>=0:return True
    return (b*b*g*g+18*a*b*g*d-4*a*g**3-4*b**3*d-27*a*a*d*d)<=0

@lru_cache(maxsize=100000)
def phase(x):
    # Valid for acute x. At x=0 exact B0=4/3.
    if not x:return 4*Q//3
    assert 0<x<HALF.l
    si,co=at(x)
    s,S=max(0,si.l),si.u
    c,C=max(0,co.l),co.u
    if s<=0 or c<=0:return c
    t=up(C*Q,s)
    l,h=c,min(4*Q//3,t)
    for _ in range(16):
        m=(l+h)//2
        if phase_test(s,S,c,C,t,m):
            l=m
        else:h=m
    return l

def absbounds(l,h):
    return (0 if l<=0<=h else min(abs(l),abs(h)),max(abs(l),abs(h)))

@lru_cache(maxsize=100000)
def endpoint(l,h):
    u,v=absbounds(l,h)
    assert v<=span
    if v<HALF.l:
        return max(0,at(v)[1].l),phase(v)
    if u>HALF.u:
        z=max(0,at(PI.u-u)[1].l)
        return -z,z
    return 0,0

@lru_cache(maxsize=90000)
def weighted(m,d):
    # Cross corner, lower bounds on Q² cos²(m−atan((j/N)tan d)).
    sm,cm=at(m); sd,cd=at(d)
    M=N*max(0,cm.l)*max(0,cd.l)
    S=max(0,sm.l)*max(0,sd.l)
    D=(N*cd.u)**2
    R=sd.u**2
    return tuple((M+j*S)**2//(D+j*j*R) for j in rates)

# Transformed ruling with relaxed endpoint test.
U=tuple(j*Q//16 for j in (2,3,4,5,6,7,8,9,10,11,12,13,14))
beta_grid=tuple(j*Q//100 for j in (0,6,12,18,24,30,36,42,48,54,60,67,75,85,95,105,120))
def basis(u):
    k=isqrt(Q*Q-u*u)
    out=[]
    for beta in beta_grid:
        z,co=at(beta)
        out.append((beta,k*beta//Q,max(0,z.u),k*max(0,co.l)//Q))
    return out
directions=tuple((u,basis(u)) for u in U)

@lru_cache(maxsize=60000)
def endpoint_turn(a,b):
    # Acute interval. H is concave where positive, so use both ends.
    assert 0<=a<=b<HALF.l
    S,C=at(a)
    T,D=at(b)
    s,t=max(0,S.l),max(0,T.l)
    costs=[]
    for u,choices in directions:
        best=0
        for beta,kb,z,f in choices:
            # f <= k cos(beta), z >= sin(beta).
            if beta>a:break
            r=u-z
            l1=r*(C.l if r>=0 else C.u)+f*s
            l2=r*(D.l if r>=0 else D.u)+f*t
            m=min(l1,l2)
            if m>=u*z:
                best=max(best,kb+isqrt(m*m-(u*z)**2)//Q)
        costs.append(best)
    return tuple(costs)

@lru_cache(maxsize=60000)
def excess(t):
    # Monotone fifth-order upper bound when its argument is below one.
    if t>=HALF.u:return 0
    if t<=0:return HALF.u
    si,co=at(min(t,HALF.l))
    if si.l<=0:return HALF.u
    b=min(HALF.u,up(max(0,co.u)*max(0,Q-si.l)*Q,si.l*(Q+si.l)))
    if b>=Q:return b
    return b-b**3//(3*Q**2)+up(b**5,5*Q**4)

def excursion(x):
    return max(x,110265779*x//100000000-8598565*Q//100000000)

@lru_cache(maxsize=60000)
def cost(t):
    # Lower bound for M(t)
    if t>=HALF.l:return 0
    si,co=at(t)
    return (2*Q*max(0,co.l))//(Q+si.u)

def raised(s,t,k):
    z=k+110265779*(s+t)//100000000
    if min(s,t)<0:return z
    return max(z,min(210265779*(s+t)//100000000-2*excess(min(s,t)),3378*Q//1000))

Z0_STEP = Q // 2000

@lru_cache(maxsize=250000)
def m_z0(r, z0):
    """Endpoint price proved in est/VARIABLE.md, rounding C down first."""
    if r >= HALF.l or z0 <= 0 or z0 >= r:
        return 0
    sr, cr = at(r)
    C = max(0, cr.l)
    if C <= 0:
        return 0
    sz0, _ = at(z0)
    sz = max(0, sz0.l)
    if sz <= 0:
        return 0
    a_max = (HALF.l - r) // 2
    if a_max <= 0:
        return C
    def check_a(a):
        sa, ca = at(a)
        if ca.l <= 0: return False
        s_ra, c_ra = at(r + a - z0)
        if c_ra.u <= 0: return False
        return C * sa.u * c_ra.u <= sz * ca.l * ca.l
    if check_a(a_max):
        a = a_max
    else:
        lo, hi = 0, a_max
        for _ in range(18):
            mid = (lo + hi) // 2
            if check_a(mid): lo = mid
            else: hi = mid
        a = lo
    if a <= 0:
        return C
    sa, ca = at(a)
    if ca.l <= 0 or sa.l <= 0:
        return C
    fa_lo = (C * Q) // ca.u
    R_lo = (C * sa.l * Q) // (ca.u * ca.u)
    R_hi = up(C * sa.u * Q, ca.l * ca.l)
    if R_lo <= 0:
        return C
    wlo, whi = r + a, HALF.l - 1
    def check_w(W0):
        sw, cw = at(W0)
        if cw.l <= 0: return False
        tan_hi = up(sw.u * Q, cw.l)
        return R_hi * tan_hi <= fa_lo * Q + R_lo * (W0 - r - a)
    if not check_w(wlo):
        return C
    for _ in range(18):
        wm = (wlo + whi) // 2
        if check_w(wm): wlo = wm
        else: whi = wm
    _, cw = at(wlo)
    if cw.u <= 0:
        return C
    return max(C, (R_lo * Q) // cw.u)

@lru_cache(maxsize=250000)
def phase_z0_pair(l, r, n, o):
    lim = min(l, n)
    if lim <= Z0_STEP or max(r, o) >= HALF.l:
        return 0
    best = 0
    lo, hi = 1, (lim - 1) // Z0_STEP
    # Search order only. Every individual trial gives a valid lower bound.
    while lo <= hi:
        mid = (lo + hi) // 2
        z0 = mid * Z0_STEP
        a_lb = excursion(l+n-2*z0)
        p_lb = m_z0(r, z0) + m_z0(o, z0)
        v = a_lb if a_lb < p_lb else p_lb
        if v > best: best = v
        if a_lb > p_lb:
            lo = mid + 1
        else:
            hi = mid - 1
    return best

@lru_cache(maxsize=180000)
def edge(a,b,c,d):
    # Inputs are lower and upper endpoints of the two inclinations.
    x,X=absbounds(a+c,b+d)
    y,Y=absbounds(a-d,b-c)
    x,X=x//2,min(radius,(X+1)//2)
    y,Y=y//2,min(radius,(Y+1)//2)
    if x>X or y>Y:return (2*target,0,0)
    u=max(2*y,(220531558*y)//100000000-4299283*Q//100000000)
    v=max(2*at(X)[1].l,endpoint(a,b)[1]+endpoint(c,d)[1])
    k=2*max(0,at(Y)[1].l)
    # 2c=4 sqrt(3)/pi > 2.2053. U ≤ 2.
    # Lead phase-line test on acute large inclinations.
    l,r=absbounds(a,b)
    n,o=absbounds(c,d)
    u=max(u,min(excursion(l+n-2*excess(min(l,n))),cost(r)+cost(o)))
    u=max(u,phase_z0_pair(l,r,n,o))
    if max(r,o)<HALF.l and min(l,n)>=3*Q//4 and l+n>=178*Q//100:
        u=max(u,3346*Q//1000-up(11026*(r+o),10000))
    if (a>=0 and d<=0) or (b<=0 and c>=0):
        l,r=absbounds(a,b); h,j=absbounds(c,d)
        if max(r,j)<HALF.l:
            u=max(u,max(A+B for A,B in zip(endpoint_turn(l,r),endpoint_turn(h,j))))
    if v>=2*Q:return (max(u,v),v,k)
    for j,P,H in zip(rates,weighted(x,Y),weighted(X,y)):
        r=min(P,H)
        p=(N+j)**2*r-(j*Q)**2
        q=(N-j)**2*r-(j*Q)**2
        if q>=0:v=max(v,(isqrt(p)+isqrt(q))//N)
    return max(u,v),v,k

def link(x,y):
    a,b=x;c,d=y
    if a+b<0:
        a,b,c,d=-b,-a,-d,-c
    if c+d<0 and a+b==0:c,d=-d,-c
    return edge(a,b,c,d)

@lru_cache(maxsize=100000)
def angle(x):
    # acute |x| only. sine and cosine bounds
    u,v=absbounds(*x)
    if v>=HALF.l:return None
    l,h=at(u)
    L,H=at(v)
    return max(0,l.l),L.u,H.l,h.u

@lru_cache(maxsize=100000)
def shape(i,k):
    if not (i[1]<=0<=k[0] or k[1]<=0<=i[0]):return None
    v,w=angle(i),angle(k)
    if v is None or w is None:return None
    s,S,a,A=v
    t,T,b,B=w
    if min(a,b)<=0:return None
    tau=max(up(Q*S,a),up(Q*T,b))
    if tau<=0:return None
    return s+t,min(s+t*a//B,t+s*b//A),tau

def forced(z,DF,DN):
    if z is None:return 0
    far,near,tau=z
    return max(0,(Q*min(far-DF,near-DN))//tau)

@lru_cache(maxsize=100000)
def osc(x):
    u,v=absbounds(*x)
    if v<HALF.l:s=max(0,at(u)[0].l)
    elif u<HALF.l:
        s=max(0,min(at(u)[0].l,at(min(HALF.l,PI.l-v))[0].l))
    else:s=max(0,at(min(HALF.l,PI.l-v))[0].l)
    if x[0]>=0:return s
    if x[1]<=0:return -s
    return 0

def possible(X,Z,W,H,span,bmax):
    B=0
    for j in range(7):
        if B>bmax:return False
        # W,H are the two far-end normal sums.
        dw=isqrt((target//2)**2-(W+B)**2)+1
        dh=isqrt((target//2)**2-(H+B)**2)+1
        if dw+dh<span:return False
        y=forced(X,dw,dh)+forced(Z,dh,dw)
        if y<=B:return True
        B=y
    return B<=bmax

@lru_cache(maxsize=150000)
def paths(a,b):
    if a*b<=0:return 0
    a,b=abs(a),abs(b)
    out=[]
    for j in (0,2,4,6,8,10,15,20,30,40,60,90,150,300,600):
        u,v=a*(10+j),b*(10+j)
        if min(u,v)>=5*Q:
            out.append((2*(isqrt(u*u-(5*Q)**2)+isqrt(v*v-(5*Q)**2))-j*target)//10)
    return max(out,default=0)
@lru_cache(maxsize=150000)
def coef(m,h):
    # argument m/h in signed integer angle scale, P cos(m)cos(h), T sin(m)sin(h)
    sm,cm=at(abs(m))
    sh,ch=at(abs(h))
    P=max(0,cm.l)*max(0,ch.l)
    T,U=max(0,sm.l)*max(0,sh.l),sm.u*sh.u
    if m*h<0:T,U=-U,-T
    return P,T,U,ch.u**2,sh.u**2

def test(c,j,l):
    p,s,S,g,G=c
    v=max(0,l*p+j*(s if j>=0 else S))
    return isqrt(v*v//(l*l*g+j*j*G))

@lru_cache(maxsize=130000)
def mix(x,y,k):
    a,b=x;c,d=y
    m=max(-radius,(a+c)//2)
    M=min(radius,(b+d+1)//2)
    h=max(-radius,(a-d)//2)
    H=min(radius,(b-c+1)//2)
    res=[]
    for j in [1,-1,2,-2,3,-3,4,-4,5,-5,6,-6]:
        l,r=(coef(m,H),coef(M,h)) if j>0 else (coef(m,h),coef(M,H))
        best=0
        for p in (8,6,4,2):
            if abs(j)>p:continue
            z=min(test(l,j,p),test(r,j,p))
            best=max(best,((8-p)*k+2*p*z)//8)
        res.append(best)
    return tuple(res)

@lru_cache(maxsize=100000)
def mid(a,b,c):
    x=abs(a)+2*max(b,0)
    y=abs(c)+2*max(b,0)
    if min(x,y)<Q:return 0
    return isqrt(x*x-Q*Q)+isqrt(y*y-Q*Q)

def alternatives(shape,far):
    if shape is None:return ((0,0,0,0),)
    s,m,t=shape
    return ((s,s,t,far),(s,m,t,1-far))

def transverse(z,b):
    ll=(target//2)**2
    if z>target//2 or b>target//2:return -1
    if not z:return target//2
    if b>=target//2:return -1
    n=ll*(ll-b*b-z*z)
    if n<0:return -1
    return isqrt(n//(ll-b*b))+1

def branch(x,y,w,h,dep,matched):
    # Maximal abs tangential differences on the low and high outward rims.
    u=v=[target//2,target//2]
    s,m,t,i=x
    S,M,T,j=y
    for _ in range(5):
        # x,y bound low and high opposite pairs, respectively.
        a=max(0,((m-u[i])*Q)//t) if t else 0
        b=max(0,((M-v[j])*Q)//T) if T else 0
        if a+b>dep:return False
        r=[max(0,s-u[1]),max(0,s-u[0])]
        q=[max(0,S-v[1]),max(0,S-v[0])]
        r[i]=max(r[i],m-up(t*(dep+1-b),Q))
        q[j]=max(q[j],M-up(T*(dep+1-a),Q))
        if (max(r[0]-u[0],r[1]-u[1],q[0]-v[0],q[1]-v[1])>0 or
            s>sum(u) or S>sum(v)):
            return False
        k,g=w+a+b,h+a+b
        # Absolute gap of the opposite displacement magnitudes is
        # bounded by both lower-charge matching tests.
        dx=max(0,r[0]-v[0],q[0]-u[0])
        dy=max(0,r[1]-v[1],q[1]-u[1])
        la=isqrt(k*k+dx*dx)
        lb=isqrt(g*g+dy*dy)
        if la+lb>matched or matched-lb<k or matched-la<g:return False
        ga=isqrt((matched-lb)**2-k*k)+1
        gb=isqrt((matched-la)**2-g*g)+1
        r[0]=max(r[0],q[0]-ga)
        r[1]=max(r[1],q[1]-gb)
        q[0]=max(q[0],r[0]-ga)
        q[1]=max(q[1],r[1]-gb)
        new_u=[min(u[0],v[0]+ga,transverse(k,q[0])),min(u[1],v[1]+gb,transverse(g,q[1]))]
        new_v=[min(v[0],u[0]+ga,transverse(k,r[0])),min(v[1],u[1]+gb,transverse(g,r[1]))]
        if min(new_u+new_v)<0:return False
        if u==new_u and v==new_v:return True
        u,v=new_u,new_v
    return True

def ellipse(x,y,w,h,d,matched):
    if x is None and y is None:return True
    return any(branch(X,Y,w,h,d,matched) for X in alternatives(x,0) for Y in alternatives(y,1))

def imbalance(i,k,j,l,w,h,dep):
    # i,k on the first side, j,l on the other. All four cosines positive.
    if not (j[0]>=0 and l[0]>=0 or j[1]<=0 and l[1]<=0): return False
    if j[1]<=0 and l[1]<=0:
        i,k,j,l=((-z[1],-z[0]) for z in (i,k,j,l))
    if i[1]>0 and k[1]>0: return False
    A,C,E,G=angle(i),angle(k),angle(j),angle(l)
    if None in (A,C,E,G): return False
    if min(A[2],C[2],E[2],G[2])<=0: return False
    z=shape(i,k)
    half=target//2
    B=0
    for _ in range(6):
        if B>dep or max(w,h)+B>half: return True
        df=isqrt(half**2-(w+B)**2)+1
        dn=isqrt(half**2-(h+B)**2)+1
        nxt=forced(z,df,dn)
        if nxt<=B:break
        B=nxt
    if B>dep or max(w,h)+B>half:return True
    df=isqrt(half**2-(w+B)**2)+1
    dn=isqrt(half**2-(h+B)**2)+1
    u=max(0,z[0]-df) if z else 0
    if u>dn or u>half:return True
    allowance=isqrt(half**2-u**2)+1-B-h
    if allowance<0:return True
    delta=2*Q+up(allowance*Q,min(E[2],G[2]))
    shear=isqrt(delta**2-4*Q**2)+1
    for gate,ab in [(i,A),(k,C)]:
        if gate[1]>0: continue
        need=0
        for _ in range(8):
            hv=h+min(E[2],G[2])*(isqrt(4*Q*Q+need**2)-2*Q)//Q
            if hv+B>half: return True
            zmax=isqrt((target-2*hv-2*B)*(target+2*B))+1
            tang=max(0,2*ab[0]+E[0]+G[0]-zmax)
            nxt=isqrt((2*ab[2]+2*B)**2+tang**2)+hv-target
            if nxt>shear: return True
            if nxt<=need:break
            need=nxt
    return False

def linear(t):
    return 110265779*t//100000000

@lru_cache(maxsize=60000)
def envelope(a,b):
    floor=1689*Q//1000
    if a>=HALF.l: return linear(a)
    if 110265779*(Q+at(a)[0].l)>=200000000*Q:
        return max(floor,linear(a)+cost(a))
    if b<HALF.l and 110265779*(Q+at(b)[0].u)<=200000000*Q:
        return max(floor,linear(b)+cost(b))
    return floor

def price(l,r,n,o,u):
    return max(u+linear(l+n), min(linear(l+n)+excursion(l+n-2*excess(min(l,n))),
                                  envelope(l,r)+envelope(n,o)))


def near_price(l,r,n,o,k0):
    # First endpoint has nonpositive favorable shear, pay cot instead of M.
    nominal=price(l,r,n,o,k0)
    if l<=0 or r>=HALF.l or o>=HALF.l: return nominal
    sl,cl=at(l)
    sr,cr=at(r)
    if sl.l<=0 or cr.l<=0:return nominal
    z=max(excess(n),up(Q*cl.u**3,sl.l**3))
    if z>=min(l,n):return nominal
    gain=cr.l*Q//sr.u+linear(l)+envelope(n,o)
    return max(nominal,min(excursion(l+n-2*z)+linear(l+n),gain))

def joined(l,r,n,o,a,b,e,f):
    a1=price(l,r,n,o,e)
    a2=price(l,r,a,b,f)
    return min(near_price(l,r,n,o,e)+a2,near_price(l,r,a,b,f)+a1)

def shared_depth(x,y,z,w,low,high,dep,j,k,m,n):
    X,Y,Z,W=map(angle,(x,y,z,w))
    if None in (X,Y,Z,W): return False
    B=0
    half=target//2
    i,l=shape(x,z),shape(y,w)
    for _ in range(10):
        if B>dep or max(low,high)+B>half:return True
        df=isqrt(half**2-(low+B)**2)+1
        dn=isqrt(half**2-(high+B)**2)+1
        t=forced(i,df,dn)+forced(l,dn,df)
        if t<=B:break
        B=t
    if B>dep or max(low,high)+B>half:return True
    if not B:return False
    def matched(a,b,c,d,A,Bv,other):
        if not (a[1]<=0<=b[0] or b[1]<=0<=a[0]):return False
        l,r=absbounds(*c)
        g,h=absbounds(*d)
        turn=l+g-2*excess(min(l,g))
        u=A[2]+Bv[2]
        v=A[0]+Bv[0]
        with_depth=isqrt((u+2*B)**2+v*v)+cost(r)+cost(h)
        excursion=isqrt(u*u+v*v)+turn
        return min(with_depth,excursion)+other>=2*target
    return (matched(x,y,z,w,X,Y,k+n) or matched(z,w,x,y,Z,W,k+n)
        or matched(y,z,w,x,Y,Z,j+m) or matched(w,x,y,z,W,X,j+m))

@lru_cache(maxsize=250000)
def affine(r, z0):
    """Endpoint price proved in est/VARIABLE.md, rounding C down first."""
    if r >= HALF.l or z0 <= 0 or z0 >= r:
        return None
    sr, cr = at(r)
    C = max(0, cr.l)
    if C <= 0:
        return None
    sz0, _ = at(z0)
    sz = max(0, sz0.l)
    if sz <= 0:
        return None
    a_max = (HALF.l - r) // 2
    if a_max <= 0:
        return None
    def check_a(a):
        sa, ca = at(a)
        if ca.l <= 0: return False
        s_ra, c_ra = at(r + a - z0)
        if c_ra.u <= 0: return False
        return C * sa.u * c_ra.u <= sz * ca.l * ca.l
    if check_a(a_max):
        a = a_max
    else:
        lo, hi = 0, a_max
        for _ in range(18):
            mid = (lo + hi) // 2
            if check_a(mid): lo = mid
            else: hi = mid
        a = lo
    if a <= 0:
        return None
    sa, ca = at(a)
    if ca.l <= 0 or sa.l <= 0:
        return None
    fa_lo = (C * Q) // ca.u
    R_lo = (C * sa.l * Q) // (ca.u * ca.u)
    R_hi = up(C * sa.u * Q, ca.l * ca.l)
    if R_lo <= 0:
        return None

    return fa_lo-up(R_hi*(r+a),Q),R_lo

def plane(q,p):
    if p<=0 or q<=0:return 0
    lo,hi=0,HALF.l
    for _ in range(17):
        t=(lo+hi)//2
        s,c=at(t)
        if p*s.u*Q<=(q*Q+p*t)*c.l:lo=t
        else: hi=t
    return p*Q//at(lo)[1].u

@lru_cache(maxsize=100000)
def peak(l,r,n,o):
    if min(l,n)<=Z0_STEP or max(r,o)>=HALF.l:return 0
    lo,hi=1,(min(l,n)-1)//Z0_STEP
    best=0
    while lo<=hi:
        i=(lo+hi)//2
        z=i*Z0_STEP
        a=affine(r,z)
        b=affine(o,z)
        x=at(r)[1].l
        y=at(o)[1].l
        val=x+y
        if a:val=max(val,plane(a[0]+y,a[1]))
        if b:val=max(val,plane(b[0]+x,b[1]))
        if a and b:val=max(val,plane(a[0]+b[0],a[1]+b[1]))
        move=excursion(l+n-2*z)
        best=max(best,min(move,val))
        if val>=move:hi=i-1
        else:lo=i+1
    return best

def final_arc(x,y,v):
    if x[0]>=0 and y[0]>=0 or x[1]<=0 and y[1]<=0:
        return max(v,peak(*absbounds(*x),*absbounds(*y)))
    return v

def stop(box,supplement=True):
    global stats
    a,A,b,B,c,C,d,D=box
    # Marks −a,−d,b,c, in cyclic order.
    a=max(a,c,b,-B,d,-D)
    A=min(A,span-c,span-b)
    c=max(c,d,-D)
    C=min(C,A,span-a)
    b=max(b,-A)
    B=min(B,A,span-a)
    d=max(d,-C)
    D=min(D,C)
    if a>A or b>B or c>C or d>D:
        stats[0]+=1
        return
    x=(-A,-a)
    y=(-D,-d)
    z=(b,B)
    w=(c,C)
    u,v,r,s=endpoint(*x)[0],endpoint(*y)[0],endpoint(*z)[0],endpoint(*w)[0]
    low=max(0,u)+max(0,r)+max(0,-v)+max(0,-s)
    high=max(0,-u)+max(0,-r)+max(0,v)+max(0,s)
    free=target//2-max(low,high)
    if free<=0:
        stats[1]+=1
        return
    p,q,f,g=link(x,y),link(z,y),link(z,w),link(x,w)
    j,k,m,n=p[0],q[0],f[0],g[0]
    t=j+k+m+n
    if t>=2*target:
        stats[2]+=1
        return
    if raised(a,d,j)+raised(b,c,m)>=2*target+8598565*Q//100000000:
        stats[8]+=1
        return
    if (max(j+k,m+n)+paths(u,r)>=2*target or max(j+n,k+m)+paths(v,s)>=2*target):
        stats[3]+=1
        return
    debit=2*target+8598565*Q//100000000
    if supplement and ((D<=0 and b>=0 and joined(b,B,-D,-d,c,C,k,m)+2*linear(max(0,a-B))>=debit)
        or (B<=0 and d>=0 and joined(d,D,a,A,-B,-b,j,k)+2*linear(max(0,c-D))>=debit)
        or (b>=0 and d>=0 and price(a,A,d,D,j)+price(b,B,c,C,m)>=debit)):
        stats[10]+=1
        return
    if (max(j+k,mid(u,v,r))+max(m+n,mid(r,s,u))>=2*target or
        max(j+n,mid(s,u,v))+max(k+m,mid(v,r,s))>=2*target):
        stats[6]+=1
        return
    dep=min(free,
       ((2*target-k-n-p[1]-f[1])*Q)//min(p[2],f[2]),
       ((2*target-j-m-q[1]-g[1])*Q)//min(q[2],g[2]),
       ((2*target-p[1]-q[1]-f[1]-g[1])*Q)//(min(p[2],f[2])+min(q[2],g[2])))
    values=(osc(x),osc(y),osc(z),osc(w))
    if not possible(shape(x,z),shape(y,w),low,high,max(values)-min(values),dep):
        stats[4]+=1
        return
    if supplement and shared_depth(x,y,z,w,low,high,dep,j,k,m,n):
        stats[11]+=1
        return
    if supplement and (imbalance(x,z,y,w,low,high,dep) or imbalance(y,w,x,z,high,low,dep)):
        stats[9]+=1
        return
    if any(sum(row)>=2*target for row in zip(mix(x,y,j),mix(z,y,k),mix(z,w,m),mix(x,w,n))):
        stats[5]+=1
        return
    if not ellipse(shape(x,z),shape(y,w),low,high,dep,2*target-max(j+m,k+n)):
        stats[7]+=1
        return
    if supplement and final_arc(x,y,j)+final_arc(y,z,k)+final_arc(z,w,m)+final_arc(x,w,n)>=2*target:
        stats[12]+=1
        return
    return (a,A,b,B,c,C,d,D)
def check():
    global depth
    stack=[((0,span,-span,span,0,radius,-radius,radius),0)]
    nodes=0
    while stack:
        box,k=stack.pop()
        nodes+=1
        depth=max(depth,k)
        if nodes%250000==0:
            print('progress',nodes,stats,len(stack),depth,monotonic()-start,flush=True)
        if nodes>boxlimit or (nodes%512==0 and monotonic()-start>280):
            print('UNFINISHED',nodes,len(stack),box)
            return False
        box=stop(box)
        if box is None:continue
        j=max(range(0,8,2),key=lambda i: box[i+1]-box[i])
        a,b=box[j],box[j+1]
        if b-a<=Q//200000:
            print('UNCOVERED',box,'at',nodes)
            return False
        m=(a+b)//2
        stack.append((box[:j]+(a,m)+box[j+2:],k+1))
        stack.append((box[:j]+(m,b)+box[j+2:],k+1))
    assert 2*sum(stats)==nodes+1
    print('VERIFIED',target,'units',Q,'nodes',nodes,'leaves',stats,'depth',depth)
    return True

if __name__=='__main__':
    from check_constants import annulus
    annulus(target,radius)
    print("PASS constants")
    if not __debug__: raise SystemExit("Assertions required")
    result=check()
    if not result:sys.exit(1)
    assert sum(stats)==456982 and depth==49
    signal.alarm(0)
