"""Leaf b4-a-admission-t3-semidecision: finite models of the T3 semidecision spine.

This program checks, by exact finite exhaustion, the arithmetic of the recursion-theoretic
spines of `b4-a-admission-t3-semidecision.md`: the equivalence between a complete-and-sound
certificate scheme and a dovetail that returns the kind, the dovetail schedule itself, the
logical transfer in the halting obstruction (a decision method composed with a reduction
decides the reduced set), and the finite logic of the non-transfer of the impossibility
(a method for a part of the promise need not be a method for the whole of it). Nothing about
the three-body flow is proved here; the open statements are named `sorry`s on purpose.

Joins made by reading (no program checks them; they are in the markdown file):
- J1. A rational start is coded by a whole number by a fixed computable bijection, so "decidable"
  and "recursively enumerable" make sense on starts and witnesses. Textbook; not proved here.
- J2. A verifier is modelled by its acceptance-time table acc[(j,w)] = t: V_j(x,w) accepts after t
  steps, a missing key is a reject or a loop. This is the step-bounded simulation of a machine
  (a universal machine with fuel), taken as given.
- J3. Soundness (H_S) and disjointness of the answers (H_X) are not modelled; they are hypotheses
  of the dovetail's correctness, named below and in the markdown.
- J4. The finite exhaustion is over all small tables and all small scheme triples, not over all
  machines or all infinite sets. The general claims are the markdown proofs.
- J5. The non-transfer finite model uses a finite promise: a part RAT and the whole DOMAIN. Over a
  finite promise every function can be tabulated, so the model checks the implication structure
  (every whole-promise method is a part method, but not conversely), not any undecidability.
- Sources: the notes read are listed in the markdown file. This program uses no external paper.
  No float run is used; every number here is an exact integer.
"""

from itertools import product

from chemlean import *

# ---------------------------------------------------------- finite model 1: scheme <-> dovetail

KINDS = ("B", "P", "O")
U = (0, 1, 2, 3)
BK = frozenset((0,))
PK = frozenset((1,))
OK = frozenset((2, 3))


def kind(x):
    """The kind of a start in the finite promise U."""
    if x in BK:
        return "B"
    if x in PK:
        return "P"
    return "O"


def all_subsets(items):
    """Every subset of a finite tuple, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


SUBSETS = all_subsets(U)


def scan(A, x):
    """The dovetail's answer for one start: the first kind whose accepted set holds x, else None."""
    for k in KINDS:
        if x in A[k]:
            return k
    return None


@theorem
def a_scheme_equal_to_the_kinds_on_U_dovetails_to_the_kind():
    """Theorem 1, direction (<=). Over all 16**3 triples of accepted sets A_B, A_P, A_O: if each
    accepted set meets the promise U exactly in its kind (A_k n U = k, the finite form of 'k is
    r.e. relative to X'), then the dovetail, scanning B then P then O, halts on every start of U
    and returns its kind."""
    for ab in SUBSETS:
        for ap in SUBSETS:
            for ao in SUBSETS:
                A = {"B": ab, "P": ap, "O": ao}
                want = {k: frozenset(x for x in U if kind(x) == k) for k in KINDS}
                relX = all(A[k] & frozenset(U) == want[k] for k in KINDS)
                if relX and not all(scan(A, x) == kind(x) for x in U):
                    return False
    return True


@theorem
def a_dovetail_that_returns_the_kind_yields_a_scheme_equal_to_the_kinds():
    """Theorem 1, direction (=>). Over all 16**3 triples: if the dovetail returns the kind on every
    start of U, then the sets A'_k = {x : scan(A, x) = k} meet U exactly in k. So the answer sets of
    a correct dovetail are themselves an r.e.-relative-to-X presentation of the three kinds."""
    for ab in SUBSETS:
        for ap in SUBSETS:
            for ao in SUBSETS:
                A = {"B": ab, "P": ap, "O": ao}
                if all(scan(A, x) == kind(x) for x in U):
                    derived = {k: frozenset(x for x in U if scan(A, x) == k) for k in KINDS}
                    if not all(
                        derived[k] & frozenset(U) == frozenset(x for x in U if kind(x) == k)
                        for k in KINDS
                    ):
                        return False
    return True


@theorem
def a_total_decision_function_is_the_only_scheme_equal_to_the_kinds_from_its_own_answers():
    """Theorem 1, converse construction. For every total f: U -> {B, P, O} (3**4 functions), the
    scheme A_k = {x : f(x) = k} meets U exactly in k iff f equals the kind function."""
    for vals in product(KINDS, repeat=len(U)):
        f = dict(zip(U, vals, strict=False))
        A = {k: frozenset(x for x in U if f[x] == k) for k in KINDS}
        want = {k: frozenset(x for x in U if kind(x) == k) for k in KINDS}
        relX = all(A[k] & frozenset(U) == want[k] for k in KINDS)
        is_kind = all(f[x] == kind(x) for x in U)
        if relX != is_kind:
            return False
    return True


@theorem
def two_semideciders_leave_the_third_kind_churning():
    """Remark 3 of t3-necessary / Corollary 1b: with only B and P presented (A_B = B, A_P = P,
    A_O empty) the dovetail never halts on any start of O. Completeness for two kinds is not T3."""
    A = {"B": BK, "P": PK, "O": frozenset()}
    return all(scan(A, x) is None for x in OK) and all(
        scan(A, x) == kind(x) for x in U if kind(x) != "O"
    )


@theorem
def a_complete_but_unsound_scheme_returns_the_wrong_kind():
    """Soundness (H_S) is essential: the scheme that accepts everything for every kind
    (A_k = U) is weakly complete, but the dovetail returns B on every start, so it is wrong on
    the P and O starts. Acceptance of a foreign kind is not the true kind."""
    A = {k: frozenset(U) for k in KINDS}
    return all(scan(A, x) == "B" for x in U) and any(scan(A, x) != kind(x) for x in U)


# ------------------------------------------------------ finite model 2: the dovetail schedule

N = 2  # verifiers
WITS = ("", "0", "1")  # witnesses in shortlex order; |w| is the code length
TIMES = (None, 1, 2, 3)  # None is a reject or a loop
KEYS = tuple((j, w) for j in range(1, N + 1) for w in WITS)
LIMIT = 8  # above every stage that can occur below


def dovetail(acc):
    """First accepted pair in stage order, with its stage; None if no stage up to LIMIT finds
    one."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(N, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def cost(j, w, t):
    """The first stage whose test can see that V_j accepts (x, w) at time t."""
    return max(j, len(w), t)


@theorem
def dovetail_halts_exactly_when_some_pair_accepts():
    """T2 (i), (iii): over all 4**6 acceptance tables, D halts iff at least one pair accepts. A
    looping verifier (a missing key) never causes a halt and never blocks a later one."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        out = dovetail(acc)
        if (out is None) != (len(acc) == 0):
            return False
    return True


@theorem
def halting_stage_is_the_least_max_of_index_length_and_time():
    """The stage at which D returns is min over accepting pairs of max(j, |w|, t), and the pair is
    the first at that stage in the scan order. Over all 4**6 tables."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        if not acc:
            continue
        s_star = min(cost(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != s_star:
            return False
        if cost(out[1], out[2], acc[(out[1], out[2])]) != s_star:
            return False
    return True


@theorem
def a_returned_pair_is_accepted():
    """T2 (ii), schedule part: whatever D returns is an accepted pair. Over all 4**6 tables."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        out = dovetail(acc)
        if out is not None and (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    """The t2 correction: the same shortest accepted witness (empty, length 0) halts at stage 1
    and at stage 3, so no function of the witness length alone bounds the runtime."""
    a = dovetail({(1, ""): 1})
    b = dovetail({(1, ""): 3})
    return a is not None and b is not None and a[0] == 1 and b[0] == 3 and a[2] == b[2] == ""


@theorem
def a_looping_verifier_does_not_delay_a_later_one():
    """'No branch waits for a failed search': V_1 loops on every witness; V_2 accepts the empty
    witness after two steps; D returns V_2's pair."""
    return dovetail({(2, ""): 2}) == (2, 2, "")


# ---------------------------------------------------- finite model 3: the halting transfer

# The image of a halting reduction, kept finite so the logic can be checked exactly. Codes are
# whole numbers; f_toy(n) = 2n lands in the image; even n -> an image start of kind B, odd -> O.


def reduced_set(n):
    """The toy reduced set: the even codes."""
    return n % 2 == 0


def reduction(n):
    """The toy total reduction into the image."""
    return 2 * n


def kind_of_image(y):
    """The kind of an image start: y = 0 mod 4 is B, otherwise O. This is the toy cut of the
    image."""
    return "B" if y % 4 == 0 else "O"


@theorem
def a_decision_method_composed_with_the_reduction_decides_the_reduced_set():
    """Theorem 4 / Proposition 4.1, logical transfer (the undecidability of the reduced set is the
    textbook sorry). If g returns the kind of every image start and n is in S iff reduction(n) has
    kind B, then n -> (g(reduction(n)) == B) is a decision method for S. Checked for n < 200."""
    return all(((kind_of_image(reduction(n)) == "B") == reduced_set(n)) for n in range(200))


# ------------------------------- finite model 4: non-transfer of the impossibility (Thm 6)

# The finite logic of Theorem 6: a function correct on a PART of a finite promise (the "rational
# part") need not be correct on the WHOLE promise. With truekind constant B on the part {0,1} and
# nonconstant on the whole {0,1,2,3}: every whole-promise method is a part method (one function),
# but the constant-B function is a part method that is not a whole-promise method (nine part
# methods). Over a finite promise every method can be tabulated, so this models the implication
# structure only, not any undecidability.

NT_DOMAIN = (0, 1, 2, 3)
NT_RAT = (0, 1)
NT_KIND = {0: "B", 1: "B", 2: "P", 3: "O"}


def nt_correct_on(g, part):
    """Whether the method g returns the true kind on every start of the part."""
    return all(g[x] == NT_KIND[x] for x in part)


@theorem
def a_rational_part_method_need_not_be_a_program_method():
    """Theorem 6, finite logic. Every whole-promise method is a part method; the constant-B
    function is a part method but not a whole-promise method. So 'no whole-promise method' (the
    program-input impossibility) does not forbid a part method (a rational-start method)."""
    fns = [
        dict(zip(NT_DOMAIN, vals, strict=False)) for vals in product(KINDS, repeat=len(NT_DOMAIN))
    ]
    whole = [g for g in fns if nt_correct_on(g, NT_DOMAIN)]
    part = [g for g in fns if nt_correct_on(g, NT_RAT)]
    const_b = {0: "B", 1: "B", 2: "B", 3: "B"}
    every_whole_is_part = all(nt_correct_on(g, NT_RAT) for g in whole)
    part_not_whole = nt_correct_on(const_b, NT_RAT) and not nt_correct_on(const_b, NT_DOMAIN)
    return every_whole_is_part and part_not_whole and len(whole) == 1 and len(part) == 9


# ---------------------------------------------- the open statements, as named sorries


@theorem
def textbook_recursion_theory():
    """K is undecidable; Sigma_1 = r.e.; a set both r.e. and co-r.e. is decidable; a Sigma_2-
    complete set is not Sigma_1; an r.e. set has a finite-witness presentation."""
    return sorry("textbook recursion theory (Post): quoted, no text opened")


@theorem
def flow_size_computable_on_X():
    """J1 of t3-necessary: size(x, t) is a computable real uniformly in x in X, so 'size > R' is
    Sigma_1 rel X and the class table (B in Sigma_2, P in Sigma_2, O in Pi_2) holds. Not used by
    Theorems 1 to 4 here; it is the interface to the class table."""
    return sorry(
        "J1 of t3-necessary / r2-g9-t3-flow-computable: six named sorries there, not re-derived"
    )


@theorem
def H_X_answer_disjointness():
    """H_X: for the repo's kind words, B, P and O are pairwise disjoint and cover the domain. For
    the size-cut this is logic (Proposition 0 in the markdown); for the repo's words it is a read
    join (t2-finite-checkability, section (iv))."""
    return sorry(
        "H_X: disjointness of the answers B, P, O for the repo's kind words; read, not proved"
    )


@theorem
def H_S_verifier_soundness():
    """H_S: whenever V_j accepts (x, w) with x in X, its answer a_j is the true kind of x (t1)."""
    return sorry("H_S: t1 soundness of the verifier list; t1-hypothesis-ledger has open rows")


@theorem
def RED_halting_reduction():
    """(RED): a total computable f with f(M) in X for every M, f(M) in B iff M halts, and f(M) in
    O otherwise. Open; not proved and not refuted."""
    return sorry(
        "RED: a universal machine inside the flow seeded by finite rational data; "
        "open (t3-rational-halting-reduction sections 5, 6)"
    )


@theorem
def program_input_impossibility():
    """Theorem 5: for starts handed over as approximation programs, no method decides the kind on
    X. Note 25 gives a computable-input reduction into X (bounded parameter t_0* in B,
    unbounded-return parameters t_n in O, both in X; the program runs M for j+2 steps), so a
    program-input decision method composed with it decides K. Hand proof, read, not
    machine-checked; its estimates use notes 5, 23 and 24."""
    return sorry("note 25 computable-input reduction into X: hand proof, read, not machine-checked")


@theorem
def RHO_unconditional_hardness():
    """The unconditional rational-start impossibility route: a co-H reduction into a kind
    (Pi_1-hardness) or a Sigma_2-complete set reducing into a kind. Open. The computable-start
    facts (program_input_impossibility) do not supply this (Theorem 6)."""
    return sorry(
        "Pi_1- or Sigma_2-hardness of a kind on rational starts; open (CORE-c4-t3 S4; "
        "t3-bounded-class-coverage-obstruction S4)"
    )


@theorem
def L5prime_P_witness_existence():
    """L5': there is a rational start x of kind P and an invariant real algebraic variety V0
    through x, of codimension at least 2 in the level, with V0 near x inside W^s. Open."""
    return sorry(
        "L5': open (r2-g9-t3-parabolic-witness-L5prime; t2-finite-checkability sections 5.1, 8)"
    )


@theorem
def H0_Mc_no_zariski_dense_rational_orbit():
    """H0(M_c): no rational start of X has its orbit Zariski-dense in its level of all integrals.
    Under Her(M_c) and OC-rel this is equivalent to T3-BV off the standard strata. Open."""
    return sorry("H0(M_c): open (CORE-c4-t3; c4-t3-s2-l6-generic-rational-start-is-zariski-dense)")


@theorem
def T3_coverage_on_X():
    """Completeness of the scheme: every rational x in X has a finite witness of its kind. Open;
    its named forms in the known frames are L5' (P branch) and H0(M_c) (off the strata)."""
    return sorry(
        "T3 coverage: open; L5' plus H0(M_c) in their frames; the general rational case stays open"
    )
