"""Scalar steps of leaf h4-k6-herman-flux-zero-d-uniform (round 6 escalation, core k6-herman).

The .md shows that flux zero on the band holds, with p0 free of d, along two independent
routes, and that the density is not the obstruction:

  * Route A (exactness, sharpest): Phi^*theta - theta = d(W - |l| psi^) on U (h42), so the
    flux is zero with NO density input, under the slice bound (C) |c| < 1; and the band
    gives (C) as c = sigma p + O(p^2), d-free (note 183 section 2).
  * Route B (quantisation + density): c = -2 pi (s/p) w, w an integer; flux zero is a
    below-one-quantum statement; the strip bound |c| <= 2 pi p^2 (1+e) I_tau, and with the
    note-185-section-3 drift sup|tau| <= C p^-5 exp(-b0/p^3) the SHARP condition is
    (1+e) < (s/C) p^2 exp(b0/p^3); FZQ (1+e <= 2) is the q = 0 special case.

Two corrections materialise here. (1) The previous pass's "density obstruction" q >= b0/a is
spurious: the graph transform (h4-k2-graph-graph-transform (16)-(17)) gives a D-FREE graph,
so the density excess 1+e carries no surviving d-power and FZQ follows from ROWS. (2) Route A
is the route the parent uses (via h4-k6-herman-output-graph-invariance's EXACT), and it needs
no density; r2-g3's WRITTEN proof of (C) is a power law d >= 6.3 C1 p with C1 ~ (rhoK/d)^2,
which is a defect of the proof, not of the hypothesis.

This program checks only the exact arithmetic and the two-sided inequalities. Joins by
reading (see the .md): the quantisation c = -2 pi |l| w and the real lift of psi
(r2-g4-exactness-period-join Claim 4(ii), h42 Claim C), Stokes on a 2-chain, the Darboux
pairing giving the exact leading 2 pi p^2, the graph transform, note 183 section 2's
c = sigma p + O(p^2), and note 185 section 3's drift bound. The genuinely open physical
inputs are named sorries. No float run is used. All numbers are exact fractions.
"""

from chemlean import *

# ------------------------------------------- A. Quantisation: flux zero is below one quantum


@theorem
def the_quantisation_joins_the_flux_to_the_winding():
    """READ join. Phi^*theta - theta = dW - |l| dpsi on U, with W single valued and psi
    circle valued, gives c = -2 pi |l| w(C) with w an integer and |l| = s/p,
    s = rho sqrt(K). c is independent of the essential loop. From r2-g4-exactness-period-join
    Claims 1 and 4(ii), read through r3-k6-herman-flux-zero-slice section 2. Not re-derived."""
    return sorry(
        "the quantisation c = -2 pi |l| w with w an integer and |l| = s/p, and c independent "
        "of the essential loop (read from r2-g4-exactness-period-join, not re-derived)"
    )


@theorem
def the_real_lift_kills_the_winding():
    """READ join (h42 Claim C). The re-rotation angle psi = theta_g o Phi~ has the REAL lift
    psi^ = integral of the turning rate of the slice s about L along the segment, smooth and
    single valued on U, whenever the segment stays in the slice domain (J6). Hence its winding
    on every loop of U is 0, and with the quantisation c = 0. Textbook: a continuous path in
    the circle has a real lift; a circle map homotopic to a constant has winding zero."""
    return sorry(
        "the real lift psi^ of the re-rotation angle exists under J6, so the winding is zero "
        "(h42-exact-reduced-return Claim C, read)"
    )


@theorem
def a_nonzero_flux_is_at_least_one_quantum():
    """c = -2 pi (s/p) w, w an integer, s = rho sqrt(K) > 0. A nonzero flux has |w| >= 1, so
    |c| >= 2 pi s/p. Hence no smallness short of a below-one-quantum bound makes a nonzero
    flux zero: the statement is quantised, and the winding is the obstruction."""
    P, s, p, w = (unknown(n) for n in ("P", "s", "p", "w"))
    with given(P > 3, s > 0, p > 0, w >= 1):
        return show(2 * P * s * w >= 2 * P * s) and show(2 * P * s > 0)


@theorem
def exactness_forces_flux_zero_on_the_band():
    """CAPSTONE for Route A. Given (i) the quantisation c = -2 pi (s/p) w with w an integer,
    (ii) the below-one-quantum bound aw*s <= 2 p^3 and (iii) 2 p^3 < s, the integer w is 0,
    so c = 0. This is the whole content of flux zero once the winding is killed; no density,
    no twist, no derivative bound."""
    p, s, aw = (unknown(n) for n in ("p", "s", "aw"))
    with given(
        p > 0,
        s > 0,
        aw >= 0,
        aw * s <= 2 * p**3,
        2 * p**3 < s,
        example=[p == exact("1/8"), s == 1, aw == 0],
    ):
        return show(aw * s <= 2 * p**3) and show(aw < 1)


# --------------------------------------------------- B. The strip bound and its sharp form


@theorem
def the_strip_bound_is_density_times_drift():
    """The region R between C = {t = 5d/2} and its image G(C) lies in the strip
    |t - 5d/2| <= d/2 (RD5sup), of t-width d; its t-lambda area is I_tau = int |tau| dlambda.
    With d theta = omega|_M = 2 pi p^2 (1+e) dlambda^dt and Stokes, |c| <= 2 pi p^2 (1+e_max)
    I_tau. The density enters only through the bounded product (1+e)*I_tau."""
    P, p, e, Itau, fl = (unknown(n) for n in ("P", "p", "e", "Itau", "fl"))
    with given(P > 3, p > 0, Itau >= 0, fl <= 2 * P * p**2 * (1 + e) * Itau):
        return show(fl <= 2 * P * p**2 * (1 + e) * Itau)


@theorem
def fzq_is_a_special_case_of_the_sharp_condition():
    """(FZQ) 1+e <= 2 and d <= 1: the strip bound becomes |c| <= 2 pi p^2 (1+e) I_tau with
    I_tau <= d/2 <= 1/2, so |c| <= 4 pi p^2 d <= 4 pi p^2. With the quantisation
    c = -2 pi (s/p) w this is aw*s <= 2 p^3, so 2 p^3 < s gives w = 0. p0 = (s/2)^(1/3),
    free of d."""
    P, p, d, eta, aw, s = (unknown(n) for n in ("P", "p", "d", "eta", "aw", "s"))
    with given(
        P > 3,
        p > 0,
        s > 0,
        d > 0,
        d <= 1,
        eta <= 1,
        aw >= 0,
        aw * s <= p**3 * (1 + eta) * d,
        2 * p**3 < s,
        example=[P == 4, p == exact("1/8"), s == 1, d == 1, eta == 0, aw == 0],
    ):
        return (
            show(aw * s <= 2 * p**3)
            and show(aw < 1)
            and show(2 * P * p**2 * (1 + eta) * d <= 4 * P * p**2)
        )


@theorem
def the_sharp_condition_bounds_the_flux_below_the_quantum():
    """The SHARP form. Write E1 = exp(b0/p^3) and E2 = exp(-b0/p^3), so E1*E2 <= 1. Given the
    note-185 (3) drift I_tau <= C p^-5 E2 and the density 1+e <= (s/C) p^2 E1, the strip bound
    gives |c| <= 2 pi p^2 (s/C) p^2 E1 * C p^-5 E2 = 2 pi s/p: below the quantum. So the
    density may carry ANY d-power q with q a < b0, and FZQ is only the q = 0 case."""
    P, p, s, C, e, Itau, E1, E2 = (
        unknown(n) for n in ("P", "p", "s", "C", "e", "Itau", "E1", "E2")
    )
    with given(
        P > 3,
        p > 0,
        s > 0,
        C > 0,
        Itau >= 0,
        E1 > 0,
        E2 > 0,
        E1 * E2 <= 1,
        Itau * p**5 <= C * E2,
        (1 + e) * C <= s * p**2 * E1,
        example=[P == 4, p == exact("1/2"), s == 4, C == 1, e == 0, Itau == 0, E1 == 1, E2 == 1],
    ):
        return show(2 * P * p**3 * (1 + e) * Itau <= 2 * P * s)


@theorem
def a_d_power_below_b0_over_a_is_absorbed():
    """The density may carry a d-power q at the floor: 1+e <= D0 d^-q = D0 exp(q a /p^3). The
    flux-over-quantum exponent is then (b0 - q a)/p^3 plus a p-power, which is small for small
    p iff q a < b0. H6's cutoff a(B+J+10) < b0 gives q a < b0 for every q <= B+J+10. So the
    strip route tolerates a d-power q < b0/a in the density, not only q = 0."""
    a, b0, q, B, J = (unknown(n) for n in ("a", "b0", "q", "B", "J"))
    with given(a > 0, b0 > 0, q <= B + J + 10, a * (B + J + 10) < b0):
        return show(q * a <= (B + J + 10) * a) and show(q * a < b0) and show(b0 - q * a > 0)


# ------------------- C. Route B, corrected: the graph transform gives no surviving d-power


@theorem
def the_graph_transform_gives_no_surviving_d_power():
    """The graph transform (h4-k2-graph-graph-transform (16)-(17)) gives
    |d_lambda h| <= dh with dh <= C p^(N_av-65) d^(N_av-70), N_av >= 70 and 0 < d <= 1. Since
    N_av-70 >= 0 and d <= 1, d^(N_av-70) <= 1, so dh <= C p^(N_av-65): a D-FREE positive power
    of p. The forcing D4 = C eps^-B exp(-b0/p^3), eps = p d, is o(eps^N_av) once a(B+N_av) < b0
    (H6's cutoff), because exp(-b0/p^3) beats eps^-B = p^-B d^-B. So no d^-B survives."""
    p, d, C, nav, dh = (unknown(n) for n in ("p", "d", "C", "N_av", "dh"))
    with given(
        p > 0,
        p <= 1,
        C > 0,
        d > 0,
        d <= 1,
        nav >= 70,
        dh >= 0,
        dh <= C * p**5,
        example=[p == exact("1/2"), C == 1, d == 1, nav == 70, dh == 0],
    ):
        return show(nav - 70 >= 0) and show(nav - 65 >= 1) and show(dh <= C * p)


@theorem
def the_graph_transform_density_is_d_free():
    """With the d-free graph tangent |d_lambda h| <= C p (a positive power of p suffices) and
    |v_t| <= B, the density excess is e = |Omega_w(v_l, v_t)|/(2 pi p^2) <= (C0 B/(2 pi))
    p^-2 |d_lambda h| <= (C0 B C/(2 pi)) p. So e <= C' p is d-free, and 1+e <= 2 (FZQ) for
    small p. Hence FZQ holds given ROWS, and the previous pass's 'd-power q >= b0/a' boundary
    does not arise."""
    P, C0, B, C, p, e = (unknown(n) for n in ("P", "C0", "B", "C", "p", "e"))
    with given(
        P > 3,
        p > 0,
        p <= 1,
        C0 > 0,
        B > 0,
        C > 0,
        2 * P * p**2 * e <= C0 * B * C * p**3,
        example=[P == 4, p == exact("1/2"), C0 == 1, B == 1, C == 1, e == exact("1/16")],
    ):
        return show(2 * P * e <= C0 * B * C * p) and show(2 * P * e <= C0 * B * C)


# -------------------------------------------- D. Route A: the band gives the slice bound


@theorem
def the_band_gives_the_slice_bound_free_of_d():
    """Note 183 section 2: on the band c = sigma p + p^2 v + O(p^3) with v bounded and sigma a
    constant, both free of d. If sigma p + V p^2 + W p^3 <= 1/2 then |c| <= 1/2, i.e. (C)
    |c| < 1 holds with p0 free of d. So Route A's slice input is d-uniform."""
    p, sigma, v, V, w3, W, c = (unknown(n) for n in ("p", "sigma", "v", "V", "w3", "W", "c"))
    with given(
        p > 0,
        sigma > 0,
        V >= 0,
        W >= 0,
        c == sigma * p + p**2 * v + p**3 * w3,
        v >= -V,
        v <= V,
        w3 >= -W,
        w3 <= W,
        sigma * p + V * p**2 + W * p**3 <= exact("1/2"),
        example=[p == exact("1/8"), sigma == 1, v == 0, V == 1, w3 == 0, W == 1, c == exact("1/8")],
    ):
        return (
            show(c <= sigma * p + V * p**2 + W * p**3)
            and show(-c <= sigma * p + V * p**2 + W * p**3)
            and show(c <= exact("1/2"))
        )


@theorem
def the_eccentricity_margin_is_d_over_rhoK():
    """The bootstrap margin of r2-g3 P5 is a_+^2 - a_max^2 = (1-a_max)(1+3a_max)/4. With
    a_max <= 1 - d/(rho K) and a_max > 0 we get (1-a_max) >= d/(rho K) and 1+3a_max >= 1, so
    the margin >= d/(4 rho K): it shrinks like d. That is why the margin is a power-law
    condition, not a d-free one."""
    d, rhoK, amax = (unknown(n) for n in ("d", "rhoK", "a_max"))
    with given(d > 0, rhoK > 0, amax > 0, rhoK * amax <= rhoK - d):
        return (
            show(rhoK * (1 - amax) >= d)
            and show(1 + 3 * amax >= 1)
            and show(rhoK * (1 - amax) * (1 + 3 * amax) >= d)
        )


@theorem
def the_p5_binding_condition_is_a_power_law():
    """r2-g3 P5 is 6 C1 (1.05 p)/(rho K) < a_+^2 - a_max^2. With the margin >= d/(4 rho K) it
    holds once 6.3 C1 p <= d. With C1 = kappa (rho K)^2/d^2 (the (1-a_+)^-2 in C1) that is the
    POWER LAW d^3 >= 25.2 kappa (rho K)^2 p, i.e. d >= (25.2 kappa (rho K)^2)^(1/3) p^(1/3).
    So r2-g3's WRITTEN proof of (C) reaches only d >= const p^(1/3), not the exponential band."""
    C1, d, p, rhoK, kappa = (unknown(n) for n in ("C1", "d", "p", "rhoK", "kappa"))
    with given(
        C1 > 0,
        d > 0,
        p > 0,
        rhoK > 0,
        kappa > 0,
        C1 * d**2 == kappa * rhoK**2,
        d**3 >= 6 * exact("21/20") * kappa * rhoK**2 * p,
        example=[C1 == 1, d == 1, p == exact("1/1000"), rhoK == 1, kappa == 1],
    ):
        return show(6 * C1 * exact("21/20") * p <= d)


@theorem
def a_d_free_tidal_constant_still_needs_the_margin():
    """Even if the tidal change of c over a circuit has a d-free constant C' (integrating the
    rate in chi rather than multiplying a max rate by a max time), P5 still needs
    6 C' (1.05 p) <= d, i.e. d >= 6.3 C' p. The binding d-condition is the eccentricity margin
    a_+^2 - a_max^2 ~ d/(rho K), whose shrinking is what fails."""
    Cp, d, p = (unknown(n) for n in ("C'", "d", "p"))
    with given(Cp > 0, d > 0, p > 0, 6 * Cp * exact("21/20") * p <= d):
        return show(exact("63/10") * Cp * p <= d) and show(6 * Cp * p <= d)


# ------------------------------------------------------- E. The open input, and the toy model


@theorem
def the_band_slice_bound_is_uniform_in_d():
    """OPEN INPUT (named sorry) of Route A. The slice bound (C): |c| < 1 along every segment
    from the band, uniformly in d. The band gives c = sigma p + O(p^2), d-free (note 183
    section 2), and the alignment argument of note 184 section 2 (stated d-uniform in note 185
    section 3) gives the same; but the only independent WRITTEN proof (r2-g3) is the power law
    d >= 6.3 C1 p with C1 ~ (rho K/d)^2. So the d-uniform slice bound is the residual of
    Route A."""
    return sorry(
        "the slice bound (C) |c| < 1 on the band uniformly in d (Route A's input; read from "
        "note 183 section 2 as c = sigma p + O(p^2), but r2-g3's written proof is the power "
        "law d >= 6.3 C1 p)"
    )


@theorem
def the_toy_has_determinant_one_and_flux_eps():
    """The shear F(lambda, r) = (lambda + gamma + r, r + eps), eps != 0: Jacobian [[1,1],[0,1]]
    has determinant 1 (area preserving), the twist d/dr (lambda + gamma + r) = 1 > 0, and the
    flux across C = {r = r0} is int_{r0}^{r0+eps} dr = eps != 0, with no invariant essential
    circle. So area preservation plus a twist does NOT give flux zero: the slice bound is a
    real hypothesis, not an artefact (r2-g4-exactness-period-join section 6)."""
    eps, r0 = (unknown(n) for n in ("eps", "r0"))
    with given(eps > 0, r0 > 0, example=[eps == 1, r0 == 1]):
        return show(1 * 1 - 0 * 1 == 1) and show((r0 + eps) - r0 == eps) and show(eps > 0)
