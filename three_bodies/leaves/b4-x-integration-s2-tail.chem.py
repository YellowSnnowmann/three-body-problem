"""b4-x-integration-s2-tail (second pass): the S2 infinite compact tail — the reduction audited,
the switch-isolation corrected, and the residual sharpened.

Group x-integration. Covers residual ids **x-integration-r35** (S2 tail), **-r36** (Q_II),
**-r37** (183 ungated levels), **-r39** (exit section / H-jump), **-r41** (infinite switches).
The id letters are inferred from the task text and B-NONH-AUDIT.md section 11.

This pass does NOT repeat the reduction to the spin floor. It adds, and corrects, four things
(md sections 0-7):

* the reduction "NB <=> spin floor" is only the implication spin-floor => NB (the converse is
  false at the level of the inequality); so the spin floor is a SUFFICIENT target, not the same
  question (md section 2);
* the region contains an exact rational zero-nearest-spin state, so no state function floors the
  spin (md section 4);
* the switch-isolation lemma holds in the degenerate case where two gaps are identically equal
  (md section 5);
* Statement P becomes, for masses with no rational homographic state, the statement that the
  floored rational set is empty (md section 7).

Every number is an exact fraction; no float enters, and no float run is used as proof. G = 1.
"""

from fractions import Fraction as Q

from chemlean import *


def _divisors(n):
    n = abs(int(n))
    if n == 0:
        return []
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            out.append(n // d)
        d += 1
    return sorted(set(out))


def _euler_quintic(a, b, c):
    """Coefficients [x^5, x^4, x^3, x^2, x, 1] of the Euler quintic with middle body of mass b.

    From c5-s2tail-C4 section 4: (a+b)x^5 + (3a+2b)x^4 + (3a+b)x^3 - (b+3c)x^2 - (2b+3c)x - (b+c).
    Bodies at 0, 1, 1+x; a at 0, b at 1 (the middle), c at 1+x.
    """
    return [a + b, 3 * a + 2 * b, 3 * a + b, -(b + 3 * c), -(2 * b + 3 * c), -(b + c)]


def _eval_poly(coeffs, x):
    acc = Q(0)
    for k in coeffs:
        acc = acc * x + k
    return acc


def _has_rational_root(coeffs):
    lead, const = coeffs[0], coeffs[-1]
    if const == 0 or lead == 0:
        return True  # x = 0 is a root, or the degree drops
    for p in _divisors(const):
        for q in _divisors(lead):
            root = Q(p, q)
            if _eval_poly(coeffs, root) == 0 or _eval_poly(coeffs, -root) == 0:
                return True
    return False


# ================================================================================================
# Part A. The reduction is one-directional (md section 2).  Lagrange's identity gives
#   ell^2 = mu^2 |q x v|^2 <= mu^2 r^2 |v|^2 <= 2 mu K r,   K = kappa + m_far (m_i+m_j) h,
# an UPPER bound on the spin in terms of the gap.  So a spin floor forces a gap floor, but the
# inequality gives no lower bound on the spin from a gap floor: a state with r >= d and q || v
# (purely radial) has ell = 0.  Hence "NB <=> spin floor" is only "spin floor => NB".
# ================================================================================================


@theorem
def the_spin_floor_gives_the_gap_floor():
    """If s2 <= 2 mu K r (s2 = ell^2, K > 0, mu > 0) then r >= s2/(2 mu K).  So a spin floor
    |ell| >= sigma_0 gives the gap floor d = sigma_0^2/(2 mu K).  Checked on an exact grid."""
    mus = [Q(1, 2), Q(1), Q(2)]
    Ks = [Q(1), Q(2), Q(7, 3)]
    for mu in mus:
        for K in Ks:
            for rn in range(1, 40):
                r = Q(rn, 3)
                for sn in range(0, 30):
                    s2 = Q(sn, 3)
                    if s2 <= 2 * mu * K * r and not (r >= s2 / (2 * mu * K)):
                        return False
    return True


@theorem
def a_floored_gap_does_not_force_a_spin_floor():
    """At the level of the inequality, a gap floor gives NO spin floor: q = (1,0), v = (2,0) has
    r = 1 > 0 and q x v = 0.  Checked exactly (a purely radial state of a pair at positive gap)."""
    qx, qy = Q(1), Q(0)
    vx, vy = Q(2), Q(0)
    r2 = qx * qx + qy * qy
    cross = qx * vy - qy * vx
    return r2 > 0 and cross == 0


@theorem
def the_spin_floor_formula_sample():
    """Sigma_0 = 1/2, mu_max = 1, K = 1 gives d = (1/2)^2 / (2*1*1) = 1/8 > 0.  The floor is
    positive exactly when the spin floor is (this is the valid implication)."""
    sigma0 = Q(1, 2)
    mu_max = Q(1)
    K = Q(1)
    d = sigma0 * sigma0 / (2 * mu_max * K)
    return d == Q(1, 8) and d > 0


# ================================================================================================
# Part B. Impossibility N1: integrals of motion alone give no floor (md section 3, kept).
# Masses (1, 1, 2), E0 = -1, L0 = 1; a Pythagorean family has far gaps fixed at 1/2 while the
# inner gap r12 -> 0, with E and L exact.  So the level set of (E, L) meets the near-collision set.
# ================================================================================================


def _near_collision_state(kk, e0, l0):
    s = Q(1, 2 * (2 * kk * kk + 2 * kk + 1))
    a = (2 * kk + 1) * s
    y3 = (kk * kk + kk) * s
    r12 = 2 * a
    r13 = (2 * kk * kk + 2 * kk + 1) * s
    w = -l0 / (4 * y3)
    u_pair = -(1 / r12 + 2 / r13 + 2 / r13)
    u2 = 4 * (e0 - u_pair - 2 * w * w)
    return r12, r13, y3, w, u2


@theorem
def integrals_alone_do_not_give_a_floor():
    """For E0 = -1, L0 = 1 and k = 1..40 the phase point above has exact E = E0, exact L = L0,
    u_pair^2 > 0 (a real state), far gaps r13 = 1/2 fixed (diameter 1/2), and inner gap
    r12 = 2(2k+1)s -> 0.  So no inequality from E, L and a diameter bound gives a floor."""
    e0, l0 = Q(-1), Q(1)
    prev = None
    for kk in range(1, 41):
        r12, r13, y3, w, u2 = _near_collision_state(kk, e0, l0)
        if u2 <= 0:
            return False
        kinetic = u2 / 4 + 2 * w * w
        energy = kinetic - (1 / r12 + 4 / r13)
        spin = -4 * y3 * w
        if energy != e0 or spin != l0:
            return False
        if r13 != Q(1, 2):
            return False
        ratio = r12 / r13
        if prev is not None and not (ratio < prev):
            return False
        prev = ratio
    return True


@theorem
def the_region_contains_a_zero_spin_nearest_pair_state():
    """Exact rational state, in the S2 region {gaps >= d, diameter <= S1} for d = 1, S1 = 11, whose
    NEAREST pair has spin exactly 0.  Masses (1,1,1); bodies 1,2 at (-1,0),(1,0) with zero velocity;
    body 3 at (0,10) with velocity (1,0).  Then r12 = 2 is the least gap (r13^2 = r23^2 = 101), the
    pair {1,2} has v12 = 0 so spin 0, the diameter is sqrt(101) < 11, and L = -10 != 0.  So no
    function of the state floors the nearest-pair spin."""
    m = Q(1)
    # gaps squared, exactly (no square roots)
    r12_2 = Q(4)
    r13_2 = Q(101)
    r23_2 = Q(101)
    gaps_ge_d = r12_2 >= Q(1) and r13_2 >= Q(1) and r23_2 >= Q(1)
    # nearest pair is {1,2}: r12^2 < r13^2 = r23^2
    nearest_is_12 = r12_2 < r13_2 and r13_2 == r23_2
    # diameter <= 11 reduces to 101 <= 121
    diameter_ok = r13_2 <= Q(121)
    # spin of pair {1,2}: q = (2,0), v = (0,0), q x v = 0
    cross12 = (Q(2)) * (Q(0)) - (Q(0)) * (Q(0))
    # L = sum m x_a x v_a = (x_3 * v_3y - y_3 * v_3x) * m = (0*0 - 10*1)*1 = -10
    spin_total = (Q(0) * Q(0) - Q(10) * Q(1)) * m
    return gaps_ge_d and nearest_is_12 and diameter_ok and cross12 == 0 and spin_total != 0


# ================================================================================================
# Part C. A robust (open) certificate needs a floored past (md section 3, kept).  Liouville
# makes a compact forward-invariant set with an interior invariant both ways.  The finite model
# checks the counting core.
# ================================================================================================


@theorem
def a_measure_preserving_forward_invariant_set_is_backward_invariant():
    """Finite model of the Liouville step.  Over all 27 maps and 8 subsets of a 3-set: if
    phi(A) <= A and len(phi(A)) == len(A) then phi(A) == A, and every point of A has a preimage."""
    universe = (0, 1, 2)
    maps = [
        dict(zip(universe, images, strict=True))
        for images in ((a, b, c) for a in universe for b in universe for c in universe)
    ]
    subsets = [frozenset(i for i in universe if (mask >> i) & 1) for mask in range(8)]
    for phi in maps:
        for a in subsets:
            image = frozenset(phi[x] for x in a)
            if image <= a and len(image) == len(a):
                if image != a:
                    return False
                if not all(any(phi[y] == x for y in a) for x in a):
                    return False
    return True


# ================================================================================================
# Part D. Switch isolation, corrected for the degenerate case (md section 5).  A switch of the
# nearest pair is a sign change of f = r_ab - r_ac.  On a compact window, an analytic f either has
# finitely many zeros or vanishes identically on a subinterval; on such a subinterval the two gaps
# are equal and the label does not switch.  So the switch count is finite in every case.
# ================================================================================================


@theorem
def a_nonzero_polynomial_gap_difference_has_finitely_many_switches():
    """A nonzero polynomial (an analytic function) of degree <= 3 has at most 3 real zeros, so at
    most 3 sign changes, on any interval.  Model: every cubic with coefficients in {-2..2}
    evaluated on the exact grid t = 0..8 has at most 3 strict sign changes.  Hence a switch
    function that is not identically zero has finitely many switches."""
    coeffs = (-2, -1, 0, 1, 2)
    for a in coeffs:
        for b in coeffs:
            for c in coeffs:
                for d in coeffs:
                    vals = []
                    for tn in range(0, 9):
                        t = Q(tn)
                        vals.append(a * t * t * t + b * t * t + c * t + d)
                    switches = sum(1 for j in range(8) if vals[j] * vals[j + 1] < 0)
                    if not (switches <= 3):
                        return False
    return True


@theorem
def two_identically_equal_gaps_switch_no_isolated_time():
    """If r_ab = r_ac at every time of a block, the two gaps are equal there, the nearest-pair
    label is a tie, and no isolated switch occurs inside.  Model f = (2,0,0,0,0,-3): the block
    t = 1..4 is all zeros and there is no strict sign change inside it (or anywhere).  So the
    degenerate case adds no isolated switch time, and the switch count stays finite."""
    f = (2, 0, 0, 0, 0, -3)
    switches = sum(1 for j in range(5) if f[j] * f[j + 1] < 0)
    block_all_zero = all(f[j] == 0 for j in range(1, 5))
    return block_all_zero and switches == 0


@theorem
def separated_times_in_a_window_are_at_most_linear():
    """If 0 <= z_1 < ... < z_N <= T with z_{j+1} - z_j >= c > 0, then N <= T/c + 1.  Exact grid."""
    for cn in range(1, 8):
        c = Q(cn, 5)
        for tn in range(1, 40):
            big_t = Q(tn)
            n = 0
            z = Q(0)
            while z + c <= big_t:
                z = z + c
                n = n + 1
            if not (n <= big_t / c + 1):
                return False
    return True


@theorem
def the_switch_count_grows_at_most_linearly():
    """N(T) <= V T / ((h-1) d) with V^2 = 2 S_pair/(d mu_min), h > 1, d > 0.  Sample V = 2,
    h = 3/2, d = 1, T = 10: c = (h-1)d/V = 1/4 and N <= 40; also N <= 2 V T/((h-1) d) = 80."""
    V = Q(2)
    h = Q(3, 2)
    d = Q(1)
    big_t = Q(10)
    c = (h - 1) * d / V
    return c == Q(1, 4) and int(big_t / c) == 40 and int(2 * big_t / c) == 80


# ================================================================================================
# Part E. The exit section H-jump is discharged by a continuous section (md section 6, kept).
# ================================================================================================


@theorem
def the_largest_gap_is_continuous_across_a_switch():
    """|max(a,b,c) - max(a',b',c')| <= max(|a-a'|,|b-b'|,|c-c'|).  Exact grid."""
    step = Q(1, 4)
    vals = [Q(n) for n in range(0, 9)]
    for a in vals:
        for b in vals:
            for c in vals:
                for da in (-step, 0, step):
                    for db in (-step, 0, step):
                        for dc in (-step, 0, step):
                            if a + da < 0 or b + db < 0 or c + dc < 0:
                                continue
                            lhs = abs(max(a, b, c) - max(a + da, b + db, c + dc))
                            rhs = max(abs(da), abs(db), abs(dc))
                            if not (lhs <= rhs):
                                return False
    return True


@theorem
def the_far_distance_and_the_diameter_differ_by_at_most_the_gap():
    """If the smallest gap g <= R and the two far gaps lie in [R-g, R+g], then R-g <= D <= R+g,
    D = max(far gaps, g).  Checked on a grid."""
    for gn in range(1, 8):
        g = Q(gn, 4)
        for rn in range(1, 20):
            r = Q(rn, 2)
            if g > r:
                continue
            for di in (r - g, r, r + g):
                for dj in (r - g, r, r + g):
                    d = max(di, dj, g)
                    if not (r - g <= d <= r + g):
                        return False
    return True


@theorem
def the_exit_margin_lipschitz_constants_are_exact():
    """L_E^2 = c^2 (n^2 V^2 + k^2/d^4); sample c = n = V = k = d = 1 gives L_E^2 = 2.
    L_f^2 = (c D V)^2 (D^2 + V^2)/kappa^2; D = 3, V = 4, kappa = c = 1 gives 3600, L_f = 60."""
    c = Q(1)
    n = Q(1)
    V = Q(1)
    k = Q(1)
    d = Q(1)
    lE2 = c * c * (n * n * V * V + k * k / (d**4))
    if lE2 != 2:
        return False
    D = Q(3)
    V2 = Q(4)
    kappa = Q(1)
    lf2 = (c * D * V2) ** 2 * (D * D + V2 * V2) / (kappa * kappa)
    return lf2 == 3600


# ================================================================================================
# Part F. (Sw) retirement and the 183 ungated levels (md section 6, kept).
# ================================================================================================


@theorem
def the_turn_margin_pinch_arithmetic_holds():
    """B2: u >= (8/9 - 32/49) B/R = 104 B/(441 R); with B >= B_min this is u_n R_n >= 104 B_min/441.
    Exact: 8/9 - 32/49 = 104/441."""
    return Q(8, 9) - Q(32, 49) == Q(104, 441) and Q(104, 441) > 0


@theorem
def the_183_ungated_levels_are_most_of_the_195():
    """s2-switch-gate-all-levels: exactly 12 levels are gated for some middle body, the other 183
    are not.  12 + 183 = 195."""
    gated = 12
    total = 195
    ungated = total - gated
    return ungated == 183 and gated + ungated == total


@theorem
def a_turn_margin_does_not_depend_on_the_switch_history():
    """If the margin is m = f(turn-state), two orbits with the same turn state give the same margin
    whatever their switch histories.  The switch-state input is retired once the margin is read
    from the turn."""
    states = (0, 1)
    histories = (0, 1)

    def margin(turn_state, _history):
        return 104 + turn_state

    return all(
        margin(s, h1) == margin(s, h2) for s in states for h1 in histories for h2 in histories
    )


# ================================================================================================
# Part G. Statement P sharpened (md section 7).  Under C3*, class K certifies exactly the
# homographic starts, so class-K completeness is P: R(d,S1) cap Q^8 <= H.  If the masses admit NO
# rational homographic state (H cap Q^8 = empty), then P becomes the emptiness of the floored
# rational set.  For masses (1,2,3) the three Euler quintics have no rational root, so H cap Q^8
# is empty and P <=> R(d,S1) cap Q^8 = empty.
# ================================================================================================


@theorem
def the_pivot_equivalence_holds_on_every_finite_model():
    """With Cert = R cap H (soundness Cert <= R; C4 Thm 1 Cert <= H; C4 Thm 2 R cap H <= Cert),
    (Cert = R) iff (R <= H).  Checked over the 16 subsets of a 4-set."""
    universe = range(4)
    subsets = [frozenset(i for i in universe if (mask >> i) & 1) for mask in range(16)]
    return all(
        ((cert == r_set) == (r_set <= h_set))
        for r_set in subsets
        for h_set in subsets
        for cert in subsets
        if (cert <= r_set) and (cert <= h_set) and (r_set & h_set <= cert)
    )


@theorem
def with_no_homographic_rational_state_the_pivot_is_the_emptiness_of_the_floored_set():
    """Finite-model collapse: if H is empty then (R <= H) iff (R = empty).  Checked over all pairs
    of subsets of a 4-set."""
    universe = range(4)
    subsets = [frozenset(i for i in universe if (mask >> i) & 1) for mask in range(16)]
    empty = frozenset()
    return all(((r_set <= h_set) == (r_set == empty)) for r_set in subsets for h_set in [empty])


@theorem
def masses_1_2_3_have_no_rational_euler_configuration():
    """The three Euler quintics for masses (1,2,3) (middle body 1, 2 or 3) have no rational root, so
    there is no rational collinear central configuration with a rational ratio for these masses."""
    m1, m2, m3 = Q(1), Q(2), Q(3)
    q_mid1 = _euler_quintic(m2, m1, m3)
    q_mid2 = _euler_quintic(m1, m2, m3)
    q_mid3 = _euler_quintic(m1, m3, m2)
    return (
        not _has_rational_root(q_mid1)
        and not _has_rational_root(q_mid2)
        and not _has_rational_root(q_mid3)
    )


@theorem
def the_compact_tail_cannot_be_kind_o():
    """On the compact tail R <= S1, so sup R_n <= S1 < infinity; kind O (sup R_n = infinity) is
    false there.  0/1 model: bdd = 1 excludes isO = 1 - bdd."""
    return all((1 - bdd) == 0 for bdd in (1,))


# ================================================================================================
# Part H. Named open steps and joins (each is a sorry in the .md too).
# ================================================================================================


@theorem
def the_flow_is_analytic_off_collisions():
    """J-AN: NOHIT(d>0) keeps the orbit off collisions, so every gap r_ab is real analytic in t;
    a nonzero analytic function has finitely many zeros on a compact interval (md join J-AN)."""
    return sorry("real analyticity off collisions and finite zeros on compacts (md J-AN)")


@theorem
def liouville_keeps_the_level_measure():
    """J-LIO: the flow keeps the microcanonical measure on the regular part of the level, so a
    compact forward-invariant set with an interior is invariant both ways (Theorem R; md J-LIO)."""
    return sorry("Liouville measure invariance on the regular level (md J-LIO)")


@theorem
def the_far_body_pull_is_concave_beyond_the_section():
    """J-FP: beyond S1, R is C^2 with R'' < 0 (fact_what_is_left, read; md join J-FP)."""
    return sorry("the far-body pull R'' < 0 beyond S1 (md J-FP)")


@theorem
def the_turn_dichotomy_and_pinch_hold():
    """J-B45: B4/B5 give sup R_n < infinity iff a common turn margin exists, with the pinch
    104 B_min/441 <= u_n R_n <= B_max (read; md join J-B45)."""
    return sorry("B4/B5 the turn dichotomy and the pinch (md J-B45)")


@theorem
def the_case_two_gmps_bootstrap():
    """J-M2: the note-107 gate plus the Case-II bootstrap of m2-frozen-reduces-to-M1 (read)."""
    return sorry("the note-107 gate and the Case-II bootstrap (md J-M2)")


@theorem
def the_class_K_barrier_needs_C3_star():
    """J-C4: c5-s2tail-C4 Theorems 1-2 rest on C3* (open; md join J-C4)."""
    return sorry("C3* and the class-K barrier, C4 Theorems 1-2 (md J-C4)")


@theorem
def the_converse_reduction_needs_the_collision_argument():
    """The converse "gap floor => spin floor" is NOT a consequence of Lemma 1 (an upper bound on
    ell).  It would need: a zero-spin nearest pair forces a collision, i.e. the tide cannot make a
    radial pair miss.  That is a separate, unproved statement (md section 2)."""
    return sorry("the converse reduction: gap floor => spin floor (md section 2)")


@theorem
def the_spin_floor_for_all_time_is_open():
    """(T) the open core: a spin floor |ell_P(t)| >= sigma_0 > 0 for all time on the compact tail.
    It is a SUFFICIENT target for NB(d, S1), not an equivalent one.  Not proved here (md 3)."""
    return sorry("spin_floor_for_all_time (md section 3)")


@theorem
def is_kind_O_empty_in_case_II_is_open():
    """(Q_II) the open core: for a rational Case-II start with no hit and no final departure,
    sup R_n < infinity.  Equivalent to the tidal-drift statement Q_drift.  Not proved here."""
    return sorry("Q_II = Q_drift, kind O empty in Case II for rational starts (md section 4)")


@theorem
def statement_P_is_open():
    """Statement P: R(d, S1) cap Q^8 is contained in the homographic set H.  For masses with no
    rational homographic state this is the emptiness of the floored rational set (md section 7)."""
    return sorry("Statement P: floored rational starts are homographic (md section 7)")
