"""Exact spectral comparisons, nested geometric costs and endpoint signs."""
from fractions import Fraction as F
from math import isqrt,prod
import sys

def need(ok,why):
    if not ok: raise ArithmeticError(why)

T=3960
M=19725641835
k=F(26999,27000)
low=240000
a=F(34593422,10**8)
lam=16850076694*(1-a)
p,q=725,281
u=F(565788,10**6)
w=1-u
tail=((22910,25211532,1998059070),(23552,25205756,4975406960))
def G(t,x):return F(t,t+x)**128
def K(x):return G(q,x)*(1+F(256*x,q+x))
def main(x):return 1-u*G(p,x)-w*K(x)
def psi(t,b,x):return 1-G(t,x)-F(b,10**8)*(1-G(t,4*x))
def lowrange(bonus):
    need(q>257 and 2*w*F(257,258)**131*p*p>u*q*q,'convexity')
    need(main(1)<0,'primary at T')
    for r,b,z in tail: need(psi(r,b,F(1))<0 and z>0,'secondary at T')
    for x,y,floor in [(0,16,240000),(16,32,226000),(32,3952,181000),(3952,T,240000)]:
        for t in x,y:
            need(floor>=bonus+k*lam*main(F(t*t,T*T)),'low bands')
    need((1-k)*(M-13187485233)>bonus,'global floor')
def middle():
    Z=F(121,25)
    other=sum(z*max(0,psi(r,b,Z)) for r,b,z in tail)
    need(lam*max(main(1),main(Z))+other<M-13187485233,'first positive blocks')
def higher(factor):
    # y=x/(x+535). Enclose three monotone factors by exact rational bisection.
    alpha=1-F(535,p)
    beta=F(535,q)-1
    c=beta+256*(1+beta)
    need(0<alpha<1 and beta>0 and c>0,'normalized scales')
    def interval(l,r):
        return u/(1-alpha*l)**128 + w*(1+c*l)/(1+beta*r)**129
    count=0; margin=10
    def check(l,r,depth):
        nonlocal count,margin
        m=interval(l,r)-factor
        if m>0:
            margin=min(m,margin);count+=1;return
        need(depth>0,'high-range comparison')
        check(l,(l+r)/2,depth-1);check((l+r)/2,r,depth-1)
    check(F(121,535*25+121),F(1),20)
    print('normalized high range PASS',count,'leaves, margin in millionths',int(10**6*margin))
def lags():
    need(6*F(15,13)**3*F(15,14)+F(15,13)**2*F(15,14)<13,'pairing')
    g=F(13*771,p*T*T)
    budget=F(9,10**7)
    need(g/(1-4900*g)<budget,'Rayleigh error')
    # Each row lists a rational linear combination of radicals in this order.
    radicals=(1,2,3,290,1153,37)
    coefs=[
        (1,0,0,F(1,3),-F(1,32),0,0),
        (1,0,F(13,32),0,-F(1,32),0,0),
        (1,0,F(11,32),0,0,-F(1,100),-F(1,48)),
        (1,1,0,-F(1,3),0,-F(1,100),0),
        (2,0,0,F(23,100),0,-F(1,100),0),
        (2,0,0,F(16,100),0,0,-F(2,48)),
        (5,0,0,F(3,48),0,0,0),
        (5,0,0,F(4,48),0,0,-F(1,48))]
    total=0
    for multiplicity,*row in coefs:
        val,err=0,0
        for coeff,rad in zip(row,radicals,strict=True):
            root=isqrt(rad*10**24)
            val+=coeff*F(root,10**12)
            err+=abs(coeff)*F(1,10**12)
        need(val-err>F(1,70),'lag')
        total+=multiplicity*(val+err+budget/(val-err))
    need(total<F(985302,10**6),'geometry sum')
    print('lag cost upper in trillionths',1+int(total*10**12))
def inputs(src):
    from hashlib import sha256
    import json
    need(sha256(src).hexdigest()=='f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f','input')
    rows={r['name']:r for r in json.loads(src)['aux_ineqs']}
    for name,lam0,pts,r,s,den,mul in [('sq9_11_13_32',43196739,4,11,13,32,3),('tri_16_23_100',1589462319,3,16,23,100,8),('tri_3_4_48',1626681822,3,3,4,48,20)]:
        row=rows[name]
        need(row['lam']==lam0 and row['den']==den and row['b_vec']==[1]+[-1]*pts+[1]*pts,'slack')
        need(8*lam0>=870130*mul,'absorption')
        if pts==4:
            need(row['kind']=='grid2d_hm' and row['pts']==[[0,0]]+[[j*x,j*y] for j in (r,s) for x,y in [(1,0),(-1,0),(0,1),(0,-1)]],'square geometry')
        else:need(row['kind']=='tri7_hm' and (row['r1'],row['r2'])==(r,s),'triangle geometry')
    print('three auxiliary rows PASS')
def gain():
    def atan(q,n):return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    pi=F(314159265,10**8)
    need(pi<16*atan(5,8)-4*atan(239,3),'pi')
    mult=pi*prod(F(2*j+1,2*j) for j in range(1,128))/(3*T*F(985302,10**6))
    def mean(q):
        upper=F(isqrt(q*10**20)+1,10**10)
        need(upper**2>q and q>=725,'root')
        return mult/upper
    inc=lam*u*mean(p)+sum(z*(1-2*F(b,10**8))*mean(r) for r,b,z in tail)
    need(870129<inc<870130,'integrated gain')
    return int(k*inc)
def clear(cap,extra):
    A=M-19724771957-low
    B=1000000000003-M+low+extra
    E=10**12
    P=lambda n:(A*n+B*E)*n-cap*E*E
    l,r=E//2,E
    while r-l>1:
        m=(r+l)//2
        if P(m)>0:r=m
        else:l=m
    need(P(l)<0<P(r),'endpoint signs')
    print('PASS',A,B,cap,'numerator',r,'signs',P(l),P(r))
def reject(f,*args):
    try:f(*args)
    except ArithmeticError as e:print('rejected',str(e));return
    raise ArithmeticError('accepted bad control')
if __name__=='__main__':
    lowrange(low);middle();higher(1/(1-a));lags()
    inputs(open(sys.argv[1],'rb').read())
    extra=gain()
    need(extra==870097,'integrated correction')
    print('scaled gain',extra)
    for x in sys.argv[2:]:clear(int(x),extra)
    reject(lowrange,240001);reject(higher,F(3));reject(clear,0,extra)
