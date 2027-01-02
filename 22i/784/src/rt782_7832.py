"""Integer interval certificate for smalltable.tex."""
from bounds import *
if not __debug__: raise RuntimeError('enable assertions')
H=U(4300,1000)
w=U(880,1000)
cn=cosl(w)
k=E(2*N)
em=-w
klu=3*N
kll=3*N
def gain(z):
    if z<=0:return em
    a=min(pl//2,ml(kll,z))
    return min(0,em+L(pl//2-2*N+a+cosl(a),klu))
j0=L(pl-2*N,klu)
km=min(0,em+j0)
r=U(150,100)
def short(S):
 a,b=S
 return pl+a+km+2*E(rl(4*N-su(b)))>H
def Lup(x,y):return U(x,y)
def sinup(x):return sum(up((-1)**k*x**(2*k+1),factorial(2*k+1)*N**(2*k)) for k in range(11))
def long(S,X,D):
    a,b=S;x,y=X;u,v=D
    lo=max(0,x-v,u-y); hi=max(v-x,y-u)
    if lo>b or su(y)+su(b)<4*N:return True
    B=pl+E(x)+E(u)+2*E(a)
    psi=2*il(rl(L(max(0,sl(a)-su(hi)),4*mu(v,y))))
    cc=sl(a)+sl(u)-su(y)
    c=L(cc,2*ml(a,u) if cc<0 else 2*mu(b,v))
    theta=pu//2+iu(min(N,-c)) if c<0 else pu//2-il(min(N,c))
    mu0=pl-w-theta-(pu//2-il(L(N,v)))
    ang=max(0,min(pl//2,pl-w-theta))
    if active and ang>0 and pl+E(x)+2*E(a)+psi+sinl(ang)+min(0,em+j0//2)>H:return True
    if active and pl//2-w>=theta and pl+E(x)+2*E(a)+psi+N+min(pl-N,E(u-N))+gain(pl//2-w-theta)>H:return True
    if active and v<=U(240,100) and ang>N:
        for jj in range(100,156,5):
            nu=L(jj,100)
            left=pl-w-theta-nu
            if left<=0:break
            if pl+E(x)+2*E(a)+psi+sinl(nu)+E(u-N)+gain(left)>H:return True
    hiP=2*iu(ru(Lup(su(b),4*ml(x,u))))
    d=max(0,min(L(95,100),(pl-hiP-iu(U(N,x))-iu(U(N,u)))//2))
    cc=sl(a)+sl(x)-su(v); c=L(cc,2*ml(a,x) if cc<0 else 2*mu(b,y))
    lenaf=pl//2-iu(min(N,-c)) if c<0 else pl//2
    d=min(d,max(0,lenaf),max(0,pl-w-theta))
    if B+psi+d-sinup(d)+gain(mu0)>H:return True
    for j in (20,80,150,210,280,360):
      v0=max(0,min(pl//2,pl-w-theta-U(j,1000)))
      d1=max(0,min(d,ml(u,sinl(v0)),(pl//2-hiP-iu(U(N,x))+v0)//2))
      val=pl+E(x)+ml(u,sinl(v0))-v0+2*E(a)+psi+gain(L(j,1000))+d1-sinup(d1)
      if v0>0 and val>H:return True
    if mu0<=0:
      v0=max(0,min(pl//2,pl-w-theta))
      val=pl+E(x)+ml(u,sinl(v0))-v0+2*E(a)+psi+min(0,em+j0//2)
      if v0>0 and val>H:return True
      d=min(d,v0)
    B+=d-sinup(d)
    return B+psi+gain(mu0)>H
def l(n):return L(n,1000)
def u(n):return U(n,1000)
def G(x):return pl-2*iu(up(x,2))
def j(x):return E(rl(N+sl(x)))
def angle(b,r,w):
    x=ml(w,sinl(b))
    y=r-ml(w,cosl(b))
    if y<=0:return pl//2
    if x<=y:return al(L(x,y))
    return pl//2-au(U(y,x))
budget=[[620,4640],[635,4625],[650,4610],[660,4600],[670,4590],[680,4580],[690,4570],[700,4560]]
def rev(w):
    if w>=pl//4:return (pl-2*N)//3
    ss=sinl(w)
    return ml(pl-2*N,L(ss,2*ss+cosu(w)))
def h(w):return w+E(2*cosl(w)) if w<pl//4 else N
def first():
 global active,H,w,em,klu,kll,j0
 last=0
 for b,c in budget:
    print("CHECK",b,c)
    H=u(c);w=u(b);em=-w
    klu=kll=3*N
    if w<pl//4:
        kll=2*N+L(cosl(w),sinup(w))
        klu=2*N+U(cosu(l(b)),sinl(l(b)))
    j0=L(pl-2*N,klu)
    A=pl+min(0,em+j0)
    def short(S,R):
        a,b=S; x,y=R
        X=rl(4*N-su(b))
        return A+a+E(a)+max(2*E(X)-eup(b),E(a)+2*E(x),E(x)+X-y)>H
    assert box('short',[(N,u(1650)),(N,2*N)],short,12000)
    assert A+2*N>H
    # truncated first charge only if W sin w>1
    assert pl+N-w+2*k+ml(l(2400),cosl(w))-pu//2+l(b)-eup(u(2400))>H
    active=False
    assert box('two far',[(N,u(1650)),(2*N,10*N),(2*N,10*N)],long,12000)
    active=True
    assert box('long',[(N,u(1650)),(N,10*N),(2*N,10*N)],long,12000)
    assert A+l(1650)+2*E(l(1650))>H
    assert A+N+2*k>H
    last=b

for b,c in budget:
    budget=[(b,c+20)]
    first()
for b,c in [(680,4620),(690,4610),(700,4600),(650,4700),(700,4650),(750,4600)]:
    budget=[(b,c)]
    first()
assert pl+N-u(920)+l(2400)+2*E(l(2400))+ml(l(2400),cosl(u(920)))-pu//2+l(920)>U(784000,100000)
assert pl+N-u(400)+ml(l(2400),cosl(u(400)))+2*E(l(2400))>U(784000,100000)
assert il(L(N,u(1650)))+il(L(N,u(2400)))>u(920)
print('PASS')
