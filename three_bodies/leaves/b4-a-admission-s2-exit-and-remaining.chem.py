"""b4-a-admission-s2-exit-and-remaining (escalation): S2 exit on the continuous section, and D2.

Serves node A of LEAF_B.md at residuals a-admission-r29 (tail-sufficient-invariant),
a-admission-r33 (transversal exit) and a-admission-r37 (remaining node-own residuals), and the
S2 admission interface of s2-transversal-exit-section.md. The hand proof is the .md of this stem.

Second pass. The first pass left the S2 exit theorem conditional on five hypotheses:
(H-jump), (H-lab), (H-simple), D2 and D3. This pass changes that to one open family obligation:

  * The S2 exit theorem is proved on the CONTINUOUS label-free section rho = sqrt(I). Because rho
    has no label it has no jump crossings, so (H-jump) is not a hypothesis (it is eliminated, not
    assumed); and because the section function carries no label, neither (H-lab) nor (H-simple) is
    needed for it. The 4 textbook analytic facts and no dynamical hypothesis remain.
  * D2 is OBSTRUCTED in its uniform-family form and relocated: the S2 launch certificate is per
    state, so no uniform-family margin is an S2 obligation. It is an M1 obligation (many returns).

The exact scalar cores and finite bookkeeping are checked here. The 4 textbook analytic facts and
the open family margin D2 (an M1 obligation, kept for the record) are the named sorries; --sorries
lists them.

Joins made by reading (no program checks them; repeated in the .md):
  J-mean. R_j (far-body radius), rho = sqrt(I), the gaps g_ab, the Jacobi coordinates and the
     margins are the flow quantities of LEAF_B nodes S1/S2 and of note 107. Each theorem below is a
     scalar statement about those numbers; that they equal the flow quantities is read.
  J-flow. The three-body field is real analytic off collisions; the flow is real analytic in
     (t, x0) (Cauchy-Kovalevskaya / analytic dependence on data). Textbook, named sorry.
  J-ift. The analytic implicit function theorem. Textbook, named sorry.
  J-count. A nonzero analytic function has finitely many zeros on a compact interval; a countable
     exhaustion makes the critical values countable. Textbook, named sorry.
  J-painleve. The only finite-time singularities are collisions. Quoted, named sorry.
  J-rule. The hysteresis rule of s2-hysteresis-dwell-time.md section 3 (change when
     g_P = h g_min, to a globally minimal pair); its switch times have dwell time
     tau_h = (h-1) d / (2 V) > 0. Read.
  J-box. The box transversality certificate of r2-g3-s2-box-transversality-certificate.md (cell
     test (C) gives one S transversal for a whole box, with explicit Lipschitz constants). Read.
  J-bridge. The section rho = S (I = S^2) is not the far-body section R_j = S; the bridge from it
     to the S2 launch condition is a hand join, not shown (item 6 of the box certificate, read).
  J-energy. The step from the far-body speed floor v^2 >= 2 delta/M3 to the section-derivative
     floor rho' >= c0 sqrt(2 delta/M3) needs a bound on the inner-pair term. Hand step inside the
     open D2 obligation; the program a_uniform_energy_margin_is_a_uniform_exit_speed_floor checks
     the speed floor only.

Sources read in this worktree: LEAF_B.md, CONTINUE.md, leaves/README.md, ROUND2.md, B-NONH-AUDIT.md
sections 2-4, s2-transversal-exit-section.md, a7-section-propagation.md, s2-hysteresis-dwell-
time.md, b4-a-admission-effective-transversal-exit.md, r2-g3-s2-box-transversality-certificate.md,
b4-a-admission-cross-interface-closure.md. Other leaves only as the .md cites them. No outside paper
was read. No float run is used.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The section function rho = sqrt(I) is label-free: no jump at a switch.
# ---------------------------------------------------------------------------

_x1, _x2, _x3 = [unknown(n) for n in ("x1", "x2", "x3")]


@theorem
def the_moment_of_inertia_is_the_mass_weighted_sum_of_squared_gaps():
    """M I = sum_{a<b} m_a m_b g_ab^2 for masses (1,2,3), where I = sum_a m_a (x_a - x_cm)^2 is the
    moment of inertia about the centre of mass. I is a global polynomial in the positions, so it
    is label-free: it does not name which body is the far one."""
    m1, m2, m3 = 1, 2, 3
    M = m1 + m2 + m3
    xcm = (m1 * _x1 + m2 * _x2 + m3 * _x3) / M
    inertia = m1 * (_x1 - xcm) ** 2 + m2 * (_x2 - xcm) ** 2 + m3 * (_x3 - xcm) ** 2
    gaps = m1 * m2 * (_x1 - _x2) ** 2 + m1 * m3 * (_x1 - _x3) ** 2 + m2 * m3 * (_x2 - _x3) ** 2
    return show(M * inertia == gaps)


@theorem
def the_moment_of_inertia_splits_into_inner_and_outer_jacobi_parts():
    """I = mu r^2 + M3 R^2 with r = x1 - x2 the inner pair coordinate, R = x3 - c12 the far-body
    Jacobi coordinate, mu = m1 m2/(m1+m2), M3 = m3(m1+m2)/M. So the same global I equals the Jacobi
    form for whichever pair is inner."""
    m1, m2, m3 = 1, 2, 3
    M = m1 + m2 + m3
    xcm = (m1 * _x1 + m2 * _x2 + m3 * _x3) / M
    inertia = m1 * (_x1 - xcm) ** 2 + m2 * (_x2 - xcm) ** 2 + m3 * (_x3 - xcm) ** 2
    mu = m1 * m2 / (m1 + m2)
    M3 = m3 * (m1 + m2) / M
    r = _x1 - _x2
    R = _x3 - (m1 * _x1 + m2 * _x2) / (m1 + m2)
    return show(mu * r**2 + M3 * R**2 == inertia)


@theorem
def the_two_label_branches_agree_on_the_section_function():
    """The point of the repair. Compute I with pair (1,2) declared inner and body 3 the far body:
    I_12 = mu12 r12^2 + M3_12 R3^2. Compute I with pair (1,3) declared inner and body 2 the far
    body: I_13 = mu13 r13^2 + M3_13 R2^2. Both equal the SAME global moment of inertia, so
    I_12 == I_13. Under the hysteresis switch (1,2) -> (1,3) the value of the section function does
    not change: rho = sqrt(I) has no jump, whereas the assigned far-body radius R_{j(t)} does. This
    is the exact scalar content of 'the continuous label-free section removes (H-jump)'."""
    m1, m2, m3 = 1, 2, 3
    M = m1 + m2 + m3
    # pair (1,2) inner, body 3 far
    mu12 = m1 * m2 / (m1 + m2)
    M3_12 = m3 * (m1 + m2) / M
    r12 = _x1 - _x2
    R3 = _x3 - (m1 * _x1 + m2 * _x2) / (m1 + m2)
    I12 = mu12 * r12**2 + M3_12 * R3**2
    # pair (1,3) inner, body 2 far
    mu13 = m1 * m3 / (m1 + m3)
    M3_13 = m2 * (m1 + m3) / M
    r13 = _x1 - _x3
    R2 = _x2 - (m1 * _x1 + m3 * _x3) / (m1 + m3)
    I13 = mu13 * r13**2 + M3_13 * R2**2
    return show(I12 == I13)


_I, _Ip, _rho, _rhop = [unknown(n) for n in ("I", "Ip", "rho", "rhop")]


@theorem
def the_critical_points_of_rho_are_the_critical_points_of_I():
    """rho^2 = I and rho > 0 (no triple collision) give 2 rho rho' = I', so rho' = 0 iff I' = 0.
    One direction; the converse is the next theorem. Together the critical values of the label-free
    section function rho are exactly those of I."""
    with given(2 * _rho * _rhop == _Ip, _rhop == 0):
        return show(_Ip == 0)


@theorem
def the_converse_critical_point_step():
    """The converse of the previous theorem: rho > 0 and I' = 0 give rho' = 0."""
    with given(_rho > 0, 2 * _rho * _rhop == _Ip, _Ip == 0):
        return show(_rhop == 0)


# ---------------------------------------------------------------------------
# 2. The jump-interval defect of the assigned far-body radius (record of r33).
# ---------------------------------------------------------------------------

_A, _B, _S = [unknown(n) for n in ("a", "b", "S")]


@theorem
def a_jump_crosses_the_open_interval_and_not_the_endpoints():
    """The defect the continuous section repairs. At a label switch the assigned far-body radius
    R_{j(t)} jumps from the value a on the old branch to b on the new branch. Every S strictly
    between a and b is crossed with no derivative; excluding only the endpoints a, b (Claim A(ii))
    does not exclude the open interval. Scalar core: a = 1, b = 2, S = 3/2 is crossed;
    S = 1, S = 2 are the excluded endpoints."""
    a, b, S = Q(1), Q(2), Q(3, 2)
    return show(a < S) and show(b > S) and show(a != S) and show(b != S) and show(b - a == 1)


@theorem
def the_rho_section_has_no_jump_values():
    """Contrast that removes (H-jump). Model of a switch: the assigned far-body radius jumps from
    the value 3 on the old branch to 2 on the new branch, an interval of jump values; the fixed
    radius S = 5/2 (2 < 5/2 < 3) is crossed BY THE JUMP, with no derivative. The label-free
    section function rho has the same value on both branches at the switch (theorem
    the_two_label_branches_agree_on_the_section_function), so rho takes only the single value 5/2
    there and S = 5/2 is an ordinary crossing, not a jump: on the rho-section the jump-value set is
    empty and (H-jump) is not a hypothesis."""
    R_before, R_after = Q(3), Q(2)
    rho_before, rho_after = Q(5, 2), Q(5, 2)
    S = Q(5, 2)
    crossed_by_jump = R_after < S and R_before > S
    rho_no_jump = rho_before == rho_after == S
    return (
        show(R_before != R_after)
        and crossed_by_jump
        and rho_no_jump
        and not (rho_before < S)
        and not (rho_after > S)
    )


# ---------------------------------------------------------------------------
# 3. (H-lab) and (H-simple): the exact switch degeneracy (downstream label only).
# ---------------------------------------------------------------------------


@theorem
def h_lab_fails_exactly_at_a_constant_gap_ratio_h():
    """(H-lab): switch times are zeros of g_P - h g_Q, not identically zero. On a collinear
    configuration x1 < x2 < x3 with g13 = x3 - x1 and g23 = x3 - x2, g13 - h g23 vanishes
    identically iff (h-1) x3 = h x2 - x1, i.e. the gaps are in the constant ratio h. A homothetic
    orbit scales all gaps by one factor, so (H-lab) fails exactly at ratio h. This is a property of
    the label, not of the label-free rho-section."""
    h, x1, x2 = Q(2), Q(1), Q(2)
    x3 = (h * x2 - x1) / (h - 1)
    return show(x3 == 3) and show((x3 - x1) == h * (x3 - x2)) and show(h > 1)


@theorem
def h_simple_is_a_nonzero_derivative_of_the_switch_function():
    """(H-simple): a switch is a simple zero of g_P - h g_Q iff its derivative is nonzero. The
    value and derivative can vanish together (a double zero), a different failure from the
    identically-zero failure of (H-lab). Scalar core: g = 0, g' != 0 is incompatible with
    g = 0, g' = 0."""
    g, gp = unknown("g"), unknown("gp")
    with given(g == 0, gp != 0):
        return show(not (g == 0 and gp == 0))


@theorem
def the_exit_pair_is_the_minimal_gap_pair_or_a_decidable_tie():
    """Downstream, the pair named at an exit is the pair of minimal gap. That pair is well defined
    unless two gaps tie, and a tie g_ab = g_cd is an exact equality, decided at a rational state by
    a1/a2. Scalar core: with g_ab < g_cd the pair ab is the strict minimum; with g_ab = g_cd the
    two tie. No hysteresis simplicity is needed at the exit: the minimal pair is a continuous
    function of the state off the tie set."""
    gab, gcd = Q(2), Q(3)
    tie, equal = Q(2), Q(2)
    return show(gab < gcd) and show(gab != gcd) and show(tie == equal) and show(equal == tie)


# ---------------------------------------------------------------------------
# 4. The three-way dichotomy, scalar model (record of Part B).
# ---------------------------------------------------------------------------


@theorem
def the_section_crossing_split_is_three_way():
    """T_out is one extended number in (t0, T*]: either T_out < T* (finite transversal exit), or
    T_out = T* = infinity (compact tail), or T_out = T* < infinity (collision). Scalar model:
    I(t) = t^2 - 2t + 3 has critical value 2. I = S^2 crosses twice for S^2 = 9
    (discriminant 28 > 0), never for S^2 = 1 (discriminant -4 < 0), and grazes once for S^2 = 2
    (discriminant 0, the critical value)."""
    return (
        show(4 - 4 * (3 - 9) == 28)
        and show(28 > 0)
        and show(4 - 4 * (3 - 1) < 0)
        and show(4 - 4 * (3 - 2) == 0)
    )


# ---------------------------------------------------------------------------
# 5. D2 obstruction: the ambient family is not uniformly transversal.
# ---------------------------------------------------------------------------

_rho5, _rhop5, _a5, _b5 = [unknown(n) for n in ("rho5", "rhop5", "a5", "b5")]


@theorem
def a_section_state_admits_a_zero_radial_speed():
    """Obstruction, first half. At the section rho = S the radial speed is
    rho' = (mu r.r' + M3 R.R') / rho with rho > 0. The velocity is free; choosing the far-body
    radial term to cancel the inner term, mu r.r' + M3 R.R' = 0, gives rho' = 0. So the ambient
    family of states on the section CONTAINS a grazing member, and inf |rho'| = 0 over it."""
    with given(_rho5 > 0, _rho5 * _rhop5 == _a5 + _b5, _b5 == -_a5):
        return show(_rhop5 == 0)


@theorem
def a_one_parameter_family_of_parabolas_covers_an_interval_with_its_critical_values():
    """Obstruction, second half. For the family I_c(t) = (t-1)^2 + c the unique critical point is
    t = 1 with I_c'(1) = 0 and critical value I_c(1) = c. As c runs over [0, 1] the critical
    values run over the whole interval [0, 1]: the union over the family of the bad sets
    B(c) = {c} covers an interval. So no single S in (0, 1] is transversal for the whole family,
    and D2's uniform claim fails on it. This is the fold of (t, y) -> I(Phi(t, y)) in the .md."""
    cs = (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1))
    # I_c(1) = (1 - 1)^2 + c = c, and I_c'(1) = 2 (1 - 1) = 0.
    critical_values = tuple((Q(1 - 1)) ** 2 + c for c in cs)
    derivatives = tuple(2 * (Q(1 - 1)) for c in cs)
    return (
        tuple(critical_values) == cs
        and all(d == 0 for d in derivatives)
        and min(cs) == 0
        and max(cs) == 1
        and Q(1, 2) in cs
    )


@theorem
def a_uniform_margin_excludes_a_graze_and_a_graze_forces_a_zero_infimum():
    """The exact characterization on a compact family. If |rho'| >= delta > 0 at every crossing, no
    crossing grazes (rho' = 0), so the uniform margin is exactly grazing-freeness with a floor.
    Contrapositive: a member with rho' = 0 forces inf |rho'| = 0. Scalar core: m >= delta > 0 gives
    m > 0; m0 = 0 gives m0 not > 0."""
    m, delta, m0 = unknown("m"), unknown("delta"), Q(0)
    with given(delta > 0, m >= delta):
        return show(m > 0) and show(m != 0) and show(not (m0 > 0))


# ---------------------------------------------------------------------------
# 6. D2 relocation: S2's certificate is per state; the margin is an M1 obligation.
# ---------------------------------------------------------------------------


@theorem
def s2_launch_certificate_is_per_state_not_a_uniform_family_bound():
    """The relocation. S2 gets ONE admitted inward crossing (or one initial compact state) and
    returns a certificate for the NEXT launch. That certificate is a single state with the single
    number rho'(T_out) > 0 for that state, verified finitely on the finite segment [t0, T_out]
    (section 7). A family of two (or of any number of) states carries its own margins
    c_1, c_2, ... > 0; each is finite and positive, and a dovetailed search by code length reaches
    each. No single delta <= min over the family is required. So D2's uniform-family bound is not an
    S2 obligation. Scalar model: two per-state margins, both positive, with no common bound used."""
    c1, c2 = Q(1, 3), Q(1, 7)
    per_state = (c1, c2)
    return (
        show(c1 > 0)
        and show(c2 > 0)
        and show(c1 != c2)
        and min(per_state) == c2
        and max(per_state) == c1
        and all(c > 0 for c in per_state)
    )


# ---------------------------------------------------------------------------
# 7. D2 reduction, D3 effectivity, corrected thresholds.
# ---------------------------------------------------------------------------

_v, _M3, _thr, _u, _delta = [unknown(n) for n in ("v", "M3", "thr", "u", "delta")]


@theorem
def a_uniform_energy_margin_is_a_uniform_exit_speed_floor():
    """Far-body energy balance (M3/2) v^2 = thr - u. A strict margin thr - u >= delta > 0 gives
    v^2 >= 2 delta / M3, hence rho' >= c0 sqrt(2 delta / M3) on a compact family (c0 the
    compactness constant). Conversely thr - u = 0 is exactly the graze v = 0. So the uniform
    transversality bound D2 is exactly a uniform positive energy margin over the family, i.e.
    exactly grazing-freeness."""
    with given(_M3 > 0, _delta > 0, _thr - _u >= _delta, (_M3 / 2) * _v**2 == _thr - _u):
        return show(_v**2 == 2 * (_thr - _u) / _M3) and show(_v**2 >= 2 * _delta / _M3)


@theorem
def a_verified_rational_lower_bound_certifies_transversality():
    """D3, finite-segment form. If an interval enclosure qlo <= rho' <= qhi has qlo >= c0 > 0, then
    rho' >= c0 > 0 at that crossing: the crossing is transversal and the exact value is not needed.
    This is what the box transversality certificate of r2-g3-s2-box-transversality-certificate
    supplies on each finite segment. Hand join (a sound validated enclosure, node T2)."""
    rhop, qlo, qhi, c0 = [unknown(n) for n in ("rhop", "qlo", "qhi", "c0")]
    with given(qlo <= rhop, rhop <= qhi, c0 > 0, qlo >= c0):
        return show(rhop >= c0) and show(rhop > 0)


@theorem
def the_far_gap_threshold_is_d_leq_a_not_d_leq_2a():
    """s1-far-gaps-and-pair-identity: with r_min = p = a(1-e) and J = (kappa/a)(p-d)(P-d),
    J >= 0 implies p >= d when d <= a, but NOT when d <= 2a. Counterexample a = 1, e = 1/2,
    d = 7/4 < 2a gives J = 5/16 > 0 while p = 1/2 < d. The safe form is d <= a (or d < a(1+e))."""
    a, e, d = Q(1), Q(1, 2), Q(7, 4)
    p = a * (1 - e)
    P = a * (1 + e)
    kappa = Q(1)
    J = (kappa / a) * (p - d) * (P - d)
    return (
        show(d < 2 * a)
        and show(Q(5, 16) == J)
        and show(J > 0)
        and show(p == Q(1, 2))
        and show(p < d)
    )


@theorem
def the_reentry_loss_exponent_is_three_halves_not_two():
    """m1o-reentry-same-pair-gap-floor: the sharp per-trip gap loss is C S^(-3/2), not C S^(-2).
    At S = 4, S^(-3/2) = 1/8 > 1/16 = S^(-2), so the S^-2 claim is false and is replaced by the
    sharp S^-3/2 floor."""
    return (
        show(Q(4) == Q(2) ** 2)
        and show(Q(1, 2) ** 3 == Q(1, 8))
        and show(Q(4) ** -2 == Q(1, 16))
        and show(Q(1, 8) > Q(1, 16))
    )


# ---------------------------------------------------------------------------
# 8. Finite registers: the theorem's hypotheses, D2's relocation, no residual closed.
# ---------------------------------------------------------------------------

# Hypotheses of the S2 exit theorem, on the continuous label-free section. The three hysteresis
# hypotheses are NOT here: the section function rho has no label, so (H-jump) has no jump values
# and (H-lab) / (H-simple) are not needed for it.
EXIT_THEOREM_HYPOTHESES = (
    "analytic_flow_off_collisions",
    "analytic_implicit_function_theorem",
    "finitely_many_zeros_of_a_nonzero_analytic_function",
    "only_finite_singularities_are_collisions",
)


@theorem
def the_exit_theorem_hypotheses_exclude_the_three_hysteresis_hypotheses():
    """The S2 exit theorem on the rho-section rests on the four textbook analytic facts and on NO
    dynamical hypothesis about the far-body label. In particular (H-jump), (H-lab) and (H-simple)
    are not among its hypotheses: they are eliminated, not assumed. This is the escalation over the
    first pass, which listed all three among the theorem's five hypotheses."""
    hypothesis_set = set(EXIT_THEOREM_HYPOTHESES)
    return (
        len(hypothesis_set) == 4
        and "h_jump" not in hypothesis_set
        and "h_lab" not in hypothesis_set
        and "h_simple" not in hypothesis_set
        and "uniform_family_margin_D2" not in hypothesis_set
    )


# Residual register. Status is one of open / reduced / refuted / proved-conditional / relocated.
# No entry may be "closed": closure needs a second-agent sound check with no sorry, no read-only
# join and no open reduction.
RESIDUALS = (
    ("r29", "no strict barrier; Q-robust / Q-torus / Q-wall", "reduced"),
    (
        "r33",
        "S2 exit on the rho-section: decided modulo the 4 textbook facts; H-jump/H-lab/H-simple"
        " eliminated; D2 relocated; D3 finite-segment",
        "proved-conditional",
    ),
    ("r37.s1", "far-gap threshold d <= a (not d <= 2a)", "refuted-then-proved"),
    (
        "r37.gate",
        "gate excludes ij->ik on gated levels; carry needs summable loss",
        "proved-conditional",
    ),
    (
        "r37.tail",
        "compact tail: forward-invariant set in {g >= d} from T0 (not Omega alone)",
        "refuted-then-proved",
    ),
    ("r37.trip", "osculating action does not telescope; normalized action open", "reduced"),
    ("r37.reentry", "reentry loss S^{-3/2}; next launch is S2", "refuted-then-proved"),
    ("r37.band", "band transfer: state carry false; orbit carry open", "refuted-then-proved"),
    (
        "r37.frozen",
        "Case II diameter bound false; Case II = M1 minus escapes",
        "refuted-then-reduced",
    ),
    ("r37.o3", "Sitnikov shift theorem quoted unread; corrected statement only", "gap"),
    ("r37.o5", "self-return edge reduced to (E*); candidates refuted", "reduced"),
    ("r37.o8", "block limits structure theorem; split into parabolic edges false", "reduced"),
    (
        "r37.t3",
        "semialgebraic scheme with empty-interior fate; KAM exceptional not null",
        "refuted-then-reduced",
    ),
    (
        "r37.D2",
        "uniform family margin: false for the ambient family; true on a compact grazing-free"
        " family, finitely certified by a box cover; relocated to M1",
        "relocated",
    ),
)


@theorem
def no_recorded_residual_is_closed():
    """The finite register is the residual set this leaf carries. Every entry is open, reduced,
    refuted, relocated or proved-conditional; none is closed. So no assembled admission predicate
    may assume any of them closed."""
    if len(RESIDUALS) != 14:
        return False
    if len({r[0] for r in RESIDUALS}) != 14:
        return False
    return all(status != "closed" for _, _, status in RESIDUALS)


@theorem
def the_register_covers_the_required_residual_families():
    """Every residual family the task names has an entry: r29, r33, each r37 sub-item (s1, gate,
    tail, trip, reentry, band, frozen, o3, o5, o8, t3) and the D2 family margin."""
    ids = {r[0] for r in RESIDUALS}
    required = {
        "r29",
        "r33",
        "r37.s1",
        "r37.gate",
        "r37.tail",
        "r37.trip",
        "r37.reentry",
        "r37.band",
        "r37.frozen",
        "r37.o3",
        "r37.o5",
        "r37.o8",
        "r37.t3",
        "r37.D2",
    }
    return ids == required


# ---------------------------------------------------------------------------
# 9. The steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def the_flow_is_real_analytic_off_collisions():
    """Textbook: the three-body field is real analytic off collisions, so the flow is real analytic
    in (t, x0) on its open domain and rho(x(t)) = sqrt(I(x(t))) is real analytic on the
    collision-free window (I a polynomial, I > 0 there). Not read here."""
    return sorry(
        "analytic flow and analytic section function off collisions (Cauchy-Kovalevskaya /"
        " analytic dependence on data). Textbook, not read here"
    )


@theorem
def the_analytic_implicit_function_theorem():
    """Textbook: F(t, y) = rho(Phi(t, y)) - S real analytic near (T_out, x0) with F = 0 and
    F_t = rho'(T_out) != 0 gives a real analytic exit time tau. Not read here."""
    return sorry("analytic implicit function theorem. Textbook, not read here")


@theorem
def a_nonzero_analytic_function_has_finitely_many_zeros_on_a_compact_interval():
    """The zeros of a nonzero real analytic function on a compact interval are isolated, hence
    finite; a countable exhaustion makes the critical values countable. Not read here."""
    return sorry(
        "finitely many zeros of a nonzero analytic function on a compact interval, so critical"
        " values are countable over an exhaustion. Textbook, not read here"
    )


@theorem
def the_only_singularities_are_collisions():
    """Painleve: a three-body solution loses analyticity only at a collision, so the third case of
    the dichotomy (T_out = T* < infinity) is exactly a collision. Quoted, not read."""
    return sorry(
        "Painleve: the only finite-time singularities of the three-body flow are collisions."
        " Quoted, not read"
    )


@theorem
def uniform_transversality_bound_for_the_family_of_launches():
    """The one open family obligation this leaf carries, kept for the record and relocated. It is an
    M1 obligation (many returns), NOT an S2 obligation (S2's certificate is per state, section 6).
    Its exact content: a compact launch family K that is grazing-free has a uniform positive margin
    thr - u >= delta > 0, finitely certified by a box cover each satisfying the cell test (C) of
    r2-g3-s2-box-transversality-certificate. Producing K grazing-free (and the finite cover) for the
    actual downstream launch family is open, and the ambient family is obstructed (section 5)."""
    return sorry(
        "D2 family margin: a compact grazing-free downstream launch family, with a uniform positive"
        " energy margin (thr - u >= delta) and a finite box cover. An M1 obligation, open; the"
        " ambient family is obstructed"
    )


# Prints:
#
#     done
@main
def run():
    print("done")
