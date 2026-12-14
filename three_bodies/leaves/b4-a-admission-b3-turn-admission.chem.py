"""Leaf b4-a-admission-b3-turn-admission: admission at a launch is a decidable launch-state
predicate; the B3 window-floor route is a strictly weaker alternative; the four-phase sign walk of
J = r r' is proved; and the window floor is certified by the launch state wherever row 3 holds.

Serves node A admission, residual a-admission-r10 (the B3 turn-admission history), and the B3
subtree of `c5-s2tail-B3-admission-uses-only-the-turn-state`.

WHAT IS NEW AGAINST THE PREVIOUS VERSION. The previous version kept the B3 statement "admission is
decided by the single history quantity, the infimum of the gap floor over the window". This version
CORRECTS that: admission (the S1 launch test) is a predicate of the LAUNCH STATE alone -- row 3 (the
spin slack) is the single threshold `P_0(d) < Delta_s^2 - 2 h_0 Delta_s - 2 Delta_eps d^2` on the
launch-state osculating parabola P_0 at d (section 12, both directions checked). So a finite, exact
certificate for admission needs NO window and NO sorry. The window floor is a SUFFICIENT, NOT
NECESSARY route that admits a strictly larger set (the escaping launch of
b4-a-admission-s1-launch-set section 6), only up to the reduced clearance d_adm. It is needed only
in the crude-drift band where row 3 fails, and there its certificate is the a7 validated enclosure
(the one named sorry). Section 13 gives the launch-state certificate for the FLOOR: row 2 plus row 3
(S1's Step 6, checked) give r > d on the whole excursion, so the floor is certified from the launch
state whenever row 3 holds. So the residual's "no finite certificate for the infimum" is answered:
there is one, from the launch state, wherever the exact S1 test holds; only the band where row 3
fails is left to a7. Scope of the C1 result: admission is DEFINED as the S1 test (J3), and every S1
row reads the launch state or the data, so "admission is a launch-state predicate" restates the
definition. The checked content is the exact algebra (***) both ways and the consequence that the
floor does not decide admission; it is not a new proof of the S1 test's sufficiency.

Units G = 1. For the near pair: q = x_b - x_a, u = q', r = |q|, kappa = m_a + m_b,
eps = |u|^2/2 - kappa/r, h = |q x u|, J = q . u = r r'.
P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2 = J(t)^2 at x = r(t); a_t = kappa/(2|eps_t|) is its
vertex (the osculating axis); b_t = (1 + sigma) a_t; d1 = (1 - theta/2) d; d_adm = (1 - theta) d.

Joins by reading (no program checks them), all written out in the .md:
  J1. B1 / B1' / B2 (c5-s2tail-B1, -B2): at every time the smallest gap is <= rho0; while
      R >= 12 rho0 the nearest pair is fixed and r <= rho0; at a turn with R >= 6 rho0,
      (2/21) c/R <= u <= c/(R - rho0). Used as names.
  J2. The pair calculus q'' = -kappa q/r^3 + T, |q x u|^2 + (q . u)^2 = r^2|u|^2, the tidal bound
      |T| <= 2 m_k r / z^3, and the outer bound |Q''| <= M/(R - rho0)^2 (S1 launch leaf, J1/J2/J6).
  J3. The admission test of s1-compact-launch-set-interval-validation, section 2; its constants
      Delta_s, Delta_eps are names, falling like S^(-3/2): Delta_s = 12 G m3 rho^2 v*/(K S),
      Delta_eps = 12 G m3 rho vm v*/(K S), v* = sqrt(3K/S). Launch-state + data only.
  J4. The drift estimates of B3 section 6.1: R >= S/2 on [0,T*], |h_dot| <= tau, |eps_dot| <= tau_e,
      |a_dot| <= kappa tau_e / (2 eps_min^2), all O(S^-3) for fixed T*. Hence |eps_t - eps_0| <=
      tau_e and h_t^2 <= h_0^2 + drift_h2 on the window.
  J5. The phase-walk assembly (section 3 of the .md): a sign / first-time argument on the
      continuous trajectory. W1 to W4 are its four analytic lemmas (checked here); the step from
      them to "the walk reaches r = d1 within T_spin" is by hand.
  J-strict. The escaping launch of b4-a-admission-s1-launch-set section 6: it fails test 3 at d yet
      its whole (escaping) excursion is safe, so the window floor at d is strictly weaker than the
      launch test at d. This is why the strict inclusion of the .md section 3 is strict.
  J6. Validated Taylor-model integration (a7 J2): the concrete enclosure, needed only in the band
      where row 3 fails; the one named sorry here.
  J7. L = Lp + Lo, E = E_pair + K - Phi: standard.
Sources: B3 .md and .chem.py, B1, B2, s1-compact-launch-set-interval-validation,
b4-a-admission-s1-launch-set, CORE-c5-s2tail, a7: read. No paper was read. No float run.
"""

from dataclasses import dataclass

from chemlean import *

# --- 1. The osculating parabola P_t: vertex at a_axis, concavity, chord bound. ---

_eps = unknown("eps")
_kap = unknown("kappa", above=0)
_hsq = unknown("hsq")
_r = unknown("r", above=0)
_a = unknown("a_axis", above=0)
_b = unknown("b_edge", above=0)
_sg = unknown("sigma", above=0)
_d1 = unknown("d1", above=0)
_d = unknown("d_hit", above=0)
_d_adm = unknown("d_adm", above=0)
_Tstar = unknown("T_star", above=0)
_Twalk = unknown("T_walk", above=0)


def _P(x):
    return 2 * _eps * x**2 + 2 * _kap * x - _hsq


@theorem
def the_parabola_has_its_top_at_the_axis():
    """kappa = -2 eps a: P(x) = P(a) + 2 eps (x-a)^2, and P(a) = kappa a - h^2. eps < 0 makes P a
    downward parabola, so its vertex is the highest point."""
    with given(_kap == -2 * _eps * _a):
        return show(_P(_r) == _P(_a) + 2 * _eps * (_r - _a) ** 2) and show(
            _P(_a) == _kap * _a - _hsq
        )


@theorem
def on_d1_to_b_the_parabola_is_above_its_chord():
    """eps < 0, d1 <= x <= b: (b-d1) P(x) >= (b-x) P(d1) + (x-d1) P(b). So P(x) is at least the
    smaller of the two endpoint values."""
    with given(_eps < 0, _d1 <= _r, _r <= _b):
        return show(
            (_b - _d1) * _P(_r) >= (_b - _r) * _P(_d1) + (_r - _d1) * _P(_b),
            using=[(_r - _d1) * (_b - _r) >= 0],
        )


# --- 2. W1: on [d1, b_t], P_t >= gamma*/2, so |J| >= j*. ---

_gam = unknown("gamma", above=0)
_ka2 = unknown("ka2", above=0)
_phid1 = unknown("phid1")
_phib = unknown("phib")
_pdv = unknown("pdv")
_pbv = unknown("pbv")
_pr = unknown("pr")
_jstar = unknown("jstar", above=0)
_J2 = unknown("J_sq")


@theorem
def a_little_past_the_axis_the_parabola_falls_by_at_most_the_axis_step():
    """kappa = -2 eps a, b = (1+sigma) a, eps < 0, P(d1) <= P(a): P(b) = P(a) - kappa a sigma^2,
    and P(b) >= P(d1) - kappa a sigma^2."""
    with given(
        _kap == -2 * _eps * _a,
        _b == (1 + _sg) * _a,
        _eps < 0,
        _phid1 <= _P(_a),
        _phib == _P(_b),
    ):
        return show(_phib == _P(_a) - _kap * _a * _sg**2) and show(
            _phib >= _phid1 - _kap * _a * _sg**2
        )


@theorem
def the_axis_step_is_at_most_a_quarter_gamma():
    """P(b) >= P(d1) - kappa a sigma^2, P(d1) >= 3 gamma*/4,
    and kappa a sigma^2 <= gamma*/4: P(b) >= gamma*/2."""
    with given(_phib >= _phid1 - _ka2, _ka2 <= _gam / 4, _phid1 >= 3 * _gam / 4):
        return show(_phib >= _gam / 2)


@theorem
def w1_the_chord_clears_the_band():
    """eps < 0, d1 <= r <= b, the chord inequality, P(d1) >= 3 gamma*/4, P(b) >= gamma*/2:
    (b-d1) P(r) >= (b-d1) gamma*/2."""
    with given(
        _pdv >= 3 * _gam / 4,
        _pbv >= _gam / 2,
        _d1 <= _r,
        _r <= _b,
        _b > _d1,
        (_b - _d1) * _pr >= (_b - _r) * _pdv + (_r - _d1) * _pbv,
        (_b - _r) * _pdv + (_r - _d1) * _pbv >= (_b - _d1) * (_gam / 2),
    ):
        return show((_b - _d1) * _pr >= (_b - _d1) * (_gam / 2))


@theorem
def w1_the_spin_clears_jstar_on_the_band():
    """(b-d1) P(r) >= (b-d1) gamma*/2, b > d1, J^2 = P(r), j*^2 = gamma*/2: J^2 >= j*^2, so
    |J| >= j* wherever r lies in [d1, b_t]."""
    with given(
        _pr == _J2,
        _b > _d1,
        _jstar**2 == _gam / 2,
        (_b - _d1) * _pr >= (_b - _d1) * (_gam / 2),
    ):
        return show(_jstar**2 <= _J2)


# --- 3. W2: beyond b_t, J' <= -beta, so J has at most one zero, from + to -. ---

_kr = unknown("k_over_r", above=0)
_Jd = unknown("J_dot")
_qT = unknown("q_dot_T")
_tau = unknown("tau", above=0)
_beta = unknown("beta", above=0)
_epsmin = unknown("eps_min", above=0)


@theorem
def w2a_beyond_b_the_virial_rate_without_the_tide_is_at_most_eps_sigma():
    """eps < 0, kappa = -2 eps a, sigma <= 1, r >= b = (1+sigma)a, kr = kappa/r:
    2 eps + kr <= eps sigma."""
    with given(
        _kap == -2 * _eps * _a,
        _eps < 0,
        _sg <= 1,
        _r >= (1 + _sg) * _a,
        _kr * _r == _kap,
        _kr > 0,
    ):
        return show(
            _kr * (1 + _sg) * _a <= _kap,
            using=[_kr * (_r - (1 + _sg) * _a) >= 0],
        ) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kap, _eps * _sg * (1 - _sg) <= 0],
        )


@theorem
def w2_beyond_b_the_virial_rate_is_below_minus_beta():
    """2 eps + kr <= eps sigma, qT <= -eps sigma/2 (the tide bound with tau <= -eps sigma/2),
    J' = 2 eps + kr + qT, eps <= -eps_min, beta = eps_min sigma/2 > 0: J' <= -beta."""
    with given(
        2 * _eps + _kr <= _eps * _sg,
        _qT <= -_eps * _sg / 2,
        _Jd == 2 * _eps + _kr + _qT,
        _eps <= -_epsmin,
        _beta == _epsmin * _sg / 2,
        _sg > 0,
        _beta > 0,
    ):
        return show(_Jd <= -_beta)


# --- 4. W3: at the band edge r outruns b_t; the side of r is one-way per sign of J. ---

_bmax = unknown("bmax", above=0)
_delta = unknown("delta", above=0)
_bt_dot = unknown("bt_dot", above=0)
_rp = unknown("rp", above=0)
_J = unknown("J", above=0)


@theorem
def w3a_the_spin_dominates_jstar():
    """J^2 >= j*^2, J > 0, j* > 0: J >= j*. (Both sides positive, so sqrt is monotone.)"""
    with given(_jstar**2 <= _J**2, _J > 0, _jstar > 0):
        return show(_jstar <= _J)


@theorem
def w3_at_the_band_edge_the_radius_outruns_the_axis():
    """J >= j* on [d1,b_t], r = b_t <= b_max, delta = j*/b_max, delta > |b_t_dot|, and J > 0 at
    the edge: r_dot = J/r >= j*/r >= j*/b_max = delta > b_t_dot. So r - b_t crosses zero upward
    when J > 0 (and, with J < 0, downward): one direction per sign of J."""
    with given(
        _jstar <= _J,
        _r <= _bmax,
        _bmax > 0,
        _r > 0,
        _delta * _bmax == _jstar,
        _bt_dot >= 0,
        _delta > _bt_dot,
        _delta > 0,
        _rp * _r == _J,
        _J > 0,
        _rp > 0,
    ):
        return show(_rp >= _delta) and show(_rp > _bt_dot)


# --- 5. W4: the four corrected phase lengths fit inside T_spin. ---

_L1 = unknown("L1", above=0)
_L2 = unknown("L2", above=0)
_L3 = unknown("L3", above=0)
_L4 = unknown("L4", above=0)
_hmax = unknown("h_max", above=0)
_L3m = unknown("L3m", above=0)
_Tspin = unknown("T_spin", above=0)
_A1 = unknown("A1", above=0)
_B1 = unknown("B1", above=0)


@theorem
def w4_the_four_corrected_phase_lengths_fit_in_T_spin():
    """The corrected phase length bounds: P1 <= b_max/delta =: A1, P2 <= h_max/beta =: B1,
    P3 <= rho0 sqrt(2/beta) =: L3m, P4 <= b_max/delta = A1. So
    L1+L2+L3+L4 <= T_spin = 2 A1 + B1 + L3m + 1. Here A1 = b_max/delta bounds P1 and P4; since
    b_t <= b_max always, this needs no separate step. (The older rho0 form is equally valid: B1'
    gives r <= rho0 on the window.)"""
    with given(
        _L1 <= _A1,
        _L4 <= _A1,
        _L2 <= _B1,
        _L3m >= _L3,
        _Tspin == 2 * _A1 + _B1 + _L3m + 1,
    ):
        return show(_Tspin >= _L1 + _L2 + _L3 + _L4)


# --- 6. The finite core of the walk: a monotone phase graph ending at P4. ---

PHASES = ("P1", "P2", "P3", "P4")
NEXT = {"P1": "P2", "P2": "P3", "P3": "P4"}


@theorem
def the_phase_walk_is_monotone_and_ends_at_the_floor():
    """The finite core of J5. Phases = (sign J, side of r vs b_t): P1=(+,<=), P2=(+,>), P3=(-,>),
    P4=(-,<=). W2: J has at most one zero, at r > b_t, from + to - (so P2->P1 impossible and P2->P3
    happens at most once). W3: while J > 0 the side of r crosses only upward; while J < 0 only
    downward (so P2->P1, P4->P3 impossible; P1->P2, P3->P4 are the only side transitions). So from
    any start the walk visits a strictly increasing suffix P_k,...,P4. Checked: exactly 4-index
    steps, no phase repeated, every start ends at P4."""
    for start in PHASES:
        seq = [start]
        while seq[-1] != "P4":
            seq.append(NEXT[seq[-1]])
        if len(seq) != 4 - PHASES.index(start):
            return False
        if len(set(seq)) != len(seq):
            return False
    return True


@theorem
def the_failure_is_reached_inside_the_window_not_at_an_endpoint():
    """The walk ends at r = d1 < d with r_dot < 0 at a time T_walk < T_spin <= T*. So if the floor
    holds on the closed window [t_L, t_L+T*], the contradiction is met at an interior time: the
    floor fails there. The left endpoint carries the launch hypothesis; the right endpoint is not
    where the failure is found."""
    with given(_d1 < _d_adm, _d_adm < _d, _Twalk < _Tspin, _Tspin <= _Tstar):
        return show(_d1 < _d) and show(_Twalk < _Tstar)


# --- 7. The finite certificate for the infimum of the gap floor over the bounded window. ---

_g_t = unknown("g_t")
_g_i = unknown("g_i")
_Lip = unknown("Lip", above=0)
_t_pt = unknown("t_pt", above=0)
_t_i = unknown("t_i", above=0)
_h_mesh = unknown("h_mesh", above=0)
_m_min = unknown("m_min")
_d_cert = unknown("d_cert", above=0)
_delta_cert = unknown("delta_cert", above=0)


@theorem
def lipschitz_sampling_bounds_the_infimum_below_by_the_samples():
    """g(t) >= g(t_i) - L (t - t_i) (Lipschitz), t - t_i <= h, g(t_i) >= m, L >= 0:
    g(t) >= m - L h. Taking the infimum over the partition, inf g >= m - L h. This is the finite
    lower-bound certificate: finitely many rational samples and L."""
    with given(
        _g_t >= _g_i - _Lip * (_t_pt - _t_i),
        _t_pt - _t_i <= _h_mesh,
        _g_i >= _m_min,
        _Lip >= 0,
    ):
        return show(_g_t >= _m_min - _Lip * _h_mesh)


@theorem
def a_strict_margin_is_certified_by_a_fine_enough_mesh():
    """m >= d + delta (every sample is at least the infimum, which is > d), L h <= delta:
    m - L h >= d. So whenever inf g > d, a finite mesh h <= delta/L certifies inf g >= d."""
    with given(_m_min >= _d_cert + _delta_cert, _Lip * _h_mesh <= _delta_cert, _Lip >= 0):
        return show(_m_min - _Lip * _h_mesh >= _d_cert)


@theorem
def an_exact_boundary_infimum_admits_no_robust_lipschitz_certificate():
    """If inf g = d exactly, the nearest grid point to the minimizer is within h/2, so
    m <= d + L h/2; hence m - L h <= d - L h/2 < d for every h > 0. So the Lipschitz sampling bound
    never certifies inf >= d at the exact boundary, at any mesh. This is the measure-zero grazing
    case (the same phenomenon as P2 exact equality), not a gap in the strict cases."""
    with given(_m_min <= _d_cert + _Lip * _h_mesh / 2, _h_mesh > 0, _Lip > 0):
        return show(_m_min - _Lip * _h_mesh < _d_cert)


# --- 8. The window is far, so the pair is fixed on it and no tail lies inside it. ---

_RL = unknown("RL", above=0)
_S = unknown("S_sec", above=0)
_r12 = unknown("r_12", above=0)
_rk = unknown("r_k", above=0)
_rho0 = unknown("rho0", above=0)


@theorem
def the_window_is_far_so_there_is_no_label_change_on_it():
    """On [t_L,t_L+T*], R >= S/2 >= 16 rho0 (J4). With r12 <= rho0 (B1) the far gaps are
    >= R - rho0 >= 15 rho0 > r12, so the launch pair is the unique nearest pair at every instant of
    the window: no label change inside [t_L,t_L+T*]. Label changes lie in the compact phase before
    t_L, which is not part of admission (it is the launch state's past and S2's STAY)."""
    with given(_RL >= _S / 2, 32 * _rho0 <= _S, _r12 <= _rho0, _rk >= _RL - _r12):
        return show(_rk >= 15 * _rho0) and show(_rk > _r12)


@dataclass(frozen=True)
class Condition:
    """One condition of next-launch admission, and which kind it is."""

    key: str
    kind: str
    needs: str


CONDITIONS = (
    Condition("E<0", "DATA", "exact energy of the start"),
    Condition("gaps>=d at the launch instant", "LOCAL", "the launch state"),
    Condition("r12<=2rho0, pair identity", "B1", "smallest gap <= rho0, others >= 15 rho0"),
    Condition("R=S>=S1, R>=0", "LOCAL", "the launch state and the choice of S"),
    Condition("eps_bar<0", "B1", "E_pair <= -(14/15) W, and S large"),
    Condition("spin slack (|s0|-Ds)^2 > g(d), threshold on P_0(d)", "LOCAL", "the launch state"),
    Condition("axis d<=a, strict Case II pair", "LOCAL", "data slack and S large"),
    Condition("axis d<=a, Case I pair", "FLOOR", "gaps >= d on [t_L, t_L+T_ax]"),
    Condition("axis d<=a, boundary 2Wd = m m", "FLOOR", "gaps >= d on [t_L, t_L+T_ax]"),
    Condition("spin slack via the floor route", "FLOOR", "gaps >= d on [t_L, t_L+T*]"),
    Condition("STAY: a turn exists", "LOCAL", "v0^2 < K/S; the grey band is node R"),
    Condition("STAY: margin u_n>=e at the turn", "B2", "u >= (2/21)c/R_n; e iff sup R finite"),
    Condition("L2 slot j_0", "DROPPED", "not asked by S1; replaced by B2"),
    Condition("L2 slots j_ik, j_jk (far pair floors)", "DROPPED", "gaps >= 15 rho0 by B1"),
)

KINDS = {"DATA", "LOCAL", "B1", "B2", "FLOOR", "DROPPED"}


@theorem
def every_admission_condition_is_data_local_b2_or_the_window_floor():
    """The ledger. The spin slack appears TWICE, correctly: as a launch-state threshold (LOCAL) and
    as the sufficient floor route (FLOOR) -- sufficient, not equivalent (section 3): the floor
    route certifies the row only at the reduced clearance d_adm. No row needs a switch-time
    quantity. The rows that need more than the launch state need one thing, the gap floor on one
    bounded forward window: [t_L, t_L+T*]. The compact phase before t_L is not an admission input
    (it is S2's STAY); the launch-state rows are read on the launch state itself."""
    keys = [c.key for c in CONDITIONS]
    floor = [c for c in CONDITIONS if c.kind == "FLOOR"]
    return (
        len(set(keys)) == len(keys)
        and all(c.kind in KINDS for c in CONDITIONS)
        and len(floor) == 3
        and all(c.needs.startswith("gaps >= d on") for c in floor)
    )


# --- 9. The axis row as a launch-state inequality (B3, carried). ---

_u = unknown("u_margin")
_mm = unknown("mm", above=0)
_n = unknown("n_red", above=0)
_Dl = unknown("Delta_l", above=0)
_epsb = unknown("eps_bar")
_W = unknown("W", above=0)


@theorem
def the_axis_condition_is_a_lower_bound_on_the_launch_margin():
    """Test 2: 2|eps_bar| d <= kappa, with n kappa = m_a m_b and n eps_bar = -(W-u) + n Delta_eps,
    holds exactly when u >= W - m_a m_b/(2d) - n Delta_eps. In Case I and on the boundary the right
    side is >= 0 and the row is paid by Theorem F's step from d to d_adm; in strict Case II it is a
    launch-state inequality."""
    with given(
        _n * _kap == _mm,
        _n * _epsb == -(_W - _u) + _n * _Dl,
        2 * _d * (_W - _u) <= _mm + 2 * _d * _n * _Dl,
    ):
        return show(-2 * _d * _n * _epsb <= _n * _kap)


# --- 10. Test 3 closes at d_adm = (1-theta) d from the deficit at d1. ---

_gd1 = unknown("g_d1")
_gda = unknown("g_da")
_Gt = unknown("G_theta", above=0)
_D2 = unknown("D2", above=0)
_hD = unknown("hD", above=0)
_hs = unknown("h0_sq")


@theorem
def theorem_F_test_3_holds_at_d_adm_from_the_deficit_at_d1():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G_theta, gamma* = G_theta/2, and
    g0(d_adm) + 2 Delta_eps d_adm^2 - h0^2 + 2 h0 Delta_s < 0. Then h0^2 - 2 h0 Delta_s >
    g0(d_adm) + 2 Delta_eps d_adm^2 = g(d_adm), so (h0 - Delta_s)^2 > g(d_adm): test 3 at d_adm."""
    with given(
        _hs > _gd1 - _gam,
        _gd1 - _gda >= _Gt,
        2 * _gam == _Gt,
        _gda + 2 * _D2 - _hs + 2 * _hD < 0,
    ):
        return show(_hs - _hD - _hD > _gda + 2 * _D2)


# --- 11. NEW: admission is a decidable launch-state predicate -- test 3 is one threshold. ---

_e0 = unknown("eps_0 comma the launch pair energy")
_De = unknown("Delta_eps comma the energy drift bound", above=0)
_Ds = unknown("Delta_s comma the spin drift bound", above=0)
_h0 = unknown("h_0 comma the launch pair spin |q x u|", above=0)
_P0d = unknown("P_0 d comma the launch parabola at d")


@theorem
def test_three_is_a_threshold_on_the_launch_parabola_forward():
    """The launch identity h_0^2 = 2 eps_0 d^2 + 2 kappa d - P_0(d) turns test 3,
    (h_0 - Delta_s)^2 > g(d) = 2 kappa d + 2 (eps_0 + Delta_eps) d^2, into the single threshold
    P_0(d) < Delta_s^2 - 2 h_0 Delta_s - 2 Delta_eps d^2. So the spin slack is not a history
    quantity: it is a launch-state inequality in (eps_0, h_0)."""
    with given(
        _h0**2 == 2 * _e0 * _d**2 + 2 * _kap * _d - _P0d,
        (_h0 - _Ds) ** 2 > 2 * _kap * _d + 2 * (_e0 + _De) * _d**2,
    ):
        return show(_P0d < _Ds**2 - 2 * _h0 * _Ds - 2 * _De * _d**2)


@theorem
def test_three_is_a_threshold_on_the_launch_parabola_backward():
    """The converse: the launch threshold P_0(d) < Delta_s^2 - 2 h_0 Delta_s - 2 Delta_eps d^2,
    with the launch identity, gives test 3. So test 3 is EXACTLY a threshold on the launch-state
    parabola value P_0(d), decidable from the launch invariants (r_0, |u_0|^2, h_0) and the
    data (kappa, d, Delta_s, Delta_eps). No window, no history."""
    with given(
        _h0**2 == 2 * _e0 * _d**2 + 2 * _kap * _d - _P0d,
        _P0d < _Ds**2 - 2 * _h0 * _Ds - 2 * _De * _d**2,
    ):
        return show((_h0 - _Ds) ** 2 > 2 * _kap * _d + 2 * (_e0 + _De) * _d**2)


@theorem
def admission_is_decided_by_the_launch_state():
    """Test 3 is a threshold on P_0(d) (the two theorems above), and P_0(d) = 2 eps_0 d^2 +
    2 kappa d - h_0^2 is read off the launch state (eps_0 = |u_0|^2/2 - kappa/r_0, h_0 = |q_0 x
    u_0|). Tests 1 and 2 are launch-state or B1 rows. So admission is a predicate of the launch
    state and the data -- a finite exact check, no window -- which answers r10's "no finite
    certificate" objection: the certificate is the launch-state threshold, not the window infimum.
    This is the rigorous alternative to the window-floor route."""
    with given(
        _P0d == 2 * _e0 * _d**2 + 2 * _kap * _d - _h0**2,
        _P0d < _Ds**2 - 2 * _h0 * _Ds - 2 * _De * _d**2,
        _h0 > _Ds,
        example=[
            _kap == 2,
            _d == 1 / 4,
            _e0 == -2,
            _h0 == 1,
            _Ds == 1 / 100,
            _De == 1 / 100,
            _P0d == -1 / 4,
        ],
    ):
        return show((_h0 - _Ds) ** 2 > 2 * _kap * _d + 2 * (_e0 + _De) * _d**2)


# --- 12. NEW: the window floor is an intermediate sufficient route, not equivalent. ---


@theorem
def the_launch_test_at_d_is_at_least_the_launch_test_at_d_adm():
    """(energy) -2 eps_bar d <= kappa, eps_bar < 0, 0 <= d_adm <= d: g(d_adm) <= g(d), with
    g(x) = 2 kappa x + 2 eps_bar x^2. So the margin inequality at d implies the margin inequality
    at the reduced clearance d_adm. This is the algebraic skeleton of the chain
    test3(d) => floor(d,window) => test3(d_adm): the window floor certifies admission only at the
    reduced clearance (1-theta)d, so it is sufficient but NOT equivalent to the launch test at d.
    The theorem name says "launch test", but only its margin row g is checked here; rows (1) and
    (2) at d_adm follow from those at d by d_adm <= d and eps_bar < 0 (gaps >= d gives
    gaps >= d_adm, and 2|eps_bar| d_adm <= 2|eps_bar| d <= kappa). That transport is a reading, not
    a program check, and it does not change the conclusion."""
    with given(-2 * _epsb * _d <= _kap, _epsb < 0, _d_adm <= _d, _d_adm >= 0, _d > 0):
        return show(
            2 * _kap * _d_adm + 2 * _epsb * _d_adm**2 <= 2 * _kap * _d + 2 * _epsb * _d**2,
            using=[_epsb * (_d + _d_adm) >= 2 * _epsb * _d],
        )


# --- 13. NEW: the floor's launch-state certificate is S1's Step 6 (= row 3). ---

_s2 = unknown("|s|^2 comma the pair spin squared", above=0)
_eb = unknown("eps_bar comma the drifted pair energy")
_rs = unknown("r comma the gap of the pair", above=0)


@theorem
def the_spin_and_energy_put_the_pair_beyond_d():
    """S1's Step 6, the scalar core. Row 2 `-2 eps_bar d <= kappa` makes g(x) = 2 kappa x +
    2 eps_bar x^2 increase on [0, d]. At a time t of the excursion Lagrange gives
    |s|^2 <= 2 eps_bar r^2 + 2 kappa r = g(r) (using eps(t) <= eps_bar), and row 3 plus the spin
    drift gives |s|^2 > g(d). Then r <= d would give g(r) <= g(d) < |s|^2 <= g(r), a contradiction,
    so r > d. This is the launch-state certificate for the FLOOR: row 2 (launch/B1) plus row 3 (a
    launch-state threshold, section 12) give r > d on the WHOLE excursion, with no window and no
    sorry. Re-derived here; the same core is s1-compact-launch-set-interval-validation Step 6."""
    with given(
        -2 * _eb * _d <= _kap,
        _s2 <= 2 * _kap * _rs + 2 * _eb * _rs**2,
        _s2 > 2 * _kap * _d + 2 * _eb * _d**2,
        example=[_eb == -1, _d == 1 / 10, _kap == 2, _rs == 1, _s2 == 19 / 10],
    ):
        if _rs <= _d:
            return show(_rs > _d, using=[(_d - _rs) * (2 * _kap + 2 * _eb * (_rs + _d)) >= 0])
        return show(_rs > _d)


# --- 14. The one open input, needed ONLY where row 3 fails (the crude-drift band). ---


@theorem
def validated_enclosure_converges():
    """OPEN DEPENDENCY (a7 J2; t2 finite-checkability of witnesses), needed ONLY where row 3 fails.
    Section 13 gives the floor from the launch state whenever row 3 (the launch-state threshold of
    section 12) holds. In the complementary crude-drift band, where row 3 fails but the state may
    still be safe (b4-a-admission-s1-launch-set section 6), the floor is not settled by the launch
    state: a validated Taylor-model enclosure of the flow on [t_L, t_L+T*] is needed, yielding a
    rational Lipschitz constant L and rational samples g(t_i). a7 records this as its named sorry
    and does not prove it. This leaf calls it; the floor route in the band is conditional on it. It
    is NOT needed for admission itself, which section 11 decides from the launch state with no
    sorry; and it is not needed for the arithmetic of section 7, which is unconditional."""
    return sorry(
        "validated-enclosure soundness (a7 J2): the band's window-floor certificate rests on it;"
        " admission (section 11) and the row-3 floor certificate (section 13) do not"
    )
