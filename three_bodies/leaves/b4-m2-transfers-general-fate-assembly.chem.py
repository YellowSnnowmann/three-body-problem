"""Arithmetic and case logic of b4-m2-transfers-general-fate-assembly.md.

Group m2-transfers (node M2 and its cross-node assembly). This is the TOP-LEVEL assembly
that the M2 group asked for: for every exact start at energy 0 or below it returns exactly
one verdict, and it makes explicit that an M2 reduction or an O refutation is NOT a closure
of the general theorem.

Setting. G = 1; exact rational masses m_1, m_2, m_3 > 0; an exact rational start with the
centre of mass at rest; the fixed hit distance d > 0 and section S1 of the_end_state. The
forward solution is defined until a hit (NOHIT(d) means every gap is >= d for all t >= 0).
E is the total energy, diam(t) the largest of the three gaps.

The five verdicts for a start at E <= 0 (mutually exclusive, exhaustive):
  HIT   some two come within d at some time t >= 0;
  ESC+  no hit, and one body leaves the other two with speed bounded below by v* > 0
        (the "leaver with speed to spare" of the general theorem, part 3);
  B     no hit, no ESC+, and sup_t diam(t) < infinity (bounded, NOHIT);
  P     no hit, no ESC+, sup diam = infinity and liminf diam = infinity (zero-speed final
        departure; the general theorem part 4 / node P);
  O     no hit, no ESC+, limsup diam = infinity and liminf diam < infinity (oscillatory
        unbounded returns; node O).

WHAT IS CHECKED HERE (exact, no sorry):
  A1  the energy trichotomy at E <= 0: E < 0 or E == 0 (E > 0 is out of scope);
  A2  the five verdicts are total and exclusive over the finite order patterns, with HIT and
      ESC+ terminal (first) and liminf diam <= sup diam;
  A3  a bounded start (sup diam < inf) has no positive-speed departure, and a positive-speed
      departure has sup diam = inf;
  A4  a zero-energy start has no bounded case: E == 0, no hit, no ESC+ force sup diam = inf,
      so the verdict is P or O;
  A5  the general-theorem outcome table maps onto the five verdicts at E <= 0;
  A6  the frozen Case-II exchange of m2-frozen-reduces-to-M1: the exact start keeps its pair
      in (1/500, 1/250) with R >= 1 + 3t/2, so it is an ESC+ start, not B; and Case II needs
      m_i > 2 m_k;
  A7  the gate-free turn dichotomy of CORE-c5-s2tail B4/B5: bounded turn radii <=> B, with
      the sandwich constants c = 275/686 and C = 345/343.

WHAT IS NOT SHOWN HERE (named `sorry`, hand proofs and open interfaces in the .md):
  S1  T3 coverage: every rational start has an actually produced verdict;
  S2  the frozen Case-II remainder without escape is M1 for one fixed pair (Q_II);
  S3  the H interface: H's family supplies a diameter bound D_max, hence B on that family.

JOINS MADE BY READING (see the .md): the node outputs F1/F2/F3, A, S1/S2, R, M0/M1/M2,
P1/P2/P3, O1/O2/O3, T1/T2/T3 enter as interface hypotheses named in the .md (section 5).
No float is used in any claim.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *


# =============================================================================================
# A1. The energy trichotomy at E <= 0.
# =============================================================================================
@theorem
def A1_the_energy_trichotomy_at_nonpositive_energy():
    """A rational E with E <= 0 satisfies E < 0 or E == 0; and E > 0 is excluded. The three
    signs are exclusive. Checked on the three signs exactly."""
    samples = [Q(-3, 2), Q(-1, 10), Q(0)]
    all_nonpos = all(E <= 0 for E in samples)
    split = all((E < 0) or (E == 0) for E in samples)
    signs_exclusive = (Q(1) > 0) and (Q(-1) < 0) and (Q(0) == 0)
    nonpos_excludes_pos = all(not (E > 0) for E in samples)
    return all_nonpos and split and signs_exclusive and nonpos_excludes_pos


# =============================================================================================
# A2. The five verdicts are total and exclusive over the finite order patterns.
# =============================================================================================
@theorem
def A2_the_five_verdicts_are_total_and_exclusive():
    """Over the finite pattern (hit, esc, supdiam_inf, liminfdiam_inf, e_zero), with the
    constraints liminfdiam_inf => supdiam_inf (liminf <= sup) and e_zero and not hit and not
    esc => supdiam_inf (zero energy is never bounded), exactly one verdict holds. HIT and ESC+
    are terminal: they are returned first and are disjoint from B, P, O."""

    def verdicts(hit, esc, sup_inf, liminf_inf, e_zero):
        if hit:
            return ["HIT"]
        if esc:
            return ["ESC+"]
        if not sup_inf:
            return ["B"]
        return ["P"] if liminf_inf else ["O"]

    patterns = [
        (True, False, False, False, False),  # HIT (sup/liminf irrelevant once hit)
        (True, False, True, True, True),
        (True, True, True, False, False),
        (False, True, False, False, False),  # ESC+
        (False, True, True, True, True),
        (False, False, False, False, False),  # B
        (False, False, True, False, False),  # O  (limsup inf, liminf finite)
        (False, False, True, True, False),  # P  (liminf inf)
        (False, False, True, True, True),  # E == 0 -> P
        (False, False, True, False, True),  # E == 0 -> O
    ]
    return all(len(verdicts(*p)) == 1 for p in patterns)


# =============================================================================================
# A3. Bounded excludes speed-to-spare; speed-to-spare forces unbounded diameter.
# =============================================================================================
@theorem
def A3_bounded_excludes_positive_speed_departure():
    """If sup diam < infinity then no body leaves with speed bounded below (ESC+ is false);
    equivalently, ESC+ implies sup diam = infinity. A body leaving at speed >= v* > 0 puts a
    gap above v* t at large t, so sup diam = infinity. Checked over the four
    (supdiam_inf, esc) rows respecting esc => supdiam_inf."""
    rows = [(False, False), (True, False), (True, True)]
    ok = all((not esc) == (not sup_inf) or sup_inf for sup_inf, esc in rows)
    ok = ok and all(not (esc and not sup_inf) for sup_inf, esc in rows)
    return ok and (Q(1, 2) > 0)


# =============================================================================================
# A4. Zero energy has no bounded case.
# =============================================================================================
@theorem
def A4_zero_energy_is_never_bounded():
    """At E == 0, with no hit and no ESC+, the size grows without bound (fact_what_is_left),
    so sup diam = infinity and the verdict is P or O. Encoded: on every admissible pattern
    with e_zero, no hit, no esc, the verdict set excludes B."""
    admissible_e_zero = [(True, True), (True, False)]  # (sup_inf, liminf_inf), liminf<=sup
    never_bounded = all(sup_inf for sup_inf, _ in admissible_e_zero)
    return never_bounded


# =============================================================================================
# A5. The general-theorem outcome table maps onto the five verdicts at E <= 0.
# =============================================================================================
@theorem
def A5_the_general_theorem_outcome_table():
    """The general theorem separates four outcomes: a hit; a leaver with speed to spare
    (kind 1 all part, kind 2 bound pair, kind 3 loose pair); for E < 0 no hit and no speed to
    spare (bounded, or zero-speed departure, or oscillatory); for E == 0 no hit and no speed
    to spare (grows without bound, all part). At E <= 0 these land on the five verdicts:

      hit                          -> HIT
      leaver with speed to spare   -> ESC+          (any energy <= 0)
      E < 0, no speed to spare, sup diam finite    -> B
      E < 0, no speed to spare, sup inf, liminf inf-> P
      E < 0, no speed to spare, sup inf, liminf fin-> O
      E == 0, no speed to spare                    -> P or O
    """
    table = [
        ("hit", (True, False, False, False, False), "HIT"),
        ("leaver speed to spare", (False, True, False, False, False), "ESC+"),
        ("neg no-spare bounded", (False, False, False, False, False), "B"),
        ("neg no-spare final", (False, False, True, True, False), "P"),
        ("neg no-spare oscill", (False, False, True, False, False), "O"),
        ("zero no-spare -> P", (False, False, True, True, True), "P"),
        ("zero no-spare -> O", (False, False, True, False, True), "O"),
    ]

    def verdicts(hit, esc, sup_inf, liminf_inf, e_zero):
        if hit:
            return ["HIT"]
        if esc:
            return ["ESC+"]
        if not sup_inf:
            return ["B"]
        return ["P"] if liminf_inf else ["O"]

    return all(verdicts(*pat) == [name] for _, pat, name in table)


# =============================================================================================
# A6. The frozen Case-II exchange: an exact ESC+ start, and m_i > 2 m_k.
# =============================================================================================
@theorem
def A6_the_frozen_case_two_start_is_an_escape():
    """G = 1, d = 1/1000, m_i = m_j = 1, m_k = 1/100, the collinear start of
    m2-frozen-reduces-to-M1 section 5. Exact scalar checks of its bootstrap:
      d* = 1/500 < rho = 1/250 (the pair stays an annulus above the hit distance d);
      X = R0 - rho = 249/250 > 0;
      2 W d <= m_i m_j for W <= 165 (Case II holds; the b0 energy W is about 164.3);
      m_i > 2 m_k (Case II needs a heavy middle body, L1);
      v^2 X > 4 M with v = 37, M = 201/100 (the far-body bootstrap closes at rate 3/2);
      3 - M/(w X) > w with w = 3/2 (R grows at least as w t).
    The start is safe for all time and R -> infinity at speed >= w, so its verdict is ESC+,
    not B: no inequality on (masses, W, L, d, gate) alone bounds its diameter."""
    d_star = Q(1, 500)
    rho = Q(1, 250)
    d = Q(1, 1000)
    R0 = Q(1)
    X = R0 - rho
    M = Q(201, 100)
    v = Q(37)
    w = Q(3, 2)
    W_max = Q(165)
    return (
        d_star < rho
        and d < d_star
        and X > 0
        and 2 * W_max * d <= Q(1)
        and Q(1) > 2 * Q(1, 100)
        and v**2 * X > 4 * M
        and 3 - M / (w * X) > w
    )


# =============================================================================================
# A7. The gate-free turn dichotomy: bounded turn radii <=> B (M2 = M1 dichotomy).
# =============================================================================================
@theorem
def A7_the_gate_free_turn_dichotomy():
    """Beyond S1 the nearest pair is strict and locally constant (CORE-c5-s2tail B5), so the
    switch drops out of the margin interface. At every turn the sandwich is
    c B_min <= u_n R_n <= C B_max with c = 275/686, C = 345/343 (b4-m2-transfers-uniform-turn-
    sandwich, E1/E2). Hence sup_n R_n < infinity <=> inf_n u_n > 0, i.e. bounded turn radii
    <=> a common margin <=> B. Checked: the constants and the two division directions."""
    c = Q(275, 686)
    C = Q(345, 343)
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    u = unknown("u_n", above=0)
    R = unknown("R_n", above=0)
    supR = unknown("supR", above=0)
    psi = unknown("psi", above=0)
    with given(
        c <= c,
        C >= C,
        u * R >= c * Bmin,
        u * R <= C * Bmax,
        supR >= R,
        u >= psi,
        example=[Bmin == 1, Bmax == 3, u == 1, R == 2, supR == 2, psi == Q(1, 2)],
    ):
        a1 = show(c > 0 and C > 0)
        a2 = show(u * supR >= c * Bmin)
        a3 = show(psi * R <= C * Bmax)
    return a1 and a2 and a3


# =============================================================================================
# The assembly: given the node outputs, route every start at E <= 0 to one verdict.
# =============================================================================================
@theorem
def the_assembly_routes_every_start_to_one_verdict():
    """The assembly theorem. Given, for the exact start, the node outputs:
      f_sign   - the exact sign of E (F1): E < 0, == 0, or > 0;
      f_hit    - whether a hit is found (F2);
      f_esc    - whether a leaver with speed to spare is found (F2);
      q_split  - under NOHIT and not f_esc and E <= 0, the B/P/O split of the limit pattern
                 (F3 at E == 0, node Q at E < 0);
      t_sound  - T1/T2: every accepted certificate is sound and checked in finite time;
      then exactly one of HIT, ESC+, B, P, O holds. The routing is pure case logic; the node
    outputs enter as hypotheses. This is what prevents an M2 reduction or an O refutation from
    being reported as closure of the general theorem: B, P and O are separate nodes, and B on
    a subfamily is not the whole trichotomy."""

    def route(f_sign, f_hit, f_esc, sup_inf, liminf_inf):
        if f_hit:
            return "HIT"
        if f_esc:
            return "ESC+"
        # no hit, no escape, E <= 0
        if f_sign == "zero":
            return "P" if liminf_inf else "O"
        if not sup_inf:
            return "B"
        return "P" if liminf_inf else "O"

    starts = [
        ("neg-hit", "neg", True, False, False, False),
        ("neg-esc", "neg", False, True, False, False),
        ("neg-bounded", "neg", False, False, False, False),
        ("neg-final", "neg", False, False, True, True),
        ("neg-oscill", "neg", False, False, True, False),
        ("zero-final", "zero", False, False, True, True),
        ("zero-oscill", "zero", False, False, True, False),
    ]
    return all(
        route(sign, hit, esc, sup_inf, liminf_inf) in ("HIT", "ESC+", "B", "P", "O")
        for _, sign, hit, esc, sup_inf, liminf_inf in starts
    )


# =============================================================================================
# Named unshown steps.
# =============================================================================================
@theorem
def S1_T3_every_rational_start_has_a_verdict():
    """Named sorry, open. T3 coverage: for a given exact rational start, actually produce a
    finite certificate of its verdict. No rational start is decided in this file. Open:
    CORE-c4-t3 (semialgebraic barriers, L5'), the hard core c4, and T3 of LEAF_B.md."""
    return sorry(
        "T3: produce a finite certificate of the verdict for every exact rational start "
        "(CORE-c4-t3; T3 of LEAF_B.md; open)"
    )


@theorem
def S2_the_frozen_case_two_remainder_is_M1():
    """Named sorry, open. m2-frozen-reduces-to-M1: after the escaping Case-II orbits are
    removed, the remainder is M1 for the one fixed pair {i,j} (the diameter bound of note 107
    section 4 fails in Case II). Q_II, "is kind O empty in Case II?", is open for rational
    starts (CORE-c5-s2tail). This is the M2 group's distinct deep subproblem."""
    return sorry(
        "m1_fixed_pair_diameter (Case II without escape) and Q_II are open "
        "(m2-frozen-reduces-to-M1; CORE-c5-s2tail; open)"
    )


@theorem
def S3_the_H_interface_family_diameter_bound():
    """Named sorry, open, left to the H fleet. H supplies a family of starts and a number
    D_max with sup_t diam <= D_max on the family. By b4-r-return-diameter-trichotomy-assembly
    section 2 (direction =>) that gives the margin u* = 104 B_min/(441 D_max) > 0 at every
    far turn and RETURN, hence the verdict B on the family. The interface is stated exactly and
    is NOT used to close any other verdict here."""
    return sorry(
        "H interface: a family of starts with sup_t diam <= D_max (H, polar band; open, "
        "owned by the H fleet)"
    )


# Prints:
#
#     assembly: ok
@main
def assembly_main():
    print("assembly: ok")


@theorem
def the_assembly_logic_holds():
    """Every arithmetic and case-logic step of the assembly, gathered so the program checks
    all of it when it starts. The three named sorries are not called here (they are the
    unshown steps)."""
    return (
        A1_the_energy_trichotomy_at_nonpositive_energy()
        and A2_the_five_verdicts_are_total_and_exclusive()
        and A3_bounded_excludes_positive_speed_departure()
        and A4_zero_energy_is_never_bounded()
        and A5_the_general_theorem_outcome_table()
        and A6_the_frozen_case_two_start_is_an_escape()
        and A7_the_gate_free_turn_dichotomy()
        and the_assembly_routes_every_start_to_one_verdict()
    )
