"""Lemma b4-x-integration-effective-t2-t3 (nodes T2 and T3 of LEAF_B.md).

x-integration residual IDs r83 (t2 dovetail), r84 (t2 finite check / the four
encodings), r85 (t3 necessity) and r86 (coverage), from B-NONH-AUDIT.md section 11.

This pass makes three corrections to the earlier reduction, and the program carries the
finite cores of all three:

  (i)  J3 (the trichotomy X = B u P u O) and H_X (B, P, O pairwise disjoint) are NOT
       open dynamical hypotheses.  With B, P, O defined by the limsup and liminf of the
       size -- B: limsup finite; O: limsup infinite and liminf finite; P: liminf infinite
       -- they are the three cases of that function, exhaustive and disjoint for every
       set of starts, with no dynamics.  (t3-necessary-semidecidability section 3: "they
       partition X by logic, with no dynamics"; r2-g9-t3-chazy-partition sections 2, 8.)
       Theorems below prove the case split and the partition on a finite model.  The
       earlier leaf had them as two of its open sorries; they are removed.
  (ii) t2's L5' as quoted ("is there a rational start of kind P and a variety ...") is
       mis-quantified (r2-g9-t3-parabolic-witness-L5prime section 0(a)): existence of one
       P witness is necessary for T3 for P only given Q1, and is not sufficient.  T3 for P
       holds iff every rational P point is thin, i.e. it fails iff some rational x of kind
       P has dim V_x >= n-2.  The finite model below exhibits the gap; the two open inputs
       are named (Q1, completeness).
  (iii) The textbook recursion-theory join "a step-bounded simulation is decidable" is
       an elementary construction (walk the finite transition table for s steps), not a
       paper; a finite shadow of it is proved below and it is listed as a hand join.

The program is the finite-model part of the leaf.  It checks, by exhaustive exact search
over small universes and by exact Fraction arithmetic and the prover:

  A. T2 dovetail schedule (r83): the step-bounded dovetailed search halts exactly when
     some pair accepts; the halting stage is the least cost index max(j, |w|, t); the
     returned pair is accepted; a looping search does not delay another; and, with H_S
     (soundness) and H_X (at most one true answer), every accepted pair carries the same
     answer.  A two-answer model without H_X is exhibited, so H_X is needed.
  B. T2 four finite encodings (r84): each encoding's acceptance is a total, decidable
     exact test -- D1 a validated Taylor step encloses an exact translation flow;
     D2 polynomial first-integral, Darboux and barrier identities over Q, for all states;
     D3 a vector barrier (a Metzler triangular model keeps non-negativity on a grid);
     D4 a closed graph of boxes bounds the diameter.
  C. The box-and-variety dichotomy (Theorem 5 of t2-finite-checkability), finite core:
     an invariant answer set, a verifier uniform on T = Y n V0 with T inside the answer
     set, gives a preimage inside the answer set; a full box around an accepted point
     puts that point in the (relative) interior of the answer set.
  D. T3 necessity and the coverage reduction (r85, r86): over finite systems, a total
     decision method on X exists iff each of B, P, O is Sigma_1 relative to X; and a
     scheme is complete+sound on X iff complete+exclusive, either giving the dovetail.
     Plus (new) the order-theoretic split J3 and disjointness H_X, and the finite model
     of the L5' mis-quantification.
  E. Effective thresholds on the soundness side only: a computable majorant of a
     monotone threshold gives a decidable sound test; over a finite grid the two
     notions coincide; completeness needs no modulus (a least witness exists).
  F. (new) A step-bounded simulation on a finite machine is a total decidable test.

Joins made by reading, checked by no program here (the markdown lists them in full):
  * A step-bounded simulation walks a finite transition table for s steps, so it is a
    total decidable test; Sigma_1 is r.e. by definition; a set both r.e. and co-r.e. is
    decidable.  Elementary construction, NOT a paper.
  * Interval inclusion, Picard-Lindelof, the Taylor remainder and the Metzler comparison
    (t2 L1, D3; Moore, Lohner, Neumaier) are the soundness of the four encodings.
  * t2-finite-checkability-of-witnesses Theorems 1, 3, 4, 5, 6, Prop 4.1 (read): the
    soundness of the four encodings, the total cost of V, and the dichotomy.
  * t2-dovetail-semidecision (read): the schedule and the two inputs H_S, H_X.
  * t3-necessary-semidecidability Theorem 1 (read); r2-g9-t3-coverage-reduction
    Theorems A, B and Propositions C, D (read); r2-g9-t3-chazy-partition (read).
  * r2-g9-t3-parabolic-witness-L5prime section 0(a), 8 (read): the corrected L5'.
  * Q_P and Q_T (quoted, NOT read): named sorry.  H_O, completeness, Q1: named sorries.

No float literal and no float comparison is used; every number is an exact Fraction or an
integer, or a prover claim.  No source beyond the repository was read for this program.
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

KINDS = ("B", "P", "O")


def subsets_of(items):
    items = list(items)
    return [
        frozenset(items[i] for i in range(len(items)) if m >> i & 1) for m in range(1 << len(items))
    ]


# =====================================================================================
# A. The dovetail schedule (r83)
# =====================================================================================

N = 2
WITS = ("", "0", "1")  # code lengths 0, 1, 1
TIMES = (None, 1, 2, 3)
KEYS = [(j, w) for j in range(1, N + 1) for w in WITS]
LIMIT = 9  # larger than any stage that can occur below


def dovetail(acc):
    """First accepted pair found in stage order, with its stage; None if none by LIMIT."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(N, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def cost_index(j, w, t):
    return max(j, len(w), t)


def all_tables():
    for row in product(TIMES, repeat=len(KEYS)):
        yield {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}


@theorem
def dovetail_halts_exactly_when_some_pair_accepts():
    """(i) and (iii): over all 4**6 tables, D halts iff some pair accepts."""
    return all((dovetail(acc) is None) == (len(acc) == 0) for acc in all_tables())


@theorem
def halting_stage_is_the_least_cost_index():
    """The stage D returns at is min over accepting pairs of max(j, |w|, t), and the pair
    returned at that stage has that cost. Over all 4**6 tables."""
    for acc in all_tables():
        if not acc:
            continue
        s_star = min(cost_index(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != s_star:
            return False
        if cost_index(out[1], out[2], acc[(out[1], out[2])]) != s_star:
            return False
    return True


@theorem
def returned_pair_is_accepted():
    """Whatever D returns is an accepted pair. Over all 4**6 tables."""
    for acc in all_tables():
        out = dovetail(acc)
        if out is not None and (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def a_looping_search_does_not_delay_another():
    """V_1 loops on every witness (no key); V_2 accepts the empty witness at stage 2. D
    still returns V_2's pair, so a failed search never blocks a succeeding one."""
    return dovetail({(2, ""): 2}) == (2, 2, "")


@theorem
def soundness_and_one_true_answer_force_one_returned_answer():
    """H_S + H_X model. Each V_j is tagged ans[j]; a start has a set `true` of true answers.
    Acceptance gives ans[j] in `true` (H_S). If at most one answer is true (H_X, the
    disjointness of the answers on the domain), then every accepted pair carries the same
    answer, so the returned answer does not depend on the scan order."""
    for ans in product(KINDS, repeat=N):
        for true in subsets_of(KINDS):
            for acc in all_tables():
                hs = all(ans[j - 1] in true for (j, w) in acc)
                hx = len(true) <= 1
                if hs and hx and len({ans[j - 1] for (j, w) in acc}) > 1:
                    return False
    return True


@theorem
def without_disjointness_two_answers_can_be_returned():
    """H_X is not optional. `true = {B, P}`, V_1 answers B and V_2 answers P, both accept:
    two accepted pairs carry two different answers."""
    ans = ("B", "P")
    true = frozenset({"B", "P"})
    acc = {(1, ""): 1, (2, ""): 1}
    hs = all(ans[j - 1] in true for (j, w) in acc)
    two = len({ans[j - 1] for (j, w) in acc}) == 2
    return hs and two and (not (len(true) <= 1))


# =====================================================================================
# B. The four finite encodings (r84)
# =====================================================================================

# --- exact rational intervals -------------------------------------------------------


def iv(a, b=None):
    return (Rat(a), Rat(a if b is None else b))


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iinside(a, b):
    return b[0] <= a[0] and a[1] <= b[1]


def istr(a, b):
    return b[0] < a[0] and a[1] < b[1]


def iwidth(a):
    return a[1] - a[0]


# D1. A validated step: the translation flow y' = 1 has Taylor coefficients a_0 = Y0 and
# a_k = 1 for k = 1, a_k = 0 for k >= 2. One step of step length h then gives the exact
# image Y0 + h, enclosure and a priori box included.


@theorem
def d1_a_validated_step_is_an_exact_enclosure_for_the_translation_flow():
    """For every small rational interval Y0 and every h > 0, the one-step box [lo + h,
    hi + h] contains the true image {y0 + h} of every y0 in Y0, and when the a priori box
    Yhat strictly contains Y0 + [0, h] the (P) condition of Theorem 1 holds. Exact."""
    for lo in range(-3, 4):
        for hi in range(lo, 4):
            for h in (Rat(1, 4), Rat(1, 3), Rat(1, 2), Rat(1)):
                Y0 = iv(lo, hi)
                Y1 = iadd(Y0, iv(h, h))
                for y0 in range(lo, hi + 1):
                    if not (Y1[0] <= Rat(y0) + h <= Y1[1]):
                        return False
                Yhat = iv(lo - 1, hi + 1 + h)
                if not (istr(iadd(Y0, iv(0, h)), Yhat) and iinside(Y1, Yhat)):
                    return False
    return True


# D2. The lifted two-body field is polynomial; a first integral, a Darboux identity and a
# barrier identity are single identities over Q, decidable by expanding polynomials.

_xx, _yy, _uu, _ww, _ss = [unknown(n) for n in ("x", "y", "u", "w", "s")]
_rates = {
    "x": _uu,
    "y": _ww,
    "u": -_xx * _ss**3,
    "w": -_yy * _ss**3,
    "s": -(_ss**3) * (_xx * _uu + _yy * _ww),
}


def _lie(partials):
    return sum(p * _rates[v] for v, p in partials)


@theorem
def d2_the_energy_is_a_first_integral():
    """E = (u^2 + w^2)/2 - s has L E = 0 identically. A finite identity for all time."""
    return show(_lie([("u", _uu), ("w", _ww), ("s", -1)]) == 0)


@theorem
def d2_the_distance_constraint_is_a_darboux_polynomial():
    """g = s^2 (x^2 + y^2) - 1 has L g = -2 s^2 (x u + y w) g identically; so g = 0 at
    t = 0 stays 0, which is the lift constraint for all time. Exact identity."""
    g = _ss**2 * (_xx**2 + _yy**2) - 1
    gd = _lie(
        [
            ("x", 2 * _ss**2 * _xx),
            ("y", 2 * _ss**2 * _yy),
            ("s", 2 * _ss * (_xx**2 + _yy**2)),
        ]
    )
    return show(gd == -2 * _ss**2 * (_xx * _uu + _yy * _ww) * g)


_bar_x = unknown("bar_x")


@theorem
def d2_a_one_dimensional_barrier_identity():
    """A vector-barrier row: for the field x' = -x, g = x^2 has L g = -2 g, i.e.
    kappa = 2 >= 0 and sigma = 0. g(x0) >= 0 gives g >= 0 for all forward time. Exact."""
    with given(_bar_x >= 0):
        return show(2 * _bar_x * (-_bar_x) == -2 * (_bar_x**2))


# D3. A barrier by the Metzler comparison (Theorem 3 of t2). Model: v' = A v + s with
# every off-diagonal A_ij >= 0 and s >= 0; the eigenvector v(0) >= 0 stays >= 0. One
# explicit forward-Euler step of the shifted system (A + c I >= 0 entrywise) is checked
# to keep non-negativity on a finite grid.


def _barrier_step(A, s, c, h, v):
    n = len(v)
    return [
        v[i] + h * (sum((A[i][j] + (c if i == j else 0)) * v[j] for j in range(n)) + s[i])
        for i in range(n)
    ]


@theorem
def d3_the_metzler_step_keeps_non_negativity_on_a_grid():
    """For the two-dimensional system with off-diagonal entries 0 or 1 and diagonal -3,
    shift c = 3, h in {1/4, 1/2}, and sources s >= 0, one step of v -> v + h((A+cI)v + s)
    keeps v >= 0 whenever v >= 0. Finite grid, exact Fractions."""
    A = [[-3, 1], [1, -3]]
    ok = True
    for v0 in range(0, 4):
        for v1 in range(0, 4):
            for s0 in range(0, 3):
                for s1 in range(0, 3):
                    for h in (Rat(1, 4), Rat(1, 2)):
                        v = _barrier_step(A, [s0, s1], 3, h, [Rat(v0), Rat(v1)])
                        ok = ok and all(x >= 0 for x in v)
    return ok


# D4. A closed graph of boxes: intervals Z_j and, for each j, a chain of total time tau_j
# that contracts Z_j inward and whose end box lies in the union of the Z_k. Then
# iterating the chain keeps every start in the union, and the diameter over one cycle is
# the largest box width.


def _contract(start, tau):
    """Model of a validated contracting chain: the image is the inner interval."""
    return (start[0] + tau, start[1] - tau)


def _covered(intervals, end):
    return any(iinside(end, box) for box in intervals)


@theorem
def d4_a_closed_graph_of_boxes_bounds_the_diameter():
    """Boxes Z_0 = [0, 4], Z_1 = [1, 2]; the chain from Z_0 contracts to [1, 3] inside
    Z_0, and the chain from Z_1 is the identity inside Z_1. Each end box lies in the
    union, so every start stays in the union, whose width 4 is the diameter bound; an
    expanding chain would leave the union. Exact over these two boxes."""
    Z = [iv(0, 4), iv(1, 2)]
    chain = [(0, Rat(1)), (1, Rat(0))]
    maxwidth = max(iwidth(box) for box in Z)
    ok = maxwidth == 4
    for idx, tau in chain:
        box = Z[idx]
        end = _contract(box, tau)
        ok = ok and _covered(Z, end) and iwidth(end) <= iwidth(box)
    # an expanding chain leaves the union: a step outward from Z_0 gives [-1, 5]
    stray = (Z[0][0] - 1, Z[0][1] + 1)
    return ok and (not _covered(Z, stray))


# =====================================================================================
# C. The box-and-variety dichotomy, finite core (Theorem 5)
# =====================================================================================

UNIV = (0, 1, 2, 3)


def _perms(items):
    if len(items) <= 1:
        yield tuple(items)
        return
    for i, x in enumerate(items):
        rest = items[:i] + items[i + 1 :]
        for tail in _perms(rest):
            yield (x, *tail)


@theorem
def dichotomy_preimage_of_a_uniform_verdict_is_inside_the_answer():
    """Universe of four starts; Phi_t is a permutation (a bijection on the finite model).
    The answer set A_a is flow invariant (Phi(A_a) = A_a). If a verifier is uniform on
    T = Y n V0 and T is inside A_a, then the preimage of T is inside A_a. Over every
    permutation, every invariant A_a and every T inside A_a."""
    for perm in _perms(list(UNIV)):
        phi = dict(zip(UNIV, perm, strict=False))
        for A in subsets_of(UNIV):
            if {phi[x] for x in A} != set(A):  # Phi(A_a) = A_a (flow invariance)
                continue
            for T in subsets_of(UNIV):
                if not T <= A:
                    continue
                pre = {x for x in UNIV if phi[x] in T}
                if not pre <= set(A):
                    return False
    return True


@theorem
def dichotomy_a_full_box_puts_the_point_in_the_interior():
    """(b) finite core on a line grid: a neighbourhood of x is {x-1, x, x+1} n U. If the
    neighbourhood of x is inside the box Y and Y is inside the answer set A, then the
    neighbourhood of x is inside A, so x is interior to A (relative to the line)."""
    grid = tuple(range(0, 9))

    def neigh(x):
        return {p for p in grid if abs(p - x) <= 1}

    ok = True
    for a in range(0, 9):
        for b in range(a, 9):
            Y = {p for p in grid if a <= p <= b}
            for x in grid:
                if not neigh(x) <= Y:
                    continue
                for A in subsets_of(grid):
                    if not Y <= A:
                        continue
                    if not neigh(x) <= A:
                        ok = False
    return ok


# =====================================================================================
# D. T3 necessity and the coverage reduction (r85, r86)
# =====================================================================================


def _labelings(X):
    xs = sorted(X)
    for labels in product(KINDS, repeat=len(xs)):
        yield dict(zip(xs, labels, strict=False))


def _split(kind, X):
    return {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}


def _sum_triples():
    for A in product(subsets_of(UNIV), repeat=3):
        yield dict(zip(KINDS, A, strict=False))


@theorem
def t3_necessity_decision_method_iff_each_kind_is_sigma1():
    """Over every promise X, every trichotomy of X and every scheme: a total correct
    decision method on X exists iff each kind K equals X n A_K for its accepted set A_K
    (Sigma_1 relative to X). Both directions are checked exhaustively on four points."""
    for X in subsets_of(UNIV):
        for kind in _labelings(X):
            K = _split(kind, X)
            for a in _sum_triples():
                sigma1 = all(K[k] == (set(X) & set(a[k])) for k in KINDS)
                # the dovetail returns the unique kind whose accepted set holds x;
                # it decides X iff exactly one kind holds at every x in X.
                decides = all([k for k in KINDS if x in a[k]] == [kind[x]] for x in X)
                if sigma1 and not decides:
                    return False
                if decides and not sigma1:
                    return False
    return True


@theorem
def coverage_reduction_complete_sound_iff_complete_exclusive():
    """Over every promise X, trichotomy and scheme: complete+sound on X iff
    complete+exclusive on X; and either implies the dovetail decides X."""
    for X in subsets_of(UNIV):
        for kind in _labelings(X):
            K = _split(kind, X)
            for a in _sum_triples():
                complete = all(K[k] <= a[k] for k in KINDS)
                sound = all(set(a[k]) & set(X) <= K[k] for k in KINDS)
                exclusive = all(
                    not (set(a[j]) & set(a[k]) & set(X)) for j in KINDS for k in KINDS if j < k
                )
                if (complete and sound) != (complete and exclusive):
                    return False
                if complete and sound:
                    decides = all([k for k in KINDS if x in a[k]] == [kind[x]] for x in X)
                    if not decides:
                        return False
    return True


@theorem
def soundness_on_x_alone_is_weaker_than_soundness_everywhere():
    """A scheme sound on the promise X may fail soundness everywhere (the finite shadow of
    the halting toy universe of r2-g9-t3-coverage-reduction Theorem B)."""
    X = frozenset({0, 1})
    kind = {0: "B", 1: "P"}
    K = _split(kind, X)
    a = {"B": frozenset({0, 3}), "P": frozenset({1}), "O": frozenset()}
    on_x = all(set(a[k]) & set(X) <= K[k] for k in KINDS)
    everywhere = all(set(a[k]) & set(UNIV) <= K[k] for k in KINDS)
    trivial = {k: K[k] for k in KINDS}
    triv_ok = all(set(trivial[k]) & set(UNIV) <= K[k] for k in KINDS)
    return on_x and (not everywhere) and triv_ok


# =====================================================================================
# D2. J3 and H_X are order theory, not dynamics (correction i)
# =====================================================================================

# The size s(t) is a function of t >= 0 with values in [0, infinity].  Its limsup and
# liminf are in [0, infinity] with liminf <= limsup.  The three kinds are the three cases
# (r2-g9-t3-chazy-partition section 2):
#     B: limsup s < infinity                  (bounded)
#     O: limsup s = infinity, liminf s < infinity   (unbounded with returns)
#     P: liminf s = infinity                  (the size escapes)
# The profile of a start is the pair (limsup finite?, liminf finite?).

FATE_PROFILES = ((True, True), (False, True), (False, False))


def kind_of_profile(profile):
    """The kind of a size whose (limsup finite?, liminf finite?) profile is `profile`."""
    sup_finite, inf_finite = profile
    if sup_finite:
        return "B"
    return "O" if inf_finite else "P"


@theorem
def the_size_trichotomy_has_exactly_three_cases():
    """liminf <= limsup, so of the four (limsup-finite, liminf-finite) profiles the pair
    (finite limsup, infinite liminf) is impossible; the three remaining profiles are
    exactly B, O, P. No dynamics is used: this is the case split of the limsup/liminf of
    one function (r2-g9-t3-chazy-partition section 2, `the_cover_is_the_case_split`)."""
    all_four = list(product((True, False), repeat=2))
    possible = [p for p in all_four if not (p[0] and not p[1])]
    return possible == list(FATE_PROFILES) and [kind_of_profile(p) for p in FATE_PROFILES] == [
        "B",
        "O",
        "P",
    ]


@theorem
def j3_and_hx_hold_by_definition():
    """For every finite universe of starts, each carrying a size profile from the three
    possibilities, the three kind-sets (the preimages of B, O, P) are pairwise disjoint and
    cover the universe.  So the Chazy trichotomy J3 (X = B u P u O) and the disjointness
    H_X hold for EVERY set of starts, as soon as B, P, O are defined by the limsup/liminf
    of the size, with no dynamical input (t3-necessary-semidecidability section 3: "they
    partition X by logic, with no dynamics"; r2-g9-t3-chazy-partition section 8: "J3 ...
    holds on X").  This discharges the two sorries J3 and H_X of the earlier leaf."""
    for n in range(0, 6):
        for profiles in product(FATE_PROFILES, repeat=n):
            kind = {i: kind_of_profile(p) for i, p in enumerate(profiles)}
            sets = {k: frozenset(i for i in kind if kind[i] == k) for k in KINDS}
            univ = frozenset(range(n))
            cover = frozenset().union(*sets.values()) == univ
            disjoint = all(not (sets[j] & sets[k]) for j in KINDS for k in KINDS if j < k)
            if not (cover and disjoint):
                return False
    return True


@theorem
def one_p_witness_is_not_completeness_for_p():
    """Finite model of the correction in r2-g9-t3-parabolic-witness-L5prime section 0(a):
    t2's L5' asks only that SOME rational start of kind P has a witness, but T3 for P needs
    that EVERY one does.  Let P be a finite set of kind-P starts and W the subset that has
    a witness.  'Some P start has a witness' (t2's L5') is `W nonempty`; 'T3 for P'
    (completeness) is `W = P`.  Over all subsets W of a three-point P: completeness always
    gives existence, but there is a W with existence true and completeness false, so the
    two differ.  Hence the earlier leaf's L5' (existence of one witness) is not the
    completeness obligation, and 'no L5' => T3 fails for P' needs Q1 as well."""
    P = frozenset({0, 1, 2})
    ok = True
    saw_gap = False
    for W in subsets_of(P):
        existence = len(W) > 0
        completeness = W == P
        if completeness and not existence:
            ok = False
        if existence and not completeness:
            saw_gap = True
    return ok and saw_gap


# =====================================================================================
# E. Effective thresholds, soundness side only
# =====================================================================================

DELTAS = (Rat(0), Rat(1), Rat(2), Rat(3))


def _monotone_W(level):
    """A monotone conclusion W(d, delta) = (delta >= level). level is delta*(d)."""

    def W(delta):
        return delta >= level

    return W


@theorem
def e1_a_computable_majorant_gives_a_decidable_sound_test():
    """Data d has threshold delta*(d) and a majorant rho(d) computed in `steps(d)` steps
    (the model step counts). V(d, delta, n) holds iff n >= steps(d) and rho(d) <= delta:
    a finite, decidable test carrying its fuel. V implies the conclusion W(d, delta), and
    for every d some (delta, n) passes (delta = rho(d), n = steps(d)). Exact over the
    finite grid of thresholds and step counts."""
    DS = (0, 1)
    steps = {0: 1, 1: 2}
    for levels in product(DELTAS, repeat=len(DS)):
        rho = {0: levels[0], 1: levels[1]}
        for d in DS:
            for delta in DELTAS:
                for n in (0, 1, 2, 3):
                    V = (n >= steps[d]) and (rho[d] <= delta)
                    W = delta >= levels[d]
                    if V and not W:
                        return False
            passes = any(
                (n >= steps[d]) and (rho[d] <= delta) and (delta >= levels[d])
                for delta in DELTAS
                for n in (0, 1, 2, 3)
            )
            if not passes:
                return False
    return True


@theorem
def e2_no_free_lunch_the_two_notions_coincide():
    """Over two data points d0, d1 with thresholds in DELTAS, over every table rho and
    every table R: (i) if rho(d) >= delta*(d), then R(d, delta) := (rho(d) <= delta) is a
    sound recogniser with a passing delta for each d; (ii) conversely a sound recogniser
    with a passing delta for each d gives rho(d) := least passing delta, and rho(d) >=
    delta*(d). Both directions checked exhaustively. The finite shadow of Theorem 2."""
    DS = (0, 1)
    for levels in product(DELTAS, repeat=len(DS)):
        lev = {0: levels[0], 1: levels[1]}
        W = {d: _monotone_W(lev[d]) for d in DS}
        for rho in product(DELTAS, repeat=len(DS)):
            rhoM = {0: rho[0], 1: rho[1]}
            if not all(rhoM[d] >= lev[d] for d in DS):
                continue
            R = {(d, delta): (rhoM[d] <= delta) for d in DS for delta in DELTAS}
            if not (
                all((not R[(d, delta)]) or W[d](delta) for d in DS for delta in DELTAS)
                and all(any(R[(d, delta)] for delta in DELTAS) for d in DS)
            ):
                return False
        keys = [(d, delta) for d in DS for delta in DELTAS]
        for row in product((True, False), repeat=len(keys)):
            Rt = dict(zip(keys, row, strict=False))
            sound = all((not Rt[(d, delta)]) or W[d](delta) for d in DS for delta in DELTAS)
            passing = all(any(Rt[(d, delta)] for delta in DELTAS) for d in DS)
            if sound and passing:
                rhoM = {d: min(delta for delta in DELTAS if Rt[(d, delta)]) for d in DS}
                if not all(rhoM[d] >= lev[d] for d in DS):
                    return False
    return True


@theorem
def e3_completeness_needs_no_modulus():
    """A decidable V with a witness for every x in K has a computable witness function:
    take the least witness in a fixed order. Finite model over a small witness grid; no
    modulus on the size of w is used."""
    V = {(0, 0): False, (0, 1): True, (1, 0): True, (1, 1): True}
    order = [0, 1]
    for x in (0, 1):
        if not any(V[(x, w)] for w in order):
            return False
        least = min(w for w in order if V[(x, w)])
        if not V[(x, least)]:
            return False
    return True


# =====================================================================================
# F. A step-bounded simulation is decidable (correction iii, the textbook join)
# =====================================================================================


def _simulate(transition, accept, start_state, s):
    """Run a finite-state machine for at most s steps.  Total: a loop of length s.  Returns
    (state reached, whether an accepting state was seen within s steps)."""
    state = start_state
    if accept[state]:
        return state, True
    for _ in range(s):
        state = transition[state]
        if accept[state]:
            return state, True
    return state, False


@theorem
def accepts_within_s_steps_is_decidable():
    """Finite shadow of the join 'a step-bounded simulation is decidable'.  Over every
    two-state machine (a total transition map with an accepting set), every start state and
    every fuel s <= 6, the loop _simulate terminates and returns a definite answer, and a
    longer fuel never turns an acceptance into a non-acceptance.  The general statement is
    the same finite loop for any machine: it reads the finite transition table, so
    'V accepts on (x, w) within s steps' is a total decidable predicate of
    (machine, x, w, s).  This is the elementary construction the earlier leaf quoted from
    Rogers; nothing rests on a paper."""
    states = (0, 1)
    accept_sets = list(subsets_of(states))
    transitions = [
        dict(zip(states, perm, strict=False)) for perm in product(states, repeat=len(states))
    ]
    ok = True
    for tr in transitions:
        for acc in accept_sets:
            accept = {q: (q in acc) for q in states}
            for start in states:
                for s in range(0, 7):
                    _, hit = _simulate(tr, accept, start, s)
                    _, hit_more = _simulate(tr, accept, start, s + 1)
                    if hit and not hit_more:
                        ok = False
    return ok


# =====================================================================================
# Named open and interface inputs (no finite program can carry them)
# =====================================================================================


@theorem
def hs_soundness_of_every_verifier():
    """H_S: acceptance of (x, w) by V_j implies the true kind of x. This is the T1
    soundness join, which b4-x-integration-verifier-ledger reduces to L, K, Rt, Z, E, W, C.
    It is the interface to the T1 (ledger) fleet and is not owned here."""
    return sorry("H_S: soundness of the verifier list; the T1 ledger obligations L,K,Rt,Z,E,W,C")


@theorem
def the_four_encodings_are_sound():
    """The soundness of D1 (t2 Theorem 1), D2 (identity), D3 (t2 Theorem 3) and D4
    (t2 Theorem 4), read from t2-finite-checkability-of-witnesses, which proves them up to
    the textbook steps J2, J3, J4 (Taylor remainder, Picard-Lindelof, interval inclusion)
    and the Metzler comparison D3."""
    return sorry("the_four_encodings_are_sound: t2 Thms 1,3,4 and steps J2,J3,J4,L1,D3 (read)")


@theorem
def qp_qt_parabolic_infinity():
    """Q_P (the parabolically escaping set is a real analytic hypersurface) and Q_T (its
    stable and unstable manifolds meet transversally). Quoted (McGehee; Robinson;
    Baldoma-Fontich-Martin; Moeckel; GMPS), NOT read. t2 Theorems 7 and 8 rest on them, and
    so does the codimension>=2 necessity for a P witness."""
    return sorry("Q_P, Q_T: parabolic infinity, quoted not read")


@theorem
def h_o_empty_interior_of_the_oscillatory_set():
    """H_O: A_O has empty interior. Open (the Kolmogorov-Alekseev measure question). Under
    it the robust F_O format accepts nothing (t2 Theorem 9); a non-robust O witness is
    needed for completeness for O."""
    return sorry("H_O: empty interior of A_O; open; not known for any rational start")


@theorem
def completeness_of_the_scheme_on_x():
    """T3's open half: for each kind K a decidable V_K with every x in K having a witness.
    It splits per kind. For P it is the corrected L5' of r2-g9-t3-parabolic-witness-L5prime
    section 8: T3 for P holds iff every rational P point is thin (dim V_x <= n-3), i.e. T3
    for P fails iff some rational x of kind P has dim V_x >= n-2. This is vacuous if P has
    no rational point; Q1 (below) is that prior question. NOT t2's sentence 'there is a
    witness'. For O it needs a non-robust witness (H_O); for B it is open off the Kepler and
    homographic strata (CORE-c4-t3)."""
    return sorry(
        "completeness_of_the_scheme_on_X: every x in each kind has a witness; OPEN (CORE-c4-t3)"
    )


@theorem
def kind_p_has_a_rational_point():
    """Q1 of r2-g9-t3-parabolic-witness-L5prime section 8: kind P has a rational start. If
    not, T3 for P is vacuous. Open; no arithmetic obstruction decides it (Proposition 7
    and Lemma 8 there show neither a polynomial equation nor a measure argument settles
    it)."""
    return sorry("kind_p_has_a_rational_point: Q1; OPEN")
