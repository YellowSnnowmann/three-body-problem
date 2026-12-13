"""Leaf b4-x-integration-compact-tail: the compact-tail decision, its reduction, and the
cross-node assembly of the non-H obligations.

Group x-integration. Covers residual ids **x-integration-r15** (a ledger row), **-r35** (S2
tail), **-r36** (Q_II), **-r48** (m0 confinement), **-r49** (pair floor), **-r50** (last-trip
dichotomy), **-r51** (recurrence) and **-r58** (m2 frozen). The id letters are inferred from the
task text; nothing else in the repo names them.

The hand proofs are in the .md of the same stem. This program checks only exact rational
arithmetic and the finite bookkeeping (0/1 exhaustiveness, the pivot set-algebra, the
decidability model). Every number is an exact fraction; no float enters, and no float run is used.
"""

from fractions import Fraction

from chemlean import *

# ================================================================================================
# Part A. The unified Kepler pair-floor, for every sign of the pair energy.
# ================================================================================================
# A two-body pair (relative coordinate q, velocity u, r = |q| > 0, kappa = G m_i m_j > 0,
# spin squared h2 = |q x u|^2, specific energy eps = |u|^2/2 - kappa/r) has a pericentre r_p
# equal to the positive root of the APSIS QUADRATIC
#
#       2 eps x^2 + 2 kappa x - h2 = 0,     i.e.   r_p = h2 / (kappa + sqrt(kappa^2 + 2 eps h2)),
#
# valid for eps < 0, eps = 0 and eps > 0 alike.  The two cleared identities checked below are
#   (A1)  2 eps r_p^2 + 2 kappa r_p = h2                (r_p is an apsis),
#   (A2)  (h2 - kappa r_p)^2 = r_p^2 (kappa^2 + 2 eps h2)  (the irrational form, squared).
# The existing leaf m0-pair-floor-from-spin proves only the eps <= 0 half (2 kappa r >= s^2),
# and this program's Part B recovers that as the eps <= 0 corollary; Part A covers eps > 0 too.


@theorem
def the_pericentre_satisfies_the_apsis_quadratic_for_every_energy_sign():
    """For eps = -1/2 (bound), 0 (parabolic) and +1 (hyperbolic), with kappa = 1 and r_p = 1/2,
    2 eps r_p^2 + 2 kappa r_p = h2 exactly, and h2 equals the value the formula predicts:
    bound h2 = 3/4, parabolic h2 = 1, hyperbolic h2 = 3/2."""
    kappa = exact("1")
    rp = exact("1/2")
    eps_bound = exact("-1/2")
    eps_par = exact("0")
    eps_hyp = exact("1")
    h2_bound = 2 * eps_bound * rp * rp + 2 * kappa * rp
    h2_par = 2 * eps_par * rp * rp + 2 * kappa * rp
    h2_hyp = 2 * eps_hyp * rp * rp + 2 * kappa * rp
    return (
        h2_bound == exact("3/4")
        and h2_par == exact("1")
        and h2_hyp == exact("3/2")
        and 2 * eps_bound * rp * rp + 2 * kappa * rp == h2_bound
        and 2 * eps_par * rp * rp + 2 * kappa * rp == h2_par
        and 2 * eps_hyp * rp * rp + 2 * kappa * rp == h2_hyp
    )


@theorem
def the_cleared_pericentre_identity_holds_for_every_energy_sign():
    """(A2) (h2 - kappa r_p)^2 = r_p^2 (kappa^2 + 2 eps h2), exactly, at the three signs.
    With kappa = 1, r_p = 1/2: the left side is 1/16 (bound), 1/4 (parabolic), 1 (hyperbolic)."""
    kappa = exact("1")
    rp = exact("1/2")
    eps_bound = exact("-1/2")
    eps_par = exact("0")
    eps_hyp = exact("1")
    h2_bound = 2 * eps_bound * rp * rp + 2 * kappa * rp
    h2_par = 2 * eps_par * rp * rp + 2 * kappa * rp
    h2_hyp = 2 * eps_hyp * rp * rp + 2 * kappa * rp
    lhs_bound = (h2_bound - kappa * rp) ** 2
    lhs_par = (h2_par - kappa * rp) ** 2
    lhs_hyp = (h2_hyp - kappa * rp) ** 2
    rhs_bound = rp * rp * (kappa * kappa + 2 * eps_bound * h2_bound)
    rhs_par = rp * rp * (kappa * kappa + 2 * eps_par * h2_par)
    rhs_hyp = rp * rp * (kappa * kappa + 2 * eps_hyp * h2_hyp)
    return (
        lhs_bound == rhs_bound == exact("1/16")
        and lhs_par == rhs_par == exact("1/4")
        and lhs_hyp == rhs_hyp == exact("1")
    )


@theorem
def the_bound_pair_pericentre_lies_between_the_apsis_roots():
    """For eps = -1/2, kappa = 1, h2 = 3/4 the two roots of 2 eps x^2 + 2 kappa x - h2 are the
    pericentre r_p = 1/2 and the apocentre r_a = 3/2: their sum is kappa/|eps| = 2 and their
    product is h2/(2|eps|) = 3/4. So every bound Kepler pair satisfies r_p <= r <= r_a."""
    kappa = exact("1")
    eps = exact("-1/2")
    h2 = exact("3/4")
    rp = exact("1/2")
    ra = exact("3/2")
    return (
        2 * eps * rp * rp + 2 * kappa * rp - h2 == 0
        and 2 * eps * ra * ra + 2 * kappa * ra - h2 == 0
        and rp + ra == kappa / (-eps)
        and rp * ra == h2 / (2 * (-eps))
        and rp < ra
    )


# ================================================================================================
# Part B. The eps <= 0 corollary in square-free form: 2 kappa r - s^2 = (r rdot)^2 - 2 eps r^2.
# ================================================================================================
# From eps = rdot^2/2 + h2/(2 r^2) - kappa/r one has h2 = 2 eps r^2 + 2 kappa r - (r rdot)^2, so
#        2 kappa r - s^2 = (r rdot)^2 - 2 eps r^2.
# For eps <= 0 the right side is (r rdot)^2 + 2|eps| r^2 >= 0, which is 2 kappa r >= s^2; equality
# iff eps = 0 and r rdot = 0 (pericentre of the parabola). This is the corrected statement of
# m0-pair-floor-from-spin (a) + (c), re-derived here as an exact identity.


@theorem
def the_pair_floor_identity_is_exact():
    """2 kappa r - s2 = (r rdot)^2 - 2 eps r^2 follows from eps = rdot^2/2 + s2/(2 r^2) - kappa/r,
    for unknowns r, rdot, eps, kappa and s2 = h2 (cleared of r^2)."""
    r = unknown("r", "m", above=0)
    rdot = unknown("rdot", "m s^-1")
    kap = unknown("kappa", "m^3 s^-2", above=0)
    eps = unknown("eps", "m^2 s^-2")
    h2 = unknown("h2", "m^4 s^-2", above=0)
    with given(h2 == 2 * eps * r**2 + 2 * kap * r - (r * rdot) ** 2):
        return show(2 * kap * r - h2 == (r * rdot) ** 2 - 2 * eps * r**2)


@theorem
def a_bound_pair_floor_is_strictly_positive_over_the_pericentre():
    """For eps < 0 the identity gives 2 kappa r - s2 = (r rdot)^2 + 2|eps| r^2 >= 2|eps| r^2 > 0.
    On the exact sample (kappa, eps, r) = (1, -1/2, 1/2): the right side is 2*(1/2)*(1/4) = 1/4,
    so 2 kappa r - s2 = 1/4 > 0 at the pericentre."""
    r = exact("1/2")
    rdot = exact("0")
    kap = exact("1")
    eps = exact("-1/2")
    h2 = 2 * eps * r * r + 2 * kap * r - (r * rdot) ** 2
    return (2 * kap * r - h2 == (r * rdot) ** 2 - 2 * eps * r**2) and (2 * kap * r - h2 == exact("1/4"))


# ================================================================================================
# Part C. The last-trip dichotomy: exhaustive and exclusive 0/1 cells (Prop 4 of the .md).
# ================================================================================================


@theorem
def the_tail_trichotomy_cells_are_exhaustive_and_exclusive():
    """With fch, bdd in {0,1}, the three outcomes isO = 1-bdd, isF = bdd*fch, isB = bdd*(1-fch)
    are exhaustive (sum 1) and pairwise exclusive (every product 0)."""
    cells = [(fch, bdd) for fch in (0, 1) for bdd in (0, 1)]
    return all(
        (1 - bdd) + bdd * fch + bdd * (1 - fch) == 1
        and (1 - bdd) * bdd * fch == 0
        and (1 - bdd) * bdd * (1 - fch) == 0
        and bdd * fch * bdd * (1 - fch) == 0
        for fch, bdd in cells
    )


@theorem
def the_four_tail_cells_are_the_declared_four():
    """The four cells (fch, bdd) map to: (1,1)->F, (0,1)->B, (1,0)->O, (0,0)->O."""
    def label(fch, bdd):
        return "O" if bdd == 0 else ("F" if fch == 1 else "B")

    table = {(fch, bdd): label(fch, bdd) for fch in (0, 1) for bdd in (0, 1)}
    return table == {(1, 1): "F", (0, 1): "B", (1, 0): "O", (0, 0): "O"}


# ================================================================================================
# Part D. A finite safe prefix does not decide the tail: "silence is not Z" (Prop 5 of the .md).
# ================================================================================================


@theorem
def a_finite_safe_prefix_does_not_decide_the_tail():
    """For every horizon N there are two continuations, agreeing on the first N steps, one that
    stays safe for ever and one that is unsafe later. So no finite event search decides NB(d,S1);
    a returned hit or launch is a witness, but a failed search is not a certificate of the tail."""
    horizons = (1, 2, 3, 5, 8)
    safe_forever = tuple([1] * N + [1] for N in horizons)
    hit_later = tuple([1] * N + [0] for N in horizons)
    return all(
        safe_forever[i][:N] == hit_later[i][:N] and safe_forever[i] != hit_later[i]
        for i, N in enumerate(horizons)
    )


# ================================================================================================
# Part E. The section S1 is fixed a priori: a larger section still confines (Prop 1 of the .md).
# ================================================================================================


@theorem
def a_larger_section_still_confines():
    """If R <= S1 for all t >= t0 and S1 <= S1', then R <= S1' for all t >= t0. So the section
    can be fixed once, from the start's invariants, before the tail is examined."""
    R = unknown("R", "m", above=0)
    S1 = unknown("S1", "m", above=0)
    S1p = unknown("S1p", "m", above=0)
    with given(R <= S1, S1 <= S1p):
        return show(R <= S1p)


@theorem
def the_confining_set_arithmetic():
    """The tail lies in X0 = {gaps >= d, diameter < S1 + a} with a > P/e: on it the kinetic energy
    T = U - e <= P/d - e and the speeds are bounded, so X0 is compact in the centre frame once the
    closure with gaps >= d is taken. Exact sample: P = 1, d = 1/10, e = 1/2 gives T <= 19/2."""
    P = exact("1")
    d = exact("1/10")
    e = exact("1/2")
    return (P / d - e == exact("19/2")) and (P / d - e > 0)


# ================================================================================================
# Part F. The pivot set-algebra: under Cert = R cap H, (Cert = R) iff (R subset H).
# ================================================================================================


@theorem
def the_pivot_equivalence_holds_on_every_finite_model():
    """Over every pair (R, H) and every Cert with Cert subset R, Cert subset H and R cap H subset
    Cert (i.e. Cert = R cap H), one has (Cert = R) iff (R subset H). This is the T2/T3 pivot of
    b4-s2-tail-b4-algebraic-statement-p-pivot, re-checked here on the 16 subsets of a 4-set."""
    universe = range(4)
    subsets = [frozenset(i for i in universe if (mask >> i) & 1) for mask in range(16)]
    return all(
        ((cert == R) == (R <= H))
        for R in subsets
        for H in subsets
        for cert in subsets
        if (cert <= R) and (cert <= H) and (R & H <= cert)
    )


# ================================================================================================
# Part G. The frozen-M2 routing: escaping starts to R/P, non-escaping fixed pairs to M1.
# ================================================================================================


@theorem
def the_frozen_routing_cells_are_exhaustive_and_exclusive():
    """In the frozen gate (d > G0, 2 W d <= m_i m_j) split orbits by esc = 1 (a final departure of
    k) and nfd = 1-esc (no final departure). The two cells are exhaustive and exclusive, and route
    esc -> {R, P} (F2 for positive speed, P for zero speed), nfd -> M1 for the fixed pair."""
    def route(esc):
        return "R_or_P" if esc == 1 else "M1"

    cells = [esc for esc in (0, 1)]
    return all(
        (esc + (1 - esc) == 1)
        and (esc * (1 - esc) == 0)
        and route(esc) in ("R_or_P", "M1")
        for esc in cells
    )


# ================================================================================================
# Part H. Named open steps (each is a sorry in the .md too).
# ================================================================================================


@theorem
def the_far_body_pull_is_concave_beyond_the_section():
    """J-FP: beyond S1, R is C^2 with R'' <= -K/(2 R^2) < 0 (fact_what_is_left, read)."""
    return sorry("the far-body pull R'' < 0 beyond S1 (md join J-FP)")


@theorem
def the_collision_free_orbit_is_analytic():
    """J-AN: NOHIT(d>0) keeps the orbit off collisions, so R is real-analytic in t (md join J-AN)."""
    return sorry("real analyticity of the three-body flow off collisions (md join J-AN)")


@theorem
def the_finite_engine_certifies_hit_or_launch():
    """J-ENG: validated exact-rational enclosures (a7) certify, on a finite horizon, a gap < d or
    the first outward crossing R = S (md join J-ENG)."""
    return sorry("the validated enclosure engine and crossing detection (md join J-ENG)")


@theorem
def the_window_floor_gives_launch_admission():
    """J-B3: B3 Theorem F, a launch that keeps the gap floor on one bounded window is admitted."""
    return sorry("B3 Theorem F launch admission, joins J1-J9 (md join J-B3)")


@theorem
def the_turn_dichotomy_and_pinch_hold():
    """J-B45: B4/B5 give sup R_n < inf iff a common turn margin exists, with the pinch
    104 B_min/441 <= u_n R_n <= B_max (read; md join J-B45)."""
    return sorry("B4/B5 the turn dichotomy and the pinch (md join J-B45)")


@theorem
def the_frozen_case_two_gate_and_bootstrap():
    """J-M2: the note-107 gate plus the Case-II bootstrap of m2-frozen-reduces-to-M1 (read)."""
    return sorry("the note-107 gate and the Case-II bootstrap (md join J-M2)")


@theorem
def the_class_K_pivot_needs_C3_star():
    """J-C4: C4 Theorems 1-2 and the pivot rest on C3* (open; md join J-C4)."""
    return sorry("C3* and the class-K pivot, C4 Theorems 1-2 (md join J-C4)")


@theorem
def the_compact_tail_floor_is_the_open_core():
    """The single open input: NB(d,S1) / Q_II / Statement P for rational non-homographic starts.
    Every other open item of S2, M0, M2 reduces to it; it is not proved here (md section 8)."""
    return sorry("NB(d,S1) / Q_II / Statement P on rational non-homographic starts (md section 8)")


@theorem
def the_spin_floor_for_all_time_is_open():
    """T: a spin floor |ell_P(t)| >= sigma_0 > 0 for all time on the compact tail is open."""
    return sorry("spin_floor_for_all_time (md section 8)")
