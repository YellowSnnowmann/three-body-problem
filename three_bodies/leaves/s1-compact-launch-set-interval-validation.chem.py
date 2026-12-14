"""Leaf S1: a launch with a spin margin keeps every gap over its whole excursion, from S1 on.

The missing idea. The tidal drift of the inner pair over a whole excursion beyond a section S is
bounded by a constant times int dt / R^3, and that integral is at most 4 sqrt(3 K / S) / (K S) for
every excursion: any apogee, any time spent, and the final leg with no return as well. It needs
only the bound R'' <= -K / (2 R^2) of `fact_what_is_left`, valid for R >= S1. No 10^12, no
note 87, no interval integration of the middle region. What is left is a launch test on one exact
state, and a grazing band of launches that the test cannot admit.

Hand joins (no program checks them), each named in the md, part 0:
- J1. Vector calculus: s' = q x T and eps' = u . T for the inner pair, |s'| <= r |T|,
  |eps'| <= |u| |T|, and |s| <= r |u|, |u|^2 = 2 eps + 2 kappa / r.
- J2. The tidal bound |T| <= 2 G m3 r / z^3 with z the least distance from body 3 to the segment
  from body 1 to body 2 (mean value theorem, |D(z / |z|^3)| = 2 / |z|^3).
- J3. From |x(t) - x(0)| to a scalar with that rate: |s(t) - s0| and |eps(t) - eps0| grow no
  faster than the bounds on |s'| and |eps'|. The `lasts` theorems below are about the scalars.
- J4. The pair stays nearest (open and closed set in time), and the first failure argument that
  turns the bounds under "every gap >= d so far" into bounds on the whole excursion.
- J5. The unknowns of one theorem stand for the same quantity in the next one.
- J6. The bounds of `fact_what_is_left.chem.py`: for R >= S1, -3K/(2R^2) <= R'' <= -K/(2R^2);
  nearest gap <= rho0 = Sigma / |E|; |v_i| + |v_j| <= vm while every gap is >= d. The last is
  the middle line of the proof of `a_distance_has_a_top_speed` (which states only |r_ij'| <= vm).
"""

from chemlean import *

# --- 1. The radial motion: speeds and the integrals of 1 / R^2 and 1 / R^3. ---

_K = unknown("K equals G m1 plus m2 plus m3", above=0)
_S = unknown("S comma the launch section comma S more equals S1", above=0)
_R = unknown("R")
_v = unknown("R'")
_acc = unknown("R''")
_v0 = unknown("R' at launch")
_I2 = unknown("int dt over R^2")
_I3 = unknown("int dt over R^3")
_Phi0 = unknown("R'^2 over 2 minus 3 K over 2 R at a start")
_motion = [(_R, _v), (_v, _acc)]


@theorem
def going_out_the_speed_squared_falls_at_most_as_a_fall_from_infinity():
    """While R' >= 0 and R'' >= -3K/(2R^2): R'^2/2 - 3K/(2R) never falls below its start.

    Its rate is R' (R'' + 3K/(2R^2)) >= 0. At the turn, R' = 0, so v0^2 / 2 <= 3K/(2S) - 3K/(2Rmax).
    """
    with given(_R > 0, _S > 0):
        return lasts(
            _motion,
            always=[],
            never_falls=[_v**2 / 2 - 3 * _K / (2 * _R) >= _Phi0],
            throughout=[_R >= _S, _v >= 0, _v * (_acc + 3 * _K / (2 * _R**2)) >= 0],
        )


@theorem
def coming_in_the_speed_squared_grows_at_most_as_a_fall_from_infinity():
    """While R' <= 0 and R'' >= -3K/(2R^2): R'^2/2 - 3K/(2R) never rises.

    Its rate is R' (R'' + 3K/(2R^2)) <= 0. From the turn (R' = 0, R = Rmax >= S) it starts at
    -3K/(2 Rmax) <= 0, so R'^2 <= 3K/R <= 3K/S while R >= S.
    """
    with given(_R > 0, _S > 0):
        return lasts(
            _motion,
            always=[],
            never_falls=[-(_v**2 / 2 - 3 * _K / (2 * _R)) >= -_Phi0],
            throughout=[_R >= _S, _v <= 0, _v * (_acc + 3 * _K / (2 * _R**2)) <= 0],
        )


_vs = unknown("v times equals sqrt 3 K over S", above=0)
_vr = unknown("|R'| on the way in")
_W = unknown("W equals R' 0 minus R' t")


@theorem
def the_drop_of_R_prime_is_at_most_two_v_star_with_a_turn():
    """With a turn: v0 <= v*, and |R'(t)| <= v* on the way in, so W = v0 + |R'(t)| <= 2 v*."""
    with given(_v0 >= 0, _vr >= 0, _v0**2 <= _vs**2, _vr**2 <= _vs**2, _W == _v0 + _vr):
        return show(_W <= 2 * _vs)


_vt = unknown("R' t more equals 0 comma no turn yet")


@theorem
def the_drop_of_R_prime_is_at_most_v_star_without_a_turn():
    """With no turn by time t: R'(t) >= 0 and v0^2 - R'(t)^2 <= 3K/S = v*^2. Then W <= v*.

    Every v0 is allowed, a fast launch too. That is the case of a final leg with no return.
    """
    with given(_vt >= 0, _v0 >= _vt, _v0**2 - _vt**2 <= _vs**2, _W == _v0 - _vt):
        return show(_W <= _vs, using=[(_v0 - _vt) * (_v0 + _vt) >= (_v0 - _vt) ** 2])


@theorem
def R_prime_plus_half_K_times_int_dt_over_R_squared_never_rises():
    """While R'' <= -K/(2R^2): v0 - R' - (K/2) int dt/R^2 never falls below 0.

    So int_0^t dt / R^2 <= 2 W(t) / K, at every time of the excursion.
    """
    with given(_R > 0, _S > 0):
        return lasts(
            [(_R, _v), (_v, _acc), (_I2, 1 / _R**2)],
            always=[],
            never_falls=[_v0 - _v - _K * _I2 / 2 >= 0],
            throughout=[_R >= _S, _acc <= -_K / (2 * _R**2)],
        )


@theorem
def int_dt_over_R_cubed_is_at_most_int_dt_over_R_squared_over_S():
    """While R >= S: int dt/R^3 <= (1/S) int dt/R^2, both from 0."""
    with given(_R > 0, _S > 0):
        return lasts(
            [(_R, _v), (_I2, 1 / _R**2), (_I3, 1 / _R**3)],
            always=[],
            never_falls=[_I2 - _S * _I3 >= 0],
            throughout=[_R >= _S],
        )


@theorem
def int_dt_over_R_cubed_over_a_whole_excursion():
    """int dt / R^3 <= 4 v* / (K S), with v*^2 = 3 K / S. No apogee and no duration in it."""
    with given(_K * _I2 <= 2 * _W, _W <= 2 * _vs, _S * _I3 <= _I2):
        return show(_I3 <= 4 * _vs / (_K * _S))


# --- 2. The tidal pull on the pair, and the drift of its spin and energy. ---

_rho = unknown("rho equals 2 rho0", above=0)
_z = unknown("least distance from body 3 to the pair's segment", above=0)
_r = unknown("r equals r12", above=0)


@theorem
def body_three_is_at_least_seven_eighths_of_R_from_the_pair():
    """If R >= 8 rho and r <= rho: every point of the segment is within r of the middle, so
    z >= R - r >= 7 R / 8. Then 2 / z^3 <= 2 (8/7)^3 / R^3 <= 3 / R^3."""
    with given(_R >= 8 * _rho, _r <= _rho, _z >= _R - _r):
        return show(_z >= 7 * _R / 8) and 2 * (8 / 7) ** 3 <= 3


_Gm3, _kap = unknown("G m3", above=0), unknown("kappa equals G m1 plus m2", above=0)
_vm = unknown("vm", above=0)
_ds, _de = unknown("|s t minus s0|"), unknown("|eps t minus eps0|")


@theorem
def the_spin_drifts_by_at_most_three_G_m3_rho_squared_int_dt_over_R_cubed():
    """|s'| <= r |T| <= 3 G m3 r^2 / R^3 <= 3 G m3 rho^2 / R^3 (J1, J2, J3)."""
    with given(_R > 0, _S > 0):
        return lasts(
            [(_R, _v), (_I3, 1 / _R**3), (_ds, 3 * _Gm3 * _rho**2 / _R**3)],
            always=[],
            never_falls=[3 * _Gm3 * _rho**2 * _I3 - _ds >= 0],
            throughout=[_R >= _S],
        )


@theorem
def the_energy_drifts_by_at_most_three_G_m3_rho_vm_int_dt_over_R_cubed():
    """|eps'| <= |u| |T| <= vm 3 G m3 rho / R^3, as |u| <= |v1| + |v2| <= vm (J1, J2, J3, J6)."""
    with given(_R > 0, _S > 0):
        return lasts(
            [(_R, _v), (_I3, 1 / _R**3), (_de, 3 * _Gm3 * _rho * _vm / _R**3)],
            always=[],
            never_falls=[3 * _Gm3 * _rho * _vm * _I3 - _de >= 0],
            throughout=[_R >= _S],
        )


_Ds, _De = unknown("Delta s", above=0), unknown("Delta eps", above=0)


@theorem
def the_drifts_over_a_whole_excursion():
    """Delta s = 12 G m3 rho^2 v* / (K S), Delta eps = 12 G m3 rho vm v* / (K S) bound them.

    And Delta s^2 S^3 K = 432 (G m3)^2 rho^4: the drift falls as S^(-3/2).
    """
    with given(
        _I3 <= 4 * _vs / (_K * _S),
        _ds <= 3 * _Gm3 * _rho**2 * _I3,
        _de <= 3 * _Gm3 * _rho * _vm * _I3,
        _Ds == 12 * _Gm3 * _rho**2 * _vs / (_K * _S),
        _De == 12 * _Gm3 * _rho * _vm * _vs / (_K * _S),
        _vs**2 * _S == 3 * _K,
    ):
        return (
            show(_ds <= _Ds)
            and show(_de <= _De)
            and show(_Ds**2 * _S**3 * _K == 432 * _Gm3**2 * _rho**4)
        )


# --- 3. From spin and energy to the gap. ---

_d = unknown("d", above=0)
_s2 = unknown("|s|^2", above=0)
_eb = unknown("eps bar")


@theorem
def a_pair_with_this_spin_and_energy_is_more_than_d_apart():
    """|s|^2 <= r^2 |u|^2 = 2 eps r^2 + 2 kappa r <= g(r) = 2 kappa r + 2 eps_bar r^2 (J1).

    If eps_bar < 0, 2 |eps_bar| d <= kappa and |s|^2 > g(d), then r > d. For g rises on
    [0, kappa / (2 |eps_bar|)], which holds d. For a Kepler pair g(d) = kappa d (2 - d / a): it
    is the exact test that the pericentre is beyond d. Nothing is lost here but the drift.
    """
    with given(
        _eb < 0,
        -2 * _eb * _d <= _kap,
        _s2 <= 2 * _kap * _r + 2 * _eb * _r**2,
        _s2 > 2 * _kap * _d + 2 * _eb * _d**2,
        example=[_eb == -1, _d == 1 / 10, _kap == 2, _r == 1, _s2 == 19 / 10],
    ):
        if _r <= _d:
            # In this case the given facts cannot all hold, so r > d follows from them.
            return show(_r > _d, using=[(_d - _r) * (2 * _kap + 2 * _eb * (_r + _d)) >= 0])
        return show(_r > _d)


_s0, _st = unknown("|s0|", above=0), unknown("|s t |", above=0)


@theorem
def the_spin_at_any_time_is_at_least_its_launch_value_less_the_drift():
    """|s(t)| >= |s0| - Delta s, so |s(t)|^2 >= (|s0| - Delta s)^2 if |s0| > Delta s."""
    with given(_st >= _s0 - _Ds, _s0 > _Ds):
        return show(_st**2 >= (_s0 - _Ds) ** 2)


_rho0 = unknown("rho0", above=0)
_r13 = unknown("r13 or r23", above=0)


@theorem
def the_other_two_gaps_are_far_above_d():
    """r13 >= R - r12 >= 8 rho - rho0 = 15 rho0, and d <= r12(0) <= rho0 (the launch is no hit).

    So r13 and r23 > d with room. Also both > rho0, so the nearest gap, which is <= rho0, is r12:
    the pair cannot change during the excursion (J4).
    """
    with given(_rho == 2 * _rho0, _R >= 8 * _rho, _r <= _rho0, _r13 >= _R - _r, _d <= _rho0):
        return show(_r13 >= 15 * _rho0) and show(_r13 > _d) and show(_r13 > _rho0)


# --- 4. The launch test, on one exact example. ---
# An exact launch: m1 = m2 = m3 = 1, G = 1, d = 1/10. Pair q = (1, 0), u = q' = (0, 7/5), its middle
# at rest at the origin; body 3 at Y = (S, 0) with Y' = (1/100, 0). Collinear, so r13 = S + 1/2 and
# r23 = S - 1/2 are rational and so is everything below except the roots.


def launch_test(m1, m2, m3, G, d, S, q, u, V):
    """Every quantity of the test, from an exact launch on the x axis with Y = (S, 0)."""
    M = m1 + m2
    mt = M + m3
    mu12, muf = m1 * m2 / M, m3 * M / mt
    l1, l2 = m2 / M, m1 / M
    r12sq = q[0] ** 2 + q[1] ** 2
    # r12 = 1 in the example; stated, then checked below.
    r12 = 1
    x13 = (S + l1 * q[0], l1 * q[1])
    x23 = (S - l2 * q[0], -l2 * q[1])
    usq = u[0] ** 2 + u[1] ** 2
    E = mu12 * usq / 2 + muf * (V[0] ** 2 + V[1] ** 2) / 2
    E = E - G * (m1 * m2 / r12 + m1 * m3 / x13[0] + m2 * m3 / x23[0])
    Sig = G * (m1 * m2 + m1 * m3 + m2 * m3)
    rho0 = Sig / (-E)
    rho = 2 * rho0
    Tbar = Sig / d
    L = mu12 * (q[0] * u[1] - q[1] * u[0]) + muf * (S * V[1] - 0 * V[0])
    jm2 = (2 * L**2 + 4 * mu12 * rho**2 * Tbar) / muf**2
    K = G * mt
    C = 6 * K * rho + jm2
    S1 = max(8 * rho, 2 * C / K)
    vm2 = 4 * Tbar * (1 / m1 + 1 / m2)
    kap = G * M
    s0 = q[0] * u[1] - q[1] * u[0]
    eps0 = usq / 2 - kap / r12
    return dict(
        r12sq=r12sq, x13=x13, x23=x23, E=E, rho0=rho0, rho=rho, S1=S1, vm2=vm2, kap=kap, s0=s0,
        eps0=eps0, K=K, Gm3=G * m3, V=V,
    )


_t = launch_test(1, 1, 1, 1, 1 / 10, 13000, (1, 0), (0, 7 / 5), (1 / 100, 0))
_vstar = sqrt(3 * _t["K"] / 13000)
_vmx = sqrt(_t["vm2"])
_Dsx = 12 * _t["Gm3"] * _t["rho"] ** 2 * _vstar / (_t["K"] * 13000)
_Dex = 12 * _t["Gm3"] * _t["rho"] * _vmx * _vstar / (_t["K"] * 13000)
_ebx = _t["eps0"] + _Dex

assert _t["r12sq"] == 1, "r12 = 1 as used"
assert _t["E"] < 0, "negative energy"
assert 1 <= 2 * _t["rho0"], "the pair (1,2) is within 2 rho0, and the launch is no hit: 1 >= d"
assert 13000 >= _t["S1"], "the launch section is beyond S1 of fact_what_is_left"
assert _t["V"][0] >= 0, "an outward launch"
assert _ebx < 0, "the pair stays bound over the whole excursion"
assert -2 * _ebx * (1 / 10) <= _t["kap"], "d is below the top of g"
assert _t["s0"] > _Dsx, "the spin cannot reach zero"
assert (_t["s0"] - _Dsx) ** 2 > 2 * _t["kap"] / 10 + 2 * _ebx / 100, "the spin margin holds"


@theorem
def launches_in_the_grazing_band():
    """A launch with (|s0| - Delta s)^2 <= g(d), or with eps0 + Delta eps >= 0, is not admitted.

    Its excursion is not certified here, and a hit may follow (the drift can have either sign).
    Either the margin of node M keeps launches out of the band (then pick S with Delta s below
    that margin, as Delta s ~ S^(-3/2)), or such a launch is decided another way.
    """
    return sorry("grazing_launch_band_outside_the_spin_margin")


# Prints:
#
#     S1 of the example launch: 12593.5
#     spin margin over the whole excursion: 1.577235713 ± 5e-10
#     Delta s: 0.001120013205 ± 2.3e-13
#     Delta eps: 0.001475197953 ± 4.8e-13
#
@main
def report():
    print(f"S1 of the example launch: {float(_t['S1']):.1f}")
    print("spin margin over the whole excursion:", (_t["s0"] - _Dsx) ** 2 - 2 * _t["kap"] / 10 - 2 * _ebx / 100)
    print("Delta s:", _Dsx)
    print("Delta eps:", _Dex)
