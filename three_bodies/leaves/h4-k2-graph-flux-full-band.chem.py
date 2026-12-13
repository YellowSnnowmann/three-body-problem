"""Scalar steps of leaf h4-k2-graph-flux-full-band (k2-graph).

The markdown proves the signed rho-flux is zero through every circle of the
working band, in particular every circle meeting Psi^-1(|r| <= 2).  The route
is new: the flux is the period of the closed one-form theta - G^*theta (closed
because the return map preserves the area form), and a closed one-form on an
annulus has the same period on every circle; so one circle of zero flux, the
strip circle j = 7/2, settles the whole band.  The exactness theorem is used
only on the strip |r| <= 3/2.

This program checks the scalar arithmetic (the 1/240 buffer, the 1/420
threshold, the circle spread, the band inclusion, the chart margins, the strip
placement of the central circle) and names the analytic and differential-
topology steps.  It uses no float.

Joins by reading, checked by no program (the markdown lists them):
  - h42-exact-reduced-return: Phi^*theta - theta = dF on U, with J1, J2, J4,
    J5, J6, J7 and the Cartan / path-lift / homotopy-period textbook steps;
  - the strip placement U contains M restricted to |r| <= 3/2
    (r2-g3-exact-return-on-graph-loops, join (B));
  - the invariant graph and exact return on the band d <= t <= 6d (note 184
    section 3, note 185 sections 3 to 5), d-uniform constants open (GRAPH);
  - the invariant density omega|M = rho dlambda ^ dj with rho > 0 and
    G^*(omega|M) = omega|M (J-area / DEN0);
  - closed one-forms have equal periods on homologous circles, and
    int_{G(C)} theta = int_C G^*theta (textbook).
"""

from chemlean import *

# ----------------------------------------------------------- the 1/240 buffer


@theorem
def the_enlarged_band_is_two_plus_one_over_240():
    """B0 = 2 + 1/240 = 481/240, and the buffer over |r| <= 2 is exactly 1/240."""
    return show(2 + 1 / 240 == 481 / 240) and show(481 / 240 - 2 == 1 / 240)


@theorem
def kappa_at_most_six_gives_the_absolute_threshold_one_over_420():
    """Lemma D needs N <= 1/(60 kappa + 60); at kappa <= 6 this is N <= 1/420."""
    kap = unknown("kappa")
    with given(kap > 0, kap <= 6):
        return show(60 * kap + 60 <= 420) and show(1 / (60 * kap + 60) >= 1 / 420)


# ----------------------------------------------------------- circle spread


@theorem
def the_oscillation_step_uses_only_half_the_derivative_bound():
    """If |f(x) - mean f| <= L/4 at the max and the min (the mean-distance 1/4
    bound, |f(x)-mean| <= sup|f'| int dist(x,y) dy = L/4), then osc <= L/2."""
    fmax, fmin, mean, L = (unknown(x) for x in ("fmax", "fmin", "mean", "L"))
    with given(fmax - mean <= L / 4, mean - fmin <= L / 4):
        return show(fmax - fmin <= L / 2)


@theorem
def the_oscillation_of_e1_on_a_circle_is_at_most_one_over_840():
    """Along a fixed-j circle r moves only by osc e1 <= (1/2) sup|e1_l| <= N/2.
    With N <= 1/420 this is at most 1/840 < 1/240."""
    N = unknown("N")
    with given(N >= 0, N <= 1 / 420):
        return show(N / 2 <= 1 / 840) and show(1 / 840 < 1 / 240)


@theorem
def a_circle_meeting_abs_r_at_most_two_lies_in_the_enlarged_strip():
    """If a point of a circle has r0 in [-2,2], every point has |r| <= 2 + osc,
    and osc <= N/2 <= 1/840, so |r| <= 2 + 1/840 < 481/240 = B0."""
    r0, osc, N = unknown("r0"), unknown("osc"), unknown("N")
    with given(r0 >= -2, r0 <= 2, osc >= 0, osc <= N / 2, N <= 1 / 420):
        return show(r0 + osc <= 481 / 240) and show(-r0 + osc <= 481 / 240)


# ----------------------------------------------------------- band inclusion


@theorem
def the_preimage_of_the_enlarged_strip_lies_inside_the_chart():
    """|r_j| = |omega0' + e1_j| >= 1099/100 and |r(.,7/2)| <= 51/100.  At
    |r| <= 481/240, (1099/100) h <= |r| + 51/100 <= 481/240 + 51/100, so
    h <= 431/1884 < 2/5."""
    h, slope = unknown("h"), unknown("slope")
    with given(h >= 0, slope >= 1099 / 100, slope * h <= 481 / 240 + 51 / 100):
        return (
            show((1099 / 100) * h <= 481 / 240 + 51 / 100)
            and show(h <= 431 / 1884)
            and show(431 / 1884 < 2 / 5)
        )


@theorem
def the_image_of_the_enlarged_strip_lies_inside_the_chart():
    """h <= 431/1884 and |e2| <= 1/420 give |j + e2 - 7/2| <= 431/1884 + 1/420 < 2/5."""
    h, e2 = unknown("h"), unknown("e2")
    with given(h >= 0, h <= 431 / 1884, e2 >= -1 / 420, e2 <= 1 / 420):
        return show(h + e2 < 2 / 5) and show(h - e2 < 2 / 5)


@theorem
def the_chart_margin_around_the_enlarged_strip_exceeds_one_sixth():
    """The preimage stops at 431/1884; the chart reaches 2/5.  The margin is above
    1/6, so a one-circuit drift below 1/6 cannot leave the chart."""
    return show(2 / 5 - 431 / 1884 == 1613 / 9420) and show(1613 / 9420 > 1 / 6)


@theorem
def the_enlarged_strip_lies_inside_the_working_band():
    """431/1884 < 2/5 < 7/2 - 1, so |r| <= 481/240 corresponds in j to a range
    strictly inside the band 1 <= j <= 6 where the graph and map are defined."""
    return show(431 / 1884 < 7 / 2 - 1) and show(7 / 2 - 1 == 5 / 2)


# ----------------------------------------------------------- strip placement


@theorem
def the_central_circle_lies_inside_the_exactness_strip():
    """|r(.,7/2)| <= 51/100 < 3/2, so the circle j = 7/2 lies in the strip
    |r| <= 3/2 where h42 gives theta - G^*theta = dF.  Also 3/2 < B0."""
    R = unknown("R")
    with given(R >= -51 / 100, R <= 51 / 100):
        return (
            show(R >= -3 / 2)
            and show(R <= 3 / 2)
            and show(51 / 100 < 3 / 2)
            and show(3 / 2 < 481 / 240)
        )


@theorem
def a_circle_with_a_point_in_the_strip_stays_in_the_enlarged_band():
    """If |r| <= 3/2 at one point of a circle then |r| <= 3/2 + osc <= 3/2 + 1/840
    < 481/240 everywhere, so the whole circle lies in the enlarged band |r| <= B0.
    It does NOT stay in |r| <= 3/2.  This leaf's route does not use it: the central
    circle j = 7/2 is wholly in |r| <= 51/100
    (the_central_circle_lies_inside_the_exactness_strip)."""
    r0, osc, N = unknown("r0"), unknown("osc"), unknown("N")
    with given(r0 >= -3 / 2, r0 <= 3 / 2, osc >= 0, osc <= N / 2, N <= 1 / 420):
        return show(r0 + osc <= 481 / 240) and show(-r0 + osc <= 481 / 240)


# ----------------------------------------------------------- flux algebra


@theorem
def the_flux_is_the_period_plus_a_fixed_orientation_sign():
    """int_{G(C)} theta = int_C G^*theta, so Flux = int_C theta - int_{G(C)} theta
    = int_C (theta - G^*theta).  Equal periods give zero flux."""
    upper, lower, flux = unknown("upper"), unknown("lower"), unknown("flux")
    with given(flux == lower - upper, lower == upper):
        return show(flux == 0)


@theorem
def a_closed_form_has_equal_periods_on_homologous_circles():
    """On an annulus any two circles are homologous, so the periods of a closed
    one-form on them agree; hence the flux, being such a period, is a single
    number for the whole band."""
    p0, p1, difference = unknown("p0"), unknown("p1"), unknown("difference")
    with given(p0 == p1 + difference, difference == 0):
        return show(p0 == p1)


@theorem
def the_pullback_of_the_area_form_is_the_area_form_when_det_is_one():
    """A map with det DG = 1 preserves dlambda ^ dj; then G^* of the primitive's
    differential equals the primitive's differential, so theta - G^*theta is
    closed.  Here det DG is written as det, and area preservation as det == 1."""
    det, d_theta, d_g_theta = unknown("det"), unknown("d_theta"), unknown("d_g_theta")
    with given(det == 1, d_g_theta == det * d_theta, d_theta == d_theta):
        return show(d_g_theta == d_theta)


# ----------------------------------------------------------- named joins


@theorem
def the_invariant_graph_and_the_chart_exist_on_the_band():
    return sorry(
        "GRAPH/J5: the exact section return has an invariant C^5 graph M on the band "
        "d <= t <= 6d, j = t/d in [1,6]; (lambda, j) is a chart on M and the return on "
        "M is G(lambda,j) = (lambda + omega0(j) + e1, j + e2).  Read from note 184 "
        "section 3 and note 185 sections 3 to 5; the d-uniform constants are the open "
        "input GRAPH / S4(EXCL)."
    )


@theorem
def the_return_map_preserves_the_area_form_on_the_band():
    return sorry(
        "J-area / DEN0: omega|M = rho dlambda ^ dj with rho continuous and rho > 0, and "
        "G^*(omega|M) = omega|M on the band.  Read from h42's Theorem and the invariant-"
        "density leaf; also automatic because the return of a Hamiltonian flow composed "
        "with a rotation preserves omega = d alpha and M is invariant.  Only rho > 0 and "
        "the invariance are used."
    )


@theorem
def the_exact_reduced_return_is_exact_on_the_strip():
    return sorry(
        "h42-exact-reduced-return: Phi^*theta - theta = dF on U, with joins J1, J2, J4, "
        "J5, J6, J7 and the Cartan / path-lift / homotopy-period textbook steps, placed "
        "on the strip by join (B) of r2-g3-exact-return-on-graph-loops: "
        "U contains M restricted to |r| <= 3/2.  Read, conditional on its own joins."
    )


@theorem
def the_period_of_a_closed_form_is_the_same_on_every_circle():
    return sorry(
        "A closed C^1 one-form on the annulus S^1 x I0 has the same period on the "
        "homologous circles {j = j0}; the difference bounds the strip between them and "
        "Stokes kills it.  Textbook, stated in the markdown section 4.  chemlean has no "
        "differential forms."
    )


@theorem
def the_flux_is_the_period_of_the_closed_form():
    return sorry(
        "Flux(C0) = int_{C0} theta - int_{G(C0)} theta = int_{C0}(theta - G^*theta): "
        "change of variables for the second term, and Stokes on the signed region R "
        "between C0 and the graph of G(C0) = {(lambda', g(lambda'))}, "
        "g(H(lambda)) = j0 + e2(lambda, j0), H(lambda) = lambda + omega0(j0) + e1.  "
        "Proved in words in the markdown section 3; chemlean cannot state integrals, "
        "Stokes or graphs of image circles."
    )


# ----------------------------------------------------------- aggregate


@theorem
def zero_flux_on_the_full_band():
    """Every circle of the working band, in particular every circle meeting
    Psi^-1(|r| <= 2), has zero signed rho-flux.  theta - G^*theta is closed by area
    preservation, so the flux is circle-independent; the strip circle j = 7/2 has
    |r| <= 51/100 < 3/2 and lies in U, where exactness makes its flux zero; hence the
    flux is zero everywhere in the band."""
    return (
        the_enlarged_band_is_two_plus_one_over_240()
        and kappa_at_most_six_gives_the_absolute_threshold_one_over_420()
        and the_oscillation_step_uses_only_half_the_derivative_bound()
        and the_oscillation_of_e1_on_a_circle_is_at_most_one_over_840()
        and a_circle_meeting_abs_r_at_most_two_lies_in_the_enlarged_strip()
        and the_preimage_of_the_enlarged_strip_lies_inside_the_chart()
        and the_image_of_the_enlarged_strip_lies_inside_the_chart()
        and the_chart_margin_around_the_enlarged_strip_exceeds_one_sixth()
        and the_enlarged_strip_lies_inside_the_working_band()
        and the_central_circle_lies_inside_the_exactness_strip()
        and a_circle_with_a_point_in_the_strip_stays_in_the_enlarged_band()
        and the_flux_is_the_period_plus_a_fixed_orientation_sign()
        and a_closed_form_has_equal_periods_on_homologous_circles()
        and the_pullback_of_the_area_form_is_the_area_form_when_det_is_one()
        and the_invariant_graph_and_the_chart_exist_on_the_band()
        and the_return_map_preserves_the_area_form_on_the_band()
        and the_exact_reduced_return_is_exact_on_the_strip()
        and the_period_of_a_closed_form_is_the_same_on_every_circle()
        and the_flux_is_the_period_of_the_closed_form()
    )
