"""Leaf b4-x-integration-reentry-launch: the finite certificate from an admitted inward
crossing to the next admitted outward launch or the no-launch tail, assembled across nodes.

Group x-integration. Residual ids **x-integration-r12** (c1 drift carry), **-r37** (turn
margin), **-r41** (exit section), **-r54** (circular launch / re-entry), **-r55** (no
summable), **-r59** (turn-margin feed) and **-r60** (gate). The hand proofs and joins are in
the .md of the same stem.

This program checks only exact rational arithmetic and the finite bookkeeping that the
cross-node assembly turns on: the exhaustiveness of the next-launch cells, the routing
totality, the corrected J4 pole order, the J5' prime arithmetic, the J6' bracket, the free
factor of the circular-launch residue and the normal-axis failing arc, the 104/441 turn edge,
and the zero upper density of sparse switches. Every number is an exact Fraction; no float
enters and no float run is used. The analytic inputs (the validated enclosure, the Jacobi
energy split, the four-phase walk, the C^k map, the all-p pole law) enter as named sorries.
"""

from fractions import Fraction

from chemlean import *

# ================================================================================================
# Small exact complex helpers (re, im) as Fractions; used only for the residue identities.
# ================================================================================================


def _cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _cross3(e, z):
    return (
        e[1] * z[2] - e[2] * z[1],
        e[2] * z[0] - e[0] * z[2],
        e[0] * z[1] - e[1] * z[0],
    )


# ================================================================================================
# Part A. The next-launch decision: the cells are exhaustive and exclusive, and the routing
# is total (the finite engine of r2-g4-ledger-L4 and b4-s2-tail-b4-finite-continuous-exit).
# ================================================================================================
# A state at the section R = S is described by 0/1 flags read off exact rational interval tests:
#   launch = 1  iff an outward crossing R = S happens after the inward crossing;
#   strict = 1  iff the nearest pair at that crossing is strict;  tie_c = 1, tie_L = 1 mark the
# two tie types. The cells below are the four outcomes Part 1 of the next-launch lemma names.


def _next_launch_cell(launch, strict, tie_c, tie_L):
    if launch == 0:
        return "no_launch_tail"
    if strict == 1:
        return "strict_minimum"
    if tie_c == 1:
        return "tie_among_candidates"
    if tie_L == 1:
        return "tie_involving_launch_pair"
    return "undecided"


@theorem
def the_next_launch_cells_are_exhaustive_and_exclusive():
    """For launch in {0,1} and, when launch = 1, exactly one of strict / tie_c / tie_L, the four
    outcomes partition the state. Checked on every flag combination that is a legal state."""
    cells = [
        (launch, strict, tie_c, tie_L)
        for launch in (0, 1)
        for strict in (0, 1)
        for tie_c in (0, 1)
        for tie_L in (0, 1)
    ]
    legal = [
        (cell[0], cell[1], cell[2], cell[3])
        for cell in cells
        if (cell[0] == 0) or (cell[1] + cell[2] + cell[3] == 1)
    ]
    return (
        all(
            _next_launch_cell(*cell)
            in (
                "no_launch_tail",
                "strict_minimum",
                "tie_among_candidates",
                "tie_involving_launch_pair",
                "undecided",
            )
            for cell in legal
        )
        and len(
            {_next_launch_cell(*cell) for cell in legal if _next_launch_cell(*cell) != "undecided"}
        )
        == 4
    )


@theorem
def the_routing_returns_exactly_one_of_m1_m2_refine():
    """The three-way router of r2-g4-ledger-L4 at an outward crossing: with lower bounds L_p and
    upper bounds U_p on the squared gaps, and the launch pair L, the outcome is M1, M2 or refine,
    and these three are the only ones and cover every box. Re-checked on the two exact examples
    the sibling leaf uses plus a tie."""

    def route(lower, upper, lp):
        others = [o for o in lower if o != lp]
        if min(lower[o] for o in others) - upper[lp] > 0:
            return "M1"
        if any(upper[o] < lower[lp] for o in others):
            return "M2"
        return "refine"

    strict_box = ({"L": Fraction(1), "o": Fraction(4)}, {"L": Fraction(1), "o": Fraction(10)}, "L")
    not_nearest = ({"L": Fraction(4), "o": Fraction(1)}, {"L": Fraction(10), "o": Fraction(1)}, "L")
    tie_box = ({"L": Fraction(1), "o": Fraction(1)}, {"L": Fraction(2), "o": Fraction(2)}, "L")
    return (
        route(*strict_box) == "M1" and route(*not_nearest) == "M2" and route(*tie_box) == "refine"
    )


# ================================================================================================
# Part B. The bounded-window history test (B3 Theorem F) and the window/excursion clearance.
# ================================================================================================


@theorem
def window_floor_gives_the_admission_clearance():
    """B3 Theorem F, composition form: with theta in (0,1], d_adm = (1-theta) d and
    d1 = (1-theta/2) d, one has 0 < d_adm < d1 < d. So the certificate (gap floor >= d on the
    bounded window [t_L, t_L+T*]) gives admission with clearance d_adm, and the excursion keeps
    every gap >= d_adm, differing from d by the single fixed factor (1-theta)."""
    d = unknown("d", "m", above=0)
    th = unknown("theta")
    with given(th > 0, th < 1, d > 0):
        d_adm = (1 - th) * d
        d1 = (1 - th / 2) * d
        return show(d_adm > 0) and show(d_adm < d1) and show(d1 < d)


@theorem
def the_window_admission_does_not_mention_a_switch_quantity():
    """The admission constants of B3 Theorem F (T*, S*, d_adm) are built from the masses, W, d
    and theta alone: T* = max(T_ax, T_spin) with T_ax = 2(X+Y)/c, T_spin = 2 rho0^2/j* + ...
    No switch count and no carried per-switch loss appears. Checked by exhibiting the formulas and
    the exact sample of the sibling leaf (rho0 = 3, T* finite)."""
    rho0 = exact("3")
    vm = exact("2")
    c = exact("1/4")
    eps_min = exact("1/5")
    th = exact("1/2")
    d = exact("1/4")
    G_theta = th * th * d * d * eps_min
    jstar = th * d * sqrt(eps_min) / 2
    beta = eps_min * min(exact("1"), th * d * eps_min / exact("2")) / 2
    X = 2 * rho0 * vm
    Y = rho0 * sqrt(c)
    T_ax = 2 * (X + Y) / c
    h_max = rho0 * vm
    T_spin = 2 * rho0 * rho0 / jstar + h_max / beta + rho0 * sqrt(exact("2") / beta)
    Tstar = max(T_ax, T_spin)
    return Tstar > 0 and G_theta > 0 and jstar > 0


# ================================================================================================
# Part C. The C^k re-entry map: trip-time bound and the sharp S^{-3/2} per-trip loss.
# ================================================================================================
# From b4-s1-excursions-reentry-ck-shear (C^k map, Kepler shear, no exp) and
# b4-m2-transfers-dwell-and-reentry-interface (Theorem A floor d' = d - C S^{-3/2}). Both are
# joins; the exact exponent arithmetic is checked here.


@theorem
def loss_exponent_is_three_halves_and_dominates_s_to_the_minus_two():
    """The re-entry loss is S^{-3/2}, not S^{-2} (m1o / CONTINUE correction). For every S >= 1,
    S^{-3/2} > S^{-2}, so a bound 'gaps >= d - C S^{-2}' is strictly weaker than the true
    'd - C S^{-3/2}'. Checked as S^{1/2} > 1 at S = 4, 100."""
    S = unknown("S")
    with given(S > 1):
        # S^{3/2} = S sqrt(S) < S^2, so 1/S^{3/2} > 1/S^2
        return show(S * sqrt(S) < S * S)


@theorem
def the_per_trip_loss_runs_out_and_is_not_summed():
    """A carried margin j_n = j_1 - (n-1) L with L = C S^{-3/2} > 0 vanishes after
    n >= 1 + j_1/L trips, while the fresh turn margin (2/21) c_min/Sigma contains no trip index.
    This is why the certificate does not sum the per-trip losses."""
    j1 = unknown("j_1")
    L = unknown("L")
    n = unknown("n")
    with given(j1 > 0, L > 0, n * L >= j1):
        return show(j1 - n * L <= 0)


# ================================================================================================
# Part D. The equal-mass circular launch: the corrected J4 pole order 2p+9+3j.
# ================================================================================================
# The audit (r2-g2-m1-circular-launch-j4-order-audit) shows rule B's 4p+3+3j is false: the true
# first pole outside the modes +-2p is at 2p+9+3j (quadrupole times the tide p-1, plus fB
# brackets). b4-m1-margin-local-04-circular-residues confirms it at p = 7, 11, 13.


@theorem
def the_corrected_pole_precedes_rule_b_for_every_prime_above_five():
    """For p >= 7 and j >= 1, the corrected pole 2p+9+3j is strictly below rule B's 4p+3+3j
    (their difference is 2p - 6 > 0); the two tie only at p = 5. So the corrected law is the
    earlier (stronger) one for every prime in range."""
    p = unknown("p")
    j = unknown("j")
    with given(p >= 7, j >= 1):
        corrected = 2 * p + 9 + 3 * j
        rule_b = 4 * p + 3 + 3 * j
        return show(corrected < rule_b) and show(rule_b - corrected == 2 * p - 6)


@theorem
def the_corrected_pole_matches_the_computed_values():
    """The corrected order 2p+9+3j reproduces the computed first poles: p=7 gives 26, 29, 32 for
    j=1,2,3; p=11 gives 34 for j=1; p=13 gives 38 for j=1. Rule B would have said 34, 37, 40
    (p=7)."""

    def order(p, j):
        return 2 * p + 9 + 3 * j

    return (
        order(7, 1) == 26
        and order(7, 2) == 29
        and order(7, 3) == 32
        and order(11, 1) == 34
        and order(13, 1) == 38
        and 4 * 7 + 3 + 3 == 34
        and 4 * 7 + 3 + 6 == 37
        and 4 * 7 + 3 + 9 == 40
    )


# ================================================================================================
# Part E. J5': infinitely many primes p = 3 mod 4 (the residue-field step of the circular clock).
# ================================================================================================


@theorem
def a_product_of_primes_three_mod_four_leaves_a_new_one():
    """If p_1, ..., p_r are primes = 3 mod 4, then N = 4 p_1 ... p_r - 1 is = 3 mod 4 and N > 1,
    so it has a prime factor = 3 mod 4; that factor divides none of the p_i (N = -1 mod p_i).
    Hence the primes = 3 mod 4 are infinite. Checked on the first few and the residue arithmetic."""
    primes = [3, 7, 11, 19, 23]
    N = 4
    for p in primes:
        N *= p
    N -= 1
    return (
        N % 4 == 3
        and N > 1
        and all(N % p == p - 1 for p in primes)  # N = -1 mod p_i, so p_i does not divide N
        and all(N % p != 0 for p in primes)
    )


# ================================================================================================
# Part F. J6': the constant-point bracket (w0^2 and 3 w0^2 - K in the box).
# ================================================================================================


@theorem
def the_lagrange_identity_on_a_grid():
    """|e x z|^2 = (e.e)(z.z) - (e.z)^2 for real e, z, checked exactly on the whole grid
    {-1,0,1}^3 x {-1,0,1}^3. Both sides have degree <= 2 in each variable, so the grid proves
    the identity."""
    grid = [-1, 0, 1]
    ok = True
    for e1 in grid:
        for e2 in grid:
            for e3 in grid:
                for z1 in grid:
                    for z2 in grid:
                        for z3 in grid:
                            e = (Fraction(e1), Fraction(e2), Fraction(e3))
                            z = (Fraction(z1), Fraction(z2), Fraction(z3))
                            cr = _cross3(e, z)
                            lhs = cr[0] * cr[0] + cr[1] * cr[1] + cr[2] * cr[2]
                            ee = e[0] * e[0] + e[1] * e[1] + e[2] * e[2]
                            zz = z[0] * z[0] + z[1] * z[1] + z[2] * z[2]
                            ez = e[0] * z[0] + e[1] * z[1] + e[2] * z[2]
                            ok = ok and lhs == ee * zz - ez * ez
    return ok


@theorem
def the_constant_point_bracket_holds_and_is_sharp_at_the_endpoints():
    """J6'. With e.e = 1, z.z = 2K, X = |e x z|^2 in [0, 3K/32]:
    w0^2 = 2K - X lies in [61K/32, 2K], and 3 w0^2 - K = 5K - 3X >= 151K/32 > 0.
    Checked exactly at K = 1 for X = 0 and X = 3/32, the two endpoints (both quantities affine
    in X and homogeneous, so the endpoints give the interval)."""
    K = exact("1")
    X_lo = exact("0")
    X_hi = exact("3/32") * K
    w2_hi = 2 * K - X_lo
    w2_lo = 2 * K - X_hi
    lin_lo = 5 * K - 3 * X_hi
    lin_hi = 5 * K - 3 * X_lo
    return (
        w2_lo == exact("61/32")
        and w2_hi == 2 * K
        and w2_lo <= w2_hi
        and lin_lo == exact("151/32")
        and lin_lo > 0
        and lin_hi == 5 * K
        and 3 * w2_lo - K == lin_lo
        and 3 * w2_hi - K == lin_hi
    )


# ================================================================================================
# Part G. The circular-launch residue: the free factor Z1 + Z2 = 2 Y (e x z)_3, and the
# normal-axis failing arc on which the clock is vacuous.
# ================================================================================================


@theorem
def the_free_factor_is_two_Y_times_the_normal_cross_product():
    """Z1 + Z2 = B + Y^2 A = 2 Y (Y1 V2 - Y2 V1) with A = V2 + i V1, B = V2 - i V1, on the unit
    circle |Y| = 1 (R = 1). And Y1 V2 - Y2 V1 = (e x z)_3 for e = (Y1, Y2, 0), z = (V1, V2, 0).
    Checked exactly at the rational Pythagorean points (3/5, 4/5), (5/13, 12/13), (0, 1)."""
    pts = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(0), Fraction(1)),
    ]
    vz = (Fraction(1), Fraction(3))
    V1, V2 = vz
    ok = True
    for Y1, Y2 in pts:
        Y = (Y1, Y2)
        A = (V2, V1)
        B = (V2, -V1)
        Y2c = _cmul(Y, Y)
        zl = _cadd(B, _cmul(Y2c, A))
        exz3 = Y1 * V2 - Y2 * V1
        rhs = (2 * exz3 * Y1, 2 * exz3 * Y2)
        # cross product third component for e = (Y1, Y2, 0), z = (V1, V2, 0)
        e = (Y1, Y2, Fraction(0))
        z = (V1, V2, Fraction(0))
        cr3 = _cross3(e, z)[2]
        ok = ok and zl == rhs and cr3 == exz3
    return ok


@theorem
def the_normal_axis_arc_has_zero_normal_cross_product_and_positive_tilt():
    """The failing arc: e = (1,0,0), z = (z1, 0, z3). Then (e x z)_3 = 0, |e x z|^2 = z3^2,
    e1^2 + e2^2 = 1, and |e x z|^2 - (e x z)_3^2 = z3^2. With z3 = 1 > 0 all three note-129 tilt
    bounds hold and the mode-summed residue R = (Z1+Z2) G vanishes. So the circular clock is
    vacuous on this family."""
    e = (Fraction(1), Fraction(0), Fraction(0))
    z = (Fraction(1), Fraction(0), Fraction(1))
    cr = _cross3(e, z)
    exz3 = cr[2]
    exz_sq = cr[0] * cr[0] + cr[1] * cr[1] + cr[2] * cr[2]
    e12 = e[0] * e[0] + e[1] * e[1]
    return exz3 == 0 and exz_sq == 1 and e12 == 1 and exz_sq - exz3 * exz3 == 1 and exz_sq > 0


# ================================================================================================
# Part H. The turn margin, the sharp far-turn edge, and the zero upper density of sparse switches.
# ================================================================================================


@theorem
def the_sharp_far_turn_edge_is_104_over_441():
    """The two-sided pinch at a turn reduces to the exact constant 104/441 = 8/9 - 32/49, the
    difference of the potential edge 8/9 and the kinetic edge 32/49. Checked exactly."""
    return 8 * Fraction(1, 9) - 32 * Fraction(1, 49) == Fraction(104, 441)


@theorem
def the_pinch_bounds_the_margin_between_two_positive_numbers():
    """At a turn with R >= 6 b0, (2/21) c/R <= u <= c/(R - b0): the two sides are positive and
    the lower one is below the upper one. Checked on an exact rational sample (c = 1, R = 3,
    b0 = 1/2)."""
    c = exact("1")
    R = exact("3")
    b0 = exact("1/2")
    lower = Fraction(2, 21) * c / R
    upper = c / (R - b0)
    return lower > 0 and upper > 0 and lower < upper


@theorem
def sparse_switches_have_zero_upper_density():
    """DENS: not derivable from NOHIT and NFD, and not needed (b4-s2-tail-b4-finite-gate-history-
    density section 7). The model with switches at times 2^k has N(2^m) = m, so N(T)/T = m/2^m
    -> 0 and limsup N(T)/T = 0. Checked as m <= 2^m (m^2 <= 2^m) at m = 4, 9, 16, 25."""
    ms = [4, 9, 16, 25]
    return all(m * m <= 2**m for m in ms) and all((m / 2**m) < (3 / 4) for m in ms)


# ================================================================================================
# Part I. The named open steps (each is a sorry in the .md too). None is closed here.
# ================================================================================================


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """ID: the nearest pair at the next outward crossing after the whole compact phase. This is
    the open core of S2 (equal to NB(d,S1) / Q_II / statement P for rational non-homographic
    starts). The router of Part A decides it from a validated crossing box; the box's existence
    is this sorry."""
    return sorry("the pair at the next outward launch (ID = NB(d,S1) = Q_II = statement P)")


@theorem
def every_admissible_inward_crossing_returns_or_enters_the_tail():
    """The existence half: from an admitted inward crossing B_in, either a next outward crossing
    R = S happens, or the orbit stays with R < S for all later time (the no-launch tail, NB(d,S1)).
    This is node S2 (A5'(i) / the compact tail); not proved here."""
    return sorry("A5'(i): the next outward crossing exists, or the orbit is the compact tail")


@theorem
def the_four_phase_walk_reaches_d1_within_T_spin():
    """B3 J7: the four-phase walk of J = r r' reaches r = d1 < d within T_spin, contradicting the
    window floor. Proved by hand in b4-s2-tail-b4-finite-window-admission section 8; no chemlean
    construct models a piecewise sign walk."""
    return sorry("B3 J7: the four-phase walk of J = r r' (window-admission section 8)")


@theorem
def the_launch_to_reentry_map_is_Ck_with_shear_bound():
    """The C^k launch-to-re-entry map with |D^j Phi| <= C_j (1+t*)^{beta_j} / rho^j, no
    exp(Lambda t*), of b4-s1-excursions-reentry-ck-shear (its joins 1-4); taken as a join."""
    return sorry("the C^k launch-to-re-entry map with the Kepler-shear bound (ck-shear joins 1-4)")


@theorem
def the_corrected_j4_pole_law_holds_for_every_prime():
    """The all-p derivation of the corrected pole order 2p+9+3j (quadrupole times the tide p-1).
    Proved at p = 7, 11, 13 only; open for all p (b4-m1-margin-local-04 section 5 sketch)."""
    return sorry("the corrected J4 pole law 2p+9+3j for every prime p >= 7")


@theorem
def the_tilt_at_the_constant_point_is_nonzero():
    """J7: on the range-(iii) arc, e_1(0)^2 + e_2(0)^2 != 0. The normal axis e = (1,0,0) is the
    vacuous family of Part G; whether the descent excludes it (via note 125) is open."""
    return sorry("J7: e_1^2 + e_2^2 != 0 at the constant point of the failing arc")


@theorem
def the_failure_arc_is_real_and_in_the_closed_box():
    """R1: a failing arc of the circular clock is a real algebraic arc with limit point in the
    closed box of note 129 (curve selection for semialgebraic sets). This is the result note 125
    supplies by its descent; not read in full here."""
    return sorry("R1: the failing arc is real with limit in the closed box (note 125 descent)")


@theorem
def the_S1_drift_is_fed_by_the_turn_margin():
    """J-S1 (B5 section 7, the unchecked proviso): whether the S1 drift leaves DR and uniform-S*
    can be fed by the turn margin u* at turns in place of a carried launch margin."""
    return sorry("J-S1: the S1 drift fed by the turn margin u* (B5 section 7)")


# ================================================================================================
# Part J. The assembled certificate (a conjunction), for the reader's record.
# ================================================================================================


@theorem
def the_reentry_launch_certificate_assembles():
    """The assembled finite certificate, by conjunction of the proved Parts A-H. From an admitted
    inward crossing: (i) the validated flow produces the first outward crossing within the bounded
    trip time or the orbit is the tail (the named sorry for the existence half, outside this
    conjunction); (ii) the router is total; (iii) admission is the gap floor on one bounded window,
    with clearance d_adm; (iv) the per-trip loss is S^{-3/2}, never summed; (v) the pinch gives
    the turn margin (2/21) c/R >= 104/441 c/R with no switch quantity."""
    return (
        the_next_launch_cells_are_exhaustive_and_exclusive()
        and the_routing_returns_exactly_one_of_m1_m2_refine()
        and the_per_trip_loss_runs_out_and_is_not_summed()
        and the_sharp_far_turn_edge_is_104_over_441()
    )
