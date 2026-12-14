"""Lemma m2-band-transfer: what is shown, in exact arithmetic.

Joins by reading, and joins no program here checks (the md lists them with sources):
- J-sand. At every turn beyond S1 the sandwich 0.74 w <= u <= 1.01 w, w = B_k / R, holds. This is
  `m2-turn-margin-formula`, which itself rests on two named sorries (Jacobi split, tide bound) and on the
  quoted hypotheses R >= 8 r and R >= 2 h^2 / (G M) at every turn. Not re-read here.
- J-gate. The gate (1) of note 107 is only the arithmetic test K > max((A+B)^3, (A/2+B)^2 (4A+B)) at h = 1.
  That it forces y < t in the band is note 107 sections 1 and 2 (read, not re-derived). Nothing below uses
  more than the test itself.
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

from chemlean import *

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
    K <= M I U^2 and the Cauchy step. Read, not re-derived. The example uses only the arithmetic test."""
    return sorry("mechanics of note 107 sections 1 and 2")


@theorem
def the_sandwich_holds_at_every_turn_beyond_S1():
    """J-sand. The two named sorries of m2-turn-margin-formula and the quoted hypotheses R >= 8 r, R >= 2 h^2/(G M)."""
    return sorry("Jacobi split, tide bound and the turn hypotheses of m2-turn-margin-formula")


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
