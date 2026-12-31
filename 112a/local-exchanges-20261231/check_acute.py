"""Additional acute-angle bridge terms. Rational polynomial checks."""
from fractions import Fraction as F
from math import comb, isqrt
lo,hi=F('3.14159'),F('3.14160')
L=lo/6
q=F(5,4)
def j(i):
    return (F(40,i+3)-F(16,i+4))/49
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
    if not trade: factor*=F(9,2)*(lo/4)/2*F(3,8)
    def rootlow(x):
        return F(isqrt(x.numerator*10**20//x.denominator),10**10)
    lower=1/(Y**(3+n)*(rootlow(Y)+F(1,10**10)))-c/(T**(3+n)*rootlow(T))
    print('Middle?',middle,'New trade?',trade,'increment',float(factor*lower))
    return factor*lower
assert F('1.7724')**2<lo
assert F('.5')-(hi/6+F('.5'))**2/12>F('.41')
extra=sum(calculate(m,t) for m in (False,True) for t in (False,True))
print('Extra',float(extra))
assert extra>F(1358,10**8)
assert F('.0072697')+F(11870+1358,10**8)==F('.00740198')
assert F('.656894')-F('.00740198')==F('.64949202')
assert F('.00740198')+F(611,10**8)==F('.00740809')
assert F('.656894')-F('.00740809')==F('.64948591')
