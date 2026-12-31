#!/usr/bin/env python3
"""Exact integer intervals for the 3.340 Möbius bound.
For the additional tests see est/HEIGHT.md.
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
LOW = II.from_str("3.33999")
COMP = II.from_str("0.42")
B = II.from_str("0.50")
EPS_V = II.from_str("0.000001")

def local_clearance_exact(m: II, D: II, R: II, A: II, t: II) -> bool:
    """For Q_x > B test all tau >= m/(R-B), including both endpoints."""
    t0 = (m / (R-B)).l
    if not 0 < t0 < Q:
        return False
    sqrtA = A.sqrt()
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
        dx = imin((cx_hi - m).pos(), tau * (D-m))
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
            term1_sq = dx2 + (sqrtA + yc).sq()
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

def check_box(L: II, z: II, lam: II, cap) -> bool:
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

    if not (D.l > g.u and g.l > s.u and R.l > COMP.u):
        return False
    a = g / D
    b = (D.sq() + ONE - g.sq()) / (TWO * D)
    if b.l <= COMP.u or a.u >= Q:
        return False
    q = (a*s-b).pos()
    if cap is not None:
        # h=-Q_x >=0. The test norm increases in h with p >= (h+b)/a.
        lo, hi = 0, q.u
        for _ in range(9):
            mid = (lo+hi)//2
            h = II(mid)
            y2 = ONE + ((h+b)/a).sq() - h.sq()
            if y2.l > 0 and ((D+h).sq() + (D+y2.sqrt()).sq()).l > cap.sq().u:
                hi = mid
            else:
                lo = mid
        q = II(hi)
    kap = q / (ONE + ((q+b)/a).sq()).sqrt()
    x = kap.sq()
    rt = (ONE + EIGHT * x).sqrt()
    if rt.u >= THREE.l:
        return False
    rho = rt/(THREE-rt)
    V = rho*ep + EPS_V
    m = (D-V)/TWO
    if m.l<=0 or S.u>=TWO.l: return False
    def tests(m,Y2):
        # Test the squared clearance after clearing denominators, even at W=0.
        z0 = m.sq()*(a.sq()+b.sq()) - W.sq()*R.sq()*a.sq()
        z1 = TWO*(m.sq()*b - W.sq()*R*a.sq())
        z2 = m.sq()*(ONE-a.sq()) - W.sq()*a.sq()
        def f(h): return z0+z1*h+z2*h.sq()
        for j in [COMP,B]:
            if (m.sq()*(ONE-j.sq())).l <= (W.sq()*(R-j).sq()).u: return False
        if f(ZERO-COMP).l <= 0 or f(q).l <= 0:
            return False
        if (z2.u > 0 and (FOUR*z0*z2-z1.sq()).l <= 0
                and (z1-TWO*z2*COMP).l < 0 and (z1+TWO*z2*q).u > 0):
            return False
        if (kap*W).u >= (m*(ONE-x).sqrt()).l:
            return False
        ad = m/(g+s)
        if (ad*(gam+ONE/((ONE+s.sq()).sqrt()+s))).l<=t.u or (t/ad).u>=B.l:
            return False
        if (ad*R-t).l<=0:
            return False
        loss=t*(R+q)/(ad*R-t)
        if loss.sq().u >= (ONE-B.sq()).l or ((ONE-loss.sq())*a.sq()+b.sq()-TWO*(a.sq()*loss-b).pos()*q).l<=0:
            return False
        return local_clearance_exact(m,D,R,Y2,t)
    if ((S.sq()+D*V)/(TWO*S)).u<Q and tests(m,A): return True
    if A.l<=0: return False
    c=kap/(ONE-x).sqrt()
    for k in [97,95,94,93,92,91,90,89,88,86]:
        ratio=II(k*Q//100)
        Y2=A*ratio.sq()
        if ((D-m).sq()+Y2).u>=Q: continue
        X=(D-S*(ONE-ratio.sq()).sqrt())/TWO
        if X.l<=0: continue
        norm=(X.sq()+Y2).sqrt()
        alpha=X/norm
        p=alpha-Y2.sqrt()/norm*c
        if p.l<=0: continue
        budget=S-(D.sq()+FOUR*Y2).sqrt()
        def cost(r):
            G=ONE+r*p
            coeff=ONE+c.sq()
            return ((TWO*r*p).l>=Q and (TWO*G).l>=(THREE*coeff).u
              and (EIGHT*G.sq()).l>=(THREE.sq()*coeff*(ONE+TWO*r*alpha)).u)
        for j in [15,17,19,20,22,24,26,28,30,32,35,40,45,50,60,80,100]:
            r=II(j*Q//10)
            if not cost(r): continue
            small=II((r*budget).u+EPS_V.u)
            if small.l<=0 or ((S.sq()+D*small)/(TWO*S)).u>=Q: break
            if tests((D-small)/TWO,A) and tests(m,Y2): return True
            break
    return False


def cover(start, end, cap, box_limit=50000):
    root = (II(LOW.l, TARGET.u), II(start.l, end.u), II(0, Q))
    widths = [x.u - x.l for x in root]
    stack = [(root, 0)]
    nodes = leaves = maxd = 0
    while stack:
        box, d = stack.pop()
        nodes += 1
        if d > maxd: maxd = d
        if nodes > box_limit: return None
        if check_box(*box, cap):
            leaves += 1
            continue
        axis = max((1,2), key=lambda j: (box[j].u - box[j].l) / widths[j])
        iv = box[axis]
        mid = (iv.l + iv.u) // 2
        if mid <= iv.l or mid >= iv.u or d>42: print("STUCK",[(iv.l/Q,iv.u/Q) for iv in box],flush=True); return None
        b1 = list(box); b1[axis] = II(iv.l, mid)
        b2 = list(box); b2[axis] = II(mid, iv.u)
        stack.append((tuple(b2), d + 1))
        stack.append((tuple(b1), d + 1))
    assert nodes == 2 * leaves - 1
    return nodes, leaves, maxd



C = II.from_str
TARGET = C("3.340")

def scalar(T, gap, v, cap=None):
    """From a proved diameter gap, verify the radius, widths, S floor and optional cap."""
    assert C("0.1").u <= v.l <= v.u <= C("0.2").l
    D = II(((T + ONE/T)/TWO - gap).u)
    assert D.l > TWO.sqrt().u and D.u < TWO.l
    P = (D.sq()-ONE).sqrt()
    rem = T - TWO*P
    assert 0 < rem.l and rem.u < P.l
    R2 = D.sq().sq()/(FOUR*D.sq()-ONE-rem.sq())
    R = R2.sqrt()
    assert (D/TWO).u < R.l and R.u < Q
    u = ONE-v
    assert (R-u).u < (ONE-R2).sqrt().l
    assert (u*D.sq()/(D.sq()+u.sq()-ONE)).l > R.u
    F = THREE + THREE.sqrt()/TWO + TWO*v
    j = imin(ONE, imin(v + (ONE-((ONE+v)/TWO).sq()).sqrt(),
                        (ONE+THREE*v)/FOUR + (ONE-((THREE+v)/FOUR).sq()).sqrt()))
    assert (TWO + (ONE+FOUR*(ONE-R2)).sqrt() + j).l > F.u
    assert (FOUR+TWO*v).l > F.u
    if cap is not None:
        w = ONE/FOUR
        assert ((cap+THREE*v)*sin_ii(w) + F*(PI/FOUR-w)).l > T.u
    return F

def angular(T,v,F):
    """Two concentration tests followed by the unscaled balanced oblique pair."""
    def cos(x): return ONE - TWO*sin_ii(x/TWO).sq()
    M = FOUR + TWO*v
    H = PI/TWO
    r, k, z, u = map(C, ("0.249", "0.0685", "0.2437", "0.0336"))
    p = z-TWO*u
    delta = p/TWO-k
    assert 0 < delta.l and delta.u < r.l and r.u < (H/FOUR).l
    assert (THREE*p).u < H.l and (z+TWO*u+p).u < H.l
    assert 0 < u.l and p.l > 0 and (z+u).u < (H/TWO).l
    base = F*(H/TWO-r)
    high = base+M*sin_ii(r)/cos(k)
    pair = base+M*sin_ii(r)+M*sin_ii(delta)-F*delta
    far = TWO*(TWO*cos(TWO*u)+v)*sin_ii(z)+M*u+F*(H/TWO-z-u)
    assert min(high.l,pair.l,far.l) > T.u
    return high, pair, far



def verify():
    start=ZERO
    cap=None
    for high,v,after in [('0.060','0.1645','3.929'),('0.066','0.1699','3.890'),('0.070','0.1734','3.864'),
                         ('0.073','0.1760','3.845'),('0.0752','0.1780',None)]:
        end=C(high)
        res=cover(start,end,cap)
        assert res is not None
        print('INT',high,res,flush=True)
        cap=C(after) if after else None
        F=scalar(TARGET,end,C(v),cap)
        start=end
    print('INT angular scaled by',Q,[a.l for a in angular(TARGET,C(v),F)])
    assert cover(ZERO,C('0.060'),None,box_limit=1) is None
    try:
        scalar(TARGET,C('0.070'),C('0.175'))
    except AssertionError:
        print('REJECT incomplete cover and excessive width')
    else: raise AssertionError('negative control accepted')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    verify()
