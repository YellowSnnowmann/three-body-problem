"""Scalar steps of h4-k5-tie-return-map-decision (see the markdown beside it).

This program checks the algebra the leaf uses. It does NOT check the dynamics; every
dynamical step is a join made by reading or a named sorry, listed at the bottom and in
the markdown (J1 to J7).

Run:  uv run chemlean three_bodies/leaves/h4-k5-tie-return-map-decision.chem.py
      uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-return-map-decision.chem.py

Exact result (both commands):
  not finished (21 theorems; resting 4 on sorry, 17 on assumptions)
  --sorries lists exactly: flow_exists_unique_continuous, return_map_is_area_preserving,
  kepler_map_decision_problem_O3, kick_remainder_same_exponent.
The 17 "assumptions" are the `given` nondegeneracy hypotheses of the identities.

Parts:
 1. The return map on the apocentre section (apse roots, section relation, monotonicity).
 2. The trapping-region radial algebra (J5 of r3-k9-uc-uc-escape-open-set-and-refutation).
 3. The branch arithmetic of Theorem D (mutual exclusivity; the dropped fifth case).
 4. The same-exponent bookkeeping of the kick remainder (Rem) (J6).
 5. The U_c plunge radius and the dependence of P0 on T (no constant P0; J7).
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The first-return map Phi on the apocentre section.
# At an apse 2 B R^2 + 2 K R = h^2, w^2 = K^2 + 2 B h^2; with B < 0 the apocentre is the
# larger root, and the section relation T = 2 S B + 2 K carries (S, T) and (S, B) alike.
# ---------------------------------------------------------------------------


@theorem
def apse_roots_solve_the_return_equation():
    """With B < 0, w^2 = K^2 + 2 B h^2: R = (K + w)/(-2B) and R = (K - w)/(-2B) solve 2 B R^2 + 2 K R = h^2."""
    B, h2, K, w = (unknown(s) for s in ("B", "h2", "K", "w"))
    with given(B < 0, K > 0, w * w == K * K + 2 * B * h2, example=[B == -1, h2 == 3 / 2, K == 2, w == 1]):
        ra = (K + w) / (-2 * B)
        rp = (K - w) / (-2 * B)
        return all(
            [
                show(2 * B * ra * ra + 2 * K * ra == h2, using=[w * w]),
                show(2 * B * rp * rp + 2 * K * rp == h2, using=[w * w]),
            ]
        )


@theorem
def return_data_is_again_section_data():
    """On the apocentre section T1 = 2 S1 B1 + 2 K with B1 = T1/(2 S1) - K/S1. So Phi sends launch
    data of one kind to launch data of the same kind, and the return state is enclosed by the same
    rational formulas."""
    S1, T1, K = (unknown(s) for s in ("S1", "T1", "K"))
    with given(S1 > 0, example=[S1 == 4, T1 == 1, K == 2]):
        B1 = T1 / (2 * S1) - K / S1
        return show(2 * S1 * B1 + 2 * K == T1)


@theorem
def new_apocentre_is_the_larger_root():
    """With B1 < 0, w1 >= 0: S1 = (K + w1)/(-2 B1) is the apocentre (the larger root). The two roots
    differ by w1/(-B1) >= 0."""
    B1, K, w1 = (unknown(s) for s in ("B1", "K", "w1"))
    with given(B1 < 0, K > 0, w1 >= 0, example=[B1 == -1, K == 1, w1 == 0]):
        return show((K + w1) / (-2 * B1) - (K - w1) / (-2 * B1) == w1 / (-B1))


@theorem
def apocentre_is_monotone_in_the_binding():
    """S1 <= K/(-B1): -B1 >= K/Smax forces S1 <= Smax. So the return apocentre is controlled by the
    binding at the return, and the escape/compact question is a question about the sequence B_n."""
    S1, B1, K, Smax = (unknown(s) for s in ("S1", "B1", "K", "Smax"))
    with given(B1 < 0, K > 0, Smax > 0, S1 >= 0, S1 * (-B1) <= K, -B1 * Smax >= K,
               example=[S1 == 1, B1 == -1, K == 1, Smax == 1]):
        return show(Smax >= S1, using=[S1 * (-B1 * Smax - K), Smax * (K - S1 * (-B1))])


# ---------------------------------------------------------------------------
# Part 2. The trapping region (J5): positive-speed escape certifiable from a finite state.
# R'' >= -K/R^2 - Co rbar^2/R^4 on the region; the speed loss is at most a quarter of v.
# ---------------------------------------------------------------------------


@theorem
def radial_speed_loss_is_at_most_a_quarter_of_v():
    """With R' >= v at T1 and 8 K' <= v^2 R1, the loss 2 K'/(v R1) over the tail is at most v/4."""
    Kp, v, R1 = (unknown(s) for s in ("Kp", "v", "R1"))
    with given(Kp > 0, v > 0, R1 > 0, 8 * Kp <= v * v * R1, example=[Kp == 1, v == 4, R1 == 2]):
        return show(2 * Kp / (v * R1) <= v / 4, using=[v * v * R1 - 8 * Kp])


@theorem
def radial_speed_stays_above_three_quarters_of_v():
    """If the loss s is at most v/4 then R' >= v - s >= 3v/4 > 0 for all later time: R -> infinity
    with limiting speed at least 3v/4."""
    v, s = (unknown(x) for x in ("v", "s"))
    with given(v > 0, s <= v / 4, example=[v == 4, s == 1]):
        return show(v - s >= 3 * v / 4, using=[v / 4 - s])


@theorem
def periapsis_margin_gives_all_pair_distances_above_one():
    """R1 > 2 rbar and rbar >= q0 > 1 give min(q0, R1/2) > 1: the inner periapsis and the outer
    radius both keep every pair distance above the hit size one."""
    R1, rbar, q0 = (unknown(s) for s in ("R1", "rbar", "q0"))
    with given(2 * rbar < R1, rbar >= q0, q0 > 1, example=[R1 == 5, rbar == 2, q0 == 3 / 2]):
        return all(
            [
                show(R1 / 2 > 1, using=[rbar - q0, q0 - 1]),
                show(q0 > 1),
            ]
        )


# ---------------------------------------------------------------------------
# Part 3. The branch arithmetic of Theorem D. With m = liminf R <= M = limsup R, the three
# cases {M < inf}, {M = m = inf}, {M = inf, m < inf} are mutually exclusive. The four-way
# task partition {hit, certified escape, compact, recurrent} drops zero-speed escape.
# ---------------------------------------------------------------------------


@theorem
def liminf_is_at_most_limsup():
    """m <= M by definition of liminf and limsup."""
    m, M = (unknown(s) for s in ("m", "M"))
    with given(m <= M, example=[m == 0, M == 5]):
        return show(m <= M)


@theorem
def compact_and_escape_are_disjoint():
    """M <= Rmax (compact) and m >= Rmin (R -> inf) force Rmin <= Rmax: the two branches cannot both
    occur unless Rmin <= Rmax, which fails for a genuine escape."""
    m, M, Rmax, Rmin = (unknown(s) for s in ("m", "M", "Rmax", "Rmin"))
    with given(m <= M, Rmax >= M, Rmin <= m, example=[m == 0, M == 1, Rmax == 2, Rmin == -1]):
        return show(Rmin <= Rmax)


@theorem
def compact_and_recurrent_are_disjoint():
    """M <= Rmax (compact) and M >= Rbig (unbounded) force Rbig <= Rmax: bounded and unbounded-in-limsup
    are exclusive."""
    M, Rmax, Rbig = (unknown(s) for s in ("M", "Rmax", "Rbig"))
    with given(Rmax >= M, Rbig <= M, example=[M == 1, Rmax == 2, Rbig == 0]):
        return show(Rbig <= Rmax)


@theorem
def escape_and_recurrent_are_disjoint():
    """m >= Rbig (R -> inf) and m <= Rsmall (returns to a bounded set) force Rbig <= Rsmall: escape and
    recurrence are exclusive."""
    m, Rsmall, Rbig = (unknown(s) for s in ("m", "Rsmall", "Rbig"))
    with given(m >= Rbig, m <= Rsmall, example=[m == 5, Rsmall == 6, Rbig == 4]):
        return show(Rbig <= Rsmall)


@theorem
def zero_speed_escape_is_not_positive_speed_escape():
    """A zero-speed escape has limiting outer speed v_inf = 0, which is below any positive v0 > 0: it is
    not a positive-speed (certified) escape."""
    v_inf, v0 = (unknown(s) for s in ("v_inf", "v0"))
    with given(v_inf == 0, v0 > 0, example=[v_inf == 0, v0 == 1]):
        return show(v_inf < v0)


@theorem
def the_four_named_classes_leave_the_zero_speed_case():
    """With indicators c (compact), e (certified escape), r (recurrent) all zero and z (zero-speed
    escape) one, the four named classes count c + e + r = 0 while z = 1: the four-way partition does
    not cover zero-speed escape."""
    c, e, r, z = (unknown(s) for s in ("c", "e", "r", "z"))
    with given(c == 0, e == 0, r == 0, z == 1, example=[c == 0, e == 0, r == 0, z == 1]):
        return show(c + e + r < z, using=[z])


# ---------------------------------------------------------------------------
# Part 4. The same-exponent kick remainder (Rem). The first-order term is C r with
# r = exp(-2x/3); the next term is C r^2. So the remainder is the first term times r < 1:
# it has the same exponent 2/3 with a smaller prefactor.
# ---------------------------------------------------------------------------


@theorem
def successive_exponential_terms_shrink_by_the_first():
    """With 0 < r < 1, r^2 < r: the second harmonic (exponent 4x/3) is the first (exponent 2x/3) times r."""
    r = unknown("r")
    with given(r > 0, r < 1, example=[r == 1 / 2]):
        return show(r * r < r, using=[r * (1 - r)])


@theorem
def the_remainder_has_the_same_exponent_with_a_smaller_prefactor():
    """With first term C r and remainder C r*r (C > 0, 0 < r < 1): C r^2 < C r. The remainder keeps the
    exponent 2/3 and shrinks the prefactor by r, which is what 'same exponent, smaller prefactor' means."""
    C, r = (unknown(s) for s in ("C", "r"))
    with given(C > 0, r > 0, r < 1, example=[C == 3, r == 1 / 2]):
        return show(C * r * r < C * r, using=[C * r * (1 - r)])


# ---------------------------------------------------------------------------
# Part 5. The U_c plunge radius and the P0 dependence. r_p(Kepler) = S T/(2K - T); it grows with T,
# so P0 = r_p * (2K - T)/S ... depends on T and the sense of rotation: no constant P0 exists.
# ---------------------------------------------------------------------------


@theorem
def u_c_plunge_radius():
    """At an apocentre the Kepler pericentre is r_p = S T/(2K - T): it is fixed by the rational data
    S, T, K, with no error term at leading order."""
    rp, S, T, K = (unknown(s) for s in ("rp", "S", "T", "K"))
    with given(K > 0, S > 0, 2 * K - T > 0, rp * (2 * K - T) == S * T, example=[rp == 2, S == 2, T == 2, K == 2]):
        return show(rp == S * T / (2 * K - T), using=[rp * (2 * K - T)])


@theorem
def plunge_radius_grows_with_T():
    """rp2 - rp1 = 2 K S (T2 - T1) / ((2K - T2)(2K - T1)) > 0 for 0 <= T1 < T2 < 2K. The plunge depth
    is a function of T, so no single constant P0 separates the near regime from the mid regime."""
    S, K, T1, T2, rp1, rp2 = (unknown(s) for s in ("S", "K", "T1", "T2", "rp1", "rp2"))
    with given(S > 0, K > 0, T1 >= 0, T1 < T2, T2 < 2 * K,
               rp1 * (2 * K - T1) == S * T1, rp2 * (2 * K - T2) == S * T2,
               example=[S == 2, K == 2, T1 == 1, T2 == 2, rp1 == 2 / 3, rp2 == 2]):
        return show((rp2 - rp1) * (2 * K - T2) * (2 * K - T1) == 2 * K * S * (T2 - T1),
                    using=[rp1 * (2 * K - T1), rp2 * (2 * K - T2)])


# ---------------------------------------------------------------------------
# Named steps that are not shown (textbook or open; nothing here hides them).
# ---------------------------------------------------------------------------


@theorem
def flow_exists_unique_continuous():
    """NOT shown (textbook, not read): the three-body field is smooth on the open collision-free set,
    so its flow exists, is unique and depends continuously on the start. Theorem C(i) rests on it."""
    return sorry("existence, uniqueness and continuous dependence of the three-body flow")


@theorem
def return_map_is_area_preserving():
    """NOT shown (Poincare's section theorem, textbook, not read): the first-return map of a Hamiltonian
    flow to a transverse codimension-two section is symplectic. Used only for structure."""
    return sorry("the first-return map to the apocentre section is symplectic (area preserving)")


@theorem
def kepler_map_decision_problem_O3():
    """OPEN, named not solved (KM): decide, for the exact first-return map Phi on the section, whether
    the orbit hits, is a certified positive-speed escape, is compact, is a zero-speed escape, or is
    unbounded recurrent. The decision procedure of section 4 is reduced to this."""
    return sorry("decision on the sequence of returns of the exact first-return map (part of O3 of the tree)")


@theorem
def kick_remainder_same_exponent():
    """OPEN (Rem), J6: |delta(B) - (A_1/rho) sin(l0 + 2 varpi)| <= o(1) A_1 with A_1 of exponent
    2/3 in P, uniformly. Needed only for the energy reading of the classification (the escape and
    recurrent branches); Theorem D does not use it."""
    return sorry("the real orbit follows the first-order kick to relative error o(1), same exponent 2/3")
