
import math
from fractions import Fraction

# Exact interval arithmetic over Q: [lo, hi]
class I:
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        if hi is None: hi = lo
        if not isinstance(lo, Fraction): lo = Fraction(lo)
        if not isinstance(hi, Fraction): hi = Fraction(hi)
        if lo > hi: raise ValueError(f"Empty interval {lo} > {hi}")
        self.lo = lo
        self.hi = hi
    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo + o.lo, self.hi + o.hi)
    def __radd__(self, o): return I(o) + self
    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo - o.hi, self.hi - o.lo)
    def __rsub__(self, o): return I(o) - self
    def __neg__(self): return I(-self.hi, -self.lo)
    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = (self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi)
        return I(min(ps), max(ps))
    def __rmul__(self, o): return I(o) * self
    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        if o.lo <= 0 <= o.hi: raise ZeroDivisionError("Interval contains 0")
        return self * I(Fraction(1, 1)/o.hi, Fraction(1, 1)/o.lo)
    def sqrt(self, prec=10**100):
        if self.lo < 0: raise ValueError("sqrt of negative")
        def isqrt_lo(q):
            # floor(sqrt(q) * prec) / prec
            n = q.numerator * prec * prec
            d = q.denominator
            return Fraction(math.isqrt(n // d), prec)
        def isqrt_hi(q):
            n = q.numerator * prec * prec
            d = q.denominator
            r = math.isqrt((n + d - 1) // d)
            while r * r * d < n: r += 1
            return Fraction(r, prec)
        return I(isqrt_lo(self.lo), isqrt_hi(self.hi))
    def sign(self):
        if self.lo > 0: return 1
        if self.hi < 0: return -1
        raise ValueError(f"Indeterminate sign: [{float(self.lo)}, {float(self.hi)}]")

s = I(2).sqrt(10**100)
t = I(Fraction(1, 10**12))

b = I(Fraction(1, 2)) + 3 * t
d = I(Fraction(1, 2)) + (3 - s) * t
f = (I(Fraction(1, 2)) + 4 * t) / s - t * t

aux = [
    (b, I(0)), (b, b), (I(0), b), (f, -t),
    (t, d), (d, d), (d, t), (-t, f)
]
# (x, y) = (u + s*v, u)
V = [(u + s * v, u) for (u, v) in aux]

def dot(a, b): return a[0]*b[0] + a[1]*b[1]
def cross(a, b): return a[0]*b[1] - a[1]*b[0]
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def scale(c, a): return (c*a[0], c*a[1])
def perp(a): return (-a[1], a[0])

E = [sub(V[(i+1)%8], V[i]) for i in range(8)]
L_i = [dot(e, e).sqrt(10**100) for e in E]
D = [(E[i][0]/L_i[i], E[i][1]/L_i[i]) for i in range(8)]

L_tot = sum(L_i, I(0))
print(f"L(10^-12) in [{float(L_tot.lo):.16f}, {float(L_tot.hi):.16f}]")
H = 2 + 2*s
print(f"H = 2+2sqrt(2) in [{float(H.lo):.16f}, {float(H.hi):.16f}]")
assert L_tot.lo > Fraction(4828427124769503, 10**15)
assert L_tot.hi < Fraction(4828427124769504, 10**15)
print("PASS exact length enclosure")

# Fold segments F_i at vertex V_i:
# Normal n_i || d_i - d_{i-1}, tangent u_i || d_i + d_{i-1}
# Rim intersection: V_i + lam * u_i meets rim V_i + s*d_{i-1} +- (1/2)*perp(d_{i-1})
# => lam * cross(d_{i-1}, u_i) = +- 1/2
F = []
F_normals = []
for i in range(8):
    dm = D[(i-1)%8]
    dp = D[i]
    # Check non-collinearity of turn
    trn = cross(dm, dp).sign()
    u_raw = add(dm, dp)
    u_len = dot(u_raw, u_raw).sqrt(10**100)
    u = (u_raw[0]/u_len, u_raw[1]/u_len)
    n_raw = sub(dp, dm)
    n_len = dot(n_raw, n_raw).sqrt(10**100)
    n = (n_raw[0]/n_len, n_raw[1]/n_len)
    F_normals.append(n)
    denom = cross(dm, u)
    # Check reflection law: R(dm) = dm - 2*(dm.n)*n == dp
    ref_dm = sub(dm, scale(2 * dot(dm, n), n))
    assert (ref_dm[0] - dp[0]).lo <= 0 <= (ref_dm[0] - dp[0]).hi
    assert (ref_dm[1] - dp[1]).lo <= 0 <= (ref_dm[1] - dp[1]).hi
    lam_p = I(Fraction(1, 2)) / denom
    lam_m = I(Fraction(-1, 2)) / denom
    F.append((add(V[i], scale(lam_m, u)), add(V[i], scale(lam_p, u))))

print("PASS reflection law and fold endpoints for all 8 folds")

# Unfold into flat strip [0, L] x [-1/2, 1/2] and check positive rim lengths on every panel
# Panel i has centerline along D[i] from V[i] to V[i+1], width 1 (perp(D[i]) in [-1/2, 1/2])
# Note: reflection flips perp orientation, so keep track of parity!
min_rim = None
for i in range(8):
    di = D[i]
    pi = perp(di)
    # For both endpoints of F[i] and F[i+1], compute (x_along_di, y_along_pi) relative to V[i]
    pts_start = [(dot(sub(P, V[i]), di), dot(sub(P, V[i]), pi)) for P in F[i]]
    pts_end   = [(dot(sub(P, V[i]), di), dot(sub(P, V[i]), pi)) for P in F[(i+1)%8]]
    # Match by y = +1/2 and y = -1/2
    for target_y in (Fraction(-1, 2), Fraction(1, 2)):
        s_x = [x for (x, y) in pts_start if y.lo <= target_y <= y.hi]
        e_x = [x for (x, y) in pts_end   if y.lo <= target_y <= y.hi]
        assert len(s_x) == 1 and len(e_x) == 1, f"Panel {i} rim matching failed"
        rim_len = e_x[0] - s_x[0]
        assert rim_len.sign() == 1, f"Panel {i} non-positive rim length {rim_len}"
        if min_rim is None or rim_len.lo < min_rim:
            min_rim = rim_len.lo
print(f"PASS all 16 panel rim lengths strictly positive (min rim = {float(min_rim):.3e})")

# Check all 28 pairs of closed fold segments F[i], F[j] are strictly disjoint
# Two closed segments AB and CD are disjoint if there is a separating line (e.g. supporting line of one)
def segs_disjoint(A, B, C, D_):
    # Try supporting line of AB
    n1 = perp(sub(B, A))
    sC = dot(n1, sub(C, A))
    sD = dot(n1, sub(D_, A))
    if (sC.lo > 0 and sD.lo > 0) or (sC.hi < 0 and sD.hi < 0):
        return True
    # Try supporting line of CD
    n2 = perp(sub(D_, C))
    sA = dot(n2, sub(A, C))
    sB = dot(n2, sub(B, C))
    if (sA.lo > 0 and sB.lo > 0) or (sA.hi < 0 and sB.hi < 0):
        return True
    return False

for i in range(8):
    for j in range(i+1, 8):
        assert segs_disjoint(F[i][0], F[i][1], F[j][0], F[j][1]), f"Folds {i},{j} not separated"
print("PASS all 28 pairs of closed fold segments strictly disjoint")

# Layer conditions (L1)-(L3) with ranks h = (1,6,4,0,2,5,7,3)
h = [1, 6, 4, 0, 2, 5, 7, 3]
assert sorted(h) == list(range(8))
checked_l2 = 0
for i in range(8):
    lo_r = min(h[(i-1)%8], h[i])
    hi_r = max(h[(i-1)%8], h[i])
    # Normal to fold line i is F_normals[i]
    ni = F_normals[i]
    for k in range(8):
        if lo_r < h[k] < hi_r:
            # Panel k is convex hull of F[k][0], F[k][1], F[k+1][0], F[k+1][1]
            # Check all 4 vertices have the same strict sign of ni . (X - V[i])
            verts = [F[k][0], F[k][1], F[(k+1)%8][0], F[(k+1)%8][1]]
            signs = [dot(ni, sub(X, V[i])).sign() for X in verts]
            assert len(set(signs)) == 1, f"L2 failed for fold {i}, panel {k}: {signs}"
            checked_l2 += 1
print(f"PASS all {checked_l2} intermediate (fold, panel) L2/L3 clearances")

# Exact centerline crossings and Kauffman bracket / Jones polynomial!
crossings = []
for i in range(8):
    for j in range(i+2, 8):
        if i == 0 and j == 7: continue
        # Solve V[i] + a*E[i] = V[j] + b*E[j]
        det = cross(E[i], E[j])
        try:
            det_sgn = det.sign()
        except ValueError:
            # parallel -> check not collinear
            assert cross(sub(V[j], V[i]), E[i]).sign() != 0
            continue
        rhs = sub(V[j], V[i])
        a = cross(rhs, E[j]) / det
        b_ = cross(rhs, E[i]) / det
        if a.lo > 0 and a.hi < 1 and b_.lo > 0 and b_.hi < 1:
            over = i if h[i] > h[j] else j
            under = j if h[i] > h[j] else i
            sgn = cross(E[over], E[under]).sign()
            crossings.append((i, j, a, b_, over, under, sgn))
        else:
            # Verify strictly outside [0,1]
            assert a.hi < 0 or a.lo > 1 or b_.hi < 0 or b_.lo > 1, f"Boundary crossing {i},{j}"

print(f"Found {len(crossings)} crossings:")
for idx, (i, j, a, b_, over, under, sgn) in enumerate(crossings):
    print(f"  c{idx}: edges ({i},{j}), over={over}, under={under}, sign={sgn:+d}, a={float(a.lo):.6f}, b={float(b_.lo):.6f}")

# Build PD code / Gauss code and compute Kauffman bracket -> Jones polynomial!
# Order events along the knot
events = []
for idx, (i, j, a, b_, over, under, sgn) in enumerate(crossings):
    events.append((i, a, idx, 'O' if over == i else 'U'))
    events.append((j, b_, idx, 'O' if over == j else 'U'))
# Sort strictly by (edge, param)
events.sort(key=lambda e: (e[0], e[1].lo))
# Verify strict separation on same edge
for k in range(len(events)-1):
    if events[k][0] == events[k+1][0]:
        assert (events[k+1][1] - events[k][1]).sign() == 1
word = " ".join(f"{e[3]}{e[2]}" for e in events)
print("Gauss traversal:", word)

# Compute Jones polynomial via Kauffman bracket on PD code
# Arcs are numbered 0..2n-1 along the traversal: arc k goes from event k-1 to event k
n_c = len(crossings)
n_arcs = 2 * n_c
# For each crossing c, find incoming under (a), outgoing under (c_out), incoming over, outgoing over
# Standard PD convention: at crossing, starting from incoming under-strand, go CCW:
# If sign == +1 (right-handed, det(over, under) > 0):
#   under goes South->North, over goes East->West? Wait: det(over, under) > 0 means over=(1,0), under=(0,1):
#   incoming under is South, outgoing over is East, outgoing under is North, incoming over is West -> CCW: (in_U, out_O, out_U, in_O)
# If sign == -1 (det(over, under) < 0):
#   over=(1,0), under=(0,-1): incoming under is North, incoming over is West, outgoing under is South, outgoing over is East -> CCW: (in_U, in_O, out_U, out_O)
pd = []
writhe = 0
for cid, (_, _, _, _, _, _, sgn) in enumerate(crossings):
    writhe += sgn
    u_pos = [k for k, e in enumerate(events) if e[2] == cid and e[3] == 'U'][0]
    o_pos = [k for k, e in enumerate(events) if e[2] == cid and e[3] == 'O'][0]
    in_u, out_u = u_pos, (u_pos + 1) % n_arcs
    in_o, out_o = o_pos, (o_pos + 1) % n_arcs
    if sgn == 1:
        pd.append((in_u, out_o, out_u, in_o))
    else:
        pd.append((in_u, in_o, out_u, out_o))

# Kauffman bracket <D> in Laurent polynomial of A: dict exp -> coeff
# At PD (a, b, c, d) with under=(a->c) and over=(b,d):
# A-smoothing pairs (a,b) and (c,d); B-smoothing pairs (a,d) and (b,c)
from collections import defaultdict
bracket = defaultdict(int)
for mask in range(1 << n_c):
    adj = defaultdict(list)
    a_exp = 0
    for cid, (a, b_, c, d_) in enumerate(pd):
        if (mask >> cid) & 1:
            # B-smoothing
            a_exp -= 1
            adj[a].append(d_); adj[d_].append(a)
            adj[b_].append(c); adj[c].append(b_)
        else:
            # A-smoothing
            a_exp += 1
            adj[a].append(b_); adj[b_].append(a)
            adj[c].append(d_); adj[d_].append(c)
    # Count loops
    seen = set()
    loops = 0
    for node in range(n_arcs):
        if node not in seen:
            loops += 1
            cur = node
            prev = -1
            while cur not in seen:
                seen.add(cur)
                nxt = [x for x in adj[cur] if x != prev]
                prev, cur = cur, nxt[0] if nxt else cur
    # Multiply by (-A^2 - A^{-2})^(loops - 1)
    poly = {a_exp: 1}
    for _ in range(loops - 1):
        newp = defaultdict(int)
        for e, cf in poly.items():
            newp[e + 2] -= cf
            newp[e - 2] -= cf
        poly = newp
    for e, cf in poly.items():
        bracket[e] += cf

# Normalized Jones polynomial V(t) = (-A^3)^(-writhe) * <D> with t = A^(-4)
jones_A = defaultdict(int)
sign_w = (-1) ** abs(writhe)
for e, cf in bracket.items():
    if cf != 0:
        jones_A[e - 3 * writhe] += sign_w * cf

jones_t = { -e // 4: cf for e, cf in sorted(jones_A.items()) if cf != 0 }
print("Writhe:", writhe, "Jones V(t) (exp: coeff):", jones_t)
assert jones_t == {1: 1, 3: 1, 4: -1} or jones_t == {-1: 1, -3: 1, -4: -1}, f"Not trefoil! {jones_t}"
print("PASS independent Jones polynomial confirms TREFOIL 3_1!")

