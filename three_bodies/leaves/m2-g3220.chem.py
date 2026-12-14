"""Micro-obligation g3220 for consumer S2X-04 of child s2-transversal-exit-section (parent S2).

Exact hypotheses: reals Rb, Ra, S with `min(Rb, Ra) < S < max(Rb, Ra)`.
Exact conclusion: `S != Rb` and `S != Ra`.
Single step: take cases on which of Rb, Ra is the larger; a strict interior point is neither
endpoint.

Ledger.  The task records `OMITTED-LEDGER: exact text in shard-1.json at gid g3220`.  The
shard-1.json entry at gid g3220 was read in this pass; it carries exactly the hypotheses,
conclusion, step and consumer above, and its consumer is row S2X-04 of
three_bodies/leaves/m1-extract-s2-transversal-exit-section.md.  Nothing is invented or moved.

What this program checks, exactly:
  * The defining min/max split: under Rb <= Ra the two ends are Rb and Ra; under Ra <= Rb they
    are Ra and Rb (two theorems).
  * The single step in each ordering: a point strictly inside (Rb, Ra), or strictly inside
    (Ra, Rb), is neither endpoint (two theorems).
  * The micro-implication itself, under its exact antecedent `min(Rb, Ra) < S < max(Rb, Ra)`,
    with its exact conclusion `S != Rb and S != Ra` (one theorem).
  * Two exact rational instances, one for each ordering, so both branches have a model.
  * Two controls showing the strictness at each end is load bearing.

Joins made by reading: none.  The claim is one order step over the reals: the defining cases of
`min` and `max`, and the order trichotomy that a point strictly between two values differs from
each of them.  There is no flow, no normal form, no cited source, no A06 integral, no A15
trigonometry, no wave-integral composition, and no float; every instance is exact rational.
Nothing assumes the conclusion: the only order facts given to the branch theorems are the ordering
of the two ends and the two strict interior bounds, and the controls show that dropping either
strict bound makes the corresponding conclusion false.
"""

from chemlean import *

# The three reals of the obligation.  No sign, bound or other domain restriction is placed on any
# of them; they are arbitrary reals, as the antecedent says.
Rb = unknown("Rb")
Ra = unknown("Ra")
S = unknown("S")


# --- The defining min/max split: which of the two values is the larger -------------------------


@theorem
def g3220_min_is_rb_and_max_is_ra_when_rb_is_at_most_ra():
    """Rb <= Ra  ==>  min(Rb, Ra) == Rb and max(Rb, Ra) == Ra.

    The defining case of the two ends: the smaller value is the minimum and the larger is the
    maximum.  This is the language's own min/max rule with the comparison given.
    """
    with given(Rb <= Ra):
        return show(min(Rb, Ra) == Rb) and show(max(Rb, Ra) == Ra)


@theorem
def g3220_min_is_ra_and_max_is_rb_when_ra_is_at_most_rb():
    """Ra <= Rb  ==>  min(Rb, Ra) == Ra and max(Rb, Ra) == Rb."""
    with given(Ra <= Rb):
        return show(min(Rb, Ra) == Ra) and show(max(Rb, Ra) == Rb)


# --- The single step, one branch for each ordering of the two endpoints ------------------------


@theorem
def g3220_branch_rb_at_most_ra():
    """Rb <= Ra and Rb < S < Ra  ==>  S != Rb and S != Ra.

    First case of the single step.  With Rb <= Ra the open interval is (Rb, Ra); S strictly
    inside it is above Rb and below Ra, so it is neither endpoint.
    """
    with given(Rb <= Ra, Rb < S, S < Ra):  # noqa: SIM300 (the row states S < Ra)
        return show(S != Rb) and show(S != Ra)  # noqa: SIM300 (the conclusion as asked)


@theorem
def g3220_branch_ra_at_most_rb():
    """Ra <= Rb and Ra < S < Rb  ==>  S != Rb and S != Ra.

    Second case of the single step.  With Ra <= Rb the open interval is (Ra, Rb); S strictly
    inside it is above Ra and below Rb, so it is neither endpoint.
    """
    with given(Ra <= Rb, Ra < S, S < Rb):  # noqa: SIM300 (the row states S < Rb)
        return show(S != Rb) and show(S != Ra)  # noqa: SIM300 (the conclusion as asked)


# --- The micro-implication itself, under the exact antecedent ----------------------------------


@theorem
def g3220_a_strict_interior_point_is_neither_endpoint():
    """min(Rb, Ra) < S < max(Rb, Ra)  ==>  S != Rb and S != Ra.

    The exact micro-obligation.  The `if not` takes the antecedent as its cases.  `min` and `max`
    are decided by the language's case rules, so on the two genuine orderings the antecedent
    reduces to Rb < S < Ra (when Rb <= Ra) or Ra < S < Rb (when Ra <= Rb); that is exactly the
    step isolated in the corresponding branch theorem above, and the prover derives it here
    inline from the same path givens.  Where the antecedent fails the implication is vacuous and
    nothing is claimed.  At Rb = Ra the antecedent itself is false, since the two ends coincide,
    so that boundary is covered by the vacuous side and is not a dropped case of the implication.
    """
    if not (min(Rb, Ra) < S < max(Rb, Ra)):
        return True
    return show(S != Rb) and show(S != Ra)  # noqa: SIM300 (the conclusion as asked)


# --- Exact instances: the antecedent is satisfiable in both orderings --------------------------


@theorem
def g3220_an_exact_interior_point_meets_the_hypotheses_and_conclusion():
    """Rb = 0, Ra = 1, S = 1/2: min(0, 1) < 1/2 < max(0, 1), and 1/2 is neither 0 nor 1.

    An exact rational instance, so the antecedent is not empty.  It is a check of satisfiability,
    not the proof.
    """
    rb, ra, s = exact("0"), exact("1"), exact("1/2")
    return min(rb, ra) < s and s < max(rb, ra) and s != rb and s != ra


@theorem
def g3220_an_exact_interior_point_with_rb_above_ra():
    """Rb = 3, Ra = -1, S = 1: min(3, -1) < 1 < max(3, -1), and 1 is neither 3 nor -1.

    The other ordering, again exact, so both branches of the single step have a model.
    """
    rb, ra, s = exact("3"), exact("-1"), exact("1")
    return min(rb, ra) < s and s < max(rb, ra) and s != rb and s != ra


# --- Controls: the strictness at each end is load bearing --------------------------------------


@theorem
def g3220_dropping_the_left_strictness_breaks_the_left_conclusion():
    """min(Rb, Ra) <= S < max(Rb, Ra) does not give S != Rb.

    Take Rb = 0, Ra = 1, S = 0: min(0, 1) = 0 <= 0 < 1 = max(0, 1), yet S = Rb.  So the strict
    left bound is needed, and the antecedent is not silently weakened to a closed one.
    """
    rb, ra, s = exact("0"), exact("1"), exact("0")
    return min(rb, ra) <= s and s < max(rb, ra) and s == rb


@theorem
def g3220_dropping_the_right_strictness_breaks_the_right_conclusion():
    """min(Rb, Ra) < S <= max(Rb, Ra) does not give S != Ra.

    Take Rb = 0, Ra = 1, S = 1: min(0, 1) = 0 < 1 <= 1 = max(0, 1), yet S = Ra.
    """
    rb, ra, s = exact("0"), exact("1"), exact("1")
    return min(rb, ra) < s and s <= max(rb, ra) and s == ra


# Prints: g3220 checked: the strict interior point is neither endpoint.
@main
def show_it():
    """Print the summary of what was checked."""
    print("g3220 checked: the strict interior point is neither endpoint")
