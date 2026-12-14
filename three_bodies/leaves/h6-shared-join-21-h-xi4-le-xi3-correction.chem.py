"""Exact scalar checks for the shared join h6-shared-join-21-h-xi4-le-xi3-correction
(see the .md beside this file).

The consumer's term table (h4-k4-cnew-traverse-end-energy-tests, section 2, line 130) bounds

    rho beta/p^2 = O(p^7 xi^4)   at most   C_b p^4 xi^3,

with the one-line reason "p^7 <= p^4, xi^4 <= xi^3".  The second inequality needs xi <= 1,
but the tree has only xi <= xi_max <= X for a fixed X (note 185 section 2, read by the
consumer), and X need not be at most one.  The correction pays the extra p^3 xi with that
fixed X:

    p^7 xi^4 = (p^3 xi) (p^4 xi^3) <= p^3 X p^4 xi^3 <= X p^4 xi^3    (0 < p <= 1, 0 < xi <= X),

so with C_b >= 0 the row holds as C_b p^7 xi^4 <= (C_b X) p^4 xi^3.  If one wants the literal
constant C_b rather than C_b X, the factor p^3 X must be at most one, i.e. p <= X^(-1/3);
the program checks the polynomial form p^3 X <= 1.

This program checks, exactly and for every case:

  * the split p^7 xi^4 = (p^3 xi)(p^4 xi^3);
  * the old line under its missing hypothesis xi <= 1, and a rational counterexample at
    p = 1, xi = 2 showing xi <= X with X > 1 does not supply it;
  * the corrected row with X in the constant, and the variant with p^3 X <= 1;
  * that the p^10 row of the same table needs only p <= 1, not xi <= 1;
  * the transport through a signed error term bounded by the row, and through the four-term
    sum, where C_b is replaced by C_b X and the d-free form C p^4 xi^3 is kept;
  * sharpness: at p = 1, xi = X the corrected bound is an equality, so C_b X cannot be
    lowered to C_b uniformly on 0 < p <= 1 when X > 1.

It proves no analysis: there is none in this join.  The inputs J-xi and xi <= X are the
consumer's hypotheses, taken as given, not re-derived.  No float, no sorry, no new read join.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_fourth_power_splits_exactly():
    """p^7 xi^4 = (p^3 xi)(p^4 xi^3).  This is the task's route: the p^3 xi factor is what the
    consumer's old line silently dropped, and the p^4 xi^3 factor is the size it wanted."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, example=[p == exact("1/2"), xi == exact("1/2")]):
        return show(p**7 * xi**4 == (p**3 * xi) * (p**4 * xi**3))


@theorem
def the_old_line_holds_when_xi_is_at_most_one():
    """The consumer's checked subcase: for 0 < p <= 1 and 0 < xi <= 1, p^7 <= p^4 and
    xi^4 <= xi^3 give p^7 xi^4 <= p^4 xi^3.  This is valid, but xi <= 1 is not a hypothesis the
    tree has; only xi <= X is."""
    p, xi = unknown("p"), unknown("xi")
    with given(
        p > 0,
        xi > 0,
        p <= 1,
        xi <= 1,
        example=[p == exact("1/2"), xi == exact("1/2")],
    ):
        return show(p**7 * xi**4 <= p**4 * xi**3)


@theorem
def a_large_xi_breaks_the_old_line():
    """The old line is false without xi <= 1: at p = 1 and xi = 2, p^7 xi^4 = 16 > 8 = p^4 xi^3.
    So the gap is real and the correction is not cosmetic.  The constant-size instance is exact;
    no float is used."""
    p, xi = Fraction(1), Fraction(2)
    return (
        show(p**7 * xi**4 == Fraction(16))
        and show(p**4 * xi**3 == Fraction(8))
        and show(p**7 * xi**4 > p**4 * xi**3)
    )


@theorem
def the_corrected_row_carries_X_in_the_constant():
    """For 0 < p <= 1, 0 < xi <= X, X > 0 and C_b >= 0:
    p^7 xi^4 <= X p^4 xi^3 and C_b p^7 xi^4 <= (C_b X) p^4 xi^3.  The proof is
    (p^3 xi)(p^4 xi^3) <= (p^3 X)(p^4 xi^3) = p^3 (X p^4 xi^3) <= X p^4 xi^3, the last step
    because p^3 <= 1 and X p^4 xi^3 >= 0; then multiply by C_b >= 0."""
    p, xi, X, Cb = unknown("p"), unknown("xi"), unknown("X"), unknown("Cb")
    with given(
        p > 0,
        xi > 0,
        X > 0,
        Cb >= 0,
        p <= 1,
        xi <= X,
        example=[p == exact("1/2"), xi == exact("1/4"), X == 1, Cb == 1],
    ):
        return show(p**7 * xi**4 <= X * p**4 * xi**3) and show(
            Cb * p**7 * xi**4 <= Cb * X * p**4 * xi**3
        )


@theorem
def the_literal_constant_needs_p_cubed_X_at_most_one():
    """If the extra factor is dropped rather than kept in the constant, the hypothesis is
    p^3 X <= 1, i.e. p <= X^(-1/3); then p^7 xi^4 <= p^3 X p^4 xi^3 <= p^4 xi^3.  This is the
    second reading of the task's route, and it keeps C_b exactly instead of replacing it by
    C_b X.  Both readings leave a threshold on p that is free of d."""
    p, xi, X = unknown("p"), unknown("xi"), unknown("X")
    with given(
        p > 0,
        xi > 0,
        X > 0,
        xi <= X,
        p**3 * X <= 1,
        example=[p == exact("1/2"), xi == exact("1/2"), X == 1],
    ):
        return show(p**7 * xi**4 <= p**4 * xi**3)


@theorem
def the_p10_row_needs_only_p_le_one():
    """The neighbouring row R12/p^2 = O(p^10 xi^3) <= p^4 xi^3 is unaffected: p^10 = p^6 p^4
    and 0 < p^6 <= 1, so p^10 xi^3 <= p^4 xi^3 for every xi > 0.  No xi <= 1 is needed there;
    only the beta row had the gap."""
    p, xi = unknown("p"), unknown("xi")
    with given(
        p > 0,
        xi > 0,
        p <= 1,
        example=[p == exact("1/2"), xi == exact("2")],
    ):
        return show(p**10 * xi**3 <= p**4 * xi**3)


@theorem
def a_signed_error_bounded_by_the_row_is_bounded_by_the_corrected_row():
    """Consumer's use: if |e| <= C_b p^7 xi^4, then |e| <= (C_b X) p^4 xi^3.  Both signs are
    checked, so the two-sided bound the consumer needs in error_in_the_link_is_at_most_A_xi3
    follows from the corrected row."""
    p, xi, X, Cb, e = (
        unknown("p"),
        unknown("xi"),
        unknown("X"),
        unknown("Cb"),
        unknown("e"),
    )
    with given(
        p > 0,
        xi > 0,
        X > 0,
        Cb >= 0,
        p <= 1,
        xi <= X,
        e <= Cb * p**7 * xi**4,
        -e <= Cb * p**7 * xi**4,
        example=[
            p == exact("1/2"),
            xi == exact("1/4"),
            X == 1,
            Cb == 1,
            e == 0,
        ],
    ):
        return show(e <= Cb * X * p**4 * xi**3) and show(-e <= Cb * X * p**4 * xi**3)


@theorem
def the_four_term_sum_keeps_the_d_free_form():
    """Consumer's assembly: the four rows are at most C_b X p^4 xi^3, C_p p^4 xi^3,
    C_r p^4 xi^3 and C_f p^4 xi^3 with nonnegative constants.  Their sum is at most
    C p^4 xi^3 with C = C_b X + C_p + C_r + C_f: the same form as before, with C_b replaced
    by C_b X.  Since X and C_b are free of d, so is C."""
    Cb, Cp, Cr, Cf, X, p, xi, b1, b2, b3, b4 = (
        unknown(n)
        for n in (
            "Cb",
            "Cp",
            "Cr",
            "Cf",
            "X",
            "p",
            "xi",
            "b1",
            "b2",
            "b3",
            "b4",
        )
    )
    C = Cb * X + Cp + Cr + Cf
    with given(
        p > 0,
        xi > 0,
        X > 0,
        Cb >= 0,
        Cp >= 0,
        Cr >= 0,
        Cf >= 0,
        p <= 1,
        xi <= X,
        b1 <= Cb * X * p**4 * xi**3,
        b2 <= Cp * p**4 * xi**3,
        b3 <= Cr * p**4 * xi**3,
        b4 <= Cf * p**4 * xi**3,
        example=[
            Cb == 1,
            Cp == 1,
            Cr == 1,
            Cf == 1,
            X == 1,
            p == exact("1/2"),
            xi == exact("1/4"),
            b1 == 0,
            b2 == 0,
            b3 == 0,
            b4 == 0,
        ],
    ):
        return show(b1 + b2 + b3 + b4 <= C * p**4 * xi**3)


@theorem
def the_X_factor_is_attained_at_the_endpoint():
    """Sharpness of the corrected constant: at p = 1 and xi = X > 1, p^7 xi^4 = X^4 and
    X p^4 xi^3 = X^4, so the bound is an equality.  Thus C_b X cannot be lowered to C_b
    uniformly on 0 < p <= 1 when X > 1 (the literal-constant statement needs p <= X^(-1/3)).
    Exact rationals at X = 2; no float."""
    X, Cb = Fraction(2), Fraction(1)
    return (
        show(Cb * X**4 == Fraction(16))
        and show(Cb * X * X**3 == Fraction(16))
        and show(Cb * X**4 == Cb * X * X**3)
    )
