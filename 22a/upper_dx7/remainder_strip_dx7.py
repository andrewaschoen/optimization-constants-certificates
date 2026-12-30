"""Expanded exact-rational post-check for Gu's square-root minorant across disjoint high-y strips."""
from fractions import Fraction as F
from math import isqrt
import runpy, hashlib

def check(ok):
    if not ok:
        raise ArithmeticError('check failed')

def data(name, digest):
    raw = open(name, 'rb').read()
    check(hashlib.sha256(raw).hexdigest() == digest)
    return raw

data('verify_c22a_v1.py', '74854aff57ea53d84038a5471379c432b44e1d7e0db430b6373a1bbb83aecbf3')
v = runpy.run_path('verify_c22a_v1.py')
obj = v['parse_certificate'](data('upper.json', 'de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935').decode())
d, z = obj['D'], obj['Z']
f = [v['chebyshev_to_power'](obj['f_int'])]
p = v['chebyshev2_to_power'](obj['P_int'])
phi = v['build_phi2'](obj['Q_int'], d)
a, u = v['build_a2_u4'](phi)
e = v['divide_by_one_minus_x'](v['build_k64'](f, a, u, d))

def sub(c, j, k):
    q = [c[-1]]
    for i, h in enumerate(reversed(c[:-1]), 1):
        q = [x * j + y for x, y in zip(q + [0], [0] + q)]
        q[0] += h << (k * i)
    return q

def parts_box(net, den, jx, kx, jy, ky, dx=6, dy=6):
    m, n = len(net) - 1, len(net[0]) - 1
    yn = [sub(col, jy, ky) for col in zip(*net)]
    xy = [sub(row, jx, kx) for row in zip(*yn)]
    den <<= ky * m + kx * n
    err = 0
    for _ in range(2):
        while len(xy) > 1:
            more = sum(map(abs, xy[-1]))
            if (err + more) * 10**15 > den:
                break
            err += more
            xy.pop()
        xy = list(map(list, zip(*xy)))
    m, n = len(xy) - 1, len(xy[0]) - 1
    scale = dx * n + dy * m
    out = {}
    for i in range(1 << dx):
        rows = [sub(c, 2 * i + 1 - (1 << dx), dx) for c in xy]
        cols = list(zip(*rows))
        for j in range(1 << dy):
            h = [sub(c, 2 * j + 1 - (1 << dy), dy) for c in cols]
            center = h[0][0]
            radius = sum(sum(map(abs, c)) for c in h) - abs(center) + (err << scale)
            out[i, j] = F(center - radius, den << scale), F(center + radius, den << scale)
    return out

def box_gain(jx, kx, jy, ky, dx=6, dy=6):
    E = parts_box(e, 32 * d**4, jx, kx, jy, ky, dx, dy)
    P = parts_box(p, z, jx, kx, jy, ky, dx, dy)
    G = parts_box(phi, 2 * d, jx, kx, jy, ky, dx, dy)
    gain = F(0)
    cells = 0
    r_lo = (F(1) + F(jx - 1, 1 << kx)) / 2
    dr = F(1, 1 << (kx + dx))
    w_lo = (F(1) + F(jy - 1, 1 << ky)) / 2
    dw = F(1, 1 << (ky + dy))
    for (i, j), (lo, hi) in E.items():
        if lo <= 0 or G[i, j][0] <= 0:
            continue
        pl, ph = P[i, j]
        if pl <= 0:
            continue
        k = 10**16
        L = F(isqrt(lo.numerator * k * k // lo.denominator), k)
        U = F(isqrt(hi.numerator * k * k // hi.denominator) + 1, k)
        t0, t1 = L * pl * pl, U * ph * ph
        dist = max(0, 1 - t1, t0 - 1)
        if not dist:
            continue
        cells += 1
        r0 = r_lo + i * dr
        r1 = r0 + dr
        r1mr_min = min(r0 * (1 - r0), r1 * (1 - r1))
        if r1mr_min <= 0:
            continue
        w1 = w_lo + (j + 1) * dw
        one_m_w = F(1) - w1
        if one_m_w <= 0:
            continue
        val = 2 * dr * dw * (r1mr_min**2) * one_m_w * G[i, j][0] * L * (dist**2) * (2 + t0)
        gain += F(val.numerator * 10**24 // val.denominator, 10**24)
    return gain, cells

# Disjoint boxes at kx=2 (jx in {-3,-1,1,3} covering all x in [-1,1]) and ky=10 (jy = 1023, 1021, ..., 1009)
total_gain = F(0)
total_cells = 0
for jy in [1023, 1021, 1019, 1017, 1015, 1013, 1011, 1009, 1007]:
    row_gain = F(0)
    row_cells = 0
    d_xy = 7 if jy >= 1017 else 6
    for jx in [-3, -1, 1, 3]:
        g, c = box_gain(jx, 2, jy, 10, dx=d_xy, dy=d_xy)
        row_gain += g
        row_cells += c
    total_gain += row_gain
    total_cells += row_cells
    print(f"jy={jy:4d}: cells={row_cells:3d} row_gain={float(row_gain):.6e}", flush=True)

vol = v['volume_over_pi'](f[0], d, v['beta_table'](obj['deg_F'] + 2))
ell = F(150047513794468663, 10**18) + total_gain
limit = v['bound_for_display'](vol, ell, v['pi_upper_bound'](), 13)
print(f"TOTAL: cells={total_cells}, gain={float(total_gain):.6e}")
print(f"Merged PR #1643:    8.568830824320")
print(f"Codex remainder:    8.5688308233495")
print(f"NEW strict ceiling: {v['decimal_string'](limit, 13)}")
