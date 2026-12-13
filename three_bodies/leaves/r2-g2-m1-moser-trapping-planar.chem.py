"""Exact checks for r2-g2-m1-moser-trapping-planar (md in the same folder).

The claim of the task is refuted as an abstract statement.  This program checks the algebra of the
counterexample, of the finite-horizon lemma, of the commutator obstruction, and of the closed forms
of the two excursion integrals.

Joins by reading (no program checks them; the proofs are in the md):
  J1. The map T_n of the counterexample is a kick (time-t flow of a Hamiltonian V(g)) followed by the
      shear (time-tau flow of G^2/2).  That each is exact symplectic is read off the formulas
      (md section 3).  The program checks only the recursion and the energy count.
  J2. C^l closeness of T_n to the shear: the difference is (tau^2 s(g), tau^3 s(g)) with s = sin.  The
      derivative bounds of sin are read, not checked.
  J3. The telescoping lemma of md section 4 uses a mean value step in G.  Only the algebraic identity
      under it is checked.
  J4. The sizes of the swept angle and of the quadrupole kick (md section 6) are taken from
      r2-g2-m1-planar-slow-reduction section 8, which says they are hand sizes and not proved.
      The closed forms of the two time integrals along the radial arc are checked here.
  J5. Backward error analysis to order K, the riemann sum along a shearing orbit, the fibred KAM
      theorem and the Moser twist theorem are named sorries.
No float is used.
"""

from fractions import Fraction

from chemlean import *

tau, G0, g0, n = unknown("tau"), unknown("G0"), unknown("g0"), unknown("n")
Gn, G1, G2 = unknown("Gn"), unknown("G1"), unknown("G2")
x, mu, nu, s = unknown("x"), unknown("mu"), unknown("nu"), unknown("s")
F1, U1, F2, U2 = unknown("F1"), unknown("U1"), unknown("F2"), unknown("U2")
wG, wg, vG = unknown("wG"), unknown("wg"), unknown("vG")
k = unknown("k")


# ------------------------------------------------------------------ 1. the counterexample orbit


def G_closed(n_, G0_, tau_):
    return G0_ + n_ * tau_**2


def g_closed(n_, G0_, g0_, tau_):
    return g0_ + tau_ * (n_ * G0_ + tau_**2 * n_ * (n_ + 1) / 2)


@theorem
def kick_then_shear_orbit_obeys_the_recursion():
    """Kick G' = G + tau^2 (sin = 1 on the chosen phase), then shear g'' = g + tau G'.
    The closed forms G_n = G0 + n tau^2 and g_n = g0 + tau (n G0 + tau^2 n (n+1)/2) satisfy
    G_{n+1} = G_n + tau^2 and g_{n+1} = g_n + tau G_{n+1}, and start at (G0, g0)."""
    ok1 = G_closed(n + 1, G0, tau) == G_closed(n, G0, tau) + tau**2
    ok2 = g_closed(n + 1, G0, g0, tau) == g_closed(n, G0, g0, tau) + tau * G_closed(n + 1, G0, tau)
    ok3 = G_closed(0, G0, tau) == G0 and g_closed(0, G0, g0, tau) == g0
    return show(ok1) and show(ok2) and show(ok3)


@theorem
def energy_change_along_the_orbit():
    """With H = G^2/2: H(x_n) - H(x_0) = n tau^2 G0 + n^2 tau^4 / 2.  Linear in n, so unbounded."""
    return G_closed(n, G0, tau) ** 2 / 2 - G0**2 / 2 == n * tau**2 * G0 + n**2 * tau**4 / 2


@theorem
def exit_from_the_strip_costs_three_eighths():
    """Start at G0 = 1/2.  Once G >= 1, H = G^2/2 has risen by at least 3/8 = 1/2 - 1/8."""
    with given(Gn >= 1):
        return show(Gn**2 / 2 - Fraction(1, 8) >= Fraction(3, 8))


@theorem
def exit_step_count():
    """With G0 = 1/2 and n >= 1/(2 tau^2), G_n = 1/2 + n tau^2 >= 1.  So about S^3 steps exit the strip."""
    with given(tau > 0, n * tau**2 >= Fraction(1, 2)):
        return show(Fraction(1, 2) + n * tau**2 >= 1)


@theorem
def closeness_to_the_shear_is_order_tau_squared():
    """T_n - shear = (tau^2 s, tau^3 s) with |s| <= 1.  For 0 < tau <= 1 each coordinate is at most
    tau^2 and the pair is at most 2 tau^2 in the sum norm.  With tau = c S^(-3/2): 2 c^2 S^-3."""
    with given(tau > 0, tau <= 1):
        return show(tau**2 + tau**3 <= 2 * tau**2)


@theorem
def one_step_already_breaks_S_to_minus_K():
    """After one step H changes by G0 tau^2 + tau^4/2 > 0.  With tau^2 = c^2 S^-3 this is of order S^-3,
    which exceeds C S^-K for every K > 3 and large S.  (Only H~ = H is tested here.)"""
    with given(tau > 0, G0 > 0):
        return show(G_closed(1, G0, tau) ** 2 / 2 - G0**2 / 2 > 0)


@theorem
def a_modified_conserved_quantity_close_to_H_cannot_help():
    """If |F - H| <= 1/16 then F rises by at least 3/8 - 2/16 = 1/4 between G = 1/2 and G = 1.
    Arithmetic of that step."""
    return show(Fraction(3, 8) - 2 * Fraction(1, 16) == Fraction(1, 4))


# ------------------------------------------------------------------ 2. a convergent sequence still drifts


@theorem
def square_root_sum_comparison():
    """Amplitudes a_k = (k+1)^(-1/2) tend to 0, yet sum a_k diverges.  With p = sqrt(m), q = sqrt(m+1),
    p^2 = m, q^2 = m+1: q - p = 1/(q+p) and 2p <= q + p, so 1/p >= 2 (q - p).  Summing telescopes to
    2 (sqrt(N+1) - 1).  Here the algebraic core: (m + 1/2)^2 - m (m + 1) = 1/4 >= 0."""
    m = unknown("m")
    return (m + Fraction(1, 2)) ** 2 - m * (m + 1) == Fraction(1, 4)


@theorem
def inverse_square_root_step():
    """Given p^2 = m, q^2 = m + 1, p > 0, q > 0:  (q - p)(q + p) = 1."""
    p, q = unknown("p"), unknown("q")
    with given(p * p == s, q * q == s + 1):
        return show((q - p) * (q + p) == 1)


# ------------------------------------------------------------------ 3. finite-horizon lemma (algebra)


@theorem
def one_degree_of_freedom_difference_of_energies():
    """H = G^2/2: H(G2) - H(G1) = (G2 - G1)(G2 + G1)/2.  With |G1|, |G2| <= Lam this is at most
    Lam |G2 - G1|, the step in the finite-horizon lemma (the mean value step)."""
    return G2**2 / 2 - G1**2 / 2 == (G2 - G1) * (G2 + G1) / 2


# ------------------------------------------------------------------ 4. commutator obstruction


def pb(AG, Ag, BG, Bg):
    """Poisson bracket {A, B} = A_G B_g - A_g B_G of two functions given by their partials at a point."""
    return AG * Bg - Ag * BG


@theorem
def bracket_of_two_combinations_is_a_determinant_times_the_bracket():
    """A_i = F_i w + U_i v with v = v(G) (so v_g = 0).  Partials: A_G = F w_G + U v_G, A_g = F w_g.
    Then {A_1, A_2} = (F1 U2 - U1 F2) {w, v} with {w, v} = - w_g v_G."""
    A1G, A1g = F1 * wG + U1 * vG, F1 * wg
    A2G, A2g = F2 * wG + U2 * vG, F2 * wg
    lhs = pb(A1G, A1g, A2G, A2g)
    return lhs == (F1 * U2 - U1 * F2) * (-wg * vG)


@theorem
def equal_ratios_commute():
    """If F1 U2 = U1 F2 then {A_1, A_2} = (F1 U2 - U1 F2)(-w_g v_G) = 0."""
    with given(F1 * U2 == U1 * F2):
        return show((F1 * U2 - U1 * F2) * (-wg * vG) == 0)


@theorem
def different_ratios_do_not_commute_at_a_point():
    """Converse, with w_g v_G != 0: if F1 U2 != U1 F2 the bracket is nonzero (product of nonzero numbers).
    Concrete case from section 5 (F1 = F2 = 1, U1 = 5/2, U2 = 2, w_g v_G = 1): F1 U2 - U1 F2 = -1/2 != 0."""
    return 1 * 2 - Fraction(5, 2) * 1 != 0


# ------------------------------------------------------------------ 5. closed forms along the radial arc
# With x = R/M, mu = S/M and s^2 = 1 - x (radial outer arc, R'^2 = 2 M0 (1/R - 1/M)):
#   int x^(-3/2) (1-x)^(-1/2) dx = -2 s x^(-1/2),   int x^(-5/2) (1-x)^(-1/2) dx = -(2/3) s (1 + 2x) x^(-3/2).


@theorem
def antiderivative_of_the_swept_angle_integrand():
    """F2(x) = -2 s x^(-1/2) with s^2 = 1 - x.  F2' = x^(-1/2) / s + s x^(-3/2).  So x^(3/2) s F2' =
    x + s^2 = 1: F2' = x^(-3/2) (1-x)^(-1/2)."""
    with given(s * s == 1 - x):
        return show(x + s * s == 1)


@theorem
def antiderivative_of_the_quadrupole_integrand():
    """F3(x) = -(2/3) s (1 + 2x) x^(-3/2), s^2 = 1 - x.  x^(5/2) s F3' = 1, the identity
    -(2/3) [ -x (1 + 2x)/2 + (1 - x)(-(3/2)(1 + 2x) + 2x) ] = 1 (same as radial_antiderivative of
    r2-g2-m1-leg-is-secular-flow with rho = 1)."""
    inner = -x * (1 + 2 * x) / 2 + (1 - x) * (-Fraction(3, 2) * (1 + 2 * x) + 2 * x)
    return -Fraction(2, 3) * inner == 1


def swept(mu_):
    """mu^(1/2) times int_mu^1 x^(-3/2) (1-x)^(-1/2) dx = 2 s, with s = sqrt(1 - mu)  (F2(1) = 0)."""
    return 2


def quad_factor(mu_):
    """mu^(3/2) times int_mu^1 x^(-5/2) (1-x)^(-1/2) dx = (2/3) s (1 + 2 mu)  (F3(1) = 0)."""
    return Fraction(2, 3) * (1 + 2 * mu_)


@theorem
def the_two_integrals_have_a_mu_dependent_ratio():
    """Both carry the same factor s = sqrt(1-mu), so the ratio swept / quadrupole (after the powers of
    mu are taken out) is 2 / ((2/3)(1 + 2 mu)) = 3 / (1 + 2 mu).  It is strictly decreasing in mu:
    3/(1+2 mu) - 3/(1+2 nu) = 6 (nu - mu) / ((1 + 2 mu)(1 + 2 nu))."""
    with given(mu > 0, nu > 0):
        r1 = swept(mu) / quad_factor(mu)
        ok_form = r1 == 3 / (1 + 2 * mu)
        ok_diff = 3 / (1 + 2 * mu) - 3 / (1 + 2 * nu) == 6 * (nu - mu) / ((1 + 2 * mu) * (1 + 2 * nu))
        return show(ok_form) and show(ok_diff)


@theorem
def ratio_at_three_arc_shapes_is_not_constant():
    """mu = 1/10, 1/4, 1/2: the ratio is 5/2, 2, 3/2.  Not constant."""
    vals = [swept(m) / quad_factor(m) for m in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2))]
    return vals == [Fraction(5, 2), 2, Fraction(3, 2)]


@theorem
def the_box_K_keeps_mu_away_from_zero():
    """From 1/M >= (1/S)(1 - c/M0) (planar-slow-reduction section 2) and c <= c_+ < M0:
    mu = S/M >= 1 - c_+/M0 > 0 in the proof's own box.  Algebra: 1 - c/M0 >= 1 - c_+/M0 for c <= c_+."""
    c, cp, M0 = unknown("c"), unknown("cp"), unknown("M0")
    with given(M0 > 0, c <= cp):
        return show(1 - c / M0 >= 1 - cp / M0)


# ------------------------------------------------------------------ the unshown steps


@theorem
def backward_error_analysis_to_order_K():
    """For a family T(mu, tau) smooth in tau, exact symplectic and equal to the time-tau map of H at
    tau = 0, there are Hamiltonians H_j(mu) with T = exp(tau X_{H + tau H_2 + ... + tau^(K-1) H_K}) + O(tau^(K+1))
    in C^l for l large.  Textbook (Hairer, Lubich, Wanner), recalled, not read."""
    return sorry("backward error analysis for a smooth family of exact symplectic maps near the identity, to every order K")


@theorem
def riemann_sum_along_a_shearing_orbit():
    """For D Lipschitz on T x [G-, G+], an orbit whose angle advances by tau omega(G) + O(tau^2) per step
    with omega bounded below: sum_{n<N} D(G_n, g_n) >= N (mean_g D - C (tau + N tau^2 + 1/(N tau))).  Used for the
    necessity statement of md section 5; the proof is a Riemann sum with mesh tau omega."""
    return sorry("Riemann sum of a Lipschitz function along a monotone shearing orbit, with the slow drift of G")


@theorem
def action_angle_form_on_the_annulus():
    """A function H on the annulus with no critical point and compact closed level curves has action-angle
    coordinates (I, theta), H = H(I).  Textbook (Arnold-Liouville in one degree of freedom)."""
    return sorry("one degree of freedom action-angle coordinates on the annulus, with C^l dependence")


@theorem
def fibred_invariant_tori_for_quasi_periodic_forcing():
    """Barrier curves for T(mu(theta)) with theta -> theta + alpha, alpha Diophantine, small forcing
    (Cheng-Wang, not read; Herman 1983 not read)."""
    return sorry("fibred KAM for quasi-periodically forced twist maps, with the explicit M -> tau dependence")


@theorem
def planar_swept_angle_and_kick_sizes():
    """The leading planar reduced map g' -> g' - Delta phi(G; mu), G -> G - k(mu) sin(2 g') with
    Delta phi = h int R^-2 dt and k = const int R^-3 dt (planar-slow-reduction section 8, hand sizes,
    not proved there)."""
    return sorry("the two leading terms of the planar excursion map and their weights (sections 8 of the planar reduction leaf)")
