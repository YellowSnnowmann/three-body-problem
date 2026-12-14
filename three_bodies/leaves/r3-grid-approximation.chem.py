from chemlean import *

# Lemma r3-grid-approximation.  See r3-grid-approximation.md.
#
# Joins by reading, not checked here:
#  J1. The formulas for V2 and V1^2 are those of note 132 section 2, read.
#  J2. Standard facts on the absolute logarithmic Weil height h (named sorries below).
#  J3. The step from a sum of per-term errors to the constant Lambda is by hand in the .md.
# What this file checks: the rounding step, the exact grid example, the height of the grid
# point, the closing arithmetic (Q = ceil(R^C)), and the algebra behind the Lipschitz pieces.

# 1. Rounding.  Q x - p in [-1/2, 1/2] gives |x - p/Q| <= 1/(2Q).
Q = unknown("Q", above=0)
x = unknown("x")
p = unknown("p")
e = unknown("e")  # e = x - p/Q, so Q e = Q x - p


@theorem
def grid_error_from_rounding():
    with given(Q * e <= exact("1/2"), Q * e >= -exact("1/2")):
        up = show(2 * Q * e <= 1)
        dn = show(2 * Q * e >= -1)
        return up and dn


@theorem
def nearest_integer_exists():
    """For every real y there is an integer p with |y - p| <= 1/2 (p = floor(y + 1/2))."""
    return sorry("floor(y + 1/2) is an integer p with y - 1/2 < p <= y + 1/2")


# Exact example: four rational coordinates, grid Q = 7, p = floor(Q x + 1/2).
def floor_half(y):
    return (y + exact("1/2")).numerator // (y + exact("1/2")).denominator


@theorem
def exact_grid_example():
    xs = [exact("7/10"), exact("-3/10"), exact("1/5"), exact("9/10")]
    grid = 7
    ps = [floor_half(grid * t) for t in xs]
    errs_ok = all(abs(t - exact(pp) / grid) <= exact("1/14") for t, pp in zip(xs, ps))
    B = 1
    ht = max(max(abs(pp), grid) for pp in ps)
    return errs_ok and ht <= (2 * B + 1) * grid


# 2. Height of the grid point.  |p| <= Q B + 1/2 and the entry is p/Q, so the ordinary height
# is at most max(|p|, Q) <= (B + 1/2) Q <= (2 B + 1) Q for B >= 0.
B = unknown("B", above=0)
P = unknown("P", above=0)  # |p|


@theorem
def grid_height_bound():
    with given(P <= Q * B + exact("1/2"), Q >= 1):
        a = show(P <= (B + exact("1/2")) * Q)
        b = show((B + exact("1/2")) * Q <= (2 * B + 1) * Q)
        return a and b


# 3. Closing arithmetic.  Rc = R^C >= 2, Q >= Rc.  Then 1/(2Q) < 1/Rc, i.e. 2 Q > Rc,
# so the grid point is closer than R^-C.  And for Rh = R^H with Rh >= 2 (B+1) Rc the
# height (B + 1/2)(Q) with Q <= Rc + 1 stays below Rh.
Rc = unknown("Rc", above=0)
Rh = unknown("Rh", above=0)
Qc = unknown("Qc", above=0)


@theorem
def closer_than_r_to_minus_c():
    with given(Rc >= 2, Qc >= Rc):
        return show(2 * Qc > Rc)


@theorem
def ceiling_height_below_r_to_h():
    with given(Rc >= 1, Qc <= Rc + 1, Rh >= 2 * (B + 1) * Rc):
        step = show(Qc <= 2 * Rc)
        return show((B + exact("1/2")) * Qc <= Rh, using=[step])


# 4. Algebra behind the Lipschitz constants (each coordinate error at most d).
a1 = unknown("a1")
a2 = unknown("a2")
d = unknown("d", above=0)
q1 = unknown("q1")
u2 = unknown("u2")
q1p = unknown("q1p")
u2p = unknown("u2p")


@theorem
def square_difference():
    """|a^2 - a'^2| <= d (2B + d) when |a|,|a'| ... : here a' = a + t, |t| <= d, |a| <= B."""
    t = unknown("t")
    with given(t <= d, t >= -d, a1 <= B, a1 >= -B):
        # (a+t)^2 - a^2 = t (2a + t); bound each side.
        hi = show(
            t * (2 * a1 + t) <= d * (2 * B + d), using=[(d - t) * (2 * B + d + 2 * a1 + t) >= 0]
        )
        return hi


@theorem
def product_difference():
    """q1 u2 - q1' u2' = q1 (u2 - u2') + u2' (q1 - q1'): terms at most B d and (B + d) d."""
    with given(
        q1 <= B,
        q1 >= -B,
        u2p <= B + d,
        u2p >= -(B + d),
        u2 - u2p <= d,
        u2 - u2p >= -d,
        q1 - q1p <= d,
        q1 - q1p >= -d,
    ):
        term1 = show(q1 * (u2 - u2p) <= B * d)
        term2 = show(u2p * (q1 - q1p) <= (B + d) * d)
        hi = show(q1 * u2 - q1p * u2p <= d * (2 * B + d))
        lo = show(q1 * u2 - q1p * u2p >= -d * (2 * B + d))
        return term1 and term2 and hi and lo


# 5. Weil height facts.  Each is a named sorry (standard, recalled, not read here).
@theorem
def weil_sum_product_inverse_root():
    return sorry(
        "h(a+b) <= h(a)+h(b)+log 2; h(ab) <= h(a)+h(b); h(1/a) = h(a); h(a^(1/2)) = h(a)/2; "
        "h(a) = (1/deg a) log M(a)"
    )


@theorem
def naive_height_from_weil():
    return sorry(
        "H(a) <= 2^deg(a) M(a) = (2 e^h)^deg for deg(a) <= d*, since |coeff_k| <= C(d,k) M"
    )


@theorem
def r3_reconstruction_height():
    """Heights of V2 and V1 of the grid point: V2 <= (2 e^hV2)^1.., V1 <= c (Q^9 R^2)^(16 d_F)."""
    return (
        weil_sum_product_inverse_root()
        and naive_height_from_weil()
        and sorry(
            "h(V2) <= l0 + 2 mu + 4T + rho + 2 log 2; h(V1) <= 1.5 l0 + 9T + 2 rho + 8.5 mu + 6.25 log 2 "
            "(term by term, see the .md section 4)"
        )
    )
