"""Leaf c5-s2tail-B3: which conditions of next-launch admission need only the state at a turn or launch.

The scalar algebra behind the md of the same name. The md says what is shown by hand.

Units: G = 1. For the near pair (S1 conventions): q = x_b - x_a, u = q', r = |q|, kappa = m_a + m_b,
eps = |u|^2/2 - kappa/r (energy per unit reduced mass), h = |q x u|, J = q . u = r r'.

Joins by reading (no program checks them). The md lists them again, with the sources:
  1. B1 is c5-s2tail-B1-gap-bound-from-energy (proved there); its algebra is repeated here.
     B2 is c5-s2tail-B2-turn-margin-for-any-innermost-pair (proved-conditional there). B2 is used only
     for the STAY margin row and is not repeated here.
  2. The admission test is the one of s1-compact-launch-set-interval-validation.md, section 2.
     Its constants Delta_s, Delta_eps are used only as names.
  3. L = Lp + Lo and E = E_pair + K - Phi: standard, by hand.
  4. Pair calculus: q'' = -kappa q/r^3 + T, |q x u|^2 + (q . u)^2 = r^2 |u|^2 (Lagrange), and the tidal
     bound |T| <= 2 m_k r / z^3 (J1, J2 of the S1 launch leaf). |Q''| <= M/(R - rho0)^2 (B2, Step 4).
  5. The phase walk of section 6 of the md: an argument on the sign of J and the side of r against
     b_t. It is written out in the md and stands here as the named sorry `the_phase_walk_...`.
"""

from dataclasses import dataclass

from chemlean import *

# --- 1. B1: the smallest gap is at most rho0 at every time. ---

_gmin = unknown("smallest gap", above=0)
_Sig = unknown("Sigma equals m1 m2 plus m1 m3 plus m2 m3", above=0)
_W = unknown("W equals minus E", above=0)
_U = unknown("U comma the potential energy size")
_T = unknown("T comma the kinetic energy")
_rho0 = unknown("rho0 equals Sigma over W", above=0)


@theorem
def b1_the_smallest_gap_is_at_most_sigma_over_W():
    """E = T - U = -W gives U = W + T >= W. Every gap is >= gmin, so U <= Sigma / gmin.
    So W gmin <= U gmin <= Sigma. In the form gmin W <= Sigma, with rho0 W = Sigma."""
    with given(_U == _W + _T, _T >= 0, _U * _gmin <= _Sig, _rho0 * _W == _Sig):
        return show(_gmin * _W <= _rho0 * _W, using=[_T * _gmin >= 0])


# --- 2. At a launch the pair is the smallest-gap pair, with a wide margin. ---

_r12 = unknown("r12 comma the nearest gap", above=0)
_r13 = unknown("r13")
_R = unknown("R equals S comma the launch section")


@theorem
def the_pair_at_a_launch_is_decided_with_no_tie():
    """With r12 <= rho0 (B1) and S >= 16 rho0, the other gaps are >= S - rho0 >= 15 rho0 > r12.
    So the launch pair is decided from the launch state, and the tie of L4 cannot occur there."""
    with given(_r12 <= _rho0, _R >= 16 * _rho0, _r13 >= _R - _r12):
        return show(_r13 >= 15 * _rho0) and show(_r13 > _r12)


# --- 3. The pair binding at a launch: E_pair <= -(14/15) W. ---

_Phi = unknown("Phi comma the pull of the far body on the pair", above=0)
_c = unknown("c equals m_far m_a plus m_b", above=0)
_Sx = unknown("S", above=0)


@theorem
def at_a_launch_the_far_pull_is_at_most_a_fifteenth_of_W():
    """Phi <= c / (S - rho0), c <= Sigma, S - rho0 >= 15 rho0, rho0 W = Sigma. So 15 Phi <= W.
    With E_pair = -W + Phi - K <= -W + Phi, the pair has E_pair <= -(14/15) W (eps_bar < 0 for S large)."""
    with given(
        _Phi * (_Sx - _rho0) <= _c,
        _c <= _Sig,
        _Sx >= 16 * _rho0,
        _rho0 * _W == _Sig,
        _rho0 > 0,
        _W > 0,
    ):
        return show(15 * _Phi * _rho0 <= _Phi * (_Sx - _rho0), using=[_Phi * (_Sx - 16 * _rho0) >= 0]) and show(
            15 * _Phi * _rho0 <= _rho0 * _W, using=[_Phi * (_Sx - _rho0) <= _Sig]
        )


# --- 4. The axis condition d <= a, in terms of the pair margin u (as a turn-state reading). ---

_u = unknown("u equals E_pair minus E at the launch")
_d = unknown("d", above=0)
_mm = unknown("m_a m_b", above=0)
_n = unknown("n comma the reduced mass", above=0)
_Dl = unknown("Delta_eps comma the energy drift over the excursion", above=0)
_epsb = unknown("eps_bar equals eps0 plus Delta_eps")
_kap = unknown("kappa", above=0)


@theorem
def the_axis_condition_is_a_lower_bound_on_u():
    """Test 2: 2 |eps_bar| d <= kappa, with n kappa = m_a m_b and n eps_bar = E_pair + n Delta_eps,
    E_pair = -(W - u). It holds exactly when u >= W - m_a m_b/(2d) - n Delta_eps."""
    with given(
        _n * _kap == _mm,
        _n * _epsb == -(_W - _u) + _n * _Dl,
        2 * _d * (_W - _u) <= _mm + 2 * _d * _n * _Dl,
    ):
        return show(-2 * _d * _n * _epsb <= _n * _kap)


# --- 5. The pair identities: the radial square and the virial rate. ---

_r = unknown("r equals |q|", above=0)
_eps = unknown("eps comma pair energy per unit reduced mass")
_usq = unknown("|u|^2")
_hsq = unknown("h^2 equals |q x u|^2")
_J = unknown("J equals q dot u")
_Jd = unknown("J'")
_qq2 = unknown("q dot q''")
_qT = unknown("q dot T comma the tidal virial term")


@theorem
def the_radial_square_is_a_parabola_in_r():
    """Lagrange: h^2 + J^2 = r^2 |u|^2, and |u|^2 = 2 eps + 2 kappa / r. So J^2 = 2 eps r^2 + 2 kappa r - h^2
    =: P(r), exactly, with the osculating eps and h of the moment. J = 0 needs P(r) = 0."""
    with given(_hsq + _J**2 == _r**2 * _usq, _usq == 2 * _eps + 2 * _kap / _r):
        return show(_J**2 == 2 * _eps * _r**2 + 2 * _kap * _r - _hsq)


@theorem
def the_virial_rate_of_the_pair():
    """J' = |u|^2 + q . q'' and q . q'' = -kappa / r + q . T. So J' = 2 eps + kappa / r + q . T, exactly."""
    with given(_Jd == _usq + _qq2, _qq2 == -_kap / _r + _qT, _usq == 2 * _eps + 2 * _kap / _r):
        return show(_Jd == 2 * _eps + _kap / _r + _qT)


# --- 6. Axis from the floor: if a < (1 - theta/4) d then r^2 is concave and must reach 0. ---

_th = unknown("theta", above=0)
_kr = unknown("kappa over r", above=0)
_tau = unknown("tau comma a bound on |q dot T|", above=0)


@theorem
def below_the_axis_the_virial_rate_is_negative():
    """eps < 0, r >= d, and kappa < 2|eps| (1 - theta/4) d (the axis a = kappa/(2|eps|) is below
    (1 - theta/4) d). With q . T <= tau: J' <= eps theta / 2 + tau."""
    with given(
        _eps < 0,
        _r >= _d,
        _th <= 1,
        4 * _kap < -2 * _eps * (4 - _th) * _d,
        _qT <= _tau,
        _kr * _r == _kap,
        _kr > 0,
        _Jd == 2 * _eps + _kr + _qT,
    ):
        return show(_kr * _d <= _kap, using=[_kr * (_r - _d) >= 0]) and show(
            4 * _Jd * _d <= 4 * (_eps * _th / 2 + _tau) * _d, using=[_kr * _d <= _kap]
        )


_t = unknown("t")
_w = unknown("w equals r^2")
_wv = unknown("w'")
_wa = unknown("w''")
_w0 = unknown("w 0", above=0)
_v0 = unknown("w' 0")
_cc = unknown("c comma a bound minus w'' more equals c", above=0)
_motion_w = [(_t, 1), (_w, _wv), (_wv, _wa)]


@theorem
def a_concave_square_stays_under_its_parabola():
    """While w'' <= -c (here w = r^2, w'' = 2 J'): w' <= w'(0) - c t and w <= w(0) + w'(0) t - c t^2/2."""
    return lasts(
        _motion_w,
        always=[],
        never_falls=[_v0 - _cc * _t - _wv >= 0, _w0 + _v0 * _t - _cc * _t**2 / 2 - _w >= 0],
        throughout=[_wa <= -_cc],
    )


_X = unknown("X more equals |w' 0 |", above=0)
_Y = unknown("Y comma with Y^2 more equals w 0 c", above=0)
_Tax = unknown("T_ax equals 2 X plus Y over c", above=0)


@theorem
def the_parabola_is_negative_by_T_ax():
    """With T_ax = 2 (X + Y)/c, X >= |w'(0)|, Y^2 >= w(0) c: w(0) + w'(0) T_ax - c T_ax^2/2 < 0. So r^2 < 0,
    which is impossible: a floor r >= d on [0, T_ax] forces a >= (1 - theta/4) d."""
    with given(_X >= _v0, _Y**2 >= _w0 * _cc, _Tax * _cc == 2 * (_X + _Y)):
        return show(
            _w0 + _v0 * _Tax - _cc * _Tax**2 / 2 < 0,
            using=[_v0 * _Tax <= _X * _Tax, _cc * _Tax**2 / 2 == _Tax * (_X + _Y)],
        )


# --- 7. The parabola P: vertex at the axis a, concave, and J' < 0 beyond (1 + sigma) a. ---

_a = unknown("a equals kappa over 2 |eps| comma the osculating axis", above=0)
_b = unknown("b equals 1 plus sigma a")
_sg = unknown("sigma", above=0)
_rr = unknown("a radius r in d comma b")


def _P(x):
    return 2 * _eps * x**2 + 2 * _kap * x - _hsq


@theorem
def the_parabola_has_its_top_at_the_axis():
    """With kappa = -2 eps a: P(r) = P(a) + 2 eps (r - a)^2, and P(a) = kappa a - h^2."""
    with given(_kap == -2 * _eps * _a):
        return show(_P(_r) == _P(_a) + 2 * _eps * (_r - _a) ** 2) and show(_P(_a) == _kap * _a - _hsq)


@theorem
def on_d_to_b_the_parabola_is_above_its_chord():
    """eps < 0 and d <= r <= b: (b - d) P(r) >= (b - r) P(d) + (r - d) P(b). So P(r) >= min(P(d), P(b))."""
    with given(_eps < 0, _d <= _rr, _rr <= _b):
        return show(
            (_b - _d) * _P(_rr) >= (_b - _rr) * _P(_d) + (_rr - _d) * _P(_b),
            using=[(_rr - _d) * (_b - _rr) >= 0],
        )


@theorem
def a_little_past_the_axis_the_parabola_is_still_high():
    """With b = (1 + sigma) a and kappa = -2 eps a: P(b) = P(a) - kappa a sigma^2 >= P(d) - kappa a sigma^2."""
    with given(_kap == -2 * _eps * _a, _b == (1 + _sg) * _a, _eps < 0):
        return show(_P(_b) == _P(_a) - _kap * _a * _sg**2) and show(
            _P(_b) >= _P(_d) - _kap * _a * _sg**2, using=[_P(_a) >= _P(_d)]
        )


@theorem
def the_top_is_the_highest_point():
    """eps < 0, kappa = -2 eps a: P(a) >= P(x) for every x."""
    with given(_kap == -2 * _eps * _a, _eps < 0):
        return show(_P(_a) >= _P(_d), using=[_P(_d) == _P(_a) + 2 * _eps * (_d - _a) ** 2])


@theorem
def beyond_b_the_virial_rate_falls():
    """eps < 0, kappa = -2 eps a, 0 < sigma <= 1, r >= (1 + sigma) a: 2 eps + kappa / r <= eps sigma
    (shown times 1 + sigma > 0).
    So J' <= eps sigma + tau < 0 once tau < |eps| sigma."""
    with given(_kap == -2 * _eps * _a, _eps < 0, _sg <= 1, _r >= (1 + _sg) * _a, _kr * _r == _kap, _kr > 0):
        return show(_kr * (1 + _sg) * _a <= _kap, using=[_kr * (_r - (1 + _sg) * _a) >= 0]) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kap, _eps * _sg * (1 - _sg) <= 0],
        )


# --- 8. Closing the spin test at d_adm = (1 - theta) d from the deficit at d1 = (1 - theta/2) d. ---

_e0 = unknown("eps0 at the launch")
_d1 = unknown("d1 equals 1 minus theta over 2 d")
_dad = unknown("d_adm equals 1 minus theta d")


def _g0(x):
    return 2 * _kap * x + 2 * _e0 * x**2


@theorem
def the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1():
    """If the axis a0 = kappa/(2|eps0|) is >= (1 - theta/4) d, then g0(d1) - g0(d_adm) >= theta^2 d^2 |eps0|,
    where g0(x) = 2 kappa x + 2 eps0 x^2."""
    with given(
        _e0 < 0,
        _th <= 1,
        -2 * _e0 * (1 - _th / 4) * _d <= _kap,
        _d1 == (1 - _th / 2) * _d,
        _dad == (1 - _th) * _d,
    ):
        return show(
            _g0(_d1) - _g0(_dad) >= -_e0 * _th**2 * _d**2,
            using=[(_th * _d / 2) * (_kap + 2 * _e0 * (1 - _th / 4) * _d) >= 0],
        )


_Gt = unknown("G_theta comma the step", above=0)
_gam = unknown("gamma times comma the deficit allowed at d1", above=0)
_gbar = unknown("g d_adm comma with eps_bar")
_gd1 = unknown("g0 d1")
_gda = unknown("g0 d_adm")
_hs = unknown("h0^2")
_hD = unknown("h0 Delta_s", above=0)
_D2 = unknown("Delta_eps d_adm^2", above=0)


@theorem
def a_small_deficit_at_d1_passes_the_spin_test_at_d_adm():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G, gamma* = G/2, g(d_adm) = g0(d_adm) + 2 Delta_eps d_adm^2,
    2 Delta_eps d_adm^2 + 2 h0 Delta_s < G/2. Then h0^2 - 2 h0 Delta_s > g(d_adm), and so
    (h0 - Delta_s)^2 = h0^2 - 2 h0 Delta_s + Delta_s^2 > g(d_adm): test 3."""
    with given(
        _hs > _gd1 - _gam,
        _gd1 - _gda >= _Gt,
        2 * _gam == _Gt,
        _gbar == _gda + 2 * _D2,
        2 * _D2 + 2 * _hD < _Gt / 2,
        example=[
            _Gt == 4,
            _gam == 2,
            _gd1 == 10,
            _gda == 6,
            _hs == 9,
            _D2 == exact("1/4"),
            _hD == exact("1/4"),
            _gbar == exact("13/2"),
        ],
    ):
        return show(_hs - 2 * _hD > _gbar)


# --- 9. The spin slack is not a launch-state consequence: an exact state that fails it. ---

# Equal masses 1, G = 1. Pair at q = (1, 0) at rest relative to each other: h0 = 0, eps0 = -kappa / r = -2.
# Third body at distance S = 2000 on the line, all at rest: R = 2000, R' = 0 >= 0. (S = 100 would fail R >= S1: S1 is about 1365 here.) The pair falls in radially.
_ex_kappa = 2
_ex_r0 = 1
_ex_eps0 = -_ex_kappa / _ex_r0
_ex_S = 2000
_ex_U = 1 + 1 / (_ex_S - exact("1/2")) + 1 / (_ex_S + exact("1/2"))
_ex_W = _ex_U  # T = 0
_ex_rho0 = 3 / _ex_W
_ex_d = exact("1/4")
# S1 of the launch leaf: masses 1, K = 3, mu12 = 1/2, muf = 2/3, L = 0, Tbar = Sigma/d = 12.
_ex_rho = 2 * _ex_rho0
_ex_jm2 = (4 * exact("1/2") * _ex_rho**2 * 12) / exact("4/9")
_ex_S1 = max(8 * _ex_rho, 2 * (6 * 3 * _ex_rho + _ex_jm2) / 3)


@theorem
def a_radial_pair_meets_every_launch_row_but_the_spin_slack():
    """The state above: E < 0, gaps >= d = 1/4, r12 = 1 <= rho0, S = 2000 >= 16 rho0 and S >= S1, R' = 0 >= 0, the axis
    a = kappa/(2|eps0|) = 1/2 >= d. But h0^2 = 0 < g(d) = 2 kappa d + 2 eps0 d^2 = 3/4: test 3 fails, and the
    pair collides at time pi/4 (radial Kepler fall from rest at r = 1 with kappa = 2), before any turn."""
    a = _ex_kappa / (2 * (-_ex_eps0))
    g = 2 * _ex_kappa * _ex_d + 2 * _ex_eps0 * _ex_d**2
    return (
        _ex_W > 0
        and _ex_r0 <= _ex_rho0
        and _ex_S >= 16 * _ex_rho0
        and _ex_S >= _ex_S1
        and a >= _ex_d
        and g == exact("3/4")
        and 0 < g
    )


# --- 10. At a turn: the outer spin, and the existence of a turn. ---

_E = unknown("E")
_Ep = unknown("E_pair")
_K = unknown("K comma the outer kinetic energy")
_nu = unknown("nu comma the outer reduced mass", above=0)
_Lo2 = unknown("|Lo|^2")
_Rt = unknown("R at the turn", above=0)


@theorem
def at_a_turn_the_outer_spin_is_fixed_by_u_and_the_pull():
    """E = E_pair + K - Phi and u = E_pair - E give K = Phi - u. At a turn R' = 0, so
    |Lo|^2 = 2 nu R^2 K = 2 nu R^2 (Phi - u)."""
    with given(_E == _Ep + _K - _Phi, _u == _Ep - _E, _Lo2 == 2 * _nu * _Rt**2 * _K):
        return show(_Lo2 == 2 * _nu * _Rt**2 * (_Phi - _u))


_Kg = unknown("K equals m1 plus m2 plus m3", above=0)
_Rr = unknown("R")
_v = unknown("R'")
_acc = unknown("R''")
_v0r = unknown("R' at launch")
_Phi1 = unknown("R'^2 over 2 minus K over 2R at the launch")
_motion = [(_Rr, _v), (_v, _acc)]


@theorem
def going_out_the_half_energy_never_rises():
    """While R' >= 0 and R'' <= -K/(2R^2): R'^2/2 - K/(2R) never rises."""
    with given(_Rr > 0, _Sx > 0):
        return lasts(
            _motion,
            always=[],
            never_falls=[-(_v**2 / 2 - _Kg / (2 * _Rr)) >= -_Phi1],
            throughout=[_Rr >= _Sx, _v >= 0, _v * (_acc + _Kg / (2 * _Rr**2)) <= 0],
        )


_Rl = unknown("R at a later time on the same outward leg", above=0)
_vl = unknown("R' at that time")


@theorem
def a_slow_launch_cannot_go_beyond_the_escape_radius():
    """If v0^2 < K/S then K (1/S - 1/R) <= v0^2 on the outward leg: R stays below 1/(1/S - v0^2/K)."""
    with given(
        _Kg > 0,
        _Sx > 0,
        _Rl >= _Sx,
        _vl**2 / 2 - _Kg / (2 * _Rl) <= _v0r**2 / 2 - _Kg / (2 * _Sx),
        _vl**2 >= 0,
    ):
        return show(_Kg * (1 / _Sx - 1 / _Rl) <= _v0r**2)


# --- 11. The ledger of the conditions. ---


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
    Condition("R=S>=S1, R'>0", "LOCAL", "the launch state and the choice of S"),
    Condition("eps_bar<0", "B1", "E_pair <= -(14/15) W, and S large"),
    Condition("axis d<=a, strict Case II pair", "LOCAL", "data slack and S large"),
    Condition("axis d<=a, Case I pair", "FLOOR", "gaps >= d on [t_L, t_L + T_ax]"),
    Condition("axis d<=a, boundary 2Wd = m m", "FLOOR", "gaps >= d on [t_L, t_L + T_ax]"),
    Condition("spin slack (|s|-Ds)^2 > g(d)", "FLOOR", "gaps >= d on [t_L, t_L + T*]"),
    Condition("STAY: a turn exists", "LOCAL", "v0^2 < K/S; the grey band is node R"),
    Condition("STAY: margin u_n>=e at the turn", "B2", "u >= (2/21) c/R_n; uniform e is sup R < inf"),
    Condition("L2 slot j_0 (u at the launch >= margin)", "DROPPED", "not asked by S1; replaced by B2"),
    Condition("L2 slots j_ik, j_jk (far pair floors)", "DROPPED", "gaps >= 15 rho0 by B1"),
    Condition("floor on the compact phase before the launch", "FLOOR", "gaps >= d on the compact phase"),
)

KINDS = {"DATA", "LOCAL", "B1", "B2", "FLOOR", "DROPPED"}


@theorem
def every_condition_has_one_kind_and_the_only_history_is_the_gap_floor():
    """The table of the md, section 4. No row needs a switch-time quantity; the rows that need more than
    the state need one thing, the gap floor on one window: the compact phase and T* after the launch."""
    keys = [c.key for c in CONDITIONS]
    floor = [c for c in CONDITIONS if c.kind == "FLOOR"]
    return (
        len(set(keys)) == len(keys)
        and all(c.kind in KINDS for c in CONDITIONS)
        and len(floor) == 4
        and all(c.needs.startswith("gaps >= d on") for c in floor)
    )


# --- 12. What is not checked by this program. ---


@theorem
def the_phase_walk_reaches_the_floor_within_T_spin():
    """Hand argument, md section 6.4: with P_t(d1) >= gamma*/2 and a_t >= d1 on the window, J cannot vanish on
    [d1, b_t]; J falls at rate >= |eps| sigma / 2 beyond b_t; r crosses b_t only outward while J > 0 and
    only inward while J < 0. So r reaches d1 with r' < 0 within T_spin. Not modelled by the program."""
    return sorry(
        "hand: the four-phase walk of the pair radius (md 6.4): J has at most one zero, at r > b_t, from + to -;"
        " each phase has the explicit length bound of the md; the walk ends at r = d1 with r' < 0"
    )
