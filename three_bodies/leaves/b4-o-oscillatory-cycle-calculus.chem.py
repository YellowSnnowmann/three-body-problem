"""Lemma b4-o-oscillatory-cycle-calculus: the one-normalisation calculus behind O1-O3.

This is the "cycle calculus" the O fleet builds on. In ONE fixed normalisation (G times total
mass one, so the outer Kepler term is 1 / R) it collects the steps that every later O lemma uses:
the visit estimate on R'', the peak/binding identity and its sandwich, the Beta integral, the
two-sided visit-duration bounds, and the integrality lemma behind |a/b - p/q| >= 1 / (b q).

Mechanical facts checked here (exact, no `sorry`):
  1. the binding rearrangement        2 b M^2 = 2 M - j   <->   b = 1 / M - j / (2 M^2);
  2. the peak sandwich                b M <= 1   and   b M >= 3 / 4;
  3. the sharper lower bound          b M >= 1 - H2 / (2 M);
  4. a small binding forces a peak    b < 3 / (4 T)  =>  M > T;
  5. the exact radical identity       (1/4) * 2^(3/2) = sqrt(2) / 2 = root(8) / 4;
  6. pi lies strictly between 3 and 4 (numerically, exact bounds);
  7. monotone power comparison        M < 2 S  <->  M^3 < 8 S^3   (M, S > 0);
  8. the two elementary monotonicity lemmas used to assemble the duration bound;
  9. the integrality reduction        (a q - b p)^2 >= 1  =>  ((a/b - p/q) (b q))^2 >= 1.

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-force. The visit estimate -2 / R^2 <= R'' <= -1 / (2 R^2) is derived in the .md from the
    Jacobi identity R'' = e.W + h^2 / R^3 - 1 / R^2 together with the force bound |W| <= C / R^4
    of note 37 section 2 (read) and the smallness H^2 / S + C / S^2 < 1 / 2 of note 41 section 1
    (read). It is a read-only join: the expansion |W| <= C / R^4 is not re-derived here.
  * J-beta. The Beta integral value pi / 2 and the remainder bound G(y) <= (2 sqrt2 / 3) y^(3/2)
    are complete hand proofs in the .md (real analysis), not chemlean checks.
  * J-const. Carrying the positive constants pi and sqrt2 through the duration bound, and the
    monotonicity of x -> x^(3/2), are hand joins; the pure-rational skeleton is in lemmas 5-8.
  * J-int. The integrality of a q - b p (a nonzero whole number has square at least 1) is proved
    in the .md; here only the algebraic reduction is checked.

Sources, read status (see the .md): note 37 sections 1-2 (read); note 38 section 1 (read);
note 39 sections 1-2 (read); note 41 sections 1-4 (read); o2 and o6 sibling leaves (read).
Nothing rests on any source that was not opened.
"""

from chemlean import *

mat = use("matrices")

M, b, j, H2, S, T, b0 = (unknown(n, above=0) for n in ("M", "b", "j", "H2", "S", "T", "b0"))
A, B, X, Y = (unknown(n, above=0) for n in ("A", "B", "X", "Y"))
a, bb, p, q = (unknown(n, above=0) for n in ("a", "bb", "p", "q"))


# --- 1. The binding rearrangement -------------------------------------------------------------


@theorem
def the_binding_is_the_flipped_energy():
    """b = 1 / M - j / (2 M^2) is the same as 2 b M^2 = 2 M - j (M > 0).

    This is the peak identity: at the turn R' = 0 the outer speed is |h| / M, so the outer
    Kepler energy is j / (2 M^2) - 1 / M, and b is its negative.
    """
    with given(M > 0, b == 1 / M - j / (2 * M * M), example=[M == 4, j == 1, b == 7 / 32]):
        return show(2 * b * M * M == 2 * M - j)


@theorem
def the_binding_matches_peak_over_one():
    """2 b M^2 = 2 M - j equals b = 1 / M - j / (2 M^2) (M > 0). The converse rearrangement."""
    with given(M > 0, 2 * b * M * M == 2 * M - j, example=[M == 4, j == 1, b == 7 / 32]):
        return show(b == 1 / M - j / (2 * M * M))


# --- 2. The peak sandwich ---------------------------------------------------------------------


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """b M <= 1, from 2 b M^2 = 2 M - j and j >= 0: b M^2 <= M, divide by M > 0."""
    with given(2 * b * M * M == 2 * M - j, j >= 0, M > 0, example=[M == 4, j == 1, b == 7 / 32]):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """b M >= 3 / 4 when j <= H2, M >= S and S > 2 H2: 2 b M^2 = 2 M - j >= 2 M - M / 2."""
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M >= S,
        S > 2 * H2,
        example=[M == 4, S == 4, H2 == 1, j == 1, b == 7 / 32],
    ):
        return (
            show(2 * j <= M)
            and show(4 * b * M * M >= 3 * M)
            and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])
        )


@theorem
def the_sharper_peak_lower_bound():
    """b M >= 1 - H2 / (2 M) when j <= H2: b M = 1 - j / (2 M) >= 1 - H2 / (2 M)."""
    with given(
        2 * b * M * M == 2 * M - j, j <= H2, M > 0, example=[M == 4, j == 1, H2 == 1, b == 7 / 32]
    ):
        return show(2 * M * b * M >= 2 * M - H2) and show(b * M >= 1 - H2 / (2 * M))


@theorem
def a_small_enough_binding_forces_a_high_peak():
    """b < b0 = 3 / (4 T) gives M > T, from 4 b M >= 3 and 4 b0 T = 3."""
    with given(
        4 * b * M >= 3,
        4 * b0 * T == 3,
        b < b0,
        T > 0,
        b > 0,
        example=[M == 8, T == 1, b == 1 / 8, b0 == 3 / 4],
    ):
        return show(4 * b * M >= 4 * b0 * T) and show(M > T, using=[4 * b * M > 4 * b * T])


# --- 3. Exact constants -----------------------------------------------------------------------


@theorem
def the_radical_identity():
    """(1/4) * 2^(3/2) = sqrt(2) / 2 = root(8) / 4, exactly.

    Links c1 = pi / 4 to the coefficient pi sqrt2 / 2 of C0.
    """
    return show(mat.root(8) == 2 * mat.root(2)) and show((1 / 4) * mat.root(8) == mat.root(2) / 2)


@theorem
def the_radical_identity_squared():
    """root(2)^2 = 2 and root(8)^2 = 8, so squaring the constant comparison is exact."""
    return show(mat.root(2) ** 2 == 2) and show(mat.root(8) ** 2 == 8)


@theorem
def pi_lies_between_three_and_four():
    """3 < pi < 4 and pi > 0 (numeric, from the library's pi bounds)."""
    return show(pi > 3) and show(pi < 4) and show(pi > 0)


# --- 4. Monotone power comparison (cleared, rational) -----------------------------------------


@theorem
def peak_below_twice_section_is_cubed_below_eight():
    """0 < M < 2 S gives M^3 < 8 S^3."""
    with given(M > 0, S > 0, M < 2 * S, example=[M == 1, S == 1]):
        return show(M**3 < 8 * S**3)


@theorem
def cubed_below_eight_is_peak_below_twice_section():
    """0 < M, 0 < S and M^3 < 8 S^3 give M < 2 S."""
    with given(M > 0, S > 0, M**3 < 8 * S**3, example=[M == 1, S == 1]):
        return show(M < 2 * S)


# --- 5. The two elementary monotonicity lemmas -------------------------------------------------


@theorem
def multiply_an_inequality_by_a_positive():
    """0 < A <= B and X > 0 give A X <= B X (used to carry positive constants pi, sqrt2)."""
    with given(A > 0, A <= B, X > 0, example=[A == 1, B == 2, X == 3]):
        return show(A * X <= B * X)


@theorem
def a_product_is_monotone():
    """0 < A <= B and 0 < X <= Y give A X <= B Y."""
    with given(A > 0, A <= B, X > 0, X <= Y, example=[A == 1, B == 2, X == 3, Y == 4]):
        return show(A * X <= B * Y)


# --- 6. The integrality reduction -------------------------------------------------------------


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then (a/b - p/q)^2 (b q)^2 >= 1, so the gap is at least 1 / (b q).

    a / b - p / q = (a q - b p) / (b q), so (a / b - p / q) (b q) = a q - b p. The
    integrality (a q - b p is a nonzero whole number, hence has absolute value at least 1) is
    proved in the .md.
    """
    with given(
        bb > 0, q > 0, (a * q - bb * p) ** 2 >= 1, example=[a == 1, bb == 2, p == 1, q == 3]
    ):
        return show(((a / bb - p / q) * (bb * q)) ** 2 >= 1)


@theorem
def the_whole_cycle_calculus():
    """All the exact pieces together (the joins J-force, J-beta, J-const are in the .md)."""
    return (
        the_binding_is_the_flipped_energy()
        and the_binding_matches_peak_over_one()
        and the_binding_is_at_most_one_over_the_peak()
        and the_binding_is_at_least_three_quarters_over_the_peak()
        and the_sharper_peak_lower_bound()
        and a_small_enough_binding_forces_a_high_peak()
        and the_radical_identity()
        and the_radical_identity_squared()
        and pi_lies_between_three_and_four()
        and peak_below_twice_section_is_cubed_below_eight()
        and cubed_below_eight_is_peak_below_twice_section()
        and multiply_an_inequality_by_a_positive()
        and a_product_is_monotone()
        and distinct_fractions_are_far_apart()
    )


# Prints:
#
#     the binding sandwich 3 / 4 <= b M <= 1, the radical identity, pi in (3, 4),
#     the monotone power comparison, and the integrality reduction: ok
#
@main
def show_cycle_calculus():
    print("b M in [3/4, 1]; (1/4) 2^(3/2) = root(8)/4 = root(2)/2; 3 < pi < 4;")
    print("M < 2S <=> M^3 < 8S^3; (a q - b p)^2 >= 1 => |a/b - p/q| >= 1/(b q): ok")
