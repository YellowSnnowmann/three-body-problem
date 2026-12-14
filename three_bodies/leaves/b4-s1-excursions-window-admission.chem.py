"""Leaf b4-s1-excursions-window-admission: mechanise the four-phase walk for J = r r'.

Serves residual `s1-excursions-r31` of `B-NONH-AUDIT.md` section 3 (B3 admission history).
It replaces the single sorry of `c5-s2tail-B3-admission-uses-only-the-turn-state.chem.py`
(`the_phase_walk_reaches_the_floor_within_T_spin`) by explicit duration bounds, all
mechanised here, plus one precisely stated order lemma, proved by hand in the `.md`.

Units G = 1. Near pair (a,b), far body k. q = x_b - x_a, u = q', r = |q|, kappa = m_a + m_b,
eps = |u|^2/2 - kappa/r, h = |q x u|, J = q . u = r r'. The section is S, the launch time t = 0.

A launch state is **admitted at S** by the S1 launch test with clearance d_adm (S1 leaf, section 2).
Theorem F (B3 md, section 6) says: for explicit T*, S*, if S >= S* and the launch rows hold and
every gap stays >= d for a time T* after the launch, then the state is admitted at S with
clearance d_adm = (1 - theta) d. Part (A) (the axis) is fully mechanised in B3. Part (S) (the
spin) needs the walk below; this file mechanises the walk's duration bounds and its sum.

What this program checks (all statements about real numbers, no motion needed for the bounds):

  A. Pair identities and the parabola facts (Lagrange, virial rate, top at the axis, chord).
  B. The three phase duration bounds, each as a `lasts` implication (rules 1 and 2 of `lasts`).
  C. The three durations add to at most T_spin (pure real arithmetic).
  D. The order of the phases is forced (named sorry, hand proof in the md): J has at most one
     zero, from + to -, and r crosses b_t one way in each sign regime.
  E. The closing of the spin test at d_adm from the deficit at d1 (exact, tight).
  F. The exact radial counterexample: state-only admission is false.

Joins by reading, NOT checked here (each is a hypothesis a theorem names):
  J1. Pair calculus (J1 of the S1 launch leaf): q'' = -kappa q/r^3 + T, s' = q x T, eps' = u.T,
      and Lagrange's identity |q x u|^2 + (q.u)^2 = r^2 |u|^2.
  J2. Tidal bound (J2 of the S1 launch leaf): |T| <= 2 m_k r / z^3.
  J3. Speed bound (J6 of the S1 launch leaf): while every gap >= d, |u| <= vm, vm^2 = 4(Sigma/d)(1/m_a+1/m_b).
  J4. Outer acceleration: |Q''| <= M/(R - rho0)^2 (B2, step 4).
  J5. The admission test is the one of s1-compact-launch-set-interval-validation.md, section 2.
  J6. B1: the smallest gap is at most rho0 = Sigma/W at every time (B1 leaf).
  J7. The drift bounds of B3 section 6.1 (|s'| <= tau, |eps'| <= tau_e), used only as names.
"""

from chemlean import *
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# A. Pair identities and the parabola P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2.
# ---------------------------------------------------------------------------

_kap = unknown("kappa equals m_a plus m_b", above=0)
_eps = unknown("eps comma the pair energy per unit reduced mass")
_usq = unknown("|u|^2")
_hsq = unknown("h^2 equals |q x u|^2")
_J = unknown("J equals q dot u equals r r'")
_Jd = unknown("J'")
_qq2 = unknown("q dot q''")
_qT = unknown("q dot T comma the tidal virial term")
_r = unknown("r equals |q|", above=0)


@theorem
def lagrange_gives_the_radial_square():
    """h^2 + J^2 = r^2 |u|^2 and |u|^2 = 2 eps + 2 kappa / r. So J^2 = 2 eps r^2 + 2 kappa r - h^2 = P(r),
    the osculating parabola. J = 0 needs P(r) = 0."""
    with given(_hsq + _J**2 == _r**2 * _usq, _usq == 2 * _eps + 2 * _kap / _r):
        return show(_J**2 == 2 * _eps * _r**2 + 2 * _kap * _r - _hsq)


@theorem
def the_virial_rate_is_exact():
    """J' = |u|^2 + q . q'' = 2 eps + kappa / r + q . T."""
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


_d1 = unknown("d1 equals 1 minus theta over 2 d", above=0)
_b = unknown("b_t equals 1 plus sigma a_t")


@theorem
def the_parabola_is_above_its_chord():
    """eps < 0, d1 <= x <= b: (b - d1) P(x) >= (b - x) P(d1) + (x - d1) P(b). So P(x) >= min(P(d1), P(b))."""
    with given(_eps < 0, _d1 <= _r, _r <= _b):
        return show(
            (_b - _d1) * _P(_r) >= (_b - _r) * _P(_d1) + (_r - _d1) * _P(_b),
            using=[(_r - _d1) * (_b - _r) >= 0],
        )


_sg = unknown("sigma", above=0)


@theorem
def just_past_the_axis_the_parabola_is_little_lower():
    """b = (1 + sigma) a, kappa = -2 eps a: P(b) = P(a) - kappa a sigma^2 At the top P(a) >= P(d1), so
    P(b) >= P(d1) - kappa a sigma^2. With kappa a sigma^2 <= gamma*/4 and P(d1) >= 3 gamma*/4, P(b) >= gamma*/2."""
    with given(_kap == -2 * _eps * _a, _b == (1 + _sg) * _a, _eps < 0):
        return show(_P(_b) == _P(_a) - _kap * _a * _sg**2) and show(
            _P(_b) >= _P(_d1) - _kap * _a * _sg**2, using=[_P(_a) >= _P(_d1)]
        )


_bet = unknown("beta equals eps_min sigma over 2", above=0)
_tau = unknown("tau comma a bound on |q dot T|", above=0)
_kr = unknown("kappa over r", above=0)


@theorem
def beyond_b_the_virial_rate_falls():
    """eps < 0, kappa = -2 eps a, 0 < sigma <= 1, r >= (1 + sigma) a: 2 eps + kappa / r <= eps sigma.
    With q . T <= tau <= eps_min sigma / 2 = beta, J' <= -beta."""
    with given(_kap == -2 * _eps * _a, _eps < 0, _sg <= 1, _r >= (1 + _sg) * _a, _kr * _r == _kap, _kr > 0):
        return show(_kr * (1 + _sg) * _a <= _kap, using=[_kr * (_r - (1 + _sg) * _a) >= 0]) and show(
            (2 * _eps + _kr) * (1 + _sg) <= _eps * _sg * (1 + _sg),
            using=[_kr * (1 + _sg) * _a <= _kap, _eps * _sg * (1 - _sg) <= 0],
        )


# ---------------------------------------------------------------------------
# B. The three phase duration bounds. Each is a `lasts` implication: its `throughout` is the
#    derivative bound, and the claim is arranged to hold at the start of the arc.
# ---------------------------------------------------------------------------

_rp = unknown("r'")
_vmin = unknown("v_min equals j times over Rad", above=0)
_Rad = unknown("Rad comma an upper bound on r on the window", above=0)
_hmax = unknown("h_max equals rho0 vm", above=0)
_t = unknown("t", above=0)


@theorem
def a_rising_inner_arc_costs_at_most_Rad_over_v_min():
    """Arc (I1): r(0) = r_a, r' >= v_min > 0 throughout. Then r(t) >= r_a + v_min t, so the arc is at most
    (b - r_a)/v_min <= Rad/v_min long."""
    ra = unknown("r at the start of the arc", above=0)
    return lasts(
        [(_r, _rp), (_t, 1)],
        always=[],
        never_falls=[_r - ra - _vmin * _t >= 0],
        throughout=[_rp >= _vmin],
    )


@theorem
def an_outer_arc_loses_J_at_rate_at_least_beta():
    """Arc (O): r >= b, J' <= -beta throughout. Then J(t) <= J(0) - beta t, so the arc is at most
    (J(0) - J_end)/beta <= 2 h_max / beta long."""
    J0 = unknown("J at the start of the arc")
    return lasts(
        [(_J, _Jd), (_t, 1)],
        always=[],
        never_falls=[J0 - _J - _bet * _t >= 0],
        throughout=[_Jd <= -_bet],
    )


@theorem
def a_falling_inner_arc_costs_at_most_Rad_over_v_min():
    """Arc (I2): r(0) = rb, and r' <= -v_min < 0 throughout (from J < 0 and |J| >= j*, r <= Rad). Then
    r(t) <= rb - v_min t, so with r >= d1 the arc is at most (rb - d1)/v_min <= Rad/v_min long."""
    rb = unknown("r at the start of the arc", above=0)
    return lasts(
        [(_r, _rp), (_t, 1)],
        always=[],
        never_falls=[rb - _vmin * _t - _r >= 0],
        throughout=[_rp <= -_vmin],
    )


# ---------------------------------------------------------------------------
# C. The three durations add to at most T_spin.
# ---------------------------------------------------------------------------


@theorem
def a_rising_arc_is_at_most_Rad_over_v_min():
    """r(t) >= ra + v_min t, ra >= 0, r(t) <= Rad, v_min > 0: t <= Rad / v_min."""
    ra = unknown("ra", above=0)
    with given(_r <= _Rad, _r >= ra + _vmin * _t, ra >= 0, _vmin > 0):
        return show(_t <= _Rad / _vmin)


@theorem
def an_outer_arc_is_at_most_two_h_max_over_beta():
    """J(t) >= -h_max, J(t) <= J0 - beta t, J0 <= h_max, beta > 0: t <= 2 h_max / beta."""
    J0 = unknown("J0")
    with given(_J >= -_hmax, _J <= J0 - _bet * _t, J0 <= _hmax, _bet > 0):
        return show(_t <= 2 * _hmax / _bet)


@theorem
def a_falling_arc_is_at_most_Rad_over_v_min():
    """r(t) <= rb - v_min t, r(t) >= d1, rb <= Rad, v_min > 0: t <= Rad / v_min."""
    rb = unknown("rb", above=0)
    with given(_r >= _d1, _r <= rb - _vmin * _t, rb <= _Rad, _vmin > 0):
        return show(_t <= _Rad / _vmin)


_Tspin = unknown("T_spin equals 2 Rad over v_min plus 2 h_max over beta", above=0)
_TI = unknown("TI1 comma the first inner arc length", above=0)
_TO = unknown("TO comma the outer arc length", above=0)
_TJ = unknown("TI2 comma the second inner arc length", above=0)


@theorem
def the_three_arcs_add_to_at_most_T_spin():
    """TI1 <= Rad/v_min, TO <= 2 h_max/beta, TI2 <= Rad/v_min. So TI1 + TO + TI2 <= 2 Rad/v_min + 2 h_max/beta
    = T_spin."""
    with given(
        _TI <= _Rad / _vmin,
        _TO <= 2 * _hmax / _bet,
        _TJ <= _Rad / _vmin,
        _Tspin == 2 * _Rad / _vmin + 2 * _hmax / _bet,
        example=[_vmin == 1, _Rad == 1, _bet == 1, _hmax == 1, _TI == 1, _TO == 1, _TJ == 1, _Tspin == 4],
    ):
        return show(_TI + _TO + _TJ <= _Tspin)


# ---------------------------------------------------------------------------
# D. The order of the phases is forced. Named sorry; hand proof in the md, section on the walk.
# ---------------------------------------------------------------------------


@theorem
def the_four_phase_walk_reaches_d1_within_T_spin():
    """Under (NH): r >= d on [0, T_spin]. With P_t(x) >= gamma*/2 for d1 <= x <= b_t (so |J| >= j* = sqrt(gamma*/2)
    there) and J' <= -beta for r >= b_t, and b_t moving slower than r (j*/Rad > (1+sigma)|a_t'|):

      * J vanishes only where r > b_t, and J' <= -beta < 0 there, so J crosses zero at most once, from + to -;
      * while J > 0, r - b_t crosses zero upward only; while J < 0, downward only.

    Hence the trajectory visits the phases in the order I1 (J>0, r<=b), O (J>0 then J<0, r>b), I2 (J<0, r<=b),
    each at most once, and I2 ends at r = d1 with r' < 0. That is a time at which r < d < d1, contradicting (NH).

    The three duration bounds are mechanised above; this statement is the ORDER, a hand argument (md 6.4).
    It is not modelled by `lasts`, which follows a smooth ODE and cannot carry the sign of J and the side of r
    against the moving b_t at once. A chemlean rule for it would be a separate PR (CLAUDE.md); it is not added."""
    return sorry(
        "hand: the forced order of the four phases of the pair radius (md section 6.4). "
        "The three duration bounds it needs are mechanised in this file (the_three_arcs_add_to_at_most_T_spin "
        "and the `lasts` theorems above)."
    )


# ---------------------------------------------------------------------------
# E. Closing the spin test at d_adm from the deficit at d1.
# ---------------------------------------------------------------------------

_e0 = unknown("eps0 at the launch")
_d = unknown("d comma the hit distance", above=0)
_dad = unknown("d_adm equals 1 minus theta d", above=0)
_th = unknown("theta", above=0)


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
_gam = unknown("gamma times equals G_theta over 2", above=0)
_gbar = unknown("g d_adm comma with eps_bar")
_gd1 = unknown("g0 d1")
_gda = unknown("g0 d_adm")
_hs = unknown("h0^2")
_hD = unknown("h0 Delta_s", above=0)
_D2 = unknown("Delta_eps d_adm^2", above=0)


@theorem
def a_small_deficit_at_d1_passes_the_spin_test_at_d_adm():
    """h0^2 > g0(d1) - gamma*, g0(d1) - g0(d_adm) >= G_theta, gamma* = G_theta/2,
    g(d_adm) = g0(d_adm) + 2 Delta_eps d_adm^2, 2 Delta_eps d_adm^2 + 2 h0 Delta_s < G_theta/2.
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
# F. The spin slack is not a launch-state consequence: an exact radial state that fails it.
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
    """Masses 1, G = 1. Pair at q = (1,0) at rest relative to each other, far body on the line at S = 2000,
    all at rest. Then E < 0, r12 = 1 <= rho0, S >= 16 rho0, S >= S1 (~1365), R' = 0 >= 0, axis a = 1/2 >= d = 1/4.
    But h0 = 0 < g(d) = 3/4: test 3 fails. The line is invariant, so h stays 0 and the pair falls to collision."""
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
    """On the invariant line (J = 0), r'' = -kappa/r^2 + (tidal radial part). For r <= 1 and R >= 1000 the tidal
    part is at most 2 r/R^3 <= 2 r/1e9 < kappa/r^2, so r'' < 0: r falls from rest at r = 1 and reaches 0."""
    nearer = _ex_kappa / _ex_r0**2
    tidal = 2 * _ex_r0 / (1000**3)
    return show(tidal < nearer)


# ---------------------------------------------------------------------------
# G. The interface table: what Theorem F hands to S1, and what S2 must supply.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Row:
    """One condition of next-launch admission, and where in the corrected picture it comes from."""

    key: str
    kind: str
    needs: str


ROWS = (
    Row("E<0", "DATA", "exact energy of the start"),
    Row("gaps>=d at the launch instant", "LOCAL", "the launch state"),
    Row("r12<=2rho0, pair identity", "B1", "smallest gap <= rho0, others >= 15 rho0"),
    Row("R=S>=S1, R'>=0", "LOCAL", "the launch state and the choice of S"),
    Row("eps_bar<0", "B1", "E_pair <= -(14/15) W, and S large"),
    Row("axis d<=a (all cases)", "FLOOR", "gaps >= d on [t_L, t_L + T_ax] (part A, mechanised in B3)"),
    Row("spin slack (|s|-Ds)^2 > g(d_adm)", "FLOOR", "gaps >= d on [t_L, t_L + T_spin] (part S, this leaf)"),
    Row("STAY: a turn exists", "LOCAL", "v0^2 < K/S; the grey band is node R"),
    Row("STAY: margin u_n>=e at the turn", "B2", "u >= (2/21) c/R_n; uniform e is sup R_n < inf"),
    Row("floor on the compact phase before the launch", "FLOOR", "gaps >= d on the compact phase"),
)

KINDS = {"DATA", "LOCAL", "B1", "B2", "FLOOR", "DROPPED"}


@theorem
def theorem_F_reads_one_window_and_S2_supplies_it():
    """The table of the md, section 6. Every row is data, the launch state, B1, B2, or the gap floor on one
    bounded window. The three FLOOR rows need the same thing: min gap >= d on the compact phase and
    [t_L, t_L + T*], T* = max(T_ax, T_spin). That window is class C of the t1 ledger; S2 supplies it."""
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
    print("b4-s1-excursions-window-admission: duration bounds mechanised; order lemma is the named sorry")
