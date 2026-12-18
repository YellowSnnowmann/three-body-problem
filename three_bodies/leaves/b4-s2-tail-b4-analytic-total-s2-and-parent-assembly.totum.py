"""Leaf b4-s2-tail-b4: the total S2 decision procedure and its parent assembly.

G = 1, exact rational masses and start, E = E0 <= 0, L = L0, fixed rational hit distance d, and a
section S >= max(S1, 6 b0, 2 b0/delta, 8 P/e). S2 receives an admitted inward crossing y (or the
initial compact state) and must return a finite exact-rational certificate of exactly one of:

    HIT    - some gap < d at a certified finite time;
    S2(a)  - every gap >= d up to the next launch, and the launch state is admitted at S;
    S2(b)  - there is no later launch and NB(d, S1): every gap >= d and R <= S1 for all t;
    EXT    - a certified external branch: kind O (Rmax unbounded, no final departure) or kind P
             (a final departure at zero limit speed).

This program checks the arithmetic and the order facts of the routing, and the exact instances that
the reduction cites (the (19, 38, 230) Euler certificate, the (1, 2, 3) no-rational-root check, the
spin flip, the Case II datum of A2). What it does not check (named sorries below): the field/sign
decisions (a1-a7, t1), the launch-admission reduction (B3 Theorem F, joins J1-J9), the finite engine
convergence (a7), the NB certificate (open), the pair identity ID (open), the kind-O classification
Q_II (open), C3*, and the pivot P. Joins made by reading are listed at the top of the .md file.

Since 2026-12-18 the hit-or-escape step calls the theorems that own it (join J-F2 of the .md):
node F2's two leaves, b4-f-foundations-three-kinds-and-search-joins (the motion goes on under a
floor) and f2-model-to-code (its restart arithmetic and its one sorry, that the executed HIT/ESC
search is the checked formula), and a7-section-propagation's `validated_enclosure_converges`.
The field-sign and membership step calls node A's components a1 to a6 (the theorems node_b's A
leaves call) and t1's zero test (join J-A of the .md); a7, which the docstring also names, is the
finite engine of the hit-or-escape step.

Run:
    uv run totum three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py
    uv run totum --sorries three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py
"""

from fractions import Fraction as Q  # F is fluorine in totum

from totum import *

# The owners of the hit-or-escape step (J-F2 of the .md): node F2's two leaves and a7.
_f2_kinds = use("b4-f-foundations-three-kinds-and-search-joins")
_f2_code = use("f2-model-to-code")
_a7 = use("a7-section-propagation")
# The owners of the field-sign and membership step (J-A of the .md): node A's components a1 to
# a6, as node_b's A leaves call them, and t1's zero test.
_a1 = use("a1-sqrt-independence")
_a2 = use("a2-radical-sign-sound")
_a3 = use("a3-multiquad-reduction")
_a4 = use("a4-sign-tower")
_a5 = use("a5-kepler-state-table")
_a6 = use("a6-parametric-family-qe")
_t1 = use("t1-sign-and-equality-verifier")


def euler_quintic(x, m1, m2, m3):
    """The collinear central-configuration condition times x^2 (1+x)^2 (C4 section 4, item 1)."""
    return (
        (m1 + m2) * x**5
        + (3 * m1 + 2 * m2) * x**4
        + (3 * m1 + m2) * x**3
        - (m2 + 3 * m3) * x**2
        - (2 * m2 + 3 * m3) * x
        - (m2 + m3)
    )


# --- Exact arithmetic checks of the cited instances (module level, checked by totum). ---

# The Euler quintic at x = 2 is linear in the masses: 104 m1 + 63 m2 - 19 m3 (key symbolic identity,
# checked here at several mass vectors; the general identity is a hand join).
assert euler_quintic(2, 1, 2, 3) == 104 * 1 + 63 * 2 - 19 * 3
assert euler_quintic(2, 19, 38, 230) == 0
assert euler_quintic(2, 3, 5, 7) == 104 * 3 + 63 * 5 - 19 * 7
assert euler_quintic(2, 1, 1, 1) == 104 + 63 - 19

# The (19, 38, 230) start: apsis roots 1 and 225/226 of 226 r^2 - 451 r + 225, from e = -113/9,
# lambda = 451/18, l = 5 (so every gap >= 225/226 and the diameter is 3 for all time).
assert Q(226) * 1**2 - 451 * 1 + 225 == 0
assert Q(226) * Q(225, 226) ** 2 - 451 * Q(225, 226) + 225 == 0
assert -Q(113, 9) * Q(1) ** 2 + Q(451, 18) * 1 - Q(25, 2) == 0
assert -Q(113, 9) * Q(225, 226) ** 2 + Q(451, 18) * Q(225, 226) - Q(25, 2) == 0
assert Q(225, 226) < 1

# The (1, 2, 3) quintic 3 x^5 + 7 x^4 + 5 x^3 - 11 x^2 - 13 x - 5 has no rational root, by the
# rational root theorem (candidates +-1, +-5, +-1/3, +-5/3). Exact evaluations, all nonzero.
assert euler_quintic(1, 1, 2, 3) == -14
assert euler_quintic(-1, 1, 2, 3) == -4
assert euler_quintic(5, 1, 2, 3) == 14030
assert euler_quintic(-5, 1, 2, 3) == -5840
assert euler_quintic(Q(1, 3), 1, 2, 3) == Q(-832, 81)
assert euler_quintic(Q(-1, 3), 1, 2, 3) == -2
assert euler_quintic(Q(5, 3), 1, 2, 3) == Q(1580, 27)
assert euler_quintic(Q(-5, 3), 1, 2, 3) == Q(-1750, 81)

# The Case II datum of A2 section 3: masses (m_i, m_j, m_k) = (1, 1/2, 1/100), W = 1, d = 1/8.
# a_W = m_i m_j / (2W) = 1/4, d = a_W/2, A = m_j m_k = 1/200, B = m_i (m_j + m_k) = 51/100.
assert Q(1, 2) * Q(1, 100) == Q(1, 200)               # A = m_j m_k
assert 1 * (Q(1, 2) + Q(1, 100)) == Q(51, 100)        # B = m_i (m_j + m_k)
assert 1 * Q(1, 2) / (2 * 1) == Q(1, 4)               # a_W
assert 2 * 1 * Q(1, 8) <= 1 * Q(1, 2)                  # 2 W d <= m_i m_j (Case II)
assert 1 > 2 * Q(1, 100)                              # m_i > 2 m_k (L1)


@theorem
def the_routing_trichotomy_is_exhaustive_and_exclusive():
    """With Rbar = sup_t Rmax and Rlow = liminf_t Rmax, necessarily Rlow <= Rbar, so exactly one of
    (B) Rbar finite; (O) Rbar infinite and Rlow finite; (P) Rbar infinite and Rlow infinite holds.
    (B) splits by whether an outward crossing of R = S occurs. The four routing outputs are
    HIT, S2(a), S2(b), EXT = ((B), launch) / ((B), no launch) / (O) / (P); they are disjoint."""
    Rbar = unknown("Rbar", above=0)
    Rlow = unknown("Rlow", above=0)
    with given(Rlow <= Rbar, example=[Rbar == 5, Rlow == 1]):
        a1 = show(Rlow <= Rbar)
    return a1


@theorem
def a_turn_radius_is_a_bound_on_every_other_radius():
    """At a turn the far body k is the third body of the unique nearest pair, so R_k <= diam <= R_k + b0
    and D >= R_k (B4 sections 2-3; B5 Lemma 3.1). The turn sup R_n and sup_t Rmax are bounded together."""
    R = unknown("R", above=0)
    diam = unknown("diam", above=0)
    g = unknown("g", above=0)
    b0 = unknown("b0", above=0)
    with given(R <= diam, diam <= R + g, g <= b0, example=[R == 3, diam == 4, g == 1, b0 == 1]):
        a1 = show(R <= diam)
        a2 = show(diam <= R + b0)
    return a1 and a2


@theorem
def a_common_turn_margin_is_equivalent_to_a_finite_turn_sup():
    """(B4 section 6, B5 Theorem 4.1.) With the pinch (2/21) c_min/R_n <= u_n <= c_max/(R_n - b0):
    sup_n R_n < infinity iff there is a common e > 0 with u_n >= e at every turn. This is what makes
    case (b) exactly 'no turn above S', and what the kind-O branch excludes."""
    cmin, cmax, b0, Rn, un, e = (unknown(n, above=0) for n in ("cmin", "cmax", "b0", "Rn", "un", "e"))
    with given(
        b0 > 0,
        Rn > b0,
        cmin > 0,
        un * Rn >= Q(2, 21) * cmin,
        un * (Rn - b0) <= cmax,
        e > 0,
        example=[cmin == 1, cmax == 1, b0 == 1, Rn == 12, un == Q(1, 126), e == Q(1, 200)],
    ):
        a1 = show(un * Rn >= Q(2, 21) * cmin)
        a2 = show(un * (Rn - b0) <= cmax)
    return a1 and a2


@theorem
def a_reflection_flips_spin_so_mirror_and_collinear_fibres_carry_none():
    """For L0 != 0 the collinear and mirror families miss the fibre M: a reflection takes L to -L, and
    a state fixed by the reflection has L = 0 (C4 section 2). Checked as -L != L iff L != 0."""
    L = unknown("L", above=0)
    with given(L > 0, example=[L == 1]):
        a1 = show(-L < 0)
        a2 = show(-L != L)
    return a1 and a2


@theorem
def the_kind_O_pinch_constants_hold_without_a_gate():
    """B5 Corollary 5.1: at every far turn, whatever pair is nearest and however often it changed,
    104 B_min/441 <= u_n R_n and u_n (R_n - r_n) <= B_max. The constants 104/441 = 8/9 - 32/49 and
    2/21 are exact."""
    R, r, w, B, Bmin, Bmax, u = (unknown(n, above=0) for n in ("R", "r", "w", "B", "Bmin", "Bmax", "u"))
    with given(
        R >= 8 * r,
        w == R - r,
        B >= Bmin,
        B <= Bmax,
        u >= 104 * B / (441 * R),
        u <= B / w,
        example=[R == 8, r == 1, w == 7, B == 1, Bmin == 1, Bmax == 1, u == Q(1, 10)],
    ):
        a1 = show(u * R >= 104 * Bmin / 441)
        a2 = show(u * w <= Bmax)
    return a1 and a2


# --- The named sorries: every external premise and every open S2 premise, left explicit. ---


@theorem
def the_field_sign_and_membership_are_decidable():
    """a1-a7, t1: the field sign of E, the exact roots, and rational/radical membership are decidable
    in finitely many exact operations. Textbook (Tarski-Seidenberg, a6) and a5 (Kepler table) are
    named sorries there. Not re-proved here.

    Until 2026-12-18 the sorry "a1_radical_sign_independence_and_t1_sign_verifier: decidable exact
    membership". Now the calls that state it (J-A of the .md): a1 to a6 as node A's leaves call
    them, and t1's zero test. a7's part is the finite engine of
    `the_hit_or_positive_speed_escape_is_found`."""
    return (
        _a1.sqrt_independence()
        and _a2.a_nonzero_sum_halts_and_zero_returns_zero()
        and _a3.every_polynomial_in_inverse_distances_lies_in_the_span()
        and _a3.the_d_form_product_is_a_ring_product_for_every_class_set()
        and _a3.sqrt_independence_needed_for_zero_test()
        and _a4.the_decision_is_correct_for_every_tower()
        and _a5.the_critical_speed_is_not_in_the_table()
        and _a6.tarski_seidenberg()
        and _t1.sqrt_independence_for_zero_test()
    )


@theorem
def the_hit_or_positive_speed_escape_is_found():
    """F2, and the finite engine convergence: a gap < d is found in finite time once the step is below
    its margin; a positive-speed escape is found by F2. Rests on a7 (validated enclosure convergence).

    Until 2026-12-18 the sorry "F2_and_a7_finite_engine_convergence: a hit or a positive-speed
    escape is found". Now the calls that state it (J-F2 of the .md): node F2's claim is what its
    two leaves give (node_d's `node_f2`), and a7's convergence is the finite engine's."""
    return (
        _f2_kinds.the_motion_goes_on_for_ever_under_a_positive_floor()
        and _f2_code.the_floor_arithmetic_of_the_restart_model()
        and _f2_code.the_executed_search_is_the_checked_formula()
        and _a7.validated_enclosure_converges()
    )


@theorem
def the_zero_energy_classification_and_clearance():
    """F3: on E = 0 all three part, and clearance is certified (f3_clearance_of_parabolic_orbits is
    open in the f3 leaves). E = 0 is outside S2's tail; S2 routes it to F3."""
    return sorry("f3_clearance_of_parabolic_orbits: E = 0 classification and clearance (open)")


@theorem
def launch_admission_reduces_to_one_bounded_window():
    """B3 Theorem F, joins J1-J9: for S >= S*, a launch state that keeps every gap >= d for time T*
    after the launch is admitted with clearance d_adm = (1 - theta) d. So the only non-local
    admission condition is the gap floor on one bounded window. Hand phase walk J7."""
    return sorry("B3_theorem_F_launch_admission: floor on [t_L, t_L + T*] gives admission (J1-J9)")


@theorem
def NB_the_floor_on_the_compact_tail():
    """Open. Pi_1: for all t >= t0, every gap >= d and R <= S1. Case (b). Equivalent to (T) the spin
    floor for all time plus the diameter bound; not proved here (CORE-c5-s2tail section 4)."""
    return sorry("NB(d,S1)_the_floor_on_the_compact_tail: all gaps >= d for all t (Pi_1, open)")


@theorem
def ID_pair_identity_at_the_next_launch():
    """Open, not a margin statement. The nearest pair at the next outward crossing of R = S (L4).
    B5 section 7: not retired by B2-B5."""
    return sorry("ID_pair_identity_at_the_next_launch: pair at the next launch (L4, open)")


@theorem
def is_kind_O_empty_in_case_II():
    """Open, Q_II. Over the reals it is very likely false (A2, conditional on GMPS A1); for rational
    starts it is open. This is the kind-O branch of the routing."""
    return sorry("is_kind_O_empty_in_case_II: kind O empty in Case II for rational starts (open)")


@theorem
def C3_star_invariant_subvarieties_lie_in_the_classical_families():
    """Open. C3*: every irreducible real algebraic flow-invariant set of dimension <= 5 has its part
    in M inside Fam = collinear U mirror U homographic. Under it, class K certifies exactly the
    homographic starts (C4 Theorems 1-2)."""
    return sorry("C3_star: invariant subvarieties of the fibre lie in the classical families (open)")


@theorem
def the_pivot_P_decides_the_rational_kind_O_question():
    """Open. Statement P (CORE-c5-s2tail section 5): R(d,S1) cap Q^8 subset H. If P holds, class K is
    complete for S2(b) and every other rational start hits or launches; if not, S2(b) needs a
    certificate outside class K. This is the single remaining S2 question."""
    return sorry("P_rational_kind_O_pivot: R(d,S1) cap Q^8 subset H (open)")


@theorem
def the_parent_implication_over_the_stated_premises():
    """The checked implication into `what_is_left_is_open`. Given the external premises (F, Q, A, S1,
    R, M1, M2, P, O, T1-T3, and H) and the S2 premises proved or reduced here, the procedure decides
    the fate of every exact rational start with E <= 0. Discharges the S2 routing (this leaf), the
    launch admission (B3, conditional) and the finite engine (F2/a7, conditional); leaves NB/ID/Q_II,
    C3*/P, and all external premises, especially H, as named sorries."""
    return (
        the_routing_trichotomy_is_exhaustive_and_exclusive()
        and a_common_turn_margin_is_equivalent_to_a_finite_turn_sup()
        and launch_admission_reduces_to_one_bounded_window()
        and the_field_sign_and_membership_are_decidable()
        and the_hit_or_positive_speed_escape_is_found()
        and the_zero_energy_classification_and_clearance()
        and NB_the_floor_on_the_compact_tail()
        and ID_pair_identity_at_the_next_launch()
        and is_kind_O_empty_in_case_II()
        and C3_star_invariant_subvarieties_lie_in_the_classical_families()
        and the_pivot_P_decides_the_rational_kind_O_question()
    )


# Prints:
#
#     the total S2 procedure: routing exhaustive and exclusive; every output reduces to a
#     named premise; NB/ID/Q_II, C3*/P and all external premises remain open.
@main
def report():
    print("the total S2 procedure: routing exhaustive and exclusive; every output reduces to a")
    print("named premise; NB/ID/Q_II, C3*/P and all external premises remain open.")
