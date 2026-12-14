"""Leaf m2-g2573: the ceiling two-sided bounds `Q >= R^C` and `Q <= 2 R^C`.

Canonical micro-obligation g2573, consumer R3G-05
(child `r3-grid-approximation`, under parent R, LEAF_B.md).  Ledger entry: undefined; the
exact statement is the one supplied with the leaf, and it is row R3G-05 of
`m1-extract-r3-grid-approximation.md`.

Exact hypotheses:
    R >= 1;   C > 0;   Q an integer with R^C <= Q <= R^C + 1.
Exact conclusion:
    Q >= R^C;   Q <= 2 R^C.
Single step:
    the lower bound is a given; the upper is R^C + 1 <= 2 R^C since R^C >= 1.

What is checked here, and the one gap
-------------------------------------
The quantity `R^C` is written below as the free real `Rc`.  Chemlean's certificate language
has no exponential of an unknown: `R ** C` with an unknown `C` is refused with
"the power of an unknown has to be a whole number", and the extraction (its D2) records that
`exp` and `log` of an unknown are not in the language either.  So the one real-analysis step
this obligation needs,

    R >= 1 and C > 0  ==>  R^C >= 1,

cannot be stated, let alone checked, by chemlean.  It is therefore NOT proved here and is NOT
silently joined: this file proves the exact *arithmetic core* of g2573 once the single bound
`Rc >= 1` is in hand, and nothing more.  The exact micro-implication g2573 is left open by
this leaf; the gap is stated in m2-g2573.md and is not dressed up as a proof.

Joins made by reading (no program checks them): the identification `Rc = R^C` and the
derivation of `Rc >= 1` from `R >= 1, C > 0` are exactly the gap above.  They are not used
as if they were proved: every theorem below either takes `Rc <= Q_` or `Rc >= 1` as a
hypothesis or shows that without `Rc >= 1` the upper bound is false.  No source is used, no
float is used, there is no definite integral (A06), no trigonometry (A15), no wave-integral
composition, and no other leaf.  No `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

# Rc denotes the real number R^C.  The power is a symbol here: an unknown exponent C is not
# in chemlean's language, so R^C itself cannot be written.  Q_ is the integer grid size.
Rc = unknown("Rc")  # stands for R^C
Q_ = unknown("Q_")  # the integer grid size


@theorem
def the_lower_bound_is_the_given():
    """R^C <= Q  ==>  Q >= R^C.

    The lower half of the conclusion is literally the first half of the two-sided bound; no
    arithmetic is used beyond reading the given.
    """
    with given(Rc <= Q_):
        return show(Rc <= Q_)


@theorem
def r_to_the_c_plus_one_is_at_most_twice():
    """R^C >= 1  ==>  R^C + 1 <= 2 R^C.

    The one inequality that turns the upper given into the upper bound.  It is where the
    hypothesis `R^C >= 1` earns its place, and it is the only place that hypothesis is needed.
    """
    with given(Rc >= 1):
        return show(Rc + 1 <= 2 * Rc)


@theorem
def the_upper_bound_once_r_to_the_c_is_at_least_one():
    """R^C >= 1, R^C <= Q <= R^C + 1  ==>  Q <= 2 R^C.

    `Q <= R^C + 1 <= 2 R^C`; the middle step is the previous theorem.
    """
    with given(Rc >= 1, Rc <= Q_, Rc + 1 >= Q_):
        return show(2 * Rc >= Q_)


@theorem
def the_arithmetic_core_of_g2573():
    """R^C >= 1, R^C <= Q <= R^C + 1  ==>  Q >= R^C and Q <= 2 R^C.

    The whole content of g2573 once the bound `R^C >= 1` is supplied.  Chemlean cannot supply
    that bound: `R^C` with an unknown exponent `C` is not in the language.  This theorem is the
    arithmetic core, therefore, and not the exact micro-obligation.
    """
    with given(Rc >= 1, Rc <= Q_, Rc + 1 >= Q_):
        return show(Rc <= Q_) and show(2 * Rc >= Q_)


# --- The bound R^C >= 1 cannot be dropped: without it the upper bound is false ---------------

# Rc = 1/4, Q = 1:  Rc <= Q <= Rc + 1 holds, but Q <= 2 Rc fails (1 > 1/2).
RC_SMALL = Q(1, 4)
Q_ONE = Q(1)


@theorem
def without_r_to_the_c_at_least_one_the_upper_bound_fails():
    """Rc = 1/4, Q = 1 satisfy Rc <= Q <= Rc + 1 but not Q <= 2 Rc.

    An exact rational witness that the hypothesis `Rc >= 1` is essential and cannot be
    dropped.  It is exactly the lower bound on `R^C` that the exact hypotheses `R >= 1, C > 0`
    are meant to supply, and exactly the step chemlean cannot check.
    """
    return RC_SMALL <= Q_ONE and Q_ONE <= RC_SMALL + 1 and Q_ONE > 2 * RC_SMALL


# --- Non-vacuity: one exact instance of the core with R^C >= 1 -------------------------------

# Rc = 3/2, Q = 2:  Rc <= Q <= Rc + 1 and both conclusions hold.
RC_GOOD = Q(3, 2)
Q_TWO = Q(2)


@theorem
def an_exact_instance_satisfies_the_core():
    """Rc = 3/2, Q = 2 meet Rc >= 1, Rc <= Q <= Rc + 1, Q >= Rc and Q <= 2 Rc.

    Non-vacuity evidence for the arithmetic core, not a different or weaker claim.
    """
    return (
        RC_GOOD >= 1
        and RC_GOOD <= Q_TWO
        and Q_TWO <= RC_GOOD + 1
        and Q_TWO >= RC_GOOD
        and Q_TWO <= 2 * RC_GOOD
    )
