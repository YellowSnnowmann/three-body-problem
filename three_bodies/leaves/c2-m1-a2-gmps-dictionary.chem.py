"""c2-m1-a2: a dictionary from the GMPS regime to the repo's S1, turns, margins and NOHIT(d).

See c2-m1-a2-gmps-dictionary.md. This file checks only the exact algebra of the dictionary. Everything
that is a statement about the orbits of GMPS (arXiv:2207.14351) is a named sorry, and the markdown says
which part of the paper each one rests on and whether it was read.

Joins made by reading, which no program checks (each is a named sorry below):

- `x_orbits_stay_uniformly_in_the_regime`: Theorems 1.3, 1.4, 4.3, 4.5, 6.3 and sections 3, 4, 5, 6 of
  GMPS (read). That along every orbit of X, for all time: |eta| <= rho Theta^(-3/2) + C Theta^(-3) ln Theta,
  |L - L0| <= eps L0, and r_tilde >= G^2/4 with G >= Theta - 3. The proofs of the closeness of the global
  legs to the unperturbed homoclinic (sections 7 to 12) were NOT read.
- `a_large_symbol_means_a_far_excursion`: Theorem 5.4 and section 6.2 (read), by continuity of the flow.
- `section_radius_exceeds_S1`: NOT in the paper. It is the statement that the section Sigma can be put
  beyond the repo's S1. The paper's rho in Theorem 5.4 is not quantified in Theta.
- `repo_far_body_lemmas`: the lemmas of fact_what_is_left.chem.py (R'' sandwich beyond S1) and
  m2-turn-margin-formula.md (the jacobi split and the tide bound). Read, joined by reference.
- `scaling_symmetry`: x -> s x, t -> s^(3/2) t.

What is checked here, exactly: the eccentricity bound, the nearest-pair arithmetic, the interval of the
pair distance, the unit conversion that makes S1 equal 4 Theta^2 in GMPS units, the sandwich of the turn
margin, the energy bound on L, and the polar-band arithmetic. No float is used.
"""

from chemlean import *

# --- 1. Eccentricity from the Poincare variables ---------------------------------------------------


@theorem
def eccentricity_squared_is_at_most_four_times_eta_squared():
    """GMPS (10), (15): Gamma = L - eta xi, e^2 = 1 - Gamma^2/L^2, and eta xi = |eta|^2 = N.
    So e^2 L^2 = 2 L N - N^2. With L >= 1/2 and 0 <= N <= 2L this gives e^2 <= 4 N."""
    L, N, e2 = (unknown(name) for name in ("L", "N", "e2"))
    with given(L >= exact("1/2"), N >= 0, N <= 2 * L, e2 * L**2 == 2 * L * N - N**2):
        return show(e2 <= 4 * N, using=[e2 * L**2 <= 2 * L * N, 2 * L * N <= 4 * L**2 * N])


# --- 2. The nearest pair, from the Jacobi picture --------------------------------------------------


@theorem
def the_pair_is_nearest_when_the_far_body_is_twice_the_pair_size_away():
    """q2 - q0 = Q2 + sigma0 Q1 and q2 - q1 = Q2 - sigma1 Q1, with 0 < sigma < 1 (GMPS section 3.1).
    By the triangle inequality each is at least r - sigma rho. If r > 2 rho this is above rho = |q0 - q1|."""
    r, rho, sigma, d = (unknown(name) for name in ("r", "rho", "sigma", "d"))
    with given(rho > 0, sigma > 0, sigma < 1, r > 2 * rho, d >= r - sigma * rho):
        return show(d > rho, using=[sigma * rho < rho])


@theorem
def the_far_body_is_twice_the_pair_size_away_for_large_Theta():
    """In GMPS units (r_tilde = kappa r, rho_tilde = mu1 m0 m1 rho, kappa = mu2 m2 (m0 + m1)):
    r > 2 rho  iff  r_tilde mu1 m0 m1 > 2 rho_tilde kappa. Let A = mu1 m0 m1 / kappa > 0.
    With r_tilde >= G^2 / 4, G >= Theta - 3 > 0 and rho_tilde <= P: Theta >= 3 + 2 sqrt(2 P / A) suffices.
    Here that is written without the root: (Theta - 3)^2 A > 8 P."""
    A, P, rt, rtl, G, Th = (unknown(name) for name in ("A", "P", "rt", "rtl", "G", "Theta"))
    with given(A > 0, P > 0, rtl <= P, rtl > 0, G >= Th - 3, Th - 3 > 0):
        g2 = show(G**2 >= (Th - 3) ** 2)
    with given(rt >= G**2 / 4, G**2 >= (Th - 3) ** 2):
        r2 = show(rt >= (Th - 3) ** 2 / 4)
    with given(A > 0, rt >= (Th - 3) ** 2 / 4):
        r3 = show(rt * A >= (Th - 3) ** 2 * A / 4)
    with given(rt * A >= (Th - 3) ** 2 * A / 4, (Th - 3) ** 2 * A > 8 * P, rtl <= P, P > 0):
        r4 = show(rt * A > 2 * rtl)
    return g2 and r2 and r3 and r4


# --- 3. The interval of the pair distance (NOHIT(d)) -------------------------------------------------


@theorem
def the_kepler_radius_lies_between_L_squared_times_one_minus_and_one_plus_e():
    """GMPS (11): rho_tilde = L^2 (1 - e cos E). For |cos E| <= 1 and 0 <= e < 1:
    L^2 (1 - e) <= rho_tilde <= L^2 (1 + e)."""
    L, e, c, rt = (unknown(name) for name in ("L", "e", "cosE", "rho_t"))
    with given(L > 0, e >= 0, e < 1, c >= -1, c <= 1, rt == L**2 * (1 - e * c)):
        lo = show(rt >= L**2 * (1 - e), using=[L**2 * e >= 0, L**2 * e * c <= L**2 * e])
        hi = show(rt <= L**2 * (1 + e), using=[L**2 * e >= 0, L**2 * e * c >= -(L**2) * e])
        return lo and hi


@theorem
def the_radius_interval_in_units_of_L0_squared():
    """If L0 (1 - eps) <= L <= L0 (1 + eps), 0 <= eps < 1, 0 <= e < 1, then
    L0^2 (1-eps)^2 (1-e) <= L^2 (1-e)  and  L^2 (1+e) <= L0^2 (1+eps)^2 (1+e).
    Dividing by mu1 m0 m1 gives c1 = (1-eps)^2 (1-e) / (mu1 m0 m1), c2 = (1+eps)^2 (1+e) / (mu1 m0 m1)."""
    L, L0, eps, e = (unknown(name) for name in ("L", "L0", "eps", "e"))
    with given(
        L0 > 0, eps >= 0, eps < 1, e >= 0, e < 1, L >= L0 * (1 - eps), L <= L0 * (1 + eps)
    ):
        lo = show(
            L**2 * (1 - e) >= L0**2 * (1 - eps) ** 2 * (1 - e),
            using=[L**2 >= (L0 * (1 - eps)) ** 2, 1 - e > 0],
        )
        hi = show(
            L**2 * (1 + e) <= L0**2 * (1 + eps) ** 2 * (1 + e),
            using=[L**2 <= (L0 * (1 + eps)) ** 2, 1 + e > 0],
        )
        return lo and hi


@theorem
def the_pair_energy_alone_bounds_L_from_above():
    """GMPS (16) at the energy -nu/(2 L0^2): nu/(2 L^2) = nu/(2 L0^2) + h + W, where
    h = y^2/2 + G^2/(2 r^2) - 1/r is the far body's own energy and W the coupling. Always
    h >= -1/(2 G^2) (the circular orbit has the least energy at fixed G). With |W| <= w:
    1/L^2 >= 1/L0^2 - (1/G^2 + 2 w) / nu. This is shown for all time, by conservation of energy alone,
    and it is the half that needs less than the closeness of X to the homoclinic. It still needs |W| <= w, G >= Theta - L (so L is bounded implicitly, closed by continuity of L(t)) and a positive right side; it is not unconditional."""
    s, s0, h, W, w, nu, g2 = (unknown(name) for name in ("s", "s0", "h", "W", "w", "nu", "g2"))
    with given(
        nu > 0,
        g2 > 0,
        h * 2 * g2 >= -1,
        W >= -w,
        nu * s == nu * s0 + 2 * h + 2 * W,
    ):
        return show(nu * s >= nu * s0 - 1 / g2 - 2 * w, using=[2 * h >= -1 / g2, 2 * W >= -2 * w])


# --- 4. Units: S1 of the repo is 4 Theta^2 in GMPS units ---------------------------------------------


@theorem
def kappa_is_mu2_squared_times_total_mass():
    """GMPS (7), (8): kappa = mu2 m2 (m0 + m1), with mu2 = m2 (m0 + m1) / M, M = m0 + m1 + m2.
    Then kappa = mu2^2 M. With G = 1 the repo's K is M."""
    mu2, m2, m01, M, kappa = (unknown(name) for name in ("mu2", "m2", "m01", "M", "kappa"))
    with given(mu2 * M == m2 * m01, kappa == mu2 * m2 * m01):
        return show(kappa == mu2**2 * M)


@theorem
def S1_in_GMPS_units_is_at_least_four_Theta_squared():
    """Repo: S1 >= 2 C / K, C = 6 K rho + jm^2, jm^2 >= (2 Theta^2) / mu2^2 (the spin lemma, with Lambda
    the total spin Theta). With kappa = mu2^2 M and K = M: kappa S1 >= 2 mu2^2 C >= 2 mu2^2 jm^2 >= 4 Theta^2."""
    mu2, M, K, kappa, C, jm, Th, S1 = (
        unknown(name) for name in ("mu2", "M", "K", "kappa", "C", "jm2", "Theta", "S1")
    )
    with given(mu2 > 0, K > 0, kappa == mu2**2 * K, K * S1 >= 2 * C):
        a1 = show(kappa * S1 >= 2 * mu2**2 * C, using=[mu2**2 * (K * S1) >= mu2**2 * (2 * C)])
    with given(mu2 > 0, C >= jm, jm * mu2**2 >= 2 * Th**2):
        a2 = show(2 * mu2**2 * C >= 4 * Th**2, using=[mu2**2 * C >= mu2**2 * jm])
    with given(kappa * S1 >= 2 * mu2**2 * C, 2 * mu2**2 * C >= 4 * Th**2):
        a3 = show(kappa * S1 >= 4 * Th**2)
    return a1 and a2 and a3


@theorem
def S1_is_more_than_eight_times_the_parabolic_pericentre():
    """GMPS units: the near-parabola with outer spin G has pericentre G^2/2 (r_hat_h(0) = 1/2 in (24)).
    With G <= Theta the scaled S1 >= 4 Theta^2 >= 4 G^2 = 8 (G^2/2). So the repo's S1 sits at eight
    pericentres or more, and the section must be put out at least that far (see section 4 of the md)."""
    G, Th, S = (unknown(name) for name in ("G", "Theta", "S1t"))
    with given(G > 0, G <= Th, S >= 4 * Th**2):
        return show(S >= 8 * (G**2 / 2), using=[Th**2 >= G**2])


# --- 5. The turn margin along a trip -----------------------------------------------------------------


@theorem
def at_a_turn_beyond_S1_the_motion_term_is_a_quarter_of_the_kepler_term():
    """R >= S1 >= 2 C / K >= 2 h^2 / K. With f K = B and w = B / R: f h^2 / (2 R^2) <= w / 4.
    (m2-turn-margin-formula, section 3.)"""
    R, K, f, B, h2, w, m = (unknown(name) for name in ("R", "K", "f", "B", "h2", "w", "m"))
    with given(f > 0, R * K >= 2 * h2):
        s1 = show(2 * f * h2 <= f * R * K)
    with given(2 * f * h2 <= f * R * K, f * K == B, w * R == B, m * (2 * R**2) == f * h2):
        s2 = show(4 * m * R**2 <= w * R**2, using=[f * R * K == B * R, B * R == w * R**2])
    with given(R > 0, 4 * m * R**2 <= w * R**2):
        s3 = show(4 * m <= w)
    return s1 and s2 and s3


@theorem
def the_turn_margin_is_between_74_and_101_hundredths_of_the_kepler_term():
    """(F): u = w - m + tau, 0 <= m <= w/4, |tau| <= w/100 give 0.74 w <= u <= 1.01 w."""
    u, w, m, tau = (unknown(name) for name in ("u", "w", "m", "tau"))
    with given(w > 0, m >= 0, 4 * m <= w, 100 * tau <= w, 100 * tau >= -w, u == w - m + tau):
        lo = show(100 * u >= 74 * w)
        hi = show(100 * u <= 101 * w)
        return lo and hi


@theorem
def a_turn_margin_below_e_forces_the_size_above_one_over_e():
    """From u >= 0.74 B / R: u <= e implies R >= 0.74 B / e. So R_n -> infinity gives u_n -> 0 along
    the same turns, and a common margin e > 0 gives R <= 1.01 B / e (K6, Theorem S)."""
    u, w, R, B, e = (unknown(name) for name in ("u", "w", "R", "B", "e"))
    with given(R > 0, w * R == B, 100 * u >= 74 * w):
        t1 = show(100 * u * R >= 74 * B)
    with given(R > 0, u <= e):
        t2 = show(u * R <= e * R)
    with given(100 * u * R >= 74 * B, u * R <= e * R):
        t3 = show(100 * e * R >= 74 * B)
    return t1 and t2 and t3


# --- 6. Planar, prograde, outside the polar band -----------------------------------------------------


@theorem
def a_planar_prograde_pair_has_h_squared_equal_one_minus_e_squared():
    """h = sqrt(1 - e^2) cos i, and a planar orbit has cos i = +-1 (inner and outer spins both along the
    z axis; here Gamma = L - |eta|^2 > 0 and G = Theta - Gamma > 0). So h^2 = 1 - e^2."""
    h2, e2, c2 = (unknown(name) for name in ("h2", "e2", "c2"))
    with given(c2 == 1, h2 == (1 - e2) * c2):
        return show(h2 == 1 - e2)


@theorem
def outside_the_polar_band_when_eta_is_small_enough():
    """With e^2 <= 4 N and N Theta^3 <= rho^2: if Theta^3 (1 - delta^2) > 4 rho^2 then
    h^2 = 1 - e^2 > delta^2. (The band Z_delta = {h^2 <= delta^2} of m1o-quadrupole-secular-classification.)"""
    N, Th3, rho2, dl2, e2 = (unknown(name) for name in ("N", "Th3", "rho2", "dl2", "e2"))
    with given(
        Th3 > 0, N >= 0, e2 <= 4 * N, N * Th3 <= rho2, Th3 * (1 - dl2) > 4 * rho2
    ):
        return show(1 - e2 > dl2, using=[4 * N * Th3 <= 4 * rho2, 4 * N * Th3 < Th3 * (1 - dl2)])


@theorem
def a_planar_orbit_is_outside_every_inclination_band_below_a_right_angle():
    """Band of half-width delta around the polar plane: cos^2 i <= sin^2 delta. For a planar orbit
    cos^2 i = 1. It is outside iff sin^2 delta < 1, that is delta < pi/2."""
    s2 = unknown("s2")
    with given(s2 < 1):
        return show(1 > s2)


@main
def run():
    print("exact algebra of the GMPS dictionary checked; the orbit statements are named sorries")


# --- Not shown. Named sorries. -------------------------------------------------------------------------


@theorem
def x_orbits_stay_uniformly_in_the_regime():
    """Every orbit of the invariant set X of GMPS Theorem 1.4, for all time, has |eta| and |xi| at most
    rho Theta^(-3/2) + C Theta^(-3) ln Theta, |L - L0| <= eps L0, and scaled far radius at least G^2/4 with
    G = Theta - L + eta xi >= Theta - 3. Read: Theorems 4.3 (36), 4.5, 4.7, section 5.1 (L - L0 =
    (x^2 - y^2)/(2 nu)), section 6. Not read: sections 7 to 12, where the global legs are shown to stay near the
    unperturbed homoclinic (r_tilde = G0^2 (tau^2 + 1)/2, minimum G0^2/2) and the local passages near infinity."""
    return sorry("x_orbits_have_uniform_control_of_eta_L_and_the_far_radius")


@theorem
def a_large_symbol_means_a_far_excursion():
    """For every B there is an n_B such that an orbit of X whose symbol at some return is at least n_B has
    an excursion with R_max >= B. From Theorem 5.4 (the local map) and the strips H_n -> {p = 0}, by
    continuous dependence of the flow on a finite stretch of the orbit on W^s(E_inf), along which R -> infinity."""
    return sorry("large_symbol_gives_far_apocentre_by_continuity_on_the_stable_manifold")


@theorem
def section_radius_exceeds_S1():
    """NOT in the paper. The section Sigma_1 is at p = a in the normal form (q, p), where the scaled far
    radius is r_Sigma = 2 K0^(2/3) / a^2 (1 + O(a)), K0 = L0^3 / (4 nu). The paper takes any 0 < a <= rho and
    does not give rho in Theta. The normal form has the term 4 A x^2 with A = Theta^2/8 (sections 5.1, 10),
    so rho is of order 1/Theta and r_Sigma of order Theta^2, the same order as S1 >= 4 Theta^2, and the constants decide."""
    return sorry("the_section_can_be_placed_beyond_the_repos_S1")


@theorem
def repo_far_body_lemmas():
    """fact_what_is_left.chem.py: for R >= S1, -3K/(2R^2) <= R'' <= -K/(2R^2), so R is strictly concave
    beyond S1 and a maximal interval with R > S1 holds exactly one critical point. m2-turn-margin-formula.md:
    the jacobi split and the tide bound |tau| <= B r^2 / (4 (R - r)^3) (two textbook sorries there)."""
    return sorry("repo_lemmas_joined_by_reference")


@theorem
def the_theorems_one_three_and_one_four_of_gmps():
    """Theorem 1.3: for m0 != m1, X^- cap Y^+ is not empty for X, Y in {OS, B, PE3, HE3}. Theorem 1.4: the
    invariant set X of P^M is conjugate to the shift on N^Z times a circle. Read (statements, section 6.2)."""
    return sorry("gmps_main_theorems_quoted_from_the_paper_that_was_read")
