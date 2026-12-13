"""Lemma c1-b4-isosceles-section-map-and-twist-near-escape (strategy B, subproblem 4).

See c1-b4-isosceles-section-map-and-twist-near-escape.md.  Units: G = 1, m1 = m2 = 1, m3 = al.
Reduced 2-dof Hamiltonian after the rotation about L (angular momentum v = varpi, v2 = v^2):
    H = pr^2/4 + v2/(4 r^2) + pz^2/(2 mu) - 1/(2 r) - 2 al / rho,   rho^2 = r^2 + zeta^2,  mu = 2 al/(2 + al).
Section Pi = {zeta = 0, pz > 0}.  c = 1 + 4 al.  kappa = v2 |E|.  q = 1/r.  r- = 1/q2, r+ = 1/q1.

JOINS BY READING (no program checks them; hand proofs are in the md, section given):
  J0.  The symmetric locus is flow invariant and Lz is conserved (symmetry plus uniqueness).  md 0.
  J-P. A map along the flow between two transversal sections of one energy level preserves the restriction
       of dpr ^ dr + dpz ^ dzeta, which is dpr ^ dr on zeta = 0 and on pz = 0.  Hand proof, md 2.
  J-K. Kepler's third law for the rectilinear orbit and the binary Kepler relations.  Textbook, md 4.5.
  J-r. r- <= r(t) <= r+ on every orbit of the level, both regimes.  md 1 (one line from the energy).
  J-C. The flow is complete (no collision since r >= r- > 0 and rho >= r; bounded speeds).  md 1.
  J-L. `lasts` proves the escape claims for the ODE written with an abstract force F, with a bound on F taken
       `throughout`.  That bound is proved separately (far_force_bound, section_force_bound) from
       F rho^3 = -2 al zeta.  The plugging of the real force into F, and "pz > s0 for all t >= 0 implies
       zeta -> infinity", are by reading.  md 4.3.
  J-S. Sturm comparison for zeta'' = -(k / rho^3) zeta with rho <= R: a zero within pi sqrt(R^3 / k).  md 4.4.
  J-B. Backward concavity argument: an orbit with zeta > 0, zeta' > 0 at t = 0 crossed Pi upward at some t < 0.
       md 4.3.
  J-N, J-F, L2b, L6: NOT SHOWN.  Named sorry below.
Floats (scratch, evidence only): see the md.  Nothing here rests on a float.
"""

from chemlean import *

al, zd, M, E, e0, v, vv, vi, q, p, c, d, kap = (
    unknown("al"),
    unknown("zd"),
    unknown("M"),
    unknown("E"),
    unknown("e0"),
    unknown("v"),
    unknown("vv"),
    unknown("vi"),
    unknown("q"),
    unknown("p"),
    unknown("c"),
    unknown("d"),
    unknown("kap"),
)
s, si, t, ti, C, a, n, n1, T, Tp = (
    unknown("s"),
    unknown("si"),
    unknown("t"),
    unknown("ti"),
    unknown("C"),
    unknown("a"),
    unknown("n"),
    unknown("n1"),
    unknown("T"),
    unknown("Tp"),
)


# ---------------------------------------------------------------------------------------------
# 1.  The reduced Hamiltonian (algebra only; the invariance of the locus is join J0).
# ---------------------------------------------------------------------------------------------
@theorem
def kinetic_energy_of_the_height_motion():
    """With M = 2 + al: pair height h = -al zeta / M, third height z3 = 2 zeta / M.  Then 2 h + al z3 = 0,
    z3 - h = zeta, and  h'^2 + (al/2) z3'^2 = (1/2) mu zeta'^2  with mu = 2 al / M  (all times M^2)."""
    with given(M == 2 + al):
        com = show(M * (2 * (-al * zd) + al * (2 * zd)) == 0)
        gap = show(2 * zd + al * zd == M * zd)
        ke = show((al * zd) ** 2 + (al / 2) * (2 * zd) ** 2 == al * M * zd**2)
        return com and gap and ke


@theorem
def section_height_momentum_squared():
    """At zeta = 0:  pz^2/(2 mu) = E - [pr^2/4 + v2 q^2/4 - c q/2],  c = 1 + 4 al, q = 1/r.
    So the section is {H_eff < E} with H_eff the Kepler Hamiltonian of coupling c, and pz > 0 there."""
    lhs = E - p**2 / 4 - vv * q**2 / 4 + q / 2 + 2 * al * q
    rhs = E - (p**2 / 4 + vv * q**2 / 4 - (1 + 4 * al) * q / 2)
    return lhs == rhs


# ---------------------------------------------------------------------------------------------
# 2.  The section: domain, boundary, area.   (claims (1) and (2))
# ---------------------------------------------------------------------------------------------
@theorem
def section_profile_is_a_downward_parabola_in_q():
    """B(q) = E + c q/2 - vv q^2/4 = -(vv/4)(q - q1)(q - q2) with vv q1 = c - d, vv q2 = c + d,
    d^2 = c^2 - 4 kap, kap = vv e0, E = -e0.  So D = {p^2/4 < B(q)} is nonempty iff d^2 > 0 iff
    4 v2 |E| < c^2, i.e. kappa < (1 + 4 al)^2 / 4."""
    q1, q2 = unknown("q1"), unknown("q2")
    with given(vv * q1 == c - d, vv * q2 == c + d, d * d == c * c - 4 * kap, kap == vv * e0, E == -e0):
        # vv^2 times both sides, to clear the divisions
        lhs = vv**2 * (E + c * q / 2 - vv * q**2 / 4)
        rhs = -(vv / 4) * (vv * q - vv * q1) * (vv * q - vv * q2)
        return show(lhs == rhs)


@theorem
def radial_action_of_the_euler_orbit_is_positive_exactly_on_the_box():
    """The boundary of D is the level H_eff = E, a Kepler ellipse.  Its area is 2 pi J_e with
    J_e = c / (2 sqrt|E|) - v.  With s = sqrt|E|:  c^2 - 4 s^2 v^2 = (c - 2 s v)(c + 2 s v), so for
    s, v, c > 0:  J_e > 0  iff  c > 2 s v  iff  kappa = s^2 v^2 < c^2 / 4."""
    with given(s > 0, v > 0, c > 0):
        fac = show(c * c - 4 * s * s * v * v == (c - 2 * s * v) * (c + 2 * s * v))
        pos = show(c + 2 * s * v > 0)
        return fac and pos


# ---------------------------------------------------------------------------------------------
# 3.  The exact barrier, regime A (kappa > 1/4).
# ---------------------------------------------------------------------------------------------
@theorem
def pair_energy_floor_from_angular_momentum():
    """H_b(r, pr) = pr^2/4 + v2 q^2/4 - q/2 >= -1/(4 v2), because
    v2 q^2/4 - q/2 + vi^2/4 = (v q - vi)^2 / 4 when v vi = 1, vv = v^2.  So the pair energy is at least -vi^2/4."""
    with given(v * vi == 1, vv == v * v):
        return show(vv * q**2 / 4 - q / 2 + vi**2 / 4 == (v * q - vi) ** 2 / 4)


@theorem
def margin_is_positive_exactly_when_kappa_exceeds_one_quarter():
    """u = H_b - E >= e0 - vi^2/4 = (4 vv e0 - 1)/(4 vv) for all time (E = -e0).  So u_min > 0 iff 4 kappa > 1."""
    with given(vv > 0, vv * vi**2 == 1, 4 * vv * e0 > 1):
        ident = show(e0 - vi**2 / 4 == (4 * vv * e0 - 1) * vi**2 / 4)
        pos = show((4 * vv * e0 - 1) * vi**2 / 4 > 0)
        return ident and pos


@theorem
def circular_pair_sits_exactly_on_the_threshold():
    """A circular pair has J = 0, s = J + v = v, a = 2 s^2, E_b = -1/(2a) = -1/(4 v^2): kappa_b = v^2 |E_b| = 1/4.
    Any eccentric pair has 4 kappa_b = 1 - e^2 < 1.  Check E_b = -1/(2a) with a = 2 s^2 at s = v."""
    with given(s * si == 1, a == 2 * s * s):
        return show(a * si * si == 2)


@theorem
def height_force_pushes_toward_the_plane():
    """mu zeta'' = -2 al zeta / rho^3.  For al > 0, zeta > 0, rho^3 > 0 this is < 0.  (Used by the concavity
    argument that every orbit returns in regime A, in the md.)"""
    r3 = unknown("r3")
    with given(al > 0, zd > 0, r3 > 0):
        return show(-(2 * al * zd) * r3 < 0)


@theorem
def apocentre_energy_is_the_apocentre_height():
    """Where pz = 0 (a turning point of zeta) the energy balance gives E - H_b = -2 al / rho.
    So w := E - H_b = -2 al / rho_a: w -> 0^- exactly when the apocentre rho_a -> infinity."""
    pz2, Hb, Ei, qr = unknown("pz2"), unknown("Hb"), unknown("Ei"), unknown("qr")
    with given(Ei == Hb + pz2 - 2 * al * qr, pz2 == 0):
        return show(Ei - Hb == -2 * al * qr)


# ---------------------------------------------------------------------------------------------
# 4.  The far-field twist of the decoupled Kepler leg, and what is wrong with "tau(w) + O(1)".
# ---------------------------------------------------------------------------------------------
@theorem
def leg_time_derivative_in_w():
    """T(w) = C t^3, t = |w|^(-1/2) (rectilinear Kepler leg, J-K).  Then |w| = ti^2 with t ti = 1, and
    dT/dt = 3 C t^2, dw/dt = 2 ti^3 (since w = -ti^2... derivative of -t^-2 is 2 t^-3).
    So dT/dw = 3 C t^2 / (2 ti^3) = (3/2) C t^5."""
    with given(t * ti == 1):
        return show(3 * C * t**2 == (3 / 2) * C * t**5 * (2 * ti**3))


@theorem
def mean_motion_derivative_is_minus_three_a_n_squared():
    """n = 1/(2 s^3) = si^3 / 2, a = 2 s^2, dn/dJ = n1 = -(3/2) si^4 (J derivative, s = J + v).
    Then n1 = -3 a n^2."""
    with given(s * si == 1):
        return show(-(3 / 2) * si**4 == -3 * (2 * s * s) * (si**3 / 2) ** 2)


@theorem
def decoupled_twist_is_sign_definite_for_every_w():
    """tau(w) = n(J(w)) T(w) with dJ/dw = -1/n (w = E - E_b(J), dE_b/dJ = n).  Then
    dtau/dw = -(n1/n) T + n T' = n (3 a T + T'), with n1 = -3 a n^2, T = C t^3, T' = (3/2) C t^5, ti^2 = |w|:
    dtau/dw = n C t^5 (3/2 + 3 a ti^2) > 0 and >= (3/2) n C t^5 = (3/2) n C |w|^(-5/2).  Both terms
    have the same sign, so there is no cancellation anywhere."""
    ni = unknown("ni")
    with given(n * ni == 1, n1 == -3 * a * n**2, T == C * t**3, Tp == (3 / 2) * C * t**5, t * ti == 1):
        step = show(-(n1 * ni) * T + n * Tp == n * (3 * a * T + Tp))
        closed = show(n * (3 * a * T + Tp) == n * C * t**5 * (3 / 2 + 3 * a * ti**2))
        return step and closed


@theorem
def tau_at_the_old_w_leaves_a_remainder_that_is_not_bounded():
    """The kick moves w to w' = w + f.  Take w = -ti^2 and w' = -ti^2/4 (so t' = 2 t, f = (3/4) ti^2 -> 0).
    The phase advance changes by R = C ((2t)^3 - t^3) = 7 C t^3, and R = (28/3) C t^5 f.  So
    tau(w') = tau(w) + R with R unbounded as t grows although f -> 0: '+ O(1)' is false in this form unless
    f = O(|w|^(5/2)).  The twist-map form is phi' = phi + tau(w'), whose twist d phi'/d w = tau'(w') is exact."""
    with given(t * ti == 1):
        f = show((3 / 4) * ti**2 == -(ti**2 / 4) + ti**2)
        rem = show(C * ((2 * t) ** 3 - t**3) == (28 / 3) * C * t**5 * ((3 / 4) * ti**2))
        return f and rem


@theorem
def twist_map_form_has_exact_twist():
    """phi' = phi + tau(w'), w' = w + f(phi).  d phi' / d w at fixed phi = tau'(w') (1 + 0) since
    dw'/dw = 1.  Algebra: for unknown derivative values, tau1 * 1 == tau1."""
    tau1 = unknown("tau1")
    return tau1 * 1 == tau1



# ---------------------------------------------------------------------------------------------
# 5.  Regime B (kappa < 1/4): exact escape, an explicit rational witness, and the two one-leg barriers.
# ---------------------------------------------------------------------------------------------
z, y, rho, F, T, r, rm, g, K, ri, pz, mu, s0 = (
    unknown("z"),
    unknown("y"),
    unknown("rho"),
    unknown("F"),
    unknown("T"),
    unknown("r"),
    unknown("rm"),
    unknown("g"),
    unknown("K"),
    unknown("ri"),
    unknown("pz"),
    unknown("mu"),
    unknown("s0"),
)


@theorem
def pair_can_sit_below_the_total_energy_exactly_in_regime_b():
    """min H_b = -vi^2/4 = -1/(4 v2) is below E = -e0 iff 4 v2 e0 < 1, i.e. kappa < 1/4."""
    with given(vv > 0, vv * vi**2 == 1, 4 * vv * e0 < 1, example=[vv == 1, vi == 1, e0 == 1 / 8]):
        ident = show(e0 - vi**2 / 4 == (4 * vv * e0 - 1) * vi**2 / 4)
        neg = show((4 * vv * e0 - 1) * vi**2 / 4 < 0)
        return ident and neg


@theorem
def far_force_bound():
    """pz' = F with F rho^3 = -2 al zeta.  For zeta > 0, rho >= zeta, y = 1/zeta: F >= -2 al y^2."""
    with given(al > 0, z > 0, y * z == 1, rho >= z, F * rho**3 == -2 * al * z,
               example=[al == 1, z == 1, y == 1, rho == 1, F == -2]):
        return show(F >= -2 * al * y**2)


@theorem
def far_escape_energy_never_falls():
    """Far escape.  zeta' = pz/mu, y = 1/zeta so y' = -y^2 pz/mu, and pz' = F >= -2 al y^2 (far_force_bound).
    Then e = pz^2/(2 mu) - 2 al y never falls while pz > 0, and pz stays above s0 if s0^2 < 2 mu e(0)."""
    with given(al > 0, mu > 0, e0 > 0, s0 > 0, 2 * mu * e0 > s0**2):
        return lasts(
            [(y, -(y**2) * pz / mu), (pz, F)],
            always=[pz > s0, y > 0],
            never_falls=[pz**2 / (2 * mu) - 2 * al * y >= e0],
            throughout=[F >= -2 * al * y**2],
            example=[al == 1, mu == 1, e0 == 1, s0 == 1, y == 1 / 10, pz == 10, F == 0],
        )


@theorem
def far_start_height_covers_the_pull():
    """g = E - h > 0 (h a pair energy below E) and zeta g >= 2 al give g >= 2 al y, y = 1/zeta."""
    with given(al > 0, z > 0, y * z == 1, g * z >= 2 * al, example=[al == 1, z == 2, y == 1 / 2, g == 1]):
        ident = show(g - 2 * al * y == y * (g * z - 2 * al))
        ypos = show(y > 0)
        return ident and ypos and show(g - 2 * al * y >= 0, using=[ident, ypos])


@theorem
def far_start_has_positive_escape_energy():
    """K = pz^2/(2 mu) = g + 2 al / rho on the level (ri = 1/rho).  Then e(0) = K - 2 al / zeta > 0."""
    with given(al > 0, ri > 0, g - 2 * al * y >= 0, K == g + 2 * al * ri,
               example=[al == 1, ri == 1, g == 1, y == 1 / 2, K == 3]):
        return show(K - 2 * al * y > 0)


@theorem
def section_distance_beats_the_floor():
    """T = (r-^2 + zeta^2)^(-1/2).  Since r >= r- (join J-r), rho T >= 1."""
    with given(z >= 0, T > 0, rho > 0, rho**2 == r**2 + z**2, r >= rm, rm > 0, T**2 * (rm**2 + z**2) == 1,
               example=[z == 0, T == 1, rho == 1, r == 1, rm == 1]):
        return show(rho * T >= 1)


@theorem
def section_force_bound():
    """For zeta >= 0 and rho T >= 1:  F = -2 al zeta / rho^3 >= -2 al zeta T^3."""
    with given(al > 0, z >= 0, T > 0, rho > 0, rho * T >= 1, F * rho**3 == -2 * al * z,
               example=[al == 1, z == 0, T == 1, rho == 1, F == 0]):
        return show(F >= -2 * al * z * T**3)


@theorem
def section_escape_energy_never_falls():
    """Escape from the section.  T' = -T^3 zeta pz/mu.  e_- = pz^2/(2 mu) - 2 al T never falls while pz > 0,
    zeta >= 0.  At zeta = 0, T = 1/r- = q2, so e_-(0) = (E - H_eff(x)) - 2 al q2.  If e_-(0) > 0 the orbit
    never comes back to zeta = 0 (with s0^2 < 2 mu e_-(0))."""
    with given(al > 0, mu > 0, e0 > 0, s0 > 0, 2 * mu * e0 > s0**2):
        return lasts(
            [(z, pz / mu), (pz, F), (T, -(T**3) * z * pz / mu)],
            always=[pz > s0, T > 0],
            never_falls=[z >= 0, pz**2 / (2 * mu) - 2 * al * T >= e0],
            throughout=[F >= -2 * al * z * T**3],
            example=[al == 1, mu == 1, e0 == 1, s0 == 1, z == 0, T == 1 / 10, pz == 10, F == 0],
        )


@theorem
def escaping_orbit_has_negative_margin_for_all_time():
    """u = H_b - E = 2 al / rho - pz^2/(2 mu).  With pz^2/(2 mu) >= e0 + 2 al T and 1/rho <= T (ri = 1/rho):
    u <= -e0 at every t >= 0."""
    u = unknown("u")
    with given(al > 0, e0 > 0, ri <= T, K >= e0 + 2 * al * T, u == 2 * al * ri - K,
               example=[al == 1, e0 == 1, ri == 1, T == 1, K == 3, u == -1]):
        return show(u <= -e0)


@theorem
def explicit_escape_region_needs_small_al():
    """D_esc^0 = {E - H_eff > 2 al / r-} is nonempty iff d^2/4 > 2 al (c + d) (max of E - H_eff is d^2/(4 v2),
    1/r- = (c + d)/v2).  For al >= 1/12 and 0 <= d <= c this never holds."""
    with given(c == 1 + 4 * al, al >= 1 / 12, d >= 0, d <= c):
        return show(d**2 - 8 * al * d - 8 * al * c <= 0)


@theorem
def global_half_return_barrier_only_in_regime_a():
    """D_ret^0 = {E - H_eff < 2 al / r+} is all of D iff d^2/4 < 2 al (c - d).  That forces d^2 < c^2 - 1,
    i.e. kappa > 1/4: in regime B the return barrier never covers D, as the escape theorem requires."""
    with given(c == 1 + 4 * al, al > 0, d >= 0, d**2 + 8 * al * d < 8 * al * c):
        return show(d**2 < c**2 - 1)


# The rational witness: al = 1/20, varpi = 1, (r, pr, zeta, pz) = (5/6, 0, 0, 1/6).
AL = 1 / 20
CC = 1 + 4 * AL
MU = 2 * AL / (2 + AL)
QX = 6 / 5  # q = 1/r
KZ = (1 / 6) ** 2 / (2 * MU)  # pz^2 / (2 mu)
HEFF = QX**2 / 4 - CC * QX / 2
EW = HEFF + KZ


@theorem
def witness_data_are_exact():
    """c = 6/5, mu = 2/41, H_eff = -9/25, pz^2/(2 mu) = 41/144, E = -271/3600, kappa = 271/3600 < 1/4,
    and kappa < c^2/4 so D is nonempty.  The start is in D since E - H_eff = 41/144 > 0."""
    return (
        CC == 6 / 5
        and MU == 2 / 41
        and HEFF == -9 / 25
        and KZ == 41 / 144
        and EW == -271 / 3600
        and -EW < 1 / 4
        and -EW < CC**2 / 4
    )


@theorem
def witness_floor_root_is_below_five_halves():
    """B(q) = E + c q/2 - q^2/4 (v = 1) is negative for every q >= 5/2, so q2 = 1/r- < 5/2."""
    with given(q >= 5 / 2, example=[q == 3]):
        return show(EW + CC * q / 2 - q**2 / 4 < 0)


@theorem
def witness_escape_energy_is_at_least_five_over_144():
    """e_-(0) = 41/144 - 2 al q2 > 41/144 - (1/10)(5/2) = 5/144, and s0 = 1/18 has s0^2 < 2 mu (5/144).
    So by section_escape_energy_never_falls: pz >= 1/18 for all t >= 0, zeta -> infinity, the orbit never
    returns to the section, and u <= -5/144 for all t >= 0."""
    return KZ - 2 * AL * (5 / 2) == 5 / 144 and (1 / 18) ** 2 < 2 * MU * (5 / 144) and (1 / 6) > 1 / 18

# ---------------------------------------------------------------------------------------------
# 6.  Statements that are NOT shown.
# ---------------------------------------------------------------------------------------------
@theorem
def l2b_domain_of_p_in_the_middle_band():
    return sorry(
        "L2b: for 0 < kappa < 1/4, which points x of D with 2 al/r+ <= E - H_eff(x) <= 2 al/r- return to the "
        "section, and whether P (or Q) is defined on a set of full measure in the complement of the escape set.  "
        "The two one-leg barriers decide the rest of D only for one leg."
    )


@theorem
def l6_moser_twist_at_the_euler_binding():
    return sorry(
        "L6: P extends to the boundary circle dD (the Euler orbit) as a circle map whose rotation number is set by "
        "the Hill equation zeta'' = -(2 + al) zeta / r(t)^3 along the Euler orbit; in regime B, with that orbit "
        "normally elliptic and a nonzero first Birkhoff twist coefficient, Moser's theorem gives invariant circles "
        "of P in every collar of dD.  Neither the ellipticity (floats only) nor the twist coefficient is shown."
    )


@theorem
def l3_kepler_map_normal_form_c1_uniform():
    return sorry(
        "L3 (the main one): in the apocentre chart (w, phi), the half-return map is w' = w + f(w, phi), "
        "phi' = phi + tau(w') + g(w, phi) with f, g in C^1 and |f_w|, |g_w|, |g_phi| = o(|w|^(-5/2)) uniformly "
        "on a compact parameter box as w -> 0^-.  Needs a C^1 scattering estimate through the midplane at "
        "parabolic energy.  Not proved here."
    )


@theorem
def l5_kick_size_and_chaos_border():
    return sorry(
        "L5: F = sup|f| ~ c(alpha, e) and K(w) = |tau'(w)| F >= 1 for |w| <= w_b ~ F^(2/5).  Floats suggest "
        "F is of order alpha for alpha = 0.3 and 1.  Not shown."
    )
