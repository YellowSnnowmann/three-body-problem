"""Leaf b4-s1-excursions-b4-cert-equal-periapse-interface: the equal-periapse final-escape
interface (residual s1-excursions-r10, the P2/P3 interface at the limiting pericentre `d`).

Node S1 of LEAF_B.md. Strategy C (finite-order certificates and the excursion boundary handoff).

WHAT THIS PROGRAM CHECKS (scalar algebra only; chemlean has neither vectors nor limits, and
refuses division by a name, so every statement below is written multiplicatively):

  * the exact factorisation  J a = kappa (p - d) (P - d),  p = a(1-e), P = a(1+e),
    J a = kappa a^2 (1 - e^2) - kappa d (2 a - d);  so the sign of J is the sign of p - d once
    P > d, and J = 0 says exactly p = d (the limiting pericentre on the floor);
  * the UNIFORM-MARGIN LIMIT OBSTRUCTION in its scalar consequences.  S1's final-leg output is
    a uniform pericentre margin;  write  m  for it and  g  for the limiting pericentre gap
    p_inf - d.  The limit lemma of the .md section 2 (chemlean cannot state a limit: phi(t) >= m
    for all t and phi(t) -> phi_inf give m <= phi_inf) supplies  m <= g.  Then
       - at g = 0 (the equal-periapse final escape, J_inf = 0)  m <= 0: no strict margin;
       - a strict margin forces  g > 0, i.e. J_inf > 0;
       - the eps-form: g <= eps gives m <= eps, so g -> 0 squeezes every S1 margin to 0;
  * the CORRECTED quantitative form of "Loss eats the margin": at g = 0 the hypothesis
    j_l - Loss <= 2 kappa (p_inf - d) = 0 reads j_l <= Loss, and Loss <= C_L u^3 (u = S^(-1/2))
    reads j_l <= C_L S^(-3/2): the equal-periapse final escape can only launch from a state whose
    S1 margin is already below the tail scale, so at a large enough section it is below any fixed
    admission margin;
  * the SHARPER factored bound  J_inf a_inf <= 2 kappa a_inf (p_inf - d)  (the first attempt's
    "j_l - Loss <= J_inf" is the sharper of the two when e_inf > 0; both vanish at the equality);
  * the two exhaustive dichotomies (the inner gap g >= 0 and the outer gap y >= 0 each split at
    0), and the exact rational instance of the equal-periapse equality.

WHAT THIS PROGRAM DOES NOT CHECK: the limit step itself (hand lemma, .md section 2), the form and
value of S1's margin (the imported hand-over, the one named `sorry`), the convergence of the
osculating pericentre (a reading of r1 part (b)), and the note-16 identification (a reading of
note 16 section 1).  Nothing here decides whether a rational start of kind P exists; the floor on
the whole tail (P3) and the critical departure (P2) are open elsewhere.  No rule of proof was
added and none was weakened.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The exact factorisation: the sign of J is the sign of p - d.
# ---------------------------------------------------------------------------


@theorem
def the_factorisation():
    """J a = kappa (p - d)(P - d), with p = a(1-e), P = a(1+e) and
    J a = kappa a^2 (1 - e^2) - kappa d (2 a - d)  (this is a * J, written without division)."""
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0):
        return show(
            kappa * a**2 * (1 - e**2) - kappa * d * (2 * a - d)
            == kappa * (a * (1 - e) - d) * (a * (1 + e) - d)
        )


@theorem
def apocentre_stays_above_the_floor():
    """P = a(1+e) with a > d and e >= 0 gives P > d, so P - d > 0 and the factor
    J a = kappa (p - d)(P - d) has the sign of p - d."""
    a, d, e = [unknown(n) for n in ("a", "d", "e")]
    with given(a > d, d > 0, e >= 0):
        return show(a * (1 + e) > d)


@theorem
def the_equality_is_the_pericentre_on_the_floor():
    """kappa (p - d)(P - d) = 0, kappa > 0 and P > d give p = d."""
    kappa, p, d, P = [unknown(n) for n in ("kappa", "p", "d", "P")]
    with given(kappa > 0, d < P, kappa * (p - d) * (P - d) == 0):
        return show(p == d)


@theorem
def the_strict_case_has_a_positive_limiting_margin():
    """kappa > 0, p > d, P > d give kappa (p - d)(P - d) > 0, i.e. J a > 0 by the factorisation;
    with a > 0 this is a positive limiting margin J > 0 (the division by a is never taken)."""
    kappa, p, d, P = [unknown(n) for n in ("kappa", "p", "d", "P")]
    with given(kappa > 0, d < p, d < P):
        return show(kappa * (p - d) * (P - d) > 0)


# ---------------------------------------------------------------------------
# Part 2. The uniform-margin limit obstruction.  The limit lemma is proved in the .md
# section 2; here its conclusion  m <= g  is the `given`, and the consequences are checked.
# This replaces the first attempt's "surplus <= J_inf" derivation with the intrinsic statement:
# a UNIFORM margin cannot survive a zero limiting gap.
# ---------------------------------------------------------------------------


@theorem
def no_strict_margin_at_the_equal_pericentre():
    """m <= g and g = 0 give m <= 0: at the equal-periapse final escape (p_inf = d) S1's uniform
    margin is non-positive.  This is the intrinsic obstruction, not a consequence of any
    particular value of Loss."""
    m, g = [unknown(n) for n in ("m", "g")]
    with given(m <= g, g == 0):
        return show(m <= 0)


@theorem
def the_equal_periapse_launch_margin_lies_below_the_tail_loss():
    """j_l - Loss <= 2 kappa (p_inf - d) with p_inf = d and kappa > 0 give j_l <= Loss: the
    equal-periapse final escape forces the launch margin to be at most the tail loss.  This is the
    corrected, quantitative form of "Loss eats the margin"."""
    jl, loss, pinf, d, kappa = [unknown(n) for n in ("jl", "loss", "pinf", "d", "kappa")]
    with given(kappa > 0, jl - loss <= 2 * kappa * (pinf - d), pinf == d):
        return show(jl <= loss)


@theorem
def a_strict_margin_forces_a_positive_limiting_pericentre_gap():
    """m <= g and m > 0 give g > 0: a strictly positive S1 margin is possible only when the
    limiting pericentre clears the floor, i.e. J_inf > 0.  At the equality it is impossible."""
    m, g = [unknown(n) for n in ("m", "g")]
    with given(m <= g, m > 0):
        return show(g > 0)


@theorem
def the_margin_squeezes_with_the_limiting_gap():
    """m <= g and g <= eps give m <= eps: on a family of final escapes with g -> 0 the S1 margin
    is squeezed to 0.  This is the correct reading of "an arbitrarily small margin"."""
    m, g, eps = [unknown(n) for n in ("m", "g", "eps")]
    with given(m <= g, g <= eps):
        return show(m <= eps)


@theorem
def the_factored_limiting_margin_bound():
    """J_inf a_inf = kappa (p_inf - d)(P_inf - d), P_inf - d <= 2 a_inf, a_inf > 0 and p_inf >= d
    give  J_inf a_inf <= 2 kappa a_inf (p_inf - d), i.e. J_inf/(2 kappa) <= p_inf - d after
    division by the positive factor 2 kappa a_inf.  This is the sharper bound; it vanishes at the
    equality.  (Division by a_inf is never taken.)"""
    Jinf, ainf, kappa, pinf, d, Pinf = [
        unknown(n) for n in ("Jinf", "ainf", "kappa", "pinf", "d", "Pinf")
    ]
    with given(
        Jinf * ainf == kappa * (pinf - d) * (Pinf - d),
        ainf > 0,
        kappa > 0,
        pinf >= d,
        Pinf - d <= 2 * ainf,
        d < Pinf,
    ):
        return show(Jinf * ainf <= 2 * kappa * ainf * (pinf - d))


# ---------------------------------------------------------------------------
# Part 3. The tail scale: j_l <= Loss <= C_L S^(-3/2), so the equal-periapse launch margin is
# below any fixed admission threshold once the section is large enough.
# ---------------------------------------------------------------------------


@theorem
def the_launch_margin_is_below_the_tail_scale():
    """j_l <= Loss and Loss <= C u^3 (C > 0, u > 0) give j_l <= C u^3 = C S^(-3/2)
    (u = S^(-1/2))."""
    jl, loss, C, u = [unknown(n) for n in ("jl", "loss", "C", "u")]
    with given(jl <= loss, loss <= C * u**3, C > 0, u > 0):
        return show(jl <= C * u**3)


@theorem
def the_tail_scale_falls_with_the_section():
    """C > 0 and 0 < u <= u0 give C u^3 <= C u0^3: a larger section (smaller u = S^(-1/2)) gives
    a smaller tail scale."""
    C, u, u0 = [unknown(n) for n in ("C", "u", "u0")]
    with given(C > 0, u > 0, u <= u0):
        return show(C * u**3 <= C * u0**3)


@theorem
def the_launch_margin_is_below_a_fixed_threshold_at_a_large_section():
    """j_l <= C u^3, 0 < u <= u0 and C u0^3 <= jt give j_l <= jt: at any section S = u0^(-2) large
    enough that the tail scale C S^(-3/2) = C u0^3 is below a fixed admission margin jt, the
    equal-periapse launch margin is below jt."""
    jl, C, u, u0, jt = [unknown(n) for n in ("jl", "C", "u", "u0", "jt")]
    with given(jl <= C * u**3, u > 0, u <= u0, C * u0**3 <= jt, C > 0, jt > 0):
        return show(jl <= jt)


# ---------------------------------------------------------------------------
# Part 4. The two exhaustive dichotomies.
# ---------------------------------------------------------------------------


@theorem
def the_pericentre_gap_splits_at_zero():
    """A non-negative limiting pericentre gap splits into g = 0 (the equal-periapse case, handed to
    P3 for the floor) or g > 0 (a strict margin, where S1 may certify)."""
    g = unknown("g")
    with given(g >= 0):
        return show(g == 0 or g > 0)


@theorem
def the_outer_speed_gap_splits_at_zero():
    """A non-negative outer limiting speed splits into v_infinity = 0 (the parabolic kind-P
    departure, note 16's critical crossing, node P2) or v_infinity > 0 (a fast escape, node F2)."""
    vinf = unknown("vinf")
    with given(vinf >= 0):
        return show(vinf == 0 or vinf > 0)


# ---------------------------------------------------------------------------
# Part 5. The imported S1 final-leg margin (the one named `sorry`).
# ---------------------------------------------------------------------------


@theorem
def s1_final_leg_margin_form():
    """On the final leg S1's output is the uniform pericentre margin
    p(t) - d >= (j_l - Loss(t0))/(2 kappa) for every t >= t0, with Loss(t0) = 2 s_max T_s(t0) +
    kappa d^2 T_a(t0)/a_lo^2 >= 0 (sibling b4-s1-excursions-final-tail-p-interface sections 3 to 5,
    itself conditional on its two analytic sorries true_outer_arc_tail_join and
    final_leg_exists_with_the_P_asymptotic).  Imported here as the form and the value of S1's
    output; the limit obstruction of Part 2 needs only the form."""
    return sorry(
        "S1 final-leg uniform pericentre margin, value (j_l - Loss)/(2 kappa) "
        "(sibling b4-s1-excursions-final-tail-p-interface sections 3-5)"
    )


# ---------------------------------------------------------------------------
# Part 6. Exact rational instance of the equal-periapse equality.
#
# kappa = 2, a = 2, e = 1/2 give p = a(1-e) = 1, P = a(1+e) = 3, and
# J(d) = kappa a (1 - e^2) - kappa d (2 - d/a) = 3 - 4 d + d^2.  So J(1) = 0 at p = d = 1 (the
# equal-periapse instance), while J(1/2) = 5/4 > 0 (a strict margin); d = 3 is the apocentre root
# (P = d, excluded by P > d).
# ---------------------------------------------------------------------------

assert 3 - 4 * 1 + 1**2 == 0
assert 3 - 4 * (1 / 2) + (1 / 2) ** 2 == 5 / 4
assert 3 - 4 * (1 / 2) + (1 / 2) ** 2 > 0
assert 3 - 4 * 3 + 3**2 == 0
assert 2 * 2 * (1 - (1 / 2) ** 2) == 3
assert 2 * (2 * (1 - 1 / 2) - 1) * (2 * (1 + 1 / 2) - 1) == 0
# the tail scale falls: u = 1/4, u0 = 1/2 give u^3 = 1/64 <= 1/8 = u0^3.
assert (1 / 4) ** 3 <= (1 / 2) ** 3


# ---------------------------------------------------------------------------
# Assembly.
# ---------------------------------------------------------------------------


@theorem
def the_equal_periapse_interface():
    """The equal-periapse final escape hands its two obligations to P2 and P3 and S1 makes no
    strict-margin claim there.  The intrinsic reason: S1's final-leg output is a UNIFORM pericentre
    margin m; the limit lemma gives m <= g = p_inf - d; at the equality g = 0, so m <= 0 (only the
    weak floor r >= d), and the launch margin satisfies j_l <= Loss <= C_L S^(-3/2).  A strict
    margin forces g > 0.  The limiting pericentre on the floor (E-inner) is node P3's floor; the
    parabolic crossing (E-outer, v = v*) is node P2's critical departure; a fast equal-periapse
    escape goes to node F2 for the departure."""
    return (
        s1_final_leg_margin_form()
        and no_strict_margin_at_the_equal_pericentre()
        and the_equal_periapse_launch_margin_lies_below_the_tail_loss()
        and a_strict_margin_forces_a_positive_limiting_pericentre_gap()
        and the_margin_squeezes_with_the_limiting_gap()
        and the_factored_limiting_margin_bound()
        and the_launch_margin_is_below_the_tail_scale()
        and the_launch_margin_is_below_a_fixed_threshold_at_a_large_section()
        and the_factorisation()
        and the_equality_is_the_pericentre_on_the_floor()
        and the_strict_case_has_a_positive_limiting_margin()
        and the_pericentre_gap_splits_at_zero()
        and the_outer_speed_gap_splits_at_zero()
    )


# ---------------------------------------------------------------------------
# Prints:
#
#     equal-periapse final-escape interface checked
# ---------------------------------------------------------------------------
@main
def show_it():
    print("equal-periapse final-escape interface checked")
