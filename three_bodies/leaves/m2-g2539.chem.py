"""Leaf m2-g2539: a finite upper bound and the order force a finite lower bound.

Canonical micro-obligation g2539, consumer T1-11 in child `T1`
("Every accepted certificate implies its stated answer").  The row is
[m1-extract-t1.md](m1-extract-t1.md) line 54 (T1-11).  Ledger entry: undefined.

Exact hypotheses:
    L, M in {finite, infinite}, ordered by finite < infinite;  L <= M.
Exact conclusion:
    not (M = finite and L = infinite).
Single step:
    two-element order: M = finite and L <= M force L = finite.

How the two-element order is carried.  chemlean has no symbolic value type, so the
two-element chain `finite < infinite` is carried by the order-preserving bijection

    finite -> 0,   infinite -> 1

onto the two endpoints of the unit interval.  This is a bijection of ordered
two-element sets, so it loses nothing: `finite < infinite` becomes `0 < 1`, and
`L <= M` becomes the real inequality `L <= M`.  Membership in `{0, 1}` is the
equation `t (1 - t) = 0`; that this equation is exactly `t in {0, 1}` over the
reals is checked below in both directions (`a_two_valued_number_is_finite_or_infinite`,
`finite_satisfies_the_membership_equation`, `infinite_satisfies_the_membership_equation`).
So the antecedents below are exactly the obligation's antecedents, with no extra
hypothesis and nothing dropped.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the two unknowns, and the representation of the two-element order is
machine-checked.  No source is used, no float is used, no `sorry` is used, and
nothing is composed with another leaf.

The obligation is carried by these theorems:
  * the three representation lemmas above, which state that membership in the
    carried two-element set is exactly the equation;
  * `finite_upper_and_the_order_force_a_finite_lower`, the obligation's single
    step, and its mirror `an_infinite_lower_and_the_order_force_an_infinite_upper`;
  * `g2539`, the micro-implication itself, with exactly its antecedents;
  * `the_concrete_two_element_order_excludes_the_obligations_fourth_pair`, a
    finite enumeration of all four value pairs as corroboration.

No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no wave-integral
composition, no float, no hidden desired conclusion in the givens, no weakening,
and no dropped case.
"""

from chemlean import *

# The two-element order, carried order-preservingly onto the endpoints of the unit
# interval: finite is the least element 0, infinite is the greatest element 1.
FINITE = 0
INFINITE = 1

# The two quantities of the micro-implication.  Their values are restricted to the
# two-element set only by the membership equations in each theorem's `given`, never
# by a bound built into the unknowns.
L = unknown("L")
M = unknown("M")

# A single carried quantity, for the representation lemmas.
t = unknown("t")


# --- The representation of the two-element set is exact -----------------------------------------


@theorem
def a_two_valued_number_is_finite_or_infinite():
    """If t (1 - t) = 0 then t is finite or infinite, i.e. t = 0 or t = 1.

    Over the reals the two factors multiply to zero only if one of them is zero:
    t = 0 (finite) or 1 - t = 0 (infinite).  The two cases t = finite and
    t != finite are both shown; in the second, t (1 - t) = 0 with t != 0 gives
    t = 1 = infinite.
    """
    with given(t * (1 - t) == 0):
        if t == FINITE:
            return show(t == FINITE)
        return show(t == INFINITE)


@theorem
def finite_satisfies_the_membership_equation():
    """The finite endpoint, t = 0, satisfies t (1 - t) = 0."""
    with given(t == FINITE):
        return show(t * (1 - t) == 0)


@theorem
def infinite_satisfies_the_membership_equation():
    """The infinite endpoint, t = 1, satisfies t (1 - t) = 0."""
    with given(t == INFINITE):
        return show(t * (1 - t) == 0)


# --- The single step of the micro-obligation ----------------------------------------------------


@theorem
def finite_upper_and_the_order_force_a_finite_lower():
    """M = finite and L <= M force L = finite.

    M = 0 and L <= M give L <= 0.  Membership L (1 - L) = 0 leaves only L = 0 or
    L = 1; L <= 0 rules out L = 1.  Hence L = 0, which is finite.  This is the
    obligation's single step.
    """
    with given(M == FINITE, L <= M, L * (1 - L) == 0):
        return show(L == FINITE)


@theorem
def an_infinite_lower_and_the_order_force_an_infinite_upper():
    """L = infinite and L <= M force M = infinite, the mirror of the single step.

    L = 1 and L <= M give M >= 1.  Membership M (1 - M) = 0 leaves only M = 0 or
    M = 1; M >= 1 rules out M = 0.  Hence M = 1, which is infinite.
    """
    with given(L == INFINITE, L <= M, M * (1 - M) == 0):
        return show(M == INFINITE)


# --- The micro-implication, with exactly its antecedents ----------------------------------------


@theorem
def g2539():
    """L, M in {finite, infinite}; L <= M  ==>  not (M = finite and L = infinite).

    The two paths are M = finite and M != finite.  Where M = finite, the single
    step makes L finite, so L is not infinite, and the conjunction is false.
    Where M != finite, its first conjunct is already false, so the conjunction is
    false.  The two paths are every case of the two-element set, and neither
    drops a value.  The three givens are exactly the antecedents: the membership
    equations for L and M and the order L <= M.
    """
    with given(L * (1 - L) == 0, M * (1 - M) == 0, L <= M):
        if M == FINITE:
            return show(not (M == FINITE and L == INFINITE))
        return show(not (M == FINITE and L == INFINITE))


# --- Corroboration: every value pair, evaluated exactly -----------------------------------------


@theorem
def the_concrete_two_element_order_excludes_the_obligations_fourth_pair():
    """The four value pairs, checked exactly: the implication holds in all four.

    The pairs (L, M) are the four combinations of finite = 0 and infinite = 1.  For
    each, the membership equations hold by construction.  The obligation is the
    implication `L <= M -> not (M = finite and L = infinite)`, which is true in all
    four pairs (vacuously in the one pair where L <= M fails).  This is a finite
    check of the carried two-element order, not the symbolic proof above.
    """
    values = (FINITE, INFINITE)
    for lower in values:
        for upper in values:
            if lower * (1 - lower) != 0 or upper * (1 - upper) != 0:
                return False
            if lower <= upper and upper == FINITE and lower == INFINITE:
                return False
    return True
