"""Integer crossing split after mixture.py. Python 3.10+, no packages."""
from fractions import Fraction as F
from math import factorial

def require(p):
    if not p: raise ArithmeticError("failed inequality")

pi=F('3.14159265')
m,b,t,d,e,Q,E,C,eta=map(F,['1.635843697','.076970327','1.018564514',
    '1.28960161','1.13813712','1.026101','14.657','15.56035','.091067'])

a=F('.9298')
def endpoint(A,c):
    z=(3*A/4)**4*c**3
    D=10**16
    l,u=0,10*D
    require(0<z<10**12)
    while u>l+1:
        j=(l+u)//2
        if j**12 < z*D**12:l=j
        else:u=j
    L=F(l,D)
    H=F(u,D)
    X=4*eta*L**2
    exp=1/sum(X**j/factorial(j) for j in range(39))
    J=C
    for lo,start,q in [(F('3.88'),F('3.92'),F('1.02142')),(F(4),F('4.04'),Q)]:
        if L>=lo:J=max(J,q*L**2+E/H**3)
        if L>=start:J=max(J,q*L**2/(1-a/H**3))
    slack=m*H**4+b*H**3+t*H**2-d+e*exp-J-4*pi*c
    return slack,L,H,slack+J-C,J
def all_but(A,skip):
    A=F(A)
    cases=[(endpoint(A,c)[0],c) for c in range(1,129) if c!=skip]
    print('ratio',float(A),'largest slack bound',float(max(cases)[0]),'at',max(cases)[1])
    limit,loc=(F('-.0000044'),49) if not skip else (F('-.000201'),48)
    require(max(cases)[0]<limit and max(cases)[1]==loc)
    slack,L,H,_,J=endpoint(A,128)
    require(L>5 and Q>t and J==Q*L**2/(1-a/H**3))
    require(b-2*(Q-t)/5-4*d/125-5*Q*a/(625*(1-a/125)**2)>0)
    return endpoint(A,49)
_,L,_,_,_=all_but('6.1156906',0)
slack,U,H,fixed,J=all_but('6.115691',49)
print('49-crossing cap',float(L),float(H),'slack',float(slack),'fixed',float(fixed))
eps=F('.000070')
require(slack<eps and L>F('4.395934') and H<F('4.395936'))
require(4*L**3/3>F('113.26417') and 4*H**3/3<F('113.26419'))
require(J==Q*U**2/(1-a/H**3))
require(fixed<5 and C/2>5)
require(eps/(4*pi)<F('.0000056'))
require(eps/F('.0218')<F('.00322'))
require(F('.022')-F('.00022')-F('.054')*F('.14488')>F('.0139'))
require(eps/(F(16,9)*L**4*F('.0139'))<F('.000008'))
require(F('.5')-2/(3*pi)>F('.287'))
require(F('.004')*F('.287')>114*F('.000008'))
require(F('.002')**2/2<F('.000003'))
require(F('2.24')*H+F('.000003')<F('9.847'))
print('Ratio and necessary conditions passed.')

