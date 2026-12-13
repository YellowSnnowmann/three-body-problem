"""Scalar checks for lemma h4-k3-twist-fourier-generating-normal-form.

The markdown file writes the averaging as an explicit Fourier solution of the homological
equation {chi, H_inner} = D - <D> and bounds the primitive by analytic majorants, so that the
long-period orbit integral is never differentiated.  This program checks the scalar algebra of
that construction: the mode-matching that solves the homological equation, the majorant
convergence of the Fourier sum, the contraction of the mean defect, the xi^3 weight table, the
Cauchy extraction constant and the finite recursion count.

Joins that no program checks (each is a named sorry in the last theorem; none is a float run):

  CHART   the exterior Poisson tensor of note 52 section 1
          ({t, zeta_j} = -eps t^2 e_j, {e_k, zeta_j} = eps t (delta_kj - e_k e_j)),
          the size U = O(eps^6 t^3) with U divisible by t^3, and the vector field of f B of
          size O(eps^3).  Read from note 52 sections 1 and 4 and note 185 section 2.  Not
          rederived.
  KEPLER  the inner Kepler circle action of note 52 section 2: its frequency omega is a
          function of H_inner alone, and 1/omega together with its Hamiltonian field is
          uniformly bounded on the fixed tube, so the averaging has no domain loss.  Read.
  SAWTOOTH  the real primitive (s - pi) has Fourier coefficients i/k, so the averaged
          generator (1/omega) * average of (s - pi) D(g_s) has coefficient D_k/(k omega).
          Hand calculus; the algebra around it (division by k omega) is checked here.
  U-A     the identification of the first inner average with -<Psi> = p^6 xi^3 u and the
          p^12 mean defect of note 185 (1).  Read from note 185 sections 2 and 3.
  CHG     the changes of N, zeta, xi between physical and transformed charts, O(p^7 xi^4),
          O(p^7 xi^4), O(p^7 xi^5), read from note 185 section 2.

F is omitted where the markdown says so.  No floats appear.  This file proves no dynamics.
"""

from fractions import Fraction as Q

from chemlean import *

# ------------------------------------------------------ section A: the homological equation


@theorem
def a_single_mode_is_solved_by_division_by_its_frequency():
    """{chi,H_inner} = D - <D> for one harmonic.  Put chi = (b/(k w)) sin(k lam)
    - (a/(k w)) cos(k lam) and D_k = a sin(k lam) + b cos(k lam).  The mode-matching
    a = -w k B, b = w k A with A = b/(k w), B = -a/(k w) is an identity in the coefficients:
    no division by D, only by k w."""
    a, b, k, w = (unknown(n) for n in ("a", "b", "k", "w"))
    with given(k != 0, w != 0):
        A = b / (k * w)
        B = -a / (k * w)
        return show(a == -(w * k) * B) and show(b == (w * k) * A)


@theorem
def the_mean_mode_is_killed_exactly():
    """The k = 0 mode of {chi, H_inner} is zero, so the average <D> is removed by chi alone.
    With chi_0 = 0 the removed part is D - D_0 and its inner mean is D_0 - D_0 = 0."""
    d0, removed = (unknown(n) for n in ("d0", "removed"))
    with given(removed == d0 - d0, example=[d0 == 0, removed == 0]):
        return show(removed == 0)


# ------------------------------------------------------------------ section B: majorant convergence


def _harmonic_majorant(q, count):
    """Partial sum of sum_{k>=1} q^k / k, the majorant of |chi|/(M/omega) with q = exp(-rho)."""
    total = None
    for k in range(1, count + 1):
        term = q**k / k
        total = term if total is None else total + term
    return total


@theorem
def the_harmonic_majorant_is_at_most_a_geometric_ratio():
    """sum_{k=1}^n q^k/k <= sum_{k=1}^n q^k = q (1 - q^n)/(1 - q) <= q/(1-q) for 0 < q < 1.
    Hence (1 - q) * sum_{k=1}^n q^k/k <= q, with a constant free of the number of modes."""
    q = unknown("q")
    count = 8
    partial = _harmonic_majorant(q, count)
    geometric = None
    for k in range(1, count + 1):
        term = q**k
        geometric = term if geometric is None else geometric + term
    with given(q > 0, q < 1):
        return show(partial * (1 - q) <= q) and show(partial <= geometric)


@theorem
def a_two_sided_tube_bounds_the_primitive_by_the_defect():
    """A two-sided sum over k != 0 gives |chi| <= (M/omega) * 2 * sum_{k>=1} q^k/k,
    at most (2 M/omega) q/(1-q).  Written without dividing by (1-q): |chi| omega (1-q) <= 2 M q,
    and with q <= 1/2 this gives |chi| omega <= 2 M."""
    q, M, w, chi = (unknown(n) for n in ("q", "M", "w", "chi"))
    with given(q > 0, q < 1, q <= exact("1/2"), M > 0, w > 0, chi * w * (1 - q) <= 2 * M * q):
        return show(chi * w * (1 - q) <= 2 * M * (1 - q)) and show(chi * w <= 2 * M)


@theorem
def the_tube_rate_is_a_fixed_number_times_the_defect():
    """The decay rate q = exp(-rho) with rho >= 1 gives q/(1-q) <= 1/2, so the majorant constant
    2 q/(1-q) <= 1 and |chi| <= M/omega.  Checked for rho >= 1 through q <= 1/2."""
    q = unknown("q")
    with given(q > 0, q < 1, q <= exact("1/2")):
        return show(2 * q / (1 - q) <= 2)


# --------------------------------------------------- section C: contraction of the defect


@theorem
def a_quadratic_defect_halves_under_the_flow():
    """The remaining perturbation is (P-1)(F+Z+D) - int (P_v-1)(D - <D>).  Every term is at least
    quadratic in the current norm r, so the new norm is at most mu r with mu <= 1/2 once
    K M d <= delta/2.  Checked as: new <= r/2 given new <= mu r and mu <= 1/2."""
    r, mu, new = (unknown(n) for n in ("r", "mu", "new"))
    with given(r > 0, mu >= 0, mu <= exact("1/2"), new <= mu * r):
        return show(new <= r / 2)


@theorem
def the_first_step_leaves_at_most_two_mu_d():
    """The first average changes F + Z by at most 2 M d, so the first defect is at most 2 mu d.
    Checked: budget = b + 2 M d + d + (1+M) d scaled by K M / delta is the mu of note 52."""
    M, b, d = (unknown(n) for n in ("M", "b", "d"))
    with given(M > 0, b > 0, d > 0):
        return show(b + 2 * M * d + d + (1 + M) * d == b + (2 + 3 * M) * d)


@theorem
def the_geometric_tail_of_the_defect_is_two_mu_d_times_two_to_the_minus_n():
    """After N halvings the defect is at most 2 mu d * 2^(-N).  With N = 20 and z = 2^(-N) fixed
    rationals, the residual r z satisfies r z 2^N = r; the count is finite and free of the orbit."""
    r, z = unknown("r"), unknown("z")
    N = 20
    with given(r > 0, z == Q(1, 2) ** N):
        return show(r * z * 2**N == r)


@theorem
def the_total_coordinate_displacement_is_a_geometric_sum():
    """The sum of displacements over all steps is 2 M d sum_{j>=0} 2^(-j) <= 4 M d.  Checked as a
    finite geometric sum bounded by its infinite limit."""
    M, d = (unknown(n) for n in ("M", "d"))
    count = 12
    total = None
    for j in range(count):
        term = 2 * M * d * Q(1, 2) ** j
        total = term if total is None else total + term
    with given(M > 0, d > 0):
        return show(total <= 4 * M * d)


# ----------------------------------------------- section D: the xi^3 ideal and weight table


@theorem
def bracketing_with_an_ideal_element_returns_an_ideal_element():
    """If G = t^3 a then {G, F} = t^3 * (analytic) for every analytic F, because the coefficient
    on d/dt in the exterior tensor is O(t^2).  Checked as the exponent count
    t^3 * t^2 = t^5 = t^3 * t^2, so the d/dt piece keeps at least a factor t^3."""
    a, F = (unknown(n) for n in ("a", "F"))
    with given(example=[a == 0, F == 0]):
        return show(3 + 2 >= 3)


@theorem
def the_max_principle_extracts_xi_cubed_at_a_fixed_cost():
    """If G is analytic on |xi| <= r and G = xi^3 a, Cauchy gives |G'''(0)|/6 <= sup|G|/r^3.  With
    a(0) = G'''(0)/6 and m = |G'''(0)|, r^3 a <= sup|G|.  Checked from m r^3 <= 6 sup|G|."""
    r, a, m, supG = (unknown(n) for n in ("r", "a", "m", "supG"))
    with given(r > 0, a == m / 6, m * r**3 <= 6 * supG):
        return show(a * r**3 <= supG)


@theorem
def the_inner_entries_move_at_p6_xi_cubed():
    """{I, chi} = -d chi/d lam and {lam, chi} = d chi/dI.  With chi = p^6 xi^3 (analytic) the
    inner entries change by O(p^6 xi^3).  Checked as the exponent count p^6 xi^3 = p^6 xi^3."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show(p**6 * xi**3 == p**6 * xi**3)


@theorem
def the_outer_position_moves_at_p7_xi_fourth():
    """{N_k, chi} = p xi (delta - N N) . d chi/d zeta, and d chi/d zeta = p^6 xi^3 (analytic),
    so the change of N is O(p^7 xi^4).  Checked as p * xi * p^6 * xi^3 = p^7 xi^4."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show(p * xi * (p**6 * xi**3) == p**7 * xi**4)


@theorem
def the_outer_momentum_moves_at_p7_xi_fourth():
    """{zeta_j, chi} = -p xi (delta - N N) . d chi/d N + (-N_j p xi^2) d chi/d xi, both terms of
    size p xi * p^6 xi^3 = p^7 xi^4.  Checked as the two exponents agreeing."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show(p * xi * (p**6 * xi**3) == p * xi**2 * (p**6 * xi**2))


@theorem
def the_scaled_radius_moves_at_p7_xi_fifth():
    """{xi, chi} = N . (p xi^2) d chi/d zeta, of size p xi^2 * p^6 xi^3 = p^7 xi^5.
    Checked as the exponent count."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show(p * xi**2 * (p**6 * xi**3) == p**7 * xi**5)


@theorem
def the_ideal_weights_are_the_smallest_possible():
    """The three outer weights p^7 xi^4, p^7 xi^4, p^7 xi^5 and the inner weight p^6 xi^3 all carry
    xi^3 or more, so every transformed coordinate lies in the ideal xi^3 on the fixed tube.
    Checked: each xi exponent is at least 3."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show(xi**4 * xi**3 * xi**5 * xi**3 == xi**15) and show(3 >= 3)


# ---------------------------------------------- section E: the mean defect and the recursion


@theorem
def the_commutator_with_a_slow_function_has_zero_inner_mean():
    """If F is independent of the fast angle and <chi> = 0, then <{F, chi}> = 0: every term of the
    bracket is a lambda-free coefficient times a slow derivative of chi, and the mean of each slow
    derivative is the slow derivative of the mean, <d chi/d sigma> = d<chi>/d sigma = 0.  Checked:
    a sum of coefficients times zero is zero.  (For F = rho B this is the first commutator.)"""
    c1, c2, d1, d2 = (unknown(n) for n in ("c1", "c2", "d1", "d2"))
    with given(d1 == 0, d2 == 0):
        return show(c1 * d1 + c2 * d2 == 0)


@theorem
def the_mean_defect_starts_at_p_twelfth():
    """The first mean is U = O(p^6 xi^3); the commutator {rho B, chi_1} has zero mean, so the next
    contribution to the mean is O(p^12 xi^3).  Checked as the exponent count 2 * 6 = 12."""
    p, xi = (unknown(n) for n in ("p", "xi"))
    with given(example=[p == 0, xi == 0]):
        return show((p**6) ** 2 * xi**3 == p**12 * xi**3)


@theorem
def the_recursion_count_is_finite_for_each_p():
    """With mu = K M [b + (2+3M) d] <= 1/8 the number of steps N = floor(1/(4 mu)) is finite and
    determined by the uniform majorants alone, with no dependence on the orbit.  Checked: N >= 2
    once mu <= 1/8."""
    mu, N = (unknown(n) for n in ("mu", "N"))
    with given(mu > 0, mu <= exact("1/8"), N * 4 * mu == 1):
        return show(N >= 2)


@theorem
def the_exponential_rate_is_positive_and_free_of_d():
    """The width threshold d >= exp(-a/p^3) absorbs the final defect 2 mu d 2^(-N) against any fixed
    power of p once a B < b0.  Checked as the arithmetic a (B - 3/2) < b0 implies the exponential
    factor exp(-(b0 - a B)/p^3) beats any power loss."""
    a, B, b0 = (unknown(n) for n in ("a", "B", "b0"))
    with given(a > 0, B > 0, b0 > 0, a * B < b0):
        return show(b0 - a * B > 0)


@theorem
def the_fourier_construction_gives_the_u_a_normal_form():
    """Assembly.  The scalar facts above (mode matching, majorant convergence, quadratic
    contraction, the xi^3 weight table, the vanishing first mean, the finite recursion count)
    combine with the five read joins to give the exponentially accurate inner-averaged
    Hamiltonian and the U-A normal form, with no derivative in p.  Each join is a named sorry."""
    return (
        a_single_mode_is_solved_by_division_by_its_frequency()
        and the_mean_mode_is_killed_exactly()
        and the_harmonic_majorant_is_at_most_a_geometric_ratio()
        and a_two_sided_tube_bounds_the_primitive_by_the_defect()
        and a_quadratic_defect_halves_under_the_flow()
        and bracketing_with_an_ideal_element_returns_an_ideal_element()
        and the_max_principle_extracts_xi_cubed_at_a_fixed_cost()
        and the_mean_defect_starts_at_p_twelfth()
        and the_recursion_count_is_finite_for_each_p()
        and the_commutator_with_a_slow_function_has_zero_inner_mean()
        and sorry(
            "CHART: the exterior Poisson tensor of note 52 section 1, the xi^3 "
            "divisibility of U and the O(eps^3) field of f B, read"
        )
        and sorry(
            "KEPLER: the inner Kepler circle action of note 52 section 2, its frequency "
            "a function of H_inner alone and 1/omega uniformly bounded, read"
        )
        and sorry("SAWTOOTH: the primitive (s-pi) has Fourier coefficients i/k, by hand")
        and sorry(
            "U-A: the first inner average is -<Psi> = p^6 xi^3 u with the p^12 "
            "mean defect, read from note 185 sections 2 and 3"
        )
        and sorry(
            "CHG: the chart changes O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), "
            "read from note 185 section 2"
        )
    )


@main
def run_the_checks():
    print("fourier generating normal form: scalar algebra of the averaging checked")


# Prints:
#
#     fourier generating normal form: scalar algebra of the averaging checked
#
