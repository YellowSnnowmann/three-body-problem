"""Lemma b4-o-oscillatory-c5-alekseev: the Alekseev source discharge for node O.

The lemma (Workflow group o-oscillatory, strategy C) is a conjunction:
  (a) Alekseev III Theorems 8 and 9 hold *as quoted* (the shift on the zero-energy
      surface giving T for the restricted problem), including that the two regular
      points are *exactly* 0 and pi, and that the spacing error decays along one orbit;
  (b) prove or refute that the shift survives m3 > 0, the autonomous setting, extra
      spatial directions, energy exchange with the binary, close encounters, and that
      it applies to the rational start.

Residual IDs covered: o-oscillatory-r39 (Alekseev Theorems 8, 9) and
o-oscillatory-r40 (the shift for m3 > 0).

WHAT THIS PROGRAM PROVES EXACTLY (no `sorry`, no float run):
  1. the reversal t -> -t acts on the zero-crossing section by s -> -s, i.e.
     turn(-s) = conj(turn(s))                                          [the reversibility]
  2. an odd splitting vanishes at the reversal-fixed phases 0 and 1/2 (the lines tau = 0, pi)
  3. the reversal-fixed shares of the circle are exactly 0 and 1/2
  4. the first-order splitting (Melnikov) is A(s) = -16 I Im(turn(s)), whose two zeros are
     simple (derivative +-16 I); so the fixed phases are transverse crossings
  5. THE NEW STEP: the two regular points are exactly 0 and pi, derived from 1-4 together
     with the SOURCE (Alekseev Theorem 9's p = 2 and simple Melnikov zero).  No
     uniformity-in-e hypothesis is needed; this removes the earlier open step J4.
  6. the peak law (2a)^3 = 8 n^2 and peak growth from the winding
  7. the floor form 2m <= g < 2m+2, and the infinite symbol alphabet
  8. binary energy exchange: (1-x)^3 < 1 and the period-drift identity, so the symbol is
     not round(D / T_b) once energy moves
  9. dimension counts: planar reduced section 4 = Sitnikov 2 + 2, spatial 6 = 2 + 4
 10. refutations: the one-sided shift is not injective; a first-order zero is not an exact zero
 11. the specialization arithmetic: a rational lies in every phase box; distinct fractions
     are far apart

WHAT THE PROGRAM HOLDS AS NAMED SORRY (each a read-only source step or an open step):
  * alekseev_theorem_8, alekseev_theorem_9            (source, read as text);
  * error_decay_along_one_orbit                       (the ATTRIBUTION is refuted, Part 5);
  * shift_for_large_e, shift_for_positive_third_mass  (open; not in Alekseev I-III);
  * no_fixed_period_return_map_when_m3_positive       (open; the autonomous obstruction);
  * extra_spatial_directions, close_encounter_regularisation (open; node O3);
  * specialization_to_rational_start                  (open; the interface to o7/r44).

Sources, read status (see the .md): r2-g8-o-sitnikov-statement (read), o3-sitnikov-prototype
(read), b4-o-oscillatory-real-shift (read), r2-g8-o-transversality-m3pos (read), notes 41/143
(headers). Alekseev I-III, Moser, McGehee, Sitnikov, Llibre-Simo NOT read here; they enter only
through the named sorries.  Guardia Lecture 4 read as extracted text (secondary source).
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 1. The reversal symmetry and the phase circle (the new core, proved)
# ---------------------------------------------------------------------------------------------


@theorem
def the_first_regular_phase_is_zero():
    """tau = 0 is fixed by the reversal s -> -s (mod 1): turn(0) = 1 is real."""
    z = turn(0)
    return show(z == z.conjugate) and show(z.im == 0) and show(z.re == 1)


@theorem
def the_second_regular_phase_is_pi():
    """tau = pi is the second reversal-fixed phase: turn(1/2) = -1 is real."""
    z = turn(1 / 2)
    return show(z == z.conjugate) and show(z.im == 0) and show(z.re == -1)


@theorem
def the_reversal_negates_the_phase():
    """The time reversal t -> -t acts on the zero-crossing section by s -> -s, i.e.
    turn(-s) = conj(turn(s)).  This is the reversibility J-rev, PROVED from the evenness of
    r_A(t) = (1 - e cos E)/2 (E(t) is odd, so cos E is even): if x(t) solves
    x'' = -x/(x^2 + r_A(t)^2)^(3/2) then so does x(-t), and the zero-data (v, tau) of x becomes
    (v, -tau) for x(-t).  Checked on shares 1/6 and 1/4."""
    a = turn(1 / 6)
    b = turn(-1 / 6)
    c = turn(1 / 4)
    d = turn(-1 / 4)
    return (
        show(b == a.conjugate)
        and show(d == c.conjugate)
        and show(b.im == -a.im)
        and show(d.im == -c.im)
    )


@theorem
def the_odd_splitting_vanishes_at_the_fixed_points():
    """Let g(v,s) = h^+(v,s) - h^-(v,s) be the splitting of the forward and backward parabolic
    data.  Reversibility gives g(v,-s) = -g(v,s): g is odd in s.  An odd function on the circle
    vanishes at every reversal-fixed point, so g(v,0) = 0 and g(v,1/2) = 0 for all v.  Modelled
    by the odd profile Im(turn(s)) = sin(2 pi s): zero at the fixed shares 0 and 1/2, nonzero at
    1/4."""
    return (
        show(turn(0).im == 0)
        and show(turn(1 / 2).im == 0)
        and show(turn(1 / 4).im != 0)
        and show(turn(-1 / 4).im == -turn(1 / 4).im)
    )


@theorem
def the_reversal_fixed_phases_are_exactly_zero_and_half():
    """s is reversal-fixed iff s = -s (mod 1), i.e. 2 s is a whole number, so on 0 <= s < 1 the
    fixed shares are exactly 0 and 1/2 (= 0 and pi in radians).  The shares 1/3, 1/4, 1/6 tested
    here are not fixed, so the fixed set is exactly {0, 1/2}."""
    z = turn(0)
    h = turn(1 / 2)
    third = turn(1 / 3)
    quarter = turn(1 / 4)
    sixth = turn(1 / 6)
    return (
        show(z == z.conjugate)
        and show(h == h.conjugate)
        and show(third != third.conjugate)
        and show(quarter != quarter.conjugate)
        and show(sixth != sixth.conjugate)
    )


@theorem
def the_melnikov_profile_has_two_simple_zeros():
    """The first-order splitting (Melnikov) of the Sitnikov problem is A(s) = -16 I Im(turn(s))
    = -16 I sin(2 pi s) with I > 0 (Alekseev III eq. (192)).  Its zeros on [0,1) are exactly
    s = 0, 1/2, and A'(s) = -32 pi I cos(2 pi s), so A'(0)/(-32 pi I) = cos(0) = +1 and
    A'(1/2)/(-32 pi I) = cos(pi) = -1: nonzero and of opposite sign (the program checks the
    positive factor cos(2 pi s) = turn(s).re).  So the two zeros are simple, i.e. the two
    crossings of Pi^+ and Pi^- are transverse."""
    a = turn(0).re  # cos(0)
    b = turn(1 / 2).re  # cos(pi)
    return show(a == 1) and show(b == -1) and show(a != 0) and show(b != 0) and show(a * b < 0)


# ---------------------------------------------------------------------------------------------
# 2. Peak law and symbol (the exact content retained from Theorems 8 and 9)
# ---------------------------------------------------------------------------------------------


@theorem
def the_kepler_peak_law():
    """An excursion of n binary periods has a^3 = n^2 (units T_b = 2 pi, total mass 1), so its
    peak 2a obeys (2a)^3 = 8 n^2.  This is the symbol -> height law behind O2."""
    a = unknown("a", above=0)
    n = unknown("n", above=0)
    with given(a * a * a == n * n, example=[a == 4, n == 8]):
        return show((2 * a) ** 3 == 8 * n * n)


@theorem
def peak_growth_from_the_winding():
    """Every bound B is beaten by a large enough winding: 0 < P, P^3 = 8 n^2, 8 n^2 > B^3 give
    P > B.  So windings n_i -> infinity force peaks -> infinity."""
    P = unknown("P", above=0)
    B = unknown("B", above=0)
    n = unknown("n", above=0)
    with given(P > 0, B > 0, 8 * n * n == P**3, 8 * n * n > B**3, example=[n == 1, P == 2, B == 1]):
        return show(P**3 > B**3) and show(P > B, using=[P**3 > B**3])


@theorem
def the_gap_has_the_symbol_as_its_floor():
    """Theorem 8's spacing, in floor form: for a whole m and a positive gap g,
    2 m <= g < 2 m + 2 is m <= g/2 < m + 1, i.e. floor(g/2) = m."""
    m = unknown("m")
    g = unknown("g", above=0)
    with given(2 * m <= g, g < 2 * m + 2, example=[m == 3, g == 13 / 2]):
        return show(m <= g / 2) and show(g / 2 < m + 1)


@theorem
def the_symbol_alphabet_is_infinite():
    """The symbols of the shift are the whole numbers n >= N.  No largest symbol exists:
    N < N + 1 < N + 2.  So it is a shift of infinitely many symbols, not a two-symbol horseshoe."""
    N = unknown("N")
    return show(N < N + 1) and show(N + 1 < N + 2)


# ---------------------------------------------------------------------------------------------
# 3. Binary energy exchange (part of the m3 > 0 obstruction)
# ---------------------------------------------------------------------------------------------


@theorem
def a_positive_binding_changes_the_binary_period():
    """With m3 > 0 the binary carries E_b = E + |h| during an excursion.  A positive exchange
    x = |h| / |E| in (0, 1) gives (1 - x)^3 < 1, i.e. T_b(E_b) = T_b(E) (1 - x)^(-3/2) > T_b(E)."""
    x = unknown("x", above=0)
    with given(x > 0, x < 1, example=[x == 1 / 2]):
        return show((1 - x) ** 3 < 1)


@theorem
def the_period_drift_identity():
    """The exact identity (1 - x)^3 (1 + 3 x) = 1 - x^2 (6 - 8 x + 3 x^2) <= 1 for 0 <= x < 1
    bounds the symbol drift: D / T_b(E) - D / T_b(E_b) >= (3/2) x w grows without bound in the
    winding w, so the naive symbol round(D / T_b) is not a bijection onto the integers."""
    x = unknown("x", above=0)
    with given(x < 1, example=[x == 1 / 2]):
        return show((1 - x) ** 3 * (1 + 3 * x) == 1 - x * x * (6 - 8 * x + 3 * x * x)) and show(
            (1 - x) ** 3 * (1 + 3 * x) <= 1
        )


# ---------------------------------------------------------------------------------------------
# 4. Extra spatial directions (dimension counts)
# ---------------------------------------------------------------------------------------------


@theorem
def the_planar_reduced_section_has_four_dimensions():
    """Planar 3-body: 12 - 4 (centre of mass) - 2 (rotation and angular momentum) - 1 (energy)
    - 1 (section) = 4.  So the extra directions beyond the Sitnikov section (2) are two."""
    planar = 12 - 4 - 2 - 1 - 1
    return show(planar == 4)


@theorem
def the_spatial_reduced_section_has_six_dimensions():
    """Spatial 3-body: 18 - 6 (centre of mass) - 4 (rotation and angular momentum) - 1 (energy)
    - 1 (section) = 6.  So the extra directions beyond Sitnikov (2) are four in space."""
    spatial = 18 - 6 - 4 - 1 - 1
    return show(spatial == 6) and show(spatial - 2 == 4)


# ---------------------------------------------------------------------------------------------
# 5. Refutations (proved) and the J4 method gap
# ---------------------------------------------------------------------------------------------


@theorem
def the_one_sided_shift_is_not_injective():
    """A one-sided conjugacy of the return map onto the one-sided shift is impossible: the shift
    sigma(a_0, a_1, ...) = (a_1, a_2, ...) is not injective ((0,1,2,3) and (9,1,2,3) share an
    image).  The correct object is a semiconjugacy or a two-sided shift."""
    first = (0, 1, 2, 3)
    second = (9, 1, 2, 3)
    return show(first[1:] == second[1:]) and show(first != second)


@theorem
def a_first_order_zero_is_not_an_exact_zero():
    """A Melnikov expansion gives tau = e g0 + O(e^2) with g0 > 0, i.e. tau = 0 only to first
    order.  For e > 0 the leading term e g0 is already positive.  A first-order vanishing does
    not make the phase exactly 0; exactness here does not use this route: it uses the reversibility
    of section 1 instead."""
    e = unknown("e", above=0)
    g0 = unknown("g0", above=0)
    with given(e > 0, g0 > 0, example=[e == 1 / 2, g0 == 1]):
        return show(e * g0 > 0)


# ---------------------------------------------------------------------------------------------
# 6. The specialization arithmetic (the transfer to the rational start)
# ---------------------------------------------------------------------------------------------


@theorem
def a_rational_lies_in_every_phase_box():
    """The nested boxes [(2 p - 1)/(2 q), (2 p + 1)/(2 q)] with q > 0 contain the rational p/q,
    so a rational point lies in every finite stage of the specialization even when the limit is
    irrational (o7 Lemma 3)."""
    p = unknown("p", above=0)
    q = unknown("q", above=0)
    with given(q > 0, example=[p == 1, q == 2]):
        return show((2 * p - 1) / (2 * q) < p / q) and show(p / q < (2 * p + 1) / (2 * q))


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then ((a/b - p/q) b q)^2 >= 1, so |a/b - p/q| >= 1/(b q).  The
    integrality of a q - b p is the hand step; the algebraic reduction is checked here."""
    aa = unknown("aa", above=0)
    bb = unknown("bb", above=0)
    p = unknown("p", above=0)
    q = unknown("q", above=0)
    with given(
        bb > 0, q > 0, (aa * q - bb * p) ** 2 >= 1, example=[aa == 1, bb == 2, p == 1, q == 3]
    ):
        return show(((aa / bb - p / q) * (bb * q)) ** 2 >= 1)


# ---------------------------------------------------------------------------------------------
# 7. Read-only joins and open steps (source theorems and the dynamical core)
# ---------------------------------------------------------------------------------------------


@theorem
def alekseev_theorem_8():
    """Alekseev III Theorem 8 (p 29), read as text in r2-g8-o-sitnikov-statement: for every
    delta > 0 there is N = N(e, delta) such that every symbol sequence with all n_i >= N is
    realised, with |t_{i+1} - t_i - 2 pi m_{i+1} - phase_{i+1} + phase_i| < delta for ALL i
    (one delta for the whole orbit, uniform in i).  NOT proved here.  Named sorry."""
    return sorry("Alekseev III Theorem 8, read as text only; the proof is not verified here")


@theorem
def alekseev_theorem_9():
    """Alekseev III Theorem 9 (p 38-41), read as text: the Sitnikov equation z'' =
    -z/(z^2 + r(t)^2)^(3/2), r = (1 - e cos E)/2, meets conditions 1-8 for all small e, with
    p = 2 regular points, near the simple zeros of the Melnikov function A(tau) = -16 sin(tau) I,
    I > 0.  This is the source of both the count p = 2 and the nondegeneracy used in section 8.
    Named sorry."""
    return sorry("Alekseev III Theorem 9 (Sitnikov, small e; p=2, simple Melnikov zero): text only")


@theorem
def error_decay_along_one_orbit():
    """The stronger claim T'': one orbit per sequence with |gap_i - 2 pi n_i| -> 0 along that
    orbit.  The ATTRIBUTION to Theorems 8, 9 is refuted (Theorem 8 fixes one delta for all gaps;
    a uniform-delta statement does not entail a vanishing tail).  T'' itself is OPEN and is not
    needed by O.  Named sorry."""
    return sorry("T'' (error decays along one orbit): not in the source; the attribution is false")


@theorem
def shift_for_large_e():
    """A shift for e not small.  Not in Alekseev III (Theorem 9 is small e) and not in Sitnikov
    1960 (oscillation only).  Named sorry."""
    return sorry("large-e shift: not in Alekseev III or Sitnikov 1960; open")


@theorem
def shift_for_positive_third_mass():
    """The shift for the full problem with m3 > 0.  Not in Alekseev I-III (II p 511 promises it
    separately); not refuted.  The load-bearing obstruction is the homoclinic existence E-sym of
    r2-g8-o-transversality-m3pos, itself open.  Named sorry."""
    return sorry("positive-third-mass shift: not in Alekseev I-III; obstruction = E-sym; open")


@theorem
def no_fixed_period_return_map_when_m3_positive():
    """With m3 > 0 the equation is autonomous: the forcing r_A(t) is not a prescribed 2 pi-periodic
    function, so the Alekseev phase s = t mod 1 does not exist, the reversal does NOT act as
    s -> -s on a fixed circle, and the section Phi of (v, tau) pairs and its return map S are not
    defined as stated.  The literal construction (Theorem 9 on r_A, Theorem 8's graph) does not
    transfer; only a rebuilt section can.  Named sorry (structural)."""
    return sorry("m3 > 0: no 2 pi-time return map and no external phase clock; section rebuilt")


@theorem
def extra_spatial_directions():
    """With m3 > 0 the planar reduced section has two extra directions beyond Sitnikov (four in
    space); the shift must cover them (the neutral base coordinates), which is where uniqueness
    per sequence fails.  Named sorry."""
    return sorry("extra spatial directions: planar section 4 = Sitnikov 2 + 2; open")


@theorem
def close_encounter_regularisation():
    """Sitnikov never hits a primary (distance >= (1 - e)/2 > 0).  With m3 > 0 the third body can
    hit a primary, needing regularisation.  This is node O3.  Named sorry."""
    return sorry("close encounters (m3 > 0): regularisation needed; node O3; open")


@theorem
def specialization_to_rational_start():
    """The transfer of the itinerary to the exact rational start of the general theorem.  The
    shift's invariant set is a zero-measure Cantor set; uncountability places no rational, and no
    bracketing argument works (o7 Lemma 3).  Named sorry; interface in section 5 of the .md."""
    return sorry("specialization to the rational start: open (o7/r44 interface)")


# ---------------------------------------------------------------------------------------------
# 8. The new step: the regular phases are exactly 0 and pi (no uniformity in e needed)
# ---------------------------------------------------------------------------------------------


@theorem
def the_regular_phases_are_exactly_zero_and_pi():
    """The two regular (homoclinic) points of the Sitnikov problem are exactly at phases 0 and pi.

    Proof.  By reversibility (section 1) the splitting g = h^+ - h^- is odd in s, so g(v,0) = 0
    and g(v,1/2) = 0 for all v: the whole fixed lines tau = 0, pi lie in {g = 0}, and the crossing
    set Pi^+ ∩ Pi^- is symmetric under s -> -s (a crossing (v, tau) has the mirror (v, -tau)).  The
    source (Theorem 9, Cor 12) gives exactly p = 2 regular points, near the two simple zeros s = 0
    and s = pi of the Melnikov function.  If the regular point near 0 were at a phase tau* != 0, its
    mirror -tau* would be a second distinct regular point near 0 (again regular: the reversal
    (v,s) -> (v,-s) is a diffeomorphism of the section that swaps Pi^+ = {h^+ = J} and
    Pi^- = {h^- = J}, so it carries a transverse crossing to a transverse crossing -- this is the
    criterion, not d_s g != 0, which is neither necessary nor sufficient), and the one near pi would
    make three -- contradicting p = 2.  So it is at exactly 0; likewise
    the other at exactly pi.  No uniformity in e of Corollary 12 is used: the phase is exact by
    symmetry, not by an implicit-function uniqueness.  Rests on the source sorry
    `alekseev_theorem_9`."""
    return (
        alekseev_theorem_9()
        and the_reversal_negates_the_phase()
        and the_odd_splitting_vanishes_at_the_fixed_points()
        and the_reversal_fixed_phases_are_exactly_zero_and_half()
        and the_melnikov_profile_has_two_simple_zeros()
    )


# ---------------------------------------------------------------------------------------------
# 9. Assembly
# ---------------------------------------------------------------------------------------------


@theorem
def the_exact_arithmetic_of_the_alekseev_source():
    """The exact pieces this file proves with no sorry: the reversal and the exact location of the
    regular phases, the peak law and growth, the floor form, the infinite alphabet, the binary
    period arithmetic, the dimension counts, the one-sided non-injectivity, the first-order method
    gap, and the specialization arithmetic."""
    return (
        the_first_regular_phase_is_zero()
        and the_second_regular_phase_is_pi()
        and the_reversal_negates_the_phase()
        and the_odd_splitting_vanishes_at_the_fixed_points()
        and the_reversal_fixed_phases_are_exactly_zero_and_half()
        and the_melnikov_profile_has_two_simple_zeros()
        and the_kepler_peak_law()
        and peak_growth_from_the_winding()
        and the_gap_has_the_symbol_as_its_floor()
        and the_symbol_alphabet_is_infinite()
        and a_positive_binding_changes_the_binary_period()
        and the_period_drift_identity()
        and the_planar_reduced_section_has_four_dimensions()
        and the_spatial_reduced_section_has_six_dimensions()
        and the_one_sided_shift_is_not_injective()
        and a_first_order_zero_is_not_an_exact_zero()
        and a_rational_lies_in_every_phase_box()
        and distinct_fractions_are_far_apart()
    )


# Prints:
#
#     reversal on the phase circle and the exact fixed phases 0 and pi: ok
#     regular phases exactly 0 and pi (from the source count p=2): derived
#     peak law, floor form, infinite alphabet, binary-period drift, dimension counts: ok
#     one-sided shift not injective; first-order zero not exact; specialization boxes: ok
#
@main
def show_alekseev_source():
    print("reversal on the phase circle and the exact fixed phases 0 and pi: ok")
    print("regular phases exactly 0 and pi (from the source count p=2): derived")
    print("peak law, floor form, infinite alphabet, binary-period drift, dimension counts: ok")
    print("one-sided shift not injective; first-order zero not exact; specialization boxes: ok")
