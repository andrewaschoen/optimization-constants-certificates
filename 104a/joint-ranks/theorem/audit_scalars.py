"""Additional one-off scalar comparisons in the spacing, prefix and local arguments."""
from fractions import Fraction as F
def f(*xs):
    return [F(str(x)) for x in xs]
def show(label,*vs):
    print(label,*(v*10**8//1 for v in vs))
q=F(123,400)
c=1-q
Q=q/c
L=1-2*Q
M=F('.716')
# Localization and concentration
d=F('.83')
p=(F('2.5')-d)/F('5.5')
G=d-(F('2.5')-F('5.5')*q)
assert p==F(167,550) and 2*G/p<F('.14') and 2*(q*F('.918')-G)/p>F('1.719')
assert (1-p)/(2*p)<F('1.147') and (1-3*q)/(2*q)>F('.126')
assert F('2.5')-q*(F('3.582')+2/F('1.082'))>d
z=(1-q)/(1+q)
assert 2*(z+z**3/3+z**5/5)>F('1.17')
a,b,k=f(.00089,-.046145,1.7652)
assert 4*a*k-b*b==F(166190039,40000000000)
assert F('.73')-F('.8')*F('.082')==F('.6644')
assert F('.8')/(F('.73')*F('.6644'))<F('1.66')
assert 1-F('.14')/F('.66')>F('.787')
assert 1/F('.787')-1<F('.271') and 2/F('.787')<F('2.55')
assert F('.87')*F('.14')==F('.1218')
assert F('1.66')*F('.14')-F('.87')*F('1.719')+F('1.144')==F('-.11913')
assert F('3.35')-F('1.66')*F('1.719')==F('.49646')
l=F('1.5')
assert 3-q*l*(1+1/l)**3-F('.86452')==F(19,300000)
assert 3*F('.86452')-F('7.5')*c+q*(5*(l+1/l)+3+F(1,78))==F(2154753,1300000)
# Prefix bounds
a,b=f(.339,.3765)
x=1-Q-a
y=1-Q-b
assert F('2.966')*x-F('4.644')*x*x+2*x**3-Q>F('.00128')
assert b*(2-Q-b)-Q>F('.000022')
assert F('.262')*(F('2.247')-2*F('.262'))>Q
assert (Q-y)/(2*F('.3615'))<F('.366')
assert y*(F('1.339')+F('3.017')*(F('.6235')-y))-Q>F('.0366')
H=F('.29')
assert 2-H-(2*Q+b-1)/(2*Q*H)-b/(1-Q)>F('.00544')
H=F('.211')
P=(1-Q)*(1-H)
C=Q*H
D=L-C
u=(1-H)*D/C
H0=L/(1-Q)
assert H0>F('.2012') and 1/(2*Q*H0)>5 and 5*D<1
def G(k,u):
    return sum((k-i)*(1-u)**i for i in range(k))
for lo,hi in [(Q-b,F('.095')),(F('.095'),H-L)]:
    t=2-H0-(3*Q-1-lo)/(2*Q*H0)
    upper=hi-D*(t+5*(hi-lo))
    B=G(5,t*D/upper)
    coef=L*B-C*G(5,u)
    res=c*(2*P*(7-H*G(6,u))+7*(Q-hi)-(6+B)*upper+t*coef)
    assert coef>0 and res>2+M
    show('low h',t,upper,B,res)
rho=F('.426')
for h in f(.211,.29):
    C=rho*h
    Lr=1-Q-rho
    Z=2*C*(2-h)-Q+Lr
    residual=(1-Q+2*Lr-C)*Z-Q*(3*C-2*Lr)
    assert 3*C-2*Lr>F('.0097') and Z>0 and residual>0
    show('rho',residual)
for h,dmin in zip(f(.211,.233,.25),f(.36,.48,.55)):
    assert 2-h-(Q-F('.179'))/(2*Q*h)>dmin
# Signs in RANKS
for h in f(.211,.29):
    C=Q*h
    Z=2*C*(2-h)-Q+L
    T=2*L-C
    assert Z>F('.0031') and F('.36')<T/(2*C)<F('.70')
    for k in f(.863,.915,1):
        assert 0<2*k*h*Q-Z<F('.185') and (1+2*k*h)*T+2*h*L>F('.20')
        assert Q*(2*k-4+4*h)<F('-.37')
        assert F('-.29')<-Q+2*k*T-2*k*C+2*L<0
for t,low in zip(f(.71,.775),f(26.56,30.20)):
    Lam=10+16*t+18*t**2+16*t**3+10*t**4-F('.8')*(2+6*t+12*t**2+8*t**3)
    assert Lam>low
assert F('.9')*(L/(2*Q)+F('.36')*F('2.211')/2)>F('.47')
assert -2*G(6,F('.29'))+F('.8')*(2*G(5,F('.29'))-3*G(3,F('.29')))<-21
assert 2-F('1.2')-(Q-F('2.6')*L)/(2*Q*H)>F('-.02')
assert F('4.8')+4*F('.71')-F('2.4')*F('1.03')**2-F('4.8')*F('1.03')**3+F('2.8')*F('.71')**4>0
assert (2+5*F('.429'))*F('.129')+F('.106')+2*F('.0171')<F('.70')
# L1-L5
s=F('.7013')
assert 1/(1+rho)<s and c*rho>F('.29') and q-c*rho<F('.0125')
assert 1+q+Q-rho<F('1.326') and Q-rho<F('.0181')
assert (4+M-F('4.43'))/(F('5.4')*c)<F('.078')
assert F('1.164')*F('5.4')*c>F('4.35')
assert 2-Q/a>F('.69') and 2*a-Q>F('.23395')
U=2+s*(a*a/(2*a-Q)+F('.235')/rho)
assert U<F('2.733') and U+Q-rho<F('2.75')
assert s*a*a/(F('.23395')*F('.15395'))<F('2.25')
assert 8+F('2.926')*(1-28*F('.0125')/F('.29'))>F('7.39')
assert (c*c/2-q*q)/(q+q*q)>F('.36')
for A in f(0,.0226):
    lo=F('5.362')+F('4.35')*A
    hi=F('2.75')+F('2.25')*A
    m8=F('1.164')*(lo+F('1.66'))+F('.856')-F('.328')*hi-F('.836')*(9+M)
    m7=F('1.164')*(lo+F('.428')+F('.164')*(lo-hi))+F('.856')-F('.328')*hi-F('.836')*(8+M)
    if not A: assert m8==F('.005032')
    else: assert m7>F('.0124')
    show('W spread',m8,m7)
assert rho*F('.27')*(2+3*F('.44')*F('1.43'))>F('.447')
assert 2+F('.0181')+s*(b*b/F('.48')+F('.574')-b)/rho<F('2.84')
assert (F('.836')*(7+M)-F('.856')+F('.328')*F('2.84'))/F('1.164')<F('5.607')
assert 2/(F('5.607')-F('2.5')+q)**2>F('.1715')>F('.137')*F('.69')/F('.553')
assert 3+M+6-15*F('.085')*F('.69')/F('.605')*(1+M+q)>F('6.773')
assert 2+s*(a*a/(F('1.915')*a-Q)+F('.235')/rho)<F('2.785')
assert q/F('.605')<F('.509') and q/F('.69')<F('.446')
h=F('5.59')
m=(h-F('.428')+F('.164')*(1+q))/F('1.164')
assert 2*(h-m)>F('1.942')
for hi,dx in zip(f(2.785,2.733),f(.888,.896)):
    assert F('.428')+F('.164')*(h-hi)>dx
assert F('6.478')+c/2+F('.44')+F('.653')*F('2.321')>F('8.77')
assert F('1.164')*F('7.53')+F('.856')-F('.328')*F('4.225')>F('.836')*F('9.8')
assert F('.7')-1/F('2.392')>F('.281')
z=F('.281')
final=F('.23395')*z*(2/F('.791')+3*(F('1.7')-z))
assert final>F('.44607')>Q
show('last slack',final-Q)
