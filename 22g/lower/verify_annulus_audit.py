"""Supplemental decimal spot checks and cutoff comparisons."""
import math
import sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING

import fixed

from verify_mobius_independent import DI, PI_DI, atan_di, sin_di

Q = fixed.Q


def audit_fixed_py():
    # Check PI enclosure
    assert Decimal(fixed.PI.l) / Q < PI_DI.l < PI_DI.u < Decimal(fixed.PI.u) / Q
    # Check sin, cos, defect on 150 grid points in [0, 1.571]
    for k in range(151):
        z = (1571 * (Q // 1000) * k) // 150
        s_iv, c_iv = fixed.at(z)
        x = z / Q
        s_ref = math.sin(x)
        c_ref = math.cos(x)
        # Allow 1e-15 float comparison slack only for ref; check exact containment via float + margin
        assert s_iv.l / Q <= s_ref + 1e-15 and s_ref - 1e-15 <= s_iv.u / Q
        assert c_iv.l / Q <= c_ref + 1e-15 and c_ref - 1e-15 <= c_iv.u / Q
        assert s_iv.l <= s_iv.u and c_iv.l <= c_iv.u
    # Check root on boundary integers
    for v in (0, 1, 2, 3, Q - 1, Q, Q + 1, 2 * Q, 10 * Q):
        r = fixed.root(fixed.point(v))
        assert r.l * r.l <= v * Q <= r.u * r.u
    # Check atanh on 50 points in [0, 0.5]
    for k in range(51):
        z = (Q // 2 * k) // 50
        a_iv = fixed.atanh_at(z)
        ref = math.atanh(z / Q)
        assert a_iv.l / Q <= ref + 1e-15 and ref - 1e-15 <= a_iv.u / Q
    print("PASS  fixed.py outward-rounding audit (PI, sin/cos 151 pts, root, atanh 51 pts)")


def audit_annulus_scalars():
    c = (2 * DI(3).sqrt()) / PI_DI
    assert c.l > Decimal("1.10265")
    T = DI("3.316")
    # Closed winding bound L >= sqrt(3)*|m| with m even => |m| >= 2 => L >= 2*sqrt(3) > 3.316
    assert (2 * DI(3).sqrt()).l > T.u
    # Open-span debit F = max (c*q - tan(q)) achieved at tan(chi) = sqrt(c - 1)
    t_chi = (c - DI(1)).sqrt()
    chi = atan_di(t_chi, 20)
    F_iv = c * chi - t_chi
    assert F_iv.u < Decimal("0.0215")
    assert F_iv.l > Decimal("0.0210")
    osc_hi = (T + 2 * F_iv) / c
    assert osc_hi.u < Decimal("3.048")
    print(f"PASS  ANNULUS.md scalars: c in [{c.l:.7f}, {c.u:.7f}], "
          f"F in [{F_iv.l:.7f}, {F_iv.u:.7f}] < 0.0215, osc <= {osc_hi.u:.7f} < 3.048")


if __name__ == '__main__':
    audit_fixed_py()
    audit_annulus_scalars()
