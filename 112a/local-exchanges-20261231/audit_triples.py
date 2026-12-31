"""Independent exact calculation for the triple exit estimate.
Derive angular weights at rational length samples by Simpson's cubic identity.
Integrate over the length using an exact interpolatory rule of degree 10.
Bound square roots by integer comparisons instead of the decimal table.
"""
from fractions import Fraction as Q
from math import isqrt, factorial

PIl=Q('3.1415926')
PIh=Q('3.1415927')
L=Q('3.14159')/6       # Match the reduced angular polynomial in the notes.

def root_down(y):
    return Q(isqrt(y.numerator*10**24//y.denominator),10**12)

def simpson(left,right,f):
    return (right-left)*(f(left)+4*f((left+right)/2)+f(right))/6

def endpoint_area(a):
    # The full aperture in the signed angle s.
    negative=simpson(-L,Q(0),lambda s:
        Q('.488')*(L+s)**2*(3*L*(2*L+a/2-s)+L*(2*L-s)))
    positive=simpson(Q(0),a/2,lambda s:
        Q('.456')*(L+s)**2*3*L*(2*L+a/2-s))
    return negative+positive

def middle_area(a):
    def angles(s,left):
        x=L+s
        dwidth=4*L if left else 3*L
        freewidth=2*x if left else 2*L+s
        C=Q('.488') if left else Q('.456')
        D=Q('.476') if left else Q('.41')
        trade=simpson(Q(0),min(x,L),lambda y:D*(x*x-y*y))
        return dwidth*(freewidth*C*x*x+trade)
    return simpson(-L,Q(0),lambda s:angles(s,True))+simpson(Q(0),a/2,lambda s:angles(s,False))

# Closed rational degree-ten Newton-Cotes rule. Check all monomials first.
weights=[16067,106300,-48525,272400,-260550,427368,-260550,272400,-48525,106300,16067]
nodes=[Q(i,10) for i in range(11)]
def integrate(values):
    return sum(v*c for v,c in zip(values,weights))/598752
for j in range(11):
    assert integrate([x**j for x in nodes])==Q(1,j+1)

def contribution(angular,k,tau):
    weighted=[angular(x)*x*x*(40-16*x)/49 for x in nodes]
    mass=integrate(weighted)
    mean=integrate([v*x for v,x in zip(weighted,nodes)])/mass
    Vm=PIh+2-Q(1,12)+Q(4,3)-Q(1,30)
    Vm+=integrate([v*(2*x-x**3/12) for v,x in zip(weighted,nodes)])/mass
    w=(2+tau)*mean+tau*Q(2,3)
    Y=Vm+PIh*(k*Q(3,64)+w/24)
    T=Vm/2+PIl*Q(25,16)
    # First scale integral Gamma(9/2)/(2*z^(9/2)).
    void=105*root_down(PIl)/(32*Y**4*(root_down(Y)+Q(1,10**12)))
    tail=105*(root_down(PIh)+Q(1,10**12))/(32*T**4*root_down(T))
    total=Q(0)
    extra=Q(0)
    # Explicit reciprocal and angular-sector coefficients, including 1/2 for n=2.
    sector=[0,Q(3,8),Q(49,36),Q(233,108)]
    for n,bonus in enumerate(sector,start=1):
        b=Q(7,2)+n
        cost=(k/12+2*b*w/(15*(2*b+1)))*tail
        assert void>cost
        term=PIl*mass*(PIl/4)**(n-1)*(void-cost)/factorial(n)
        total+=term
        extra+=term*bonus
        void*=b/Y
        tail*=b/T
    print('angular mass, mean, baseline and extra in 10^-12 units (rounded down)')
    print(*(int(x*10**12) for x in (mass,mean,total,extra)))
    return total,extra

A,B=contribution(endpoint_area,Q(2),Q('.586'))
C,D=contribution(middle_area,Q(13,6),Q(2,3))
assert A>Q('0.00005069') and C>Q('0.00005615')
assert B+D>Q('.00001186')
assert A+B+C+D>Q('.00011870')
print('whole-edge increment times 10^12 rounded down',int((A+B+C+D)*10**12))
