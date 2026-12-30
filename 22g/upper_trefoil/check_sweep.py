#!/usr/bin/env python3
"""Rational secant and square-completion checks for NESTED.md, section 2."""
from fractions import Fraction as F


def lower_cos(x):
    return 1 - x**2/2 + x**4/24 - x**6/720


def bounds(t):
    knots = (F(9, 10), F(1), F(11, 10), t/2)
    if not (knots[-2] < knots[-1] < F(3, 2) and 4*lower_cos(knots[0]) > t):
        raise ValueError("invalid angular cutoff")
    result = []
    for a, b in zip(knots, knots[1:]):
        m = 2 + 6*(lower_cos(b)-lower_cos(a))/(b-a)
        c = 6*lower_cos(a) + (2-m)*a - 2 - t
        if not m < 0:
            raise ValueError("wrong sign for quadratic term")
        result.append(c + m*t/2 + t/(2*m))
    return result


def main():
    good = bounds(F(7, 3))
    if any(1000*x <= k for x, k in zip(good, (23, 10, 19))):
        raise ValueError("insufficient sweep margin")
    print("PASS  annular sweep at 7/3, rational margins", *(str(x) for x in good))
    if min(bounds(F(12, 5))) > 0:
        raise ValueError("negative control unexpectedly certified")
    print("REJECT  same three secants at 12/5 (insufficient margin)")


if __name__ == "__main__":
    main()
