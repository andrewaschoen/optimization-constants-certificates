#!/usr/bin/env python3
"""Exact integer intervals for the 3.3088 Möbius bound.
For the hypotheses and proofs of each test see est/MOBIUS.md.
The integer comparison, independent of printed floating summaries, decides the bound.
"""
import math

Q = 10**18

def isqrt_lo(x: int) -> int:
    if x < 0: raise ValueError("sqrt of negative")
    return math.isqrt(x)

def isqrt_hi(x: int) -> int:
    if x < 0: raise ValueError("sqrt of negative")
    r = math.isqrt(x)
    return r if r * r == x else r + 1

class II:
    __slots__ = ("l", "u")
    def __init__(self, l: int, u: int = None):
        if u is None: u = l
        if l > u: raise ValueError(f"bad II [{l}, {u}]")
        self.l = l
        self.u = u
    @staticmethod
    def from_str(s: str):
        if "." not in s:
            v = int(s) * Q
            return II(v, v)
        neg = s.startswith("-")
        if neg: s = s[1:]
        ip, fp = s.split(".")
        assert len(fp) <= 18
        v = int(ip) * Q + int(fp) * (10**(18 - len(fp)))
        if neg: v = -v
        return II(v, v)
    @staticmethod
    def from_int(n: int):
        return II(n * Q, n * Q)
    def __add__(self, o):
        return II(self.l + o.l, self.u + o.u)
    def __sub__(self, o):
        return II(self.l - o.u, self.u - o.l)
    def __mul__(self, o):
        ps = (self.l*o.l, self.l*o.u, self.u*o.l, self.u*o.u)
        lo = min(ps) // Q
        hi = (max(ps) + Q - 1) // Q
        return II(lo, hi)
    def __truediv__(self, o):
        if o.l <= 0: raise ValueError("div by <= 0")
        qs_lo = (self.l*Q // o.l, self.l*Q // o.u, self.u*Q // o.l, self.u*Q // o.u)
        qs_hi = ((self.l*Q + o.l - 1) // o.l, (self.l*Q + o.u - 1) // o.u,
                 (self.u*Q + o.l - 1) // o.l, (self.u*Q + o.u - 1) // o.u)
        return II(min(qs_lo), max(qs_hi))
    def sq(self):
        if self.l >= 0:
            return II((self.l*self.l)//Q, (self.u*self.u + Q - 1)//Q)
        if self.u <= 0:
            return II((self.u*self.u)//Q, (self.l*self.l + Q - 1)//Q)
        m = max(-self.l, self.u)
        return II(0, (m*m + Q - 1)//Q)
    def sqrt(self):
        if self.l < 0: raise ValueError("sqrt of neg")
        return II(isqrt_lo(self.l * Q), isqrt_hi(self.u * Q))
    def pos(self):
        return II(max(0, self.l), max(0, self.u))

def imax(a: II, b: II) -> II: return II(max(a.l, b.l), max(a.u, b.u))
def imin(a: II, b: II) -> II: return II(min(a.l, b.l), min(a.u, b.u))

ZERO = II.from_int(0)
ONE = II.from_int(1)
TWO = II.from_int(2)
THREE = II.from_int(3)
FOUR = II.from_int(4)
EIGHT = II.from_int(8)

def atan_ii(x: II, terms: int = 16) -> II:
    xp = x
    x2 = x.sq()
    acc = ZERO
    for k in range(terms):
        t = xp / II.from_int(2*k + 1)
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    rem = xp / II.from_int(2*terms + 1)
    return II(acc.l - rem.u, acc.u + rem.u)

def sin_ii(x: II, terms: int = 10) -> II:
    xp = x
    x2 = x.sq()
    fact = 1
    acc = ZERO
    for k in range(terms):
        if k > 0: fact *= (2*k)*(2*k+1)
        t = xp / II.from_int(fact)
        acc = acc + t if k % 2 == 0 else acc - t
        xp = xp * x2
    fact *= (2*terms)*(2*terms+1)
    rem = xp / II.from_int(fact)
    return II(acc.l - rem.u, acc.u + rem.u)

PI = II.from_int(16) * atan_ii(ONE / II.from_int(5), 18) - FOUR * atan_ii(ONE / II.from_int(239), 8)
LOW = II.from_str("3.27")
COMP = II.from_str("0.22")
P_TEST = II.from_str("0.17642")
Q_TEST = II.from_str("0.30637")
EPS_V = II.from_str("0.000001")

def local_clearance_exact(m: II, D: II, R: II, S: II, V: II, A: II, t: II) -> bool:
    """
    Certify on the ENTIRE interval tau in [m/R, 1] by adaptive 1D interval bisection:
      For p = (x, y) in conv(P) subset E with m <= x <= C_x(tau) <= min(tau*R, D):
        q(x) = (C_x - x)^2 + A*(1 - (2x - D)^2/S^2) is strictly convex in x (coeff D^2/S^2 > 0),
        so q(x) <= max(q(m), q(C_x)) <= max(dx^2 + A*(1 - V^2/S^2), A).
      Hence |C(tau) - p|^2 <= max(dx^2 + A_m, A) + 2*sqrt(A)*Y_C(tau) + Y_C(tau)^2 < tau^2,
      and for C(tau') with tau' >= tau: tau^2 - dx^2 > 2*h*e - e^2.
    """
    t0 = (m / R).l
    if t0 >= Q:
        return False
    sqrtA = A.sqrt()
    A_m = A * (ONE - V.sq() / S.sq()) if R.u <= S.l else A
    D2 = D.sq()
    R2 = R.sq()
    coef_yc = (R + D) * t / (FOUR * D2)
    n_init = 12
    step = (Q - t0 + n_init - 1) // n_init
    stack = []
    for k in range(n_init):
        a = t0 + k * step
        b = min(Q, a + step)
        if a < b:
            stack.append((a, b, 0))
    while stack:
        a, b, dep = stack.pop()
        tau = II(a, b)
        h = (ONE - tau) * R
        e = imin(h, t)
        term2_sq = (e * (TWO * h - e)).pos()
        cx_hi = imin(tau * R, D)
        dx = (cx_hi - m).pos()
        dx2 = dx.sq()
        tau2 = tau.sq()
        ok = False
        if (tau2 - dx2).l > term2_sq.u:
            two_tau_m1 = TWO * tau - ONE
            if (two_tau_m1 * R2).u <= D2.l and ((ONE - TWO * tau) * R2).u <= D2.l:
                val = (D2 - (two_tau_m1 * R).sq()).pos()
                yc = imin(h, (coef_yc * val).sqrt())
            else:
                yc = h
            q_max = imax(dx2 + A_m, A)
            term1_sq = q_max + TWO * sqrtA * yc + yc.sq()
            if tau2.l > term1_sq.u:
                ok = True
        if ok:
            continue
        if dep >= 10 or b - a <= 1:
            return False
        mid = (a + b) // 2
        stack.append((mid, b, dep + 1))
        stack.append((a, mid, dep + 1))
    return True

def check_box(L: II, z: II, lam: II) -> bool:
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
    W = imin(((S + R) * (ep + t) / TWO).sqrt(),
             A.sqrt() + ((R + D) * t / FOUR).sqrt())
    s = L - TWO
    gam = ONE / (R + g)
    c = gam - TWO * t
    if not (D.l > g.u and g.l > s.u and c.l > 0 and (c * g).u < Q):
        return False
    kap = (s - c).pos() / (ONE + s.sq()).sqrt()
    k2 = kap.sq()
    # Use the balanced multiplier exactly when the full box permits it.

    THREE_EIGHTHS = II.from_int(3) / EIGHT
    if k2.l >= THREE_EIGHTHS.u:
        rt = (ONE + EIGHT * k2).sqrt()
        if rt.u >= THREE.l:
            return False
        rho = rt / (THREE - rt)
    else:
        if (TWO * k2).u >= Q:
            return False
        rho1 = (k2 + (k2.sq() + ONE - k2).sqrt()) / (ONE - k2)
        rho2 = ONE / (TWO * (ONE - TWO * k2))
        rho = imax(rho1, rho2)
    V = rho * ep + EPS_V
    m = (D - V) / TWO
    if m.l <= 0:
        return False
    # Exact 3-segment triangle-inequality piece diameter: d_piece = (S^2 + D*V) / (2*S) < 1
    d_piece = (S.sq() + D * V) / (TWO * S)
    if d_piece.u >= Q:
        return False
    b0 = ONE - COMP.sq()
    K = imax(R / b0.sqrt(), (g + s) / (ONE - c.sq() + TWO * c * s).sqrt())
    if (K * W).u >= m.l:
        return False
    if (kap / (ONE - k2).sqrt()).u >= K.l:
        return False
    a = m / (g + s)
    if (a * gam).l <= t.u or (t / a).u >= COMP.l:
        return False
    s0_val = ((a * R - t) / (g + s)).l
    s0 = II(s0_val, s0_val)
    drift = (s - gam).pos()
    if s0.l <= 0 or (b0 * s0).l <= (drift * t).u:
        return False
    if (b0 * s0.sq()).l <= (TWO * drift * s0 * t + t.sq()).u:
        return False
    return local_clearance_exact(m, D, R, S, V, A, t)

def check_oblique(target_str: str, gap_str: str, width_str: str):
    target = II.from_str(target_str)
    gap = II.from_str(gap_str)
    width = II.from_str(width_str)
    dstar_u = ((target + ONE / target) / TWO - gap).u
    D_star = II(dstar_u, dstar_u)
    assert D_star.l > TWO.sqrt().u
    P_star = (D_star.sq() - ONE).sqrt()
    q_enc = target - TWO * P_star
    assert 0 < q_enc.l and q_enc.u < P_star.l
    R2 = D_star.sq().sq() / (FOUR * D_star.sq() - ONE - q_enc.sq())
    Renc = R2.sqrt()
    assert (D_star / TWO).u < Renc.l and Renc.u < Q
    u = ONE - width
    assert (Renc - u).u < (ONE - R2).sqrt().l
    assert (u * D_star.sq() / (D_star.sq() + u.sq() - ONE)).l > Renc.u
    T_wall = THREE + THREE.sqrt() / TWO + TWO * width
    two_wall = imin(
        imin(width + (ONE - ((ONE + width) / TWO).sq()).sqrt(),
             (ONE + THREE * width) / FOUR + (ONE - ((THREE + width) / FOUR).sq()).sqrt()),
        ONE
    )
    assert (TWO + (ONE + FOUR * (ONE - R2)).sqrt() + two_wall).l > T_wall.u
    b = ONE + width / TWO
    tb = T_wall / b
    assert tb.l > (THREE + II.from_int(5).sqrt() / THREE).u and tb.u < FOUR.l
    floor = T_wall * (PI / FOUR) + TWO * (
        b * (sin_ii(P_TEST) + sin_ii(Q_TEST))
        - (FOUR * b + T_wall) / EIGHT * P_TEST
        - (THREE * T_wall - FOUR * b) / EIGHT * Q_TEST
    )
    return D_star, Renc, floor

def cover_3d(target_str: str, gap_str: str, box_limit=120000):
    target = II.from_str(target_str)
    gap = II.from_str(gap_str)
    root = (II(LOW.l, target.u), II(0, gap.u), II(0, Q))
    widths = [x.u - x.l for x in root]
    stack = [(root, 0)]
    nodes = leaves = maxd = 0
    while stack:
        box, d = stack.pop()
        nodes += 1
        if d > maxd: maxd = d
        if nodes > box_limit: return None
        if check_box(*box):
            leaves += 1
            continue
        axis = max(range(3), key=lambda j: (box[j].u - box[j].l) / widths[j])
        iv = box[axis]
        mid = (iv.l + iv.u) // 2
        if mid <= iv.l or mid >= iv.u: return None
        b1 = list(box); b1[axis] = II(iv.l, mid)
        b2 = list(box); b2[axis] = II(mid, iv.u)
        stack.append((tuple(b2), d + 1))
        stack.append((tuple(b1), d + 1))
    assert nodes == 2 * leaves - 1
    return nodes, leaves, maxd

if __name__ == "__main__":
    TARGET = "3.3088"
    GAP = "0.03625"
    WIDTH = "0.15790"
    D_star, Renc, floor = check_oblique(TARGET, GAP, WIDTH)
    assert floor.l > II.from_str("3.308825").u > II.from_str(TARGET).u
    assert Renc.u < II.from_str("0.928363").l
    print(f"PASS  INT18 oblique floor >= {floor.l/Q:.15f} > {TARGET} (D_*<={D_star.u/Q:.12f}, R_enc<={Renc.u/Q:.12f})")

    # Negative controls
    assert not check_box(II.from_str(TARGET), II.from_str("0.040"), ZERO)
    print("REJECT  NC1 (z=0.040, lam=0): check_box False as expected")
    assert cover_3d(TARGET, GAP, box_limit=5) is None
    print("REJECT  NC2 (box_limit=5): cover_3d None as expected")
    try:
        _, _, bad_fl = check_oblique("3.3100", GAP, WIDTH)
    except AssertionError:
        print("REJECT  NC3 (target=3.3100): failed intermediate oblique assertion as expected")
    else:
        assert bad_fl.u < II.from_str("3.3100").l
        print("REJECT  NC3 (target=3.3100): insufficient floor")

    res = cover_3d(TARGET, GAP)
    assert res == (3989, 1995, 44), res
    print(f"PASS  INT18 3D cover [3.27, {TARGET}] x [0, {GAP}] x [0, 1]: {res[0]} nodes, {res[1]} leaves, max depth {res[2]}")
