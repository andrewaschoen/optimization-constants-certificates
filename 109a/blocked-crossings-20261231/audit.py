"""Separate rational check of the final node comparisons and constants.
Positive exponential series, beta moments and independent integer assembly.
No imports from full_check.py or any source archive. Assertions required.
"""
from fractions import Fraction as R
assert __debug__
def neg_bounds(x):
    # Reciprocal of the positive series, with geometric tail after degree 48.
    assert 0 <= x <= 9
    v = s = R(1)
    for j in range(1,49):
        v *= x/j
        s += v
    return 1/(s+v*x/(49*(1-x/50))), 1/s

def moment_check(p, rate):
    # x=R0*sqrt(y). Expand exp(L(1-y)), L=rate R0^2.
    # B(t,j+1)=(j/(t+j)) B(t,j), B(t,1)=1/t.
    R0=R(57,50)
    L=rate*R0**2
    lo,hi=neg_bounds(L)
    idx=[R(p+1),R(2*p+3,2)]
    beta=[1/x for x in idx]
    v=R(1)
    s=R(0)
    for j in range(49):
        assert beta[0]>beta[1]>0
        s += (beta[0]-beta[1])*v
        v *= L/(j+1)
        beta = [b*(j+1)/(t+j+1) for b,t in zip(beta,idx)]
    tail = v/(1-L/50) # each remaining beta difference is at most 1
    scale = R0**(2*p+3)/2
    return scale*lo*s, scale*hi*(s+tail)

# Check all five outward endpoints for the quoted weights and residual.
def qbound(p, rate):
    l,h = moment_check(p,R(rate,1000))
    return (l-R(109285924,10**18))*10**12, (h+R(511085924,10**18))*10**12
upper = qbound(4,4680)[1]
lowers = [qbound(*z)[0] for z in [(5,5548),(6,6315),(5,6424),(6,4680)]]
assert upper < 927571810
assert all(x>y for x,y in zip(lowers,[328493017,129288363,180677494,463140440]))
print('Q bounds in trillionths',-int(-upper//1),*[int(x//1) for x in lowers])
a=R(97,512)
lhs = R(97,1024)*lowers[0]+R(97**2,1024**2)*lowers[1]+R(531,50000)*lowers[2]
assert lhs-R(737,20000)*upper>14900
assert lowers[3]*100>49*upper
# Negative control: the coefficient 0.5 is NOT certified by the scalar test.
assert lowers[3]*2 < upper
assert R(205,100)*49>100
print('signed comparison, lower floor in trillionths', (lhs-R(737,20000)*upper)//1)

# Independent check of the numerical constants. Classical 333/106 < pi < 355/113.
# The lower endpoint is sharpened via arcsin(1/2) below.
def arcsin_half():
    term=val=R(1,2)
    for j in range(1,12):
        term *= R((2*j-1)**2,8*j*(2*j+1))
        val += term
    return 6*val, 6*(val+term/3) # ratios bounded by 1/4
pi_lo,pi_hi=arcsin_half()
assert R('3.14159')<pi_lo<pi_hi<R('3.14160')
slo,shi=R(173205,100000),R(86603,50000)
assert slo**2<3<shi**2
Mmin=pi_lo/6+slo/4
b=R(34873,36864)
assert Mmin-b>R(531,50000)
assert pi_hi/3+shi/2 < R(957,500)
# Integrate (l+pi/4)v-(1-pi/4)v(1-v) in the reduced form
# lv + (pi/2-1)v + (1-pi/4)v^2.
v2=(R(1,2)-pi_lo/8+9*shi/64)/3
area=R(11,384)+(pi_hi/2-1)*R(7,48)+(1-pi_lo/4)*v2
assert area/a+1-Mmin < R(767,1000)
T=R(32,25)
def low(x):
    return neg_bounds(x)[0]
assert (R(767,1000)+a/2+a*a*T/8)<R(217,250)
assert b*low(R(957,500)*T)+a/2-a*a*T/8>R(17,100)
for x in [R(4,5),T]:
    assert x*a/2*low(x*R(217,250))>R(737,20000)
assert a/2*low(R(4,5)*R(217,250))*(1-R(4,5)*R(217,250))>R(531,50000)*(R(4,5)*R(218,125)-1)
T_u=T*R(15699,36864)
hit=low(T/192)*T_u*low(T_u)/(1-low(T_u))
assert hit>R(37,50)
assert (R(577,2000)-R(577,1000)**2/6)*hit/96 > R(179,100000)
# Negative check on the tempting unqualified 0.75 factor for the displayed
# Poisson comparison (an obstruction to the scalar proof only).
assert neg_bounds(T/192)[1]*T_u*neg_bounds(T_u)[1]/(1-neg_bounds(T_u)[1]) < R(3,4)
zero=b*low(2*T*R(957,1000))*pi_lo*low(T*R(2001,10**6)*pi_hi)*R(89,125)**6/R(16*10**6)
assert zero>R(205,10**11)
print('elementary constants pass')
# Assembly in units 10^-27, expanding the product by hand.
start=644851684142758830
D0=20625000633242
U0=35149004758830
n=start*10**9 + (D0*3685+U0*179)*10**4 + D0*3685*179//10 + D0
# The product has scale 10^-28, so keep one more digit for a divisibility test.
j=start*10**10 + (D0*3685+U0*179)*10**5 + D0*3685*179 + 10*D0
assert j//10==n and j%10==0
assert n==644852508451227287543625425
print('exact lower expression, units 1e-27',n)
print('improvement, units 1e-27',n-start*10**9)
