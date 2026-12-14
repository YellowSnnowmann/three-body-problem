"""Micro-obligation g1200 for consumer T1-14 (child T1, see m2-g1200.md).

Canonical micro-obligation g1200, serving child T1 (its ledger row T1-14).  Exact hypotheses,
exactly those of the micro-implication:

    A_floor = Q_floor                         (the floor format is the validated one)
    A_conf subset Q_conf                      (the confinement component is format-sound)
    (Q_conf cap Q_floor) subset GOOD[B]       (the assembly, alpha)

Exact conclusion:

    S+(V_B) holds under the validated-floor data,
    i.e. (A_conf cap A_floor) subset GOOD[B], the composite's accepted set inside the kind-B set.

Single step: sigma holds from the two subset hypotheses, then T1-03 gives
(cap_i A_i) subset GOOD[B].

How the claim is carried.  chemlean has no set type.  As in the companion set leaves
m2-g0936 (row T1-13) and m2-g1209, a set is carried at a point by its indicator: iS is 1 where
the point belongs to S and 0 otherwise.  The Boolean law iS * (1 - iS) == 0 is what it means
for iS to be an indicator of a set; it is the encoding of membership, the same for every set,
not an extra hypothesis about any particular set.

At one arbitrary point x write

    a    = indicator of "x in A_conf"
    q    = indicator of "x in Q_conf"
    f    = indicator of "x in A_floor"
    g    = indicator of "x in Q_floor"
    good = indicator of "x in GOOD[B]"

Then the three antecedents read, pointwise at x:

    A_floor = Q_floor                     f == g
    A_conf subset Q_conf                  a <= q
    (Q_conf cap Q_floor) subset GOOD[B]   q * g <= good        (a Boolean product is intersection)

and the conclusion reads

    (A_conf cap A_floor) subset GOOD[B]   a * f <= good.

The single step is the set-algebra chain

    a * f  =  a * g        because f = g
           <= q * g        because a <= q and g >= 0
           <= good         because (Q_conf cap Q_floor) subset GOOD[B].

Because x is arbitrary, the pointwise statement is the set inclusion for every point: this is
the meaning of subset, not an added premise.  No desired conclusion is among the givens:
a * f <= good is derived, and it is not equal to any given.

What this program checks, exactly:
  * `an_indicator_is_not_below_zero`: the indicator law gives 0 <= i (the sign fact the
    multiplication needs); `an_indicator_is_at_most_one`: it gives i <= 1.
  * `the_floor_component_is_format_sound`: A_floor = Q_floor gives f <= g.
  * `the_confinement_component_is_format_sound`: A_conf subset Q_conf is a <= q (the given).
  * `sigma_holds_from_the_two_subset_hypotheses`: both component bounds hold together, the
    pointwise form of sigma = forall i, A_i subset Q_i.
  * `multiplication_by_a_nonnegative_is_monotone`: a <= q and g >= 0 give a * g <= q * g.
  * `the_intersection_meets_the_assembly`: a * g <= q * g <= good, the T1-03 combination.
  * `g1200`: the micro-implication, a * f <= good from the three antecedents.
  * `every_case_of_the_micro_implication_holds_on_the_finite_state_model`: an exhaustive
    finite check over all subsets of the six-state universe; 16 * 16 * 16 = 4096 antecedent
    configurations, no counterexample.  A check, not the proof.
  * `the_validated_floor_data_meets_the_antecedents`,
    `the_validated_floor_data_has_the_conclusion`: the concrete validated-floor sets of row
    T1-13 satisfy the antecedents and the conclusion (non-vacuity).
  * three drop controls: each antecedent is load bearing; without it the conclusion can fail.

Joins made by reading (no program checks them): none beyond the indicator encoding of set
membership, the reading of a Boolean product as an intersection, and the pointwise reading of
`subset`.  Those are the meaning of the hypothesis and the conclusion, not extra mathematical
steps.  No `sorry`, no float, no cited source, no A06 (definite integral), no A15
(trigonometry), no wave-integral composition, and no other leaf is called.  T1-03 is applied
as the set-algebra step the obligation names; its content (transitivity of subset through the
intersection bound) is re-proved here rather than imported.
"""

from chemlean import *

# ================================================================================================
# 1. Indicator sign facts.
# ================================================================================================
# The Boolean law i * (1 - i) == 0 is the encoding of "i is the indicator of a set".  An
# indicator is 0 or 1, so it is nonnegative and at most one; these two facts are derived from
# the law, not assumed in addition to it.


@theorem
def an_indicator_is_not_below_zero():
    """Under the indicator law i * (1 - i) == 0, the indicator satisfies 0 <= i.

    Expanding gives i = i * i, a square, which is never below zero.  This is the sign fact the
    monotonicity of the intersection uses; it is part of "i is a 0/1 membership indicator".
    """
    i = unknown("i")
    with given(i * (1 - i) == 0):
        return show(i >= 0)


@theorem
def an_indicator_is_at_most_one():
    """Under the indicator law i * (1 - i) == 0, the indicator satisfies i <= 1.

    The indicator takes only the values 0 and 1.  The theorem records the upper half of the
    same truth; the proof below uses only the lower half.
    """
    i = unknown("i")
    with given(i * (1 - i) == 0):
        return show(i <= 1)


# ================================================================================================
# 2. sigma: the two subset hypotheses are the component-wise format soundness.
# ================================================================================================


@theorem
def the_floor_component_is_format_sound():
    """A_floor = Q_floor gives, pointwise, f <= g: the floor component is format-sound.

    Equality of sets is equality of indicators at every point.  The component's accept set
    A_floor being the claimed property Q_floor is the strongest form of acceptance implying
    the property.
    """
    f = unknown("f")
    g = unknown("g")
    with given(f == g):
        return show(f <= g)


@theorem
def the_confinement_component_is_format_sound():
    """A_conf subset Q_conf is, pointwise, a <= q: the confinement component is format-sound.

    This is the second subset hypothesis of the micro-implication, read at an arbitrary point.
    """
    a = unknown("a")
    q = unknown("q")
    with given(a <= q):
        return show(a <= q)


@theorem
def sigma_holds_from_the_two_subset_hypotheses():
    """sigma = forall i, A_i subset Q_i holds for the conf and floor components.

    The two components whose accept and property sets the micro-implication names are the
    confinement component (A_conf subset Q_conf, given) and the floor component
    (A_floor = Q_floor, hence A_floor subset Q_floor).  At an arbitrary point both bounds
    a <= q and f <= g hold, which is sigma componentwise.  No other component is assumed and
    no case is dropped.
    """
    a = unknown("a")
    q = unknown("q")
    f = unknown("f")
    g = unknown("g")
    with given(a <= q, f == g):
        return show(a <= q) and show(f <= g)


# ================================================================================================
# 3. The intersection bound: A_conf cap A_floor <= Q_conf cap Q_floor <= GOOD[B].
# ================================================================================================


@theorem
def multiplication_by_a_nonnegative_is_monotone():
    """a <= q and 0 <= g give a * g <= q * g.

    For indicators the factor g is 0 or 1, so it is nonnegative; multiplying an inequality by
    it keeps the order.  This is the only arithmetic the single step uses.
    """
    a = unknown("a")
    q = unknown("q")
    g = unknown("g")
    with given(a <= q, g >= 0):
        return show(a * g <= q * g)


@theorem
def the_intersection_meets_the_assembly():
    """a * g <= q * g <= good: the intersection bound passes through the assembly.

    This is the T1-03 step at an arbitrary point.  A_conf subset Q_conf gives a * g <= q * g
    (the second factor g is nonnegative); the third hypothesis is q * g <= good.  Together
    they give a * g <= good.  The proposition is exactly "cap_i A_i subset cap_i Q_i subset
    GOOD[B]" for the two components, pointwise.
    """
    a = unknown("a")
    q = unknown("q")
    g = unknown("g")
    good = unknown("good")
    with given(a <= q, q * g <= good, g >= 0):
        return show(a * g <= good)


# ================================================================================================
# 4. The micro-implication g1200.
# ================================================================================================


@theorem
def g1200():
    """g1200 (row T1-14): A_floor = Q_floor, A_conf subset Q_conf and
    (Q_conf cap Q_floor) subset GOOD[B] imply (A_conf cap A_floor) subset GOOD[B].

    At an arbitrary point: the three antecedent indicators are f == g, a <= q and
    q * g <= good; the conclusion indicator is a * f <= good.  Substitute f = g, bound
    a * g <= q * g using a <= q and the nonnegativity of the indicator g, and compose with
    q * g <= good.  This is sigma (from the two subset hypotheses) followed by T1-03.  The
    desired conclusion a * f <= good is not among the givens.  Because the point is arbitrary,
    the pointwise inequality is the set inclusion for every point.
    """
    a = unknown("a")
    q = unknown("q")
    f = unknown("f")
    g = unknown("g")
    good = unknown("good")
    with given(
        f == g,
        a <= q,
        q * g <= good,
        a * (1 - a) == 0,
        q * (1 - q) == 0,
        f * (1 - f) == 0,
        g * (1 - g) == 0,
        good * (1 - good) == 0,
    ):
        return show(a * f <= good)


# ================================================================================================
# 5. An exhaustive finite check on the six-state state model.
# ================================================================================================
# This is evidence, not the proof.  The proof above ranges over every real indicator tuple;
# the loop below only walks the subsets of the consumer's six-state universe.

STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
GOOD_B = frozenset({"B0"})


def _subsets(items):
    """Every subset of a finite iterable, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


@theorem
def every_case_of_the_micro_implication_holds_on_the_finite_state_model():
    """Exhaustive check: over all A_conf, Q_conf, A_floor = Q_floor subsets of the six states.

    For each triple satisfying A_conf subset Q_conf and (Q_conf cap Q_floor) subset GOOD[B],
    the conclusion (A_conf cap A_floor) subset GOOD[B] holds.  There are 16 choices of
    A_floor = Q_floor, 16 of A_conf and 16 of Q_conf: 4096 antecedent configurations, every one
    checked.  The arbitrary-indicator theorem g1200 above is the proof; this loop corroborates
    it on the consumer's finite model and cannot replace it.
    """
    subs = _subsets(STATES)
    for a_floor in subs:
        q_floor = a_floor  # A_floor = Q_floor
        for a_conf in subs:
            for q_conf in subs:
                antecedents = (a_conf <= q_conf) and ((q_conf & q_floor) <= GOOD_B)
                if antecedents and not ((a_conf & a_floor) <= GOOD_B):
                    return False
    return True


# ================================================================================================
# 6. Non-vacuity: the validated-floor data of row T1-13 satisfies both sides.
# ================================================================================================
# These are the sets of m2-g0936 (row T1-13): A_conf = {B0,H1}, Q_conf = {B0,H1},
# A_floor = Q_floor = {B0,P0,O0}, GOOD[B] = {B0}.  The validated floor is the one whose accept
# set equals the true floor property.


@theorem
def the_validated_floor_data_meets_the_antecedents():
    """The concrete validated-floor sets satisfy A_floor = Q_floor, A_conf subset Q_conf and
    (Q_conf cap Q_floor) subset GOOD[B].  So the antecedents of g1200 are satisfiable together;
    the implication is not true only because its hypotheses are empty.
    """
    good = GOOD_B
    a_conf = frozenset({"B0", "H1"})
    q_conf = frozenset({"B0", "H1"})
    q_floor = frozenset({"B0", "P0", "O0"})
    a_floor = q_floor
    return (a_floor == q_floor) and (a_conf <= q_conf) and ((q_conf & q_floor) <= good)


@theorem
def the_validated_floor_data_has_the_conclusion():
    """On the same concrete sets, (A_conf cap A_floor) subset GOOD[B]: the conclusion of g1200.

    A_conf cap A_floor = {B0,H1} cap {B0,P0,O0} = {B0} <= {B0} = GOOD[B].
    """
    good = GOOD_B
    a_conf = frozenset({"B0", "H1"})
    a_floor = frozenset({"B0", "P0", "O0"})
    return (a_conf & a_floor) <= good


# ================================================================================================
# 7. Drop controls: each antecedent is load bearing.
# ================================================================================================


@theorem
def dropping_the_floor_equality_admits_a_counterexample():
    """Without A_floor = Q_floor the conclusion can fail.

    Take indicators a = q = f = 1, g = 0 and good = 0.  Then A_conf subset Q_conf holds
    (1 <= 1) and the assembly holds (q*g = 0 <= 0 = good), but A_floor = Q_floor fails
    (f = 1 != 0 = g).  The conclusion fails too, a*f = 1 > 0 = good.  So the floor equality is
    needed; A_conf subset Q_conf and the assembly alone do not suffice.
    """
    a = exact("1")
    q = exact("1")
    f = exact("1")
    g = exact("0")
    good = exact("0")
    indicator_laws = (
        a * (1 - a) == 0
        and q * (1 - q) == 0
        and f * (1 - f) == 0
        and g * (1 - g) == 0
        and good * (1 - good) == 0
    )
    return indicator_laws and (a <= q) and (q * g <= good) and (f != g) and not (a * f <= good)


@theorem
def dropping_the_confinement_subset_admits_a_counterexample():
    """Without A_conf subset Q_conf the conclusion can fail.

    Take a = 1, q = 0, f = g = 1 and good = 0.  Then A_floor = Q_floor holds (f = g) and the
    assembly holds (q*g = 0 <= 0 = good), but A_conf subset Q_conf fails (a = 1 > 0 = q).  The
    conclusion fails too, a*f = 1 > 0 = good.  So the confinement subset is needed.
    """
    a = exact("1")
    q = exact("0")
    f = exact("1")
    g = exact("1")
    good = exact("0")
    indicator_laws = (
        a * (1 - a) == 0
        and q * (1 - q) == 0
        and f * (1 - f) == 0
        and g * (1 - g) == 0
        and good * (1 - good) == 0
    )
    return indicator_laws and (f == g) and (q * g <= good) and not (a <= q) and not (a * f <= good)


@theorem
def dropping_the_assembly_bound_admits_a_counterexample():
    """Without (Q_conf cap Q_floor) subset GOOD[B] the conclusion can fail.

    Take a = q = f = g = 1 and good = 0.  Then A_floor = Q_floor holds and A_conf subset Q_conf
    holds (1 <= 1), but q*g = 1 > 0 = good and a*f = 1 > 0 = good.  So the third hypothesis is
    needed; the two subset hypotheses alone do not give S+.
    """
    a = exact("1")
    q = exact("1")
    f = exact("1")
    g = exact("1")
    good = exact("0")
    indicator_laws = (
        a * (1 - a) == 0
        and q * (1 - q) == 0
        and f * (1 - f) == 0
        and g * (1 - g) == 0
        and good * (1 - good) == 0
    )
    return indicator_laws and (f == g) and (a <= q) and not (q * g <= good) and not (a * f <= good)
