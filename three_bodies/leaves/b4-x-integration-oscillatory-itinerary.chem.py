"""Lemma b4-x-integration-oscillatory-itinerary: the O node as one per-start itinerary certificate.

Node O of LEAF_B.md (O1 returns, O2 divergent peaks, O3 every compact transition). This leaf is an
x-integration (cross-node) leaf: it assembles the O leaves o1-o8 and the r2-g8 machinery into one
statement, and checks the arithmetic of that assembly in exact rational form. The hand proof, every
join and every open step are in b4-x-integration-oscillatory-itinerary.md.

What is checked here (exact fractions only; no float anywhere):

  1. note 41's radial bounds -2/R^2 <= R'' <= -1/(2 R^2), re-derived from |h| <= H, |W| <= C/R^4 and
     the single smallness hypothesis H^2/R + C/R^2 <= 1/2 (note 41 section 1), so the R'' window is a
     consequence of the note's own constants rather than an extra axiom;
  2. the o6 sandwich 3/(4 beta) <= M <= 1/beta and the binding rule b0 = 3/(4T) that forces a peak
     above any target T;
  3. binding contraction b(F y) <= b(y)/mu with mu > 4/3 gives peak growth M(F y) >= (3 mu/4) M(y),
     so the rule ratio lambda = 3 mu/4 > 1;
  4. the assembly arithmetic of the itinerary certificate: Bernoulli peak growth M_k >= m0(1+k(lam-1)),
     and the o2 lower bound on a trip time, so the launch times t_k -> infinity and the peaks M_k -> infinity;
  5. a finite floor certificate is refused on any box that can reach a hit (gap <= d): HN2 as posed
     (a floor > d over a phase-saturated open set) is unsatisfiable once the set contains a hit, which
     is why O3 uses the pointwise replacement HN2' (the actual re-entry phase), not the phase circle;
  6. the one-sided shift is not injective, so O1/O3 use a semiconjugacy pi (pi o F = shift o pi), not a
     conjugacy: a finite witness of the non-injectivity.

Joins by reading (no program checks them; all are in the .md):
  - `note_41_section_1_gives_the_smallness_hypothesis`: H^2/R + C/R^2 <= 1/2 and |W| <= C/R^4 on a
    visit, from the force estimates of note 41 section 1. Taken as the hypothesis H0 here.
  - `the_binding_is_the_flipped_outer_energy`: beta = 1/M - j/(2 M^2), the definition of the peak
    coordinate (note 38 section 1, note 39 section 1), a hand join.
  - `the_reentry_phase_is_fixed_by_the_state`: note 39 section 4 (alpha_+ = alpha_- modulo one has one
    solution), used to replace the phase circle HN2 by the single actual phase HN2'.
Sources: notes 38, 39, 41, 142, 143 (read in this repository); leaves o1, o2, o4, o5, o6, o7, o8,
r2-g8-o-finite-cycle-rule, r2-g8-o-rational-start-in-N, r2-g8-o-close-encounter-transitions,
r2-g8-o-autonomous-shift, r2-g8-o-n39-explicit-const (read). Nothing outside the repository is used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. note 41's radial bounds, re-derived ------------------------------------------------

R, H2, C, hh2, Wc = (unknown(n, above=0) for n in ("R", "H2", "C", "hh2", "Wc"))


@theorem
def the_radial_acceleration_is_at_most_minus_one_over_twice_R_squared():
    """(J1 upper) R'' = -1/R^2 + |h|^2/R^3 + Wc with |h|^2 <= H2, Wc <= C/R^4 and H2/R + C/R^2 <= 1/2
    gives R'' <= -1/(2 R^2). Multiply by R^2: |h|^2/R + Wc R^2 <= H2/R + C/R^2 <= 1/2."""
    with given(
        H2 / R + C / (R * R) <= 1 / 2,
        hh2 <= H2,
        Wc <= C / (R**4),
        R > 0,
        example=[R == 4, H2 == 1, C == 1, hh2 == 1, Wc == 1 / 256],
    ):
        return show(-1 / (R * R) + hh2 / (R**3) + Wc <= -1 / (2 * R * R))


@theorem
def the_radial_acceleration_is_at_least_minus_two_over_R_squared():
    """(J1 lower) The same data with Wc >= -C/R^4 give R'' >= -2/R^2: the inward pull is 1/R^2 and the
    tidal term is at most C/R^4 <= 1/(2 R^2) by H2/R + C/R^2 <= 1/2."""
    with given(
        H2 / R + C / (R * R) <= 1 / 2,
        hh2 >= 0,
        Wc >= -C / (R**4),
        R > 0,
        example=[R == 4, H2 == 1, C == 1, hh2 == 1, Wc == 1 / 256],
    ):
        return show(-1 / (R * R) + hh2 / (R**3) + Wc >= -2 / (R * R))


@theorem
def the_two_radial_bounds_are_the_note_41_window():
    """The window -2/R^2 <= R'' <= -1/(2 R^2) of note 41 section 1 from H0, both ends at once."""
    return (
        the_radial_acceleration_is_at_most_minus_one_over_twice_R_squared()
        and the_radial_acceleration_is_at_least_minus_two_over_R_squared()
    )


# --- 2. the o6 peak-binding sandwich -------------------------------------------------------

M, b, j, H2b, S, T, b0 = (unknown(n, above=0) for n in ("M", "b", "j", "H2b", "S", "T", "b0"))


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """2 b M^2 = 2 M - j with j >= 0 gives b M <= 1."""
    with given(
        2 * b * M * M == 2 * M - j,
        example=[M == 4, b == 7 / 32, j == 1],
    ):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """j <= H2b, M >= S, S > 2 H2b and 2 b M^2 = 2 M - j give b M >= 3/4."""
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2b,
        M >= S,
        2 * H2b < S,
        example=[M == 4, b == 7 / 32, j == 1, H2b == 1, S == 4],
    ):
        return (
            show(2 * j <= M)
            and show(4 * b * M * M >= 3 * M)
            and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])
        )


@theorem
def a_small_binding_bound_forces_a_high_peak():
    """4 b M >= 3 and 4 b0 T = 3 with b < b0 give M > T; so b0 = 3/(4 T) forces the peak above T."""
    with given(
        4 * b * M >= 3,
        4 * b0 * T == 3,
        b < b0,
        example=[M == 8, b == 3 / 32, b0 == 3 / 4, T == 1],
    ):
        return show(4 * b * M >= 4 * b0 * T) and show(M > T, using=[4 * b * M > 4 * b * T])


# --- 3. binding contraction gives peak growth (the rule ratio lambda = 3 mu / 4) -----------

M1, M2, b1, b2, mu = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2", "mu"))


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu/4) M1, so lambda = 3 mu/4 > 1
    whenever mu > 4/3. This is the rule ratio (N3) of the finite cycle rule."""
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show((3 * mu / 4) * M1 <= M2)


@theorem
def a_ratio_above_four_thirds_gives_a_peak_ratio_above_one():
    """The rule ratio lambda = 3 mu/4 exceeds 1 exactly when mu > 4/3: the threshold of the leaf."""
    with given(mu > 4 / 3, example=[mu == 2]):
        return show((3 * mu / 4) > 1)


# --- 4. the assembly arithmetic of the itinerary certificate ------------------------------

m, m2 = unknown("m"), unknown("m2")
k = unknown("k", above=-1)
m0, lam = unknown("m0", above=0), unknown("lam", above=1)


@theorem
def one_step_of_the_bernoulli_peak_bound():
    """M >= m0 (1 + k (lam - 1)) and M2 >= lam M give M2 >= m0 (1 + (k+1)(lam-1))."""
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        m2 >= lam * m,
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 2, m0 == 2, k == 0, lam == 2, m2 == 5],
    ):
        return show(m2 >= m0 * (1 + (k + 1) * (lam - 1)))


@theorem
def peaks_go_to_infinity_linearly_in_the_trip_index():
    """From M_k >= m0 (1 + k (lam - 1)) and lam > 1, any target B is cleared after K trips with
    K (lam - 1) m0 >= B: M_K >= B. So sup_k M_k = infinity (O2's arithmetic, given the trips)."""
    B = unknown("B", above=0)
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        k * (lam - 1) * m0 >= B,
        lam > 1,
        m0 > 0,
        example=[m == 42, m0 == 2, k == 20, lam == 2, B == 39],
    ):
        return show(m >= B)


t, tau = unknown("t"), unknown("tau")
n = unknown("n")
s, c = unknown("s", above=0), unknown("c", above=0)


@theorem
def the_launch_time_is_quadratic_in_the_trip_index():
    """If trip n takes at least s n - c, then t_n >= (s/2)(n^2 - n) - c n: the times add up (o2)."""
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


@theorem
def the_launch_times_tend_to_infinity():
    """With s (n - 1) >= 2 (c + 1), n >= 1: t_n >= n. So t_n -> infinity (no Zeno)."""
    with given(
        t >= (s / 2) * (n * n - n) - c * n,
        s * (n - 1) >= 2 * (c + 1),
        n >= 1,
        s > 0,
        c > 0,
        example=[s == 2, c == 1, n == 5, t == 30],
    ):
        return show(t >= n)


# --- 5. why HN2 (a floor over the phase circle) is refused on a state that hits ----------


def floor_ok(gap_lo, floor):
    """One box's floor check: the gap lower bound must be strictly above the hit distance."""
    return gap_lo > floor


def certificate_ok(box_los, floor):
    """A finite floor certificate over a cover: accepted only if every box clears the floor."""
    return all(floor_ok(lo, floor) for lo in box_los)


@theorem
def a_cover_that_clears_the_floor_is_accepted():
    """A cover whose every gap lower bound is strictly above d = 1 is accepted."""
    return certificate_ok([Q(3, 2), Q(11, 10), Q(6, 5)], Q(1)) is True


@theorem
def a_cover_that_can_reach_a_hit_is_refused():
    """A cover containing one box whose lower bound is at the floor (Q(1) <= d = 1) is refused: this is
    the HN2 obstruction, since a phase-saturated open set Q that meets the collision set contains such
    a box, whatever d is."""
    return certificate_ok([Q(3, 2), Q(1), Q(5, 4)], Q(1)) is False


@theorem
def the_refusal_survives_any_floor():
    """For any floor d > 0 the box at the floor Q(1) with Q(1) <= d is refused whenever d >= 1."""
    return all(certificate_ok([Q(2), Q(1)], Q(d)) is False for d in (Q(1), Q(3, 2), Q(2), Q(100)))


# --- 6. the one-sided shift is not injective: O uses a semiconjugacy, not a conjugacy -----


def shift(seq):
    """The one-sided shift on a finite tuple of symbols."""
    return tuple(seq[1:])


@theorem
def the_one_sided_shift_is_not_injective():
    """Two distinct symbol sequences with the same shift: a shift-orbit forgets its first symbol, so a
    return map (injective) cannot be conjugate to it. A semiconjugacy pi with pi o F = shift o pi is
    the correct object (r2-g8-o-autonomous-shift section 2a)."""
    a = (1, 2, 3)
    b = (4, 2, 3)
    return show(a != b) and show(shift(a) == shift(b)) and show(shift(a) == (2, 3))


# --- named sorries: the open steps, and the joins by reading -------------------------------


@theorem
def note_41_section_1_gives_the_smallness_hypothesis():
    """H0: on a visit |W| <= C/R^4 and H^2/R + C/R^2 <= 1/2 (note 41 section 1, force estimates)."""
    return sorry(
        "hand join: note 41 section 1. |W| <= C/R^4 from the expansion at the pair centre and the "
        "integrated field of the third body; H^2/S + C/S^2 < 1/2 with |h| < H. Not re-derived here"
    )


@theorem
def the_binding_is_the_flipped_outer_energy():
    """beta = 1/M - j/(2 M^2) is the outer Kepler energy at the turn with its sign flipped (note 38/39)."""
    return sorry(
        "hand join: at a turn R' = 0 the outer speed is |h|/M, so -(|V|^2/2 - 1/M) = 1/M - j/(2 M^2); "
        "the scaling to note 39's scaled binding is a hand algebra step"
    )


@theorem
def the_reentry_phase_is_fixed_by_the_state():
    """note 39 section 4: alpha_+(beta,Z,theta) = alpha_-(beta,Z,psi) mod 1 has exactly one solution psi,
    so the actual re-entry phase is a function of the state; the phase circle is not free (HN2')."""
    return sorry(
        "hand join: note 39 section 4 (matching and the next passage). It is why the pointwise "
        "replacement HN2' is the honest form of the transition hypothesis, not the phase-saturated HN2"
    )


@theorem
def a_rational_start_admits_an_itinerary_certificate():
    """OPEN (the O core). A rational start x0, a section set N containing it, and a per-start
    certificate that the return map F carries N into N with peaks -> infinity and all gaps >= d."""
    return sorry(
        "OPEN: no rational O start is decided in this repository. o7 reduces it to W2 (a rational "
        "level) and W3 (an invariant set covering every trip); r2-g8-o-rational-start-in-N shows N "
        "is null, so no open certificate exists; note 143 gives a real (non-rational) orbit only"
    )


@theorem
def the_excursion_clearance_is_uniform_in_the_peak():
    """OPEN (O3, HN2'). For each actual re-entry state the compact passage keeps all gaps > d, with
    constants free of the peak. Replaces HN2, which is unsatisfiable over a phase circle."""
    return sorry(
        "OPEN: r2-g8-o-close-encounter-transitions item 4, with HN2 replaced by the pointwise HN2'. "
        "The excursion (E) part is proved there (items 1,2,3,5); the compact part needs the actual "
        "re-entry phase, which note 39 section 4 fixes, and a validated enclosure of that one trajectory"
    )


@theorem
def note_39_lam_constants_are_usable():
    """OPEN, and false as 'usable': r2-g8-o-n39-explicit-const gives a computable C but with 2^171 in it,
    conditional on eight sorries. A usable (non-astronomical) Lam constant is not available."""
    return sorry(
        "OPEN: the explicit constants of note 39 estimate 1 are computable but astronomically large "
        "(2^171); the honest statement is computability, not usability. The Kepler-flow derivative "
        "constants on the compact set remain the one open finite computation"
    )
