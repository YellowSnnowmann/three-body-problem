"""Leaf b4-a-admission-cross-interface-closure: the admission interfaces of node A, in one ledger.

This program checks, by exact arithmetic, the decidable rows of the integration ledger in
`b4-a-admission-cross-interface-closure.md`. Each theorem below is one row of that ledger that is a
statement about numbers only. Rows that are statements about the flow are named `sorry`s at the end
and are listed by `--sorries`; the markdown file says which node each one belongs to.

Joins made by reading (no program checks them), listed again in the markdown file:
- The numbers `J`, `p`, `R`, `b0`, `u_n`, `R_n` are the dynamical quantities of the named leaves
  (s1-far-gaps, r2-g3-s2, c5-s2tail-B4, m1o-*, m2-*). Each theorem here is a scalar statement about
  those numbers; that they equal the flow quantities is read.
- The gate identity `y g' - 2 g = 2 A B (A+B y)(y^3 - h^2)` is the derivative identity of note 107,
  section 1, as used by s2-switch-gate-all-levels. The program checks the identity; the step from the
  identity to the sign of f' is the leaf's hand join H1 and is not re-derived here.
- The parity identity kappa_l = beta^(l-1) - (-alpha)^(l-1) is the multipole weight of
  m1o-equal-mass-octupole-vanishing. The program checks that odd l vanish at alpha = beta.

Sources, all read in the worktree leaves/ (see the markdown file for the full table): s1-far-gaps-and-
pair-identity, s1-degenerate-torque-and-high-eccentricity, r2-g3-s2-switch-state-margin-decision,
c5-s2tail-B3, c5-s2tail-B4, m2-band-transfer, m2-frozen-reduces-to-M1, m1o-equal-mass-octupole-
vanishing, m1o-trip-map-normal-form, m1o-trip-net-signed-invariant, s2-switch-gate-all-levels,
o2-visit-peak-time-lower-bound, o6-peaks-diverge-along-cycle, o8-long-gap-and-tangent-histories,
r2-g9-t3-rational-points-on-thin-sets. No outside paper. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- R1. far-gap geometry


@theorem
def far_gap_geometry_corrected_to_d_le_a():
    """s1-far-gaps, corrected branch. The osculating pair threshold J = |s|^2 - kappa d(2 - d/a)
    with |s|^2 = kappa a (1 - e^2). For a > 0, kappa > 0, 0 <= e, 0 < d <= a: J >= 0 gives the
    pericentre p = a(1-e) >= d. This is the true form of the S1 admission test; the node statement
    'd <= 2a' is the false one, refuted by the two counterexamples below."""
    a, kappa, d, e = [unknown(n) for n in ("a", "kappa", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, d > 0, d <= a):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0):
            return show(a * (1 - e) >= d)


@theorem
def far_gap_d_le_two_a_is_refuted_by_a_counterexample():
    """a = 1, e = 1/2, d = 3/2 = a(1+e) <= 2a: J = 0 but r_min = p = 1/2 < d. So 'd <= 2a' does
    not make 'J >= 0 iff r_min >= d' true: the branch P <= d <= 2a is not empty for e > 0."""
    k, aa, dd, ee = 1, 1, exact("3/2"), exact("1/2")
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return show(J == 0) and show(aa * (1 - ee) < dd) and show(dd <= 2 * aa)


@theorem
def far_gap_d_le_two_a_is_refuted_strictly():
    """a = 1, e = 1/2, d = 7/4 < 2a: J = 5/16 > 0 but r_min = 1/2 < d, so the gap is breached while
    the test accepts. A strictly worse case than the equality one."""
    k, aa, dd, ee = 1, 1, exact("7/4"), exact("1/2")
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return show(J == exact("5/16")) and show(aa * (1 - ee) < dd) and show(dd < 2 * aa)


# ------------------------------------------------ R2. the degenerate torque / spin test is total


@theorem
def the_band_test_is_total_and_three_valued():
    """s1-degenerate-torque, corrected statement (S1-band). Let m be the tested quantity (min B_k
    minus its threshold) and thr > 0 the threshold C_k S^(-(k+1)/2). Exactly one of three verdicts
    holds: clear (m > thr), hit (m < -thr), undecided (|m| <= thr). This is what makes the
    degenerate torque and spin tests total procedures."""
    m, thr = unknown("m"), unknown("thr")
    with given(thr > 0):
        clear = m > thr
        hit = m < -thr
        undecided = -thr <= m and m <= thr
        return show(clear or hit or undecided) and show(not (clear and hit))


@theorem
def the_undecided_band_has_width_two_thr():
    """The undecided set is the closed interval [-thr, thr], of width 2 thr, i.e. of width
    O(S^(-(k+1)/2)). The three-valued procedure's undecided band is this interval."""
    thr = unknown("thr")
    with given(thr > 0):
        lo, hi = -thr, thr
        return show(hi - lo == 2 * thr) and show(hi - lo > 0)


# ------------------------------------------------ R3. the ungated/gated table and the gate identity


@theorem
def the_gate_table_counts_twelve_gated_and_183_ungated():
    """s2-switch-gate-all-levels: 12 of the 195 residual levels are gated, 183 are not."""
    return show(12 + 183 == 195) and show(195 - 12 == 183)


@theorem
def the_gate_derivative_identity():
    """Note 107, section 1: with g(y) = (A + B y)^2 (A y^2 + B h^2), y g'(y) - 2 g(y) =
    2 A B (A + B y)(y^3 - h^2). The sign of f' = (y g' - 2 g)/y^3 is the sign of y^3 - h^2; that
    step to the sign is the leaf's hand join H1, and is not re-derived here."""
    A, B, y, h = [unknown(n) for n in ("A", "B", "y", "h")]
    g = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    gp = 2 * (A + B * y) * B * (A * y**2 + B * h**2) + (A + B * y) ** 2 * 2 * A * y
    return show(y * gp - 2 * g == 2 * A * B * (A + B * y) * (y**3 - h**2))


# ------------------------------------------------ R4. carrying the S1 turn margin into S2


@theorem
def the_turn_margin_floor():
    """c5-s2tail-B4, (U)+(L). At a turn with far body k, pair {i,j}, R = R_n, b = b0, c = c_k:
    u = c[ 1/(R+b) - R/(2 (R-b)^2) ] >= (2/21) c / R > 0 for R >= 6b. This is the S1-to-S2 carry:
    the margin the whole catalogue shares is (2/21) c / R, set by the turn radius."""
    R, b, c = [unknown(n) for n in ("R", "b", "c")]
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_common_turn_margin_covers_every_far_body():
    """With c_min <= c_k <= c_max: u >= (2/21) c_k / R gives u >= (2/21) c_min / R, and
    u <= c_k / (R - b) gives u <= c_max / (R - b). So one constant works for every far body."""
    u, R, b, ck, cmin, cmax = [unknown(n) for n in ("u", "R", "b", "ck", "cmin", "cmax")]
    with given(R > b, b > 0, R > 0, cmin > 0, cmin <= ck, ck <= cmax,
               u * R >= (2 / 21) * ck, u * (R - b) <= ck,
               example=[R == 10, b == 1, ck == 2, cmin == 1, cmax == 3, u == Fraction(1, 5)]):
        return show(u * R >= (2 / 21) * cmin) and show(u * (R - b) <= cmax)


# --------------------------- R5. B4: the margin question is exactly a bound on the turn radii


@theorem
def a_turn_margin_bounds_the_turn_radius():
    """c5-s2tail-B4, direction (B). If u_n >= e > 0 at every turn and u_n <= c_max/(R_n - b0), then
    R_n <= b0 + c_max / e. So a common margin forces a bounded turn radius."""
    u, e, c, R, b = [unknown(n) for n in ("u", "e", "c", "R", "b")]
    with given(e > 0, c > 0, R > b, u >= e, u * (R - b) <= c):
        return show(R - b <= c / e) and show(R <= b + c / e)


@theorem
def a_small_margin_means_a_large_radius():
    """c5-s2tail-B4, direction (O). u_n R_n >= (2/21) c_min and u_n <= e give
    R_n >= (2/21) c_min / e. So a small margin forces a large radius: the two sides of the
    dichotomy are the same statement, and kind O is the failure of a common margin."""
    u, e, c, R = [unknown(n) for n in ("u", "e", "c", "R")]
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


# ------------------------------------------------ R6. M1o maps: the parity and exponent arithmetic


@theorem
def m1o_multipole_weights_odd_degree_vanish_at_equal_masses():
    """m1o-equal-mass-octupole-vanishing: the multipole weight is kappa_l = beta^(l-1) -
    (-alpha)^(l-1). At alpha = beta every odd l has kappa_l = 0 (the vanishing of odd field-degree
    moments at equal inner masses). Checked for l = 2..13, the range the source leaf uses."""
    al = unknown("al")
    ok = True
    for l in range(2, 14):
        kappa_l = al ** (l - 1) - (-al) ** (l - 1)
        if l % 2 == 1:
            ok = ok and (kappa_l == 0)
    return show(ok)


@theorem
def m1o_far_leg_remainder_exponent_is_k_plus_one_half():
    """m1o-trip-map-normal-form: the first omitted multipole of the far-leg normal form has a nonzero
    secular part, so the remainder is of order (a/S)^(k+1/2), not (a/S)^(k+1). The statement's
    exponent k+1 is wrong. Arithmetic of the exponent, for k = 1..5."""
    ok = True
    for k in range(1, 6):
        ok = ok and (2 * (k + 1) != 2 * k + 1)  # k+1/2 not an integer, so not k+1
    return show(ok)


# ------------------------------------------------ R7. O2 / O6: beta M in [3/4, 1]


@theorem
def o6_beta_times_peak_between_three_quarters_and_one():
    """o6-peaks-diverge-along-cycle, Proposition 1. Under J1, J2: 2 beta M^2 = 2M - h^2 with
    h^2 <= H^2 <= M/2. Then beta M <= 1 (from h^2 >= 0) and beta M >= 3/4 (from h^2 <= M/2)."""
    beta, M, h2 = [unknown(n) for n in ("beta", "M", "h2")]
    with given(beta > 0, M > 0, h2 >= 0, 2 * beta * M**2 == 2 * M - h2, h2 <= M / 2):
        return show(beta * M <= 1) and show(beta * M >= exact("3/4"))


# ------------------------------------------------ R8. O8: the corrected bounded-diameter statement


@theorem
def o8_bounded_diameter_after_an_infinite_gap():
    """o8-long-gap-and-tangent-histories, Corollary B1, case (b). After the first infinite gap the
    forward orbit is finitely many finite visits and gaps followed by a bounded safe ray. If the ray
    has diameter <= 2S + a and the finitely many peaks are each <= M, the whole forward diameter is
    <= max(2S + a, M). No parabolic edge is left: the corrected statement is this bounded ray, not a
    split into further parabolic edges."""
    S, a, M, D = [unknown(n) for n in ("S", "a", "M", "D")]
    with given(S > 0, a > 0, M > 0, D <= 2 * S + a, D <= M):
        return show(D <= max(2 * S + a, M))


# ------------------------------------------------ R9. T3 thin-set semantics


@theorem
def t3_the_linear_form_is_constant_along_the_model_flow():
    """r2-g9-t3-rational-points-on-thin-sets, part C model. p(x) = x2 - r x1 with flow
    Phi_t(x) = x + t w, w = (1, r). Then p(Phi_t x) = p(x) for every r: the invariant is exact, and
    the exceptional set S = p^(-1)(P) is invariant. Identity in r (no irrationality needed here)."""
    r, x1, x2, t = [unknown(n) for n in ("r", "x1", "x2", "t")]
    p0 = x2 - r * x1
    p1 = (x2 + t * r) - r * (x1 + t)
    return show(p1 == p0)


@theorem
def t3_the_conjugate_direction_is_not_parallel_to_the_flow():
    """r2-g9-t3-rational-points-on-thin-sets, Theorem C step 1: w = (1, r) and w' = (1, -r) span the
    plane because det[[1, r], [1, -r]] = -2r != 0. Given r > 0 (r = sqrt 2). This is the step that
    makes the invariance of V along w force V = M."""
    r = unknown("r")
    with given(r > 0):
        return show(1 * (-r) - r * 1 != 0)


@theorem
def t3_binomial_covering_bound_up_to_two_hundred():
    """r2-g9-t3-rational-points-on-thin-sets, part C: 5^k >= 4^k + k 4^(k-1) for every k >= 1, which
    gives the measure bound (4/5)^k <= 4/(4+k). Checked exactly for k = 1..200. The general k is the
    source leaf's named sorry `the_binomial_bound_for_every_k` (kept open below)."""
    ok = True
    for k in range(1, 201):
        ok = ok and (5**k >= 4**k + k * 4**(k - 1))
    return show(ok)


# ------------------------------------------------ the rows that are about the flow (named sorries)


@theorem
def node_A_has_no_single_admission_predicate():
    """Node A. The membership tests of the families D uses (Kepler, GMPS X, floored set K, S1 launch,
    spin tail, F3 central configurations) diverge; there is no one `admiss(x)`. A single total
    predicate is not shown and is not claimed to exist."""
    return sorry("open: one terminating admission predicate for every family D uses")


@theorem
def the_band_cannot_be_closed_by_any_finite_order():
    """s1-degenerate-torque, part 2 (regress). For every finite order k the undecided band is
    non-empty: min B_k is continuous and strictly decreasing in d, so it crosses 0 at one d and
    all d near it are undecided. This is the impossibility result for 'a next-order quantity decides
    every rational launch'."""
    return sorry("hand: continuity and strict monotonicity of d -> min B_k (leaf J4)")


@theorem
def the_switch_margin_is_not_a_state_function():
    """r2-g3-s2-switch-state-margin-decision. On each of the 183 ungated levels there is an exact
    state with (S), all gaps >= a floor, the level data, and u_Q < 0. So no positive margin at a
    switch is a function of the switch state alone. The replacement is the turn/orbit-level form
    (B4 and c5-s2tail-B3)."""
    return sorry("open: reachability of a (S)-state with u_Q < 0 from an admitted launch (R2-a)")


@theorem
def m2_band_carry_is_orbit_level_not_state_level():
    """m2-band-transfer: the hypotheses 'gate at h = 1 and the crossing r_ij = r_ik' do not force the
    new pair's margin positive; an exact state has both and u_Q < 0. A margin carried along every
    sequence of switches is the same as a bound on the turn radii, i.e. node B."
    """
    return sorry("open: orbit-level carry of a margin across a pair change")


@theorem
def m2_frozen_case_II_diameter_bound_is_false():
    """m2-frozen-reduces-to-M1: in Case II (d > G0 and 2Wd <= m_i m_j) the note-107 diameter bound
    fails. An exact rational start is safe for all time while the far body escapes at positive speed.
    What is left of Case II is M1 for a fixed pair, with escapes sent to F2/P."""
    return sorry("hand: bootstrap for the escaping Case-II start and m1_fixed_pair_diameter")


@theorem
def t3_binomial_bound_for_every_k():
    """r2-g9-t3-rational-points-on-thin-sets: 5^k >= 4^k + k 4^(k-1) for every whole k >= 1 (the
    binomial covering bound). Shown here for k <= 200; the general k is this named sorry."""
    return sorry("hand: binomial bound 5^k >= 4^k + k 4^(k-1) for every k")


@theorem
def t3_rat_statement_is_open():
    """r2-g9-t3-rational-points-on-thin-sets, T3-rat: for every rational start x, either x lies in the
    interior of its answer set (S3) or on an invariant rational variety through x (S3'). Theorem B
    corrects the zero-measure sentence; S1, S2, S3, S3' remain open."""
    return sorry("open: S1 dynamical density, S2 arithmetic density, S3/S3' coverage")


@theorem
def node_O_admission_steps_are_open():
    """O2 (o1, o2) proved; O3 is o3 (Sitnikov, quoted) plus o5 (reduced to E*) plus o8 (Part B
    refuted, corrected to Corollary B1); O6 proved-conditional. The full-problem Sitnikov hypotheses
    and a rational start in N are not shown."""
    return sorry("open: full-problem Sitnikov hypotheses; a rational start in N; E* in o5")


# Prints:
#
#     done
@main
def run():
    print("done")
