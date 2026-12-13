from itertools import product

from chemlean import *

# Lemma b4-t-termination-b4-hardness-parent-verdict-and-fallback.
#
# The decision between a real counterexample (a hardness reduction => T3 refuted)
# and a positive collapse (the three Sigma_1 schemes => T3 proved, hence D proved
# on X). Finite models only; every genuinely infinite statement is a named sorry,
# kept open on purpose. Nothing is made to pass.
#
# JOINED BY READING (no program checks them):
#   J-TRI.  The Chazy trichotomy X = B u P u O. Hypothesis. Sorry
#           `chazy_trichotomy_on_X`.
#   J-1.    t3-necessary-semidecidability Thm 1 and Cor 2: a decision method for
#           the kind on X exists iff B, P, O are each Sigma_1 rel X. Read in full.
#   J-2.    r2-g9-t3-coverage-reduction Thm A, B and Prop C, D: complete+sound
#           iff complete+exclusive iff the dovetail is total; soundness off X is
#           free; T3 forces each kind Delta_1 rel X. Read in full.
#   J-3.    r2-g9-t3-hardness-or-collapse Thm A (undecidable reduction kills T3),
#           section 2 (the finite-data obstruction; UM open), Thm E (robust
#           schemes miss program points). Read in full.
#   J-4.    b4-a-admission-t3-coverage-or-hardness Thm 1 to 6: the fork is only
#           T3 or not-T3; a reduction is a sufficient, not necessary, witness of
#           not-T3; the abstract frame is silent. Read in full.
#   J-5.    r2-g9-t3-rational-points-on-thin-sets Thm B, C: the zero-measure
#           correction. Read.
#   J-6.    t1-hypothesis-ledger: the soundness statement S+ that D needs (the
#           strong form, with the clearance rows). Read (status).
# Sources read in full: t3-necessary-semidecidability, r2-g9-t3-coverage-reduction,
#   r2-g9-t3-hardness-or-collapse, t3-negative-energy-zero-measure-exceptional-set,
#   t3-rational-halting-reduction, b4-a-admission-t3-coverage-or-hardness,
#   b4-x-integration-t3-alternative, CORE-c4-t3.md, LEAF_B.md T rows, CONTINUE.md.
# Quoted, NOT read: Herman (ICM 1998), Julliard-Tosel, Moore 1990, Smith 2006,
#   Cardona-Miranda-Peralta-Salas-Presas 2021, Pila-Wilkie, GMPS, Alekseev,
#   Khinchin. Nothing below rests on them.
# No float run.

KINDS = ("B", "P", "O")
U = range(4)
SUBS = [frozenset(i for i in U if m >> i & 1) for m in range(1 << len(U))]


def complete_on_X(X, kind, a):
    """Every x in X is accepted by its own kind."""
    return all(x in a[kind[x]] for x in X)


def sound_on_X(X, kind, a):
    """Every x in X accepted by kind k really has kind k."""
    for k in KINDS:
        for x in a[k]:
            if x in X and kind[x] != k:
                return False
    return True


def exclusive_on_X(X, a):
    """No x in X is accepted by two kinds."""
    for j in KINDS:
        for k in KINDS:
            if j < k and (a[j] & a[k] & X):
                return False
    return True


def dovetail_decides(X, kind, a):
    """On every x in X the lockstep search returns exactly its kind."""
    for x in X:
        hits = [k for k in KINDS if x in a[k]]
        if len(hits) != 1 or hits[0] != kind[x]:
            return False
    return True


def verdict_scan():
    """Over every promise X on 4 points, every trichotomy of X and every triple of
    accepted sets (arbitrary off X): T3 (complete+sound) iff complete+exclusive iff
    the dovetail decides; and not-T3 iff some start is unwitnessed or accepted by a
    foreign kind."""
    n = 0
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            for A in product(SUBS, repeat=3):
                a = dict(zip(KINDS, A, strict=False))
                complete = complete_on_X(X, kind, a)
                sound = sound_on_X(X, kind, a)
                t3 = complete and sound
                # (1) T3  iff  complete + exclusive  (Prop C, D)
                if t3 != (complete and exclusive_on_X(X, a)):
                    return False
                # (2) T3  iff  the dovetail decides on X  (Thm A, 1 => 3)
                if t3 != dovetail_decides(X, kind, a):
                    return False
                # (3) the two failure modes are exactly not-complete and not-sound
                unwitnessed = any(x not in a[kind[x]] for x in X)
                foreign = any(x in a[k] and kind[x] != k for k in KINDS for x in X)
                if (not t3) != (unwitnessed or foreign):
                    return False
                n += 1
    return n > 0


def boundary_scan():
    """The pointwise-maximal sound accepted set for kind k is A_k = (U \\ X) u K,
    whose trace on X is exactly K; every sound scheme is contained in it on X."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            Amax = {k: (frozenset(U) - X) | frozenset(x for x in xs if kind[x] == k) for k in KINDS}
            if not sound_on_X(X, kind, Amax):
                return False
            for k in KINDS:
                Kk = frozenset(x for x in xs if kind[x] == k)
                if (Amax[k] & X) != Kk:
                    return False
            # containment: any sound scheme for k accepts on X only inside K
            for A in SUBS:
                a = {j: frozenset() for j in KINDS}
                a[k] = A
                if sound_on_X(X, kind, a) and (A & X) - Kk:
                    return False
    return True


def collapsing_map_cannot_transfer():
    """A total map f that sends indices of different S-status to the same kind
    collapses the distinction, so no decider read through f can decide S."""
    kind = {0: "B", 1: "B", 2: "B", 3: "B"}  # collapse: all B

    def f(n):
        return 0  # constant into B

    def S(n):
        return n % 2 == 0  # evens, in the toy

    def g(x):
        return kind[x]  # any decider on X

    # g(f(n)) is constant, so it cannot equal S(n) for all n
    const = {g(f(n)) for n in range(8)}
    decides = len(const) == 1 and all((g(f(n)) == "B") == S(n) for n in range(8))
    return (not decides) and all(g(f(n)) == g(f(0)) for n in range(8))


def reduction_transfers_decidability():
    """Toy (Thm A of hardness-or-collapse, forward direction): a faithful total
    reduction f of an index set S onto kind B, read through any decider g on X,
    decides S. Here f = identity and S = the evens = B."""
    kind = {0: "B", 1: "P", 2: "B", 3: "P"}

    def f(n):
        return n

    def S(n):
        return n % 2 == 0

    def g(x):
        return kind[x]

    return all((S(n)) == (g(f(n)) == "B") for n in range(len(U)))


@theorem
def verdict_is_exhaustive_and_disjoint():
    """Over every finite promise, T3 holds exactly when complete+sound, exactly
    when the dovetail decides; and not-T3 has exactly the two failure modes. So the
    verdict is one of T3 / not-T3, with nothing between."""
    return verdict_scan()


@theorem
def maximal_semidecision_boundary():
    """The pointwise-maximal sound accepted set for kind k is (U\\X) u K, sound on
    X with trace K; every sound scheme stays inside it on X."""
    return boundary_scan()


@theorem
def a_collapsing_reduction_transfers_nothing():
    """A reduction that is not faithful (two S-statuses sent to one kind) decides
    no index set through the kinds."""
    return collapsing_map_cannot_transfer()


@theorem
def a_faithful_reduction_transfers_decidability():
    """A faithful total reduction read through a decider on X decides the index
    set (the transfer used by the refutation horn)."""
    return reduction_transfers_decidability()


# ---- The named open statements, kept open on purpose (no cases replace them). ----


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O."""
    return sorry("chazy_trichotomy_on_X: hypothesis J-TRI, Chazy classification for E < 0")


@theorem
def witness_search_is_semidecision():
    """exists w V(x,w), V decidable, is semi-decided by running w = 0, 1, 2, ..."""
    return sorry(
        "witness_search_is_semidecision: textbook equivalence Sigma_1 = r.e. (J-2); "
        "the finite model uses accepted sets instead of witnesses"
    )


@theorem
def textbook_recursion_theory():
    """Post's theorem; H undecidable; Sigma_1 = r.e.; a set both r.e. and co-r.e.
    is decidable; a Sigma_2-complete set is not Sigma_1."""
    return sorry("textbook_recursion_theory: quoted from memory, no text opened (J-4)")


@theorem
def t3_coverage_three_sigma1():
    """Horn P: B, P, O each have a decidable complete+sound witness scheme on X
    (equivalently a total decision method on X). Open; not proved, not refuted."""
    return sorry(
        "t3_coverage_three_sigma1: the positive horn. Needs a witness for every "
        "rational start of X, including starts with irrational mutual distances; "
        "not proved, not refuted"
    )


@theorem
def um_universal_machine_in_flow():
    """Horn R: a total computable map M -> x_M of Turing-machine codes to rational
    starts in X with x_M in B iff M never halts (UM). Open; not proved."""
    return sorry(
        "um_universal_machine_in_flow: needs a universal machine inside the flow "
        "driven by finite rational data; no source supplies it; not proved"
    )


@theorem
def finite_data_cannot_hold_witness_bit():
    """The known shift embeddings carry the halting bit on an infinite tape; a
    rational start is finite, and a total reduction halts, so the distinguishing
    bit is never in the finite data. Hand argument; not proved here."""
    return sorry(
        "finite_data_cannot_hold_witness_bit: hand obstruction, hardness-or-collapse "
        "section 2 and t3-rational-halting-reduction Remark 3; not a proof"
    )


@theorem
def abstract_frame_is_silent():
    """The three definitions, the partition and the upper classes Sigma_2/Sigma_2/
    Pi_2 do not decide the fork: both T3 and a hard kind meet them. Hand (T6)."""
    return sorry(
        "abstract_frame_is_silent: T6 of b4-a-admission; the deciding input is the "
        "arithmetic of the three-body flow, not measure, category or order (J-4)"
    )


@theorem
def reduced_herman_on_M_full():
    """The c4 obstruction's hypothesis: Herman on the level of all integrals, not
    the quoted energy-level question. Open; a variant, not the named problem."""
    return sorry(
        "reduced_herman_on_M_full: the variant used by c4-t3-s1-l3; open, and not "
        "implied by the energy-level question"
    )


@theorem
def h0_Mc_and_zariski_dense_start_gate():
    """The vacuity gate: H0(M_c) (no rational start of X has V_x = M_c) and its
    negation (an explicit Zariski-dense rational start). Both open."""
    return sorry(
        "h0_Mc_and_zariski_dense_start_gate: the two sides of the c4 gate; both "
        "open; the conditional obstruction is empty unless the negation holds"
    )
