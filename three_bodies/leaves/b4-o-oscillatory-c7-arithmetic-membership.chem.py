"""Lemma b4-o-oscillatory-c7-arithmetic-membership: the integrality step behind o7 Lemma 4.

The lemma is `nonzero_integer_is_at_least_one`, the only named `sorry` of
`o7-rational-start-on-the-infinite-orbit.chem.py`: a nonzero whole number has square at
least one, i.e. the cross difference `a q - b p` of integer pairs, when nonzero, has
absolute value at least one. Discharging it discharges `the_whole_arithmetic_lemma`.

**What this program checks** (all exact, no `sorry`):

1. clearing the denominators is exact: `(a/b - p/q) (b q) = a q - b p`;
2. a zero cross difference is exactly "the fractions are equal" (so "distinct" is "`m != 0`");
3. the order dichotomy over the reals: `m^2 >= 1` exactly outside the open unit interval
   `(-1, 1)`, by the three cases `m >= 1`, `m <= -1`, `-1 < m < 1`;
4. `1/2` is a nonzero real with square below 1 (so the bare statement over the reals is false);
5. the cleared `1 / (b q)` bound from `(a q - b p)^2 >= 1` (o7's own reduction, re-checked);
6. the same bound from each order case `a q - b p >= 1` and `a q - b p <= -1`.

**What this program cannot check, and why** (proved in the .md, section 3):

* that a nonzero whole number `m` is `>= 1` or `<= -1`. This is the discreteness of the
  integers. It is NOT expressible in chemlean: every chemlean hypothesis or claim is a
  Boolean combination of polynomial (in)equalities in the unknowns, whose solution set in one
  variable is a finite union of points and intervals; the set of whole numbers is neither, so
  "`m` is a whole number" is not a chemlean hypothesis. The bare statement over the reals is
  also FALSE (`m = 1/2`), which theorem 4 shows and the prover reports. And no `repeats`
  invariant can carry the integrality: preservation forces the invariant's truth set to be
  closed under `+-1`, and excluding `(-1,1) \\ {0}` then forces it to be the whole number set.
  So no chemlean claim can state it, and the program leaves the disjunction to the hand proof
  of the .md. It therefore holds NO `sorry`.

Joins made by reading: none. Every fact used here is checked below, or is the integers'
discreteness, which is the ambient axiom of `Z` and is proved by hand in the .md (section 2),
not read from a source.

Sources: note 143's arithmetic, already recorded by `o7`; `b4-o-oscillatory-cycle-calculus.md`
part 6 states the same hand proof; this leaf supersedes it with the exact statement, the
expressibility obstruction of section 3, and the labelling clarification of section 5.
"""

from chemlean import *

a, b, p, q = (unknown(n) for n in ("a", "b", "p", "q"))
m = unknown("m")


# --- The algebra of the cross difference. ---


@theorem
def clearing_the_denominators_is_exact():
    """(a/b - p/q) (b q) = a q - b p exactly, for b, q nonzero."""
    with given(b > 0, q > 0, example=[a == 1, b == 2, p == 1, q == 3]):
        return show((a / b - p / q) * (b * q) == a * q - b * p)


@theorem
def a_zero_cross_difference_means_equal_fractions():
    """a q - b p = 0 gives a/b = p/q, for b, q nonzero (the contrapositive is "distinct")."""
    with given(b > 0, q > 0, a * q - b * p == 0, example=[a == 1, b == 2, p == 1, q == 2]):
        return show(a / b == p / q)


# --- The order dichotomy over the reals (the expressible boundary). ---


@theorem
def a_square_is_at_least_one_exactly_outside_the_unit_interval():
    """For a real m, m^2 >= 1 exactly outside (-1, 1): the cases m >= 1, m <= -1 and
    -1 < m < 1 together characterise it. This is the whole of the integrality that the
    reals can see; the missing input is that m is a whole number (see the module note)."""
    if m >= 1:
        return show(m * m >= 1)
    if m <= -1:
        return show(m * m >= 1)
    return show(m * m < 1)


@theorem
def inside_the_unit_interval_the_square_is_below_one():
    """-1 < m < 1 gives m^2 < 1: the interior of the excluded gap, as a `given` form."""
    with given(m > -1, m < 1, example=[m == 0]):
        return show(m * m < 1)


@theorem
def a_nonzero_real_square_can_be_below_one():
    """The bare statement over the reals is FALSE: 1/2 is nonzero with square 1/4 < 1."""
    return show(exact("1/2") * exact("1/2") < 1) and show(exact("1/2") != 0)


# --- The distance bound (o7 Lemma 4), in the cleared form. ---


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then ((a/b - p/q)(b q))^2 >= 1, the cleared 1/(b q) bound.

    The hypothesis (a q - b p)^2 >= 1 is exactly the integrality conclusion
    |a q - b p| >= 1; this is the algebraic reduction of o7 Lemma 4.
    """
    with given(b > 0, q > 0, (a * q - b * p) ** 2 >= 1, example=[a == 1, b == 2, p == 1, q == 3]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)


@theorem
def the_distance_bound_when_the_cross_difference_is_one_or_more():
    """Given a q - b p >= 1 (b, q > 0), the fractions are at least 1/(b q) apart, squared."""
    with given(b > 0, q > 0, a * q - b * p >= 1, example=[a == 4, b == 3, p == 1, q == 1]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)


@theorem
def the_distance_bound_when_the_cross_difference_is_minus_one_or_less():
    """Given a q - b p <= -1 (b, q > 0), the fractions are at least 1/(b q) apart, squared."""
    with given(b > 0, q > 0, a * q - b * p <= -1, example=[a == 1, b == 3, p == 2, q == 1]):
        return show(((a / b - p / q) * (b * q)) ** 2 >= 1)
