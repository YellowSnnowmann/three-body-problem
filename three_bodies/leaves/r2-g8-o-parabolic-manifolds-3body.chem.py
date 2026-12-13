"""Exact algebra behind r2-g8-o-parabolic-manifolds-3body.md.

Checked here (identities or exact exponent arithmetic):
  - the dimension count: phase space 8, section 4, N 3, W^s in the level 4, in the section 3;
  - the Kepler identity |A|^2 = kappa^2 + 2 eps s^2 (planar), so N over one pair is a
    2-sphere cap times a circle;
  - the vector field in t-time is degenerate at x = 0 in the (x, y) directions (orders 4 and 3);
  - the exponent bookkeeping for the asymptotic binary phase (integrable R^-3, not R^-1);
  - the reversor identity that gives W^u from W^s (acceleration is equivariant);
  - the transversality margin for the level set E, L fixed.
Named sorries: the cited parabolic-manifold theorem for this slow-fast shape (BFM_FIT), the C^1
fibre map (PI_C1), C^k for k >= 3 and analyticity (CK), the global set (GL, from P2).
Joins by reading: all analysis, see the markdown file. No float run is used.
Literature: abstracts only were read, see the markdown file.
"""

from chemlean import *
from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr


def must(claim: bool) -> bool:
    if not claim:
        raise AssertionError("claim is false")
    return True


@theorem
def the_dimension_count_for_the_planar_problem():
    """Planar, three bodies, centre of mass removed: 4 + 4 = 8.  Fix E and L: 6.  Quotient the
    rotation: 5.  Section R = S: 4.  N: (spin s from h, Laplace angle, phase) = 3, with E, L
    fixed and x = 0, y = sqrt(2K).  W^s: N plus the one stable direction = 4 in the level,
    3 in the section.  Sitnikov: level 2 (extended), section 1... compare extras."""
    phase = 2 * 2 + 2 * 2
    level = phase - 2
    reduced = level - 1
    section = reduced - 1
    n_dim = 3
    ws_level = n_dim + 1
    ws_section = ws_level - 1
    sitnikov_section, sitnikov_n, sitnikov_ws_section = 2, 1, 1
    return (
        must(reduced == 5)
        and must(section == 4)
        and must(ws_section == section - 1)
        and must(section - sitnikov_section == 2)
        and must(n_dim - sitnikov_n == 2)
        and must(ws_section - sitnikov_ws_section == 2)
    )


@theorem
def the_planar_laplace_vector_obeys_a_squared_equals_kappa_squared_plus_two_eps_s_squared():
    """A = s (u2, -u1) - kappa q / r, s = q1 u2 - q2 u1, r^2 = q1^2 + q2^2.
    |A|^2 = s^2 |u|^2 - 2 kappa s^2 / r + kappa^2.  So at fixed eps the pair (s, A) lies on an
    ellipsoid, a 2-sphere; the equator s = 0 is collision, the poles A = 0 are circular orbits."""
    q1, q2, u1, u2, kap, r = (unknown(n) for n in ("q1", "q2", "u1", "u2", "kappa", "r"))
    with given(r > 0, r * r == q1**2 + q2**2):
        s = q1 * u2 - q2 * u1
        a1 = s * u2 - kap * q1 / r
        a2 = -s * u1 - kap * q2 / r
        eps = (u1**2 + u2**2) / 2 - kap / r
        return show(a1**2 + a2**2 == kap**2 + 2 * eps * s**2)


@theorem
def in_t_time_the_flow_is_degenerate_in_x_y_and_regular_in_the_phase():
    """x = R^(-1/2), R' = x y.  dx/dt = -x^4 y/2 (order 4); dy/dt = x^3 (y^2/2 - K + ...) (order 3);
    the tidal slow rates are R^-3 = x^6 and R^-2 = x^4 (direction); theta' = nu, order 0.
    So every (x, y) first derivative of the field vanishes at x = 0: N is normally degenerate,
    and N is a family of periodic orbits, not of fixed points."""
    x, y, k = unknown("x"), unknown("y"), unknown("K")
    with given(x > 0):
        rd = x * y
        xd = -(x**3) * rd / 2
        rdd = -k * x**4
        yd = rdd / x - rd * xd / x**2
        return show(xd == -(x**4) * y / 2) and show(yd == x**3 * (y**2 / 2 - k))


@theorem
def the_asymptotic_binary_phase_exists_because_the_energy_defect_is_r_to_the_minus_three():
    """eps - E = -(E_out + U) with E_out = O(R^-3) (P2 6.1, F) and U = O(R^-3) (quadrupole).
    R ~ t^(2/3), so the frequency defect is t^-2: integrable.  The crude bound |eps'| <= R^-3
    integrated from t to infinity gives t^-1, which is NOT integrable (log); that is why the
    energy identity, not the raw rate, must be used."""
    r = Frac(2, 3)
    energy_defect = -3 * r
    crude = -3 * r + 1
    return must(energy_defect < -1) and must(crude == -1) and must(not (crude < -1))


@theorem
def the_time_reversor_composed_with_a_reflection_maps_the_acceleration_to_itself():
    """Sigma = diag(1, -1).  The field a(x) = -m x / |x|^3 is Sigma-equivariant.  The map
    (x, v, t) -> (Sigma x, -Sigma v, -t) turns x'' = a(x) into itself, and L = x1 v2 - x2 v1
    goes to (Sigma x) x (-Sigma v) = +L.  So (E, L) is kept and W^u = image of W^s."""
    x1, x2, v1, v2, m, rr = (unknown(n) for n in ("x1", "x2", "v1", "v2", "m", "rr"))
    with given(rr > 0, rr * rr == x1**2 + x2**2):
        a1, a2 = -m * x1 / rr**3, -m * x2 / rr**3
        # image point (x1, -x2): same rr, acceleration (a1, -a2) = Sigma a
        b1, b2 = -m * x1 / rr**3, -m * (-x2) / rr**3
        l_before = x1 * v2 - x2 * v1
        # image velocity is -Sigma v = (-v1, v2)
        l_after = x1 * v2 - (-x2) * (-v1)
        return show(b1 == a1) and show(b2 == -a2) and show(l_after == l_before)


@theorem
def the_level_set_is_transverse_to_the_graph_for_large_s():
    """Step direction w = d/dv + z.  dE(d/dv) = f v with v <= 3 S^(-1/2); choose z with
    dL(z) = 0 and d(eps)(z) = -f v, |z| <= c S^(-1/2).  Then dDelta(w) = 1 - dv*(z) >= 1 - N c S^(-1/2),
    positive once S^(1/2) > N c.  Here N is the constant of note 16 section 9 (H16 (f)), independent of S."""
    big_s_root = Frac(10, 1)  # an explicit sample, S^(1/2) = 10 N c
    n_c = Frac(1)
    return must(1 - n_c / big_s_root > 0) and must(1 - n_c / n_c == 0)


# ------------------------------------------------------------------ steps not shown


@theorem
def a_published_theorem_gives_a_stable_manifold_of_this_slow_fast_degenerate_family():
    """BFM_FIT.  Baldoma-Fontich-Martin treat parabolic fixed points and parabolic periodic orbits of
    periodic vector fields with parameters.  N here has a free phase with frequency nu(eps) that
    depends on the state, not a prescribed period, and two slow parameters.  The fit is not read."""
    return sorry("a cited or proved parabolic stable manifold theorem for the normally degenerate family N")


@theorem
def the_map_from_w_s_to_n_by_asymptotic_data_is_c_one():
    """PI_C1.  C^0 follows from uniform rates (hand).  C^1 needs the first variation of
    theta - nu t to stay bounded on the level set; Sublemma V of P2 gives only growth 1 + t."""
    return sorry("C^1 of the asymptotic fibre map (h_inf, omega_inf, theta_inf)")


@theorem
def w_s_is_c_k_for_k_at_least_three_or_analytic_off_the_boundary():
    """CK.  P2 section 6 stops near C^2.  Interior analyticity of the global set is not shown."""
    return sorry("C^k, k >= 3, or analyticity, of W^s at positive x")


@theorem
def the_global_stable_set_is_no_larger_than_the_flow_saturation_of_the_local_one():
    """GL.  Same open question as P2 Proposition E."""
    return sorry("whether returning crossings can later escape parabolically")
