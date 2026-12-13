"""Leaf b4-a-admission-m1-margin-procedure.

Residual a-admission-r17: what the c1-c4 margin procedure on M1+ decides, and whether
"TD plus a computable diameter bound (MOD)" decide B_strict.

This file supersedes the round-1 version of the same leaf. What round 1 had, kept here:

  * Dec <=> the (a)/(b) margin procedure exists <=> B_strict and its complement are r.e.;
  * the explicit-constant (a) branch exists <=> Dec AND MOD;
  * the posited "Dec <=> MOD" is REFUTED both ways (models A and C);
  * "TD + MOD => Dec on all M1+" was left REDUCED to the O/P (boundedness) separation J-PO.

Round 2 adds two results and keeps the rest:

  (i)  THE FATE DECOMPOSITION. B = B_strict + T_d + (B & HIT): the bounded fates are exactly
       the strict-floor part, the tangency part, and the bounded hits. Hence on the class the
       boundedness decision J-PO transfers the two decisions into each other:
           J-PO & TD  =>  Dec      (build Dec from J-PO, TD, and the margin/hit dovetail),
           J-PO & Dec =>  TD       (under NOHIT, T_d = B minus B_strict).
       In words: modulo boundedness and NOHIT, the decisions of B_strict and of T_d coincide;
       off the no-hit class model B has J-PO and Dec but not TD (bounded hits). The ingredient
       the decision of B_strict needs is J-PO, NOT the diameter bound MOD.

  (ii) A SECOND REFUTATION. The parent implication "TD + MOD => Dec" is FALSE. Model E has
       T_d empty (so a full TD oracle holds) and MOD (a computable diameter bound on
       B_strict), yet Dec fails: B_strict at scale one is the halting set. So a diameter
       bound and a tangency decision together do not decide B_strict; boundedness does.

Objects (c1-a3 section 1). Rational masses, G, hit distance d. g(t) the least gap, S(t) the
greatest. B = {limsup S < inf}, O = {limsup S = inf, liminf S < inf}, P = {S -> inf}; these
are disjoint and M1+ = B u O u P (r2-g9). With NOHIT(d): g(t) >= d for all t >= 0. Then
T_d = {x in B : inf g = d}, B_strict = {x in B : inf g > d}, HIT = {inf g < d}.
Decision problems (total programs that may run the flow):
  Dec   : Dec(x) = yes iff x in B_strict.      (this is the (a)/(b) margin procedure)
  J-PO  : decide B (= "is x bounded").         (the O/P boundedness separation)
  TD    : TD(x) = yes iff x in T_d.            (the tangency decision)
  MOD   : on B_strict, a computable upper bound of sup_t size(x, t).

Every dynamics fact is a named sorry (section E). No float literal occurs; all arithmetic is
exact Fraction arithmetic.

Sources (read status in the .md): c1-c4-margin-procedure-decides-B-on-M1.{md,chem.py} and the
round-1 b4-a-admission-m1-margin-procedure.{md,chem.py} read in full; CORE-c1-drift.md read in
full; c1-a2, c1-a3 read at header and definition level; c2-m1-a1, c3-p2-s2-l1, c2-m1-c3,
r2-g9-t3-hardness-or-collapse read as the .md records; GMPS, Chazy, Herman, Moser, Turing 1936
quoted, not read; nothing rests on their wording (J-halt is used only to read the barriers).
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

D = Rat(3)  # the hit distance d
C_SANDWICH = Rat(275, 686)  # c2-m1-a1: (275/686) B_min <= u_* D_max <= (345/343) B_min
KAPPA = Rat(1)  # gravity times sum of masses, a positive rational

# ------------------------------------------------------ A. the fates, and the decomposition
#
# A model start is (bounded, mu): bounded a bool, mu = inf_t g(t) a positive rational when
# bounded. The fate is unbounded / hit / T_d / strict. On this model the B/O/P partition of
# M1+ is the statement "bounded or not", and the two bounded non-strict fates are the hit and
# the tangency class. c1-c4 restated; the partition is J-r2g9 (a limsup/liminf tautology).


def kind(bounded, mu):
    if not bounded:
        return "unbounded"
    if mu < D:
        return "hit"
    if mu == D:
        return "Td"
    return "strict"


def bounded(st):
    return st[0]


def strict(st):
    return kind(*st) == "strict"


def t_d(st):
    return kind(*st) == "Td"


def hit(st):
    return kind(*st) == "hit"


MUS = [Rat(n, 8) for n in range(1, 120)]  # floors 1/8 .. just under 15
STARTS = [(b, m) for b in (True, False) for m in MUS]


@theorem
def bounded_starts_split_into_hit_td_strict():
    """A bounded start is a hit (mu < d), in T_d (mu = d), or in B_strict (mu > d): exactly one."""
    for st in STARTS:
        if not st[0]:
            continue
        if sum([hit(st), t_d(st), strict(st)]) != 1:
            return False
    return True


@theorem
def b_strict_is_b_minus_td_minus_hit():
    """THE DECOMPOSITION. B_strict = B \\ (T_d u HIT): strict = bounded and not T_d and not hit."""
    return all(strict(st) == (bounded(st) and not t_d(st) and not hit(st)) for st in STARTS)


@theorem
def on_no_hit_bounded_strict_is_b_minus_td():
    """Under NOHIT (mu >= d), B = B_strict + T_d, so strict is bounded and not T_d."""
    for st in STARTS:
        if st[0] and st[1] >= D and strict(st) != (bounded(st) and not t_d(st)):
            return False
    return True


# ---------------------------------------------------------------- B. the decision transfer
#
# J-a2 gives a finite certificate of B_strict (the uniform margin); J-hit gives one of HIT;
# J-PO is a decision of boundedness; TD is a decision of T_d. The three bounded fates partition
# B, so J-PO and TD (with the dovetail of the two r.e. searches) decide B_strict. This is the
# exact content of the parent phrase that names TD; it uses no diameter bound.


def bounded_oracle(st):
    return bounded(st)


def td_oracle(st):
    return t_d(st)


def margin_oracle(st):
    return strict(st)  # J-a2: the uniform margin halts iff B_strict


def hit_oracle(st):
    return hit(st)  # J-hit: the hit search halts iff mu < d


def decide_dec(st):
    """Decide B_strict from J-PO, TD, and the dovetail of the margin and hit searches."""
    if not bounded_oracle(st):
        return False  # J-PO: unbounded (O or P) -> not B_strict
    if td_oracle(st):
        return False  # TD: T_d -> not B_strict
    if margin_oracle(st):
        return True  # J-a2: a uniform margin -> B_strict
    if hit_oracle(st):
        return False  # J-hit: a hit -> not B_strict
    return None  # off M1+, or a bounded start neither strict nor T_d nor hit


@theorem
def dec_follows_from_bounded_and_td():
    """J-PO and TD decide B_strict: on every model start decide_dec halts and is correct."""
    for st in STARTS:
        out = decide_dec(st)
        if out is None or out != strict(st):
            return False
    return True


@theorem
def modulo_boundedness_dec_and_td_coincide():
    """With J-PO and NOHIT, Dec <=> TD: on every bounded no-hit start, T_d = bounded and not
    B_strict. Off the no-hit class the equivalence fails: model B has J-PO and Dec, but a bounded
    hit makes B minus B_strict larger than T_d, so TD fails."""
    for st in STARTS:
        if st[0] and st[1] >= D and t_d(st) != (bounded(st) and not strict(st)):
            return False
    return True


@theorem
def on_the_no_hit_bounded_part_dec_iff_td():
    """On the {bounded, mu >= d} subclass Dec(x) = not TD(x): a decision of one is the negation."""
    return all(not (st[0] and st[1] >= D and strict(st) == t_d(st)) for st in STARTS)


# ---------------------------------------------------------------- C. explicit constants = Dec + MOD
#
# c1-c4 section 5: u_* = c B_min / D_max (c1-a2) and D_max <= P/e + B_max / u_* (c1-a2 step 1).
# A diameter bound and a turn margin are interconvertible, so the branch-(a) constants are
# computable from Dec (which gives the floor gap delta by c1-c4 Theorem 3) exactly when MOD holds.


def bound_from_margin(u_star, b_max, pe):
    """c1-a2 step 1: D_max <= pe + b_max / u_* + pe."""
    return pe + b_max / u_star + pe


def margin_from_bound(c, b_min, d_max):
    """c1-a2: u_* = c B_min / D_max, c = 275/686 (c2-m1-a1)."""
    return c * b_min / d_max


@theorem
def a_margin_and_a_diameter_bound_are_interconvertible():
    """u_* > 0 gives finite D_max; D_max > 0 gives u_* > 0; both monotone opposite ways. Exact."""
    for bmin, bmax, pe in product([Rat(1), Rat(2), Rat(3)], [Rat(2), Rat(3)], [Rat(1), Rat(2)]):
        for dmax in [Rat(5), Rat(10), Rat(20)]:
            u = margin_from_bound(C_SANDWICH, bmin, dmax)
            if u <= 0:
                return False
            d2 = bound_from_margin(u, bmax, pe)
            if not (d2 >= bmax / u and d2 > 0):
                return False
            if not (margin_from_bound(C_SANDWICH, bmin, dmax * 2) < u):
                return False
            if not (bound_from_margin(u * 2, bmax, pe) < bound_from_margin(u, bmax, pe)):
                return False
    return True


# ---------------------------------------------------------------- D. the barrier models
#
# A program e is its halting time k (an integer >= 1) or None (runs for ever). "Run e for n
# steps" is halted(k, n). Every algorithm below uses e only through halted. Each model gives a
# start with mu = lam m(e) for lam a power of 4 (P1 scaling); P2 (mu upper semicomputable), P3
# (sup size lower semicomputable), P4 (hit set r.e.) and P5 (margin = B_strict) are the soft
# properties of c1-c4 section 9a, and the tables check each reduction.

KS = [None, *range(1, 25)]  # halting times tried
LAMS = [Rat(4) ** j for j in range(-3, 4)] + [Rat(3, 2), Rat(9, 8), Rat(5, 4), Rat(2, 3)]
J_INT = list(range(-4, 5))  # the scales j with lam = 4**j


def halted(k, n):
    return k is not None and k <= n


# Model A: m = d + 2**-k if e halts, else d. Dec fails (lam = 1 is the halting set); MOD holds.
def m_A(k):
    return D + Rat(1, 2**k) if k is not None else D


def ub_A(k, n):
    return m_A(k) if halted(k, n) else D + Rat(1, 2**n)


def size_A(k, j):
    """sup_t size(x, t) in model A: the start (e, 4**j) is bounded with size = 4**j."""
    return Rat(4) ** j


# Model B: m = d - 2**-k if e halts, else d. Dec holds; TD fails (lam = 1 is the non-halting set).
def m_B(k):
    return D - Rat(1, 2**k) if k is not None else D


def ub_B(k, n):
    return m_B(k) if halted(k, n) else D


def dec_B(k, lam):
    """A total algorithm for B_strict in model B, using e only through halted."""
    if lam <= 1:
        return False
    K = 1
    while lam * (D - Rat(1, 2**K)) <= D:
        K += 1
    if halted(k, K):
        return lam * m_B(k) > D
    return True


# Model C: mu = 2 d lam; size = lam (1 + k) if e halts, else lam. Dec holds; MOD fails.
def size_C(k, lam):
    return lam * (1 + k) if k is not None else lam


def dec_C(k, lam):
    return lam * 2 * D > D


# Model E: mu = 2 d 4**j (e-free); size = 4**j (1 + k) if e halts, else unbounded (None).
# T_d is empty, so TD holds (the constant "no"); MOD holds; Dec fails (lam = 1 is the halting
# set). This is the counterexample to "TD + MOD => Dec".
def mu_E(j):
    return 2 * D * Rat(4) ** j


def bounded_E(k):
    return k is not None


def strict_E(k, j):
    return bounded_E(k) and mu_E(j) > D


def t_d_E(k, j):
    return bounded_E(k) and mu_E(j) == D


def hit_E(j):
    return mu_E(j) < D


def size_E(k, j):
    return Rat(4) ** j * (1 + k) if k is not None else None


def lb_E(k, j, n):
    """Lower approximation of sup size in model E after n steps (P3, as lb_C in c1-c4):
    it never passes sup size and rises to it (to 4**j (1 + k) when e halts at k <= n, and
    without bound when e does not halt)."""
    return Rat(4) ** j * (1 + (k if (k is not None and k <= n) else n))


@theorem
def model_A_obeys_P1_to_P5():
    """mu = lam m_A upper semicomputable, hit set r.e., scaling; and size = lam is computable."""
    for k in KS:
        for n in range(1, 60):
            if not (
                ub_A(k, n) >= m_A(k)
                and ub_A(k, n + 1) <= ub_A(k, n)
                and ub_A(k, n) - m_A(k) <= Rat(1, 2**n)
            ):
                return False
        for lam in LAMS:
            if any(lam * ub_A(k, n) < D for n in range(1, 60)) != (lam * m_A(k) < D):
                return False
    return True


@theorem
def in_model_A_dec_at_scale_one_is_the_halting_set():
    """B_strict at lam = 1 holds exactly when e halts; so Dec in model A decides halting."""
    return all((m_A(k) > D) == (k is not None) for k in KS)


@theorem
def model_A_has_a_computable_size_bound():
    """MOD holds in model A: sup size = 4**j is a computable function of the start alone, not of the
    halting time k, so it needs no decision of halting."""
    return all(
        size_A(k, j) == size_A(None, j) and size_A(k, j) == Rat(4) ** j for k in KS for j in J_INT
    )


@theorem
def model_B_decides_b_strict_but_not_t_d():
    """dec_B is total and correct (Dec holds); T_d at lam = 1 is the non-halting set (TD fails)."""
    correct = all(dec_B(k, lam) == (lam * m_B(k) > D) for k in KS for lam in LAMS)
    td = all((m_B(k) == D) == (k is None) for k in KS)
    return correct and td


@theorem
def model_C_decides_b_strict_and_t_d_draws_no_diameter_bound():
    """Dec is lam > 1/2, T_d is {lam = 1/2}, both decidable; a size bound decides halting."""
    for k in KS:
        for lam in LAMS:
            if dec_C(k, lam) != (lam > Rat(1, 2)):
                return False
    td = all((2 * D * lam == D) == (lam == Rat(1, 2)) for lam in LAMS)
    mod_fails = all(halted(k, int(size_C(k, Rat(1))) - 1) == (k is not None) for k in KS)
    return td and mod_fails


@theorem
def model_E_td_is_empty():
    """mu = 2 d 4**j never equals d, so T_d is empty and TD holds (answer "no", no proof needed)."""
    return all(mu_E(j) != D for j in J_INT) and all(not t_d_E(k, j) for k in KS for j in J_INT)


@theorem
def model_E_b_strict_at_scale_one_is_the_halting_set():
    """B_strict at j = 0 (lam = 1) holds exactly when e halts, so Dec in model E decides halting."""
    return all(strict_E(k, 0) == (k is not None) for k in KS)


@theorem
def model_E_has_a_computable_size_bound_on_b_strict():
    """MOD holds: on B_strict (e halts) the bound 4**j (1 + k) is computable from (e, j)."""
    for k in KS:
        for j in J_INT:
            if strict_E(k, j):
                if k is None or size_E(k, j) is None:
                    return False
                if size_E(k, j) < Rat(4) ** j:
                    return False
    return True


@theorem
def model_E_size_is_lower_semicomputable():
    """P3 for model E: lb_E is nondecreasing, never passes sup size, and reaches it when e halts
    (on KS the halt times are <= 24 < 40); when e does not halt it grows without bound."""
    for k in KS:
        for j in J_INT:
            for n in range(0, 40):
                if not lb_E(k, j, n) <= lb_E(k, j, n + 1):
                    return False
                if k is not None and not lb_E(k, j, n) <= size_E(k, j):
                    return False
            if k is not None and lb_E(k, j, 40) != size_E(k, j):
                return False
            if k is None and lb_E(k, j, 40) != Rat(4) ** j * 41:
                return False
    return True


@theorem
def model_E_obeys_the_soft_properties():
    """mu exact (so P2), hit set {4**j < 1/2} = {j <= -1} r.e. (P4), P1 scaling, P3 (sup size lower
    semicomputable, lb_E), and MOD on B_strict."""
    hit_set = all(hit_E(j) == (j <= -1) for j in J_INT)
    scaling = all(mu_E(j + 1) == 4 * mu_E(j) for j in J_INT)
    return (
        hit_set
        and scaling
        and model_E_size_is_lower_semicomputable()
        and model_E_has_a_computable_size_bound_on_b_strict()
    )


@theorem
def halting_problem_is_undecidable():
    return sorry(
        "J-halt: no program decides, for every program e, whether e halts (Turing 1936, standard, "
        "not re-read). Used only to read models A, B, C, E as barriers, not claims about the flow."
    )


@theorem
def the_posited_dec_iff_mod_is_refuted():
    """The posited "Dec <=> MOD" is FALSE both ways. Model A: MOD holds (size = lam) but Dec fails
    (J-halt); model C: Dec holds (lam > 1/2) but MOD fails (a size bound decides halting)."""
    return (
        model_A_has_a_computable_size_bound()
        and in_model_A_dec_at_scale_one_is_the_halting_set()
        and model_C_decides_b_strict_and_t_d_draws_no_diameter_bound()
        and halting_problem_is_undecidable()
    )


@theorem
def td_plus_mod_do_not_imply_dec():
    """THE SECOND REFUTATION. "TD + MOD => Dec" is FALSE: model E has TD (T_d empty) and MOD (a
    computable diameter bound on B_strict), yet Dec fails, since B_strict at lam = 1 is the halting
    set (J-halt). So a tangency decision and a diameter bound do not decide B_strict; boundedness
    (J-PO) does, by dec_follows_from_bounded_and_td."""
    return (
        model_E_td_is_empty()
        and model_E_has_a_computable_size_bound_on_b_strict()
        and model_E_obeys_the_soft_properties()
        and model_E_b_strict_at_scale_one_is_the_halting_set()
        and halting_problem_is_undecidable()
    )


@theorem
def the_four_models_give_the_independence_table():
    """A: MOD and not Dec, not TD. B: Dec, not TD. C: Dec, TD, not MOD. E: TD, MOD, not Dec.
    So Dec, TD, MOD are pairwise independent of one another and of P1 to P5."""
    return (
        the_posited_dec_iff_mod_is_refuted()
        and model_B_decides_b_strict_but_not_t_d()
        and model_C_decides_b_strict_and_t_d_draws_no_diameter_bound()
        and td_plus_mod_do_not_imply_dec()
    )


# ---------------------------------------------------------------- E. the named steps


@theorem
def c1_a2_equivalence():
    return sorry(
        "J-a2: under NOHIT, E < 0 and M1, a common margin (turn margin u >= u_*, launch margin "
        "J >= j_*, floor d + delta_c on every compact phase) holds iff the orbit is in B_strict. "
        "c1-a2; DR (exponent 3/2) and J-peri are its named sorries; the constants are not "
        "computed there. "
        "This is the only dynamics input to the margin branch of dec_follows_from_bounded_and_td."
    )


@theorem
def dilation_law_in_the_flow():
    return sorry(
        "J-scale: s_lam(q, v) = (lam q, lam^(-1/2) v) scales mu to lam mu, keeps boundedness, "
        "the sign of E, the inner pair at each turn, and rationality when lam is a rational "
        "square. c1-a4 section 2 (read). Not re-proved here."
    )


@theorem
def hit_search_is_semidecision():
    return sorry(
        "J-hit: {mu < d} is r.e. (a finite enclosure with a strict inequality). general_theorem "
        "part 2; not re-read here. Supplies the hit branch of the dovetail."
    )


@theorem
def m1plus_closed_under_dilation():
    return sorry(
        "J-class: M1+ (E < 0, no positive-speed escape, same inner pair at every turn before any "
        "hit) is closed under dilation by rational squares. By hand; the pair order of gaps and "
        "turns is invariant."
    )


@theorem
def r2_g1_effective_S_star():
    return sorry(
        "J-const: the launch radius S*(delta) and the DR constants are explicit rationals (r2-g1 "
        "bootstrap). Read by name, not re-checked. The remaining join in the discharge below."
    )


@theorem
def explicit_constants_are_a_finite_computation():
    """Discharge of the arithmetic of the old `explicit_constants_of_the_launch_margin`: given delta
    and the pair data, j_* = kappa (delta/2)^2 / a_hi and u_* = c B_min / D_max are exact rationals,
    monotone in their inputs. Only the effective S*(delta) of r2-g1 stays a join."""
    for delta, a_hi in product([Rat(1, 4), Rat(1, 2), Rat(1)], [Rat(1), Rat(2)]):
        j_star = KAPPA * (delta / 2) ** 2 / a_hi
        if j_star <= 0:
            return False
        if not (KAPPA * (2 * delta / 2) ** 2 / a_hi > j_star):
            return False
    return r2_g1_effective_S_star()


@theorem
def MOD_computable_diameter_bound_OPEN():
    return sorry(
        "MOD, OPEN: on B_strict within M1+, an upper bound for sup size(x, t) is computable from "
        "x. sup size is lower semicomputable always; the upper side is a Pi_1 test, not given by "
        "Dec. Independent of the decision (models A and E have it; C does not). Needed only for "
        "the explicit constants of the (a) branch, not for the decision of B_strict."
    )


@theorem
def Td_decision_OPEN():
    return sorry(
        "TD, OPEN: T_d within M1+ is decidable. Equals: for bounded x, 'mu(x) = d' vs 'mu(x) < d'. "
        "c1-a4 shows T_d has no open certificate; by c3-p2-s2-l1 (J-eq) TD is decidable iff a "
        "computable separation for |mu - d| exists on the complement. Modulo boundedness and NOHIT "
        "it is the same decision as Dec (section B); off the no-hit class model B has Dec and "
        "J-PO but not TD."
    )


@theorem
def global_PO_decision():
    return sorry(
        "J-PO, OPEN: decide B, i.e. boundedness, on M1+ (the O/P 'no return / no last leg' split). "
        "It is NOT a turn-margin sign (c1-a3) and is not given by MOD. With TD it decides B_strict "
        "(dec_follows_from_bounded_and_td); it is the ingredient the parent phrase calls TD + MOD."
    )


# ---------------------------------------------------------------- F. assembly


@theorem
def the_margin_procedure_up_to_the_named_joins():
    return (
        bounded_starts_split_into_hit_td_strict()
        and b_strict_is_b_minus_td_minus_hit()
        and on_no_hit_bounded_strict_is_b_minus_td()
        and dec_follows_from_bounded_and_td()
        and modulo_boundedness_dec_and_td_coincide()
        and on_the_no_hit_bounded_part_dec_iff_td()
        and a_margin_and_a_diameter_bound_are_interconvertible()
        and the_four_models_give_the_independence_table()
        and explicit_constants_are_a_finite_computation()
        and c1_a2_equivalence()
        and dilation_law_in_the_flow()
        and hit_search_is_semidecision()
        and m1plus_closed_under_dilation()
        and MOD_computable_diameter_bound_OPEN()
        and Td_decision_OPEN()
        and global_PO_decision()
        and halting_problem_is_undecidable()
    )


# Prints:
#
#     b4-a-admission-m1-margin-procedure: ok
#
@main
def run():
    print("b4-a-admission-m1-margin-procedure: ok")
