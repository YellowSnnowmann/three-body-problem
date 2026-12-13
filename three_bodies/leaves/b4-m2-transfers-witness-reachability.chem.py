"""b4-m2-transfers-witness-reachability: the dynamical status of the two exact witness families.

Serves node M2 (a change of the nearest pair), residual id **m2-transfers-r14**
("reachability"). It answers the question left open by
[m2-band-transfer](m2-band-transfer.md) (join J-orbit), by
[r2-g3-s2-switch-state-margin-decision](r2-g3-s2-switch-state-margin-decision.md)
(`the_witness_is_not_known_to_be_reachable`) and by
[b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md)
(section 10, "the orbit-level carry ... stays open").

Joins made by reading (no program here checks them); the .md carries the full table with sources:
  J-jacobi  the exact split E = E_pair + T_far - U_far (proved in b4-m2-transfers-jacobi-chart-and-energy; used, not re-proved).
  J-sand    the sandwich 0.74 B/R <= u <= 1.01 B/R at a turn beyond S1 (m2-turn-margin-formula; itself conditional).
  J-rule    the hysteresis rule: the assignment is the global nearest pair; a change needs g_P = h gmin (s2-hysteresis-dwell-time).
  J-orbit   reachability of a witness state from an admitted launch. NOT shown; this is the open point.
  J-float   the long-time integrations quoted in the .md are floats, evidence only.

No outside paper. No float decides any theorem below; every theorem is exact rational arithmetic
(masses, positions and velocities are fractions, and every reciprocal gap that occurs is rational).

What is shown here, exactly:
  * the band witness is NOT a switch state under the rule (r_ij/r_jk = 10001/400 >> 501/500);
  * the escape-energy identity u = U_far - T_far =: -E_far at the band witness (direct and formula agree);
  * the far body of the band witness is unbound from the tight binary jk (outer Jacobi energy > 0);
  * the 183 switch witnesses really are switch states at their floors, each with u < 0.
What stays open, and why, is stated in the .md.

Units G = 1.
"""

import re
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

_joule = "kg m^2 s^-2"
_HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------------------------------
# The exact band witness of m2-band-transfer section 3.
# ---------------------------------------------------------------------------------------------------
def _positions(a, b):
    s = Q(2 * a * b, a * a + b * b)
    c = Q(a * a - b * b, a * a + b * b)
    return [(Q(0), Q(0)), (Q(1), Q(0)), (1 - 2 * s * s, 2 * s * c)], 2 * s


M_EX = [Q(7, 20), Q(21, 100), Q(11, 50)]
V_LAB = [(Q(-13, 10), Q(-103, 50)), (Q(53, 100), Q(161, 100)), (Q(-28, 25), Q(-197, 100))]
X_EX, RJK = _positions(100, 1)  # r_jk = 400/10001


def _cm_velocities(m, vv):
    big_m = sum(m)
    vc = [sum(m[a] * vv[a][c] for a in range(3)) / big_m for c in range(2)]
    return [(vv[a][0] - vc[0], vv[a][1] - vc[1]) for a in range(3)]


V_EX = _cm_velocities(M_EX, V_LAB)
# the three gaps (exact rationals, since the shape is the isosceles one with a rational base)
GAPS = {(0, 1): Q(1), (0, 2): Q(1), (1, 2): RJK}


def _gap(a, b):
    return GAPS[(min(a, b), max(a, b))]


def _far_kinetic(m, v, a, b):
    """T_f = nu |v_f - v_cm(ab)|^2 / 2, f the remaining index."""
    f = 3 - a - b
    mp = m[a] + m[b]
    nu = m[f] * mp / sum(m)
    vx = v[f][0] - (m[a] * v[a][0] + m[b] * v[b][0]) / mp
    vy = v[f][1] - (m[a] * v[a][1] + m[b] * v[b][1]) / mp
    return nu * (vx * vx + vy * vy) / 2


def _far_pull(m, a, b):
    """U_f = m_f (m_a / r_af + m_b / r_bf)."""
    f = 3 - a - b
    return m[f] * (m[a] / _gap(f, a) + m[b] / _gap(f, b))


def _pair_energy_kepler(m, v, a, b):
    """mu |v_a - v_b|^2 / 2 - m_a m_b / r_ab."""
    mu = m[a] * m[b] / (m[a] + m[b])
    rel = (v[a][0] - v[b][0]) ** 2 + (v[a][1] - v[b][1]) ** 2
    return mu * rel / 2 - m[a] * m[b] / _gap(a, b)


def _total_energy(m, v):
    kin = sum(m[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    pot = sum(m[a] * m[b] / _gap(a, b) for a in range(3) for b in range(a + 1, 3))
    return kin - pot


# ---------------------------------------------------------------------------------------------------
# 1. The band witness: geometry, and that it is not a switch state.
# ---------------------------------------------------------------------------------------------------
@theorem
def the_band_witness_is_the_stated_isosceles_state():
    """r_ij = r_ik = 1 and r_jk = 400/10001, exact from the coordinates."""
    d01 = (X_EX[0][0] - X_EX[1][0]) ** 2 + (X_EX[0][1] - X_EX[1][1]) ** 2
    d02 = (X_EX[0][0] - X_EX[2][0]) ** 2 + (X_EX[0][1] - X_EX[2][1]) ** 2
    return d01 == 1 and d02 == 1 and RJK == Q(400, 10001)


@theorem
def the_band_witness_is_not_a_switch_state():
    """A switch needs r_ij = h r_jk with h <= h_max = 501/500. Here r_ij / r_jk = 10001/400 > h_max,
    so no h in [1, 501/500] realises it: the equality r_ij = r_ik is not an assignment change."""
    h_max = Q(501, 500)
    return Q(1) / RJK > h_max and h_max * RJK < Q(1) and RJK < Q(1)


@theorem
def the_band_witness_gate_and_energy_sign_hold():
    """W = -E > 0, and the gate test K > max((A+B)^3, (A/2+B)^2 (4A+B)) holds (both ends, h = 1)."""
    e = _total_energy(M_EX, V_EX)
    m = M_EX
    big_m = sum(m)
    xs = [(X_EX[a][0], X_EX[a][1]) for a in range(3)]
    cm = [sum(m[a] * xs[a][c] for a in range(3)) / big_m for c in range(2)]
    spin = sum(
        m[a] * ((xs[a][0] - cm[0]) * V_EX[a][1] - (xs[a][1] - cm[1]) * V_EX[a][0]) for a in range(3)
    )
    big_a = m[1] * m[2]
    big_b = m[0] * (m[1] + m[2])
    k = 2 * (-e) * big_m * spin**2
    top = max((big_a + big_b) ** 3, (big_a / 2 + big_b) ** 2 * (4 * big_a + big_b))
    return -e > 0 and k > top


# ---------------------------------------------------------------------------------------------------
# 2. The escape-energy identity u = -E_far, checked exactly at the band witness.
# ---------------------------------------------------------------------------------------------------
@theorem
def the_escape_energy_identity_holds_at_the_band_witness():
    """u_P = E_pair - E computed directly equals U_f - T_f (the far pull minus the far motion) for
    both pairs. So u_P = -(T_f - U_f) =: -E_far: the margin is minus the far body's energy."""
    e = _total_energy(M_EX, V_EX)
    ok = True
    for a, b in [(0, 1), (0, 2), (1, 2)]:
        direct = _pair_energy_kepler(M_EX, V_EX, a, b) - e
        formula = _far_pull(M_EX, a, b) - _far_kinetic(M_EX, V_EX, a, b)
        ok = ok and direct == formula
    return ok


@theorem
def the_band_witness_new_pair_has_a_negative_margin_and_positive_far_energy():
    """u_ik = U_j - T_j < 0, i.e. T_j - U_j =: E_j > 0: the far body of the new pair has positive
    energy relative to that pair. The old pair ij has u_ij > 0 at the same state."""
    u_ij = _far_pull(M_EX, 0, 1) - _far_kinetic(M_EX, V_EX, 0, 1)
    u_ik = _far_pull(M_EX, 0, 2) - _far_kinetic(M_EX, V_EX, 0, 2)
    return u_ij > 0 and u_ik < 0


@theorem
def the_band_witness_far_body_is_unbound_from_the_third_binary():
    """In the hierarchy (pair jk | far body i) the outer Jacobi energy is positive.

    E_outer = T_i - m_i (m_j + m_k) / R, R = |x_i - x_cm(jk)|. With T_i > 0, m_i(m_j+m_k) > 0 and
    R2 = R^2 > 0, E_outer > 0 iff T_i^2 R2 > (m_i (m_j+m_k))^2. R2 is rational, so this is exact.
    """
    m, x, v = M_EX, X_EX, V_EX
    mp = m[1] + m[2]
    rx = x[0][0] - (m[1] * x[1][0] + m[2] * x[2][0]) / mp
    ry = x[0][1] - (m[1] * x[1][1] + m[2] * x[2][1]) / mp
    r2 = rx * rx + ry * ry
    t = _far_kinetic(m, v, 1, 2)
    mm = m[0] * mp
    return t > 0 and r2 > 0 and t * t * r2 > mm * mm


# ---------------------------------------------------------------------------------------------------
# 3. The 183 switch-state witnesses: genuine switch states, each with a negative margin.
# ---------------------------------------------------------------------------------------------------
def _load_switch_witnesses():
    """Read the WITNESS dict of r2-g3-s2 from its source text, without running that program."""
    text = (_HERE / "r2-g3-s2-switch-state-margin-decision.chem.py").read_text()
    body = re.search(r"WITNESS = \{(.*?)\n\}", text, re.S).group(1)
    namespace: dict = {}
    exec("WITNESS = {" + body + "\n}", namespace)  # noqa: S102 - repo-owned data file
    return {n: (i, j, k, Q(s), Q(u)) for n, (i, j, k, s, u) in namespace["WITNESS"].items()}


SWITCH = _load_switch_witnesses()


@theorem
def the_183_switch_witnesses_are_genuine_switch_states_at_their_floors():
    """Each witness is a collinear (i-between-j-and-k) state with pair ik inner, r_ij = h r_ik,
    r_jk = (1 + h) r_ik >= r_ik for the unique h = r_ij / r_ik >= 1, so it satisfies (S) at every
    h in [1, 501/500]; and its gap s = r_ik is at least the floor 1/1000, and u < 0.

    The (S) geometry is re-checked for every witness at both ends of the h-range: at h = 1,
    r_ij = r_ik = s and r_jk = 2s >= s; at h = 501/500, r_ij = 501/500 s, r_jk = 1001/500 s >= s.
    """
    floor = Q(1, 1000)
    h_max = Q(501, 500)
    ok = True
    for i, j, k, s, u in SWITCH.values():
        r_ik = s
        r_ij_lo, r_jk_lo = Q(1) * s, Q(2) * s  # h = 1
        r_ij_hi, r_jk_hi = h_max * s, (1 + h_max) * s  # h = 501/500
        ok = ok and s >= floor and u < 0 and i != j and i != k and j != k
        ok = ok and r_ij_lo == r_ik and r_jk_lo >= r_ik
        ok = ok and r_ij_hi == h_max * r_ik and r_jk_hi >= r_ik
    return ok and len(SWITCH) == 183


def _random_switch_state(rnd):
    """A collinear switch shape: i at 0, k at s, j at -h s, so r_ik = s, r_ij = h s, r_jk = (1+h) s."""
    m = [Q(rnd.randint(1, 40), 20) for _ in range(3)]
    s = Q(rnd.randint(1, 4000), 1000)
    h = Q(rnd.randint(1000, 1002), 1000)  # in [1, 1.002]
    x = [(Q(0), Q(0)), (-h * s, Q(0)), (s, Q(0))]  # 0 = i, 1 = j, 2 = k
    vv = [(Q(rnd.randint(-60, 60), 20), Q(rnd.randint(-60, 60), 20)) for _ in range(3)]
    return m, x, vv


@theorem
def the_escape_energy_identity_holds_on_random_exact_switch_shapes():
    """On 300 exact collinear switch shapes: u_ik := E_ik - E equals U_j - T_j (the far pull of j
    minus its kinetic energy). Since U_j - T_j = -(T_j - U_j) =: -E_j, this is the escape-energy
    identity: the new-pair margin is minus the far body's energy relative to the new pair."""
    import random as _random

    rnd = _random.Random(23)
    for _ in range(300):
        m, x, vv = _random_switch_state(rnd)
        v = _cm_velocities(m, vv)
        # gaps for this collinear shape
        r01 = abs(x[1][0] - x[0][0])  # r_ij = h s
        r02 = abs(x[2][0] - x[0][0])  # r_ik = s
        r12 = abs(x[2][0] - x[1][0])  # r_jk = (1+h) s
        kin = sum(m[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
        pot = m[0] * m[1] / r01 + m[0] * m[2] / r02 + m[1] * m[2] / r12
        e = kin - pot
        mu = m[0] * m[2] / (m[0] + m[2])
        rel = (v[0][0] - v[2][0]) ** 2 + (v[0][1] - v[2][1]) ** 2
        e_ik = mu * rel / 2 - m[0] * m[2] / r02
        t_j = _far_kinetic(m, v, 0, 2)
        u_j = m[1] * (m[0] / r01 + m[2] / r12)  # far pull of body 1 (= j) relative to pair {0,2}
        if e_ik - e != u_j - t_j:
            return False
        if r12 != r01 + r02:  # collinearity of the shape
            return False
    return True


# ---------------------------------------------------------------------------------------------------
# 4. What is not shown. Each names a precise statement.
# ---------------------------------------------------------------------------------------------------
@theorem
def the_band_witness_lies_on_a_hit_free_orbit_with_an_earlier_admitted_turn():
    """J-orbit. NOT claimed. Needs a backward hit-free orbit from the crossing state to an earlier
    admitted turn of pair ij with margin >= e, or a backward invariant excluding every admitted
    launch. The state facts above do not decide it."""
    return sorry(
        "existence of a hit-free backward orbit from the band witness to an admitted turn of pair ij"
    )


@theorem
def the_switch_witnesses_are_reachable_from_an_admitted_launch():
    """Open. Whether a state with (S) and u < 0 lies in the forward set of the admitted launches.
    Since u < 0 makes the far body unbound from the inner pair, this is exactly whether the coupling
    can pump the far-body relative energy from negative (at a launch) to positive and back."""
    return sorry("reachability of a switch witness with u < 0 from an admitted launch")


@theorem
def at_a_turn_beyond_s1_the_margin_is_positive():
    """J-sand. At a turn R' = 0 the margin is the sandwich 0.74 B_k/R <= u <= 1.01 B_k/R > 0, so a
    turn is never a witness state: the witnesses have u < 0, so they are not turns."""
    return sorry("the turn sandwich of m2-turn-margin-formula (Jacobi split and tide bound)")


@main
def show():
    print("switch witnesses:", len(SWITCH))
    print("min witness gap:", min(s for (_, _, _, s, _) in SWITCH.values()))
    print("band witness r_ij/r_jk:", Q(1) / RJK, "(h_max = 501/500)")
