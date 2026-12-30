"""Fejer first-rule integration of polynomial moments for C_22a.
All arithmetic determining enclosures uses integers and Fractions.
"""
import sys, json, math, hashlib, os, time
from pathlib import Path
from operator import mul
from fractions import Fraction as F
if not __debug__: raise RuntimeError('assertions required')
out=Path(os.getenv('MINI_RESULTS_DIR','.'))
B=1<<180
ONE=(B,B); TWO=(2*B,2*B)
def add(x,y):return (x[0]+y[0], x[1]+y[1])
def sub(x,y):return (x[0]-y[1], x[1]-y[0])
def twice(x):return x[0]*2,x[1]*2
def half(x):return x[0]//2,-(-x[1]//2)
def prod(x,y):
    a,b=x;c,d=y
    v=(a*c,b*c,a*d,b*d)
    return min(v)//B,-(-max(v)//B)
def divpos(x,y):
    a,b=x;c,d=y
    assert 0<c<=d and 0<=a<=b
    return a*B//d,-(-b*B//c)
def arc(q,n):return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
PILO=16*arc(5,40)-4*arc(239,41)
PIHI=16*arc(5,41)-4*arc(239,40)
PI=math.floor(PILO*B)
assert PI==math.floor(PIHI*B) and B*F(8,5)**58<math.factorial(58)
def costable(n):
    # cos(pi i/(2n)) to within 10/B. Extend by symmetry and periodicity.
    C=[B]
    for i in range(1,n):
        x=(PI*i)//(2*n)
        y=x*x
        v=B
        for k in range(28,0,-1):
            v=B-y*v//(B*B*2*k*(2*k-1))
        C.append(v)
    C+=[0]+[-v for v in C[::-1]]
    C=C+list(reversed(C[1:-1]))
    assert len(C)==4*n and max(map(abs,C))<=B+10
    return C
def mu(k,x):
    if x:
        def J(n):return F(2,1-n*n) if n%2==0 else F(0)
        return (6*J(k)-4*(J(k-2)+J(k+2))+J(k-4)+J(k+4))/16
    return F(3,4)*(F(1,1-4*k*k)-F(1,9-4*k*k))
def rule(n,x,N):
    # weights integrate through T_(n-1) inclusive
    M=[mu(k,x) for k in range(n)]
    assert M[0]==(F(16,15) if x else F(2,3))
    assert max(map(abs,M))<=2
    mc=[math.floor(B*m) for m in M]
    C=costable(n)
    res=[]
    for j in range(n):
        a=2*j+1
        h=(B*mc[0]+2*sum(mc[i]*C[(i*a)%(4*n)] for i in range(1,n) if mc[i]))//(B*n)
        weight=(h-48,h+48)
        t=[C[(i*a)%(4*n)] for i in range(N)]
        u=[B,2*t[1]]
        for i in range(2,N):u.append(2*t[i]+u[-2])
        dt=[0]+[i*u[i-1] for i in range(1,N)]
        assert all(abs(z)<=i*i*(B+10) for i,z in enumerate(dt))
        res.append((weight,t,dt,half(add(ONE,(t[1]-10,t[1]+10)))))
    for i in {0,1,2,7,n-2,n-1}:
        a=sum(((l+h)//2)*C[((2*j+1)*i)%(4*n)] for j,((l,h),_,_,_) in enumerate(res))
        assert abs(F(a,B*B)-M[i])<=F(110*n,B)
    return res
def dot(x,y):return sum(map(mul,x,y))
def norm(c):return sum(map(abs,c))
def mk(c,rad):return c-rad,c+rad
def powers(a,top):
    t=[a]
    for _ in range(top):t.append(prod(t[-1],t[-1]))
    return t
def xweights(r):
    t=powers(r,9);u=powers(sub(ONE,r),9)
    return [sub(sub(ONE,t[3]),u[3])]+[i for p in (t,u) for i in (sub(p[3],p[6]),sub(p[6],p[9]),p[9])]
def yweights(w):
    t=powers(w,10)
    return [sub(ONE,t[4]),sub(t[4],t[7]),sub(t[7],t[10]),t[10]]
def main(m):
    raw=Path('upper.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935'
    o=json.loads(raw)
    D=o['D'];Z=o['Z']
    f=o['f_int'];Q=list(zip(*o['Q_int'],strict=True));P=list(zip(*o['P_int'],strict=True))
    assert D==Z==10**12 and len(f)==59 and (len(Q),len(Q[0]),len(P),len(P[0]))==(27,59,34,58)
    nf,nq,np=norm(f),sum(map(norm,Q)),sum(map(norm,P))
    # 10/B per univariate basis function, 30/B per product. Round field coefficients once.
    rf=10*nf//D+2; rdf=20*58**2*nf//D+2
    rq=30*nq//D+2; rqr=60*58**2*nq//D+2; rqw=60*26**2*nq//D+2
    rp=30*np//Z+2
    nx=409+463*m+512; ny=147+186*m+1024
    t0=time.monotonic()
    print('Maximum moment',m,'grid',nx,ny,'B',B,flush=True)
    X=rule(nx,True,59); Y=rule(ny,False,34)
    print('Moment and node controls passed',flush=True)
    moments=[(0,0) for _ in range(m+1)]
    parts=[[[ (0,0) for j in range(m+1)] for _ in range(4)] for _ in range(7)]
    Y=[(wy,ty,dy,w,yweights(w)) for wy,ty,dy,w in Y]
    jmin=10*B;jmax=0
    for i,(wx,tx,dx,r) in enumerate(X):
        fr=mk(dot(f,tx)//D,rf);df=mk(2*dot(f,dx)//D,rdf)
        f2=prod(fr,fr)
        qx=[dot(c,tx) for c in Q]; qrx=[2*dot(c,dx) for c in Q]; px=[dot(c,tx) for c in P]
        rm=sub(ONE,r);rr=prod(r,rm);r2=prod(r,r);g=sub(TWO,add(twice(r),r))
        cells=[[(0,0) for j in range(m+1)] for _ in range(4)]
        for wy,ty,dy,w,weights in Y:
            q=mk(dot(qx,ty)//(B*D),rq);qr=mk(dot(qrx,ty)//(B*D),rqr)
            qw=mk(2*dot(qx,dy)//(B*D),rqw);p=mk(dot(px,ty)//(B*Z),rp)
            phi=add(ONE,prod(rm,q))
            a=sub(phi,prod(sub(ONE,w),prod(rm,qw)))
            u=add(prod(g,phi),prod(rr,sub(prod(rm,qr),q)))
            s=add(prod(fr,sub(prod(sub(ONE,w),u),prod(prod(r,w),a))),
                  twice(prod(prod(rr,w),prod(a,df))))
            k=sub(sub(f2,prod(s,s)),twice(twice(prod(prod(r2,rm),prod(w,prod(a,a))))))
            e=divpos(k,rm)
            ep=prod(e,prod(p,p))
            z=prod(ep,prod(p,p))
            jmin=min(jmin,z[0]);jmax=max(jmax,z[1])
            b=half(half(prod(prod(wx,wy),prod(phi,ep))))
            y=sub(z,ONE)
            for j in range(m+1):
                moments[j]=add(moments[j],b)
                for gi,factor in enumerate(weights):
                    cells[gi][j]=add(cells[gi][j],prod(factor,b))
                if j!=m:b=prod(b,y)
        for l,wg in enumerate(xweights(r)):
            for gi in range(4):
                for j in range(m+1):
                    parts[l][gi][j]=add(parts[l][gi][j], prod(wg,cells[gi][j]))
        if i%200==0:print(i,'of',nx,'seconds',round(time.monotonic()-t0,1),flush=True)
    for j,(a,b) in enumerate(moments):
        lo,hi=(sum(c[j][k] for row in parts for c in row) for k in (0,1))
        assert lo<=b and a<=hi
    rec=dict(parts=parts,grid=(nx,ny),B=B,moments=moments,minz=jmin,maxz=jmax,pi=[PI,PI+1])
    print('Enclosed',m+1,'moments in',round(time.monotonic()-t0,1),'seconds',flush=True)
    (out/'moments.json').write_text(json.dumps(rec,indent=2)+'\n')
    for j,(l,h) in enumerate(moments):
        assert l<=h
        print(j,l,h,flush=True)
    assert (moments[0][0]-moments[1][1]//2)*10**18//B==150047513794468663
    print('Linear polynomial reproduces the V1 prefix.')
if __name__=='__main__': main(int(sys.argv[1]))
