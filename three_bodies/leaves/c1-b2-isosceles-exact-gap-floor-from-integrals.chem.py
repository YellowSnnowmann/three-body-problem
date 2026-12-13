"""Gap floor from E and the spin, in the spatial isosceles family (leaf c1-b2 of LEAF_B.md).

Joins by reading (no program checks them):
  1. The symmetric set (pair on opposite sides of an axis at one height, third body on the
     axis, equal pair masses) is invariant under the flow. Hand proof in the .md, section 2.
     Named sorry below.
  2. A solution whose gaps stay >= r_min/2 > 0 exists for all time (bounded energy gives
     bounded velocities; continuation). Hand proof in the .md, section 5. Named sorry below.
  3. What j_* is. c1-b1 (in the repo) does not define it, and I have no definition. Only the three facts of
     the .md, section 6, are shown. Named sorry below.
  4. radical_sign is sound for sums of rational multiples of square roots: a1 and a2 hand
     proofs (leaves a1-sqrt-independence, a2-radical-sign-sound). Not rechecked here.
  5. Units: G = 1, masses m (pair, each) and M (third). Newton's law, the energy and the
     axial angular momentum as functions of (r, theta, z) are read off by substitution; the
     .md shows that substitution, the program checks its algebra.
  6. Every float figure quoted in the .md is evidence only. This file holds none.
No outside source was read. The Hill-region idea is textbook; it is derived, not quoted.
"""

import sys
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign  # noqa: E402

# ---------------------------------------------------------------- algebra of the substitution


@theorem
def the_spin_term_is_L_squared_over_m_r_squared():
    """With L = (m/2) r^2 theta', the angular kinetic energy (m/4) r^2 theta'^2 is L^2/(m r^2).

    Cleared of the denominator m r^2: (m/4) r^2 th^2 * (m r^2) = ((m/2) r^2 th)^2.
    """
    m, r, th = (unknown(n) for n in ("m", "r", "th"))
    return show((m / 4) * r**2 * th**2 * (m * r**2) == ((m / 2) * r**2 * th) ** 2)


@theorem
def the_pair_spin_is_the_axial_angular_momentum():
    """Pair spin s = n |r12 x v12| with n = m/2 equals L_z. Relative vectors are horizontal.

    r12 = 2 rho (c, s, 0) with c^2 + s^2 = 1, v12 = 2 (rho' c - rho th' s, rho' s + rho th' c, 0).
    The z component of the cross product is 4 rho^2 th'. Then n * 4 rho^2 th' = 2 m rho^2 th',
    which is the L_z of the two bodies, each m rho^2 th'.
    """
    rho, rd, th, c, s, m = (unknown(n) for n in ("rho", "rd", "th", "c", "s", "m"))
    x, y = 2 * rho * c, 2 * rho * s
    vx, vy = 2 * (rd * c - rho * th * s), 2 * (rd * s + rho * th * c)
    with given(c**2 + s**2 == 1):
        cross_z = x * vy - y * vx
        a = show(cross_z == 4 * rho**2 * th)
        b = show((m / 2) * cross_z == 2 * m * rho**2 * th)
    return a and b


@theorem
def every_gap_is_at_least_half_the_pair_separation():
    """Gaps: r (pair), and d3 twice (third body). d3^2 = r^2/4 + z^2 >= r^2/4, so 2 d3 >= r."""
    r, z, d3 = unknown("r", above=0), unknown("z"), unknown("d3", above=0)
    with given(d3**2 == r**2 / 4 + z**2):
        ok = show(d3 * 2 >= r)
    return ok and show(r >= r / 2)


@theorem
def the_potential_is_bounded_below_by_minus_a_over_r():
    """V = -m^2/r - 2 m M / d3 >= -(m^2 + 4 m M)/r, because 1/d3 <= 2/r when 2 d3 >= r.

    Cleared: with r, d3 > 0 and r <= 2 d3, (2 m M) / d3 <= (4 m M) / r.
    """
    m, M = unknown("m", above=0), unknown("M", above=0)
    r, d3 = unknown("r", above=0), unknown("d3", above=0)
    with given(r <= 2 * d3):
        # 4 m M d3 - 2 m M r = 2 m M (2 d3 - r) >= 0, which is (4 m M / r - 2 m M / d3) * r d3.
        return show(4 * m * M * d3 - 2 * m * M * r >= 0)


@theorem
def the_root_formula_solves_the_hill_quadratic():
    """r = 2 b / (a + s) with s^2 = a^2 + 4 E b solves E r^2 + a r - b = 0.

    Times (a + s)^2: 4 E b^2 + 2 a b (a + s) - b (a + s)^2 = b (4 E b + a^2 - s^2) = 0.
    """
    E, a, b, s = (unknown(n) for n in ("E", "a", "b", "s"))
    identity = show(4 * E * b**2 + 2 * a * b * (a + s) - b * (a + s) ** 2 == b * (4 * E * b + a**2 - s**2))
    with given(s**2 == a**2 + 4 * E * b):
        vanishes = show(b * (4 * E * b + a**2 - s**2) == 0)
    return identity and vanishes


@theorem
def at_the_threshold_spin_the_floor_is_exactly_two_d():
    """If b = 2 d (a + 2 E d) and a + 4 E d > 0, then s = a + 4 E d and r_min = 2 d.

    s^2 = a^2 + 8 E d a + 16 E^2 d^2 = (a + 4 E d)^2. Then 2 b = 4 d (a + 2 E d) = 2 d (a + s).
    """
    E, a, d = unknown("E"), unknown("a"), unknown("d")
    b = 2 * d * (a + 2 * E * d)
    sq = show(a**2 + 4 * E * b == (a + 4 * E * d) ** 2)
    s = a + 4 * E * d
    return sq and show(2 * b == 2 * d * (a + s))


# ---------------------------------------------------------------- the exact test


def hill_floor_exceeds(E_terms, a, b, d_gap):
    """Decide exactly: is r_min > D, with D = 2 d the floor demanded of the pair separation?

    E_terms is a list (coefficient, radicand) for E = sum coefficient * sqrt(radicand).
    The test is  q(D) < 0  and  q'(D) > 0  with q(r) = E r^2 + a r - b  (hand proof, md section 4).
    No root of q is formed. Returns (q(D) sign, q'(D) sign, verdict).
    """
    D = 2 * Q(d_gap)
    qD = radical_sign([(c * D * D, x) for c, x in E_terms] + [(a * D - b, Q(1))])
    dq = radical_sign([(2 * c * D, x) for c, x in E_terms] + [(a, Q(1))])
    return qD, dq, (qD < 0 and dq > 0)


def r_min_exceeds_directly(E, a, b, D):
    """Control for rational E: r_min = 2b / (a + s) > D  iff  2b - D a > D s, s = sqrt(a^2 + 4 E b)."""
    disc = a * a + 4 * E * b
    if disc < 0:
        return None  # empty level set
    return radical_sign([(2 * b - D * a, Q(1)), (-D, disc)]) > 0


@theorem
def the_two_sign_test_agrees_with_the_root_on_a_rational_grid():
    """Exhaustive over a finite grid of exact rationals: a finite check, not a proof for all E, a, b.

    The proof for all values is in the md (section 4); the grid guards against a slip in it.
    """
    count = 0
    for E in [Q(k, 4) for k in range(-12, 9)]:
        for a in (Q(1), Q(9), Q(1, 2)):
            for b in [Q(k, 8) for k in range(1, 30)]:
                for D in (Q(1, 10), Q(1, 4), Q(1, 2), Q(1), Q(2)):
                    direct = r_min_exceeds_directly(E, a, b, D)
                    if direct is None:
                        continue
                    qD = radical_sign([(E * D * D + a * D - b, Q(1))])
                    dq = radical_sign([(2 * E * D + a, Q(1))])
                    if direct != (qD < 0 and dq > 0):
                        return False
                    count += 1
    return count > 1000


@theorem
def the_threshold_spin_gives_floor_exactly_two_d_on_a_grid():
    """At b = 2 d (a + 2 E d), a + 4 E d > 0: r_min = 2 d exactly (sign 0), not just near it."""
    for E in [Q(k, 4) for k in range(-8, 9)]:
        for d in (Q(1, 20), Q(1, 10), Q(1, 4), Q(1, 2)):
            a = Q(9)
            if a + 4 * E * d <= 0:
                continue
            b = 2 * d * (a + 2 * E * d)
            if b <= 0:
                continue
            disc = a * a + 4 * E * b
            if radical_sign([(2 * b - 2 * d * a, Q(1)), (-2 * d, disc)]) != 0:
                return False
    return True


# ---------------------------------------------------------------- a rational start, E irrational


def example(spin_scale=Q(1)):
    """m = 1, M = 2 (alpha = m/M = 1/2). Pair at +-(1, 1, 1/2), third at (0, 0, -1/2).

    Pair velocity +-(-1/4, 1/4, 1/8) horizontally with common vertical 1/8; third body -1/8 * ... in z.
    r0 = 2 sqrt 2, d3 = sqrt 3. z = h (1 + 2m/M) = 1 (so d3^2 = 2 + 1 = 3). All data rational.
    """
    m, M = Q(1), Q(2)
    vx, vy, vh = Q(-1, 4), Q(1, 4), Q(1, 8)
    T = m * (vx * vx + vy * vy + vh * vh) + 2 * m * m * vh * vh / M
    Lz = 2 * m * (1 * vy - 1 * vx)  # x vy - y vx per pair body, x = y = 1
    a = m * m + 4 * m * M
    # E = T - m^2 / r0 - 2 m M / d3, r0^2 = 8, d3^2 = 3
    E_terms = [(T, Q(1)), (-m * m / 8, Q(8)), (-2 * m * M / 3, Q(3))]
    return {"m": m, "M": M, "T": T, "L": Lz * spin_scale, "a": a, "E_terms": E_terms}


@theorem
def a_rational_start_has_a_decided_floor():
    """For the start of `example`, decide r_min > 2 d for several rational d, exactly.

    E < 0 here. Each verdict is an exact sign of a number of Q(sqrt 2, sqrt 3). The control: the
    floor r_min itself must not exceed r0 = 2 sqrt 2 (the start has r = r0 >= r_min).
    """
    ex = example()
    b = ex["L"] ** 2 / ex["m"]
    a = ex["a"]
    E_neg = radical_sign(ex["E_terms"]) < 0
    verdicts = {d: hill_floor_exceeds(ex["E_terms"], a, b, d)[2] for d in (Q(1, 100), Q(1, 40), Q(1, 20), Q(1, 10), Q(1, 5))}
    # q(r0) >= 0 for the start itself: E r0^2 + a r0 - b >= 0, with r0 = 2 sqrt 2, so r0 lies in the Hill region.
    r0_terms = [(c * 8, x) for c, x in ex["E_terms"]] + [(a * 2, Q(8)), (-b, Q(1))]
    start_inside = radical_sign(r0_terms) >= 0
    # verdicts must be monotone: a larger d is harder to clear.
    ds = sorted(verdicts)
    mono = all((not verdicts[ds[i]]) or verdicts[ds[j]] for i in range(len(ds)) for j in range(i))
    return E_neg and start_inside and mono and verdicts[Q(1, 100)]


@theorem
def a_smaller_spin_loses_the_floor_for_the_same_d():
    """Scaling the spin down at fixed E (kept by keeping E_terms) lowers the floor until the test fails.

    This is the exact form of 'c_iso r_min -> d as the spin shrinks'. L^2 vs the threshold
    L*^2 = 2 m d (a + 2 E d) is compared with an exact sign: E is in Q(sqrt 8, sqrt 3).
    """
    ex = example()
    a, m = ex["a"], ex["m"]
    d = Q(1, 20)
    # L*^2 = 2 m d (a + 2 E d) as a radical sum
    th_terms = [(2 * m * d * 2 * d * c, x) for c, x in ex["E_terms"]] + [(2 * m * d * a, Q(1))]
    # exact: L^2 - L*^2
    cmp_terms = [(ex["L"] ** 2, Q(1))] + [(-c, x) for c, x in th_terms]
    above = radical_sign(cmp_terms)
    qD, dq, ok = hill_floor_exceeds(ex["E_terms"], a, ex["L"] ** 2 / m, d)
    # the two tests must agree: ok iff above > 0 and a + 4 E d > 0
    mono_ok = radical_sign([(4 * d * c, x) for c, x in ex["E_terms"]] + [(a, Q(1))]) > 0
    agree = ok == (above > 0 and mono_ok)
    # scale the spin down by 1/1000: the floor test must now fail for the same d
    small = hill_floor_exceeds(ex["E_terms"], a, (ex["L"] / 1000) ** 2 / m, d)[2]
    return agree and ok and not small


# ---------------------------------------------------------------- named sorries


@theorem
def the_symmetric_set_is_invariant():
    """Pair r2 = R r1 (R = rotation by pi about the axis, equal masses), third on the axis.

    The flow commutes with R composed with the swap of bodies 1, 2; by uniqueness the set fixed
    by it is invariant. Hand proof in md section 2.
    """
    return sorry("invariance of the fixed set of (rotation by pi) x (swap of equal masses) under the flow")


@theorem
def the_solution_exists_for_all_time_once_gaps_are_floored():
    """Gaps >= r_min/2 > 0 on the maximal interval; T <= E - V bounded; velocities bounded; continue."""
    return sorry("continuation of a bounded-velocity solution away from collisions; md section 5")


@theorem
def the_j_star_of_the_ledger_follows_from_the_three_facts():
    """Facts shown: spin of the pair = varpi for all time; r >= r_min; every gap >= r_min/2.

    Whether that is all that j_* asks is not decidable here: c1-b1 does not define j_*.
    The eccentricity part of a J is not given by the integrals and is not claimed.
    """
    return sorry("what j_*(r_min, d) of c1-b1 asks for; only spin, r floor and gap floor are shown")


@main
def show_example():
    ex = example()
    b = ex["L"] ** 2 / ex["m"]
    print("example: a =", ex["a"], " b = L^2/m =", b, " E < 0:", radical_sign(ex["E_terms"]) < 0)
    for d in (Q(1, 100), Q(1, 40), Q(1, 20), Q(1, 10), Q(1, 5)):
        qD, dq, ok = hill_floor_exceeds(ex["E_terms"], ex["a"], b, d)
        print(f"  d = {d}: sign q(2d) = {qD}, sign q'(2d) = {dq}, NOHIT(d) for all time: {ok}")
