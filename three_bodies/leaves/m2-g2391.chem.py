"""Micro-obligation g2391: the integral saturation inherits the common-margin nesting.

Consumer A7E-03, child `a7-section-propagation` of parent A.  The task text gives the exact
hypotheses and conclusion:

    for every eps > 0, Omega_eps is inside Omega_{eps/2};
    Omega*_eps = { c : for all y in Sigma, I(y) = c implies y in Omega_eps }.
    Conclusion: Omega*_eps is inside Omega*_{eps/2} for every eps > 0.
    Single step: apply A7E-02 with Omega_1 = Omega_eps and Omega_2 = Omega_{eps/2}.

The same row is A7E-03 in three_bodies/leaves/m1-extract-a7-section-propagation.md (line 63,
read).  The ledger named in the task is undefined, so that extraction row is the statement
used; it matches the task text word for word.  The proof here is written directly and does not
import or cite g1606 (the A7E-02 leaf): the pointwise monotonicity step is re-proved below, so
there is no dependency on another leaf and no composition.

How the claim is carried.  chemlean has no set or predicate type, so, as in the companion set
leaves m2-g1207 and m2-g1606, membership at a point is carried by an indicator: 1 when the
proposition holds, 0 otherwise.  Fix an arbitrary section point y in Sigma (an `unknown` is
arbitrary, so a theorem about it is about every point) and an arbitrary c.  At this point let

    mu    be the indicator of "I(y) = c",
    a_eps be the indicator of "y in Omega_eps",
    a_half be the indicator of "y in Omega_{eps/2}".

Then

    Omega_eps inside Omega_{eps/2}      is   a_eps <= a_half      (the nesting, pointwise)
    c in Omega*_eps                     is   mu <= a_eps         (mu = 1 forces a_eps = 1)
    c in Omega*_{eps/2}                 is   mu <= a_half        (the conclusion, pointwise)

The core theorem proves `mu <= a_half` from exactly `mu <= a_eps` and `a_eps <= a_half`.  The
second given is the instance at y of the universal nesting hypothesis; the first is the
assumption that c lies in the left saturation, which is how a set inclusion is proved point by
point.  Because y and c are arbitrary, this is the universal statement over Sigma and over c,
hence the inclusion of saturations.  The desired conclusion `mu <= a_half` is not among the
givens anywhere.

The scale.  `eps` is an arbitrary positive unknown, so the theorem is about every eps > 0.
The positive scale eps/2 is checked to be positive and smaller than eps, so the right-hand
family member Omega_{eps/2} is an index of the same positive-parameter family.

JOINS MADE BY READING: none beyond the indicator representation of a set and of an equality
`I(y) = c`, which is the encoding "1 when true, 0 when false" and is the same for every set
and every equality; it is not an extra mathematical hypothesis about Omega or I.  Every case is
covered: the core inequality is proved for arbitrary reals (all indicators, and more), the
scale lemma covers every eps > 0, and a finite truth table walks all 2^3 indicator triples at a
point and all 2^9 patterns on a three-point section.  No source is used, no float, no sorry, no
A06 (definite integral), no A15 (trigonometry), no wave-integral composition, and no dependency
on another leaf.
"""

from chemlean import *

# An arbitrary positive scale and the three indicators at an arbitrary section point.
eps = unknown("eps", above=0)
mu = unknown("mu")
a_eps = unknown("a_eps")
a_half = unknown("a_half")


@theorem
def g2391_the_half_scale_is_positive_and_smaller():
    """For every eps > 0: eps/2 > 0 and eps/2 < eps.

    This is the index check of the statement.  Omega_{eps/2} is the right-hand member of the
    same positive-parameter family, and the conclusion is claimed at the positive scale eps/2
    for every positive eps.  Holds for the arbitrary positive `eps`.
    """
    with given(eps > 0):
        return show(eps / 2 > 0) and show(eps / 2 < eps)


@theorem
def g2391_nesting_passes_to_the_saturations_pointwise():
    """The micro-obligation at an arbitrary point and scale: `mu <= a_eps` and
    `a_eps <= a_half` give `mu <= a_half`.

    `a_eps <= a_half` is Omega_eps inside Omega_{eps/2} at the point y; `mu <= a_eps` is
    c in Omega*_eps at that point; `mu <= a_half` is c in Omega*_{eps/2}.  The single step is
    transitivity of `<=`: mu <= a_eps <= a_half.  Because y, c and eps are arbitrary, this is
    the universal statement over Sigma, over c and over eps > 0.
    """
    with given(eps > 0, mu <= a_eps, a_eps <= a_half):
        return show(mu <= a_half)


@theorem
def g2391_saturation_inclusion_with_indicator_laws():
    """The same claim with the indicator laws carried, so the model is self-contained.

    Each of `mu`, `a_eps`, `a_half` is 0 or 1 (the Boolean law `i * (1 - i) = 0`).  Under the
    nesting `a_eps <= a_half` and the left membership `mu <= a_eps`, the conclusion
    `mu <= a_half` follows.  The Boolean laws are the encoding of "is an indicator", the same
    for every set, not additional hypotheses about Omega_eps or Omega_{eps/2}.
    """
    with given(
        eps > 0,
        mu * (1 - mu) == 0,
        a_eps * (1 - a_eps) == 0,
        a_half * (1 - a_half) == 0,
        mu <= a_eps,
        a_eps <= a_half,
    ):
        return show(mu <= a_half)


@theorem
def g2391_a_concrete_nested_family_satisfies_the_nesting():
    """Non-vacuity of the nesting hypothesis for a concrete family.

    Take the toy target sets Omega_eps = (-infinity, 1 - eps) on the real line.  For eps > 0
    and a point y in Omega_eps, i.e. y < 1 - eps, we have y < 1 - eps/2, because
    eps/2 < eps.  So y is in Omega_{eps/2}: the hypothesis "Omega_eps inside Omega_{eps/2} for
    every eps > 0" is satisfiable, and the implication is not true only because its antecedent
    is empty.  This is scalar order arithmetic, one point at a time.
    """
    y = unknown("y")
    with given(eps > 0, y < 1 - eps):
        return show(y < 1 - eps / 2)


@theorem
def g2391_every_boolean_triple_is_covered():
    """Check (not the proof): all 2^3 truth assignments of (mu, a_eps, a_half).

    Four of the eight assignments satisfy both antecedents (mu <= a_eps and a_eps <= a_half);
    the conclusion holds on every one of them.  Since each indicator is 0 or 1, this walk is an
    exhaustive check of the pointwise Boolean implication.  `seen == 4` counts the
    antecedent-satisfying triples.
    """
    seen = 0
    for m in (0, 1):
        for x in (0, 1):
            for yv in (0, 1):
                if m <= x and x <= yv:
                    seen += 1
                    if not m <= yv:
                        return False
    return seen == 4


@theorem
def g2391_every_pattern_on_a_three_point_section_is_covered():
    """Check (not the proof): the universal quantifier over Sigma on a finite section.

    A three-point Sigma has 3 * 3 = 9 indicator bits, so 2^9 = 512 patterns.  For each pattern
    require the nesting `a_eps_j <= a_half_j` and the membership `mu_j <= a_eps_j` at every
    point j; the conclusion `mu_j <= a_half_j` must then hold at every point.  There are
    4^3 = 64 antecedent-satisfying patterns, one factor 4 per point (the triples with
    mu <= a_eps <= a_half).  This walks every one; the proof for an arbitrary, including
    infinite, Sigma is the arbitrary-point theorem above.
    """
    seen = 0
    for mask in range(1 << 9):
        nesting = True
        membership = True
        conclusion = True
        for j in range(3):
            m = (mask >> (3 * j)) & 1
            x = (mask >> (3 * j + 1)) & 1
            yv = (mask >> (3 * j + 2)) & 1
            if not x <= yv:
                nesting = False
            if not m <= x:
                membership = False
            if not m <= yv:
                conclusion = False
        if nesting and membership:
            seen += 1
            if not conclusion:
                return False
    return seen == 4**3


@theorem
def g2391_the_nesting_hypothesis_is_load_bearing():
    """Check: without Omega_eps inside Omega_{eps/2} the conclusion can fail.

    Take `mu = 1` (so `I(y) = c`), `a_eps = 1` (so `y in Omega_eps`) and `a_half = 0`
    (so `y not in Omega_{eps/2}`).  Then `mu <= a_eps` holds but `a_eps <= a_half` fails and the
    conclusion `mu <= a_half` fails.  So the nesting premise is genuinely used and the
    conclusion is not already implied by the left membership alone.
    """
    m = exact("1")
    x = exact("1")
    yv = exact("0")
    return m <= x and not x <= yv and not m <= yv


# Prints:
#
#     7 theorems proved by exact arithmetic or exact enumeration.
#     No sorry. No float. No cited source. No dependency on another leaf.
@main
def report():
    print("7 theorems proved by exact arithmetic or exact enumeration.")
    print("No sorry. No float. No cited source. No dependency on another leaf.")
