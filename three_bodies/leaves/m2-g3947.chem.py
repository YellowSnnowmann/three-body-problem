"""Leaf m2-g3947: `N0 >= 1` for `x = m/(2e)`, `N0 = floor(x) + 1`, M1O-A6.

Canonical micro-obligation g3947, consumer M1O-A6 of the child
`m1o-outside-band-lyapunov` (parent M1 in LEAF_B.md).  Ledger entry g3947 (shard-1.json)
reproduces row M1O-A6 of `m1-extract-m1o-outside-band-lyapunov.md` word for word.

Exact hypotheses (all of them, and nothing else):

    m > 0,
    e > 0,
    x = m / (2 e),
    N0 = floor(x) + 1.

Exact conclusion:

    N0 >= 1.

Single step, as the ledger states it: `x > 0` gives `floor(x) >= 0`.

STATUS: the micro-obligation is NOT proved in this file, and this is recorded rather than
hidden.  The single step `x > 0 gives floor(x) >= 0` is a fact about the integer floor
function.  It needs the integrality of `floor(x)`: the reals are dense, so a real `f` with
`f <= x < f + 1` and `x > 0` may still be negative (`f = -1/2`, `x = 1/4`).  chemlean has no
integer type and no `floor` primitive: every `unknown` is a real number, and `given(...)`
accepts only comparisons of reals.  So `floor(x)` cannot be spelled, its integrality cannot be
stated, and the step cannot be checked.  The file therefore proves the two checkable halves
and isolates the one uncheckable step, and it records an exact real witness showing that the
two floor brackets alone do not force `floor(x) >= 0`.

WHAT THIS FILE PROVES, with chemlean's existing exact rules and no `sorry`
  * `the_denominator_two_e_is_positive`: `e > 0`  ==>  `2 e > 0`.  The denominator of
    `m/(2e)` is positive.
  * `x_is_positive`: `m > 0`, `e > 0`, `x = m/(2e)`  ==>  `x > 0`.  The first half of the
    single step: the argument of the floor is positive.  This is row M1O-P3 (g3857), rechecked
    here so the leaf is self-contained.
  * `a_nonnegative_floor_gives_N0_at_least_one`: `f >= 0`, `N0 = f + 1`  ==>  `N0 >= 1`.  The
    order half of the obligation, with `f` standing for `floor(x)`.
  * `g3947_conditional_on_the_floor_bound`: under exactly the four antecedents *plus* the
    floor's nonnegativity `f >= 0`, the conclusion `N0 >= 1`.  This is a conditional core,
    NOT g3947: `f >= 0` is the very step the obligation needs, and it is an added hypothesis
    here, named as such.
  * `the_two_floor_brackets_do_not_force_a_nonnegative_floor`: an exact real witness
    (`x = 1/4`, `f = -1/2`) that meets `x > 0`, `f <= x`, `x < f + 1` and `N0 = f + 1`, yet
    has `N0 < 1`.  So no encoding of the floor by its two real brackets can prove g3947;
    integrality is load-bearing and chemlean cannot state it.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational instance of the
    full obligation (`m = 1`, `e = 1`, `x = 1/2`, `floor(x) = 0`, `N0 = 1`) meeting every
    antecedent and the conclusion, so the antecedent set is not empty.

WHAT THIS FILE DOES NOT CLAIM
  * It does not prove g3947.  The step `x > 0 gives floor(x) >= 0` is left open; it needs the
    integer floor, which chemlean cannot express.  No theorem here is named g3947 without the
    extra `f >= 0` hypothesis.
  * It does not prove that `floor` exists, that `N0` is an integer, or any dynamical fact of
    the child.  It does not close consumer M1O-A6, the child, or any node of LEAF_B.md.
  * No `sorry`, no hand join of two proved claims, no cited source, no A06 (FTC2), no A15
    (symbolic trigonometry), no wave-integral composition, no float proof.  No desired
    conclusion is hidden in the givens, and no case is dropped or weakened: the conditional
    core holds for every real `m, e, x, N0, f` meeting its stated sign hypotheses; the algebra
    assumes no integrality of `f`.

Joins made by reading: none between checked claims.  The identification of `f` with the
ledger's `floor(x)` is the ledger's reading and is not checked; the algebra holds for any
reals.  The floor step itself is the unproved step, not a join.
"""

from fractions import Fraction as Q

from chemlean import *

# The quantities the obligation names.  `f` is the ledger's `floor(x)`, carried as a real
# symbol because chemlean has no floor primitive; `N0 = floor(x) + 1` is the equation
# `N0 == f + 1`.  Nothing here assumes `f` is an integer.
m = unknown("m")
e = unknown("e")
x = unknown("x")
N0 = unknown("N0")
f = unknown("floor(x)")


# --- The two checkable halves of the single step --------------------------------------------


@theorem
def the_denominator_two_e_is_positive():
    """e > 0  ==>  2 e > 0.

    The denominator `2 e` of `m/(2e)` is positive: `2 > 0` and `e > 0`, and a product of two
    positive reals is positive.
    """
    with given(e > 0):
        return show(2 * e > 0)


@theorem
def x_is_positive():
    """m > 0, e > 0, x = m/(2e)  ==>  x > 0.

    The first half of the ledger's single step: the argument `x` of the floor is positive.
    The numerator `m` is positive and the denominator `2 e` is positive (the previous
    theorem), so the quotient is positive.  This is row M1O-P3 (g3857), rechecked here.
    """
    with given(e > 0), given(m > 0, x == m / (2 * e)):
        return show(x > 0, using=[the_denominator_two_e_is_positive()])


@theorem
def a_nonnegative_floor_gives_N0_at_least_one():
    """f >= 0 and N0 = f + 1  ==>  N0 >= 1.

    The order half of the obligation: once the floor value `f` is not below zero, adding one
    puts `N0` at one or above.  This uses only the equation for `N0` and the sign of `f`; it
    does not use `x`, `m` or `e`, and it holds for every real `f`, integer or not.
    """
    with given(f >= 0, N0 == f + 1):  # noqa: SIM300 (the row states N0 = floor(x) + 1)
        return show(N0 >= 1)


# --- The conditional core: the obligation plus the missing floor bound -----------------------


@theorem
def g3947_conditional_on_the_floor_bound():
    """m > 0, e > 0, x = m/(2e), N0 = f + 1, f >= 0  ==>  N0 >= 1.

    This is NOT g3947.  It is g3947's four antecedents together with the extra hypothesis
    `f >= 0`, which is exactly the step `x > 0 gives floor(x) >= 0` the obligation needs.
    With that step supplied, the positivity of `x` and the order on `N0` chain to the
    conclusion.  The extra hypothesis is named here, not hidden in the four antecedents.
    """
    with (
        given(e > 0),
        given(m > 0, x == m / (2 * e), f + 1 == N0, f >= 0),
    ):
        positive = show(x > 0, using=[x_is_positive()])
        above_one = show(
            N0 >= 1,
            using=[a_nonnegative_floor_gives_N0_at_least_one()],
        )
        return positive and above_one


# --- The gap is real: the two floor brackets do not force a nonnegative floor ---------------
#
# x = 1/4, f = -1/2.  Then x > 0, f = -1/2 <= 1/4 = x, and x = 1/4 < 1/2 = f + 1, and
# N0 = f + 1 = 1/2, yet N0 = 1/2 < 1.  The number f is not the floor of anything (it is not an
# integer), but every real inequality available in chemlean holds for it.  So the reals alone
# cannot carry the floor step: it needs the integrality of f, which chemlean cannot state.


@theorem
def the_two_floor_brackets_do_not_force_a_nonnegative_floor():
    """x = 1/4, f = -1/2, N0 = f + 1 satisfy every real floor bracket, yet N0 < 1.

    This is an exact rational witness, not a float.  It shows that the antecedent
    `N0 = floor(x) + 1`, read only through its two real brackets `f <= x` and `x < f + 1`,
    together with `x > 0`, does not imply `N0 >= 1`.  The missing ingredient is that `f` is an
    integer, and chemlean has no integer type.  Hence the single step cannot be checked here.
    """
    x0 = Q(1, 4)
    f0 = Q(-1, 2)
    n0 = f0 + 1
    return x0 > 0 and f0 <= x0 and x0 < f0 + 1 and n0 == f0 + 1 and n0 < 1


# --- Non-vacuity: an exact instance of the full obligation ----------------------------------
#
# m = 1, e = 1.  Then x = m/(2e) = 1/2 > 0 and floor(x) = 0, so N0 = 0 + 1 = 1, and N0 >= 1.
# The floor is taken with exact rational arithmetic on an exact rational, not a float.

M0, E0 = Q(1), Q(1)
X0 = M0 / (2 * E0)  # 1/2
F0 = Q(0)  # floor(1/2) = 0, exact
N_00 = F0 + 1  # 1


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """m = 1, e = 1, x = 1/2, floor(x) = 0, N0 = 1: every antecedent and the conclusion hold.

    Checks `m > 0`, `e > 0`, `x = m/(2e)`, `N0 = floor(x) + 1` and `N0 >= 1` in exact rational
    arithmetic.  `floor(1/2) = 0` is also checked by its two defining brackets `0 <= 1/2 < 1`.
    This is evidence that the antecedent set is not empty, not a proof.
    """
    return (
        M0 > 0
        and E0 > 0
        and X0 == M0 / (2 * E0)
        and F0 <= X0
        and X0 < F0 + 1
        and N_00 == F0 + 1
        and N_00 >= 1
    )


@main
def show_it():
    print("g3947: m>0, e>0, x=m/(2e), N0=floor(x)+1  ==>  N0>=1")
    print("checked: x>0, and N0>=1 from floor(x)>=0; NOT checked: x>0 gives floor(x)>=0.")
