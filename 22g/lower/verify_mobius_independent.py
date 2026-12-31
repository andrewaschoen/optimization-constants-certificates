"""Supplemental decimal intervals for use in verify_annulus_audit.py."""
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
    """Outward-rounded Decimal interval [l, u]."""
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
        o = o if isinstance(o, DI) else DI(o)
        return o - self

    def __mul__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        lo_vals = [
            _fl(lambda: self.l * o.l), _fl(lambda: self.l * o.u),
            _fl(lambda: self.u * o.l), _fl(lambda: self.u * o.u),
        ]
        hi_vals = [
            _ce(lambda: self.l * o.l), _ce(lambda: self.l * o.u),
            _ce(lambda: self.u * o.l), _ce(lambda: self.u * o.u),
        ]
        return DI(min(lo_vals), max(hi_vals))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, DI) else DI(o)
        if o.l <= 0:
            raise ValueError(f"Division by non-positive interval {o}")
        lo_vals = [
            _fl(lambda: self.l / o.l), _fl(lambda: self.l / o.u),
            _fl(lambda: self.u / o.l), _fl(lambda: self.u / o.u),
        ]
        hi_vals = [
            _ce(lambda: self.l / o.l), _ce(lambda: self.l / o.u),
            _ce(lambda: self.u / o.l), _ce(lambda: self.u / o.u),
        ]
        return DI(min(lo_vals), max(hi_vals))

    def __rtruediv__(self, o):
        return DI(o) / self

    def sq(self):
        if self.l >= 0:
            return DI(_fl(lambda: self.l * self.l), _ce(lambda: self.u * self.u))
        if self.u <= 0:
            return DI(_fl(lambda: self.u * self.u), _ce(lambda: self.l * self.l))
        m = max(-self.l, self.u)
        return DI(Decimal(0), _ce(lambda: m * m))

    def sqrt(self):
        if self.l < 0:
            raise ValueError(f"sqrt of negative interval {self}")
        return DI(_fl(lambda: self.l.sqrt()), _ce(lambda: self.u.sqrt()))

    def pos(self):
        return DI(max(self.l, Decimal(0)), max(self.u, Decimal(0)))


def dmax(a: DI, b: DI) -> DI:
    return DI(max(a.l, b.l), max(a.u, b.u))


def dmin(a: DI, b: DI) -> DI:
    return DI(min(a.l, b.l), min(a.u, b.u))


def atan_di(x: DI, n_terms: int = 20) -> DI:
    """Alternating series enclosure for atan(x), 0 < x < 1."""
    s_lo = DI(0)
    s_hi = DI(0)
    for k in range(n_terms):
        term = (x ** (2 * k + 1) if False else None)
    # compute iteratively
    xp = x
    x2 = x.sq()
    acc = DI(0)
    for k in range(n_terms):
        t = xp / (2 * k + 1)
        if k % 2 == 0:
            acc = acc + t
        else:
            acc = acc - t
        xp = xp * x2
    # next term has sign (-1)^n_terms; add conservative remainder [-next.u, next.u]
    rem = xp / (2 * n_terms + 1)
    return DI(_fl(lambda: acc.l - rem.u), _ce(lambda: acc.u + rem.u))


def sin_di(x: DI, n_terms: int = 12) -> DI:
    """Alternating Taylor enclosure for sin(x), 0 <= x <= 1."""
    xp = x
    x2 = x.sq()
    fact = 1
    acc = DI(0)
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
