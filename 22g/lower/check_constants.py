"""Exact checks for the cutoff arithmetic in ANNULUS.md ."""

from fractions import Fraction as F

from fixed import PI, Q, R, at, root


def r(x):
    return F(x)


def atan_partial(x, terms):
    return sum((-1)**k * x**(2*k + 1) / (2*k + 1) for k in range(terms))


def annulus(target, radius):
    pi_lower = F(PI.l, Q)
    pi_upper = F(PI.u, Q)
    # Machin's identity, enclosed by the alternating series.
    lower = 16 * atan_partial(F(1, 5), 14) - 4 * atan_partial(F(1, 239), 5)
    upper = 16 * atan_partial(F(1, 5), 15) - 4 * atan_partial(F(1, 239), 4)
    assert pi_lower < lower < upper < pi_upper
    sqrt3 = root(R(3))
    angular_lo = F(2 * sqrt3.l, Q) / pi_upper
    angular_hi = F(2 * sqrt3.u, Q) / pi_lower
    assert r('1.10265') < angular_lo
    assert 2 * r('1.10265') == r('2.2053')
    assert r('1.1026') < angular_lo
    assert F(target, Q) < 2 * F(sqrt3.l, Q)
    assert F(target, Q) + r('.044') < 2 * F(radius, Q) * r('1.10265')
    assert 2 * F(radius, Q) < pi_lower

    p = root(2 * sqrt3 / PI - 1)
    p_lo, p_hi = F(p.l, Q), F(p.u, Q)
    assert 0 < p_lo < p_hi < 1
    assert angular_hi * atan_partial(p_hi, 13) - p_lo < r('.0215')
    assert r('1.10265') * pi_lower / 2 - r('.043') > r('1.689')

    # The extremum is at atan(p). The series with an odd term count
    # overestimates atan on [0,1]. Lower p in the subtracted term.
    k = r('1.10265779')
    debit = angular_hi * atan_partial(p_hi, 17) - p_lo
    assert k < angular_lo and 2*k == r('2.20531558')
    assert 1+k == r('2.10265779')
    assert 2*debit < r('.04299283')
    assert 4*debit < r('.08598565')
    assert k*pi_lower/2 - r('.04299283') > r('1.689')
    assert F(target,Q) == r('3.3167') and F(radius,Q) == r('1.525')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without optimization')
    annulus(33167*Q//10000, 1525*Q//1000)
    print('PASS rational annulus constants')
