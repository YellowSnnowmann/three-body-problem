"""Exact checks for the shared join h6-shared-join-36-h-j-saddle (see the .md beside it).

The join is the saddle evaluation of the slow drift of `v*`:

    at the saddle  phi in pi Z  (so X Y1 = 0),  v = 0  (on the fast graph u1 = u2 = 0),
    the slow field  phi' = v,  v' = Lambda X Y1  has a fixed point, hence  D0 v* = O(p^3).

Only finite exact algebra is checked here.  The one analytic input, the row

    D0 v* = p^2 (T + O(p)),      T(u1, u2, X, Y1) = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32
                                                    - w X u2/4,

with the bound on the O(p) remainder, is not a theorem of this program: it is the existing
hypothesis S-ROWS of [r3-k4-cnew-rows], which the consumer already names.  The .md states it as an
explicit hypothesis and proves the implication; the exact blocker is named there.  No new read
join is introduced, no float is used, and there is no named sorry.

What is checked exactly:
  * sin(k pi) = 0 at the alignments (exact rational turns; the hand argument covers every integer
    k by the periodicity sin(x + pi) = -sin x with sin 0 = 0);
  * X = |A| cos phi, Y1 = |A| sin phi, and sin phi = 0 gives X Y1 = 0;
  * u2 = -w Y1/8 gives u2 = 0 at the alignment (so the saddle is the point u1 = u2 = 0 of the
    fast graph);
  * the slow coefficient T vanishes at X Y1 = 0 and u2 = 0, whatever the other factors are;
  * the slow field's two components vanish there, including v' = Lambda X Y1 = 0 for an
    arbitrary Lambda;
  * the order: a drift d = p^2 (T + r) with T = 0 and |r| <= K p is bounded by K p^3.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- the alignment sin phi = 0


@theorem
def the_sine_vanishes_at_the_alignments():
    """At phi = k pi, sin phi = 0 and cos phi = +-1.  `turn(s) = exp(2 pi i s)`, so its real and
    imaginary parts are cos(2 pi s) and sin(2 pi s).  Exact spot checks at k = -4..4; the hand
    argument for every integer k is sin(x + pi) = -sin x with sin 0 = 0, in the .md."""
    ok = True
    for k in range(-4, 5):
        t = turn(Fraction(k, 2))
        ok = ok and show(t.im == 0) and show(t.re == (1 if k % 2 == 0 else -1))
    return ok


@theorem
def the_cross_term_vanishes_at_the_alignment():
    """X = |A| cos phi and Y1 = |A| sin phi, so X Y1 = |A|^2 sin phi cos phi.  With sin phi = 0,
    the product X Y1 is zero, for every |A| (including |A| = 0, where phi is not defined)."""
    A, c, s = unknown("A"), unknown("cosphi"), unknown("sinphi")
    X = A * c
    Y1 = A * s
    ex = [A == 2, c == -1, s == 0]
    with given(s == 0, example=ex):
        return show(X * Y1 == 0)


@theorem
def the_fast_graph_coordinate_vanishes_at_the_alignment():
    """The fast graph is u1 = 0, u2 = -w Y1/8.  At Y1 = 0 the second coordinate u2 is zero, so the
    saddle point (phi in pi Z, v = 0) is the graph point (u1, u2) = (0, 0)."""
    w, Y1 = unknown("w"), unknown("Y1")
    u2 = -w * Y1 / 8
    ex = [w == 1, Y1 == 0]
    with given(Y1 == 0, example=ex):
        return show(u2 == 0)


# -------------------------------------------------------- the slow coefficient at the saddle


@theorem
def the_slow_coefficient_vanishes_at_the_saddle():
    """T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4, the p^4 coefficient of D0 C* before
    restriction.  At X Y1 = 0 and u2 = 0 every term vanishes, so T = 0 for every nu, w and X."""
    nu, w, X, Y1, u2 = (unknown(n) for n in ("nu", "w", "X", "Y1", "u2"))
    T = 5 * nu * X * Y1 / 16 + 15 * (1 - 3 * nu) * X * Y1 / 32 - w * X * u2 / 4
    ex = [nu == Fraction(1, 8), w == 1, X == 2, Y1 == 0, u2 == 0]
    with given(X * Y1 == 0, u2 == 0, example=ex):
        return show(T == 0)


@theorem
def the_slow_field_has_a_fixed_point_at_the_saddle():
    """The slow field is phi' = v, v' = Lambda X Y1.  At v = 0 and X Y1 = 0 both components vanish,
    for an arbitrary Lambda: the field has a fixed point there.  Lambda's sign is not needed."""
    v, Lam, s = unknown("v"), unknown("Lambda"), unknown("X Y1")
    ex = [v == 0, Lam == 1, s == 0]
    with given(v == 0, s == 0, example=ex):
        return show(v == 0) and show(Lam * s == 0)


# ---------------------------------------------------------------- the order p^3


@theorem
def the_row_remainder_is_order_p3():
    """If the per-circuit drift is d = p^2 (T + r), the slow coefficient vanishes (T = 0), and the
    row remainder obeys |r| <= K p, then |d| <= K p^3 for p >= 0, K >= 0.  This is the whole
    content of `D0 v* = O(p^3)` at the saddle: the p^2 term is exactly zero and the p^3 bound is
    the remainder."""
    p, K, T, r, d = (unknown(n) for n in ("p", "K", "T", "r", "d"))
    ex = [p == Fraction(1, 2), K == 3, T == 0, r == Fraction(1, 4), d == Fraction(1, 16)]
    with given(
        p >= 0,
        K >= 0,
        T == 0,
        d == p**2 * (T + r),
        -(K * p) <= r,
        r <= K * p,
        example=ex,
    ):
        return show(-(K * p**3) <= d) and show(d <= K * p**3)
