"""Scalar steps of leaf h4-k2-graph-full-band-exactness (k2-graph, round 4).

The markdown proves that the exact reduced return is exact, with a single-valued
primitive F, on a domain U that contains every circle of the shear chart meeting
Psi^-1(|r| <= 2), with the 1/240 buffer of Lemma F, and that the signed mu-flux
between each such circle and its image is zero.  The analytic and dynamical steps
are in the markdown.  This program checks the arithmetic that carries them.

Joins by reading, checked by no program here (the markdown lists them as J1, J2,
J4, J5-rate, J6-slice, J7-tube, J7-drift, JO-area, JO-stokes):
  - J1 units (note 95), J2 the averaging map is symplectic and rotation
    equivariant (note 183), J4 L = l fixed and nonzero: properties of the flow,
    independent of the band;
  - J5-rate: note 183 section 2, dtheta/dchi = 1 - Omega, Omega = O(p^4), and
    dchi/dt = H/R^2 (read);
  - J6-slice: r2-g3-slice-not-parallel-to-L-along-segments, |c| <= 1/2 along
    every segment from every x in the chart (its G1 to G5 and J-chart are quoted);
  - J7-tube: r3-k1-data-saturated-tube, the saturated inner tube has a fixed
    width sigma_1, and note 183 section 1, the change of variables moves the
    inner entries by O(p^6);
  - J7-drift: note 185 section 3 and (6), the drift of j = t/d per circuit is at
    most C p^-5 exp(-(b0 - a)/p^3) (quoted; h64 join J4), and the z rows move by
    O(p^9), O(p^10) per revolution (note 185 section 4);
  - JO-area: h42-area-density, omega|_M = rho dlambda ^ dj with rho > 0;
  - JO-stokes: Stokes on a region of a surface with piecewise C^1 boundary, and
    the signed region between two graphs over a circle (shown in the markdown).
  - J7-base-flow: the lambda-independent base slow field keeps one-circuit
    segments from the rho/4 tube in the rho/2 tube; J7-graph gives a sup graph
    error below rho/4, so the whole enlarged graph, not only z_*, is covered;
  - J2-transport: the averaged canonical primitive is used through h42's first
    way, transporting the exact Hamiltonian and slice together.  The closed
    cocycle is an alternative, not an assertion that both primitives agree.

There are no `sorry` calls in this program.  Its scalar steps, including an
explicit exponential threshold, are exact.  The remaining dynamical inputs are
named hypotheses in the markdown; chemlean has no differential-form or PDE type
in which to state them as scalar theorems.
"""

from chemlean import *

# --------------------------------------------------------------- the 1/240 buffer of Lemma F


@theorem
def the_enlarged_half_width_is_two_plus_one_over_240():
    """B0 = 2 + 1/240 = 481/240, and the buffer over |r| <= 2 is exactly 1/240."""
    return show(2 + 1 / 240 == 481 / 240) and show(481 / 240 - 2 == 1 / 240)


@theorem
def the_absolute_error_threshold_at_kappa_six_is_one_over_420():
    """Lemma D needs N <= 1/(60 kappa + 60); at kappa <= 6 this is N <= 1/420."""
    kap = unknown("kappa")
    with given(kap > 0, kap <= 6):
        return show(60 * kap + 60 <= 420) and show(1 / (60 * kap + 60) >= 1 / 420)


@theorem
def the_oscillation_of_r_on_a_circle_is_at_most_one_over_840():
    """r = omega0(j) + e1(l,j) - n - gamma0.  Along a fixed-j circle r moves by osc e1.
    osc e1 <= (1/2) sup|e1_l| <= N/2, and N <= 1/420, so osc r <= 1/840 < 1/240."""
    n = unknown("N")
    with given(n >= 0, n <= 1 / 420):
        return show(n / 2 <= 1 / 840) and show(1 / 840 < 1 / 240)


@theorem
def a_circle_meeting_abs_r_at_most_two_lies_in_the_enlarged_strip():
    """If some point of a circle has -2 <= r <= 2, then every point has r, and -r, below
    2 + osc <= 2 + 1/840 < 481/240 = B0."""
    r0, osc, n = unknown("r0"), unknown("osc"), unknown("N")
    with given(r0 >= -2, r0 <= 2, osc >= 0, osc <= n / 2, n <= 1 / 420):
        return show(r0 + osc <= 481 / 240) and show(-r0 + osc <= 481 / 240)


@theorem
def the_oscillation_of_a_periodic_function_is_at_most_half_the_derivative_bound():
    """For a 1-periodic C^1 function, |f(x) - mean f| <= (1/4) sup|f'| at every x, because
    the mean distance from x to a uniform point of the circle is 1/4.  Hence
    max f - min f <= 2 max|f - mean f| <= (1/2) sup|f'|.  The 1/4 is the one-line
    argument of Lemma F step 5; the chain here is the last step."""
    fmax, fmin, mean, L = (unknown(x) for x in ("fmax", "fmin", "mean", "L"))
    with given(fmax - mean <= L / 4, mean - fmin <= L / 4):
        return show(fmax - fmin <= L / 2)


# --------------------------------------------------------------- band inclusion, claims (a), (b)


@theorem
def the_preimage_of_the_enlarged_strip_lies_inside_the_chart():
    """|r_j| >= 11 - 1/100 = 1099/100 and |r(l, 7/2)| <= 51/100.  If |r| <= 481/240 at
    some j with h = |j - 7/2| >= 0, then (1099/100) h <= 481/240 + 51/100 = 3017/1200,
    so h <= 431/1884 < 2/5.  This is the (a) step of the shear chart with 2 replaced by B0."""
    h, slope = unknown("h"), unknown("slope")
    with given(h >= 0, slope >= 1099 / 100, slope * h <= 481 / 240 + 51 / 100):
        return (
            show((1099 / 100) * h <= 481 / 240 + 51 / 100)
            and show(h <= 431 / 1884)
            and show(431 / 1884 < 2 / 5)
        )


@theorem
def the_image_of_the_enlarged_strip_lies_inside_the_chart():
    """h <= 431/1884 and |e2| <= 1/100 give |j + e2 - 7/2| <= 431/1884 + 1/100 < 2/5.
    This is the (b) step: G maps the enlarged strip into the chart."""
    h, e2 = unknown("h"), unknown("e2")
    with given(h >= 0, h <= 431 / 1884, e2 >= -1 / 100, e2 <= 1 / 100):
        return show(h + e2 < 2 / 5) and show(h - e2 < 2 / 5)


@theorem
def the_chart_margin_around_the_enlarged_strip_exceeds_one_sixth():
    """The strip's preimage stops at 431/1884; the chart reaches 2/5 = 0.4.  The margin
    2/5 - 431/1884 = 1613/9420 is above 1/6.  A segment drift below 1/6 cannot leave the chart."""
    return show(2 / 5 - 431 / 1884 == 1613 / 9420) and show(1613 / 9420 > 1 / 6)


@theorem
def a_segment_with_drift_below_one_sixth_stays_in_the_chart():
    """If the segment starts with |j - 7/2| <= 431/1884 and its j-displacement is at most s
    with 0 <= s <= 1/6, then |j - 7/2| <= 431/1884 + 1/6 < 2/5 throughout."""
    s = unknown("s")
    with given(s >= 0, s <= 1 / 6):
        return show(431 / 1884 + s <= 431 / 1884 + 1 / 6) and show(431 / 1884 + 1 / 6 < 2 / 5)


# --------------------------------------------------------------- the exponent bookkeeping of J7


@theorem
def the_exponential_cutoff_implies_both_rates_for_the_drift():
    """a (B + J + 10) < b0 with a > 0, B, J >= 0 gives b0 > a and b0 > a B.  Hence the
    d^-B factor of (6) is absorbed, and the drift exponent b0 - a stays positive."""
    a, b, j, b0 = (unknown(x) for x in ("a", "B", "J", "b0"))
    with given(a > 0, b >= 0, j >= 0, b0 > a * (b + j + 10)):
        return show(b0 > a) and show(b0 > a * b) and show(b0 - a > 0)


@theorem
def the_explicit_p_drift_threshold_absorbs_the_polynomial_loss():
    """Let B be any upper bound for 144 C.  If q = 1/p >= 1 and
    beta^4 q >= B, then beta^4 q >= 144 C.  Thus q >= max(1, 144 C/beta^4)
    suffices.  There is no numerical approximation to exp in this threshold."""
    beta, C, B, q = (unknown(x) for x in ("beta", "C", "B", "q"))
    with given(
        beta > 0,
        C > 0,
        B >= 1,
        144 * C <= B,
        beta**4 * q >= B,
        q >= 1,
    ):
        return show(beta**4 * q >= 144 * C)


@theorem
def the_per_circuit_drift_is_below_one_sixth():
    """Put q = 1/p, beta = b0-a > 0 and E >= beta^4 q^12/24.  With
    s E <= C q^5 and beta^4 q >= 144 C one gets q^6 s <= 1/6.  Together with
    the previous theorem this is the explicit p_drift bound: with B >= 144 C and
    beta^4 q >= B (take B = 144 C), one has q >= 1 and s <= 1/6."""
    q, beta, C, E, s = (unknown(x) for x in ("q", "beta", "C", "E", "s"))
    with given(
        q >= 1,
        beta > 0,
        C > 0,
        beta**4 * q**12 / 24 <= E,
        beta**4 * q >= 144 * C,
        s >= 0,
        s * E <= C * q**5,
        example=[q == 2, beta == 4, C == 1, E == 100000, s == 1 / 10000],
    ):
        return (
            show(
                144 * C * q**11 <= 24 * E,
                using=[q**11 * (beta**4 * q - 144 * C)],
            )
            and show(6 * C * q**5 <= E)
            and show(q**6 * s <= 1 / 6, using=[E * (1 / 6 - q**6 * s)])
            and show(s <= 1 / 6)
        )


@theorem
def the_one_circuit_segment_stays_in_the_chart():
    """J7 for a point of the enlarged strip: the inner entries are in the saturated tube
    (J7-tube), and j stays in the chart by the drift bound and the margin above. The
    lambda-independent base flow controls the rho/4 tube (J7-base-flow), and the sup graph
    error below rho/4 (J7-graph) puts the whole graph in it. Checked here: the j arithmetic."""
    return the_per_circuit_drift_is_below_one_sixth() and (
        a_segment_with_drift_below_one_sixth_stays_in_the_chart()
    )


# ---------------------------------------------------- the region between a circle and its image


@theorem
def the_region_between_the_circle_and_its_image_lies_in_the_chart():
    """|j - 7/2| <= 431/1884 and |e2| <= 1/100: every j' between j and j + e2 has
    |j' - 7/2| < 431/1884 + 1/100 < 2/5, so the signed region between the graphs is in the chart."""
    h, e2 = unknown("h"), unknown("e2")
    with given(h >= 0, h <= 431 / 1884, e2 >= -1 / 100, e2 <= 1 / 100):
        return show(h + 1 / 100 < 2 / 5)


@theorem
def stokes_gives_the_signed_flux_as_minus_the_period_difference():
    """Let R be the signed region of M between C0 (the graph j = j0) and G(C0) (the graph
    j = j0 + e2), oriented so that boundary R = C0 - G(C0).  alpha_avg|M is a primitive
    of omega_avg|M, so Stokes gives int_R omega_avg = int_C0 alpha_avg-int_G alpha_avg.
    Equal periods therefore give zero signed flux."""
    flux, lower, upper = unknown("flux"), unknown("lower"), unknown("upper")
    with given(flux == lower - upper, lower == upper):
        return show(flux == 0)


@theorem
def the_flux_integrand_identity_for_the_model_alpha_equals_j_dlambda():
    """For alpha = j dlambda and G(l,j) = (l + omega0(j) + e1, j + e2), the pullback integrand
    is e2 + (j0 + e2) e1_l and the signed flux integrand is e2 + e2 e1_l; they differ by
    j0 e1_l = j0 d(e1)/dlambda, whose integral over the circle is zero by periodicity.
    So exactness for j dlambda alone already gives zero flux (the mechanism of J-flux)."""
    e2, e1l, j0 = unknown("e2"), unknown("e1l"), unknown("j0")
    return show((e2 + (j0 + e2) * e1l) - (e2 + e2 * e1l) == j0 * e1l)


@theorem
def a_closed_loop_of_four_pieces_has_zero_period_of_an_exact_form():
    """F0 -> F1 -> F2 -> F3 -> F0: the increments telescope to zero, so int dF = 0 on a
    closed loop.  This is the period step of the exactness Theorem."""
    F0, F1, F2, F3 = (unknown(x) for x in ("F0", "F1", "F2", "F3"))
    return show((F1 - F0) + (F2 - F1) + (F3 - F2) + (F0 - F3) == 0)


@theorem
def a_loop_in_the_domain_suffices_for_the_period_equality():
    """int_{Phi gamma} theta - int_gamma theta = int_gamma (Phi*theta - theta) = int_gamma dF = 0.
    Nothing is assumed about Phi(gamma): the equality is a pullback of forms on the domain of F.
    Hence the circle, not its image, has to lie in U."""
    total, exact_part = unknown("total"), unknown("exact_part")
    with given(total == exact_part, exact_part == 0):
        return show(total == 0)
