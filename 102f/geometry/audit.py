"""Exact checks of scalar inequalities in the cube-overlap argument.

Run python3 -IB audit.py. No data files or third-party packages.
The proof uses only the real-variable inequalities. This program checks
the indicated arithmetic independently. It does not check the geometry.
"""
from fractions import Fraction as F
from math import comb
from collections import Counter
import ast


class P(tuple):
    def __new__(cls, co):
        if isinstance(co, (int, F)):
            co = [co]
        a = list(map(F, co))
        while len(a) > 1 and not a[-1]:
            a.pop()
        return super().__new__(cls, a)

    def __add__(self, other):
        b = P(other)
        a = list(self) + [F(0)] * max(0, len(b) - len(self))
        for i, t in enumerate(b):
            a[i] += t
        return P(a)

    __radd__ = __add__

    def __neg__(self):
        return P(-t for t in self)

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = P(other)
        a = [F(0)] * (len(self) + len(b) - 1)
        for i, s in enumerate(self):
            for j, t in enumerate(b):
                a[i+j] += s*t
        return P(a)

    __rmul__ = __mul__

    def __pow__(self, n):
        n = P(n)
        if len(n) != 1 or n[0].denominator != 1 or not 0 <= n[0] <= 10:
            raise ValueError(n)
        a = P(1)
        for _ in range(int(n[0])):
            a *= self
        return a

    def __truediv__(self, other):
        b = P(other)
        if len(b) != 1:
            raise ValueError("clear the denominator explicitly")
        return self * (1 / b[0])

    def derivative(self):
        return P([i*v for i, v in enumerate(self) if i] or [0])


x = P([0, 1])
names = dict(x=x, D=P(4)/27, U=P(8)/27, L=P(1)/6, E=P(2)/27-P(7)/100)
functions = {'diff': lambda z: z.derivative()}


def read(expr, variable=x):
    """Parse just rational polynomial arithmetic. Convert decimal text exactly."""
    def visit(t):
        if isinstance(t, ast.Constant):
            return P(F(ast.get_source_segment(expr, t)))
        if isinstance(t, ast.Name):
            return variable if t.id == 'x' else names[t.id]
        if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.USub):
            return -visit(t.operand)
        if isinstance(t, ast.BinOp):
            operation = {ast.Add: P.__add__, ast.Sub: P.__sub__,
                         ast.Mult: P.__mul__, ast.Div: P.__truediv__,
                         ast.Pow: P.__pow__}[type(t.op)]
            return operation(visit(t.left), visit(t.right))
        if isinstance(t, ast.Call) and len(t.args) == 1 and not t.keywords:
            return functions[t.func.id](visit(t.args[0]))
        raise ValueError(t)
    return visit(ast.parse(expr, mode='eval').body)


def define(name, formula):
    functions[name] = lambda v: read(formula, v)


define('f', 'x*(1-x/2)**2')
define('g', '(2-x)*x**2/4')
define('b', '(.5-x)**2/3')           # quadratic piece
define('q', '(.5-2*x)**2/3')         # strip piece
define('v', 'g(x)+(1-x)**2/6')
define('j', '(1-x)**2/6')
define('k', '.04-.1*x')
define('a', '11/108-x/8-x**2/48+x**3/32')
define('gap', 'x*(15/16-x/4-5*x*x/4)/3')
define('l', 'x/3-x*x/24')
define('w', '(x+L)*(1-x/2)**2')
define('u', '(2-x)*(x+L)**2/4')
define('r', '(5/3-x)*u(x)+(2-x)*(7/6-x)**2/12')  # numerator
define('h', '(1+x)**4/4-(2*x*x+L)*(x+5/6)')       # numerator
define('m', '1.5*x*(.5-x)+b(x)')


def bernstein(p, left, right):
    t = P([left, right-left])
    poly = P(0)
    for z in reversed(p):
        poly = poly*t + z
    n = len(poly)-1
    return [sum(poly[j]*comb(i, j)/comb(n, j) for j in range(i+1))
            for i in range(n+1)]


stats = Counter()
errors = []


def prove(p, lo, hi, strict, depth=0):
    c = bernstein(p, lo, hi)
    if min(c) > 0 or (not strict and min(c) == 0):
        stats['leaves'] += 1
        stats['depth'] = max(stats['depth'], depth)
        return True
    if min(c[0], c[-1]) < 0 or depth >= 14 or lo == hi:
        return False
    mid = (lo + hi)/2
    return prove(p, lo, mid, strict, depth+1) and prove(p, mid, hi, strict, depth+1)


def block(label, lines):
    n = 0
    for s in lines.strip().splitlines():
        s = s.strip()
        if not s or s.startswith('#'):
            continue
        lo, hi, rel, expr = s.split(maxsplit=3)
        p = read(expr)
        if rel == '=':
            ok = p == P(0)
        else:
            if rel not in ('>', '>='):
                raise ValueError(rel)
            ok = prove(p, F(lo), F(hi), rel == '>')
        if not ok:
            errors.append((label, s))
            print("FAIL", label, s, flush=True)
        n += 1
    print(label, n, "checks", flush=True)
    stats['checks'] += n


block("Projection and gap", """
0 .5 >= gap(x)-x/6
0 .42 >= gap(x)-.2*x
.28 .5 >= gap(x)-.07
.3 .5 > gap(x)-2/27
0 .3 >= gap(x)-x/4
0 .5 > gap(x)+b(x)-2/27
0 .25 >= 1/12-L*x*(2-x)-q(x)
0 .5 >= b(x)-k(x)
0 .5 = b(x)+.2*x-.07-(x-1/5)**2/3
0 .5 = b(x)+.1*x-.0425-(x-7/20)**2/3
0 .042 > .0825-.1*x-.07
.042 .5 > .0825-.1*x-b(x)
0 .5 >= 4-2*x-(1.25-x/2)**2-.25-3*7/12
0 .534 >= 4-2*x-(1.25-x/2)**2-.25-3/2
0 .8 >= 4-2*x-(1.25-x/2)**2-.25-3*.475
""")

block("Distribution", """
0 0 > U-.21
0 0 > U-D-.14
0 .5 = f(x)+3*b(x)-.25-x**3/4
0 .75 > .187-v(x)
.75 1 > U-v(x)-k(2*x-2)
1 1.2 > U-g(x)-k(2*x-2)
0 .1 > D-g(x)-.14
.1 .5 > D-v(x)
.5 1 >= diff(v(x))
0 1 = v(1-x/2)-D-a(x)
0 1 = j(x)-a(x)-(x-2/3)**2*(7/48-x/32)
0 .4 > .11-.1*x-a(x)
0 1 >= -diff(a(x))
0 1 > .13+diff(a(x))
.6 1 > .117+diff(a(x))
.4 1 >= .11-.1*x-j(x)
0 0 > .00453-a(.8)
.1 .2 > x/6-.00453-.117*x
.2 .5 > x/6-.00453-.13*x
0 0 > -a(.9)
.4 .7 >= .8-x-(1-x)**2
0 .3 >= .01+.1*x-x*x/30-x*x/6
0 .1 > .08-.2*.1-j(.8)
.8 1 >= .1*(1-x)-j(x)
0 0 > .21-D
0 0 > 2*.04-.07
""")

block("Area", """
0 0 > .326-D-L/16-L
0 0 > .386-U-1/12
0 0 > .391-U+.08-L
0 0 > .386-(2+L)**3/27
0 .5 > .386-w(x)-2*b(x)
.25 .5 > .386-x*(2+L-x)**2/4-2*b(x)
0 .5 > (.386-w(x)-k(x)-b(x))*(x+L)-.01
0 0 > .386-(2+L)**3/27+.01-.015
0 0 > .391-.5*(1+L)**2/4-D-.07
0 .5 >= 3/14*(5/3-x)-r(x)
.5 1 > (.242+j(2-2*x))*(5/3-x)-r(x)
.8 1 > (.242+.07+k(2-2*x))*(5/3-x)-r(x)
1 1.25 > (.242+.12+2*(7/12-.4)*(x-1))*(5/3-x)-r(x)
0 0 > .391-D-.242
0 0 > U+.09-.386
0 0 > U+.095-.391
0 0 > U+.19-.326-1/8
0 0 > U+3*.095-3*L
0 0 > U+2*.095-2*L-D
0 0 > U+.095-D-.07-L
0 0 > .079-D+.07
0 0 > .079-L+.095
0 0 > 14/27-4*.095-.079
0 2 > 14/27-x*L-.095-(3-x)*.09-(2-x)*.07
0 1 > 14/27-x*L-(4-x)*.09-(1-x)*.07-D+.07
""")

block("Reduced requests", """
0 .25 >= .12+2*(7/12-.3)*x-x
.5 1 >= 7/24-v(x)-x*x/24
0 .25 > .314-f(x)-.07-b(x)-L*x*(1-x)-q(x)
0 0 > .326-U+.08-1/12
0 0 > .309-D-.07-.3**3/4-1/12
0 .25 >= 1/12-x*(2/3-x)/2-q(x)
0 .25 > .282-.14-.3*x*(2+L-.3-x)-q(x)
.25 .3 > .282-.14-.3*x*(2+L-.3-x)
0 .212 > .326-.07-x*(2+L-x)**2/4-b(x)-q(x)
.212 .25 > .22+.5*x-.07-x*(2+L-x)**2/4-b(x)-q(x)
.25 .3 > .22+.5*x-.07-x*(2+L-x)**2/4-b(x)
0 .25 > .322-.07-L*x*(2-x)-1/12-q(x)
.25 .3 > .322-.07-L*x*(2-x)-1/12
0 .25 > .326-D-q(x)-(2-x)*x*L-1/12
.25 .3 > .326-D-(2-x)*x*L-1/12
0 .3 > .4*(x+1/3)-(1/6+x)**2
0 .212 > .326-D-q(x)-x+(16/15)*x*x
.212 .25 > .22+.5*x-D-q(x)-x+(16/15)*x*x
.25 .3 > .22+.5*x-D-x+(16/15)*x*x
""")

block("Two bands", """
0 .1 > .114-m(x)
0 .5 > .121-m(x)
0 0 > .421-.114-L-1/96-1/8
0 0 > .421-.121-L-1/96-.64/6
0 .25 > .38-f(x)-b(x)-q(x)-L
.3 .5 > .39-x*(1-x)-x*(2-x)/6
.5 .75 > .39-x*(1-x)-b(x)-x*(2-x)/6
0 .212 > .421-f(x)-.07-L-q(x)
.212 .25 > .315+.5*x-f(x)-.07-L-q(x)
.25 .3 > .315+.5*x-f(x)-.07-L
0 0 > .421-D-q(.06)-3/32-1/8
0 0 > .421-D-1/12-.045-1/8
0 .212 > .421-D-q(x)-x*(1-x)-L+.074
.212 .25 > .315+.5*x-D-q(x)-x*(1-x)-L+.074
.25 .3 > .315+.5*x-D-x*(1-x)-L+.074
0 .212 > (.421-D-q(x))*(x+5/6)-h(x)
.212 .25 > (.315+.5*x-D-q(x))*(x+5/6)-h(x)
.25 .3 > (.315+.5*x-D)*(x+5/6)-h(x)
0 0 > .652-U-.027-D-2/12
0 .3 >= .51-x*(1.5-x)-(1.5-2*x)/6
""")
for left in ['0', '.212', '.25']:
    for right in ['0', '.212', '.25']:
        def allowance(t):
            return '.326' if t != '.25' else '.345'
        l, r = left, right
        amount = f'(2-{l}-{r})*({l}*{r}+({l}+{r})/6)+D+q({l})+q({r})'
        block('joint endpoints '+l+' '+r,
              f'0 0 > {allowance(l)}+{allowance(r)}-U-.01-({amount})')

block("Doubles and diagonal", """
0 0 > j(.58)+1/24-.07
0 0 > 2.1881-6*(2/27+.285)
0 0 > 4*.3-.3**2+1.7*.413+(1-.413)**2-6*(2/27+.285)
0 0 > 4*.305-.305**2+1.695*.4+.6**2-6*(2/27+.285)
0 .3 > .1235-1.372*x+5.64*x*x-.03
0 .3 > .47-1.83*x+3*x*x-2*x**3-.13
0 .3 > 1.92+5*x-3*x*x-(2-x)*(1.6*(.42-2*(.5-x)**2)+5/32)-1.77
0 .3 > 1.92+5*x-3*x*x-(2-x)*(.42-2*(.5-x)**2+1/4)-1.24-3*x
0 0 > 1.77-6*(2/27+.19+.326-U)
0 0 > 1.24-6*(2/27+.19+.22-U)
.35 1 = x+8*j(x)-13/16-4*(x-5/8)**2/3
0 0 > 13/16-16/27-.219
0 0 > .4-18*E-.32
0 0 > .004075-E
0 0 > U-E-.292
0 0 > .292-v(.8905)-.07
0 0 > .237-f(.32)-b(.32)
0 0 > U-2*E-1.36*.32**2-.14
0 0 > U-2*E-.32**3-.14
0 0 > .374-w(.2)-.07
0 0 > .374-w(.32)-.03
0 0 > .381-u(.8905)-.07
0 0 > .326-E-1.36*.32**2-.07-.32*1.68/6
0 0 > U-E-D-.32**3/4-.07
""")

block("Triple and one-flip estimates", """
0 .334 > D-f(x)+.42*x
0 0 > D-1/27-.07
0 .7 > .103-.125*x-a(x)
.7 1 > .015-a(x)
0 .37 > D+.103+.125*x-f(x)-b(x)
0 .37 > .103+.125*x-.006-.28*x
0 .37 > .103+.125*x-f(x/2)+.015
0 .435 > .056-f(x)+.56*x
0 .5 >= .12+2*(7/12-.3)*x-x/2
0 .25 >= .12+2*(7/12-.3)*x-x
0 0 > 4/9-1/96-D-.285
0 0 > l(1.64)-D-.285
0 0 > 4-6*(D+.285)-1.4
0 .334 > 1.4+2.8*x-(.35+1.2*x)**2-x*x-1.26
.4 1 >= j(x)-.085+.1*x
0 .4 >= j(x)-.1+.1*x
0 0 > .14+.22*.038-D
0 0 > .07-.2*.038-.053
0 1.64 > diff(l(x))-.19
0 0 > l(1.26)+.12-.01/3-D-.285
0 0 > .14-.164+.1*.704-.015
0 0 > l(1.27)+.07-.4261
0 0 > l(1.22)+.06+.04-.444
0 0 > .4261+.10875*.07-D-.285
0 0 > .4261+.008-D-.285
0 0 > .75**2*(1-.14)/24-.02
""")

block("Opposite transfer and assembly", """
0 .334 > D+.0955-w(x)+.42*x
.5 1.185 > (.0966+x/4)*(5/3-x)-r(x)
0 0 > D+.103+.0955-.0966-.25
0 .25 > .34-w(x)-b(x)
.25 .37 > .363-w(x)-b(x)
0 0 > D+.103+.125*.25+.0955-.363
0 0 > 3*.095-2*(.391-U)-.0955
0 0 > .095+1/600-.0955
0 0 = 8-20/27-196/27
0 0 = 8/3-196/27*18/49
0 0 = 45/49-5/2*18/49
""")

# Negative controls include a polynomial positive at both endpoints of
# [0,1] but negative in its interior and a strict inequality at a zero.
if prove(read('(x-.5)**2-.001'), F(0), F(1), False):
    raise ArithmeticError("interior negative accepted")
if prove(x, F(0), F(1), True):
    raise ArithmeticError("strict endpoint accepted")
if not prove(x, F(0), F(1), False):
    raise ArithmeticError("closed endpoint rejected")
print(dict(stats), 'failed', len(errors), flush=True)
if errors:
    raise ArithmeticError(errors)
print("Scalar checks and negative controls passed")
