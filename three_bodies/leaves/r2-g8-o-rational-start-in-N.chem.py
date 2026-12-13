"""Lemma r2-g8-o-rational-start-in-N: a rule set N has measure zero, so no open set of starts.

The hand proof is r2-g8-o-rational-start-in-N.md. The flow, the section, the flux measure and
the map F are not modelled here. What is checked is the counting arithmetic of the recurrence
argument (md section 3), in exact rational form:

  1. a peak that has grown for K steps from a start with peak > S1 is above any bound B once
     K (lam - 1) S1 >= B (Bernoulli form, the same as r2-g8-o-finite-cycle-rule);
  2. n disjoint sets of equal measure v > 0 inside a set of measure mu cannot exist for
     n >= mu / v + 1.

Joins by reading (no program checks them), also listed in the md:
  - `the_flux_measure_is_finite_and_preserved`: finite flux measure of N and measure
    preservation of an injective flow-induced map. Hand join (note 143 section 2 read).
  - `the_rule_is_injective`: injectivity of F. A hypothesis, true for a first-return rule.
  - `peak_is_measurable`: M is a measurable function on N. Hand join.
Sources: leaves r2-g8-o-finite-cycle-rule, o1, o3, r7, m0 (read in this repository); note 143
(sections 1 and 2 read); note 182 (sections 1 to 3 read, not rechecked).
"""

from chemlean import *

M_w, M_u, S1, B = (unknown(x) for x in ("M_w", "M_u", "S1", "B"))
K, lam = unknown("K", above=-1), unknown("lam", above=1)


@theorem
def a_grown_peak_clears_the_bound():
    """M_w > S1 > 0, M_u >= (1 + K (lam - 1)) M_w and K (lam - 1) S1 >= B give M_u > B."""
    with given(
        M_w > S1,
        S1 > 0,
        M_u >= (1 + K * (lam - 1)) * M_w,
        K * (lam - 1) * S1 >= B,
        K >= 0,
        lam > 1,
        example=[M_w == 3, S1 == 2, K == 1, lam == 2, M_u == 6, B == 2],
    ):
        return show(M_u > B)


mu, v, n, q = (unknown(x) for x in ("mu", "v", "n", "q"))


@theorem
def too_many_disjoint_copies_overfill_the_set():
    """mu <= q v, n >= q + 1, v > 0 give n v > mu: n disjoint copies of measure v do not fit."""
    with given(
        mu <= q * v,
        n >= q + 1,
        v > 0,
        example=[mu == 4, v == 1, q == 4, n == 6],
    ):
        return show(n * v > mu)


@theorem
def the_flux_measure_is_finite_and_preserved():
    """Finite flux measure of N and measure preservation of the injective induced map."""
    return sorry(
        "hand join: md section 2, J-meas. N lies in the bounded part of the section"
        " (gaps >= d, E < 0 fixed, R = S1), and a flow-induced injective C^1 map between"
        " sections preserves the flux measure. Note 143 section 2 (read) shows the section"
        " form is nondegenerate and preserved by passage maps"
    )


@theorem
def the_rule_is_injective():
    """F is injective on N. A hypothesis (INJ); true when F is the first return to N."""
    return sorry(
        "hypothesis INJ of the md: F injective. Proved in the md for a first-return rule;"
        " without it the combinatorial example of section 5 shows the argument fails"
    )


@theorem
def peak_is_measurable():
    """The peak M is a measurable function on N, and the time function tau is C^1 on N."""
    return sorry(
        "hand join: md section 2, J-meas. Implicit function theorem at the transversal turn"
        " R' = 0, R'' < 0 (as Proposition 3 of r2-g8-o-finite-cycle-rule). Not shown"
    )
