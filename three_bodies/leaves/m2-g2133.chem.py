"""Leaf m2-g2133: outside the open band means not strictly between in either order.

Micro-obligation g2133 for consumer S2X-07 of the child s2-transversal-exit-section (parent S2 in
LEAF_B.md).  The exact ledger text is in the proof shard at gid g2133, shard-1.json.

Exact hypotheses, exactly those of the micro-implication:

    Rb, Ra, S are reals, and not (min(Rb, Ra) < S < max(Rb, Ra)).

Exact conclusion:

    not (Rb < S < Ra) and not (Ra < S < Rb).

Single step (the ledger's): the contrapositive.  Rb < S < Ra gives min(Rb, Ra) <= Rb < S and
S < Ra <= max(Rb, Ra), so min(Rb, Ra) < S < max(Rb, Ra); and likewise for Ra < S < Rb.

How the one negated compound hypothesis is carried.  chemlean has no connective for a negated
compound, so the hypothesis `not (min < S < max)` is carried as the single polynomial claim

    (S - min(Rb, Ra)) * (S - max(Rb, Ra)) >= 0.

For reals this is the same statement: min <= max always, so `min < S < max` is exactly the two
factors having opposite signs, i.e. the product being below zero; hence its negation is the
product being at least zero.  Both directions of that equivalence are machine-checked below
(`between_gives_a_negative_product`, `a_negative_product_gives_between`).  What is not checked by
a program is the final move from `not (product < 0)` to `product >= 0`, the trichotomy of the
real order; it is stated in the joins below.  The hypothesis is not widened, weakened or
specialised: the product claim is equivalent to it, and the two directions are proved.

The conclusion is a conjunction of two negations.  Each negated clause is proved in its
equivalent implication form, which is what the branch machinery checks:

    not (Rb < S < Ra)   is   (Rb < S  =>  S >= Ra)   (the case Rb >= S is vacuous),
    not (Ra < S < Rb)   is   (Ra < S  =>  S >= Rb)   (the case Ra >= S is vacuous).

Each implication is proved under the carried hypothesis by taking the branch on its first
conjunct: on the branch where the first conjunct holds, the second is shown; on the other branch
the negation already holds and nothing is owed.  No algebra is skipped and no case is dropped.

Joins made by reading, which no program here checks:

- J1.  Real trichotomy: `not (p < 0)` is `p >= 0` for the real p that is the product above.  This
  turns the two checked directions of the between/product equivalence into the carried form of
  the hypothesis.
- J2.  Propositional form of a negated conjunction: `not (A and B)` is `A => not B`, used to read
  each clause `not (Rb < S < Ra)` as `Rb < S => S >= Ra`.  The branch proof checks the latter.

Neither join is a step of the mathematics of the obligation (min, max, a linear order); both are
the ordinary bookkeeping that lets a connective-free language carry a negated compound.

Sources: none.  No paper was read.  No A06 (FTC2) integral, no A15 (symbolic trigonometry), no
wave-integral composition, no other leaf.  Nothing rests on a source.  Every number is exact; no
float is used.
"""

from chemlean import *

# The three reals of the obligation.  No domain restriction is placed on any of them.
Rb, Ra, S = (unknown(n) for n in ("Rb", "Ra", "S"))


# --- The defining order properties of min and max, taken by cases. --------------------------


@theorem
def the_minimum_is_at_most_rb():
    """For every real Rb and Ra: min(Rb, Ra) <= Rb, the defining lower property of min."""
    return show(min(Rb, Ra) <= Rb)


@theorem
def the_minimum_is_at_most_ra():
    """For every real Rb and Ra: min(Rb, Ra) <= Ra, the other lower property of min."""
    return show(min(Rb, Ra) <= Ra)


@theorem
def the_maximum_is_at_least_rb():
    """For every real Rb and Ra: max(Rb, Ra) >= Rb, the defining upper property of max."""
    return show(max(Rb, Ra) >= Rb)


@theorem
def the_maximum_is_at_least_ra():
    """For every real Rb and Ra: max(Rb, Ra) >= Ra, the other upper property of max."""
    return show(max(Rb, Ra) >= Ra)


@theorem
def the_minimum_is_at_most_the_maximum():
    """For every real Rb and Ra: min(Rb, Ra) <= max(Rb, Ra), so the band is not empty."""
    return show(min(Rb, Ra) <= max(Rb, Ra))


# --- The between/product equivalence that carries the negated hypothesis. -------------------


@theorem
def between_gives_a_negative_product():
    """min < S < max  =>  (S - min) * (S - max) < 0, by the two orderings of Rb and Ra.

    On Rb <= Ra the interior is Rb < S < Ra and the product is (S - Rb)(S - Ra) with the first
    factor above zero and the second below it.  On Ra < Rb the same with the roles exchanged.
    """
    if Rb <= Ra:
        with given(Rb < S, Ra > S):
            return show((S - min(Rb, Ra)) * (S - max(Rb, Ra)) < 0)
    else:
        with given(Ra < S, Rb > S):
            return show((S - min(Rb, Ra)) * (S - max(Rb, Ra)) < 0)


@theorem
def a_negative_product_gives_between():
    """(S - min) * (S - max) < 0  =>  min < S < max, by the two orderings of Rb and Ra.

    The product of the two signed distances being below zero says S is strictly between the two
    values, which are min and max.  On Rb <= Ra this is Rb < S < Ra; on Ra < Rb it is
    Ra < S < Rb.  Both orderings are taken, so neither is left out.
    """
    if Rb <= Ra:
        with given((S - Rb) * (S - Ra) < 0):
            return show(min(Rb, Ra) < S) and show(max(Rb, Ra) > S)
    else:
        with given((S - Ra) * (S - Rb) < 0):
            return show(min(Rb, Ra) < S) and show(max(Rb, Ra) > S)


# --- The contrapositive, the ledger's single step, as a positive implication. ---------------


@theorem
def rb_between_gives_the_min_max_band():
    """Rb < S < Ra  =>  min(Rb, Ra) < S and S < max(Rb, Ra).

    This is the ledger's single step.  min(Rb, Ra) <= Rb < S gives the lower bound, and
    S < Ra <= max(Rb, Ra) gives the upper bound.  Proved for every ordering of Rb and Ra.
    """
    with given(Rb < S, Ra > S):
        return show(min(Rb, Ra) < S) and show(max(Rb, Ra) > S)


@theorem
def ra_between_gives_the_min_max_band():
    """Ra < S < Rb  =>  min(Rb, Ra) < S and S < max(Rb, Ra), the same step in the other order."""
    with given(Ra < S, Rb > S):
        return show(min(Rb, Ra) < S) and show(max(Rb, Ra) > S)


# --- The two clauses of the conclusion, under the carried hypothesis. -----------------------


@theorem
def not_rb_between_under_the_band():
    """Under not(min < S < max): not (Rb < S < Ra).

    Equivalently Rb < S => S >= Ra.  Take the branch on Rb < S.  On that branch the carried
    product is at least zero and min(Rb, Ra) <= Rb < S, so S - min > 0 and the product's other
    factor S - max is at least zero; then S >= max(Rb, Ra) >= Ra.  On the other branch Rb >= S,
    so Rb < S < Ra already fails and nothing is owed.
    """
    with given((S - min(Rb, Ra)) * (S - max(Rb, Ra)) >= 0):
        if Rb < S:
            return show(Ra <= S)
        return True


@theorem
def not_ra_between_under_the_band():
    """Under not(min < S < max): not (Ra < S < Rb), the same clause with the roles exchanged."""
    with given((S - min(Rb, Ra)) * (S - max(Rb, Ra)) >= 0):
        if Ra < S:
            return show(Rb <= S)
        return True


@theorem
def g2133():
    """The micro-obligation: not(min < S < max) => not(Rb < S < Ra) and not(Ra < S < Rb).

    The two clauses are proved in one body under the carried hypothesis.  The branch on Rb < S
    shows S >= Ra on the branch that owes it, and the branch on Ra < S shows S >= Rb on the
    branch that owes it; every other branch is vacuous.  Exactly the antecedents of the
    micro-implication are assumed, and the negations are not among them.
    """
    with given((S - min(Rb, Ra)) * (S - max(Rb, Ra)) >= 0):
        if Rb < S:
            assert show(Ra <= S)
        if Ra < S:
            assert show(Rb <= S)
        return True
