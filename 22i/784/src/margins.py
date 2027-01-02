"""Fraction-only, standalone checks of the S151 repair and new budget margins."""
from fractions import Fraction as F
from math import factorial,isqrt
def series(x,cos,n):
    return sum((-1)**k*x**(2*k+1-cos)/factorial(2*k+1-cos) for k in range(n))
def coslo(x):return series(x,1,12)
def coshi(x):return series(x,1,13)
def sinlo(x):return series(x,0,12)
def atan(x,n):return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
pi=16*atan(F(1,5),24)-4*atan(F(1,239),25)
pu=16*atan(F(1,5),25)-4*atan(F(1,239),24)
def rt(x):
    N=10**22
    return F(isqrt(x.numerator*N*N//x.denominator),N)
def sqrtup(x):return rt(x)+F(1,10**22)
def acos(x):
    # The cosine is decreasing through [0,2], containing acos(x) for 0 <= x <= 1.
    a,b=F(0),F(2)
    assert 0<=x<=1
    for _ in range(40):
        m=(a+b)/2
        if coslo(m)>x:a=m
        elif coshi(m)<x:b=m
        else:break
    return a,b
def E(x):return rt(x*x-1)-acos(1/x)[1]
def Eup(x):return sqrtup(x*x-1)-acos(1/x)[0]
def G(x):return 2*acos(x/2)[0]
def Gup(x):return 2*acos(x/2)[1]
def chk(name,left,right):
    print(name,format(float(left-right),'.14g'))
    assert left>right,name
k=rt(3)-pu/3
chk('S151 obtuse',F('3.299')+rt(3)+11*pi/12,F('7.91'))
chk('S151 P0 >= 3',F('1.074'),F('4.90')-pi-k)
chk('S151 R0 clamp',F('4.90')-pu,Eup(F('1.5'))+Gup(F('1.5')))
chk('S151 cosine low branch',pi/2,F('1.5'))
chk('S151 cosine high branch',F('1.074'),2*(1-coslo(F('1.074'))))
chk('first radial',E(F('4.10'))+k,F('3.275'))
chk('beta <= .55',pi,F('7.85')-F('4.71'))
chk('beta >= .79',pi,F('3.925')-F('.79'))
assert F('7.85')-F('4.60')==F('3.925')-F('.675')==F('3.25')
assert F('3.925')-F('.65')==F('3.275')
chk('first opposite',F('.365'),F(784000,100000)-F('3.65')-pi-k)
chk('last H',F('4.90')+2*E(F('2.90')),F(784000,100000))
chk('last scan',5*sinlo(F('.75')),(F(784000,100000)-sinlo(F(1))-F('.75')-G(F('1.30')))/2+F('.75'))
chk('last tilt',pi/2+F('2.35'),F(784000,200000))
N=2**31
pl=3141592653*N//10**9
cut=F(2*(pl//3),N)
assert 0<2*pi/3-cut<2*pu/3-cut<F(2,10**9)
# The loss in h(x)=4sin(x/2)-x at this cut is at most (2e-9)^2/2 by Taylor.
low=N*(2*rt(3)-2*pu/3)
high=N*(2*sqrtup(3)-2*pi/3)
assert F('2941422338.6')<low<high<F('2941422338.8')
assert low-N*F(2,10**18)>2941422338
print('window rounded ceiling',2941422339)
print('PASS')

assert F(784000,100000)-F('3.65')<F('4.20') and F('.365')<F('.374')
print('extension margins PASS')
