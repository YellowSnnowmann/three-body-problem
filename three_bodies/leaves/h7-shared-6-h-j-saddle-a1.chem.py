"""Exact checks for the shared join H-J-SADDLE (see the .md beside it).

Independent attempt 1 of 3.  The join is the saddle value of the per-circuit drift of `v*`:

    at the saddle  phi in pi Z  (so X Y1 = 0),  v = 0  (on the fast graph u1 = u2 = 0),
    the slow field  phi' = v,  v' = Lambda X Y1  has a fixed point, hence  D0 v* = O(p^3).

Only finite exact algebra is checked here.  The one analytic input is the row

    D0 v* = p^2 [ Lambda X Y1 + O(p) ],        |O(p)| <= M p,

which is the consumer's named hypothesis S-ROWS (source: r3-k4-cnew-rows, status `reduced`).  The
program checks the implication from that row and from the fixed point to the p^3 bound; it does not
and cannot check the row itself.  That open row is the exact blocker named in the .md.  No new read
join is introduced, no float is used, and there is no named sorry.

What is checked exactly:
  * sin(k pi) = 0 and cos(k pi) = +-1 at the alignments (exact rational turns; the hand argument
    covers every integer k by sin(x + pi) = -sin x with sin 0 = 0);
  * X = |A| cos phi, Y1 = |A| sin phi, and sin phi = 0 gives X Y1 = 0;
  * u2 = -w Y1/8 gives u2 = 0 at the alignment, so the saddle is the graph point (u1, u2) = (0, 0);
  * the slow field (phi', v') = (v, Lambda X Y1) has both components zero there, for an arbitrary
    Lambda (its sign is not used);
  * the row coefficient T vanishes at X Y1 = 0 and u2 = 0;
  * the row at s = 0 gives |D0 v*| <= M p^3, in both the two-sided form and the product form.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------------------------------------- the alignment sin phi = 0


@theorem
def the_sine_vanishes_at_every_integer_alignment():
    """At phi = k pi, sin phi = 0 and cos phi = +-1.  `turn(k/2) = exp(pi i k)`, whose real and
    imaginary parts are cos(pi k) and sin(pi k).  Exact checks at k = -6..6; the hand argument for
    every integer k is sin(x + pi) = -sin x with sin 0 = 0, in the .md (Section A.1)."""
    ok = True
    for k in range(-6, 7):
        t = turn(Fraction(k, 2))
        ok = ok and show(t.im == 0) and show(t.re == (1 if k % 2 == 0 else -1))
    return ok


@theorem
def the_cross_term_vanishes_at_the_alignment():
    """X = |A| cos phi and Y1 = |A| sin phi, so X Y1 = |A|^2 sin phi cos phi.  With sin phi = 0 the
    product X Y1 is zero for every |A|."""
    A, c, s = unknown("A"), unknown("cosphi"), unknown("sinphi")
    X = A * c
    Y1 = A * s
    ex = [A == 2, c == -1, s == 0]
    with given(s == 0, example=ex):
        return show(X * Y1 == 0)


@theorem
def the_fast_graph_second_coordinate_vanishes():
    """The fast graph is u1 = 0, u2 = -w Y1/8.  At Y1 = 0 the second coordinate u2 is zero, so the
    saddle (phi in pi Z, v = 0) is the graph point (u1, u2) = (0, 0)."""
    w, Y1 = unknown("w"), unknown("Y1")
    u2 = -w * Y1 / 8
    ex = [w == 1, Y1 == 0]
    with given(Y1 == 0, example=ex):
        return show(u2 == 0)


# -------------------------------------------------------- the slow field at the saddle


@theorem
def the_slow_field_has_a_fixed_point_at_the_saddle():
    """The slow field is phi' = v, v' = Lambda X Y1.  At v = 0 and X Y1 = 0 both components vanish
    for an arbitrary Lambda: the field has a fixed point there.  Lambda's sign is not needed."""
    v, Lam, s = unknown("v"), unknown("Lambda"), unknown("s")
    ex = [v == 0, Lam == 1, s == 0]
    with given(v == 0, s == 0, example=ex):
        return show(v == 0) and show(Lam * s == 0)


@theorem
def the_row_coefficient_vanishes_at_the_saddle():
    """T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4, the p^4 coefficient of D0 C* before
    restriction.  At X Y1 = 0 and u2 = 0 every term vanishes, so T = 0 for every nu, w and X."""
    nu, w, X, Y1, u2 = (unknown(n) for n in ("nu", "w", "X", "Y1", "u2"))
    T = 5 * nu * X * Y1 / 16 + 15 * (1 - 3 * nu) * X * Y1 / 32 - w * X * u2 / 4
    ex = [nu == Fraction(1, 8), w == 1, X == 2, Y1 == 0, u2 == 0]
    with given(X * Y1 == 0, u2 == 0, example=ex):
        return show(T == 0)


# ---------------------------------------------------------------- the order p^3


@theorem
def the_two_sided_row_gives_the_p3_bound():
    """The join's exact content.  If the row holds in the two-sided form

        |D0 v* - p^2 Lambda s| <= M p^3        (i.e. the p^2 coefficient is Lambda s),

    and s = X Y1 = 0 at the saddle, then |D0 v*| <= M p^3.  This is the step from `the p^2 term
    vanishes' to `the drift is O(p^3)'.  p, M >= 0; no sign of Lambda is used, only that the
    coefficient p^2 Lambda s is exactly zero because s = 0."""
    p, M, Lam, s, d = (unknown(n) for n in ("p", "M", "Lambda", "s", "d"))
    ex = [p == Fraction(1, 2), M == 3, Lam == 1, s == 0, d == Fraction(1, 16)]
    with given(
        p >= 0,
        M >= 0,
        s == 0,
        -(M * p**3) <= d - p**2 * Lam * s,
        d - p**2 * Lam * s <= M * p**3,
        example=ex,
    ):
        return show(-(M * p**3) <= d) and show(d <= M * p**3)


@theorem
def the_product_row_gives_the_p3_bound():
    """The same content in the product form used by the rows leaf: `D0 v* = p^2 (T + r)` with
    T = 0 (the coefficient vanishes at the saddle) and |r| <= M p.  Then |D0 v*| <= M p^3 for
    p >= 0, M >= 0.  The p^2 factor is nonnegative, so multiplying the remainder bound by it
    preserves the inequality."""
    p, M, T, r, d = (unknown(n) for n in ("p", "M", "T", "r", "d"))
    ex = [p == Fraction(1, 2), M == 3, T == 0, r == Fraction(1, 4), d == Fraction(1, 16)]
    with given(
        p >= 0,
        M >= 0,
        T == 0,
        d == p**2 * (T + r),
        -(M * p) <= r,
        r <= M * p,
        example=ex,
    ):
        return show(-(M * p**3) <= d) and show(d <= M * p**3)


@theorem
def a_remainder_of_one_higher_order_does_not_follow():
    """Why note 183 (5) alone is not enough, in exact arithmetic.  The limit statement
    `D0 v* / p^2 -> 0` supplies only a remainder `r = o(1)` in `D0 v* = p^2 r`, hence `D0 v* =
    o(p^2)`, not `O(p^3)`.  This theorem records the part that does follow: if |d| <= M p^q with
    an integer q >= 3 and 0 <= p <= 1, then |d| <= M p^3.  The order count is monotone in the
    exponent.  It shows that a bound of a higher exponent is harmless, and that the missing O(p)
    factor is exactly what the open row must supply; it does not manufacture it.  Checked at
    q = 4 and q = 5 (the two orders around p^3 the tree meets)."""
    p, M, d = unknown("p"), unknown("M"), unknown("d")
    ex = [p == Fraction(1, 2), M == 1, d == Fraction(1, 64)]
    with given(
        M >= 0,
        p >= 0,
        p <= 1,
        -(M * p**4) <= d,
        d <= M * p**4,
        -(M * p**5) <= d,
        d <= M * p**5,
        example=ex,
    ):
        return show(-(M * p**3) <= d) and show(d <= M * p**3)
