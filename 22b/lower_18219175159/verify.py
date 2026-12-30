"""Exact scalar certificate for the rectangular-grid lower bound in REPORT.md."""

from dataclasses import dataclass, replace
from fractions import Fraction as F
from math import isqrt


class Rejected(ValueError):
    pass


def require(condition, label):
    if not condition:
        raise Rejected(label)


ROOT_SCALE = 10**13
PI_LO = F("3.14159265358979")
PI_HI = F("3.14159265358980")
DELTA = F(".34")
DELTA_ROOT_LO = F(".69795")
CUBE_SPEED_HI = F(".55033")
U_CAP = F(".116")
X_MESH = 24


def sqrt_lo(value):
    require(value >= 0, "nonnegative square-root argument")
    return F(isqrt(value.numerator * ROOT_SCALE**2 // value.denominator), ROOT_SCALE)


def sqrt_hi(value):
    return sqrt_lo(value) + F(1, ROOT_SCALE)


def arctan_series(base, count):
    return sum(F((-1)**j, (2*j+1)*base**(2*j+1)) for j in range(count))


def check_constants():
    machin_lo = 16*arctan_series(5, 12) - 4*arctan_series(239, 13)
    machin_hi = 16*arctan_series(5, 13) - 4*arctan_series(239, 12)
    require(PI_LO < machin_lo < machin_hi < PI_HI, "Machin enclosure")
    require(DELTA_ROOT_LO**3 < DELTA, "late-exit lower cube root")
    require(CUBE_SPEED_HI**3 > F(1, 6), "late-exit upper cube root")


@dataclass(frozen=True)
class Grid:
    a: F
    B: F
    d: F
    strip: F

    @property
    def m(self):
        return self.a/2


GRID = Grid(*map(F, ("1.75295", "1.92577", ".539823", ".335700")))


@dataclass(frozen=True)
class Kernel:
    radius_squared: F
    anisotropy: F
    weight: F


# Decimals are exact. The extra factor is part of the certificate and
# allows for the width of the verified intervals.
WEIGHT_SCALE = F("1.003")
KERNELS = tuple(
    Kernel(F(T), F(k), WEIGHT_SCALE*F(weight))
    for T, k, weight in (
        ("7.85", "1.65", ".0000007277"),
        ("7.85", "1.75", ".0001617294"),
        ("7.90", "1.75", ".0000619245"),
        ("7.80", "1.85", ".0001372459"),
        ("7.85", "1.85", ".0000784297"),
        ("7.90", "1.85", ".0001518116"),
        ("7.80", "1.95", ".0001183352"),
        ("7.85", "1.95", ".0001287835"),
        ("7.80", "2.05", ".0001022246"),
        ("7.85", "2.05", ".0001110630"),
        ("7.80", "2.15", ".0001156871"),
        ("7.85", "2.15", ".0000959494"),
        ("7.75", "2.25", ".0000749848"),
        ("7.80", "2.25", ".0001086212"),
        ("7.75", "2.35", ".0000648900"),
        ("7.80", "2.35", ".0000702920"),
        ("7.75", "2.45", ".0000757687"),
        ("7.80", "2.45", ".0000608001"),
        ("7.70", "2.55", ".0004165330"),
        ("7.75", "2.55", ".0000708445"),
        ("7.75", "2.65", ".0000528553"),
    )
)
TARGET = F("1.8219175159")


def check_grid(grid):
    a, B, d, strip = grid.a, grid.B, grid.d, grid.strip
    require(0 < d < a/2 and 0 < strip < B/2 < 1, "grid order")
    require(a*a+B*B/4 < 4, "fine diameter")
    require(d*d+B*B < 4, "horizontal separation")
    require((a-d)**2+(B-strip)**2 < 4, "switch strip")
    penalty = 4*d**4/(a*a*(4*d*d+strip*strip))
    base_root_hi = sqrt_hi(1-a*a/4)
    require((1-base_root_hi)/(4*base_root_hi) > penalty, "switch monotonicity")
    w = 1-sqrt_lo(1-(a*a+strip*strip)/4)
    require(w*w+B*B/4 < 4, "switch with reversed y order")
    require(B*B+w*w-penalty*strip*strip < 4, "switch escape")

    require(grid.m**2+B*B < (2+U_CAP)**2, "partner gap range")
    require(0 < 4-B*B and grid.m < 2*sqrt_lo(4-B*B), "endpoint y monotonicity")
    require(3*grid.m**2 < 8, "angular x convexity")
    # These inequalities imply convexity in squared tangential chord component.
    for e in (0, 1):
        b_upper = (1-e)/PI_LO+F(e, 2)
        c_lower = (1+e)/PI_HI-F(e, 2)
        require(c_lower > 0, "positive angular coefficient")
        require(c_lower*(4-grid.m**2) > b_upper*grid.m**2/4,
                "angular tangent convexity")
    return B*B+w*w-penalty*strip*strip


def central_gain(kernel):
    """Certify the early and late cases on one side of the source."""
    T, k = kernel.radius_squared, kernel.anisotropy
    lam = 1+k
    s0_lo = sqrt_lo(T/lam)
    s0_hi = sqrt_hi(T/lam)
    require(s0_lo > 1 and s0_hi+DELTA < PI_LO, "excluded arc length")
    velocity_cap = F(".805")
    require(velocity_cap**3 > F(9, 2)*DELTA**2, "early-exit velocity")
    early_gain = sqrt_lo(T*lam)*(1-velocity_cap)/2

    # x=s-s0. Use only [-1,delta] and bound each integral by rectangles.
    mesh = 1000
    late_gain = F(0)
    for i in range(-mesh, int(mesh*DELTA)):
        lo, hi = F(i, mesh), F(i+1, mesh)
        deficit = max(F(0), DELTA_ROOT_LO-(DELTA-lo)*CUBE_SPEED_HI)**3
        if hi <= 0:
            s_min = s0_lo+lo
            require(deficit <= s_min, "late-exit deficit domain")
            height = deficit*(2*s_min-deficit)
        else:
            require(lo >= 0, "late-exit mesh splits at zero")
            require(2*s0_lo+lo-DELTA > 0, "late-exit positive factor")
            height = max(F(0), deficit-hi)*(2*s0_lo+lo-DELTA)
        late_gain += lam*height/mesh
    return early_gain, late_gain


def partner_budget(kernel, claimed_gain=None):
    T, k = kernel.radius_squared, kernel.anisotropy
    require(T > 4 and k > 0 and kernel.weight > 0, "positive kernel data")
    early_gain, late_gain = central_gain(kernel)
    if claimed_gain is None:
        gain = min(early_gain, late_gain)
        claimed_gain = F(gain*1000//1, 1000)
    require(early_gain > claimed_gain, "early-exit debit")
    require(late_gain > claimed_gain, "late-exit debit")
    lam = 1+k
    radius = T+1+k/2
    space = F(8, 15)*radius**2*sqrt_hi(radius)/sqrt_lo(lam)
    baseline_debit = F(4, 3)*T*sqrt_lo(T)/sqrt_hi(lam)
    return space-baseline_debit-2*claimed_gain, claimed_gain


def lower_kernel_mix(u_hi, e, kernels):
    D = 2+u_hi
    chord_term = u_hi*(D+2)**2
    total = F(0)
    for kernel in kernels:
        T, k = kernel.radius_squared, kernel.anisotropy
        P_upper = D*D+k*chord_term
        if P_upper < T:
            total += kernel.weight*(T-P_upper+k*e/4)
    return total


def upper_angular_pair(lo, hi, grid):
    """Two endpoint upper bounds including the exact 2/D factor."""
    D_lo, D_hi = 2+lo, 2+hi
    B, m = grid.B, grid.m
    h_lo = sqrt_lo(D_lo**2-B*B)
    if h_lo >= m:
        return F(0), F(0)
    h_hi = min(m, sqrt_hi(D_hi**2-B*B))
    tau_lo = lo*(D_lo+2)**2/D_hi**2
    tau_hi = hi*(D_hi+2)**2/D_lo**2
    require(0 <= tau_lo <= tau_hi < 1, "angular squared tangent range")
    sqrt_complement_hi = sqrt_hi(1-tau_lo)
    sqrt_complement_lo = sqrt_lo(1-tau_hi)
    z_lo = (D_lo+2)*sqrt_lo(lo)
    z_hi = (D_hi+2)*sqrt_hi(hi)
    flat = 2*sqrt_hi(tau_hi)/(PI_LO*D_lo)
    sums = [F(0), F(0)]

    def vertex(t):
        x_lo = h_lo+(m-h_lo)*t
        x_hi = h_hi+(m-h_hi)*t
        # At fixed t the exact y is nondecreasing in D on the nonempty
        # angular range. If the range closes, the limiting y is B.
        x_lo_at_Dlo_hi = min(m, sqrt_hi(D_lo**2-B*B))
        x_lo_at_Dlo_hi += (m-x_lo_at_Dlo_hi)*t
        y_lo = sqrt_lo(D_lo**2-x_lo_at_Dlo_hi**2)
        x_hi_at_Dhi_lo = min(m, sqrt_lo(D_hi**2-B*B))
        x_hi_at_Dhi_lo += (m-x_hi_at_Dhi_lo)*t
        y_hi = min(B, sqrt_hi(D_hi**2-x_hi_at_Dhi_lo**2))
        return x_lo, x_hi, y_lo, y_hi

    def endpoint(box, b, c, use_curved, use_flat):
        x_lo, x_hi, y_lo, y_hi = box
        value = b*x_hi/y_lo
        if use_curved:
            value = max(value, b*x_hi*sqrt_complement_hi/y_lo
                        +c*tau_hi*y_hi/(x_lo*sqrt_complement_lo))
        value /= D_lo
        return max(value, flat) if use_flat else value

    left = vertex(F(0))
    for i in range(X_MESH):
        t, next_t = F(i, X_MESH), F(i+1, X_MESH)
        right = vertex(next_t)
        use_flat = left[0] <= z_hi
        use_curved = right[1] >= z_lo
        l, r = 1-t, 1-next_t
        for e in (0, 1):
            b = (1-e)/PI_LO+F(e, 2)
            c = (1+e)/PI_LO-F(e, 2)
            sums[e] += (
                (2*l+r)*endpoint(left, b, c, use_curved, use_flat)
                +(l+2*r)*endpoint(right, b, c, use_curved, use_flat)
            )/(3*X_MESH)
        left = right
    multiplier = 2*(m-h_lo)**2/D_lo
    return tuple(multiplier*value for value in sums)


def verify_angular_cover(grid, kernels):
    # The adaptive split is a complete cover even at a kernel cutoff.
    # No sampled value is used as a substitute for an interval bound.
    initial = 160
    stack = [(U_CAP*i/initial, U_CAP*(i+1)/initial, 0)
             for i in reversed(range(initial))]
    count, max_depth = 0, 0
    while stack:
        lo, hi, depth = stack.pop()
        upper = upper_angular_pair(lo, hi, grid)
        gaps = tuple(lower_kernel_mix(hi, e, kernels)-upper[e] for e in (0, 1))
        if min(gaps) >= 0:
            count += 1
            max_depth = max(max_depth, depth)
            continue
        require(depth < 13, f"angular cover at u in [{lo}, {hi}]")
        mid = (lo+hi)/2
        stack.extend([(mid, hi, depth+1), (lo, mid, depth+1)])
    return count, max_depth


def check_target(cost, target):
    require(cost > 0 and 1 > cost*target, "claimed lower bound")


def expect_rejected(action, expected_label):
    try:
        action()
    except Rejected as error:
        require(str(error).startswith(expected_label), f"unexpected rejection: {error}")
        print(f"Negative control rejected ({error})")
    else:
        raise Rejected(f"negative control accepted: {expected_label}")


def main():
    check_constants()
    switch_maximum = check_grid(GRID)
    budgets = tuple(partner_budget(kernel) for kernel in KERNELS)
    intervals, depth = verify_angular_cover(GRID, KERNELS)
    pair_cost = sum(kernel.weight*budget for kernel, (budget, _) in zip(KERNELS, budgets))
    # Round the pair cost upward for a concise exact bound.
    cost_scale = 10**9
    pair_cost_upper = F(1+pair_cost.numerator*cost_scale//pair_cost.denominator, cost_scale)
    total_cost = 1/(2*GRID.a)+1/(2*GRID.B)+pair_cost_upper/(4*PI_LO*GRID.a*GRID.B)
    bound = 1/total_cost
    check_target(total_cost, TARGET)
    print(f"PASS: {intervals} angular intervals, maximum bisection depth {depth}")
    print(f"Switch distance squared < {decimal_string(switch_maximum, 9, upward=True)}")
    print(f"Minimum certified extra debit per side = {min(debit for _, debit in budgets)}")
    print(f"Partner cost < {pair_cost_upper}")
    print(f"Certified lower bound = {bound} > {decimal_string(bound, 10)}")

    bad_grid = Grid(*map(F, ("1.75294", "1.92579", ".539751", ".335782")))
    expect_rejected(lambda: check_grid(bad_grid), "switch escape")
    expect_rejected(lambda: partner_budget(KERNELS[0], F(".43")), "late-exit debit")
    thin_mix = tuple(replace(kernel, weight=kernel.weight*F(9, 10)) for kernel in KERNELS)
    expect_rejected(lambda: verify_angular_cover(GRID, thin_mix), "angular cover")
    expect_rejected(lambda: check_target(total_cost, F("1.823")), "claimed lower bound")


def decimal_string(value, places, upward=False):
    scale = 10**places
    scaled = value.numerator*scale//value.denominator + int(upward)
    integer, fraction = divmod(scaled, scale)
    return f"{integer}.{fraction:0{places}d}"


if __name__ == "__main__":
    main()
