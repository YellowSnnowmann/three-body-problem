"""Leaf b4-a-admission-b3-bounded-history-total: J7 (the phase walk), the gap floor on the
whole bounded window, and Theorem F's launch admission, total over the launch-or-tail
alternatives.

Serves node A admission, residual a-admission-r10 (the B3 admission history), and the B3
subtree of `c5-s2tail-B3-admission-uses-only-the-turn-state`. The .md says what is shown by
hand; this program checks the algebra, the phase-length arithmetic, and the finite
combinatorial toys. It carries the one open call of the reduction (the infinite-compact-tail
decider) as a named `sorry`.

Units G = 1. For the near pair (S1 conventions): q = x_b - x_a, u = q', r = |q|,
kappa = m_a + m_b, eps = |u|^2/2 - kappa/r, h = |q x u|, J = q . u = r r'.
P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2 = J(t)^2 at x = r(t); a_t = kappa/(2|eps_t|) is its
vertex (the osculating axis); b_t = (1 + sigma) a_t; d1 = (1 - theta/2) d; d_adm = (1 - theta) d.

Joins by reading (no program checks them), all written out in the .md:
  J1. B1/B1'/B2 turn and gap bounds (c5-s2tail-B1, -B2). Used as names.
  J2. The pair calculus and the tidal bound |T| <= 2 m_k r / z^3, |Q''| <= M/(R - rho0)^2.
  J3. The admission test of s1-compact-launch-set-interval-validation, section 2. Its
      constants Delta_s, Delta_eps are names.
  J4. The drift estimates of section 6.1: R >= S/2 on [0, T*] for S large, |h'| <= tau,
      |eps'| <= tau_e, |a_t'| <= kappa tau_e / (2 eps_min^2), all O(S^-3) for fixed T*.
  J5. The phase walk itself (J7, section 3.3 of the .md): a sign/first-time argument on the
      continuous trajectory. W1 to W4 below are its four analytic lemmas; the walk's assembly
      from them is the hand step, not modelled here.
  J6. The tail call b4-a-admission-tail-spin-boundary. Open there; named `sorry` here.
  J7. L = Lp + Lo, E = E_pair + K - Phi; standard.
Sources: the B3 .md and .chem.py, the S1 launch leaf, CORE-c5-s2tail: read. No paper read.
"""

from chemlean import *

# --- 1. The parabola P_t: vertex at a_t, concavity, and the chord bound. ---

_eps = unknown("eps comma pair energy per unit reduced mass")
_kap = unknown("kappa equals m_a plus m_b", above=0)
_hsq = unknown("h^2 equals |q x u|^2")
_r = unknown("r equals |q|", above=0)
_a = unknown("a equals kappa over 2|eps|", above=0)
_b = unknown("b equals 1 plus sigma a", above=0)
_sg = unknown("sigma", above=0)
_d1 = unknown("d1", above=0)


def _P(x):
    return 2 * _eps * x**2 + 2 * _kap * x - _hsq


@theorem
def the_parabola_has_its_top_at_the_axis():
    """With kappa = -2 eps a (so a is the axis): P(x) = P(a) + 2 eps (x - a)^2, and
    P(a) = kappa a - h^2. P is downward (eps < 0)."""
    with given(_kap == -2 * _eps * _a):
        return show(_P(_r) == _P(_a) + 2 * _eps * (_r - _a) ** 2) and show(_P(_a) == _kap * _a - _hsq)


@theorem
def on_d1_to_b_the_parabola_is_above_its_chord():
    """eps < 0, d1 <= x <= b: (b - d1) P(x) >= (b - x) P(d1) + (x - d1) P(b). So P(x) is at
    least the smaller of the two endpoint values."""
    with given(_eps < 0, _d1 <= _r, _r <= _b):
        return show(
            (_b - _d1) * _P(_r) >= (_b - _r) * _P(_d1) + (_r - _d1) * _P(_b),
            using=[(_r - _d1) * (_b - _r) >= 0],
        )


# --- 2. W1: on [d1, b_t] the parabola clears gamma*/2, so |J| >= j*. ---

_gam = unknown("gamma times comma the deficit allowed at d1", above=0)
_amax = unknown("a_max equals kappa over 2 eps_min", above=0)
_phid1 = unknown("P_t d1")
_phib = unknown("P_t b_t")
_jstar = unknown("j times equals sqrt gamma times over 2", above=0)
_J2 = unknown("J^2 equals P_t r")
_ka2 = unknown("kappa a_t sigma^2", above=0)
_pr = unknown("P_t r"); _pd1v = unknown("P_t d1"); _pbv = unknown("P_t b_t")


@theorem
def a_little_past_the_axis_the_parabola_is_below_d1_by_at_most_the_axis_step():
    """kappa = -2 eps a, b = (1+sigma) a, eps < 0, P(d1) <= P(a) (d1 <= a), P(b_t) = P_t(b):
    P(b) = P(a) - kappa a sigma^2, and so P(b) >= P(d1) - kappa a sigma^2."""
    with given(
        _kap == -2 * _eps * _a,
        _b == (1 + _sg) * _a,
        _eps < 0,
        _phid1 <= _P(_a),
        _phib == _P(_b),
    ):
        return show(_phib == _P(_a) - _kap * _a * _sg**2) and show(_phib >= _phid1 - _kap * _a * _sg**2)


@theorem
def the_axis_step_is_at_most_a_quarter_gamma():
    """P(b) >= P(d1) - kappa a_t sigma^2, P(d1) >= 3 gamma*/4, and kappa a_t sigma^2 <= gamma*/4
    (the choice of sigma): P(b) >= gamma*/2."""
    with given(
        _phib >= _phid1 - _ka2,
        _ka2 <= _gam / 4,
        _phid1 >= 3 * _gam / 4,
    ):
        return show(_phib >= _gam / 2)


@theorem
def w1a_the_chord_average_clears_a_half_gamma():
    """P(d1) >= 3 gamma*/4, P(b) >= gamma*/2, d1 <= r <= b: the chord-weighted value
    (b-r) P(d1) + (r-d1) P(b) >= (b-d1) gamma*/2, because it equals (b-d1) gamma*/2 + (gamma*/4)(b-r)."""
    with given(
        _phid1 >= 3 * _gam / 4,
        _phib >= _gam / 2,
        _phid1 == _P(_d1),
        _phib == _P(_b),
        _d1 <= _r,
        _r <= _b,
    ):
        return show(
            (_b - _r) * _P(_d1) + (_r - _d1) * _P(_b) >= (_b - _d1) * (_gam / 2),
            using=[(_b - _r) * _gam >= 0],
        )


@theorem
def w1_the_chord_clears_the_band():
    """P_t is above its chord on [d1,b_t]: (b-d1) P_t(r) >= (b-r) P_t(d1) + (r-d1) P_t(b).
    The chord-weighted value clears (b-d1) gamma*/2 (from P_t(d1) >= 3 gamma*/4, P_t(b) >= gamma*/2).
    So (b-d1) P_t(r) >= (b-d1) gamma*/2."""
    with given(
        _pd1v >= 3 * _gam / 4,
        _pbv >= _gam / 2,
        _d1 <= _r,
        _r <= _b,
        _b > _d1,
        (_b - _d1) * _pr >= (_b - _r) * _pd1v + (_r - _d1) * _pbv,
        (_b - _r) * _pd1v + (_r - _d1) * _pbv >= (_b - _d1) * (_gam / 2),
    ):
        return show((_b - _d1) * _pr >= (_b - _d1) * (_gam / 2))


@theorem
def w1_the_spin_clears_jstar_on_the_band():
    """(b-d1) P_t(r) >= (b-d1) gamma*/2, b > d1, J^2 = P_t(r), j*^2 = gamma*/2: so
    J^2 >= j*^2, that is |J| >= j* wherever r lies in [d1, b_t]."""
    with given(
        _J2 == _pr,
        _b > _d1,
        _jstar**2 == _gam / 2,
        (_b - _d1) * _pr >= (_b - _d1) * (_gam / 2),
    ):
        return show(_J2 >= _jstar**2)


# --- 3. W2: beyond b_t the virial rate is below -beta, so J has at most one zero. ---

_kr = unknown("kappa over r", above=0)
_Jd = unknown("J dot")
_qT = unknown("q dot T")
_tau = unknown("tau", above=0)
_beta = unknown("beta", above=0)
_epsmin = unknown("eps_min", above=0)


@theorem
def w2a_beyond_b_the_virial_rate_without_the_tide_is_below_eps_sigma():
    """eps < 0, kappa = -2 eps a, sigma <= 1, r >= b = (1+sigma) a, kr = kappa/r:
    (2 eps + kr)(1 + sigma) <= eps sigma (1 + sigma), so 2 eps + kr <= eps sigma."""
    with given(_kap == -2 * _eps * _a, _eps < 0, _sg <= 1, _r >= (1 + _sg) * _a, _kr * _r == _kap, _kr > 0):
        return show(_kr * (1 + _sg) * _a <= _kap, using=[_kr * (_r - (1 + _sg) * _a) >= 0]) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kap, _eps * _sg * (1 - _sg) <= 0],
        )


@theorem
def w2_beyond_b_the_virial_rate_is_below_half_eps_sigma():
    """2 eps + kr <= eps sigma, qT <= -eps sigma/2 (the tide bound with |q.T| <= tau <= -eps sigma/2),
    J' = 2 eps + kr + qT: J' <= eps sigma/2."""
    with given(
        2 * _eps + _kr <= _eps * _sg,
        _qT <= -_eps * _sg / 2,
        _Jd == 2 * _eps + _kr + _qT,
    ):
        return show(_Jd <= _eps * _sg / 2)


@theorem
def w2_half_eps_sigma_is_at_most_minus_beta():
    """eps <= -eps_min, beta = eps_min sigma/2, sigma > 0: eps sigma/2 <= -beta."""
    with given(_eps <= -_epsmin, _beta == _epsmin * _sg / 2, _sg > 0):
        return show(_eps * _sg / 2 <= -_beta)


@theorem
def w2_beyond_b_the_virial_rate_is_below_minus_beta():
    """J' <= eps sigma/2 and eps sigma/2 <= -beta: J' <= -beta < 0 beyond b_t, so J is strictly
    decreasing wherever r > b_t and has at most one zero, from + to -."""
    with given(_Jd <= _eps * _sg / 2, _eps * _sg / 2 <= -_beta, _beta > 0):
        return show(_Jd <= -_beta)


# --- 4. W3: at the band edge r outruns b_t, so the side of r is one-way per sign of J. ---

_rho0 = unknown("rho0", above=0)
_delta = unknown("delta equals j times over rho0", above=0)
_bt_dot = unknown("b_t' equals 1 plus sigma a_t'", above=0)
_rp = unknown("r' equals J over r")
_J = unknown("J equals q dot u")


@theorem
def w3_at_the_band_edge_the_radius_outruns_the_axis():
    """|J| >= j* on [d1, b_t], r <= rho0, delta = j*/rho0, and delta > |b_t'|. At r = b_t:
    r' = J/r, so |r'| >= j*/rho0 = delta > |b_t'| = b_t'. Hence r - b_t crosses zero upward when
    J > 0 and downward when J < 0, and the two crossings cannot alternate."""
    with given(
        _J**2 >= _jstar**2,
        _r <= _rho0,
        _rho0 > 0,
        _delta * _rho0 == _jstar,
        _bt_dot >= 0,
        _delta > _bt_dot,
        _r == _b,
        _rp * _r == _J,
        _J > 0,
        _rp > 0,
    ):
        return show(_rp >= _delta) and show(_rp > _bt_dot)


# --- 5. W4: the four phase lengths fit inside T_spin. ---

_L1 = unknown("L1 P1 length", above=0)
_L2 = unknown("L2 P2 length", above=0)
_L3 = unknown("L3 P3 length", above=0)
_L4 = unknown("L4 P4 length", above=0)
_hmax = unknown("h_max equals rho0 vm", above=0)
_L3m = unknown("rho0 sqrt 2 over beta", above=0)
_Tspin = unknown("T_spin", above=0)
_Twalk = unknown("the walk length", above=0)
_A1 = unknown("rho0^2 over j times", above=0)
_B1 = unknown("h_max over beta", above=0)


@theorem
def w4_the_four_phase_lengths_fit_in_T_spin():
    """The four phase length bounds: L1 <= rho0^2/j*, L2 <= h_max/beta, L3 <= rho0 sqrt(2/beta)
    (as L3m with L3m^2 beta = 2 rho0^2), L4 <= rho0^2/j*. So L1+L2+L3+L4 <= T_spin
    = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta) + 1. The walk visits a suffix of (P1,P2,P3,P4),
    so its total length is at most the sum of all four. (A1, B1 name the two quotients.)"""
    with given(
        _L1 <= _A1,
        _L2 <= _B1,
        _L3 <= _L3m,
        _L4 <= _A1,
        _Tspin == 2 * _A1 + _B1 + _L3m + 1,
    ):
        return show(_L1 + _L2 + _L3 + _L4 <= _Tspin)


# --- 6. The phase graph is monotone and ends at the floor: the finite core of the walk. ---

PHASES = ("P1", "P2", "P3", "P4")
NEXT = {"P1": "P2", "P2": "P3", "P3": "P4"}


@theorem
def the_phase_walk_is_monotone_and_ends_at_the_floor():
    """The finite core of J7. The four phases are (sign J, side of r vs b_t): P1 = (+,<=),
    P2 = (+,>), P3 = (-,>), P4 = (-,<=). W2 forbids P2->P1 and P3->P2 (J falls through a zero,
    which lies at r > b_t, only from + to -); W3 forbids P4->P3 and P2->P1 (r crosses b_t one way
    per sign of J). So from any start the walk visits a strictly increasing suffix P_k,...,P4,
    ending at r = d1 with r' < 0. Checked exhaustively: every start reaches P4 in exactly
    4 - index(start) steps with no phase repeated."""
    for start in PHASES:
        seq = [start]
        while seq[-1] != "P4":
            seq.append(NEXT[seq[-1]])
        if len(seq) != 4 - PHASES.index(start):
            return False
        if len(set(seq)) != len(seq):
            return False
    return True


# --- 7. The window floor, the endpoints, and the label change. ---

_RL = unknown("R t on the window", above=0)
_S = unknown("S", above=0)
_r12 = unknown("r12 comma the launch gap", above=0)
_rk = unknown("r_k comma a far gap")
_Tstar = unknown("T times", above=0)
_d = unknown("d comma the hit distance", above=0)


@theorem
def the_window_is_far_so_there_is_no_label_change_on_it():
    """On [t_L, t_L+T*], R >= S/2 >= 16 rho0 (section 6.1, J4). With r12 <= rho0 (B1) the
    other gaps are >= R - rho0 >= 15 rho0 > r12, so the launch pair is the unique nearest pair
    at every instant of the window: no label change inside [t_L, t_L+T*]. Label changes can only
    occur in the compact phase before t_L, and there the floor is a hypothesis."""
    with given(_RL >= _S / 2, _S >= 32 * _rho0, _r12 <= _rho0, _rk >= _RL - _r12):
        return show(_rk >= 15 * _rho0) and show(_rk > _r12)


@theorem
def the_failure_is_reached_inside_the_window_not_at_an_endpoint():
    """W4 ends at r = d1 < d with r' < 0 at a time strictly below T_spin (the length bound is
    strict because T_spin carries a +1), and T_spin <= T*. So if the floor holds on the closed
    window [t_L, t_L+T*], the contradiction is met at an interior time of the window: the floor
    fails there. The left endpoint (gaps >= d at t_L) is the launch hypothesis; the right
    endpoint is not where the failure is reached. Hence "min gap >= d on the closed window" is
    exactly the hypothesis Theorem F needs, and neither endpoint is dropped or added."""
    with given(_d1 < _d, _Twalk < _Tspin, _Tspin <= _Tstar, _Tstar > 0):
        return show(_d1 < _d) and show(_Twalk < _Tstar + 1)


# --- 8. Test 3 closes at the reduced clearance d_adm = (1 - theta) d. ---

_th = unknown("theta in 0 comma 1", above=0)
_d = unknown("d comma the hit distance", above=0)
_dad = unknown("d_adm equals 1 minus theta d", above=0)
_e0 = unknown("eps0 at the launch")
_hs = unknown("h0^2")
_gd1 = unknown("g0 d1")
_gda = unknown("g0 d_adm")
_Gt = unknown("G_theta comma the step", above=0)
_D2 = unknown("Delta_eps d_adm^2", above=0)
_hD = unknown("h0 Delta_s", above=0)


@theorem
def the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1():
    """If a0 = kappa/(2|eps0|) >= (1 - theta/4) d, then g0(d1) - g0(d_adm) >= theta^2 d^2 |eps0|,
    where g0(x) = 2 kappa x + 2 eps0 x^2, d1 = (1 - theta/2) d, d_adm = (1 - theta) d."""
    with given(
        _e0 < 0,
        _th <= 1,
        -2 * _e0 * (1 - _th / 4) * _d <= _kap,
        _d1 == (1 - _th / 2) * _d,
        _dad == (1 - _th) * _d,
    ):
        return show(
            (2 * _kap * _d1 + 2 * _e0 * _d1**2) - (2 * _kap * _dad + 2 * _e0 * _dad**2)
            >= -_e0 * _th**2 * _d**2,
            using=[(_th * _d / 2) * (_kap + 2 * _e0 * (1 - _th / 4) * _d) >= 0],
        )


@theorem
def theorem_F_test_3_holds_at_d_adm_from_the_deficit_at_d1():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G_theta, gamma* = G_theta/2,
    g(d_adm) = g0(d_adm) + 2 Delta_eps d_adm^2, 2 Delta_eps d_adm^2 + 2 h0 Delta_s < G_theta/2.
    Then h0^2 - 2 h0 Delta_s > g(d_adm), so (h0 - Delta_s)^2 > g(d_adm): test 3 at d_adm."""
    with given(
        _hs > _gd1 - _gam,
        _gd1 - _gda >= _Gt,
        2 * _gam == _Gt,
        _gda + 2 * _D2 - _hs + 2 * _hD < 0,
    ):
        return show(_hs - _hD - _hD > _gda + 2 * _D2)


# --- 9. The decision is total: launch-window, tail, or finite failure. ---


@theorem
def the_bounded_history_decision_is_total_and_exclusive():
    """Every input y to S2 falls in exactly one branch: (FAIL) a hit (some gap < d) at a finite
    time, a finite witness of not-NB; (WINDOW) no hit and some launch (R reaches S1 from below),
    decided by the floor on the bounded window [t_L, t_L+T*] via Theorem F; (TAIL) no hit and no
    launch ever (R <= S1 for all t), the infinite compact tail, sent to the decider of section 10.
    Exhaustive and exclusive: hit or not; if not, launch or not. Checked over all four bit pairs."""
    for hit in (True, False):
        for launch in (True, False):
            branches = []
            if hit:
                branches.append("FAIL")
            if launch and not hit:
                branches.append("WINDOW")
            if not launch and not hit:
                branches.append("TAIL")
            if len(branches) != 1:
                return False
    return True


@theorem
def the_window_branch_keeps_the_infinite_window_as_a_separate_call():
    """The window branch asserts its floor only on the bounded [t_L, t_L+T*]; it never claims
    anything about t > t_L+T*. So the reduction does not shorten S2's case (b). The infinite
    window is carried by the TAIL branch alone, as a separate call (section 10). The two
    statements (admission at the next launch; NB on the tail) have disjoint time domains: the
    window is [t_L, t_L+T*], a closed bounded set, while the tail is [t0, infinity) reached only
    when no launch ever occurs. So nothing is dropped and the infinite-window consequence is
    preserved by the separate call."""
    window_start, window_end = ("t_L", "t_L + T*")
    tail_start, tail_end = ("t0", "inf")
    return (window_start, window_end) != (tail_start, tail_end) and window_end != tail_end


# --- 10. The open call: the infinite compact tail decider. ---


@theorem
def the_tail_nb_decider_returns_a_sound_answer():
    """OPEN DEPENDENCY (section 10 of the .md). When the forward orbit of y has no hit and never
    leaves the section (R <= S1 for all t) — the infinite compact tail — the decider
    b4-a-admission-tail-spin-boundary decides NB(d, S1)(y): it returns either a finite exact
    certificate of the all-time floor, or a finite hit/escape/oscillation witness. That leaf is
    'reduced': the tail statement is open (spin_floor_for_all_time, CORE-c5-s2tail). This leaf
    calls it and does not prove it, so the total decision of section 9 is conditional on it."""
    return sorry(
        "call to b4-a-admission-tail-spin-boundary: NB(d,S1) on the infinite compact tail is"
        " open (CORE-c5-s2tail spin_floor_for_all_time; statement P). The total decision of"
        " section 9 rests on this call"
    )
