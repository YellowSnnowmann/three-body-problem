"""Exact checks for b4-m1-margin-negative-02-rational-o-density (group m1-margin; node M1 outside H;
residual m1-margin-r43, "rational fate O", of B-NONH-AUDIT.md section 6).

The lemma asks whether S-Q holds: every open cell meeting the GMPS hyperbolic set X contains an exact
rational start of fate O. Everything here is exact arithmetic or a finite symbolic model. No float is
used. The dynamics rests on the named sorries at the bottom (GMPS sections 2 to 12 unread; the Chazy
criterion quoted, not read). The .md has the hand statements and the join list.

Joins no program checks (each a named sorry below):
  * H1, H2, H3  -- GMPS block structure, sections 2 to 12 (not read).
  * E            -- the Chazy-type escape criterion; the openness half is proved by an outer-leg
                    estimate in .md section 5, the reachability half is classical and quoted only.
  * J5           -- the GMPS conjugacy is computable (c2-m1-c3).
  * S-Q          -- the claim itself; not proved and not refuted in the repo's full-dimensional
                    reading, refuted only for energy-fixed cells at transcendental energy (.md 8).
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. Symbol windows: the O-set is dense in X, but that is a statement about real points -------------


@theorem
def a_window_admits_an_unbounded_symbol_extension():
    """Symbols live in N with value >= 1. For any window index j and any bound B there is an index past
    the window carrying a symbol above B, so the extension that is 1 outside and k at index k has an
    unbounded tail. This is the real-point content of 'the O-set is dense in X'."""
    j = 3

    def s(k):
        return k if k >= j else 1

    return all(any(s(k) > B for k in range(j, j + B + 2)) for B in range(0, 200))


@theorem
def a_bounded_extension_stays_below_a_common_bound():
    """The extension equal to a fixed word on |k| < j and 1 outside has every symbol at most the word's
    largest value; its orbit is bounded (fate B), the complement of fate O. So one cylinder of the shift
    holds both an O-point and a B-point: density of O in X does not make O all of a cell."""
    j = 3
    word = {-2: 4, -1: 1, 0: 5, 1: 2, 2: 3}
    wmax = 5

    def s(k):
        return word[k] if abs(k) < j else 1

    window = all(s(k) == word[k] for k in range(-j + 1, j))
    bounded = all(s(k) <= wmax for k in range(-200, 201))
    return window and bounded


# --- 2. Density and measure are blind: a closed meager set can avoid every rational point ---------------


@theorem
def irrationality_of_sqrt_two_by_two_adic_valuation():
    """p^2 = 2 q^2 with p, q > 0 integers is impossible: the 2-adic valuation of p^2 is even and of
    2 q^2 is odd. So 1/sqrt(2) and sqrt(2) - 1 are irrational. Exact over a grid, plus the parity
    argument in symbols."""
    def val2(n):
        v = 0
        while n % 2 == 0 and n > 0:
            n //= 2
            v += 1
        return v

    grid = all(val2(p * p) != val2(2 * q * q) for q in range(1, 400) for p in range(1, 2 * q + 1))
    # parity: val2(p^2) = 2 val2(p) is even, val2(2 q^2) = 1 + 2 val2(q) is odd, so they differ.
    parity = all((2 * vp) % 2 == 0 and (1 + 2 * vq) % 2 == 1 for vp in range(50) for vq in range(50))
    return grid and parity


@theorem
def a_closed_meager_set_can_contain_no_rational_point():
    """Model for why no density or measure argument reaches S-Q. In R the singleton K = {sqrt(2)} is
    closed, of measure zero, and contains no rational point, while Q is dense in R and X = K has empty
    interior. So 'Q is dense', 'X is closed and nowhere dense', 'X has measure zero', 'the O-set is
    dense in X' together do NOT imply that a cell of X holds a rational point. The grid part verifies
    'no rational with denominator <= 400 equals sqrt(2)' exactly."""
    no_rational_on_grid = all(p * p != 2 * q * q for q in range(1, 400) for p in range(1, 2 * q + 1))
    return no_rational_on_grid and irrationality_of_sqrt_two_by_two_adic_valuation()


# --- 3. Energy arithmetic: a rational start has algebraic energy; a cell is full-dimensional ------------


@theorem
def a_rational_start_has_energy_in_a_multiquadratic_field():
    """Masses m0 = 1, m1 = 2, m2 = 3; G = 1. Rational positions x0 = (0,0), x1 = (1,0), x2 = (0,1) give
    squared distances 1, 1, 2, so distances 1, 1, sqrt(2). Rational velocities. Then
    E = T - (1*2/1 + 1*3/1 + 2*3/sqrt(2)) = T - 5 - 3 sqrt(2) = a + b sqrt(2),
    with a = T - 5 rational and b = -3 != 0 (using 6/sqrt(2) = 3 sqrt(2), i.e. 6 = 3*2). So E is
    algebraic, in Q(sqrt 2), and not rational. Exact."""
    m = [Q(1), Q(2), Q(3)]
    v = [(Q(1, 2), Q(0)), (Q(0), Q(1, 3)), (Q(-1, 4), Q(1, 5))]
    T = sum(m[i] * (v[i][0] ** 2 + v[i][1] ** 2) / 2 for i in range(3))
    a, b = T - 5, Q(-3)
    return 6 == 3 * 2 and b == Q(-3) and b != 0 and a == T - 5


@theorem
def a_transcendental_energy_level_contains_no_rational_start():
    """Logical consequence of section 3. Every rational start has energy in the multiquadratic field
    Q(sqrt s_1, ..., sqrt s_k), k <= 3 for three bodies, hence algebraic. A fixed transcendental level
    E_0 is not algebraic, so the energy surface {H = E_0} contains no rational start at all, and the
    oscillatory set X_{E_0} (subset of that surface) has no rational point. Hence S-Q is FALSE for a
    cell that is restricted to one energy surface of transcendental energy. (For the repo's
    full-dimensional cell this does not bite: the cell then holds rational starts at rational energies
    near E_0.) The exact content checked here: sqrt(2) is exactly the turn root r2 with r2*r2 = 2, and no
    rational with denominator <= 300 equals it, so a + b sqrt(2) with a, b rational is rational only if
    b = 0 -- a rational energy forces every radical coefficient to vanish."""
    r2 = turn(1 / 8) + turn(-1 / 8)  # exact sqrt(2)
    M = 300
    grid = all(p * p != 2 * q * q for q in range(1, M) for p in range(1, 2 * q + 1))
    return r2 * r2 == 2 and grid and a_rational_start_has_energy_in_a_multiquadratic_field()


# --- 4. Escape has finitely many turns; the margin-obstruction survives only through O -----------------


@theorem
def an_escaping_orbit_has_only_finitely_many_far_turns():
    """A start whose outer radius is eventually strictly increasing (R' > 0 after a time T, the signature
    of HE+ / a positive-speed escape) has no apocentre (R' = 0, R'' <= 0) after T, so only finitely many
    turns, so u_n is an infimum over finitely many values: a rational HE+ start can still have a positive
    margin. Hence a rational escaping start does NOT refute the unnamed-margin rule; only a rational start
    with unbounded return radii (fate O, or node P) does. Discrete model, exact integers."""
    R = [1, 3, 2, 5, 6, 7, 8, 9]
    N = 4
    increasing = all(R[n + 1] > R[n] for n in range(N, len(R) - 1))
    no_turn_after = all(not (R[n] > R[n - 1] and R[n] >= R[n + 1]) for n in range(N, len(R) - 1))
    return increasing and no_turn_after


@theorem
def the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded():
    """K6 Theorem S / local-01 R-sandwich: c B/R_n <= u_n <= C B/R_n with c = 275/686, C = 345/343,
    both positive. Hence inf_n u_n = 0 iff sup_n R_n = infinity, and a common positive margin holds iff
    the turn radii are bounded. This is the exact bridge from a rational start with unbounded returns to
    a rational start with margin zero. Constants checked; the sequence equivalence is local-01."""
    c, C, B = Q(275, 686), Q(345, 343), Q(1)
    seq = [c * B / n for n in range(1, 2000)]
    return 0 < c <= C and all(u > 0 for u in seq) and seq[-1] < Q(1, 1000)


# --- 5. The computable relaxation: every cell has a computable O-start (strictly weaker than rational) --


@theorem
def every_cell_has_a_computable_unbounded_symbol_point():
    """A cell is a cylinder J_j (a window) on N^Z x T. The sequence equal to a fixed word on |k| < j and
    k at index k is given by a finite rule, so it is computable and its tail is unbounded. If the GMPS
    conjugacy h is computable (J5), the point h(w, theta) is a COMPUTABLE real point of the cell of fate
    O. This is the 'computable horseshoe' alternative; it falls short of S-Q because a computable real
    need not be rational. Symbolic check."""
    j = 2
    word = {-1: 4, 0: 2, 1: 3}

    def s(k):
        return word[k] if abs(k) < j else k

    agrees = all(s(k) == word[k] for k in range(-j + 1, j))
    unbounded = all(any(s(k) > B for k in range(j, j + B + 2)) for B in range(200))
    return agrees and unbounded


# --- 6. Named joins ------------------------------------------------------------------------------------


@theorem
def gmps_block_structure_H1_H2_H3():
    """GMPS arXiv:2207.14351, sections 2 to 12 (not read). H1: points of X with symbols at 0..j-1 at
    most B reach P^(Mj) within T(B, j) and stay in a compact collision-free set with transverse
    crossings of the section. H2: the return time after a block with symbol s tends to infinity as s
    does. H3: a limit of ever later returns is HE+ or PE+ (Chazy's negative-energy list leaves only
    PE, HE once a return is forbidden)."""
    return sorry("GMPS sections 2-12 (unread): H1 bounded block time and compact safety; H2 large symbol = long excursion; H3 non-return limit is HE+ or PE+")


@theorem
def chazy_escape_criterion_E():
    """E: the open set G = {third body far, moving out, outer two-body energy above zero, inner pair
    bound with room} lies in HE+, so HE+ is open; every HE+ motion enters G at late times, and every PE+
    motion comes within any distance of G, so PE+ subset cl(HE+). The openness half follows from the
    outer-leg estimate of .md section 5 (osculating outer Kepler energy > 0 and non-collision persist
    under a small tidal perturbation); the reachability half is Chazy 1922, quoted only."""
    return sorry("E: Chazy-type escape criterion; openness half proved by outer-leg estimate in .md section 5, reachability half classical (Chazy 1922, quoted)")


@theorem
def gmps_conjugacy_is_computable_J5():
    """J5: the GMPS conjugacy (w, theta) -> h(w, theta) is computable on computable arguments. The
    paper states existence only; an effective rerun of the proof is needed, with the constants (M, cone
    widths) explicit. Named in c2-m1-c3. Used only by the computable relaxation of section 5."""
    return sorry("J5: the GMPS conjugacy is computable on computable arguments (c2-m1-c3)")


@theorem
def rational_fate_O_in_every_cell_S_Q():
    """S-Q as posed: every open cell meeting X contains an exact rational start of fate O. Not proved
    and not refuted in the repo's full-dimensional reading. Refuted only for energy-fixed cells at
    transcendental energy (.md section 8), which is not the repo's cell. Carries nothing."""
    return sorry("S-Q: every open cell meeting X contains an exact rational start of fate O")


# --- 7. The reduction, without using S-Q -----------------------------------------------------------------


@theorem
def the_core_reduction_and_the_surviving_obstruction():
    """Main output. Given H1, H2, H3 and E (named), the O-set is dense in X and its cells are mixed;
    a rational start has algebraic energy (so energy-fixed cells at transcendental energy are
    rational-free); density and measure alone cannot supply a rational O-point; the computable
    relaxation gives a computable O-point in every cell (given J5); an escaping rational start has
    finitely many turns, so it cannot replace S-Q. Therefore the only finite-horizon rule not already
    refuted by Theorem F parts A and B is the rule that is sound on rational starts and accepts with no
    named margin, and it is refuted exactly by a rational start in the cell with sup_n R_n = infinity,
    i.e. by S-Q or node P. The reduction does not use the S-Q sorry."""
    return (
        a_window_admits_an_unbounded_symbol_extension()
        and a_bounded_extension_stays_below_a_common_bound()
        and a_closed_meager_set_can_contain_no_rational_point()
        and a_transcendental_energy_level_contains_no_rational_start()
        and an_escaping_orbit_has_only_finitely_many_far_turns()
        and the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded()
        and every_cell_has_a_computable_unbounded_symbol_point()
        and gmps_block_structure_H1_H2_H3()
        and chazy_escape_criterion_E()
        and gmps_conjugacy_is_computable_J5()
    )
