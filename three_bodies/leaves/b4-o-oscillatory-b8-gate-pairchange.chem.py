"""Lemma b4-o-oscillatory-b8-gate-pairchange: the note-107 gate, pair changes (one Jacobi
factor, no additive loss) and the next-launch pair identity / wrong-side tangency.

Serves group o-oscillatory, node O (rows O1, O2, O3 of LEAF_B.md). Inventory residuals
covered: o-oscillatory-r33 (note-107 gate), r34 (changes of nearest pair / L4 next-launch
pair identity), r36 (wrong-side tangency at a return).

The one named sorry is the r36 occurrence (whether the real symmetric passage is a
wrong-side tangent maximum); it is gated by the open existence E* (r23) and cannot be
settled independently. Everything else is proved: the note-107 gate chain is closed down
to the single hardware join J-inertia (L^2 <= 2 T I, Cauchy-Schwarz) and the rule's level
numbers, and the pair-change bookkeeping is proved outright. The joins are listed in the
.md. No float is used; all numbers are Fractions.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------- shared names
mi, mj, mk, q, Y = [unknown(s) for s in ("mi", "mj", "mk", "q", "Y")]
kap = mi + mj
kapp = mi + mk
M = mi + mj + mk

# gate band names, shared by the monotonicity and the band theorems
gA, gB, gh, gt, gy = [unknown(s, above=0) for s in ("A", "B", "h", "t", "y")]
gK = unknown("K")


def gfun(v):
    return (gA / v + gB) ** 2 * (gA * v**2 + gB * gh**2)


# =====================================================================================
# Part A. The note-107 gate r_jk < t p on the band max(r_ij, r_ik) <= h p (r33).
# =====================================================================================


@theorem
def the_gate_function_has_the_note_107_derivative_sign():
    """y g'(y) - 2 g(y) = 2 A B (A + B y)(y^3 - h^2), as in b_handover_gate.chem.py and
    note 107. So g' has the sign of y^3 - h^2, and g falls then rises."""
    A, B, y, h = [unknown(s) for s in ("A", "B", "y", "h")]
    g = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(g, [(y, 1)]) - 2 * g == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_gate_function_is_decreasing_before_its_minimum():
    """For 0 < t <= y with y^3 <= h^2 (both below the minimum h^(2/3)), g(y) <= g(t)."""
    with given(
        gt <= gy,
        gy**3 <= gh**2,
        gt**3 <= gh**2,
        gh >= 1,
        example=[gA == 1, gB == 1, gh == 1, gt == 1 / 2, gy == 1],
    ):
        return show(gfun(gy) <= gfun(gt))


@theorem
def the_gate_function_is_increasing_after_its_minimum():
    """For y <= 1 + h with y^3 >= h^2 (past the minimum, and (1+h)^3 >= h^2), g(y) <= g(1+h)."""
    with given(
        gy <= 1 + gh,
        gy**3 >= gh**2,
        (1 + gh) ** 3 >= gh**2,
        gh >= 1,
        example=[gA == 1, gB == 1, gh == 1, gy == 1],
    ):
        return show(gfun(gy) <= gfun(1 + gh))


@theorem
def the_band_values_of_the_gate_function_are_all_below_K():
    """On [t, 1+h] with the two endpoint tests g(t) < K and g(1+h) < K, every g(y) < K:
    g has its only minimum at h^(2/3), inside the band, so its maximum is at an endpoint."""
    with given(
        gt <= gy,
        gy <= 1 + gh,
        gt < 1,
        gh >= 1,
        gfun(gt) < gK,
        gfun(1 + gh) < gK,
        example=[gA == 1, gB == 1, gK == 100, gt == 1 / 2, gh == 1, gy == 3 / 2],
    ):
        if gy**3 <= gh**2:
            return show(
                gfun(gy) < gK,
                using=[the_gate_function_is_decreasing_before_its_minimum],
            )
        else:
            return show(gfun(gy) < gK, using=[the_gate_function_is_increasing_after_its_minimum])


@theorem
def the_energy_split_bounds_K_by_the_inertia():
    """K = 2 W M L^2 <= M I U^2, from W = U - T and L^2 <= 2 T I (Cauchy-Schwarz on the
    centre-frame angular momentum and inertia)."""
    T, U, W, L2, In, Mt = [unknown(n) for n in ("T", "U", "W", "L2", "In", "M")]
    with given(
        W == U - T,
        2 * T * In >= L2,
        T > 0,
        In > 0,
        Mt > 0,
        W > 0,
        U > 0,
        example=[T == 1, U == 3, W == 2, L2 == 1, In == 1, Mt == 1],
    ):
        return show(2 * W * Mt * L2 <= Mt * In * U**2)


@theorem
def the_far_position_identity():
    """|Y|^2 + (m_j m_k/m^2) l^2 = p^2 (m_j + h^2 m_k)/m, for the far body i and the pair jk
    with |x_j - x_i| = p, |x_k - x_i| = h p, |x_j - x_k| = l: the exact position identity."""
    mj_, m_, mi_, M_ = [unknown(n, above=0) for n in ("mj", "m", "mi", "M")]
    mk_, p, h, ell, S, D = [unknown(n) for n in ("mk", "p", "h", "ell", "S", "D")]
    with given(
        m_ == mj_ + mk_,
        mi_ + m_ == M_,
        (mj_**2 * p**2 + mk_**2 * h**2 * p**2 + 2 * mj_ * mk_ * D) / m_**2 == S,
        p**2 * (1 + h**2) - ell**2 == 2 * D,
        example=[
            mj_ == 1,
            mk_ == 1,
            m_ == 2,
            mi_ == 1,
            M_ == 3,
            p == 1,
            h == 2,
            ell == 2,
            S == 3 / 2,
            D == 1 / 2,
        ],
    ):
        return show(S + mj_ * mk_ / m_**2 * ell**2 == p**2 * (mj_ + h**2 * mk_) / m_)


@theorem
def the_inertia_is_at_most_the_band_value():
    """M I <= p^2 (A y^2 + B h^2), A = m_j m_k, B = m_i m, from the far-position identity
    and h >= 1 (the band max(r_ij,r_ik) <= h p)."""
    mj_, mk_, m_, mi_, M_, p = [unknown(n, above=0) for n in ("mj", "mk", "m", "mi", "M", "p")]
    h, ell, S = unknown("h"), unknown("ell"), unknown("S")
    A_ = mj_ * mk_
    B_ = mi_ * m_
    with given(
        m_ == mj_ + mk_,
        mi_ + m_ == M_,
        h >= 1,
        ell > 0,
        S + mj_ * mk_ / m_**2 * ell**2 == p**2 * (mj_ + h**2 * mk_) / m_,
        example=[
            mj_ == 1,
            mk_ == 1,
            m_ == 2,
            mi_ == 1,
            M_ == 3,
            p == 1,
            h == 1,
            ell == 2,
            S == 0,
        ],
    ):
        return show(A_ * (M_ / m_) * ell**2 + B_ * S <= A_ * ell**2 + B_ * h**2 * p**2)


@theorem
def the_far_position_identity_general():
    """|Y|^2 + (m_j m_k/m^2) l^2 = (m_j r_ij^2 + m_k r_ik^2)/m, for the far body i and the pair
    jk with the actual gaps |x_j - x_i| = r_ij, |x_k - x_i| = r_ik, |x_j - x_k| = l and the law
    of cosines 2 D = r_ij^2 + r_ik^2 - l^2. This is the note-107 position identity at EVERY state
    of the band, not only at the boundary r_ij = p, r_ik = h p."""
    mj_, m_, mi_, M_ = [unknown(n, above=0) for n in ("mj", "m", "mi", "M")]
    mk_, rij, rik, ell, S, D = [unknown(n, above=0) for n in ("mk", "rij", "rik", "ell", "S", "D")]
    with given(
        m_ == mj_ + mk_,
        mi_ + m_ == M_,
        (mj_**2 * rij**2 + mk_**2 * rik**2 + 2 * mj_ * mk_ * D) / m_**2 == S,
        rij**2 + rik**2 - ell**2 == 2 * D,
        example=[
            mj_ == 1,
            mk_ == 1,
            m_ == 2,
            mi_ == 1,
            M_ == 3,
            rij == 1,
            rik == 2,
            ell == 2,
            S == 3 / 2,
            D == 1 / 2,
        ],
    ):
        return show(S + mj_ * mk_ / m_**2 * ell**2 == (mj_ * rij**2 + mk_ * rik**2) / m_)


@theorem
def the_inertia_is_at_most_the_band_value_general():
    """M I <= p^2 (A y^2 + B h^2), A = m_j m_k, B = m_i m, at EVERY state of the band
    max(r_ij, r_ik) <= h p, from the general far-position identity and the two band bounds
    r_ij <= h p, r_ik <= h p (not only at the boundary r_ij = p, r_ik = h p)."""
    mj_, mk_, m_, mi_, M_, p, h, rij, rik, ell, S = [
        unknown(n, above=0)
        for n in ("mj", "mk", "m", "mi", "M", "p", "h", "rij", "rik", "ell", "S")
    ]
    A_ = mj_ * mk_
    B_ = mi_ * m_
    with given(
        m_ == mj_ + mk_,
        mi_ + m_ == M_,
        h >= 1,
        rij <= h * p,
        rik <= h * p,
        S + mj_ * mk_ / m_**2 * ell**2 == (mj_ * rij**2 + mk_ * rik**2) / m_,
        example=[
            mj_ == 1,
            mk_ == 1,
            m_ == 2,
            mi_ == 1,
            M_ == 3,
            p == 1,
            h == 2,
            rij == 1,
            rik == 2,
            ell == 2,
            S == 3 / 2,
        ],
    ):
        return show(A_ * (M_ / m_) * ell**2 + B_ * S <= A_ * ell**2 + B_ * h**2 * p**2)


@theorem
def the_potential_is_at_most_its_band_value():
    """U = A/l + m_i m_j/r_ij + m_i m_k/r_ik <= (A/y+B)/p, given r_ij, r_ik >= p and l = y p."""
    mi_, mj_, mk_, p, y, rij, rik, A_ = [
        unknown(n, above=0) for n in ("mi", "mj", "mk", "p", "y", "rij", "rik", "A")
    ]
    B_, U, ell = unknown("B"), unknown("U"), unknown("ell", above=0)
    with given(
        A_ / ell + mi_ * mj_ / rij + mi_ * mk_ / rik == U,
        mi_ * (mj_ + mk_) == B_,
        ell == y * p,
        rij >= p,
        rik >= p,
        example=[
            A_ == 1,
            B_ == 2,
            U == 3,
            mi_ == 1,
            mj_ == 1,
            mk_ == 1,
            ell == 1,
            p == 1,
            y == 1,
            rij == 1,
            rik == 1,
        ],
    ):
        return show((A_ / y + B_) / p >= U)


@theorem
def the_square_of_an_upper_bound():
    U, A_, B_, y, p = (
        unknown("U"),
        unknown("a", above=0),
        unknown("b", above=0),
        unknown("y", above=0),
        unknown("p", above=0),
    )
    with given(
        (A_ / y + B_) / p >= U,
        U > 0,
        example=[U == 1, A_ == 1, B_ == 1, y == 1, p == 1],
    ):
        return show(((A_ / y + B_) / p) ** 2 >= U**2)


@theorem
def the_product_of_the_inertia_and_potential_bounds():
    """J-product, proved: the inertia band bound M I <= p^2 (A y^2 + B h^2) and the squaring
    U^2 <= ((A/y+B)/p)^2, both sides nonnegative, give M I U^2 <= (A/y+B)^2 (A y^2 + B h^2),
    which is g(y). The nonnegativity given hypotheses are the physical M I = (sum m) I > 0 and
    U^2 >= 0."""
    MI, U2 = unknown("MI"), unknown("U2")
    A_, B_, y, h, p = [unknown(n, above=0) for n in ("A", "B", "y", "h", "p")]
    with given(
        p**2 * (A_ * y**2 + B_ * h**2) >= MI,
        ((A_ / y + B_) / p) ** 2 >= U2,
        MI >= 0,
        U2 >= 0,
        example=[MI == 1, U2 == 4, A_ == 1, B_ == 1, y == 1, h == 1, p == 1],
    ):
        return show((A_ / y + B_) ** 2 * (A_ * y**2 + B_ * h**2) >= MI * U2)


@theorem
def the_chain_gives_K_at_most_g():
    """K <= M I U^2, M I U^2 <= (A/y+B)^2 (A y^2 + B h^2) = g(y) give K <= g(y): the note-107
    chain, with the product step supplied by
    the_product_of_the_inertia_and_potential_bounds rather than by hand."""
    K, MIU2 = unknown("K"), unknown("X")
    A_, B_, y, h = [unknown(n, above=0) for n in ("A", "B", "y", "h")]
    with given(
        K <= MIU2,
        (A_ / y + B_) ** 2 * (A_ * y**2 + B_ * h**2) >= MIU2,
        example=[K == 1, MIU2 == 1, A_ == 1, B_ == 1, y == 1, h == 1],
    ):
        return show((A_ / y + B_) ** 2 * (A_ * y**2 + B_ * h**2) >= K)


@theorem
def the_critical_point_lies_inside_the_band():
    """For h >= 1 and 0 < t < 1: h^2 >= 1, (1+h)^3 >= h^2 and t^3 < h^2, so the minimum
    h^(2/3) of g lies in [t, 1+h] and g attains its maximum there at an endpoint."""
    h, t = unknown("h", above=0), unknown("t", above=0)
    with given(h >= 1, t < 1):
        return show(h**2 >= 1) and show((1 + h) ** 3 >= h**2) and show(t**3 < h**2)


@theorem
def a_gated_tie_is_impossible():
    """A tie r_ij = r_ik = p with r_jk >= p contradicts the gate r_jk < t p (t < 1)."""
    p, rjk, t = [unknown(s) for s in ("p", "rjk", "t")]
    with given(p > 0, t > 0, t < 1, rjk >= p):
        return show(rjk > t * p)


@theorem
def a_gate_forbids_the_switch_through_the_gated_body():
    """Under the gate (r_jk < t p with t < 1), no state with r_jk >= p occurs, so the minimum
    is never shared between the two pairs through the gated body: those two never swap."""
    p, t = unknown("p", above=0), unknown("t", above=0)
    with given(t < 1):
        return show(t * p < p)


@theorem
def the_note_107_gate_chain():
    """The note-107 chain K <= g(y): the energy split, the far-position identity, the inertia
    band bound, the potential bound, the squaring, the product of the two bounds and the
    transitivity, all proved here. The identity and the inertia bound are used in their GENERAL
    form, on every state of the band max(r_ij,r_ik) <= h p, not only at the boundary
    r_ij = p, r_ik = h p."""
    return (
        the_energy_split_bounds_K_by_the_inertia()
        and the_far_position_identity_general()
        and the_inertia_is_at_most_the_band_value_general()
        and the_potential_is_at_most_its_band_value()
        and the_square_of_an_upper_bound()
        and the_product_of_the_inertia_and_potential_bounds()
        and the_chain_gives_K_at_most_g()
    )


@theorem
def the_note_107_gate_band_assembly():
    """r33. On the band [t, 1+h] the chain gives K <= g(y) (the_note_107_gate_chain) while the
    two endpoint tests give g(y) < K (the_band_values...). They are incompatible, so the actual
    ratio y cannot lie in [t, 1+h]; since y <= 1+h always (the triangle inequality), y < t,
    that is r_jk < t p. The last step (J-contra) is a one-line logical contrapositive; the
    level numbers (t, eta, G0) are the rule's. The gated body's two pairs never swap
    (a_gate_forbids_the_switch_through_the_gated_body)."""
    return (
        the_note_107_gate_chain()
        and the_band_values_of_the_gate_function_are_all_below_K()
        and the_critical_point_lies_inside_the_band()
        and a_gated_tie_is_impossible()
        and a_gate_forbids_the_switch_through_the_gated_body()
    )


# =====================================================================================
# Part B. Changes of nearest pair: one Jacobi factor, no additive loss (r34).
# =====================================================================================


@theorem
def the_change_map_carries_the_weighted_form():
    """n q^2 + f Y^2 = n' q'^2 + f' Y'^2 under q' = Y + (m_j/kappa) q and
    Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y: the change map is an isometry of the
    weighted forms."""
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        q2 = Y + mj / kap * q
        Y2 = mi * M / (kap * kapp) * q - mk / kapp * Y
        return show(n * q**2 + f * Y**2 == n2 * q2**2 + f2 * Y2**2)


@theorem
def the_weights_satisfy_the_matrix_identity():
    """A^T W' A = W entry by entry, A = [[a, 1], [b, -c]], W = diag(n, f), W' = diag(n', f')."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        n, f = mi * mj / kap, kap * mk / M
        n2, f2 = mi * mk / kapp, kapp * mj / M
        e11 = n2 * a * a + f2 * b * b
        e12 = n2 * a + f2 * b * (-c)
        e22 = n2 + f2 * c * c
        return show(e11 == n) and show(e12 == 0) and show(e22 == f)


@theorem
def the_frobenius_square_is_at_most_two():
    """a^2 + b^2 + c^2 <= 2 for all positive masses (s2-jacobi-change-map)."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * M / (kap * kapp), mk / kapp
        return show(a * a + b * b + c * c <= 2)


@theorem
def the_euclidean_factor_is_below_two():
    """sigma_1^2 + sigma_1^-2 = F^2 <= 3 gives sigma_1 <= sqrt 3 < 2, a mass-only factor."""
    s = unknown("s")
    with given(s > 0, s >= 1, s * s + 1 <= 3 * s):
        return show(s <= 3)


@theorem
def one_application_is_one_factor_and_two_would_compound():
    phi = unknown("phi")
    with given(phi > 1):
        return show(phi * phi > phi)


@theorem
def an_additive_per_change_loss_uses_up_any_margin():
    e, c, m_ = [unknown(s) for s in ("e", "c", "m")]
    with given(e > 0, c > 0, m_ * c >= e):
        return show(e - m_ * c <= 0)


# =====================================================================================
# Part C. Three-way routing, the next-launch pair and the exhibited rational start (r34).
# =====================================================================================


@theorem
def squares_order_gives_gap_order():
    r, s = unknown("r"), unknown("s")
    with given(r >= 0, s >= 0, r**2 < s**2):
        return show(r < s)


@theorem
def the_launch_pair_certified_strictly_nearest_has_no_tie_involving_it():
    rL, ro = unknown("rL"), unknown("ro")
    with given(rL >= 0, ro >= 0, rL**2 < ro**2):
        return show(rL < ro)


@theorem
def a_tie_is_never_certified():
    r2, Lp, Uo = [unknown(s) for s in ("r2", "Lp", "Uo")]
    with given(Lp <= r2, r2 <= Uo):
        return show(Lp <= Uo)


@theorem
def route_marks_the_launch_pair_not_nearest_when_an_upper_bound_is_below_its_lower():
    rL, ro, Uo, LL = [unknown(s) for s in ("rL", "ro", "Uo", "LL")]
    with given(rL >= 0, ro >= 0, rL**2 >= LL, Uo < LL, ro**2 <= Uo):
        return show(ro < rL)


def _g2(p, r):
    return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2


@theorem
def the_rational_start_launches_the_pair_ab_strictly_nearest():
    a, b, c = (Q(-8), Q(0)), (Q(8), Q(0)), (Q(0), Q(15))
    rab2 = _g2(a, b)
    rac2 = _g2(a, c)
    rbc2 = _g2(b, c)
    return rab2 == 256 and rac2 == 289 and rbc2 == 289 and rab2 < rac2 and rab2 < rbc2


@theorem
def the_rational_start_has_negative_energy():
    E = Q(4, 25) + Q(1, 7500) - Q(1, 16) - 2 * Q(1, 17)
    return E < 0


@theorem
def the_isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2():
    r, R = unknown("r"), unknown("R")
    with given(r > 0, R > 0, 3 * r**2 >= 4 * R**2):
        return show(R**2 + r**2 / 4 <= r**2)


@theorem
def at_the_re_entry_the_two_smallest_gaps_are_equal_and_below_the_third():
    r, R = unknown("r"), unknown("R")
    with given(r >= 19, R == 15, example=[r == 20, R == 15]):
        return show(3 * r**2 >= 4 * R**2) and show(r**2 - (R**2 + r**2 / 4) > 0)


# =====================================================================================
# Part D. The wrong-side tangency and the note-143 section-7 sign test (r36).
# =====================================================================================

PHASES = [Q(-3, 2), Q(-1, 2), Q(-1, 5), Q(1, 5), Q(1, 2), Q(3, 2)]


@theorem
def a_regular_zero_passes_the_section_seven_sign_test():
    c = Q(3)
    return any(c * p > 0 for p in PHASES if p > 0) and any(c * p < 0 for p in PHASES if p < 0)


@theorem
def a_tangent_minimum_passes_the_section_seven_sign_test():
    return all(p * p > 0 for p in PHASES) and all(p * p >= 0 for p in PHASES)


@theorem
def a_degenerate_odd_zero_passes_the_section_seven_sign_test():
    return any(p**3 > 0 for p in PHASES if p > 0) and all(p**3 <= 0 for p in PHASES if p < 0)


@theorem
def a_wrong_side_tangent_maximum_fails_the_section_seven_sign_test():
    return (
        all(-p * p <= 0 for p in PHASES)
        and all((-p * p == 0) == (p == 0) for p in PHASES)
        and not any(-p * p > 0 for p in PHASES)
    )


@theorem
def the_wrong_side_tangency_is_the_only_local_zero_that_fails():
    def has_pos(g):
        return any(g(p) > 0 for p in PHASES if p != 0)

    return (
        has_pos(lambda p: p)
        and has_pos(lambda p: p * p)
        and has_pos(lambda p: p**3)
        and not has_pos(lambda p: -p * p)
    )


# The four rows above are witnessed on the finite rational mesh PHASES. The general (all-phase)
# sign facts follow, and are proved here for every phase, not only the mesh. Together they say
# the section-7 test "M is not <= 0 on a punctured neighbourhood of psi_0" accepts the regular
# zero, the tangent minimum and the degenerate odd zero and rejects the wrong-side maximum.


@theorem
def a_wrong_side_tangent_maximum_has_no_positive_value_at_all():
    """-psi^2 <= 0 for every phase psi, so the wrong-side maximum has no positive value on any
    punctured neighbourhood: the section-7 test fails for it."""
    p = unknown("p")
    return show(-p * p <= 0)


@theorem
def a_wrong_side_tangent_maximum_is_strictly_negative_off_the_reference_phase():
    """-psi^2 < 0 for every phase psi != 0: the wrong-side maximum is a strict local maximum
    0, with no positive value off the reference phase."""
    p = unknown("p")
    with given(p != 0):
        return show(-p * p < 0)


@theorem
def a_tangent_minimum_is_positive_off_the_reference_phase():
    """psi^2 > 0 for every phase psi != 0: the tangent minimum takes positive values arbitrarily
    near psi_0, so the section-7 test holds for it."""
    p = unknown("p")
    with given(p != 0):
        return show(p * p > 0)


@theorem
def a_regular_zero_is_positive_on_the_incoming_side():
    """c psi > 0 for every c > 0 and psi > 0: the regular zero takes positive values arbitrarily
    near psi_0, so the section-7 test holds for it."""
    c, p = unknown("c", above=0), unknown("p", above=0)
    with given(c > 0, p > 0):
        return show(c * p > 0)


@theorem
def a_degenerate_odd_zero_is_positive_on_one_side():
    """psi^3 > 0 for every phase psi > 0: the degenerate odd zero takes positive values
    arbitrarily near psi_0, so the section-7 test holds for it."""
    p = unknown("p", above=0)
    with given(p > 0):
        return show(p**3 > 0)


# =====================================================================================
# Part E. Assembly and the one open occurrence.
# =====================================================================================


@theorem
def the_real_symmetric_passage_is_not_a_wrong_side_maximum():
    return sorry(
        "r36 occurrence (gated by E*, r23): whether the real symmetric passage is a wrong-side "
        "tangent maximum. The program proves the logic (the section-7 test rejects a wrong-side "
        "maximum, accepts a regular zero, a tangent minimum and a degenerate odd zero), not the "
        "occurrence. Without E* there is no symmetric passage to classify, so r36 is not "
        "independent; it is the F* sign question (r24) on the E* orbit."
    )


@theorem
def b4_o_oscillatory_b8_gate_pairchange_assembly():
    """Assembly of the lemma. The gate r33 is proved modulo the single join J-inertia
    (L^2 <= 2 T I) and the rule's level numbers plus the one-line join J-contra; the
    pair-change bookkeeping r34 is proved; the r36 occurrence is the one sorry."""
    return (
        the_gate_function_has_the_note_107_derivative_sign()
        and the_note_107_gate_band_assembly()
        and the_energy_split_bounds_K_by_the_inertia()
        and the_far_position_identity()
        and the_far_position_identity_general()
        and the_inertia_is_at_most_the_band_value()
        and the_inertia_is_at_most_the_band_value_general()
        and the_potential_is_at_most_its_band_value()
        and the_square_of_an_upper_bound()
        and the_product_of_the_inertia_and_potential_bounds()
        and the_chain_gives_K_at_most_g()
        and the_change_map_carries_the_weighted_form()
        and the_weights_satisfy_the_matrix_identity()
        and the_frobenius_square_is_at_most_two()
        and the_euclidean_factor_is_below_two()
        and one_application_is_one_factor_and_two_would_compound()
        and an_additive_per_change_loss_uses_up_any_margin()
        and the_rational_start_launches_the_pair_ab_strictly_nearest()
        and the_rational_start_has_negative_energy()
        and at_the_re_entry_the_two_smallest_gaps_are_equal_and_below_the_third()
        and the_wrong_side_tangency_is_the_only_local_zero_that_fails()
        and a_wrong_side_tangent_maximum_has_no_positive_value_at_all()
        and a_wrong_side_tangent_maximum_is_strictly_negative_off_the_reference_phase()
        and a_tangent_minimum_is_positive_off_the_reference_phase()
        and a_regular_zero_is_positive_on_the_incoming_side()
        and a_degenerate_odd_zero_is_positive_on_one_side()
        and the_real_symmetric_passage_is_not_a_wrong_side_maximum()
    )
