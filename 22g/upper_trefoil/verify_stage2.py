#!/usr/bin/env python3
"""Uniform 22g certificate. Python 3.9+, stdlib only, no floating point.

Exact Q(sqrt(2))[t] for diagram tests. For normalized directions, a value
is represented as an exact constant plus t times an interval. See REPORT.md.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations, product
from math import isqrt

T = F(1, 10**6)
RANKS = (1, 6, 4, 0, 2, 5, 7, 3)
PAIRS = ((2, 6), (2, 7), (3, 6), (3, 7))
N = 8


class Rejection(Exception):
    def __init__(self, category, detail):
        self.category = category
        super().__init__(f"{category}: {detail}")


def require(condition, category, detail):
    if not condition:
        raise Rejection(category, detail)


@dataclass(frozen=True)
class Q:
    """a + b sqrt(2). Arguments are integers or fractions."""
    a: F = F(0)
    b: F = F(0)

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __add__(self, other):
        return Q(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Q(self.a * other.a + 2*self.b*other.b,
                 self.a * other.b + self.b * other.a)

    def __truediv__(self, other):
        den = other.a * other.a - 2*other.b*other.b
        return self * Q(F(other.a, den), F(-other.b, den))

    def sign(self):
        if self.a == 0:
            return (self.b > 0) - (self.b < 0)
        result = 1 if self.a > 0 else -1
        if self.a * self.b < 0 and self.a**2 < 2*self.b**2:
            return -result
        return result


ZERO, ONE, ROOT = Q(), Q(1), Q(0, 1)
HALF = Q(F(1, 2))
LIMIT = Q(2, 2)


class Poly:
    """Coefficient tuples in increasing degree, with trailing zeros removed."""
    def __init__(self, *coeff):
        while coeff and coeff[-1] == ZERO:
            coeff = coeff[:-1]
        self.c = coeff

    def __neg__(self):
        return Poly(*(-v for v in self.c))

    def __add__(self, other):
        a, b = self.c, other.c
        size = max(len(a), len(b))
        return Poly(*(x+y for x, y in zip(a+(ZERO,)*(size-len(a)),
                                          b+(ZERO,)*(size-len(b)))))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        out = [ZERO] * (len(self.c)+len(other.c))
        for i, a in enumerate(self.c):
            for j, b in enumerate(other.c):
                out[i+j] = out[i+j] + a*b
        return Poly(*out)

    def sign(self):
        """Return 0 only for an identity. An inconclusive bound is fatal."""
        for j, initial in enumerate(self.c):
            if initial == ZERO:
                continue
            direction = initial.sign()
            margin = initial * Q(direction)
            for k, value in enumerate(self.c[j+1:], start=1):
                margin = margin - value * Q(value.sign() * T**k)
            require(margin.sign() > 0, "polynomial", "inconclusive sign")
            return direction
        return 0


# Outward integer fixed-point arithmetic. The unit is 1/SCALE.
SCALE = 10**36


def ceil_div(a, b):
    return -((-a)//b)


@dataclass(frozen=True)
class Box:
    lo: int
    hi: int

    def __post_init__(self):
        require(self.lo <= self.hi, "interval", "empty interval")

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        return Box(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Box(min(products)//SCALE, ceil_div(max(products), SCALE))

    def __truediv__(self, other):
        require(other.lo > 0, "interval", "denominator can vanish")
        return self * Box(SCALE**2//other.hi, ceil_div(SCALE**2, other.lo))

    def sqrt(self):
        require(self.lo > 0, "length", "edge norm can vanish")
        return Box(isqrt(self.lo*SCALE), isqrt(self.hi*SCALE)+1)


def rational(x):
    x = F(x) * SCALE
    return Box(x.numerator//x.denominator, ceil_div(x.numerator, x.denominator))


def box(x):
    return rational(x.a) + rational(x.b)*rational(2).sqrt()


PARAMETER = Box(0, rational(T).hi)


@dataclass(frozen=True)
class Model:
    """Represents f(t)=base+t*d(t) with d(t) in slope."""
    base: Q
    slope: Box

    @classmethod
    def from_poly(cls, p):
        rest = Box(0, 0)
        for a in p.c[:0:-1]:
            rest = box(a) + PARAMETER * rest
        return cls(p.c[0] if p.c else ZERO, rest)

    def full(self):
        return box(self.base) + PARAMETER * self.slope

    def __neg__(self):
        return Model(-self.base, -self.slope)

    def __add__(self, other):
        return Model(self.base + other.base, self.slope + other.slope)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Model(self.base * other.base,
                     self.slope * other.full() + box(self.base) * other.slope)

    def __truediv__(self, other):
        require(other.base.sign() > 0, "interval", "bad divisor at zero")
        base = self.base / other.base
        return Model(base, (self.slope - box(base) * other.slope) / other.full())

    def sqrt(self, base):
        require(base.sign() > 0 and base*base == self.base,
                "length", "incorrect radical at zero")
        return Model(base, self.slope / (self.full().sqrt() + box(base)))

    def positive(self):
        if self.base == ZERO:
            return self.slope.lo > 0
        return self.full().lo > 0


def add(p, q):
    return (p[0]+q[0], p[1]+q[1])


def sub(p, q):
    return (p[0]-q[0], p[1]-q[1])


def divide(p, divisor):
    return (p[0]/divisor, p[1]/divisor)


def dot(p, q):
    return p[0]*q[0] + p[1]*q[1]


def det(p, q):
    return p[0]*q[1] - p[1]*q[0]


def edges(points):
    return [sub(points[(i+1) % N], points[i]) for i in range(N)]


def vertices(move3=1, move7=1):
    """Physical Cartesian coordinates, not orthogonal coordinates in (u,v)."""
    b = Poly(HALF, Q(3))
    d = Poly(HALF, Q(3, -1))
    f = Poly(Q(0, F(1, 4)), Q(0, 2))
    t = Poly(ZERO, ONE)
    u3 = f - Poly(Q(move3))*t*t
    v7 = f - Poly(Q(move7))*t*t
    uv = [(b, Poly()), (b, b), (Poly(), b), (u3, -t),
          (t, d), (d, d), (d, t), (-t, v7)]
    return [(u + Poly(ROOT)*v, u) for u, v in uv]


def certify_turns(v):
    e = edges(v)
    for i in range(N):
        area = det(e[i-1], e[i])
        require(area.sign() != 0, "turn", f"collinearity at vertex {i}")
        if i in (3, 7):
            require(area.c == (ZERO, ZERO, ZERO, Q(-2)), "turn",
                    f"wrong cubic determinant at vertex {i}")


def crossing_data(v):
    """Compute all intersections and their strict order, without ranks."""
    e = edges(v)
    found = {}
    visits = [[] for _ in v]
    for i, j in combinations(range(N), 2):
        if j-i in (1, N-1):
            continue
        signs = [det(e[k], sub(v[(m+n) % N], v[k])).sign()
                 for k, m in ((i, j), (j, i)) for n in (0, 1)]
        require(0 not in signs, "diagram", f"vertex on supporting line {i,j}")
        if signs[0] == signs[1] or signs[2] == signs[3]:
            continue
        denominator = det(e[i], e[j])
        orientation = denominator.sign()
        require(orientation != 0, "diagram", "nontransverse crossing")
        delta = sub(v[j], v[i])
        for k, numerator in ((i, det(delta, e[j])), (j, det(delta, e[i]))):
            require(numerator.sign() == orientation == (denominator-numerator).sign(),
                    "diagram", f"noninterior crossing on edge {k}")
            visits[k].append((numerator, denominator, (i, j)))
        found[i, j] = orientation
    require(set(found) == set(PAIRS), "diagram", f"unexpected intersections {found}")

    def compare(left, right):
        a, b, _ = left
        c, d, _ = right
        return (a*d-c*b).sign() * b.sign() * d.sign()

    for hits in visits:
        hits.sort(key=cmp_to_key(compare))
        for left, right in zip(hits, hits[1:]):
            require(compare(left, right) < 0, "diagram", "coincident crossings")
    return found, visits


def fox_count(word):
    """Count colorings on arcs from one underpass to the next, cyclically."""
    n = len(word)//2
    equations = {i: {} for i in range(n)}
    current = n-1
    for index, over in word:
        if over:
            equations[index]["over"] = current
        else:
            equations[index]["in"] = current
            current = (current+1) % n
            equations[index]["out"] = current
    require(all(len(row) == 3 for row in equations.values()), "knot", "bad Gauss data")
    return sum(all((colors[row["in"]] + colors[row["out"]] -
                    2*colors[row["over"]]) % 3 == 0 for row in equations.values())
               for colors in product(range(3), repeat=n))


def certify_knot(data, ranks):
    found, visits = data
    word = []
    signs = []
    for i, j in PAIRS:
        signs.append(found[i, j] * (1 if ranks[i] > ranks[j] else -1))
    for k, hits in enumerate(visits):
        for _, _, pair in hits:
            other = sum(pair)-k
            word.append((PAIRS.index(pair), ranks[k] > ranks[other]))
    require(fox_count(word) == 9, "coloring", "expected nine Fox 3-colorings")
    require([i for i, over in word] == [0, 1, 3, 2, 2, 0, 1, 3],
            "knot", "incorrect crossing order")
    reduced = word[:3] + word[5:]
    require([i for i, over in reduced] == [0, 1, 3]*2 and
            all(reduced[i][1] != reduced[i-1][1] for i in range(6)) and
            signs[0] == signs[1] == signs[3] == -signs[2],
            "knot", "curl removal did not give the signed trefoil diagram")
    return " ".join(("O" if over else "U")+str(i) for i, over in word), tuple(signs)


def geometry(v):
    centers = [tuple(map(Model.from_poly, point)) for point in v]
    e = edges(centers)
    # The proposed constants are checked by squaring, not used as estimates.
    lengths = [dot(edge, edge).sqrt(ROOT*HALF if i in (0, 1, 4, 5) else HALF)
               for i, edge in enumerate(e)]
    tangent = [divide(edge, length) for edge, length in zip(e, lengths)]
    normal = [sub(tangent[i], tangent[i-1]) for i in range(N)]
    folds = []
    for center, w in zip(centers, normal):
        h = divide((-w[1], w[0]), dot(w, w))
        folds.append((sub(center, h), add(center, h)))
    return centers, lengths, tangent, normal, folds


def certify_rims(tangent, folds):
    for i in range(N):
        j = (i+1) % N
        for k in (0, 1):
            side = sub(folds[j][1-k], folds[i][k])
            require(dot(tangent[i], side).positive(), "rim", f"panel {i}, side {k}")


def certify_separations(centers, normal, folds):
    # normal[i] points toward the outgoing vertex. Every facing side test is
    # also used to exclude intervening panels below. No sample-based signs.
    inward = set()
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            distances = [dot(normal[i], sub(end, centers[i])) for end in folds[j]]
            if all(d.positive() for d in distances):
                inward.add((i, j))
            else:
                require(all((-d).positive() for d in distances),
                        "separation", f"cannot separate fold {j} from line {i}")
        require((i, (i-1) % N) in inward and (i, (i+1) % N) in inward,
                "reflection", f"incident panels at fold {i}")
    return inward


def certify_layers(inward, ranks):
    require(sorted(ranks) == list(range(N)), "ranks", "ranks must be a permutation")
    tests = []
    failures = []
    for i in range(N):
        low, high = sorted((ranks[i-1], ranks[i]))
        for j in range(N):
            if low < ranks[j] < high:
                if (i, j) not in inward or (i, (j+1) % N) not in inward:
                    failures.append((i, j))
                tests.append((i, j))
    require(not failures, "layer", f"failed (fold, panel) checks {failures}")
    return tests


def length_identity(v):
    # All four displaced edges receive the same squared normal correction.
    b = Poly(HALF, Q(3))
    c = Poly(HALF, Q(2, -1))
    a = Poly(HALF, Q(4))
    d = Poly(HALF, Q(4, -1))
    linear = [Poly(ROOT)*b]*2 + [a, d] + [Poly(ROOT)*c]*2 + [d, a]
    correction = Poly(ZERO, ZERO, ZERO, ZERO, Q(2))
    for i, (edge, nominal) in enumerate(zip(edges(v), linear)):
        extra = correction if i in (2, 3, 6, 7) else Poly()
        require(nominal.sign() > 0 and
                not (dot(edge, edge)-nominal*nominal-extra).c,
                "identity", f"squared length of edge {i}")
    require(sum(linear, Poly()).c == (LIMIT, Q(12, 8)),
            "identity", "nominal perimeter")


def certify_length(lengths, upper=24):
    total = sum(lengths, Model(ZERO, Box(0, 0)))
    require(total.base == LIMIT and total.slope.lo > 23*SCALE and
            total.slope.hi < upper*SCALE, "length", "excess bound")
    require((Q(27) - (LIMIT+Q(upper*T))*(LIMIT+Q(upper*T))).sign() > 0,
            "length", "comparison with 3 sqrt(3)")
    return total


def reject(label, category, function, *args):
    try:
        function(*args)
    except Rejection as error:
        require(error.category == category, "control", f"{label}: wrong failure {error}")
        print(f"REJECT  {label} ({error})")
    else:
        raise Rejection("control", f"{label} passed unexpectedly")


def negative_controls(v, data, model, inward):
    centers, lengths, tangent, normal, folds = model
    first = edges(vertices(0, 0))
    for index in (3, 7):
        require(not det(first[index-1], first[index]).c and
                dot(first[index-1], first[index]).sign() < 0,
                "control", "stage 1 must actually backtrack")
    reject("stage 1 passed to stage 2 length identity", "identity", length_identity, vertices(0, 0))
    reject("unshifted stage 1", "turn", certify_turns, vertices(0, 0))
    reject("only V3 moved", "turn", certify_turns, vertices(1, 0))
    reject("only V7 moved", "turn", certify_turns, vertices(0, 1))
    zero = [(Poly(*(x.c[:1])), Poly(*(y.c[:1]))) for x, y in v]
    zc, _, _, zn, zf = geometry(zero)
    endpoints = [tuple(tuple(x.base for x in point) for point in zf[i]) for i in (0, 3)]
    require(endpoints == [((ZERO, ZERO), (ONE, ONE)),
                          ((ZERO, ZERO), (ROOT*HALF, ROOT*HALF))],
            "control", "expected fold 3 strictly contained in fold 0 at the limit")
    reject("limit t=0", "separation", certify_separations, zc, zn, zf)
    repeated = list(folds)
    repeated[3] = folds[0]
    reject("coincident closed segments", "separation",
           certify_separations, centers, normal, repeated)
    crossed = list(folds)
    crossed[1] = (folds[0][1], folds[1][1])
    reject("collapsed side", "rim", certify_rims, tangent, crossed)
    reject("duplicate ranks", "ranks", certify_layers, inward, (1, 6, 4, 0, 2, 5, 7, 1))
    bad = (6, 1, 4, 0, 2, 5, 7, 3)
    # The erroneous order at fold 2 causes a genuine incidence.
    polygon = folds[7]+folds[0]
    margins = [det(sub(a, b), sub(centers[2], b))
               for a, b in zip(polygon, polygon[1:]+polygon[:1])]
    require(bad[1] < bad[7] < bad[2] and
            (all(d.positive() for d in margins) or all((-d).positive() for d in margins)),
            "control", "fold 2 midpoint should be inside panel 7")
    reject("swap ranks 0 and 1", "layer", certify_layers, inward, bad)
    # This order passes the geometric checks but makes the projection an unknot.
    # Its word U0 O1 O3 U2 O2 O0 U1 U3 has only constant colorings.
    unknot = (0, 2, 3, 4, 5, 6, 7, 1)
    certify_layers(inward, unknot)
    reject("valid layers with trivial knot", "coloring", certify_knot, data, unknot)
    reject("all crossings first met under", "coloring", certify_knot, data, tuple(range(8)))
    reject("false excess below 23t", "length", certify_length, lengths, 23)


def main():
    v = vertices()
    certify_turns(v)
    print("PASS  all eight turns, including det(E2,E3) = det(E6,E7) = -2 t^3")
    data = crossing_data(v)
    print("PASS  20 nonadjacent pairs, four distinct transverse double points")
    model = geometry(v)
    centers, lengths, tangent, normal, folds = model
    certify_rims(tangent, folds)
    inward = certify_separations(centers, normal, folds)
    print("PASS  16 positive sides, 56 directed separations, 28 disjoint closed pairs")
    for ranks in (RANKS, tuple(7-r for r in RANKS)):
        tests = certify_layers(inward, ranks)
        require(len(tests) == 16, "layer", "intermediate comparison count")
        word, signs = certify_knot(data, ranks)
        print(f"PASS  16 intermediate panels, {word}, signs {signs}, Fox count 9")
    length_identity(v)
    print("PASS  squared lengths: extra 2 t^4 on 2,3,6,7 only; nominal slope 12+8 sqrt(2)")
    total = certify_length(lengths)
    lower, upper = total.slope.lo, total.slope.hi
    print(f"PASS  (L - (2+2 sqrt(2)))/t in [{lower}, {upper}] / 10^36")
    witness = box(total.base) + rational(F(1, 10**12))*total.slope
    unit = SCALE//10**15
    print(f"PASS  L(10^-12) in [{witness.lo//unit}, {ceil_div(witness.hi, unit)}] / 10^15")
    negative_controls(v, data, model, inward)
    print("PASS  stage 2 for every 0 < t <= 10^-6, both mirrors, all controls")


if __name__ == "__main__":
    main()

