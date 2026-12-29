from pathlib import Path
from fractions import Fraction as F
import runpy
dc=runpy.run_path(str(Path(__file__).with_name("check_local.py")))
pi,iv,I,D,norm,psi,sine,table,horner=(dc[k] for k in ('pi','iv','I','D','norm','psi_lower','sin_small','psi_tables','horner'))
N=1000
J=128
t=[iv(F(i,N)) for i in range(2702)]
s=[sine(z/2) for z in t]
c=[sine((pi-z)/2) for z in t]
p={k:psi(t[k]).lo for k in range(1600,2702)}
near,far=table(43)
at2=1+2*horner(near,iv(4))+iv('.0005')
residual=at2-iv('.125')*horner(far,iv('.25'))
print('at2',at2,residual)
def upper(k):
    if k<=2000:return (1+t[k]*horner(near,t[k]**2)+iv('.0005')).hi
    v=1/t[k]
    return (v**3*horner(far,v*v)+residual).hi
pup={k:upper(k) for k in range(1600,2701)}
out=0
for i in range(1900,2700):
    l,h=2*s[i].lo,2*s[i+1].hi
    b=pup[i]
    prefix={}
    m=2*D
    for k in range(l*N//D,i+1):
        m=min(m,p[k+1]*k*D//(N*h))
        prefix[k+1]=m
    gain=2*D
    for j in range(J):
        j0=(i+1)*j//J
        j1=(i*(j+1)+J-1)//J
        u=min(i+1,(2*s[j0].hi*N + D-1)//D+i+1-j0)
        val=prefix[u]*c[j1].lo//c[i].hi
        err=(157*b*(u*D-l*N)+1000*l*N-1)//(1000*l*N)
        gain=min(gain,val-err)
    old=2*D
    for k in range(0,i+1,16):
        j0=i-k+2*s[k].lo*N//D
        old=min(old,(pup[j0]*c[k].hi+c[i+1].lo-1)//c[i+1].lo)
    rise=max(0,gain-old)
    out+=4*rise*s[i].lo*c[i+1].lo//(D**2*N)
    if i%50==0:print(i,float(rise/D),float(out/D))
print("integral gain",float(out/D))
if out*100000 <= 1145*D: raise ArithmeticError('gain')
sc=runpy.run_path(str(Path(__file__).with_name("disk_average.py")))
exp_neg=sc['exp_neg']
pi=F('3.14159265')
eta=F('.091067')
m,b,t,d,e,Q,C=map(F,['1.635843697','.076970327','1.018564514',
        '1.14580161','1.13813712','.89268','15.56035'])
z=Q/C
d+=F('.1438')
if F('.1438')>=4*pi*F('.01145'): raise ArithmeticError()
target=F('6.09268')
for count in (40,41):
    base=(3*target/4)**4*count**3
    lo,up=0,D
    while up-lo>1:
        k=(lo+up)//2
        if k**12*base<D**12:lo=k
        else:up=k
    L,U=F(lo,D),F(up,D)
    if count==40:
        if L**2<=z: raise ArithmeticError()
        t1,d1=t,d+C
    else:
        if U**2>=z or b<=4*d*U**3: raise ArithmeticError()
        t1,d1=t-Q,d
    f=m+b*U+t1*U**2-d1*L**4+e*U**4*exp_neg(4*eta/U**2)
    margin=F(4,3)**4*(4*pi)**3-target**4*f**3
    print(count,float(margin))
    if margin<=0: raise ArithmeticError()
