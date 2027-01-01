"""Optional coordinator check for the finite arithmetic in Eleven.md.

No network, no subprocesses, no writes. Reads Tables11.md next to this file.
The WD theorems, graph arguments and limiting arguments require human review.
"""
from fractions import Fraction as R
from pathlib import Path


def require(proposition, label):
    if not proposition:
        raise ArithmeticError(label)


def decimals(s):
    return list(map(R, s.split()))


def table_rows():
    tables = Path(__file__).with_name("Tables11.md").read_text(encoding="utf-8")
    blocks = [part.strip().splitlines() for part in tables.split("~~~")[1::2]]
    require(len(blocks) == 5, "expected five tables")
    # For ordinary/low rows the tuple stores a lower a (None disables C),
    # whether to use the half term, the additive allowance, and the data.
    for i, block in enumerate(blocks[:4]):
        require(block[0] == "text", "table type")
        for j, line in enumerate(block[2:]):
            values = list(map(int, line.split()))
            a = [None, 33333, None, None][i]
            if i == 2:
                a = values.pop(0)
            f = values.pop(0)
            e = values.pop(0) if i == 3 else 0
            yield a, i == 1 or (i == 3 and j == 0), e, [f]*len(values), values
    lines = [line for line in blocks[4][1:] if line.strip()]
    require(len(lines) == 12, "last table")
    for i in range(0, 12, 3):
        yield (int(lines[i].split("=")[1]), True, 0,
               list(map(int, lines[i+1].split()[1:])),
               list(map(int, lines[i+2].split()[1:])))


def check_rows():
    # Reconstruct the real variational bounds from the proof, not the integer
    # formulas in the certificate. Each check starts at the prior printed bound.
    spec = [
        (None, False, 0, 3000, 18, 61800), (None, False, 0, 5200, 9, 64500),
        (None, False, 0, 7800, 5, 68100), (None, False, 0, 8500, 4, 71100),
        (None, False, 0, 8200, 3, 77700), (None, False, 0, 11300, 11, 50000),
        (None, False, 0, 13500, 8, 50000),
        (33333, True, 0, 6300, 18, 50000), (33333, True, 0, 8200, 13, 50000),
        (33333, True, 0, 10400, 10, 50000),
        (32670, False, 0, 7100, 22, 48600), (32900, False, 0, 9100, 18, 47800),
        (32900, False, 0, 10400, 14, 47800), (32900, False, 0, 11800, 12, 47400),
        (None, True, 1300, 34900, 12, 33333), (None, False, 235, 40900, 17, 32670),
        (None, False, 400, 41900, 15, 32900),
        (35000, True, 0, None, 12, 44300), (36333, True, 0, None, 10, 44900),
        (37666, True, 0, None, 10, 44500), (38333, True, 0, None, 8, 45500),
    ]
    endpoints = [decimals(s) for s in (".04 .055 .077 .083", ".055 .07 .084 .09",
                                        ".07 .077 .09 .093", ".077 .083 .093 .096")]
    rows = list(table_rows())
    require(len(rows) == len(spec), "number of rows")
    for index, ((a, half, err, fs, ys), (a0, half0, err0, f0, n, end)) in enumerate(zip(rows, spec)):
        require((a, half, err, len(fs), len(ys)) == (a0, half0, err0, n, n), ("shape", index))
        M = 100000
        y = R(1)
        for step, (fi, yi) in enumerate(zip(fs, ys), 1):
            f = R(fi, M)
            if f0 is not None:
                require(fi == f0, "constant argument")
            else:
                d, e, p, q = endpoints[index-17]
                require(f <= min(2*p-(step+2)*d*d, 2*q-(step+2)*e*e), ("argument", index, step))
            single = max(0, 2*R(a or 0, M)-y)
            def mixing(x):
                parameter = max(0, min(x, y, f, (x+y+f-1)/2))
                return parameter*(x+y+f-1-parameter)/(x-single)
            loss = mixing(y)
            if half:
                loss = max(loss, mixing(R(1, 2)))
                if a is not None and 3*a > M:
                    loss = max(loss, (3*R(a, M)-1)*f*f/(1-2*single))
            require(y-loss+R(err, M) <= R(yi, M), ("rounding", index, step))
            y = R(yi, M)
        require(ys[-1] < end, ("final", index))
    print("Checked", len(rows), "rows and", sum(len(row[-1]) for row in rows), "transitions")


def saving(c):
    return c*(1+c)/18 + c*(2-5*c)**2/72


delta = R(1, 900)


def J(c):
    return 3*(saving(c)-delta)/(1-c)


def b(c):
    return (1-c*c)/3


def h(c):
    return (1+11*c*c)/6


def p(c):
    return R(1, 12)-5*c*c/6


def early(d, e, l, x):
    return (l <= (1-e*e)*x and J(d) > 3*x*(2*l-p(e)+x/2))


def check_low():
    require(early(R(0), R(".015"), R(".0175"), R(".047")), "low initial")
    require(2*R(".0175")-20*R(".015")**2 >= R(".030"), "low initial F")
    pos = (("0 .005 .033 .034 .063 13.1", 18),
           (".005 .010 .044 .045 .082 7.6", 13),
           (".010 .015 .054 .0545 .104 5.2", 10))
    for row, i in pos:
        d,e,l,x,f,t = decimals(row)
        require(l <= x*(1-e*e) and 2*l-(i+2)*e*e >= f, ("low positive", row))
        for c in (d,e):
            require(J(c) > 3*x*(l+9*c*c-p(c)+x/2), ("low L", row))
        require(l/(72*(l-(i+3)*e*e/2)**3) < t, ("low E", row))
        ell = i*e*e/2
        gain = R(".985")/2*(R(".075")-12*ell)**2-13*ell*R(".079")
        require(min(R(".107")*c-t*c*c for c in (d,e))+gain > delta, ("low saving", row))
    zero = (("0 .004 .036 .071 .486 .205",22,17,90),
            (".004 .006 .0462 .091 .478 .210",18,15,55),
            (".006 .008 .05252 .104 .478 .210",14,15,55),
            (".008 .0103 .0604 .118 .474 .210",12,15,55))
    for row,i,n,k in zero:
        d,e,l,f,B,t0 = decimals(row)
        gap = p(e)-9*e*e-l
        require(gap > 0 and gap**2 > 2*(delta-saving(d))/(1-d), ("low zero L",row))
        require(2*l-(i+2)*e*e >= f, ("low zero F",row))
        r0 = (1-B)/2-t0
        D = R(".989")*n*r0+R(k,2)*(r0+R(".0025"))
        G = R(".989")*n*n/2+R(k,2)*(n-1)
        require(D > 6*G*i*e*e/2 and e*B/2 <= R(".0025"), ("concavity",row))
        for c in (d,e):
            ell = i*c*c/2
            require(R(".108")*c+R(".989")*r0*r0/2-D*ell+G*ell*ell > delta, ("quartic",row))
    for s, lb, x0, eta, k in [
        ("0 .15 .18 .22 .26 .300", ".00235 .00337 .00781 .01502 .02310", ".105", ".00235",90),
        ("0 .165 .195 .235 .275 .295", ".004 .00509 .00992 .01742 .02565", ".107", ".004",55),
    ]:
        seq = decimals(s)
        integral = R(0)
        for x,y,v in zip(seq,seq[1:],decimals(lb)):
            require(v <= max(R(eta), max(R(0), x-R(x0))**2/(4*x) if x else 0), "mixed M")
            integral += (y-x)/v
        require(integral < k, "mixed K")
    print("Checked low-defect endpoint comparisons")


def check_high():
    for c in decimals(".105 .24"):
        require(h(c)**2/(4*b(c)) < R(".3")*c-R(".0044"), "large c")
    for row,i in [(".015 .04 .035 .036 .052",9),(".04 .055 .05 .051 .078",5),
                  (".055 .07 .058 .059 .085",4),(".07 .083 .065 .066 .085",4),
                  (".083 .105 .069 .070 .082",3)]:
        d,e,l,x,f = decimals(row)
        require(early(d,e,l,x) and 2*l-(i+2)*e*e >= f, ("high early",row))
    for row in [".04 .055 .05", ".055 .07 .09", ".07 .077 .13", ".077 .083 .15", ".083 .105 .166"]:
        d,e,r = decimals(row)
        require(J(d)>r*(h(e)-b(e)*r) and 2*b(e)*r<h(e), ("early r",row))
    for c in decimals(".083 .105"):
        x = R(".021")
        require(J(c) > (h(c)-6*b(c)*x)**2/(4*b(c))+3*x*(h(c)+3*c*c/2-p(c)+x/2), "high cap")
    for row,i,boost in [(".015 .04 .058 .073",9,0), (".015 .04 .071 .078",23,R(".051")),
                        (".04 .055 .077 .083",5,0), (".055 .07 .084 .09",4,0),
                        (".07 .077 .09 .093",4,0), (".077 .083 .093 .096",4,0)]:
        d,e,l,u = decimals(row)
        for c,L in ((d,l),(e,u)):
            w = i*c*c/2-(1-c*c)*boost/2
            if i == 4:
                x = R(1,12)
                require(h(c)-L <= R(".27")*b(c) and L>b(c)/4, "large L slope")
                penalty = R(".27")*(L-b(c)/4)
            else:
                x = L/(1-c*c)
                require(x<=R(1,12), "width")
                penalty = 0
            require(J(c) > penalty+3*x*(L+w-p(c)+x/2), ("high L",row,c))
            if i==9:
                require(2*L-13*c*c >= R(".113") and 2*L-25*c*c >= R(".106"), "F first pass")
            if i==23:
                require(2*L-10*c*c >= R(".135") and 2*L-20*c*c >= R(".124"), "F second pass")
    for f,n,bound in [(R(".106"),12,R(".449")),(R(".124"),10,R(".441"))]:
        require(R(1,2)-f+f/(1+R(3,4)*n*f)<bound, "reciprocal iteration")
    for c in decimals(".015 .025"):
        require(J(c)>R("6.8")*c*c, "linear tail")
    require(8*R(".071")**2*R(".907")**3*R("6.8") > R(".204"), "tail")
    for row,i in [(".025 .04 .0738 .078 .441 .188 .784 .499",18),
                  (".04 .055 .077 .083 .443 .234 .726 .500",12),
                  (".055 .07 .084 .09 .449 .253 .646 .494",10),
                  (".07 .077 .09 .093 .445 .262 .585 .471",10),
                  (".077 .083 .093 .096 .455 .265 .605 .506",8)]:
        d,e,l,u,B,f1,f2,f3 = decimals(row)
        t=R(i+3,2)
        for c,L in ((d,l),(e,u)):
            require(J(c)/c>=f1 and 1-t*c*c/L>=f2 and 8*L-(8*t-6)*c*c>=f3, ("factors",row,c))
        W=(3*B-1+3*B/2-R(1,4))/2
        require(16*W**3/81 < f1*f1*f2*f2*f3, ("tail product",row))
    print("Checked high-defect endpoint comparisons")


if __name__ == "__main__":
    check_rows()
    check_low()
    check_high()
    print("Arithmetic checks passed. Review graph and limit arguments separately.")
