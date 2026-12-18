"""Lemma m2-band-transfer: what is shown, in exact arithmetic.

Joins by reading, and joins no program here checks (the md lists them with sources):
- J-sand. At every turn beyond S1 the sandwich 0.74 w <= u <= 1.01 w, w = B_k / R, holds. The
  Jacobi split and the tide bound are `jacobi_split` and `tide_is_small` of
  `m2-turn-margin-formula`, called below. The numbers of its section 3 are checked here
  (`the_turn_hypotheses_give_the_sandwich`, with its unknowns u, w, motion, tide, R, f, h, G, B_k
  and masses). Read: that u = w - motion + tide and motion = f h^2 / (2 R^2) are what
  `jacobi_split` and its theorems show at a turn; that the tide bound given there is T1 of
  `tide_is_small` at rho = R - r, r = |q|, which the theorem shows is allowed
  (0 < R - r <= R - alpha r, R - beta r); and the definitions f = m_k M_p / M, B_k = G m_k M_p,
  G M = G (m_i + m_j + m_k), w = B_k / R (section 1 of its md). The turn hypotheses R >= 8 r and
  R >= 2 h^2 / (G M) at every turn beyond S1 are shown since 2026-12-18 from `fact_what_is_left`
  by `the_turn_hypotheses_hold_at_every_turn_beyond_S1` (join J-turn).
- J-turn. At a turn beyond S1 the pair {i, j} is the near pair of `fact_what_is_left` section 2,
  so r is the least distance, and R, h, G M here are its R (the far body's distance from the
  pair's centre of mass), j (the far body's spin about that centre per unit of its reduced mass f)
  and K. S1 = max(8 rho, 2 C / K), C = 6 K rho + jm^2, rho = 2 rho0 is the explicit size named in
  the docstrings of `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` and
  `far_body_cannot_change`; beyond S1 is R >= S1. Then r <= rho0 at every moment
  (`the_nearest_pair_is_at_most_this_far`, `r_is_at_most_s_over_w`) and h^2 <= jm^2
  (`the_spin_of_the_far_body_is_bounded`), with the joins that `fact_what_is_left` lists for them,
  are the givens of `beyond_S1_the_size_gives_the_turn_hypotheses`: modus ponens, by reading.
- J-gate. The gate (1) of note 107 is only the arithmetic test K > max((A+B)^3, (A/2+B)^2 (4A+B)) at h = 1.
  That it forces y < t in the band, with l <= G0 and the binding bound for jk, is note 107
  sections 1 and 2, shown for every state in space by `m2-note-107-gate` (called below). Read are
  its joins J1 (its unknowns are note 107's state in Jacobi arrows), J2 (p, z and the other named
  unknowns are fixed by their equations) and J3 (modus ponens from its checked theorems). The
  example uses only the arithmetic test.
- J-orbit. That the explicit crossing state below lies on a safe orbit with an earlier turn of margin e is
  NOT shown. The program shows a state, not an orbit.
- J-O. Whether orbits with unbounded returns exist at negative energy is open (node O). Nothing is claimed.

What is shown here: (1) an exact state that has the gate and the equal-distance crossing but has negative
margin for the new pair; (2) the exact crossing identity for the two margins; (3) for the sandwich, a margin
bounded below along all turns is the same as turn radii bounded above.
Units: G = 1. No float is used.
"""

import random
from fractions import Fraction as Q

from totum import *

_turn = use("m2-turn-margin-formula")
_gate = use("m2-note-107-gate")
_left = use("../fact_what_is_left")
_joule = "kg m^2 s^-2"


# ---------------------------------------------------------------------------------------------------------
# Exact states on the equal-distance set r_ij = r_ik = 1. Bodies 0, 1, 2 are i, j, k.
# The half angle theta/2 has sin = 2ab/(a^2+b^2), cos = (a^2-b^2)/(a^2+b^2), so r_jk = 2 sin(theta/2) is
# rational and all three distances are rational. Then W is rational and every test below is exact.
# ---------------------------------------------------------------------------------------------------------
def positions(a, b):
    s = Q(2 * a * b, a * a + b * b)
    c = Q(a * a - b * b, a * a + b * b)
    return [(Q(0), Q(0)), (Q(1), Q(0)), (1 - 2 * s * s, 2 * s * c)], 2 * s  # x, r_jk


def dist2(x, p, q):
    return (x[p][0] - x[q][0]) ** 2 + (x[p][1] - x[q][1]) ** 2


def analyse(m, x, rjk, vv):
    """All quantities of the state. u_P is computed twice: from E_P - E directly, and from the far-body formula."""
    mi, mj, mk = m
    big_m = mi + mj + mk
    r = {(0, 1): Q(1), (0, 2): Q(1), (1, 2): rjk}
    vc = [sum(m[a] * vv[a][c] for a in range(3)) / big_m for c in range(2)]
    v = [(vv[a][0] - vc[0], vv[a][1] - vc[1]) for a in range(3)]
    kin = sum(m[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    pot = mi * mj / r[(0, 1)] + mi * mk / r[(0, 2)] + mj * mk / rjk
    energy = kin - pot

    def pair_energy(a, b):
        mu = m[a] * m[b] / (m[a] + m[b])
        rel = (v[a][0] - v[b][0]) ** 2 + (v[a][1] - v[b][1]) ** 2
        key = (min(a, b), max(a, b))
        return mu * rel / 2 - m[a] * m[b] / r[key]

    def far_motion(far, a, b):
        mp = m[a] + m[b]
        y = [v[far][c] - (m[a] * v[a][c] + m[b] * v[b][c]) / mp for c in range(2)]
        return m[far] * mp / big_m * (y[0] ** 2 + y[1] ** 2) / 2

    def far_pull(far, a, b):
        ka, kb = (min(far, a), max(far, a)), (min(far, b), max(far, b))
        return m[far] * (m[a] / r[ka] + m[b] / r[kb])

    out = {}
    out["E"] = energy
    out["W"] = -energy
    cm = [sum(m[a] * x[a][c] for a in range(3)) / big_m for c in range(2)]
    xs = [(x[a][0] - cm[0], x[a][1] - cm[1]) for a in range(3)]
    out["L"] = abs(sum(m[a] * (xs[a][0] * v[a][1] - xs[a][1] * v[a][0]) for a in range(3)))
    big_a = mj * mk
    big_b = mi * (mj + mk)
    out["K"] = 2 * (-energy) * big_m * out["L"] ** 2
    out["top"] = max((big_a + big_b) ** 3, (big_a / 2 + big_b) ** 2 * (4 * big_a + big_b))
    # pair ij with far k, and pair ik with far j
    out["u_ij_direct"] = pair_energy(0, 1) - energy
    out["u_ik_direct"] = pair_energy(0, 2) - energy
    out["u_ij"] = far_pull(2, 0, 1) - far_motion(2, 0, 1)
    out["u_ik"] = far_pull(1, 0, 2) - far_motion(1, 0, 2)
    out["Tk"] = far_motion(2, 0, 1)
    out["Tj"] = far_motion(1, 0, 2)
    return out


# The explicit state. Masses and velocities are small fractions found by a random search (a float-free
# exact search, seed 3, in the md). The geometry is a = 100, b = 1: r_jk = 400/10001.
M_EX = [Q(7, 20), Q(21, 100), Q(11, 50)]
V_EX = [(Q(-13, 10), Q(-103, 50)), (Q(53, 100), Q(161, 100)), (Q(-28, 25), Q(-197, 100))]
X_EX, RJK_EX = positions(100, 1)
S = analyse(M_EX, X_EX, RJK_EX, V_EX)


@theorem
def the_example_geometry_is_exactly_isoceles_with_rational_gap():
    """r_ij = r_ik = 1 and r_jk = 400/10001, from the exact coordinates (squared distances agree)."""
    return (
        dist2(X_EX, 0, 1) == 1
        and dist2(X_EX, 0, 2) == 1
        and dist2(X_EX, 1, 2) == RJK_EX**2
        and RJK_EX == Q(400, 10001)
        and RJK_EX < 1
    )


@theorem
def the_example_has_negative_total_energy_and_passes_the_gate_test_exactly():
    """W > 0 and K > max((A+B)^3, (A/2+B)^2 (4A+B)). Both ends of the gate hold (h = 1, so t = 1 and 2)."""
    return S["W"] > 0 and S["K"] > S["top"]


@theorem
def the_far_body_formula_for_the_margin_equals_the_direct_energy_difference():
    """u_P = E_P - E computed from the pair energy and the total energy equals m_far (m_a/r + m_b/r) - T_far.
    Checked exactly at the example, for both pairs."""
    return S["u_ij_direct"] == S["u_ij"] and S["u_ik_direct"] == S["u_ik"]


@theorem
def at_the_example_the_old_pair_has_a_large_margin_and_the_new_pair_a_negative_one():
    """u_ij > 0 and u_ik < 0 at the same state. So the margin of the new pair is not carried by any function of
    (masses, E, L, gate) alone: this state has all of them and u_ik < 0 < u_ij. A state, not an orbit (J-orbit)."""
    return S["u_ij"] > 0 and S["u_ik"] < 0


@theorem
def the_new_pair_margin_is_below_any_positive_constant_times_W_at_the_example():
    """u_ik / W < 0, so no c > 0 with u_ik >= c W (nor u_ik >= c for any c > 0) follows from the state hypotheses."""
    return S["u_ik"] / S["W"] < 0 and S["u_ik"] < 0


@theorem
def at_the_example_the_third_pair_is_the_nearest_and_the_far_body_moves_fast():
    """r_jk < r_ij = r_ik, and T_j > the far pull of j (that is what u_ik < 0 means)."""
    far_pull_j = M_EX[1] * (M_EX[0] / 1 + M_EX[2] / RJK_EX)
    return RJK_EX < 1 and S["Tj"] > far_pull_j and S["Tj"] - far_pull_j == -S["u_ik"]


def random_state(rnd):
    a = rnd.randint(2, 30)
    b = rnd.randint(1, a - 1)
    x, rjk = positions(a, b)
    m = [Q(rnd.randint(1, 40), 20) for _ in range(3)]
    vv = [(Q(rnd.randint(-60, 60), 20), Q(rnd.randint(-60, 60), 20)) for _ in range(3)]
    return m, x, rjk, vv


@theorem
def the_crossing_identity_holds_on_random_exact_states():
    """On r_ij = r_ik = p = 1:  u_ij - u_ik = (m_k - m_j) m_i / p - (T_k - T_j), whatever the velocities.
    The two terms m_j m_k / r_jk and m_k m_j / r_jk cancel. 400 exact random states, checked exactly."""
    rnd = random.Random(11)
    for _ in range(400):
        m, x, rjk, vv = random_state(rnd)
        s = analyse(m, x, rjk, vv)
        if s["u_ij_direct"] != s["u_ij"] or s["u_ik_direct"] != s["u_ik"]:
            return False
        if s["u_ij"] - s["u_ik"] != (m[2] - m[1]) * m[0] - (s["Tk"] - s["Tj"]):
            return False
    return True


@theorem
def the_crossing_identity_at_the_example():
    """The same identity at the explicit state: u_ij - u_ik = (m_k - m_j) m_i - (T_k - T_j)."""
    mi, mj, mk = M_EX
    return S["u_ij"] - S["u_ik"] == (mk - mj) * mi - (S["Tk"] - S["Tj"])


# ---------------------------------------------------------------------------------------------------------
# The sandwich turns a margin bound into a radius bound and back.
# ---------------------------------------------------------------------------------------------------------
w_turn = unknown("B_k over R at a turn", _joule, above=0)
u_turn = unknown("u at that turn", _joule)
psi = unknown("psi", _joule, above=0)
radius = unknown("R", "m", above=0)
bigb = unknown("B_k", "kg m^3 s^-2", above=0)


@theorem
def a_uniform_margin_floor_gives_a_uniform_radius_ceiling():
    """Given 0.74 w <= u <= 1.01 w at a turn and u >= psi > 0: w >= 100 psi / 101."""
    with given(u_turn <= 101 * w_turn / 100, u_turn >= psi):
        return show(w_turn >= 100 * psi / 101)


@theorem
def a_radius_ceiling_gives_a_margin_floor():
    """Given 0.74 w <= u and w >= c > 0 (that is R <= B_k / c): u >= 74 c / 100."""
    c = unknown("c", _joule, above=0)
    with given(u_turn >= 74 * w_turn / 100, w_turn >= c):
        return show(u_turn >= 74 * c / 100)


@theorem
def radius_from_w_and_the_bound_B_k_over_R():
    """w R = B_k and w >= 100 psi / 101 give R psi <= 101 B_k / 100, so R <= 101 B_k / (100 psi)."""
    with given(w_turn * radius == bigb, w_turn >= 100 * psi / 101):
        return show(radius * psi <= 101 * bigb / 100, using=[w_turn * radius >= 100 * psi * radius / 101])


# ---------------------------------------------------------------------------------------------------------
# What is not shown. Each stands for a precise statement.
# ---------------------------------------------------------------------------------------------------------
@theorem
def the_example_state_lies_on_a_safe_orbit_with_an_earlier_turn_of_margin_e():
    """J-orbit. NOT claimed. Needs a backward orbit from the example that is hit-free to an earlier turn beyond S1
    with margin at least e and pair ij. A statement about an orbit, by validated integration (L1) or a proof."""
    return sorry("existence of a safe backward orbit from the explicit crossing state to a turn with u_ij >= e")


@theorem
def the_gate_forces_y_below_t_in_the_band():
    """J-gate. Note 107 sections 1 and 2: the arithmetic test excludes y in [t, 1 + h] by L^2 <= 2 T I,
    K <= M I U^2 and the Cauchy step; l <= G0; and (1 - y) E_jk <= -eta W, so E_jk < -eta W if
    eta > 0. Shown for every state in space by `m2-note-107-gate`. The example uses only the
    arithmetic test."""
    return (
        _gate.the_gate_excludes_the_band()
        and _gate.the_gap_is_at_most_G0()
        and _gate.the_gate_binds_the_third_pair()
        and _gate.with_eta_above_zero_the_third_pair_is_bound()
    )


# The unknowns of m2-turn-margin-formula, for its section 3: the margin u, w = B_k / R, the motion
# and the tide at a turn, and the names of the far body's data there.
_u, _w, _motion, _tide = _turn.u, _turn.w, _turn.motion, _turn.tide
_R, _f, _h, _G, _bk = _turn.R, _turn.f, _turn.h, _turn.gconst, _turn.bk
_mi, _mj, _mk, _mp = _turn.mi, _turn.mj, _turn.mk, _turn.mp
_gap = unknown("r", "m", above=0)  # r = |q|, the distance of the pair
_gm = unknown("G M", "m^3 s^-2", above=0)  # G times the total mass
_one_joule = quantity("1 kg m^2 s^-2")
# A case of the givens below: m_i = m_j = 1, m_k = 1/4, G = 1/5, R = 8, r = 1, h = 1 (SI units).
_example = [
    _R == quantity("8 m"),  # noqa: SIM300
    _gap == quantity("1 m"),
    _gm == quantity("9 m^3 s^-2") / 20,
    _h == quantity("1 m^2 s^-1"),
    _f == quantity("2 kg") / 9,
    _bk == quantity("1 kg m^3 s^-2") / 10,
    _G == quantity("1 m^3 kg^-1 s^-2") / 5,  # noqa: SIM300
    _mk == quantity("1 kg") / 4,
    _mi == quantity("1 kg"),
    _mj == quantity("1 kg"),
    _w == _one_joule / 80,
    _motion == _one_joule / 576,
    _tide == 0 * _one_joule,
    _u == 31 * _one_joule / 2880,
]


@theorem
def beyond_S1_the_far_body_has_little_motion_at_a_turn():
    """Section 3 of m2-turn-margin-formula: R G M >= 2 h^2 gives f h^2 / (2 R^2) <= B_k / (4 R).

    With f = m_k M_p / M, G M = G (M_p + m_k), B_k = G m_k M_p and w R = B_k: f G M = B_k, so
    motion = f h^2 / (2 R^2) <= f G M / (4 R) = w / 4. And motion >= 0."""
    with given(
        _R * _gm >= 2 * _h**2,
        _motion == _f * _h**2 / (2 * _R**2),
        _f * (_mp + _mk) == _mk * _mp,
        _gm == _G * (_mp + _mk),
        _bk == _G * _mk * _mp,
        _w * _R == _bk,
        example=_example,
    ):
        pull = show(_f * _gm == _bk)
        little = show(
            _motion <= _w / 4,
            using=[pull, _f * _h**2 / (2 * _R**2) <= _f * (_R * _gm / 2) / (2 * _R**2)],
        )
        return pull and little and show(_motion >= 0 * _motion)


@theorem
def beyond_S1_the_tide_is_at_most_a_hundredth_of_w():
    """Section 3 of m2-turn-margin-formula: R >= 8 r and the tide bound T1 at rho = R - r,
    |tide| <= G m_k n r^2 / (R - r)^3 with n = m_i m_j / M_p, give |tide| <= 2 w / 343 <= w / 100.

    rho = R - r is allowed in T1: 0 < R - r <= R - alpha r and R - r <= R - beta r. Then
    n <= M_p / 4, r^2 <= R^2 / 64 and (R - r)^3 >= 343 R^3 / 512 give
    G m_k n r^2 / (R - r)^3 <= (B_k / 4) 8 / (343 R) = 2 w / 343."""
    with given(8 * _gap <= _R):
        remainder = _G * _mk * (_mi * _mj / _mp) * _gap**2 / (_R - _gap) ** 3
        with given(
            _bk == _G * _mk * _mp,
            _w * _R == _bk,
            _tide <= remainder,
            _tide >= -remainder,
            example=_example,
        ):
            apart = show(_R - _gap > 0 * _R)
            toward_i = show(_R - _gap <= _R - _turn.alpha * _gap)
            toward_j = show(_R - _gap <= _R - _turn.beta * _gap)
            pair = show(_mi * _mj / _mp <= _mp / 4)
            far = show(_gap**2 / (_R - _gap) ** 3 <= 8 / (343 * _R))
            small = show(remainder <= 2 * _w / 343, using=[pair, far])
            above = show(_tide <= 2 * _w / 343, using=[small])
            below = show(_tide >= -2 * _w / 343, using=[small])
            up = show(_tide <= _w / 100, using=[above])
            down = show(_tide >= -_w / 100, using=[below])
            return apart and toward_i and toward_j and pair and far and small and up and down


@theorem
def the_turn_hypotheses_give_the_sandwich():
    """The sandwich (S) of m2-turn-margin-formula at a turn, from its exact formula and tide bound.

    Given the turn hypotheses R >= 8 r and R G M >= 2 h^2, u = w - motion + tide with
    motion = f h^2 / (2 R^2), the definitions of f, G M, B_k and w, and T1 at rho = R - r:
    0.74 w <= u <= 1.01 w. The two theorems above give the numbers that
    `with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term` takes as given; the
    prover shows its givens here, so this join is checked."""
    with given(8 * _gap <= _R):
        remainder = _G * _mk * (_mi * _mj / _mp) * _gap**2 / (_R - _gap) ** 3
        with given(
            _R * _gm >= 2 * _h**2,
            _motion == _f * _h**2 / (2 * _R**2),
            _f * (_mp + _mk) == _mk * _mp,
            _gm == _G * (_mp + _mk),
            _bk == _G * _mk * _mp,
            _w * _R == _bk,
            _tide <= remainder,
            _tide >= -remainder,
            _u == _w - _motion + _tide,
            example=_example,
        ):
            steps = [
                beyond_S1_the_far_body_has_little_motion_at_a_turn,
                beyond_S1_the_tide_is_at_most_a_hundredth_of_w,
                _turn.with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term,
            ]
            low = show(_u >= 74 * _w / 100, using=steps)
            return low and show(_u <= 101 * _w / 100, using=steps)


# The explicit size S1 = max(8 rho, 2 C / K) of `fact_what_is_left` and the bounds it is made of.
_size = unknown("S1", "m", above=0)
_width = unknown("rho", "m", above=0)  # bounds the pair distance: rho = 2 rho0 at E < 0
_nearest = unknown("rho0", "m", above=0)  # G (m1 m2 + m1 m3 + m2 m3) / W
_spin_top = unknown("jm^2", "m^4 s^-2", above=0)  # bounds the far body's spin per unit f, squared
_size_example = [
    _R == quantity("100 m"),  # noqa: SIM300
    *(_size == quantity("100 m"), _gm == quantity("1 m^3 s^-2"), _width == quantity("1 m")),
    *(_nearest == quantity("0.5 m"), _gap == quantity("0.5 m"), _h == quantity("1 m^2 s^-1")),
    _spin_top == quantity("1 m^4 s^-2"),
]


@theorem
def beyond_S1_the_size_gives_the_turn_hypotheses():
    """R >= S1, S1 >= 8 rho and S1 K >= 2 C with C = 6 K rho + jm^2 (that is
    S1 = max(8 rho, 2 C / K)), rho = 2 rho0, r <= rho0 and h^2 <= jm^2 give R >= 8 r and
    R K >= 2 h^2, K = G M."""
    with given(
        _R >= _size,  # noqa: SIM300
        _size >= 8 * _width,
        _size * _gm >= 2 * (6 * _gm * _width + _spin_top),
        _width == 2 * _nearest,
        _gap <= _nearest,
        _h**2 <= _spin_top,
        example=_size_example,
    ):
        apart = show(_R >= 8 * _gap)  # noqa: SIM300
        slow = show(_R * _gm >= 2 * _h**2, using=[_R * _gm >= _size * _gm])
        return apart and slow


@theorem
def the_turn_hypotheses_hold_at_every_turn_beyond_S1():
    """R >= 8 r and R >= 2 h^2 / (G M) at every turn beyond S1, for the far body k and its pair,
    with r = |q| the pair distance and h its spin per unit of f. Quoted in m2-turn-margin-formula
    (its join 3) from `fact_what_is_left`, through the docstrings of `at_a_turn_the_pair_keeps_back`
    and `a_far_body_has_little_motion_at_a_turn`. Shown here from `fact_what_is_left` (join
    J-turn): the nearest pair is within rho0 (`the_nearest_pair_is_at_most_this_far`,
    `r_is_at_most_s_over_w`), h^2 <= jm^2 (`the_spin_of_the_far_body_is_bounded`), S1 as defined
    in `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`, and the algebra
    `beyond_S1_the_size_gives_the_turn_hypotheses`."""
    return (
        _left.the_nearest_pair_is_at_most_this_far()
        and _left.r_is_at_most_s_over_w()
        and _left.the_spin_of_the_far_body_is_bounded()
        and _left.the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size()
        and beyond_S1_the_size_gives_the_turn_hypotheses()
    )


@theorem
def the_sandwich_holds_at_every_turn_beyond_S1():
    """J-sand. At every turn beyond S1: 0.74 w <= u <= 1.01 w, w = B_k / R.

    The Jacobi split and the tide bound are proved in m2-turn-margin-formula (`jacobi_split`,
    `tide_is_small`, called here), and its section 3 here (`the_turn_hypotheses_give_the_sandwich`).
    The turn hypotheses are `the_turn_hypotheses_hold_at_every_turn_beyond_S1`, from
    `fact_what_is_left`. The readings are J-sand and J-turn above."""
    return (
        _turn.jacobi_split()
        and _turn.tide_is_small()
        and the_turn_hypotheses_give_the_sandwich()
        and the_turn_hypotheses_hold_at_every_turn_beyond_S1()
    )


@theorem
def a_uniform_psi_of_e_over_all_orbits_of_one_level_excludes_unbounded_returns():
    """Hand corollary of the three theorems above plus J-sand, md section 5: if every safe orbit of the level with
    one turn of margin >= e has all later turn margins >= psi(e) > 0, then those orbits have turn radii <= 101 B/(100 psi).
    That is part of node O (it forbids unbounded returns for them). Whether such orbits exist is open."""
    return sorry("existence or absence of unbounded returns at negative energy (node O); nothing is claimed")


@theorem
def the_carry_across_one_compact_stretch_for_a_given_orbit():
    """The corrected target (md section 6, statement C-orbit). Open: node B of the_end_state, step by step."""
    return sorry("margin at the next turn of the other binary from the whole compact stretch (the B step)")
