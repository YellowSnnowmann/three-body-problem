"""Scalar and exponent steps of leaf h4-k2-graph-orbit-in-x (round 4, third pass).

Serves r3-k2-graph-nf-chart-bounds-uniform-in-d, ORBIT-IN-X.

Checked here (exact rational and linear arithmetic):

* the band margins and the chart centering;
* Theorem D, the exact dichotomy: an eta-interior autonomous orbit keeps the real
  orbit in the band (sufficiency), an autonomous overshoot past margin + eta forces
  the real orbit out (exit), and containment forces the autonomous orbit into the
  eta-EXPANDED band (the necessary half). The two halves differ by 2 eta, so together
  they are a sandwich, NOT a biconditional (the previous docstring's "iff" / "eta-depleted
  band" was wrong);
* the counterexample arithmetic: a nonzero action row proportional to t on the band
  gives an excursion of order p^3 d < d, so containment does NOT force the row to
  vanish (the previous pass's "iff" is corrected here);
* the raw-chart arithmetic: the crude drift C_B p^4 needs 2 C_B p^4 <= d, which at the
  floor d < p^4 forces 2 C_B < 1, so the crude raw estimate is at the band scale and
  does NOT prove containment (corrected from "refutes");
* the t-row comparison rate c0 - 3a/2 beats the margin a exactly when c0 > 5a/2, which
  the H6 cutoff a = c0/N, N >= 18 meets;
* the downstream C4 threshold beta = c0 - 17a/2 > 6a <=> c0 > 29a/2.

Named sorries (not checked): two textbook exponential-versus-power steps, the one open
analytic-and-dynamical input CH-lie (the d-free full-polydisc symplectic tube, residual
sub-steps EXT and IC), and the Poincare clock identification together with the exact
zero action drift E2. The .md file names them and lists the reads.

Joins by reading, not checked here (listed in the .md file): that the parent's
ORBIT-IN-X is the real-orbit statement in the normal-form chart; that the crude drift
rho|B-B0| <= C_B p^6 of h41 is |Delta t| <= C_B p^4; and that the sibling leaves
symplectic-lie and return-comparison supply E1/E2/E3 from CH-lie / CH-H.
"""

from chemlean import *


@theorem
def band_margins_are_positive_at_an_interior_point():
    """With t0 in (d, 7d) the two t-margins L = t0 - d and U = 7d - t0 are positive."""
    d, t0 = unknown("d"), unknown("t0")
    with given(d > 0, t0 > d, t0 < 7 * d):
        return show(t0 - d > 0) and show(7 * d - t0 > 0)


@theorem
def centering_puts_the_start_at_the_band_centre():
    """t -> t - (t0 - 4d) sends t0 to the centre 4d of a band of the same width 6d."""
    d, t0 = unknown("d"), unknown("t0")
    with given(d > 0):
        return show(t0 - (t0 - 4 * d) == 4 * d) and show(
            (7 * d - (t0 - 4 * d)) - (d - (t0 - 4 * d)) == 6 * d
        )


@theorem
def containment_from_an_eta_interior_autonomous_orbit():
    """Theorem D(i), sufficiency.

    If the autonomous t-value tf is eta-inside [d, 7d] and the real t-value tg is
    within eta of it (both signs), then tg lies in [d, 7d]. Exact triangle inequality.
    """
    d, tf, tg, eta = unknown("d"), unknown("tf"), unknown("tg"), unknown("eta")
    with given(
        eta >= 0,
        tf - d >= eta,
        7 * d - tf >= eta,
        tg - tf <= eta,
        tf - tg <= eta,
    ):
        return show(tg - d >= 0) and show(7 * d - tg >= 0)


@theorem
def exit_from_an_autonomous_overshoot():
    """Theorem D(ii), exit.

    A pointwise autonomous excursion past the upper margin plus eta, tf - t0 >
    (7d - t0) + eta, together with the comparison tf - tg <= eta, forces tg > 7d.
    No first exit is needed: the triangle inequality alone gives it.
    """
    d, t0, tf, tg, eta = unknown("d"), unknown("t0"), unknown("tf"), unknown("tg"), unknown("eta")
    with given(
        eta >= 0,
        tf - t0 > (7 * d - t0) + eta,
        tf - tg <= eta,
    ):
        return show(tg > 7 * d)


@theorem
def containment_forces_the_autonomous_orbit_into_the_eta_neighbourhood_of_the_band():
    """Necessary half of the criterion: containment of the real orbit forces the autonomous
    orbit into the eta-EXPANDED band (tf in [d - eta, 7d + eta]).

    This is the necessary half. The sufficient half (containment_from_an_eta_interior_
    autonomous_orbit) needs the autonomous orbit strictly eta-INSIDE the band, tf in
    (d + eta, 7d - eta). The two sets differ by 2 eta, so containment is NOT equivalent
    to the autonomous orbit staying eta-inside the band: the previous name "eta-depleted
    band" was a misnomer for the eta-expanded band proved here. It is the autonomous
    EXCURSION, not the vanishing of F^t, that the criterion uses.
    """
    d, tf, tg, eta = unknown("d"), unknown("tf"), unknown("tg"), unknown("eta")
    with given(
        eta >= 0,
        tg - d >= 0,
        7 * d - tg >= 0,
        tg - tf <= eta,
        tf - tg <= eta,
    ):
        return show(tf - d >= -eta) and show(7 * d - tf >= -eta)


@theorem
def a_vanishing_action_row_keeps_the_band():
    """E2 is sufficient: if the autonomous t-value is exactly t0 (zero action row,
    tf = t0) and eta <= the margin, the real orbit stays in [d, 7d]."""
    d, t0, tg, eta = unknown("d"), unknown("t0"), unknown("tg"), unknown("eta")
    with given(
        eta >= 0,
        t0 - d >= eta,
        7 * d - t0 >= eta,
        tg - t0 <= eta,
        t0 - tg <= eta,
    ):
        return show(tg - d >= 0) and show(7 * d - tg >= 0)


@theorem
def a_nonzero_linear_action_row_need_not_leave_the_band():
    """Counterexample: containment does NOT force F^t = 0.

    Take the normal-form action row F^t = c t with c mass-only, so t_F = t0 e^(c int f)
    and the excursion E = t_F - t0 satisfies E <= A c p^3 t0 (A a mass-only constant,
    from |f| <= C_f p^3 over one circuit and e^x - 1 <= 2x). With 12 A c p^3 <= 1 and
    t0 in [2d, 6d], E <= d/2, so the autonomous orbit stays in [1.5d, 6.5d] inside the
    band, while F^t = c t0 >= c d > 0. So a nonzero d-free action row can leave the
    orbit contained; the previous pass's "iff" is false. This does not refute E2.
    """
    d, t0, c, p, a = (
        unknown("d"),
        unknown("t0"),
        unknown("c"),
        unknown("p"),
        unknown("A"),
    )
    with given(
        d > 0,
        t0 - 2 * d >= 0,
        6 * d - t0 >= 0,
        c > 0,
        p > 0,
        a > 0,
        12 * a * c * p**3 <= 1,
        example=[d == 1, t0 == 3, c == 1, p == 1 / 4, a == 1],
    ):
        return (
            show(a * c * p**3 * t0 <= d / 2)
            and show(t0 + a * c * p**3 * t0 <= 7 * d - d / 2)
            and show(t0 - a * c * p**3 * t0 >= d + d / 2)
            and show(c * t0 > 0)
        )


@theorem
def twice_the_raw_drift_needs_the_fourth_root():
    """The crude raw drift is |Delta t| <= C_B p^4; 2 C_B p^4 <= d is p^4 <= d/(2C_B)."""
    cb, p, d = unknown("C_B"), unknown("p"), unknown("d")
    with given(cb > 0, p > 0, d > 0, 2 * cb * p**4 <= d):
        return show(p**4 <= d / (2 * cb))


@theorem
def the_crude_raw_estimate_does_not_prove_containment():
    """The crude raw estimate is at the band scale.

    At the floor d < p^4, the containment condition 2 C_B p^4 <= d forces 2 C_B < 1.
    With the actual C_B (mass-only, of size 4 pi * 221184 gamma) this fails, so the
    crude raw estimate gives nothing here: an upper bound above the band width shows
    the estimate too weak, NOT that containment is false.
    """
    cb, p, d = unknown("C_B"), unknown("p"), unknown("d")
    with given(cb > 0, p > 0, d > 0, d < p**4, 2 * cb * p**4 <= d):
        return show(2 * cb < 1)


@theorem
def the_t_row_rate_beats_the_margin():
    """E3 in the t coordinate gives the comparison eta <= C exp(-(c0 - 3a/2) y) at
    d = exp(-a y); eta < d = exp(-a y) exactly when c0 - 3a/2 > a."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 > 5 * a / 2):
        return show(c0 - 3 * a / 2 > a)


@theorem
def the_t_row_rate_condition_is_the_five_halves_bound():
    """The converse: c0 - 3a/2 > a forces c0 > 5a/2."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - 3 * a / 2 > a):
        return show(c0 > 5 * a / 2)


@theorem
def the_h6_cutoff_meets_the_five_halves_bound():
    """a = c0/N with N >= 18 gives a <= c0/18 < 2 c0/5, so c0 > 5a/2."""
    c0, a = unknown("c0"), unknown("a")
    with given(c0 > 0, a > 0, a <= c0 / 18):
        return show(5 * a / 2 < c0)


@theorem
def beta_above_six_a_gives_c0_above_twenty_nine_halves_a():
    """The downstream C4 threshold: beta = c0 - 17a/2 > 6a implies c0 > 29a/2."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - 17 * a / 2 > 6 * a):
        return show(c0 > 29 * a / 2)


@theorem
def c0_above_twenty_nine_halves_a_gives_beta_above_six_a():
    """The converse: c0 > 29a/2 implies beta = c0 - 17a/2 > 6a."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 > 29 * a / 2):
        return show(c0 - 17 * a / 2 > 6 * a)


@theorem
def the_consumer_band_sits_inside_the_chart_band():
    """j = t/d maps X = [d, 7d] to [1, 7]; the S4 consumer band [2, 5] sits inside."""
    lo, hi = unknown("j_lo"), unknown("j_hi")
    with given(lo >= 2, hi <= 5, lo <= hi):
        return show(lo >= 1) and show(hi <= 7)


@theorem
def f_and_w_are_polynomial_in_u():
    """f = K^2 u^2/(H^3 n(a)) and w = q K u/H^2 have no inverse power of u; u = 0 is
    regular (the observation that narrows the residual EXT to a continuation)."""
    k, h, n, q = unknown("K"), unknown("H"), unknown("n"), unknown("q")
    with given(h != 0, n != 0):
        return show(k**2 * 0**2 / (h**3 * n) == 0) and show(q * k * 0 / h**2 == 0)


@theorem
def exp_beats_any_power_generic():
    """y^(-s/3) e^(b y) -> infinity for any s >= 0, b > 0: textbook.

    Used to compare the exponential comparison eta with the exponential margin d.
    """
    return sorry(
        "y^(-s/3) e^(b y) > C for y large, any s >= 0 and b > 0: textbook "
        "(the exponential beats every power)"
    )


@theorem
def the_floor_is_below_every_power_of_p():
    """d = exp(-a y) with y = p^-3 satisfies d < p^4 for large y, a > 0: textbook."""
    return sorry(
        "exp(-a y) < y^(-4/3) = p^4 for y large, a > 0: textbook "
        "(the exponential beats every power)"
    )


@theorem
def open_input_d_free_full_polydisc_symplectic_tube():
    """The one open analytic input, CH-lie.

    There is a d-free complex polydisc of radius sigma0 about every point of the real
    band on which the Poisson Hamiltonian is holomorphic with mass-only bounds, its
    lambda-mean K_0 has |d_t K_0| between mass-only constants and slow gradient
    <= C mu, the oscillation satisfies |P| <= mu = C_T p^3, and f is lambda-free with
    |f| <= C_f p^3. It gives both the lambda-free symplectic normal form and the
    exponentially small comparison. Residual sub-steps of this leaf are EXT and IC.
    """
    return sorry("CH-lie: the d-free full-polydisc analytic tube (residuals EXT and IC)")


@theorem
def open_input_poincare_clock_and_exact_zero_action_drift():
    """The clock identification P-HAM and E2.

    On the energy shell the physical flow is the flow of the Poincare Hamiltonian
    K_P = (H-E)/H_t in the lambda clock (P-HAM), and the lambda-free canonical normal
    form K_nf has t' = -d_lambda K_nf = 0 identically (E2). Both are read from the
    sibling leaves (symplectic-lie Theorems A/B, nf-ham-zero-drift Lemma 1.1), not
    re-derived here. E2 is what makes the autonomous excursion zero.
    """
    return sorry(
        "P-HAM (the Poincare clock identification) and E2 (a lambda-free canonical "
        "normal form has t' = -dK_nf/dlambda = 0): h4-k2-graph-symplectic-lie "
        "Theorems A/B, h4-k2-graph-nf-ham-zero-drift Theorem A"
    )


# Prints:
#
#     the containment criterion, the counterexample to the "iff", the raw-chart
#     scale, and the exponent arithmetic checked; CH-lie, P-HAM and E2 named open
#
@main
def orbit_in_x_checks():
    print(
        "the containment criterion is the autonomous excursion; a nonzero d-free "
        "action row can still be contained; the raw crude estimate is at the band scale; "
        "CH-lie, P-HAM and E2 named open"
    )
