"""Replay the 14-strip remainder bound for the tight knot constant (22a)."""
import argparse
import hashlib
import json
import runpy
from pathlib import Path
from fractions import Fraction as F
from math import isqrt

ROOT = Path(__file__).resolve().parent

def check(ok):
    if not ok:
        raise ArithmeticError("check failed")

def data(name, digest):
    raw = (ROOT / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit("SHA-256 mismatch: " + name)
    return raw

data("verify_c22a_v1.py", "74854aff57ea53d84038a5471379c432b44e1d7e0db430b6373a1bbb83aecbf3")
v = runpy.run_path(str(ROOT / "verify_c22a_v1.py"))
obj = v["parse_certificate"](data("upper.json", "de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935").decode())
d, z = obj["D"], obj["Z"]
f = [v["chebyshev_to_power"](obj["f_int"])]
p = v["chebyshev2_to_power"](obj["P_int"])
phi = v["build_phi2"](obj["Q_int"], d)
a, u = v["build_a2_u4"](phi)
e = v["divide_by_one_minus_x"](v["build_k64"](f, a, u, d))

# The three functions below reproduce the arithmetic of the two original workers.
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

def box_gain(jx, kx, jy, ky, dx=8, dy=8):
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


# At ky=10 these are adjacent strips with disjoint interiors. At kx=2
# the four x intervals partition [-1,1] up to shared endpoints.
BOXES = [(jy, jx, 8 if jy >= 1017 else 7)
         for jy in range(1023, 996, -2) for jx in (-3, -1, 1, 3)]
PARTS = (
    ("results_part1.json", "64c39d6d5ada3e648f252be36b9ce4d34dfd75aa68aa1a813d06bb07c5f597b2"),
    ("results_part2.json", "b7939c9cbfd7a744b8f6c769c4c5bc1aa3a81d00b4787dd5d3e2053e300fd0e9"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--summary", action="store_true", help="check the saved totals only")
    mode.add_argument("--sample", action="store_true", help="recompute one box at each depth")
    args = parser.parse_args()
    saved = {}
    for name, digest in PARTS:
        for row in json.loads(data(name, digest), parse_float=str):
            key = row["jy"], row["jx"], row["d"]
            check(key not in saved)
            g = F(int(row["num"]), int(row["den"]))
            check(g >= 0 and 0 <= row["cells"] <= 4**row["d"])
            saved[key] = (g, row["cells"])
    check(len(saved) == 56 and set(saved) == set(BOXES))
    if args.summary:
        selected = []
    elif args.sample:
        selected = [(997, -1, 7), (1019, 1, 8)]
    else:
        selected = BOXES
    for jy, jx, depth in selected:
        got = box_gain(jx, 2, jy, 10, dx=depth, dy=depth)
        if got != saved[jy, jx, depth]:
            raise SystemExit(f"Box mismatch at jy={jy}, jx={jx}, depth={depth}")
        print(f"Matched jy={jy}, jx={jx}, depth={depth}, cells={got[1]}", flush=True)
    print(f"Recomputed {len(selected)} of {len(saved)} boxes. Summing all 56 saved fractions.")
    total = sum(g for g, _ in saved.values())
    count = sum(c for _, c in saved.values())
    check(count == 1525092 and total == F(231339650250152, 10**24))
    vol = v["volume_over_pi"](f[0], d, v["beta_table"](obj["deg_F"] + 2))
    ell = F(150047513794468663, 10**18) + total
    pi_hi = v["pi_upper_bound"]()
    v["check_final_inequality"](vol, ell, pi_hi, 85688308144112, 10**13)
    limit = v["bound_for_display"](vol, ell, pi_hi, 13)
    check(limit == F(85688308144112, 10**13))
    print(f"Cells passing the distance test: {count}. Total gain: {total}.")
    print("Strict ceiling: " + v["decimal_string"](limit, 13))
    print("At 14 decimal places: " + v["decimal_string"](v["bound_for_display"](vol, ell, pi_hi, 14), 14))


if __name__ == "__main__":
    main()
