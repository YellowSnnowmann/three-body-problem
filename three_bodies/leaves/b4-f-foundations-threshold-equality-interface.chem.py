"""Leaf b4-f-foundations-threshold-equality-interface: the P2/P3 exact-equality cluster.

Serves nodes P2 and P3 of LEAF_B.md (the D-to-Q interface). Covers residuals
f-foundations-r44 (periapse equality), r45 (note-132 rational condition), r47 (P2 equality),
r48 (no algebraic certificate) and r49 (rational Diophantine).

What changed against the previous attempt (same residual IDs, sharper statements):

  * The strict clearance rows (rho_inf != d) need only the *convergence* rho(t_k) -> rho_inf of
    p3-limit-binary-exists; the delicate averaging estimate H_avg enters only at the knife edge
    rho_inf = d. (Part A, the_strict_floor_needs_only_convergence.)
  * The tail floor on all of R >= T follows from the floor at the apse times alone, because
    between two consecutive local minima of r the distance has no interior minimum, so its
    minimum is at an end. The previous attempt strengthened the source's apse-time remainder to a
    uniform-in-time one; that strengthening is unnecessary. (Part A,
    the_apse_time_floor_controls_the_whole_tail.)
  * Under the parent's hypothesis NOHIT the equality row collapses: rho_inf = d with G > 0 would
    dip the apse floor below d, so NOHIT forces G <= 0. The "G > 0 row describes the unobstructed
    flow" caveat is not needed by the parent. (Part A, the_NOHIT_collapse_at_equality.)
  * At F = 0 the residual is the O(S^-3) coefficient of v*^2 = 2K/S - |b|^2/S^2 + O(S^-3), i.e.
    Delta = O(S^-5/2) there; that is the first rung d_4 of c3-p2-s1-l1. (Part E,
    the_F_zero_second_order_delta_is_order_S_minus_5_over_2.)

Joins made by reading (no program checks them); numbered as in the .md file:
  J1  P3a hypotheses H1 to H5 and the limits eps_inf, s_inf, A_inf of p3-limit-binary-exists
      (itself conditional, hand). Used as given.
  J2  H_avg at the apse times: the oscillating part of rho_dot, the a-drift and the octupole are
      o(R^(-3/2)) in the tail integral taken from t_k (the source's own reading). Hand, not shown.
  J7  The local minima of r are the periapse passages t_k; there is at least one per inner
      revolution and finitely many in each compact interval. Hand.
  J3  H16 (note 16) and the hand joins J1 to J9 of p2-equality-is-stable-manifold: the graph
      Delta = 0 is the local stable set and v* is C^1. Hand, needs review.
  J4  The orbit average of the Runge-Lenz drift is the quadrupole mean of p3-limit-periapse-equality
      (checked there at four rational samples). Not re-derived here.
  J5  The clearance convention: NOHIT is "every gap > d for all finite time"; a strict dip below d
      is a hit. Read from f3-verdict-semantics-cp / b4-f-foundations-rational-cp-and-pericentre.
  J6  Soundness of an enclosure rule: whatever it concludes holds for every state in the final box.
      A definition, not a theorem.

Sources: p3-limit-periapse-equality.md, p3-limit-binary-rational-condition.md,
p2-equality-is-stable-manifold.md, p2-no-algebraic-certificate.md, p2-rational-start-diophantine.md
(read); note 16 sections 1, 2, 8, 9 (read, hand proof under review); CORE-c3-p2.md (read);
note 132 (read only through the P3 leaf, not audited). No paper was read. No float run is used.
"""

from fractions import Fraction as Q

from chemlean import *


def must(claim):
    """Exact scalar checks that `show` would not fail on; fail loudly instead."""
    if not claim:
        raise AssertionError("exact scalar claim is false")
    return True


# ---------------------------------------------------------------- part A: the floor and its sign


m_, eps_, S_, e_, rho_, d_ = [unknown(n) for n in ("m", "eps", "S", "e", "rho", "d")]


@theorem
def the_turning_point_equation_at_the_limit_periapse():
    """eps < 0, e^2 = 1 + 2 eps S/m^2, S = |s|^2 > 0, rho = a(1-e), a = -m/(2 eps):
    then S = 2 m rho + 2 eps rho^2. So rho = d holds iff eps d^2 + m d - S/2 = 0 and d < a
    (strict, since e_inf > 0 separates the two roots a(1-e), a(1+e), which sum to 2a)."""
    with given(
        m_ > 0,
        eps_ < 0,
        S_ > 0,
        e_ >= 0,
        e_ < 1,
        example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0],
    ):
        with given(
            e_**2 == 1 + 2 * eps_ * S_ / m_**2, example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0]
        ):
            r = -m_ * (1 - e_) / (2 * eps_)
            return show(S_ == 2 * m_ * r + 2 * eps_ * r**2)


@theorem
def the_equality_floor_condition_is_the_near_root():
    """rho = d and rho = a(1-e) give eps d^2 + m d - S/2 = 0; the near root is the smaller one
    because the two roots sum to 2a and e > 0. So equality at the floor is one real equation in
    (eps_inf, |s_inf|) plus the open inequality d < a."""
    with given(
        m_ > 0, eps_ < 0, S_ > 0, d_ > 0, example=[m_ == 1, eps_ == -1, S_ == 3 / 8, d_ == 1 / 4]
    ):
        with given(
            rho_ == d_, example=[m_ == 1, eps_ == -1, S_ == 3 / 8, d_ == 1 / 4, rho_ == 1 / 4]
        ):
            with given(
                S_ == 2 * m_ * rho_ + 2 * eps_ * rho_**2,
                example=[m_ == 1, eps_ == -1, S_ == 3 / 8, d_ == 1 / 4, rho_ == 1 / 4],
            ):
                return show(eps_ * d_**2 + m_ * d_ - S_ / 2 == 0)


@theorem
def the_strict_floor_needs_only_convergence():
    """If rho(t_k) -> L with L > d then rho(t_k) > d for all large k, with no rate. Scalar: given
    0 < (L - d)/2 and L - eps <= rho_k <= L + eps for eps <= (L - d)/2, show rho_k > d. So the
    strict clearance rows use only convergence (P3a (d), (e)), not H_avg."""
    L, dd, eta, rho_k = [unknown(n) for n in ("L", "d", "eta", "rho_k")]
    ok = False
    with given(
        L > dd,
        eta > 0,
        eta <= (L - dd) / 2,
        rho_k >= L - eta,
        rho_k <= L + eta,
        example=[L == 2, dd == 1, eta == 1 / 4, rho_k == 2],
    ):
        ok = show(rho_k > dd)
    return ok


@theorem
def the_apse_time_floor_controls_the_whole_tail():
    """Between two consecutive local minima of r there is no interior local minimum, so the minimum
    of r on the closed interval is at an end; the same holds from the last apse to infinity because
    the apse times are unbounded. Hence the floor of r is the limit of the apse floor rho(t_k).
    Scalar core: if rho_k >= d, rho_k1 >= d, m >= rho_k, m >= rho_k1 and r >= m then r >= d."""
    r, rho_k, rho_k1, dd, mm = [unknown(n) for n in ("r", "rho_k", "rho_k1", "d", "m")]
    ok = False
    with given(
        rho_k >= dd,
        rho_k1 >= dd,
        mm >= rho_k,
        mm >= rho_k1,
        r >= mm,
        example=[rho_k == 1, rho_k1 == 2, dd == 1, mm == 2, r == 3],
    ):
        ok = show(r >= dd)
    return ok


@theorem
def the_leading_drift_coefficient_is_minus_g():
    """<e'> = -(15/2) kappa e g n_x n_y with kappa = m3 a^(3/2) m^(-1/2) R^-3, and rho = a(1-e) with
    a constant on the average, so <rho'> = -a<e'> = G R^-3 with
    G = (15/2) m3 a^(5/2) m^(-1/2) e g n_x n_y, g = sqrt(1-e^2). At a = m = m3 = R = 1 and
    e = 3/5, g = 4/5 the coefficient is (15/2)(3/5)(4/5) n_x n_y = 18/5 n_x n_y."""
    e, g, nx, ny = Q(3, 5), Q(4, 5), Q(2, 3), Q(-1, 2)
    kappa = Q(1)  # m3 a^(3/2) m^(-1/2) R^-3 at a = m = m3 = R = 1
    e_dot = -Q(15, 2) * kappa * e * g * nx * ny
    rho_dot = -Q(1) * e_dot  # a = 1
    big_g = Q(15, 2) * e * g * nx * ny
    return must(rho_dot == big_g) and must(big_g == Q(18, 5) * nx * ny)


@theorem
def the_sign_of_the_floor_slope_is_the_sign_of_nx_ny():
    """G = (15/2) m3 a^(5/2) m^(-1/2) e g n_x n_y. For e_inf in (0,1) every factor except
    n_x n_y is positive, so sign G = sign(n_x n_y). Checked at the sample e = 3/5, g = 4/5:
    n_x n_y > 0 gives G > 0, n_x n_y < 0 gives G < 0."""
    pos = Q(15, 2) * Q(3, 5) * Q(4, 5) * Q(2, 3) * Q(1, 2)
    neg = Q(15, 2) * Q(3, 5) * Q(4, 5) * Q(2, 3) * Q(-1, 2)
    return must(pos > 0) and must(neg < 0) and must(pos == -neg)


@theorem
def the_tail_sign_is_minus_the_sign_of_the_leading_coefficient():
    """rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1)). Write x = R_k^(-3/2) > 0,
    B = |G| 2/(3 sqrt(2K)) > 0, and the error err with |err| <= eta x, eta < B. Then
    delta = -B x + err < 0 when G > 0, and delta = B x + err > 0 when G < 0, for every x.
    So the sign is -sign G, eventually constant."""
    x, B, eta, err = [unknown(n) for n in ("x", "B", "eta", "err")]
    ok_pos = False
    with given(x > 0, B > 0, eta < B, err <= eta * x, example=[x == 1, B == 2, eta == 1, err == 1]):
        ok_pos = show(-B * x + err < 0)
    ok_neg = False
    with given(
        x > 0, B > 0, eta < B, err >= -eta * x, example=[x == 1, B == 2, eta == 1, err == -1]
    ):
        ok_neg = show(B * x + err > 0)
    return ok_pos and ok_neg


@theorem
def the_floor_verdict_table_when_the_leading_coefficient_is_not_zero():
    """delta_k = (rho_inf - d) + tail_k with tail_k -> 0 of sign -sign G. For k large:
    rho_inf > d: delta_k > 0 (clear); rho_inf = d, G < 0: delta_k > 0 (graze, inf = d not attained);
    rho_inf = d, G > 0: delta_k < 0 (hit); rho_inf < d: delta_k < 0 (hit). The strict cases are
    the strict-clearance leaf; the equality cases are the sign rule above."""
    rho_inf, dd, tail, gap, eps = [unknown(n) for n in ("rho_inf", "d", "tail", "gap", "eps")]
    ok1 = False
    with given(gap > 0, eps > 0, eps < gap, tail >= -eps, example=[gap == 2, eps == 1, tail == -1]):
        ok1 = show(gap + tail > 0)
    ok2 = False
    with given(gap > 0, eps > 0, eps < gap, tail <= eps, example=[gap == 2, eps == 1, tail == 1]):
        ok2 = show(-gap + tail < 0)
    return ok1 and ok2


@theorem
def the_NOHIT_collapse_at_equality():
    """At rho_inf = d with G > 0 the apse floor dips below d for every large k: rho(t_k) < d. Under
    NOHIT (every gap > d) that is impossible, so NOHIT forces G <= 0 at equality. Scalar: rho_inf
    equal to d and tail < 0 give rho_inf + tail < d."""
    rho_inf, dd, tail = [unknown(n) for n in ("rho_inf", "d", "tail")]
    ok = False
    with given(rho_inf == dd, tail < 0, example=[rho_inf == 1, dd == 1, tail == -1]):
        ok = show(rho_inf + tail < dd)
    return ok


# ---------------------------------------------------------------- part B: the note-132 refutation


@theorem
def the_note_132_precision_is_finer_than_the_element_error():
    """The element error along the departure is O(R^(-3/2)) (P3a (d)); note 132 separates the record
    from algebraic tuples only at precision R^(-C) with C >= 3. Since -C <= -3 < -3/2, R^(-C) is
    smaller than R^(-3/2) for R > 1: being within R^(-3/2) of the limit is not being within R^(-C)
    of any algebraic tuple. Checked at R = 4: 4^-3 = 1/64 < 4^(-3/2) = 1/8."""
    return must(Q(-3) < Q(-3, 2)) and must(Q(1, 64) < Q(1, 8))


@theorem
def the_equality_fixes_the_limit_semi_major_axis():
    """Under H1 to H5 the Jacobi split gives eps_inf = E/M_in with M_in = m1 m2/m, m = m1 + m2,
    and a_inf = m/(2|eps_inf|). So a_inf = m1 m2/(2|E|): a fixed algebraic number for a rational
    start (E is a sum of three square roots of rationals)."""
    m1, m2, EE = [unknown(n, above=0) for n in ("m1", "m2", "EE")]
    mm = m1 + m2
    M_in = m1 * m2 / mm
    return show(mm / (2 * (EE / M_in)) == m1 * m2 / (2 * EE))


@theorem
def the_equality_fixes_the_limit_eccentricity():
    """Under rho_inf = d: e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2), algebraic of fixed height.
    And e_inf > 0 iff 2 d |E| < m1 m2; e_inf = 0 is the circular limit a_inf = d."""
    m1, m2, d, EE = [unknown(n, above=0) for n in ("m1", "m2", "d", "EE")]
    a_inf = m1 * m2 / (2 * EE)
    ok = False
    with given(2 * d * EE < m1 * m2, example=[m1 == 2, m2 == 2, d == 1, EE == 1]):
        ok = show(1 - d / a_inf > 0)
    return ok and show(1 - d / a_inf == 1 - 2 * d * EE / (m1 * m2))


@theorem
def the_note_132_gap_does_not_contradict_the_equality():
    """The equality constrains only the limits a_inf, e_inf (fixed algebraic constants), not the
    phase or the frame of the record X(R). Note 132's lower bound on the distance of X(R) from
    algebraic tuples is therefore compatible with the equality; it gives no exclusion. The needed
    premise (X(R) within R^(-C) of an algebraic tuple) is not implied by A1 to A4."""
    # exponent bookkeeping: the available closeness is R^(-3/2); the needed is R^(-C), C >= 3.
    return must(Q(-3, 2) > Q(-3)) and must(Q(-3, 2) > Q(-4))


# ---------------------------------------------------------------- part D/E: the arithmetic tests


n_, dq_, p_, q_, a2_, b2_ = [unknown(n, above=0) for n in ("n", "dq", "p", "q", "a2", "b2")]


@theorem
def a_nonzero_numerator_gives_a_floor():
    """F = S w - 2K with S = n/d, w = p/q, 2K = a2/b2 is N/(b2 d q), N = b2 n p - a2 d q.
    So F (b2 d q) = N exactly; if N is a nonzero integer, |F| >= 1/(b2 d q)."""
    return show(
        (n_ / dq_) * (p_ / q_) - a2_ / b2_ == (b2_ * n_ * p_ - a2_ * dq_ * q_) / (b2_ * dq_ * q_)
    )


@theorem
def the_floor_beats_the_work_bound_when_S_is_large_against_q():
    """The first-order test: |F| <= C/S^2 on the critical shot (Proposition W). The floor
    1/(b2 d q) beats C/S^2 once C b2 d q < S^2. With S >= k q and a2 C < k^2 this holds."""
    S, q, a2, C, k = [unknown(n, above=0) for n in ("S", "q", "a2", "C", "k")]
    with given(S >= k * q, a2 * C < k**2, example=[S == 3, q == 1, a2 == 1, C == 1, k == 3]):
        return show(a2 * C * q**2 < S**2)


@theorem
def the_F_zero_criterion_is_that_two_K_S_is_a_rational_square():
    """F = S w - 2K with w = u^2, u rational. F = 0 iff S u^2 = 2K iff (S u)^2 = 2K S, i.e. iff
    2K S is the square of the rational number S u. So the first-order test excludes exactly when
    2K S is not a rational square."""
    S, K, u = [unknown(n) for n in ("S", "K", "u")]
    ok1 = False
    with given(S > 0, S * u**2 == 2 * K, example=[S == 4, K == 2, u == 1]):
        ok1 = show((S * u) ** 2 == 2 * K * S)
    ok2 = False
    with given(S > 0, (S * u) ** 2 == 2 * K * S, example=[S == 4, K == 2, u == 1]):
        ok2 = show(S * u**2 == 2 * K)
    return ok1 and ok2


@theorem
def the_note_16_example_constant_27():
    """Masses 1, 3, 2: 2K = 12, C = (17/6)(60/13)^2. Then 12 C < 27^2, so 27 q <= S suffices
    for the first-order exclusion. 12 is not a rational square (3^2 < 12 < 4^2)."""
    C = Q(17, 6) * Q(60, 13) ** 2
    return must(12 * C < 27**2) and must(3**2 < 12 < 4**2)


@theorem
def a_square_double_total_gives_exact_zeros_of_F():
    """Masses (1/2, 1/2, 1): K = 2, 2K = 4 = 2^2. At S = 4 and speed squared w = 1:
    S w - 2K = 0 exactly, with S a perfect square and speed 1 rational. The first-order test
    cannot exclude these starts; the second-order term decides them."""
    K = Q(1, 2) + Q(1, 2) + 1
    return must(4 * 1 - 2 * K == 0)


@theorem
def the_F_zero_second_order_delta_is_order_S_minus_5_over_2():
    """Prop D: v*^2 = 2K/S - |b|^2/S^2 + c3 S^-3 + ... . At F = 0 the crossing speed obeys
    v^2 = 2K/S - |b|^2/S^2 exactly, so v*^2 - v^2 = c3 S^-3 and
    v* - v = (v*^2 - v^2)/(v* + v) = O(S^-3)/O(S^(-1/2)) = O(S^(-5/2)). So at F = 0 the verdict is
    decided by the sign of c3 = d_4, the O(S^-3) coefficient of v*^2; the first-order test is
    silent there. Exponent arithmetic: -3 + 1/2 = -5/2."""
    return must(Q(-3) + Q(1, 2) == Q(-5, 2)) and must(Q(-1, 2) == Q(-1) - Q(-1, 2))


# ---------------------------------------------------------------- named sorries (open / hand)


@theorem
def h_avg_the_periapse_remainder():
    """J2: the tail remainder of rho' from the apse time t_k is o(R_k^(-3/2)) (the source's own
    reading, at the apse times). Needed only at the knife edge rho_inf = d. Hand, not shown."""
    return sorry(
        "H_avg at the apse times: the tail remainder estimate of p3-limit-periapse-equality "
        "section 5; hand, not shown"
    )


@theorem
def h16_and_the_c1_joins():
    """J3: H16 (note 16, hand proof under review) and the joins J1 to J9 of
    p2-equality-is-stable-manifold. Gives the graph Delta = 0 = W^s_loc and v* C^1."""
    return sorry(
        "H16 and J1 to J9: the radial graph, the local stable set and the C^1 theorem; "
        "hand, needs review"
    )


@theorem
def z_q_rational_points_on_sigma():
    """The genuine open residual r48: whether the graph of v* meets the rational data at any
    crossing of any rational start. Neither existence nor non-existence is known."""
    return sorry("Z_Q: rational points of Sigma; open, no finite search settles either side")


@theorem
def global_later_preimages_gl():
    """r47 residual: whether some P^-k({Delta = 0}) (k >= 1) is non-empty, i.e. whether a returning
    crossing can later escape parabolically. The corrected C^1 statement does not use it."""
    return sorry("GL: nonemptiness of a later preimage of {Delta = 0}; open")


@theorem
def second_order_at_F_zero():
    """r49 residual: at 2K S a rational square, F = 0 and the first-order test is silent. Prop D
    fixes Delta = O(S^(-5/2)) there; the verdict needs the sign of the O(S^-3) coefficient c3 = d_4
    of v*^2 = 2K/S - |b|^2/S^2 + c3 S^-3, i.e. s1-l1's closed form
    d_4 = (K mu a^2/(2m))[1 - 6 |A|^2 - 3 (s.e)^2/(ma) + 15 (A.e)^2]. Not computed here."""
    return sorry("N2: the sign of c3 = d_4 (the O(S^-3) coefficient of v*^2) at F = 0; open")


@theorem
def later_crossings_have_no_height_bound():
    """r49 residual: at a crossing after the first, F is not a rational number of controlled
    height, so the floor argument of Theorem D does not run. Whether Delta = 0 occurs there is
    LATER, open."""
    return sorry("LATER: an effective height bound for F at the k-th crossing; open")
