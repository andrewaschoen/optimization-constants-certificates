#!/usr/bin/env python3
"""Clean-room standalone zero-float exact verifier for C_{102f}
(3D translative packing density of regular tetrahedra).

Pure Python 3 standard library only. Zero floating-point arithmetic, zero float literals,
zero math/numpy/scipy/decimal imports. Verifies every mathematical requirement of the
Cohn-Elkies linear programming bound for T = conv{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)}
with B_3 symmetry and scale s = s_num / s_den:
  1. Strict JSON integer-only parsing (rejects any float, NaN, or Inf token).
  2. Deterministic B_3 10-irrep basis construction & structural parity/degree/S_3 audit.
  3. Exact integer PSD certification of all 10 Gram blocks W_rho via Newton isqrt Cholesky
     on K^2 * W_rho - delta_rho * I plus exact Gershgorin diagonal dominance on K^2 * W_rho - L L^T.
  4. Exact polynomial identity Q_Gram(w) == Q_Hermite(w) over R^3 via simplicial interpolation
     on the D+1 squared integer nodes {0^2, 1^2, ..., D^2} with S_3 reduction.
  5. Exact origin positivity Q(0) > 0, P(0) > 0 and exact integer monomial expansion of D_Q * P(z).
  6. Exact integer Chart 2 negativity (0 <= z_2 <= z_1 <= z_0 <= 2s, z_0+z_1+z_2 >= 4s) via
     exact 3D-simplex barycentric expansion, optional Polya elevation, and exact edge-bisection tree
     with exact rational volume sum == 1.
  7. Exact integer Chart 1 negativity (z_0 >= 2s, 0 <= z_2 <= z_1 <= z_0) via exact degree-D
     tensor Bernstein subdivision tree in (T, U_1, U_2) = (t^2, u_1^2, u_2^2) on [0, 1]^3
     with exact rational volume sum == 1.
  8. Exact Machin-formula rational lower bound on pi^(3/2) and exact rational Cohn-Elkies bound
     comparison against prior records (Palomar Lean 4 [Hou2026-102f] 367565074/10^9 and
     [Kamieth2026-102f-v2] 367354766/10^9).
  9. 16 planted-error negative controls proving every verification gate rejects tampering.
"""

from fractions import Fraction
import ast
import copy
import hashlib
import json
import os
import sys
import time

PALOMAR_RECORD = Fraction(367565074, 1000000000)
KAMIETH_V2_RECORD = Fraction(367354766, 1000000000)
GROEMER_HOYLMAN_LB = Fraction(18, 49)

B3_ORDER = ("A1g", "A2g", "Eg", "A1u", "A2u", "Eu", "T1u", "T2u", "T2g", "T1g")
B3_WEIGHTS = {
    "A1g": (1,), "A2g": (1,), "Eg": (3, 1),
    "A1u": (1,), "A2u": (1,), "Eu": (3, 1),
    "T1u": (1, 1, 1), "T2u": (1, 1, 1), "T2g": (1, 1, 1), "T1g": (1, 1, 1),
}


class VerifyError(Exception):
    def __init__(self, code, msg):
        super().__init__(f"[{code}] {msg}")
        self.code = code
        self.msg = msg


def fail(code, msg):
    raise VerifyError(code, msg)


def reject_float_token(tok):
    fail("JSON_FLOAT", f"Floating-point or non-finite JSON literal rejected: {tok!r}")


def audit_self_no_floats(filepath):
    """AST-audit this verifier script to confirm zero float literals and zero float-library imports."""
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    forbidden = {"math", "cmath", "decimal", "numpy", "scipy", "mpmath", "sympy", "statistics"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("AST_FLOAT", f"Float literal found in verifier: {node.value!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden:
                    fail("AST_IMPORT", f"Forbidden float module imported: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden:
                fail("AST_IMPORT", f"Forbidden float module imported: {node.module}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            fail("AST_FLOAT_CALL", "float() call forbidden in verifier")
    return hashlib.sha256(src.encode("utf-8")).hexdigest()


def isqrt(n):
    if type(n) is not int or n < 0:
        fail("ISQRT_DOM", f"isqrt requires non-negative int, got {n!r}")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            break
        x = y
    if x * x > n or (x + 1) * (x + 1) <= n:
        fail("ISQRT_CHECK", "isqrt post-condition failed")
    return x


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        a, b = b, a % b
    return a


def ilcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // igcd(a, b)) * b


def make_fact(n_max):
    f = [1] * (n_max + 1)
    for k in range(1, n_max + 1):
        f[k] = f[k - 1] * k
    return f


def make_comb(n_max):
    c = [[0] * (n_max + 1) for _ in range(n_max + 1)]
    for n in range(n_max + 1):
        c[n][0] = 1
        c[n][n] = 1
        for k in range(1, n):
            c[n][k] = c[n - 1][k - 1] + c[n - 1][k]
    return c


def perms_distinct(a, b, c):
    out = []
    for p in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
        if p not in out:
            out.append(p)
    return out


def build_b3_irreps(D):
    irreps = {}
    for par, suf in ((0, "g"), (1, "u")):
        a1, a2, e0, e1 = [], [], [], []
        for a in range(par, D + 1, 2):
            for b in range(par, a + 1, 2):
                for c in range(par, b + 1, 2):
                    if a + b + c > D:
                        continue
                    a1.append([(1, x, y, z) for (x, y, z) in perms_distinct(a, b, c)])
                    if a > b > c:
                        a2.append([(1, a, b, c), (-1, b, a, c), (1, b, c, a), (-1, c, b, a), (1, c, a, b), (-1, a, c, b)])
                        e0.append([(1, c, a, b), (1, c, b, a), (-1, a, c, b), (-1, b, c, a)])
                        e1.append([(1, c, a, b), (1, c, b, a), (1, a, c, b), (1, b, c, a), (-2, a, b, c), (-2, b, a, c)])
                        e0.append([(1, c, a, b), (-1, c, b, a), (1, b, c, a), (-1, a, c, b), (-2, a, b, c), (2, b, a, c)])
                        e1.append([(-3, c, a, b), (3, c, b, a), (3, b, c, a), (-3, a, c, b)])
                    elif a > b == c:
                        e0.append([(1, a, b, b), (-1, b, a, b)])
                        e1.append([(1, a, b, b), (1, b, a, b), (-2, b, b, a)])
                    elif a == b > c:
                        e0.append([(1, c, a, a), (-1, a, c, a)])
                        e1.append([(1, c, a, a), (1, a, c, a), (-2, a, a, c)])
        irreps["A1" + suf] = {"comps": [a1], "weights": B3_WEIGHTS["A1" + suf], "par": (par, par, par)}
        irreps["A2" + suf] = {"comps": [a2], "weights": B3_WEIGHTS["A2" + suf], "par": (par, par, par)}
        irreps["E" + suf] = {"comps": [e0, e1], "weights": B3_WEIGHTS["E" + suf], "par": (par, par, par)}

    for (pa, pbc, sname, aname) in ((1, 0, "T1u", "T2u"), (0, 1, "T2g", "T1g")):
        s0, s1, s2 = [], [], []
        t0, t1, t2 = [], [], []
        for a in range(pa, D + 1, 2):
            for b in range(pbc, D + 1 - a, 2):
                for c in range(pbc, min(b, D - a - b) + 1, 2):
                    if b == c:
                        s0.append([(1, a, b, b)])
                        s1.append([(1, b, a, b)])
                        s2.append([(1, b, b, a)])
                    else:
                        s0.append([(1, a, b, c), (1, a, c, b)])
                        s1.append([(1, b, a, c), (1, c, a, b)])
                        s2.append([(1, b, c, a), (1, c, b, a)])
                        t0.append([(1, a, b, c), (-1, a, c, b)])
                        t1.append([(1, c, a, b), (-1, b, a, c)])
                        t2.append([(1, b, c, a), (-1, c, b, a)])
        irreps[sname] = {"comps": [s0, s1, s2], "weights": B3_WEIGHTS[sname], "par": (pa, pbc, pbc)}
        irreps[aname] = {"comps": [t0, t1, t2], "weights": B3_WEIGHTS[aname], "par": (pa, pbc, pbc)}
    return irreps


def verify_irrep_structure(D, irreps):
    for name in B3_ORDER:
        info = irreps[name]
        comps = info["comps"]
        n = len(comps[0])
        for comp in comps:
            if len(comp) != n:
                fail("IRREP_LEN", f"{name}: mismatched component lengths")
            for row in comp:
                for (co, a, b, c) in row:
                    if type(co) is not int or a < 0 or b < 0 or c < 0 or a + b + c > D:
                        fail("IRREP_DEG", f"{name}: invalid term {(co, a, b, c)}")
        # Check parity consistency within each component
        for c_idx, comp in enumerate(comps):
            if name in ("T1u", "T2u", "T2g", "T1g"):
                pa, pbc, _ = info["par"]
                exp_p = [pbc, pbc, pbc]
                exp_p[c_idx] = pa
            else:
                exp_p = list(info["par"])
            for row in comp:
                for (_, a, b, c) in row:
                    if (a & 1, b & 1, c & 1) != tuple(exp_p):
                        fail("IRREP_PAR", f"{name} comp {c_idx}: parity mismatch {(a, b, c)}")


def verify_psd_block(name, W, expected_n, shift_bits, delta_hint):
    if not isinstance(W, list) or len(W) != expected_n:
        fail("PSD_DIM", f"{name}: expected {expected_n} rows")
    if expected_n == 0:
        return 0
    for i in range(expected_n):
        row = W[i]
        if not isinstance(row, list) or len(row) != expected_n:
            fail("PSD_DIM", f"{name}: row {i} wrong length")
        for j in range(expected_n):
            if type(row[j]) is not int:
                fail("PSD_TYPE", f"{name}[{i}][{j}] not int")
    for i in range(expected_n):
        if W[i][i] <= 0:
            fail("PSD_DIAG", f"{name}[{i}][{i}] <= 0")
        for j in range(i + 1, expected_n):
            if W[i][j] != W[j][i]:
                fail("PSD_SYMM", f"{name} not symmetric at ({i},{j})")
    if type(delta_hint) is not int or delta_hint <= 0:
        fail("PSD_DELTA", f"{name}: invalid delta_hint")

    K = 1 << shift_bits
    K2 = K * K
    n = expected_n
    L = [[0] * n for _ in range(n)]
    for j in range(n):
        s = K2 * W[j][j] - delta_hint
        lj = L[j]
        for k in range(j):
            v = lj[k]
            s -= v * v
        if s <= 0:
            fail("PSD_CHOL", f"{name}: non-positive pivot at col {j}")
        ljj = isqrt(s)
        if ljj <= 0:
            fail("PSD_CHOL", f"{name}: zero ljj at col {j}")
        lj[j] = ljj
        half = ljj >> 1
        for i in range(j + 1, n):
            li = L[i]
            s2 = K2 * W[i][j]
            for k in range(j):
                s2 -= li[k] * lj[k]
            li[j] = (s2 + half) // ljj if s2 >= 0 else -((-s2 + half) // ljj)

    min_margin = None
    for i in range(n):
        li = L[i]
        diag = K2 * W[i][i]
        for k in range(i + 1):
            v = li[k]
            diag -= v * v
        off = 0
        for j in range(n):
            if j == i:
                continue
            lj = L[j]
            mk = i + 1 if i < j else j + 1
            dot = 0
            for k in range(mk):
                dot += li[k] * lj[k]
            eij = K2 * W[i][j] - dot
            off += -eij if eij < 0 else eij
        margin = diag - off
        if margin < 0:
            fail("PSD_GERSH", f"{name} row {i}: residual not diagonally dominant (margin={margin})")
        if min_margin is None or margin < min_margin:
            min_margin = margin
    return min_margin


def hermite_phys_table(D, x):
    t = [0] * (D + 1)
    t[0] = 1
    if D >= 1:
        t[1] = 2 * x
    for n in range(1, D):
        t[n + 1] = 2 * x * t[n] - 2 * n * t[n - 1]
    return t


def eval_H2_sqrt2_at_int(D, x, H2_poly):
    x2 = x * x
    pows = [1] * (D + 1)
    for m in range(1, D + 1):
        pows[m] = pows[m - 1] * x2
    out = [0] * (D + 1)
    for a in range(D + 1):
        s = 0
        row = H2_poly[a]
        for m in range(a + 1):
            s += row[m] * pows[m]
        out[a] = s
    return out


def verify_gram_hermite_identity(D, irreps, W_int, exps, S_W_bits, q_map, D_Q, H2_poly):
    E_max = 0
    for name in B3_ORDER:
        er = exps[name]
        n = len(irreps[name]["comps"][0])
        if not isinstance(er, list) or len(er) != n:
            fail("EXP_LEN", f"{name}: exps length mismatch")
        for e in er:
            if type(e) is not int or e < 0:
                fail("EXP_VAL", f"{name}: invalid exponent {e!r}")
            if e > E_max:
                E_max = e

    rhs_scale = 1 << (S_W_bits + 2 * E_max)
    g = igcd(D_Q, rhs_scale)
    lhs_mult = rhs_scale // g
    rhs_mult = D_Q // g

    H_tbl = [hermite_phys_table(D, x) for x in range(D + 1)]
    H2_tbl = [eval_H2_sqrt2_at_int(D, x, H2_poly) for x in range(D + 1)]
    shifts = {name: [1 << (E_max - e) for e in exps[name]] for name in B3_ORDER}

    # Precompute orbit permutations
    orb_perms = [(A, B, C, qv, perms_distinct(A, B, C)) for (A, B, C), qv in q_map.items() if qv != 0]

    n_pts = 0
    for i in range(D + 1):
        for j in range(i + 1):
            for k in range(j + 1):
                if i + j + k > D:
                    continue
                n_pts += 1
                Hi, Hj, Hk = H_tbl[i], H_tbl[j], H_tbl[k]
                gram_val = 0
                for name in B3_ORDER:
                    comps = irreps[name]["comps"]
                    weights = irreps[name]["weights"]
                    W = W_int[name]
                    n = len(W)
                    if n == 0:
                        continue
                    sh = shifts[name]
                    for comp, wt in zip(comps, weights):
                        v = [0] * n
                        for r in range(n):
                            acc = 0
                            for (co, a, b, d) in comp[r]:
                                acc += co * Hi[a] * Hj[b] * Hk[d]
                            v[r] = acc * sh[r]
                        qf = 0
                        for r in range(n):
                            vr = v[r]
                            if vr == 0:
                                continue
                            Wr = W[r]
                            qf += vr * vr * Wr[r]
                            s_off = 0
                            for c in range(r + 1, n):
                                vc = v[c]
                                if vc != 0:
                                    s_off += vc * Wr[c]
                            qf += 2 * vr * s_off
                        gram_val += wt * qf

                H2i, H2j, H2k = H2_tbl[i], H2_tbl[j], H2_tbl[k]
                herm_val = 0
                for (_, _, _, qv, perms) in orb_perms:
                    s_orb = 0
                    for (a, b, c) in perms:
                        s_orb += H2i[a] * H2j[b] * H2k[c]
                    herm_val += qv * s_orb

                if herm_val * lhs_mult != gram_val * rhs_mult:
                    fail("IDENTITY_MISMATCH", f"Q_Hermite != Q_Gram at node ({i},{j},{k})")
    return n_pts


def simplex_child_edge(G, N, p, q, comb):
    if type(p) is not int or type(q) is not int or p == q or not (0 <= p <= 3 and 0 <= q <= 3):
        fail("CHART2_EDGE", f"Invalid simplex edge ({p!r}, {q!r})")
    out = [[[0] * (N - m - k3 + 1) for k3 in range(N - m + 1)] for m in range(N + 1)]
    for k2 in range(N + 1):
        rem2 = N - k2
        for k3 in range(rem2 + 1):
            rem01 = rem2 - k3
            line = G[k2][k3]
            for k0 in range(rem01 + 1):
                val = line[k0]
                if val == 0:
                    continue
                k1 = rem01 - k0
                ks = [k0, k1, k2, k3]
                kp = ks[p]
                kq = ks[q]
                base_shift = N - kp - kq
                rc = comb[kp]
                nk = [k0, k1, k2, k3]
                for t in range(kp + 1):
                    nk[p] = t
                    nk[q] = kq + kp - t
                    out[nk[2]][nk[3]][nk[0]] += (val * rc[t]) << (base_shift + t)
    return out


def verify_chart2(D, s_num, s_den, P_monom, comb, polya_k, tree):
    q2 = 3 * s_den
    N = 2 * D
    pow_s = [1] * (N + 1)
    pow_q = [1] * (N + 1)
    pow6 = [1] * (N + 1)
    pow4 = [1] * (N + 1)
    pow3 = [1] * (N + 1)
    for k in range(1, N + 1):
        pow_s[k] = pow_s[k - 1] * s_num
        pow_q[k] = pow_q[k - 1] * q2
        pow6[k] = pow6[k - 1] * 6
        pow4[k] = pow4[k - 1] * 4
        pow3[k] = pow3[k - 1] * 3

    H_arr = [[[0] * (2 * d + 1 - j0) for j0 in range(2 * d + 1)] for d in range(D + 1)]
    for (i, j, k), pval in P_monom.items():
        if pval == 0:
            continue
        d = i + j + k
        sc = pval * pow_s[2 * d] * pow_q[N - 2 * d]
        a2 = 2 * i
        ab2 = 2 * (i + j)
        d2 = 2 * d
        for j2 in range(a2 + 1):
            c1 = sc * comb[a2][j2]
            rem_ab = ab2 - j2
            for j1 in range(rem_ab + 1):
                j0 = d2 - j1 - j2
                H_arr[d][j0][j2] += c1 * comb[rem_ab][j1]

    M1 = [[[0] * (N + 1 - m - j0) for j0 in range(N + 1 - m)] for m in range(N + 1)]
    for d in range(D + 1):
        d2 = 2 * d
        rem_d = N - d2
        for j0 in range(d2 + 1):
            for j2 in range(d2 + 1 - j0):
                hv = H_arr[d][j0][j2]
                if hv == 0:
                    continue
                j1 = d2 - j0 - j2
                hv6 = hv * pow6[j1]
                for q in range(rem_d + 1):
                    M1[j1 + q][j0][j2] += hv6 * comb[rem_d][q]

    G = []
    for m in range(N + 1):
        rem = N - m
        M2 = [[0] * (rem + 1 - p) for p in range(rem + 1)]
        for j0 in range(rem + 1):
            for j2 in range(rem + 1 - j0):
                v = M1[m][j0][j2]
                if v == 0:
                    continue
                for p in range(j0 + 1):
                    s3 = j0 - p + j2
                    M2[p][s3] += v * comb[j0][p] * pow3[s3]
        M3 = [[0] * (rem + 1 - p) for p in range(rem + 1)]
        for p in range(rem + 1):
            for s3 in range(rem + 1 - p):
                v = M2[p][s3]
                if v == 0:
                    continue
                rw = rem - p - s3
                for q in range(rw + 1):
                    M3[p][s3 + q] += v * comb[rw][q]
        slice_m = []
        for k3 in range(rem + 1):
            r01 = rem - k3
            g_line = [0] * (r01 + 1)
            for p in range(r01 + 1):
                v = M3[p][k3]
                if v == 0:
                    continue
                ry = r01 - p
                for a in range(p + 1):
                    va = v * comb[p][a] * pow6[a] * pow4[p - a]
                    for b in range(ry + 1):
                        g_line[a + b] += va * comb[ry][b]
            slice_m.append(g_line)
        G.append(slice_m)

    cur_deg = N
    for _ in range(polya_k):
        nxt_deg = cur_deg + 1
        G_nxt = [[[0] * (nxt_deg - m - k3 + 1) for k3 in range(nxt_deg - m + 1)] for m in range(nxt_deg + 1)]
        for m in range(cur_deg + 1):
            rem = cur_deg - m
            for k3 in range(rem + 1):
                r01 = rem - k3
                line = G[m][k3]
                for k0 in range(r01 + 1):
                    val = line[k0]
                    if val == 0:
                        continue
                    G_nxt[m][k3][k0 + 1] += val
                    G_nxt[m][k3][k0] += val
                    G_nxt[m + 1][k3][k0] += val
                    G_nxt[m][k3 + 1][k0] += val
        G = G_nxt
        cur_deg = nxt_deg

    stack = [(tree, G, Fraction(1, 1), 0)]
    leaves = 0
    splits = 0
    max_depth = 0
    vol_sum = Fraction(0, 1)
    while stack:
        node, Gc, vol, depth = stack.pop()
        if depth > max_depth:
            max_depth = depth
        if node == -1:
            for m in range(cur_deg + 1):
                for k3 in range(cur_deg - m + 1):
                    for val in Gc[m][k3]:
                        if val >= 0:
                            fail("CHART2_SIGN", f"Non-negative Chart 2 barycentric coeff {val} at depth {depth}")
            leaves += 1
            vol_sum += vol
        elif isinstance(node, list) and len(node) == 4:
            p, q, left, right = node
            GL = simplex_child_edge(Gc, cur_deg, p, q, comb)
            GR = simplex_child_edge(Gc, cur_deg, q, p, comb)
            half_vol = vol * Fraction(1, 2)
            splits += 1
            stack.append((right, GR, half_vol, depth + 1))
            stack.append((left, GL, half_vol, depth + 1))
        else:
            fail("CHART2_TREE", f"Malformed Chart 2 tree node: {node!r}")
    if vol_sum != Fraction(1, 1):
        fail("CHART2_VOL", f"Chart 2 volume sum {vol_sum} != 1")
    return splits, leaves, max_depth


def casteljau_1d(b):
    D = len(b) - 1
    cur = list(b)
    left = [0] * (D + 1)
    right = [0] * (D + 1)
    left[0] = cur[0] << D
    right[D] = cur[D] << D
    for r in range(1, D + 1):
        sh = D - r
        for i in range(D - r + 1):
            cur[i] = cur[i] + cur[i + 1]
        left[r] = cur[0] << sh
        right[D - r] = cur[D - r] << sh
    return left, right


def split_tensor_3d(T3, axis, D):
    L3 = [[[0] * (D + 1) for _ in range(D + 1)] for _ in range(D + 1)]
    R3 = [[[0] * (D + 1) for _ in range(D + 1)] for _ in range(D + 1)]
    if axis == 0:
        for b in range(D + 1):
            for c in range(D + 1):
                l, r = casteljau_1d([T3[a][b][c] for a in range(D + 1)])
                for a in range(D + 1):
                    L3[a][b][c] = l[a]
                    R3[a][b][c] = r[a]
    elif axis == 1:
        for a in range(D + 1):
            for c in range(D + 1):
                l, r = casteljau_1d([T3[a][b][c] for b in range(D + 1)])
                for b in range(D + 1):
                    L3[a][b][c] = l[b]
                    R3[a][b][c] = r[b]
    elif axis == 2:
        for a in range(D + 1):
            for b in range(D + 1):
                l, r = casteljau_1d(T3[a][b])
                L3[a][b] = l
                R3[a][b] = r
    else:
        fail("CHART1_AXIS", f"Invalid Chart 1 split axis: {axis!r}")
    return L3, R3


def verify_chart1(D, s_num, s_den, P_monom, comb, tree):
    C1_pow = [[[0] * (D + 1) for _ in range(D + 1)] for _ in range(D + 1)]
    pow_2s = [1] * (2 * D + 1)
    pow_sd = [1] * (2 * D + 1)
    s2 = 2 * s_num
    for k in range(1, 2 * D + 1):
        pow_2s[k] = pow_2s[k - 1] * s2
        pow_sd[k] = pow_sd[k - 1] * s_den
    for (i, j, k), pv in P_monom.items():
        if pv == 0:
            continue
        d = i + j + k
        C1_pow[D - d][j + k][k] += pv * pow_2s[2 * d] * pow_sd[2 * (D - d)]

    combD = [comb[D][i] for i in range(D + 1)]
    lcmD = 1
    for v in combD:
        lcmD = ilcm(lcmD, v)
    mult_i = [lcmD // combD[i] for i in range(D + 1)]

    def pow_to_unw(arr):
        out = [0] * (D + 1)
        for r in range(D + 1):
            acc = 0
            for i in range(r + 1):
                ai = arr[i]
                if ai != 0:
                    acc += ai * comb[r][i] * mult_i[i]
            out[r] = acc
        return out

    B = [[[0] * (D + 1) for _ in range(D + 1)] for _ in range(D + 1)]
    for a in range(D + 1):
        for b in range(D + 1):
            B[a][b] = pow_to_unw(C1_pow[a][b])
    for a in range(D + 1):
        for c in range(D + 1):
            col = pow_to_unw([B[a][b][c] for b in range(D + 1)])
            for b in range(D + 1):
                B[a][b][c] = col[b]
    for b in range(D + 1):
        for c in range(D + 1):
            col = pow_to_unw([B[a][b][c] for a in range(D + 1)])
            for a in range(D + 1):
                B[a][b][c] = col[a]

    stack = [(tree, B, Fraction(1, 1), 0)]
    leaves = 0
    splits = 0
    max_depth = 0
    vol_sum = Fraction(0, 1)
    while stack:
        node, Bc, vol, depth = stack.pop()
        if depth > max_depth:
            max_depth = depth
        if node == -1:
            for a in range(D + 1):
                for b in range(D + 1):
                    for val in Bc[a][b]:
                        if val >= 0:
                            fail("CHART1_SIGN", f"Non-negative Chart 1 Bernstein coeff {val} at depth {depth}")
            leaves += 1
            vol_sum += vol
        elif isinstance(node, list) and len(node) == 3:
            ax, left, right = node
            L3, R3 = split_tensor_3d(Bc, ax, D)
            half_vol = vol * Fraction(1, 2)
            splits += 1
            stack.append((right, R3, half_vol, depth + 1))
            stack.append((left, L3, half_vol, depth + 1))
        else:
            fail("CHART1_TREE", f"Malformed Chart 1 tree node: {node!r}")
    if vol_sum != Fraction(1, 1):
        fail("CHART1_VOL", f"Chart 1 volume sum {vol_sum} != 1")
    return splits, leaves, max_depth


def machin_pi_lower_bound(terms=20):
    """Exact rational lower bound on pi via Machin's formula:
       pi = 16 * arctan(1/5) - 4 * arctan(1/239).
    For alternating series arctan(1/q) = sum_{k>=0} (-1)^k / ((2k+1) q^{2k+1}):
      - truncating after an ODD index (2m-1) gives a strict LOWER bound on arctan(1/q);
      - truncating after an EVEN index (2m) gives a strict UPPER bound on arctan(1/q).
    So pi_lo = 16 * lower(arctan(1/5)) - 4 * upper(arctan(1/239)) < pi strictly!"""
    def atan_partial(q, last_k):
        s = Fraction(0, 1)
        q2 = q * q
        qp = q
        for k in range(last_k + 1):
            term = Fraction(1, (2 * k + 1) * qp)
            if (k & 1) == 0:
                s += term
            else:
                s -= term
            qp *= q2
        return s

    # last_k = 2*terms - 1 (odd) -> lower bound for arctan(1/5)
    # last_k = 2*terms     (even) -> upper bound for arctan(1/239)
    pi_lo = 16 * atan_partial(5, 2 * terms - 1) - 4 * atan_partial(239, 2 * terms)
    # Compute rational p_lo <= pi_lo^(3/2) via exact integer sqrt at scale 10^30
    scale = 10 ** 30
    pi_lo_cubed = pi_lo * pi_lo * pi_lo
    num_scaled = (pi_lo_cubed.numerator * scale * scale) // pi_lo_cubed.denominator
    p_lo = Fraction(isqrt(num_scaled), scale)
    if p_lo <= 0 or p_lo * p_lo > pi_lo_cubed:
        fail("PI_BOUND", "pi^(3/2) lower bound post-check failed")
    return pi_lo, p_lo


def verify_certificate(cert, require_beat_kamieth=False):
    if not isinstance(cert, dict):
        fail("SCHEMA", "Certificate must be a JSON object")
    D = cert.get("D")
    s_num = cert.get("s_num")
    s_den = cert.get("s_den")
    S_W_bits = cert.get("S_W_bits")
    psd_shift_bits = cert.get("psd_shift_bits")
    D_Q = cert.get("D_Q")
    bound_num = cert.get("bound_num")
    bound_den = cert.get("bound_den")
    polya_k = cert.get("chart2_polya_k", 0)

    if type(D) is not int or D < 3 or (D & 1) != 1:
        fail("SCHEMA_D", f"D must be odd int >= 3, got {D!r}")
    if type(s_num) is not int or type(s_den) is not int or s_num <= 0 or s_den <= 0:
        fail("SCHEMA_S", f"Invalid scale {s_num!r}/{s_den!r}")
    if type(S_W_bits) is not int or S_W_bits < 1:
        fail("SCHEMA_SW", f"Invalid S_W_bits {S_W_bits!r}")
    if type(psd_shift_bits) is not int or psd_shift_bits < 16 or psd_shift_bits > 128:
        fail("SCHEMA_PSD_SHIFT", f"Invalid psd_shift_bits {psd_shift_bits!r}")
    if type(D_Q) is not int or D_Q <= 0:
        fail("SCHEMA_DQ", f"Invalid D_Q {D_Q!r}")
    if type(bound_num) is not int or type(bound_den) is not int or bound_den <= 0:
        fail("SCHEMA_BOUND", "Invalid bound rational")
    if type(polya_k) is not int or polya_k < 0 or polya_k > 10:
        fail("SCHEMA_POLYA", f"Invalid chart2_polya_k {polya_k!r}")

    fact = make_fact(2 * D + 4)
    comb = make_comb(2 * D + polya_k + 4)

    # 1. B_3 irreps
    irreps = build_b3_irreps(D)
    verify_irrep_structure(D, irreps)

    # 2. Exact integer PSD on all 10 blocks
    W_int = cert.get("W_int")
    exps = cert.get("exps")
    delta_hints = cert.get("delta_hints")
    if not isinstance(W_int, dict) or not isinstance(exps, dict) or not isinstance(delta_hints, dict):
        fail("SCHEMA_GRAM", "Missing W_int, exps, or delta_hints")
    expected_keys = set(B3_ORDER)
    if set(W_int.keys()) != expected_keys or set(exps.keys()) != expected_keys or set(delta_hints.keys()) != expected_keys:
        fail("SCHEMA_KEYS", "Block key sets must equal B3_ORDER")

    total_rows = 0
    for name in B3_ORDER:
        n = len(irreps[name]["comps"][0])
        total_rows += n
        verify_psd_block(name, W_int[name], n, psd_shift_bits, delta_hints[name])

    # 3. Exact Q_Gram == Q_Hermite identity
    q_list = cert.get("q_int")
    if not isinstance(q_list, list):
        fail("SCHEMA_Q", "q_int must be a list")
    orbits = [(A, B, C) for A in range(D + 1) for B in range(A + 1) for C in range(B + 1) if A + B + C <= D]
    q_map = {}
    for entry in q_list:
        if not isinstance(entry, list) or len(entry) != 4:
            fail("SCHEMA_Q_ENTRY", "Malformed q_int entry")
        A, B, C, qv = entry
        if type(A) is not int or type(B) is not int or type(C) is not int or type(qv) is not int:
            fail("SCHEMA_Q_TYPE", "Non-int in q_int entry")
        if not (0 <= C <= B <= A and A + B + C <= D):
            fail("SCHEMA_Q_ORBIT", f"Out-of-range orbit {(A, B, C)}")
        if (A, B, C) in q_map:
            fail("SCHEMA_Q_DUP", f"Duplicate orbit {(A, B, C)}")
        q_map[(A, B, C)] = qv
    if len(q_map) != len(orbits):
        fail("SCHEMA_Q_COUNT", f"Expected {len(orbits)} orbits, got {len(q_map)}")

    H2_poly = []
    for a in range(D + 1):
        row = [0] * (a + 1)
        p8 = 1
        for m in range(a + 1):
            sgn = -1 if ((a - m) & 1) else 1
            row[m] = sgn * (fact[2 * a] // (fact[a - m] * fact[2 * m])) * p8
            p8 *= 8
        H2_poly.append(row)

    n_simplicial = verify_gram_hermite_identity(D, irreps, W_int, exps, S_W_bits, q_map, D_Q, H2_poly)

    # 4. Origin values & P_monom
    P0_int = 0
    Q0_int = 0
    P_monom = {}
    for (A, B, C), qv in q_map.items():
        m3 = 1 if (A == B == C) else (3 if (A == B or B == C) else 6)
        h_abs = (fact[2 * A] // fact[A]) * (fact[2 * B] // fact[B]) * (fact[2 * C] // fact[C])
        sgn = -1 if ((A + B + C) & 1) else 1
        Q0_int += qv * m3 * sgn * h_abs
        P0_int += qv * m3 * h_abs
        cv = qv * sgn
        if cv == 0:
            continue
        for (a, b, c) in perms_distinct(A, B, C):
            ha, hb, hc = H2_poly[a], H2_poly[b], H2_poly[c]
            for i in range(a + 1):
                hai = ha[i]
                if hai == 0:
                    continue
                ci = cv * hai
                for j in range(b + 1):
                    hbj = hb[j]
                    if hbj == 0:
                        continue
                    cij = ci * hbj
                    for k in range(c + 1):
                        hck = hc[k]
                        if hck == 0:
                            continue
                        key = (i, j, k)
                        P_monom[key] = P_monom.get(key, 0) + cij * hck

    if Q0_int <= 0:
        fail("ORIGIN_Q0", f"Q(0) must be > 0, got {Q0_int}")
    if P0_int <= 0:
        fail("ORIGIN_P0", f"P(0) must be > 0, got {P0_int}")
    if P_monom.get((0, 0, 0), 0) != P0_int:
        fail("ORIGIN_MONOM", "P_monom[(0,0,0)] != P0_int")

    # 5. Chart 2
    c2_splits, c2_leaves, c2_depth = verify_chart2(D, s_num, s_den, P_monom, comb, polya_k, cert.get("chart2_tree", -1))

    # 6. Chart 1
    c1_splits, c1_leaves, c1_depth = verify_chart1(D, s_num, s_den, P_monom, comb, cert.get("chart1_tree", -1))

    # 7. Exact rational Cohn-Elkies bound
    pi_lo, p_lo = machin_pi_lower_bound(20)
    vol_s = Fraction((2 * s_num) ** 3, 3 * (s_den ** 3))
    exact_ub = vol_s * Fraction(P0_int, Q0_int) / p_lo
    claimed_ub = Fraction(bound_num, bound_den)
    if exact_ub <= GROEMER_HOYLMAN_LB:
        fail("BOUND_BELOW_LB", "Computed upper bound <= Groemer-Hoylman lower bound 18/49 (impossible)")
    if exact_ub > claimed_ub:
        fail("BOUND_EXCEEDED", f"Exact bound exceeds claimed {claimed_ub}")
    if claimed_ub >= PALOMAR_RECORD:
        fail("BOUND_NO_IMPROVE_PALOMAR", f"Claimed bound {claimed_ub} >= Palomar record {PALOMAR_RECORD}")
    if require_beat_kamieth and claimed_ub >= KAMIETH_V2_RECORD:
        fail("BOUND_NO_IMPROVE_KAMIETH", f"Claimed bound {claimed_ub} >= Kamieth v2 record {KAMIETH_V2_RECORD}")

    return {
        "D": D,
        "s": f"{s_num}/{s_den}",
        "total_rows": total_rows,
        "n_simplicial": n_simplicial,
        "c2": (c2_splits, c2_leaves, c2_depth),
        "c1": (c1_splits, c1_leaves, c1_depth),
        "exact_ub": exact_ub,
        "claimed_ub": claimed_ub,
        "beats_kamieth_v2": claimed_ub < KAMIETH_V2_RECORD,
    }


def run_negative_controls(cert):
    """16 planted-error negative controls; every single one MUST raise VerifyError."""
    tests = []

    def add(name, mutator, expected_prefix=None):
        tests.append((name, mutator, expected_prefix))

    # 1. JSON float literal
    def t_json_float():
        try:
            json.loads('{"x": 1.0}', parse_float=reject_float_token, parse_constant=reject_float_token)
        except VerifyError as e:
            return e.code
        fail("NEG_FAIL", "JSON float was not rejected")

    # 2. Even D rejected
    def m_even_D(c): c["D"] = c["D"] + 1
    add("even_D", m_even_D, "SCHEMA_D")

    # 3. Missing irrep block
    def m_missing_block(c): del c["W_int"]["T1g"]
    add("missing_block", m_missing_block, "SCHEMA_KEYS")

    # 4. Non-symmetric W_int
    def m_nonsym(c): c["W_int"]["A1g"][0][1] += 1
    add("nonsymmetric_W", m_nonsym, "PSD_SYMM")

    # 5. Non-positive diagonal in W_int
    def m_neg_diag(c): c["W_int"]["A1g"][0][0] = 0
    add("zero_diag_W", m_neg_diag, "PSD_DIAG")

    # 6. Destroy PSD (huge off-diagonal)
    def m_nonpsd(c):
        c["W_int"]["A1g"][0][1] += 10 ** 30
        c["W_int"]["A1g"][1][0] += 10 ** 30
    add("non_psd_W", m_nonpsd, "PSD_")

    # 7. Invalid delta_hint = 0
    def m_delta0(c): c["delta_hints"]["A1g"] = 0
    add("zero_delta_hint", m_delta0, "PSD_DELTA")

    # 8. Tamper q_int[0] (breaks Q_Gram == Q_Hermite)
    def m_tamper_q(c): c["q_int"][0][3] += 1
    add("tamper_q_identity", m_tamper_q, "IDENTITY_MISMATCH")

    # 9. Wrong D_Q
    def m_wrong_dq(c): c["D_Q"] = c["D_Q"] * 2
    add("wrong_D_Q", m_wrong_dq, "IDENTITY_MISMATCH")

    # 10. Negative exponent in exps
    def m_neg_exp(c): c["exps"]["A1g"][0] = -1
    add("neg_exp", m_neg_exp, "EXP_VAL")

    # 11. Duplicate orbit in q_int
    def m_dup_q(c): c["q_int"].append(list(c["q_int"][0]))
    add("dup_q_orbit", m_dup_q, "SCHEMA_Q_DUP")

    # 12. Malformed Chart 2 tree (incomplete / bad node)
    def m_bad_c2(c): c["chart2_tree"] = [1, 2, -1]
    add("malformed_chart2", m_bad_c2, "CHART2_TREE")

    # 13. Chart 2 invalid edge (0, 0)
    def m_bad_c2_edge(c): c["chart2_tree"] = [0, 0, -1, -1]
    add("invalid_chart2_edge", m_bad_c2_edge, "CHART2_EDGE")

    # 14. Chart 1 collapsed to single leaf -1 (fails sign check)
    def m_c1_leaf(c): c["chart1_tree"] = -1
    add("chart1_single_leaf", m_c1_leaf, "CHART1_SIGN")

    # 15. Chart 1 invalid axis 3
    def m_c1_axis(c): c["chart1_tree"] = [3, -1, -1]
    add("chart1_bad_axis", m_c1_axis, "CHART1_AXIS")

    # 16. Claimed bound tighter than exact_ub (falsified claim)
    def m_fake_bound(c):
        c["bound_num"] = 18
        c["bound_den"] = 49
    add("falsified_bound_18_49", m_fake_bound, "BOUND_EXCEEDED")

    passed = 0
    # Run test 1
    code = t_json_float()
    assert code == "JSON_FLOAT"
    passed += 1

    # Run tests 2..16 (shallow copy top-level dict + targeted deep copy of mutated sub-objects for speed)
    for (name, mutator, pref) in tests:
        c2 = {
            k: (copy.deepcopy(v) if k in ("W_int", "exps", "delta_hints", "q_int") and name in (
                "missing_block", "nonsymmetric_W", "zero_diag_W", "non_psd_W", "zero_delta_hint",
                "tamper_q_identity", "neg_exp", "dup_q_orbit"
            ) else v)
            for k, v in cert.items()
        }
        mutator(c2)
        try:
            verify_certificate(c2)
        except VerifyError as e:
            if pref and not e.code.startswith(pref):
                fail("NEG_WRONG_CODE", f"Control {name}: expected {pref}*, got {e.code}")
            passed += 1
        else:
            fail("NEG_NOT_REJECTED", f"Negative control {name} was NOT rejected!")
    return passed, len(tests) + 1


def format_decimal_ceil(frac, digits=12):
    scale = 10 ** digits
    n = (frac.numerator * scale + frac.denominator - 1) // frac.denominator
    whole = n // scale
    rem = n % scale
    return f"{whole}.{rem:0{digits}d}"


def main():
    t0 = time.time()
    verifier_sha = audit_self_no_floats(os.path.abspath(__file__))
    if len(sys.argv) < 2:
        print("Usage: verify_102f_grok.py <certificate.json> [--require-beat-kamieth] [--skip-neg]")
        sys.exit(1)
    cert_path = sys.argv[1]
    req_k = "--require-beat-kamieth" in sys.argv[2:]
    skip_neg = "--skip-neg" in sys.argv[2:]

    with open(cert_path, "rb") as fh:
        raw = fh.read()
    cert_sha = hashlib.sha256(raw).hexdigest()
    cert = json.loads(raw.decode("utf-8"), parse_float=reject_float_token, parse_constant=reject_float_token)

    res = verify_certificate(cert, require_beat_kamieth=req_k)
    print(f"PASS: Clean-room zero-float verification succeeded in {time.time() - t0:.2f}s")
    print(f"  Verifier SHA-256 : {verifier_sha}")
    print(f"  Cert SHA-256     : {cert_sha}")
    print(f"  Degree 2D        : {2 * res['D']} (D = {res['D']}), scale s = {res['s']}")
    print(f"  Gram rows        : {res['total_rows']} across 10 B_3 irreps; simplicial nodes = {res['n_simplicial']}")
    print(f"  Chart 2 tree     : splits={res['c2'][0]}, leaves={res['c2'][1]}, max_depth={res['c2'][2]}")
    print(f"  Chart 1 tree     : splits={res['c1'][0]}, leaves={res['c1'][1]}, max_depth={res['c1'][2]}")
    print(f"  Exact UB (ceil12): {format_decimal_ceil(res['exact_ub'], 12)}")
    print(f"  Claimed UB       : {res['claimed_ub'].numerator}/{res['claimed_ub'].denominator} ({format_decimal_ceil(res['claimed_ub'], 9)})")
    print(f"  Beats Kamieth v2 : {res['beats_kamieth_v2']} (record 367354766/1000000000)")

    if not skip_neg:
        t1 = time.time()
        p, tot = run_negative_controls(cert)
        print(f"PASS: Negative controls {p}/{tot} rejected in {time.time() - t1:.2f}s")


if __name__ == "__main__":
    main()
