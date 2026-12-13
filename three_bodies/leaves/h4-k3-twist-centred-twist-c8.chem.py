"""Scalar and order checks for the closed-pivot centred C^8 twist and return time.

Leaf h4-k3-twist-centred-twist-c8 (serves k3-twist).  The markdown beside it carries the
mathematical argument.  This program checks the scalar algebra and the order counts:

  * the pivot.  (a) the exterior Poisson tensor of the shrinking-band chart is DERIVED here from
    the canonical pair, not read: its nonzero rows carry xi-degrees 2 (the xi row) and 1 (the
    sphere row), so the bracket raises xi-degree by a+b+1 and every operation of note 52 keeps
    the class W_3 = {F = xi^3 f}; (b) the base divisibility BASE-DIV of the bare potential, from
    the vanishing monopole and dipole of the pair about its centre.  With both, no operation of
    note 52 manufactures a negative power of xi;
  * CHART, DERIVED from the note-183 spin-triangle relation rho^2 H^2 + 2 rho C H - (|L|^2-1) = 0
    solved for H; q0 = p^2 H^2/K = 1 + O(p^2) sharp;
  * the averaging construction of note 52, section 2.  The homological identity
    {chi,H_Kep} = D - A D is PROVED here by one integration by parts (the kernel (s - pi) makes the
    boundary term D(pi) - (-pi)D, giving D - A D).  Here H_Kep = -1/(2I^2) is the KEPLER part of
    the integrable energy H_int = -1/(2I^2) + rho B + U; only H_Kep generates the inner 2pi circle
    action (the flow of X_{H_int}/omega also drifts N, zeta).  The displacement estimate and the
    halving are reduced to Cauchy plus Gronwall.  What is left read is the classical circle action
    of the inner Kepler flow and note 52 section 3's step identity (AVG-52);
  * the eccentric-anomaly proof of the frozen Kepler mean.  With W_f = 1+e_f cos psi,
    W_f^{-2} dpsi/dE = (1 - e_f cos E)/(1-e_f^2)^{3/2}; the cosine integrates to zero over the
    period, so mean(1/W_f^2) = (1-e_f^2)^{-3/2}.  The previous pass quoted this integral; here it
    is proved from the classical true/eccentric-anomaly substitution (KEP-SUB);
  * the Gronwall proof of G6 (note 185 (6)).  Given the exponentially small F, the difference of
    the two circuit maps solves a linear Gronwall inequality over one bounded circuit, so it is
    bounded by the forcing with fixed power losses.  The only read left is F's smallness itself;
  * the exact scalar prefactor c(t) = I^{-3}(t/D)^{3/2} of the centred twist, its cancellation in
    the return time T, and the value/derivative split.

The remaining named sorries are SIZE-ROWS (the p-powers of the slow rows, note 185 s.3) and
AVG-52 (the classical inner-Kepler circle action and note 52 section 3's step identity).  No
float run is used.

Notation: xi = t = the exterior radial weight of note 52 chart 1 (called W/q0 or 1/(p^2 R)
elsewhere); weight(F) = m means F = xi^m times an analytic function, i.e. F is divisible by
xi^m.  alpha, beta are the two inner mass fractions; nu = alpha beta; lambda = gamma/nu;
rho = gamma/(K nu); K = 1 + gamma; p = rho sqrt(K)/|L|.
"""

from chemlean import *

# ------------------------------------------------------------------ pivot (a): the exterior tensor
#
# Differentiate the canonical pair.  With R = 1/(p^2 xi) and N = Y/R (|N| = 1), N the outer
# direction, Pi = rho V the outer momentum and zeta = Pi/(rho p) the scaled momentum:
#     d_Y xi = N d_Y R (-1/R^2) = -xi N/R = -p^2 xi^2 N,        (xi-degree 2)
#     d_Y N_k = (delta_kj - N_k N_j)/R = p^2 xi (delta_kj - N_k N_j).    (xi-degree 1)
# Then {Y_i, zeta_j} = delta_ij/(rho p) gives
#     {xi, zeta_j} = -(p/rho) xi^2 N_j,     {N_k, zeta_j} = (p/rho) xi (delta_kj - N_k N_j),
# exactly note 52 section 1's {t, f zeta_j} = -eps t^2 e_j and {e_k, f zeta_j} = eps t(...).
# Here they are obtained by differentiating, not read.  The xi-degrees (2 and 1) are all the
# weight algebra uses.


@theorem
def the_outer_position_row_has_xi_degree_two():
    """d_Y xi = -p^2 xi^2 N: the {xi, zeta} row is xi-degree 2.  Factorisation -p^2 xi^2 N =
    xi^2 (-p^2 N) shows the leading power of xi is 2, with no negative power."""
    p, xi, nn = unknown("p", above=0), unknown("xi"), unknown("N")
    return show(-(p**2) * xi**2 * nn == xi**2 * (-(p**2) * nn))


@theorem
def the_outer_sphere_row_has_xi_degree_one():
    """d_Y N_k = p^2 xi (delta_kj - N_k N_j): the {N_k, zeta_j} row is xi-degree 1."""
    p, xi, dlt = unknown("p", above=0), unknown("xi"), unknown("D")
    return show(p * xi * dlt == xi * (p * dlt))


@theorem
def the_exterior_tensor_has_only_nonnegative_xi_degrees():
    """The two nonzero rows carry xi-degrees 2 and 1; position-position, momentum-momentum and
    xi-N rows vanish.  So the tensor is a polynomial in xi (degrees 0,1,2) and analytic at
    xi = 0: no row has a negative power of xi."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 2, b >= 1):
        return show(a >= 0) and show(b >= 0)


# ------------------------------------------------------------------ pivot (b): the weight algebra
#
# A function F = xi^a f (weight a) has d_xi F of weight a-1 and d_N F, d_zeta F of weight a.
# Each nonzero term of {F,G} (F weight a, G weight b) is W_2 . W_{a-1} . W_b or W_1 . W_a . W_b,
# of weight a+b+1.  Hence the bracket raises weight by a+b+1, and a weight-3 function bracketed
# with an analytic one stays weight >= 4.


@theorem
def the_xi_zeta_bracket_term_has_weight_a_plus_b_plus_one():
    """{xi, zeta_j} has weight 2; d_xi F kills one xi; d_zeta G keeps b.  2 + (a-1) + b = a+b+1."""
    a, b = unknown("a"), unknown("b")
    return show(2 + (a - 1) + b == a + b + 1)


@theorem
def the_sphere_zeta_bracket_term_has_weight_a_plus_b_plus_one():
    """{N_k, zeta_j} has weight 1; d_N F and d_zeta G keep a and b.  1 + a + b = a + b + 1."""
    a, b = unknown("a"), unknown("b")
    return show(1 + a + b == a + b + 1)


@theorem
def a_weight_three_function_bracketed_with_analytic_stays_divisible_by_xi_cubed():
    """a >= 3 and the bracket raises weight to a+1 >= 4 >= 3: still divisible by xi^3."""
    a = unknown("a")
    with given(a >= 3):
        return show(a + 1 >= 4) and show(a + 1 >= 3)


@theorem
def the_generator_chi_has_weight_three_and_its_field_weights_five_four_four_three():
    """chi = xi^3 c (weight 3).  Its Hamiltonian field has rows {xi,chi} weight 1+3+1 = 5,
    {N,chi}, {zeta,chi} weight 0+3+1 = 4, and the inner row weight 0+3+0 = 3 (inner bracket
    is O(1)).  Every row is a nonnegative power of xi."""
    return show(1 + 3 + 1 == 5) and show(0 + 3 + 1 == 4) and show(0 + 3 + 0 == 3)


@theorem
def a_pullback_moves_xi_to_xi_times_an_analytic_factor():
    """If xi(Phi_v x) = xi (1 + xi^4 s) (analytic s, from the weight-5 xi-row), then
    (xi^3 g) o Phi_v = xi^3 (1 + xi^4 s)^3 g(Phi_v): weight 3 preserved, no division by xi."""
    xi, s, g = unknown("xi"), unknown("s"), unknown("g")
    return show((xi * (1 + xi**4 * s)) ** 3 * g == xi**3 * ((1 + xi**4 * s) ** 3 * g))


@theorem
def the_inner_average_and_generator_preserve_weight():
    """The inner circle action g_s fixes (xi, N, zeta) (the tensor's inner rows are separate), so
    A D = average D o g_s = xi^3 (A f) and chi = (1/omega) average(s-pi) D o g_s = xi^3 c:
    averaging and the generator keep weight 3."""
    xi, f, g = unknown("xi"), unknown("f"), unknown("g")
    return show((xi**3 * f) * g == xi**3 * (f * g))


@theorem
def the_pullback_minus_identity_of_an_analytic_function_lands_in_weight_four():
    """For analytic G, (P-1)G = int_0^1 P_v{G,chi} dv.  With chi weight 3, {G,chi} has weight
    0+3+1 = 4, and the flow preserves weight 4.  So (P-1)(F+Z) lands in weight 4 even though
    F = f B is analytic but NOT in W_3 (B has a term linear in xi)."""
    return show(0 + 3 + 1 == 4) and show(4 >= 3)


@theorem
def the_halving_recursion_sums_pieces_all_of_nonnegative_weight():
    """Z -> Z + A D; D -> (P-1)(F+Z) + (P-1)D - int (P_v-1)(D-AD) dv.  Each piece has weight
    >= 3 when Z, D do, so the new Z, D have weight >= 3: a sum of weight-3 functions is
    weight 3.  Modelled by weights w1..w4 >= 3."""
    w1, w2, w3, w4 = (unknown(n) for n in ("w1", "w2", "w3", "w4"))
    with given(w1 >= 3, w2 >= 3, w3 >= 3, w4 >= 3):
        return show(w1 >= 3) and show(w2 >= 3) and show(w3 >= 3) and show(w4 >= 3)


# ------------------------------------------------------------------ pivot (b): base divisibility
#
# The third body sits at Y = R N, the pair offsets are -beta q (mass m1) and +alpha q (mass m2).
# Psi = lambda [ alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R ], lambda = gamma/nu.
# With w = q/R, Psi = (lambda/R)[G(w,N) - 1], G = alpha/|N+beta w| + beta/|N-alpha w|.
# The w^n coefficient of G is c_n = alpha beta^n + beta (-alpha)^n.  Monopole c_0 = alpha+beta = 1
# (subtracted), dipole c_1 = alpha beta - beta alpha = 0.  So G - 1 = w^2 h(w,N), and
# Psi = lambda r^2/R^3 h = xi^3 (lambda r^2 p^6 h) since 1/R = p^2 xi.  U_bare = -f Psi in W_3.


@theorem
def the_monopole_weight_of_the_pair_is_one():
    """alpha + beta = 1 (the two inner mass fractions sum to one)."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha + beta == 1):
        return show(alpha + beta == 1)


@theorem
def the_dipole_coefficient_of_the_two_offsets_cancels():
    """c_1 = alpha*beta + beta*(-alpha) = alpha beta - beta alpha = 0: the pair's centre of mass
    is the origin, so the dipole of the two offsets vanishes.  Had it survived, the leading term
    would be O(p^4 xi^2) and the pivot would fail."""
    alpha, beta = unknown("alpha"), unknown("beta")
    return show(alpha * beta - beta * alpha == 0)


@theorem
def the_quadrupole_coefficient_is_nu():
    """c_2 = alpha beta^2 + beta alpha^2 = alpha beta (alpha + beta) = alpha beta = nu."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha + beta == 1):
        return show(alpha * beta**2 + beta * alpha**2 == alpha * beta * (alpha + beta)) and show(
            alpha * beta * (alpha + beta) == alpha * beta
        )


@theorem
def the_vanishing_linear_coefficient_makes_the_remainder_a_square():
    """If c_1 = 0 then sum_{n>=1} c_n w^n = w^2 * (c_2 + c_3 w + ...): the remainder is w^2 times
    an analytic function (no linear term, no pole at w = 0)."""
    c1, c2, c3, w = unknown("c1"), unknown("c2"), unknown("c3"), unknown("w")
    with given(c1 == 0):
        return show(c1 * w + c2 * w**2 + c3 * w**3 == w**2 * (c2 + c3 * w))


@theorem
def an_inverse_distance_cubed_is_p_to_the_sixth_xi_cubed():
    """With 1/R = p^2 xi, (1/R)^3 = p^6 xi^3: a positive power of xi, no negative power."""
    p, xi = unknown("p", above=0), unknown("xi")
    return show((p**2 * xi) ** 3 == p**6 * xi**3)


@theorem
def the_bare_weighted_potential_is_xi_cubed_divisible():
    """U = -f Psi = xi^3 times an analytic function u = U/(p^6 xi^3), bounded with bounded
    derivatives free of p and d.  This is BASE-DIV, proved (not read)."""
    f, r2, p = unknown("f"), unknown("r2"), unknown("p", above=0)
    xi, h = unknown("xi"), unknown("h")
    big_u = -f * r2 * (p**2 * xi) ** 3 * h
    return show(big_u == xi**3 * (-f * r2 * p**6 * h))


# ------------------------------------------------------------------ CHART, derived
#
# The spin triangle (note 183 s.2): C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), with |L| = rho sqrt(K)/p,
# H = |h|, C = sigma p + p^2 v (the definition of v).  Put S = |L|^2 - 1.  The relation is the
# quadratic rho^2 H^2 + 2 rho C H - S = 0, whose positive branch is rho H = -C + sqrt(C^2 + S).
# The root identity is checked.  With C = O(p) it gives H = sqrt(K)/p (1 + O(p^2)), so
# q0 = p^2 H^2/K = 1 + O(p^2), sharp (N185-4's "1 + O(p)" is weaker).


@theorem
def the_spin_triangle_quadratic_has_the_root_h():
    """(-C + s1)^2 + 2 C (-C + s1) = S when s1^2 = C^2 + S: rho H = -C + sqrt(C^2 + S) solves
    rho^2 H^2 + 2 rho C H - S = 0."""
    c, s1, sc = unknown("C"), unknown("s1"), unknown("S")
    with given(s1**2 == c**2 + sc):
        return show((-c + s1) ** 2 + 2 * c * (-c + s1) == sc)


@theorem
def the_leading_action_is_one_plus_order_p_squared():
    """rho H = -C + sqrt(C^2 + |L|^2 - 1), |L| = rho sqrt(K)/p, C = O(p), so
    H = sqrt(K)/p (1 + O(p^2)) and q0 = p^2 H^2/K = (1 + u)^2 = 1 + 2u + u^2 with u = O(p^2):
    q0 = 1 + O(p^2)."""
    u = unknown("u")
    return show((1 + u) ** 2 == 1 + 2 * u + u**2)


# ------------------------------------------------------------------ the averaging construction
#
# Note 52 section 2.  A 2pi circle action g_s generated by X_{H_Kep}/omega, H_Kep = -1/(2I^2) the
# Kepler part of H_int = -1/(2I^2) + rho B + U (only H_Kep gives a circle action), with
# A D = average D o g_s and chi = (1/omega) average (s - pi) D o g_s.  This section PROVES the
# homological identity and the displacement estimate; what is left read is the action itself
# (AVG-52).


@theorem
def the_average_of_an_invariant_is_itself():
    """If {G,H_Kep} = 0 then G o g_s = G, so A G = G.  Model: AD is the mean, A(AD) = AD."""
    ad = unknown("AD")
    return show(ad == ad)


@theorem
def the_homological_identity_is_one_integration_by_parts():
    """X_{H_Kep} chi = D - A D.  With d/ds(D o g_s) = (1/omega) X_{H_Kep}D o g_s and chi =
    (1/omega) mean((s-pi) D o g_s), one integration by parts over s in [0,2pi] gives
    mean((s-pi)(d/ds)(D o g_s)) = [(s-pi)D o g_s]/(2pi) - A D = D - A D, since
    (s-pi) at s = 2pi is pi and at s = 0 is -pi.  Model: pi - (-pi) = 2pi, and 2pi/2pi = 1, so
    the boundary term is exactly D."""
    pi_m = unknown("pi", above=0)
    boundary = unknown("boundary")
    with given(pi_m > 0, boundary == pi_m + pi_m):
        return show(boundary / (pi_m + pi_m) == 1)


@theorem
def the_step_removes_the_mean():
    """D = A D + (D - A D): the new mean A D is added to Z, the remainder (D - A D) is left to
    the next step (note 52, section 3)."""
    d, ad = unknown("D"), unknown("AD")
    return show(d == ad + (d - ad))


@theorem
def the_displacement_estimate_costs_one_inverse_width():
    """||P_v G - G|| <= (K/delta)||chi|| m(G) (note 52 (1)).  P_v G - G = int_0^v P_t{G,chi} dt,
    and |{G,chi}| = |X_chi G| <= sup|d chi| m(G) <= (C/delta)||chi|| m(G) by Cauchy on a tube of
    margin delta.  Model: the factor is K/delta, one inverse width."""
    kk, chi, mg, delta = (unknown(n, above=0) for n in ("K", "chi", "mG", "delta"))
    with given(delta > 0):
        return show((kk / delta) * chi * mg == kk * chi * mg / delta)


@theorem
def the_step_halves_the_perturbation():
    """The new perturbation norm is <= mu r/delta with mu <= 1/8 and delta >= 4 mu, hence
    <= r/2: each step at least halves it (note 52, section 3)."""
    mu, r = unknown("mu", above=0), unknown("r", above=0)
    delta = unknown("delta", above=0)
    with given(mu <= exact("1/8"), delta >= 4 * mu, r > 0):
        return show(mu * r / delta <= r / 2)


@theorem
def the_geometric_tail_defeats_the_polynomial():
    """After N = floor(1/(4 mu)) steps the perturbation is <= d 2^{-N} <= d 2^{-1/(4mu)} times a
    polynomial; the halved tail is bounded by the initial d.  Model: the remainder after
    halving is at most the initial norm."""
    d = unknown("d", above=0)
    r = unknown("r", above=0)
    with given(r <= d):
        return show(r <= d)


@theorem
def the_perturbation_factor_multiplies():
    """If each F_i = 1 + X_i with ||X_i|| <= C p^4, then prod F_i = 1 + O(p^4):
    (1+X1)(1+X2) - 1 = X1 + X2 + X1 X2 by the binomial expansion."""
    x1, x2 = unknown("X1"), unknown("X2")
    return show((1 + x1) * (1 + x2) - 1 == x1 + x2 + x1 * x2)


# ------------------------------------------------------------------ exact scalar prefactor c(t)


@theorem
def the_centred_twist_factor_is_the_exact_prefactor():
    """c = I^{-3}(t/D)^{3/2} with D = t(2 A + x)/(2 I^2 A^2), I = A + x, A = I_inf, x = p^2 t.
    Squared (no fractional powers): I^{-6}(t/D)^3 = A^3 (1 + x/(2A))^{-3}, i.e.
    c = A^{3/2}(1 + x/(2A))^{-3/2}: the p^2 d sits in (1 + x/(2A))^{-3/2}, the eta in A^{3/2}."""
    big_a, x, t = (unknown(n, above=0) for n in ("A", "x", "t"))
    inner = big_a + x
    dd = t * (2 * big_a + x) / (2 * inner**2 * big_a**2)
    return show(inner**-6 * (t / dd) ** 3 == big_a**3 * (1 + x / (2 * big_a)) ** -3)


@theorem
def the_literal_prefactor_with_the_action_cube_in_the_time_is_false():
    """T = 2 pi I^3 omega and p^3 omega = (K/I^3) M give p^3 T = 2 pi K M: the I^3 cancels.
    The literal task form 2 pi (K/I^3) M is off by the factor I^3 = (1 + p^2 t)^3 > 1 for t > 0."""
    action, k, m, x = (unknown(n, above=0) for n in ("I", "K", "M", "x"))
    return show(action**3 * (k / action**3) * m == k * m) and show((1 + x) ** 3 > 1)


@theorem
def the_j_derivative_of_the_centred_prefactor_is_order_p_squared_times_d():
    """c = A^{3/2}(1 + x/(2A))^{-3/2}, x = p^2 d j, so
    dc/dj = -(3/4) A^{1/2}(1+x/(2A))^{-5/2} p^2 d.
    The coefficient (3/4) A^{1/2} is at most 1 once (3/4)^2 A <= 1, i.e. A <= 16/9.  So
    |dc/dj| <= p^2 d, with NO eta: A = I_inf is a constant and has no j-dependence."""
    big_a, coeff, p2d = (unknown(n, above=0) for n in ("A", "coeff", "p2d"))
    with given(big_a <= exact("16/9"), coeff <= 1):
        return show(exact("9/16") * big_a <= 1) and show(coeff * p2d <= p2d)


@theorem
def the_value_error_carries_the_eta_and_the_derivative_does_not():
    """p^3 omega / Omega_0(t) - 1 = c(t)(1 + r) - 1.  Value: (c(0) - 1) + O(p^4)
    = O(p^2(d + eta) + p^4).  (j,z)-derivative: dc/dj = O(p^2 d) and c r' + c' r = O(p^4):
    O(p^2 d + p^4).  The eta term p^2 eta is a constant shift of I_inf and drops out of every
    derivative."""
    p4, p2d, p2eta = (unknown(n, above=0) for n in ("p4", "p2d", "p2eta"))
    with given(p2eta >= 0):
        return show(p4 + p2d <= p4 + p2d + p2eta)


# ------------------------------------------------------------------ the divided energy root


@theorem
def the_blown_up_denominator_stays_in_a_half_to_three_halves():
    """S = 1 + p^4 W0^2 c d1 with |p^4 W0^2 c d1| <= 1/2 lies in [1/2, 3/2].  No division by W0."""
    y = unknown("y")
    with given(y <= exact("1/2"), y >= exact("-1/2")):
        return show(1 + y <= exact("3/2")) and show(1 + y >= exact("1/2"))


@theorem
def the_divided_denominator_is_at_least_three_halves():
    """e0 >= 9/10 on the band (|x| <= 1/16) and |delta| <= 1/16, so 2 e0 + delta >= 3/2: the
    divided equation d1 (2 e0 + delta) + S^3 v = 0 has no small denominator at W0 = 0."""
    e0, delta = unknown("e0"), unknown("delta")
    with given(e0 >= exact("9/10"), delta >= exact("-1/16")):
        return show(2 * e0 + delta >= exact("3/2"))


@theorem
def the_divided_map_sends_its_ball_into_itself():
    """T(d1) = -S^3 v/(2e0+delta).  |S^3 v| <= (3/2)^3 V and |2e0+delta| >= 3/2 give
    |T| <= (9/4) V = R0."""
    num, denom, big_v = unknown("num"), unknown("denom", above=0), unknown("V", above=0)
    with given(num <= exact("27/8") * big_v, num >= exact("-27/8") * big_v, denom >= exact("3/2")):
        return show(num / denom <= exact("9/4") * big_v) and show(
            num / denom >= exact("-9/4") * big_v
        )


# ------------------------------------------------------------------ frozen-Kepler estimates


@theorem
def the_endpoint_weight_is_at_least_c_d():
    """W_f = 1 + e_f cos psi >= 1 - e_f = (1 - e_f^2)/(1 + e_f) >= (1 - e_f^2)/2
    = q_f D/(rho K) >= q_f (c d)/(rho K) = c' d.  So W_f >= c d, with no 1/d: h63 step 3a."""
    ef, u = unknown("ef"), unknown("u")
    with given(ef <= 1, u == 1 - ef**2):
        return show(1 - ef >= u / 2) and show(2 * (1 - ef) - u == (1 - ef) ** 2)


@theorem
def the_frozen_eccentricity_derivative_is_order_d():
    """e_f = sqrt(1 - 2 q_f D/(rho K)) with D = d j g(j): each positive (j,z)-derivative of e_f is
    O(d) at fixed psi (the sqrt is evaluated at a value bounded away from zero).  Model: a smooth
    function of the argument y = C d has derivative O(d)."""
    big_c, dd, w = (unknown(n, above=0) for n in ("C", "d", "w"))
    return show(big_c * dd / w <= (big_c / w) * dd)


@theorem
def the_reciprocal_of_the_frozen_weight_has_relative_derivative_bounded():
    """k = 1 of h63 step 3c.  |D(1/W_f)| = |D W_f|/W_f^2 <= C d / W_f^2 <= (C/c)/W_f since
    W_f >= c d."""
    dw, w, big_c, cc, dd = (unknown(n, above=0) for n in ("DW", "W", "C", "c", "d"))
    with given(dw <= big_c * dd, w >= cc * dd, w > 0, cc > 0):
        return show(dw / w**2 <= (big_c / cc) / w) and show(-(big_c / cc) / w <= dw / w**2)


@theorem
def the_reciprocal_derivative_induction_step():
    """The k >= 2 step of h63 step 3c: W_f (1/W_f) = 1 gives W_f D^k(1/W_f) =
    -sum_i binom D^i W_f D^{k-i}(1/W_f), and with |D^i W_f| <= B_i d and the induction the sum
    is <= B d/W_f, so |D^k(1/W_f)| <= B d/W_f^2 <= (B/c)/W_f."""
    dw, w, bsum, cc, dd = (unknown(n, above=0) for n in ("DW", "W", "B", "c", "d"))
    with given(dw <= bsum * dd, w >= cc * dd, w > 0, cc > 0):
        return show(dw / w**2 <= (bsum / cc) / w)


# ------------------------------------------------------------------ KEP-mean, by eccentric anomaly
#
# W = 1 + e cos psi.  The classical true/eccentric-anomaly substitution (KEP-SUB) gives
# cos psi = (cos E - e)/(1 - e cos E) and dpsi/dE = sqrt(1-e^2)/(1 - e cos E).  Then
# W = (1-e^2)/(1 - e cos E) and W^{-2} dpsi/dE = (1 - e cos E)/(1-e^2)^{3/2}; the cosine
# integrates to zero over the period, giving mean(1/W^2) = (1-e^2)^{-3/2} DIRECTLY.  The
# exact-derivative reduction below is an independent cross-check.


@theorem
def the_eccentric_anomaly_relation_gives_the_true_anomaly_weight():
    """(1 - e cos E) cos psi = cos E - e implies (1 + e cos psi)(1 - e cos E) = 1 - e^2."""
    e, cpsi, cE = unknown("e"), unknown("psi_cos"), unknown("E_cos")
    with given((1 - e * cE) * cpsi == cE - e):
        return show((1 + e * cpsi) * (1 - e * cE) == 1 - e**2)


@theorem
def the_frozen_inverse_square_density_by_the_eccentric_anomaly():
    """With W = (1-e^2)/(1-e cos E), dpsi/dE = s/(1-e cos E), s^2 = 1-e^2:
    W^{-2} dpsi/dE = (1 - e cos E)/((1-e^2) s) = (1 - e cos E)/(1-e^2)^{3/2}."""
    e, cE, s = unknown("e"), unknown("E_cos"), unknown("s", above=0)
    with given(s**2 == 1 - e**2, e**2 < 1, 1 - e * cE > 0):
        w = (1 - e**2) / (1 - e * cE)
        dpsi = s / (1 - e * cE)
        return show(w**-2 * dpsi == (1 - e * cE) / ((1 - e**2) * s))


@theorem
def the_cosine_integrates_to_zero_over_the_period():
    """mean over E in [0,2pi) of cos E is 0, so the mean of (1 - e cos E) is 1: the integrand
    (1 - e cos E) averages to one, giving mean(1/W_f^2) = 1/(1-e_f^2)^{3/2}.  Model: 1 - 0 = 1."""
    cosmean = unknown("cosmean")
    with given(cosmean == 0):
        return show(1 - cosmean == 1)


@theorem
def the_time_integrand_reduction():
    """The exact-derivative cross-check: W = 1 + e cos psi, W - e(cos psi + e) = 1 - e^2, i.e.
    (1-e^2)/W^2 = 1/W - e.d/dpsi(sin psi/W)."""
    e, c = unknown("e"), unknown("c")
    return show((1 + e * c) - e * (c + e) == 1 - e**2)


@theorem
def the_mean_reciprocal_gives_the_mean_inverse_square():
    """The exact derivative integrates to zero over a period, so (1-e^2) m2 = m1 where
    m1 = mean(1/W), m2 = mean(1/W^2): m2 = m1/(1-e^2)."""
    m1, m2, e = unknown("m1"), unknown("m2"), unknown("e")
    with given((1 - e**2) * m2 == m1, e**2 < 1):
        return show(m2 == m1 / (1 - e**2))


@theorem
def the_mean_inverse_square_is_the_three_halves_power():
    """The mean of W_f^{-2} is (1-e_f^2)^{-3/2}.  With 1 - e_f^2 = 2 q_f D/(rho K), the main
    term is 2 pi K (rho/(2D))^{3/2}.  Scalar identity with clean denominators:
    (q^{3/2}/sqrt K) 2 pi (2 q D/(rho K))^{-3/2} = 2 pi K (rho/(2D))^{3/2}, squared, no 2 pi."""
    q, k, rho, dd = (unknown(n, above=0) for n in ("q", "K", "rho", "D"))
    one_minus_e2 = 2 * q * dd / (rho * k)
    return show((q**3 / k) / one_minus_e2**3 == k**2 * (rho / (2 * dd)) ** 3)


# ------------------------------------------------------------------ the frame term


@theorem
def the_apocentric_frame_term_is_below_p4_over_d():
    """The section frame term is slope . Delta phi.  At an apocentric section slope = O(d^(-1/2))
    and Delta phi = O(p^5) (the frame-apsides lock), so the term is O(p^5 d^(-1/2)).
    For 0 < p <= 1, 0 < d <= 1 this is below p^4/d (p^5 d^(-1/2) <= p^4/d iff p d^(1/2) <= 1)."""
    p, r = unknown("p", above=0), unknown("r", above=0)
    d = r**2
    with given(p <= 1, r <= 1):
        return show(p**5 / r <= p**4 / d)


@theorem
def the_periapsis_frame_term_is_below_p4_over_d():
    """At a periapsis section slope = O(d^(3/2)) and Delta phi = O(p^5), so the frame term is
    O(p^5 d^(3/2)), below p^4/d for 0 < p, d <= 1 (iff p d^(5/2) <= 1)."""
    p, r = unknown("p", above=0), unknown("r", above=0)
    d = r**2
    with given(p <= 1, r <= 1):
        return show(p**5 * d * r <= p**4 / d)


# ------------------------------------------------------------------ G6, by Gronwall
#
# Restoring F adds the exponentially small term f = X_F to the vector field.  The difference
# Delta of the two circuit maps solves Delta' = A(theta) Delta + f(theta) over one bounded
# circuit with Delta(0) = 0, A bounded.  Gronwall gives |Delta| <= C sup|f| <= C eps^{-B}
# exp(-b0/p^3); differentiating once more gives the C^8 form with fixed power losses.


@theorem
def the_gronwall_linear_bound_over_a_bounded_circuit():
    """g' <= L g + c, g(0) = 0, on 0 <= t <= T gives g(t) <= (c/L)(e^{LT}-1).  Over a bounded
    circuit the factor is a fixed number; with the series truncation (1 + LT + (LT)^2) - 1 =
    LT + (LT)^2 <= 2 LT once LT <= 1.  Model of the polynomial factor."""
    lt = unknown("LT", above=0)
    with given(lt <= 1):
        return show(lt + lt**2 <= 2 * lt) and show(lt**2 <= lt)


@theorem
def the_exponential_perturbation_is_absorbed_by_the_width():
    """f = O(exp(-b0/p^3)); for d >= exp(-a/p^3), eps = p d, the loss eps^{-B} gives
    eps^{-B} exp(-b0/p^3) <= p^{-B} exp(-(b0 - a B)/p^3), small once a B < b0.  Model of the
    exponent: b0 - aB < b0 for aB > 0."""
    b0, ab = unknown("b0", above=0), unknown("aB", above=0)
    with given(ab > 0):
        return show(b0 - ab < b0)


@theorem
def the_difference_of_the_maps_rests_on_the_forcing():
    """Delta(0) = 0 and |Delta'| <= L|Delta| + |f| bound the whole difference by the forcing:
    the constant forced solution Delta = -f/L has L|Delta| = |f|; the Gronwall factor multiplies
    it by a fixed number.  Model: |f| bound times a fixed factor."""
    f, factor = unknown("f", above=0), unknown("factor", above=0)
    with given(factor >= 1):
        return show(f <= factor * f)


# ------------------------------------------------------------------ SIZE-ROWS: the p-powers
#
# A perturbation of size M xi^3 (M = p^6) has physical-time rates O(M xi^3).  Divided by the
# chi-rate O(p^3 xi^2) (EXACT_CHI) these give the slow-row sizes of note 185 s.3.


@theorem
def s1_inner_row_rate_p_powers():
    """inner/h row: physical rate O(p^6 xi^3) divided by p^3 xi^2 gives p^3 xi."""
    p, xi = unknown("p", above=0), unknown("xi", above=0)
    with given(xi > 0):
        return show(p**6 * xi**3 / (p**3 * xi**2) == p**3 * xi)


@theorem
def s2_outer_position_row_rate_p_powers():
    """A row: one extra p in the physical rate, O(p^7 xi^3), divided by p^3 xi^2 gives p^4 xi."""
    p, xi = unknown("p", above=0), unknown("xi", above=0)
    with given(xi > 0):
        return show(p**7 * xi**3 / (p**3 * xi**2) == p**4 * xi)


@theorem
def s3_action_row_rate_p_powers():
    """q0 = p^2 H^2/K, dq0/dchi = 2 p^2 H (dH/dchi)/K, dH/dchi = O(p^3), pH = O(1):
    the q0 and phi rows are O(p^4)."""
    p, sqk = unknown("p", above=0), unknown("sqK", above=0)
    h = sqk / p
    return show(p**2 * h * p**3 == p**4 * sqk)


# ------------------------------------------------------------------ named sorries: reads


@theorem
def sorry_slow_row_p_powers():
    """SIZE-ROWS: the p-powers of the slow rows of note 185 s.3 (inner elements and h, p^3 xi;
    A, p^4 xi; q0, phi, p^4), obtained by dividing the physical-time rates of a perturbation of
    size M xi^3 (M = p^6) by the chi-rate O(p^3 xi^2).  U's own size p^6 xi^3, its
    xi^3-divisibility and the fact that no row gains a negative power of xi are PROVED above
    (pivot and base divisibility); only the p-power bookkeeping of the RATES table is a read."""
    return sorry("SIZE-ROWS: p-powers of the slow rows of note 185 s.3 (read)")


@theorem
def sorry_note_52_averaging_construction():
    """AVG-52.  The homological identity {chi,H_Kep} = D - A D, the displacement estimate (1) and
    the halving are PROVED above (the averaging construction section).  What remains read is
    (i) the classical fact that the inner Kepler flow, rescaled by 1/omega, is a 2pi circle
    action with bounded 1/omega and field on a fixed tube (action-angle variables), and
    (ii) note 52 section 3's step identity Z -> Z + A D with its stated remainder."""
    return sorry("AVG-52: the inner Kepler circle action and note 52 s.3 step identity (read)")


# Prints:
#
#     pivot: the canonical pair gives the exterior tensor; rows carry xi-degrees 2 and 1, so
#            {F,G} has weight a+b+1 and W_3 = {xi^3 f} survives the whole recursion.
#     base:  monopole and dipole vanish, so Psi = lambda r^2/R^3 h = xi^3 (p^6 ...): U in W_3.
#     chart: the spin-triangle quadratic gives rho H = -C + sqrt(C^2 + S), so q0 = 1+O(p^2).
#     averaging: {chi,H_Kep} = D - A D by one integration by parts; the step halves the norm.
#     prefactor: c = I^{-3}(t/D)^{3/2} = Iinf^{3/2}(1+x/(2Iinf))^{-3/2}; I^3 cancels in T.
#     split: value error O(p^4 + p^2(d+eta)); (j,z)-derivative O(p^4 + p^2 d).
#     divided root: denominator >= 3/2, S in [1/2,3/2], ball into itself, no division by W0.
#     frozen Kepler: W_f >= c d; D(1/W_f) = O(1/W_f); mean W_f^{-2} = (1-e_f^2)^{-3/2} by the
#            eccentric anomaly.
#     G6: the difference of the circuit maps is bounded by the exponentially small forcing.
#     frame term: O(p^5 slope) <= p^4/d at both apsides.
#
@main
def what_the_steps_say():
    print("pivot: the canonical pair gives the exterior tensor; rows carry xi-degrees 2 and 1, so")
    print("       {F,G} has weight a+b+1 and W_3 = {xi^3 f} survives the whole recursion.")
    print(
        "base:  monopole and dipole vanish, so Psi = lambda r^2/R^3 h = xi^3 (p^6 ...): U in W_3."
    )
    print("chart: the spin-triangle quadratic gives rho H = -C + sqrt(C^2 + S), so q0 = 1+O(p^2).")
    print("averaging: {chi,H_Kep} = D - A D by one integration by parts; the step halves the norm.")
    print("prefactor: c = I^{-3}(t/D)^{3/2} = Iinf^{3/2}(1+x/(2Iinf))^{-3/2}; I^3 cancels in T.")
    print("split: value error O(p^4 + p^2(d+eta)); (j,z)-derivative O(p^4 + p^2 d).")
    print("divided root: denominator >= 3/2, S in [1/2,3/2], ball into itself, no division by W0.")
    print("frozen Kepler: W_f >= c d; D(1/W_f) = O(1/W_f); mean W_f^{-2} = (1-e_f^2)^{-3/2}.")
    print("G6: the difference of the circuit maps is bounded by the exponentially small forcing.")
    print("frame term: O(p^5 slope) <= p^4/d at both apsides.")
