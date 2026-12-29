"""Near-saturation tests in rational arithmetic, no external dependencies."""
from fractions import Fraction as F
from math import factorial
def check(q):
    if not q: raise ArithmeticError()
def up(t):
    return 1/sum(t**j/factorial(j) for j in range(39))
pi=F('3.14159265')
m,b,t,d0,e,Q,C,eta=map(F,['1.635843697','.076970327','1.018564514','1.14580161','1.13813712','.89268','15.56035','.091067'])
d=d0+F('.1438')
def tests(ratio,c):
    M=F(ratio)
    D=10**20
    z=(3*M/4)**4*c**3
    lo,hi=0,10*D
    check(0<z<10**12)
    while hi-lo>1:
        k=(hi+lo)//2
        if k**12 < z*D**12: lo=k
        else: hi=k
    L=F(lo,D)
    H=F(hi,D)
    if c<=40:
        check(b+2*t/H-4*(d+C-e)/H**3<0 and 2*t-12*(d+C-e)/H**2<0)
        u=t
        v=d+C
    else:
        check(L>F('4.15') and b>4*d/L**3 and t>Q)
        u=t-Q
        v=d
    f=m+b/L+u/L**2-v/H**4+e/L**4*up(4*eta*L**2)
    margin=F(4,3)**4*(4*pi)**3-M**4*f**3
    slack=m*H**4+b*H**3+u*H**2-v+e*up(4*eta*L**2)-4*pi*c
    print(ratio,c,'R',float(H),'margin',float(margin),'slack',float(slack),'L',float(4*H**3/3))
    return L,H,margin,slack
check(t>4*eta*e)
for ratio,margin,slack in [('6.09269','.046','-.00124'),('6.09270','.005','-.00013')]:
    L,H,M,S=tests(ratio,40)
    check(M>F(margin) and S<F(slack))
    check(tests(ratio,41)[2]>F('.62'))
check(L>F('4.173227') and 4*L**3/3>F('96.9069'))
R0=L
check(tests('6.09271',39)[2]>F('6.33'))
check(tests('6.09271',41)[2]>F('.58'))
L,H,M,S=tests('6.09271',40)
eps=F('.00098')
check(S<eps and H<F('4.173230') and 4*H**3/3<F('96.9071'))
check(eps/(4*pi)<F('.000078'))
check(eps/(2*pi*F('1.238254'))<F('.000127'))
cost=F(16,9)*R0**4
check(eps/(cost*F('.0019'))<F('.00096'))
check(eps/(cost*F('.0219'))<F('.000084'))
check(F('.5')-2/(3*pi)>F('.287'))
check(F('.334')*F('.287')>97*F('.00096'))
check(F('.167')**2/2 < F('.014'))
check(F('2.04')*H+F('.014')<F('8.528'))
check((2/(3*F('3.141593'))-F('.125'))/4 > F('.0218'))
check(eps/F('.0218') < F('.045'))
print("Near-equality tests passed.")
