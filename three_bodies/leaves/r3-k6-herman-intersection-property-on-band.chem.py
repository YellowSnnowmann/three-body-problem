"""Lemma r3-k6-herman-intersection-property-on-band: the scalar steps (see the markdown beside it).

Joins by reading, which no program here checks: see the top of the markdown. In short: the
approximation of a Jordan curve by smooth ones (AP), the annulus between two disjoint essential
curves and Green-Stokes on it (ANN), homology invariance of periods of a closed C^1 one-form on
the annulus (PER), and the winding join w = 0 of h42 (WIND). Each theorem below checks one scalar
step; the topology and the winding join are named sorries.
"""

from chemlean import *


@theorem
def the_image_of_the_unit_band_stays_in_the_stokes_band():
    """|r| <= 1 and |phi| <= 1/2 give |r + phi| <= 3/2 <= 2: F(C) lies in |r| <= 2, where a > 0."""
    r, phi = unknown("r"), unknown("phi")
    with given(r <= 1, r >= -1, phi <= exact("1/2"), phi >= -exact("1/2")):
        return show(r + phi <= exact("3/2")) and show(r + phi >= -exact("3/2"))


@theorem
def pullback_of_a_positive_density_has_positive_jacobian():
    """F*omega = omega with omega = a dlambda^dr gives det(DF) * a(F x) = a(x); a > 0 at both points
    gives det(DF) > 0. So DF is invertible: F maps a C^1 immersed curve to an immersed curve."""
    a0, a1, det = unknown("a0"), unknown("a1"), unknown("det")
    with given(a0 > 0, a1 > 0, det * a1 == a0):
        return show(det > 0)


@theorem
def the_first_component_adds_a_single_valued_function_so_the_winding_is_kept():
    """lift of F o C in lambda = lift of C + (gamma + r) along C; r is single valued, so the increment
    over one loop is the increment of C: 1 + 0 = 1."""
    w_c, w_shift, w_f = unknown("w_c"), unknown("w_shift"), unknown("w_f")
    with given(w_c == 1, w_shift == 0, w_f == w_c + w_shift):
        return show(w_f == 1)


@theorem
def a_one_sided_shift_on_the_zero_circle_has_nonzero_flux():
    """c = - integral of A(lambda+gamma, phi(lambda,0)) dlambda, A = integral_0^phi a ds >= m * phi.
    If phi(.,0) >= eps > 0 on the whole circle and a >= m > 0, then the mean of A is >= m * eps > 0,
    so c < 0. (The toy map F = (lambda+gamma+r, r+eps) is the case a = 1.)"""
    m, eps, mean_a, c = unknown("m"), unknown("eps"), unknown("mean_a"), unknown("c")
    with given(m > 0, eps > 0, mean_a >= m * eps, c == -mean_a):
        return show(c < 0)


@theorem
def zero_flux_with_one_sign_density_forces_phi_to_vanish_or_change_sign_on_the_zero_circle():
    """Consistency check of (ii) with the lemma: if phi(.,0) > 0 everywhere the weighted mean is
    positive, so the flux is not zero. The contrapositive is the direct intersection F(C0) cap C0."""
    m, eps, mean_a, c = unknown("m"), unknown("eps"), unknown("mean_a"), unknown("c")
    with given(m > 0, eps > 0, mean_a >= m * eps, c == -mean_a):
        return show(not (c == 0))


@theorem
def flux_is_the_same_for_every_primitive():
    """Two primitives differ by a closed form kappa; the change of c is kappa(F_*[C0]) - kappa([C0]).
    F_*[C0] = [C0] in H_1 (winding 1 kept), so the change is k * 1 - k * 1 = 0."""
    k, n_f, n_c, change = unknown("k"), unknown("n_f"), unknown("n_c"), unknown("change")
    with given(n_f == 1, n_c == 1, change == k * n_f - k * n_c):
        return show(change == 0)


@theorem
def stokes_leaves_no_room_for_a_nonzero_area_integral():
    """Stokes: I = s (J_F - J_C), s = +1 or -1; flux zero says J_F = J_C; so I = 0."""
    s, jf, jc, i = unknown("s"), unknown("jf"), unknown("jc"), unknown("i")
    with given(s * s == 1, jf == jc, i == s * (jf - jc)):
        return show(i == 0)


@theorem
def a_positive_density_on_a_nonempty_open_set_has_positive_integral():
    m, area, i = unknown("m"), unknown("area"), unknown("i")
    with given(m > 0, area > 0, i >= m * area):
        return show(i > 0)


@theorem
def the_integral_cannot_be_both_zero_and_positive():
    i = unknown("i")
    with given(i == 0):
        return show(not (i > 0))


@theorem
def the_window_condition_is_a_condition_on_nu_alone():
    """h43 part 2 needs p^3 <= mu d / 8, mu = m_d / 2, m_d = c5 * d^(-5/2), c5 = (3/2) K (rho/2)^(3/2) 5^(-5/2).
    With nu = p^3 d^(3/2): p^3 <= m_d d / 16 iff nu <= c5 / 16. Here x = d^(3/2) > 0 and the
    identity d * d^(-5/2) * d^(3/2) = 1 is used as: (m_d d) * x = c5."""
    p3, md, d, x, c5, nu = (unknown(n) for n in ("p3", "md", "d", "x", "c5", "nu"))
    with given(d > 0, x > 0, c5 > 0, md * d * x == c5, nu == p3 * x, p3 <= md * d / 16):
        return show(nu <= c5 / 16)


@theorem
def the_c0_bound_on_phi_is_below_one_half_when_tau_and_b_are_small():
    """|phi| <= p^-3 (M2 |tau| + 2 |b|), |tau|, |b| <= C p^N, M2 = (5/4) M_d.
    Put e = p^(N-3) >= 0 so that p^-3 * p^N = e. Then |phi| <= C (5 M_d / 4 + 2) e.
    If C (5 M_d / 4 + 2) e <= 1/2 then |phi| <= 1/2."""
    c, md, e, phi = unknown("c"), unknown("md"), unknown("e"), unknown("phi")
    with given(c > 0, md > 0, e >= 0, phi <= c * (5 * md / 4 + 2) * e, c * (5 * md / 4 + 2) * e <= exact("1/2")):
        return show(phi <= exact("1/2"))


@theorem
def the_exponent_budget_for_d_at_least_p_to_the_s():
    """d >= p^s gives d^(-5/2) <= p^(-5s/2). So M_d <= A p^(-5s/2), and the smallness of phi needs
    p^(N - 3 - 5s/2) small. With N >= 4 + 5s/2 the exponent q = N - 3 - 5s/2 is >= 1 > 0."""
    n, s, q = unknown("n"), unknown("s"), unknown("q")
    with given(s >= 0, n >= 4 + exact("5/2") * s, q == n - 3 - exact("5/2") * s):
        return show(q >= 1)


@theorem
def injectivity_needs_only_a_c1_bound_below_one():
    """r2-g4-embedding-injective: eps <= 1/4 is stated, but any eps < 1 works. So 1/4 < 1 and the bound
    1/4 is a sufficient special case. Whether Herman's 29/80 implies it is not checked (norm unread)."""
    return show(exact("1/4") < 1)


@theorem
def approximate_a_jordan_curve_by_smooth_ones_inside_the_open_band():
    return sorry(
        "AP: if C is a simple closed curve in A_1 homotopic to {r = 0} and F(C) misses C, then there is a "
        "smooth simple closed curve C' in the interior of A_1, homotopic to {r = 0}, with F(C') missing C'. "
        "Proof idea: shrink r to (1 - e) r, then take a polygonal Jordan approximation by a fine grid, "
        "smooth the corners. Compactness gives dist(C, F(C)) > 0 and uniform continuity of F."
    )


@theorem
def closed_c1_one_form_has_equal_periods_on_winding_one_curves():
    return sorry(
        "PER: a closed C^1 one-form beta on T x (-1,1) with period k on {r = 0} has period k on every "
        "piecewise C^1 loop of winding number 1 (Poincare lemma on discs, H_1 of the annulus is Z)"
    )


@theorem
def disjoint_essential_curves_bound_an_annulus_and_stokes_holds_on_it():
    return sorry(
        "ANN: two disjoint smooth simple essential closed curves in |r| <= 2 bound a compact region R in "
        "|r| <= 2 with nonempty interior, and Green-Stokes holds on R for a C^1 one-form alpha with "
        "d(alpha) = a dlambda^dr (see r2-g4-stokes-intersection, steps 3 and 4)"
    )


@theorem
def the_winding_join_of_h42_holds_on_the_band():
    return sorry(
        "WIND: the circle-valued re-rotation angle psi has winding 0 on the loop {r = 0} of the band "
        "2d <= t <= 5d, equivalently the flux c(F; C0) is 0. From the slice bound of G3 (hypothesis (C) of "
        "r2-g4-exactness-period-join), not proved here"
    )


@theorem
def the_regularity_of_the_density_is_c1():
    return sorry(
        "J-reg: the density a of the restricted two-form is C^4 in (lambda, r): the ambient form is "
        "smooth, M is a C^5 graph, the chart inverse T is C^5 (h43 sec 3, 4)"
    )


@theorem
def intersection_property_on_the_band():
    return (
        the_image_of_the_unit_band_stays_in_the_stokes_band()
        and pullback_of_a_positive_density_has_positive_jacobian()
        and the_first_component_adds_a_single_valued_function_so_the_winding_is_kept()
        and flux_is_the_same_for_every_primitive()
        and stokes_leaves_no_room_for_a_nonzero_area_integral()
        and a_positive_density_on_a_nonempty_open_set_has_positive_integral()
        and the_integral_cannot_be_both_zero_and_positive()
        and approximate_a_jordan_curve_by_smooth_ones_inside_the_open_band()
        and closed_c1_one_form_has_equal_periods_on_winding_one_curves()
        and disjoint_essential_curves_bound_an_annulus_and_stokes_holds_on_it()
        and the_winding_join_of_h42_holds_on_the_band()
        and the_regularity_of_the_density_is_c1()
    )
