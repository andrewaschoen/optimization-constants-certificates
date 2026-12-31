"""Exact small checks for the strengthened crossing. No external libraries or files."""
from fractions import Fraction as F
from math import factorial
def poly(n, x):
    # Taylor sum for exp(-x), evaluated by the nested formula.
    q = F(1)
    for i in reversed(range(1,n+1)):
        q = 1 - x*q/i
    return q

def atan_part(d,n):
    return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n+1))
pi0,pi1 = F('3.14159'),F('3.14160')
assert pi0 < 16*atan_part(5,5)-4*atan_part(239,2)
assert 16*atan_part(5,6)-4*atan_part(239,1) < pi1
s0,s1=F('1.73205'),F('1.73206')
assert s0**2<3<s1**2
n=192
a=F(6984,n*n)
b=F(34873,n*n)
u=F(15699,n*n)
T=F(32,25)
M0,M1=pi0/6+s0/4,pi1/6+s1/4
delta=F('0.01062')
assert M0-b>delta
assert 2*M1 < F('1.914')
k=F('1.308')
assert 1+pi1/6-s0/8 < k
c=F('4.68')
assert pi1+(2*a+b+u+k)/2 < c

# Average upper area and positive exponential terms
motion=F(7,48)-(F(1,2)-(pi0/8-9*s1/64))/3
m=F('0.767')
assert motion>0
assert 1-M0+(pi1*F(7,192)+F(11,384)-(1-pi1/4)*motion)/a < m
d=F('.868')
r=F('1.744')
assert m+a/2+a*a*T/8 < d
assert F('1.914')-b*poly(15,F('1.914')*T)-a/2+a*a*T/8 < r
co1,co2=a/2,a*a/4
target=F('0.03685')
z=F('.8')
assert (d+m)*z < 2
assert co1*poly(9,d*z)*(1-d*z) > delta*(r*z-1)>0
assert min(co1*x*poly(11,d*x) for x in (z,T))>target

# Quadrature weights and Poisson coefficient tests
rows = [(831961816374,1754089186590,2423226769050,2830552789695),
        (2989885645815,2932901273730,2701647085389,2348687176530),
        (1922496663329,1482121439785,1052563786446,704293499328),
        (388412880533,230570835753,52524784443,46464407390)]
R=F(114,100)
extra=F(sum(map(sum,rows)),10**14)-R**3/6
assert extra == F('0.0000000004018')
err=F(109285924,10**18)
def integral(power,rate,order):
    assert 0<rate<15 and factorial(power)<rate**power
    return sum((-rate)**j*R**(2*(power+j)+3)/
               (factorial(j)*(2*(power+j)+2)*(2*(power+j)+3)) for j in range(order+1))

D=integral(4,c,40)+err+extra
A=integral(5,c+d,39)-err
B=integral(6,c+d+m,39)-err
C=integral(5,c+r,39)-err
margin=co1*A+co2*B+delta*C-target*D
assert margin>0
print('D upper, A B C lower in units 1e-12',-((-D*10**12)//1),*[v*10**12//1 for v in (A,B,C)])
print('positive margin, floors in units 1e-12',margin*10**12//1)

# Gain from continuous protected target strips
assert F(577,1000)**2 < F(1,3)
k0=F(577,1000)
assert k0/2-k0*k0/6 > F('.233')
assert F(165,n)**2 + F(97,n)**2 < 1
assert F(191,n)**2+F(1,n)**2 < 1
assert k0*27 > 1
assert 191-27==164 and F(15699,164*n)<F(1,2)
assert poly(11,T*u)>0
assert T*u/(1/poly(11,T*u)-1)*poly(5,T/n)>F('.74')
eta=F('.00179')
assert F('.74')*F('.233')*2/n>eta
# All-four-occupied witness (optional strictly positive check)
assert F(3,2)*n*F(1,1000)<1
# Final assembly
base=F('0.640565781570')+F('0.004250753568')
yoo=F('0.000035149004758830')
two=F('0.000020625000633242')
result=base+(1+eta)*(yoo+target*two)
def fixed(x,places=18):
    p=10**places
    v=x*p//1
    return f'{v//p}.{v%p:0{places}d}'
print('new lower floor', fixed(result))
print('improvement',fixed(result-base-yoo,30))
print('exact',result)
assert result > F('0.64485250')
# One orientation only, all four crescents occupied, outside the other terms.
eps0=F(1,1000)
kappa=1-F(3,2)*n*eps0
ann=pi1*(2*eps0+eps0*eps0)
assert b*poly(15,F('1.914')*T)*pi0*eps0**2*kappa**6*(1-ann*T)/16 > F(205,10**11)
C6=integral(6,c,39)-err
print('C6 lower in units 1e-12', C6*10**12//1)
assert C6>F(49,100)*D and 205*49>10000
final=result+F(1,10**9)*two
print('all four included',fixed(final), 'exact',final)
print('all four increment floor',fixed(final-result,24))
