"""Leaf b4-s1-excursions-b4-cert-admission-history-quantity: Theorem F, the one history quantity.

Serves residual `s1-excursions-r31` of `B-NONH-AUDIT.md` section 3 (B3 admission history). It
re-attacks the corrected statement of `c5-s2tail-B3-admission-uses-only-the-turn-state.md`
(Theorem F) with a DIFFERENT proof of the spin part: not the order of three arcs (the earlier
leaf `b4-s1-excursions-window-admission.md` and this leaf's own first version, both of which left
the temporal order as a `sorry`), but a partition of the excursion time by the value of the single
scalar J = q . u = r r'.  The three pieces have bounded measure by three `happens` theorems; the
only step left is the elementary measure bookkeeping that the three measures add.

Statement (Theorem F).  Fix the exact data, d > 0 and theta in (0, 1].  There are explicit
T* = T*(data, d, theta) and S* = S*(data, d, theta) such that for a section S >= S*: if a launch
state satisfies the launch-state rows (R = S, R' >= 0, every gap >= d at that instant) and every
gap stays >= d for a time T* after the launch, then the state is admitted at S by the S1 launch
test with clearance d_adm = (1 - theta) d.  So every admission condition is a condition on the
data or the launch state, plus ONE history quantity: the gap floor on the bounded window
[compact phase before the launch] + [t_L, t_L + T*].

Units G = 1.  Near pair (a, b), far body k.  q = x_b - x_a, u = q', r = |q|, kappa = m_a + m_b,
eps = |u|^2/2 - kappa/r, h = |q x u|, J = q . u = r r'.  The section is S, the launch time t = 0.

What this program checks (all real-arithmetic):
  A. Pair identities and the parabola facts (Lagrange, virial rate, top at the axis, chord,
     little-past-the-axis, beyond-b): md section 2.
  B. Part (A) of Theorem F: the axis floor a_0 >= (1 - theta/4) d from the window floor
     (concave-square, md section 3).
  C. The J-partition of the excursion (the NEW part, md sections 4-5):
       (i)   on {J >= j*}: r' = J/r >= v_min, so the radius rises fast;
       (ii)  on {|J| < j*}: the band floor (md 2) puts r > b_t, where J' <= -beta, so J falls;
       (iii) on {J <= -j*}: r' = J/r <= -v_min, so the radius falls to d1.
     Two region facts (i),(iii) are `show`; the three measure bounds are `happens`.
  D. The measure bookkeeping: the three regions partition the time to r = d1, so the time is at
     most 2 Rad / v_min + 2 j* / beta =: T_spin.  This is the ONE named sorry (md section 5): a
     measure/partition fact chemlean cannot sum (three `happens`, no rule to add them).
  E. The closing of test 2 and test 3 at d_adm from the deficit at d1 (exact; md section 6).
  F. The interface table: every admission row is DATA, LOCAL, B1, B2 or the one FLOOR window (md 7).
  G. The exact radial counterexample: state-only admission is false (md section 8).

Joins by reading, NOT checked here (each a hypothesis a theorem names; the md lists them):
  J1. Pair calculus (S1 launch leaf J1): q'' = -kappa q/r^3 + T, s' = q x T, eps' = u . T, and
      Lagrange's identity |q x u|^2 + (q . u)^2 = r^2 |u|^2.
  J2. Tidal bound (S1 launch leaf J2): |T| <= 2 m_k r / z^3.
  J3. Speed bound (S1 launch leaf J6, fact_what_is_left): while all gaps >= d, |u| <= vm,
      vm^2 = 4 (Sigma/d)(1/m_a + 1/m_b).
  J4. Outer acceleration: |Q''| <= M/(R - rho0)^2 (B2, step 4).
  J5. The admission test: s1-compact-launch-set-interval-validation.md, section 2 (tests 1-3).
  J6. B1: the smallest gap is at most rho0 = Sigma/W at every time.
  J7. Drift (B3 section 6.1): |s'| <= tau, |eps'| <= tau_e, |P_t(x) - P_0(x)| small, all O(S^-3).
  J8. The pair is nearest at a launch, r <= rho0 (B1' of the S1 launch leaf).
"""

from dataclasses import dataclass

from chemlean import *

# ---------------------------------------------------------------------------
# A. Pair identities and the parabola P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2.
# ---------------------------------------------------------------------------

_kap = unknown("kappa equals m_a plus m_b", above=0)
_eps = unknown("eps comma the pair energy per unit reduced mass")
_usq = unknown("|u|^2")
_hsq = unknown("h^2 equals |q x u|^2")
_J = unknown("J equals q dot u equals r r'")
_Jd = unknown("J' equals r r' '")
_qq2 = unknown("q dot q''")
_qT = unknown("q dot T comma the tidal virial term")
_r = unknown("r equals |q|", above=0)


@theorem
def lagrange_gives_the_radial_square():
    """h^2 + J^2 = r^2 |u|^2 and |u|^2 = 2 eps + 2 kappa / r. So J^2 = 2 eps r^2 + 2 kappa r -
    h^2 =: P(r), the osculating parabola. J = 0 needs P(r) = 0, at the pericentre or apocentre."""
    with given(_hsq + _J**2 == _r**2 * _usq, _usq == 2 * _eps + 2 * _kap / _r):
        return show(_J**2 == 2 * _eps * _r**2 + 2 * _kap * _r - _hsq)


@theorem
def the_virial_rate_is_exact():
    """J' = |u|^2 + q . q'' = 2 eps + kappa / r + q . T, exactly (J1)."""
    with given(_Jd == _usq + _qq2, _qq2 == -_kap / _r + _qT, _usq == 2 * _eps + 2 * _kap / _r):
        return show(_Jd == 2 * _eps + _kap / _r + _qT)


def _P(x):
    return 2 * _eps * x**2 + 2 * _kap * x - _hsq


_a = unknown("a equals kappa over 2 |eps| comma the osculating axis", above=0)


@theorem
def the_parabola_tops_at_the_axis():
    """With kappa = -2 eps a: P(x) = P(a) + 2 eps (x - a)^2 and P(a) = kappa a - h^2."""
    with given(_kap == -2 * _eps * _a):
        return show(_P(_r) == _P(_a) + 2 * _eps * (_r - _a) ** 2) and show(_P(_a) == _kap * _a - _hsq)


_d = unknown("d comma the hit distance", above=0)
_d1 = unknown("d1 equals 1 minus theta over 2 d", above=0)
_b = unknown("b_t equals 1 plus sigma a_t")


@theorem
def the_parabola_is_above_its_chord():
    """eps < 0, d1 <= x <= b: (b - d1) P(x) >= (b - x) P(d1) + (x - d1) P(b)."""
    with given(_eps < 0, _d1 <= _r, _r <= _b):
        return show(
            (_b - _d1) * _P(_r) >= (_b - _r) * _P(_d1) + (_r - _d1) * _P(_b),
            using=[(_r - _d1) * (_b - _r) >= 0],
        )


_sg = unknown("sigma in 0 comma 1", above=0)


@theorem
def just_past_the_axis_the_parabola_is_little_lower():
    """b = (1 + sigma) a, kappa = -2 eps a: P(b) = P(a) - kappa a sigma^2 >= P(d1) - kappa a sigma^2."""
    with given(_kap == -2 * _eps * _a, _b == (1 + _sg) * _a, _eps < 0):
        return show(_P(_b) == _P(_a) - _kap * _a * _sg**2) and show(
            _P(_b) >= _P(_d1) - _kap * _a * _sg**2, using=[_P(_a) >= _P(_d1)]
        )


_gam = unknown("gamma times equals G_theta over 2 equals theta^2 d^2 eps_min over 2", above=0)
_ka2 = unknown("kappa a sigma^2 comma the drop from the top to b_t", above=0)
_Pl = unknown("P_t d1")
_Pb = unknown("P_t b_t")
_Pr = unknown("P_t r")
_w1 = unknown("w1 equals b minus r over b minus d1", above=0)
_w2 = unknown("w2 equals r minus d1 over b minus d1", above=0)


@theorem
def the_band_floor_is_high_from_its_endpoints():
    """The band floor. The chord of the two mechanised parabola facts: P_t(r) >= gamma*/2 for every
    r in [d1, b_t]. Since J^2 = P_t(r), the radial spin obeys |J| >= sqrt(gamma*/2) =: j* on the
    band. (The normalisation of the chord weights is a join by reading; the chord and the little
    drop themselves are mechanised just above.)"""
    with given(
        _w1 + _w2 == 1,
        _Pr >= _w1 * _Pl + _w2 * _Pb,
        _Pl >= 3 * _gam / 4,
        _Pb >= _Pl - _ka2,
        _ka2 <= _gam / 4,
        _gam > 0,
        _Pl == _P(_d1),
        _Pb == _P(_b),
        _Pr == _P(_r),
        example=[
            _eps == -1,
            _kap == 2,
            _hsq == 0,
            _d1 == exact("1/2"),
            _r == exact("3/4"),
            _b == exact("9/10"),
            _Pl == exact("3/2"),
            _Pb == exact("99/50"),
            _Pr == exact("15/8"),
            _gam == 1,
            _ka2 == exact("1/4"),
            _w1 == exact("3/8"),
            _w2 == exact("5/8"),
        ],
    ):
        return show(_P(_r) >= _gam / 2)


_bet = unknown("beta equals eps_min sigma over 2", above=0)
_tau = unknown("tau comma a bound on |q dot T|", above=0)
_kr = unknown("kappa over r", above=0)


@theorem
def beyond_b_the_virial_rate_falls():
    """eps < 0, kappa = -2 eps a, 0 < sigma <= 1, r >= (1 + sigma) a: 2 eps + kappa / r <= eps sigma.
    With q . T <= tau <= -eps sigma / 2 = beta: J' <= -beta < 0 for every r >= b_t."""
    with given(_kap == -2 * _eps * _a, _eps < 0, _sg <= 1, _r >= (1 + _sg) * _a, _kr * _r == _kap, _kr > 0):
        return show(_kr * (1 + _sg) * _a <= _kap, using=[_kr * (_r - (1 + _sg) * _a) >= 0]) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kap, _eps * _sg * (1 - _sg) <= 0],
        )


# ---------------------------------------------------------------------------
# B. Part (A) of Theorem F: the axis floor from the window floor.
# ---------------------------------------------------------------------------

_th = unknown("theta in 0 comma 1", above=0)


@theorem
def below_the_axis_the_virial_rate_is_negative():
    """eps < 0, r >= d, kappa < 2|eps| (1 - theta/4) d (the axis a is below (1 - theta/4) d). With
    q . T <= tau: J' = 2 eps + kappa/r + q.T <= eps theta/2 + tau. (Times 4 d > 0.)"""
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
    """While w'' <= -c (here w = r^2, w'' = 2 J'): w <= w(0) + w'(0) t - c t^2/2."""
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
    """With T_ax = 2 (X + Y)/c, X >= |w'(0)|, Y^2 >= w(0) c: w(0) + w'(0) T_ax - c T_ax^2/2 < 0. So a
    floor r >= d on [0, T_ax] forces the axis a >= (1 - theta/4) d, i.e. part (A) with T_ax."""
    with given(_X >= _v0, _Y**2 >= _w0 * _cc, _Tax * _cc == 2 * (_X + _Y)):
        return show(
            _w0 + _v0 * _Tax - _cc * _Tax**2 / 2 < 0,
            using=[_v0 * _Tax <= _X * _Tax, _cc * _Tax**2 / 2 == _Tax * (_X + _Y)],
        )


# ---------------------------------------------------------------------------
# C. The J-partition of the excursion.  Three regions by the value of J = r r'.
#    (F1) on the band [d1, b_t]: |J| >= j* (the band floor of A, mechanised).
#    (F2) beyond b_t: J' <= -beta (beyond_b_the_virial_rate_falls).  Hence on {|J| < j*}:
#    r > b_t, so J' <= -beta.
#    Region I  {J >= j*}: r' = J/r >= v_min, the radius rises.
#    Region II {|J| < j*}: J' <= -beta, the spin falls.
#    Region III {J <= -j*}: r' = J/r <= -v_min, the radius falls to d1.
#    The measure of each region is bounded (two `show`, three `happens`); the ONE step chemlean
#    cannot take is that the three measures add (the named sorry below).
# ---------------------------------------------------------------------------

_jstar = unknown("j times equals sqrt gamma times over 2", above=0)
_vmin = unknown("v_min equals j times over Rad", above=0)
_Rad = unknown("Rad comma an upper bound on r on the window", above=0)

_motion = [(_r, _J / _r), (_J, _Jd)]


@theorem
def the_fast_region_moves_the_radius():
    """Region I: J >= j*, r <= Rad, j* = Rad v_min: r' = J/r >= v_min. r rises in region I."""
    with given(_J >= _jstar, _jstar == _Rad * _vmin, _r <= _Rad, _r >= _d1, _d1 > 0, _vmin > 0):
        return show(_J / _r >= _vmin)


@theorem
def the_slow_region_falls_back():
    """Region III: J <= -j*, r <= Rad, j* = Rad v_min: r' = J/r <= -v_min. r falls in region III."""
    with given(_J <= -_jstar, _jstar == _Rad * _vmin, _r <= _Rad, _r >= _d1, _d1 > 0, _vmin > 0):
        return show(_J / _r <= -_vmin)


@theorem
def phase_one_bounds_the_rise():
    """Region I is short: on {J >= j*} the radius rises at >= v_min, so Rad - r falls at >= v_min
    and, as r <= Rad, the region lasts at most (Rad - r)/v_min <= Rad/v_min. Mechanised as
    `happens(J <= j*, counts_down = Rad - r, by = v_min)`."""
    with given(_vmin > 0, _jstar > 0, _Rad > 0, _Rad * _vmin == _jstar, _d1 > 0):
        return happens(
            _J <= _jstar,
            _motion,
            counts_down=_Rad - _r,
            by=_vmin,
            throughout=[_J >= _jstar, _r <= _Rad, _r >= _d1],
            example=[_J == 3, _jstar == 2, _r == 1, _Rad == 2, _vmin == 1, _d1 == exact("1/2"),
                     _bet == 1, _Jd == 0, _b == 1, _gam == 1],
        )


@theorem
def phase_two_bounds_the_turn():
    """Region II is short: on {|J| < j*} J falls at >= beta, so J goes from j* to -j*, a fall of at
    most 2 j*, in at most 2 j*/beta. Mechanised as `happens(J <= -j*, counts_down = J + j*)`."""
    with given(_bet > 0, _jstar > 0, _d1 > 0):
        return happens(
            _J <= -_jstar,
            _motion,
            counts_down=_J + _jstar,
            by=_bet,
            throughout=[_Jd <= -_bet, _J < _jstar],
            example=[_J == 0, _jstar == 1, _Jd == -1, _bet == 1, _r == 1, _d1 == exact("1/2"),
                     _vmin == 1, _Rad == 2, _b == 1, _gam == 1],
        )


@theorem
def phase_three_reaches_d1():
    """Region III ends at r = d1: on {J <= -j*} the radius falls at >= v_min, so it reaches d1
    within (r - d1)/v_min <= Rad/v_min. Mechanised as
    `happens(r <= d1, counts_down = r - d1, by = v_min)`."""
    with given(_vmin > 0, _jstar > 0, _Rad > 0, _Rad * _vmin == _jstar, _d1 > 0):
        return happens(
            _r <= _d1,
            _motion,
            counts_down=_r - _d1,
            by=_vmin,
            throughout=[_J <= -_jstar, _r <= _Rad, _r >= _d1],
            example=[_J == -2, _jstar == 2, _r == 3 / 2, _Rad == 2, _vmin == 1, _d1 == 1,
                     _Jd == 0, _bet == 1, _b == 1, _gam == 1],
        )


_Tspin = unknown("T_spin equals 2 Rad over v_min plus 2 j times over beta", above=0)
_TI = unknown("|I| comma the measure of region I", above=0)
_TII = unknown("|II| comma the measure of region II", above=0)
_TIII = unknown("|III| comma the measure of region III up to r equals d1", above=0)


@theorem
def the_three_measures_add_to_at_most_T_spin():
    """Pure arithmetic: |I| <= Rad/v_min, |II| <= 2 j*/beta, |III| <= Rad/v_min, so
    |I| + |II| + |III| <= 2 Rad/v_min + 2 j*/beta = T_spin."""
    with given(
        _TI <= _Rad / _vmin,
        _TII <= 2 * _jstar / _bet,
        _TIII <= _Rad / _vmin,
        _Tspin == 2 * _Rad / _vmin + 2 * _jstar / _bet,
        example=[_vmin == 1, _Rad == 1, _bet == 1, _jstar == 1, _TI == 1, _TII == 1, _TIII == 1, _Tspin == 4],
    ):
        return show(_TI + _TII + _TIII <= _Tspin)


@theorem
def the_three_regions_partition_the_time_to_d1():
    """THE ONE NAMED SORRY. Region I {J > j*}, II {-j* < J <= j*}, III {J <= -j*} partition the
    interval [0, t_reach) up to the endpoints J = +-j* (measure zero), as J is continuous. So
    t_reach = |I| + |II| + |III| <= T_spin, and r reaches d1 within T_spin.

    Why the program cannot carry it. `happens` proves a bound on the time to reach ONE goal, given
    its region holds throughout; a `lasts` proves a pointwise invariant. Neither sums the three
    bounds. `joined` chains theorems about one motion but requires each sub-theorem's region to be
    true at EVERY moment (not only on its own phase): it refuses phase_one here with "cannot show
    'J - j* >= 0' here, and it is taken for true at every moment". The three regions are not global
    invariants, so `joined` cannot glue them; a chemlean rule that adds the time bounds of finitely
    many regions of a continuous scalar would be a separate pull request (CLAUDE.md). The step is
    elementary real analysis (a partition and three integral bounds), written out in full in the md,
    section 5. It is named rather than hidden."""
    return sorry(
        "hand: the three J-regions partition the time to r = d1, so the three measure bounds add "
        "(md section 5). `joined` refuses: a sub-theorem's region must hold at every moment."
    )


# ---------------------------------------------------------------------------
# D. Closing test 2 and test 3 at d_adm = (1 - theta) d from the deficit at d1.
# ---------------------------------------------------------------------------

_e0 = unknown("eps0 at the launch")
_dad = unknown("d_adm equals 1 minus theta d", above=0)


def _g0(x):
    return 2 * _kap * x + 2 * _e0 * x**2


@theorem
def the_test_curve_rises_by_a_fixed_step():
    """eps0 < 0, theta <= 1, the axis a0 = kappa/(2|eps0|) >= (1 - theta/4) d, d1 = (1 - theta/2) d,
    d_adm = (1 - theta) d: g0(d1) - g0(d_adm) >= theta^2 d^2 |eps0| = G_theta, exact and tight."""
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


_Gt = unknown("G_theta equals theta^2 d^2 eps_min", above=0)
_gbar = unknown("g d_adm comma with eps_bar")
_gd1 = unknown("g0 d1")
_gda = unknown("g0 d_adm")
_hs = unknown("h0^2")
_hD = unknown("h0 Delta_s", above=0)
_D2 = unknown("Delta_eps d_adm^2", above=0)


@theorem
def a_small_deficit_at_d1_passes_the_spin_test_at_d_adm():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G_theta, 2 gamma* = G_theta,
    g(d_adm) = g0(d_adm) + 2 Delta_eps d_adm^2, and 2 Delta_eps d_adm^2 + 2 h0 Delta_s < G_theta/2.
    Then h0^2 - 2 h0 Delta_s > g(d_adm), so (h0 - Delta_s)^2 > g(d_adm): test 3 at d_adm."""
    with given(
        _hs > _gd1 - _gam,
        _gd1 - _gda >= _Gt,
        2 * _gam == _Gt,
        _gbar == _gda + 2 * _D2,
        2 * _D2 + 2 * _hD < _Gt / 2,
        example=[_Gt == 4, _gam == 2, _gd1 == 10, _gda == 6, _hs == 9, _D2 == exact("1/4"), _hD == exact("1/4"), _gbar == exact("13/2")],
    ):
        return show(_hs - 2 * _hD > _gbar)


# ---------------------------------------------------------------------------
# E. The spin slack is not a launch-state consequence: an exact radial state that fails it.
# ---------------------------------------------------------------------------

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
    """Masses 1, G = 1. Pair q = (1, 0) at rest relative to each other, far body on the line at
    S = 2000, all at rest. Then E < 0, r12 = 1 <= rho0, S >= 16 rho0, S >= S1 (~1365), R' = 0 >= 0,
    axis a = 1/2 >= d = 1/4. But h0 = 0 < g(d) = 3/4: test 3 fails. The line is invariant, so h
    stays 0 and the pair falls to collision. So test 3 is not implied by the other rows, nor by
    B1/B2, which this state meets: the spin slack is NOT a function of the launch state."""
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


@theorem
def on_the_line_the_pull_never_turns_outward():
    """On the invariant line (J = 0), r'' = -kappa/r^2 + (tidal radial part). For r <= 1 and
    R >= 1000 the tidal part is at most 2 r/R^3 <= 2 r/1e9 < kappa/r^2, so r'' < 0: r falls from
    rest at r = 1 and reaches 0 (the pair collides), before any turn."""
    nearer = _ex_kappa / _ex_r0**2
    tidal = 2 * _ex_r0 / (1000**3)
    return show(tidal < nearer)


# ---------------------------------------------------------------------------
# F. The interface table: every admission row, and the one history quantity.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Row:
    """One condition of admission, and where in the corrected picture it comes from."""

    key: str
    kind: str
    needs: str


ROWS = (
    Row("E<0", "DATA", "exact energy of the start"),
    Row("gaps>=d at the launch instant", "LOCAL", "the launch state"),
    Row("r12<=2rho0, pair identity", "B1", "smallest gap <= rho0, others >= 15 rho0"),
    Row("R=S>=S1, R'>=0", "LOCAL", "the launch state and the choice of S"),
    Row("eps_bar<0, 2|eps_bar|d<=kappa", "B1", "E_pair <= -(14/15) W, and S large"),
    Row("axis d<=a at d_adm (all cases)", "FLOOR", "gaps >= d on [t_L, t_L + T_ax] (part A)"),
    Row("spin slack (|s|-Ds)^2 > g(d_adm)", "FLOOR", "gaps >= d on [t_L, t_L + T_spin] (part C)"),
    Row("STAY: a turn exists", "LOCAL", "v0^2 < K/S; the grey band is node R"),
    Row("STAY: margin u_n>=e at the turn", "B2", "u >= (2/21) c/R_n; uniform e is sup R_n < inf"),
    Row("floor on the compact phase before the launch", "FLOOR", "gaps >= d on the compact phase"),
)

KINDS = {"DATA", "LOCAL", "B1", "B2", "FLOOR", "DROPPED"}


@theorem
def theorem_F_reads_one_window_and_S2_supplies_it():
    """The table of the md, section 7. Every row is data, the launch state, B1, B2, or the gap floor
    on one bounded window. The three FLOOR rows need the same thing: the smallest gap >= d on the
    compact phase and on [t_L, t_L + T*], T* = max(T_ax, T_spin). That window is class C of the t1
    ledger; S2 supplies it. So admission adds no history quantity beyond that one floor."""
    keys = [row.key for row in ROWS]
    floor = [row for row in ROWS if row.kind == "FLOOR"]
    return (
        len(set(keys)) == len(keys)
        and all(row.kind in KINDS for row in ROWS)
        and len(floor) == 3
        and all("gaps >= d on" in row.needs for row in floor)
    )


@main
def report():
    print("b4-s1-excursions-b4-cert-admission-history-quantity: Theorem F spin part by the "
          "J-partition of the excursion; the measure glue is the named sorry")
