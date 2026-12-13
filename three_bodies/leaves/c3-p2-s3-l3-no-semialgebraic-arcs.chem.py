"""Leaf c3-p2-s3-l3-no-semialgebraic-arcs: exact algebra and named sorries.

Checked here (identities only):
  - rotation orbits are algebraic arcs (rational parametrisation of the circle), so the lemma is
    false before the quotient by rotations;
  - the scaling x -> mu^2 x, v -> v / mu rescales the energy by 1 / mu^2 and is an algebraic arc in mu,
    so the lemma is false before the quotient by scaling;
  - the algebra of the orbit-direction argument (Theorem O): a second derivative bounded away from
    zero makes a bounded coordinate impossible (completing the square);
  - the two-body parabola is a rational curve in phase space with zero energy, so Theorem O needs the
    bound inner pair: without it the orbit-direction claim is false;
  - the Kepler (leading) part of the critical speed restricted to an algebraic arc to infinity is
    algebraic, so no finite truncation of the ladder can witness non-algebraicity (Prop. F);
  - the coordinate y = 1/|Y|^2 is rational at rational starts, and it compactifies the large-S cone.
Joins by reading (no program checks them; the .md file lists them): Theorem O (J1 to J4),
Theorem I (I1 to I3), r1 parts (a) to (c), S1-l1 statement (d) and its sorries NF_N, CHART,
S1-l5 Prop. 1 (model), o-minimal cell decomposition and Pila-Wilkie (quoted).
Not shown (named sorries below): AN, TRANSPORT, TRANSVERSE_CONE, DIV, DEF_INF.  No float run.
"""

from chemlean import *


@theorem
def a_rotation_orbit_is_an_algebraic_arc():
    """Rational parametrisation c = (1 - s^2)/(1 + s^2), d = 2 s/(1 + s^2) of the unit circle:
    c^2 + d^2 = 1 for every s.  So x -> (c x1 - d x2, d x1 + c x2) is a semialgebraic arc in s."""
    s = unknown("s")
    with given(1 + s**2 > 0):
        c = (1 - s**2) / (1 + s**2)
        d = 2 * s / (1 + s**2)
        return show(c**2 + d**2 == 1)


@theorem
def the_scaling_orbit_rescales_the_energy_by_one_over_mu_squared():
    """Positions x -> mu^2 x, velocities v -> v/mu.  Kinetic: (v/mu)^2/2 = (v^2/2)/mu^2.
    Potential: G m/(mu^2 r) = (G m / r)/mu^2.  Both scale by 1/mu^2, so E -> E/mu^2 and the family
    in mu is an algebraic arc along which E is not constant.  Fix E to remove it."""
    mu, v, k, r = (unknown(n) for n in ("mu", "v", "k", "r"))
    with given(mu > 0, r > 0):
        kin = (v / mu) ** 2 / 2
        pot = k / (mu**2 * r)
        return show(kin - pot == (v**2 / 2 - k / r) / mu**2)


@theorem
def a_second_derivative_bounded_away_from_zero_makes_a_bounded_coordinate_impossible():
    """If q'' >= a > 0 for t >= T then q(T + tau) >= q0 + b tau + a tau^2/2 with b = q'(T).
    a tau^2/2 + b tau + q0 - M = (a/2)(tau + b/a)^2 - b^2/(2a) + q0 - M, which exceeds 0 once
    (tau + b/a)^2 > (b^2/a + 2 (M - q0))/a.  So q is unbounded."""
    a, b, q0, m, tau = (unknown(n) for n in ("a", "b", "q0", "M", "tau"))
    with given(a > 0):
        lhs = a * tau**2 / 2 + b * tau + q0 - m
        rhs = (a / 2) * (tau + b / a) ** 2 - b**2 / (2 * a) + q0 - m
        return show(lhs == rhs)


@theorem
def the_two_body_parabola_is_a_rational_phase_curve_of_zero_energy():
    """Kepler parabola with parameter p and constant K, D = tan(f/2):
    x = p (1 - D^2)/2, y = p D, r = p (1 + D^2)/2, dt/dD = c (1 + D^2) with c^2 = p^3/(4K).
    Velocity (dx/dD, dy/dD) / (dt/dD) = (-p D, p) / (c (1 + D^2)).  Its square is
    p^2 / (c^2 (1 + D^2)) = 4K / (p (1 + D^2)) = 2K / r.  So the energy |v|^2/2 - K/r is 0 and,
    since only c^2 enters |v|^2 and the velocity is (rational in D)/c, the phase curve is algebraic.
    This is why Theorem O needs the bound inner pair."""
    p, k, dd = (unknown(n) for n in ("p", "K", "D"))
    with given(p > 0, k > 0):
        c2 = p**3 / (4 * k)
        r = p * (1 + dd**2) / 2
        x = p * (1 - dd**2) / 2
        y = p * dd
        v2 = (p**2 * dd**2 + p**2) / (c2 * (1 + dd**2) ** 2)
        return show(x**2 + y**2 == r**2) and show(v2 / 2 - k / r == 0)


@theorem
def the_kepler_part_of_the_critical_speed_is_algebraic_along_an_algebraic_arc():
    """Prop. F, leading order.  v*^2 = 2K/S - h^2/S^2 + F*(d, S).  On the arc S = 1/s, h = h0 + h1 s
    (any polynomial would do) the Kepler part is the polynomial 2K s - (h0 + h1 s)^2 s^2.  The same
    holds for every finite truncation of the ladder of S1-l1, whose coefficients d_k are algebraic
    in the start data (S1-l1 (d), read).  So no finite order can show that v* is not algebraic."""
    s, k, h0, h1 = (unknown(n) for n in ("s", "K", "h0", "h1"))
    with given(s > 0):
        big_s = 1 / s
        h = h0 + h1 * s
        kepler = 2 * k / big_s - h**2 / big_s**2
        return show(kepler == 2 * k * s - h0**2 * s**2 - 2 * h0 * h1 * s**3 - h1**2 * s**4)


@theorem
def the_coordinate_one_over_R_squared_is_rational_at_rational_starts():
    """y = 1 / (Y1^2 + Y2^2) is a rational function of the start, so a rational start of height H
    has y of height at most a fixed power of H.  y -> 0 is R -> infinity.  So y compactifies the
    cone R >= S0 to the box 0 <= y <= 1/S0^2, and the McGehee x = R^(-1/2) is y^(1/4) (Puiseux)."""
    y1, y2 = unknown("Y1"), unknown("Y2")
    with given(y1**2 + y2**2 > 0):
        y = 1 / (y1**2 + y2**2)
        return show(y * (y1**2 + y2**2) == 1)


@theorem
def the_restriction_of_v_star_to_an_algebraic_curve_is_a_real_analytic_function_AN():
    """AN of p2-equality-is-stable-manifold.md, treated by c3-p2-s3-l1 (proved-conditional there,
    on BFM and H16).  Here it stays a named sorry: this leaf does not re-prove it."""
    return sorry("AN: v* is real analytic up to the boundary of a compact box at finite S")


@theorem
def the_section_statement_gives_the_start_statement_TRANSPORT():
    """Outside the cone R >= S0, a start reaches the section only after a flow that is not
    semialgebraic.  Pila-Wilkie for rational starts needs the start-space statement, on boxes of
    bounded passage time, with no uniform exponent over their countable union."""
    return sorry("TRANSPORT: algebraic part of Sigma_0 in start coordinates, on a compact box of bounded passage time")


@theorem
def no_semialgebraic_arc_of_sigma_with_bounded_R_transverse_to_the_flow_TRANSVERSE_CONE():
    """TRANSVERSE restricted to arcs on which R stays bounded (S0 <= R <= S1).  In the cone the
    start is its own section point, so no TRANSPORT is needed.  Orbit-direction arcs are excluded
    by Theorem O.  The rest is open: no tool known to me gives it."""
    return sorry("TRANSVERSE_CONE: no semialgebraic arc of Sigma_0,red with bounded R, not tangent to the flow")


@theorem
def the_ladder_series_is_not_algebraic_along_any_algebraic_germ_at_infinity_DIV():
    """DIV.  For every semialgebraic germ (d(s), S(s)) with S(s) -> infinity and d(s) in the
    interior of the compact family (ecc > 0 chart), the formal series sum_k d_k(d(s)) S(s)^(-k/2),
    re-expanded in s, is not the Puiseux expansion of a semialgebraic function of s.
    By Theorem I of the .md file, DIV excludes every semialgebraic arc of Sigma_cone that reaches
    R = infinity.  Evidence only: S1-l5 section 5 (model, factorial growth)."""
    return sorry("DIV: the ladder series of S1-l1 is not algebraic along any algebraic germ at infinity")


@theorem
def sigma_in_the_compactified_cone_is_o_minimal_DEF_INF():
    """DEF_INF.  Sigma_cone (escape on the current leg), in coordinates (y = 1/R^2, rotation invariants), is definable in
    an o-minimal structure, for instance by multisummability of v* in R^(-1/2) uniformly in d
    (van den Dries and Speissegger 2000, abstract read, theorem not read).  Needs (BS) of S1-l5 in
    the nonlinear problem.  Analytic at y = 0 it is not: the ladder diverges (expected)."""
    return sorry("DEF_INF: Sigma_cone on the compactified cone is definable in an o-minimal expansion of the reals")
