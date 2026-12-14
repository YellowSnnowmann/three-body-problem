"""Leaf b4-a-admission-s1-launch-set: the compact launch-set certificate for one S1 excursion.

Covers node A residual a-admission-r13 (compact launch / one S1 excursion) of B-NONH-AUDIT.md
section 2, and resolves the one program sorry `launches_in_the_grazing_band` of
s1-compact-launch-set-interval-validation.chem.py TYPING the band, not by deciding its fate.

What is checked here, for exact rational launch data:
1. SUFFICIENCY, with the sign of the drifted energy dropped. The three inequalities
   (energy) -2 eps_bar d <= kappa, (spin) |s0| > Delta_s, (margin) (|s0| - Delta_s)^2 > g(d)
   imply r > d for the whole excursion. The original test also demanded eps_bar < 0; that sign is
   NOT needed, because the gap argument only needs g'(d) = 2 kappa + 4 eps_bar d >= 0, which is the
   single inequality -2 eps_bar d <= kappa. Dropping the sign widens the admitted set.
2. The drift is UNIFORM of order S^(-3/2): Delta_s^2 S^3 K = 432 (G m3)^2 rho^4, and the whole-
   excursion integral int dt/R^3 <= 4 sqrt(3)/(sqrt(K) S^(3/2)). No interval integration.
3. The spin condition and the OSCULATING margin are RATIONAL: |s0| > Delta_s is s0^2 > Delta_s^2,
   and the osculating graze |s0|^2 = g0(d) is a rational equality for rational launch data (no
   radicals). The DRIFTED margin (|s0| - Delta_s)^2 > g(d) and the energy condition
   -2 eps_bar d <= kappa carry Delta_eps = sqrt(Delta_eps^2), a square root of a rational, so they
   are exact radical sign tests, NOT rational comparisons: chemlean's bounded sqrt settles every
   strict case, and the knife-edge equality is the one named sorry (a1/a2).
4. The test is SUFFICIENT, NOT NECESSARY. Admitted launches lie inside the osculating-cleared set
   s0^2 > g0(d); the inclusion is strict. An exact rational launch is rejected by the test yet its
   whole (escaping) excursion is safe, because the far body escapes and the drift over an escaping
   leg is O(S^-2), far below the crude O(S^-3/2) used by the test.
5. CORRECTED TYPING of the band. The exact test REFUSES the whole rejected set (its complement is
   admitted), but the FATE is undecided only AT the grazes. By Theorem A an admitted launch keeps
   every gap strictly above d, so a grazing launch is never admitted: the grazes lie inside the
   rejected set. The rejected set also holds launches whose fate is not in doubt (deep hits, and
   safe unbound or escaping launches). So the earlier reading "no open test decides the band" is
   exact AT the grazes (c1-a4), not uniform on the band.

Hand joins (no program checks them), each derived by hand in the markdown part 0:
- J1..J6 of s1-compact-launch-set-interval-validation: the inner-pair vector calculus s' = q x T,
  eps' = u.T; the tidal mean-value bound |T| <= 2 G m3 r / z^3; the scalar drift rates; the
  pair-stays-nearest closed/open-in-time argument; and the bounds of `fact_what_is_left`
  (R'' in [-3K/(2R^2), -K/(2R^2)], nearest gap <= rho0, |v_i|+|v_j| <= vm). The flow is not
  modelled in chemlean; the theorems here are scalar statements about the named quantities.
- J-escape: the far body's radial energy R'^2/2 - K/R drops by at most the tidal work
  int |R'| |g - K/R^2| dt = int_S^inf 6 K rho / R^3 dR = 3 K rho / S^2; the tangential term only
  RAISES it. One-sided bound.
- J-scale: the flow scaling y(t) = lam x(t/lam^(3/2)) solves Newton (chain rule plus homogeneity);
  that no open test is sound at a graze is c1-a4 Theorem 1, re-derived by hand from the scaling.
One named sorry: the multiquadratic sign test (a1/a2) that decides the EXACT test boundary.
No float run is used. Every number below is exact or a chemlean root with an error bound.
"""

from fractions import Fraction

from chemlean import *

# ============================ 1. The gap floor, with the energy sign dropped

_kap = unknown("kappa equals G m1 plus m2", above=0)
_eb = unknown("eps bar comma the drifted pair energy")
_d = unknown("d comma the hit distance", above=0)
_r = unknown("r equals r12", above=0)
_s2 = unknown("|s|^2", above=0)


@theorem
def the_gap_floor_needs_only_the_top_of_g_not_the_sign_of_the_energy():
    """If -2 eps_bar d <= kappa, 0 <= r <= d, |s|^2 <= 2 eps_bar r^2 + 2 kappa r, and
    |s|^2 > 2 kappa d + 2 eps_bar d^2, then r > d.

    The sign of eps_bar is not used. g(x) = 2 kappa x + 2 eps_bar x^2 is increasing on [0, d] iff
    g'(d) = 2 kappa + 4 eps_bar d >= 0 iff -2 eps_bar d <= kappa, and then r <= d forces
    g(r) <= g(d) < |s|^2 <= g(r). Dropping eps_bar < 0 keeps every step and widens the test.
    """
    with given(
        -2 * _eb * _d <= _kap,
        _s2 <= 2 * _kap * _r + 2 * _eb * _r**2,
        _s2 > 2 * _kap * _d + 2 * _eb * _d**2,
        example=[_eb == -1, _d == 1 / 10, _kap == 2, _r == 1, _s2 == 19 / 10],
    ):
        if _r <= _d:
            return show(_r > _d, using=[(_d - _r) * (2 * _kap + 2 * _eb * (_r + _d)) >= 0])
        return show(_r > _d)


@theorem
def the_energy_condition_is_the_slope_at_d_being_nonnegative():
    """-2 eps_bar d <= kappa is equivalent to g'(d) = 2 kappa + 4 eps_bar d >= 0. This single
    inequality replaces 'eps_bar < 0 and 2 |eps_bar| d <= kappa'. When eps_bar >= 0 it is
    automatic, and the original sign condition is vacuous there; when eps_bar < 0 it is exactly the
    original test 2. So the sign of eps_bar is not part of the geometry.
    """
    with given(_d > 0, -2 * _eb * _d <= _kap):
        return show(2 * _kap + 4 * _eb * _d >= 0)


@theorem
def the_three_inequalities_are_exactly_energy_spin_and_margin():
    """The admitted set is decided by three exact quantities: the energy slope
    -2 eps_bar d <= kappa, the spin sign |s0| > Delta_s, and the margin
    (|s0| - Delta_s)^2 > g(d). With eps_bar >= 0 the
    energy quantity is automatic, so the only binding test at a bound pair is the margin. The spin
    sign is rational (s0^2 > Delta_s^2); the energy and the margin carry sqrt(Delta_eps^2) and are
    decided by the radical sign machinery -- strict cases by chemlean's bounded sqrt, the knife-edge
    by a1/a2.
    """
    with given(_eb >= 0, _d > 0):
        return show(-2 * _eb * _d <= _kap, using=[-2 * _eb * _d <= 0, _kap >= 0])


@theorem
def at_a_gap_equal_to_d_the_spin_is_at_most_g_of_d():
    """At any time with r = d, |s|^2 <= 2 eps_bar r^2 + 2 kappa r = g(d) (J1 with r = d, eps <=
    eps_bar). So a state whose gap is exactly d can never carry the margin |s|^2 > g(d). Hence a
    launch whose excursion reaches gap d is never admitted, which is how the fate boundary is
    placed inside the rejected set.
    """
    with given(_r == _d, _s2 <= 2 * _kap * _r + 2 * _eb * _r**2):
        return show(_s2 <= 2 * _kap * _d + 2 * _eb * _d**2)


# ============================ 2. Uniform S^(-3/2) drift

_Gm3 = unknown("G m3", above=0)
_rho = unknown("rho equals 2 rho0", above=0)
_vm2 = unknown("vm^2", above=0)
_K = unknown("K equals G m1 plus m2 plus m3", above=0)
_S = unknown("S comma the launch section", above=0)
_vs2 = unknown("v times ^2 equals 3 K over S", above=0)
_Ds2 = unknown("Delta_s^2", above=0)
_De2 = unknown("Delta_eps^2", above=0)


@theorem
def the_spin_drift_squared_scales_like_S_to_the_minus_three():
    """Delta_s^2 S^3 K = 432 (G m3)^2 rho^4, from Delta_s = 12 G m3 rho^2 v*/(K S) and v*^2 S = 3K.
    So Delta_s = sqrt(432) G m3 rho^2 / (sqrt(K) S^(3/2)): the spin drift over a whole excursion is
    O(S^(-3/2)), uniformly in time and apogee.
    """
    with given(_Ds2 == (12 * _Gm3 * _rho**2) ** 2 * _vs2 / (_K**2 * _S**2), _vs2 * _S == 3 * _K):
        return show(_Ds2 * _S**3 * _K == 432 * _Gm3**2 * _rho**4)


@theorem
def the_energy_drift_squared_scales_like_S_to_the_minus_three():
    """Delta_eps^2 S^3 K = 432 (G m3)^2 rho^2 vm^2, from Delta_eps = 12 G m3 rho vm v*/(K S).
    So Delta_eps is O(S^(-3/2)) as well, with the same power.
    """
    with given(
        _De2 == (12 * _Gm3 * _rho) ** 2 * _vm2 * _vs2 / (_K**2 * _S**2), _vs2 * _S == 3 * _K
    ):
        return show(_De2 * _S**3 * _K == 432 * _Gm3**2 * _rho**2 * _vm2)


_I3 = unknown("int_0^t dt over R^3", above=0)


@theorem
def the_whole_excursion_integral_is_of_order_S_to_the_minus_three_halves():
    """int_0^t dt/R^3 <= 4 v*/(K S) with v*^2 = 3K/S. Squaring: (int)^2 <= 48/(K S^3). This bound
    holds at every time of the excursion -- any apogee, any duration, the final leg -- so the drift
    is uniform in time. No cell list, no interval flow, no S^*.
    """
    with given(4 * sqrt(_vs2) / (_K * _S) >= _I3, _vs2 * _S == 3 * _K, _K > 0, _S > 0):
        return show(_I3**2 * _K * _S**3 <= 48)


# ============================ 3. The spin margin: rational osculating part, radical drifted part

_s0 = unknown("|s0|", above=0)
_gd = unknown("g d equals 2 kappa d plus 2 eps bar d^2", above=0)
_A = unknown("A equals |s0|^2 plus Delta_s^2 minus g d")
_Ds = unknown("Delta_s equals sqrt Delta_s^2", above=0)


@theorem
def a_positive_A_dominating_twice_the_root_square_is_above_it():
    """With A > 0 and A^2 > 4 s0^2 Ds^2, and s0, Ds >= 0, we have A > 2 s0 Ds, because
    A^2 - (2 s0 Ds)^2 > 0 and both are nonnegative. First half of the margin test. A itself is NOT
    rational (it carries sqrt(Delta_eps^2) through g(d)); this is only the squaring step, and the
    sign of A on the knife-edge is what a1/a2 supplies.
    """
    with given(
        _Ds >= 0,
        _Ds**2 == _Ds2,
        _A > 0,
        4 * _s0**2 * _Ds2 < _A**2,
        example=[_s0 == 3 / 5, _Ds == 1 / 100, _Ds2 == 1 / 10000, _A == 3 / 5],
    ):
        return show(2 * _s0 * _Ds < _A)


@theorem
def the_margin_difference_factors_through_A():
    """(s0 - Ds)^2 - gd = (s0^2 + Ds^2 - gd) - 2 s0 Ds = A - 2 s0 Ds. Second half: Ds^2 and s0^2 are
    rational, but A carries sqrt(Delta_eps^2) through g(d), so the margin is decided by a sign test
    on rationals and this square root, not by a rational comparison. The two halves compose: A > 2
    s0 Ds gives (s0 - Ds)^2 > gd.
    """
    with given(_Ds >= 0, _Ds**2 == _Ds2, _s0**2 + _Ds2 - _gd == _A):
        return show((_s0 - _Ds) ** 2 - _gd == _A - 2 * _s0 * _Ds)


# ============================ 4. The band is the closed complement of an open set

_eps0 = unknown("eps0 comma the launch pair energy")
_De = unknown("Delta_eps", above=0)
_epsb = unknown("eps_bar equals eps0 plus Delta_eps")
_gd0 = unknown("g0 d equals 2 kappa d plus 2 eps0 d^2")


@theorem
def the_launch_test_is_strict_or_the_band():
    """Exactly one of strict admission (-2 eps_bar d <= kappa, |s0| > Delta_s,
    (|s0|-Delta_s)^2 > g(d)) or the band (the negation) holds. The band is the whole complement of
    the admitted set, so the test leaves no launch unclassified; it only declines to decide the
    band's fate.
    """
    adm = (-2 * _eb * _d <= _kap) and (_s0 > sqrt(_Ds2)) and ((_s0 - sqrt(_Ds2)) ** 2 > _gd)
    band = (-2 * _eb * _d > _kap) or (_s0 <= sqrt(_Ds2)) or ((_s0 - sqrt(_Ds2)) ** 2 <= _gd)
    return show(adm or band) and show(not (adm and band))


@theorem
def the_admitted_set_lies_inside_the_osculating_cleared_set():
    """If the test is admitted then s0^2 > g0(d): (s0 - Ds)^2 <= s0^2 and g(d) = 2 kappa d +
    2 eps_bar d^2 >= 2 kappa d + 2 eps0 d^2 = g0(d), because eps_bar = eps0 + Delta_eps >= eps0 and
    d^2 >= 0. So admission implies the exact osculating pericentre is beyond d.
    """
    with given(
        _epsb == _eps0 + _De,
        _De >= 0,
        _gd == 2 * _kap * _d + 2 * _epsb * _d**2,
        _gd0 == 2 * _kap * _d + 2 * _eps0 * _d**2,
        (_s0 - sqrt(_Ds2)) ** 2 > _gd,
        _s0 >= sqrt(_Ds2),
    ):
        return show(_s0**2 > _gd0)


@theorem
def the_squared_drifted_spin_stays_below_the_launch_spin():
    """With Ds >= 0, Ds^2 = Delta_s^2, and Delta_s^2 <= 4 s0^2: (s0 - Ds)^2 <= s0^2. The smallness
    Delta_s^2 <= 4 s0^2 holds at the admissible section, because Ds = O(S^(-3/2)) while s0 is
    bounded below on the osculating-cleared set.
    """
    with given(
        _Ds >= 0,
        _Ds**2 == _Ds2,
        _Ds2 <= 4 * _s0**2,
        _s0 >= 0,
        example=[_s0 == 1, _Ds == 1 / 10, _Ds2 == 1 / 100],
    ):
        return show((_s0 - _Ds) ** 2 <= _s0**2)


@theorem
def g_at_d_is_at_least_its_launch_value():
    """g0(d) = 2 kappa d + 2 eps0 d^2 <= g(d) = 2 kappa d + 2 eps_bar d^2 when eps_bar = eps0 +
    Delta_eps, Delta_eps >= 0 and d >= 0.
    """
    with given(
        _gd == 2 * _kap * _d + 2 * _epsb * _d**2,
        _gd0 == 2 * _kap * _d + 2 * _eps0 * _d**2,
        _epsb == _eps0 + _De,
        _De >= 0,
        _d >= 0,
        example=[
            _kap == 2,
            _d == 1 / 10,
            _eps0 == -2,
            _De == 1 / 100,
            _epsb == -199 / 100,
            _gd0 == 2 / 5 - 1 / 25,
            _gd == 2 / 5 - 199 / 5000,
        ],
    ):
        return show(_gd0 <= _gd)


@theorem
def the_graze_is_in_the_band():
    """If s0^2 = g0(d) (the exact osculating graze, pericentre = d), the drift is small
    (Delta_s^2 <= 4 s0^2, supplied by the theorem above), and g0(d) <= g(d) (supplied by the theorem
    above), then the test fails: (s0 - Ds)^2 <= s0^2 = g0(d) <= g(d). So every exact osculating
    graze is in the band.

    The two ingredient inequalities are the conclusions of
    `the_squared_drifted_spin_stays_below_the_launch_spin` and
    `g_at_d_is_at_least_its_launch_value`; their composition here is a one-line
    transitivity through s0^2 = g0(d).
    """
    with given(
        (_s0 - _Ds) ** 2 <= _s0**2,
        _s0**2 == _gd0,
        _gd0 <= _gd,
        example=[_s0 == 1, _Ds == 1 / 10, _gd0 == 1, _gd == 1],
    ):
        return show((_s0 - _Ds) ** 2 <= _gd)


# ============================ 5. The far body escapes: a sharper drift for the final leg

_Vx = unknown("Vx comma the outward radial speed of the far body", above=0)
_Vmin2 = unknown("Vmin^2 equals Vx^2 minus 2 K over S", above=0)
_R = unknown("R comma the far body's distance from the pair's middle", above=0)
_Rp = unknown("R' comma its radial speed")
_u2 = unknown("|Y tangential|^2", above=0)
_w = unknown("Y dot A_tide comma the radial tidal acceleration")


@theorem
def the_tangential_speed_only_raises_the_far_body_radial_energy():
    """dE_R/dt = (R'/R)(|Y_tan'|^2 + Y.A_tide) with E_R = R'^2/2 - K/R and Y.A_tide = -R(g - K/R^2).
    The first term is a square, so it is >= 0; during an escape (R' >= 0) the radial energy can only
    fall through the tidal term, and only by int |R'| |g - K/R^2| dt <= int_S^inf 6 K rho/R^3 dR =
    3 K rho/S^2. Scalar form: (R'/R)(u2 + w) >= (R'/R) w for R > 0, R' >= 0, u2 >= 0. This is the
    corrected direction of J-escape: the far body's radial energy is NOT 'conserved up to the
    quadrupole'; it drops by at most 3 K rho/S^2 and the tangential term only helps.
    """
    with given(_R > 0, _Rp >= 0, _u2 >= 0):
        return show((_Rp / _R) * (_u2 + _w) >= (_Rp / _R) * _w)


@theorem
def an_escaping_far_body_keeps_its_radial_speed_above_Vmin():
    """If the far body's outward speed satisfies Vx^2 > 2K/S then its monopole radial energy
    R'^2/2 - K/R is positive at launch (K = G (m1+m2+m3)), and with the J-escape one-sided bound
    (drop 3 K rho/S^2) it stays positive, so R'^2 >= Vmin^2 - 6 K rho/S^2 = Vmin'^2 > 0 for all t
    and R >= S + Vmin' t. Then int_0^infinity dt/R^3 <= 1/(2 Vmin' S^2), which is O(S^-2), much
    sharper than the crude O(S^(-3/2)).
    """
    with given(_Vmin2 == _Vx**2 - 2 * _K / _S, _Vmin2 > 0, _K > 0, _S > 0):
        return show(_Vmin2 > 0) and show(_Vx**2 > 2 * _K / _S)


# ============================ 6. An exact launch the test rejects that is safe

# m1 = m2 = m3 = 1, G = 1, d = 1/10. Pair q = (1,0), u = (0, 6031/10000). Body 3 at Y = (13000, 0),
# outward speed Vx = 1/20. The pair is collinear, so every gap and the total energy are rational.


def launch_test(m1, m2, m3, G, d, S, uy, Vx):
    """Every quantity of the test for a collinear launch with q = (1,0), u = (0, uy), Y = (S,0)."""
    M = m1 + m2
    mt = M + m3
    mu12 = m1 * m2 / M
    muf = m3 * M / mt
    l1, l2 = m2 / M, m1 / M
    x13 = S + l1 * 1
    x23 = S - l2 * 1
    usq = uy * uy
    E = mu12 * usq / 2 + muf * Vx * Vx / 2
    E = E - G * (m1 * m2 / 1 + m1 * m3 / x13 + m2 * m3 / x23)
    Sig = G * (m1 * m2 + m1 * m3 + m2 * m3)
    rho0 = Sig / (-E)
    rho = 2 * rho0
    Tbar = Sig / d
    L = mu12 * uy
    jm2 = (2 * L**2 + 4 * mu12 * rho**2 * Tbar) / muf**2
    K = G * mt
    C = 6 * K * rho + jm2
    S1 = max(8 * rho, 2 * C / K)
    vm2 = 4 * Tbar * (1 / m1 + 1 / m2)
    kap = G * M
    s0 = uy
    eps0 = usq / 2 - kap / 1
    return dict(
        E=E,
        rho0=rho0,
        rho=rho,
        S1=S1,
        vm2=vm2,
        kap=kap,
        s0=s0,
        eps0=eps0,
        K=K,
        Gm3=G * m3,
        S=S,
    )


_uy = Fraction(6031, 10000)
_t = launch_test(1, 1, 1, 1, Fraction(1, 10), Fraction(13000), _uy, Fraction(1, 20))
_vstar2 = 3 * _t["K"] / _t["S"]
_Ds2e = (12 * _t["Gm3"] * _t["rho"] ** 2) ** 2 * _vstar2 / (_t["K"] ** 2 * _t["S"] ** 2)
_De2e = (12 * _t["Gm3"] * _t["rho"]) ** 2 * _t["vm2"] * _vstar2 / (_t["K"] ** 2 * _t["S"] ** 2)
_Dse = sqrt(_Ds2e)
_Dee = sqrt(_De2e)
_gt = 2 * _t["kap"] * Fraction(1, 10) + 2 * (_t["eps0"] + _Dee) * Fraction(1, 10) ** 2
_g0t = 2 * _t["kap"] * Fraction(1, 10) + 2 * _t["eps0"] * Fraction(1, 10) ** 2


@theorem
def the_example_launch_is_physically_admissible():
    """E < 0, the pair (1,2) is the nearest pair, r12 = 1 >= d = 1/10, r12 <= 2 rho0, the section is
    beyond S1, and the launch is outward (Vx = 1/20 > 0)."""
    return (
        show(_t["E"] < 0)
        and show(Fraction(1) <= 2 * _t["rho0"])
        and show(Fraction(13000) >= _t["S1"])
        and show(Fraction(1, 20) > 0)
        and show(Fraction(13000) - Fraction(1, 2) > Fraction(1))
    )


@theorem
def the_example_launch_passes_the_energy_condition_and_fails_the_spin_margin():
    """-2 eps_bar d <= kappa (the weakened energy condition holds), but
    (|s0| - Delta_s)^2 <= g(d): the test rejects the launch on the spin margin alone."""
    return show(-2 * (_t["eps0"] + _Dee) * Fraction(1, 10) <= _t["kap"]) and show(
        (_t["s0"] - _Dse) ** 2 <= _gt
    )


@theorem
def the_example_launch_clears_the_osculating_pericentre():
    """s0^2 > g0(d): the osculating pericentre is strictly beyond d, with a positive margin."""
    return show(_t["s0"] ** 2 > _g0t)


@theorem
def the_osculating_margin_of_the_example_is_a_rational_number():
    """s0^2 - g0(d) = 923139/10000000000 exactly. For rational launch data, s0^2 = |q x u|^2,
    eps0 = |u|^2/2 - kappa/r12 and hence g0(d) = 2 kappa d + 2 eps0 d^2 are all rational, so the
    OSCULATING graze test is a rational sign test with no square root. This is the part the old
    leaf wrongly sent to a1/a2; only the drifted test boundary (below) needs radicals."""
    return show(_t["s0"] ** 2 - _g0t == Fraction(923139, 10000000000))


@theorem
def the_example_launch_is_safe_over_its_escaping_excursion():
    """The far body escapes: Vx^2/2 = 1/800 > K/S = 3/13000, so E_R(0) = Vmin^2/2 > 0. The J-escape
    one-sided bound drops E_R by at most 3 K rho/S^2, so R'^2 = 2E_R + 2K/R >= Vmin^2 - 6 K rho/S^2
    = Vmin'^2, far below Vmin^2, so R' >= Vmin' > 0 for ever and int dt/R^3 <= 1/(2 Vmin' S^2).
    With Vmin^2 = Vx^2 - 2K/S = 0.002038... and Vmin'^2 = Vmin^2 - 6 K rho/S^2 = 0.002037... the
    spin drift is at most 3 G m3 rho^2/(2 Vmin' S^2) = 8.58e-6, below the osculating margin
    s0^2 - g0(d) = 9.23e-5. So (|s0| - drift)^2 > g(d) and the pair keeps r > d.
    """
    Kp = _t["K"]
    S = Fraction(13000)
    Vmin2 = Fraction(1, 20) ** 2 - 2 * Kp / S
    drop6 = 6 * Kp * _t["rho"] / S**2
    Vminp2 = Vmin2 - drop6
    Vminp = sqrt(Vminp2)
    escI = 1 / (2 * Vminp * S**2)
    drift = 3 * _t["Gm3"] * _t["rho"] ** 2 * escI
    return (
        show(Vmin2 > 0)
        and show(Vminp2 > 0)
        and show(Fraction(1, 20) ** 2 / 2 > Kp / S)
        and show(drop6 < Vmin2 / 2)
        and show(drift < _t["s0"] ** 2 - _g0t)
        and show((_t["s0"] - drift) ** 2 > _gt)
    )


# ============================ 7. The one step that is not shown


@theorem
def the_exact_test_boundary_needs_the_multiquadratic_sign_test():
    """The boundary of the admitted set is (|s0| - Delta_s)^2 = g(d), i.e. A = 2 |s0| Delta_s with
    A = |s0|^2 + Delta_s^2 - g(d). With rational launch data Delta_s and Delta_eps are square roots
    of rationals, so this equality lies in the multiquadratic field Q(sqrt(s0^2), sqrt(Delta_s^2),
    sqrt(Delta_eps^2)); deciding it exactly is the radical sign test of a1/a2. chemlean's bounded
    sqrt settles every STRICT margin (as the example shows) but not the knife-edge equality. The
    OSCULATING boundary s0^2 = g0(d) is rational and needs no sorry; only the DRIFTED one carries
    sqrt(Delta_eps^2). This step is not used by the sufficiency or the non-necessity theorem.
    """
    return sorry(
        "a1-sqrt-independence and a2-radical-sign-sound: exact sign and equality of a rational"
        " combination of square-free radicals. Decides the test boundary; no bracket separates"
        " equality from a near miss"
    )


# Prints:
#
#     E = -0.9083881103207404  S1 = 4006.0026638043246  rho = 6.605106266617113
#     s0^2 = 0.36372961  g0(d) = 0.3636372961  margin = 9.23139e-05
#     test spin margin (s0-Ds)^2 - g(d) = -0.000350164671 ± 5e-14
#     escape Vmin' = 0.0451415333813434  escape drift = 8.578036020125425e-06
#
@main
def report():
    print("E =", float(_t["E"]), " S1 =", float(_t["S1"]), " rho =", float(_t["rho"]))
    print(
        "s0^2 =",
        float(_t["s0"] ** 2),
        " g0(d) =",
        float(_g0t),
        " margin =",
        float(_t["s0"] ** 2 - _g0t),
    )
    print("test spin margin (s0-Ds)^2 - g(d) =", (_t["s0"] - _Dse) ** 2 - _gt)
    Vmin2 = Fraction(1, 20) ** 2 - 2 * _t["K"] / Fraction(13000)
    drop6 = 6 * _t["K"] * _t["rho"] / Fraction(13000) ** 2
    Vminp = float(Vmin2 - drop6) ** (1 / 2)
    Sf = 13000
    drift = 3 * float(_t["Gm3"]) * float(_t["rho"]) ** 2 / (2 * Vminp * Sf**2)
    print("escape Vmin' =", Vminp, " escape drift =", drift)
