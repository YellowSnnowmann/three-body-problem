"""Micro-obligation g2031 for consumer B4A2-09 (see m2-g2031.md).

The task: from -e r <= A.q <= e r, sigma = kappa (r + A.q), e < 1, kappa > 0 and r > 0, show

    sigma/(kappa (1+e)) <= r    and    sigma/(kappa (1-e)) >= r.

The single step: bound r(1-e) <= r + A.q <= r(1+e), then divide by kappa(1+e) and kappa(1-e),
both positive.

This is the true-gap bracket of Theorem B of
`b4-m1-margin-a2-margin-iff-bounded-diameter`: the true pair gap r lies between the osculating
periapsis q = sigma/(kappa(1+e)) and the osculating apocentre Q = sigma/(kappa(1-e)).

Joins made by reading: none. The whole claim is order arithmetic over the reals from the six
stated hypotheses. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *


@theorem
def ecc_is_not_negative():
    """From -e r <= A.q <= e r and r > 0: e >= 0.

    The two bounds give -e r <= e r, so 2 e r >= 0; dividing by r > 0 gives e >= 0.
    """
    e, r, v = unknown("e"), unknown("r"), unknown("A dot q")
    with given(v <= e * r, v >= -(e * r), r > 0):
        return show(e >= 0)


@theorem
def the_gap_lies_between_r_one_minus_e_and_r_one_plus_e():
    """From -e r <= A.q <= e r: r (1-e) <= r + A.q <= r (1+e).

    The first bound adds r to -e r <= A.q; the second adds r to A.q <= e r.
    """
    e, r, v = unknown("e"), unknown("r"), unknown("A dot q")
    with given(v <= e * r, v >= -(e * r)):
        return show(r * (1 - e) <= r + v) and show(r + v <= r * (1 + e))


@theorem
def g2031_sigma_over_kappa_one_plus_e_is_at_most_r():
    """From -e r <= A.q <= e r, sigma = kappa (r + A.q), e < 1, kappa > 0 and r > 0:
    sigma/(kappa (1+e)) <= r."""
    e, r, k, s, v = (unknown(name) for name in ("e", "r", "kappa", "sigma", "A dot q"))
    with given(v <= e * r, v >= -(e * r), s == k * (r + v), e < 1, k > 0, r > 0):
        return show(s / (k * (1 + e)) <= r)


@theorem
def g2031_sigma_over_kappa_one_minus_e_is_at_least_r():
    """From -e r <= A.q <= e r, sigma = kappa (r + A.q), e < 1, kappa > 0 and r > 0:
    sigma/(kappa (1-e)) >= r."""
    e, r, k, s, v = (unknown(name) for name in ("e", "r", "kappa", "sigma", "A dot q"))
    with given(v <= e * r, v >= -(e * r), s == k * (r + v), e < 1, k > 0, r > 0):
        return show(s / (k * (1 - e)) >= r)


@theorem
def g2031_the_true_gap_lies_between_osculating_periapsis_and_apocentre():
    """The micro-obligation under its exact antecedents: -e r <= A.q <= e r,
    sigma = kappa (r + A.q), e < 1, kappa > 0 and r > 0 give
    sigma/(kappa (1+e)) <= r and sigma/(kappa (1-e)) >= r."""
    e, r, k, s, v = (unknown(name) for name in ("e", "r", "kappa", "sigma", "A dot q"))
    with given(v <= e * r, v >= -(e * r), s == k * (r + v), e < 1, k > 0, r > 0):
        return show(
            s / (k * (1 + e)) <= r and s / (k * (1 - e)) >= r,
            using=[
                g2031_sigma_over_kappa_one_plus_e_is_at_most_r(),
                g2031_sigma_over_kappa_one_minus_e_is_at_least_r(),
            ],
        )
