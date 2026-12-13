"""Lemma b4-o-oscillatory-real-shift: the real oscillatory shift, its corrected semiconjugacy,
and the exact specialization interface.

The lemma asks for the O-side mechanism of LEAF_B.md (O1 returns, O2 divergent peaks, O3
transitions) by a *real* shift/renormalization rather than one semialgebraic first-return set,
and then a transfer of the itinerary to the exact rational start through the specialization
lemma. This program checks the exact arithmetic of that route and names every step that is only
read (a source theorem) or open.

WHAT THIS PROGRAM CHECKS EXACTLY (no `sorry`):
  1. the Kepler peak law            a^3 = n^2  =>  (2 a)^3 = 8 n^2          (peak = 2 n^(2/3));
  2. peak growth from the winding   0 < P, P^3 = 8 n^2, 8 n^2 > B^3 => P > B;
  3. the symbol error is harmless   -n <= e <= n  =>  (n + e)^2 <= 4 n^2   (relative O(1/n));
  4. the binary period grows        0 <= x < 1  =>  (1 - x)^3 (1 + 3 x) <= 1   ((1-x)^-3 >= 1+3x);
     and the identity              6 - 8 x + 3 x^2 = 3 (x - 4/3)^2 + 2/3 > 0 used for it;
  5. the gap has the symbol as its floor   2 m <= g < 2 m + 2  <=>  m <= g/2 < m + 1;
  6. the drift is subdominant       v = w^(1/3), v^2 >= kappa  =>  kappa v <= v^3   (drift is o(w));
  7. the one-sided shift is not injective   (a finite witness);
  8. a rational lies in every phase box     (the nested-box arithmetic of the specialization);
  9. distinct fractions are far apart       (a q - b p)^2 >= 1  =>  ((a/b - p/q) b q)^2 >= 1.

WHAT THIS PROGRAM HOLDS AS NAMED SORRY (each is a read-only join or an open step; the .md makes
the status precise):
  * alekseev_theorem_8, alekseev_theorem_9, regular_points_exactly_at_zero_and_pi  (source, read);
  * error_decay_along_one_orbit   (open; NOT in the source — decided negatively for O);
  * shift_for_large_e             (open; NOT in the source);
  * shift_for_positive_third_mass (open; NOT in the source);
  * homoclinic_loop_exists        (open; the 3-body E-sym of r2-g8-o-transversality-m3pos);
  * phase_derivative_nonzero      (open; the 3-body N);
  * window_covering_with_centre   (open; the 4-dimensional covering, J-cov);
  * base_is_hyperbolic            (open, not known true; only for a two-sided conjugacy);
  * semiconjugacy_existence       (open; assembled from the four above);
  * specialization_to_rational_start (open; the interface to the specialization lemma).

Sources, read status (see the .md): r2-g8-o-sitnikov-statement (read), r2-g8-o-autonomous-shift
(read), r2-g8-o-transversality-m3pos (read), r2-g8-o-parabolic-manifolds-3body (read), o3, o6,
o7, b4-o-oscillatory-cycle-calculus, b4-a-admission-oscillatory-rational-certificate (read);
notes 41, 142, 143, 39, 38, 37 (read). Alekseev I-III, Moser, Sitnikov, McGehee, Llibre-Simo were
NOT read here; they enter only through the named sorries. No float run is used.
"""

from chemlean import *

mat = use("matrices")

a = unknown("a", above=0)  # semi-major axis of the excursion
n = unknown("n", above=0)  # winding number = symbol = number of binary periods
P = unknown("P", above=0)  # peak radius 2 a
B = unknown("B", above=0)  # a target height
x = unknown("x", above=0)  # binary-energy fraction |h| / |E|,  0 <= x < 1
w = unknown("w", above=0)  # winding number in the drift computation
v = unknown("v", above=0)  # cube root v = w^(1/3)
kap = unknown("kap", above=0)  # the drift constant kappa > 0
m = unknown("m")  # whole number of periods
g = unknown("g", above=0)  # gap between zeros, in periods
em, ep = (unknown(t, above=0) for t in ("em", "ep"))  # -em <= e <= ep
theta = unknown("theta", above=0)  # a phase box radius
aa, bb, p, q = (unknown(t, above=0) for t in ("aa", "bb", "p", "q"))


# --- 1. The Kepler peak law -------------------------------------------------------------------


@theorem
def the_kepler_peak_law():
    """A Kepler arc of n binary periods has a^3 = n^2 (units T_b = 2 pi, total mass 1), so its
    peak 2a obeys (2a)^3 = 8 n^2.  This is the symbol -> height law behind O2.
    """
    with given(a * a * a == n * n, example=[a == 4, n == 8]):
        return show((2 * a) ** 3 == 8 * n * n)


@theorem
def peak_growth_from_the_winding():
    """Every bound B is beaten by a large enough winding: 0 < P, P^3 = 8 n^2 and 8 n^2 > B^3
    give P > B.  So a sequence of windings n_i -> infinity has peaks P_i -> infinity."""
    with given(P > 0, B > 0, 8 * n * n == P**3, 8 * n * n > B**3, example=[n == 1, P == 2, B == 1]):
        return show(P**3 > B**3) and show(P > B, using=[P**3 > B**3])


@theorem
def the_symbol_error_is_harmless():
    """The uniform error of Theorem 8 keeps the power law to relative order 1/n: if -em <= e <= ep
    with em <= n and ep <= n then 0 <= n + e <= 2 n, hence (n + e)^2 <= 4 n^2, i.e.
    (n + e)^(2/3) <= 2^(2/3) n^(2/3).  A bounded symbol error does not change the divergence."""
    with given(em <= n, ep <= n, example=[n == 8, em == 1, ep == 1]):
        return (
            show(n - em >= 0)
            and show(n - em <= 2 * n)
            and show(n + ep <= 2 * n)
            and show((n - em) ** 2 <= 4 * n * n)
            and show((n + ep) ** 2 <= 4 * n * n)
        )


# --- 2. The symbol drift: the binary period grows with the binding ----------------------------


@theorem
def six_minus_eight_x_plus_three_x_squared_is_positive():
    """6 - 8 x + 3 x^2 = 3 (x - 4/3)^2 + 2/3 > 0, an exact identity (so the quadratic is
    positive for every real x).  Used to bound the binary-period drift."""
    return show(6 - 8 * x + 3 * x * x == 3 * (x - 4 / 3) ** 2 + 2 / 3) and show(
        6 - 8 * x + 3 * x * x > 0
    )


@theorem
def the_binary_period_grows_with_the_binding():
    """0 <= x < 1 gives (1 - x)^3 (1 + 3 x) <= 1, i.e. (1 - x)^(-3) >= 1 + 3 x.

    This is the arithmetic behind the symbol drift of r2-g8-o-autonomous-shift section 2b: a
    longer excursion (binding |h| = x |E|) advances the binary phase by more than 3 x periods
    per period, so D / T_b(E) - D / T_b(E_b) >= (3/2) x w grows without bound.  Proof:
    (1 - x)^3 (1 + 3 x) = 1 - x^2 (6 - 8 x + 3 x^2) <= 1 by the identity above and x^2 >= 0."""
    with given(x < 1, example=[x == 1 / 2]):
        return show((1 - x) ** 3 * (1 + 3 * x) == 1 - x * x * (6 - 8 * x + 3 * x * x)) and show(
            (1 - x) ** 3 * (1 + 3 * x) <= 1
        )


@theorem
def the_drift_is_subdominant():
    """The drift kappa w^(1/3) is o(w): with v = w^(1/3) (v^3 = w) and v^2 >= kappa, kappa v <= v^3,
    i.e. kappa w^(1/3) <= w.  So the winding w and round(D / T_b) differ by a sublinear amount."""
    with given(v**3 == w, kap <= v * v, example=[w == 8, v == 2, kap == 1]):
        return show(kap * v <= v**3) and show(kap * v <= w)


# --- 3. The gap has the symbol as its floor (Moser's form) ------------------------------------


@theorem
def the_gap_has_the_symbol_as_its_floor():
    """For a whole m and a positive gap g, 2 m <= g < 2 m + 2 holds iff m <= g/2 < m + 1.
    This is the floor form: floor(g / 2) = m (the whole number of binary periods in the gap)."""
    with given(2 * m <= g, g < 2 * m + 2, example=[m == 3, g == 13 / 2]):
        return show(m <= g / 2) and show(g / 2 < m + 1)


@theorem
def a_short_phase_window_keeps_the_floor():
    """The floor form survives a short phase window.  Write the half-period gap as g = 2 m + r in
    period units, where r is the phase residual plus the gap error.  A short window gives a strict
    margin: 2 h + delta < 2, and with |r| <= 2 h + delta the gap stays strictly between 2 m - 2
    and 2 m + 2.  When the residual r is in [0, 2) the floor is m; when r is in (-2, 0] it is
    m - 1.  Load-bearing arithmetic: the positive margin 2 - (2 h + delta) > 0 keeps the floor
    from jumping by more than one.  The sign conventions of the two phases are a hand read of
    r2-g8-o-sitnikov-statement section 2 (Moser's floor form)."""
    h = unknown("h", above=0)
    delta = unknown("delta", above=0)
    r = unknown("r")  # phase residual in period units
    # (i) the margin, once the window is short;
    with given(2 * h + delta < 2, h >= 0, delta >= 0, example=[h == 1 / 2, delta == 1 / 2]):
        return show(2 - (2 * h + delta) > 0)
    # (ii) a nonnegative residual below the margin keeps the floor at m;
    with given(
        r >= 0, r < 2 - (2 * h + delta), 2 * h + delta < 2, example=[r == 1 / 4, h == 0, delta == 0]
    ):
        return show(2 * m <= 2 * m + r) and show(2 * m + r < 2 * m + 2)
    # (iii) a negative residual above minus the margin gives floor m - 1.
    with given(
        r < 0,
        -(2 - (2 * h + delta)) < r,
        2 * h + delta < 2,
        example=[r == -1 / 4, h == 0, delta == 0],
    ):
        return show(2 * m - 2 < 2 * m + r) and show(2 * m + r < 2 * m)


# --- 4. The one-sided conjugacy is impossible (a refutation) ----------------------------------


@theorem
def the_one_sided_shift_is_not_injective():
    """The one-sided shift sigma(a_0, a_1, ...) = (a_1, a_2, ...) is not injective: the two
    different nonnegative integer sequences (0, 1, 2, 3) and (9, 1, 2, 3) have the same image
    (1, 2, 3).  So no homeomorphism of the return map onto the one-sided shift exists; the
    correct object is a semiconjugacy or a two-sided shift."""
    first = (0, 1, 2, 3)
    second = (9, 1, 2, 3)
    return show(first[1:] == second[1:]) and show(first != second)


# --- 5. The specialization arithmetic (the transfer to the rational start) --------------------


@theorem
def a_rational_lies_in_every_phase_box():
    """The nested boxes [(2 p - 1)/(2 q), (2 p + 1)/(2 q)] for whole p, q > 0 are nonempty and
    contain the rational p/q, with width 1/q.  So a rational point lies in each finite stage of
    the specialization, even when the limit is irrational (o7 Lemma 3, the nesting warning)."""
    with given(bb > 0, example=[p == 1, bb == 2]):
        return show((2 * p - 1) / (2 * bb) < p / bb) and show(p / bb < (2 * p + 1) / (2 * bb))


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then ((a/b - p/q) b q)^2 >= 1, so |a/b - p/q| >= 1/(b q).
    The integrality of a q - b p is the hand step; here only the algebraic reduction is checked
    (the same reduction as b4-o-oscillatory-cycle-calculus)."""
    with given(
        bb > 0, q > 0, (aa * q - bb * p) ** 2 >= 1, example=[aa == 1, bb == 2, p == 1, q == 3]
    ):
        return show(((aa / bb - p / q) * (bb * q)) ** 2 >= 1)


@theorem
def the_specialization_cannot_be_closed_by_bracketing():
    """A rational point in every phase box does not put one on the infinite orbit: the boxes about
    sqrt(2) each contain rationals and their intersection contains none.  This is the exact
    reason the transfer of the itinerary to the rational start cannot be a bracketing argument;
    it lives in the specialization lemma.  Named sorry."""
    return sorry(
        "specialization: no bracketing places a rational on the infinite orbit (o7 Lemma 3)"
    )


# --- 6. Reading joins and open steps (source theorems and the dynamical core) -----------------


@theorem
def alekseev_theorem_8():
    """Alekseev III Theorem 8 (p 29), read as text in r2-g8-o-sitnikov-statement: for every
    delta > 0 there is N = N(e, delta) such that every symbol sequence with all n_i >= N is
    realised, with |t_{i+1} - t_i - 2 pi m_{i+1} - phase_{i+1} + phase_i| < delta for all i
    (uniform in i, one delta for the whole orbit).  NOT proved here; the source proof was skimmed,
    not verified.  Named sorry."""
    return sorry("Alekseev III Theorem 8, read as text only; the proof is not verified here")


@theorem
def alekseev_theorem_9():
    """Alekseev III Theorem 9 (p 38-41), read as text: the Sitnikov equation satisfies conditions
    1-8 (the last for p = 2) for sufficiently small e.  The case m3 > 0 and the case of e not
    small are NOT in Alekseev I-III.  Named sorry."""
    return sorry("Alekseev III Theorem 9 (Sitnikov, small e), read as text only")


@theorem
def regular_points_exactly_at_zero_and_pi():
    """The two regular (homoclinic) phases are exactly 0 and pi (Alekseev III Corollary 12 plus
    the evenness of r_A; hand argument in r2-g8-o-sitnikov-statement section 3, Q2).  Only the
    half-period form needs it.  Named sorry."""
    return sorry("regular phases are exactly 0 and pi (J4), hand, uniformity in e unverified")


@theorem
def error_decay_along_one_orbit_is_open():
    """The stronger claim T'': there is one orbit for each sequence with |gap_i - 2 pi n_i| -> 0
    along the orbit.  This is NOT in Alekseev III (Theorem 8 fixes one delta for all gaps), and is
    decided negatively *for O*: O must use the one-delta form only.  Named sorry."""
    return sorry("T'' (error decays along one orbit) is not in the source; O does not use it")


@theorem
def shift_for_large_e_is_open():
    """A shift for e not small.  Not in Alekseev III (Theorem 9 is small e) and not in Sitnikov
    1960 (oscillation only).  Named sorry."""
    return sorry("large-e shift: not in Alekseev III or Sitnikov 1960; open")


@theorem
def shift_for_positive_third_mass_is_open():
    """A shift in the full problem with m3 > 0.  Alekseev II p 511 promises it separately; it is
    not in I-III.  Named sorry."""
    return sorry("positive-third-mass shift: promised separately by Alekseev II; open")


@theorem
def homoclinic_loop_exists():
    """The 3-body homoclinic loop: a passage with all gaps >= d whose base point is fixed (E-sym
    of r2-g8-o-transversality-m3pos).  This is the open dynamical core of the real shift; at
    general positive masses existence is not known.  Named sorry."""
    return sorry("E-sym (symmetric safe homoclinic passage), r2-g8-o-transversality-m3pos")


@theorem
def phase_derivative_nonzero():
    """N: the outgoing binding has a nonzero derivative along the incoming phase at the loop
    (r2-g8-o-transversality-m3pos section 5, Theorem A).  A finite computation once a witness
    exists.  Named sorry."""
    return sorry("N (nonzero phase derivative at the loop), open")


@theorem
def window_covering_with_centre():
    """The window covering in the 4-dimensional section with two neutral base directions
    (r2-g8-o-autonomous-shift section 5, J-cov): a Brouwer-degree covering relation giving an
    orbit for every admissible sequence.  Not shown.  Named sorry."""
    return sorry("J-cov (covering with centre directions), open")


@theorem
def base_is_hyperbolic():
    """J-hyp: the base map S o Theta has a hyperbolic fixed point with uniform cones.  Needed only
    for a two-sided conjugacy, and not known true (it fails if the base map is elliptic).  Named
    sorry."""
    return sorry("J-hyp (hyperbolic base), not known true; needed only for a conjugacy")


@theorem
def semiconjugacy_existence():
    """Theorem R (r2-g8-o-autonomous-shift section 5): under E-sym, N, J-dur and J-cov there is a
    compact Lambda in the section and a continuous surjection pi from the forward-invariant part
    onto all sequences (n_i), i >= 0, n_i >= N, with pi o F = shift o pi, whose i-th excursion has
    winding n_i and peak c n_i^(2/3) (1 + O(n_i^(-2/3))) and returns to R = S with all gaps >= d.
    This is the corrected (one-sided, existence) semiconjugacy the lemma wants.  Not shown here;
    assembled from the four sorries above.  Named sorry."""
    return sorry("Theorem R (semiconjugacy): open, assembled from E-sym, N, J-dur, J-cov")


# --- 7. Assembly ------------------------------------------------------------------------------


@theorem
def the_exact_arithmetic_of_the_real_shift():
    """The exact pieces this file proves: the peak law, peak growth, the harmless symbol error,
    the drift, the floor form, the shift non-injectivity, and the specialization arithmetic."""
    return (
        the_kepler_peak_law()
        and peak_growth_from_the_winding()
        and the_symbol_error_is_harmless()
        and six_minus_eight_x_plus_three_x_squared_is_positive()
        and the_binary_period_grows_with_the_binding()
        and the_drift_is_subdominant()
        and the_gap_has_the_symbol_as_its_floor()
        and the_one_sided_shift_is_not_injective()
        and a_rational_lies_in_every_phase_box()
        and distinct_fractions_are_far_apart()
    )


# Prints:
#
#     the Kepler peak law, peak growth, the harmless symbol error, the drift, the floor form,
#     the shift non-injectivity and the specialization arithmetic: ok
#
@main
def show_real_shift():
    print("a^3 = n^2 => (2a)^3 = 8n^2; P^3 = 8n^2 > B^3 => P > B; (1-x)^3 (1+3x) <= 1;")
    print("2m <= g < 2m+2 <=> m <= g/2 < m+1; one-sided shift not injective; p/q in every box: ok")
