"""Rational interval proof for the paired-cut cover. Run Python 3.10+ without -O.
Independent elementary enclosures. Geometry notation follows Gu (2026).
"""
from math import isqrt, comb
if not __debug__:
    raise RuntimeError("Assertions required")
SCALE = 10**50
class I:
    def __init__(self,lo,hi):
        assert type(lo) is type(hi) is int and lo<=hi
        self.l, self.h = lo,hi
    def __add__(x,y):
        y=iv(y)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x): return I(-x.h,-x.l)
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return y+(-x)
    def __mul__(x,y):
        if isinstance(y,V): return y*x
        y=iv(y)
        p=x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(p)//SCALE,-(-max(p)//SCALE))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y)
        assert y.l*y.h>0
        return x*I(SCALE**2//y.h,-((-SCALE**2)//y.l))
    def __rtruediv__(x,y): return iv(y)/x
    def __repr__(x):
        def dec(t):
            s=str(abs(t)).zfill(51)
            return ('-' if t<0 else '')+s[:-50]+'.'+s[-50:]
        return '['+dec(x.l)+', '+dec(x.h)+']'
def iv(n): return n if isinstance(n,I) else I(n*SCALE,n*SCALE)
def root(x):
    x=iv(x)
    return I(isqrt(SCALE*x.l),1+isqrt(SCALE*x.h))
def pos(*xs):
    for x in xs: assert iv(x).l>0,x
def sq(x): return x*x
class V:
    def __init__(self,x,y): self.x,self.y=iv(x),iv(y)
    def __add__(a,b): return V(a.x+b.x,a.y+b.y)
    def __neg__(a): return V(-a.x,-a.y)
    def __sub__(a,b): return a+(-b)
    def __mul__(a,t): return V(a.x*t,a.y*t)
    __rmul__=__mul__
    def __repr__(a): return str((a.x,a.y))
def J(x): return V(-x.y,x.x)
def dot(x,y): return x.x*y.x+x.y*y.y
def det(x,y): return dot(J(x),y)
def norm2(x): return dot(x,x)
def ha(t): return V((1-t*t)/(1+t*t),2*t/(1+t*t))
def rot(z,x): return z.x*x+z.y*J(x)
def order(x,*rest):
    for y in rest: pos(dot(x,y))
    for y in rest: pos(det(x,y)); x=y
def normal(x,y): return J(x-y)
def meet(x,y): return H*(x+y)+root(1/norm2(y-x)-H*H)*J(y-x)
def M(d): return V(-H,d)
def L(c): return -H*w+c*k
def N(b): return -H*v+b*j
def X(b,c): return meet(N(b),L(c))
def D(c): return H*(c-r)+root(1-sq(r*r+r*c))
def beta(z): return dot(j,z)-root(1-sq(H+dot(v,z)))
def chi(z): return dot(k,z)-root(1-sq(H+dot(w,z)))
def S(z): return 2*dot(v,z)*v-z
H=iv(1)/2
r=root(3)/2
u,v,w=V(1,0),V(H,r),V(-H,r)
j,k=J(v),-J(w)
e,f=V(-r,-H),j
a,bc,cc=iv(125310885334202342208827172535249372)/10**36,iv(3683787156715118126832687120160)/10**32,iv(12569184596728596551505366345741)/10**32
# Existence by a preconditioned self-map on a rectangle.
def dc_bound(c):
    h=r*r+r*c
    return H-r*h/root(1-h*h)
def xd(b,c):
    x=X(b,c)
    n,m=x-N(b),x-L(c)
    t=det(n,m)
    return x,(-dot(n,j)/t)*J(m),(dot(m,k)/t)*J(n)
def top_equations(b,c):
    d=D(c)
    R,Rb,Rc=xd(b,c)
    U,Ub,Uc=xd(-b,d)
    H0=U-R
    h=root(norm2(H0))
    n=(-1/h)*J(H0)
    x=dot(w,U)
    y=dot(k,U)-b-c
    # Left multiply by P=[[-10,-9],[1,7]].
    def P(p,q):return V(-10*p-9*q,p+7*q)
    def col(dR,dU):
        v=(-1/h)*J(dU-dR)
        dn=v-dot(v,n)*n
        return P(2*(x*dot(w,dU)+y*(dot(k,dU)-1)),dot(n,dR)+dot(dn,R-Q))
    return P(x*x+y*y-H*H,dot(n,R-Q)-1),col(Rb,-Ub),col(Rc,dc_bound(c)*Uc)
def mag(x):return I(0,max(x.h,-x.l))
def ball(x,h):return I(x.l-h.h,x.h+h.h)
Q=L(a)
radius=iv(1)/10**24
b,c=ball(bc,radius),ball(cc,radius)
fctr=top_equations(bc,cc)[0]
_,db,dc=top_equations(b,c)
pos(radius/2-mag(fctr.x),radius/2-mag(fctr.y),
    H-mag(1-db.x)-mag(dc.x),H-mag(db.y)-mag(1-dc.y))
print('top root box',b,c)
U=X(-b,D(c))
t=(dot(k,U)-b-c)/(H+dot(w,U))

d=D(c)
p=ha(-2*a)
q=rot(v,p)
Aminus,Eminus=S(q),V(-p.x,p.y)
B,F,O=V(H,r/3),V(-H,r/3),V(0,-2*r/3)
Z,Zb=V(H,-a),-N(a)
P0=Z-p
Ic,Ie=M(a)+p,Zb-q
G,Q=L(D(a)),L(a)
Pr,Pl=N(a)+v,G+w
R,U,Y=X(b,c),X(-b,d),X(a,a)
h=R-Q
T=Q+(1/norm2(h))*(h-root(norm2(h)-1)*J(h))
R0=(H/dot(f,-p))*f
s=root(1-sq(H-R0.x))-R0.y
Zs=V(H,-s)
Te=meet(Zs,Zb)
# Bstar=Ue on the left arc. Opposite exit E allowed when Bstar is on W side.
def W(x): return 2*dot(w,x)*w-x
# Local sharpness of the Te chord within the slanted hexagon.
def chord(x):
    B=Z-ha(x)
    d=Te-B
    f=B-W(B)
    g=dot(d,f)
    pos(1-norm2(f),g)
    t=(1-norm2(f))/(root(sq(g)+norm2(d)*(1-norm2(f)))+g)
    E=B+t*d
    O=V(H,E.y+root(1-sq(E.x-H)))
    h=dot(P0-O,J(p))
    P=P0-(h+root(sq(h)+1-norm2(P0-O)))*J(p)
    return E-rot(V(H,-r),N(-a))+rot(V(-H,-r),P)
xr0=iv(408100976482198694028949320447)/10**32
xl,xr=xr0-iv(1)/10**26,xr0+iv(1)/10**26
pos(H*H-norm2(chord(xl)),norm2(chord(xr))-H*H)
# Take any zero of the continuous expression on this interval
xb=I(xl.l,xr.h)
L0=chord(xb)
pos(L0.x,L0.y)
Ue=Z-ha(xb)
step=Te-Ue
f0=Ue-W(Ue)
g0=dot(step,f0)
pos(1-norm2(f0),g0)
t0=(1-norm2(f0))/(root(sq(g0)+norm2(step)*(1-norm2(f0)))+g0)
E=Ue+t0*step
G0=E-W(Ue)
Omax=V(H,E.y+root(1-sq(E.x-H)))
A=E-Omax
ka=-dot(G0,W(step))/dot(G0,step)
ad=dot(A,step)/A.y
ab=dot(Ue-Z,step)/(Ue-Z).y
pos(t0,1-t0,-A.y,-(Ue-Z).y,dot(G0,step),ka,ad,ab,H-dot(e,Ue),dot(e,Te)-H,
    -Omax.y-iv(11)/100,Omax.y+a)
print('endpoint and contact bound',Ue,Omax.y)

# Gu, Du, Tiruviluamala. A single face and a diameter projection.
n0=ha(t)
n1,n2=rot(n0,v),rot(n0,w)
A0=L(c)-M(d)
z=det(-w,A0)
al,mu=det(-n2,A0)/z,det(-w,-n2)/z
pos(n0.y,n0.x-r,z,al,mu,-A0.y)
def dual(y):
    dy=y-U
    bmin=-b+dot(U-N(-b),dy)/dot(U-N(-b),j)
    dmin=d+dot(U-L(d),dy)/dot(U-L(d),k)
    return dot(S(y),n0)-dot(N(-bmin),n1)-H-al*H-mu*(1+dot(A0,M(dmin)))
print('dual at U, R and corner R',dual(U),dual(R),det(T-Q,normal(R,U)))
pos(dual(R),dot(w,U),dot(k,U)-b-c,dot(J(normal(R,U)),R-Q),dot(T-Q,normal(R,U)))

# Project the F+ witness and two diameter disks. Force a new angle.
h0=dot(P0-Omax,J(p))
tm=h0+root(sq(h0)+1-norm2(P0-Omax))
Pm=P0-tm*J(p)
m=Pm-Omax
pos(m.y,-dot(m,J(p)),a-iv(11)/100)
tmax=L0.y/(H+L0.x)
n=ha(tmax)
nn,nw=rot(n,v),rot(n,w)
la,mu1=det(-n,G0)/det(A,G0),det(A,-n)/det(A,G0)
He=1-dot(e,Ue)
lo=-H+dot(n,E)-dot(nn,N(-a))+dot(nw,Pm)
coef=la*A.y+dot(nw,J(p))*m.y/(-dot(m,J(p)))
slope=coef*ad*ka-n.y*ab-mu1*dot(G0,W(step))
print('intercept, height and endpoint coefficients',lo,coef,slope)
# lo=0 identically at this root, and radial exits have strict interior distances
pos(tmax-t,la,mu1,dot(nw,J(p)),coef,slope)
pos(-dot(G0,W(step)),ad,ka)
def offset_bounds(tau):
    n=ha(tau)
    C,Sn=n.x,n.y
    h0=I(min(-dot(n,Ue).h,-dot(n,Te).h),(H*C+2*(He-H*r)*Sn).h)
    h1=I((H*C-Omax.y*Sn).l,(H*C+a*Sn).h)
    x=h0-H
    y=(h1-H-H*x)/r
    for h,ca,sa,hlim,shift in [(h0,r,H,He,y),(h1,p.x,-p.y,H,-r*x+H*y)]:
        cd,sd=ca*C+sa*Sn,sa*C-ca*Sn
        pos(Sn,C,cd,sd)
        lim=iv(11)/100
        pos(lim+(h*cd-hlim)/sd+shift,lim-(H-h*C)/Sn-shift)
for i in range(256):
    offset_bounds(t+(tmax-t)*I(i*SCALE,(i+1)*SCALE)/256)

# Implicit differentiation along Gamma. Parameter tau goes from 0 to 1.
def curve(tau,full=False):
    dx=T-R
    x=R+tau*dx
    B1,C1=-beta(x),D(chi(x))
    y=X(B1,C1)
    m,n=y-N(B1),y-L(C1)
    pos(dot(m,j),dot(n,k),det(m,n))
    def der(a,b):
        f=H+dot(x,a)
        h=root(1-f*f)
        return dot(dx,b)+dot(dx,a)*f/h,sq(dot(dx,a))/(h*h*h)
    db,ddb=der(v,j)
    dc,ddc=der(w,k)
    h=r*r+r*chi(x)
    l=root(1-h*h)
    D1,D2=H-r*h/l,-r*r/(l*l*l)
    dB,ddB,dC,ddC=-db,-ddb,D1*dc,D1*ddc+D2*dc*dc
    def solve(a,b): return (1/det(m,n))*J(b*m-a*n)
    dy=solve(dB*dot(m,j),dC*dot(n,k))
    if full:
        ddy=solve(ddB*dot(m,j)-norm2(dy-dB*j),ddC*dot(n,k)-norm2(dy-dC*k))
        pos(-dy.x,-dy.y,det(dy,ddy))
        return det(dy,ddy)
    return y,dy
V0,Vd=curve(1)
_,Ud=curve(0)
pos(dot(Vd,J(V0-G)),dot(R-T,J(T-Q)))
order(-u,Ue-Z,normal(Ue,Te),Te-Zb,-q,-v)
order(-w,G-M(a),p,u)
order(v,Y-N(a),Y-Q,T-Q,-J(Ud),V0-G,w)
chain=[F,M(-a),Ue,Te,Ie,N(a),O,G,Ic,Z,B,Pr,Y,T,R,U,V0,Pl,F]
def pairs(x): return zip(x,x[1:])
for x,y in pairs(chain): pos(det(x,y))
# Support tests
pos(-p.y,dot(-q,j),dot(v,J(q)),dot(u,J(p)),Z.y-Ue.y,dot(Te-Zb,J(q)),
    -dot(G-M(a),J(p)),dot(Y-N(a),j),dot(V0-G,k),dot(G-M(a),k))
# Lower chord
ell=R0-Zs
pos(dot(Eminus,Ue)-H,dot(Eminus,Te)-H,dot(-p,J(f)),dot(-p,f)-r,p.x,
    a-s,s,-s-Ue.y,-s-Te.y,dot(Te-Zs,Ue-Te),ell.y,dot(ell,f),
    dot(ell,J(f))*dot(-p,f)-dot(ell,f)*dot(-p,J(f)))
# Top
pos(a,b,c-a,d-c,D(a)-d,r/3-D(a),Aminus.x,Aminus.y,dot(Aminus,V0)-H,
    Q.x-Y.x,Y.y-Q.y,Q.x-T.x,T.y-Q.y,G.x-V0.x,V0.y-G.y,
    T.x-R.x,T.y-R.y,R.x-U.x,R.y-U.y,-V0.x,V0.y,dot(v,V0)+H-r,dot(k,V0),
    dot(Y-Q,k),dot(T-Q,k),dot(R-L(c),k),dot(R-N(b),j),dot(U-L(d),k),dot(U-N(-b),j),
    dot(R-N(b),T-R),dot(R-L(c),U-R),dot(U-N(-b),R-U),beta(T)-b,a-beta(T))
for x in [Y,T,R,U]: pos(H-dot(v,x),H-dot(w,x),dot(v,x),dot(w,x))
# Chords, circular segments and tangent triangles. All area contributions here doubled.
def excess(x,y,o):
    t=det(x-o,y-o)
    pos(dot(x-o,y-o),t,1-t)
    r=t
    ans=iv(0)
    for m in range(1,19):
        r=r*t*t
        ans+=comb(2*m,m)*r/(4**m*(2*m+1))
    return ans+I(0,(r*t*t/(1-t*t)).h)
arcs=[(M(-a),Ue,Z),(Te,Ie,Zb),(G,Ic,M(a)),(Pr,Y,N(a)),(Y,T,Q),(V0,Pl,G)]
poly=sum(det(x,y) for x,y in pairs(chain))
circ=sum(excess(*arc) for arc in arcs)
def gamma_extra(n):
    x,a=curve(0)
    ans=-det(U,V0)
    err=iv(0)
    for i in range(n):
        cap=curve(I(i*SCALE,(i+1)*SCALE)/n,True)/(6*n**3)
        y,b=curve(iv(i+1)/n)
        ans+=det(x,y)
        err+=cap
        x,a=y,b
    print('Gamma doubled area cap integral',err)
    return ans+err
area=(poly+circ+gamma_extra(1024))/2
print('area',area)
pos(iv(844080985438)/10**12-area)
def corners(P,i):
    x=P[i]
    m,n=x-P[i-1],x-P[(i+1)%len(P)]
    if det(m,n).h<0: m,n=n,m
    pos(det(m,n))
    return m,n
def cap(P,i,*normals):
    m,n=corners(P,i)
    for t in normals:
        pos(det(m,t),det(t,n))
def value(P,n):
    for i,x in enumerate(P):
        m,l=corners(P,i)
        if det(m,n).l>0 and det(n,l).l>0: return dot(n,x)
        if det(m,n).h<0 and det(n,l).h<0: return 1+dot(n,x)
    raise ArithmeticError((n,P))

# Nine-cycle attaining this chord. Indexing from zero.
P3=W(P0)
ca=chi(P3)
P5=L(ca)+w
P6=meet(P5,Pm)
star=[E,W(Ue),N(-a),P3,L(ca),P5,P6,Pm,Omax]
for i,x in enumerate(star):
    for l in range(i):
        if i-l not in (1,len(star)-1): pos(1-norm2(x-star[l]))
# Aligned. The pair with direction w is given by construction.
cap(star,8,u)
cap(star,2,-v)
# C+ = 0, E+ < 0, A+ > 0 for the original and W images
cap(star,7,-p)
cap(star,1,q)
pos(dot(star[1],q)-H,dot(star[3],rot(v,q))-H)
# Wp = N(-a)-P3 is the shared normal at P2
cap(star,0,W(q))
pos(dot(star[0],W(q))-H,dot(star[7],W(rot(v,q)))-H)
# Weak sign over a full fundamental interval, allowing the interior double zero
v0=iv(1)/120
v3=(1-v0*2*r)/(2*r+v0)
v1=iv(155)/1000
v2=iv(245)/1000
pos(ca-a-Omax.y-3*v0/2,v1-v0,tmax-v1,v2-tmax,v3-v2)
for l in (v1,v2):
    n=ha(l)
    cap(star,0,-n)
    cap(star,2,-rot(v,n))
    cap(star,7,rot(w,n))
for l,h,count in [(v0,v1,24),(v2,v3,48)]:
    dh=(h-l)/count
    margin=[]
    for i in range(count+1):
        n=ha(l+i*dh)
        g=value(star,n)-value(star,rot(v,n))+value(star,rot(w,n))-H
        pos(-g-dh*dh)
        margin.append((-g-dh*dh).l)
    print("minimum interpolation margin x 10^50",min(margin))
pos(det(step,M(-a)-Ue),det(M(-a),E),det(E,Te))
print("limiting cover and critical star PASS")
# Family parameter t. B slides along the Z circle, E slides on the Omax circle.
Y0=M(-a)
base=det(Ue-Y0,Te-Y0)+excess(Y0,Ue,Z)
def family(t):
    y=xb-t
    pos(y)
    B=Z-ha(y)
    X=W(B)
    E=meet(Omax,X)
    P=[E,X,N(-a),P3,L(ca),P5,P6,Pm,Omax]
    for i,x in enumerate(P):
        for l in range(i):
            if i-l not in (1,len(P)-1): pos(1-norm2(x-P[l]))
    # Four consecutive support intervals from u to v.
    order(u,Omax-E,X-E,X-N(-a),v)
    cap(P,8,u)
    cap(P,2,-v)
    # The unchanged sectors from v up to -u
    arcs=[v,P3-N(-a),P3-L(ca),w,P5-P6,Pm-P6,Pm-Omax,-u]
    for g,h in zip(arcs,arcs[1:]): pos(det(g,h),dot(g,h))
    for g in arcs[1:-1]: pos(det(v,g),det(g,-u))
    # Both sets of signs, including C+ ties.
    cap(P,7,-p)
    cap(P,1,q)
    cap(P,0,W(q))
    pos(dot(X,q)-H,dot(P3,rot(v,q))-H,dot(E,W(q))-H,dot(Pm,W(rot(v,q)))-H)
    # The contact at Wp is N(-a) via the edge to P3.
    dB=2/(1+sq(y))*J(Z-B)
    G=E-X
    om=dot(G,W(dB))/det(E-Omax,G)
    pos(om)
    dE=om*J(E-Omax)
    # Variation in twice the area between rays through H, Te
    extra=det(dB,E-B)+det(dE,Te-B)
    pos(extra-iv(4)/10**4,det(Y0,B),det(B,E),det(E,Te),det(Y0,E))
    return E,extra
pos(det(E-Omax,E-W(Ue)),det(Y0,Te),-Y0.y,-Te.y)
n=128
lo=[]
for i in range(n):
    E1,k1=family(I(i*SCALE,(i+1)*SCALE)/(1000*n))
    lo.append(k1.l)
print('minimum doubled derivative x 10^50',min(lo))
Rend=family(iv(1)/1000)[0]
gap=det(Rend-Y0,Te-Y0)-base
print('base area addition',base/2,'end gap',gap/2)
pos(gap,base)
print('PASS')
def yf(x): return V(-x.x,x.y)
def ff(x): return 2*dot(f,x)*f-x
D0=D(a)
F5=[V(H,D0),N(a),Y,L(a),M(D0)]
F7=[Te,Zb,N(-a),ff(Te),ff(Zs),R0,Zs]
def one_sign(P,der):
    for i,x in enumerate(P):
        for j in range(i):
            if i-j not in (1,len(P)-1): pos(1-norm2(x-P[j]))
    pos(-der-iv(9)/100)
    # g(0)=0, g''+g<=3/2. On remaining cells use g''>=-2.
    t0=iv(1)/25
    h=(2-root(3)-t0)/8
    pos(h)
    for i in range(9):
        n=ha(t0+i*h)
        g=value(P,n)-value(P,rot(n,v))+value(P,rot(n,w))-H
        pos(-g-h*h)
        print('g upper, point',i,g)
# For F5, -u comes from the pair with exact unit horizontal edge.
cap(F5,1,-v,-q)
cap(F5,3,-w)
cap(F5,4,-p)
pos(dot(Y,rot(v,q))-H)
# For F7, +v comes from the pair with exact unit edge v.
cap(F7,6,u)
cap(F7,4,-w)
cap(F7,5,-p)
cap(F7,1,q)
pos(dot(ff(Te),rot(v,q))-H)
one_sign(F5,D0-2*a)
one_sign(F7,a-2*s)
# Extra arc endpoints from the stars
h=Pl-Q
Tc=Q+(1/norm2(h))*(h-root(norm2(h)-1)*J(h))
cap(F5,1,-v,N(a)-((Pr+Y)*H))
cap(F5,3,Q-Tc)
# center G=rotation of F5[0] by -60 degrees, M(a) of F5[1]
# G,Ic are on the arc about M(a). Use rotation back by +60.
cap(F5,1,-rot(v,p))
chain=[F,M(-a),Te,Ie,N(a),O,G,Ic,Z,B,Pr,Y,Tc,Pl,F]
# all chords turn once, crossing the positive horizontal ray once
for x,y in zip(chain,chain[1:]): pos(det(x,y))
pos(-Te.y,-Ie.y,-N(a).y,-O.y,-G.y,-Ic.y,-Z.y,B.y,Pr.y,Y.y,Tc.y,Pl.y,F.y,a)
pos(Z.x,B.x,-F.x,-M(-a).x)
arcs=[(Te,Ie,Zb),(G,Ic,M(a)),(Pr,Y,N(a)),(Y,Tc,Q)]
inside=(sum(det(x,y) for x,y in zip(chain,chain[1:]))+sum(excess(*A) for A in arcs)+base)/2
print('area forced before the top comparison',inside)
print('PASS')

# Asymmetric pentagon tests on the full b,c rectangle.
def hull(x,y):return I(x.l,y.h)
def half(x):
    c=(x.l+x.h)//2
    return (I(x.l,c),I(c,x.h))
def tile(test,*args,depth=0):
    try:
        test(*args)
        return 1
    except (ArithmeticError,AssertionError,ValueError):
        if depth>=23:
            print('unresolved cell',test.__name__,args)
            raise
    i=max(range(len(args)),key=lambda j:args[j].h-args[j].l)
    return sum(tile(test,*args[:i],s,*args[i+1:],depth=depth+1) for s in half(args[i]))
def check(test,*args):
    count=tile(test,*args)
    print(test.__name__,count,flush=True)
bm,cm=V(H,-r),V(-H,-r)
def pstar(B0,C0):
    D1=D(C0)
    x=X(B0,C0)
    y,yb,yc=xd(-B0,D1)
    A,B,C,E,F=S(y),N(B0),x,L(C0),M(D1)
    a1,a2,a3,a4,a5=A-F,rot(bm,C-B),rot(cm,F-E),A-B,rot(bm,C-E)
    # a1.y >= 0 separately by monotonicity, as is det(a3,a4)>0.
    pos(a1.x,det(a1,a2),det(a2,a3),det(a4,a5),det(a5,v))
    for h in (a2,a3,a4,a5):pos(h.x,h.y,det(h,v))
    # Derivatives of the gap between directions 4 and 3.
    dd=dc_bound(C0)
    pos(-det(a4,-S(yb)-j),det(F-E,V(0,dd)-k)-det(a4,dd*S(yc)))
    # Slant tests
    if (dot(q,A)-H).l<=0:pos(det(a4,q))
    pos(dot(q,S(C))-H,dot(rot(v,q),C)-H,dot(rot(v,q),y)-H)
    # Second concave-piece norm. First uses s derivative bounds.
    pos(H*H-norm2(A-rot(bm,C)+rot(cm,F)))
    ds=(dot(k,yc)-1)*dd
    pos(dot(k,yb),ds,2-ds,-dd-H,iv(1)/5-a1.y,a1.x-H)
def gap_corner():
    A=S(X(-a,a))
    pos(det(rot(cm,M(a)-L(D0)),A-N(a)),b+a-D0)
def tangent_growth(lam):
    h=T-R
    z=R+lam*h
    def der(m,l):
        p=H+dot(m,z)
        return dot(l,h)+dot(m,h)*p/root(1-p*p)
    pos(der(v,j)+(1-dc_bound(chi(z)))*der(w,k))
gap_corner()
check(tangent_growth,I(0,SCALE))
check(pstar,hull(b,a),hull(a,D0))
print('paired pentagon sign and placement PASS')


# Top comparison. Geometry and concavity proved analytically in the note.
def density(b,c):
    x=X(b,c)
    n,m=x-N(b),x-L(c)
    return dot(j,n)*dot(k,m)/det(n,m)
def high_boxes(B0):
    pos(density(B0,D0)+dc_bound(D0)*density(-B0,a))
def total(B0,end,allowance):
    # E(c0,end) by the mean-value theorem with an enclosed midpoint value.
    def pair(b,c,di):
        return dot(v,xd(b,c)[di]+(1 if di==0 else -1)*xd(-b,D(c))[di])
    mid=I((B0.l+B0.h)//2,(B0.l+B0.h)//2)
    h=pair(mid,c,0)-pair(mid,end,0)
    slope=pair(B0,c,1)-pair(B0,end,1)
    pos(h+slope*(B0-mid)+allowance)
def small(B0):
    total(B0,D0,iv(5)/10**6)
    total(B0,iv(14)/100,iv(0))
def regular(B0):
    total(B0,D0,iv(0))
def bridge(C0):
    X0,_,Xp=xd(b,C0)
    Y0,_,Yp=xd(-b,D(C0))
    pos(det(Xp+dc_bound(C0)*Yp,Y0-X0)-iv(5)/10000,
        dot(Y0-N(-b),X0-Y0),-X0.x,-Y0.x,Y.y-X0.y,Y.y-Y0.y,
        X0.x-Y0.x,X0.y-Y0.y,dot(v,Y0)+H-r,H-dot(v,X0))
def height(z):return dot(T-Q,z-R)
def short_bridge(C0):
    x,y=X(b,C0),X(-b,D(C0))
    pos(iv(15)/10**5-height(x),height(y)+iv(5)/10000,
        x.x+iv(31)/1000,-iv(23)/1000-x.x,-iv(62)/1000-y.x)
def excludes(B0,C0):
    x=X(B0,C0)
    pos(height(x)-iv(1)/1000,x.x+iv(45)/1000,-x.x)
b1=iv(42)/1000
b2=iv(108)/1000
pos(a-iv(1253)/10000,iv(1254)/10000-a,D0-iv(142)/1000,iv(143)/1000-D0,
    b-iv(36)/1000,iv(37)/1000-b,c-a,iv(126)/1000-c,
    b1-b,b2-b1,a-b2,Y.y-X(b2,D0).y,X(b,D0).x-X(-b,a).x,
    height(Y)+iv(5)/10000,iv(14)/100-c,D0-iv(14)/100,
    D0-c-iv(2)/10**4)
# Q arc of F5 and N(-a) arc of the rotated F5 extend to X(-a,a).
Z0=X(-a,a)
cap(F5,3,Q-Z0)
cap(F5,3,rot(v,N(-a)-Z0))
check(high_boxes,hull(b2,a))
check(bridge,hull(c,D0))
check(short_bridge,hull(c,c+iv(2)/10**4))
check(excludes,hull(b,b1),hull(iv(14)/100,D0))
check(small,hull(b,b1))
check(regular,hull(b1,b2))
print('area comparison PASS')

