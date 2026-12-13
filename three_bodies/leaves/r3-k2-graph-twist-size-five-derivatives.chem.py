"""Scalar steps of leaf r3-k2-graph-twist-size-five-derivatives.

Joins by reading, not checked here (the markdown lists them as J1 to J4):
* J1: R, the relative remainder of the averaged twist, has |R^(k)| <= r for k <= 5 in j,
  uniformly in p and in d (the pole-free statement; this is input I1 of
  r2-g6c-h63-long-period-twist, which is itself read from note 185 s3, not reproved);
* J2: the omega0 of the normal-form chart is the omega of that leaf on z = z_*(d j);
* J3: z_*(t) has bounded t-derivatives through order 5 (I3 of that leaf);
* J4: the main term has the form K I^-3 (rho/(2 d j g))^(3/2) with I = Iinf + p^2 d j and
  g smooth, as in that leaf, section 4.
Checked here: the exponent arithmetic and the Leibniz sum, as scalar inequalities.
"""

from chemlean import *


@theorem
def j_to_the_minus_three_halves_has_five_bounded_derivatives_on_two_to_five():
    """|d^k j^(-3/2)| = c_k j^(-3/2-k), c_k = prod_{i<k} (3/2 + i). On j >= 2, j^(-3/2) <= 1/2
    (since 2^(3/2) >= 2) and j^(-k) <= 2^(-k). So the k-th derivative is at most c_k / 2^(k+1)."""
    c = [1, 3 / 2, 3 / 2 * 5 / 2, 3 / 2 * 5 / 2 * 7 / 2, 3 / 2 * 5 / 2 * 7 / 2 * 9 / 2, 3 / 2 * 5 / 2 * 7 / 2 * 9 / 2 * 11 / 2]
    bound = [c[k] / 2 ** (k + 1) for k in range(6)]
    return show(max(bound) <= 6) and show(c[5] == 10395 / 32)


@theorem
def a_j_derivative_of_a_function_of_p2_d_j_costs_p2_d():
    """F(u), u = p^2 d j: d^k/dj^k F = (p^2 d)^k F^(k)(u). With p <= 1, d <= 1 the factor is <= 1."""
    p, d, f = unknown("p", above=0), unknown("d", above=0), unknown("Fk")
    with given(p <= 1, d <= 1, f <= 3, f >= -3):
        scale = p**2 * d
        return show(scale <= 1) and show(scale * f <= 3) and show(scale * f >= -3)


@theorem
def the_leibniz_sum_at_order_five_is_at_most_32_times_the_sup_bounds():
    """omega0 = P (1 + R) p^-3 d^(-3/2), P the main term with |P^(m)| <= B, m <= 5, and
    |R^(m)| <= r.  Terms of omega0^(5): binom(5,m) P^(m) s_(5-m), |s| <= 1 + r.  Sum of the
    binomials is 32."""
    b = unknown("B", above=0)
    r = unknown("r", above=0)
    ps = [unknown(f"P{m}") for m in range(6)]
    ss = [unknown(f"s{m}") for m in range(6)]
    binom = [1, 5, 10, 10, 5, 1]
    hyps = []
    for m in range(6):
        hyps += [ps[m] <= b, ps[m] >= -b, ss[m] <= 1 + r, ss[m] >= -(1 + r)]
    with given(*hyps):
        total = sum(binom[m] * ps[m] * ss[5 - m] for m in range(6))
        return show(total <= 32 * b * (1 + r)) and show(total >= -32 * b * (1 + r))


@theorem
def a_pole_in_the_remainder_changes_the_exponent_of_one_over_d_one_for_one():
    """If |R^(m)| <= r d^(-sigma), then |omega0^(5)| p^3 d^(3/2) <= 32 B (1 + r d^(-sigma)),
    and for r d^(-sigma) >= 1 it is at most 64 B r d^(-sigma): the power of 1/d is 3/2 + sigma."""
    b, r, dsig = unknown("B", above=0), unknown("r", above=0), unknown("ds", above=0)
    with given(r * dsig >= 1):
        return show(32 * b * (1 + r * dsig) <= 64 * b * r * dsig)


@theorem
def the_remainder_is_small_only_if_p4_times_the_pole_is_small():
    """With r = c p^4 and d = exp(-a/p^3), a pole d^(-sigma) = exp(sigma a/p^3) beats p^4: the
    relative remainder would not be small.  Only the form is stated: c p^4 d^-sigma >= 1 iff
    d <= (c p^4)^(1/sigma)."""
    c, q, ds = unknown("c", above=0), unknown("q", above=0), unknown("ds", above=0)
    with given(ds >= 1 / (c * q)):
        return show(c * q * ds >= 1)


@theorem
def input_j1_remainder_has_bounded_j_derivatives_to_order_five_uniformly_in_d():
    """J1: |R^(k)| <= r for k <= 5 in j on [2, 5], uniformly in p and in exp(-a/p^3) <= d <= d0.
    This is the join the task names; r2-g6c-h63 proves it from I1 (C^8 relative p^4 in (j, z)),
    which is note 185 s3, read, not reproved."""
    return sorry("I1 of r2-g6c-h63-long-period-twist: the correction terms have no pole in W_f")


@theorem
def input_j2_chart_twist_is_the_section_circuit_twist():
    """J2: the omega0 of the shear chart (normal form) equals the section-circuit increment omega
    on z = z_*(d j), up to a relative remainder that is again C^5 bounded."""
    return sorry("r2-g3-shear-chart and r2-g6c-h63 use the same formula (5) of note 185, read")
