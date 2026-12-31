"""Independent exact arithmetic for the two three-point components.
Moment evaluation uses closed antiderivatives, no quadrature or external packages.
"""
from fractions import Fraction as F
from math import comb, factorial
lo, hi = F('3.14159'), F('3.14160')
L = lo/6
q = F(5,4)
assert F('1.7724')**2 < lo and F('1.414')**2 < 2
assert F('.5')-(hi/6)**2/24 > F('.488')
assert F('.5')-(hi/6+F('.5'))**2/24 > F('.456')
assert F('.5')-(hi/6)**2/12 > F('.476')
assert F('.5')-(hi/6+F('.5'))**2/12 > F('.41')
vmax = hi+6
assert (vmax+hi*3*(q*q-1)/12+hi*4*(q-1)/6) < F('1.067')*(lo*q*q+vmax/2)
assert F('1.067')**10 / 2 < 1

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
    for n in range(1,5):
        b=F(7,2)+n
        c=k/12+b*W/(6*q*(2*b+1))
        assert F(3,12)+b*4/(6*q*(2*b+1))<=F(1,2)
        G=1/(Y**(n+3)*upper)-c/(T**(n+3)*lower)
        increment=4*lo*R/2 * gam * (lo/4)**(n-1)/factorial(n) * G
        # R includes angular integration of one named far neighbor.
        # Its radial integral is 1/2. The free internal p also contributes 1/2.
        increment/=2
        assert isinstance(increment,F)
        print('n =', n, 'lower expression as decimal', float(increment))
        total+=increment
        if n>=2:
            ratio=F(4,3)**n-1-F(1,4)*F(1,3)**n
            if n==2: ratio/=2
            extra+=increment*ratio
        gam*=b
    print("Extra angles", float(extra))
    return total,extra
a,u=evaluate(endpoint,F(2),F('.586'))
b,v=evaluate(center,F(13,6),F(2,3))
print('Component increments', float(a),float(b),float(a+b))
assert a>F(5069,10**8) and b>F(5615,10**8)
assert a+b>F(10684,10**8)
assert F('.0072697')+F(10684,10**8)==F('.00737654')
assert F('.656894')-F('.00737654')==F('.64951746')
assert F('.0072697')+F(10684+601+10,10**8)==F('.00738265')
assert F('.656894')-F('.00738265')==F('.64951135')
assert F('.00738265')-F('.0073627')==F('.00001995')

print('Whole-edge and joint increments',float(a+b+u+v),float(a+b+u+v+F(611,10**8)))
assert u+v>F(1186,10**8)
assert a+b+u+v>F(11870,10**8)
assert F('.0072697')+F(11870,10**8)==F('.00738840')
assert F('.656894')-F('.00738840')==F('.64950560')
assert F('.0072697')+F(11870+601+10,10**8)==F('.00739451')
assert F('.656894')-F('.00739451')==F('.64949949')
assert a+b+u+v>F(118709,10**9)
