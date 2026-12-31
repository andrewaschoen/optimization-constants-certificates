#!/usr/bin/env python3
r"""Zero-float exact verifier for the 4-profile (36-bin) radial real-space correction to C_102f
applied to our verified degree-42 (D=21, s=8/9) Cohn-Elkies certificate.

Run with:
  python3 -B -O -I -S verify_profile_grok.py cert_102f_D21_s8_9_grok.json [--negative-controls]

Proves:
  For all allowed displacements x in R^3 \ int(T - T) with |x| <= R = 36/5,
    -F(x) >= alpha * max(J(|x|), 0),
  where F(x) = f(x)/f(0), alpha = 17/200000000 (= 85/100 * 10^-7), and J(|x|) is the exact
  3D autocorrelation of four piecewise-constant signed radial shell profiles supported on [0, 36/10].
  Beyond |x| > 36/5, J(|x|) = 0 and F(x) <= 0 is already proved by verify_102f_grok.py (Chart 1).
  Combining with the exact Machin lower bound on pi and the verified base bound B_base <= 367352767/10^9
  proves C_102f <= 0.367351642938 < 367351643/1000000000.

Zero floating-point arithmetic anywhere in the script (AST-auditable).
"""
import collections
import fractions
import functools
import hashlib
import itertools
import json
import math
import sys
import time

F = fractions.Fraction
C = math.comb
fac = math.factorial

ROWS = [
    [-32964,-90218,-123485,-117101,-98740,-107382,-111634,-100483,-71087,-32907,-15070,-46904,-92107,-138337,-164993,-146128,-69469,20147,99936,149663,125469,41800,-45086,-119745,-161906,-161590,-141153,-129825,-123365,-98200,-38155,56328,159667,241501,277534,263054],
    [6446,20265,35714,53674,72430,85126,88203,77152,51460,14988,-26164,-65414,-96666,-121988,-145239,-168573,-188012,-199653,-197541,-177729,-142920,-102225,-64331,-37375,-20615,-7903,7024,27860,53879,78323,92249,90152,73629,50307,30069,21270],
    [11871,36573,63872,96055,123204,134822,142592,152344,165775,178523,179072,156171,120517,79060,42473,22599,24033,31850,37027,32125,4496,-37373,-72420,-93595,-96809,-83827,-67458,-60646,-62597,-61884,-48278,-18027,21130,56808,77008,76275],
    [9215,23476,27024,15223,-8813,-34586,-55077,-63289,-56869,-40738,-21360,-5798,79,-1629,-5546,-9122,-13021,-19122,-32507,-56257,-84700,-107596,-116847,-106852,-82547,-56883,-41635,-44977,-65673,-94129,-116377,-122028,-107892,-80680,-50537,-31290],
]
W_SCALE = 10 ** 5
DEFAULT_SCALE_NUM = 85
DEFAULT_SCALE_DEN = 100

def need(cond, *info):
    if not cond:
        raise ValueError(info)

def pi_lower_machin(prec_bits=200):
    scale = 1 << prec_bits
    def atan_bounds(inv_q):
        lo = 0
        hi = 0
        pow_q = inv_q
        q2 = inv_q * inv_q
        k = 0
        while True:
            term = scale // ((2 * k + 1) * pow_q)
            if term == 0:
                if k % 2 == 0:
                    hi += 1
                else:
                    lo -= 1
                break
            if k % 2 == 0:
                lo += term
                hi += term + 1
            else:
                lo -= (term + 1)
                hi -= term
            pow_q *= q2
            k += 1
        return lo, hi
    a_lo, _ = atan_bounds(5)
    _, b_hi = atan_bounds(239)
    return F(4 * (4 * a_lo - b_hi), scale)

def hat(x):
    return max(x, 0) ** 2 - 2 * max(x - 2, 0) ** 2 + max(x - 4, 0) ** 2

def build_profile(rows):
    n = len(rows[0])
    A = [[sum(w[i] * w[j] for w in rows) for j in range(n)] for i in range(n)]
    def evaluate(t):
        return sum(
            A[i][j] * (8 - hat(t - 2 * (i + j)) - hat(2 * (i + 1 - j) - t) - hat(2 * (j + 1 - i) - t))
            for i in range(n) for j in range(n)
        )
    e = [evaluate(i) for i in range(4 * n + 1)]
    out = []
    for k in range(2 * n):
        a, m, b = e[2 * k:2 * k + 3]
        out.append((a, 4 * m - 3 * a - b, 2 * a - 4 * m + 2 * b))
    return out

def load_P(path):
    with open(path, "rb") as stream:
        raw = stream.read()
    digest = hashlib.sha256(raw).hexdigest()
    w = json.loads(raw)
    D = w["D"]
    s = F(w["s_num"], w["s_den"])
    need(isinstance(D, int) and D >= 1)
    h = [[((-8) ** i) * fac(2 * a) // (fac(a - i) * fac(2 * i)) for i in range(a + 1)] for a in range(D + 1)]
    p = collections.defaultdict(int)
    for orb_item in w["q_int"]:
        a0, b0, c0, v = orb_item
        for a, b, c in set(itertools.permutations((a0, b0, c0))):
            for i, A in enumerate(h[a]):
                for j, B in enumerate(h[b]):
                    AB = A * B * v
                    for k, L in enumerate(h[c]):
                        p[(i, j, k)] += AB * L
    need(p[(0, 0, 0)] > 0)
    return w, digest, D, s, p

def make_expense(s, q_prof, r_supp):
    @functools.lru_cache(maxsize=32000)
    def expense(lo, hi):
        if lo >= r_supp * r_supp:
            return F(0)
        b = 1 << 32
        lo_s = lo * (b * b * 100)
        hi_s = hi * (b * b * 100)
        l = math.isqrt(lo_s.numerator // lo_s.denominator)
        u = min(math.isqrt(hi_s.numerator // hi_s.denominator) + 1, len(q_prof) * b)
        hi_c = max(lo, min(hi, r_supp * r_supp))
        M = 0
        for k in range(l // b, min(len(q_prof), u // b + 1)):
            a, d, c = q_prof[k]
            x = max(l - b * k, 0)
            y = min(u - b * k, b)
            M = max(
                M,
                2 * (a * b * b + d * b * x + c * x * x),
                2 * (a * b * b + d * b * y + c * y * y),
                2 * a * b * b + d * b * (x + y) + 2 * c * x * y,
            )
        need(0 < l <= u and hi_c < 53)
        e = 1 << 64
        one_minus_y = F(1) - s * s * hi_c / (1 << 28)
        need(one_minus_y > 0)
        rat = F(e) / one_minus_y
        v = (rat.numerator + rat.denominator - 1) // rat.denominator
        for _ in range(28):
            v = (v * v + e - 1) // e
        return F(M * v, 2 * b * l * 80 * W_SCALE * W_SCALE * e)
    return expense

def run_cube_chart(D, s, alpha, p, expense, r_supp, verbose=True):
    t0 = time.monotonic_ns()
    need(r_supp * r_supp <= 52)
    m = D + 1
    sn2, sd2 = s.numerator ** 2, s.denominator ** 2
    mul = math.lcm(*(C(D, i) for i in range(m)))
    B = [0] * (m ** 3)
    for (i, j, k), v in p.items():
        d = i + j + k
        B[(i * m + j) * m + k] = -v * (sn2 ** d) * (sd2 ** (D - d))
    lines = [
        [[j + i * step for i in range(m)] for j in range(m ** 3) if (j // step) % m == 0]
        for step in (m * m, m, 1)
    ]
    for axis, (a, b) in enumerate(((4, 52), (0, 52), (0, 52))):
        tr = [
            [
                sum(C(j, k) * (a ** (j - k)) * ((b - a) ** k) * C(i, k) * (mul // C(D, k))
                    for k in range(min(i, j) + 1))
                for j in range(m)
            ]
            for i in range(m)
        ]
        for line in lines[axis]:
            r = [B[idx] for idx in line]
            for idx, row in zip(line, tr):
                B[idx] = sum(x * y for x, y in zip(row, r))
    S = (mul ** 3) * (sd2 ** D) * p[(0, 0, 0)]

    def bisect(B_cur, axis):
        l = [0] * len(B_cur)
        r = [0] * len(B_cur)
        for line in lines[axis]:
            t = [B_cur[idx] for idx in line]
            for j in range(m):
                l[line[j]] = t[0] << (D - j)
                r[line[D - j]] = t[-1] << (D - j)
                t = [x + y for x, y in zip(t, t[1:])]
        return l, r

    count = collections.Counter()
    def visit(B_cur, lo, hi, k):
        count["nodes"] += 1
        if k > count["depth"]:
            count["depth"] = k
        if lo[2] > hi[1] or lo[1] > hi[0] or lo[2] > hi[0] or sum(lo) >= r_supp * r_supp:
            count["outside"] += 1
            return
        small = sum(max(lo[i:]) for i in range(3))
        large = sum(min(hi[:i + 1]) for i in range(3))
        bound = expense(small, large)
        den = S << (k * D)
        rhs = alpha * den * bound
        minB = min(B_cur)
        if minB * rhs.denominator >= rhs.numerator:
            count["leaves"] += 1
            return
        need(k < 78, "cube chart failed", lo, hi)
        axis = max(range(3), key=lambda i: hi[i] - lo[i])
        mid = (hi[axis] + lo[axis]) / 2
        l, r = bisect(B_cur, axis)
        visit(l, lo, hi[:axis] + (mid,) + hi[axis + 1:], k + 1)
        visit(r, lo[:axis] + (mid,) + lo[axis + 1:], hi, k + 1)

    visit(B, (F(4), F(0), F(0)), (F(52), F(52), F(52)), 0)
    if verbose:
        dt_ms = (time.monotonic_ns() - t0) // 10 ** 6
        print(f"  [Cube chart]    PASS {dict(count)} in {dt_ms} ms", flush=True)
    return dict(count)

def shear(g, i, j, a, b):
    out = collections.defaultdict(int)
    for e, v in g.items():
        if v == 0:
            continue
        n = e[i]
        for r in range(n + 1):
            h = list(e)
            h[i] -= r
            h[j] += r
            out[tuple(h)] += v * C(n, r) * (a ** (n - r)) * (b ** r)
    return out

def run_simplex_chart(D, s, alpha, p, expense, verbose=True):
    t1 = time.monotonic_ns()
    N = 2 * D
    sn, sd = s.numerator, s.denominator
    g = {
        (2 * i, 2 * j, 2 * k, N - 2 * (i + j + k)): -v * (sn ** (2 * (i + j + k))) * (sd ** (N - 2 * (i + j + k)))
        for (i, j, k), v in p.items()
    }
    g = shear(g, 0, 1, 1, 1)
    g = shear(g, 1, 2, 1, 1)
    g = {e: v * (3 ** (e[0] + e[3])) * (6 ** e[1]) for e, v in g.items()}
    for args in [(2, 3, 1, 4), (2, 0, 1, -1), (2, 1, 2, -4), (3, 0, 1, 1), (3, 1, 1, 1), (3, 2, 1, 1)]:
        g = shear(g, *args)
    S = p[(0, 0, 0)] * ((3 * sd) ** N)
    need(len(g) == C(N + 3, 3))
    multi = {e: fac(N) // math.prod(fac(x) for x in e) for e in g}
    verts = tuple(tuple(F(k, 3) for k in v) for v in ((6, 3, 3), (6, 6, 0), (6, 6, 6), (4, 4, 4)))
    def sq(v):
        return sum(t * t for t in v)

    count = collections.Counter()
    def visit(g_cur, V, k):
        count["nodes"] += 1
        if k > count["depth"]:
            count["depth"] = k
        lo = max(F(16, 3), sum(min(c) * min(c) for c in zip(*V)))
        hi = max(sq(v) for v in V)
        z = expense(lo, hi) * alpha * (S << (k * N))
        zn, zd = z.numerator, z.denominator
        if all(g_cur.get(e, 0) * zd >= m * zn for e, m in multi.items()):
            count["leaves"] += 1
            return
        need(k < 78, "simplex chart failed", V)
        i, j = max(itertools.combinations(range(4), 2), key=lambda ab: sq([x - y for x, y in zip(V[ab[0]], V[ab[1]])]))
        mid = tuple((x + y) / 2 for x, y in zip(V[i], V[j]))
        for u, v in ((i, j), (j, i)):
            h = shear(g_cur, u, v, 1, 1)
            h = {e: val << (N - e[v]) for e, val in h.items()}
            visit(h, V[:v] + (mid,) + V[v + 1:], k + 1)

    visit(g, verts, 0)
    if verbose:
        dt_ms = (time.monotonic_ns() - t1) // 10 ** 6
        print(f"  [Simplex chart] PASS {dict(count)} in {dt_ms} ms", flush=True)
    return dict(count)

def run_negative_controls(D, s, p):
    print("Running 3 planted-error negative controls:", flush=True)
    passed = 0
    # NC-1: Inflated alpha (120/100 instead of 85/100) must fail cube chart
    q_prof = build_profile(ROWS)
    r_supp = F(len(q_prof), 10)
    exp_fn = make_expense(s, q_prof, r_supp)
    try:
        run_cube_chart(D, s, F(120, 100 * 10 ** 7), p, exp_fn, r_supp, verbose=False)
        raise RuntimeError("NC-1 FAILED: inflated alpha was not rejected!")
    except ValueError:
        print("  [NC-P1] REJECTED: Inflated alpha=120e-9 fails exact cube chart", flush=True)
        passed += 1

    # NC-2: Tampered profile weight (+500000 in bin 20) must fail cube chart
    bad_rows = [list(r) for r in ROWS]
    bad_rows[0][20] += 500000
    q_bad = build_profile(bad_rows)
    exp_bad = make_expense(s, q_bad, r_supp)
    try:
        run_cube_chart(D, s, F(DEFAULT_SCALE_NUM, DEFAULT_SCALE_DEN * 10 ** 7), p, exp_bad, r_supp, verbose=False)
        raise RuntimeError("NC-2 FAILED: tampered profile row was not rejected!")
    except ValueError:
        print("  [NC-P2] REJECTED: Tampered profile weight (+500000) fails exact cube chart", flush=True)
        passed += 1

    # NC-3: Sign-flipped polynomial p (violates -F >= 0) must fail cube chart immediately
    p_bad = {k: -v for k, v in p.items()}
    p_bad[(0, 0, 0)] = p[(0, 0, 0)]
    try:
        run_cube_chart(D, s, F(DEFAULT_SCALE_NUM, DEFAULT_SCALE_DEN * 10 ** 7), p_bad, exp_fn, r_supp, verbose=False)
        raise RuntimeError("NC-3 FAILED: sign-flipped witness was not rejected!")
    except ValueError:
        print("  [NC-P3] REJECTED: Sign-flipped witness fails exact cube chart", flush=True)
        passed += 1

    print(f"PASS: Profile negative controls {passed}/3 rejected", flush=True)

def main():
    t0 = time.monotonic_ns()
    cert_path = sys.argv[1]
    do_nc = "--negative-controls" in sys.argv[2:]
    alpha = F(DEFAULT_SCALE_NUM, DEFAULT_SCALE_DEN * (10 ** 7))

    w, digest, D, s, p = load_P(cert_path)
    q_prof = build_profile(ROWS)
    r_supp = F(len(q_prof), 10)
    B_base = F(w["bound_num"], w["bound_den"])
    pi_lo = pi_lower_machin(200)
    v_sum = sum(F(sum((2 * i + 1) * a for i, a in enumerate(row)), 200 * W_SCALE) ** 2 for row in ROWS)
    q_sum = sum(F(a * a, 10 * W_SCALE * W_SCALE) for row in ROWS for a in row)
    diff = alpha * (8 * pi_lo * F(27, 196) * v_sum - 2 * q_sum)
    need(diff > 0, "positive gain required")
    B_prof = B_base * (F(1) - diff)
    ceil9 = (B_prof.numerator * (10 ** 9) + B_prof.denominator - 1) // B_prof.denominator
    ceil10 = (B_prof.numerator * (10 ** 10) + B_prof.denominator - 1) // B_prof.denominator
    ceil12 = (B_prof.numerator * (10 ** 12) + B_prof.denominator - 1) // B_prof.denominator

    print(f"36-bin 4-profile zero-float verification on {cert_path}", flush=True)
    print(f"  Cert SHA-256 : {digest}", flush=True)
    print(f"  D={D} (deg {2*D}), s={s}, R={r_supp}, alpha={alpha}", flush=True)

    expense = make_expense(s, q_prof, r_supp)
    run_cube_chart(D, s, alpha, p, expense, r_supp)
    run_simplex_chart(D, s, alpha, p, expense)

    dt_ms = (time.monotonic_ns() - t0) // 10 ** 6
    print(f"PASS: Exact zero-float 36-bin profile verification succeeded in {dt_ms} ms", flush=True)
    print(f"  Base claimed UB     : {w['bound_num']}/{w['bound_den']}", flush=True)
    print(f"  Profile UB (ceil12) : 0.{ceil12:012d}", flush=True)
    print(f"  Profile UB (ceil10) : {ceil10}/10000000000 (0.{ceil10:010d})", flush=True)
    print(f"  Profile UB (ceil9)  : {ceil9}/1000000000 (0.{ceil9:09d})", flush=True)
    print(f"  Beats PR 1729 v2    : {ceil12 < 367352021400} (PR 1729 v2 = 0.3673520214)", flush=True)
    print(f"  Beats Kamieth cap   : {ceil12 < 367351833875} (Kamieth cap = 0.367351833875)", flush=True)

    if do_nc:
        run_negative_controls(D, s, p)

if __name__ == "__main__":
    main()
