"""Separate fixed-point checks for the new scalar inequalities.
See Annulus.md for the retained estimates and their rational checks.
"""
from fractions import Fraction
from math import isqrt

SCALE = 10**18


def floor_ratio(n, d):
    if d <= 0:
        raise ArithmeticError("expected a positive divisor")
    return n // d


def ceil_ratio(n, d):
    return -floor_ratio(-n, d)


class I:
    def __init__(self, val, upper=None):
        if upper is not None:
            if val > upper:
                raise ArithmeticError("empty interval")
            self.lo, self.hi = val, upper
        elif isinstance(val, I):
            self.lo, self.hi = val.lo, val.hi
        else:
            if not isinstance(val, (int, str, Fraction)):
                raise TypeError("only exact input")
            v = Fraction(val) * SCALE
            self.lo = floor_ratio(v.numerator, v.denominator)
            self.hi = ceil_ratio(v.numerator, v.denominator)

    def __repr__(self):
        return f"[{self.lo}, {self.hi}] / {SCALE}"

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        v = I(other)
        return I(self.lo + v.lo, self.hi + v.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-I(other))

    def __rsub__(self, other):
        return I(other) + (-self)

    def __mul__(self, other):
        v = I(other)
        numerators = [x*y for x in (self.lo, self.hi) for y in (v.lo, v.hi)]
        return I(floor_ratio(min(numerators), SCALE), ceil_ratio(max(numerators), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        v = I(other)
        pairs = [(x*SCALE, y) for x in (self.lo, self.hi) for y in (v.lo, v.hi)]
        return I(min(floor_ratio(*p) for p in pairs), max(ceil_ratio(*p) for p in pairs))

    def __rtruediv__(self, other):
        return I(other) / self


def sq(x):
    return I(x)*I(x)


def rt(x):
    x = I(x)
    if x.lo < 0:
        raise ArithmeticError("negative lower endpoint")
    lo, hi = isqrt(x.lo*SCALE), isqrt(x.hi*SCALE)
    return I(lo, hi + int(hi*hi < x.hi*SCALE))


def enclose(a, b):
    return I(min(a.lo, b.lo), max(a.hi, b.hi))


def trig(x, odd):
    x = I(x)
    if x.lo < 0 or x.hi > 2*SCALE:
        raise ArithmeticError("trigonometric input outside [0,2]")
    term = x if odd else I(1)
    partial = term
    for j in range(1, 14):
        n = 2*j + int(odd)
        term = -term * sq(x) / (n*(n-1))
        previous, partial = partial, partial + term
    return enclose(previous, partial)


def sin(x):
    return trig(x, True)


def cos(x):
    return trig(x, False)


def tan(x):
    return sin(x)/cos(x)


def atan(x):
    x = I(x)
    if x.lo < 0 or x.hi > SCALE//2:
        raise ArithmeticError("arctangent input out of range")
    power = partial = x
    for j in range(1, 22):
        power = -power*sq(x)
        previous, partial = partial, partial + power/(2*j+1)
    return enclose(previous, partial)


def gt(x, y, label):
    gap = I(x)-I(y)
    if gap.lo <= 0:
        raise ArithmeticError(f"{label}: lower gap not positive, {gap}")


def small_abs(x, limit, label):
    gt(limit, x, label)
    gt(limit, -x, label)


pi = 16*atan(I(1)/5) - 4*atan(I(1)/239)
k = 2*rt(3)/pi
F = k*atan(rt(k-1))-rt(k-1)
T = I("3.363")
K = 2*T+4*F
m = rt(3)-2*F
S = K-4*m
S0 = S-2*F


def q(z):
    return cos(z)/(1+sin(z))


def h(z):
    return k*I(z)+2*q(z)-m


def qp(z):
    return -(1+sq(q(z)))/2


def hp(z):
    return k+2*qp(z)


def selection():
    gt(".055754", S, "total")
    gt(".012761", S0, "remainder")
    gt("3.09", (T+2*F)/k, "oscillation")
    gt("1.96", rt(1+sq(T/2)), "length")
    gt(2*cos(".570"), "1.6838", "normal")
    gt(2*cos(".315"), "1.901", "alternating")
    gt("3.350", K-k*pi, "end")
    gt(I("3.40")+I("3.335"), 2*T, "small crossing")
    gt(h(".70"), ".01314", "lower angle")
    gt(h("1.25"), ".01284", "upper angle")
    z = I("1.872")
    gt(z, 2*cos(".36"), "small z")
    gt(1/z, ".534", "inverse z")
    gt("3.5", rt(sq(z)*(1+sq(".36"))-1)+I(".36")+z-1/z, "denominator")
    gt(2*sq(I(".534")-I(".36"))/I("3.5"), ".017", "excess")
    gt(rt(1+sq(".36")), "1.062", "small length")
    y = I("1.25")
    gt(I("2.062")*cos((y-pi/6)/2)-k*(y+pi/6)+2*F, ".0148", "improved chord")
    gt(h("1.50"), ".03575", "cap test")
    gt(h("1.35"), ".020004", "cap companion")
    gt("3.615071", (K+I("7.5")*I(".055754"))/2, "near upper")
    gt(h("1.50")+h(".60"), ".063", "far")
    gt(2*cos(".5")-T/2, ".073", "depth")
    gt(2*h("1.16"), ".01339", "min high angle")
    gt(2*cos(".275")-I(".028")*tan("1.25"), T/2, "other near")
    print("PASS selection, small shear, near and depth changes", S, S0)


def shear():
    gt(".931", 2*q(".70"), "M(.70)")
    gt(q(".70")-cos("1.40")/sin("1.40"), ".292", "test tilt")
    gt(q("1.25"), ".161", "q range")
    gt(2*I(".161")/(1+sq(".161")+I(".44")*I(".161")), ".29", "quadratic")
    gt(I(".29")*sq(".22"), S0, "tilt budget")
    for z in [I(".70"), I("1.25")]:
        gt(t*(sin(z)+cos(z)*tan(".70")), "2.15", "near length")
        gt(W*cos(z)+v*sin(z), "1.90", "inner length")
    gt(".081", I("2.15")-rt(sq("2.15")-sq(".4"))+I("1.90")-rt(sq("1.90")-sq(".4")), "radial")
    gt(R*cos("1.25")-v*sin("1.25"), "-.052", "negative allowance")
    gt(R*cos("1.16")-v*sin("1.16"), 0, "reverse radial")
    gt("5.5", t*tan("1.25"), "depth cost")
    gt(I("81.1")*I(".07"), 46*(k-1), "absorption")
    gt(".063", (1+sq("1.4")+sq(".4"))/(4*I("43.3")*I(".29")), "upper")
    print("PASS shear and radial supports")


def hessian():
    gt(I("43.3")/2-R, "19.10", "cosine coefficient")
    gt((I("43.3")/2-W)*cos("1.25")-v, 0, "b curvature")
    gt(I("19.10")*cos("1.16")+v*sin(".70"), 8, "y curvature c")
    gt(I("22.75")*cos("1.16"), 8, "y curvature d")
    gt("6.3", 1/sq(cos("1.16")), "w")
    gt("2.92", sq(t*sin("1.25")), "mixed")
    rows = [
        ("1","3","1.25","3.45","0","1.31",None),
        ("3","4","1.25","3.45","1.59","2.82",None),
        ("4","4.8","1.23","3.80","2.07",".87",pi/3),
        ("4.8","5.5","1.21","4.20","2.47","2.32",I("1.09")),
        ("5.5","6.3","1.18","4.77","2.90","9.41",I("1.13"))]
    for row in rows:
        l, u, x, a, c, margin = map(I, row[:6])
        y = row[6]
        if y is not None:
            if row[0] != "4":  # sec^2(pi/3)=4 exactly
                gt(l, 1/sq(cos(y)), "y threshold")
            gt(h(y)+h(x), ".012761", "price sublevel")
        gt(I("19.10")*cos(x)-I("2.7")*sin(x), a, "xx c")
        gt(I("22.75")*cos(x)-I("3.6")*sin(x), a, "xx d")
        if c.lo:
            gt(I("3.6")*cos(x)*rt(l-1), c, "yy extra")
        gt(a*(8+c*l)-I("2.92")*sq(l), 0, "left determinant")
        gt(a*(8+c*u)-I("2.92")*sq(u), margin, "right determinant")
    print("PASS price sublevel and five determinant rows")


t, lam, v, gamma = map(I, ("1.8","1.7",".9",".4"))
R = rt(sq(1+lam)-sq(v))
W = rt(4-sq(t))+R


def plane(forward):
    if forward:
        data = ("1.052",".992",".854",".2686",".001",".003",".017",".2570")
    else:
        data = ("1.052",".815","1.058",".0831",".001",".007",".003",".0770")
    b,c,d,lower,gb,gc,gd,floor = map(I,data)
    x,y = (c,d) if forward else (d,c)
    gt(x,y,"order")
    gt(".012761",h(c)+h(d),"test point")
    z = sin(x)+cos(x)*tan(y)
    zx = cos(x+y)/cos(y)
    zy = cos(x)/sq(cos(y))
    zc,zd = (zx,zy) if forward else (zy,zx)
    price = (t*z+W*cos(b)+R*cos(c)+v*(sin(b)-sin(c))+q(d)+q(b)
             +rt(3)+k*c-2*F-2*T-2*lam*(q(b)+q(c)))
    j = price+45*(h(b)+h(c)+h(d)-S0)+gamma*(q(b)+q(x))-I(".085")
    db = -W*sin(b)+v*cos(b)+(1-2*lam+gamma)*qp(b)+45*hp(b)
    dc = t*zc-R*sin(c)-v*cos(c)+k-2*lam*qp(c)+45*hp(c)
    dd = t*zd+qp(d)+45*hp(d)
    if forward:
        dc = dc+gamma*qp(c)
    else:
        dd = dd+gamma*qp(d)
    gt(j,lower,"plane value")
    small_abs(db,gb,"gradient b")
    small_abs(dc,gc,"gradient c")
    small_abs(dd,gd,"gradient d")
    gt(lower-I(".55")*(gb+gc+gd), floor, "plane over domain")
    gt(floor, ".115" if forward else ".063", "final contradiction")
    print("PASS", "c>=d" if forward else "d>=c", j, db, dc, dd)


if __name__ == "__main__":
    selection()
    shear()
    hessian()
    plane(True)
    plane(False)
