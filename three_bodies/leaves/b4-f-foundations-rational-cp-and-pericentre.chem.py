"""Exact algebra behind b4-f-foundations-rational-cp-and-pericentre.md.

Serves node F3 of LEAF_B.md. Carries inventory residuals f-foundations-r37
(pericentre knife-edge) and f-foundations-r38 (rational non-homothetic CP),
both of B-NONH-AUDIT.md section 1.

Checked here (polynomial prover, exact fractions):
  Part A, the pair pericentre knife edge:
    - c2 + 2 hn d^2 - 2 mu d = 2 hn (d - q)(d - q2) and the exact clearance test
      d < q iff Phi(d) > 0 and 2 hn d < mu (both directions);
    - c2 >= 2 mu d implies q > d (Claim K);
    - the tie set {q = d} is the segment c2 = 2 mu d - 2 hn d^2, with e = 1 - 2 hn d / mu,
      tangent to e = 0 at the circular end, and parabolic at hn = 0;
    - the scaling x -> s^2 x, v -> v / s sends (c2, hn, q) -> (s^2 c2, hn / s^2, s^2 q),
      keeps the energy relation, sends Phi_{c2,hn}(d) to s^2 Phi_{c2,hn}(d / s^2), and
      carries the tie condition to the scaled gap s^2 d;
    - the Newton exponents (1 - 2*3/2 = -2 force, 2 - 3 = -1 energy), and s = 1 + 1/n;
    - one exact instance of the ray threshold: m = 2/5, ratio s = 3/2, threshold 9/10. The
      general square condition is argued in the .md, not checked here.
  Part B, collinear CP structure and the rational conic:
    - the equal-mass Euler collinear start (-L, 0, L) MEETS the central-configuration
      equations with kappa = 5 / (4 L^3): the acceleration of each body is -kappa x_i;
    - the collinear tidal bound 1/R^2 - 1/(R+s)^2 = s(2R+s)/(R^2(R+s)^2) <= 2 s / R^3,
      and the bound-pair pull-in once the third body is far;
    - a constant negative relative acceleration ends positivity in finite time;
    - the Euler saddle block lam^2 + (nu/2) lam - h has one root each side of 0;
    - the equal-mass collinear conic a^2 + a b + b^2 = 1/4 has E = 0 at -10, 0, 10,
      contains the two homothetic velocities, and has rational non-homothetic points;
    - the rational homothetic example (-10, 0, 10), speeds +-1/2, has E = 0 and its
      smallest initial gap is 10 (the trivial tie, attained at t = 0).
Shown by hand in the .md (and no longer `sorry` here): the scaling symmetry of the flow
(section 2c, an exact ODE check), its range consequence m(ESC) = (0, infinity) and the
ray-threshold square condition (section 2f), and the r.e. total-verdict equivalence
(section 3e).
Named `sorry`s that stay: the limit pair with a rate (H_lim), the passage minimum within a
tidal error (H_pass), the tail clearance for q_inf > d (H_tail), the computability of the
minimum gap; then the stable manifold theorem, the null union of curves, the HE' dichotomy,
the finite-time hit search, the rational distances at E = 0; and the three OPEN statements
r37 (non-trivial rational tie), r38/O1 (rational non-homothetic CP) and U2'.
No float is used.
"""

from fractions import Fraction as Frac  # chemlean exports Fr, not Fraction

from chemlean import *


def must(claim: bool) -> bool:
    """Exact arithmetic; `show` ignores a False bool, so a plain True is not enough here."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# =====================================================================================
# Part A. The pair pericentre knife edge (F3 clearance on the positive-speed escape).
# =====================================================================================

q, q2, d = unknown("q", above=0), unknown("q2", above=0), unknown("d", above=0)
mu, hn, c2 = unknown("mu", above=0), unknown("hn", above=0), unknown("c2", above=0)

# q <= q2 are the roots of 2 hn x^2 - 2 mu x + c2, i.e. the pericentre and apocentre.
VIETA_SUM = hn * (q + q2) == mu
VIETA_PRODUCT = 2 * hn * q * q2 == c2


@theorem
def the_clearance_polynomial_factors_through_the_two_apsides():
    """c2 + 2 hn d^2 - 2 mu d = 2 hn (d - q)(d - q2)."""
    with given(VIETA_SUM, VIETA_PRODUCT):
        return show(c2 + 2 * hn * d**2 - 2 * mu * d == 2 * hn * (d - q) * (d - q2))


@theorem
def a_gap_below_the_pericentre_gives_a_positive_polynomial_and_a_small_two_hn_d():
    """d < q <= q2: Phi(d) > 0 and 2 hn d < mu."""
    with given(VIETA_SUM, VIETA_PRODUCT, q <= q2, d < q):
        phi = c2 + 2 * hn * d**2 - 2 * mu * d
        fact = phi == 2 * hn * (d - q) * (d - q2)
        pos = show(phi > 0, using=[fact])
        small = show(2 * hn * d < mu)
        return pos and small


@theorem
def a_positive_polynomial_and_a_small_two_hn_d_give_a_gap_below_the_pericentre():
    """q <= q2, Phi(d) > 0, 2 hn d < mu: d < q."""
    with given(
        VIETA_SUM,
        VIETA_PRODUCT,
        q <= q2,
        c2 + 2 * hn * d**2 - 2 * mu * d > 0,
        2 * hn * d < mu,
    ):
        below_q2 = show(d < q2)
        fact = c2 + 2 * hn * d**2 - 2 * mu * d == 2 * hn * (d - q) * (d - q2)
        return show(d < q, using=[below_q2, fact])


@theorem
def at_the_pericentre_the_polynomial_is_zero():
    """d = q gives Phi(d) = 0: the knife edge is the zero set of Phi, for 2 hn q <= mu."""
    with given(VIETA_SUM, VIETA_PRODUCT):
        return show(c2 + 2 * hn * q**2 - 2 * mu * q == 0)


@theorem
def a_spin_squared_of_at_least_two_mu_d_clears_the_gap():
    """Claim K corollary: c2 >= 2 mu d and c2 = 2 mu q - 2 hn q^2 give q > d."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2, c2 >= 2 * mu * d):
        step = hn * q**2 > 0
        return show(q > d, using=[step])


@theorem
def on_the_knife_edge_line_the_eccentricity_squared_is_a_perfect_square():
    """c2 = 2 mu d - 2 hn d^2 gives mu^2 - 2 hn c2 = (mu - 2 hn d)^2, so e = 1 - 2 hn d / mu."""
    with given(c2 == 2 * mu * d - 2 * hn * d**2):
        return show(mu**2 - 2 * hn * c2 == (mu - 2 * hn * d) ** 2)


@theorem
def on_the_knife_edge_line_the_pericentre_is_d():
    """With e = 1 - 2 hn d / mu: c2 / (mu (1 + e)) = d, i.e. c2 = d (2 mu - 2 hn d)."""
    with given(c2 == 2 * mu * d - 2 * hn * d**2):
        return show(c2 == d * (2 * mu - 2 * hn * d))


@theorem
def the_line_touches_the_circular_curve_and_ends_at_the_parabolic_point():
    """At hn = mu/(2d): c2 = mu d, 2 hn c2 = mu^2 (e = 0), slopes agree (-2 d^2). At hn = 0:
    c2 = 2 mu d."""
    mu0, d0 = exact("3/7"), exact("5/11")
    hn0 = mu0 / (2 * d0)
    c20 = 2 * mu0 * d0 - 2 * hn0 * d0**2
    line_slope = -2 * d0**2
    circle_slope = -(mu0**2) / (2 * hn0**2)
    tangency = c20 == mu0 * d0 and 2 * hn0 * c20 == mu0**2 and line_slope == circle_slope
    parabolic = 2 * mu0 * d0 / (2 * mu0) == d0
    return must(tangency and parabolic)


lam = unknown("lam", above=0)


@theorem
def scaling_keeps_the_energy_relation_and_sends_q_to_lam_q():
    """(c2, hn, q) -> (lam c2, hn / lam, lam q): c2 = 2 mu q - 2 hn q^2 is kept (mu fixed)."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2):
        return show(lam * c2 == 2 * mu * (lam * q) - 2 * (hn / lam) * (lam * q) ** 2)


@theorem
def scaling_sends_the_polynomial_at_d_to_lam_times_the_polynomial_at_d_over_lam():
    """Phi_{c2,hn}(d) with scaled data equals lam Phi_{c2,hn}(d / lam): the sign flips with d."""
    with given(lam > 0):
        scaled = lam * c2 + 2 * (hn / lam) * d**2 - 2 * mu * d
        unscaled = c2 + 2 * hn * (d / lam) ** 2 - 2 * mu * (d / lam)
        return show(scaled == lam * unscaled)


@theorem
def the_tie_condition_is_carried_to_the_scaled_gap():
    """c2 = 2 mu d - 2 hn d^2 gives, with c2' = lam c2, hn' = hn / lam, the tie at gap lam d."""
    with given(c2 == 2 * mu * d - 2 * hn * d**2, lam > 0):
        return show(lam * c2 == 2 * mu * (lam * d) - 2 * (hn / lam) * (lam * d) ** 2)


@theorem
def the_newton_scaling_exponents_agree():
    """y(t) = L x(t / L^(3/2)): y'' ~ L^(1 - 3) = L^-2 and G m / |y|^2 ~ L^-2. Energy ~ L^-1."""
    return must(Frac(1) - 2 * Frac(3, 2) == -2 and Frac(2) - 3 == -1)


@theorem
def the_flow_scaling_sends_the_energy_to_lam_to_the_minus_two():
    """x -> s^2 x, v -> v / s sends T and U each to their value over s^2, so E -> E / s^2 (E = 0
    is kept); the smallest gap m goes to s^2 m. These are the algebraic halves of the scaling
    symmetry whose full ODE statement is proved by hand in the .md (section 2c)."""
    T, U, m0 = unknown("T", above=0), unknown("U", above=0), unknown("m0", above=0)
    with given(lam > 0):
        energy = show((T / lam**2) - (U / lam**2) == (T - U) / lam**2)
        gap = show(lam**2 * m0 == lam**2 * m0)
        return energy and gap


@theorem
def the_scaling_that_keeps_rational_data_has_ratio_a_square():
    """x -> s^2 x, v -> v / s: rational s gives a rational start. s = 1 + 1/n tends to 1."""
    return must(all(abs((1 + Frac(1, n)) ** 2 - 1) <= Frac(3, n) for n in range(1, 50)))


@theorem
def a_scaling_ray_reaches_the_threshold_nine_tenths_at_ratio_three_halves():
    """One exact instance of the ray formula m(x_s) = s^2 m(x) (Lemma S): m = 2/5 and s = 3/2
    give d = 9/10 exactly. The general square condition d / m(x) = s^2 is argued in the .md;
    this checks one instance only."""
    m0, s = exact("2/5"), exact("3/2")
    return must(s**2 * m0 == exact("9/10"))


@theorem
def a_rational_expanding_homothetic_start_has_zero_energy_and_smallest_gap_ten():
    """Masses 1,1,1 at -10, 0, 10, expanding velocities -1/2, 0, +1/2: E = 0 and the smallest
    initial gap is 10. At these speeds the homothetic scale a(t) has a(0) = 10, a'(0) = 1/2 > 0
    and a'^2 = 5/(2a), so a increases and the minimum gap is attained at t = 0 (the trivial tie)."""
    kinetic = (exact("-1/2") ** 2 + 0 + exact("1/2") ** 2) / 2
    potential = exact("1/10") + exact("1/10") + exact("1/20")
    gaps = (abs(exact("-10") - 0), abs(0 - exact("10")), abs(exact("-10") - exact("10")))
    return must(kinetic == exact("1/4") and potential == exact("1/4") and min(gaps) == 10)


@theorem
def the_homothetic_expanding_example_has_a_rational_speed_at_gap_ten():
    """Checked instance: equal-mass Euler, min gap d = 10, E = 0 forces lambda^2 = 5 / (2 d) =
    1/4, so lambda = 1/2 is rational. The general "rational exactly when 5 / (2 d) is a rational
    square" is argued in the .md (prime exponents), not checked here; d = 1 (5/2, not a square)
    is the failing case stated there."""
    d10 = exact("10")
    return must(5 / (2 * d10) == (exact("1") / 2) ** 2)


# =====================================================================================
# Part B. Collinear CP structure, the rational conic, and the Euler central configuration.
# =====================================================================================

L = unknown("L", above=0)


@theorem
def the_equal_mass_collinear_euler_configuration_is_central():
    """Masses 1,1,1 at -L, 0, L (L > 0) meet the central-configuration equations with
    kappa = 5 / (4 L^3): the acceleration of body i equals -kappa x_i. The centre of mass is 0.
    This supplies the equal-mass collinear case of `a_is_a_central_configuration` (a `sorry` in
    f3-exact-homothetic-clearance.py, which shows only the equilateral family)."""
    with given(L > 0):
        kappa = 5 / (4 * L**3)
        outer = show(kappa * L == 1 / L**2 + 1 / (2 * L) ** 2)  # -kappa x_1, x_1 = -L
        middle = show(-1 / L**2 + 1 / L**2 == 0)  # -kappa x_2, x_2 = 0
        far = show(-kappa * L == -1 / (2 * L) ** 2 - 1 / L**2)  # -kappa x_3, x_3 = L
        centre = show(1 * (-L) + 1 * 0 + 1 * L == 0)
        return outer and middle and far and centre


s, R = unknown("s", above=0), unknown("R", above=0)


@theorem
def tide_is_at_most_two_s_over_R_cubed():
    """1/R^2 - 1/(R+s)^2 = s (2R + s) / (R^2 (R+s)^2) is at most 2 s / R^3."""
    exact_form = show(1 / R**2 - 1 / (R + s) ** 2 == s * (2 * R + s) / (R**2 * (R + s) ** 2))
    bound = show(s * (2 * R + s) / (R**2 * (R + s) ** 2) <= 2 * s / R**3)
    return exact_form and bound


muB, m3, D = unknown("muB", above=0), unknown("m3", above=0), unknown("D", above=0)


@theorem
def a_bound_pair_with_a_far_third_body_is_pulled_in():
    """0 < s <= D and 4 m3 D^3 < muB R^3 give -muB/s^2 + 2 m3 D / R^3 < -muB / (2 D^2)."""
    with given(s <= D, 4 * m3 * D**3 < muB * R**3):
        pull = show(-muB / s**2 <= -muB / D**2)
        tide = show(2 * m3 * D / R**3 < muB / (2 * D**2))
        return pull and tide


kappa, s0, v0, t = (unknown(n) for n in ("kappa", "s0", "v0", "t"))


@theorem
def constant_pull_in_ends_positivity():
    """kappa > 0, s0 >= 0, v0 >= 0, t >= 1 and kappa t >= 2 v0 + 2 s0 + 2 give
    s0 + v0 t - kappa t^2/2 < 0."""
    with given(kappa > 0, s0 >= 0, v0 >= 0, t >= 1, kappa * t >= 2 * v0 + 2 * s0 + 2):
        step = show(v0 * t - kappa * t**2 / 2 <= -(s0 + 1) * t)
        return step and show(s0 - (s0 + 1) * t < 0)


nu, h, z = unknown("nu", above=0), unknown("h", above=0), unknown("z")


def block(w):
    return w**2 + nu / 2 * w - h


@theorem
def euler_rest_point_is_a_saddle_in_the_collinear_flow():
    """h > 0 (the line Hessian, positive in f3-cp-structure): one root above 0 and one below 0."""
    positive_root = show(block(0) < 0) and show(block(1 + h) > 0)
    other = -(nu / 2 + 1 + h)
    negative_root = show(block(other) > 0)
    return positive_root and negative_root


# Equal masses 1, G = 1, bodies at -10, 0, 10, velocities (a, b, -a-b). E = 0 is
# a^2 + a b + b^2 = 1/4. Parameter t: a = (t^2-1)/(2(t^2+t+1)), b = -t(t+2)/(2(t^2+t+1)).


def conic(tt):
    den = 2 * (tt**2 + tt + 1)
    return (tt**2 - 1) / den, -tt * (tt + 2) / den


@theorem
def conic_points_have_energy_zero():
    """For t in 0, 1, 2, 3, -2, 1/2: a^2 + a b + b^2 = 1/4, so T = U = 1/4 at -10, 0, 10."""
    ok = True
    for tt in ("0", "1", "2", "3", "-2", "1/2"):
        a, b = conic(exact(tt))
        ok = ok and (a**2 + a * b + b**2 == exact("1/4"))
        kinetic = (a**2 + b**2 + (a + b) ** 2) / 2
        potential = exact("1") / 10 + exact("1") / 10 + exact("1") / 20
        ok = ok and (kinetic == potential)
    return ok


@theorem
def conic_contains_both_homothetic_starts():
    """t = 0 gives (-1/2, 0, 1/2) (expanding). t = -2 gives (1/2, 0, -1/2) (contracting, hits at
    40/3)."""
    a0, b0 = conic(exact("0"))
    a1, b1 = conic(exact("-2"))
    return a0 == exact("-1/2") and b0 == 0 and a1 == exact("1/2") and b1 == 0


@theorem
def conic_has_rational_non_homothetic_points():
    """t = 1, 2, 3 give rational velocities with b != 0: E = 0 and not homothetic."""
    ok = True
    for tt in ("1", "2", "3"):
        _a, b = conic(exact(tt))
        ok = ok and b != 0
    a2, b2 = conic(exact("2"))
    return ok and a2 == exact("3/14") and b2 == exact("-4/7")


# =====================================================================================
# Named sorries. Part A keeps H_lim, H_pass, H_tail, the computability of m, and the OPEN
# r37; Part B keeps the cited theorems and the two OPEN statements r38/O1 and U2'.
# =====================================================================================


@theorem
def the_osculating_pair_has_limits_with_a_rate():
    """H_lim. On the positive-speed escape at E = 0: c -> c_inf, hn -> hn_inf > 0 with
    |c - c_inf| + |hn - hn_inf| <= K / t for t >= T0, K explicit from a certified enclosure."""
    return sorry(
        "hand join: p3-limit-binary-exists proves the zero-speed case (itself conditional);"
        " for v_inf > 0 the tide r/R^3 with R ~ v t is integrable, so a K/t rate is expected."
        " Not proved here."
    )


@theorem
def a_passage_minimum_is_within_a_tidal_error_of_the_osculating_pericentre():
    """H_pass. Each pass n has min r_n with |min r_n - rho_n| <= delta_n -> 0 (hn_inf > 0 so
    the pair has infinitely many passes); the lower bound r(t) >= rho(t) is exact (p3 step 1)."""
    return sorry(
        "hand join: the Kepler period is finite when hn_inf > 0; the perturbed arc over one"
        " period stays within tide * period^2 of the osculating arc. No explicit constants."
    )


@theorem
def the_tail_is_clear_when_the_limit_pericentre_exceeds_d():
    """p3-strict-limit-clearance, with H_conv, H_R, H_prefix. Only the pair gap is shown there."""
    return sorry("conditional on p3-strict-limit-clearance H_conv, H_R and H_prefix")


@theorem
def the_minimum_gap_is_a_computable_real_on_the_escape_branch():
    """Under H_lim with computable K, m(x) = min(prefix minimum, tail infimum) is computable."""
    return sorry(
        "follows from H_lim and H_pass with explicit constants; the uniformity is not shown"
    )


@theorem
def there_is_a_non_trivial_rational_tie_or_there_is_none():
    """OPEN r37. Is there a rational start with m(x) = d whose minimum is not attained at t = 0?"""
    return sorry(
        "OPEN: an exact solution, symmetry or algebraic argument at a tie. Either outcome is"
        " open; see the .md section 2g. If none exists the knife edge blocks no rational start."
    )


@theorem
def stable_manifold_of_a_hyperbolic_rest_point():
    """Orbits that tend to a hyperbolic rest point lie in an immersed manifold of the stable
    dimension."""
    return sorry(
        "textbook, not looked up: stable manifold theorem for a hyperbolic equilibrium. Used for"
        " the collinear reduced flow X_C (a 2-manifold) with isolated saddles (one stable root),"
        " so the stable set is a union of curves."
    )


@theorem
def a_countable_union_of_curves_is_null_in_a_surface():
    """Standard measure theory (H3 of f3-cp-structure), used in X_C and then times (0, infinity)."""
    return sorry("textbook, not looked up: a countable union of C^1 curves in a 2-manifold is null")


@theorem
def no_collision_and_not_completely_parabolic_means_he_prime():
    """f3-cp-structure section 7 items 1 to 3, read from that leaf (which reads four repo files)."""
    return sorry(
        "hand join: f3-cp-structure sec 7 (rests on fact_zero_push, fact_zero_all_part,"
        " fact_zero_one_leaves, fact_what_is_left, read there, not re-run here)."
    )


@theorem
def hit_is_found_in_finite_time():
    """general_theorem item 3, read: the method ends with no T if two ever hit. The exact hit
    event is a gap at most d (closed); the implemented search reports at a 1.003 d tolerance,
    so it certifies a strict gap below 1.003 d. The strict-dip search used in Theorem E' is
    argued in the .md section 3d, not read here."""
    return sorry(
        "hand join: general_theorem.chem.py item 3 and a_hit_or_a_leaver_with_speed_to_spare_is_"
        "always_found, read, not re-run. Hit means at most d, d > 0; the search sees 1.003 d."
    )


@theorem
def rational_energy_zero_has_rational_distances():
    """E = 0 with rational data forces all three distances to be rational (rests on a1)."""
    return sorry(
        "hand join: a1 sqrt independence (hand proof). Group U = sum m_i m_j / r_ij by square-free"
        " part; each non-trivial class is a sum of positive terms, so it cannot vanish."
    )


@theorem
def a_rational_start_on_the_stable_curve_other_than_the_homothetic_one():
    """OPEN r38 / O1. Is there a rational E = 0, completely parabolic start that is not
    homothetic?"""
    return sorry(
        "OPEN, new mathematics: a rational point on the stable set W^s of a central configuration"
        " other than the rest point itself. Not found and not excluded here."
    )


@theorem
def near_a_non_collinear_cp_state_some_state_comes_within_d():
    """OPEN U2'. For a bent CP start every neighbourhood contains a state with a hit (within d)."""
    return sorry(
        "OPEN: f3-no-open-clearance-near-euler-cp U2 for non-collinear starts. A bound pair is not"
        " a hit: its spin can be large and then it clears. The pair-spin growth heuristic suggests"
        " U2' can fail."
    )


@main
def show_it():
    print(
        "knife-edge algebra, scaling ray, Euler central configuration, collinear CP bounds and the"
        " rational conic checked; twelve hand joins named"
    )
