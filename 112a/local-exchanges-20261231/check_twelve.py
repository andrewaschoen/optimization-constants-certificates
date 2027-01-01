"""Exact sector and scale bounds for one through twelve neighbors.
Moment evaluation uses closed antiderivatives, no quadrature or external packages.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
lo, hi = F('3.14159'), F('3.14160')
L = lo/6
q = F(6,5)
assert F('1.7724')**2 < lo and F('1.414')**2 < 2
assert F('.5')-(hi/6)**2/24 > F('.488')
assert F('.5')-(hi/6+F('.5'))**2/24 > F('.456')
assert F('.5')-(hi/6)**2/12 > F('.476')
assert F('.5')-(hi/6+F('.5'))**2/12 > F('.41')
assert F('1.732')**2 < 3
D = 4*lo/3 + F('1.732')/2
assert (1+D/(2*hi*q*q))*F('.801')**2 > 1
assert hi*(3*(q*q-1)/12+4*(q-1)/6)<2*lo*q*q

def rootlow(x):
    return F(isqrt(x.numerator*10**20//x.denominator),10**10)

def price(k,w,b):
    d=F('.801')
    terms=[d*comb(2*i,i)*((1-d*d)/4)**i for i in range(8)]
    terms.append(1-sum(terms))
    assert min(terms)>0 and sum(terms)==1
    return k/12+b*w/(6*q)*sum(v/(2*b+1+2*i) for i,v in enumerate(terms))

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
    upper, lower = rootlow(Y)+F(1,10**10),rootlow(T)
    assert upper**2>Y and lower**2<=T
    gam=105*F('1.7724')/32
    total=F(0)
    extra=F(0)
    for n in range(1,13):
        b=F(7,2)+n
        c=price(k,W,b)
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
        if n>=8:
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
    c=price(k,w,b)
    factor=lo*R*105*F('1.7724')/32
    if not trade: factor*=F(9,2)*(lo/4)/2*F(7,18)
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
assert isinstance(total,F)
assert endpoint_tail + middle_tail > 0
print('8 to 12 floor in units of 1e-12:',(endpoint_tail+middle_tail)*10**12//1)
print('Primary floor in units of 1e-12:',total*10**12//1)
assert total>F('.000140')
saving=F(total*10**9//1,10**9)
for base in [F('0.0072697'),F('0.0073627')]:
    upper=F('0.656894')-base-saving
    assert upper*10**9==int(upper*10**9)
    print("Conditional upper bound in billionths",int(upper*10**9))
