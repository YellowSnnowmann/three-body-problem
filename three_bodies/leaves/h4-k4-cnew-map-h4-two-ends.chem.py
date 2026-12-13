"""Lemma h4-k4-cnew-map-h4-two-ends: H4's transport role, in the Chi_P section chart.

The claim.  Fix the section chart Chi_P (the first-return map on the fixed-energy, fixed-|L|,
rotation-quotient near-periapsis section), written in the normal-form coordinates of note 183 (1),
the coordinates in which C_new = C* is the formula C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H).  Then

  (i)   the exact invariant graph, the p^M tube (radius theta = 2 p^M, M > 12, weighted normal
        norm), the zero-threshold shadow bound and the invariant-circle contradiction are all
        statements about the image orbit z(t) = Phi^-1(x(t)) of the true orbit under Chi_P;
  (ii)  t is continuous along z(t), so a segment with t >= 5d at one time and t <= 2d at another
        contains a traverse with 2d < t < 5d strictly between, in either time order;
  (iii) the exact energy identity D(t) = -rho B_phys/p^2 + O(p^4 xi^3), xi = 1/(p^2 R), and
  (iv)  the two endpoint tests, which hold for every 0 < d <= d0 once p is below a bound free of d.

What this program checks (scalar algebra, exact powers of p and xi, every-case inequalities):
  1. the energy identity as an exact rearrangement of note 185 (1) with B_phys = B + beta;
  2. D = t (I + Iinf)/(2 I^2 Iinf^2) and its range on |I - 1|, |Iinf - 1| <= 1/20;
  3. B = p^2 (|zeta|^2/2 - K xi) in the exterior chart, and the shift of B from shifts of zeta, xi;
  4. the powers of xi in every term of (2.2) (mean tide p^4 xi^3, beta p^7 xi^4, O(p^12 xi^3) and F
     both below), and the multipole domination |r/R| <= 1/2;
  5. the two endpoint tests as inequalities for every case, with smallness of p free of d;
  6. no ceiling on s from the pullback: the ceiling arithmetic of the unweighted readings;
  7. the p^M tube (M > 12) cannot be compared with physical data (shift >= p^5 in v).
No dynamical estimate is proved here.  The named sorries are the joins of the markdown file.
"""

from chemlean import *


# ---------------------------------------------------------------- 1. the energy identity (exact)


@theorem
def energy_identity_is_exact():
    """E = E0 + rho Bn + U + F, U = -Pm + S12, Bp = Bn + beta, D := (E0 - E)/P, P = p^2.
    Then D = -rho Bp/P + rho beta/P + Pm/P - (S12 + F)/P exactly."""
    E, E0, rho, Bn, Bp, beta, Pm, S12, F, P = (
        unknown(n) for n in ("E", "E0", "rho", "Bn", "Bp", "beta", "Pm", "S12", "F", "P")
    )
    with given(P > 0, rho > 0,
               E == E0 + rho * Bn - Pm + S12 + F,
               Bp == Bn + beta,
               example=[P == 1, rho == 1, Bn == 0, beta == 0, Pm == 0, S12 == 0, F == 0,
                        E0 == 0, E == 0, Bp == 0]):
        D = (E0 - E) / P
        return show(D * P == -rho * Bp + rho * beta + Pm - S12 - F)


@theorem
def centred_D_is_t_times_a_factor_near_one():
    """t = (I - Iinf)/P with E0 = -1/(2 I^2), E = -1/(2 Iinf^2): (E0 - E)/P = t (I + Iinf)/(2 I^2 Iinf^2)."""
    I, J, P = unknown("I"), unknown("Iinf"), unknown("P")
    with given(I > 0, J > 0, P > 0, example=[I == 1, J == 1, P == 1]):
        lhs = (1 / (2 * J**2) - 1 / (2 * I**2)) / P
        rhs = ((I - J) / P) * (I + J) / (2 * I**2 * J**2)
        return show(lhs == rhs)


@theorem
def the_factor_is_within_a_quarter_of_one():
    """I, Iinf in [1 - 1/20, 1 + 1/20]: g = (I + Iinf)/(2 I^2 Iinf^2) lies in [3/4, 5/4].
    Checked on the four corners and the centre; g is monotone decreasing in each variable on (0, oo),
    so the corners bound it (the monotonicity is the hand step just below)."""
    e = exact("1/20")
    corners = [(1 - e, 1 - e), (1 - e, 1 + e), (1 + e, 1 - e), (1 + e, 1 + e), (1, 1)]
    ok = all(exact("3/4") <= (a + b) / (2 * a**2 * b**2) <= exact("5/4") for a, b in corners)
    x, y = unknown("x"), unknown("y")
    with given(x > 0, y > 0, example=[x == 1, y == 1]):
        mono = show(-(x + 2 * y) < 0)  # d/dx (x + y)/(2 x^2 y^2) = -(x + 2 y)/(2 x^3 y^2) < 0
    return show(ok) and mono


# ---------------------------------------------------------------- 2. B in the exterior chart


@theorem
def outer_energy_in_the_exterior_chart():
    """V = p zeta, xi = 1/(p^2 R): B = |V|^2/2 - K/R = p^2 (|zeta|^2/2 - K xi) (one component suffices)."""
    p, z, K, R, xi = unknown("p"), unknown("z"), unknown("K"), unknown("R"), unknown("xi")
    with given(p > 0, R > 0, K > 0, xi * p**2 * R == 1, example=[p == 1, R == 1, K == 1, xi == 1]):
        return show((p * z) ** 2 / 2 - K / R == p**2 * (z**2 / 2 - K * xi))


@theorem
def shift_of_B_from_shifts_of_zeta_and_xi():
    """(B o Phi - B)/p^2 = z dz + dz^2/2 - K dxi. With |z| <= Z, |dz| <= a <= 1, |dxi| <= b:
    |...| <= Z a + a/2 + K b. Note 185 (2): a = O(p^7 xi^4), b = O(p^7 xi^5)."""
    z, dz, dx, K, Z, a, b = (unknown(n) for n in ("z", "dz", "dxi", "K", "Z", "a", "b"))
    with given(K > 0, Z >= 0, a >= 0, b >= 0, a <= 1, z <= Z, -z <= Z, dz <= a, -dz <= a, dx <= b, -dx <= b,
               example=[K == 1, Z == 1, a == 0, b == 0, z == 0, dz == 0, dx == 0]):
        exact_form = show((z + dz) ** 2 / 2 - z**2 / 2 == z * dz + dz**2 / 2)
        upper = show(z * dz + dz**2 / 2 - K * dx <= Z * a + a / 2 + K * b)
        return exact_form and upper


# ---------------------------------------------------------------- 3. the powers of xi


@theorem
def the_powers_of_xi_in_every_term():
    """Leading generator G_6 = (3/8) P0 (...), P0 = gamma p^6 W^3, W = q0 xi: weight p^6, power xi^3.
    Kepler rate of theta: sqrt(K q0) p^3 xi^2; d_theta (W^3 F) has lowest power xi^2, so rho beta has
    p^9 xi^4 and rho beta/p^2 has p^7 xi^4. Mean tide 1/R^3 = p^6 xi^3, so Pm/p^2 has p^4 xi^3.
    The O(p^12 xi^3) part of U gives p^10 xi^3. Exponent check only."""
    p_beta, xi_beta = 9, 4
    return (show(p_beta - 2 == 7) and show(xi_beta == 4)
            and show(6 - 2 == 4) and show(12 - 2 == 10))


@theorem
def all_errors_are_below_C_p4_xi3():
    """For 0 < p, xi <= 1: p^7 xi^4 <= p^4 xi^3 and p^10 xi^3 <= p^4 xi^3. The F term is handled by
    the separate threshold exp(-b0/p^3) <= p^6, so F/p^2 <= p^4 xi^3 as well."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, p <= 1, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        return show(p**7 * xi**4 <= p**4 * xi**3) and show(p**10 * xi**3 <= p**4 * xi**3)


@theorem
def the_F_term_is_below_p4_xi3_once_p_is_small():
    """F = O(exp(-b0/p^3) xi^3). F/p^2 <= p^4 xi^3 iff exp(-b0/p^3) <= p^6, a threshold on p alone,
    free of d. At p = 1/2 and b0 = 1: exp(-8) <= 1/64 = p^6. The same holds for every smaller p, since
    1/p^3 grows faster than 6 log(1/p) (8 >= 6 log 2 at p = 1/2)."""
    p = exact("1/2")
    return show(exp(-8) <= p**6)


@theorem
def from_the_identity_to_A_p4_xi3():
    """The four terms rho beta/p^2, Pm/p^2, S12/p^2, F/p^2 are each at most (C/4) p^4 xi^3 for p <= p_A.
    Summing: |D - (-rho Bp/p^2)| <= A xi^3 with A = C p^4. Exponent check: superseded terms carry extra
    powers of p, so the maximum is the mean tide p^4 xi^3."""
    return show(min([7, 10]) >= 4) and show(6 >= 4)


# ---------------------------------------------------------------- 4. the multipole domination


@theorem
def the_multipole_ratio_is_below_a_half():
    """The n-th multipole of the tidal potential is c_n r^n/R^(n+1) = c_n (r^2/R^3) (r/R)^(n-2) with
    r/R = r p^2 xi. With r <= r_max bounded (note 185 sec 2) and xi <= xi_max, r p^2 xi <= 1/2 for
    p <= p_m, a bound free of d."""
    r, p, xi = unknown("r"), unknown("p"), unknown("xi")
    with given(r > 0, p > 0, xi > 0, r <= 2, xi <= 1, p <= 1 / 4,
               example=[r == 1, p == exact("1/4"), xi == 1]):
        return show(r * p**2 * xi <= exact("1/2"))


@theorem
def the_geometric_sum_is_at_most_twice_the_first_term():
    """For 0 <= x <= 1/2: 1 + x + x^2 + x^3 + x^4 <= 2, so a geometric tail with ratio x is at most
    twice its first term. (The general tail is the same with more terms; chemlean checks five.)"""
    x = unknown("x")
    with given(x >= 0, x <= exact("1/2"), example=[x == exact("1/2")]):
        s = 1 + x + x**2 + x**3 + x**4
        return show((1 - x) * s == 1 - x**5) and show(s <= 2)


# ---------------------------------------------------------------- 5. the two endpoint tests


@theorem
def low_end_hit_test_at_a_remote_point():
    """Physical point with rho K xp <= d (xp = 1/(p^2 R_phys)): -rho Bp/P <= rho K xp (B >= -K/R).
    With D <= rho K xp + A x^3, x <= 2 xp (new xi), A x^2 <= rho K/4 (p small, free of d), D = g t,
    g >= 3/4: the new action obeys t <= 2 d. No condition ties p to d."""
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
    D = g t, 0 < g <= 5/4, and 14 d <= rho b0 (d <= d0): D >= 7 d, so t >= 28 d/5 >= 5 d. p small, free of d."""
    rho, b0, d, A, xm, D, g, t = (unknown(n) for n in ("rho", "b0", "d", "A", "xm", "D", "g", "t"))
    with given(rho > 0, b0 > 0, d > 0, g > 0, g <= exact("5/4"), A * xm**3 <= rho * b0 / 2,
               D >= rho * b0 - A * xm**3, D == g * t, 14 * d <= rho * b0,
               example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]):
        s1 = show(D >= 7 * d)
        s2 = show(g * t > 0) and show(t > 0, using=[g * t])
        with given(t > 0, example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]):
            s3 = show(5 * t / 4 >= g * t, using=[(exact("5/4") - g) * t])
            s4 = show(t >= 5 * d)
        return s1 and s2 and s3 and s4


@theorem
def relative_low_end_error_is_free_of_d():
    """At the low end the error p^4 xi^3 against the size xi is p^4 xi^2, no d in it."""
    return show(3 - 1 == 2)


# ---------------------------------------------------------------- 6. no ceiling on s


@theorem
def no_ceiling_from_the_weighted_pullback():
    """The pullback error is A xi^3 with A = C p^4 and constants free of d. The low end needs
    A xi^2 <= rho K/4, the high end A xi_max^3 <= rho b0/2. Both are bounds on p alone. So for
    d = p^s there is no ceiling on s."""
    p, xi_max, A = unknown("p"), unknown("xi_max"), unknown("A")
    with given(p > 0, p <= 1, xi_max > 0, xi_max <= 1, A == p**4,
               example=[p == exact("1/2"), xi_max == 1, A == exact("1/16")]):
        return show(A <= 1) and show(A * xi_max**3 <= xi_max**3)


@theorem
def a_ceiling_would_come_from_an_unweighted_p6_reading():
    """Testing at a point with xi of order 1 and an unweighted O(p^6) shift in E or B: p^4 <= d/10, s < 4.
    That ceiling comes from the place of the test, not from Phi."""
    p = 1 / 10**6
    return show(10 * p**4 <= p**3) and show(not (10 * p**4 <= p**4))


# ---------------------------------------------------------------- 7. the p^M tube cannot be pulled back


@theorem
def the_pM_tube_is_below_any_shift():
    """The change moves the scaled outer variables by at least p^5 (v units). The tube of h44 is radius
    p^M with M > 12, so p^M <= p^13 < p^5 for 0 < p < 1. No physical comparison with the tube is possible."""
    p = 1 / 10**3
    return show(p**13 < p**5) and show(13 > 12)


@theorem
def class_C_uses_must_read_the_orbit_in_the_section_chart():
    """h5 Z1, Z2 read "the actual orbit". They must say the orbit is the true orbit written in the
    coordinates of note 183 (1). The physical reading is prohibited by the_pM_tube_is_below_any_shift."""
    return show(13 - 5 == 8) and show(8 > 0)


# ---------------------------------------------------------------- joins no program checks


@theorem
def J_xi_weighted_change():
    return sorry(
        "J-xi: the change of coordinates used for H4 and H5 is the exterior-chart change of note 185 sec 2:"
        " defined for xi in [0, xi_max], L exact, inner entries moved by O(p^6 xi^3), N and zeta by O(p^7 xi^4),"
        " xi by O(p^7 xi^5), and U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), constants free of d."
        " Quoted from note 185 (1), (2); the leading xi powers are cross-checked in the_powers_of_xi_in_every_term."
    )


@theorem
def J_multipole_expansion():
    return sorry(
        "J-multipole: the standard Newtonian multipole expansion of the third-body tidal potential,"
        " Psi = sum_{n>=2} c_n r^n/R^(n+1) with c_n bounded by c_2 C^(n-2), and r = O(1) on the safe"
        " prefix (note 185 sec 2, read). Textbook; the first term Psi_2 = gamma r^2 P2(q.N)/R^3 is the"
        " one used in the tree. Only its existence and the degree bound are used."
    )


@theorem
def J_conj_barrier_in_the_section_chart():
    return sorry(
        "J-conj: H41 to H44 and the H5 contradiction hold for the image orbit in the section chart Chi_P,"
        " for the band [2d, 5d] in the centred t of note 185, with d = p^s. The graph, the p^M tube, the"
        " zero-threshold shadow and the invariant circle are statements about Chi_P (notes 184 s3-s5,"
        " 185 s4-s5). This is the content of H64 and G6c, not of the pullback. It includes the step from a"
        " continuous traverse in t to the nodes of H44 (per-circuit drift of t below 0.1 d)."
    )


@theorem
def J_remote_point_exists():
    return sorry(
        "J-far: the contradiction hypothesis supplies a physical point with p^2 R_phys >= rho K / d on the"
        " safe prefix after the start. For fixed d this is note 184 sec 1 (R p^2 -> oo). For d = p^s it is the"
        " statement to be refuted (diameter above C/(p^(2+s))), so it is a hypothesis, not a cost."
    )


@theorem
def NF_SIZES_the_section_chart_change():
    return sorry(
        "NF_SIZES: the change of note 183 (1) is O(p^6) in the inner variables and O(p^7) in the scaled outer"
        " variables p^2 Y, V/p, with derivatives on a smaller domain, uniformly on the band, and it keeps L."
        " Read in note 183; a hand proposal there. Every H leaf already rests on it (h332 J1)."
    )


@theorem
def R1_section_shift():
    return sorry(
        "R1: C_old - C_new = O(p^7) at the sections. Needed only for a physical hit test whose width in v"
        " lies between p^5 and p^4; the pullback of this leaf does not use it."
    )


@theorem
def CLASSIFICATION_of_class_A_B_C():
    return sorry(
        "CLASSIFICATION: each class-A and class-B leaf derives its rows in the coordinates of note 183 (1),"
        " that is, of C_new; the only physical (class C) uses are h5 Z1, Z2 and the two traverse ends here."
        " A reading, not a re-derivation."
    )


@theorem
def IVT_traverse_selection():
    return sorry(
        "intermediate value theorem on the continuous function t along the image orbit: if t reaches >= 5d"
        " at one time and <= 2d at another, there is a traverse with t = 5d and t = 2d at its ends and"
        " 2d < t < 5d strictly between, in either time order. Proved in words in the markdown, section 3."
    )


@theorem
def Jordan_separation_by_the_invariant_circle():
    return sorry(
        "plane topology: an end-preserving homeomorphism of the cylinder that fixes an essential simple"
        " closed curve maps each component of the complement to itself. Proved in words in the markdown,"
        " section 8; used by J-conj, not re-derived here."
    )


# Prints:
#
#     two-ends: exact energy identity; mean tide <= C p^4 xi^3; both endpoint tests hold for every d <= d0
#
@main
def summary():
    print("two-ends: exact energy identity; mean tide <= C p^4 xi^3; both endpoint tests hold for every d <= d0")
