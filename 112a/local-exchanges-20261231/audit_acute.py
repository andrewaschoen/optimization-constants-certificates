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
    Y=U+R*(Q(3,64)*k+w/24)
    T=Q(25,16)*r+U/2
    p=7+2*n
    factor=105*root(r)/32
    if n==2:
        factor*=Q(27,128)*r
    cost=k/12+p*w/(15*(p+1))   # p is twice the gamma shape
    return r*J*factor*(1/(root(Y**p)+Q(1,10**12))-cost/root(T**p))
total=sum(verify(kind,n) for kind in (True,False) for n in (1,2))
print('Independent acute increment, units 10^-12 rounded down',int(total*10**12))
assert total>Q('.00001358')
