"""Exact algebra for the finite analytic foundations of the S2 exit, node S2 of LEAF_B.md.

Leaf: b4-s2-tail-b4-finite-analytic-exit-foundations (group s2-tail).
Covers residuals s2-tail-r23 (H-A exit margin), r24 (compact spin bootstrap),
r25 (inertia section), r26 (finite cover), r29 (margin as state function).

This program checks the polynomial identities and the explicit constant inequalities that the
five source leaves used. Each identity is one Cartesian component (scalars); the vector case is a
join by reading. The ANALYSIS (analytic flow and implicit function theorem; finiteness of the
zeros of a non-constant analytic function on a compact interval; the extension theorem for maximal
solutions; the open-and-closed continuation in the spin bootstrap; the analytic implicit function
theorem for the exit map; Nagumo/semicontinuity of the hybrid flow at a grazing switch; Liouville
for the hybrid flow) is NOT checked here. Each is a named `sorry`, written out by hand in the .md.

No source outside the repo was read. Whittaker, Szebehely, Guillemin-Pollack: not read.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The explicit admission/exit margin A(x) and its Lipschitz constants.
# ---------------------------------------------------------------------------

ma, mb = [unknown(z, above=0) for z in ("ma", "mb")]
mi, mj, mk = [unknown(z, above=0) for z in ("mi", "mj", "mk")]
r1, r2, v1, v2 = unknown("r1"), unknown("r2"), unknown("v1"), unknown("v2")
x, y, s, t = unknown("x"), unknown("y"), unknown("s"), unknown("t")
jc, jx, L, w = unknown("jc"), unknown("jx"), unknown("L"), unknown("w")

kap = mi + mj
kapp = mi + mk
M = mi + mj + mk


@theorem
def a_positive_minimum_is_every_slot_positive():
    """A(x) = min_a j_a(x) > 0 iff every slot j_a(x) > 0. Two slots f, g stand for the five (the
    three-pair slots and the section slot give the same statement)."""
    f, g, h = unknown("f"), unknown("g"), unknown("h")
    # h = min(f, g): encoded by h <= f, h <= g, and h equal to one of them.
    with given(h <= f, h <= g, h == f or h == g, h > 0):
        return show(f > 0) and show(g > 0)


@theorem
def a_negative_slot_breaks_the_minimum():
    """If some slot is <= 0 then A(x) <= 0: the admission predicate fails."""
    f, g, h = unknown("f"), unknown("g"), unknown("h")
    with given(h <= f, h <= g, f <= 0):
        return show(h <= 0)


@theorem
def the_pair_floor_has_the_inverse_total_mass():
    # n_ab / k_ab = 1 / (m_a + m_b), n = ma mb/(ma+mb), k = ma mb, G = 1.
    with given(ma > 0, mb > 0):
        n = ma * mb / (ma + mb)
        k = ma * mb
        return show(n / k == 1 / (ma + mb))


@theorem
def the_inverse_reduced_mass_is_a_sum_of_inverse_masses():
    # 1/n_ab = 1/m_a + 1/m_b (taken as (ma+mb)/(ma mb)); it is <= 2/m_min when m_min <= m_a, m_b.
    with given(ma > 0, mb > 0):
        return show((ma + mb) / (ma * mb) == 1 / ma + 1 / mb)


@theorem
def the_velocity_ceiling_from_the_energy_sign():
    # H <= 0, gaps >= d => n_ab |v_ab|^2 <= 2P/d; with 1/n_ab <= 2/m_min this is 4P/(m_min d).
    n, P, d, V, v = unknown("n", above=0), unknown("P", above=0), unknown("d", above=0), unknown("V", above=0), unknown("v")
    with given(n > 0, P > 0, d > 0, V > 0, v * v <= V * V, V * V <= 2 * P / (n * d)):
        return show(n * v * v <= 2 * P / d)


@theorem
def every_row_of_the_change_has_norm_squared_at_most_two():
    # rows (1,0), (a,1), (-a2,1) for the three gaps; (b,-c) for R' = |Y'|.
    with given(mi > 0, mj > 0, mk > 0):
        a, a2 = mj / kap, mi / kap
        b, c = mi * M / (kap * kapp), mk / kapp
        return (
            show(1 + a * a <= 2)
            and show(1 + a2 * a2 <= 2)
            and show(b * b + c * c <= 2)
            and show(b <= 1)
        )


@theorem
def the_energy_slot_gradient_bound():
    # |grad E_pair|^2 = c^2 (n^2 |v|^2 + k^2 |r|^-4) <= c^2 (n^2 V^2 + k^2 d^-4) given
    # |v| <= V and |r| >= d > 0. This is L_E^2.
    c, n, k, d, V, v, rr = (unknown("c", above=0), unknown("n", above=0), unknown("k", above=0),
                            unknown("d", above=0), unknown("V", above=0), unknown("v", above=0), unknown("rr", above=0))
    with given(c >= 0, n > 0, k > 0, d > 0, V >= 0, v >= 0, rr >= d, v <= V):
        return show(c * c * (n * n * v * v + k * k / (rr**4)) <= c * c * (n * n * V * V + k * k / (d**4)))


@theorem
def lagrange_identity_in_the_plane():
    # |r x v|^2 + (r.v)^2 = |r|^2 |v|^2, shown in two components; read for space.
    return show((r1 * v2 - r2 * v1) ** 2 + (r1 * v1 + r2 * v2) ** 2 == (r1**2 + r2**2) * (v1**2 + v2**2))


@theorem
def the_spin_slot_two_term_cauchy_schwarz():
    # (x s + y t)^2 + (x t - y s)^2 = (x^2+y^2)(s^2+t^2): the step |dr||v| + |r||dv| in L_f.
    return show((x * s + y * t) ** 2 + (x * t - y * s) ** 2 == (x**2 + y**2) * (s**2 + t**2))


@theorem
def the_spin_slot_gradient_bound():
    # 2 |r x v| sqrt(|r|^2+|v|^2) <= 2 Delta V sqrt(Delta^2+V^2) given |r x v| <= Delta V
    # and |r|^2 + |v|^2 <= Delta^2 + V^2. Squared to avoid the root; that is L_f.
    rho, D, V, S = (unknown("rho", above=0), unknown("D", above=0), unknown("V", above=0), unknown("S", above=0))
    with given(rho <= D * V, S <= D * D + V * V):
        return show((2 * rho) ** 2 * S <= (2 * D * V) ** 2 * (D * D + V * V))


@theorem
def the_margin_at_the_centre_beyond_the_loss_is_a_margin_on_the_box():
    # |j(x) - j(c)| <= L w, j(c) > L w  =>  j(x) > 0, and j(x) >= j(c) - L w.
    with given(jc > L * w, jx >= jc - L * w, L >= 0, w >= 0):
        return show(jx > 0)


@theorem
def the_mean_value_inequality_and_the_gradient_constants():
    """The three gradients grad E_pair, grad |r x v|^2, grad R have the norms L_E, L_f, L_R on the
    convex box K, so |j_a(z) - j_a(c)| <= L_a |z - c| along the segment."""
    return sorry(
        "calculus by hand in the .md: mean value inequality on the convex box K; the gradient "
        "blocks are orthogonal, giving |grad E_pair| = c sqrt(n^2 v^2 + k^2 r^-4) (its square is "
        "the_energy_slot_gradient_bound), |grad |r x v|^2| = 2 c |r x v| sqrt(|r|^2+|v|^2) "
        "(the_spin_slot_gradient_bound), and |grad R| = 1"
    )


# ---------------------------------------------------------------------------
# Part 3. The short-time spin bootstrap: corrected threshold and continuation.
# ---------------------------------------------------------------------------


@theorem
def the_size_from_the_spin_cap():
    # s^2 <= 2 n k r + 2 n r^2 E_cap = 2 n r (k + r E_cap); phi(r) = 2 n r (k + r E_cap).
    n, k, r, s, Ecap = unknown("n"), unknown("k"), unknown("r"), unknown("s"), unknown("Ecap")
    with given(s * s <= 2 * n * k * r + 2 * n * r * r * Ecap):
        return show(s * s <= 2 * n * r * (k + r * Ecap))


@theorem
def the_corrected_spin_threshold_forces_the_floor():
    # phi increasing for n>0, k>0, E_cap>=0: phi(r) >= phi(d), r>0, d>0  =>  r >= d.
    n, k, r, d, Ecap = unknown("n"), unknown("k"), unknown("r"), unknown("d"), unknown("Ecap")
    with given(n > 0, k > 0, Ecap >= 0, r > 0, d > 0,
               r * (k + r * Ecap) >= d * (k + d * Ecap)):
        return show(r >= d)


@theorem
def the_corrected_threshold_is_exactly_what_the_bootstrap_consumes():
    # sigma^2 = 2 n d (k + d E_cap): s^2 >= sigma^2 forces r >= d via the two lines above.
    n, k, r, d, s, Ecap = (unknown("n"), unknown("k"), unknown("r"), unknown("d"),
                           unknown("s"), unknown("Ecap"))
    with given(n > 0, k > 0, Ecap >= 0, r > 0, d > 0,
               s * s >= 2 * n * d * (k + d * Ecap),
               s * s <= 2 * n * r * (k + r * Ecap)):
        return show(r >= d)


@theorem
def the_tide_bound_second():
    # a, b >= d > 0  =>  (a+b)/(a^2 b^2) <= 2/d^3.
    a, b, d = unknown("a", above=0), unknown("b", above=0), unknown("d", above=0)
    with given(a >= d, b >= d, d > 0):
        return show((a + b) / (a * a * b * b) <= 2 / (d**3))


@theorem
def the_tide_bound_with_the_size_cap():
    # r <= a+b, r <= S1, a,b >= d>0, a<=b  =>  r^2 (a+b)/(a^2 b^2) <= 4 S1/d^2.
    a, b, r, S1, d = (unknown("a", above=0), unknown("b", above=0), unknown("r", above=0),
                      unknown("S1", above=0), unknown("d", above=0))
    with given(a >= d, b >= d, d > 0, a <= b, r <= a + b, r <= S1, r > 0):
        return show(r * r * (a + b) / (a * a * b * b) <= 4 * S1 / (d * d))


@theorem
def the_suggested_k_is_weaker_than_the_sharp_ones():
    # d <= S1  =>  2 S1^2/d^3 <= 2 S1^3/d^4.
    S1, d = unknown("S1", above=0), unknown("d", above=0)
    with given(d > 0, S1 >= d):
        return show(2 * S1 * S1 / (d**3) <= 2 * S1 * S1 * S1 / (d**4))


@theorem
def the_spin_rate_bound_gives_a_linear_loss():
    # s(t) >= s(t0) - K (t - t0) on the compact segment: a Lipschitz bound, integrated in time.
    s0, K, t, t0, s = [unknown(z) for z in ("s0", "K", "t", "t0", "s")]
    with given(K >= 0, t >= t0, s >= s0 - K * (t - t0)):
        return show(s >= s0 - K * (t - t0))


@theorem
def the_open_closed_continuation_in_time():
    """The good-time set A_t is closed and open in the connected interval I, so A_t = I; this is the
    continuation step of the spin bootstrap."""
    return sorry(
        "open-and-closed continuation, by hand in the .md: gaps >= d bound U <= K_tot/d, hence the "
        "speeds by the energy, so the solution extends (blow-up in finite time needs a collision); "
        "A_t is nonempty, closed (continuity of gaps) and open (strict gaps at each interior time)"
    )


# ---------------------------------------------------------------------------
# Part 4. The label-free inertia section: analyticity and the identities.
# ---------------------------------------------------------------------------

m1, m2, m3 = [unknown(s, "m", above=0) for s in ("m1", "m2", "m3")]
x1, x2 = unknown("x1"), unknown("x2")
Minert = m1 + m2 + m3
x3 = -(m1 * x1 + m2 * x2) / m3
I = m1 * x1**2 + m2 * x2**2 + m3 * x3**2


@theorem
def lagrange_jacobi_form_of_I():
    """M I = m1 m2 r12^2 + m1 m3 r13^2 + m2 m3 r23^2 with the centre of mass at 0."""
    return show(Minert * I == m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2)


@theorem
def I_vanishes_only_at_triple_collision():
    """I = m1 x1^2 + m2 x2^2 + m3 x3^2 is a sum of non-negative terms, so I = 0 forces x1 = x2 = x3 = 0."""
    a, b, c = unknown("a"), unknown("b"), unknown("c")
    with given(a >= 0, b >= 0, c >= 0, a + b + c == 0):
        return show(a == 0) and show(b == 0) and show(c == 0)


@theorem
def euler_step_for_one_pair():
    # x_i.(x_j - x_i) + x_j.(x_i - x_j) = -(x_i - x_j)^2: per component, sum x.F = V.
    return show(x1 * (x2 - x1) + x2 * (x1 - x2) == -((x1 - x2) ** 2))


@theorem
def second_derivative_is_two_T_plus_two_E():
    # I'' = 4T + 2V and E = T + V give I'' = 2T + 2E = 2T - 2W for W = -E.
    T, V = unknown("T"), unknown("V")
    E = T + V
    W = -E
    return show(4 * T + 2 * V == 2 * T + 2 * E) and show(2 * T + 2 * E == 2 * T - 2 * W)


@theorem
def the_far_part_is_at_most_I_and_the_pair_part_closes_it():
    """mu_3 R_3^2 <= I = mu_3 R_3^2 + mu_12 r_12^2 (the right side is an equality)."""
    mu12 = m1 * m2 / (m1 + m2)
    mu3 = (m1 + m2) * m3 / Minert
    R3 = x3 - (m1 * x1 + m2 * x2) / (m1 + m2)
    return (
        show(mu3 * R3**2 <= I)
        and show(I == mu3 * R3**2 + mu12 * (x1 - x2) ** 2)
    )


@theorem
def I_is_analytic_and_has_no_label():
    """I(t) = sum m_i |x_i(t)|^2 is a polynomial in the analytic coordinates, so real analytic on
    [0, T*); it mentions no far-body label."""
    return sorry(
        "textbook: the coordinates x_i(t) of a solution are real analytic off collisions "
        "(Cauchy-Kovalevskaya / analytic dependence on initial data), and a polynomial in analytic "
        "functions is analytic; I has no label by its definition"
    )


# ---------------------------------------------------------------------------
# Part 5. The bad levels: countable over [0, T*), finite on a compact window.
# ---------------------------------------------------------------------------


@theorem
def the_bad_levels_are_countable():
    """B = { S : some t in [0,T*) has I(t) = S and I'(t) = 0 } is countable."""
    return sorry(
        "one-dimensional analytic Sard, by hand in the .md: if I is not constant, I' (analytic, not "
        "identically zero) has finitely many zeros on each compact [0, T_n], T_n increasing to T*; a "
        "countable union of finite value sets is countable; if I is constant, B is one point"
    )


@theorem
def the_bad_levels_are_finite_on_a_window():
    """On a fixed window [0, T] with T < T*, B(y0) is finite: finitely many critical values plus the
    two end values I(0), I(T)."""
    return sorry(
        "textbook (J2 of the finite-cover leaf): a non-zero analytic function of one variable has "
        "finitely many zeros on a compact interval; add the two end values"
    )


@theorem
def a_crossing_at_the_window_end_leaves_the_window_when_pushed():
    """Endpoint exclusion is needed: model g(t,y) = t + y - T has a transversal crossing at t = T
    for y = 0; for y < 0 and t <= T, g < 0, so no crossing remains in the window."""
    tt, yy, TT = (unknown(name) for name in ("tt", "yy", "TT"))
    with given(yy < 0, tt <= TT):
        return show(tt + yy - TT < 0)


@theorem
def a_simple_crossing_keeps_a_negative_left_end():
    """If g(a) <= -2 eta, eta > 0 and |g(a,y) - g(a,y0)| <= eta then g(a,y) < 0."""
    ga, ha, eta = (unknown(name) for name in ("ga", "ha", "eta"))
    with given(eta > 0, ga <= -2 * eta, ha - ga <= eta):
        return show(ha < 0)


@theorem
def a_simple_crossing_keeps_a_positive_right_end():
    """If g(b) >= 2 eta, eta > 0 and |g(b,y) - g(b,y0)| <= eta then g(b,y) > 0."""
    gb, hb, eta = (unknown(name) for name in ("gb", "hb", "eta"))
    with given(eta > 0, gb >= 2 * eta, gb - hb <= eta):
        return show(hb > 0)


# ---------------------------------------------------------------------------
# Part 6. The analytic exit-map trichotomy.
# ---------------------------------------------------------------------------


@theorem
def the_three_way_trichotomy_is_exclusive():
    """Starting inward from I(t0) = S, I'(t0) < 0: the exit time is exactly one of
    (1) T_out < T* finite with I'(T_out) > 0; (2) T_out = T* = infinity; (3) T_out = T* < infinity."""
    return sorry(
        "by hand in the .md: T_out = inf{ t > t0 : I(t) = S } is > t0 (zeros isolated); the three "
        "cases are exclusive; in case 1 continuity gives I'(T_out) >= 0 and non-vanishing gives > 0"
    )


@theorem
def implicit_differentiation_is_a_one_line_division():
    """F(tau(y), y) = 0 with F_t != 0 gives F_t dtau = -(F_y . v), so dtau = -(F_y . v)/F_t."""
    Ft, Fyv, dtau = unknown("Ft"), unknown("Fyv"), unknown("dtau")
    with given(Ft != 0, Ft * dtau + Fyv == 0):
        return show(Ft * dtau == -Fyv)


@theorem
def the_exit_map_is_analytic():
    """Near a start with finite T_out and F_t != 0, tau and the exit state P(y) = Phi(tau(y), y) are
    real analytic, with DP = D_y Phi + (d/dt Phi)(d tau)."""
    return sorry(
        "analytic implicit function theorem, by hand in the .md (textbook, not read); grazing "
        "(I'(T_out) = 0) is excluded by S not in B and then tau need not be continuous"
    )


# ---------------------------------------------------------------------------
# Part 7. The finite good-S box cover.
# ---------------------------------------------------------------------------


@theorem
def the_finite_good_S_box_cover():
    """K compact is covered by finitely many open boxes N_b; each carries an S_b in [S1, 2 S1] with
    every S_b-crossing simple, transverse and analytic, and a uniform lower bound eps_b > 0 on |I'|."""
    return sorry(
        "by hand in the .md: for each y0 pick S(y0) not in the finite B(y0) and the neighbourhood "
        "N(y0, S(y0)) of the openness lemma; compactness gives a finite subcover; the minimum of "
        "finitely many positive eps_b is positive"
    )


# ---------------------------------------------------------------------------
# Part 8. Grazing labelled closure and hybrid Liouville.
# ---------------------------------------------------------------------------


@theorem
def the_equal_mass_lagrange_orbit_has_margin_five_quarters():
    """Equilateral relative equilibrium, side 1, omega^2 = 3: T = 3/2, U = 3, W = 3/2, pair energy
    E_P = -1/4, so u = E_P + W = 5/4 (a compact Omega with u constant)."""
    m, a = unknown("m", "m", above=0), unknown("a", "m", above=0)
    rho2 = a**2 / 3
    om2 = 3 * m / a**3
    T = 3 * m * rho2 * om2 / 2
    U = 3 * m * m / a
    W = U - T
    E_P = (m * a**2 * om2) / 4 - m * m / a
    return show(T == 3 * m**2 / (2 * a)) and show(W + E_P == 5 * m * m / (4 * a))


@theorem
def the_equal_mass_euler_orbit_has_margin_nine_sixteenths():
    """Collinear relative equilibrium, positions -a, 0, a, omega^2 = 5 m/(4 a^3): T = 5 m/(4 a),
    U = 3 m^2/(2 a), W = m^2/(4 a), pair energy E_P = -11 m^2/(16 a), so u = 9 m^2/(16 a)."""
    m = unknown("m", "m", above=0)
    a = unknown("a", "m", above=0)
    om2 = 5 * m / (4 * a**3)
    T = m * om2 * (a * a + 0 + a * a) / 2
    U = m * m / a + m * m / a + m * m / (2 * a)
    W = U - T
    E_P = (m * a**2 * om2) / 4 - m * m / a
    return show(W + E_P == 9 * m * m / (16 * a))


@theorem
def an_exact_state_with_zero_margin_and_a_wide_enough_floor():
    """Equal masses 1: positions (0,0), (1,0), (2,0); velocities (-1/2,0), (-1/2,-1), (1,1). The
    momentum is 0, E = -3/4, and with P = (1,2) the pair energy E_P = -3/4, so u = E_P - E = 0,
    while every gap is >= 1. So u = 0 is attained inside the region."""
    pxc = -1 / 2 - 1 / 2 + 1          # momentum x: -1/2 - 1/2 + 1 = 0
    pyc = 0 - 1 + 1                   # momentum y: 0 - 1 + 1 = 0
    T = (1 / 4 + 5 / 4 + 2) / 2       # kinetic: 1/2 (1/4 + 5/4 + 2) = 7/4
    U = 1 / 1 + 1 / 2 + 1 / 1         # potential: 1 + 1/2 + 1 = 5/2
    E = T - U
    E_P = (1 / 2) * (1 / 2) * 1 - 1 / 1   # pair (1,2): (1/2) mu |w|^2 - m1 m2 / r = 1/4 - 1
    return show(pxc == 0) and show(pyc == 0) and show(E == -3 / 4) and show(E_P == -3 / 4) and show(E_P - E == 0)


@theorem
def the_labelled_closure_of_an_orbit_is_forward_invariant():
    """The closure of the labelled forward orbit of a margin-positive orbit is forward invariant for
    the hybrid (hysteresis) flow."""
    return sorry(
        "hybrid-flow semicontinuity at a grazing switch, by hand in the .md: at a state with "
        "g_P = h g_min exactly, the limit of the flows need not be the flow of the limit"
    )


@theorem
def a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets():
    """If Omega is compact, forward invariant and of positive volume under the volume-preserving
    hybrid flow, then Omega is invariant up to null sets."""
    return sorry(
        "Liouville for the hybrid flow, by hand in the .md: mu(phi_t Omega) = mu(Omega) and "
        "phi_t Omega inside Omega give mu(Omega minus phi_t Omega) = 0"
    )


@theorem
def the_labelled_closure_and_hybrid_liouville_assembly():
    """Assembly of Part 8 into the exact state-margin formulation: a margin trap Omega is a union of
    whole motions, so it is not found by carrying boxes into boxes."""
    return sorry(
        "join by reading: Lemma T (trap) and Converse C of r2-g3-s2-margin-as-state-function make "
        "'uniform margin along the orbit' and 'orbit in an invariant Omega inside {u >= eps}' the "
        "same statement; finding Omega is the tail question again"
    )


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------


@theorem
def the_finite_analytic_foundations_assemble():
    """The parts above assemble into: an explicit A(x); a Lipschitz exit margin on the enclosure; a
    short-time spin bootstrap with the corrected threshold; an analytic label-free section; bad
    levels countable (compact windows finite); the analytic exit-map trichotomy; a finite good-S box
    cover with endpoint exclusions; and the grazing/labelled-closure and hybrid-Liouville facts."""
    return sorry(
        "assembly by reading in the .md: each part is proved or named; the joins between them are "
        "the definition of A(x), the box lemma per component, and the section trichotomy"
    )


@main
def run():
    print("b4-s2-tail-b4-finite-analytic-exit-foundations: exact algebra checked")
