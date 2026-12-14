"""Exact checks for the shared join h7-shared-6-h-j-saddle-a3 (see the .md beside this file).

The join H-J-SADDLE is the pointwise value of the slow drift of `v*` at the saddle of the slow
field (5) of note 183:

    at  phi in pi Z  (so X Y1 = 0),  v = 0,  u1 = u2 = 0,  the field
    phi' = v,  v' = Lambda X Y1  is a fixed point, hence  D0 v* = O(p^3).

Only finite exact algebra is checked here.  The program isolates three layers:

  * the exact core (all of it machine-checked): the saddle is sin phi = 0, the cross term X Y1
    vanishes, the fast-graph coordinate u2 = -w Y1/8 vanishes, the unrestricted slow coefficient
    T vanishes, and the slow field has a fixed point there for an arbitrary Lambda;
  * the order bookkeeping (machine-checked): if the per-circuit drift is d = p^2 (T + r) with
    T = 0 and |r| <= K p, then |d| <= K p^3; and if d = p^2 g with |g| <= C p (which is what a
    C^1 slow coefficient with g(0) = 0 gives, by the mean value theorem), then |d| <= C p^3;
  * the negative check (machine-checked): the fixed-point/limit property ALONE does not give
    O(p^3).  A continuous scaled coefficient g with g(0) = 0 but only Holder, g(p) = sqrt(p),
    gives d = p^2 sqrt(p) = p^(5/2), which is o(p^2) yet not O(p^3); the program exhibits the
    exact failure of every claimed constant K.

The one analytic input, the quantitative remainder in

    D0 v* = p^2 [ T + O(p) ],     T(u1, u2, X, Y1) = 5 nu X Y1/16
                                                    + 15 (1 - 3 nu) X Y1/32 - w X u2/4,

is the consumer's existing S-ROWS of [r3-k4-cnew-rows], i.e. the first-order averaging bridge
S_avg.  It is stated as an explicit hypothesis in the .md and is NOT a theorem of this program.
No new read join is introduced, no float is used, and there is no named sorry.

What is checked exactly:
  * sin(k pi) = 0 and cos(k pi) = +-1 at exact rational turns, k = -4..4 (hand: sin(x+pi) = -sin x
    with sin 0 = 0 gives every integer k);
  * X = |A| cos phi, Y1 = |A| sin phi, so sin phi = 0 gives X Y1 = 0;
  * u2 = -w Y1/8 gives u2 = 0 at the alignment;
  * the slow coefficient T vanishes at X Y1 = 0 and u2 = 0, whatever the other factors are;
  * the slow field's two components vanish there, including v' = Lambda X Y1 = 0;
  * d = p^2 (0 + r) with |r| <= K p is bounded by K p^3, and the constant is attained;
  * the C^1 form d = p^2 g with |g| <= C p is bounded by C p^3;
  * g(p) = sqrt(p) (p = q^2, g = q) gives d = q^5, and for every K > 0 there is q < 1/K with
    q^5 > K q^6, so no constant makes it O(p^3).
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
def the_saddle_has_a_nonzero_X():
    """At phi = k pi, cos phi = +-1, so |A| >= d > 0 gives X = |A| cos phi with X^2 = |A|^2 > 0.
    Hence phi is defined at the saddle (cos phi is not zero), and the alignment is one of the two
    directions phi = 0 mod pi, not a quarter turn."""
    A, c = unknown("A"), unknown("cosphi")
    X = A * c
    with given(A > 0, c**2 == 1, example=[A == 2, c == -1]):
        return show(X**2 > 0) and show(X**2 == A**2)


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


@theorem
def a_lipschitz_scaled_coefficient_gives_order_p3():
    """Smoothness form.  If the per-circuit drift is d = p^2 g and the scaled coefficient g obeys
    |g| <= C p, then |d| <= C p^3.  A C^1 function g of p with g(0) = 0 has |g(p)| <= p sup |g'|
    by the mean value theorem, so C = sup |g'| on [0, p0].  This is the exact place where the
    smoothness of the slow coefficient in p (with the fixed-point value g(0) = 0) enters."""
    p, C, g, d = (unknown(n) for n in ("p", "C", "g", "d"))
    ex = [p == Fraction(1, 2), C == 3, g == Fraction(1, 4), d == Fraction(1, 16)]
    with given(
        p >= 0,
        C >= 0,
        -(C * p) <= g,
        g <= C * p,
        d == p**2 * g,
        example=ex,
    ):
        return show(-(C * p**3) <= d) and show(d <= C * p**3)


@theorem
def the_order_p3_constant_is_attained_by_the_worst_remainder():
    """The bound is sharp in the remainder: r = K p gives exactly d = p^2 (K p) = K p^3.  No
    smaller power of p bounds the remainder in general, so O(p^3) is the right order to claim
    from a remainder that is O(p) in the bracket."""
    p, K = unknown("p"), unknown("K")
    ex = [p == Fraction(1, 2), K == 3]
    with given(p >= 0, K >= 0, example=ex):
        r = K * p
        d = p**2 * r
        return show(d == K * p**3)


@theorem
def the_fixed_point_alone_does_not_force_order_p3():
    """Necessity of the quantitative remainder, exact.  Take the scaled slow coefficient
    g(p) = sqrt(p), which is continuous on [0, 1] with g(0) = 0: the formal fixed point at p = 0
    is respected.  Put p = q^2, so g = q and the per-circuit drift is d = p^2 g = q^5.  Every
    claimed bound K p^3 is K q^6, and for every K > 0 there is q with 0 < q < 1/K, where
    q^5 > K q^6.  So no constant makes d = O(p^3); the limit/fixed-point property gives only
    d = o(p^2).  The missing input is exactly the O(p) modulus |g| <= C p (the row's remainder),
    not the vanishing of the leading value."""
    q, K = unknown("q"), unknown("K")
    p = q**2
    g = q
    d = p**2 * g
    bound = K * p**3
    ex = [q == Fraction(1, 2), K == 1]
    with given(q > 0, K > 0, K * q < 1, example=ex):
        return show(d == q**5) and show(bound == K * q**6) and show(d > bound)


@theorem
def the_counterexample_gap_grows_without_bound():
    """The same failure in ratio form: d / p^3 = q^5 / q^6 = 1/q, which exceeds any fixed R once
    q < 1/R.  Thus the fixed-point example is not merely above one constant; its ratio to p^3 is
    unbounded as p -> 0."""
    q, R = unknown("q"), unknown("R")
    p = q**2
    d = p**2 * q
    with given(q > 0, R > 0, q * R < 1, example=[q == Fraction(1, 2), R == 1]):
        return show(d == q**5) and show(d / p**3 == 1 / q) and show(d / p**3 > R)
