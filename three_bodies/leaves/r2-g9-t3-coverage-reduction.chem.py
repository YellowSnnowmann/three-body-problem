from itertools import product

from chemlean import *

# Lemma r2-g9-t3-coverage-reduction: finite model of the reduction of T3 to
# three Sigma_1 presentations relative to X, with soundness on X only.
#
# JOINS BY READING (no program checks them):
#   J3. The Chazy trichotomy: X is the disjoint union of B, P, O. It is the
#       hypothesis. Sorry `chazy_trichotomy_on_X`.
#   J5. "There is w with V(x,w), V decidable" is the same as "a program halts
#       on x" (run w = 0, 1, 2, ...). Textbook, not run here. The finite model
#       below uses accepted sets in place of witnesses. Sorry
#       `witness_search_is_semidecision`.
# Sources: three_bodies/leaves/t3-necessary-semidecidability.md Theorem 1 and
# Corollary 2 (read); LEAF_B.md T3 row (read). Textbook dovetailing, quoted.

KINDS = ("B", "P", "O")
U = range(4)  # universe of starts; X is any subset of it


def subsets(n):
    return [frozenset(i for i in range(4) if m >> i & 1) for m in range(1 << n)]


SUBS = subsets(4)


def run():
    """Check the equivalences over every promise X, every trichotomy of X and
    every triple of accepted sets (A_B, A_P, A_O), accepted sets arbitrary off X."""
    n_cases = 0
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels))
            K = {k: frozenset(x for x in xs if kind[x] == k) for k in KINDS}
            for A in product(SUBS, repeat=3):
                a = dict(zip(KINDS, A))
                complete = all(K[k] <= a[k] for k in KINDS)
                sound = all(a[k] & X <= K[k] for k in KINDS)
                exclusive = all(
                    not (a[j] & a[k] & X) for j in KINDS for k in KINDS if j < k
                )
                # Dovetail: on x in X, output the unique kind whose set accepts.
                def dove(x):
                    hits = [k for k in KINDS if x in a[k]]
                    return hits[0] if len(hits) == 1 else None

                decides = all(dove(x) == kind[x] for x in xs)
                # (1) complete and sound  <=>  complete and exclusive
                if (complete and sound) != (complete and exclusive):
                    return False
                # (2) complete and sound  =>  the dovetail decides on X
                if complete and sound and not decides:
                    return False
                n_cases += 1
            # (4) from a decision method f (any total function on X, answers in
            #     KINDS, correct) the sets {x : f(x) = k} are complete and sound.
            f = dict(kind)
            a = {k: frozenset(x for x in xs if f[x] == k) for k in KINDS}
            if not all(K[k] <= a[k] and a[k] & X <= K[k] for k in KINDS):
                return False
    return n_cases > 0


# Soundness on X alone is needed and is enough; accepting off X is free.
# One concrete case: a set that accepts everything off X.
X0 = frozenset({0, 1})
kind0 = {0: "B", 1: "P"}
a0 = {"B": frozenset({0, 2, 3}), "P": frozenset({1, 2, 3}), "O": frozenset({2})}
assert all(a0[k] & X0 == frozenset(x for x in X0 if kind0[x] == k) for k in KINDS)

# Without cover, completeness fails to produce totality: no claim is made, but
# the model shows the dovetail can fail to halt when a start has no kind.
# (The statement of the lemma assumes the cover.)


@theorem
def finite_model_of_coverage_reduction():
    """All promises, trichotomies and accepted-set triples on 4 points: complete+sound
    iff complete+exclusive; either gives a dovetail that decides on X; a decision
    method gives complete and sound sets."""
    return run()


@theorem
def chazy_trichotomy_on_X():
    """X is the disjoint union of B, P, O."""
    return sorry("chazy_trichotomy_on_X: hypothesis J3, Chazy classification for E < 0")


@theorem
def witness_search_is_semidecision():
    """exists w V(x,w) with V decidable is semi-decided by running w = 0, 1, 2, ..."""
    return sorry(
        "witness_search_is_semidecision: textbook equivalence of Sigma_1 and "
        "r.e. (J5); the finite model uses accepted sets instead of witnesses"
    )
