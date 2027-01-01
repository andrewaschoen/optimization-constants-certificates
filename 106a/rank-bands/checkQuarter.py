"""Optional independent rational replay of new comparisons in Quarter.md.

Read-only, no third-party packages. Does not load or execute the old checker.
The common integer rank witnesses are covered separately by check11.py.
"""
from fractions import Fraction as F


def check(value, label):
    if not value:
        raise ArithmeticError(label)


def vals(s):
    return tuple(map(F, s.split()))


def J(c, reserve=0):
    # Use the two integrals in Eleven.md, rather than the reduced polynomial.
    saving = c*(1+c)/18 + c*(2-5*c)**2/72
    return 3*(saving-delta+reserve)/(1-c)


def g0(c):
    return (1+5*c*c)/6


def b(c):
    return (1-c*c)/3


def h(c):
    return g0(c)+c*c


def cap(c, L, w, x, r=0):
    # Integrate at the interval midpoint, keeping both the exact slope and
    # the dependence of the third-to-fourth tuple cap on r.
    curve = (1+c*c)/2-(1-c*c)*(F(1,4)+x/2)
    height = L+w+g0(c)-b(c)*r
    return r*L+3*x*(height-curve)


delta = F(1,9)-F(439,4000)
sigma = F(1,4000)
check(delta == F(49,36000), "normalization")
check(F(1,9)-F(1,630) < F(439,4000), "positive excess above half")
check((1-F(".24")**2-F(".24")*(1-2*F(".24"))**2)/8 < F(439,4000), "defect")


def reserve(v, c, u=0, w=0):
    return F(".046")*(v*v*(v/3-3*c)+(w-u)*u*(u-6*c))


for row in [
        ".32 .015 0 0 .000290", ".248 .007 .298 .3267 .000275",
        ".247 .0103 .281 .3267 .000273", ".246 .015 0 0 .000102",
        ".233 .0103 .295 .3267 .000217", ".243 .020 0 0 .000057"]:
    v,c,u,w,lower = vals(row)
    check(v <= (1-c)/3 and (not w or w <= (1-c)/3), ("reserve coverage",row))
    check(reserve(v,c,u,w)>lower, ("reserve",row))
check(delta-F(".000217")<F(".001210"), "zero excess quartics")
check(-2*J(F(".006"),sigma)/3 < F(".031")**2, "smaller cap width")
check(J(F(".007"))>F("-.00180"), "preliminary cap")

for row,i in [("0 .005 .033 .034 .063 13.1",18),
              (".005 .0115 .044 .045 .082 7.8",13),
              (".0115 .015 .054 .0545 .104 5.2",10)]:
    d,e,L,x,f,t=vals(row)
    check(2*L-(i+2)*e*e >= f and L <= (1-e*e)*x, ("early low",row))
    for c in (d,e):
        cost = 3*x*(L+9*c*c-F(1,12)+5*c*c/6+x/2)
        check(J(c,sigma if i==18 else F(".0001"))>cost, ("low L",row,c))
    check(L/(72*(L-(i+3)*e*e/2)**3)<t, ("tail E",row))
    ell=i*e*e/2
    area=F(".985")/2*(F(".075")-12*ell)**2-13*ell*(F(".079")-11*ell)
    check(min(F(".107")*c-t*c*c for c in (d,e))+area+F(".0001")>delta,
          ("low area",row))

for c in vals(".105 .24"):
    check(h(c)**2/(4*b(c))<F(".3")*c-3*delta/(1-c), "large defect")

for row,i in [(".015 .04 .035 .036 .052",9),(".04 .055 .050 .051 .078",5),
              (".055 .07 .058 .059 .085",4),(".07 .084 .065 .066 .085",4),
              (".084 .105 .069 .070 .082",3)]:
    d,e,L,x,f=vals(row)
    check(2*L-(i+2)*e*e>=f and L<=(1-e*e)*x, ("early rank",row))
    check(J(d)>3*x*(2*L-(1-e*e)/12+(1-d*d)*x/2), ("early cap",row))
for row in [".04 .055 .05",".055 .063 .09",".063 .07 .09",".07 .077 .13",
            ".077 .084 .15",".084 .09 .166",".09 .105 .166"]:
    d,e,r=vals(row)
    check(2*b(e)*r<h(e) and J(d)>r*(h(e)-b(e)*r), ("r",row))

for row in [".105 .803",".16 .711"]:
    f,limit=vals(row)
    check(1-f-f*(2-1/(1-f))<limit, ("two steps",row))
check(J(F(".084"))>F(".02152"),"two steps L")
for row,i in [(".084 .09",2),(".09 .105",3)]:
    for c in vals(row):
        x=F(".025")
        r=(h(c)-6*b(c)*x)/(2*b(c))
        check(J(c)>cap(c,h(c)-b(c)*r,i*c*c/2,x,r), ("rank cap",c,i))

for row,i in [(".015 .04 .058 .073",9),(".015 .04 .071 .078",23),
              (".04 .055 .077 .083",5),(".055 .07 .084 .090",4),
              (".07 .077 .090 .093",4),(".077 .084 .093 .097",4)]:
    d,e,l,u=vals(row)
    check(u>=l and l*e>u*d, ("affine slope",row))
    for c in ((d,F(".02"),e) if i in (9,23) else (d,e)):
        P=l+(u-l)*(c-d)/(e-d)
        w=i*c*c/2-(F(".051")*(1-c*c)/2 if i==23 else 0)
        if i==4:
            x,r=F(1,12),F(".27")
            check(P>b(c)/4 and h(c)-P<=r*b(c), ("r split",row,c))
        else:
            x,r=P/(1-c*c),0
            check(x<=F(1,12), ("width",row,c))
        check(J(c,F(".00005") if c==F(".015") else 0)>cap(c,P,w,x,r),
              ("affine",row,c))
        if d==F(".077"):
            for j,fi in enumerate(vals(".168 .162 .156 .150 .143 .136 .129 .123"),1):
                check(2*P-(j+2)*c*c>=fi, ("extended recurrence",j,c))

for c in vals(".015 .02"):
    P=F(".071")+F(".28")*(c-F(".015"))
    check(2*P-10*c*c>=F(".135") and 2*P-30*c*c>=F(".13"), "28 steps")
check(F(".37")+F(".13")/(1+15*F(".13"))<F(".415"), "reciprocal")
for row in [".015 .020 .415 15.5 .91 4.15 .00005",".020 .025 .441 10.5 .907 5.93 0"]:
    d,e,B,t,m2,m1,bonus=vals(row)
    for c in (d,e):
        check(J(c,bonus)>m1*c*c and 1-t*c*c/F(".071")>=m2, ("short tail",row,c))
    check(8*F(".071")**2*m2**3*m1>F(4,3)*(3*B-1)*(3*B/2-F(1,4)), ("UV",row))

check(64*F(".4325")**3/81<F(".065"),"second order coefficient")
for row,i in [(".025 .03 .0738 .0752 .441 .157 .870 .499",18),
              (".03 .04 .0752 .078 .441 .183 .784 .499",18),
              (".04 .055 .077 .083 .443 .214 .726 .500",12),
              (".055 .07 .084 .090 .449 .238 .646 .494",10),
              (".07 .077 .090 .093 .445 .251 .585 .471",10),
              (".077 .084 .093 .097 .455 .254 .599 .506",8)]:
    d,e,l,u,B,f1,f2,f3=vals(row)
    t=F(i+3,2)
    for c,P in ((d,l),(e,u)):
        check(P>=(t+F(15,4))*c*c, ("tail length",row,c))
        check(J(c)>=f1*c and 1-t*c*c/P>=f2 and 8*P-(8*t-6)*c*c>=f3,
              ("product factors",row,c))
    Z=(f1*f2)**2*f3
    W=(3*B-1+3*B/2-F(1,4))/2
    check(Z+10*Z*Z>16*W**3/81, ("product",row))
print("Quarter.md rational comparisons passed. The structural arguments need separate review.")
