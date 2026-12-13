"""Leaf p2-rational-start-diophantine of LEAF_B.md: scalar checks and named sorries.

Joins by reading (no program checks them); the hand proof is in the .md file:
  1. Hypothesis H16 of note 16 (a)-(e): the compact inner family and R'' bounds on the whole
     critical ascent, and R'^2 >= 1/R there.
  2. The tidal force on the outer body is O(a^2 / R^4), with the second-derivative bound
     |D^2 g| <= 12 / |x|^4 for g(x) = x / |x|^3 (hand).
  3. The Jacobi form of the outer acceleration (hand).
Sources: note 16 sections 1, 2, 8 (read); b_shot_orbit.py (read); note 132 and 182 (read in
part, only used for the later-crossing remark). Nothing here is a float run.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_dipole_term_cancels_in_jacobi_coordinates():
    """beta_1 = m2/m, beta_2 = -m1/m with m = m1 + m2: m1 beta_1 + m2 beta_2 = 0."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    return show(m1 * (m2 / (m1 + m2)) + m2 * (-m1 / (m1 + m2)) == 0)


@theorem
def the_leading_coefficient_is_the_total_mass():
    """(1 + m3/m) * m = m + m3 = K: the outer force is -K Y / R^3 at leading order."""
    m1, m2, m3 = unknown("m1", above=0), unknown("m2", above=0), unknown("m3", above=0)
    return show((1 + m3 / (m1 + m2)) * (m1 + m2) == m1 + m2 + m3)


@theorem
def the_scaled_energy_is_S_over_K_times_the_outer_energy():
    """eps = S w / (2K) - 1 and E = w/2 - K/S give eps = S E / K, for w = |V|^2."""
    S, K, w = unknown("S", above=0), unknown("K", above=0), unknown("w", above=0)
    return show(S * w / (2 * K) - 1 == (S / K) * (w / 2 - K / S))


@theorem
def a_nonzero_numerator_gives_a_floor():
    """F = S w - 2K with S = n/d, w = p/q, 2K = a/b is N / (b d q), N = b n p - a d q.
    So F * (b d q) = N exactly. If N is a nonzero integer then |F| >= 1 / (b d q)."""
    n, d, p, q = (unknown(x, above=0) for x in ("n", "d", "p", "q"))
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((n / d) * (p / q) - a / b == (b * n * p - a * d * q) / (b * d * q))


@theorem
def the_floor_beats_the_work_bound_when_S_is_large_against_q():
    """Floor 1/(a q^2) (S integer, b = d = 1, w = u^2 so q is the square of the speed denominator)
    versus the work bound C / S^2. With S >= k q and a C < k^2: C / S^2 < 1 / (a q^2)."""
    S, q, a, C, k = (unknown(x, above=0) for x in ("S", "q", "a", "C", "k"))
    with given(S >= k * q, a * C < k**2):
        return show(a * C * q**2 < S**2)


@theorem
def the_note_16_example_constant_27():
    """Masses 1, 3, 2: 2K = 12, C = (17/6)(60/13)^2. Then 12 C < 27^2, so 27 q <= S suffices.
    This reproduces note 16 section 8 as a special case of the general inequality above."""
    C = Fraction(17, 6) * Fraction(60, 13) ** 2
    return 12 * C < 27**2


@theorem
def a_square_total_double_gives_exact_zeros_of_F():
    """Masses (1/2, 1/2, 1): K = 2, 2K = 4 = 2^2. At S = 4 and speed squared w = 1:
    S w - 2K = 0 exactly, with S a perfect square and the speed 1 rational.
    The arithmetic test cannot exclude these starts."""
    K = Fraction(1, 2) + Fraction(1, 2) + 1
    return 4 * 1 - 2 * K == 0


@theorem
def the_note_16_masses_have_a_nonsquare_double_total():
    """Masses 1, 3, 2: 2K = 12 and 3^2 < 12 < 4^2 with 12 = 4 * 3, so sqrt(12) = 2 sqrt 3.
    That 12 is not a rational square is the 3-adic parity argument, done by hand in the .md."""
    return 3**2 < 12 < 4**2


@theorem
def finite_sanity_for_the_example_grid():
    """A finite check, not a proof: no s, p, q up to 60 gives s^2 p^2 = 12 q^2.
    The proof for all of them is the 3-adic valuation argument in the .md (a hand join)."""
    return all(s * s * p * p != 12 * q * q for s in range(1, 61) for p in range(1, 61) for q in range(1, 61))


@theorem
def work_bound_on_the_critical_ascent():
    """H16 (a), (d) and Delta = 0 give |E_out(S)| <= C_E / S^3, hence |eps| <= C_eps / S^2.
    The integral of R^-4 (1 + H R^(-1/2)) from S to infinity is the shown scalar part:
    d/dR [-1/(3R^3)] = R^-4 and d/dR [-2/(7 R^(7/2))] = R^(-9/2). The sorry stands for
    the dynamical joins: the exterior family of note 16 section 2 on the whole critical ascent,
    the tidal bound, and E_out(t) -> 0 as R -> infinity, V -> 0."""
    return sorry(
        "work estimate W(m): needs H16 (a), (d), the bound |T| <= C a^2 / R^4, "
        "and the limit E_out -> 0 along the critical shot"
    )


@theorem
def second_order_correction_is_nonzero_when_F_is_zero():
    """When 2KS is a rational square and w = 2K/S, F = 0. Then Delta = 0 needs eps = c2(d)/S^2 + ...
    to vanish at order S^-2, i.e. the orbit-averaged quadrupole shift c2(d) = 0, which is a
    codimension one condition on the inner family (it holds for some orientations of a circular
    inner orbit). So no exclusion at F = 0 holds for all inner data. For the circular 1,3 binary
    of b_shot_orbit.planar_phase the shift is -3/64 per S^2, nonzero."""
    return sorry(
        "N2: the averaged quadrupole coefficient c2(d), its formula, and the claim that "
        "Delta = 0 forces eps = c2(d)/S^2 + O(S^(-5/2)); not derived here"
    )


@theorem
def a_later_crossing_can_satisfy_delta_zero():
    """Whether some rational start has Delta = 0 at a crossing after the first is not decided.
    The analytic bound |F| <= C/S^2 still holds there (if H16 holds on that ascent), but F is no
    longer a rational number of controlled height, and note 132 says only that algebraic
    approximations of small height are far away from the later crossing states."""
    return sorry(
        "LATER: nonemptiness and rational points of the pull-back of W^s_loc by the return map; "
        "equivalently an effective height bound for the later-crossing value of F"
    )
