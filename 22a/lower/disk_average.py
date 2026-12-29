"""Verification of the disk-averaged calibration. Python 3.10+."""
from fractions import Fraction as F
from math import comb, isqrt, factorial
from bisect import bisect_right
D=10**22
def req(q):
    if not q: raise ArithmeticError('failed certificate')
def down(q): return q.numerator*D//q.denominator
# (abscissa in hundredths, ordinate in thousandths)
points=[(0,2352),(20,2118),(40,1884),(60,1704),(80,1548),(100,1435),
    (120,1346),(140,1265),(150,1194),(155,1149),(160,1136),(180,1132),
    (190,1110),(200,1088),(204,1088)]
x=[F(a,100) for a,_ in points]
y=[F(b,1000) for _,b in points]

m=[]
for a,b,c,d in zip(x,x[1:],y,y[1:]):
    m.append((c-d)/(b-a))
def profile(t):
    if t<=0: return y[0]
    if t>x[-1]:
        s=F(224,100)
        return F(int(t<=s))
    j=min(len(m)-1,bisect_right(x,t)-1)
    u=t-x[j]
    return y[j]-m[j]*u
def prefixes():
    base=[(0,F(1)),(1,F('-.5404')),(3,F('.0180'))]
    sine=[(1,F(1)),(3,F(-1,6)),(5,F(1,120)),(7,F(-1,5040))]
    sinc=[(0,F(1)),(2,-F(1,24))]
    def integ(t):
        return (F('1.686')/F('1.143909'))*sum(
            a*b*c*t**(i+j+k+1)/(i+j+k+1)
            for i,a in base for j,b in sine for k,c in sinc)
    out=[int(1000*integ(t)) for t in (F('.5'),F(1),F('1.5'),F(2))]+[1000]
    req(out==[147,434,666,763,1000])
    print("cumulative masses",out)
    return [(b-a,r) for a,b,r in zip([0]+out,out,[3,11,23,41,100])]
def calibration():
    p=prefixes()
    N=200
    c=[down(F(comb(2*n,n)**2,16**n)) for n in range(N+1)]
    def g(i):
        if i>2490: return 0
        X=down(1-F(i,2490)**2)
        h=0
        for t in reversed(c): h=t+h*X//D
        return h
    G=[g(i) for i in range(2600)]
    # F rounded up by indexing arguments rounded down in thousandths
    f=[int(10**6*profile(F(i,1000))) for i in range(-300,2800)]
    n=128; M=16
    w=[]
    for j in range(-n,n):
        # Upper integral of density via tangent
        a=F(2*j+1,2*n)
        root=F(isqrt(down(1-a*a)*D),D)
        integral=(1+a-a*a-a*(a*a+F(1,12*n*n)))/(n*root)
        w.append(1+int(10**12*2*integral/F('3.14159265')))
    d=[]
    for k in range(M):
        d.append([((j+1)*241*(k+(j>=0))+M*n-1)//(M*n) for j in range(-n,n)])
    gaps=[(F(1),-1) for _ in range(25)]
    for i in range(2482):
        rhs=sum(q*G[i+1+r] for q,r in p)
        lhs=max(sum(mass*f[300+i-off] for mass,off in zip(w,offset)) for offset in d)
        gap=F(rhs,1000*D)-F(lhs,10**18)
        gaps[i//100]=min(gaps[i//100],(gap,i))
    print('gaps',[(i,round(float(x),6)) for x,i in gaps])
    def cap(t): return t**4/4-9*t**5/80+t**7/224
    avg=y[-1]+sum(q*(cap(v)-cap(u)) for u,v,q in zip(x,x[1:],m))
    q=avg*F('1.143909')*4/(3*F('2.49'))
    print('avg',float(avg),'q',float(q))
    req(avg>F('1.45736') and q>F('.89268') and min(gaps)[0]>F('.0007'))
    req(all((s*1000).denominator==1 for s in m))
    delta=F(9,16)*F('1.143909')*4/(3*F('2.49')*F('4.15')**2)
    req(delta<F('.0201'))
    bounds=[('.5','1.3'),('1.55','1'),('1.6','.3'),('1.8','.025'),('2','.25'),('2.04','0')]
    for i,s in enumerate(m):
        for b,cap in bounds:
            if x[i]<F(b):
                req(0<=s<=F('.9')*F(cap))
                if x[i+1]<=F(b):break
    req(F('.0201')*F('.9')<F('.0181'))
    req(F('.0201')*(y[-1]-1)<F('.0019'))
    req(F('.0201')*y[-1]<F('.0219'))
    req(F(1)/F('4.15')<F('.241'))
    for (_,r),h in zip(p,map(F,['.5','1','1.5','2','3.141593'])):
        req(h**2/(24*F('4.15'))<=F(r,1000))

def exp_neg(t):
    return 1/sum(t**j/factorial(j) for j in range(39))
def finish():
    pi=F('3.14159265')
    eta=F('.091067')
    R=F('4.15')
    req(16/(3*pi**2)<F('.5404'))
    req(F(8,45)/F('3.141593')**2>F('.018'))
    req(eta/pi<F('.171')**2)
    req(4/(3*pi)*R**2*F('1.23110')*F('.171')**3*exp_neg(4*eta*R**2)<F('.0001'))
    m,b,t,d,e,Q,C=map(F,['1.635843697','.076970327','1.018564514',
        '1.14580161','1.13813712','.89268','15.56035'])
    z=Q/C
    l=F(isqrt(z.numerator*D**2//z.denominator),D)
    u=l+F(1,D)
    req(l*l<=z<=u*u and u*R<1)
    req(b+2*t*l-4*(d+C-e)*l**3<0 and 2*t-12*(d+C-e)*l**2<0)
    req(t>Q and b-4*d*u**3>0)
    limit=m+b*u+(t-Q)*z-d*z*z+e*z*z*exp_neg(4*eta/z)
    target=F('6.09128')
    print('continuous maximum <=',float(limit),'constant estimate',float(F(4,3)*(4*pi/limit)**.75))
    req(F(4,3)**4*(4*pi)**3>target**4*limit**3)

    target=F('6.09141')
    for c in (40,41):
        base=(3*target/4)**4 * c**3
        lo,up=0,D
        while up-lo>1:
            k=(lo+up)//2
            if k**12*base<D**12: lo=k
            else: up=k
        L=F(lo,D)
        U=F(up,D)
        if c==40:
            req(l<U and u<L)
            t1=t
            d1=d+C
        else:
            req(U<l)
            t1=t-Q
            d1=d
        f=m+b*U+t1*U**2-d1*L**4+e*U**4*exp_neg(4*eta/U**2)
        print('crossings',c,'y',float(U),'constant estimate',float(F(4,3)*(4*pi/f)**.75))
        margin=F(4,3)**4*(4*pi)**3-target**4*f**3
        print('margin',float(margin))
        req(margin>F('.003'))

if __name__=='__main__':
    calibration()
    finish()
