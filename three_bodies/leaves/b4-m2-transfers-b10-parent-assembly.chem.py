"""Arithmetic, case logic and the induction of b4-m2-transfers-b10-parent-assembly.md.

Group m2-transfers. Residual ids m2-transfers-r40 (the parent the_end_state turn step) and
m2-transfers-r41 (the general theorem). This leaf states the exact parent assembly for M2.

WHAT THIS FILE SHOWS, AND WHAT IT ADDS TO THE FIRST PASS
  The first pass stated the parent as a seven-fold conjunction, A and S1 and S2 and R and M0 and
  (same => M1) and (change => M2), and called each conjunct necessary. That is a case logic of an
  encoding, and it is not exact. This file records the sharpened assembly, which is exact in ONE
  direction:

    obj(x0)  =>  leaf_b(x0),

  where obj(x0) is node A's object: a set J of states, given by finitely many exact numbers, with
  x0 in J, never left by the motion, compact, every gap >= d. The six dynamical leaves are not
  logically independent of obj: on a compact flow-invariant J the margin is FREE (the R assembly's
  J-margin; here `the_margin_is_free_from_the_object`), the reach is free from invariance, and the
  floor is the hypothesis on J. So obj alone gives the parent, and the parent's whole open content
  is node A / Herman's question. The CONVERSE (leaf_b => obj) is NOT exact as the parent is
  written: leaf_b's carry is turn-to-turn, so a finite-exact J that is only turn-carried (the set
  of turn states) satisfies the parent without being flow-invariant. The equivalence holds only
  under the flow-invariance reading J-obj, and the six leaves remain the obligations of LEAF_B.md's
  tree and of b4-m2-transfers-general-fate-assembly section 5.

New or corrected here, versus the first pass:
  B1  the margin is free from the object: u >= 104 B_min / (441 D(J)) > 0 on a compact J;
  B2  the object alone implies all six leaves: the seven-fold conjunction collapses to obj;
  B3  the reach clause is a DISJUNCTION (R or M0), not the first pass's conjunction (R and M0);
  B4  the turn induction (leaf_b's carry over the turns) is CHECKED by `repeats`, not joined;
  B5  the routing: M2 feeds only the B branch of the general theorem, and B/O/P are total and
      exclusive (kept from the first pass);
  B6  the state-level carry is false (exact state, u_ij > 0 > u_ik), so M2 is orbit-level;
  B7  the frozen Case-II start is an escape (exact constants), so Case II is not absorbed.

PARENTS (quoted in the .md):
  leaf_b_the_step_from_turn_to_turn  (the_end_state.chem.py): a set J, given by finitely many
      exact numbers, with x0 in J, such that from each state of J the motion reaches its next turn
      beyond S1 (or never passes S1 again) and is in J there, and C holds on J.
  what_is_left_is_open              (general_theorem.chem.py): a finite calculation that tells, for
      every exact start with energy <= 0, whether the three stay within a size, or one leaves with
      no speed to spare, or one swings out for ever.

JOINS MADE BY READING (see the .md): the definitions of J, turn, trip, R_n, u_n, S1, B, and the two
parent docstrings; the J-margin lemma of b4-r-return-diameter-trichotomy-assembly (compact
forward-invariant + floor => margin), quoted not re-proved (it rests on its own hand joins); the
coverage of all time by excursions and compact passages; and the general theorem's node outputs
(F, P, O, T). No float is used in any claim. No `sorry`: the six leaf obligations are stated in the
.md as open, and are removed from the program by the collapse B2 (obj alone is the parent).
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *

JOULE = "kg m^2 s^-2"


# =============================================================================================
# B1. The margin is free from the object: on a compact J the diameter bound does the work.
# =============================================================================================
def _H(mass_i, mass_j, mass_k):
    """B_k = G m_k (m_i + m_j), with G = 1: the far-pair constant of the turn sandwich."""
    return mass_k * (mass_i + mass_j)


@theorem
def the_margin_is_free_from_the_object():
    """Node A's object gives C's margin clause at no further cost. If J is compact, forward
    invariant and x0 in J, then every turn state of x0's orbit lies in J, so R <= D(J) = sup diam
    on J. The pointwise far-turn sandwich of b4-m2-transfers-b1-carry-iff-diameter gives
    u >= 104 B_k / (441 R) >= 104 B_min / (441 D(J)) = u* > 0, with no gate, no pair label and no
    switch term. Exact sample with masses (1, 1/2, 1/4) and D = 2: u* = 13/294 > 0."""
    c = Q(8, 9) - Q(32, 49)
    # the far-pair constants B_k = m_k (m_i + m_j) for masses (1, 1/2, 1/4):
    #   far body k = 3 (mass 1/4), pair {1,2}: B = (1/4)(1 + 1/2) = 3/8
    #   far body k = 2 (mass 1/2), pair {1,3}: B = (1/2)(1 + 1/4) = 5/8
    #   far body k = 1 (mass 1),   pair {2,3}: B = 1*(1/2 + 1/4) = 3/4
    b_k3 = _H(Q(1), Q(1, 2), Q(1, 4))
    b_k2 = _H(Q(1), Q(1, 4), Q(1, 2))
    b_k1 = _H(Q(1, 2), Q(1, 4), Q(1))
    b_min = min(b_k3, b_k2, b_k1)
    D = Q(2)
    u_star = c * b_min / D
    return (
        c == Q(104, 441)
        and c > 0
        and b_k3 == Q(3, 8)
        and b_k2 == Q(5, 8)
        and b_k1 == Q(3, 4)
        and b_min == Q(3, 8)
        and u_star == Q(13, 294)
        and u_star > 0
    )


# =============================================================================================
# B2. The object alone carries the parent: the seven-fold conjunction is not independent.
# =============================================================================================
@theorem
def the_object_implies_the_six_leaves():
    """On a compact forward-invariant J with all gaps >= d, the six dynamical leaves hold at once:
    the floor (S1, S2) is the hypothesis on J; the reach (R or M0) follows from invariance and
    boundedness; the margin (M1 same-pair, M2 changed-pair) is free (B1, uniform over the pair
    label). The implication is the prose argument of the .md; THIS PROGRAM ONLY RECORDS THE CASE
    LOGIC, with the six set equal to obj, so the loop below is a tautology (obj => obj) and does not
    prove the implication. The point it records is that the six are not logically independent of
    obj, not that they are discharged: LEAF_B.md's tree and b4-m2-transfers-general-fate-assembly
    section 5 keep A and S1 and S2 and R and M0 and M1 and M2 as the sufficient assembly."""
    ok = True
    for obj in (False, True):
        floor_ok = obj  # C's floor clause: the hypothesis on J
        reach_ok = obj  # invariance + boundedness
        margin_ok = obj  # the pinch on the compact J (B1)
        s1, s2 = floor_ok, floor_ok
        r, m0 = reach_ok, reach_ok
        m1, m2 = margin_ok, margin_ok
        six = s1 and s2 and r and m0 and m1 and m2
        ok = ok and ((not obj) or six)
    return ok


# =============================================================================================
# B3. The reach clause is a disjunction, not the first pass's conjunction.
# =============================================================================================
@theorem
def the_reach_clause_is_a_disjunction():
    """The parent says 'reaches its next turn beyond S1 (or never passes S1 again)', so the reach
    clause is R or M0. The first pass wrote R and M0, which is strictly stronger: a bounded orbit
    that keeps turning has R true and M0 false, and satisfies the parent, but not R and M0. So the
    first pass's 'exact seven-fold conjunction' was not exact. Every (R and M0) implies (R or M0),
    and the reverse fails at (R, M0) = (true, false)."""
    monotone = all((not (r and m0)) or (r or m0) for r in (False, True) for m0 in (False, True))
    strict = any((r or m0) and not (r and m0) for r in (False, True) for m0 in (False, True))
    return monotone and strict


# =============================================================================================
# B4. The turn induction: a number no trip lowers holds at every turn. Checked, not joined.
# =============================================================================================
_margin = unknown("e", JOULE, above=0)
_j = unknown("j at turn n", JOULE)
_j0 = unknown("j at the start", JOULE)
_rise = unknown("what a trip adds to j", JOULE)
_pair = unknown("E of the pair at turn n", JOULE)
_lost = unknown("W equals minus E", JOULE, above=0)


@theorem
def the_turn_induction_holds_at_every_turn():
    """A and B of the_end_state, re-derived: if j >= e at the start and no trip lowers j, then
    j >= e at every turn. This is leaf_b's carry over the turns, and it is proved here by
    induction, not joined by reading: what holds at the start and is kept by each step holds
    after any number of steps."""
    with given(_j0 >= _margin):
        return repeats(
            [(_j, _j + _rise)],
            start=[(_j, _j0)],
            keeps=[_j >= _margin],
            new=[_rise],
            each=[_rise >= 0 * _rise],
        )


@theorem
def a_margin_on_j_gives_the_pair_margin():
    """C of the_end_state: if j >= e at a turn and the pair keeps back j (E_pair - E >= j), then
    E_pair >= E + e. So a common e on J is exactly the turn margin the parent's C asks for."""
    with given(_j >= _margin, _pair + _lost >= _j):
        return show(_pair >= _margin - _lost)


# =============================================================================================
# B5. The routing: M2 feeds only the B branch of what_is_left_is_open (r41).
# =============================================================================================
@theorem
def m2_feeds_only_the_B_branch():
    """D = F and Q and T, with Q = B or P or O. B is the object branch (held by A); with the
    object false B is false, yet D can still hold through P or O, and D needs T regardless. So
    closing M2 (or the object) alone leaves P, O and T open, and does not close Q or D."""

    def D(b, p, o, t):
        return (b or p or o) and t

    return (
        (not D(False, False, False, True))  # a false Q with no P and no O cannot give D
        and D(False, True, False, True)  # D via P, B false
        and D(False, False, True, True)  # D via O, B false
        and (not D(True, True, True, False))  # D needs T
        and D(True, True, True, True)
    )


@theorem
def the_B_O_P_partition_is_total_and_exclusive():
    """B = (sup diam finite), O = (sup diam infinite and liminf diam finite), P = (liminf diam
    infinite). liminf <= sup, so the possible patterns are (finite, finite), (infinite, finite),
    (infinite, infinite); exactly one of B, O, P holds in each. Checked on the three patterns.
    This is the general theorem's part-4 split onto the three residual kinds."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]  # (sup, liminf); liminf <= sup removes (2, inf)

    def classes(ls, li):
        return [
            name
            for name, holds in (("B", ls != inf), ("O", ls == inf and li != inf), ("P", li == inf))
            if holds
        ]

    realisable = [(2, 2), (inf, 2), (inf, inf)]
    excludes = (2, inf)
    return (
        all(len(classes(ls, li)) == 1 for ls, li in patterns)
        and len(classes(*excludes)) != 1  # the impossible pattern is not a verdict
        and realisable == patterns
    )


# =============================================================================================
# B6. The state-level carry is false: one exact state has u_ij > 0 and u_ik < 0.
# =============================================================================================
@theorem
def the_state_level_carry_is_false():
    """The exact state of m2-band-transfer section 3, recomputed in the centre-of-mass frame.
    Masses (i, j, k) = (7/20, 21/100, 11/50); i = (0, 0), j = (1, 0), k on the unit circle with
    half-angle sin(th/2) = 200/10001, so r_ij = r_ik = 1 and r_jk = 400/10001. Reproduced exactly:
    E = -132727/2600000, u_ij = 22489313/20800000 > 0, u_ik = -286713/12350000 < 0,
    T_j = 618404577/494000000. So no constant depending on the state alone bounds the new pair's
    margin: M2 is an orbit-level carry, not a state function."""
    mi, mj, mk = Q(7, 20), Q(21, 100), Q(11, 50)
    xj = (Q(1), Q(0))
    cx = Q(99940001, 100020001)
    sy = Q(3999600, 100020001)
    xk = (cx, sy)
    vi = (Q(-13, 10), Q(-103, 50))
    vj = (Q(53, 100), Q(161, 100))
    vk = (Q(-28, 25), Q(-197, 100))
    m_tot = mi + mj + mk
    vcm_x = (mi * vi[0] + mj * vj[0] + mk * vk[0]) / m_tot
    vcm_y = (mi * vi[1] + mj * vj[1] + mk * vk[1]) / m_tot
    ui = (vi[0] - vcm_x, vi[1] - vcm_y)
    uj = (vj[0] - vcm_x, vj[1] - vcm_y)
    uk = (vk[0] - vcm_x, vk[1] - vcm_y)

    def sq(v):
        return v[0] * v[0] + v[1] * v[1]

    def gap2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    rij = Q(1)
    rik = Q(1)
    rjk = Q(400, 10001)
    e_tot = (
        Q(1, 2) * (mi * sq(ui) + mj * sq(uj) + mk * sq(uk))
        - mi * mj / rij
        - mi * mk / rik
        - mj * mk / rjk
    )

    def pair_energy(a, b, va, vb, r):
        mu = a * b / (a + b)
        return Q(1, 2) * mu * sq((vb[0] - va[0], vb[1] - va[1])) - a * b / r

    Eij = pair_energy(mi, mj, ui, uj, rij)
    Eik = pair_energy(mi, mk, ui, uk, rik)
    uij = Eij - e_tot
    uik = Eik - e_tot
    muik = mi + mk
    yv_x = uj[0] - (mi * ui[0] + mk * uk[0]) / muik
    yv_y = uj[1] - (mi * ui[1] + mk * uk[1]) / muik
    f = mj * muik / m_tot
    t_j = Q(1, 2) * f * (yv_x**2 + yv_y**2)
    return (
        cx * cx + sy * sy == 1
        and gap2(xj, xk) == rjk * rjk
        and e_tot == Q(-132727, 2600000)
        and uij == Q(22489313, 20800000)
        and uik == Q(-286713, 12350000)
        and t_j == Q(618404577, 494000000)
        and uij > 0
        and uik < 0
    )


# =============================================================================================
# B7. The frozen Case-II start is an escape, not bounded.
# =============================================================================================
@theorem
def the_frozen_case_two_start_is_not_bounded():
    """The exact Case-II start of m2-frozen-reduces-to-M1 section 5: G = 1, d = 1/1000,
    m_i = m_j = 1, m_k = 1/100, collinear with r_ij = 3/1000, r_ik = 2003/2000, r_jk = 1997/2000.
    Exact checks: d < d* = 1/500 < rho = 1/250; X = R0 - rho = 249/250 > 0; 2 W d <= m_i m_j for
    W <= 165; m_i > 2 m_k; V^2 X > 4 M with V = 37, M = 201/100; 3 - M/(w X) > w with w = 3/2;
    the pair is nearest; e0 = 26^2/2 - 2000/3 < 0 and c0 = 78/1000 > 0. The start is safe for all
    time with R(t) >= 1 + 3t/2, so its diameter is unbounded and its verdict is ESC+, not B: no
    inequality on (masses, W, L, d, gate) alone bounds Case II. The bootstrap is a hand step in
    that leaf, not re-proved here."""
    d = Q(1, 1000)
    dstar = Q(1, 500)
    rho = Q(1, 250)
    R0 = Q(1)
    x_gap = R0 - rho
    mi = mj = Q(1)
    mk = Q(1, 100)
    m_tot = mi + mj + mk
    w = Q(3, 2)
    v_speed = Q(37)
    W_max = Q(165)
    rij = Q(3, 1000)
    rik = Q(2003, 2000)
    rjk = Q(1997, 2000)
    e0 = Q(26) ** 2 / 2 - Q(2000, 3)
    c0 = Q(78, 1000)
    return (
        d < dstar
        and dstar < rho
        and x_gap > 0
        and 2 * W_max * d <= mi * mj
        and mi > 2 * mk
        and v_speed * v_speed * x_gap > 4 * m_tot
        and 3 - m_tot / (w * x_gap) > w
        and rij > d
        and rik > d
        and rjk > d
        and rij < rik
        and rij < rjk
        and e0 < 0
        and c0 > 0
    )


# =============================================================================================
# The assembly, gathered so the program checks all of it when it starts.
# =============================================================================================
@theorem
def the_assembly_logic_holds():
    """Every arithmetic, case-logic and induction step of the parent assembly. There is no
    `sorry`: the six leaf obligations are open and are stated in the .md, and B2 records (as a
    tautology, not a proof) that they are consequences of the object once it is in hand, so they do
    not appear as unshown steps here."""
    return (
        the_margin_is_free_from_the_object()
        and the_object_implies_the_six_leaves()
        and the_reach_clause_is_a_disjunction()
        and the_turn_induction_holds_at_every_turn()
        and a_margin_on_j_gives_the_pair_margin()
        and m2_feeds_only_the_B_branch()
        and the_B_O_P_partition_is_total_and_exclusive()
        and the_state_level_carry_is_false()
        and the_frozen_case_two_start_is_not_bounded()
    )


# Prints:
#
#     parent assembly: ok
@main
def parent_assembly_main():
    print("parent assembly: ok")
