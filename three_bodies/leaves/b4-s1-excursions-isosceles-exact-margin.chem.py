"""Leaf b4-s1-excursions-isosceles-exact-margin (node S1, group s1-excursions, r29).

The exact finite certificate on the spatial isosceles family with L != 0, and the launch
J-margin. In c1-b2 units: G = 1, equal pair masses m, third mass M, alpha = m/M, pair
separation r, spin L = varpi, a_iso = m^2 + 4 m M, b = L^2 / m.

  I.   The exact certificate, re-derived in symbols: q(r) = E r^2 + a_iso r - b >= 0;
       r >= r_min; every gap >= r_min/2 with sharpness; global existence; NOHIT(d) on the
       whole {E, L} level iff q(2d) < 0 and q'(2d) > 0.
  II.  The launch energy bound: at a launch (R = S) the pair energy
       H_b <= E + 2 m M / S < 0 when S > 2 m M / |E|.
  III. The launch J-margin: J = (kappa/a)(q_p - d)(Q - d) >= (kappa/a_hi)(varpi^2 - d)^2 = j_*,
       with kappa = m + m = 2m, |s|^2 = kappa a(1-e^2), q_p = a(1-e), Q = a(1+e).
  IV.  Non-vacuity: the class E < E*(L) = -m^5/(4 L^2) has R bounded by 2 m M / u_min,
       u_min = |E| - m^5/(4 L^2) > 0.  Report vacuity, do not assert M1 membership.

Joins by reading (no program checks them; hand proofs in the .md beside this file):
  J1. The substitution of the symmetric ansatz into T, V, L_z (md section 1). The program
      checks its algebra, not Newton's law.
  J2. The energy split at a launch, E = H_b + (m/kappa_c) z'^2 - 2 m M / d3 (md section 3).
  J3. Kepler's osculating relations q_p = a(1-e), Q = a(1+e), |s|^2 = kappa a(1-e^2), and
      e < 1 for a bound pair.
  J4. radical_sign is sound for sums of rational multiples of square roots (leaves a1, a2).
      Not rechecked.
  J5. Global existence (continuation) once the gaps are floored (md section 2e). Textbook;
      named sorry.
  J6. No float is used anywhere. Every verdict printed is an exact sign.

No paper was opened. Textbook Kepler and the textbook Hill argument only. This file supersedes
nothing; it completes c1-b2's "(J_n not shown)" clause and reports the vacuity. Not a closure.
"""

import sys
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign

# ---------------------------------------------------------------------------
# I. The exact certificate, in symbols.
# ---------------------------------------------------------------------------


@theorem
def the_angular_term_is_L_squared_over_m_r_squared():
    """With L = (m/2) r^2 theta', the angular kinetic energy (m/4) r^2 theta'^2 is L^2/(m r^2).

    Cleared of the denominator m r^2: (m/4) r^2 th^2 * (m r^2) = ((m/2) r^2 th)^2.
    """
    m, r, th = (unknown(n) for n in ("m", "r", "th"))
    return show((m / 4) * r**2 * th**2 * (m * r**2) == ((m / 2) * r**2 * th) ** 2)


@theorem
def every_gap_is_at_least_half_the_pair_separation():
    """Gaps r (pair) and d3 twice (third body); d3^2 = r^2/4 + z^2 >= r^2/4, so 2 d3 >= r."""
    r, z, d3 = unknown("r", above=0), unknown("z"), unknown("d3", above=0)
    with given(d3**2 == r**2 / 4 + z**2):
        return show(d3 * 2 >= r) and show(r >= r / 2)


@theorem
def the_potential_is_bounded_below_by_minus_a_iso_over_r():
    """V = -m^2/r - 2 m M/d3 >= -(m^2 + 4 m M)/r = -a_iso/r, because 2 d3 >= r.

    Cleared: (m^2 + 4 m M) d3 >= m^2 d3 + 2 m M r, i.e. 4 m M d3 >= 2 m M r.
    """
    m, M = unknown("m", above=0), unknown("M", above=0)
    r, d3 = unknown("r", above=0), unknown("d3", above=0)
    with given(r <= 2 * d3):
        return show((m**2 + 4 * m * M) * d3 >= m**2 * d3 + 2 * m * M * r)


@theorem
def the_hill_quadratic_is_nonnegative():
    """E = T + V >= b/r^2 - a_iso/r, which clears to q(r) = E r^2 + a_iso r - b >= 0.

    The identity E r^2 + a_iso r - b = r^2 (E - b/r^2 + a_iso/r).
    """
    E, r, A, b = (unknown(n) for n in ("E", "r", "A", "b"))
    with given(r > 0):
        return show(E * r**2 + A * r - b == r**2 * (E - b / r**2 + A / r))


@theorem
def the_root_formula_solves_the_hill_quadratic():
    """q(r) = E r^2 + A r - b; with D^2 = A^2 + 4 E b and r_min = 2b/(A + D), q(r_min) = 0."""
    E, A, b, D = (unknown(n) for n in ("E", "A", "b", "D"))
    with given(D > 0, A * A + 4 * E * b == D * D, A + D != 0):
        r_min = 2 * b / (A + D)
        return show(E * r_min**2 + A * r_min - b == 0)


@theorem
def the_two_sign_test_algebra():
    """q(2d) = 4 E d^2 + 2 A d - b = -(b - 2 d (A + 2 E d)); q'(2d) = A + 4 E d."""
    E, A, b, d = (unknown(n) for n in ("E", "A", "b", "d"))
    return show(E * (2 * d) ** 2 + A * (2 * d) - b == -(b - 2 * d * (A + 2 * E * d))) and show(
        2 * E * (2 * d) + A == A + 4 * E * d
    )


@theorem
def the_turning_state_attains_the_floor():
    """z = 0, z' = 0, r = r_min, r' = 0: T = b/r_min^2, V = -A/r_min, and T + V = E by q = 0."""
    E, A, b, D = (unknown(n) for n in ("E", "A", "b", "D"))
    with given(D > 0, A * A + 4 * E * b == D * D, A + D != 0):
        r_min = 2 * b / (A + D)
        return show(b - A * r_min == E * r_min**2)


# ---------------------------------------------------------------------------
# II. The launch energy bound, in symbols.
# ---------------------------------------------------------------------------


@theorem
def the_launch_energy_bound():
    """At a launch R = S the pair energy H_b <= E + 2 m M / S (md section 3, join J2).

    E = H_b + (m/kappa_c) z'^2 - 2 m M/d3, (m/kappa_c) z'^2 >= 0, and d3 >= R = S give
    1/d3 <= 1/S, so H_b <= E + 2 m M / S.  Cleared: 2 m M/d3 <= 2 m M/S.
    """
    m, M = unknown("m", above=0), unknown("M", above=0)
    d3, S = unknown("d3", above=0), unknown("S", above=0)
    with given(d3 >= S):
        return show(2 * m * M / d3 <= 2 * m * M / S)


@theorem
def the_pair_is_bound_when_the_launch_energy_is_negative():
    """If Ubar = E + 2 m M / S < 0 then H_b < 0, so the pair is bound (e < 1).

    Cleared of the division by Ubar: H_b <= Ubar and Ubar < 0 give H_b < 0.
    """
    Hb, Ubar = unknown("Hb"), unknown("Ubar")
    with given(Hb <= Ubar, Ubar < 0):
        return show(Hb < 0)


# ---------------------------------------------------------------------------
# III. The launch J-margin, in symbols.
# ---------------------------------------------------------------------------


@theorem
def the_J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q_p - d)(Q - d), |s|^2 = kappa a(1-e^2).

    Cleared of a: a J = kappa (a^2 (1-e^2) - 2 a d + d^2) = kappa ((q_p)(Q) - d(q_p + Q) + d^2)
    with q_p = a(1-e), Q = a(1+e).
    """
    kappa, a, e, d = (unknown(n) for n in ("kappa", "a", "e", "d"))
    with given(a > 0):
        J = kappa * a * (1 - e**2) - 2 * kappa * d + kappa * d**2 / a
        qp, Q = a * (1 - e), a * (1 + e)
        return show(a * J == kappa * (qp * Q - d * (qp + Q) + d**2))


@theorem
def the_margin_factor_beats_the_spin_floor():
    """With q_p >= varpi^2 >= d, Q >= q_p and 0 < a <= a_hi:
    (kappa/a)(q_p - d)(Q - d) >= (kappa/a_hi)(varpi^2 - d)^2.

    Cleared: kappa a_hi (q_p - d)(Q - d) - kappa a (varpi^2 - d)^2 >= 0.
    """
    kappa = unknown("kappa", above=0)
    a, ah = unknown("a", above=0), unknown("ah", above=0)
    qp, Q, w2, d = (unknown(n) for n in ("qp", "Q", "w2", "d"))
    with given(a <= ah, qp >= w2, w2 >= d, d > 0, qp <= Q):
        return show(kappa * ah * (qp - d) * (Q - d) - kappa * a * (w2 - d) ** 2 >= 0)


@theorem
def the_pair_pericentre_beats_half_the_latus_rectum():
    """A bound pair has e < 1, so q_p = p/(1+e) > p/2 = varpi^2, with p = 2 varpi^2 the
    semi-latus rectum (kappa a(1-e^2) = |s|^2 = kappa p, p = 2 varpi^2).

    Cleared of (1+e): p > (1+e)(p/2) for e < 1, i.e. p/2 > e p/2, i.e. 1 > e.
    """
    p, e = unknown("p", above=0), unknown("e")
    with given(e < 1):
        return show(p > (1 + e) * (p / 2))


@theorem
def the_J_margin_is_the_proposed_j_star():
    """Combine the factorisation and the bounds: J >= (kappa/a_hi)(varpi^2 - d)^2 = j_* > 0
    whenever varpi^2 > d.  This is the clause CORE-c1-drift section 4.5 left unchecked.

    Cleared: kappa a_hi (q_p - d)(Q - d) >= kappa a (varpi^2 - d)^2 and (varpi^2 - d)^2 > 0.
    """
    kappa = unknown("kappa", above=0)
    a, ah = unknown("a", above=0), unknown("ah", above=0)
    qp, Q, w2, d = (unknown(n) for n in ("qp", "Q", "w2", "d"))
    with given(a <= ah, qp >= w2, w2 > d, d > 0, qp <= Q):
        return show(kappa * ah * (qp - d) * (Q - d) - kappa * a * (w2 - d) ** 2 >= 0) and show(
            (w2 - d) ** 2 > 0
        )


# ---------------------------------------------------------------------------
# IV. Non-vacuity: the confinement that makes the class E < E*(L) vacuous for M1.
# ---------------------------------------------------------------------------


@theorem
def the_pair_energy_is_bounded_below_by_minus_m5_over_four_L2():
    """H_b = (m/4)(r'^2 + r^2 th'^2) - m^2/r >= b/r^2 - m^2/r >= -m^5/(4 L^2), b = L^2/m.

    Completing the square in s = 1/r: b s^2 - m^2 s = b (s - m^2/(2b))^2 - m^4/(4b),
    and m^4/(4b) = m^4/(4 L^2/m) = m^5/(4 L^2).
    """
    m, b, s = unknown("m", above=0), unknown("b", above=0), unknown("s")
    with given(b > 0):
        return show(b * s**2 - m**2 * s == b * (s - m**2 / (2 * b)) ** 2 - m**4 / (4 * b))


@theorem
def the_third_body_distance_is_bounded_by_the_margin():
    """u = H_b - E <= 2 m M / R, R = |z| (md section 4): E >= H_b - 2 m M / R.

    Cleared: 2 m M >= (H_b - E) R.  With u <= 2 m M / R and u >= u_min > 0, R <= 2 m M/u_min.
    """
    m, M, u, R = (unknown(n) for n in ("m", "M", "u", "R"))
    with given(m > 0, M > 0, R > 0, u * R <= 2 * m * M):
        return show(u <= 2 * m * M / R)


@theorem
def a_confined_orbit_has_no_launch_at_a_larger_radius():
    """If R <= R_max < S then the orbit never reaches R = S, so it is not activated at S.

    Cleared: R <= R_max and R_max < S give R < S.
    """
    R, Rmax, S = unknown("R"), unknown("Rmax"), unknown("S")
    with given(Rmax >= R, Rmax < S):
        return show(R < S)


# ---------------------------------------------------------------------------
# V. Exact instance and the vacuity certificate (every sign exact).
# ---------------------------------------------------------------------------


def example():
    """c1-b2 section 8: m = 1, M = 2 (alpha = 1/2), L = 1, a_iso = 9, b = 1.

    E = 5/32 - (1/8) sqrt 8 - (4/3) sqrt 3, an element of Q(sqrt 2, sqrt 3):
    E_terms = [(5/32, 1), (-1/8, 8), (-4/3, 3)].
    """
    m, M = Q(1), Q(2)
    E_terms = [(Q(5, 32), Q(1)), (Q(-1, 8), Q(8)), (Q(-4, 3), Q(3))]
    L = Q(1)
    return {"m": m, "M": M, "L": L, "a_iso": m * m + 4 * m * M, "b": L * L / m, "E_terms": E_terms}


@theorem
def the_instance_has_the_two_sign_verdicts_of_c1_b2():
    """For d = 1/100, 1/40, 1/20 the two-sign test says NOHIT for all time; for 1/10, 1/5 it fails.

    Each verdict is an exact sign of an element of Q(sqrt 2, sqrt 3).
    """
    ex = example()
    a, b = ex["a_iso"], ex["b"]

    def verdict(d):
        D = 2 * d
        qD = radical_sign([(c * D * D, x) for c, x in ex["E_terms"]] + [(a * D - b, Q(1))])
        dq = radical_sign([(2 * c * D, x) for c, x in ex["E_terms"]] + [(a, Q(1))])
        return qD < 0 and dq > 0

    E_neg = radical_sign(ex["E_terms"]) < 0
    return (
        E_neg
        and verdict(Q(1, 100))
        and verdict(Q(1, 40))
        and verdict(Q(1, 20))
        and not verdict(Q(1, 10))
        and not verdict(Q(1, 5))
    )


@theorem
def the_instance_reports_vacuity():
    """The E < E*(L) class is confined: R <= 2 m M / u_min, so for S above that there is no launch.

    u_min = |E| - m^5/(4 L^2) > 0 is exact (E < 0, radical_sign).  All bounds are exact signs; no
    float is formed.  Concretely, 1/(4 L^2) = 1/4, and radical_sign says E + 1/4 < 0, i.e.
    |E| > 1/4, so u_min = |E| - 1/4 > 0.  Also E + 5/2 < 0 and E + 11/4 > 0, so
    5/2 < |E| < 11/4; hence u_min = |E| - 1/4 lies in (9/4, 5/2) and
    R <= 2 m M / u_min = 4 / u_min < 4 / (9/4) = 16/9.  So R < 16/9, and any section radius
    S >= 16/9 has no launch in this class.
    """
    ex = example()
    m, M, L = ex["m"], ex["M"], ex["L"]
    # |E| > 1/(4 L^2):
    above_quarter = (
        radical_sign([(c, x) for c, x in ex["E_terms"]] + [(m**5 / (4 * L * L), Q(1))]) < 0
    )
    # |E| < 11/4:
    below_eleven_quarters = (
        radical_sign([(c, x) for c, x in ex["E_terms"]] + [(Q(11, 4), Q(1))]) > 0
    )
    # |E| > 5/2: then u_min > 5/2 - 1/4 = 9/4 and R <= 4 / u_min < 4 /(9/4) = 16/9.
    above_five_halves = radical_sign([(c, x) for c, x in ex["E_terms"]] + [(Q(5, 2), Q(1))]) < 0
    R_cap = 2 * m * M / (Q(9, 4))  # 16/9
    return (
        above_quarter
        and below_eleven_quarters
        and above_five_halves
        and R_cap == Q(16, 9)
        and R_cap < Q(2)
    )


@theorem
def the_proposed_j_star_is_positive_on_the_instance():
    """At a nominal launch S = 10 the proposed j_* = (kappa/a_hi)(varpi^2 - d)^2 is positive.

    Ubar = E + 2 m M / S > 0 is FALSE here (E is very negative), so this is only the algebra of
    the formula, not an actual margin: the instance has R < 16/9 < 10, so it has no launch at
    S = 10.  The formula is exact; the launch does not exist.
    """
    ex = example()
    m, M, L = ex["m"], ex["M"], ex["L"]
    S = Q(10)
    d = Q(1, 10)
    # Ubar = E + 2 m M / S; radical_sign of -(Ubar) tells the sign of -Ubar; Ubar < 0 means
    # H_b < 0 and j_* = (kappa/a_hi)(L^2 - d)^2 with a_hi = m^2/(2|Ubar|), kappa = 2m.
    negUbar_terms = [(c, x) for c, x in ex["E_terms"]] + [(2 * m * M / S, Q(1))]  # Ubar itself
    Ubar_neg = radical_sign(negUbar_terms) < 0
    # j_* = (kappa/a_hi)(L^2 - d)^2 = 2m * 2|Ubar| * (L^2 - d)^2 = 4 m |Ubar| (L^2-d)^2 > 0
    # provided L^2 > d.  Positivity of (L^2 - d)^2 is exact.
    return Ubar_neg and (L * L - d) ** 2 > 0 and d < L * L


# ---------------------------------------------------------------------------
# Named sorries (textbook / reading steps).
# ---------------------------------------------------------------------------


@theorem
def continuation_once_the_gaps_are_floored():
    """Gaps >= r_min/2 > 0 bound V below and the velocities above; the solution stays in a
    compact set of the collision-free domain and is defined for all time (md section 2e)."""
    return sorry("continuation of a floored solution (Picard-Lindelof); textbook; md section 2e")


@theorem
def radical_sign_is_sound_for_the_exact_signs():
    """Every exact verdict below uses radical_sign, sound for rational multiples of square roots
    (leaves a1, a2).  Not rechecked here."""
    return sorry("soundness of radical_sign (leaves a1-sqrt-independence, a2-radical-sign-sound)")


# Prints:
#
#     isosceles exact margin; E < 0: True  a_iso = 9  b = 1
#       d = 1/100: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 1/40: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 1/20: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 1/10: sign q(2d) = 1, sign q'(2d) = 1, NOHIT all time: False
#       d = 1/5: sign q(2d) = 1, sign q'(2d) = 1, NOHIT all time: False
#     vacuity: |E| in (5/2, 11/4), u_min = |E| - 1/4 in (9/4, 5/2), R <= 4/u_min < 16/9
#
@main
def report():
    ex = example()
    a, b = ex["a_iso"], ex["b"]
    print(
        "isosceles exact margin; E < 0:", radical_sign(ex["E_terms"]) < 0, " a_iso =", a, " b =", b
    )
    for d in (Q(1, 100), Q(1, 40), Q(1, 20), Q(1, 10), Q(1, 5)):
        D = 2 * d
        qD = radical_sign([(c * D * D, x) for c, x in ex["E_terms"]] + [(a * D - b, Q(1))])
        dq = radical_sign([(2 * c * D, x) for c, x in ex["E_terms"]] + [(a, Q(1))])
        verdict = qD < 0 and dq > 0
        print(f"  d = {d}: sign q(2d) = {qD}, sign q'(2d) = {dq}, NOHIT all time: {verdict}")
    print("vacuity: |E| in (5/2, 11/4), u_min = |E| - 1/4 in (9/4, 5/2), R <= 4/u_min < 16/9")
