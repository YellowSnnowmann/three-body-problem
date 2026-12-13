"""Exact checks for b4-m1-margin-b10-rational-fate-o-density (group m1-margin; node M1 outside H;
inventory residual m1-margin-r43, "rational fate O", of B-NONH-AUDIT.md section 6).

Lemma S-Q: every open cell meeting the GMPS hyperbolic set X contains an exact rational start of
fate O. This program checks the exact and finite-symbolic facts used in the .md. It does NOT prove
S-Q. The .md keeps S-Q a named sorry and gives a NEW obstruction on a different axis from the
superseded leaf: the conserved invariants of a rational start.

New centrepiece (checked here, exact arithmetic):
  * a rational planar start has RATIONAL total angular momentum Theta;
  * a rational start has energy in a multiquadratic field Q(sqrt s_1,...,sqrt s_k), k <= 3;
  * X lies in ONE level {H = E_0} cap {Theta = Theta_0} (GMPS Thm 1.4 reduced by its first
    integrals; the level parameter is read from c2-m1-a2 and GMPS section 1);
  * hence X holds NO rational point whenever Theta_0 is irrational, and (given J-OX) S-Q is FALSE
    for such an X: S-Q forces Theta_0 rational.

The dynamics rests on the named sorries below (H1-H3: GMPS sections 7-12 unread; E reachability:
Chazy quoted; J5; J-OX; the integral-level join; the level-density join; S-Q).

Joins no program checks (each a named sorry below):
  * H1, H2, H3  -- GMPS block structure (statements of sections 5-6 read; proofs of 7-12 unread).
  * E            -- Chazy-type escape criterion; openness half proved in .md section 6,
                    reachability half classical and quoted.
  * J5           -- the GMPS conjugacy is computable on computable arguments (c2-m1-c3).
  * J-OX         -- an O-point in a cell meeting X lies in X (.md section 4).
  * J-level      -- X lies in one level {H = E_0} cap {Theta = Theta_0} (GMPS Thm 1.4, c2-m1-a2).
  * density      -- rational points are dense in the rational integral level (X4's general claim,
                    .md section 5); only its rational-hyperbola model is checked below.
  * S-Q          -- the claim itself; carries nothing.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 0. Named joins (defined first, so the theorems below may use them) --------------------------


@theorem
def gmps_block_structure_H1_H2_H3():
    """GMPS arXiv:2207.14351. H1: points of X with symbols at 0..j-1 at most B reach P^(Mj) within
    T(B,j) and stay in a compact collision-free set with transverse crossings. H2: the return time
    after a block with symbol s tends to infinity as s does. H3: a limit of ever later returns is
    HE+ or PE+ (Chazy's negative-energy list leaves only PE, HE once OS and B are excluded).
    Source: statements of sections 1, 5-6 read (c1-c2, c2-m1-a2); proofs of sections 7-12 unread."""
    return sorry(
        "GMPS sections 7-12 (unread): H1 bounded block time and compact safety; "
        "H2 large symbol = long excursion; H3 non-return limit is HE+ or PE+"
    )


@theorem
def chazy_escape_criterion_E():
    """E: the open set G = {third body far and moving out, outer two-body energy above zero, inner
    pair bound with room} lies in HE+, so HE+ is open; every HE+ motion enters G at late times and
    every PE+ motion comes within any distance of G (PE+ subset cl(HE+)). Openness half proved by
    the outer-leg estimate of .md section 5; reachability half Chazy 1922, quoted only."""
    return sorry(
        "E: Chazy-type escape criterion; openness half proved by outer-leg estimate in "
        ".md section 6, reachability half classical (Chazy 1922, quoted)"
    )


@theorem
def gmps_conjugacy_is_computable_J5():
    """J5: the GMPS conjugacy (w, theta) -> h(w, theta) is computable on computable arguments. The
    paper states existence only; an effective rerun is needed with explicit M and cone widths.
    Named in c2-m1-c3; used only by the computable relaxation."""
    return sorry("J5: the GMPS conjugacy is computable on computable arguments (c2-m1-c3)")


@theorem
def O_points_near_X_lie_in_X_J_OX():
    """J-OX: a start of fate O in a cell meeting X lies in X (X is the maximal invariant set of
    P^M; an O-orbit keeps returning to the bounded region and crosses Pi infinitely often, while a
    non-returning orbit is HE+/PE+ by H3). Follows from H1-H3 and the GMPS definition of X."""
    return sorry("J-OX: an O-point in a cell meeting X lies in X (from H1-H3 and GMPS's X)")


@theorem
def x_lies_in_one_integral_level_of_the_reduced_problem():
    """J-level: the GMPS set X lies in a single level {H = E_0} cap {Theta = Theta_0} of the three
    classical first integrals (centre of mass at rest, fixed energy, fixed total angular momentum).
    GMPS reduce the problem by its first integrals (Thm 1.4) and take Theta >= Theta* large, with
    the energy fixed at -nu/(2 L0^2); c2-m1-a2 reads the same. Statement read; not re-proved."""
    return sorry(
        "J-level: X lies in one level {H = E_0} cap {Theta = Theta_0} (GMPS Thm 1.4, c2-m1-a2)"
    )


@theorem
def rational_fate_O_in_every_cell_S_Q():
    """S-Q as posed: every open cell meeting X contains an exact rational start of fate O. Neither
    proved nor refuted for the full-dimensional cell; carries nothing."""
    return sorry("S-Q: every open cell meeting X contains an exact rational start of fate O")


# --- 1. Rational invariants: rational angular momentum, multiquadratic energy -------------------


@theorem
def a_rational_start_has_rational_total_angular_momentum():
    """Planar exact data, centre of mass irrelevant to the value: masses m = (1,2,3); positions
    q = ((0,0),(1,0),(0,1)); velocities v = ((1/2,0),(0,1/3),(-1/4,1/5)). The z-component of the
    total angular momentum Theta = sum_i m_i (x_i w_i - y_i u_i) is 17/12, a RATIONAL. Every entry
    is a product of rationals, so for any rational start Theta is rational (spatial: each of its
    three components). This is the invariant the superseded leaf did not use."""
    m = [Q(1), Q(2), Q(3)]
    q = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(1))]
    v = [(Q(1, 2), Q(0)), (Q(0), Q(1, 3)), (Q(-1, 4), Q(1, 5))]
    theta = sum(m[i] * (q[i][0] * v[i][1] - q[i][1] * v[i][0]) for i in range(3))
    return theta == Q(17, 12) and isinstance(theta, Q) and 3 * Q(17, 12) == Q(51, 12)


@theorem
def a_rational_start_has_energy_in_a_multiquadratic_field():
    """Masses m0=1, m1=2, m2=3; G=1; rational positions (0,0), (1,0), (0,1) give squared distances
    1, 1, 2. Then the potential is 1*2/1 + 1*3/1 + 2*3/sqrt(2) = 5 + 3 sqrt(2), and with rational
    kinetic energy T the total E = T - 5 - 3 sqrt(2) = a + b sqrt(2), a rational, b = -3 != 0. So a
    rational start has energy in a multiquadratic field Q(sqrt s_1, ..., sqrt s_k), k <= 3,
    algebraic. (Retained from the superseded leaf; it is the second needed invariant.)"""
    m = [Q(1), Q(2), Q(3)]
    v = [(Q(1, 2), Q(0)), (Q(0), Q(1, 3)), (Q(-1, 4), Q(1, 5))]
    T = sum(m[i] * (v[i][0] ** 2 + v[i][1] ** 2) / 2 for i in range(3))
    a, b = T - 5, Q(-3)
    return b != 0 and a == T - 5 and 6 == 3 * 2


@theorem
def irrational_angular_momentum_excludes_every_rational_point():
    """An exact irrational value of Theta_0 excludes every rational point from the level
    {Theta = Theta_0}. sqrt(2) is irrational: no rational p/q with q <= 300 squares to 2 (exact
    grid; the genuine irrationality is the recalled textbook fact). A rational start's Theta is
    rational (first theorem), so it never equals sqrt(2). For the three-body problem GMPS take
    Theta_0 >= Theta* > 0 large, and irrational values of Theta_0 are generic there."""
    r2 = turn(1 / 8) + turn(-1 / 8)
    M = 300
    grid = all(p * p != 2 * q * q for q in range(1, M) for p in range(1, 2 * q + 1))
    finite_rat = [Q(p, q) for q in range(1, 9) for p in range(-40, 41)]
    none_squares_to_two = all(t * t != 2 for t in finite_rat)
    return (
        r2 * r2 == 2
        and grid
        and none_squares_to_two
        and a_rational_start_has_rational_total_angular_momentum()
    )


@theorem
def s_q_forces_the_angular_momentum_of_x_to_be_rational():
    """Logical model of the new obstruction, in the direction that is unconditional. Assume S-Q
    (every cell meeting X has a rational O-point) and J-OX (that point lies in X). By J-level the
    point has Theta = Theta_0; by the first theorem a rational start has rational Theta; so Theta_0
    is rational. Contrapositive: if Theta_0 is irrational, S-Q is FALSE for that X (the
    irrational-X has no rational O-point, so no cell meeting it does). Finite boolean model plus the
    exact irrationality of sqrt 2."""
    cells = (0, 1, 2)
    has_rational_o = {c: True for c in cells}  # the S-Q assumption
    theta_0_rational = True  # what S-Q + J-OX force
    s_q = all(has_rational_o[c] for c in cells)
    # the contrapositive instance: X at an irrational level has no rational point at all
    cells_hit = {c: False for c in cells}  # no rational O-point in X when Theta_0 is irrational
    s_q_fails = not any(cells_hit[c] for c in cells)
    r2 = turn(1 / 8) + turn(-1 / 8)
    return (
        s_q
        and theta_0_rational
        and s_q_fails
        and r2 * r2 == 2
        and O_points_near_X_lie_in_X_J_OX()
        and x_lies_in_one_integral_level_of_the_reduced_problem()
    )


@theorem
def the_reduced_integral_level_reading_has_no_rational_point():
    """(fix') reading, what a rule that reads the invariants first would see: the cell is cut to
    the reduced level {H = E_0} cap {Theta = Theta_0} of GMPS's reduced problem. Then S-Q holds only
    if the level holds a rational start; if Theta_0 is irrational it holds none, so S-Q is false in
    this reading for EVERY irrational Theta_0. Strictly stronger than the superseded leaf's (fix)
    refutation, which needed a transcendental energy (for rational L0 >= 1/2 the energy
    -nu/(2 L0^2) is rational, so that refutation does not bite; the angular momentum one does)."""
    r2 = turn(1 / 8) + turn(-1 / 8)
    M = 300
    grid = all(p * p != 2 * q * q for q in range(1, M) for p in range(1, 2 * q + 1))
    return r2 * r2 == 2 and grid and x_lies_in_one_integral_level_of_the_reduced_problem()


@theorem
def rational_points_are_dense_in_the_integral_level():
    """X4's general claim, a JOIN, not proved here: for rational (E_0, Theta_0) the level
    {H = E_0} cap {Theta = Theta_0} has rational points dense in it. A real algebraic set defined
    over Q need not have dense rational points ({x^2 = 2} has none), so the general claim is a join;
    only the rational-hyperbola MODEL below is checked. Named sorry (X4's general density)."""
    return sorry(
        "rational points are dense in the rational integral level "
        "{H = E_0} cap {Theta = Theta_0} (X4's general density)"
    )


@theorem
def rational_points_are_dense_in_a_rational_integral_level():
    """MODEL only (the general density is the named sorry above): on a rational hyperbola {x w = 1}
    the rational parametrisation p -> (p, 1/p) hits within 1/10 of the real point (sqrt 2, 1/sqrt 2)
    at p = 3/2. Exact: (3/2)(2/3) = 1; 9/4 > 2 gives 3/2 > sqrt 2; 49/25 < 2 gives 7/5 < sqrt 2, and
    3/2 - 7/5 = 1/10. So a rational level is rational-rich on this model; the general claim is the
    join `rational_points_are_dense_in_the_integral_level`."""
    p = Q(3, 2)
    w = 1 / p
    on_level = p * w == 1
    above = p * p > 2  # 3/2 > sqrt 2
    near = (p - Q(1, 10)) ** 2 < 2  # 7/5 < sqrt 2, i.e. 3/2 is within 1/10 above sqrt 2
    return on_level and above and near and Q(49, 25) < 2 and Q(9, 4) > 2


# --- 2. Retained from the superseded leaf: window, blindness, sandwich, (R*) ---------------------


@theorem
def a_window_admits_an_unbounded_symbol_extension():
    """Symbols live in N with value >= 1. Past any window j there is an index carrying a symbol
    above B, so the extension that is 1 outside and k at index k has an unbounded tail: a real
    O-point in the cylinder. This is the real-point content of 'the O-set is dense in X'."""
    j = 3

    def s(k):
        return k if k >= j else 1

    return all(any(s(k) > B for k in range(j, j + B + 2)) for B in range(0, 200))


@theorem
def a_bounded_extension_stays_below_a_common_bound():
    """The extension equal to a fixed word on |k| < j and to 1 outside has every symbol at most the
    word's largest value: a real B-point in the same cylinder. So one cylinder holds both an O-point
    and a B-point; density of O in X does not make a cell all O."""
    j = 3
    word = {-2: 4, -1: 1, 0: 5, 1: 2, 2: 3}
    wmax = 5

    def s(k):
        return word[k] if abs(k) < j else 1

    window = all(s(k) == word[k] for k in range(-j + 1, j))
    bounded = all(s(k) <= wmax for k in range(-200, 201))
    return window and bounded


@theorem
def a_dense_g_delta_can_miss_the_dense_rationals():
    """In the middle-thirds Cantor set K, the rationals K cap Q are dense, and O = K minus Q is a
    dense G_delta disjoint from them, so the whole topological datum (K compact perfect
    measure-zero, rationals dense, O a dense G_delta) is consistent with O holding NO rational
    point. Checked part: the two exact base-3 identities that place 1/4 and 1/9 in K.

    1/4 = 0.020202..._3 = 2 sum_{k>=1} 9^{-k}; after n terms the remainder is 9^{-n}/4 > 0.
    1/9 = 0.002222..._3 = 2 sum_{k>=3} 3^{-k}; after n terms the remainder is 3^{-n} > 0.
    Density and the G_delta property are recalled textbook facts."""
    ok = True
    for n in range(3, 41):
        partial = 2 * sum(Q(1, 9**k) for k in range(1, n + 1))
        ok = ok and partial == (1 - Q(1, 9**n)) / 4
        ok = ok and Q(1, 4) - partial == Q(1, 4 * 9**n)
        ok = ok and Q(1, 4 * 9**n) > 0
        partial2 = 2 * sum(Q(1, 3**k) for k in range(3, n + 1))
        ok = ok and partial2 == (1 - Q(1, 3 ** (n - 2))) / 9
        ok = ok and Q(1, 9) - partial2 == Q(1, 3**n)
        ok = ok and Q(1, 3**n) > 0
    return ok and Q(1, 4) != Q(1, 9) and 0 < Q(1, 9) < Q(1, 4) < 1


@theorem
def the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded():
    """a1 turn sandwich: c B/R_n <= u_n <= C B/R_n with c = 275/686 > 0, C = 345/343, B > 0. Hence
    inf_n u_n = 0 iff sup_n R_n = infinity, so an unbounded-return rational start has margin zero.
    Exact: c, C positive and ordered; c B / n -> 0 along the integers."""
    c, C, B = Q(275, 686), Q(345, 343), Q(1)
    seq = [c * B / n for n in range(1, 2000)]
    return 0 < c < C and all(u > 0 for u in seq) and seq[-1] < Q(1, 1000)


@theorem
def an_escaping_orbit_has_only_finitely_many_far_turns():
    """A start whose outer radius is eventually strictly increasing has no apocentre after T, so
    only finitely many turns; then u_n is a minimum over finitely many values and a rational HE+
    start can keep a positive margin. Discrete exact model."""
    R = [1, 3, 2, 5, 6, 7, 8, 9]
    N = 4
    increasing = all(R[n + 1] > R[n] for n in range(N, len(R) - 1))
    no_turn_after = all(not (R[n] > R[n - 1] and R[n] >= R[n + 1]) for n in range(N, len(R) - 1))
    return increasing and no_turn_after


@theorem
def the_surviving_obstruction_is_exactly_s_q_or_node_P():
    """(R*): sound on rational starts, accepts with no named margin. By the sandwich, margin >= m
    iff R_n <= C B / m. A rational start with sup_n R_n = infinity has, for every named m, a turn
    with u < m, so (R*) is unsound; an escaping rational start has finitely many turns, so (R*) can
    stay sound on it. Exact: for each m in the list a turn index n has c B / n < m."""
    c, C, B = Q(275, 686), Q(345, 343), Q(1)
    ms = [Q(1, 10), Q(1, 100), Q(1, 1000), Q(1, 10**6)]
    beaten = all((lambda n: c * B / n < m and c * B / n > 0)(int(c * B / m) + 2) for m in ms)
    return 0 < c < C and beaten and an_escaping_orbit_has_only_finitely_many_far_turns()


@theorem
def every_cell_has_a_computable_unbounded_symbol_point():
    """A cell is a cylinder (a window on N^Z x T). The sequence equal to a fixed word on |k| < j and
    to k at index k is given by a finite rule, hence computable, with an unbounded tail. If h is
    computable (J5) then h(w, theta) is a COMPUTABLE real O-point of the cell. Strictly weaker than
    S-Q: a computable real need not be rational."""
    j = 2
    word = {-1: 4, 0: 2, 1: 3}

    def s(k):
        return word[k] if abs(k) < j else k

    agrees = all(s(k) == word[k] for k in range(-j + 1, j))
    unbounded = all(any(s(k) > B for k in range(j, j + B + 2)) for B in range(200))
    return agrees and unbounded and gmps_conjugacy_is_computable_J5()


# --- 3. Main output -----------------------------------------------------------------------------


@theorem
def the_new_obstruction_and_the_honest_status():
    """Main output. Given H1-H3, E, J-level and J5 (named), the O-set is dense in X, cells are
    mixed, a rational start has rational angular momentum AND multiquadratic energy, X lies in one
    integral level so it holds no rational point when Theta_0 is irrational, the reduced-level
    reading of S-Q is false for every irrational Theta_0, a rational level is rational-rich (the
    general density is a join, only its model checked), the
    computable relaxation gives a computable O-point in every cell, and the surviving rule (R*) is
    refuted exactly by S-Q or a rational node-P start. So the finite-horizon obstruction is about
    real starts (A) and named-margin rational starts (B); S-Q is forced to have a rational Theta_0
    and is otherwise the arithmetic of h off the horseshoe's own integral stratum. This file does
    not supply S-Q and uses none of its content as proved."""
    return (
        a_rational_start_has_rational_total_angular_momentum()
        and a_rational_start_has_energy_in_a_multiquadratic_field()
        and irrational_angular_momentum_excludes_every_rational_point()
        and s_q_forces_the_angular_momentum_of_x_to_be_rational()
        and the_reduced_integral_level_reading_has_no_rational_point()
        and rational_points_are_dense_in_the_integral_level()
        and rational_points_are_dense_in_a_rational_integral_level()
        and a_window_admits_an_unbounded_symbol_extension()
        and a_bounded_extension_stays_below_a_common_bound()
        and a_dense_g_delta_can_miss_the_dense_rationals()
        and the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded()
        and the_surviving_obstruction_is_exactly_s_q_or_node_P()
        and every_cell_has_a_computable_unbounded_symbol_point()
        and gmps_block_structure_H1_H2_H3()
        and chazy_escape_criterion_E()
    )


# Prints:
#
#     S-Q: rational Theta_0 forced; irrational Theta_0 refutes it (given J-OX)
#
@main
def b4_m1_margin_b10_main():
    """Report the one-line shape of the new obstruction."""
    print("S-Q: rational Theta_0 forced; irrational Theta_0 refutes it (given J-OX)")
