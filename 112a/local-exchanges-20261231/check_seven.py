"""Exact sector and scale bounds for one through seven neighbors.
Moment evaluation uses closed antiderivatives, no quadrature or external packages.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
lo, hi = F('3.14159'), F('3.14160')
L = lo/6
q = F(5,4)
assert F('1.7724')**2 < lo and F('1.414')**2 < 2
assert F('.5')-(hi/6)**2/24 > F('.488')
assert F('.5')-(hi/6+F('.5'))**2/24 > F('.456')
assert F('.5')-(hi/6)**2/12 > F('.476')
assert F('.5')-(hi/6+F('.5'))**2/12 > F('.41')
vmax = hi+6-F(1,4)
assert (vmax+hi*3*(q*q-1)/12+hi*4*(q-1)/6) < F('1.054')*(lo*q*q+vmax/2)
assert F(111,220)**2*F('1.054')**25 < 1

def j(i):
    return (F(40,3+i)-F(16,4+i))/49

def endpoint(i):
    a=sum(comb(3,h)*L**(3-h)/2**h*(3*L*j(i+h)/4+j(i+h+1)/24) for h in range(4))
    b=L**3*(3*L*j(i)/4+j(i+1)/6)
    return 3*L*(F('.456')*a+F('.032')*b)+F('.488')*3*L**5*j(i)/4

def center(i):
    # Integrate using x=L+s instead of the s-expansion in check_center.py.
    def diff(h):
        return sum(comb(h,r)*L**(h-r)*j(i+r)/2**r for r in range(1,h+1))
    c0=(2*F('.488')+F(2,3)*F('.476'))*L**5*j(i)
    c1=F('.456')*(L*diff(3)/3+diff(4)/4)
    c2=F('.41')*(L*diff(3)/3-L**3*j(i+1)/6)
    return c0+3*L*(c1+c2)

def evaluate(J,k,alpha):
    R=J(0)
    mu=J(1)/R
    U=hi+2*(1+mu+F(2,3))-(1+J(3)/R+F(2,5))/12
    W=2*mu+alpha*(mu+F(2,3))
    Y=U+hi*k*(q*q-1)/12+hi*W*(q-1)/6
    T=lo*q*q+U/2
    print(J.__name__, 'mass, mean a, Y, T, roots',*(float(z) for z in [R,mu,Y,T]),float(Y)**.5,float(T)**.5)
    upper,lower=(F('2.9156'),F('2.9753')) if J==endpoint else (F('2.9255'),F('2.9766'))
    assert upper**2 > Y and lower**2 < T
    gam=105*F('1.7724')/32
    total=F(0)
    extra=F(0)
    for n in range(1,8):
        b=F(7,2)+n
        c=k/12+b*W/(6*q*(2*b+1))
        assert F(3,12)+b*4/(6*q*(2*b+1))<=F(111,220)
        G=1/(Y**(n+3)*upper)-c/(T**(n+3)*lower)
        increment=4*lo*R/2 * gam * (lo/4)**(n-1)/factorial(n) * G
        # R includes angular integration of one named far neighbor.
        # Its radial integral is 1/2. The free internal p also contributes 1/2.
        increment/=2
        assert isinstance(increment,F)
        print('n =', n, 'lower expression as decimal', float(increment))
        assert G>0
        weight = F(1) if n==1 else F(25,18) if n==2 else F(4,3)**n
        total += weight*increment
        if n>=5:
            extra += weight*increment
        gam*=b
    return total,extra

def H(i, middle, trade):
    # s in [0,a/2]. The two angular widths for the free internal direction
    # are 2L+(a/2-s) for the endpoint and 2L+s for the middle.
    result=0
    for h in range(3):
        u=i+h+1+(2 if trade else 0)
        base=j(u)/2**(h+1)/(h+1)
        ramp=j(u+1)/2**(h+2)/(h+2)
        width=2*L*base+(ramp if middle else j(u+1)/2**(h+2)/(h+1)/(h+2))
        factor=comb(2,h)*L**(2-h)
        if trade:
            if h==0: factor*=F(2,3)
            result+=F('.41')*L*factor*width
        else:
            result+=3*L*factor*F('.456')*width
            if middle:
                inner=factor if h else factor*F(2,3)
                result+=3*L*F('.41')*L*inner*base
    return result
def calculate(middle,trade):
    R=H(0,middle,trade)
    a=H(1,middle,trade)/R
    V=hi+2*(1+a+F(2,3))-(1+H(3,middle,trade)/R+F(2,5))/12
    k=F(13,6) if middle else F(2)
    w=2*a+(F(2,3) if middle else F('.586'))*(a+F(2,3))
    Y=V+hi*k*(q*q-1)/12+hi*w*(q-1)/6
    T=lo*q*q+V/2
    n=1 if trade else 2
    b=F(7,2)+n
    c=k/12+b*w/(6*q*(2*b+1))
    factor=lo*R*105*F('1.7724')/32
    if not trade: factor*=F(9,2)*(lo/4)/2*F(7,18)
    def rootlow(x):
        return F(isqrt(x.numerator*10**20//x.denominator),10**10)
    lower=1/(Y**(3+n)*(rootlow(Y)+F(1,10**10)))-c/(T**(3+n)*rootlow(T))
    print('Middle?',middle,'New trade?',trade,'increment',float(factor*lower))
    assert isinstance(factor*lower,F)
    return factor*lower
assert F('1.7724')**2<lo
assert F('.5')-(hi/6+F('.5'))**2/12>F('.41')

endpoint_total, endpoint_tail = evaluate(endpoint,F(2),F('.586'))
middle_total, middle_tail = evaluate(center,F(13,6),F(2,3))
acute = sum(calculate(m,t) for m in (False,True) for t in (False,True))
total = endpoint_total + middle_total + acute + F('0.00000601') + F('0.00000010')
assert endpoint_tail + middle_tail > F('0.0000003206')
assert isinstance(total,F)
assert total > F('0.000139172')
print('New tail alone, floor in units of 1e-12:', (endpoint_tail+middle_tail)*10**12//1)
print('Full increment, floor in units of 1e-12:',total*10**12//1)
for original, target in [('0.0072697','0.649485128'),('0.0073627','0.649392128')]:
    assert F(328447,500000) - F(original) - F('0.000139172') == F(target)
    print('Conditional upper bound',target)
