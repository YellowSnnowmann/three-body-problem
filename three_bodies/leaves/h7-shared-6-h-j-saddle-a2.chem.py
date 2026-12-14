"""Exact checks for the shared join h7-shared-6-h-j-saddle-a2 (see the .md beside it).

Independent second pass on the saddle evaluation of the slow drift of `v*`:

    at the saddle  phi in pi Z  (so X Y1 = 0),  v = 0  (on the fast graph u1 = u2 = 0),
    the slow field  phi' = v,  v' = Lambda X Y1  has a fixed point, hence  D0 v* = O(p^3).

This pass takes a different route from the first pass.  The first pass expanded the off-graph
polynomial `T` term by term at `X Y1 = 0, u2 = 0`.  Here the leading coefficient is read off in
its assembled on-graph form `T(0, -w Y1/8, X, Y1) = Lambda X Y1`, checked as one polynomial
identity for arbitrary `nu, w, X, Y1`; the saddle then kills the single factor `X Y1`.  The same
computation also shows the coefficient vanishes at `phi = k pi/2` (where `X = 0`), off the graph.

Only finite exact algebra is checked.  The one analytic input, the row

    D0 v* = p^2 (Lambda X Y1 + O(p))     on the fast graph,  |O(p)| <= K p,

is the existing hypothesis S-ROWS of [r3-k4-cnew-rows], which the consumer already names.  The
`.md` states it explicitly and proves the implication; the exact blocker is named there.  No new
read join is introduced, no float is used, and there is no named sorry.

What is checked exactly:
  * the slow field's two components vanish at `v = 0`, `X Y1 = 0` for an arbitrary `Lambda`;
  * `X Y1 = |A|^2 cos phi sin phi = 0` at every quarter turn `phi = k pi/2` (exact rational
    turns, `k = -8..8`; the hand argument covers every integer `k`);
  * `T(0, -w Y1/8, X, Y1) = Lambda X Y1` as a polynomial identity in `nu, w, X, Y1`, so the
    leading coefficient of the row is the slow field's `v` component;
  * that coefficient is `0` at `Y1 = 0` (the line `phi in pi Z`) and also at `X = 0`;
  * the `O(p^3)` arithmetic: a drift `d = p^2 r` with `|r| <= K p`, `p >= 0`, is at most `K p^3`;
  * a counterexample to the literal "fixed point alone" reading: a drift `p^2 (Lambda s + c)`
    with `s = 0` and a constant `c = 1` still has a `p^2` term, so smoothness of the slow field
    alone cannot give `O(p^3)` — the row is essential.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------- the slow field at the saddle


@theorem
def the_slow_field_vanishes_at_the_saddle():
    """The slow field is phi' = v, v' = Lambda X Y1.  At v = 0 and s = X Y1 = 0 both components
    vanish, for an arbitrary Lambda (no sign or size of Lambda is used)."""
    v, Lam, s = unknown("v"), unknown("Lambda"), unknown("s")
    ex = [v == 0, Lam == 1, s == 0]
    with given(v == 0, s == 0, example=ex):
        return show(v == 0) and show(Lam * s == 0)


@theorem
def the_cross_term_vanishes_at_every_quarter_turn():
    """X Y1 = |A|^2 cos phi sin phi, so the product is zero wherever cos phi sin phi is.  At
    phi = k pi/2 this is `turn(k/4)`: its real and imaginary parts are cos phi and sin phi.
    Exact spot checks at k = -8..8 (phi = -2 pi .. 2 pi); the hand argument covers every
    integer k by the periodicity cos(x + pi) = -cos x, sin(x + pi) = -sin x."""
    ok = True
    for k in range(-8, 9):
        t = turn(Fraction(k, 4))
        ok = ok and show(t.re * t.im == 0)
    return ok


@theorem
def the_graph_coefficient_is_the_slow_field():
    """On the fast graph u1 = 0, u2 = z = -w Y1/8, the row's coefficient is

        T(0, z, X, Y1) = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w X z/4 = Lambda X Y1,

    with Lambda = (15 - 35 nu + w^2)/32.  This is one polynomial identity in nu, w, X, Y1; no
    division, no sign condition, no value of `p`.  It assembles the coefficient that the first
    pass expanded term by term."""
    nu, w, X, Y1 = (unknown(n) for n in ("nu", "w", "X", "Y1"))
    z = -w * Y1 / 8
    T = 5 * nu * X * Y1 / 16 + 15 * (1 - 3 * nu) * X * Y1 / 32 - w * X * z / 4
    Lam = (15 - 35 * nu + w**2) / 32
    return show(Lam * X * Y1 == T)


@theorem
def the_saddle_coefficient_is_zero():
    """At phi in pi Z one has Y1 = |A| sin phi = 0, so the graph coefficient Lambda X Y1 is zero
    for every nu, w and X."""
    nu, w, X, Y1 = (unknown(n) for n in ("nu", "w", "X", "Y1"))
    Lam = (15 - 35 * nu + w**2) / 32
    ex = [nu == Fraction(1, 8), w == Fraction(1, 2), X == 2, Y1 == 0]
    with given(Y1 == 0, example=ex):
        return show(Lam * X * Y1 == 0)


@theorem
def the_quarter_alignment_vanishes_off_the_graph():
    """At X = 0 (phi = pi/2 mod pi) the full off-graph coefficient T vanishes for arbitrary
    Y1 and u2: every term carries the factor X.  So the vanishing is not tied to the fast graph,
    only to the alignment.  The stated claim needs only the case Y1 = 0."""
    nu, w, Y1, u2 = (unknown(n) for n in ("nu", "w", "Y1", "u2"))
    X = unknown("X")
    T = 5 * nu * X * Y1 / 16 + 15 * (1 - 3 * nu) * X * Y1 / 32 - w * X * u2 / 4
    ex = [nu == Fraction(1, 8), w == 1, X == 0, Y1 == 2, u2 == 3]
    with given(X == 0, example=ex):
        return show(T == 0)


# ----------------------------------------------------------- the order p^3


@theorem
def the_row_remainder_is_order_p3():
    """The drift is d = p^2 (T + r) with T = 0, so d = p^2 r.  If |r| <= K p and p >= 0, K >= 0,
    then |d| <= K p^3.  The first pass carried T through this step; here T has already been shown
    zero by the two theorems above, so the step is the single multiplication by p^2."""
    p, K, r, d = (unknown(n) for n in ("p", "K", "r", "d"))
    ex = [p == Fraction(1, 2), K == 3, r == Fraction(1, 4), d == Fraction(1, 16)]
    with given(
        p >= 0,
        K >= 0,
        d == p**2 * r,
        -(K * p) <= r,
        r <= K * p,
        example=ex,
    ):
        return show(-(K * p**3) <= d) and show(d <= K * p**3)


# ------------------------------------------- the adversarial counterexample check


@theorem
def a_fixed_point_alone_leaves_a_p2_drift():
    """The literal reading "the slow field has a fixed point, hence D0 v* = O(p^3)" is false if
    nothing else is known.  Take a drift p^2 (Lambda s + c) with s = 0 and a constant c = 1:
    the slow field has its fixed point (s = 0), yet at p = 1/2 the drift is p^2 = 1/4, of order
    p^2 and not p^3.  So the row, which says the p^2 coefficient is exactly Lambda s with no
    constant part, is essential; smoothness of the slow field alone does not supply it."""
    p, Lam, s, c, d = (unknown(n) for n in ("p", "Lambda", "s", "c", "d"))
    ex = [
        p == Fraction(1, 2),
        Lam == 1,
        s == 0,
        c == 1,
        d == Fraction(1, 4),
    ]
    with given(
        p == Fraction(1, 2),
        s == 0,
        c == 1,
        d == p**2 * (Lam * s + c),
        example=ex,
    ):
        return show(d != 0) and show(d == Fraction(1, 4))


@theorem
def the_cross_term_is_not_identically_zero():
    """The alignment hypothesis is not vacuous: off the alignment X Y1 can be nonzero, and then
    the p^2 coefficient Lambda X Y1 is nonzero.  At X = Y1 = Lambda = 1 it is 1, so the drift is
    of order p^2 there; the saddle is a special locus, not a general cancellation."""
    X, Y1, Lam = (unknown(n) for n in ("X", "Y1", "Lambda"))
    ex = [X == 1, Y1 == 1, Lam == 1]
    with given(X == 1, Y1 == 1, Lam == 1, example=ex):
        return show(Lam * X * Y1 != 0) and show(Lam * X * Y1 == 1)
