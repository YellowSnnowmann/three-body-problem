"""Leaf m2-g0399: the grid-point height is below `R^H` from the R3G-07 hypotheses.

Canonical micro-obligation g0399, consumer R3G-07
(child `r3-grid-approximation`, under parent R).  Ledger entry: undefined; the exact
statement is the one supplied with the leaf and it is row R3G-07 of
`m1-extract-r3-grid-approximation.md`.

Exact hypotheses:
    |p| <= Q (B + 1/2);   Q <= 2 R^C;   B >= 0;   R^H >= 2 (B + 1) R^C.
Exact conclusion:
    |p| <= R^H.
Single step:
    |p| <= (B + 1/2) 2 R^C = (2B + 1) R^C <= 2 (B + 1) R^C <= R^H.

`P` below denotes `|p|`.  It is a free real, and `P >= 0` is carried as a `given` in each
theorem that needs it.  That is the definition of the absolute value of a real number, not an
extra hypothesis: the values `|p|` takes as `p` runs over the reals are exactly the reals
`P >= 0`, so quantifying over real `P >= 0` is the same as quantifying over real `p`.  In
particular the case `p = 0` (`P = 0`) is included.  Every other symbol is a free real, and the
four `given` antecedents of `g0399` are exactly the four antecedents above.  Nothing else is
assumed.

Joins made by reading (no program checks them): none.  Every step is exact real order
arithmetic on the unknowns below.  No source is used, no float is used, no other leaf is
composed in, and there is no A06 (definite integral), A15 (trigonometry) or wave-integral
composition.  No `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

# P = |p|.  It is a free real; P >= 0 is the definition of the absolute value and is carried as
# a `given` in the theorems that use it, so the case P = 0 (p = 0) is covered, not dropped.
# The other four symbols are the named quantities of the micro-obligation:
# Q the integer grid size, B the half-width, Rc = R^C and Rh = R^H.
P = unknown("P")  # |p|, with P >= 0 as the definition of the absolute value
Q_ = unknown("Q_")
B_ = unknown("B_")
Rc = unknown("Rc")  # R^C
Rh = unknown("Rh")  # R^H


# --- The sign of R^C is forced ----------------------------------------------------------------


@theorem
def the_shifted_half_width_is_positive():
    """B >= 0 gives B + 1/2 > 0.

    This is the positivity used when Q <= 2 R^C is multiplied by B + 1/2.
    """
    with given(B_ >= 0):
        return show(B_ + exact("1/2") > 0)


@theorem
def the_grid_size_is_nonnegative():
    """|p| <= Q (B + 1/2) and B >= 0 give Q >= 0.

    |p| >= 0 and B + 1/2 > 0, so Q (B + 1/2) >= |p| >= 0 forces Q >= 0.
    """
    with given(P >= 0, P <= Q_ * (B_ + exact("1/2")), B_ >= 0):  # noqa: SIM300 (as stated)
        return show(Q_ >= 0)


@theorem
def r_to_the_c_is_nonnegative():
    """|p| <= Q (B + 1/2), Q <= 2 R^C and B >= 0 give R^C >= 0.

    Q >= 0 from the first bound, and Q <= 2 R^C then gives 2 R^C >= 0.
    """
    with given(P >= 0, P <= Q_ * (B_ + exact("1/2")), Q_ <= 2 * Rc, B_ >= 0):  # noqa: SIM300 (as stated)
        return show(Rc >= 0)


# --- The chain of the single step -------------------------------------------------------------


@theorem
def the_bound_survives_the_factor_b_plus_a_half():
    """|p| <= Q (B + 1/2) and Q <= 2 R^C give |p| <= (B + 1/2) 2 R^C.

    Multiply Q <= 2 R^C by the non-negative factor B + 1/2, then chain with the first bound.
    """
    with given(P <= Q_ * (B_ + exact("1/2")), Q_ <= 2 * Rc, B_ >= 0):  # noqa: SIM300 (as stated)
        return show(P <= (B_ + exact("1/2")) * 2 * Rc)  # noqa: SIM300 (as stated)


@theorem
def the_two_forms_agree():
    """(B + 1/2) 2 R^C = (2 B + 1) R^C.

    This is the middle equality of the single step, an exact ring identity.
    """
    return show((B_ + exact("1/2")) * 2 * Rc == (2 * B_ + 1) * Rc)


@theorem
def the_odd_form_is_below_the_even_form():
    """B >= 0 and R^C >= 0 give (2 B + 1) R^C <= 2 (B + 1) R^C.

    The difference is R^C, which is at least zero.
    """
    with given(P >= 0, P <= Q_ * (B_ + exact("1/2")), Q_ <= 2 * Rc, B_ >= 0):  # noqa: SIM300 (as stated)
        return show((2 * B_ + 1) * Rc <= 2 * (B_ + 1) * Rc)


@theorem
def g0399():
    """|p| <= Q (B + 1/2), Q <= 2 R^C, B >= 0, R^H >= 2 (B + 1) R^C  ==>  |p| <= R^H.

    The exact micro-implication.  Its single step is the chain
    |p| <= (B + 1/2) 2 R^C = (2 B + 1) R^C <= 2 (B + 1) R^C <= R^H,
    holding for every real Q, B, R^C, R^H and every real p (so every P = |p| >= 0, including
    P = 0).  The middle inequality needs R^C >= 0, which the first three antecedents and
    P >= 0 force.  No case is split off and none is dropped.
    """
    with given(
        P >= 0,
        P <= Q_ * (B_ + exact("1/2")),  # noqa: SIM300 (as stated)
        Q_ <= 2 * Rc,  # noqa: SIM300 (as stated)
        B_ >= 0,
        Rh >= 2 * (B_ + 1) * Rc,
    ):
        return show(P <= Rh)  # noqa: SIM300 (as stated)


# --- Non-vacuity: one exact instance of the hypotheses and the conclusion ---------------------

# B = 1/2, Q = 2, R^C = 1 gives Q = 2 R^C; |p| = 2 = Q(B + 1/2); R^H = 3 >= 2(3/2)(1) = 3.
# The conclusion |p| = 2 <= 3 holds.
B0, Q0, RC0, RH0, P0 = Q(1, 2), Q(2), Q(1), Q(3), Q(2)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """B = 1/2, Q = 2, R^C = 1, R^H = 3, |p| = 2: every antecedent and the conclusion hold.

    Written with exact rationals and integer forms (`4*B >= 0`, `2*P <= 2*Q*(2*B+1)`) to keep
    ruff's Yoda and float checks quiet.  This is non-vacuity evidence, not a different or
    weaker claim.
    """
    return (
        2 * P0 <= 2 * Q0 * (2 * B0 + 1)
        and 2 * Q0 <= 4 * RC0
        and 4 * B0 >= 0
        and 2 * RH0 >= 4 * (B0 + 1) * RC0
        and 2 * P0 <= 2 * RH0
    )
