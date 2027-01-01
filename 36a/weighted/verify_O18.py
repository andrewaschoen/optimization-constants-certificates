"""Verifier A, fixed O18 certificate. Standard library only. No numerical search.
Credits to F. Kamieth and G. Du, CC-BY-NC-SA-4.0, see RESULT.md.
Only the new implications are checked. Original multivariate inequalities are inputs.
"""

from fractions import Fraction as F
from math import factorial,comb,lcm
import json
from pathlib import Path
root=Path(__file__).resolve().parent

def require(cond,label):
    if not cond: raise ArithmeticError(label)
d=json.loads((root/'radial.json').read_text())
local=json.loads((root/'local.json').read_text())
D=d['D_c'];cs=d['cs_num']
require(D==2**48 and len(cs)==38,'dimensions')
Q=2**40
A=local['A_L'][0]
a00=F(sum(sum((-1)**i*row[j] for i,row in enumerate(A) if i>=j)**2 for j in range(6)),Q**2)
B=F(6062069374892843326501437,9671406556917033397649408)
V=F(81,128)
f0=F(sum((i+1)*c for i,c in enumerate(cs)),D)
require((f0+a00)*V==B,'original objective')

def laguerre(sgn):
    # L_m^(1) = ((2m-s) L_(m-1) - m L_(m-2))/m.
    prev=[0]*38;cur=[1]+[0]*37
    out=[0]*38
    for k,c in enumerate(cs):
        for j in range(k+1):out[j]+=c*sgn**k*cur[j]*(factorial(37)//factorial(k))
        m=k+1
        prev,cur=cur,[2*m*cur[j]-(cur[j-1] if j else 0)-m*(m-1)*prev[j] for j in range(38)]
    return out

def homogeneous(p,a,b,den=1):
    # integer coefficients (1+t)^n den^n P((a+bt)/(den*(1+t))).
    q=[p[-1]];r=[1]
    def mul(v,x,y):
        return [x*u+y*w for u,w in zip(v+[0],[0]+v)]
    for c in p[-2::-1]:
        r=mul(r,den,den);q=[u+c*w for u,w in zip(mul(q,a,b),r)]
    return q

S=F('28.5156');T=F('15.6816')

def mul(a,b):
    v=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): v[i+j]+=x*y
    return v

def scale(a,k):
    return [v*k for v in a]

def add(*args):
    y=[F(0)]*max(map(len,args))
    for a in args:
        for i,v in enumerate(a): y[i]+=v
    return y

def evalp(p,x):
    t=F(0)
    for y in p[::-1]: t=t*x+y
    return t

def polar(p,c):
    return [sum(p[i]*comb(i,j)*c**(i-j) for i in range(j,len(p))) for j in range(len(p))]

def fourier(p):
    return [sum(p[i]*(-1)**j*2**(i-j)*comb(i+1,j+1)*(factorial(i)//factorial(j)) for i in range(j,len(p))) for j in range(len(p))]

def eu(a): # bound e^(-a) from above
    return 1/sum(a**i/factorial(i) for i in range(45))

def exp_bound(a,n):
    require(n%2==0,'Taylor parity')
    return scale(polar([F((-1)**i,2**i*factorial(i)) for i in range(n+1)],-a),eu(a/2))

def gram():
    X=[[F(1)],[-1,2/S]]
    for k in range(2,6):X.append(add(scale(mul(X[1],X[-1]),2),scale(X[-2],-1)))
    diag=[];v=[]
    for ell,L in enumerate(local['A_L']):
        require(len(L)==6-ell//2,'A rows')
        for j in range(len(L)):
            p=add(*(scale(X[i],F(r[j],Q)) for i,r in enumerate(L) if j<=i))
            if not ell:v.append(p)
            diag=add(diag,[F(0)]*ell+scale(mul(p,p),(ell+1)/S**ell))
    return v,diag

def check_intervals(p,points,label):
    den=lcm(*(x.denominator for x in p))
    q=[int(x*den) for x in p]
    pts=list(map(F,points));n=len(q)-1
    out=[]
    for a,b in zip(pts,pts[1:]):
        require(a<b,'endpoint order')
        d=lcm(a.denominator,b.denominator)
        co=homogeneous(q,int(a*d),int(b*d),d)
        m=min((F(x,comb(n,j)*den*d**n),j) for j,x in enumerate(co))
        out.append((m[0],a,b,m[1]))
        if m[0]<=0: print('FAIL',label,a,b,m[1],m[0]*10**10//1,'e-10')
    val,a,b,j=min(out)
    print(label,'minimum lower in 1e-10 units',val*10**10//1,'on',a,b,'index',j)
    require(val>0,label)
    return val

source=d
Fblocks=json.loads(Path(__file__).with_name('link_L.json').read_text())

def Tset(x,n):
    T=[[F(1)],x]
    for i in range(2,n):
        T.append(add(scale(mul(x,T[-1]),2),scale(T[-2],-1)))
    return T

def Kpoly():
    Tch=Tset([F(587,3509),F(4096,3509)],11)
    Dpoly=[0]
    for k,L in enumerate(Fblocks):
        n=11-k if k else 12
        require(len(L)==n and all(len(row)==i+1 for i,row in enumerate(L)),'F data')
        for a in range(n):
            row=add(*(scale(Tch[i-int(k==0)],F(L[i][a],2**40)) for i in range(max(a,int(k==0)),n)))
            d=mul(row,row)
            for _ in range(k):
                d=mul(d,[1,0,-1])
            Dpoly=add(Dpoly,d)
    return Dpoly

def gap():
    w=[T/(T-9),-1/(T-9)]
    z=[-1-18/(T-9),2/(T-9)]
    q=add(*(scale(p,F(k,2**48)) for k,p in zip(source['qhat_cheb'],Tset(z,6))))
    return add(q,scale(mul(mul(w,w),exp_bound(F(9),24)),-1))


def star():
    v,Dp=gram()
    z=[-F(111,400)*evalp(row,9) for row in v]
    norm=sum(x*x for x in z)
    C=add(*(scale(row,2*x) for row,x in zip(v,z)))
    w=scale([T/(T-9),-1/(T-9)],F(local['F_L00']**2,Q**2))
    E=exp_bound(F(9),24)
    base=F('.01110899')
    require(sum(F((-9)**i,2**i*factorial(i)) for i in range(34))>base,'Gaussian floor')
    low=scale(polar([F((-1)**i,2**i*factorial(i)) for i in range(10)],-9),base)
    a=F('.020077');d=F('.0085');L=F('.85')
    nn=scale(add(C,w,mul(Dp,E)),-1)
    points=[9,9+L]
    check_intervals(low,points,'positive exponential lower')
    check_intervals(nn,points,'positive bracket')
    check_intervals(add(mul(low,nn),[-a-9*d,d]),points,'star affine minorant')
    require(a>L*d and 25*a-L*d>norm,'weighted star')
    print('margin >',int((25*a-L*d-norm)*10**10),'e-10')


def radial_delta():
    g=[F(k,10**25) for k in [-100492105178514956979556,-9849984258874234383134,-1468166868613015649389,-75326405683329959565,50549298709391743018,-3559372693578548344,536988658993819245,-47818486971541789,1310161149949913,-9845840056597]]
    return g

def direct(g,b,M,W,top):
    P,H=[scale(laguerre(sign),F(1,D*factorial(37))) for sign in [1,-1]]
    p=add(P,scale(g,-1));h=add(H,scale(fourier(g),-1))
    require(local['F_L00']==Fblocks[0][0][0]==1020998811597,'link coefficient')
    require(h[0]>0,'normalization')
    hpts=[0,8,'8.982',10,16,20,'21.14',22,27,'30.17',31,36,42,'45.52',50,53,57,62,67,72,78,84,90,96,102,110,120,130,140,150,160]
    ppts=[F('17.5'),22,'24.78',26,S,33,'36.30',37,42,46,50,54,60,65,70,75,80,85,90,96,102,110,120,130,140,150,160]
    for points,poly,key in [(hpts,h,'Fourier'),(ppts,scale(p,-1),'far')]:
        check_intervals(poly,points,key)
        require(min(polar(poly,160))>0,key+' ray')
    v,diag=gram()
    require(len(v)==len(b)==6,'dimensions')
    z=[row[0]+x/2 for row,x in zip(v,b)]
    C=add(*(scale(row,2*x) for row,x in zip(v,z)))
    w=scale([T/(T-9),-1/(T-9)],F(local['F_L00']**2,Q**2))
    require((1+2*W/9)/4<top**2 and W*(F(1,2)+1/(T-9))<1,'cosine and taper domains')
    near=9+W
    qparts=[(F(1),[9,near]),(F(1),[near,11,13,T]),(F(7,8),[T,F('16.25')]),(F(4,5),[F('16.25'),F('16.45')]),(F(3,4),[F('16.45'),ppts[0]])]
    for i,(q,pts) in enumerate(qparts):
        d=mul(diag,exp_bound(F(9) if i<2 else T,24))
        rhs=[M*(1+9/W),-M/W] if i==0 else [0]
        check_intervals(add(rhs,scale(w,-1) if i<2 else [0],scale(p,-1),scale(C,-q),scale(d,-q*q)),pts,'R'+str(i))
    delta=F(1499,10**9)
    check_intervals(add(gap(),[-delta]),[9,near],'gap')
    check_intervals(gap(),[near,'10.5',11,12,13,'13.7','14.2',15,T],'remaining qhat')
    check_intervals(add(Kpoly(),[-86,-188,-580]),[-1,'-.85','-.7','-.62','-.5','-.37','-.22',0,'.25','.4','.46',top],'angular')
    e9=F(123409,10**9)
    require(sum(F((-9)**i,factorial(i)) for i in range(60))>e9,'exp lower')
    debit=delta*e9*(231*24*24-854*24)
    require(M*eu(F(9,2))>delta*e9*2*231*24,'monotone')
    raw=V*(p[0]+sum(x*x for x in z)+24*M*eu(F(9,2)))/h[0]
    res=raw-V*debit/h[0]
    print('upper ceilings, units 1e-13',-((-res*10**13)//1),-((-raw*10**13)//1),'gain floor',((B-res)*10**13)//1)
    return res


def verify():
    star()
    g=radial_delta()
    b=list(map(F,['.0053','-.00645','-.0018','.00032',0,0]))
    ans=direct(g,b,F('.01977147'),W=F('.85'),top=F('.55'))
    require(B-ans>F('.0005257553608'),'gain')
    require(ans<F('.626277526998'),'target')
    print('Exact rational:',ans)
    return ans
if __name__=='__main__':verify()

