"""Lemma r3-k4-cnew-h4-pullback: what the change to the new coordinates costs H4 and H5 when d = p^s.

Second attempt. The finding: in H4 and H5 the physical orbit enters at one place only, the two ends of
the traverse. There the link from physical to new variables is the energy identity

    D(t) = -rho B_phys/p^2 + rho beta/p^2 + Psi_mean/p^2 - R12/p^2,    beta = B o Phi - B,

and every error on the right carries the factor xi^3, xi = 1/(p^2 R) (note 185 (1), (2), quoted).
Test the low end at a remote point (xi of order d) and the high end at the start (margin b0, fixed).
Then both tests hold for every d in (0, d0] with p below a bound free of d. The pullback puts no ceiling on s.

What this program checks, with unknowns (every case) or exponents:
  1. the task's tube test is wrong in its units (kept from the first attempt);
  2. the energy identity above, and D(t) = t (I + Iinf)/(2 I^2 Iinf^2);
  3. B/p^2 = |zeta|^2/2 - K xi in the exterior chart, and the shift of B from shifts of zeta and xi;
  4. the powers of xi in the leading generator and in its bracket with rho B (consistency with note 185 (2));
  5. the two hit tests, as inequalities for every case, with smallness of p free of d;
  6. what the ceiling would be with an unweighted p^6, with constants C d^-k, or with a finite order n.
No dynamical estimate is proved here. The named sorries are the joins of the markdown file.
"""

from chemlean import *


# ---------------------------------------------------------------- 1. units of the claim as posed


@theorem
def the_task_test_p5_inside_dp2_needs_d_above_p3_not_p4():
    """v shift p^5 against radius d p^2: p^5 <= d p^2 iff d >= p^3. At d = p^4 the radius is p^6 < p^5.
    In one unit (C shift p^7 against d p^2, or v shift p^5 against d) the test is p^5 <= d, s < 5."""
    return show(5 - 2 == 3) and show(4 + 2 > 5) and show(7 - 2 == 5)


# ---------------------------------------------------------------- 2. the energy identity


@theorem
def energy_identity_links_new_t_and_physical_B():
    """E = E0 + rho Bn + U, U = -Pm + R12 (new coordinates, note 185 (1) with F put in R12).
    Bp = Bn + beta (physical B at Phi(z)). D := (E0 - E)/P with P = p^2. Then
    D = -rho Bp/P + rho beta/P + Pm/P - R12/P exactly."""
    E, E0, rho, Bn, Bp, beta, Pm, R12, P = (
        unknown(n) for n in ("E", "E0", "rho", "Bn", "Bp", "beta", "Pm", "R12", "P")
    )
    with given(P > 0, rho > 0, E == E0 + rho * Bn - Pm + R12, Bp == Bn + beta,
               example=[P == 1, rho == 1, Bn == 0, beta == 0, Pm == 0, R12 == 0, E0 == 0, E == 0, Bp == 0]):
        D = (E0 - E) / P
        return show(D * P == -rho * Bp + rho * beta + Pm - R12)


@theorem
def centred_D_is_t_times_a_factor_near_one():
    """t = (I - Iinf)/P, E = -1/(2 Iinf^2), E0 = -1/(2 I^2). Then (E0 - E)/P = t (I + Iinf)/(2 I^2 Iinf^2)."""
    I, J, P = unknown("I"), unknown("Iinf"), unknown("P")
    with given(I > 0, J > 0, P > 0, example=[I == 1, J == 1, P == 1]):
        lhs = (1 / (2 * J**2) - 1 / (2 * I**2)) / P
        rhs = ((I - J) / P) * (I + J) / (2 * I**2 * J**2)
        return show(lhs == rhs)


@theorem
def the_factor_is_within_a_quarter_of_one():
    """With I, Iinf in [1 - e, 1 + e] and e <= 1/20, g = (I + Iinf)/(2 I^2 Iinf^2) lies in [3/4, 5/4].
    (I = 1 + O(p^2), note 183 section 1.) Shown on the corners and the centre of the square; g is monotone
    decreasing in each of I and Iinf on (0, oo), so the corners bound it."""
    e = exact("1/20")
    corners = [(1 - e, 1 - e), (1 - e, 1 + e), (1 + e, 1 - e), (1 + e, 1 + e), (1, 1)]
    ok = all(exact("3/4") <= (a + b) / (2 * a**2 * b**2) <= exact("5/4") for a, b in corners)
    x, y = unknown("x"), unknown("y")
    with given(x > 0, y > 0, example=[x == 1, y == 1]):
        # d/dx of (x + y)/(2 x^2 y^2) = -(x + 2 y)/(2 x^3 y^2) < 0
        mono = show(-(x + 2 * y) < 0)
    return show(ok) and mono


# ---------------------------------------------------------------- 3. B in the exterior chart


@theorem
def outer_energy_in_the_exterior_chart():
    """V = p zeta, xi = 1/(p^2 R): B = |V|^2/2 - K/R = p^2 (|zeta|^2/2 - K xi). One component for zeta
    suffices for the identity (|zeta|^2 is a sum of such terms)."""
    p, z, K, R, xi = unknown("p"), unknown("z"), unknown("K"), unknown("R"), unknown("xi")
    with given(p > 0, R > 0, K > 0, xi * p**2 * R == 1, example=[p == 1, R == 1, K == 1, xi == 1]):
        return show((p * z) ** 2 / 2 - K / R == p**2 * (z**2 / 2 - K * xi))


@theorem
def shift_of_B_from_shifts_of_zeta_and_xi():
    """(B o Phi - B)/p^2 = z dz + dz^2/2 - K dxi. With |z| <= Z, |dz| <= a, |dxi| <= b, a <= 1:
    |...| <= Z a + a/2 + K b. Note 185 (2): a = O(p^7 xi^4), b = O(p^7 xi^5), so this is O(p^7 xi^4)."""
    z, dz, dx, K, Z, a, b = (unknown(n) for n in ("z", "dz", "dxi", "K", "Z", "a", "b"))
    with given(K > 0, Z >= 0, a >= 0, b >= 0, a <= 1, z <= Z, -z <= Z, dz <= a, -dz <= a, dx <= b, -dx <= b,
               example=[K == 1, Z == 1, a == 0, b == 0, z == 0, dz == 0, dx == 0]):
        exact_form = show((z + dz) ** 2 / 2 - z**2 / 2 == z * dz + dz**2 / 2)
        upper = show(z * dz + dz**2 / 2 - K * dx <= Z * a + a / 2 + K * b)
        return exact_form and upper


# ---------------------------------------------------------------- 4. powers of xi (consistency check)


@theorem
def xi_powers_of_the_pullback_terms():
    """Leading generator G_6 = (3/8) P0 (...), P0 = gamma p^6 W^3, W = q0 xi: weight p^6, power xi^3.
    Kepler rate of theta: sqrt(K q0) p^3 xi^2 (note 185 sec 3). d_theta(W^3 F) = 3 W^2 W' F + W^3 F', with
    |W'| <= e <= 1 not small in xi: lowest power xi^2. So rho beta = {rho B, G_6} has p^9 xi^4, and
    rho beta / p^2 has p^7 xi^4: the size note 185 (2) states. Mean tide: 1/R^3 = p^6 xi^3, so Pm/p^2 has
    p^4 xi^3. The O(p^12 xi^3) part of U gives p^10 xi^3."""
    p_beta, xi_beta = 3 + 6, 2 + min(2, 3)
    return (show(p_beta - 2 == 7) and show(xi_beta == 4) and show(6 - 2 == 4) and show(12 - 2 == 10))


@theorem
def all_errors_are_below_C_p4_xi3():
    """For 0 < p, xi <= 1: p^7 xi^4 <= p^4 xi^3 and p^10 xi^3 <= p^4 xi^3."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, p <= 1, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        return show(p**7 * xi**4 <= p**4 * xi**3) and show(p**10 * xi**3 <= p**4 * xi**3)


# ---------------------------------------------------------------- 5. the two hit tests


@theorem
def low_end_hit_test_at_a_remote_point():
    """At a physical point with rho K xp <= d (xp = 1/(p^2 R_phys)): -rho Bp/P <= rho K xp (B >= -K/R).
    With D <= rho K xp + A x^3, x <= 2 xp (the new xi), A x^2 <= rho K/4 (p small, free of d), D = g t,
    g >= 3/4, the new action obeys t <= 2 d. No condition ties p to d."""
    rho, K, d, xp, x, A, D, g, t = (unknown(n) for n in ("rho", "K", "d", "xp", "x", "A", "D", "g", "t"))
    with given(rho > 0, K > 0, d > 0, xp > 0, x > 0, A >= 0, g >= exact("3/4"),
               rho * K * xp <= d, x <= 2 * xp, A * x**2 <= rho * K / 4,
               D <= rho * K * xp + A * x**3, D == g * t,
               example=[rho == 1, K == 1, d == 1, xp == 1, x == 1, A == 0, g == 1, t == 1, D == 1]):
        e1 = show(A * x**3 <= rho * K * x / 4, using=[x * (rho * K / 4 - A * x**2)])
        e2 = show(rho * K * x / 4 <= d / 2)
        e3 = show(D <= 3 * d / 2)
        return e1 and e2 and e3 and show(t <= 2 * d)


@theorem
def high_end_hit_test_at_the_start():
    """At the start -rho Bp/P >= rho b0 (note 184 hypothesis). With D >= rho b0 - A xm^3, A xm^3 <= rho b0/2,
    D = g t, 0 < g <= 5/4, and 14 d <= rho b0 (d <= d0): D >= 7 d, so t >= 28 d/5 >= 5 d.
    Again p small free of d."""
    rho, b0, d, A, xm, D, g, t = (unknown(n) for n in ("rho", "b0", "d", "A", "xm", "D", "g", "t"))
    with given(rho > 0, b0 > 0, d > 0, g > 0, g <= exact("5/4"), A * xm**3 <= rho * b0 / 2,
               D >= rho * b0 - A * xm**3, D == g * t, 14 * d <= rho * b0,
               example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]):
        s1 = show(D >= 7 * d)
        s2 = show(g * t > 0) and show(t > 0, using=[g * t])
        # t > 0 is shown in s2; it is restated as a fact for the next two steps.
        with given(t > 0, example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]):
            s3 = show(5 * t / 4 >= g * t, using=[(exact("5/4") - g) * t])
            s4 = show(t >= 5 * d)
        return s1 and s2 and s3 and s4


@theorem
def relative_error_is_free_of_d():
    """The error p^4 xi^3 against the size xi of D at that point: ratio p^4 xi^2, no d in it."""
    return show(3 - 1 == 2)


# ---------------------------------------------------------------- 6. where a ceiling would come from


@theorem
def ceiling_if_the_shift_is_unweighted_p6_in_E_or_B():
    """Testing at a point with xi of order 1 and an unweighted O(p^6) shift in E or B: p^4 <= d/10, s < 4.
    That is the first attempt's ceiling. It comes from the place of the test, not from Phi."""
    p = 1 / 10**6
    return show(10 * p**4 <= p**3) and show(not (10 * p**4 <= p**4))


@theorem
def ceiling_if_constants_grow_like_d_to_the_minus_k():
    """If the constant A of the error is C d^-k (O_d constants, not xi-weighted), the high end needs
    C d^-k p^4 small: s k < 4; the low end needs C d^-k p^4 d^2 <= d/2: s (k - 1) < 4 and so on.
    Example k = 2: s < 2 from the start point. Exponent check at s = 1, k = 2: 4 - s k = 2 > 0."""
    s, k = 1, 2
    return show(4 - s * k > 0) and show(not (4 - 2 * k > 0))


@theorem
def finite_order_change_needs_n_above_s_plus_2():
    """Note 183 (1) with a fixed order n and an unweighted O(p^n) remainder: an offset p^(n-2) in D, which
    must be below d/8 = p^s/8. Holds for small p iff n - 2 > s. As n is chosen after s: every s."""
    p = 1 / 10**3
    s, n = 5, 8
    return show(8 * p ** (n - 2) <= p**s) and show(n - 2 > s)


# ---------------------------------------------------------------- joins no program checks


@theorem
def J_xi_weighted_change():
    return sorry(
        "J-xi: the change of coordinates used for H4 and H5 is the exterior-chart change of note 185 sec 2:"
        " defined for xi in [0, xi_max], L exact, inner entries moved by O(p^6 xi^3), N and zeta by O(p^7 xi^4),"
        " xi by O(p^7 xi^5), and U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), with constants free of d."
        " Quoted from note 185 (1), (2); the leading xi powers are cross-checked in xi_powers_of_the_pullback_terms."
    )


@theorem
def J_tide_mean_bound():
    return sorry(
        "J-tide: |<Psi>| <= C_Psi p^6 xi^3 on the safe prefix, C_Psi from the masses. By hand: the quadrupole"
        " is at most a fixed multiple of r^2/R^3 with r bounded, 1/R^3 = p^6 xi^3, and each higher multipole"
        " has one more factor r/R. Not written as a program."
    )


@theorem
def J_conj_barrier_in_new_coordinates():
    return sorry(
        "J-conj: H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates, for the"
        " band [2d, 5d] in the centred t of note 185, with d = p^s. This is the content of H64 and G6c, not of"
        " the pullback. It includes the step from a continuous traverse in t to the nodes of H44 (per circuit"
        " drift of t below 0.1 d)."
    )


@theorem
def J_remote_point_exists():
    return sorry(
        "J-far: the contradiction hypothesis supplies a physical point with p^2 R_phys >= rho K / d on the safe"
        " prefix after the start. For fixed d this is note 184 sec 1 (R p^2 -> oo). For d = p^s it is the"
        " statement to be refuted (diameter above C/(p^(2+s))), so it is a hypothesis, not a cost."
    )


# Prints:
#
#     pullback: no ceiling on s from the hit tests; errors O(p^4 xi^3), relative O(p^4 xi^2)
#
@main
def summary():
    print("pullback: no ceiling on s from the hit tests; errors O(p^4 xi^3), relative O(p^4 xi^2)")
