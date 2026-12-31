"""Strict scalar comparisons for the accompanying analytic proof, using rational series."""
from fractions import Fraction as F
from math import factorial,isqrt
if not __debug__: raise RuntimeError('assertions required')
def sn(x,n=11):
    assert 0<=x<=4
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(n+1))
def cs(x,n=11):
    assert 0<=x<=4
    return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(n+1))
def low(x):
    return F(isqrt(x.numerator*10**20//x.denominator),10**10)
def check(a,b,name):
    assert a<b,(name,float(a),float(b))
    print(name,'margin >', (b-a)*10**7//1/10**7)
p,P=F('3.1415926'),F('3.1415927')
a,b=F('1.4142135'),F('1.4142136')
assert sn(p)>0>sn(P,12) and a*a<2<b*b
T,A,B=F('1.231'),F('2.498'),F('1.222')
R=1/T
h=1/b
check(cs(T,12),F(1,3),'full angle upper')
check(F(1,3),cs(F('1.2309')),'full angle lower')
# For z in [0,1/sqrt(2)], prove atan z <= 1.2309*z/sqrt(2) + .033
# by bounding tan of the right-hand side below by its tangent at .368.
q=F('.368')
for z in (0,F('.708')):
    check(z*cs(q,12)**2,sn(q)*cs(q)+F('1.2309')*z/b+F('.033')-q,'partial angle')
check(P/3+F('.73')/4,T,'secant of rate')
check(F('.48'),F('.73')/T**2,'reciprocal')
check(T*A+F('.066'),p,'pi cost')
check(T*B+F('.066'),p/2,'quarter cost')
G=3*p/2-F('.066')
check(F('2.22'),F('.48')*G,'position')
check(8,2*G*R+h-1/(2*F('2.22')),'nine vertices')
delta=13-4*A-2*B
assert delta==F('.564')
check(13-3*A-2*B-h,A,'p outside')
check(delta,h,'p on ac')
five=(5*p-F('.198'))*R
line=lambda s: sn(F('.8'))*s-F('.8')*R
check(13,five+2*line(F('1.2')),'s cap')
check(cs(F('.84'),12),R/F('1.2'),'radial derivative')
check(F('.53'),F('.24')*(p-F('.066')-F('.84')),'quadratic penalty')
check(F('.5')-T*T/4,T*(3*T+F('.066')-P)/4,'decreasing f')
for lo,t,s in [('0','.5','1.22'),('.5','.8','1.12'),('.8','1','1.03')]:
    l,u,v=map(F,(lo,t,s))
    check(v,low(2+u*u)*cs((T*(3+u)+F('.066')-p)/2),'f at '+t)
    check(13,five+2*line(v)+F('.53')*l*l,'budget '+t)
check(F('1.08'),A-b,'extension')
check(F('1.08'),a*p/4,'short qp')
check(F('1.15')/a,cs(F('.87')/a),'medium qp')
check(cs(F('1.46'),12),(F('2.5')-F('1.502')**2)/2,'angle 1')
check(F('1.502')/(1+h),sn(F('1.09')),'angle 2')
check(F('.37'),a*sn(F('.96'))-R*F('.96'),'g at sqrt2')
check(F('.17'),line(F('1.15')),'g at 1.15')
check(F('1.332')/(h+F('1.15')),sn(F('.81')),'angle 3')
check(2*F('.86')**2-1,F('.70')**2,'small s sum')
check(F('1.032')/(h+F('1.15')),sn(F('.60')),'angle 4')
for radius,surplus,angle in [(h,'1.08','1.46'),(h,'.87','1.09'),(F('.86'),'.37','.81'),(h,'.37','.60')]:
    check(delta,radius+F(surplus)-R*F(angle),'bd contradiction')
gap=8-3-2*B-A
assert gap==F('.058')
check(gap+F(9,16),h,'fourth vertex small x')
check(gap,sn(F('.6'))-R*F('.6'),'g at one')
print('PASS')
