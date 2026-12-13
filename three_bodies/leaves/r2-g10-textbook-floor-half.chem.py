from chemlean import *

# Lemma r2-g10-textbook-floor-half.  See r2-g10-textbook-floor-half.md.
#
# Joins by reading, not checked here:
#  J1. Division with remainder: for integers N and M > 0 there are integers p and r with
#      2 M p + r = 2 N + M and 0 <= r < 2 M.  This is the definition of the floor on the
#      rationals (Python's divmod); it is not proved here.  Below it is given as an
#      assumption, and a finite run checks it on 2000+ rationals (evidence, not proof).
#  J2. The "real y" case (NEEDED by r3-grid-approximation, whose x is real algebraic): for irrational y the floor is the defining property
#      n <= t < n + 1 of the greatest integer; existence is the Archimedean axiom, not shown.
#  J3. The statements are those of r3-grid-approximation.chem.py (read), where B, d, q1, u2 are
#      rational numbers; |.| <= is split into two one-sided claims.
# What this file checks: the inequalities that follow from J1, and the product identity.

# 1. The floor on a rational y = N / M.  Given the remainder identity (J1) written with y:
#    2 M p + r = 2 M y + M, 0 <= r < 2 M.  Then y - 1/2 < p <= y + 1/2, so |y - p| <= 1/2.
y = unknown("y")
M = unknown("M", above=0)
p = unknown("p")
r = unknown("r")


@theorem
def floor_half_upper():
    """p <= y + 1/2, from r >= 0."""
    with given(2 * M * p + r == 2 * M * y + M, r >= 0, M > 0):
        return show(M * (2 * y + 1 - 2 * p) >= 0) and show(2 * y + 1 - 2 * p >= 0)


@theorem
def floor_half_lower():
    """y - 1/2 < p, from r < 2 M."""
    with given(2 * M * p + r == 2 * M * y + M, r < 2 * M, M > 0):
        return show(M * (2 * p - 2 * y + 1) > 0) and show(2 * p - 2 * y + 1 > 0)


@theorem
def nearest_integer_exists():
    """For rational y = N/M: p = floor(y + 1/2) has |y - p| <= 1/2 (given the division identity J1)."""
    with given(2 * M * p + r == 2 * M * y + M, r >= 0, r < 2 * M, M > 0):
        hi = show(y - p <= exact("1/2"))
        lo = show(y - p >= -exact("1/2"))
        return hi and lo


# Finite check of J1 and of the conclusion (evidence only, not a proof for every y).
def floor_half(t):
    s = t + exact("1/2")
    return s.numerator // s.denominator


@theorem
def floor_half_on_many_rationals():
    ok = True
    for M_ in range(1, 41):
        for N_ in range(-120, 121):
            t = exact(N_) / M_
            pp = floor_half(t)
            ok = (
                ok
                and (t - exact("1/2") < pp)
                and (pp <= t + exact("1/2"))
                and abs(t - pp) <= exact("1/2")
            )
    return ok


# 2. Product difference.  a b - a' b' = a (b - b') + b' (a - a').
#    |a| <= B, |a - a'| <= d, |b - b'| <= d, |b| <= B  (so |b'| <= B + d).
a = unknown("a")
a2 = unknown("a2")  # a'
b = unknown("b")
b2 = unknown("b2")  # b'
B = unknown("B", above=0)
d = unknown("d", above=0)


@theorem
def product_identity():
    return show(a * b - a2 * b2 == a * (b - b2) + b2 * (a - a2))


@theorem
def product_difference_upper():
    with given(
        a <= B,
        a >= -B,
        b <= B,
        b >= -B,
        a - a2 <= d,
        a - a2 >= -d,
        b - b2 <= d,
        b - b2 >= -d,
    ):
        b2_hi = show(b2 <= B + d)
        b2_lo = show(b2 >= -(B + d))
        t1 = show(
            a * (b - b2) <= B * d,
            using=[(B - a) * (d - (b - b2)) >= 0, (B + a) * (d + (b - b2)) >= 0],
        )
        t2 = show(
            b2 * (a - a2) <= (B + d) * d,
            using=[(B + d - b2) * (d - (a - a2)) >= 0, (B + d + b2) * (d + (a - a2)) >= 0],
        )
        return b2_hi and b2_lo and t1 and t2 and show(a * b - a2 * b2 <= B * d + (B + d) * d)


@theorem
def product_difference_lower():
    with given(
        a <= B,
        a >= -B,
        b <= B,
        b >= -B,
        a - a2 <= d,
        a - a2 >= -d,
        b - b2 <= d,
        b - b2 >= -d,
    ):
        t1 = show(
            a * (b - b2) >= -(B * d),
            using=[(B - a) * (d + (b - b2)) >= 0, (B + a) * (d - (b - b2)) >= 0],
        )
        t2 = show(
            b2 * (a - a2) >= -((B + d) * d),
            using=[(B + d - b2) * (d + (a - a2)) >= 0, (B + d + b2) * (d - (a - a2)) >= 0],
        )
        return t1 and t2 and show(a * b - a2 * b2 >= -(B * d + (B + d) * d))


@theorem
def product_difference():
    """|a b - a' b'| <= B d + (B + d) d, both sides."""
    return product_difference_upper() and product_difference_lower()
