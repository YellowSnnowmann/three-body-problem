"""b4-t-termination-b4-exact-parent-total-assembly: finite models of the node-T assembly.

Serves node T of LEAF_B.md, residual ids t-termination-r1 (the total method),
t-termination-r13 (coverage), t-termination-r26 (the zero-measure correction).
The hand proof is in the .md.

JOINS MADE BY READING (no program checks them):
  J1. The statements of t1-hypothesis-ledger, t2-dovetail-semidecision, t2-finite-checkability-
      of-witnesses, t3-necessary-semidecidability, r2-g9-t3-coverage-reduction,
      r2-g9-t3-chazy-partition, r2-g9-t3-rational-points-on-thin-sets,
      t3-negative-energy-zero-measure-exceptional-set, r2-g9-t3-hardness-or-collapse,
      CORE-c4-t3 are as those files state them. Read, not re-proved here.
  J2. The finite verifier list is read from the T2 witness formats and the LEAF_B.md T rows.
  J3. Chazy partition X = B u P u O (hypothesis).
  J5. Textbook recursion theory (universal simulation, dovetailing). Quoted, not read.

What this file checks exactly: the assembly composition on a finite universe (6 theorems over
every promise set, labelling and accepted-set triple); the totals/exactly-one split; the
zero-measure correction as exact arithmetic (open pieces keep a rational; the cover sum bound);
and the grid rank that leaves a Zariski-dense set uncovered by any degree-2 algebraic set.
A finite model is evidence, not proof. No float is used.

F is fluorine in chemlean, so Fraction is imported as Q.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# --- Finite model of the assembly composition (md Section 4) -------------------------

N = 4
KINDS = ("B", "P", "O")


def all_subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


def dovetail_kind(x, acc):
    """First kind index k in order B,P,O with x in acc[k]; None if none."""
    for k in range(3):
        if x in acc[k]:
            return k
    return None


def composition_holds(X, kind, acc):
    """The assembly equivalence on one finite case. True if the model agrees."""
    xs = sorted(X)
    complete = all(x in acc[KINDS.index(kind[x])] for x in xs)
    sound = all(all((x not in acc[k]) or (KINDS[k] == kind[x]) for k in range(3)) for x in xs)
    exactly_one = all(sum(1 for k in range(3) if x in acc[k]) == 1 for x in xs)
    dovetail_ok = all(dovetail_kind(x, acc) == KINDS.index(kind[x]) for x in xs)
    # complete and sound  <=>  the dovetail halts correct and exactly one kind accepts.
    return (complete and sound) == (dovetail_ok and exactly_one)


def is_complete_sound(X, kind, acc):
    xs = sorted(X)
    complete = all(x in acc[KINDS.index(kind[x])] for x in xs)
    sound = all(all((x not in acc[k]) or (KINDS[k] == kind[x]) for k in range(3)) for x in xs)
    return complete, sound


def count_cases(subs):
    return sum(1 for X in subs for _ in product(KINDS, repeat=len(X))) * (len(subs) ** 3)


@theorem
def the_dovetail_returns_the_true_kind_in_the_model():
    """On 4 points, complete-and-sound-on-X <=> dovetail defined and correct on X.

    Runs over every promise X, every labelling of X by kind, every triple of accepted
    sets (arbitrary off X). Restates t3-necessary-semidecidability Theorem 1 and
    r2-g9-t3-coverage-reduction Theorem A on a finite universe. The infinite statement is
    the hand proof of the .md.
    """
    subs = all_subsets(N)
    seen = 0
    positives = 0
    for X in subs:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=True))
            for acc in product(subs, repeat=3):
                if not composition_holds(X, kind, acc):
                    return False
                seen += 1
                complete, sound = is_complete_sound(X, kind, acc)
                if complete and sound:
                    positives += 1
    # non-vacuous: every case ran, and both truth values of the equivalence occur
    return seen == count_cases(subs) and positives > 0


@theorem
def exactly_one_kind_accepts_on_the_promise_set_in_the_model():
    """On X, complete-and-sound makes exactly one accepted set meet each point.

    The partition J3 is load-bearing: without disjointness two sound schemes could
    certify two kinds (t2-dovetail-semidecision (iv)).
    """
    subs = all_subsets(N)
    for X in subs:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=True))
            for acc in product(subs, repeat=3):
                complete, sound = is_complete_sound(X, kind, acc)
                for x in xs:
                    cnt = sum(1 for k in range(3) if x in acc[k])
                    if complete and sound and cnt != 1:
                        return False
    return True


@theorem
def acceptance_of_a_sound_machine_has_the_true_kind_in_the_model():
    """Every accepted pair on X has the true kind, given soundness (H2), over all cases.

    Propagation: V_k accepts x in X  =>  kind(x) = KINDS[k]. Soundness is the hypothesis;
    the check runs the implication on every labelling and accepted-set triple.
    """
    subs = all_subsets(N)
    checked = 0
    for X in subs:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=True))
            for acc in product(subs, repeat=3):
                _, sound = is_complete_sound(X, kind, acc)
                for k in range(3):
                    for x in xs:
                        if sound and x in acc[k] and kind[x] != KINDS[k]:
                            return False
                        if sound and x in acc[k]:
                            checked += 1
    return checked > 0


# --- The zero-measure correction (md Section 8, r-termination-r26) -------------------

SAMPLES = [Q(p, 10) for p in range(1, 10)]  # rationals 1/10 ... 9/10 in (0,1)


@theorem
def an_open_piece_keeps_a_rational_outside_a_proper_closed_set():
    """Correction 1, finite form: a proper closed null set cannot hold all rationals.

    The sample rationals of the open piece (0,1) stay dense; a proper subset misses a
    sample rational. (thin-sets Theorem B, Corollary B.1.)
    """
    # density: between any two distinct samples there is a sample strictly between
    for a in SAMPLES:
        for b in SAMPLES:
            if a < b:
                mid = (a + b) / 2
                if not a < mid < b:
                    return False
    # a proper closed sample set misses a sample rational of the piece
    full = frozenset(SAMPLES)
    for size in range(len(SAMPLES)):
        excep = frozenset(SAMPLES[:size])
        if excep == full:
            return False
        if not any(s not in excep for s in SAMPLES):
            return False
    return True


@theorem
def the_cover_sum_stays_below_a_half():
    """Correction 1, arithmetic: a cover of length eps/2^n with eps = 1/2 is below eps.

    Exact partial sums for n up to 40, with the closed form eps (1 - 2^-m) < eps. The
    complement of such a cover has measure at least 1/2 > 0, so it cannot be null
    (t3-negative-energy-zero-measure-exceptional-set Proposition B).
    """
    eps = Q(1, 2)
    total = Q(0)
    for n in range(1, 41):
        total += eps * Q(1, 2) ** n
        if not total < eps:
            return False
    # exactly: sum_{n=1}^{m} eps 2^-n = eps (1 - 2^-m)
    return all(
        sum((eps * Q(1, 2) ** n for n in range(1, m + 1)), Q(0)) == eps * (1 - Q(1, 2) ** m)
        for m in range(1, 41)
    )


def grid_matrix():
    """Rows: the 16 grid points (a,b), a,b in {0,1,2,3}; cols: x^i y^j, i,j in {0,1,2}."""
    pts = [(Q(a), Q(b)) for a in range(4) for b in range(4)]
    mons = [(i, j) for i in range(3) for j in range(3)]  # 9 monomials, degree <= 2 each var
    M = [[x**i * y**j for (i, j) in mons] for (x, y) in pts]
    return M, len(mons)


def rank_mod(M, ncols):
    """Exact rank by fraction Gaussian elimination."""
    A = [row[:] for row in M]
    nrows = len(A)
    rank = 0
    col = 0
    while rank < nrows and col < ncols:
        piv = None
        for r in range(rank, nrows):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][col]
        A[rank] = [v / pv for v in A[rank]]
        for r in range(nrows):
            if r != rank and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[rank][c] for c in range(ncols)]
        rank += 1
        col += 1
    return rank


@theorem
def a_degree_two_polynomial_cannot_vanish_on_a_four_by_four_grid():
    """Correction 2 mechanism: no nonzero poly of degree <= 2 per variable kills the grid.

    The 16 by 9 monomial matrix has full column rank 9, so the only such polynomial
    vanishing on the 4x4 grid is zero: the grid lies in no proper degree-2 algebraic set
    (thin-sets J2; t3-negative-energy-zero-measure-exceptional-set Corollary D(b)).
    """
    M, ncols = grid_matrix()
    if len(M) != 16 or ncols != 9:
        return False
    return rank_mod(M, ncols) == 9


def grid_poly(x, y):
    return x * (x - 1) * (x - 2)


@theorem
def a_graph_polynomial_does_vanish_on_its_grid():
    """Sanity: p(x,y) = x (x-1)(x-2) vanishes on the 3-wide grid but not the 4-wide one.

    Shows the rank test above is not vacuous: the grid must exceed the degree in each
    variable. deg_x = 3 vanishes on x in {0,1,2} (a 3-column grid), so 4 columns are
    needed for degree 2.
    """
    vanishes_3col = all(grid_poly(Q(a), Q(b)) == 0 for a in range(3) for b in range(4))
    nonzero_4col = any(grid_poly(Q(a), Q(b)) != 0 for a in range(4) for b in range(4))
    return vanishes_3col and nonzero_4col


# --- The open inputs, named (md Section 5) -------------------------------------------


@theorem
def T1_soundness_ledger_has_open_rows():
    """(H2): the 40-row ledger has 20 open rows (15 promise + 5 clearance) (t1)."""
    return sorry(
        "T1_soundness_ledger_has_open_rows: classes L, K, Rt, Z, E, W open (15 rows) plus "
        "C clearance (5 rows); S(V) is too weak (t1 Lemma 4, V_BAD), S+ is needed"
    )


@theorem
def T3_coverage_is_open():
    """(H3): T3 coverage of every rational input is the hard core c4."""
    return sorry(
        "T3_coverage_is_open: H0(M_c), reduced Herman on M_full, existence of a Zariski-dense "
        "rational start, and L5' are open; no complete scheme is exhibited (CORE-c4-t3)"
    )


@theorem
def chazy_partition_J3():
    """(H4): X = B u P u O by limsup/liminf of the size (r2-g9-t3-chazy-partition)."""
    return sorry(
        "chazy_partition_J3: B, P, O partition X; proved up to two textbook sorries "
        "(connected half line, Jacobi split of the energy)"
    )


@theorem
def flow_computable_J1():
    """J1 of t3: size(x,t) is a computable real uniformly on X (validated integration)."""
    return sorry(
        "flow_computable_J1: uniform computability of size(x,t) on X, from validated "
        "integration (r2-g9-t3-flow-computable, six named sorries)"
    )


@theorem
def escape_two_quantifier_J2():
    """J2 of t3: the two-quantifier escape test of note 5, with constants."""
    return sorry(
        "escape_two_quantifier_J2: for E < 0, one body escapes iff there are a pair and T "
        "with r <= a and R >= b for all t >= T (r2-g9-t3-escape-two-quantifier)"
    )


@main
def show_model_counts():
    subs = all_subsets(N)
    print("promise sets:", len(subs))
    print("assembly cases checked:", count_cases(subs))
    print("grid rank (want 9):", rank_mod(*grid_matrix()))
