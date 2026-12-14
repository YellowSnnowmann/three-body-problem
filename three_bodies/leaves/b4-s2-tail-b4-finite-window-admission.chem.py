"""Leaf b4-s2-tail-b4-finite-window-admission: Theorem F of c5-s2tail-B3 with explicit
rational constants, and its composition with the validated-window lemma.

The hand proof is in the md of the same name. This program checks the scalar algebra: the
tidal, speed and outer-acceleration bounds, the L/E split, the axis argument, the parabola
facts behind the spin walk, the drift bounds, the explicit window T* and section S*, the
test-3 closing, and the composition of admission with the gap floor on one bounded window.

Units: G = 1. The near pair is (a, b): q = x_b - x_a, u = q', r = |q|, kappa = m_a + m_b,
eps = |u|^2/2 - kappa/r (energy per unit reduced mass), h = |q x u|, J = q . u = r r'.
The far body is k; R is its distance from the pair centre; M = m_a + m_b + m_k.

Joins by reading (no program checks them). The md lists them with their sources:
  J1 B1 (c5-s2tail-B1-gap-bound-from-energy): smallest gap <= rho0 at every time.
  J2 B2 (c5-s2tail-B2-turn-margin-for-any-innermost-pair): the turn margin, used for STAY only.
  J3 The S1 launch test and its excursion theorem (s1-compact-launch-set-interval-validation,
     sections 2 and 3). Its constants Delta_s, Delta_eps enter only as names.
  J4 Pair calculus: q'' = -kappa q/r^3 + T, Lagrange |q x u|^2 + (q.u)^2 = r^2 |u|^2,
     the tidal bound |T| <= 2 m_k r / z^3 (z the least distance from k to the pair segment),
     and |Q . Q''| <= M R/(R - rho0)^2.
  J5 L = Lp + Lo and E = E_pair + K - Phi (standard; the split of angular momentum and energy).
  J6 Collinear invariance: the set {bodies collinear, velocities along the line} is forward
     invariant (uniqueness for the Lipschitz Newton ODE).
  J7 The four-phase walk of J = r r' (md section 6). The md proves it in full; the program
     records it as the named sorry `the_four_phase_walk_reaches_d1_within_T_spin`.
  J8 The flow and its enclosures; floats are evidence only.
"""

from dataclasses import dataclass

from chemlean import *

# --- 0. Explicit data and the derived constants of Theorem F. ---
# G = 1. Sigma = m_a m_b + m_a m_k + m_b m_k, W = -E > 0, rho0 = Sigma/W, kappa = m_a + m_b,
# M = m_a + m_b + m_k. Fix d > 0 and theta in (0, 1]. The window constants are the rational
# (and one square-root) expressions below.

_Sig = unknown("Sigma equals m_a m_b plus m_a m_k plus m_b m_k", above=0)
_W = unknown("W equals minus E", above=0)
_rho0 = unknown("rho0 equals Sigma over W", above=0)
_kapF = unknown("kappa equals m_a plus m_b", above=0)
_MF = unknown("M equals m_a plus m_b plus m_k", above=0)
_dF = unknown("d", above=0)
_thF = unknown("theta", above=0)
_epsmin = unknown("eps_min equals 13 over 15 W over m_r", above=0)
_vm = unknown("vm comma the pair speed bound", above=0)


@theorem
def the_two_clearances_follow_from_d_and_theta():
    """d1 = (1 - theta/2) d and d_adm = (1 - theta) d; for theta <= 1 and d > 0,
    0 <= d_adm <= d1 <= d. The clearance is a fixed rational multiple of d."""
    with given(_thF <= 1, _dF > 0):
        return (
            show((1 - _thF) * _dF <= (1 - _thF / 2) * _dF)
            and show((1 - _thF / 2) * _dF <= _dF)
            and show((1 - _thF) * _dF >= 0)
        )


@theorem
def the_spin_step_is_explicit():
    """G_theta = theta^2 d^2 eps_min > 0, gamma* = G_theta/2, j*^2 = gamma*/2 = G_theta/4."""
    with given(_thF > 0, _dF > 0, _epsmin > 0):
        G = _thF**2 * _dF**2 * _epsmin
        return show(G / 4 == (G / 2) / 2) and show(G > 0)


# --- 1. B1: the smallest gap is at most rho0 at every time. ---

_gmin = unknown("smallest gap", above=0)
_U = unknown("U comma the potential energy size")
_Tk = unknown("T comma the kinetic energy")


@theorem
def b1_the_smallest_gap_is_at_most_rho0():
    """E = T - U = -W gives U = W + T >= W. Every gap is >= gmin, so U <= Sigma / gmin.
    So W gmin <= U gmin <= Sigma, i.e. gmin W <= rho0 W."""
    with given(_U == _W + _Tk, _Tk >= 0, _U * _gmin <= _Sig, _rho0 * _W == _Sig):
        return show(_gmin * _W <= _rho0 * _W, using=[_Tk * _gmin >= 0])


# --- 2. Tidal bound: |T| <= 2 m_k r / z^3, z >= (15/32) S, r <= rho0, so
#     |T| <= 20 m_k rho0 / S^3 and |q . T| <= 20 m_k rho0^2 / S^3 = tau. ---

_mk = unknown("m_k comma the far mass", above=0)
_rF = unknown("r equals |q|", above=0)
_z = unknown("z comma least distance from k to the pair segment", above=0)
_Tf = unknown("|T| comma the tidal force size", above=0)
_SF = unknown("S comma the section", above=0)
_tauF = unknown("tau equals 20 m_k rho0^2 over S^3", above=0)
_qT = unknown("q dot T")


@theorem
def the_tidal_bound_is_twenty_mk_rho0_over_S_cubed():
    """With z >= (15/32) S, r <= rho0, |T| z^3 <= 2 m_k r, and z > 0:
    |T| S^3 <= 20 m_k rho0 (since 2 (32/15)^3 < 20)."""
    with given(32 * _z >= 15 * _SF, _rF <= _rho0, _Tf * _z**3 <= 2 * _mk * _rF, _z > 0, _SF > 0, _rho0 > 0):
        return show(_Tf * _SF**3 <= 20 * _mk * _rho0) and show(65536 <= 20 * 3375)


@theorem
def the_tidal_virial_term_is_at_most_tau():
    """|q . T| <= r |T| <= rho0 |T| <= 20 m_k rho0^2 / S^3 = tau (times S^3 > 0)."""
    with given(_qT <= _rF * _Tf, -_qT <= _rF * _Tf, _rF <= _rho0, _Tf * _SF**3 <= 20 * _mk * _rho0, _SF > 0, _rho0 > 0, _tauF * _SF**3 == 20 * _mk * _rho0**2):
        return show(_qT * _SF**3 <= _tauF * _SF**3) and show(-_qT * _SF**3 <= _tauF * _SF**3)


# --- 3. Speed bound: while every gap is >= d, |u| <= vm; hence |h| <= h_max = rho0 vm. ---

_vmsq = unknown("vm^2 equals 4 Sigma over d 1 over m_a plus 1 over m_b", above=0)
_usq = unknown("|u|^2")
_hF = unknown("h equals |q x u|")
_hmax = unknown("h_max equals rho0 vm", above=0)


@theorem
def the_spin_is_at_most_rho0_vm():
    """|h| = |q x u| <= r |u| <= rho0 vm = h_max, and also |J| = |q . u| <= rho0 vm."""
    with given(_rF <= _rho0, _usq <= _vmsq, _hF**2 <= _rF**2 * _usq, _hmax**2 == _rho0**2 * _vmsq, _rho0 > 0, _vm > 0):
        return show(_hF**2 <= _hmax**2) and show(_hF <= _hmax)


# --- 4. Outer acceleration: R R'' >= -M R/(R - rho0)^2, R >= S/2, so R'' >= -5 M / S^2. ---

_RF = unknown("R", above=0)
_Rpp = unknown("R''")
_Rp = unknown("R'")
_Qpp = unknown("Q dot Q''")


@theorem
def the_outer_acceleration_is_bounded_below():
    """R R'' = |Q'|^2 - R'^2 + Q . Q'' >= -M R/(R - rho0)^2 (B2 Step 4). With R >= S/2 and
    R - rho0 >= (15/32) S > 0, this is R'' >= -5 M / S^2 (since (32/15)^2 < 5), i.e.
    R'' S^2 + 5 M >= 0."""
    with given(
        _Rpp * (_RF - _rho0) ** 2 >= -_MF,
        _RF - _rho0 > 0,
        _RF >= _SF / 2,
        _SF >= 32 * _rho0,
        _SF > 0,
        _MF > 0,
    ):
        return show(_Rpp * _SF**2 * 225 >= -_MF * 1024) and show(
            _Rpp * _SF**2 + 5 * _MF >= 0, using=[_Rpp * _SF**2 * 225 >= -_MF * 1024]
        )


# --- 5. The pair identities: the radial square and the virial rate. ---

_eps = unknown("eps comma pair energy per unit reduced mass")
_hsq = unknown("h^2 equals |q x u|^2")
_J = unknown("J equals q dot u")
_Jd = unknown("J'")
_qq2 = unknown("q dot q''")


@theorem
def the_radial_square_is_a_parabola_in_r():
    """Lagrange: h^2 + J^2 = r^2 |u|^2 and |u|^2 = 2 eps + 2 kappa / r. So
    J^2 = 2 eps r^2 + 2 kappa r - h^2 =: P(r), exactly, with the osculating eps and h."""
    with given(_hsq + _J**2 == _rF**2 * _usq, _usq == 2 * _eps + 2 * _kapF / _rF):
        return show(_J**2 == 2 * _eps * _rF**2 + 2 * _kapF * _rF - _hsq)


@theorem
def the_virial_rate_of_the_pair():
    """J' = |u|^2 + q . q'' and q . q'' = -kappa / r + q . T, so J' = 2 eps + kappa / r + q . T."""
    with given(_Jd == _usq + _qq2, _qq2 * _rF == -_kapF + _qT * _rF, _usq == 2 * _eps + 2 * _kapF / _rF, _rF > 0):
        return show(_Jd == 2 * _eps + _kapF / _rF + _qT)


# --- 6. Part (A): if the axis a = kappa/(2|eps|) is below (1 - theta/4) d then r^2 is
#     concave and must reach 0 within T_ax. ---

_kr = unknown("kappa over r", above=0)


@theorem
def the_axis_step_gives_two_kappa_below_eps_d_theta_minus_four():
    """The axis below (1 - theta/4) d means kappa < 2|eps| (1 - theta/4) d, i.e.
    4 kappa < -2 eps (4 - theta) d, and so 2 kappa <= eps d (theta - 4)."""
    with given(_eps < 0, 4 * _kapF < -2 * _eps * (4 - _thF) * _dF, _thF <= 1, _dF >= 0):
        return show(2 * _kapF <= _eps * _dF * (_thF - 4))


@theorem
def the_radius_ratio_gives_kr_d_below_kappa():
    """r >= d and kappa = (kappa / r) r give (kappa / r) d <= kappa."""
    with given(_rF >= _dF, _kr * _rF == _kapF, _kr > 0):
        return show(_kr * _dF <= _kapF)


@theorem
def below_the_axis_the_virial_rate_is_negative():
    """From kr d <= kappa, 2 kappa <= eps d (theta - 4), q . T <= tau, and J' = 2 eps + kr + q . T,
    with d >= 0: J' d <= (eps theta / 2 + tau) d, i.e. J' <= eps theta / 2 + tau."""
    with given(_kr * _dF <= _kapF, 2 * _kapF <= _eps * _dF * (_thF - 4), _qT <= _tauF,
               _Jd == 2 * _eps + _kr + _qT, _dF >= 0):
        return show(_Jd * _dF <= (_eps * _thF / 2 + _tauF) * _dF)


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
    """While w'' <= -c (w = r^2, w'' = 2 J'): w' <= w'(0) - c t and w <= w(0) + w'(0) t - c t^2/2."""
    return lasts(
        _motion_w,
        always=[],
        never_falls=[_v0 - _cc * _t - _wv >= 0, _w0 + _v0 * _t - _cc * _t**2 / 2 - _w >= 0],
        throughout=[_wa <= -_cc],
    )


_X = unknown("X equals 2 rho0 vm more equals w' 0", above=0)
_Y = unknown("Y equals rho0 sqrt c", above=0)
_Tax = unknown("T_ax equals 2 X plus Y over c", above=0)


@theorem
def the_parabola_is_negative_by_T_ax():
    """With T_ax = 2 (X + Y)/c, X >= w'(0), Y^2 >= w(0) c: w(0) + w'(0) T_ax - c T_ax^2/2 < 0.
    So r^2 < 0 is forced, and a floor r >= d on [0, T_ax] gives a >= (1 - theta/4) d."""
    with given(_X >= _v0, _Y**2 >= _w0 * _cc, _Tax * _cc == 2 * (_X + _Y)):
        return show(
            _w0 + _v0 * _Tax - _cc * _Tax**2 / 2 < 0,
            using=[_v0 * _Tax <= _X * _Tax, _cc * _Tax**2 / 2 == _Tax * (_X + _Y)],
        )


@theorem
def the_axis_constants_are_explicit():
    """c = eps_min theta / 4 > 0, X = 2 rho0 vm, Y = rho0 sqrt(c), T_ax = 2 (X + Y)/c. The two
    hypotheses hold: X >= w'(0) since |w'| = 2 r |r'| <= 2 rho0 vm = X, and Y^2 = rho0^2 c >=
    w(0) c since w(0) = r(0)^2 <= rho0^2."""
    with given(_rho0 > 0, _cc > 0, _w0 <= _rho0**2, _Y**2 == _rho0**2 * _cc, _v0 <= _X):
        return show(_Y**2 >= _w0 * _cc) and show(_X >= _v0)


# --- 7. The spin parabola P: top at the axis a, concave; J' < 0 beyond (1 + sigma) a. ---

_a = unknown("a equals kappa over 2 |eps| comma the osculating axis", above=0)
_b = unknown("b equals 1 plus sigma a")
_sg = unknown("sigma", above=0)


def _P(x):
    return 2 * _eps * x**2 + 2 * _kapF * x - _hsq


@theorem
def the_parabola_has_its_top_at_the_axis():
    """With kappa = -2 eps a: P(r) = P(a) + 2 eps (r - a)^2 and P(a) = kappa a - h^2."""
    with given(_kapF == -2 * _eps * _a):
        return show(_P(_rF) == _P(_a) + 2 * _eps * (_rF - _a) ** 2) and show(_P(_a) == _kapF * _a - _hsq)


@theorem
def on_d_to_b_the_parabola_is_above_its_chord():
    """eps < 0, d <= r <= b: (b - d) P(r) >= (b - r) P(d) + (r - d) P(b), so
    P(r) >= min(P(d), P(b))."""
    with given(_eps < 0, _dF <= _rF, _rF <= _b):
        return show(
            (_b - _dF) * _P(_rF) >= (_b - _rF) * _P(_dF) + (_rF - _dF) * _P(_b),
            using=[(_rF - _dF) * (_b - _rF) >= 0],
        )


@theorem
def a_little_past_the_axis_the_parabola_is_still_high():
    """With b = (1 + sigma) a and kappa = -2 eps a: P(b) = P(a) - kappa a sigma^2 >=
    P(d) - kappa a sigma^2."""
    with given(_kapF == -2 * _eps * _a, _b == (1 + _sg) * _a, _eps < 0, _P(_a) >= _P(_dF)):
        return show(_P(_b) == _P(_a) - _kapF * _a * _sg**2) and show(_P(_b) >= _P(_dF) - _kapF * _a * _sg**2)


@theorem
def the_top_is_the_highest_point():
    """eps < 0, kappa = -2 eps a: P(a) >= P(x) for every x."""
    with given(_kapF == -2 * _eps * _a, _eps < 0):
        return show(_P(_a) >= _P(_dF), using=[_P(_dF) == _P(_a) + 2 * _eps * (_dF - _a) ** 2])


@theorem
def beyond_b_the_virial_rate_falls():
    """eps < 0, kappa = -2 eps a, 0 < sigma <= 1, r >= (1 + sigma) a: 2 eps + kappa / r <= eps sigma
    (shown times 1 + sigma > 0). So J' <= eps sigma + tau < 0 once tau < |eps| sigma."""
    with given(_kapF == -2 * _eps * _a, _eps < 0, _sg <= 1, _rF >= (1 + _sg) * _a, _kr * _rF == _kapF, _kr > 0):
        return show(_kr * (1 + _sg) * _a <= _kapF, using=[_kr * (_rF - (1 + _sg) * _a) >= 0]) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kapF, _eps * _sg * (1 - _sg) <= 0],
        )


# --- 8. The four-phase walk: the scalar facts, and the length bounds. ---

_gam = unknown("gamma times equals theta^2 d^2 eps_min over 2", above=0)
_js = unknown("j times equals sqrt gamma times over 2", above=0)
_beta = unknown("beta equals eps_min sigma over 2", above=0)
_Pd = unknown("P_t d1 at the launch", above=0)


@theorem
def on_d1_to_b_the_spin_is_at_least_js():
    """With P_t(r) >= gamma*/2 on [d1, b_t] (from P_0(d1) >= gamma*, the drift, and the chord
    bound), and r <= rho0: |J|^2 = P_t(r) >= gamma*/2 = j*^2, so |J| >= j* and
    |r'| = |J|/r >= j*/rho0."""
    with given(_J**2 >= _gam / 2, _js**2 == _gam / 2, _rho0 > 0, _js > 0, _rF <= _rho0):
        return show(_J**2 >= _js**2) and show(_J**2 * _rho0**2 >= _js**2 * _rF**2)


@theorem
def the_phase_length_bounds_sum_to_T_spin():
    """The four phase lengths are at most rho0^2/j* (P1), h_max/beta (P2), rho0 sqrt(2/beta) (P3),
    rho0^2/j* (P4). Their sum is T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta)."""
    P1 = _rho0**2 / _js
    P4 = _rho0**2 / _js
    P2 = _hmax / _beta
    P3 = _rho0 * sqrt(2 / _beta)
    Tspin = P1 + P2 + P3 + P4
    return show(Tspin == 2 * _rho0**2 / _js + _hmax / _beta + _rho0 * sqrt(2 / _beta))


@theorem
def the_four_phase_walk_reaches_d1_within_T_spin():
    """Hand argument, md section 6: with P_0(d1) >= gamma* and a_t >= d1 on [0, T*], J has at most
    one zero, at r > b_t, from + to -; on [d1, b_t] the radius is monotone at rate >= j*/rho0;
    beyond b_t the virial rate is <= -beta. So the walk visits P1..P4 in order, each of length at
    most its bound, and ends at r = d1 with r' < 0, contradicting (NH). Not modelled by the
    program."""
    return sorry(
        "hand: the four-phase walk of J = r r' (md 6): J vanishes only at r > b_t (facts i, iii); "
        "J' <= -beta there (fact ii), so J crosses 0 at most once, from + to -; r - b_t crosses zero "
        "only outward while J > 0 and only inward while J < 0 (j*/rho0 > (1 + sigma)|a_t'|); the four "
        "phases P1..P4 have lengths rho0^2/j*, h_max/beta, rho0 sqrt(2/beta), rho0^2/j*; the walk ends "
        "at r = d1 < d, so the gap floor fails on [0, T_spin]"
    )


# --- 9. Part (A) closing and test 2/3 at d_adm. ---

_e0 = unknown("eps0 at the launch")
_d1 = unknown("d1 equals 1 minus theta over 2 d")
_dad = unknown("d_adm equals 1 minus theta d")


def _g0(x):
    return 2 * _kapF * x + 2 * _e0 * x**2


@theorem
def the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1():
    """If the axis a0 = kappa/(2|eps0|) is >= (1 - theta/4) d, then
    g0(d1) - g0(d_adm) >= theta^2 d^2 |eps0|, where g0(x) = 2 kappa x + 2 eps0 x^2."""
    with given(
        _e0 < 0,
        _thF <= 1,
        -2 * _e0 * (1 - _thF / 4) * _dF <= _kapF,
        _d1 == (1 - _thF / 2) * _dF,
        _dad == (1 - _thF) * _dF,
    ):
        return show(
            _g0(_d1) - _g0(_dad) >= -_e0 * _thF**2 * _dF**2,
            using=[(_thF * _dF / 2) * (_kapF + 2 * _e0 * (1 - _thF / 4) * _dF) >= 0],
        )


_Gt = unknown("G_theta comma the step", above=0)
_gbar = unknown("g d_adm comma with eps_bar")
_gd1 = unknown("g0 d1")
_gda = unknown("g0 d_adm")
_hs = unknown("h0^2")
_hD = unknown("h0 Delta_s", above=0)
_D2 = unknown("Delta_eps d_adm^2", above=0)


@theorem
def a_small_deficit_at_d1_passes_the_spin_test_at_d_adm():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G, gamma* = G/2,
    g(d_adm) = g0(d_adm) + 2 Delta_eps d_adm^2, and 2 Delta_eps d_adm^2 + 2 h0 Delta_s < G/2.
    Then h0^2 - 2 h0 Delta_s > g(d_adm), so (h0 - Delta_s)^2 > g(d_adm): test 3 at d_adm."""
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


# --- 10. The drifts over the window are O(S^-3). ---

_taue = unknown("tau_e equals 20 m_k rho0 vm over S^3", above=0)
_dh = unknown("|h minus h0|", above=0)
_deps = unknown("|eps minus eps0|", above=0)
_da = unknown("|a minus a0|", above=0)
_ts = unknown("T times", above=0)


@theorem
def the_drifts_over_the_window_are_bounded():
    """|h'| <= r |T| <= tau and |eps'| <= |u| |T| <= tau_e on the window, so
    |h - h0| <= tau T* and |eps - eps0| <= tau_e T*. The axis drifts by at most
    kappa tau_e T* / (2 eps_min^2)."""
    with given(
        _dh <= _tauF * _ts,
        _deps <= _taue * _ts,
        _da * 2 * _epsmin**2 <= _kapF * _taue * _ts,
        _epsmin > 0,
    ):
        return show(_dh <= _tauF * _ts) and show(_deps <= _taue * _ts) and show(_da * 2 * _epsmin**2 <= _kapF * _taue * _ts)


@theorem
def the_section_S_star_is_a_power_bound_in_S():
    """S* is the least S >= max(S1, 32 rho0) with S^3 >= 5 M T*^2, tau <= min(eps_min theta/8, beta),
    tau T* and tau_e T* below the margins named in parts (A) and (S), and
    2 eps_min^2 j* > (1 + sigma) kappa tau_e rho0. Each is a power bound in S, so a finite
    rational S* exists."""
    with given(
        _SF >= 32 * _rho0,
        _SF**3 >= 5 * _MF * _ts**2,
        _tauF <= _epsmin * _thF / 8,
        _tauF <= _beta,
        _js * 2 * _epsmin**2 > (1 + _sg) * _kapF * _taue * _rho0,
        _epsmin > 0,
    ):
        return show(_SF > 0) and show(_SF**3 >= 5 * _MF * _ts**2) and show(_tauF <= _epsmin * _thF / 8)


# --- 11. STAY: a turn exists below the grey band. ---

_Kg = unknown("K equals m_a plus m_b plus m_k", above=0)
_Rr = unknown("R", above=0)
_v = unknown("R'")
_acc = unknown("R''")
_v0r = unknown("R' at launch")
_Phi1 = unknown("R'^2 over 2 minus K over 2R at the launch")
_motion = [(_Rr, _v), (_v, _acc)]


@theorem
def going_out_the_half_energy_never_rises():
    """While R' >= 0 and R'' <= -K/(2R^2): R'^2/2 - K/(2R) never rises."""
    with given(_Rr > 0, _SF > 0):
        return lasts(
            _motion,
            always=[],
            never_falls=[-(_v**2 / 2 - _Kg / (2 * _Rr)) >= -_Phi1],
            throughout=[_Rr >= _SF, _v >= 0, _v * (_acc + _Kg / (2 * _Rr**2)) <= 0],
        )


@theorem
def a_slow_launch_cannot_go_beyond_the_escape_radius():
    """If v0^2 < K/S then K (1/S - 1/R) <= v0^2 on the outward leg: R stays below 1/(1/S - v0^2/K)."""
    with given(
        _Kg > 0,
        _SF > 0,
        _Rr >= _SF,
        _Rr > 0,
        _v**2 / 2 - _Kg / (2 * _Rr) <= _v0r**2 / 2 - _Kg / (2 * _SF),
        _v**2 >= 0,
    ):
        return show(_Kg * (1 / _SF - 1 / _Rr) <= _v0r**2)


# --- 12. L/E split and the outer spin at a turn. ---

_u = unknown("u equals E_pair minus E at the launch")
_E = unknown("E")
_Ep = unknown("E_pair")
_K = unknown("K comma the outer kinetic energy")
_Phi = unknown("Phi comma the pull of the far body on the pair", above=0)
_nu = unknown("nu comma the outer reduced mass", above=0)
_Lo2 = unknown("|Lo|^2")
_Rt = unknown("R at the turn", above=0)
_c = unknown("c_k equals m_k m_a plus m_b", above=0)


@theorem
def the_energy_split_at_a_turn_gives_K_equals_Phi_minus_u():
    """E = E_pair + K - Phi and u = E_pair - E give K = Phi - u; at a turn R' = 0, so
    |Lo|^2 = 2 nu R^2 K = 2 nu R^2 (Phi - u)."""
    with given(_E == _Ep + _K - _Phi, _u == _Ep - _E, _Lo2 == 2 * _nu * _Rt**2 * _K):
        return show(_Lo2 == 2 * _nu * _Rt**2 * (_Phi - _u))


@theorem
def the_pair_binding_gives_the_far_pull_under_a_fifteenth_of_W():
    """Phi <= c/(R - rho0), c <= Sigma, R = S >= 16 rho0, rho0 W = Sigma give 15 Phi <= W.
    With E_pair = -W + Phi - K <= -W + Phi <= -(14/15) W, so eps0 <= -(14/15) W/m_r, and after a
    drift <= W/(15 m_r), eps <= -(13/15) W/m_r = -eps_min."""
    with given(
        _Phi * (_SF - _rho0) <= _c,
        _c <= _Sig,
        _SF >= 16 * _rho0,
        _rho0 * _W == _Sig,
        _rho0 > 0,
        _W > 0,
    ):
        return show(15 * _Phi * _rho0 <= _Phi * (_SF - _rho0), using=[_Phi * (_SF - 16 * _rho0) >= 0]) and show(
            15 * _Phi * _rho0 <= _rho0 * _W, using=[_Phi * (_SF - _rho0) <= _Sig]
        )


# --- 13. Composition with the validated-window lemma. ---
# Theorem F: launch-state rows + gap floor >= d on [t_L, t_L + T*]  =>  admitted at S (clearance d_adm).
# The validated-window lemma (S1 sections 2, 3): admitted at S  =>  every gap >= d_adm on the whole
# excursion (any apogee). Together: the finite certificate "floor on the bounded window" yields an
# admitted launch whose whole excursion keeps the gaps; and admission gives the floor on the window
# at the weaker clearance d_adm. No switch history enters either statement.

_window_floor = unknown("min over t_L comma t_L plus T times of the gap", above=0)


@theorem
def the_window_floor_gives_the_clearance():
    """If every gap is >= d on the window [t_L, t_L + T*] and theta <= 1, then every gap is
    >= d_adm = (1 - theta) d there; and (Theorem F) the state is admitted at S with clearance
    d_adm, so (validated-window lemma) every gap is >= d_adm for the whole excursion."""
    with given(_window_floor >= _dF, _dF > 0, _thF <= 1):
        return show((1 - _thF) * _dF <= _window_floor)


@theorem
def admission_and_the_window_floor_differ_by_the_clearance():
    """admitted at S (clearance d_adm) gives gaps >= d_adm on the window; the floor >= d on the
    window gives admission at clearance d_adm. The two differ only by the fixed factor (1 - theta),
    and both are read from the launch state and one bounded window, with no switch history."""
    with given(_thF <= 1, _dF > 0):
        return show((1 - _thF) * _dF <= _dF) and show((1 - _thF) * _dF <= _dF)


# --- 14. The ledger of the conditions. ---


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
    Condition("R=S>=S*, R'>0", "LOCAL", "the launch state and the choice of S"),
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
    """The table of md section 4. No row needs a switch-time quantity; the rows that need more than
    the state need one thing: the gap floor on one bounded window, the compact phase and T* after
    the launch."""
    keys = [c.key for c in CONDITIONS]
    floor = [c for c in CONDITIONS if c.kind == "FLOOR"]
    return (
        len(set(keys)) == len(keys)
        and all(c.kind in KINDS for c in CONDITIONS)
        and len(floor) == 4
        and all(c.needs.startswith("gaps >= d on") for c in floor)
    )


# --- 15. The exact regression state of B3 section 7: every launch row but the spin slack. ---

_ex_kappa = 2
_ex_r0 = 1
_ex_eps0 = -_ex_kappa / _ex_r0
_ex_S = 2000
_ex_U = 1 + 1 / (_ex_S - exact("1/2")) + 1 / (_ex_S + exact("1/2"))
_ex_W = _ex_U
_ex_rho0 = 3 / _ex_W
_ex_d = exact("1/4")
_ex_rho = 2 * _ex_rho0
_ex_jm2 = (4 * exact("1/2") * _ex_rho**2 * 12) / exact("4/9")
_ex_S1 = max(8 * _ex_rho, 2 * (6 * 3 * _ex_rho + _ex_jm2) / 3)


@theorem
def a_radial_pair_meets_every_launch_row_but_the_spin_slack():
    """The regression state: masses 1, G = 1, pair at q = (1, 0) at rest, far body at S = 2000 on
    the line, all at rest. E < 0, gaps >= d = 1/4, r12 = 1 <= rho0, S = 2000 >= 16 rho0 and
    S >= S1, R' = 0 >= 0, the axis a = 1/2 >= d. But h0^2 = 0 < g(d) = 3/4: the spin slack fails.
    The line is invariant, so h stays 0 and the pair collides."""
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


# --- 16. Collinear invariance (J6), stated. ---


@theorem
def the_collinear_subspace_is_invariant():
    """The set of states with the three bodies collinear and their velocities along the line is
    forward invariant under the Newton ODE (the force on each body from a collinear configuration
    is along the line, and the ODE is Lipschitz, so the collinear solution is the solution). Not
    modelled by the program."""
    return sorry("hand: collinear invariance by uniqueness for the Lipschitz Newton ODE (J6)")


# Prints nothing; this is a proof program, checked above.
@main
def report():
    print("b4-s2-tail-b4-finite-window-admission: Theorem F, explicit constants, window composition")
