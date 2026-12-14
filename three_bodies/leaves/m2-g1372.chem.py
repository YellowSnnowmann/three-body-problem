"""Micro-obligation g1372 for consumer R7-E03.

Child r7-soft-exclusion-impossible, child of parent R.

Exact hypotheses: position count 6; velocity count 6; phase space = positions + velocities.
Exact conclusion: phase-space coordinate count = 6+6 = 12.
Single step: add the two counts.

The three counts are whole numbers.  The two coordinate counts are given as `6`; the
phase-space count is the sum of the position and velocity counts, which is what
"phase space = positions + velocities" says.  Adding the two `6`s gives `12`.

Joins made by reading (no program checks them): none.  The claim is exact whole-number
addition.  There is no flow, no hand join, no cited source, no integral (A06), no
trigonometry (A15), no wave-integral composition, and no float.  Every number is exact.  The
desired conclusion is not among the givens: the givens are the two counts and the composition
rule, and the program derives `12` from them.
"""

from chemlean import *

# The two coordinate counts of the micro-obligation, as exact whole numbers.
POSITION_COUNT = 6
VELOCITY_COUNT = 6

# The counts are carried symbolically so the prover, not Python, performs the addition under
# exactly the three stated antecedents: the two counts are 6, and the phase count is their sum.
n_pos = unknown("n_pos")
n_vel = unknown("n_vel")
n_phase = unknown("n_phase")


@theorem
def g1372_the_two_counts_add_to_twelve():
    """6 + 6 = 12, the single adding step, with no hypothesis.

    This is the whole-number bookkeeping the obligation is made of.  It fixes the numeric
    content of the step before the composition rule is applied below.
    """
    return show(POSITION_COUNT + VELOCITY_COUNT == 12)


@theorem
def g1372():
    """position count 6, velocity count 6, phase = positions + velocities  ==>  phase count 12.

    The three givens are exactly the antecedents of the micro-implication: `n_pos == 6`,
    `n_vel == 6`, and the composition rule `n_phase == n_pos + n_vel`.  Substituting the two
    counts and adding gives `n_phase == 12`.
    """
    with given(n_pos == 6, n_vel == 6, n_phase == n_pos + n_vel):
        return show(n_phase == 12)


@theorem
def g1372_the_composition_holds_at_the_given_counts():
    """At the given counts the phase count is the sum: 6 + 6 is the phase-space count.

    The addition read the other way, `POSITION_COUNT + VELOCITY_COUNT == 12`, so the
    composition rule is satisfiable at the stated counts and is not vacuous.
    """
    return show(POSITION_COUNT + VELOCITY_COUNT == 12)


# Prints:
#
#     g1372: position count 6 and velocity count 6 give phase count 12
#
@main
def show_the_obligation():
    """Print the micro-obligation R7-E03."""
    print("g1372: position count 6 and velocity count 6 give phase count 12")
