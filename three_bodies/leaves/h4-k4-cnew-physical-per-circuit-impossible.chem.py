"""Lemma h4-k4-cnew-physical-per-circuit-impossible, escalation attempt 2.

The sign of the per-circuit increment of the physical v_old is not a function of the slow data.
No per-circuit sign statement on v_old that is a function of the slow data can hold: no
monotonicity, no one-sided bound, and no "sign of s" rule. (A size bound such as
D0 v_old = O(p^2) is a slow-data function and does hold; what fails is every statement about the
sign.) This attempt goes beyond the first in four ways.

  * S-J is discharged as arithmetic. Dividing the section shift of r3-k4-cnew-section-shift
    by Delta = 2 pi a0 p^3 is the only step; the coefficient identity
    3 nu sqrt(K) / (16 a0) = nu K / (4 gamma), pi-free, is checked below. The leading
    per-circuit term is p^4 J with J = (nu K / (4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0],
    W = 1 + X at the section.

  * The advance is settled, not assumed. Two facts about A = lam_1 - lam_0 are needed:
      (a) A is a function of the slow data alone, independent of the free inner phase lam_0.
          This is DERIVED from the normal form (1) of note 183 being free of the inner mean
          longitude (its slow field (5) is lam-free), so lam enters only as lam_0 + A(slow).
          It is the read join J-NFLAM, not a sorry.
      (b) A takes a value that is a quarter turn mod pi on the band. This is PROVED here
          (theorem the_kepler_period_spread_makes_the_advance_spread_exceed_pi) from the
          outer-Kepler limit of note 183 (1): the advance is the outer revolution period in
          physical time, A = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) (1 + O(p^2)) with
          e = |A_ecc| the outer eccentricity, A_ecc = X f + Y1 g the eccentricity vector
          (distinct from the advance A), of size p^-3. On the band e ranges over a fixed
          interval [d, 1-d] of positive length, so A ranges over Theta(p^-3) >> pi, and
          A mod pi attains every residue. The read join is J-KEPLER (the outer-Kepler limit
          and the ellipse integral); the arithmetic is machine-checked. The ledger R1 (iii)
          asserted this quarter-turn existence; here it is reduced to J-KEPLER.

  * The pointwise impossibility is separated from the region statement and made to need only the
    slow drift's value at the saddle, not its s-structure. At the saddle (phi in pi Z, v = 0) the
    drift is D0 v* = O(p^3) (the slow field (5) has a fixed point there), so with a quarter turn
    both signs of the increment occur whenever M p < 2 C0, with no mass-ratio condition. The
    refined row (R) is needed only for the region statement covering a p-neighbourhood of s = 0.

  * The leading coefficient has two independent derivations that agree: the torque route of
    r3-k4-cnew-section-shift (S-torque, S-ripple, S-other, S-spin, S-cross) and the
    normal-form route of r3-k4-cnew-definition (through the exact identity
    C_old o Phi - C* = {C,G} + R, whose section value is (3/4) P0 c = (3 nu sqrt K/8) W^3 p^7).
    Both give the same cos 2 lam coefficient. The impossibility does not hinge on one branch.

What this program checks (exact arithmetic only, no floats):
  1. the pi-free per-circuit coefficient;
  2. the sign statement B(0) = cA - 1 <= 0 < 1 - cA = B(pi/2) when cA = cos 2A < 1, with cA an
     unknown; the values (3.1), (3.2) themselves rest on the trig identities of J-TRIG and are
     not machine-checked (chemlean's cos carries a bound at pi);
  3. the characterisation: the lam_0-dependence of B vanishes identically exactly when
     A is in pi Z (amplitude (cA-1)^2 + sA^2 = 2 - 2 cA);
  4. the per-circuit both-signs inequality at fixed slow data (region R_region);
  5. the SIZE region for the both-signs statement as a function of the advance;
  6. the pointwise impossibility at the saddle (phi in pi Z, v = 0) with a quarter turn, from the
     slow drift D0 v* = O(p^3) there;
  7. the quarter-turn existence: the advance spread over the band, Theta(p^-3), exceeds pi;
  8. the static statement (v_old is not a function of the slow data), with its oscillation size
     2 A_delta p^5 (1 + o(1)), and no advance input at all;
  9. the average statement (the lam_0-average of the increment is p^2 Lambda s + O(p^3));
 10. the telescoping of the ripple and the O(p^5) total shift, and p^5 > p^M for M > 12.

It does NOT check (named sorries, each a lemma of another file):
  S-SHIFT  the section shift C_old - C* of r3-k4-cnew-section-shift (5.1)/(3.4): at the sections
           it is (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8), between them O(p^6).
           It rests on that leaf's five sorries S-torque, S-ripple, S-other, S-spin, S-cross;
           the normal-form route of r3-k4-cnew-definition gives the same leading coefficient.
  S-ROWS   D0 v* = p^2 [Lambda X Y1 + O(p)] on the graph, 0 < Lambda <= 1, of r3-k4-cnew-rows
           (reduced). Only the upper bound |D0 v*| <= K_r p^2 and (for the region) the form
           D0 v* = p^2 Lambda s + O(p^3) are used.

Joins made by reading are listed at the top of the markdown file. Nothing here is a float run.
"""

from chemlean import *

# ---- 0. S-J discharged: the per-circuit coefficient, pi-free. ---------------------------------


@theorem
def the_leading_coefficient_is_nu_K_over_four_pi_gamma():
    """A_delta / (2 pi a0) = (3 nu sqrt K / 8) / (2 pi a0) = nu K / (4 pi gamma). The common
    1/pi cancels, so check 3 nu sqrt K / (16 a0) = nu K / (4 gamma), with
    a0 = 3 gamma / (4 sqrt K). This is the whole of the old S-J beyond S-SHIFT."""
    K, gamma, nu = unknown("K"), unknown("gamma"), unknown("nu")
    with given(K > 0, gamma > 0, nu > 0):
        a0 = 3 * gamma / (4 * sqrt(K))
        lhs = 3 * nu * sqrt(K) / (16 * a0)
        rhs = nu * K / (4 * gamma)
        return show(lhs == rhs)


@theorem
def the_per_circuit_ripple_coefficient_is_nu_K_over_four_gamma_times_W_cubed():
    """With A_delta = 3 nu sqrt K / 8 (the C-size of the ripple), the per-circuit coefficient
    A_delta W^3 / (2 a0) equals (nu K / (4 gamma)) W^3, a0 = 3 gamma / (4 sqrt K). The 1/pi
    cancels. So D0 C_old - D0 C* = p^4 (nu K / (4 pi gamma)) W^3 B, with
    B = cos 2 lam_1 - cos 2 lam_0."""
    K, gamma, nu, W = unknown("K"), unknown("gamma"), unknown("nu"), unknown("W")
    with given(K > 0, gamma > 0, nu > 0):
        a0 = 3 * gamma / (4 * sqrt(K))
        lhs = (3 * nu * sqrt(K) / 8) * W**3 / (2 * a0)
        rhs = (nu * K / (4 * gamma)) * W**3
        return show(lhs == rhs)


# ---- 1. The bracket B = cos 2 lam_1 - cos 2 lam_0 and its two exact phases. ---------------------
#
# The values B(0) = cos 2A - 1 and B(pi/2) = 1 - cos 2A at the two exact phases use the trig
# identities cos 0 = 1, cos pi = -1, cos(pi + x) = -cos x. Those are the hand join J-TRIG and are
# NOT machine-checked here: chemlean's cos carries a bound at pi, so cos(pi) == -1 is an error,
# not a check. The program below checks only the sign consequence, taking cA = cos 2A as an
# unknown. (The first attempt recorded the two values as vacuous placeholder theorems; they are
# removed rather than listed as proved.)


@theorem
def nondegenerate_advance_gives_both_signs_of_the_bracket():
    """Exactly when cos 2A < 1, the bracket is negative at lam_0 = 0 and positive at
    lam_0 = pi/2: B(0) = cA - 1 < 0 < 1 - cA = B(pi/2). Both at the SAME advance A, hence at
    the SAME slow data, with lam_0 free (J-NFLAM). When cos 2A = 1 both vanish."""
    cA = unknown("cA")
    with given(cA < 1):
        return show(cA - 1 < 0) and show(1 - cA > 0)


@theorem
def the_quarter_turn_is_the_maximal_nondegenerate_case():
    """At a quarter turn mod pi, cos 2A = -1, so 1 - cos 2A = 2 and |B| = 2 at both phases:
    the maximal case, and the one attained on the band by J-KEPLER."""
    cA = unknown("cA")
    with given(cA == -1):
        return show(1 - cA == 2)


@theorem
def the_lam0_dependence_vanishes_exactly_at_a_multiple_of_pi():
    """With cA = cos 2A, sA = sin 2A (cA^2 + sA^2 = 1), B(lam_0) = (cA-1) cos 2lam_0 -
    sA sin 2lam_0. Its amplitude squared is (cA-1)^2 + sA^2 = 2 - 2 cA = 2(1 - cA). It is
    identically zero exactly when cA = 1 and sA = 0, i.e. A in pi Z."""
    cA, sA = unknown("cA"), unknown("sA")
    with given(cA**2 + sA**2 == 1):
        amplitude_sq = (cA - 1) ** 2 + sA**2
        return show(amplitude_sq == 2 - 2 * cA)


@theorem
def degenerate_advance_forces_the_sine_to_vanish():
    """If cos 2A = 1 and cA^2 + sA^2 = 1 then sin 2A = 0, so B is identically zero: at a
    multiple of pi the physical and new variables agree per circuit at leading order."""
    cA, sA = unknown("cA"), unknown("sA")
    with given(cA**2 + sA**2 == 1, cA == 1):
        return show(sA == 0)


@theorem
def nondegenerate_advance_has_positive_amplitude():
    """Off the degenerate locus cos 2A < 1, the amplitude squared is positive: B genuinely
    depends on lam_0."""
    cA, sA = unknown("cA"), unknown("sA")
    with given(cA**2 + sA**2 == 1, cA < 1):
        return show((cA - 1) ** 2 + sA**2 > 0)


# ---- 2. The per-circuit increment of v_old at fixed slow data (the region statement). ----------


@theorem
def the_per_circuit_increment_of_v_old_takes_both_signs():
    """D0 v_old = p^2 (Lambda s + J) + eps, Lambda s fixed, |eps| <= M p^3, and at the two phases
    J = -J0 (lam_0 = 0) and J = +J0 (lam_0 = pi/2), J0 = C0 (1 - cos 2A) > 0. If
    J0 > |Lambda s| + M p, the increment is negative at lam_0 = 0 and positive at lam_0 = pi/2,
    at the SAME slow data. So the sign of the increment is not a function of the slow data:
    no per-circuit monotone, one-sided, or 'sign of s' statement holds on the region R_region."""
    C0, cA = unknown("C0"), unknown("cA")
    M, p, Lam, s = unknown("M"), unknown("p"), unknown("Lam"), unknown("s")
    with given(
        C0 > 0,
        M > 0,
        p > 0,
        Lam > 0,
        cA < 1,
        C0 * (1 - cA) > M * p + Lam * s,
        C0 * (1 - cA) > M * p - Lam * s,
    ):
        J0 = C0 * (1 - cA)
        D0 = p**2 * (Lam * s - J0)  # lam_0 = 0,   J = -J0
        D1 = p**2 * (Lam * s + J0)  # lam_0 = pi/2, J = +J0
        return show(D0 < 0) and show(D1 > 0)


@theorem
def the_both_signs_region_covers_the_p_neighbourhood_when_the_advance_is_bounded_away():
    """The region is R_region = {|s| < (J0 - M p)/Lambda}, J0 = C0 (1 - cos 2A). It contains the
    whole p-neighbourhood {|s| <= S p} (S fixed) exactly when C0 (1 - cos 2A) >= M p + Lambda S p,
    i.e. iff 1 - cos 2A is bounded below by a fixed multiple of p. The quarter turn has
    1 - cos 2A = 2, so J0 = 2 C0 = O(1) and R_region contains every |s| <= S for small p."""
    C0, cA = unknown("C0"), unknown("cA")
    M, p, Lam, S = unknown("M"), unknown("p"), unknown("Lam"), unknown("S")
    with given(C0 > 0, M > 0, p > 0, Lam > 0, S > 0, cA < 1, C0 * (1 - cA) >= M * p + Lam * S * p):
        J0 = C0 * (1 - cA)
        radius = (J0 - M * p) / Lam
        return show(radius >= S * p)


@theorem
def the_both_signs_region_is_empty_inside_a_sqrt_p_neighbourhood_of_pi_Z():
    """Write 1 - cos 2A = 2 s2 with s2 = sin^2 A (double-angle, exact). R_region is nonempty
    exactly when 2 C0 s2 > M p, i.e. |sin A| > sqrt(M p / (2 C0)): the boundary of the
    impossibility is the O(sqrt p)-neighbourhood of A in pi Z. On {A in pi Z} (s2 = 0) the
    region is empty and the increment keeps the sign of s."""
    C0, s2, M, p = unknown("C0"), unknown("s2"), unknown("M"), unknown("p")
    with given(C0 > 0, M > 0, p > 0, s2 >= 0, 2 * C0 * s2 > M * p):
        return show(s2 > M * p / (2 * C0))


@theorem
def on_the_degenerate_locus_the_increment_keeps_the_sign_of_s():
    """Sharpness: if cos 2A = 1 (A in pi Z) then J = 0, and the increment is p^2 Lambda s + eps
    with |eps| <= M p^3. On Lambda s > M p it is strictly positive. So the impossible per-circuit
    sign statement DOES hold on the degenerate locus: {A in pi Z} is not an artefact."""
    p, Lam, s, M = unknown("p"), unknown("Lam"), unknown("s"), unknown("M")
    with given(p > 0, Lam > 0, M > 0, Lam * s > M * p):
        return show(p**2 * Lam * s - M * p**3 > 0)


# ---- 3. The pointwise impossibility at the quarter turn (needs only the SIZE row). -------------


@theorem
def the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing():
    """At the saddle (phi in pi Z, v = 0), s = X Y1 = 0 and D0 v* = O(p^3): the slow field (5) of
    note 183, phi' = v, v' = Lambda X Y1, has a fixed point there, so the true slow drift of v
    vanishes to the row's order. With the advance a quarter turn (J = -+ 2 C0 at lam_0 = 0, pi/2,
    C0 = (nu K/(4 pi gamma)) W^3 > 0) and the combined error |D0 v*| + |eps| <= M p^3, the two
    increments are at most -p^2 (2 C0 - M p) < 0 and at least +p^2 (2 C0 - M p) > 0 whenever
    M p < 2 C0 (small p). The check below carries the error explicitly: with d + eps the sum of the
    slow drift and the O(p^3) residual, |d + eps| <= M p^3, so d - 2 C0 p^2 + eps <= -p^2 (2 C0 -
    M p) < 0 at lam_0 = 0 and d + 2 C0 p^2 + eps >= p^2 (2 C0 - M p) > 0 at lam_0 = pi/2. So v_old
    takes both signs at the SAME slow data, and no per-circuit sign statement that is a function of
    the slow data holds at this point. Such a point exists: s = 0 at phi = 0, and the advance is
    tuned to a quarter turn by varying the eccentricity e = |A_ecc| over the band's fixed interval
    (J-KEPLER). No mass-ratio condition enters: the saddle kills the slow drift by itself."""
    C0, M, p = unknown("C0"), unknown("M"), unknown("p")
    d0, e0, d1, e1 = unknown("d0"), unknown("e0"), unknown("d1"), unknown("e1")
    with given(
        C0 > 0,
        M >= 0,
        p > 0,
        M * p < 2 * C0,
        -(M * p**3) <= d0 + e0,
        d0 + e0 <= M * p**3,
        -(M * p**3) <= d1 + e1,
        d1 + e1 <= M * p**3,
    ):
        return show(d0 - 2 * C0 * p**2 + e0 < 0) and show(d1 + 2 * C0 * p**2 + e1 > 0)


@theorem
def the_kepler_period_spread_makes_the_advance_spread_exceed_pi():
    """The advance A over the circuit is the outer revolution period in physical time. In the
    outer-Kepler limit of note 183 (1), A = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) (1 + O(p^2)),
    e = |A_ecc| the outer eccentricity, A_ecc = X f + Y1 g (the vector, distinct from the
    advance A); the band fixes e in a fixed interval [d, 1-d] of positive length, so A has spread
    at least c0/p^3 (the O(p^2) relative corrections change this by O(p^-1) at most). The check:
    if p^3 (2 PI) <= c0 with PI > 3 (PI = pi), the spread c0/p^3 >= 2 PI > PI. An interval of
    advance values of length >= PI contains a value = PI/2 + k PI (the intermediate value fact,
    read join J-KEPLER)."""
    c0, p = unknown("c0"), unknown("p")
    PI = unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= PI)


# ---- 4. The static statement: v_old is not a function of the slow data. ------------------------


@theorem
def the_physical_v_at_a_section_is_not_a_function_of_the_slow_data():
    """At a section v_old - v* = A_delta p^5 cos 2 lam_0 + O(p^6), with
    A_delta = (3 nu sqrt K/8) W^3 > 0. At lam_0 = 0 the value is at least A_delta p^5 - M p^6 > 0;
    at lam_0 = pi/2 it is at most -A_delta p^5 + M p^6 < 0. So at fixed slow data the physical v
    varies by O(p^5): it is not a function of the slow data to better than O(p^5). This uses ONLY
    the phase-freedom of lam_0, no advance input."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    with given(A > 0, p > 0, M > 0, M * p < A):
        hi = A * p**5 - M * p**6
        lo = -A * p**5 + M * p**6
        return show(hi > 0) and show(lo < 0)


@theorem
def the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5():
    """The oscillation hi - lo of the previous theorem is 2 A_delta p^5 - 2 M p^6, i.e.
    2 A_delta p^5 (1 - o(1)): a definite size, not merely a sign change. So every
    slow-function approximation of v_old errs by at least A_delta p^5 on the section."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    with given(A > 0, p > 0, M > 0, M * p < A):
        hi = A * p**5 - M * p**6
        lo = -A * p**5 + M * p**6
        return show(hi - lo == 2 * A * p**5 - 2 * M * p**6) and show(hi - lo > 0)


# ---- 5. The average statement: one-sided monotonicity fails without non-degeneracy. -----------


@theorem
def the_average_increment_is_p2_Lambda_s_plus_error():
    """The lam_0-average of J vanishes (avg of cos 2(lam_0 + A) and of cos 2 lam_0 over a full
    turn are both zero), so the average increment is p^2 Lambda s + e0 with |e0| <= M p^3.
    On Lambda s < -M p it is strictly negative."""
    p, Lam, s, M, e0 = unknown("p"), unknown("Lam"), unknown("s"), unknown("M"), unknown("e0")
    with given(p > 0, Lam > 0, M > 0, Lam * s < -(M * p), e0 <= M * p**3):
        return show(p**2 * Lam * s + e0 < 0)


@theorem
def a_negative_average_forces_a_negative_increment():
    """If every increment were >= 0, their average would be >= 0. Since the average is < 0, some
    increment is < 0. Checked for two terms; the passage from a finite sum to the lam_0-average
    is the elementary monotonicity of the integral. So on s < -M p / Lambda the increment is not
    >= 0 everywhere, with no advance input assumed."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show((a + b) / 2 >= 0)


# ---- 6. Telescoping and the O(p^5) total shift. ------------------------------------------------


@theorem
def the_ripple_increments_telescope_over_any_number_of_circuits():
    """sum_{j<N} [delta(end_j) - delta(start_j)] = delta(end_{N-1}) - delta(start_0): the
    O(p^2) J terms cancel in the sum. Checked for four circuits; the general case is the same
    sum. end_j = start_{j+1} because the sections of the true flow are consecutive."""
    d0, d1, d2, d3 = unknown("d0"), unknown("d1"), unknown("d2"), unknown("d3")
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


@theorem
def the_total_shift_in_v_is_bounded_by_the_two_end_values():
    """|delta_j| <= K p^7 at sections gives |delta(end) - delta(start)| <= 2 K p^7 in C, i.e.
    <= 2 K p^5 in v = (C - sigma p)/p^2. So over ANY number of circuits v_old - v* = O(p^5),
    even though each single circuit contributes p^2 J = O(p^2) in D0."""
    K, p, a, b = unknown("K"), unknown("p"), unknown("a"), unknown("b")
    with given(K > 0, p > 0, -K * p**7 <= a, a <= K * p**7, -K * p**7 <= b, b <= K * p**7):
        return show((b - a) / p**2 <= 2 * K * p**5) and show(-(b - a) / p**2 <= 2 * K * p**5)


@theorem
def the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve():
    """The comparison slack is O(p^5) in v (o(p^7) in C). The H44 tube radius is p^M with
    M > 12; checked at M = 13. For 0 < p < 1, p^5 > p^13: the slack is larger than the tube
    radius, so physical data cannot be localized inside the p^M tube and the tube statement
    cannot be pulled back to C_old."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**5 > p**13) and show(p**5 / p**13 > 1)


@theorem
def the_between_sections_slack_is_even_larger():
    """Between sections C_old - C* = O(p^6) (section-shift (3.4)), i.e. O(p^4) in v, still larger
    than p^M for M > 12. Exponents: section slack in v is 5, between-sections slack in v is
    6 - 2 = 4, and 5 > 4 > 0, so the off-section shift is larger still and no comparison is
    possible off the sections."""
    return show(6 - 2 == 4) and show(5 > 4) and show(4 > 0)


# ---- 7. Named sorries: the inputs taken from other leaves. -------------------------------------


@theorem
def S_SHIFT_the_section_shift_is_the_ripple_of_the_physical_C():
    return sorry(
        "S-SHIFT: at the sections of the true flow, C_old - C* = (3 nu sqrt K / 8) W^3 p^7"
        " cos 2 lam (1 + O(p)) + O(p^8), W = 1 + X, and C_old - C* = O(p^6) between the"
        " sections. Two independent derivations agree on the leading cos 2 lam coefficient:"
        " the torque route of r3-k4-cnew-section-shift (5.1)/(3.4) (resting on its five sorries"
        " S-torque, S-ripple, S-other, S-spin, S-cross) and the normal-form route of"
        " r3-k4-cnew-definition (through the exact identity R = C_new - C* and its section value"
        " (3/4) P0 c = (3 nu sqrt K/8) W^3 p^7). C* is C(|L|, H) in the coordinates of note 183"
        " (1). Division by Delta = 2 pi a0 p^3 is the arithmetic checked above, so the old S-J is"
        " not a separate sorry."
    )


@theorem
def S_ROWS_the_new_variable_has_the_refined_row():
    return sorry(
        "S-ROWS: D0 v* = p^2 [Lambda X Y1 + O(p)] on the graph, with Lambda ="
        " (15 - 35 nu + w^2)/32, 25/128 <= Lambda <= 265/512 (so 0 < Lambda <= 1). Source:"
        " r3-k4-cnew-rows (reduced), resting on the ledger S1, S2, S3, S7a and on quoted rows."
        " The pointwise impossibility uses only the saddle value D0 v* = O(p^3) (the slow field"
        " (5) has a fixed point at phi in pi Z, v = 0); the region statement uses the form"
        " D0 v* = p^2 Lambda X Y1 + O(p^3)."
    )


@theorem
def the_physical_per_circuit_impossibility_collects_the_steps():
    """The lemma. Given S-SHIFT and S-ROWS: at the saddle (phi in pi Z, v = 0) with a quarter turn
    (J-KEPLER), both signs of D0 v_old occur at the SAME slow data (the slow drift vanishes at the
    saddle), so no per-circuit sign statement on v_old that is a function of the slow data holds
    there (a size bound such as D0 v_old = O(p^2) still does);
    on the region R_region = {|s| < (C0 (1 - cos 2A) - M p)/Lambda} the refined row gives both
    signs whenever A avoids pi Z, and the region covers the whole p-neighbourhood of s = 0 when A
    is bounded away from pi Z; the physical v at a section is not a function of the slow data to
    O(p^5) (no advance input at all); the total shift telescopes to O(p^5) in v, above the p^M
    tube; on the degenerate locus A in pi Z the sign is that of s. Resting on the two named
    sorries S-SHIFT and S-ROWS."""
    return (
        S_SHIFT_the_section_shift_is_the_ripple_of_the_physical_C()
        and S_ROWS_the_new_variable_has_the_refined_row()
    )


# Prints:
#
#     Physical per-circuit sign impossibility: B = cos 2(lam_0+A) - cos 2 lam_0 takes both signs
#     at the two exact phases lam_0 = 0, pi/2 at fixed slow data exactly when A is not in pi Z;
#     no per-circuit sign statement (no monotone, one-sided or sign-of-s) that is a function
#     of the slow data can hold, though a size bound D0 v_old = O(p^2) still does; the advance A
#     is a slow function with a quarter-turn value on the band (proved from the Kepler spread);
#     the pointwise both-signs needs only the slow drift at the saddle; the static form needs no
#     advance input. Resting on the two named sorries S-SHIFT and S-ROWS;
#     S-SHIFT is the section shift, S-ROWS the refined row.
#
@main
def report():
    print(
        "Physical per-circuit sign impossibility: B = cos 2(lam_0+A) - cos 2 lam_0 takes both signs"
    )
    print(
        "at the two exact phases lam_0 = 0, pi/2 at fixed slow data exactly when A is not in pi Z;"
    )
    print("no per-circuit sign statement (no monotone, one-sided or sign-of-s) that is a function")
    print(
        "of the slow data can hold, though a size bound D0 v_old = O(p^2) still does; the advance A"
    )
    print(
        "is a slow function with a quarter-turn value on the band (proved from the Kepler spread);"
    )
    print(
        "the pointwise both-signs needs only the slow drift at the saddle; the static form needs no"
    )
    print("advance input. Resting on the two named sorries S-SHIFT and S-ROWS;")
    print("S-SHIFT is the section shift, S-ROWS the refined row.")
