"""At lambda <= 7.82, the first alternative forces the second when p+v <= 3.91."""
from fastangles import *
budget100000=784000
if not __debug__:raise RuntimeError('enable assertions')
def l(x):return L(x,1000)
def u(x):return U(x,1000)
def G(x):return max(0,pl-2*iu(min(N,up(x,2))))
sinl=lru_cache(None)(sinl)
cosl=lru_cache(None)(cosl)
cosu=lru_cache(None)(cosu)
def at(a,b):
    if b<=0:return pl//2
    return al(L(a,b)) if a<=b else pl//2-au(U(b,a))
def AT(a,b):
    if b<=0:return up(pu,2)
    return au(U(a,b)) if a<=b else up(pu,2)-al(L(b,a))
def angle(b,r,w):
    d=r-ml(w,co(b))
    return at(ml(w,sn(b)),d) if d>=0 else pl//2+at(-d,mu(w,Sn(b)))
def D(x):return N-eup(x) if x*x<=2*N*N else G(x)//2
def radial(x,g):
    s=max(0,min(g,pl//2-iu(U(N,x))))
    return max(0,ml(x,sinl(s))-s)
def cap(a,b):
    v=U(budget100000,200000)-a
    for z,B in [(100,4990),(150,4980),(200,4960),(250,4940),(300,4910),(350,4880),(400,4850),(450,4820),(500,4780),(550,4710),(600,4650),(620,4660),(635,4645),(650,4630),(660,4620),(670,4610),(680,4600),(690,4590),(700,4580),(750,4510),(800,4450),(850,4390),(900,4330),(920,4300)]:
        if b<=l(z):return min(v,U(budget100000-100*B,100000))
    return v
k=E(2*N)
@lru_cache(None)
def gs(x):
    if x>l(1200):return G(x)
    c=ru(max(0,N-sl(L(2*N,x)-x)))
    def supp(t):
        return 2*t+G(ru(su(x)+4*su(t)+4*mu(x,mu(c,t)+su(t))))
    return max(G(x),*(supp(l(t)) for t in (60,110,160,210,260)))

def co(a):return cosl(a) if a<=2*N else -cosu(max(0,pl-a))
def Co(a):return cosu(a) if a<=2*N else -cosl(pu-a)
def sn(a):return max(0,sinl(a) if a<=2*N else sinl(max(0,pl-a)))
def Sn(a):return N if pl//2<=a<=up(pu,2) else sn(a)+(pu-pl)+32
def join(x,z,d):
    X=ru(max(0,su(x)-N));Z=ru(max(0,su(z)-N))
    if X<=d:a=E(x)+E(min(z,rl(N+sl(d-X))))
    else:a=E(rl(N+sl(d)))
    if Z<=d:b=E(z)+E(min(x,rl(N+sl(d-Z))))
    else:b=E(rl(N+sl(d)))
    return max(a,b)
def op2(K,C,V):
 def check(B,T,W):
    a,b=B;x,y=T;w,h=W
    low=ml(w if co(b)>=0 else h,co(b))
    top=mu(h if Co(a)>=0 else w,Co(a))
    y0=ml(w,min(sn(a),sn(b)))
    y1=mu(h,Sn(b) if b<=pl//2 else Sn(a) if a>=up(pu,2) else N)
    r=rl(sl(max(0,x-top,low-y))+sl(y0))
    if su(max(y-low,top-x))+su(y1)<N:return True
    r=max(N,r)
    at0=at(y0,y-low) if y>=low else pl//2+at(low-y,y1)
    g=a+at0
    m0=min(C,pl//4)
    bk=2*C+2*m0+co(2*m0)+2*E(x)
    if max(bk,g+E(x)+E(w)+E(r))>V:return True
    z=max(N,N+C+low)
    dr=rl(sl(N+C+x)+sl(K))
    dw=rl(sl(N+C)+sl(K))
    if g+E(x)+join(r,z,dr)+join(w,z,dw)>V:return True
    return False
 assert 2*C+2*min(C,pl//4)+co(2*min(C,pl//4))+2*E(l(1650))>V
 return box("double "+str(C)+" "+str(V),[(l(650),pu),(N,u(1650)),(N,5*N)],check,30000,N//10000)
large=[(560,2990),(600,3050),(630,3100),(650,3130),(670,3160),(690,3180),(710,3200),(730,3220),(750,3250),(780,3280),(830,3320),(900,3390)]
for c,v in large:assert op2(l(600),l(c),u(v))
def newq(Q,a,b,c):
    if Q<=u(3650) or a<l(650) or b>pl//2:return 0
    return max([0]+[l(v) for cc,v in large if c>=u(cc)])
def cb(B,R,W):
    a,b=B;x,y=R;w,h=W
    V=cap(a,b)
    c,C=co(b),Co(a)
    r=rl(max(N,sl(x)+sl(w)-2*mu(mu(y,h) if C>=0 else ml(x,w),C)))
    t=ru(max(0,su(y)+su(h)-2*ml(ml(x,w) if c>=0 else mu(y,h),c)))
    if t<N:return None
    alpha=min(angle(a,y,w),angle(b,y,w))
    g=a+alpha
    base=alpha+E(x)
    e=radial(w,g)
    if base+E(r)+E(w)>V:return None
    if b<=pl//2 and max(ml(w,c),w if ml(w,sn(a))>=Co(a) else 0)+E(w)>V:return None
    if E(r)+G(y)+E(x)>V+b:return None
    return V,r,t,alpha,base,g,e

def inv(speed):
    lo=2*N;hi=3*N
    assert speed<E(hi)
    for _ in range(7):
        mid=(lo+hi)//2
        if E(mid)>speed:hi=mid
        else:lo=mid
    return hi
def qplanes(a,b,w,h):
    c=ml(w,co(b))
    C=mu(h,Co(a))
    si=ml(w,sn(a))
    la=pl-b+N+radial(w,pl//2-b)
    lb=pl-b+E(w)
    q0=la+lb-pu
    if b<=l(1200):
        s0=sn(min(a,pl//4))
        q0=max(q0,pl+N-2*b+ml(pl-2*N,L(s0,2*s0+Co(min(a,pl//4)))))
    e=min(pl//4,c)
    q0=max(q0,2*c+2*e+co(2*e))
    return c,C,si,la,lb,q0
def ndist(c,C,si,alpha,T,H):
    X=2*N+c
    Y=rl(sl(X)+sl(si))
    q=max(0,min(pu,alpha+at(si,2*N+C))-T)
    # distance from n to the point of axial coordinate 2
    d=rl(sl(max(0,Y-H))+ml(2*Y,max(0,N-Co(q))))
    return d

def Ecap(v):
    assert 0<=v<k
    lo=N;hi=2*N
    for _ in range(9):
        mid=(lo+hi)//2
        if E(mid)>v:hi=mid
        else:lo=mid
    return hi

def gainY(g,G,j,loss):
    if g<u(900) or G>l(2250):return -10*N
    A=max(0,pl-j-max(up(pu,2)-g,G-pl//2))
    if j<pl//2 and co(j)>=max(0,loss):
        A=max(A,pl//2+il(max(0,min(N,co(j)-max(0,loss)))))
    A=min(A,l(2080),5*(g-up(pu,4)),5*(3*(pl//4)-G))
    return (2*A-4*Sn(up(A,2)))//5
def gainloc(t,T,g,G,js):
    best=gainY(g,G,js,mu(max(0,-co(G)),max(0,Co(t))))- (up(pu,2)-t-co(t))
    if js>pl//2:return best
    for d in (300,400,500,600,700):
        de=l(d)
        if g<de or G-de>pl//2:continue
        cd=co(de)
        cc=max(0,co(T))
        mid=co(js)+ml(cc if co(G)>=0 else Co(t),co(G))
        if mid<0:continue
        A=pl//2+il(min(N,max(0,ml(cc,sn(de))+ml(cd,mid))))
        dw=min(A//4,sn(de))
        gain=2*dw-Sn(up(A,2))+sn(A//2-2*dw)
        best=max(best,gain+co(t)+t-up(pu,2)+sn(de)-de)
    return best
def turnA(x,y,r,w,t,T,js,s):
    if js>pl//2:return 0
    ux=ml(w,co(js))+ml(r,max(0,co(T)))
    A=pl//2-iu(U(N,x))+il(min(N,L(ux,y)))
    dw=min(A//4,rl(sl(x)-N))
    gain=2*dw-Sn(up(A,2))+sn(A//2-2*dw)
    return max(0,gain+min(ml(r,co(T))+T,ml(r,co(t))+t)-up(pu,2)-s)
def cone(t,T,g,G,j,avail):
    # eta in [t,T], angle g in [g,G], w-z-b angle <=j.
    if j>pl//2 or t<l(400):return -10*N
    c=min(N,max(0,Co(t)))
    improve=-10*N
    for delta in (0,40,80,120,160,200,240,280,320):
        x=max(0,pl//2-T+l(delta))
        X=max(0,up(pu,2)-t+u(delta))
        if X>g or G-x>pl//2:continue
        d=min(avail,sn(x))
        a0=co(j)-mu(c,max(0,Co(g)))
        if a0<0:continue
        dot=mu(c,Sn(X))-ml(co(X),a0)
        ang=pl//2+(il(-dot) if dot<0 else -iu(dot))
        d=min(d,ang//4)
        gain=2*d-Sn(up(ang,2))+sn(ang//2-2*d)
        improve=max(improve,gain-u(delta)+2*ml(co(up(pu-2*t+u(delta),2)),sn(l(delta)//2)))
    return improve
def charge(c,v,V):
    l0=max(0,N+c)
    s0=sn(l(650))
    J0=ml(pl-2*N,L(s0,2*s0+Co(l(650))))
    wa=max(l(650),min(l(1230),(pl+N+J0+2*v-V)//2))
    return l(990)+min(pl//2,wa+2*E(rl(N+sl(l0))),l0+wa+co(wa)-up(pu,3))
def supportN(a,b,alpha,uppera,t,T,c,C,si,H,Q,q0,qe):
    # post, alpha>=eta, alpha+eta<=pi/2, X0>=0, Y>=1.
    yy=si+sn(alpha-T)
    xx=N+c-mu(H,Co(alpha-T))
    if xx<0:return False
    angle=alpha+a-T
    upper=uppera+b+T
    if upper>=pl:return False
    st=sn(alpha-T)
    ux=Co(alpha-T)
    for k0 in (500,620,750,390,0,680,580,830,710):
        k=l(k0)
        ca=co(k);sa=sn(k)
        Y=ml(yy,sa)+ml(xx,ca)
        direction=mu(ux,Co(k))-ml(st,sa)
        # Retain the same radius H in the axial and transverse terms.
        Y=max(Y,ml(N+c,ca)+ml(si,sa)-mu(H if direction>=0 else N,direction))
        vz=max(st,min(N,L(si+st,si+H)))
        # H times the out-of-plane component of u0 is at most H sin eta.
        # Compare this to S+H s_*, using S/H >= si/H.
        ax=L(si,H)+st
        if ax>0:
            vz=max(vz,L(ax,ru(su(ax)+su(Sn(T)))))
        bdir=ml(co(b),ca)+ml(ml(sn(a),vz),sa)
        extra=E(max(N,L(N,Sn(k)))) if k0 else 3*N
        aq=min(qe,q0+2*extra)
        if aq+Q+angle+Y>U(budget100000,100000)+up(pu,2)+k:return True
        for d0 in (500,620,750,570,670,430):
            delt=l(d0)
            if angle<delt or upper-delt>pl//2:continue
            co0=Co(angle-delt) if direction>0 else max(0,co(upper-delt))
            dot=mu(direction,co0)-ml(bdir,co(delt))
            if dot>0:continue
            if angle>=up(pu,2):
                dot=-L(-dot,Sn(angle))
            A=pl//2+il(min(N,-dot))
            d=min(sn(delt),Y,A//4)
            gain=2*d-Sn(up(A,2))+sn(A//2-2*d)+sn(delt)-delt
            if aq+Q+angle+Y+gain>U(budget100000,100000)+up(pu,2)+k:return True
    return False
def shrink(J,r,R,w,H,a,h0,Q,q0,C,c,jmin):

    # |b-n|^2=H^2+W^2−2HW cos psi. Force psi below any infeasible trial.
    if h0<=-N or J<=0:return J
    low=0;hi=min(J,pu)
    x,y=r;s,t=R;v,z=w
    for _ in range(6):
        m=(low+hi)//2
        e=Co(m)
        rr=sl(x)+sl(v)-su(t)-2*mu(mu(t,H) if a>=0 else s,a)-2*mu(mu(z,H) if e>=0 else v,e)
        hh=max(h0,L(rr,2*(y if rr>=0 else x)))
        gain=0
        if hh>=-N//2 and m<pl and m>=l(300):
            b0=max(0,ml(2*N,sn(m//2)))
            a0=pl//2+il(min(N,L(hh,J))) if hh>0 else max(0,pl//2-iu(min(N,U(-hh,b0))))
            dw=min(a0//4,b0,N+hh)
            gain=max(gain,b0-m+2*dw-Sn(up(a0,2))+sn(a0//2-2*dw))
        if Q+q0+max(jmin,m+gain)+N+hh>U(budget100000,100000)+up(pu,2):hi=m;continue
        if hh>=-N//2 and m<pl and m>=l(720) and c>0:
            # 2 sin(m/2) >= .70, thus hh > -b0.
            low0=min(c,pl//4)
            base=max(N,2*c+2*low0+co(2*low0))
            for A0 in (520,680,350):
                a1=l(A0)
                if q0>base+2*E(L(N,Sn(a1))):continue
                ca=co(a1);sa=sn(a1)
                x1=b0
                if hh<b0:
                    x1=rl(max(0,sl(b0)-su(hh)))
                    x1=min(ml(b0,ca),ml(hh,ca if hh>=0 else Co(a1))+ml(x1,sa))
                else:x1=ml(b0,ca)
                e1=max(0,min(pl-a1,a0+a1)-AT(mu(max(H,z)-N,Co(m//2)),b0))
                d1=min(e1//4,sn(m//2),ca+x1)
                if d1<=0:continue
                gain=max(gain,ca+x1-N-hh-a1+sn(m//2)-up(m,2)+2*d1-Sn(up(e1,2))+sn(e1//2-2*d1))
        if m>=l(500) and J<=l(2070) and hh>=-N//2 and c>0:
            e=l(500)
            ux=C-hh
            dot=mu(max(ux,0),Co(m-e))-ml(c,co(e))
            if dot<0:
                a0=pl//2+il(min(N,-dot))
                dw=min(a0//4,sn(e))
                gain=max(gain,sn(e)-e+2*dw-Sn(up(a0,2))+sn(a0//2-2*dw))
        if Q+q0+max(jmin,m+gain)+N+hh>U(budget100000,100000)+up(pu,2):hi=m
        else:low=m
    return hi
def lower(x,y,c,C,s):
    return rl(sl(max(0,x-C,c-y))+ml(2*ml(x,c),max(0,N-Co(min(pu,s)))))

def coarse(B,R,W):
    a,b=B;x,y=R;w,h=W
    z=cb(B,R,W)
    if z is None:return True
    V,r,t,alpha,base,g,e=z
    d=V-base-N-e
    if d<D(t):return True
    return t<l(2820) and h<l(1650) and b<l(2700) and d<l(1280) and d-D(t)<l(670) and x>mu(h,Co(a))
near_ok=box("near a",[(0,pu),(N,u(4100)),(N,u(2400))],coarse)

def cn(h):
    return max(rl(max(0,2*N+2*h)),pl//2+(h if h>=0 else ml(h,up(pu,2))))
def gq(H,R,Rmax,arc):
    # G_H plus charges at n and a on na
    return G(H)+radial(R,arc)+radial(H,arc-up(pu,2)+il(L(N,Rmax)))
def loc(B,R,W,A):
    a,b=B;x,y=R;w,h=W;t,T=A
    c,C=co(b),Co(a)
    c=ml(w if c>=0 else h,c)
    C=mu(h if C>=0 else w,C)
    si=ml(w,min(sn(a),sn(b)))
    Si=mu(h,Sn(b) if b<pl//2 else (Sn(a) if a>up(pu,2) else N))
    if si>y:return True
    r=max(N,c+rl(max(0,sl(x)-su(Si))))
    r1=C+ru(max(0,su(y)-sl(si)))
    if r1<N:return True
    alpha=il(min(N,L(si,y)))
    Alpha=iu(min(N,U(Si,x)))
    g=a+alpha
    e=radial(w,g)
    V=min(cap(a,b)+b,U(budget100000,200000))
    bgt=cap(a,b)-alpha-N-e-E(r)
    f=max(D(y),G(y)-T,2*sn(t)-t if T<=pl//3 else min(2*sn(t)-t,2*sn(T)-T),lower(x,y,2*N,10*N,t)-T)
    ax=N-mu(y,Co(t))
    if ax>=0:
        Y=lower(x,y,N,2*N,t)
        f=max(f,pl-AT(mu(y,Sn(T)),ax)+E(max(N,Y))-T)
    if bgt<f:return True
    rem=min(u(670),bgt-f)
    H=N+rem
    L0=T+min(bgt,u(1280))
    U0=min(y+L0-N,Ecap(rem))
    p=max(g+N+e+f,g+E(x)+E(w),G(r1))
    v=E(r)
    if p+v>V:return True
    Q=p+v
    D0=co(min(pu,Alpha+T))
    h0=c+ml(N if D0>=0 else H,D0)
    e1=2*Sn(up(T,2))
    y0=max(0,ml(si,N-U(H,x))-mu(H,e1))
    y1=mu(Si,max(N-L(N,y),U(H,x)-N))+mu(H,e1)
    bn=sn(max(0,min(pl//2,gs(U0)+t+f-(V-v))))
    an2=su(y)+su(H)-2*ml(x,max(0,co(T)))
    hx=sl(r)+sl(bn)-an2
    hp=max(h0,L(hx,2*(r1 if hx>=0 else r)))
    B0=rl(sl(max(0,h0))+sl(y0))
    C0=rl(sl(max(0,N+h0))+sl(y0))
    la=max(pl-b+(N if b<=pl//2 else 0),2*N+c)
    lb=max(pl-b,N+c)
    q0=max(0,la+lb-pu)
    if b<=l(1200):
        s0=sn(min(a,pl//4))
        q0=max(q0,pl+N-2*b+ml(pl-2*N,L(s0,2*s0+Co(min(a,pl//4)))))
    if c>0:q0=max(q0,2*c+2*min(pl//4,c)+co(2*min(pl//4,c)))
    if Q+q0>U(budget100000,100000):return True
    if pl-T+f+k+B0+v<=V and t+f+v+G(U0)+B0<=V:return False  # A
    ha=sl(r)+N-an2
    hq=max(h0,L(ha,2*(r1 if ha>=0 else r)))
    cnq=max(C0,cn(hq))
    if cnq+G(U0)<=V-p+L0 and max(p+la+G(N)+G(Ecap(rem))-L0,la+g-T+e+H+G(H)+G(U0)+E(U0))<=U(budget100000,100000):
        if p+cnq+t+radial(x,t)<=V+pu and p+la+gq(H,x,y,t)+t<=U(budget100000,100000)+pu:return False # Q
    if Q+min(la+C0,2*N+h0+lb)+G(H)<=U(budget100000,100000):return False      # B
    # P
    h0=hp
    B0=rl(sl(max(0,h0))+sl(y0))
    C0=rl(sl(max(0,N+h0))+sl(y0))
    if N+h0<=0:return False
    l0=max(0,N+c)
    s0=sn(l(650))
    J0=ml(pl-2*N,L(s0,2*s0+Co(l(650))))
    wa=max(l(650),min(l(1230),(pl+N+J0+2*v-V)//2))
    qe=l(990)+min(pl//2,wa+2*E(rl(N+sl(l0))),l0+wa+co(wa)-up(pu,3))
    qe=max(qe,q0,newq(Q,a,b,c))
    theta=AT(y1,N+h0)
    hd=max(0,min(pl//4,h0))
    if Q+qe+N+2*h0+2*hd-N+co(2*hd)-up(pu,2)>U(budget100000,100000):
        j1=-N
    else:j1=U(budget100000,100000)-Q+theta-radial(max(N,C0),pl//2-theta)-qe
    j1=min(j1,U(budget100000,100000)-Q+up(pu,2)-N-h0-qe)
    j1=min(j1,U(budget100000,100000)-Q+pu-(2*N+h0)-q0)
    if h0>0 and j1>=0:
        for W0 in (350,500,650,800):
            d=l(W0)
            c1=min(pu,2*(j1+d))
            c2=min(pl,2*(j1+d))
            if 2*h0>Sn(2*d)-min(sn(c1),sn(c2))+max(0,2*(j1+d)-pl):
                j1=min(j1,U(budget100000,100000)-Q+up(pu,2)-N-h0-qe-d+up(Sn(2*d),2))
                if j1<0:break
    j0=max(B0,G(U0)+t+f-(V-v))
    # z' on P
    if qe>q0 and Q+l(4225)<=U(budget100000,100000):
        if Q+3*(pl//2)+N-2*theta<=U(budget100000,100000):return False
        j2=U(budget100000,100000)-Q+theta-pl-k
        if h0>0:j2=min(j2,mu(U(budget100000,100000)-Q-pl-k,N+U(N,h0)))
        j1=max(j1,j2)
    if j1<j0 or (p+N>V and j1<G(H)+G(h) and j1+L0<G(U0)+G(r1)):return True
    for _ in range(2):
        js=shrink(j1,(r,r1),R,W,H,-max(0,co(T)),h0,Q,qe if Q>u(3650) else q0,C,co(b),j0)
        gain=gainloc(t,T,g,b+Alpha,js)
        free=extra=V-g-N-f-v-gain
        if js<=pl//2 and ax>0:
            p0=ml(w,co(js))-mu(y,Co(t))
            if p0>=0:
                ac=pl//2-iu(U(N,r))+il(min(N,L(p0,r1)))
                da=min(ac//4,ax,rl(sl(r)-N))
                ga=2*da-Sn(up(ac,2))+sn(ac//2-2*da)
                extra-=max(0,pl//2+ax+ga-T-f)
        if extra<0:return True
        if extra>=rem:return False
        U2=Ecap(extra)
        H2=N+extra
        j0=max(j0,gs(U2)+t+f-(V-v))
        bn=sn(max(0,min(pl//2,j0)))
        hx=sl(r)+sl(bn)-su(y)-su(H2)+2*ml(x,max(0,co(T)))
        h2=max(h0,L(hx,2*(r1 if hx>=0 else r)))
        j1=min(j1,U(budget100000,100000)+up(pu,2)-V+extra-N-h2-q0)
        if j1<j0:return True
        if h2>0:
            for e0 in (250,350,450,550,650):
                dw=l(e0)
                c1=min(pu,2*(j1+dw))
                c2=min(pl,2*(j1+dw))
                if 2*h2>Sn(2*dw)-min(sn(c1),sn(c2))+max(0,2*(j1+dw)-pl):
                    j1=min(j1,U(budget100000,100000)+up(pu,2)-V+extra-N-h2-q0-dw+up(Sn(2*dw),2))
                    if j1<j0:return True
        if g+N+f+gain+N>V and j1<G(H2)+G(h) and j1+min(L0,T+f+free)<G(U2)+G(r1):return True
    return False
# The complete loc box is checked separately in locations.py by replay.sh.
def post(B,R,W,A):
    a,b=B;x,y=R;w,h=W;t,T=A
    z=cb(B,R,W)
    if z is None:return True
    V,r,t1,alpha,base,g,e=z
    if b<=pl//2:
        qmin=qplanes(a,b,w,h)[5]
        if qmin+E(r)+base+a+E(w)>U(budget100000,100000):return True
        if ml(w,sn(a))>=Co(a) and qmin+w+a+E(w)>U(budget100000,100000):return True
    ang=max(0,g-T)
    lam=base+E(r)+k
    if lam+D(h)>V:return True
    m=max(D(h),k-eup(h),radial(2*N,ang),N if ang>=up(pu,2) else 0)
    M=max(G(h),ang+m,lower(w,h,2*N,10*N,ang))
    if ang>=up(pu,2):
        m=max(m,N+radial(w,ang-up(pu,2)))
        M=max(M,ang+m,pl-AT(mu(h,Sn(ang)),N-mu(w,min(0,Co(ang))))+E(rl(N+sl(w)-2*mu(w,min(0,Co(ang))))))
    # E(T)+L atop angle eta at least k ; angular total ≥pi+g
    Y=max(k+t+M,g+k+m)
    if E(x)+E(r)+Y>min(V+b,U(budget100000,200000)):return True
    if t>=up(pu,2):Y=max(Y,t+N+M)
    if E(x)+E(r)+Y>min(V+b,U(budget100000,200000)):return True
    if E(x)+E(r)+lower(w,h,N,10*N,g)>V+b:return True

    if b>l(1500) or h>l(2250):return False
    d=min(V-base-E(r)-m,min(V+b,U(budget100000,200000))-E(r)-E(x)-t-M)
    if d<k:return True
    if d>=E(3*N):return False
    H=inv(d)-N
    if H<l(1070):
        t0=min(N,U(ru(3*(su(H)-N)),H))
        gap=max(0,pl//3-iu(t0))
        if d<k+(gap-Sn(gap))//2:return True
    c,C,si,la,lb,q0=qplanes(a,b,w,h)
    nd=ndist(c,C,si,alpha,T,H)
    vy=N if t>=up(pu,2) else max(k,min(t+E(max(N,2*co(t))) if t<=pl//4 else N,pl//2-min(T,up(pu,2))+G(H)))
    Y=max(Y,t+vy+M,g+vy+m)
    if E(x)+E(r)+Y>min(V+b,U(budget100000,200000)):return True
    p=E(r)+Y
    Q=p+E(x)
    if Q+q0>U(budget100000,100000):return True
    ahead=pl-T+G(H)+M+E(x)
    if t>=u(1920):
        s0=sn(min(pl//4,max(0,pl-T)))
        J=ml(pl-2*N,L(s0,2*s0+Co(min(pl//4,max(0,pl-T)))))
        ahead=max(ahead,t+N+J+radial(r,pl-T)+E(x)+M)
    JG=G(H)+G(N)
    if t>=up(pu,2):
        rem=min(U(budget100000,200000),V+b)-E(x)-E(r)-t-N-M
        if rem<0:return True
        if rem<k:JG=max(JG,G(Ecap(rem))+G(N))   # D <= 1 + Ecap(rem) via H−1+E(U) bound
    if ahead<=min(U(budget100000,200000),V+b):return False
    elif max(p-T+gq(H,r,t1,pl-T),M+JG-pu)+la<=U(budget100000,100000):
        hx=sl(x)+N-su(t1)-su(H)-2*mu(mu(t1,H),max(0,Co(t)))
        hh=max(c-mu(H,max(0,Co(max(0,alpha-T)))),L(hx,2*(y if hx>=0 else x)))
        if p+cn(hh)-T+radial(r,pl-T)<=min(U(budget100000,200000),V+b):return False
    if Q+min(la+max(0,N+c-H),nd+lb)+G(H)<=U(budget100000,100000):return False
    elif q0+E(x)+E(r)+vy+t+G(H)+ndist(c,C,si,alpha,T,N)<=U(budget100000,100000):
        if T>=alpha:return False
        if b>pl//2 or x<=C or AT(mu(h,Sn(b)),x-C)+T>pl//2:return False
        yy=si+sn(alpha-T)
        xx=N+c-Co(alpha-T)
        if N+c<mu(H,Co(alpha-T)):return False
        dp=pl-AT(yy,xx)+E(rl(sl(xx)+sl(yy))) if yy>=N else pl//2+xx
        if q0+E(x)+E(r)+vy+t+G(H)+dp<=U(budget100000,100000):
            qe=max(q0,newq(Q,a,b,c),charge(c,E(x),min(V+b,U(budget100000,200000)))) if Q>u(3650) else q0
            if not supportN(a,b,alpha,AT(mu(h,Sn(b)),x-C),t,T,c,C,si,H,Q,q0,qe):return False
    return True
post_ok=box("post",[(0,pu),(N,u(4100)),(N,u(2400)),(0,pu)],post)

small=[(340,2320),(400,2500),(450,2630),(480,2710),(500,2760),(520,2810),(540,2860)]
for c,v in small:assert op2(l(800),l(c),u(v))

# Endpoints and constants
assert pl+N-u(400)+ml(l(2400),co(u(400)))+2*E(l(2400))>U(budget100000,100000)
assert pl+N-u(920)+l(2400)+2*E(l(2400))+radial(l(2400),pl//2-u(920))>U(budget100000,100000)
assert ml(l(2400),sn(l(400)))>Co(l(400))
assert l(2400)+E(l(2400))+l(920)>U(budget100000,200000)
assert pl//2+at(l(2400),u(4100))+E(l(2600))+E(l(2400))>U(budget100000,200000)
assert E(l(4100))+k>u(3275)
assert l(650)+co(u(650))-up(pu,3)>u(398)
assert l(650)+E(2*co(u(650)))>u(990)
assert E(l(1755))>u(460) and G(u(1755))>N
assert l(4600)-u(650)>U(budget100000,200000)
assert pl+E(3*N)>U(budget100000,200000)  and pl//3>u(1040)
assert l(1210)-u(416)>up(pu,4)
assert u(1930)+u(416)<3*(pl//4)
assert pl//2+u(334)<l(1920)
assert l(2080)<2*(pl//3)
assert near_ok and post_ok
print('f782 common PASS')
