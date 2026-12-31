#!/usr/bin/env python3
"""Supplemental Decimal cross-check. The two implementations use the same geometry."""

from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING

PREC = 30
def fl(fn):
    with localcontext() as ctx:
        ctx.prec = PREC; ctx.rounding = ROUND_FLOOR
        return fn()
def ce(fn):
    with localcontext() as ctx:
        ctx.prec = PREC; ctx.rounding = ROUND_CEILING
        return fn()

class DI:
    __slots__ = ("l", "u")
    def __init__(self, l, u=None):
        if u is None: u = l
        self.l = l if isinstance(l, Decimal) else Decimal(str(l))
        self.u = u if isinstance(u, Decimal) else Decimal(str(u))
        if self.l > self.u: raise ValueError(f"bad DI [{self.l}, {self.u}]")
    def __add__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        return DI(fl(lambda: self.l + o.l), ce(lambda: self.u + o.u))
    def __sub__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        return DI(fl(lambda: self.l - o.u), ce(lambda: self.u - o.l))
    def __mul__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        lo = [fl(lambda: self.l*o.l), fl(lambda: self.l*o.u), fl(lambda: self.u*o.l), fl(lambda: self.u*o.u)]
        hi = [ce(lambda: self.l*o.l), ce(lambda: self.l*o.u), ce(lambda: self.u*o.l), ce(lambda: self.u*o.u)]
        return DI(min(lo), max(hi))
    def __truediv__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        if o.l <= 0: raise ValueError("div by <= 0")
        lo = [fl(lambda: self.l/o.l), fl(lambda: self.l/o.u), fl(lambda: self.u/o.l), fl(lambda: self.u/o.u)]
        hi = [ce(lambda: self.l/o.l), ce(lambda: self.l/o.u), ce(lambda: self.u/o.l), ce(lambda: self.u/o.u)]
        return DI(min(lo), max(hi))
    def sq(self):
        if self.l >= 0: return DI(fl(lambda: self.l*self.l), ce(lambda: self.u*self.u))
        if self.u <= 0: return DI(fl(lambda: self.u*self.u), ce(lambda: self.l*self.l))
        m = max(self.l.copy_negate(), self.u)
        return DI(Decimal(0), ce(lambda: m*m))
    def sqrt(self):
        if self.l < 0: raise ValueError("sqrt of neg")
        # Decimal.sqrt always rounds to nearest. Enlarge by a unit and check exactly.
        lo = fl(lambda: self.l.sqrt().next_minus()) if self.l else Decimal(0)
        hi = ce(lambda: self.u.sqrt().next_plus()) if self.u else Decimal(0)
        from fractions import Fraction
        assert Fraction(lo)**2 <= Fraction(self.l) <= Fraction(self.u) <= Fraction(hi)**2
        return DI(lo,hi)
    def pos(self):
        return DI(max(Decimal(0), self.l), max(Decimal(0), self.u))

def dmax(a, b): return DI(max(a.l, b.l), max(a.u, b.u))
def dmin(a, b): return DI(min(a.l, b.l), min(a.u, b.u))

def atan_di(x, n=22):
    xp, x2, acc = x, x.sq(), DI(0)
    for k in range(n):
        t = xp / DI(2*k + 1)
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    rem = xp / DI(2*n + 1)
    return DI(fl(lambda: acc.l - rem.u), ce(lambda: acc.u + rem.u))

def sin_di(x, n=12):
    xp, x2, acc, fact = x, x.sq(), DI(0), 1
    for k in range(n):
        if k > 0: fact *= (2*k)*(2*k + 1)
        t = xp / DI(fact)
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    fact *= (2*n)*(2*n + 1)
    rem = xp / DI(fact)
    return DI(fl(lambda: acc.l - rem.u), ce(lambda: acc.u + rem.u))

PI = DI(16) * atan_di(DI(1) / DI(5), 24) - DI(4) * atan_di(DI(1) / DI(239), 10)
ZERO, ONE, TWO, THREE, FOUR, EIGHT = DI(0), DI(1), DI(2), DI(3), DI(4), DI(8)
THREE_EIGHTHS = DI(3) / DI(8)
LOW = DI("3.27")
COMP = DI("0.22")
P_TEST = DI("0.17642")
Q_TEST = DI("0.30637")
EPS_V = DI("0.000001")

def local_clearance_dec(m, D, R, S, V, A, t):
    t0 = (m / R).l
    if t0 >= Decimal(1): return False
    sqrtA = A.sqrt()
    A_m = A * (ONE - V.sq() / S.sq()) if R.u <= S.l else A
    D2, R2 = D.sq(), R.sq()
    coef_yc = (R + D) * t / (FOUR * D2)
    n_init = 12
    # Adjacent intervals share the same stored boundary. Both endpoints are explicit.
    edges = [t0] + [t0 + (Decimal(1) - t0)*k/n_init for k in range(1, n_init)] + [Decimal(1)]
    assert all(a <= b for a,b in zip(edges,edges[1:]))
    stack = [(a,b,0) for a,b in zip(edges,edges[1:]) if a < b]
    while stack:
        a, b, dep = stack.pop()
        tau = DI(a, b)
        h = (ONE - tau) * R
        e = dmin(h, t)
        term2_sq = (e * (TWO * h - e)).pos()
        cx_hi = dmin(tau * R, D)
        dx = (cx_hi - m).pos()
        dx2, tau2 = dx.sq(), tau.sq()
        ok = False
        if (tau2 - dx2).l > term2_sq.u:
            two_tau_m1 = TWO * tau - ONE
            if (two_tau_m1 * R2).u <= D2.l and ((ONE - TWO * tau) * R2).u <= D2.l:
                val = (D2 - (two_tau_m1 * R).sq()).pos()
                yc = dmin(h, (coef_yc * val).sqrt())
            else:
                yc = h
            q_max = dmax(dx2 + A_m, A)
            if tau2.l > (q_max + TWO * sqrtA * yc + yc.sq()).u:
                ok = True
        if ok: continue
        if dep >= 10: return False
        mid = (a + b) / Decimal(2)
        if mid <= a or mid >= b: return False
        stack.append((mid, b, dep + 1))
        stack.append((a, mid, dep + 1))
    return True

def check_box_dec(L, z, lam):
    DL = (L + ONE / L) / TWO
    D = DL - z
    gmax = (L - ONE / L) / TWO + z
    Rmax = (ONE + gmax.sq()).sqrt()
    tmax = (TWO * L * z) / (Rmax + D)
    t = lam * tmax
    R = D + t
    g = (R.sq() - ONE).sqrt()
    ep = (ONE - lam) * tmax * (Rmax + R) / (gmax + g)
    S = D + ep
    A = (S + D) * ep / FOUR
    W = dmin(((S + R) * (ep + t) / TWO).sqrt(),
             A.sqrt() + ((R + D) * t / FOUR).sqrt())
    s = L - TWO
    gam = ONE / (R + g)
    c = gam - TWO * t
    if not (D.l > g.u and g.l > s.u and c.l > 0 and (c * g).u < 1): return False
    kap = (s - c).pos() / (ONE + s.sq()).sqrt()
    k2 = kap.sq()
    if k2.l >= THREE_EIGHTHS.u:
        rt = (ONE + EIGHT * k2).sqrt()
        if rt.u >= THREE.l: return False
        rho = rt / (THREE - rt)
    else:
        if (TWO * k2).u >= 1: return False
        rho1 = (k2 + (k2.sq() + ONE - k2).sqrt()) / (ONE - k2)
        rho2 = ONE / (TWO * (ONE - TWO * k2))
        rho = dmax(rho1, rho2)
    V = rho * ep + EPS_V
    m = (D - V) / TWO
    if m.l <= 0: return False
    if ((S.sq() + D * V) / (TWO * S)).u >= 1: return False
    b0 = ONE - COMP.sq()
    K = dmax(R / b0.sqrt(), (g + s) / (ONE - c.sq() + TWO * c * s).sqrt())
    if (K * W).u >= m.l or (kap / (ONE - k2).sqrt()).u >= K.l: return False
    a = m / (g + s)
    if (a * gam).l <= t.u or (t / a).u >= COMP.l: return False
    s0 = DI(((a * R - t) / (g + s)).l)
    drift = (s - gam).pos()
    if s0.l <= 0 or (b0 * s0).l <= (drift * t).u: return False
    if (b0 * s0.sq()).l <= (TWO * drift * s0 * t + t.sq()).u: return False
    return local_clearance_dec(m, D, R, S, V, A, t)

def check_oblique_dec(target_s, gap_s, width_s):
    target, gap, width = DI(target_s), DI(gap_s), DI(width_s)
    D_star = DI(((target + ONE / target) / TWO - gap).u)
    assert D_star.l > TWO.sqrt().u
    P_star = (D_star.sq() - ONE).sqrt()
    q_enc = target - TWO * P_star
    assert 0 < q_enc.l and q_enc.u < P_star.l
    R2 = D_star.sq().sq() / (FOUR * D_star.sq() - ONE - q_enc.sq())
    Renc = R2.sqrt()
    assert (D_star / TWO).u < Renc.l and Renc.u < 1
    u = ONE - width
    assert (Renc - u).u < (ONE - R2).sqrt().l
    assert (u * D_star.sq() / (D_star.sq() + u.sq() - ONE)).l > Renc.u
    T_wall = THREE + THREE.sqrt() / TWO + TWO * width
    two_wall = dmin(dmin(width + (ONE - ((ONE + width) / TWO).sq()).sqrt(),
                         (ONE + THREE * width) / FOUR + (ONE - ((THREE + width) / FOUR).sq()).sqrt()), ONE)
    assert (TWO + (ONE + FOUR * (ONE - R2)).sqrt() + two_wall).l > T_wall.u
    b = ONE + width / TWO
    tb = T_wall / b
    assert tb.l > (THREE + DI(5).sqrt() / THREE).u and tb.u < FOUR.l
    floor = T_wall * (PI / FOUR) + TWO * (
        b * (sin_di(P_TEST) + sin_di(Q_TEST))
        - (FOUR * b + T_wall) / EIGHT * P_TEST
        - (THREE * T_wall - FOUR * b) / EIGHT * Q_TEST
    )
    return D_star, Renc, floor

def cover_3d_dec(target_s, gap_s, box_limit=40000):
    target, gap = DI(target_s), DI(gap_s)
    root = (DI(LOW.l, target.u), DI(Decimal(0), gap.u), DI(Decimal(0), Decimal(1)))
    widths = [x.u - x.l for x in root]
    stack = [(root, 0)]
    nodes = leaves = maxd = 0
    while stack:
        box, d = stack.pop()
        nodes += 1
        if d > maxd: maxd = d
        if nodes > box_limit: return None
        if check_box_dec(*box):
            leaves += 1; continue
        axis = max(range(3), key=lambda j: (box[j].u - box[j].l) / widths[j])
        iv = box[axis]
        mid = (iv.l + iv.u) / Decimal(2)
        if mid <= iv.l or mid >= iv.u: return None
        b1 = list(box); b1[axis] = DI(iv.l, mid)
        b2 = list(box); b2[axis] = DI(mid, iv.u)
        stack.append((tuple(b2), d + 1))
        stack.append((tuple(b1), d + 1))
    assert nodes == 2 * leaves - 1
    return nodes, leaves, maxd

if __name__ == "__main__":
    TARGET, GAP, WIDTH = "3.3088", "0.03625", "0.15790"
    D_star, Renc, floor = check_oblique_dec(TARGET, GAP, WIDTH)
    assert floor.l > Decimal(TARGET)
    print(f"PASS  DEC30 oblique floor >= {floor.l:.15f} > {TARGET} (D_*<={D_star.u:.12f}, R_enc<={Renc.u:.12f})")
    res = cover_3d_dec(TARGET, GAP)
    assert res is not None
    print(f"PASS  DEC30 3D cover [3.27, {TARGET}] x [0, {GAP}] x [0, 1]: {res[0]} nodes, {res[1]} leaves, max depth {res[2]}")
