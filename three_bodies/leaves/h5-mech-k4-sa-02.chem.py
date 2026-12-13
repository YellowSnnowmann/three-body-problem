"""h5-mech-k4-sa-02: the weight recursion w_{k+1} >= w_k + 6 gives w_k >= 6k.

Obligation (r2-g5 section 3, "Weights"; fast-rows section 6, the weight 6k bound; the old
gap is the hand sentence "a term of degree k has weight at least 6k", checked there only for
k = 2 and 3).

Let w_k be the least weight of a term of degree k in the perturbation Psi, where the degree
is the power of Psi and the weight is the power of p.  The source's weight rules are the two
hypotheses of the obligation:

    (H1)  w_1 >= 6,                       every degree-1 term has weight at least 6;
    (H2)  w_{k+1} >= w_k + 6,             each step that raises the degree by one, a bracket
                                          with a degree-1 term or an ad_{rho B}, adds at
                                          least 6 to the weight.

From them, for every k >= 1,

    w_k >= 6 k.

This program proves that implication in full, for every k, and also proves that the bound is
attained, so it is not a weakened form:

  1. `the_minimal_chain_attains_six_times_the_degree`: if w starts at 6 and every step adds
     exactly 6, then w = 6 k after any number of steps.  The bound 6k is reached, not merely
     allowed.
  2. `the_weight_is_at_least_six_times_the_degree`: if w starts at any w1 >= 6 and each step
     adds some d >= 6, then w >= 6 k after any number of steps.  This is the obligation:
     (H1) is `given(w1 >= 6)`, (H2) is `new=[d]` with `each=[d >= 6]`, and `keeps` carries
     the conclusion from one degree to the next.  The induction is `repeats`, which is proof
     by induction over the number of steps (chemlean ADR 19).

No float.  No `sorry`.  No new rule.  Nothing is assumed beyond (H1) and (H2).

Joins made by reading: (J-step), that the source's per-operation weight rules are the
recurrence (H1), (H2) for the degree-raising steps.  This is the hypothesis of the obligation,
read from r2-g5 section 3 and fast-rows section 6; the program proves the induction that the
hypothesis feeds.  Nothing else is read.
"""

from chemlean import *


@theorem
def the_minimal_chain_attains_six_times_the_degree():
    """w = 6 at degree 1, and each step adds 6 to the weight and 1 to the degree: w = 6 k.

    After any number of steps the weight is exactly six times the degree, so 6k is attained.
    """
    w, k = unknown("w"), unknown("k")
    return repeats(
        [(w, w + 6), (k, k + 1)],
        start=[(w, 6), (k, 1)],
        keeps=[w == 6 * k],
    )


@theorem
def the_weight_is_at_least_six_times_the_degree():
    """w_1 >= 6 and w_{k+1} >= w_k + 6 for every k >= 1: w_k >= 6 k for every k >= 1.

    The step increment is an unknown d, at least 6 at every step (`new` and `each`).  The
    claim w >= 6 k holds at k = 1 because w1 >= 6, and a step from w >= 6 k with d >= 6 gives
    w + d >= 6 k + 6 = 6 (k + 1).  By induction it holds after every number of steps.
    """
    w, k, d = unknown("w"), unknown("k"), unknown("d")
    w1 = unknown("w1")
    with given(w1 >= 6):
        return repeats(
            [(w, w + d), (k, k + 1)],
            start=[(w, w1), (k, 1)],
            keeps=[w >= 6 * k],
            new=[d],
            each=[d >= 6],
        )


@theorem
def the_degree_one_bound_is_the_base_case():
    """w >= 6 k at k = 1 is exactly w_1 >= 6, the hypothesis (H1) of the obligation."""
    w, k = unknown("w"), unknown("k")
    with given(k == 1, w >= 6, example=[k == 1, w == 6]):
        return show(w >= 6 * k)


# Prints:
#
#     h5-mech-k4-sa-02: weight 6k from w_1 >= 6 and steps of at least 6, for every k
#
@main
def main():
    print("h5-mech-k4-sa-02: weight 6k from w_1 >= 6 and steps of at least 6, for every k")
