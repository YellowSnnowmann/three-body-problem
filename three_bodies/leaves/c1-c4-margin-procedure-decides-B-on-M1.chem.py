"""Leaf c1-c4: a margin procedure on M1 is a decision of B-with-strict-floor, and what more it gives.

Finite models of the logic only. The dynamics enter as named `sorry`s.

Hand joins (no program checks them; the .md derives or quotes each):
- J-a2: "a uniform margin exists" iff B_strict (bounded, floor above d). This is c1-a2, itself resting on
  DR (exponent 3/2) and J-peri, two named sorries there. Here: `c1_a2_equivalence`.
- J-scale: the dilation s_lam(q, v) = (lam q, lam^(-1/2) v) sends mu to lam mu, keeps boundedness, the sign of E,
  the inner pair at each turn, and rationality when lam is the square of a rational. From c1-a4 section 2
  (read). Here the model takes mu -> lam mu as given. `dilation_law_in_the_flow` is the named sorry.
- J-hit: a start with a gap below d at some time t >= 0 is found by a finite search (general_theorem, part 2,
  `a_later_hit_is_decided_too`, not re-read for this leaf). Named sorry `hit_search_is_semidecision`.
- J-class: the class M1+ is closed under dilation by rational squares. Named sorry `m1plus_closed_under_dilation`.
- The models below use a start = (kind, mu, bounded). They check the algorithms, not that the three-body flow
  has such starts.
- J-halt: the halting problem is undecidable (Turing 1936; standard, not re-read). Used only by the barrier
  models of section 9 (Theorems 5 to 7). Named sorry `halting_problem_is_undecidable`.
- The barrier models (section 9) are abstract structures, not the flow. They show only that the soft
  properties P1 to P5 listed there do not by themselves give c1, TD or MOD.
Sources: c1-a2 (.chem.py read in full; .md sections 1 and 2 read), c1-a3 (.md header, joins and table read;
quoted, not re-checked), c1-a4 (.md read to section 3), t3-necessary-semidecidability.md and
r2-g9-t3-hardness-or-collapse.md (read), t2-dovetail-semidecision (read).
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

Rat = __import__("fractions").Fraction  # chemlean exports Fr (francium), so keep our own name

# ---------------------------------------------------------------- a model of starts

D = Rat(3)  # the hit distance d


def kind(bounded, mu):
    """The fate of a start in the model: unbounded, or bounded with a floor mu relative to d."""
    if not bounded:
        return "unbounded"
    if mu < D:
        return "hit"
    if mu == D:
        return "Td"
    return "strict"


def dilate(start, j):
    """s_lam with lam = 4**j (square of the rational 2**j). mu -> lam mu, boundedness kept."""
    bounded, mu = start
    return (bounded, mu * Rat(4) ** j)


def Dec(start):
    """The decision of B_strict on the class: yes iff bounded and mu > d. This is what the procedure gives."""
    return kind(*start) == "strict"


MUS = [Rat(n, 8) for n in range(1, 120)]  # floors from 1/8 to just under 15
STARTS = [(b, m) for b in (True, False) for m in MUS]


# ---------------------------------------------------------------- Theorem 2: both sides r.e. gives a decision


def run_both(yes_time, no_time, limit=10):
    """Dovetail the two searches one step each. Exactly one has a finite time (the sets partition)."""
    for s in range(1, limit + 1):
        if yes_time is not None and yes_time <= s:
            return True
        if no_time is not None and no_time <= s:
            return False
    return None


@theorem
def both_sides_semidecidable_gives_a_decision():
    """Exactly one of the two search times is finite: the dovetail halts, and answers correctly. All tables."""
    times = [None, 1, 2, 3, 4]
    for y, n in product(times, repeat=2):
        if (y is None) == (n is None):
            continue  # not a partition: outside the hypothesis
        out = run_both(y, n)
        if out is None or out != (y is not None):
            return False
    return True


@theorem
def a_total_procedure_gives_both_searches():
    """Conversely a decision gives two searches: run it, halt iff yes (resp. no). Trivial model check."""
    for st in STARTS:
        yes = Dec(st)
        yes_time = 1 if yes else None
        no_time = None if yes else 1
        if run_both(yes_time, no_time) != yes:
            return False
    return True


# ---------------------------------------------------------------- Theorem 3: mu from Dec by dilation


def mu_bracket(start, steps):
    """Bracket mu of a bounded start, using only Dec on dilated starts.

    Dec(dilate(j)) is yes iff 4**j mu > d. Walk j up until yes, then bisect on lam in rationals.
    Returns (lo, hi) with lo <= mu <= hi after `steps` halvings. Uses only calls of Dec.
    """
    # find lam0 = 4**j with Dec yes (exists when bounded: mu > 0). Then lam in (lam_no, lam0].
    j = 0
    while not Dec(dilate(start, j)):
        j += 1
        if j > 40:
            return None
    # Dec yes at lam0 = 4**j means mu > d / lam0. Dec no at 4**(j-1) (or j = 0) means mu <= d / 4**(j-1).
    lam_yes = Rat(4) ** j
    lam_no = Rat(4) ** (j - 1) if j > 0 else Rat(0)
    # for j = 0 take lam_no = 0 as "no": mu <= d / 0 is no information, use j_down instead.
    jd = 0
    while Dec(dilate(start, -jd)):
        jd += 1
        if jd > 40:
            return None
    if j == 0:
        lam_no = Rat(4) ** (-jd)
        # Dec yes at lam = 1 (j = 0), and no at 4**(-jd). Since Dec is monotone in lam the two bracket the threshold.
    for _ in range(steps):
        mid = (lam_yes + lam_no) / 2
        if Dec((start[0], start[1] * mid)):
            lam_yes = mid
        else:
            lam_no = mid
    # threshold lam* = d / mu lies in (lam_no, lam_yes]. So mu lies in [d / lam_yes, d / lam_no).
    return (D / lam_yes, D / lam_no)


@theorem
def dilation_brackets_the_floor():
    """For every bounded start of the model, the bracket holds mu and narrows. Uses only Dec."""
    for st in STARTS:
        if not st[0]:
            continue
        br = mu_bracket(st, 12)
        if br is None:
            return False
        lo, hi = br
        if not (lo <= st[1] <= hi):
            return False
    return True


def delta_lower(start):
    """Search for a rational delta with mu > d + delta. Halts exactly when mu > d (B_strict)."""
    for steps in range(1, 40):
        lo, _ = mu_bracket(start, steps)
        if lo > D:
            return lo - D
    return None


@theorem
def the_search_for_a_gap_above_d_halts_exactly_on_strict_starts():
    """On bounded starts: halts with delta <= mu - d for B_strict. Never halts (cut off at 40) for Td and hit."""
    for st in STARTS:
        if not st[0]:
            continue
        dl = delta_lower(st)
        k = kind(*st)
        if k == "strict":
            if dl is None or not (0 < dl <= st[1] - D):
                return False
        else:
            if dl is not None:
                return False
    return True


# ---------------------------------------------------------------- Theorem 4: B decidable iff T_d decidable


def decide_B(start, td_oracle):
    """B = bounded with no hit = strict or Td. Uses Dec on the start and on its 4-fold dilation, and T_d."""
    if Dec(start):
        return True
    if not Dec(dilate(start, 1)):
        return False  # unbounded, or mu <= d / 4: not in B (a hit if bounded)
    # bounded, mu in (d/4, d]: in B iff mu = d
    return td_oracle(start)


def decide_Td(start, b_oracle):
    """Converse: with B decided and Dec, T_d = B minus strict."""
    return b_oracle(start) and not Dec(start)


@theorem
def b_is_decided_exactly_when_td_is():
    """With the true T_d, decide_B equals the truth on every start of the model. And back."""
    td = lambda s: kind(*s) == "Td"
    bt = lambda s: kind(*s) in ("strict", "Td")
    for st in STARTS:
        if decide_B(st, td) != bt(st):
            return False
        if decide_Td(st, bt) != td(st):
            return False
    return True


@theorem
def dec_alone_cannot_tell_td_from_a_hit_just_below_d():
    """Two starts with the same answers to every Dec on dilates up to the first dilation, differing in kind."""
    a, b = (True, D), (True, D - Rat(1, 8))  # Td and a hit
    same = all(Dec(dilate(a, j)) == Dec(dilate(b, j)) for j in (-3, -2, -1, 0))
    differ = kind(*a) != kind(*b)
    # They are separated only by dilations 4**j with 4**j between 1 and d/(d - 1/8): the closer, the later.
    return same and differ


# ---------------------------------------------------------------- Theorem 5: explicit u_* needs a diameter bound


def margin_from(delta, a_hi, kappa, c, b_min, d_max):
    """j_* = kappa (delta/2)^2 / a_hi (c1-a2, a_gap_above_d_gives_a_margin at delta/2); u_* = c B_min / D_max."""
    return (kappa * (delta / 2) ** 2 / a_hi, c * b_min / d_max)


@theorem
def margin_numbers_are_monotone_in_the_inputs():
    """A larger floor gap gives a larger j_*, a larger diameter bound gives a smaller u_*. Grid check."""
    for dl, dm in product([Rat(1, 4), Rat(1, 2), Rat(1)], [Rat(5), Rat(10), Rat(20)]):
        j1, u1 = margin_from(dl, Rat(2), Rat(1), Rat(275, 686), Rat(1), dm)
        j2, u2 = margin_from(dl * 2, Rat(2), Rat(1), Rat(275, 686), Rat(1), dm * 2)
        if not (j2 > j1 and u2 < u1 and j1 > 0 and u1 > 0):
            return False
    return True


@theorem
def a_diameter_bound_follows_from_the_numbers():
    """R <= r + B_max / u_* and r <= P/e give D_max computable from u_*. So explicit (a) gives a diameter bound."""
    for ustar, bmax, pe in product([Rat(1, 4), Rat(1, 2)], [Rat(2), Rat(3)], [Rat(1), Rat(2)]):
        dmax = pe + bmax / ustar + pe
        # u_* recovered from dmax up to the sandwich constant c: u >= c B / D means D >= c B / u
        if not dmax >= bmax / ustar:
            return False
    return True


# ---------------------------------------------------------------- section 9: three barrier models
#
# A program e is modelled by its halting time k: an integer >= 1, or None (runs for ever).
# "Run e for n steps" is `halted(k, n)`. Every algorithm below uses e only through `halted`.
# Each model gives a start (e, lam) for every rational lam = 4**j, with mu(e, lam) = lam * m(e) (P1, scaling).

KS = [None] + list(range(1, 25))  # halting times tried
LAMS = [Rat(4) ** j for j in range(-3, 4)] + [Rat(3, 2), Rat(9, 8), Rat(5, 4), Rat(2, 3)]


def halted(k, n):
    return k is not None and k <= n


# Model A (c1 itself fails): m = d + 2**-k if e halts at k, else d.
def m_A(k):
    return D + Rat(1, 2**k) if k is not None else D


def ub_A(k, n):
    """Upper approximation of m_A after n steps (P2: mu is upper semicomputable)."""
    return m_A(k) if halted(k, n) else D + Rat(1, 2**n)


# Model B (TD fails, Dec holds): m = d - 2**-k if e halts at k, else d.
def m_B(k):
    return D - Rat(1, 2**k) if k is not None else D


def ub_B(k, n):
    return m_B(k) if halted(k, n) else D


def dec_B(k, lam):
    """A total algorithm for B_strict in model B, using e only through `halted`."""
    if lam <= 1:
        return False  # lam m <= lam d <= d
    K = 1
    while lam * (D - Rat(1, 2**K)) <= D:  # halts since lam > 1
        K += 1
    if halted(k, K):
        return lam * m_B(k) > D
    return True  # k > K or never: m > d - 2**-K, so lam m > d


# Model C (MOD fails, Dec holds): m = 2 d, size = lam (1 + k) if e halts at k, else lam.
def size_C(k, lam):
    return lam * (1 + k) if k is not None else lam


def lb_C(k, lam, n):
    """Lower approximation of size after n steps (P3: sup size is lower semicomputable)."""
    return size_C(k, lam) if halted(k, n) else lam


def dec_C(k, lam):
    return lam * 2 * D > D


@theorem
def model_A_satisfies_the_soft_axioms():
    """Upper approximations decrease to m_A within 2**-n, and the hit search (some n with lam ub < d) halts
    exactly on lam m_A < d, for every lam in the grid that is not 1. P1, P2, P4 on the table."""
    for k in KS:
        for n in range(1, 60):
            if not (ub_A(k, n) >= m_A(k) and ub_A(k, n + 1) <= ub_A(k, n) and ub_A(k, n) - m_A(k) <= Rat(1, 2**n)):
                return False
        for lam in LAMS:
            found = any(lam * ub_A(k, n) < D for n in range(1, 60))
            if found != (lam * m_A(k) < D):
                return False
    return True


@theorem
def in_model_A_dec_at_scale_one_is_the_halting_set():
    """B_strict at lam = 1 holds exactly when e halts. So a decision of B_strict decides halting (with J-halt)."""
    return all((m_A(k) > D) == (k is not None) for k in KS)


@theorem
def model_B_dec_is_computed_and_correct():
    """The algorithm dec_B agrees with the truth lam m_B > d on every halting time and scale of the table."""
    return all(dec_B(k, lam) == (lam * m_B(k) > D) for k in KS for lam in LAMS)


@theorem
def in_model_B_td_at_scale_one_is_the_non_halting_set():
    """T_d at lam = 1 (bounded, mu = d) holds exactly when e never halts. Hit (mu < d) is r.e.: ub_B drops below d
    at the halting step. So T_d is co-r.e. and not decidable (J-halt), while Dec is computable."""
    ok = all((m_B(k) == D) == (k is None) for k in KS)
    hit_re = all(any(ub_B(k, n) < D for n in range(1, 30)) == (m_B(k) < D) for k in KS)
    return ok and hit_re


@theorem
def model_C_dec_is_computed_and_size_is_lower_semicomputable():
    """Dec is lam > 1/2. The lower approximations rise to size and never pass it."""
    for k in KS:
        for lam in LAMS:
            if dec_C(k, lam) != (lam > Rat(1, 2)):
                return False
            if not all(lb_C(k, lam, n) <= lb_C(k, lam, n + 1) <= size_C(k, lam) for n in range(1, 30)):
                return False
            if lb_C(k, lam, 30) != size_C(k, lam):
                return False
    return True


@theorem
def in_model_C_a_size_bound_decides_halting():
    """Any upper bound N >= size(e, 1) decides halting: e halts iff it halts within N - 1 steps. Every bound
    N = size + extra, extra 0 to 5, on the table. So a computable bound (MOD) would decide halting (J-halt)."""
    for k in KS:
        for extra in range(6):
            N = size_C(k, Rat(1)) + extra
            if halted(k, int(N) - 1) != (k is not None):
                return False
    return True


@theorem
def halting_problem_is_undecidable():
    return sorry(
        "J-halt: no program decides, for every program e, whether e halts. Turing 1936, standard, not re-read. "
        "Used only to read Theorems 5 to 7 as barriers. The finite tables check the reductions, not this."
    )


@theorem
def the_barriers_up_to_the_halting_join():
    return (
        model_A_satisfies_the_soft_axioms()
        and in_model_A_dec_at_scale_one_is_the_halting_set()
        and model_B_dec_is_computed_and_correct()
        and in_model_B_td_at_scale_one_is_the_non_halting_set()
        and model_C_dec_is_computed_and_size_is_lower_semicomputable()
        and in_model_C_a_size_bound_decides_halting()
        and halting_problem_is_undecidable()
    )


# ---------------------------------------------------------------- the named sorries


@theorem
def c1_a2_equivalence():
    return sorry(
        "c1-a2: under NOHIT and E < 0, a common margin (u >= u_* at every turn and J >= j_* at every launch) iff "
        "the orbit is bounded with floor above d. The program of c1-a2 checks the arithmetic. DR with exponent 3/2 "
        "and J-peri are its named sorries; the constants (C, eta, S*) are not computed there."
    )


@theorem
def dilation_law_in_the_flow():
    return sorry(
        "Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x): mu(s_lam x) = lam mu(x), boundedness and the sign of E kept. "
        "Proved by hand in c1-a4 section 2. Not re-proved here. Rationality of s_lam x needs lam = rational squared."
    )


@theorem
def hit_search_is_semidecision():
    return sorry(
        "The set of starts with a gap below d at some time t >= 0 is r.e. (finite enclosure with strict inequality). "
        "general_theorem part 2. Not re-read for this leaf."
    )


@theorem
def m1plus_closed_under_dilation():
    return sorry(
        "M1+ = E < 0, no positive-speed escape, same inner pair at every turn that occurs before any hit. "
        "Closed under dilation by rational squares: the pair order of gaps and turns is invariant. By hand."
    )


@theorem
def explicit_constants_of_the_launch_margin():
    return sorry(
        "S*(delta), eta(S), C of DR are explicit numbers (r2-g1 bootstrap), so j_* = kappa (delta/2)^2 / a_hi is "
        "computed from delta once S* is fixed. c1-a2 says 'not computed here'. Read by name, not re-checked."
    )


@theorem
def MOD_computable_diameter_bound_OPEN():
    return sorry(
        "MOD, OPEN: on B_strict within M1+, an upper bound for sup size(x, t) is computable from x, given Dec. "
        "sup size is lower semicomputable always. The upper side is a Pi_1 test, not given by Dec."
    )


@theorem
def Td_decision_OPEN():
    return sorry(
        "OPEN: T_d within M1+ is decidable. Equals: for bounded x, 'mu(x) = d' versus 'mu(x) < d'. c1-a4 shows "
        "T_d has no open certificate. Either T_d has no rational point (then the empty program decides it) or an "
        "exact-equality test is needed. Neither is shown."
    )


@theorem
def the_whole_reduction_up_to_the_named_joins():
    return (
        both_sides_semidecidable_gives_a_decision()
        and a_total_procedure_gives_both_searches()
        and dilation_brackets_the_floor()
        and the_search_for_a_gap_above_d_halts_exactly_on_strict_starts()
        and b_is_decided_exactly_when_td_is()
        and margin_numbers_are_monotone_in_the_inputs()
        and a_diameter_bound_follows_from_the_numbers()
        and c1_a2_equivalence()
        and dilation_law_in_the_flow()
        and hit_search_is_semidecision()
        and m1plus_closed_under_dilation()
    )
