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

def cost_factor(p):
    # Integral of the upper polynomial, accumulated by recurrence.
    a=Q(801,1000)
    h=1-a*a
    value=Q(0)
    remainder=Q(1)
    for j in range(8):
        value+=a/(p+1+2*j)
        remainder-=a
        a*=h*Q(2*j+1,2*j+2)
    assert remainder>0
    base=Q(5,72)*p/(p+1)
    assert base==Q(p)/2/(6*Q(6,5)*(p+1))
    result=Q(5,72)*p*(value+remainder/(p+17))
    assert Q(801,1000)*base < result < base
    return result

def contribution(angular,k,tau):
    weighted=[angular(x)*x*x*(40-16*x)/49 for x in nodes]
    mass=integrate(weighted)
    mean=integrate([v*x for v,x in zip(weighted,nodes)])/mass
    Vm=PIh+2-Q(1,12)+Q(4,3)-Q(1,30)
    Vm+=integrate([v*(2*x-x**3/12) for v,x in zip(weighted,nodes)])/mass
    w=(2+tau)*mean+tau*Q(2,3)
    Y=Vm+PIh*(k*Q(11,300)+w/30)
    T=Vm/2+PIl*Q(36,25)
    # First scale integral Gamma(9/2)/(2*z^(9/2)).
    void=105*root_down(PIl)/(32*Y**4*(root_down(Y)+Q(1,10**12)))
    tail=105*(root_down(PIh)+Q(1,10**12))/(32*T**4*root_down(T))
    total=Q(0)
    extra=Q(0)
    # Explicit reciprocal and angular-sector coefficients, including 1/2 for n=2.
    sector=[Q(0),Q(7,18)]+[Q(4,3)**n-1 for n in range(3,13)]
    for n,bonus in enumerate(sector,start=1):
        b=Q(7,2)+n
        cost=(k/12+w*cost_factor(2*b))*tail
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
main=A+B+C+D
assert isinstance(main,Q)
print("Main including 5 to 12, floor in 1e-12 units",int(main*10**12))

# Independent acute terms, ratio 28/27 times the original n=2 supplement.
"""Independent arithmetic via direct simplex integrals and polynomial
interpolation. Restricted to four small degree-twelve polynomials."""
from fractions import Fraction as Q
from math import isqrt

r=Q('3.14159')
R=Q('3.14160')
L=r/6

def intpoly(samples):
    total=Q(0)
    basis=[Q(1)]
    for i in range(len(samples)):
        total+=samples[0]*sum(c/(j+1) for j,c in enumerate(basis))
        samples=[b-a for a,b in zip(samples,samples[1:])]
        basis=[(12*l-i*h)/(i+1) for l,h in zip([Q(0)]+basis,basis+[Q(0)])]
    return total

def area(a,center,n):
    u=a/2
    width=lambda s:2*L+(s if center else u-s)
    def score(s):
        x=L+s
        part=L*x*x-L**3/3
        if n==1:
            return Q('.41')*a*a*width(s)*part
        inner=Q('.41')*part if center else 0
        return 3*L*(Q('.456')*x*x*width(s)+inner)
    return u*(score(0)+4*score(u/2)+score(u))/6

def root(a):
    return Q(isqrt(a.numerator*10**24//a.denominator),10**12)

def verify(center,n):
    vals=[]
    for i in range(13):
        a=Q(i,12)
        vals.append(area(a,center,n)*a*a*(40-16*a)/49)
    J=intpoly(vals)
    mean=intpoly([c*Q(i,12) for i,c in enumerate(vals)])/J
    moment=intpoly([c*Q(i,12)**3 for i,c in enumerate(vals)])/J
    k=Q(13,6) if center else Q(2)
    w=2*mean+(Q(2,3) if center else Q('.586'))*(mean+Q(2,3))
    U=R+2*mean+Q(10,3)-(Q(7,5)+moment)/12
    Y=U+R*(Q(11,300)*k+w/30)
    T=Q(36,25)*r+U/2
    p=7+2*n
    factor=105*root(r)/32
    if n==2:
        factor*=Q(7,32)*r
    cost=k/12+w*cost_factor(p)   # p is twice the gamma shape
    return r*J*factor*(1/(root(Y**p)+Q(1,10**12))-cost/root(T**p))
total=sum(verify(kind,n) for kind in (True,False) for n in (1,2))
assert isinstance(total,Q)
print("Acute terms, floor in 1e-12 units",int(total*10**12))
gain=main+total+Q(611,10**8)
assert isinstance(gain,Q)
print("Independent full increment, floor in 1e-12 units",int(gain*10**12))
assert gain>Q('0.000141674')

print("Audit floor in units of 1e-12:",int(gain*10**12))
assert (Q(4,3)*PIl+Q(866,1000))/(2*PIh*Q(36,25)) > Q(1000,801)**2-1
