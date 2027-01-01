"""Fixed rational substitutions for REMAINDER.md. No source imports, grids or search."""
from fractions import Fraction as F
def f(*v):
    return (F(str(i)) for i in v)
q,eta,S,D,M,theta=f(.3075,.164,.1177,.83,.716,.5144)
c=1-q
B=c*c/2-q*q
J=B+S
def log_interval(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=2*sum(z**i/i for i in range(1,26,2))
    return lo,lo+2*z**27/(27*(1-z*z))
def check(label,values,places=6):
    print(label, ' '.join(str((x*10**places)//1) for x in values))
assert q*F('2.71829')<1-eta
w=[F('2.45')-eta/2-(q*(l+2+1/l+F('.45')*(1+1/l)-eta)+c*F('.95')**2/4)/(1-eta) for l in f(1,1.48)]
r=F('.51623')
assert log_interval(F(62,37))[1]<r
w.append(1/r-F('1.48')-eta*(F(1,2)-q/(1-eta))-F('.385')/2*(r/2)**2/6/F('.993'))
check('w',w)
assert min(w)>F('.428')
assert log_interval(theta/q)[0]-theta>F('.00012') and (1-theta)**2/2>S
assert q*(1+1/F('1.65'))<theta<q*F(4,3)**2
mu0=[(c*c/2-S)*i+c/2-q*l for i,l in zip((4,5,6),f(1.4,1.65,2))]
check('mu0',mu0)
assert all(x>y for x,y in zip(mu0,f(.4,.44,.454)))
L=theta/12+F(1,8)
for row in [(4,1.4,0,q,.05,.1),(5,1.65,2.5,.428,.1175,.06),(5,2.5,0,.364,.08,.06),
            (6,2,2.25,.442,.152,.046),(6,2.25,2.5,.429,.1455,.046),(6,2.5,3,.408,.133,.046),(6,3,0,.383,.11,.046)]:
    i,a,b,v,z,k=f(*row)
    assert (q*(1+1/b) if b else q if i==4 else theta/(1+1/a))>=v
    assert min(a,i*v*v+2*(a+F(1,2))/(3*(a+1))-F(1,2))>=8*z
    assert L*a>2*z
    assert L/a-z/a**2<k
r=F('1.535')
h=F('.653')
n=c/2+F('.454')
assert B>r*q*q and B>h*q*q and J>h*(q*q+q)
z=1/F('6.065')
u=F('.1715')
H=lambda x:4-6*q/(1+x)
A=lambda x:H(x)+c/2+r*(H(x)-q/x)
assert B/z**2>6*q and r*q>S and 1/u>5
mm=[H(z)+c/2+J/z+F('.454'),A(z)+F('.454')+S/z,A(F(1,6))+F('.44')+S/u,(1+eta)*A(u)+F('.428')]
check('minima',mm)
assert min(mm)>4+M
assert 2+q+2*B/q+F(1,2)>3+M
assert 1/(7+2*M)>F('.11') and c*(F('2.94')+q/2)/q>6
check('later minima',[(1+h)*(H0+q/2)+n for H0 in f(2.94,3.66)])
t=1/(3+2*M)
d,u,r=f(.143,.679,.263)
assert u/d*log_interval(1+d)[1]<log_interval(1/(1-c*u))[0]
assert c*t>d and u*q/(1+2*d)<F(1,6)
assert (1+2*c*q)/(2*q)<J/d**2 and (B+J/u)*(1+2*c*d)/q<3
lam=(1+r+d*(1+2*c*r))/q
lo=4-6*q+3*(q-r)+D+c+F('.454')
hi=F('1.5')+r+n
mm=[lo+B*lam+J/d,lo+(B+J/u)*lam,hi+lam/2+J/d,hi+(F(1,2)+J/u)*lam]
check('l5',mm)
assert min(mm)>6+M
b=lambda i:1/(2*(i+M-1-t)-1)
W=lambda x,i:(1+x+b(i)*(1+2*c*x))/q
assert W(c*t,7)>4
h5=4-6*q+2*D+F('.4')+S*W(q,6)
assert 3-S*(1+2*c*b(6))/q>1/c
assert c*(h5-1-q)/q>6 and h5+n+h*(h5-1-q)>7+M
check('l6 k5',[h5,h5+n+h*(h5-1-q)])
X=[4-6*q+D+c/2+F('.4')+J*W(q,6),4-6*q+3*D+F('.4')+S*W(q,7),4-6*q+5*D]
Y=[3-J*(1+2*c*b(6))/q,3-S*(1+2*c*b(7))/q,F(3)]
check('X',X)
check('Y',Y)
P,R=f(3.663,.581)
assert min(X)-1-q>P and min(Y)-1/c>R
assert F('.76')*q<F('.24')
assert (2*q+F('.2'))/(1-(q+F('.2'))**2)<F('1.1')
C0,C1=f(.626,1.38)
for g in [F(0),q*q]:
    C=C0-C1*g
    K=B-F('.0032')-(c-F('.08'))*g
    assert K>0 and C>0
    mu=P+R*g+c/2+F('1.5')*g+K*(P+(R+1+F('.76')*P)*g)/(q+q*q)
    aa=B-c*g-C*q*q
    bb=B+S*(1-q*q)-c*g-C*(q*q+q*(1-g))
    check('mu, coef1, coef2',[mu,aa,bb])
    assert mu>5 and min(aa,bb)>0
    end=[]
    for l,x,y in zip([6,7,8],X,Y):
        hx=x+y*g
        H=hx-1-q-g/c
        v=hx+c/2+F('.44')-F('1.1')*S+min(C0*H,F('1.5')*g+C*(H+g))
        assert v>l+1+M
        end.append(v)
    check('late',end)
assert D*(1+C0-C1*q*q)>1
