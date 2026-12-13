"""Lemma b4-o-oscillatory-a6-binding-realization: the diagonal limit REALIZES the bindings.

Group o-oscillatory (nodes O1, O2 of LEAF_B.md); interface between O1's orbit and O2's
divergence. Inventory residuals o-oscillatory-r19 (every binding interval realized) and
o-oscillatory-r20 (the diagonal limit).

One normalisation as in b4-o-oscillatory-cycle-calculus and b4-o-oscillatory-real-diagonal:
G times total mass one, so the outer Kepler term is 1 / R and all numbers are dimensionless.
On a visit of note 41 with peak radius M the binding is b = 1 / M - j / (2 M^2) (j = h^2, the
flipped outer Kepler energy at the turn R' = 0), so the sandwich 3 / 4 <= b M <= 1 holds and
b < 3 / (4 T) forces M > T.

The lemma has these parts. This program checks the EXACT ARITHMETIC of each; the analysis (a
single forward orbit, the note 143 fixed point, the diagonal extraction, the bounded-gap
alternative) is proved by hand in the .md and listed there as the read-only joins J-fix,
J-eq, J-cmp, J-ODE, J-force, J-clr.

  (A) REALIZATION. A closed interval I_i = [l_i, u_i] strictly inside (0, b_i) is still
      strictly inside after the diagonal limit: beta_i = lim_k beta_i^(k) with beta_i^(k) in
      I_i satisfies 0 < l_i <= beta_i <= u_i < b_i. Lemma
      `a_realized_binding_keeps_a_strict_interval_margin`.

  (B) NO ESCAPE / PEAK ABOVE TARGET. The realized binding keeps the strict peak bound:
      4 beta_i M_i >= 3, beta_i <= u_i < b_i and 4 b_i T_i <= 3 give M_i > T_i. So an orbit
      realizing the interval has its trip-i peak above the target. Lemma
      `the_realized_binding_keeps_the_peak_above_its_target`.

  (C) DIVERGENCE. The peak bound is monotone in the binding bound, so b_i -> 0 forces
      M_i -> infinity: 4 b_i M_i >= 3 and 0 < b_i <= bstar give M_i >= 3 / (4 bstar).
      Lemma `the_peak_bound_diverges_with_the_binding_bound`.

  (D) BOUNDED GAPS PER INDEX (NEW). The trip duration of the finite realization x_k is
      bounded per index, uniformly in the diagonal index k: the sandwich gives beta M <= 1
      and beta >= l_i, hence the peak M <= 1 / l_i, and the note 41 (1) walk bound
      D <= 8 M^2 / sqrt(S) turns this into D <= 8 / (l_i^2 sqrt(S)), an i-only bound. Lemmas
      `the_trip_duration_is_bounded_by_the_binding_floor` and
      `the_diagonal_index_does_not_move_the_trip_bound`. This is what makes the
      bounded-gap alternative (BG) of the diagonal step a theorem for the note 143
      construction rather than a hypothesis, so no case (UG) is lost.

  (E) THE TWO READINGS OF "UNIFORM MARGIN". The margin that the diagonal step needs is
      uniform in the diagonal index k; it is NOT uniform in the trip index i. The strong
      reading is refuted by the arithmetic: 4 beta M >= 3 and beta M <= 1 give
      3 / (4 M) <= beta <= 1 / M, so a sequence with M_i -> infinity has inf_i beta_i = 0 and
      carries no positive lower binding margin uniform in i. Lemmas
      `a_level_uniform_lower_margin_is_impossible` and
      `the_binding_margin_is_uniform_in_the_diagonal_index`.

JOINS MADE BY READING (no program checks them; the .md carries the hand proof):

  * J-fix. The finite Brouwer/Sperner fixed point of note 143 section 4 (read; not rechecked).
  * J-eq. The implicit-function / C^1-extension block of note 143 section 3 and note 142
          sections 1-2 (read in full; not rechecked). On this chart the passage time is a
          continuous (hence bounded) function of the section data, by continuous dependence
          and transversality (J-ODE / J-cmp), not by J-eq alone.
  * J-cmp. Arzela-Ascoli / diagonal extraction on a compact set (read; not re-derived).
  * J-ODE. The flow is a continuous semigroup on compact time intervals (standard; used).
  * J-force. The visit estimate -2 / R^2 <= R'' <= -1 / (2 R^2) and the walk bound
          v^2 <= 4 / R (via the cycle calculus, resting on the force bound |W| <= C / R^4 of
          note 37 section 2 and the smallness of note 41 section 1).
  * J-clr. The clearance input: note 143 section 1 (per-leg strict clearance) and note 142
          section 3 (first variation of the minimum). Read in full; not rechecked.

Sources, read status (see the .md): note 143 (read in full), note 142 (read in full),
note 41 (read in full), note 37 section 2, note 92 section 1, o1/o2/o6/o7/o8,
b4-o-oscillatory-cycle-calculus, b4-o-oscillatory-real-diagonal and
b4-o-oscillatory-cycle-invariance (read). Nothing rests on a source that was not opened.
"""

from chemlean import *

M, b, T = (unknown(n, above=0) for n in ("M", "b", "T"))
beta, lo, u = (unknown(n, above=0) for n in ("beta", "lo", "u"))
bstar, Mstar, eps = (unknown(n, above=0) for n in ("bstar", "Mstar", "eps"))
D1, G1, D2, G2 = (unknown(n, above=0) for n in ("D1", "G1", "D2", "G2"))
W = unknown("W", above=0)
beta1, beta2 = (unknown(n, above=0) for n in ("beta1", "beta2"))
M1, M2 = (unknown(n, above=0) for n in ("M1", "M2"))


@theorem
def a_realized_binding_keeps_a_strict_interval_margin():
    """lo > 0, lo <= beta <= u < b give lo <= beta < b and beta > 0.

    The selected interval I_i = [lo_i, u_i] is closed and strictly inside (0, b_i). A limit
    binding beta_i = lim_k beta_i^(k) with beta_i^(k) in I_i is again in I_i, so the STRICT
    bound u_i < b_i survives the diagonal limit. This is part (A) of the lemma: the diagonal
    limit realizes the interval, it does not loosen it.
    """
    with given(lo > 0, lo <= beta, beta <= u, u < b, example=[lo == 1, beta == 2, u == 3, b == 4]):
        return show(beta < b) and show(beta > 0) and show(lo <= beta)


@theorem
def the_realized_binding_keeps_the_peak_above_its_target():
    """4 beta M >= 3, beta <= u, u < b, 4 b T <= 3, beta > 0, u > 0, T > 0 give M > T.

    The peak/binding sandwich 4 beta M >= 3 (cycle calculus, o6 Proposition 1) survives the
    limit with beta <= u, so M >= 3 / (4 u); the interval top u < b and the target rule
    4 b T <= 3 give 4 u T < 3, hence M > T. Part (B): the realized trip i still has its peak
    above the target, and the orbit does not escape at the target level.
    """
    with given(
        4 * beta * M >= 3,
        beta <= u,
        u < b,
        4 * b * T <= 3,
        beta > 0,
        u > 0,
        T > 0,
        example=[beta == 1, M == 1, u == 2, b == 3, T == 7 / 32],
    ):
        return (
            show(4 * u * M >= 3, using=[4 * beta * M >= 3])
            and show(4 * u * T < 4 * b * T, using=[u < b])
            and show(4 * u * T < 3, using=[4 * u * T < 4 * b * T])
            and show(M > T, using=[4 * u * M >= 3, 4 * u * T < 3])
        )


@theorem
def the_peak_bound_diverges_with_the_binding_bound():
    """4 b M >= 3 and 0 < b <= bstar give 4 bstar M >= 3, that is M >= 3 / (4 bstar).

    Part (C): taking the binding bound to zero, b_i <= bstar -> 0, forces the peak up without
    limit, M_i >= 3 / (4 bstar). With T_i = 3 / (4 b_i) this is exactly M_i >= T_i, and
    b_i -> 0 gives M_i -> infinity: unbounded peaks on the single orbit.
    """
    with given(4 * b * M >= 3, b <= bstar, b > 0, bstar > 0, example=[b == 1, bstar == 2, M == 1]):
        return show(4 * bstar * M >= 4 * b * M) and show(
            4 * bstar * M >= 3, using=[4 * bstar * M >= 4 * b * M]
        )


@theorem
def the_trip_duration_is_bounded_by_the_binding_floor():
    """0 < lo <= beta, beta * M <= 1, M > 0, D1 * W <= 8 * M * M, W > 0 give
    D1 * lo * lo * W <= 8, that is D1 <= 8 / (lo * lo * W).

    Part (D): the peak of a visit with binding beta >= lo is at most 1 / lo (the sandwich
    beta M <= 1), and the visit's whole duration obeys D * W <= 8 M^2, where W = sqrt(S): at
    R = S the walk bound v^2 <= 4 / R (note 41 (1)) gives |R'| <= 2 / sqrt(S) = 2 / W, and
    |R''| >= 1 / (2 R^2) >= 1 / (2 M^2), so the up-leg costs at most 4 M^2 / W. Hence the trip
    duration is at most 8 / (lo^2 W) = 8 / (lo^2 sqrt(S)), a bound in the interval floor lo
    and the section radius S alone. Along the diagonal family this same lo governs every k
    (the interval I_i is chosen once), so the trip duration of the finite realization x_k is
    bounded uniformly in the diagonal index k: the bounded-gap alternative (BG) of the limit
    holds for every fixed index i. (W = sqrt(S) is the join J-force; the S-free arithmetic is
    what is checked here.)
    """
    with given(
        lo > 0,
        lo <= beta,
        beta * M <= 1,
        M > 0,
        D1 * W <= 8 * M * M,
        W > 0,
        example=[lo == 1, beta == 1, M == 1, D1 == 1, W == 8],
    ):
        return (
            show(lo * M <= beta * M, using=[lo <= beta])
            and show(lo * M <= 1, using=[lo * M <= beta * M, beta * M <= 1])
            and show(M * M * lo * lo <= 1, using=[lo * M <= 1])
            and show(D1 * W * lo * lo <= 8 * M * M * lo * lo, using=[D1 * W <= 8 * M * M])
            and show(8 * M * M * lo * lo <= 8, using=[M * M * lo * lo <= 1])
            and show(
                D1 * lo * lo * W <= 8,
                using=[D1 * W * lo * lo <= 8 * M * M * lo * lo, 8 * M * M * lo * lo <= 8],
            )
        )


@theorem
def the_diagonal_index_does_not_move_the_trip_bound():
    """Two members of the diagonal family, both with binding in [lo, u] for the SAME lo > 0,
    obey the SAME trip bound 8 / (lo^2 W) with the same W = sqrt(S): the bound does not depend
    on the index k.

    Part (D), the uniformity the limit needs. The interval I_i = [lo_i, u_i] is chosen once,
    before k -> infinity, so the floor lo_i is the same for every finite realization x_k. The
    bound 8 / (lo_i^2 W) is therefore uniform in k; that is why the durations D_i^(k) have a
    finite limit D_i with D_i * lo_i * lo_i * W <= 8, and the diagonal step keeps a finite
    passage instead of degenerating to the (UG) ray.
    """
    with given(
        lo > 0,
        lo <= beta1,
        beta1 * M1 <= 1,
        M1 > 0,
        D1 * W <= 8 * M1 * M1,
        lo <= beta2,
        beta2 * M2 <= 1,
        M2 > 0,
        D2 * W <= 8 * M2 * M2,
        W > 0,
        example=[lo == 1, beta1 == 1, M1 == 1, D1 == 1, beta2 == 1, M2 == 1, D2 == 1, W == 8],
    ):
        return (
            show(lo * M1 <= 1, using=[lo <= beta1, beta1 * M1 <= 1])
            and show(M1 * M1 * lo * lo <= 1, using=[lo * M1 <= 1])
            and show(
                D1 * lo * lo * W <= 8,
                using=[D1 * W <= 8 * M1 * M1, M1 * M1 * lo * lo <= 1],
            )
            and show(lo * M2 <= 1, using=[lo <= beta2, beta2 * M2 <= 1])
            and show(M2 * M2 * lo * lo <= 1, using=[lo * M2 <= 1])
            and show(
                D2 * lo * lo * W <= 8,
                using=[D2 * W <= 8 * M2 * M2, M2 * M2 * lo * lo <= 1],
            )
        )


@theorem
def the_binding_margin_is_uniform_in_the_diagonal_index():
    """beta^(k) in [lo, u] for every k and u < b give beta^(k) <= u < b for every k.

    Part (E), the reading the diagonal step NEEDS. The interval I_i is chosen ONCE, before the
    subsequence k_j -> infinity. So the margin u_i - beta_i^(k) >= 0 and the gap b_i - u_i > 0
    are the SAME for every k: the strictness that the limit must keep is uniform in the
    diagonal index. Lemma `a_realized_binding_keeps_a_strict_interval_margin` is the
    k-independent statement; here the point is only that the bound does not move with k.
    """
    with given(lo > 0, lo <= beta, beta <= u, u < b, example=[lo == 1, beta == 2, u == 3, b == 4]):
        return show(beta <= u) and show(u < b) and show(beta < b)


@theorem
def a_level_uniform_lower_margin_is_impossible():
    """beta M <= 1, M >= Mstar > 0, Mstar >= 1 / eps, beta >= 0 give beta <= eps.

    Part (E), the reading that is FALSE. The sandwich beta M <= 1 forces beta <= 1 / M, and
    M >= Mstar gives beta <= 1 / Mstar. If the peaks diverge, M_i -> infinity, then Mstar may
    be taken as large as we like, so beta_i is pushed below every positive eps: inf_i beta_i =
    0. There is NO positive lower bound on the bindings uniform in i, so a "level-uniform
    margin" (one delta_i bounded below for all trips) cannot exist on a divergent orbit, and
    the diagonal step must not be read that way. This is the arithmetic behind Theorem A of
    b4-o-oscillatory-cycle-invariance (`inf_N beta = 0`, no compact N).
    """
    with given(
        beta * M <= 1,
        Mstar <= M,
        Mstar * eps >= 1,
        M > 0,
        Mstar > 0,
        eps > 0,
        beta >= 0,
        example=[beta == 1 / 4, M == 4, Mstar == 4, eps == 1 / 4],
    ):
        return (
            show(Mstar * beta <= 1, using=[Mstar * beta <= beta * M])
            and show(beta <= 1 / Mstar, using=[Mstar * beta <= 1])
            and show(1 / Mstar <= eps, using=[Mstar * eps >= 1])
            and show(beta <= eps, using=[beta <= 1 / Mstar, 1 / Mstar <= eps])
        )


@theorem
def the_crossings_of_one_orbit_are_ordered():
    """alpha_1 = 0, omega_1 = alpha_1 + D_1, alpha_2 = omega_1 + G_1, omega_2 = alpha_2 + D_2,
    with D_i > 0 and G_i > 0, give alpha_1 < omega_1 < alpha_2 < omega_2.

    Part (A)-(B) skeleton: the realized trips are the crossings of ONE forward orbit, ordered
    in time. The relation p_{i+1} = Phi^{G_i}(q_i) and q_i = Phi^{D_i}(p_i) (hand, J-ODE) makes
    the limit a single solution, not unrelated pieces; positive durations and gaps make the
    starts strictly increasing, so no finite time accumulates crossings. The unit gap
    G_i >= 1 of note 92 suffices for alpha_i -> infinity; the divergence of the peaks supplies
    the O2 conclusion limsup R = infinity separately.
    """
    with given(D1 > 0, G1 > 0, D2 > 0, example=[D1 == 1, G1 == 1, D2 == 1]):
        alpha1, omega1 = 0, D1
        alpha2, omega2 = D1 + G1, D1 + G1 + D2
        return (
            show(alpha1 < omega1)
            and show(omega1 < alpha2, using=[G1 > 0])
            and show(alpha2 < omega2, using=[D2 > 0])
        )


@theorem
def the_whole_binding_realization_arithmetic():
    """The exact arithmetic of the binding realization (joins J-fix, J-eq, J-cmp, J-ODE,
    J-force, J-clr are in the .md). Parts (A) to (E)."""
    return (
        a_realized_binding_keeps_a_strict_interval_margin()
        and the_realized_binding_keeps_the_peak_above_its_target()
        and the_peak_bound_diverges_with_the_binding_bound()
        and the_trip_duration_is_bounded_by_the_binding_floor()
        and the_diagonal_index_does_not_move_the_trip_bound()
        and the_binding_margin_is_uniform_in_the_diagonal_index()
        and a_level_uniform_lower_margin_is_impossible()
        and the_crossings_of_one_orbit_are_ordered()
    )


# Prints:
#
#     realized binding in [lo,u] subset (0,b): strict and uniform in the diagonal index;
#     trip duration <= 8/(lo^2 sqrt(S)) per index, so the bounded-gap step (BG) holds with
#     no loss; M > T from 4 beta M >= 3 and 4 b T <= 3; M >= 3/(4 bstar) as bstar -> 0;
#     no positive level-uniform lower margin when peaks diverge: ok
#
@main
def show_binding_realization():
    print("realized binding in [lo,u] subset (0,b): strict and uniform in the diagonal index;")
    print("trip duration <= 8/(lo^2 sqrt(S)) per index, so the bounded-gap step (BG) holds with")
    print("no loss; M > T from 4 beta M >= 3 and 4 b T <= 3; M >= 3/(4 bstar) as bstar -> 0;")
    print("no positive level-uniform lower margin when peaks diverge: ok")
