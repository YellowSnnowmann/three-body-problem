"""Micro-obligation g0631 for child s2-compact-tail-omega-limit (consumer S2CT-15).

Canonical micro-obligation g0631, serving consumer S2CT-15 in child
`s2-compact-tail-omega-limit` under parent S2 (the infinite compact tail and its omega-limit
set, LEAF_B.md row S2). Ledger entry: OMITTED-LEDGER; the exact text was read in shard-1.json
at gid g0631 and cross-checked against row S2CT-15 of
`m1-extract-s2-compact-tail-omega-limit.md`.

Exact hypotheses:
    d < d1;   d > 0;   g = d.
Exact conclusion:
    g >= d and g < d1.
Single step:
    substitute g = d; reflexivity d >= d, then the hypothesis d < d1.

What this program checks, exactly, under the stated assumptions:
  * `substituting_g_equal_to_d_gives_the_closed_floor`: given g = d, show g >= d. After the
    substitution this is reflexivity d >= d. The floor condition is closed.
  * `substituting_g_equal_to_d_carries_the_strict_ceiling`: given g = d and d < d1, show
    g < d1. The strictness comes from the strict hypothesis, not from a closed one.
  * `g0631`: the full micro-implication, with exactly the three antecedents, showing both
    conjuncts. d > 0 is part of the obligation but is used by neither conjunct; it is kept so
    the givens are exactly the obligation's.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact integer instance.
  * `the_closed_ceiling_is_not_enough_for_the_strict_bound`: the exact case d = d1 = g = 1,
    where d <= d1 and the other antecedents hold but g < d1 fails. This is a warning about
    the closed/strict distinction, not a part of the micro-obligation.

What this program does NOT claim:
  * It does not prove that the omega-limit set exists or is compact, does not prove the
    flow-level part (b) or Theorem B, and does not close the child or parent S2.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float. Every unknown is a real scalar.
  * No join is made by reading. The only antecedents of the main theorem are the three of the
    micro-implication: d < d1, d > 0, and g = d.

Joins by reading: none beyond the names of the obligation. The proof uses only exact real
order arithmetic on three scalars.
"""

from chemlean import *

# --- The two conjuncts of the single step, each after substituting g = d -----------------------


@theorem
def substituting_g_equal_to_d_gives_the_closed_floor():
    """Given g = d, show g >= d: after the substitution this is reflexivity d >= d."""
    g, d = (unknown(name) for name in ("g", "d"))
    with given(g == d):
        return show(g >= d)


@theorem
def substituting_g_equal_to_d_carries_the_strict_ceiling():
    """Given g = d and d < d1, show g < d1: after the substitution this is d < d1 itself."""
    g, d, d1 = (unknown(name) for name in ("g", "d", "d1"))
    with given(g == d, d < d1):
        return show(g < d1)


# --- The micro-implication, with exactly the three antecedents --------------------------------


@theorem
def g0631():
    """d < d1, d > 0, g = d  ==>  g >= d and g < d1.

    Substitute g = d in each conjunct. The floor is closed and holds by reflexivity; the
    ceiling is strict and is the hypothesis d < d1. No case is split off, because the step
    holds for every real choice meeting the three antecedents.
    """
    g, d, d1 = (unknown(name) for name in ("g", "d", "d1"))
    with given(d < d1, d > 0, g == d):
        return show(g >= d) and show(g < d1)


# --- Non-vacuity: an exact integer instance ---------------------------------------------------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """d = 1, d1 = 2, g = 1 meets all three antecedents and both conclusions."""
    g, d, d1 = 1, 1, 2
    return d < d1 and d > 0 and g == d and g >= d and g < d1


# --- Why the strict hypothesis is not a closed one --------------------------------------------


@theorem
def the_closed_ceiling_is_not_enough_for_the_strict_bound():
    """d = d1 = g = 1: d <= d1, d > 0, g = d and g >= d hold, yet g < d1 fails.

    A closed upper bound d <= d1 cannot replace the strict d < d1. This theorem is not the
    micro-obligation; it records that the strict hypothesis is essential.
    """
    g, d, d1 = 1, 1, 1
    return d <= d1 and d > 0 and g == d and g >= d and not (g < d1)


@main
def show_it():
    print("g0631 checked")
