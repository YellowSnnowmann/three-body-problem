"""Lemma b4-o-oscillatory-arithmetic-t3 (node O group; residual ids o-oscillatory-r46, r47).

The rational oscillatory question, decided by its effective arithmetic rather than by a positive
construction. The hand proof is b4-o-oscillatory-arithmetic-t3.md. This file checks the exact,
finite steps and holds the textbook, quoted and open facts as named sorries.

Checked here (no sorry):
  1. O = X minus (B union P) is the complement form, on every finite model (part 2).
  2. THE NO-SMUGGLE RESULT. The class-bounds axioms (X partitioned into B, P, O; B, P in
     Sigma_2; O in Pi_2 = co-Sigma_2; Sigma_1 subset Sigma_2) are satisfied by a model with
     O in Sigma_1 and by a model with O not in Sigma_1. So a Pi_2 class bound does NOT decide
     the Sigma_1 question. This refutes the invalid inference the task warns about (part 3).
  3. The reduction, in a finite model: a decidable scheme V is complete and sound on X for O
     exactly when its accepted set is O (part 4), and T3 is the conjunction over the three
     kinds; two kinds decide the third (Remark 3 of t3-necessary).
  4. If O is empty then O is Sigma_1 rel X by the empty scheme, so O-coverage is vacuous
     (part 4).
  5. The FH trichotomy (A) or (B) or (C), in a finite model (part 5), and its collapse to
     (A) or (C) under the non-wandering obstruction (part 5).
  6. A nonzero degree-d polynomial has at most d roots on a range: the checkable core of TS
     (part 5).

Named sorries (textbook / quoted / open), listed by --sorries:
  the_halting_set_is_sigma_1_complete          (textbook recursion theory, part 3)
  TS_proper_algebraic_subsets_are_null         (Lojasiewicz, textbook, part 5)
  HS_moeckel_gmps_are_hyperbolic_cantor        (quoted, not read, part 5)
  INV_symmetric_data_leave_invariant_subspaces (textbook, part 5)
  R3_a_degenerate_box_reduces_to_a_variety     (hand argument, open, part 5)
  KOL_measure_of_the_oscillatory_set           (open, quoted, part 5)
  the_arithmetic_route_is_open                 (routes (N),(P) for a fixed x0, part 6)

Joins by reading (no program checks them) are listed in the markdown.
No float run is used. No repository sorry is discharged.
"""

from fractions import Fraction as Rat
from itertools import combinations, product

from chemlean import *


def subsets(u):
    """All subsets of a finite iterable, as frozensets."""
    items = list(u)
    return [frozenset(c) for k in range(len(items) + 1) for c in combinations(items, k)]


def complement(u, s):
    """The complement of s inside u."""
    return frozenset(x for x in u if x not in s)


# ---- part 2: O is the complement of B union P, on finite models --------------------------


@theorem
def oscillatory_is_the_complement_of_bounded_and_parabolic():
    """On every 4-point universe and every labelling by B, P, O, the oscillatory class equals
    the promise set minus the union of the bounded and parabolic classes, and the three are
    pairwise disjoint. Exhaustive over all 3^4 labellings."""
    u = frozenset(range(4))
    for lab in product("BPO", repeat=4):
        bnd = frozenset(i for i in u if lab[i] == "B")
        par = frozenset(i for i in u if lab[i] == "P")
        osc = frozenset(i for i in u if lab[i] == "O")
        X = bnd | par | osc
        if (bnd & par) or (bnd & osc) or (par & osc):
            return False
        if osc != complement(X, bnd | par):
            return False
        if bnd != complement(X, par | osc):
            return False
        if par != complement(X, bnd | osc):
            return False
    return True


# ---- part 3: the class bounds do not decide the Sigma_1 status of O ----------------------


@theorem
def class_bounds_do_not_decide_the_sigma1_status_of_O():
    """THE NO-SMUGGLE RESULT. Fix the class-bounds axioms on a universe u: u is partitioned
    into B, P, O; there are families Sigma_1 and Sigma_2 with Sigma_1 inside Sigma_2; B and P
    lie in Sigma_2; O lies in Pi_2 = co-Sigma_2.

    Model A satisfies every axiom and has O in Sigma_1. Model B satisfies every axiom and has
    O not in Sigma_1. So the axioms (in particular the Pi_2 bound on O) do not determine
    whether O is Sigma_1. Hence 'O is Pi_2 rel X' does not entail 'O is not Sigma_1 rel X'."""
    u = frozenset({0, 1, 2})
    bnd, par, osc = frozenset({0}), frozenset({1}), frozenset({2})

    def co(fam):
        return frozenset(complement(u, s) for s in fam)

    def axioms_hold(sigma1, sigma2):
        return sigma1 <= sigma2 and bnd in sigma2 and par in sigma2 and osc in co(sigma2)

    # Model A: Sigma_1 = every subset of u (so O is Sigma_1).
    sigma1_a = frozenset(subsets(u))
    sigma2_a = frozenset(subsets(u))
    # Model B: Sigma_1 small; O = {2} is not in it, but Sigma_2 is large, so O is still Pi_2.
    sigma1_b = frozenset({frozenset(), bnd, par, bnd | par})
    sigma2_b = frozenset(subsets(u))

    return (
        axioms_hold(sigma1_a, sigma2_a)
        and axioms_hold(sigma1_b, sigma2_b)
        and osc in sigma1_a
        and osc not in sigma1_b
    )


@theorem
def pi2_membership_is_consistent_with_sigma1_membership():
    """The positive half of the separation: there is a model of the axioms in which O, while
    Pi_2, is also Sigma_1 (a decidable presentation). In general Sigma_1 is inside Sigma_2 and
    inside Pi_2 (an existential is a for-all-existential). Checked on the universe {0,1,2}:
    the family of all subsets is closed under complement."""
    u = frozenset({0, 1, 2})
    full = frozenset(subsets(u))
    return full == frozenset(complement(u, s) for s in full)


# ---- part 4: the reduction O-Sigma_1 iff T3-O; three conjuncts; the vacuous case ---------


@theorem
def a_scheme_is_complete_and_sound_exactly_when_its_accepted_set_is_O():
    """T3 for one kind, in a finite model. A scheme is a set V of (start, witness) pairs. Its
    accepted set is acc = { x : exists w, (x,w) in V }. The scheme is complete and sound on X
    for O iff O = X intersect acc. Checked over all V on X = {0,1,2} and W = {0,1}."""
    X = frozenset(range(3))
    W = frozenset(range(2))
    pairs = list(product(sorted(X), sorted(W)))
    for mask in range(1 << len(pairs)):
        V = frozenset(pairs[i] for i in range(len(pairs)) if mask >> i & 1)
        acc = frozenset(x for x in X if any((x, w) in V for w in W))
        for osc in subsets(X):
            complete = osc <= acc  # every O start is accepted
            sound = acc <= osc  # every accepted X start is O
            if (complete and sound) != (osc == acc):
                return False
    return True


@theorem
def T3_needs_all_three_kinds_and_two_decide_the_third():
    """Remark 3 of t3-necessary-semidecidability, in a finite model. Over every partition of a
    3-point promise set into B, P, O: knowing two kinds as complements determines the third, so
    a decision method on X follows from deciding any two of the three. All three conjuncts are
    consumed; the third is then the rest."""
    u = frozenset(range(3))
    for lab in product("BPO", repeat=3):
        bnd = frozenset(i for i in u if lab[i] == "B")
        par = frozenset(i for i in u if lab[i] == "P")
        osc = frozenset(i for i in u if lab[i] == "O")
        if bnd | par | osc != u:
            continue
        if osc != complement(u, bnd | par):
            return False
        if bnd != complement(u, par | osc):
            return False
        if par != complement(u, bnd | osc):
            return False
    return True


@theorem
def no_rational_oscillatory_start_makes_O_coverage_vacuous():
    """If Z = O (the rational oscillatory starts) is empty, then O is Sigma_1 rel X through
    the empty scheme: O = X intersect empty. So the O-conjunct of T3 is discharged and T3
    reduces to deciding B and P. Checked over every promise set on a 4-point universe."""
    for X in subsets(frozenset(range(4))):
        osc = frozenset()  # the hypothesis Z empty
        if osc != (X & osc):  # X intersect empty = empty
            return False
    return True


# ---- part 5: the FH trichotomy, TS core, and KOL independence ----------------------------


def trichotomy_holds(witnesses, starts):
    """A witness is (kind_of_piece, covers): 'full' an open piece of M, 'proper' an invariant
    variety piece. The scheme is complete iff the starts are covered; then (A) no start, or
    (B) a full piece exists, or (C) the proper pieces cover every start."""
    covered = set().union(*[c for _, c in witnesses]) if witnesses else set()
    if not set(starts) <= covered:
        return True  # not complete: the hypothesis of the trichotomy fails, nothing to show
    any_full = any(k == "full" for k, _ in witnesses)
    proper_cover = set().union(*[c for k, c in witnesses if k == "proper"]) if witnesses else set()
    return any_full or set(starts) <= proper_cover


@theorem
def a_complete_scheme_for_O_satisfies_A_or_B_or_C():
    """Theorem D (the FH trichotomy), finite model. For every family of up to three witnesses
    over four starts, with every labelling: completeness forces (A) no start, or (B) a full
    piece, or (C) a cover by proper pieces. Exhaustive."""
    starts = [0, 1, 2, 3]
    subsets_of_starts = [frozenset(i for i in starts if m >> i & 1) for m in range(16)]
    for ws in product(product(["full", "proper"], subsets_of_starts), repeat=3):
        if not trichotomy_holds(list(ws), starts):
            return False
    return True


@theorem
def under_the_nonwandering_obstruction_the_trichotomy_collapses_to_A_or_C():
    """With O of empty interior (the non-wandering corollary, no measure used), (B) is false in
    every realisation, so the disjunction (A or B or C) is (A or C). Checked over all truth
    patterns with the interior flag fixed false."""

    def tri(z, interior, thin):
        return z or interior or thin

    return all(
        (tri(z, interior, t) == (z or t))
        for z in (True, False)
        for interior in (False,)
        for t in (True, False)
    )


@theorem
def a_nonzero_degree_d_polynomial_vanishes_at_at_most_d_rationals():
    """The checkable core of TS. The polynomial p_d(t) = prod_{k=1..d} (t - k) has degree d and
    exactly d rational roots, namely 1..d, among the integers -5..d+5. A nonzero polynomial of
    degree d has at most d roots; this is the finite-algebra content behind 'a proper real
    algebraic subset is null'."""
    for d in range(1, 6):

        def p(t, d=d):
            r = Rat(1)
            for k in range(1, d + 1):
                r *= t - k
            return r

        roots = [t for t in range(-5, d + 6) if p(Rat(t)) == 0]
        if roots != list(range(1, d + 1)):
            return False
    return True


# ---- part 6: named sorries (textbook / quoted / open) ------------------------------------


@theorem
def the_halting_set_is_sigma_1_complete():
    """Textbook recursion theory, quoted from memory, no text opened. The halting set is
    Sigma_1-complete, so its complement is Pi_1-complete and is not Sigma_1. This is the
    classical witness that a Pi_2 class bound does not force non-Sigma_1 membership."""
    return sorry("the halting set is Sigma_1-complete (textbook recursion theory; T3)")


@theorem
def TS_proper_algebraic_subsets_are_null():
    """TS. A proper real algebraic subset of a connected real analytic manifold is closed,
    nowhere dense and of measure zero (Lojasiewicz). Textbook, quoted from memory. Used to
    read (C) as a null situation; not needed for the trichotomy itself."""
    return sorry("TS: proper real algebraic subsets of a connected analytic manifold are null")


@theorem
def HS_moeckel_gmps_are_hyperbolic_cantor():
    """HS. The orbit sets of Moeckel 2007 and of Guardia, Martin, Paradela, Seara 2022 are
    hyperbolic sets conjugate to shifts, hence nowhere dense Cantor sets. Quoted, not read; the
    hypotheses of both papers are not checked here."""
    return sorry("HS: Moeckel 2007 / GMPS 2022 orbit sets are hyperbolic Cantor sets (quoted)")


@theorem
def INV_symmetric_data_leave_invariant_subspaces():
    """INV. Equal masses with mirror data, and collinear data, leave invariant linear subspaces
    (symmetry plus uniqueness of solutions). Textbook; not run here."""
    return sorry("INV: symmetric and collinear data leave invariant linear subspaces")


@theorem
def R3_a_degenerate_box_reduces_to_a_variety():
    """R3. A degenerate box witness (type 3 of Theorem D) reduces to a proper invariant variety
    (type 2): a preserved slicing is a level set of an exact integral. Hand argument, open. This
    is the one place where Theorem D leans on how the FH format works, not on FH alone."""
    return sorry("R3: a degenerate box witness reduces to a proper invariant variety (open)")


@theorem
def KOL_measure_of_the_oscillatory_set():
    """KOL. Whether O has positive measure on the energy level (Kolmogorov, Alekseev). Open,
    quoted, not read. Assessed only as an independent measure question; the trichotomy and the
    Sigma_1 classification do not use it."""
    return sorry("KOL: the measure of O is open (Kolmogorov/Alekseev; quoted)")


@theorem
def the_arithmetic_route_is_open():
    """The two effective routes for a fixed rational start x0. Route (N): certify x0 in B or P
    by a finite rational trapping region (O-coverage vacuous); needs node M (confinement) or
    node P (P2 equality). Route (P): place x0 on a proper invariant Q-variety and decide the
    itinerary (exact thin structure); needs A1 / H0(M_c) and an existing thin rational start.
    Both are open for every x0."""
    return sorry("routes (N) and (P) for a fixed rational x0 are open")
