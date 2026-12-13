"""Lemma b4-t-termination-parabolic-witness: the parabolic-witness questions of node T3.

Serves node T (T3), the P-branch coverage question of LEAF_B.md, and the hard core c4-t3.
Kind: new-math.  Second pass; it supersedes the first pass of this file.

What changed from the first pass.  The first pass left S-J1 (the radial acceleration
bound R'' <= -M/(4 R^2) on the floored region) as the named sorry
`the_tidal_and_spin_bounds_give_the_radial_bound`.  This pass proves it: the two
"tidal and spin estimates" it named are not independent analytic inputs, they are the
triangle inequality and the conservation of angular momentum, and the whole chain is
exact rational algebra.  Part A below is the proof.  The other seven sub-questions
(Q_P, Q_T, S-N16, S-FAM, S-M, the barrier form Q, and Q1/Q2) are unchanged and stay
open; the markdown states each precisely and does not repeat the first pass's
arguments for them.

What is checked here (no sorry, exact rationals):

  A. S-J1, proved: the exact outer relative acceleration, the Jacobi split of the
     angular momentum, the pair-spin bound |L_pair| <= a sqrt(2 mu_r K), the geometric
     pull bound, the centrifugal bound, and the combination R'' <= -M/(4 R^2).
  B. The escape-corridor derivative and the finite fall-back time (the S-J1 substrate).
  C. The barrier-form algebra: the Darboux / Lie-chain device, the polynomial first
     integral whose Lie chain stops at k = 0, and the saddle of the parabolic blow-up.
  D. The lifted Sitnikov model at e = 0: the first integral l = v^2 - 2 s, the distance
     Darboux polynomial, the parabolic set as the Fermat quartic, and a rational search.

Joins by reading are in the markdown.  No float is used; every number is an exact
rational.  Nothing here proves a three-body dynamical fact beyond S-J1; those are the
named sorries at the end.
"""

import math
from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------------------
# A. S-J1: the radial acceleration bound R'' <= -M/(4 R^2), PROVED.
#    Jacobi coordinates: pair (1,2) with CM C, relative r = q1 - q2, outer
#    Q = q3 - C, R = |Q|; u_i = q_i - C so |u_i| <= r <= a; M = m1+m2+m3.
# ---------------------------------------------------------------------------


@theorem
def the_angular_momentum_splits_into_pair_and_outer_parts():
    """CM frame, pair (1,2) and body 3.  With q1 = -(m3/M) Q + (m2/(m1+m2)) r,
    q2 = -(m3/M) Q - (m1/(m1+m2)) r, q3 = ((m1+m2)/M) Q (and the same for the
    velocities), the z-component of the angular momentum is L_z = L_pair,z + L_rel,z,
    where L_pair = mu_r (r x r'), L_rel = mu_Q (Q x Q'), mu_r = m1 m2/(m1+m2) and
    mu_Q = m3 (m1+m2)/M.  The other two components are the same computation cyclically."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        rx, ry = unknown("rx"), unknown("ry")
        qx, qy = unknown("qx"), unknown("qy")
        drx, dry = unknown("drx"), unknown("dry")
        dqx, dqy = unknown("dqx"), unknown("dqy")
        x1 = -(m3 / M) * qx + (m2 / (m1 + m2)) * rx
        y1 = -(m3 / M) * qy + (m2 / (m1 + m2)) * ry
        x2 = -(m3 / M) * qx - (m1 / (m1 + m2)) * rx
        y2 = -(m3 / M) * qy - (m1 / (m1 + m2)) * ry
        x3 = ((m1 + m2) / M) * qx
        y3 = ((m1 + m2) / M) * qy
        dx1 = -(m3 / M) * dqx + (m2 / (m1 + m2)) * drx
        dy1 = -(m3 / M) * dqy + (m2 / (m1 + m2)) * dry
        dx2 = -(m3 / M) * dqx - (m1 / (m1 + m2)) * drx
        dy2 = -(m3 / M) * dqy - (m1 / (m1 + m2)) * dry
        dx3 = ((m1 + m2) / M) * dqx
        dy3 = ((m1 + m2) / M) * dqy
        lz = m1 * (x1 * dy1 - y1 * dx1) + m2 * (x2 * dy2 - y2 * dx2) + m3 * (x3 * dy3 - y3 * dx3)
        l_pair = (m1 * m2 / (m1 + m2)) * (rx * dry - ry * drx)
        l_rel = (m3 * (m1 + m2) / M) * (qx * dqy - qy * dqx)
        return show(lz == l_pair + l_rel)


@theorem
def the_outer_relative_acceleration_is_the_weighted_pair_pull():
    """Newton's equations give the outer relative acceleration
    Q'' = q3'' - C'' = -(M/(m1+m2)) (m1 a1 + m2 a2), where a_i = (q3 - q_i)/|q3 - q_i|^3
    are the inverse-cube mutual directions (free vectors here).  Since q3 - q_i = Q - u_i,
    this is the weighted sum of the two pulls.  Shown on the x-component; the other two
    are identical."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        a1, a2, b1 = unknown("a1"), unknown("a2"), unknown("b1")
        q1pp = -m2 * b1 + m3 * a1
        q2pp = m1 * b1 + m3 * a2
        q3pp = -m1 * a1 - m2 * a2
        cpp = (m1 * q1pp + m2 * q2pp) / (m1 + m2)
        qpp = q3pp - cpp
        return show(qpp == -(M / (m1 + m2)) * (m1 * a1 + m2 * a2))


@theorem
def the_kinetic_energy_splits_into_pair_and_outer_parts():
    """With the same Jacobi coordinate relations, the kinetic energy in the CM frame is
    KE = (1/2) mu_r |r'|^2 + (1/2) mu_Q |Q'|^2, a sum of two squares.  So each single
    term is at most KE, which is what bounds the pair spin.  Shown on the plane; the
    third direction is the same computation."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2 + m3
        drx, dry = unknown("drx"), unknown("dry")
        dqx, dqy = unknown("dqx"), unknown("dqy")
        dx1 = -(m3 / M) * dqx + (m2 / (m1 + m2)) * drx
        dy1 = -(m3 / M) * dqy + (m2 / (m1 + m2)) * dry
        dx2 = -(m3 / M) * dqx - (m1 / (m1 + m2)) * drx
        dy2 = -(m3 / M) * dqy - (m1 / (m1 + m2)) * dry
        dx3 = ((m1 + m2) / M) * dqx
        dy3 = ((m1 + m2) / M) * dqy
        ke = m1 * (dx1**2 + dy1**2) + m2 * (dx2**2 + dy2**2) + m3 * (dx3**2 + dy3**2)
        pair = (m1 * m2 / (m1 + m2)) * (drx**2 + dry**2)
        outer = (m3 * (m1 + m2) / M) * (dqx**2 + dqy**2)
        return show(ke == pair + outer)


@theorem
def a_pull_term_exceeds_R_times_R_minus_a_over_R_plus_a_cubed():
    """A single pull term.  With P = (Q-u).Q >= R(R-a) > 0 (because |u| <= a and
    |Q| = R) and 0 < |Q-u| <= R+a (triangle inequality), one has
    P/|Q-u|^3 >= R(R-a)/(R+a)^3."""
    R, a, P, Bc = unknown("R"), unknown("a"), unknown("P"), unknown("Bc")
    with given(R > 0, a > 0, R * (R - a) <= P, P > 0, Bc <= R + a, Bc > 0):
        return show(P / Bc**3 >= R * (R - a) / (R + a) ** 3)


@theorem
def the_outer_pull_is_at_most_minus_M_times_R_minus_a_over_R_plus_a_cubed():
    """Combining the two pull terms: with X_i >= R(R-a)/(R+a)^3,
    geo = (Q.Q'')/R = -(M/(m1+m2)) (m1 X1 + m2 X2)/R satisfies
    geo*(R+a)^3 <= -M (R-a), i.e. geo <= -M (R-a)/(R+a)^3.  This is the geometric
    (tidal) part of R''."""
    M, R, a, m1, m2, X1, X2 = (
        unknown("M"),
        unknown("R"),
        unknown("a"),
        unknown("m1"),
        unknown("m2"),
        unknown("X1"),
        unknown("X2"),
    )
    with given(
        M > 0,
        R > 0,
        a > 0,
        m1 > 0,
        m2 > 0,
        X1 * (R + a) ** 3 >= R * (R - a),
        X2 * (R + a) ** 3 >= R * (R - a),
    ):
        geo = -(M / (m1 + m2)) * (m1 * X1 + m2 * X2) / R
        return show(geo * (R + a) ** 3 <= -M * (R - a))


@theorem
def the_pull_of_the_pair_is_at_least_038_over_R_squared():
    """For R >= 4a > 0: (R-a)/(R+a)^3 >= 0.38/R^2, i.e. (R-a) R^2 >= 0.38 (R+a)^3.
    The constant 0.38 is exact: at R = 4a it reads 48 >= 47.5, and the gap grows."""
    a, R = unknown("a"), unknown("R")
    with given(a > 0, 4 * a <= R):
        x = R / a
        s = x - 4
        poly = exact("0.62") * x**3 - exact("2.14") * x**2 - exact("1.14") * x - exact("0.38")
        expanded = exact("0.5") + exact("11.5") * s + exact("5.3") * s**2 + exact("0.62") * s**3
        same = show(poly == expanded)
        return same and show((x - 1) * x**2 >= exact("0.38") * (x + 1) ** 3, using=[same])


@theorem
def the_pair_spin_is_bounded_by_a_times_root_two_mu_K():
    """The pair's angular momentum L_pair = mu_r (r x r') obeys |L_pair| <= mu_r a |r'|,
    and the Jacobi kinetic energy gives (1/2) mu_r |r'|^2 <= K (K = E + U_0, the energy
    bound from NOHIT).  So (mu_r a |r'|)^2 <= 2 mu_r a^2 K: |L_pair| <= a sqrt(2 mu_r K)."""
    mu, a, rsp, K = unknown("mu"), unknown("a"), unknown("rsp"), unknown("K")
    with given(mu > 0, a > 0, K >= 0, mu * rsp**2 <= 2 * K):
        return show(mu**2 * a**2 * rsp**2 <= 2 * mu * a**2 * K)


@theorem
def the_centrifugal_push_is_small_beside_the_pull():
    """With R >= 10 H^2/M (M, R > 0, 0 <= ell <= H): the centrifugal term
    ell^2/R^3 <= H^2/R^3 <= 0.1 M/R^2."""
    M, H, R, ell = unknown("M"), unknown("H"), unknown("R"), unknown("ell")
    with given(M > 0, R > 0, H >= 0, ell >= 0, ell <= H, 10 * H**2 <= R * M):
        return show(ell**2 / R**3 <= exact("0.1") * M / R**2)


@theorem
def the_pull_is_at_most_minus_038_over_R_squared():
    """From geo*(R+a)^3 <= -M(R-a) and R >= 4a: geo <= -0.38 M/R^2."""
    M, R, a, geo = unknown("M"), unknown("R"), unknown("a"), unknown("geo")
    with given(M > 0, R > 0, a > 0, 4 * a <= R, geo * (R + a) ** 3 <= -M * (R - a)):
        return show(geo <= -exact("0.38") * M / R**2)


@theorem
def the_radial_acceleration_bound():
    """The combination.  With the centrifugal push <= 0.1 M/R^2 and the geometric pull
    <= -0.38 M/R^2, R'' = push + geo <= -0.28 M/R^2 <= -M/(4 R^2).  This is S-J1."""
    M, R, push, geo = unknown("M"), unknown("R"), unknown("push"), unknown("geo")
    with given(M > 0, R > 0, push * R**2 <= exact("0.1") * M, geo * R**2 <= -exact("0.38") * M):
        return show(push + geo <= -M / (4 * R**2))


# ---------------------------------------------------------------------------
# B. The escape corridor: the derivative and the finite fall-back time
# ---------------------------------------------------------------------------


@theorem
def the_fast_escape_quantity_has_this_derivative():
    """d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2), so it is non-decreasing when R' > 0 and
    R'' >= -2/R^2.  The S-J1 substrate of the corridor O_b / Z_b split."""
    R, Rp, Rpp = unknown("R"), unknown("Rp"), unknown("Rpp")
    with given(R > 0):
        return show(2 * Rp * Rpp + 4 * Rp / R**2 == 2 * Rp * (Rpp + 2 / R**2))


@theorem
def a_receding_R_falls_to_b_in_finite_time():
    """If R' <= -w < 0 and R'' <= 0 then R(t) <= R0 - w t, which is <= b once
    t >= (R0 - b)/w.  The turn side of S-J1."""
    R0, b, w, t = (unknown(n) for n in ("R0", "b", "w", "t"))
    with given(w > 0, b <= R0, t * w >= R0 - b):
        return show(R0 - w * t <= b)


@theorem
def the_slow_corridor_contains_the_parabolic_speed():
    """The corridor 1/R <= R'^2 <= 4/R of notes 15 and 16 contains the Kepler parabolic
    speed squared 2/R.  So a zero-speed escape stays in the corridor."""
    R = unknown("R")
    with given(R > 0):
        return show(1 / R <= 2 / R) and show(2 / R <= 4 / R)


# ---------------------------------------------------------------------------
# C. The barrier-form algebra: Darboux / Lie chain, and the blow-up saddle
# ---------------------------------------------------------------------------

_zz, _vv, _ss = unknown("z"), unknown("v"), unknown("s")


@theorem
def a_polynomial_first_integral_has_a_lie_chain_that_stops_at_once():
    """For the lifted Sitnikov field z' = v, v' = -z s^3, s' = -s^3 z v, the polynomial
    l = v^2 - 2 s has X l = 0.  So the chain (l, X l, X^2 l, ...) stops at k = 0 and the
    ideal (l) is closed under X: an invariant algebraic hypersurface defined over Q.
    This is the rigid shape a barrier L of the form Q must have (Theorem E)."""
    ell_dot = 2 * _vv * (-_zz * _ss**3) + (-2) * (-(_ss**3) * _zz * _vv)
    return show(ell_dot == 0)


@theorem
def the_distance_constraint_is_a_darboux_polynomial_of_the_lifted_model():
    """g = s^2 (z^2 + 1/4) - 1 has X g = -2 s^2 z v g.  So g = 0 at the start holds for
    all time (the Darboux device), and the lift keeps s = 1/sqrt(z^2 + 1/4): s rho = 1."""
    frac14 = Fraction(1, 4)
    g = _ss**2 * (_zz**2 + frac14) - 1
    g_dot = 2 * _ss * (-(_ss**3) * _zz * _vv) * (_zz**2 + frac14) + 2 * _ss**2 * _zz * _vv
    return show(g_dot == -2 * _ss**2 * _zz * _vv * g)


@theorem
def the_parabolic_blowup_has_a_saddle_with_rate_product_minus_K():
    """At the saddle (x, y) = (0, sqrt(2K)) of the blown-up radial equations x' = -x y/2,
    y' = y^2/2 - K + ..., the two linear rates are -y0/2 and y0, whose product is -K.  So
    the local stable set has codimension one.  This is the local structure behind Q_P."""
    y0, K = unknown("y0"), unknown("K")
    with given(y0**2 == 2 * K):
        return show((-y0 / 2) * y0 == -K)


# ---------------------------------------------------------------------------
# D. The lifted Sitnikov model at e = 0, and the Fermat quartic
# ---------------------------------------------------------------------------


@theorem
def the_parabolic_set_of_the_model_is_the_fermat_quartic():
    """On l = 0 and g = 0: v^4 (4 z^2 + 1) = 16.  The parabolic set of the model is an
    algebraic curve of Fermat-quartic type."""
    frac14 = Fraction(1, 4)
    with given(_vv**2 - 2 * _ss == 0, _ss**2 * (_zz**2 + frac14) - 1 == 0):
        return show(_vv**4 * (4 * _zz**2 + 1) == 16)


def _rational_sqrt(x):
    """The rational square root of a Fraction >= 0, or None."""
    if x < 0:
        return None
    rn = math.isqrt(x.numerator)
    rd = math.isqrt(x.denominator)
    if rn * rn == x.numerator and rd * rd == x.denominator:
        return Fraction(rn, rd)
    return None


@theorem
def the_small_rational_points_of_the_quartic_are_the_two_axis_points():
    """A finite exact search: the only rational (z, v) with v^4 (4 z^2 + 1) = 16 and
    |v| <= 4, denominator <= 30 is z = 0, v = 2 (and z = 0, v = -2 up to sign).  Evidence
    for the Fermat exclusion; the descent is the named sorry below."""
    found = set()
    for q in range(1, 31):
        for pp in range(1, 4 * q + 1):
            v = Fraction(pp, q)
            zsq = (16 / v**4 - 1) / 4
            zr = _rational_sqrt(zsq)
            if zr is not None:
                found.add((zr, v))
    return sorted(found) == [(Fraction(0), Fraction(2))]


@theorem
def the_escape_side_of_the_model_is_a_one_sided_invariant_barrier():
    """On l = v^2 - 2 s >= 0 with s > 0 we have v^2 >= 2 s > 0, so the far body keeps its
    sign and |z| is non-decreasing.  Hence with z >= b at the start the orbit has |z| >= b
    for all t >= 0, and {l >= 0} is forward invariant (l is conserved).  So D = {L <= 0}
    with L = 2 s - v^2 = -l is a one-sided barrier inside the corridor C*_b."""
    ell0, s, vt = unknown("ell0"), unknown("s"), unknown("vt")
    with given(ell0 >= 0, s > 0, vt**2 == 2 * s + ell0):
        return show(vt**2 >= 2 * s) and show(2 * s > 0)


# ---------------------------------------------------------------------------
# Named sorries: the analytic and arithmetic inputs that remain open.
# ---------------------------------------------------------------------------


@theorem
def q_p_parabolic_infinity_has_a_connected_analytic_hypersurface():
    """Q_P: every orbit of kind P in M enters W_loc, the local stable set of parabolic
    infinity in M, which is a connected embedded real analytic hypersurface of M, forward
    invariant.  The local blow-up (part C) gives the codimension-one saddle; the global
    connectedness and the containment are the open part.  McGehee 1973; Robinson 1984;
    Baldoma, Fontich, Martin.  Quoted, not read."""
    return sorry(
        "Q_P: the local stable set of parabolic infinity is a connected analytic "
        "hypersurface of M (quoted, not read)"
    )


@theorem
def q_t_the_transverse_homoclinic_gives_infinitely_many_sheets():
    """Q_T: for the masses and energy of x, W^u and W^s of parabolic infinity meet
    transversally, so by a lambda lemma W^s has infinitely many pairwise disjoint sheets
    converging in C^1 to a disk D in W_loc.  Moeckel 2007; Guardia, Martin, Paradela, Seara
    2022.  Quoted, not read; known only in some regimes, not for the exact data."""
    return sorry(
        "Q_T: the transverse homoclinic to parabolic infinity and its sheets (quoted, not read)"
    )


@theorem
def s_n16_the_turn_fast_dichotomy_at_every_section():
    """S-N16 = H16 (note 16, a hand proof under review): for S >= S0 and inner data in the
    compact family there is one critical speed v* with v < v* turning and re-entering,
    v > v* escaping fast, v = v* escaping with zero speed."""
    return sorry("S-N16 (H16): the turn/fast dichotomy and the critical speed v* (note 16)")


@theorem
def s_fam_orbits_in_the_corridor_stay_in_the_compact_family():
    """S-FAM: every state with R > b >= S0 on a trajectory under study has its inner state
    in the compact family of note 16, with the outer angular part bounded.  Not checked by
    any program.  It is the input that lets S-N16 apply inside C*_b."""
    return sorry("S-FAM: the compact-family containment in the corridor (note 16 family)")


@theorem
def the_gradient_of_delta_is_nonzero_along_the_level():
    """The non-degeneracy input of S-M: at a smooth section point x in Z_b, the critical
    speed v* is not stationary in the inner phase and the transverse direction, along the
    level M.  Open."""
    return sorry("non-degeneracy of v* along M at a Z_b point (input of S-M)")


@theorem
def s_m_the_energy_level_version_of_theorem_b():
    """S-M: on one energy level M, no open set S containing x in Z_b (R(x) > b) satisfies
    'R >= b for all t >= T'.  It reduces to the turning states {Delta < 0} meeting M near x,
    i.e. to the critical-speed graph being a genuine codimension-one graph in the section
    (the sorry above).  Open (Remark 7.1 of the sigma1 leaf)."""
    return sorry("S-M: open acceptance sets miss Z_b on the energy level (via grad_M Delta)")


@theorem
def the_barrier_forces_the_orbit_onto_an_invariant_q_variety():
    """Theorem E restated: if L is a polynomial over Q with the Lie chain stopping and
    D = {L <= 0} is a one-sided forward-invariant region through x in Z_b (R(x) > b) inside
    C*_b, then L vanishes on the whole orbit of x; so the orbit lies on the Q-invariant
    variety V(I_k0), and {L = 0} is a Q-invariant hypersurface (if grad L(x) != 0).  The
    tangent geometry and the Darboux ideal closure are in the markdown; this is Q."""
    return sorry(
        "the forced vanishing L(orbit) = 0 and the Q-invariant variety of Q (Theorem E; open)"
    )


@theorem
def q_barrier_has_a_rational_start_in_z_b_whose_lie_chain_stops():
    """Q (barrier form of L5'): is there a rational x in Z_b and a polynomial L over Q, with
    the Lie chain (L, XL, ...) stopping, such that D = {L <= 0} near x lies inside C*_b?
    Open.  By the markdown Q implies Q1 (a rational P start must exist) and then asks for an
    L5'-type invariant variety through it."""
    return sorry("Q: a rational P start with a one-sided rational polynomial barrier (open)")


@theorem
def q1_a_rational_start_of_kind_p_exists():
    """Q1: does kind P have a rational start?  Open (the prior question of L5' section 7).
    If not, T3 holds vacuously for P and Q is vacuous.  The f3-style arithmetic route is
    blocked (P is Zariski dense in M)."""
    return sorry("Q1: existence of a rational start of kind P (open)")


@theorem
def q2_the_orbit_variety_of_a_rational_p_start_is_thin():
    """Q2: for a rational x in P, is dim V_x <= n-3 with V_x near x inside P?  Open.  By the
    rank loci it asks that every rational section point of W^s lies on a Q-variety of
    dimension between 2 and n-3 that is a union of P-orbits near x."""
    return sorry("Q2: dim V_x <= n-3 for a rational P start (open)")


@theorem
def the_fermat_quartic_has_no_positive_integer_solution():
    """Fermat: x^4 - y^4 = w^2 has no solution in positive integers.  Textbook infinite
    descent, not read.  It is the reason the model's parabolic set has only the two axis
    rational points."""
    return sorry("Fermat x^4 - y^4 = w^2: no positive solution (textbook, not read)")


@main
def run():
    print("parabolic-witness: S-J1 proved, exact core checked")
