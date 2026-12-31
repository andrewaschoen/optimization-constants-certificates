#!/usr/bin/env python3
"""
Independent 30-digit outward-rounded Decimal interval certificate pushing the
Disjoint-fold Mobius folded ribbonlength lower bound from 3.307 to
L >= 3.3083 by combining the MOBIUS_PUSH.md coupled chord-deficit 3D cover
(with exact vertical range A = (S+D)*E_P/4) and radial-oblique.md §3 /
oblique-cost.md (1) (audited in oblique-cost-audit.md).
"""
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING

PREC = 30

def _fl(fn):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        return fn()

def _ce(fn):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        return fn()

class DI:
    __slots__ = ("l", "u")
    def __init__(self, l, u=None):
        if u is None:
            u = l
        self.l = l if isinstance(l, Decimal) else Decimal(str(l))
        self.u = u if isinstance(u, Decimal) else Decimal(str(u))
        if self.l > self.u:
            raise ValueError(f"Inverted interval [{self.l}, {self.u}]")
    def __add__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        return DI(_fl(lambda: self.l + o.l), _ce(lambda: self.u + o.u))
    __radd__ = __add__
    def __sub__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        return DI(_fl(lambda: self.l - o.u), _ce(lambda: self.u - o.l))
    def __rsub__(self, o):
        return DI(o) - self
    def __mul__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        lo = [_fl(lambda: self.l*o.l), _fl(lambda: self.l*o.u), _fl(lambda: self.u*o.l), _fl(lambda: self.u*o.u)]
        hi = [_ce(lambda: self.l*o.l), _ce(lambda: self.l*o.u), _ce(lambda: self.u*o.l), _ce(lambda: self.u*o.u)]
        return DI(min(lo), max(hi))
    __rmul__ = __mul__
    def __truediv__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        if o.l <= 0:
            raise ValueError(f"Division by non-positive interval {o}")
        lo = [_fl(lambda: self.l/o.l), _fl(lambda: self.l/o.u), _fl(lambda: self.u/o.l), _fl(lambda: self.u/o.u)]
        hi = [_ce(lambda: self.l/o.l), _ce(lambda: self.l/o.u), _ce(lambda: self.u/o.l), _ce(lambda: self.u/o.u)]
        return DI(min(lo), max(hi))
    def __rtruediv__(self, o):
        return DI(o) / self
    def sq(self):
        if self.l >= 0:
            return DI(_fl(lambda: self.l*self.l), _ce(lambda: self.u*self.u))
        if self.u <= 0:
            return DI(_fl(lambda: self.u*self.u), _ce(lambda: self.l*self.l))
        m = max(-self.l, self.u)
        return DI(Decimal(0), _ce(lambda: m*m))
    def sqrt(self):
        if self.l < 0:
            raise ValueError(f"sqrt of negative {self}")
        return DI(_fl(lambda: self.l.sqrt()), _ce(lambda: self.u.sqrt()))
    def pos(self):
        return DI(max(self.l, Decimal(0)), max(self.u, Decimal(0)))

def dmax(a: DI, b: DI) -> DI:
    return DI(max(a.l, b.l), max(a.u, b.u))

def dmin(a: DI, b: DI) -> DI:
    return DI(min(a.l, b.l), min(a.u, b.u))

def atan_di(x: DI, n_terms: int = 20) -> DI:
    xp, x2, acc = x, x.sq(), DI(0)
    for k in range(n_terms):
        t = xp / (2 * k + 1)
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    rem = xp / (2 * n_terms + 1)
    return DI(_fl(lambda: acc.l - rem.u), _ce(lambda: acc.u + rem.u))

def sin_di(x: DI, n_terms: int = 12) -> DI:
    xp, x2, fact, acc = x, x.sq(), 1, DI(0)
    for k in range(n_terms):
        if k > 0:
            fact *= (2 * k) * (2 * k + 1)
        t = xp / fact
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    fact *= (2 * n_terms) * (2 * n_terms + 1)
    rem = xp / fact
    return DI(_fl(lambda: acc.l - rem.u), _ce(lambda: acc.u + rem.u))

PI_DI = 16 * atan_di(DI(1) / 5, 22) - 4 * atan_di(DI(1) / 239, 10)
LOW = DI("3.27")
TARGET = DI("3.3083")
GAP = DI("0.0358")
COMP = DI("0.22")
WIDTH = DI("0.1576")
P_TEST = DI("0.1764")
Q_TEST = DI("0.3064")

def local_clearance(m: DI, R: DI, A: DI, t: DI) -> bool:
    first = m / R
    switch = DI(1) - t / R
    if first.u >= Decimal("0.55") or switch.l <= Decimal("0.95"):
        return False
    knots = (DI("0.55"), DI("0.65"), DI("0.75"), DI("0.85"), DI("0.95"))
    pts = [(R - m, first.sq())]
    for tau in knots:
        pts.append((R * (DI(1) - tau), tau.sq() - (tau * R - m).sq()))
    sw_lo = switch.sq() - (R - t - m).sq()
    pts.append((t, sw_lo))
    mixed = (A * t).sqrt()
    for (hl, ll), (hr, lr) in zip(pts, pts[1:]):
        tang = (hl + hr - t).sqrt()
        for h, lo in ((hl, ll), (hr, lr)):
            q = 2 * h - t
            up = A + t * q + mixed * (tang + q / tang)
            if lo.l <= up.u:
                return False
    return sw_lo.l > (A.sqrt() + t).sq().u and (DI(1) - (R - m).sq()).l > A.u

def check_box(L: DI, z: DI, lam: DI) -> bool:
    DL = (L + DI(1) / L) / 2
    D = DL - z
    gmax = (L - DI(1) / L) / 2 + z
    Rmax = (DI(1) + gmax.sq()).sqrt()
    tmax = (2 * L * z) / (Rmax + D)
    t = lam * tmax
    R = D + t
    g = (R.sq() - DI(1)).sqrt()
    ep = (DI(1) - lam) * tmax * (Rmax + R) / (gmax + g)
    S = D + ep
    # Exact vertical range bound: (S^2 - D^2)/4 = (S+D)*ep/4 <= S*ep/2
    A = (S + D) * ep / 4
    W = dmin(((S + R) * (ep + t) / 2).sqrt(),
             A.sqrt() + ((R + D) * t / 4).sqrt())
    s = L - DI(2)
    gam = DI(1) / (R + g)
    c = gam - 2 * t
    if not (D.l > g.u and g.l > s.u and c.l > 0 and (c * g).u < 1):
        return False
    kap = (s - c).pos() / (DI(1) + s.sq()).sqrt()
    k2 = kap.sq()
    if (2 * k2).u >= 1:
        return False
    rho1 = (k2 + (k2.sq() + DI(1) - k2).sqrt()) / (DI(1) - k2)
    rho2 = DI(1) / (2 * (DI(1) - 2 * k2))
    rho = dmax(rho1, rho2)
    V = rho * ep + DI("0.0001")
    m = (D - V) / 2
    if m.l <= 0 or (((D + V) / 2).sq() + A).u >= 1:
        return False
    b0 = DI(1) - COMP.sq()
    K = dmax(R / b0.sqrt(), (g + s) / (DI(1) - c.sq() + 2 * c * s).sqrt())
    if (K * W).u >= m.l:
        return False
    if (kap / (DI(1) - k2).sqrt()).u >= K.l:
        return False
    a = m / (g + s)
    if (a * gam).l <= t.u or (t / a).u >= COMP.l:
        return False
    s0 = DI(((a * R - t) / (g + s)).l)
    drift = (s - gam).pos()
    if s0.l <= 0 or (b0 * s0).l <= (drift * t).u:
        return False
    if (b0 * s0.sq()).l <= (2 * drift * s0 * t + t.sq()).u:
        return False
    return local_clearance(m, R, A, t)

def check_oblique_floor(target_val: DI, width_val: DI):
    D_star = DI(((target_val + DI(1) / target_val) / 2 - GAP).u)
    assert D_star.l > DI(2).sqrt().u
    P_star = (D_star.sq() - DI(1)).sqrt()
    q_enc = target_val - 2 * P_star
    assert 0 < q_enc.l and q_enc.u < P_star.l
    R2 = D_star.sq().sq() / (4 * D_star.sq() - DI(1) - q_enc.sq())
    Renc = R2.sqrt()
    assert (D_star / 2).u < Renc.l and Renc.u < 1
    u = DI(1) - width_val
    assert (Renc - u).u < (DI(1) - R2).sqrt().l
    assert (u * D_star.sq() / (D_star.sq() + u.sq() - DI(1))).l > Renc.u

    T_wall = DI(3) + DI(3).sqrt() / 2 + 2 * width_val
    two_wall = dmin(
        dmin(width_val + (DI(1) - ((DI(1) + width_val) / 2).sq()).sqrt(),
             (DI(1) + 3 * width_val) / 4 + (DI(1) - ((DI(3) + width_val) / 4).sq()).sqrt()),
        DI(1),
    )
    assert (DI(2) + (DI(1) + 4 * (DI(1) - R2)).sqrt() + two_wall).l > T_wall.u
    b = DI(1) + width_val / 2
    # Check oblique-cost.md hypothesis: T/b in (3 + sqrt(5)/3, 4)
    tb = T_wall / b
    assert tb.l > (DI(3) + DI(5).sqrt() / 3).u and tb.u < Decimal(4)
    # radial-oblique.md §3 / oblique-cost.md §3 separated bound:
    floor = T_wall * (PI_DI / 4) + DI(2) * (
        b * (sin_di(P_TEST) + sin_di(Q_TEST))
        - (DI(4) * b + T_wall) / 8 * P_TEST
        - (DI(3) * T_wall - DI(4) * b) / 8 * Q_TEST
    )
    return D_star, Renc, T_wall, b, tb, floor

def cover_3d(box_limit=80000):
    root = (DI(LOW.l, TARGET.u), DI(Decimal(0), GAP.u), DI(Decimal(0), Decimal(1)))
    widths = [x.u - x.l for x in root]
    stack = [(root, 0)]
    nodes = leaves = maxd = 0
    while stack:
        box, d = stack.pop()
        nodes += 1
        maxd = max(maxd, d)
        if nodes > box_limit:
            return None
        if check_box(*box):
            leaves += 1
            continue
        axis = max(range(3), key=lambda j: (box[j].u - box[j].l) / widths[j])
        iv = box[axis]
        mid = (iv.l + iv.u) / 2
        if mid <= iv.l or mid >= iv.u:
            return None
        b1 = list(box); b1[axis] = DI(iv.l, mid)
        b2 = list(box); b2[axis] = DI(mid, iv.u)
        stack.append((tuple(b2), d + 1))
        stack.append((tuple(b1), d + 1))
    assert nodes == 2 * leaves - 1
    return nodes, leaves, maxd

def main():
    D_star, Renc, T_wall, b, tb, floor = check_oblique_floor(TARGET, WIDTH)
    assert floor.l > TARGET.u, f"floor {floor.l} <= {TARGET.u}"
    print(f"PASS  oblique length_floor >= {floor.l} > {TARGET.u}")
    print(f"PASS  D_* <= {D_star.u}, R_enc <= {Renc.u}, v >= {WIDTH.l}, T/b in [{tb.l:.6f}, {tb.u:.6f}]")

    # Negative controls:
    # 1. Oversized z=0.040 must fail check_box
    assert not check_box(TARGET, DI("0.040"), DI("0"))
    # 2. Truncated cover must fail
    assert cover_3d(box_limit=5) is None
    # 3. The floor computed here for 3.3083 cannot certify 3.310.
    _, _, _, _, _, bad_floor = check_oblique_floor(DI("3.3083"), WIDTH)
    assert bad_floor.u < Decimal("3.310")
    print("REJECT  negative controls (z=0.040, truncated cover, over-claimed 3.310)")

    res = cover_3d()
    assert res is not None, "3D cover failed!"
    print(f"PASS  independent 30-digit Decimal 3D cover for [3.27, 3.3083]: {res[0]} nodes, {res[1]} leaves, max depth {res[2]}")

if __name__ == "__main__":
    main()
