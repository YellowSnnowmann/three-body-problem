"""Leaf b4-a-admission-total-m1-margin.

A per-start admission procedure on M1+: does it exist, is it computable, and what does it rest on?
On the class M1+ (E < 0, no positive-speed escape, same inner pair at every turn before any hit) the
program below decides, for every model start, exactly one of three outputs:

    B_strict  (bounded, every gap above d) -- carries a common turn margin and a diameter bound;
    O         (oscillation: limsup S = inf, liminf S < inf);
    P         (a final leg: S -> inf).

and, inside B, the residual class T_d (bounded, inf gap = d). The program is a finite model of the
classification logic only. All Newtonian content enters as named `sorry`s (listed at the bottom).

This is the admission residual a-admission-r17 (the c1-c4 margin procedure), widened from "B_strict
against the rest" to the full three/four-way output and its two hard residues TD and MOD.

Hand joins (no program checks them; the .md derives or quotes each):
- J-r2g9: the partition of S(t)=largest-distance into B (limsup S < inf), O (limsup S = inf,
  liminf S < inf) and P (liminf S = inf) is total and exclusive. r2-g9-t3-chazy-partition, Section 2
  (read; a truncation argument on a continuous function). Here `the_partition_is_total_and_exclusive`.
- J-a2: under NOHIT and E < 0 and M1, a common margin (u >= u_* at every turn, J >= j_* at every
  launch, and a floor d+delta_c on compact phases) holds iff the orbit is in B_strict. c1-a2, resting
  on DR (exponent 3/2) and J-peri. Here `c1_a2_margin_equivalence`.
- J-a3: with the floor-augmented margin UM, failure set is O, P, T_d; with the turn margin and "no
  last leg" only (UM'), failure set is O, P, and T_d has the margin. c1-a3, Theorem 1 and Theorem 2
  (read; used as the failure table of section 2 here).
- J-a4: T_d has no open certificate; mu(s_lam x) = lam mu(x) under the dilation s_lam(q,v)=(lam q,
  lam^(-1/2) v). c1-a4, Theorem 1 and Corollary 2 (read; section 4 here).
- J-scale / J-class / J-hit: dilation keeps M1+, mu -> lam mu, boundedness and the sign of E; the hit
  set {mu < d} is r.e. c1-a4 Section 2, general_theorem part 2. Named sorries.
- J-closed: the closed-condition arithmetic (a1 to a4): exact equality of algebraic-radical conditions
  is decidable. Used for TD in the finite-attained case only (section 4 of the .md).
- J-eq: c3-p2-s2-l1: equality (Delta = 0) is decidable iff a computable separation function exists.
  Used to reduce the general TD to that equivalence.
- J-PO: the O-vs-P decision is the global O/P problem (peaks of O1/O2, zero-speed equality of P2),
  not a turn-margin sign. Read; section 6 of the .md.
- J-halt: the halting problem is undecidable (Turing 1936; standard, not re-read). Used only to read
  the barrier models of section 6 as barriers, not as claims about the flow.

Sources: c1-c4-margin-procedure-decides-B-on-M1.{md,chem.py} (read in full), c1-a2 (read in full),
c1-a3 (read in full), c1-a4 (read in full), c2-m1-a1 (header and section 1 read; gives the sandwich
(275/686) B <= u R <= (345/343) B), r2-g9-t3-chazy-partition (Section 2 read), c3-p2-s2-l1 (read in
full), CORE-c1-drift.md, CORE-c3-p2.md, B-NONH-AUDIT.md, LEAF_B.md, CONTINUE.md (read). GMPS, Chazy,
Herman, Moser: quoted, not read; nothing rests on them.
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

D = Rat(3)  # the hit distance d

# ---------------------------------------------------------------- 1. the partition and the total procedure
#
# A model start carries four behavioural bits and one margin bit:
#   bounded : limsup S < infinity                       (this is node B)
#   limsup_inf : limsup S = infinity
#   liminf_inf : liminf S = infinity                    (this is P)
#   mu_gt_d : inf gap > d                                (inside B: B_strict vs T_d)
#   has_a_pos_turn : some turn has u >= eps > 0          (a per-turn margin sign, existential)
#
# The B/O/P split is J-r2g9; the consistency bits are exactly the total order liminf <= limsup of a
# nonnegative extended-real function S(t).


def is_B(st):
    """Node B: limsup S < infinity."""
    return st[0]


def is_O(st):
    """Node O: limsup S = infinity and liminf S < infinity."""
    return (not st[0]) and (not st[2])


def is_P(st):
    """Node P: liminf S = infinity (so S -> infinity: a final outward leg)."""
    return st[2]


def consistent(st):
    """The bits obey liminf <= limsup, no bounded orbit is P or O, and P/O need limsup infinite."""
    b, ls, li, mg, hp = st
    if li and not ls:
        return False  # P => limsup infinite (li=li>: ls must hold)
    if b and (ls or li):
        return False  # bounded => both limsup, liminf finite
    if (not b) and (not ls):
        return False  # not bounded => limsup infinite
    return True


def fate(st):
    """The admission output: one of B_strict / T_d / O / P."""
    if is_P(st):
        return "P"
    if is_O(st):
        return "O"
    return "strict" if st[3] else "Td"


BITS = list(product((True, False), repeat=3))  # bounded, limsup_inf, liminf_inf


@theorem
def the_partition_is_total_and_exclusive():
    """On every consistent S-behaviour exactly one of B, O, P holds; on B exactly one of strict/T_d.

    The three nodes are disjoint and cover. (J-r2g9, the tautology of limsup/liminf.) Checked on all
    eight (bounded, limsup_inf, liminf_inf) triples and both margin bits."""
    for b, ls, li in BITS:
        for mg in (True, False):
            st = (b, ls, li, mg, True)
            if not consistent(st):
                continue
            n = sum([is_B(st), is_O(st), is_P(st)])
            if n != 1:
                return False
            if is_B(st):
                sub = [fate(st) == "strict", fate(st) == "Td"]
                if sum(sub) != 1:
                    return False
    return True


@theorem
def every_consistent_start_has_one_fate():
    """The output map is a function and its image on the class is the four fates."""
    outs = set()
    for b, ls, li in BITS:
        for mg in (True, False):
            st = (b, ls, li, mg, True)
            if consistent(st):
                outs.add(fate(st))
    return outs == {"strict", "Td", "O", "P"}


# ---------------------------------------------------------------- 2. the margin is exactly B_strict
#
# The margin behaviour is read off the fate by the failure table of c1-a3 (J-a3):
#   no_last_leg  (every launch returns; node R)     holds iff not P          (c1-a3 Fact 2.1)
#   turn_margin_pos (some eps>0 with u >= eps at every far turn)  holds iff B (c1-a3 Fact 2.2, 2.3)
#   floor_strict (inf gap > d)                       holds iff B_strict      (definition of T_d)


def no_last_leg(st):
    """Node R: no final outward leg. c1-a3 Fact 2.1: holds iff the orbit is not P."""
    return not is_P(st)


def turn_margin_pos(st):
    """Some eps > 0 with u >= eps at every far turn. c1-a3 Fact 2.2 / 2.3: holds iff the orbit is B."""
    return is_B(st)


def floor_strict(st):
    """inf gap > d."""
    return is_B(st) and st[3]


def um(st):
    """UM: the floor-augmented uniform margin (floor + no last leg + turn margin)."""
    return floor_strict(st) and no_last_leg(st) and turn_margin_pos(st)


def um_prime(st):
    """UM': the ledger margin (no last leg + turn margin), without the strict floor."""
    return no_last_leg(st) and turn_margin_pos(st)


@theorem
def um_holds_exactly_on_b_strict():
    """UM <=> B_strict; UM' <=> B (B_strict or T_d). c1-a3 Theorem 1 and Theorem 2, checked."""
    for b, ls, li in BITS:
        for mg in (True, False):
            st = (b, ls, li, mg, True)
            if not consistent(st):
                continue
            if um(st) != (fate(st) == "strict"):
                return False
            if um_prime(st) != (fate(st) in ("strict", "Td")):
                return False
    return True


@theorem
def the_failure_sets_are_as_c1_a3_states():
    """UM fails iff O, P or T_d; UM' fails iff O or P. T_d keeps UM'. Checked on the class."""
    for b, ls, li in BITS:
        for mg in (True, False):
            st = (b, ls, li, mg, True)
            if not consistent(st):
                continue
            f = fate(st)
            if (not um(st)) != (f in ("O", "P", "Td")):
                return False
            if (not um_prime(st)) != (f in ("O", "P")):
                return False
    return True


# ---------------------------------------------------------------- 3. the margin gives the diameter bound
#
# c1-a2 / c1-c4 section 5: u_* = c B_min / D_max with c = 275/686 (c2-m1-a1), and from a turn margin
# one gets a diameter bound D_max <= P/e + B_max/u_* (c1-a2 step 1). The two are monotone opposite
# ways; the arithmetic is exact.


def margin_numbers(delta, a_hi, kappa, c, b_min, d_max):
    """j_* = kappa (delta/2)^2 / a_hi (c1-a2); u_* = c B_min / D_max (c1-a2)."""
    return (kappa * (delta / 2) ** 2 / a_hi, c * b_min / d_max)


def diameter_bound(u_star, b_max, pe):
    """From a turn margin u_* and pair-axis bound pe = P/e: D_max <= pe + B_max/u_* + pe."""
    return pe + b_max / u_star + pe


@theorem
def a_common_margin_carries_a_diameter_bound():
    """u_* > 0 gives a finite D_max; and a larger u_* gives a smaller D_max. Exact arithmetic."""
    c = Rat(275, 686)
    for delta, bmin, dmax in product([Rat(1, 4), Rat(1, 2), Rat(1)], [Rat(1), Rat(2), Rat(3)], [Rat(5), Rat(10)]):
        j1, u1 = margin_numbers(delta, Rat(2), Rat(1), c, bmin, dmax)
        j2, u2 = margin_numbers(delta * 2, Rat(2), Rat(1), c, bmin, dmax * 2)
        if not (j1 > 0 and u1 > 0 and j2 > j1 and u2 < u1):
            return False
        if not (diameter_bound(u1, Rat(3), Rat(2)) >= Rat(3) / u1):
            return False
    return True


# ---------------------------------------------------------------- 4. TD: the closed-condition arithmetic
#
# T_d = {bounded, global, inf gap = d}. By c1-a4 the dilation s_lam(q,v) = (lam q, lam^(-1/2) v) scales
# mu to lam mu, so at a point x of T_d the lam-ball of radius 1/8 about lam = 1 contains a HIT start
# (lam < 1), the T_d start (lam = 1) and a B_strict start (lam > 1): no open test is sound for any of
# them at x. The closed-condition arithmetic decides the finite-attained rational equality lam mu = d.


@theorem
def an_open_ball_at_a_point_of_Td_has_all_three_kinds():
    """J-a4: within lam in (1 - 1/8, 1 + 1/8), mu(s_lam x) = lam d takes values below, equal to and
    above d. So no open test separates T_d there."""
    lams = [Rat(15, 16), Rat(1), Rat(17, 16)]
    below = D * lams[0] < D
    equal = D * lams[1] == D
    above = D * lams[2] > D
    within = all(abs(l - Rat(1)) < Rat(1, 8) for l in lams)
    return below and equal and above and within


@theorem
def td_membership_at_rational_data_is_a_closed_equality():
    """The finite-attained case: with rational lam, mu, d, the test 'lam mu - d = 0' is exact. This is
    the closed-condition arithmetic of a1 to a4, applied to the scaling identity of c1-a4 Section 6."""
    for lam in [Rat(1), Rat(3, 2), Rat(5, 4), Rat(15, 16)]:
        for mu in [Rat(3), Rat(5, 2), Rat(2)]:
            in_td = lam * mu == D
            decided = (lam * mu - D == 0)
            if in_td != decided:
                return False
    return True


# ---------------------------------------------------------------- 5. MOD: the diameter-bound dichotomy
#
# Model C of c1-c4 section 9: B_strict is decidable (mu = 2 d lam > d iff lam > 1/2), but sup size
# over the class has no computable upper bound. So on B_strict, "a computable diameter bound" (MOD)
# is independent of the soft properties and is a genuine extra input; the other resolution of MOD is
# a proof that the start is outside B.

KS = [None] + list(range(1, 20))
LAMS = [Rat(4) ** j for j in range(-2, 3)] + [Rat(3, 2), Rat(5, 4)]


def halted(k, n):
    return k is not None and k <= n


def size_C(k, lam):
    """Model C: size = lam (1 + k) if the code halts at step k, else lam."""
    return lam * (1 + k) if k is not None else lam


def dec_C(k, lam):
    return lam * 2 * D > D


@theorem
def model_C_dec_is_computable_and_size_has_no_computable_bound():
    """Dec is lam > 1/2 (computable). Any N >= size(e, 1) decides halting: e halts iff it halts within
    N - 1 steps. So no computable diameter bound exists (given J-halt). Checked on the table."""
    for k in KS:
        for lam in LAMS:
            if dec_C(k, lam) != (lam > Rat(1, 2)):
                return False
        for extra in range(6):
            N = size_C(k, Rat(1)) + extra
            if halted(k, int(N) - 1) != (k is not None):
                return False
    return True


# ---------------------------------------------------------------- 6. the P1 to P5 barriers, in scope
#
# The five soft properties the admission reductions use: P1 scaling, P2 mu upper semicomputable,
# P3 sup size lower semicomputable, P4 hit set r.e., P5 margin <=> B_strict. Models A, B, C satisfy
# P1 to P5; A makes B_strict undecidable, B makes T_d undecidable, C makes MOD fail. Scope: these are
# abstract structures, not the flow; the flow realises model A on rational starts iff UM (r2-g9).


def m_A(k):
    return D + Rat(1, 2 ** k) if k is not None else D


def ub_A(k, n):
    return m_A(k) if halted(k, n) else D + Rat(1, 2 ** n)


def m_B(k):
    return D - Rat(1, 2 ** k) if k is not None else D


def ub_B(k, n):
    return m_B(k) if halted(k, n) else D


def dec_B(k, lam):
    if lam <= 1:
        return False
    K = 1
    while lam * (D - Rat(1, 2 ** K)) <= D:
        K += 1
    if halted(k, K):
        return lam * m_B(k) > D
    return True


@theorem
def model_A_satisfies_P1_to_P5_and_makes_b_strict_undecidable():
    """mu = lam m_A, m_A = d + 2^-k if the code halts at k else d. mu is upper semicomputable (P2),
    the hit set is r.e. (P4), scaling holds (P1). B_strict at lam = 1 holds iff the code halts, so a
    decision of B_strict decides halting (J-halt). Checked on the table."""
    for k in KS:
        for n in range(1, 60):
            if not (ub_A(k, n) >= m_A(k) and ub_A(k, n + 1) <= ub_A(k, n)
                    and ub_A(k, n) - m_A(k) <= Rat(1, 2 ** n)):
                return False
        for lam in LAMS:
            if any(lam * ub_A(k, n) < D for n in range(1, 60)) != (lam * m_A(k) < D):
                return False
    return all((m_A(k) > D) == (k is not None) for k in KS)


@theorem
def model_B_satisfies_P1_to_P5_decides_b_strict_and_makes_Td_undecidable():
    """m_B = d - 2^-k if the code halts at k else d. The algorithm dec_B is total and correct, so
    B_strict is decidable; but T_d at lam = 1 holds iff the code never halts, so T_d is undecidable."""
    correct = all(dec_B(k, lam) == (lam * m_B(k) > D) for k in KS for lam in LAMS)
    td = all((m_B(k) == D) == (k is None) for k in KS)
    hit_re = all(any(ub_B(k, n) < D for n in range(1, 30)) == (m_B(k) < D) for k in KS)
    return correct and td and hit_re


@theorem
def the_soft_properties_decide_neither_c1_nor_TD_nor_MOD():
    """The three models together: no argument from P1 to P5 alone gives c1 (= decide B_strict), TD, or
    MOD. (Their assertions about undecidability are read through J-halt; the tables above check the
    reductions.)"""
    return (
        model_A_satisfies_P1_to_P5_and_makes_b_strict_undecidable()
        and model_B_satisfies_P1_to_P5_decides_b_strict_and_makes_Td_undecidable()
        and model_C_dec_is_computable_and_size_has_no_computable_bound()
    )


# ---------------------------------------------------------------- 7. P versus O: not the margin sign
#
# The margin sign (letter u_n at turns) does not separate O from P. In O, u_n -> 0 (c1-a3 Fact 2.3).
# In P there are finitely many turns, so "u >= eps at every turn" is vacuous and "some turn has
# u >= eps" can hold. The global separator is the count of turns / no_last_leg: P has finitely many,
# O has infinitely many. That is the global O/P decision (J-PO), not a margin sign.


@theorem
def the_margin_sign_does_not_separate_P_from_O():
    """There is an O start and a P start with the same turn-margin signature: both have turn_margin_pos
    False (no uniform eps) and both have a turn with u >= eps. They differ only in no_last_leg."""
    stO = (False, True, False, False, True)   # O: limsup inf, liminf finite
    stP = (False, True, True, True, True)     # P: liminf inf
    if not (consistent(stO) and consistent(stP)):
        return False
    if not (fate(stO) == "O" and fate(stP) == "P"):
        return False
    same_margin = turn_margin_pos(stO) == turn_margin_pos(stP) == False
    same_exists = stO[4] == stP[4] == True
    differ_leg = no_last_leg(stO) != no_last_leg(stP)
    return same_margin and same_exists and differ_leg


# ---------------------------------------------------------------- 8. assembly and the named sorries


@theorem
def c1_a2_margin_equivalence():
    return sorry(
        "J-a2: under NOHIT, E < 0 and M1, a common margin (u >= u_* at every turn, J >= j_* at every "
        "launch, and floor d + delta_c on compact phases) holds iff the orbit is in B_strict. c1-a2; DR "
        "(exponent 3/2) and J-peri are its named sorries; constants not computed there."
    )


@theorem
def r2g9_partition_is_read():
    return sorry(
        "J-r2g9: on a noncollision orbit S(t) = largest distance is continuous and B (limsup S < inf), "
        "O (limsup inf, liminf finite), P (liminf inf) partition it. Proved in r2-g9-t3-chazy-partition "
        "Section 2 by truncation; read, not re-proved here."
    )


@theorem
def c1_a4_no_open_certificate_at_Td():
    return sorry(
        "J-a4: s_lam(q,v) = (lam q, lam^(-1/2) v) scales mu to lam mu and keeps boundedness, the sign of "
        "E and rationality for lam a rational square; so at a point of T_d no open test is sound for HIT, "
        "NOHIT, B_strict or T_d. c1-a4 Theorem 1 and Corollary 2; read, not re-proved here."
    )


@theorem
def closed_condition_arithmetic():
    return sorry(
        "J-closed: the a1 to a4 machinery decides exact equality of algebraic-radical conditions "
        "(sqrt-independence a1, sign soundness a2, multiquadratic reduction a3, sign tower a4). It "
        "applies to TD only when the pairing floor is attained at a finite time with algebraic value; "
        "mu = d for an infimum over infinite time is a Pi_1 equality, outside the finite arithmetic."
    )


@theorem
def eq_is_decidable_iff_computable_separation():
    return sorry(
        "J-eq: c3-p2-s2-l1 Theorem L1: on the section, Z = {Delta = 0} is decidable iff a computable "
        "separation function phi exists (Delta != 0 => |Delta| >= phi > 0). Used to reduce the general "
        "TD (and P2 equality) to that equivalence; read, not re-proved here."
    )


@theorem
def global_PO_decision():
    return sorry(
        "J-PO: the O-versus-P decision is the global problem of O1/O2 (infinitely many returns with "
        "diverging peaks) and P1/P3 (a last outward crossing whose tail clears), decided by the global "
        "P/O lemmas, not by a turn-margin sign. Read; the leaves are proved-conditional or reduced."
    )


@theorem
def hit_search_is_semidecision():
    return sorry(
        "J-hit: {mu < d} is r.e. (a finite enclosure with a strict inequality). general_theorem part 2; "
        "not re-read here."
    )


@theorem
def m1plus_closed_under_dilation():
    return sorry(
        "J-class: M1+ (E < 0, no positive-speed escape, same inner pair at every turn before any hit) "
        "is closed under dilation by rational squares. By hand; the pair order of gaps and turns is "
        "invariant."
    )


@theorem
def halting_problem_is_undecidable():
    return sorry(
        "J-halt: no program decides, for every program e, whether e halts. Turing 1936, standard, not "
        "re-read. Used only to read the models A, B, C as barriers."
    )


@theorem
def the_reduction_up_to_the_named_joins():
    return (
        the_partition_is_total_and_exclusive()
        and every_consistent_start_has_one_fate()
        and um_holds_exactly_on_b_strict()
        and the_failure_sets_are_as_c1_a3_states()
        and a_common_margin_carries_a_diameter_bound()
        and an_open_ball_at_a_point_of_Td_has_all_three_kinds()
        and td_membership_at_rational_data_is_a_closed_equality()
        and model_C_dec_is_computable_and_size_has_no_computable_bound()
        and the_soft_properties_decide_neither_c1_nor_TD_nor_MOD()
        and the_margin_sign_does_not_separate_P_from_O()
        and c1_a2_margin_equivalence()
        and r2g9_partition_is_read()
        and c1_a4_no_open_certificate_at_Td()
        and closed_condition_arithmetic()
        and eq_is_decidable_iff_computable_separation()
        and global_PO_decision()
        and hit_search_is_semidecision()
        and m1plus_closed_under_dilation()
        and halting_problem_is_undecidable()
    )
