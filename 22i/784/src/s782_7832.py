"""The second alternative off A at lambda <= 7.82."""
from bounds import *
from fastangles import al,au,sinl,cosl,cosu
if not __debug__:raise RuntimeError('enable assertions')
failures=[]
def check(*args):
    if not box(*args):failures.append(args[0])
def l(x):return L(x,1000)
def u(x):return U(x,1000)
def G(x):return max(0,pl-2*iu(min(N,up(x,2))))
sinl=lru_cache(None)(sinl)
cosl=lru_cache(None)(cosl)
cosu=lru_cache(None)(cosu)
@lru_cache(65536)
def at(a,b):
    if b<=0:return pl//2
    return al(L(a,b)) if a<=b else pl//2-au(U(b,a))
@lru_cache(65536)
def AT(a,b):
    if b<=0:return up(pu,2)
    return au(U(a,b)) if a<=b else up(pu,2)-al(L(b,a))
@lru_cache(65536)
def radial(x,g):
    s=max(0,min(g,pl//2-iu(U(N,x))))
    return max(0,ml(x,sinl(s))-s)

k=E(2*N)
@lru_cache(None)
def gs(x):
    if x>l(1200):return G(x)
    c=ru(max(0,N-sl(L(2*N,x)-x)))
    def supp(t):
        return 2*t+G(ru(su(x)+4*su(t)+4*mu(x,mu(c,t)+su(t))))
    return max(G(x),*(supp(l(t)) for t in (60,110,160,210,260)))
def Cup(h):
    if h*h<=2*N*N:return iu(up(h,2))-pl//6
    return up(pu,3)-il(L(N,h))
def disc(h):return N-eup(h) if h*h<=2*N*N else G(h)//2
def both(psi,U,Y):
    a,b=disc(U),disc(Y)
    return max(psi+a+b,psi+N+min(a,b,-Co(min(pl,psi))) if psi>=up(pu,2) else 0)
def C(h):
    # c(H)=C(1,H)-2pi/3
    if h*h<=2*N*N:return max(0,il(h//2)-up(pu,6))
    return pl//3-iu(U(N,h))
@lru_cache(None)
def extra(y):
    # common lower bound on ell-c(H)-E(U) for U<=2.70
    t=G(y)
    def piece(a,b):
        return max(N+a-y-eup(a),t+radial(b,t)-eup(b))
    if y>=2*N:return 2*N-y
    if t>=up(pu,2):return t
    if y>l(1825):return min(piece(N,l(1125)),piece(l(1125),l(1250)),piece(l(1250),l(1500)),piece(l(1500),l(1750)),piece(l(1750),2*N),piece(2*N,l(2500)),piece(l(2500),u(2700)))
    return min(piece(N,l(1500)),piece(l(1500),l(1750)),piece(l(1750),2*N),piece(2*N,l(2500)),piece(l(2500),u(2700)))
def returncost(y):
    h=max(0,min(rl(3*N),3*N-y))
    return G(y)+max(h-iu(up(h,2)),radial(2*N,G(y)))
def strength(x,d):
    return max(extra(x),d+radial(2*N,d)-u(335) if d>=0 else 0)
def testA(W,B):
    w,y=W;a,b=B
    # acute
    t=min(a,pl//4)
    n=max(t+E(2*cosl(t))+ml(l(860),w-N),ml(w,cosl(b)))
    if ml(w,sinl(a))>=cosu(a):n=max(n,w)
    if n+E(w)+a>U(784000,200000):return True
    xi=radial(w,pl//2-b)
    f=n+E(w)+xi
    if f<=u(920)+ml(l(400),min(w-N,l(300)))+E(w):return False
    t=extra(y)
    v=min(a,pl//4)
    ft=max(v+E(2*cosl(v)),E(w+N),ml(l(860),w-N)+v+E(2*cosl(v)),w if ml(w,sinl(a))>=cosu(a) else 0)+E(w)+xi
    def zmin(q):
        raw=radial(w+N,q)
        if a+q>=up(pu,2):raw=max(raw,w if ml(w,sinl(a))>=N else min(w,radial(L(w,max(1,cosu(a))),q)))
        if ml(w,sinl(a))>=N:
            z=max(0,up(pu,2)-a-q)
            raw=max(raw,w-eup(u(4100))+radial(u(4100),q),w-mu(u(4100),z))
        if b<pl//2 and cosl(b)>0:
            r=U(y,cosl(b))
            high=w-eup(r)+radial(r,q)
            low=ml(w,sinl(a))+radial(max(N,L(w,cosu(a)),ml(w,cosl(b))+rl(max(0,N-su(mu(y,sinl(b)+32))))),q)
            raw=max(raw,min(high,low))
        return raw+E(w)+xi+t
    for g0,goal in ((460,3040),(600,3030),(710,3010)):
        if f+strength(y,max(0,a-u(g0)))<=u(3010 if b<l(500) else goal):return False
    for g0,g1,goal in ((260,370,2270),(350,470,2320),(450,570,2370),(550,670,2420),(650,770,2470)):
        if b+u(g1)<pl//2 and su(y)+su(u(1200))-2*ml(ml(w,l(1200)),cosl(b+u(g1)))<N and su(y)+N-2*ml(w,cosl(b+u(g1)))<N:continue
        if f+t<=u(3180) and zmin(l(g0))+strength(y,max(0,a-u(g1)))-t<=u(goal):return False
    for g0,g1,goal in ((260,370,2580),(350,470,2700),(450,570,2730),(550,670,2740),(650,770,2750)):
        if b+u(g1)<pl//2 and su(y)+su(u(1200))-2*ml(ml(w,l(1200)),cosl(b+u(g1)))<N and su(y)+N-2*ml(w,cosl(b+u(g1)))<N:continue
        if f+t<=u(3090) and zmin(l(g0))+strength(y,max(0,a-u(g1)))-t<=u(goal):return False
    if not (zmin(l(470))>u(2510) or f+t>u(3050)):return False
    if not (zmin(l(540))>u(2550) or f+t>u(3190)):return False
    if not zmin(l(675))>u(2510):return False
    if w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3950):return False

    if y>=l(1800) and w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3950):return False
    if w<=u(1200) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3980):return False
    if w<=u(1275) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3965):return False
    if y>=l(1550) and w<=u(1800) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3940):return False

    return ((y<l(1800) or f+t>u(2980)) and (zmin(l(590))>u(2400) or f+t>u(3050)) and zmin(l(680))>u(2500) and zmin(l(900))>u(2680) and ft+t>u(2770) and (b<l(500) or ft+t>u(2900)) and f+returncost(y)>u(3480) and (a>l(500) or f+returncost(y)>u(3640)) and n>u(920) and f+t>u(2980) 
         and f>u(920)+E(w) and f>y-l(225)+E(w))
def testO(W,M):
    w,y=W;a,b=M
    if a>y:return True
    t=ru(max(0,su(y)-sl(a)))
    P=at(sl(w)+a,t)+E(rl(N+sl(w)+2*a))+E(w)
    if P+pl//2>U(784000,200000):return True
    f=P-b
    if f<=u(920)+ml(l(400),min(w-N,l(300)))+E(w):return False
    fs=f
    if y>=l(1550):
        tr=rl(max(0,sl(w)-su(b)))
        if tr>N:
            xx=u(2700)-a
            fs=f+max(0,at(xx,tr)+E(rl(sl(tr)+sl(xx)))-xx)
    if w<=u(1100) and f<=u(945):return False
    b0=pl//2+il(min(N,L(a,y)))
    for g0,goal in ((450,3070),(550,3050),(650,3030),(750,3010)):
        d=b0-u(g0)
        if f+max(extra(y),d+radial(2*N,d)-(u(90) if d<l(900) else 0))<=u(goal):return False

    if y>=l(1800) and w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3950):return False
    if w<=u(1200) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3980):return False
    if w<=u(1275) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3965):return False
    if y>=l(1550) and w<=u(1800) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3940):return False

    if y>=l(1425) and w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3910):return False
    if y>=l(1475) and w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3910):return False
    if w<=u(1825) and f+G(y)+sinl(min(pl//2,G(y)))<=u(3910) and not(su(y)+su(u(1350))-2*ml(a,u(1350))<N and su(y)+N-2*a<N):return False
    return ((su(y)+su(u(1350))-2*ml(a,u(1350))<N and su(y)+N-2*a<N or f+extra(y)>u(2910)) and b<l(1250) and y<u(1825) and (y<rl(2*N) or sl(w)>2*b or G(y)>up(pu,2))
        and (y<l(1830) or f+N-y>u(1680)) and f>u(920)+E(w) and f+returncost(y)>u(3480) and f+extra(y)>u(2900) and (y<l(1550) or fs+extra(y)>u(2980)) and f>y-l(325)+E(w))
def testC(S):
    x,y=S
    return x+2*E(x)+extra(y)>u(3090)

def co(t):return cosl(t) if t<=2*N else -cosu(max(0,pl-t))
def Co(t):return cosu(t) if t<=2*N else -cosl(pu-t)
def Wmul(t,a,b):return ml(t,a if t>=0 else b)
def wMul(t,a,b):return mu(t,b if t>=0 else a)
@lru_cache(65536)
def lowerD(x,y,a,b,c):
    d=max(x-b,a-y,0)
    return rl(max(0,sl(d)+2*ml(ml(x,a),N-c)))
def upperD(x,y,a,b,c):
    return ru(max(su(f)+su(g)-2*Wmul(c,ml(f,g),mu(f,g)) for f in (x,y) for g in (a,b)))
@lru_cache(65536)
def phi(i,h):
    if h*h>N*N+i*i:return pl-iu(U(i,h))
    x=max(-N,min(N,L(sl(h)+N-su(i),2*h)))
    return pl//2+(il(x) if x>=0 else -iu(-x))
def sn(a):return max(0,sinl(a) if a<=2*N else sinl(max(0,pl-a)))
def Sn(a):return N if pl//2<=a<=up(pu,2) else sn(a)+(pu-pl)+32
@lru_cache(65536)
def fullrad(i,j,ang):
    return ang+radial(i,ang)+radial(j,ang-up(pu,2)+il(L(N,i)))
def cc(S,H,T,A):
    a,b=H;t,d=T;x,y=S;p,q=A
    c,Ca=co(q),Co(p)
    Y=upperD(x,y,a,b,c)
    D=a+t
    k=D-y
    if y<2*N:
        tau=phi(y,a)
        k=max(k,tau+radial(t,tau))
    k=max(k,lowerD(x,y,D,b+d,Ca),p)
    if a>wMul(Ca,x,y):
        psi=pl-AT(mu(y,N if q>=pl//2 else Sn(q)),a-wMul(Ca,x,y))
        k=max(k,psi+radial(t,psi))
    ym=max(N,lowerD(x,y,a,b,Ca))
    psi=p+at(ml(a,min(sn(p),sn(q))),y-Wmul(c,a,b))
    k=max(k,fullrad(t,ym,psi),fullrad(ym,t,psi))
    if p>=pu//2:k=max(k,p+a+E(t))
    else:
        z=ml(a,sinl(p))
        k=max(k,p+z+radial(t,p))
    B=max(l(3090)+C(a)+E(t),k+x+2*E(x))
    return Y,k,B


check("acute",[(N,u(2400)),(0,up(pu,2))],testA)
check("obtuse",[(N,u(2400)),(0,u(2400))],testO)
check("s",[(N,2*N)],testC)
def Ftail(z):
    return max(0,z)+sinl(max(0,min(pl//2,z)))
def cutfirst(phi,t,d,cap):
    # minimal lag G(d), maximal lag cap
    phi=max(0,min(phi,pl))
    if cap<0:return 0
    w=2*rl(2*t)
    if d<2*N and cap>2*N-d:
        zz=L(sl(2*N-d),su(cap))
        w=L(w,ru(N-zz))
    apex=ml(w,sinl(phi//2))
    low=G(d)
    if low>cap:return low
    def use(r):
        return r+Ftail(phi-2*iu(min(N,U(r,w))))
    c=min(rl(3*N),low)
    chi=c-iu(up(c,2))
    val=phi+chi+sinl(min(pl//2,max(0,phi-cap+chi)))
    if cap>=apex:return max(val,min(max(low,apex),use(low)))
    return max(val,min(use(low),use(cap)))
def acosLower(x):
    x=min(N,max(-N,x))
    return pl//2-iu(x) if x>=0 else pl//2+il(-x)
@lru_cache(65536)
def pshort(g,a,b):
    # |j-m| in [a,b] subset (0,1), g lower angle xmj.
    if a<=0 or a>b or b>=N or g<=0:return 0
    def sharp(g,a,b):
        if g<=0 or a<Co(g):return 0
        c=Co(g)
        x=min(max(a,N+co(g)),b)
        y=min(max(a,N+c),b)
        rad=rl(max(0,N+sl(x)-2*wMul(c,x,y)))
        return pl-AT(mu(y,Sn(g)),N-mu(y,c))+E(max(N,rad))
    best=sharp(g,a,b)
    for k0 in (80,140,190,240):
        d0=l(k0)
        h=iu(b)+d0
        if h>=pl//2 or b+d0>=N:continue
        diff=AT(mu(d0,Sn(h)),a+ml(d0,cosl(h)))
        best=max(best,d0+sharp(g-diff,a,b+d0))
    return best

def back(q):
    # At W in [1.2,1.55], Z_m>=1, beta obtuse.
    # If φ-G(W)-c(H)>.07, then bo>=2.98 for s<=1.35.
    # If c(H)>.11 then H>1.18, larger allowance needed.
    A=min(2*(pl//3),max(0,pl-q-u(480)))
    d=min(A//6,l(160))
    return max(0,2*d+2*(sn(A//2-3*d)-Sn(up(A,2)))//3)
def bigW(a,b,t,d,q,l2,x):
    for i in range(1825,2400,25):
        w=l(i);h=u(i+25)
        for full in (False,True):
            n=w if full else L(sl(w),ru(N+su(w)))
            f=n+E(w)
            bmax=min(up(pu,2) if full else up(pu,4),U(784000,200000)-f)
            if bmax<0:continue
            delta=max(0,pl-q-bmax)
            l1=max(lowerD(a+t,b+d,w,h,Co(delta)),delta+ml(a,sn(min(delta,pl//2)))+radial(t,delta))
            if f+l1+x+2*E(x)+l2<=U(784000,100000):return False
    return True

def acute_extra(a,b,t,d,q,bo,e,threshold):
    # f + l1 - e in either acute case.
    value=u(8000)
    for full in (True,False):
        for j in range(1000,2400,20):
            w,h=l(j),u(j+20)
            n=w if full else L(sl(w),ru(N+su(w)))
            f=n+E(w)
            bcap=min(up(pu,2) if full else AT(N,w),U(784000,200000)-f)
            if bcap<0:continue
            theta=max(0,pl-q-bcap)
            cost=max(lowerD(a+t,b+d,w,h,Co(theta)),theta+ml(a,sn(min(theta,pl//2)))+radial(t,theta))
            value=min(value,f+max(extra(h),cost-e))
            if value<=bo:return bo
    return max(value,bo)

def bigW2(a,b,t,d,q,l2,x,wc,eta,dl):
    if d+dl>l(2600):return False
    def one(i,j):
        w=l(i);h=u(j)
        for full in (False,True):
            n=w if full else L(sl(w),ru(N+su(w)))
            f=n+E(w)
            bmax=min(up(pu,2) if full else AT(N,w),U(784000,200000)-f)
            if bmax<0:continue
            delta=max(0,pl-q-bmax)
            if h>=mu(a,Co(delta)):ang=delta+at(ml(a,sn(delta)),h-ml(a,co(delta)))
            else:ang=pl-iu(min(N,U(h,a)))
            ang=max(ang,phi(h,a))
            l1=max(lowerD(a+t,b+d,w,h,Co(delta)),delta+ml(a,sn(min(delta,pl//2)))+radial(t,delta),ang+radial(t,ang))
            if f+x+2*E(x)+max(l1+l2,wc+max(l1,Ftail(ang-eta)))<=U(784000,100000):return False
        return True
    for i in range(1825,2400,25):
        if one(i,i+25):continue
        for j in range(i,i+25,5):
            if not one(j,j+5):return False
    return True
def shiftTest(d,t,y,bo,dl,wc,eta,regime,target,largeOK):
    if dl<0 or dl>=pl//2 or eta>l(550) or d+dl>l(2600):return False
    cap=d+dl-N
    if cap<ml(t,co(eta)) and mu(d,Sn(eta))<N:
        cap=min(cap,d-rl(N-su(mu(d,Sn(eta)))))
    if cap<N:return True
    for i,j,num,extraL in ((1000,1200,3980,2980),(1200,1275,3965,2965),
                  (1275,1425,3910 if y<=l(1350) else 0,2910),
                  (1425,1550,3910,2910),(1550,1800,3940,2980),(1800,1825,3950,2980)):
        low=G(u(j))
        h=max(0,pu-2*il(l(i)//2))
        w0=max(l(3950) if regime else 0,l(num))
        # L_z >= F(φ-η), gap enough if n intervenes
        basic=w0-eta-mu(eta,max(0,Co(max(0,low-eta))))
        if basic+wc>target:continue
        if not num and not regime:return False
        low0=max(l(extraL if y<=l(1350) or i!=1275 else 2900),l(2980) if regime else 0)
        if low0+sn(min(pl//2,max(0,low-eta)))-eta+wc>target:continue
        for k in range(5):
            v=eta*k//5
            e=up(eta*(k+1),5)
            off=mu(cap,Sn(e))
            if off>=N:return False
            delta=iu(off)
            if low-delta<dl:return False
            # θ>=φ-Δ and θ>=acos(cos ρ/(1±off)).
            lo0=max(low-delta,acosLower(U(Co(low),N-off if Co(low)>=0 else N+off)))
            # θ + δ sin θ increasing for δ=cos e
            cost=v+lo0+ml(co(e),sn(lo0))
            if min(pl,cost)+low0+wc>target+h:continue
            # differentiate t→ acos(cos t/(1±off)) if needed
            best=max(low0,w0-Sn(min(pl//2,h)))+min(pl-h,v-delta+ml(co(e),min(sn(low-delta),sn(h))))
            if max(best,basic)+wc>target:continue
            # bound loss using integration of dθ/d(offset)
            f=0
            if Co(low)>0:f=max(f,U(Co(low),sl(N-off)))
            if co(h)<0:f=max(f,U(-co(h),sl(N-off)))
            loss=min(delta,mu(f,off))
            # sin(theta) at least sin(min(theta,pi/2)) - high side shortfall
            best=max(low0,w0-Sn(min(pl//2,h)))+min(pl-h,v-loss+ml(co(e),min(sn(low-loss),sn(h))))
            if max(best,basic)+wc<=target:return False
    return largeOK()
def cgain(y,b,p,q,Y,psi,eta):
    # angle between c-m and x-m stays in [pi/2,5pi/6] over the final .1.
    if y>l(1021) or b>l(1150) or p<u(950) or q>l(1210) or psi-eta<up(pu,2)+u(100):return 0
    if co(q)-b < -l(800):return 0
    if Y<N:return 0
    slope=ru(mu(N+2*y,su(y)-N))
    v=min(N,L(sn(p),Y))
    if slope>=v:return 0
    D=il(v)-iu(slope)
    if D<=0:return 0
    d=min(l(100),D//4)
    return max(0,d-(Sn(D)-sn(D-4*d)+3)//4)
def Qtest(H,T,S,A,outer):
    a,b=H;t,d=T;x,y=S;p,q=A
    e=E(t)+C(a)
    base=(l(2910) if y<=l(1350) else l(2900))+e
    # Q lower via intrinsic gap
    diff=max(0,eup(u(4100))-radial(u(4100),pl-q))
    if q<=l(1800):diff=0
    Y,l2,B=cc(S,H,T,A)
    upper=max(l(2770)-diff,l(2400) if pl-q>=u(590) and l(3050)+e+B>U(784000,100000) else 0,l(2500) if pl-q>=u(680) else 0,l(2680) if pl-q>=u(900) else 0) if outer else l(2900)
    if upper+e+x+E(x)+pl-q+gs(d)>U(784000,100000):return True
    D=a+t
    chord=lowerD(x,y,D,b+d,Co(p))
    if outer:
        if Y<N or base+B>U(784000,100000):return True
    if outer and regime and l(2980)+e+B>U(784000,100000):return True
    bo=l(2980) if outer and regime else l(2910) if y<=l(1350) else l(2900)
    if outer and not regime and y<=l(1350) and Cup(b)<=l(110):
        bo=max(bo,min(l(2980),l(2910)+back(q)))
    if outer and pu-p<=l(750):
        if regime==0:
            for g0,goal in ((450,3070),(550,3050),(650,3030),(750,3010)):
                if pu-p<=l(g0):bo=max(bo,l(goal))
        elif eup(d)+Cup(b)<=l(334):
            for g0,goal in ((460,3040),(600,3030),(710,3010)):
                if pu-p<=l(g0):bo=max(bo,l(3010 if regime==1 else goal))
    if outer and bo+e+B>U(784000,100000):return True
    if outer and regime and q<l(1500):
        bo=acute_extra(a,b,t,d,q,bo,e,U(784000,100000)-B)
        if bo+e+B>U(784000,100000):return True
    if outer and regime==0:upper=bo
    if outer and regime and l(3180)+e+B>U(784000,100000) and b<=l(1200) and eup(d)+Cup(b)<l(334):
        for g0,g1,goal in ((260,370,2270),(350,470,2320),(450,570,2370),(550,670,2420),(650,770,2470)):
            if pl-q>=u(g0) and pu-p<=l(g1):upper=max(upper,l(goal))
    if outer and regime and l(3090)+e+B>U(784000,100000) and b<=l(1200) and eup(d)+Cup(b)<l(334):
        for g0,g1,goal in ((260,370,2580),(350,470,2700),(450,570,2730),(550,670,2740),(650,770,2750)):
            if pl-q>=u(g0) and pu-p<=l(g1):upper=max(upper,l(goal))
    if outer and regime==2:upper=max(upper,l(2900)-diff)
    if outer and ((pl-q>=u(470) and l(3050)+e+B>U(784000,100000)) or pl-q>=u(675)):upper=max(upper,l(2510))
    if outer and ((pl-q>=u(540) and l(3190)+e+B>U(784000,100000)) ):upper=max(upper,l(2550))
    if outer:
        upper=max(upper,bo-eup(b))
        end=U(784000,100000)-upper-e-x-E(x)-l2+q
        if end<pl+G(Y):
            psi=p+at(ml(a,min(sn(p),sn(q))),y-Wmul(co(q),a,b))
            if bo+e+x+2*E(x)+both(psi,d,max(N,Y))>U(784000,100000):return True
        if end<pl+G(Y):
            psi=p+at(ml(a,min(sn(p),sn(q))),y-Wmul(co(q),a,b))
            bb=bo
            cap=U(784000,100000)-bb-e-x-2*E(x)
            if cap<0 or cutfirst(psi,t,d,min(cap-G(Y),cap+end-pl))>cap or min(cap-G(Y),cap+end-pl)<G(d):return True
            dl=min(cap-G(Y),cap+end-pl)
            y0=max(N,lowerD(x,y,a,b,Co(p)))
            for _ in range(10):
                eta=2*iu(min(N,U(dl,2*rl(2*t))))
                if dl<t:eta=min(eta,iu(U(dl,t)))
                wc=Ftail(psi-eta)
                if psi-eta>=up(pu,2):wc=max(wc,psi-eta+N+radial(y0,psi-eta-up(pu,2)))
                wc=max(wc,psi-eta+N+cgain(y,b,p,q,Y,psi,eta)) if psi-eta>=up(pu,2) else wc
                if wc+G(d)>cap:return True
                dl=min(dl,cap-wc)
            if not regime and psi-eta>=up(pu,2) and q<=pl//2 and dl<t:
                V=a-mu(y,Co(p))
                room=N+V-mu(Y,eta)
                if room>0:
                    angle=min(5*room,5*p,pl//2+p-eta)
                    aux=min(angle,2*(pl//3))
                    gain=(angle+aux-4*Sn(up(aux,2)))//5
                    if upper+e+x+E(x)+pl//2+N+V+gain+min(0,dl-mu(Y,eta))>U(784000,100000):return True
            if not regime and y<=l(1350) and l(3910)-2*eta+wc+x+2*E(x)>U(784000,100000):return True
            if regime and l(3950)-2*eta+wc+x+2*E(x)>U(784000,100000) and bigW(a,b,t,d,q,l2,x):return True
            if shiftTest(d,t,y,bo,dl,wc,eta,regime,U(784000,100000)-x-2*E(x),lambda:not regime or bigW2(a,b,t,d,q,l2,x,wc,eta,dl)):return True
            w=min(rl(3*N),max(0,pl-end))
            h2=min(rl(3*N),max(0,pl-q))
            rp=max(0,h2-iu(up(h2,2)))
            base1=l(3640) if regime==1 else l(3480)
            gain=G(d)
            r0=min(rl(3*N),gain)
            er=r0-iu(up(r0,2))
            base1=max(base1,bb+e+er)
            base2=upper+e+er
            cstar=min(rl(3*N),max(0,pl-q-max(0,base1+E(x)-base2)))
            rg=max(rp+base2,base1+E(x)+cstar-iu(up(cstar,2)))
            if rg+psi+x+E(x)>U(784000,100000):return True
            if (l(3640) if regime==1 else l(3480))+psi+max(k-eup(max(N,Y)),w-iu(up(w,2)))+x+2*E(x)>U(784000,100000):return True
        if end<pl+G(Y) and max(h-l for l,h in (H,T,S,A))<256:
            print("data",*[round(t/N,7) for t in [bo,l2,B,e,Y,end,psi,cap,dl,wc,eta]])
        return False
    raise ValueError("Use inside780.cpp for the Y<1 branch")
for regime in (0,1,2):check("Q out "+str(regime),[(N,u(3800)),(N,u(3800)),(N,u(2700)),(0,pu)],lambda *x:Qtest(*x,True))


assert not failures,failures
print("s782 Python branches PASS")

