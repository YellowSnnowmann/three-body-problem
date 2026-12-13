from itertools import product

from chemlean import *

# Lemma b4-x-integration-t3-alternative.
#
# T3 (LEAF_B.md, node T3) asks for decidable relations V_B, V_P, V_O on
# (rational start, finite witness), complete and sound on the promise set X,
# for EVERY rational start including those with irrational mutual distances.
#
# This program is the finite-model part of the leaf. It checks, by exhaustive
# search over small universes, the three combinatorial facts the leaf uses:
#
#   M1. T3-for-a-system  <=>  every start of X carries a witness of its own kind
#       (no start of X is unwitnessed). This is the witness-per-start criterion.
#   M2. The maximal semidecision boundary. Over all schemes sound on X, the
#       accepted set for kind K is maximal exactly at A_K = (U \ X) | K, whose
#       trace on X is all of K. A sound scheme is complete for K iff it leaves
#       no point of K unwitnessed; the unwitnessed part is exactly K \ A_K.
#   M3. The lifted-rational gap is non-vacuous. For a proper subset Y of X
#       (Y = lifted-rational starts, X = all rational starts), a scheme that is
#       complete+sound on Y need not be complete on X. So a frame proved only
#       on lifted-rational starts does not settle T3.
#   M4. Soundness on X is strictly weaker than soundness everywhere. There is
#       a scheme sound on X whose accepted set is not inside its kind set.
#       (The finite shadow of the halting toy universe; r.e.-ness is where the
#       infinite version bites, and cannot be modeled in a finite program.)
#
# JOINS MADE BY READING (no program checks them):
#   * t3-necessary-semidecidability Theorem 1 and Corollary 2 (read): T3 for all
#     kinds <=> one decision method on X <=> B, P, O each Sigma_1 rel X.
#     In the finite model "witness exists" is replaced by "x in A_K".
#   * r2-g9-t3-coverage-reduction Theorems A, B and Propositions C, D (read):
#     complete+sound <=> complete+exclusive; soundness off X is free.
#   * c4-t3-s3-l1 Theorem 5 (read): per stratum W with Her(W),
#       T3-BV(W)  <=>  H0(W)  <=>  the hit-or-escape dovetail is total on D(W).
#   * notes/5 section 4, notes/27 sections 4-6 (read by the hardness leaf, not
#     by me): the shift embeddings give program-input hardness only. Sorry
#     `shift_embedding_gives_only_program_input_hardness`.
# Sources read: the leaves named above and LEAF_B.md. Herman (ICM 1998),
# Julliard-Tosel, GMPS, Pila-Wilkie: QUOTED, millions of others NOT READ.
# Nothing here rests on an unread source; the dynamic inputs are named sorries.

KINDS = ("B", "P", "O")
U = frozenset(range(4))  # universe of rational starts; X is any subset of it


def _subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


SUBS = _subsets(4)


def _kinds_of(X):
    """Every partition of X into B, P, O (labels may be empty)."""
    xs = sorted(X)
    for labels in product(KINDS, repeat=len(xs)):
        yield dict(zip(xs, labels, strict=False))


def _schemes():
    """Every triple of accepted sets (A_B, A_P, A_O), arbitrary off X."""
    for A in product(SUBS, repeat=3):
        yield dict(zip(KINDS, A, strict=False))


def _complete(K, a):
    return all(K[k] <= a[k] for k in KINDS)


def _sound(K, a, X):
    return all(a[k] & X <= K[k] for k in KINDS)


def _exclusive(K, a, X):
    return all(not (a[j] & a[k] & X) for j in KINDS for k in KINDS if j < k)


# ---------------------------------------------------------------------------
# M1. T3 for a system equals "no start of X is unwitnessed".
# ---------------------------------------------------------------------------


def _check_m1():
    for X in SUBS:
        for kind in _kinds_of(X):
            K = {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}
            for a in _schemes():
                # a sound scheme is complete iff every x in X is accepted by its
                # own kind: no start of X is unwitnessed.
                unwitnessed = set(x for x in X if x not in a[kind[x]])
                if _sound(K, a, X) and _complete(K, a) != (not unwitnessed):
                    return False
                # A sound scheme is complete iff complete+exclusive (coverage
                # reduction Prop. D), recorded as a cross-check.
                cross = _complete(K, a) != (_complete(K, a) and _exclusive(K, a, X))
                if _sound(K, a, X) and cross:
                    return False
    return True


# ---------------------------------------------------------------------------
# M2. Maximal semidecision boundary.
# ---------------------------------------------------------------------------


def _check_m2():
    for X in SUBS:
        for kind in _kinds_of(X):
            K = {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}
            outside = U - X
            for a in _schemes():
                if not _sound(K, a, X):
                    continue
                # (a) the trace on X of a sound accepted set is inside its kind.
                for k in KINDS:
                    if not (a[k] & X) <= K[k]:
                        return False
                # (b) enlarging A_k to (U \ X) | K[k] stays sound and is
                #     pointwise maximal on X; its trace is all of K[k].
                for k in KINDS:
                    atop = {kk: (a[kk] if kk != k else (outside | K[k])) for kk in KINDS}
                    if not _sound(K, atop, X):
                        return False
                    if atop[k] & X != K[k]:
                        return False
            # (c) the canonical maximal scheme is sound and complete.
            a_max = {k: (outside | K[k]) for k in KINDS}
            if not (_sound(K, a_max, X) and _complete(K, a_max)):
                return False
    return True


# ---------------------------------------------------------------------------
# M3. The lifted-rational gap is non-vacuous.
# ---------------------------------------------------------------------------


def _check_m3():
    # There is a system with a proper subset Y of X and a scheme that is
    # complete+sound on Y but not complete on X.
    X = frozenset({0, 1})
    Y = frozenset({0})  # Y = lifted-rational starts
    kind = {0: "B", 1: "P"}
    K = {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}
    KY = {k: K[k] & Y for k in KINDS}
    a = {"B": frozenset({0}), "P": frozenset(), "O": frozenset()}
    good = (
        _complete(KY, a)
        and _sound(KY, a, Y)
        and not _complete(K, a)  # start 1 in P is unwitnessed on X
    )
    # and the malformed sentence "complete on Y => complete on X" is not a
    # theorem: the counterexample above refutes it.
    return good


# ---------------------------------------------------------------------------
# M4. Soundness on X is strictly weaker than soundness everywhere.
# ---------------------------------------------------------------------------


def _check_m4():
    # Toy universe (the finite shadow of the halting toy of coverage-reduction
    # Theorem B): X = {0,1} is a proper subset of U. A scheme may accept a point
    # off X in A_B; it stays sound on X (soundness only constrains X) but fails
    # soundness everywhere. The infinite version, where B is not r.e., is what
    # forces the two demands apart there; a finite program cannot model r.e.-ness.
    X = frozenset({0, 1})
    kind = {0: "B", 1: "P"}
    K = {k: frozenset(x for x in X if kind[x] == k) for k in KINDS}
    a = {"B": frozenset({0, 3}), "P": frozenset({1}), "O": frozenset()}
    sound_on_X = _sound(K, a, X)
    sound_everywhere = all(a[k] & U <= K[k] for k in KINDS)
    # there is also a scheme sound everywhere: the trivial one.
    a_triv = {k: frozenset(K[k]) for k in KINDS}
    triv_ok = all(a_triv[k] & U <= K[k] for k in KINDS)
    return sound_on_X and (not sound_everywhere) and triv_ok


@theorem
def m1_t3_iff_no_unwitnessed_start():
    """T3 for a finite system iff every start of X carries a witness of its own kind."""
    return _check_m1()


@theorem
def m2_maximal_semidecision_boundary():
    """Over sound schemes, the accepted set for kind K is maximal at (U\\X)|K, trace all of K."""
    return _check_m2()


@theorem
def m3_lifted_rational_gap_nonvacuous():
    """Complete+sound on lifted-rational Y need not be complete on all rational X."""
    return _check_m3()


@theorem
def m4_soundness_on_X_weaker_than_everywhere():
    """A scheme sound on X can fail soundness everywhere (halting toy universe)."""
    return _check_m4()


# ---------------------------------------------------------------------------
# Named gaps. None of these is a finite combinatorial fact, so no program
# carries them. They are the dynamic and arithmetic inputs of the leaf.
# ---------------------------------------------------------------------------


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O (hypothesis J3 of the t3 leaves)."""
    return sorry(
        "chazy_trichotomy_on_X: Chazy classification for E < 0, no hit, no positive-speed escape"
    )


@theorem
def hit_and_escape_searches_are_sigma1():
    """F1 (hit) and F2 (positive-speed escape) are sound and halt under their event."""
    return sorry(
        "hit_and_escape_searches_are_sigma1: read from general_theorem.chem.py, not re-proved"
    )


@theorem
def reduced_herman_on_M_full():
    """Reduced Herman: X n W has empty interior in W, W the level of all integrals."""
    return sorry("reduced_herman_on_M_full: a Herman variant, open; NOT the energy-level question")


@theorem
def h0_Mc():
    """No rational start of X has V_x = M_c (the top stratum's arithmetic open statement)."""
    return sorry("H0(M_c): no rational start of X is Zariski-dense in its level; open")


@theorem
def zariski_dense_rational_start_exists():
    """There is a rational start x in X with V_x = M_c (existence gate of the c4 frame)."""
    return sorry(
        "zariski_dense_rational_start_exists: not known for any single rational start; open"
    )


@theorem
def um_universal_machine_in_flow():
    """There is a computable map M |-> rational start x_M in X with x_M in B iff M never halts."""
    return sorry(
        "UM: a universal machine driven by finite rational data inside the flow; not known"
    )


@theorem
def shift_embedding_gives_only_program_input_hardness():
    """Notes 5 and 27 embed a shift, giving program-input hardness, not UM."""
    return sorry("shift_embedding_gives_only_program_input_hardness: read join, notes 5, 27")


@theorem
def finite_data_cannot_hold_witness_bit():
    """A rational start fixes finitely many symbols; the witness bit is in the infinite tail."""
    return sorry(
        "finite_data_cannot_hold_witness_bit: hand argument, sections 5-6 of the hardness leaf"
    )


@theorem
def all_rational_starts_have_irrational_distance_lifts():
    """Some rational start has irrational mutual distances, so is outside the lifted frame."""
    return sorry(
        "all_rational_starts_have_irrational_distance_lifts: standard, cited; not needed by M3-M4"
    )
