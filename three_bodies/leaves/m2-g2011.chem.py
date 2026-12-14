"""Micro-obligation g2011 for consumer S2X-03 (see m2-g2011.md).

The claim: for reals Rb, Ra, S with

    Rb <= S  and  S <= Ra,

show

    min(Rb, Ra) <= S  and  S <= max(Rb, Ra).

The single step: Rb and Ra are the two values, and the given chain Rb <= S <= Ra sits
between them.  The minimum of the two values is at most Rb, which is at most S; the maximum
is at least Ra, which is at least S.  So the chain is enclosed by the pair's minimum and
maximum.

The consumer is the child `s2-transversal-exit-section` under parent S2 in LEAF_B.md, which
uses row S2X-03 (jump-segment interval bookkeeping of the adversarial correction) to place a
value S between the two end values Rb and Ra of a jump.

This obligation is order arithmetic over the reals together with the defining rules of
chemlean's own `min` and `max`.  There is no `sorry`, no hand join, no cited source, no float,
no integral (A06), no trigonometry (A15) and no wave-integral composition.  The explicit
antecedents are exactly Rb <= S and S <= Ra; nothing else is assumed and no desired
conclusion is among them.
"""

from chemlean import *

# The three reals of the obligation, under the exact two antecedents.  No domain
# restriction is placed on any of them; they are arbitrary reals.
Rb, Ra, S = (unknown(n) for n in ("Rb", "Ra", "S"))


@theorem
def the_minimum_of_the_two_values_is_at_most_rb():
    """For every real Rb and Ra: min(Rb, Ra) <= Rb, the defining lower property of min."""
    return show(min(Rb, Ra) <= Rb)


@theorem
def the_maximum_of_the_two_values_is_at_least_ra():
    """For every real Rb and Ra: Ra <= max(Rb, Ra), the defining upper property of max."""
    return show(Ra <= max(Rb, Ra))


@theorem
def g2011_the_chain_sits_between_the_two_values():
    """The micro-obligation under its exact antecedents Rb <= S and S <= Ra.

    The two antecedents are written with the constant-looking S on the right, as
    Rb <= S and Ra >= S (the same relation as S <= Ra), so the order reads left to
    right.  min(Rb, Ra) <= Rb <= S gives the lower bound, and S <= Ra <= max(Rb, Ra)
    gives the upper bound.  These are exactly the two halves of the stated conclusion.
    """
    with given(Rb <= S, Ra >= S):
        return show(min(Rb, Ra) <= S) and show(max(Rb, Ra) >= S)


@theorem
def g2011_with_the_two_halves_named():
    """The same implication, the two halves supplied by the named min and max rules.

    This states the single step as the obligation gives it: the minimum is at most Rb,
    the maximum is at least Ra, and the chain Rb <= S <= Ra sits between them.
    """
    with given(Rb <= S, Ra >= S):
        return show(
            min(Rb, Ra) <= S,
            using=[
                the_minimum_of_the_two_values_is_at_most_rb(),
            ],
        ) and show(
            max(Rb, Ra) >= S,
            using=[
                the_maximum_of_the_two_values_is_at_least_ra(),
            ],
        )
