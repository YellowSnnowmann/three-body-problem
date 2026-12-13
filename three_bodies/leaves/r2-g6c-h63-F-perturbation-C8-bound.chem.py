"""Exponent bookkeeping for r2-g6c-h63-F-perturbation-C8-bound (see the .md of the same name).

Joins by reading, not checked here (the markdown lists them as P0 to P3):
  P0  unperturbed slow entries move by o(1) over one circuit, so a slightly enlarged box holds the
      unperturbed orbit with room r;
  P1  the unperturbed slow rows X0 of the theta-time system have C^9 norm <= M0 on the box, with no
      power of 1/eps (positive powers of xi only, note 185 section 3);
  P2  the unperturbed lambda row has C^9 norm <= M1 eps^(-a1) on the box (W >= const d);
  P3  the F-difference of the field has C^8 norm <= C eps^(-B2) exp(-b0/p^3) on the box.
The flow perturbation lemma (Gronwall, Faa di Bruno, induction) is a hand proof in the markdown;
chemlean has no analysis, so it is a named `sorry`. Checked below: only powers of p, d, eps = p d.
A float run is not used.
"""

from chemlean import *


@theorem
def lambda_rate_in_theta_is_d_times_eps_to_minus_3():
    """The lambda rate per unit theta is c p^-3 W^-2 and W >= c d. So p^-3 d^-2 = d (p d)^-3."""
    p = unknown("p")
    d = unknown("d")
    with given(p > 0, d > 0):
        return show(p**-3 * d**-2 == d * (p * d) ** -3)


@theorem
def each_derivative_costs_one_inverse_width_and_at_most_one_eps():
    """After i derivatives hitting W^-2 the rate is p^-3 d^-(2+i). Shown for i = 0 and i = 9.

    For i = 9: p^-3 d^-11 = p^8 eps^-11 <= eps^-11 since p <= 1. So a1 = 11 is a safe exponent
    for the lambda row through nine derivatives, if every derivative costs a factor 1/W.
    """
    p = unknown("p")
    d = unknown("d")
    with given(p > 0, d > 0, p <= 1):
        return (
            show(p**-3 * d**-11 == p**8 * (p * d) ** -11)
            and show(p**8 <= 1)
            and show(p**-3 * d**-2 == p**-1 * (p * d) ** -2)
        )


@theorem
def scaling_the_lift_by_eps_to_the_m_bounds_the_lambda_row():
    """Lambda = eps^m lambda, m = a1 = 11. The row is eps^11 * eps^-11 = 1, and for m >= a1 it is
    eps^(m - a1) <= 1 for eps <= 1."""
    e = unknown("eps")
    with given(e > 0, e <= 1):
        return (
            show(e**11 * e**-11 == 1)
            and show(e**13 * e**-11 == e**2)
            and show(e**2 <= 1)
        )


@theorem
def a_derivative_in_the_scaled_lift_costs_eps_to_minus_m():
    """d/dLambda = eps^-m d/dlambda. Eight derivatives of the periodic forcing cost eps^(-8 m);
    then the lambda component is divided by eps^m once more when going back: eps^(-9 m) in all."""
    e = unknown("eps")
    with given(e > 0):
        return (
            show(e**-11 * e**-11 * e**-11 * e**-11 * e**-11 * e**-11 * e**-11 * e**-11 == e**-88)
            and show(e**-88 * e**-11 == e**-99)
            and show(8 * 11 + 11 == 9 * 11)
        )


@theorem
def total_exponent_is_nine_m_plus_B2():
    """B = 9 m + B2. With m = 11 this is 99 + B2. Checked for B2 = 0, 3, 10."""
    return (
        show(9 * 11 + 0 == 99)
        and show(9 * 11 + 3 == 102)
        and show(9 * 11 + 10 == 109)
    )


@theorem
def smallness_needs_the_exponent_a_below_b0_over_B():
    """eps >= p exp(-a s) with s = p^-3 gives eps^-B <= p^-B exp(a B s). Then
    eps^-B exp(-b0 s) <= p^-B exp(-(b0 - a B) s). Checked on the exponents (chemlean takes
    exp only of exact numbers): a B s - b0 s = -(b0 - a B) s, and for a = b0/(2B) the rate is b0/2."""
    a = unknown("a")
    b0 = unknown("b0")
    B = unknown("B")
    s = unknown("s")
    with given(a > 0, b0 > 0, B > 0, s > 0):
        return (
            show(a * B * s - b0 * s == -(b0 - a * B) * s)
            and show(b0 - (b0 / (2 * B)) * B == b0 / 2)
        )


@theorem
def the_unperturbed_orbit_and_perturbed_orbit_stay_in_the_box():
    """P0 and the bootstrap: |u| <= eta T e^(M T) < r keeps the perturbed orbit in the box.
    The lambda range: Lambda(2 pi) <= eps^m (1 + 2 pi M1 eps^-a1) <= 1 + 2 pi M1 for m >= a1."""
    e = unknown("eps")
    M1 = unknown("M1")
    with given(e > 0, e <= 1, M1 > 0):
        return show(e**11 * (1 + 2 * 3 * M1 * e**-11) == e**11 + 6 * M1)


@theorem
def the_unperturbed_slow_rows_are_c9_bounded_without_power_loss():
    """P1: the slow rows carry only positive powers of xi and a smooth root e. This is the one
    premise whose failure would make Gronwall give exp(eps^-a) instead of a power."""
    return sorry(
        "slow rows C^9 bounded independently of the width: note 185 section 3 'regular at t = 0, "
        "any fixed finite number of derivatives in t,z' and 'a factor xi in every perturbation'; "
        "read, not rederived (hand join P1)"
    )


@theorem
def the_lambda_row_and_the_unperturbed_orbit_stay_in_the_box():
    """P0 and P2: the lambda row is O(eps^-a1) in C^9 on the box, and the unperturbed slow entries
    move by o(1) in one circuit, so a box of fixed relative size around the band holds the orbit."""
    return sorry("note 185 sections 3 and 4, W >= const d from (4); read (hand joins P0, P2)")


@theorem
def the_f_difference_of_the_field_is_exponentially_small_in_c8():
    """P3: Y = field with F minus field without F, C^8 norm <= C eps^-B2 exp(-b0/p^3) on the box,
    including the change of the energy root (3). Needs F in C^9 on a slightly smaller domain
    (Cauchy estimates in the analytic chart of note 52)."""
    return sorry(
        "note 185 (1), (3) and section 3; derivatives of F with a fixed loss of b0; the exponent "
        "B2 is not derived here (hand join P3)"
    )


@theorem
def flow_perturbation_lemma_in_c8():
    """Lemma A of the markdown: |G0|_{C^9} <= M, |G1|_{C^8} <= eta <= eta0(M,T) on a convex box,
    then the time T flows differ by at most C(M,T) eta in C^8."""
    return sorry(
        "calculus: Gronwall for the zeroth order, Faa di Bruno variational equations and induction "
        "on the order; hand proof in section 3 of the markdown"
    )
