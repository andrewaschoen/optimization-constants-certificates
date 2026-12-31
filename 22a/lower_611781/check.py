"""Exact scalar checks for the 6.11781 lower bound. Python 3.10+."""
from fractions import Fraction as F
from math import factorial


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def pi_bounds():
    # Machin's formula with alternating remainder bounds.
    def partial(n, m):
        return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(m))
    lower = 16*partial(5, 10) - 4*partial(239, 9)
    upper = 16*partial(5, 9) - 4*partial(239, 10)
    check(F('3.14159265') < lower < upper < F('3.141593'), 'pi')
    return F('3.14159265'), F('3.141593')


pi_lo, pi_hi = pi_bounds()
lo, switch, hi = map(F, ('3.88', '4.1', '5.5'))
a, B, speed, angle, T = map(F, ('1.70', '2.61', '.636', '1.43', '.021'))
z, P, vol = map(F, ('.015', '1.143909', '.9298'))
check(speed*pi_hi < 2, 'speed')
check(2 < (F('.025')*lo**3)**2, 'ellipsoid fraction')
check(1 + pi_hi**2/24 < F('1.412') < (B-F('2.24'))*lo, 'tail separation')
check(F(1, 2)-F(1, 16*24) > 1/angle**2, 'cosine on [-1/4,1/4]')
check(1/(4*angle)**2 > T, 'longitude cutoff')
check(angle*(6*a**3 + hi*B**4/speed) < 200*pi_lo, 'sublevel volume')
check(T < F('.145')**2 and T*(F('.975')-80*T*F('.145')) > z, 'layer integral')
check(3*P/(4*lo**2) < F('.057'), 'first additive cap')
check(3*P/(4*4**2) < F('.054'), 'second additive cap')


def multiplier(r):
    return 3*P/(4*r**2*(1-z)*(1-vol/r**3))


check(multiplier(switch) < F('.05253') < F('.054'), 'second multiplicative cap')
check(multiplier(F('4.04')) > F('.054'), 'unsafe earlier switch')
drop = min(F('.022'), F('.167')-F('.142')) - F('.00022') - F('.057')*F('.15470')
check(drop > F('.0129'), 'continuation')
check(F(16, 9)*lo*F('.0129') > F('.088'), 'tail credit')
check(8*T/(3*F('.975')*(1-z)) < F('.059'), 'tail charge')

A = F('6.11781')
r0 = F('3.857')
check((3*A/4)**4*29**3 < r0**12, 'through 29')
check((3*A/4)**4*30**3 > lo**12, 'from 30')
m, b, t, d, e0, eta = map(F, ('1.635843697', '.076970327', '1.018564514',
                              '1.28960161', '1.13813712', '.091067'))
Q1, Q2, I0 = map(F, ('1.02142', '1.026101', '15.56035'))
check(F('1.14580161') + F('.1438') == d, 'separate chord term')
x = 4*eta*r0**2
D = d - F('.0052')
check(e0 < (d-D)*sum(x**j/factorial(j) for j in range(14)), 'exponential')
check(b+2*t/r0 < 4*(d+I0-e0)/r0**3, 'first derivative')
check(2*t < 12*(d+I0-e0)/r0**2, 'decreasing derivative bound')


def value(y, row, q):
    # Direct normalized budget and derivative, before the radius range test.
    v = m + b*y + t*y**2 - D*y**4
    slope = b + 2*t*y - 4*D*y**3
    if row == 0:
        return v-I0*y**4, slope-4*I0*y**3
    if row < 3:
        return (v-q*y**2-F('14.657')*y**7-z*I0*y**4,
                slope-2*q*y-7*F('14.657')*y**6-4*z*I0*y**3)
    h = vol*y**3
    return (v-Q2/q*y**2*(1+h+h*h),
            slope-Q2/q*y*(2+5*h+8*h*h))


# The table uses tangent lines at the indicated rational points. The first
# row is evaluated only at r0, after the monotonicity test above.
rows = [(1/r0, None, 1/r0, 1/r0),
        (F(1, 4), Q1, F(1, 4), 1/lo),
        (1/switch, Q2, 1/switch, F(1, 4)),
        (F('.2205'), 1-z, 1/hi, 1/switch),
        (1/hi, F(1), F(0), 1/hi)]
U = F('1.648154')
limits = [U, F("1.648085"), F("1.648045"), F("1.648146"), F("1.647995")]
for i, (center, coeff, left, right) in enumerate(rows):
    check(left <= center <= right, 'center in interval')
    v, slope = value(center, i, coeff)
    if 0 < i < 3:
        check(t < coeff, 'additive concavity')
    if i >= 3:
        check(t < Q2/coeff, 'multiplicative concavity')
    bound = max(v+slope*(y-center) for y in (left, right))
    check(bound < limits[i] <= U, 'upper bound on row %d' % i)
    print('row', i, 'upper, rounded up in units of 1e-9:', (bound*10**9).__ceil__())
W = F('1.64816')
check(A**4 * W**3 < F(4, 3)**4 * (4*pi_lo)**3, 'crossing lower bound')
check(W-U == F('.000006'), 'margin')
print('PASS')
