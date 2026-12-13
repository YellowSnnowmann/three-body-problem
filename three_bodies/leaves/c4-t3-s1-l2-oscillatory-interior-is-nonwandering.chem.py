"""Leaf c4-t3-s1-l2: an open set of NOHIT states with a bounded return is non-wandering.

What the program shows (exact, no float): finite toy checks of the one counting step that the
hand proof uses, and the failure of the route the leaf text suggested.
  1. Exhaustive: for every permutation T of 6 points, every W, K: if W is T0-wandering over a window
     (T^k W misses W for T0 < k < N), then sum_{n<N} |{y in W : T^n y in K}| <= (T0 + 1) |K|.
     This is the bounded multiplicity count of the .md (section 3, step 3).
  2. Plain Poincare for one finite set is not enough: translation on Z, A = {0}, never returns,
     although A has finite measure. (So "a.e. point of U_R is recurrent" needs the count above.)
Everything that is the real argument is a named `sorry`, listed at the foot. The hand proof is in
the .md next to this file.

Joins by reading (no program checks them):
  J-L. Liouville: the 3-body flow keeps the Liouville measure of the level. Textbook, NOT read.
  J-R. The level has no critical point (q . grad U = -U). Hand, from c2-m1-c1 (read).
  J-K. {gap >= d, size <= R} on the level is compact (momenta bounded by E + U <= E + C/d). Hand.
  J-S. Speed bound on gap >= d, so size moves by at most c(d) in unit time. Hand.
  J-T. Time change of Herman's flow. Hand, from c2-m1-c1 section 6; bounded rate needed.
  J-H. Herman ICM 1998, 7.3: the question only, seen in snippets, NOT read. Nothing rests on it.
  J-P. t2 Theorem 7 (P has empty interior; also needs mu(P) = 0 for the corollary): quoted.
"""

from itertools import combinations, permutations

from chemlean import *


def image(perm, S):
    return {perm[x] for x in S}


@theorem
def bounded_multiplicity_count_for_a_wandering_set():
    """n = 6. For all permutations, all non-empty W, all K: let T0 be the least value so that
    T^k W misses W for all T0 < k < N (N = 9, T0 <= N - 1). Then
    sum_{m<N} |E_m| <= (T0 + 1) |K| with E_m = {y in W : T^m y in K}."""
    n, N = 6, 9
    pts = range(n)
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(pts, r)]
    for perm in permutations(pts):
        pw = [None] * N  # T^m as a list
        cur = list(pts)
        for m in range(N):
            pw[m] = cur
            cur = [perm[x] for x in cur]
        for W in subsets:
            imgs = [{pw[m][x] for x in W} for m in range(N)]
            t0 = N - 1
            for t in range(N - 1):
                if all(not (imgs[k] & W) for k in range(t + 1, N)):
                    t0 = t
                    break
            if t0 >= N - 1:
                continue
            for K in subsets:
                total = sum(1 for m in range(N) for y in W if pw[m][y] in K)
                if total > (t0 + 1) * len(K):
                    return False
    return True


@theorem
def one_finite_set_need_not_recur_in_infinite_measure():
    """T x = x + 1 on Z, A = {0}: A has measure 1 and no point of A returns to A. So Poincare
    for a single finite set is false without a finite invariant total space. Window -50..50."""
    return all(x + k != x for x in range(-50, 51) for k in range(1, 60))


@theorem
def liouville_keeps_the_measure_of_the_level():
    return sorry("J-L: mu(phi_t A) = mu(A) for Borel A in the domain of phi_t; textbook, not read")


@theorem
def the_compact_region_has_finite_measure():
    return sorry("J-K, J-R: {H = E, gap >= d, size <= R} is compact; mu finite there; .md section 1")


@theorem
def a_unit_step_moves_size_by_a_constant():
    return sorry("J-S: speed <= sqrt(2 (E + C/d)) on gap >= d; so size changes by <= c(d) in time 1")


@theorem
def borel_cantelli_first_half():
    return sorry("textbook, shown inline in the .md: mu(limsup E_n) <= sum_{n >= N} mu(E_n) -> 0")


@theorem
def the_time_change_of_herman_keeps_the_conclusion():
    return sorry("J-T: same orbits, measure mu/phi; needs phi bounded above on {gap >= d}; not checked")


@theorem
def the_parabolic_set_is_null():
    return sorry("needed only by the corollary 'X has empty interior': mu(P) = 0 on the level; unproved here")


@theorem
def the_lemma():
    """Chain: x not in Omega gives W, T0; wandering gives multiplicity <= T0 + 1; Liouville and
    the compact K give sum mu(E_n) < infinity; Borel-Cantelli gives mu(W cap limsup) = 0; the union
    over R covers W; contradiction. The toys pass; the links above are the sorries."""
    return (
        bounded_multiplicity_count_for_a_wandering_set()
        and liouville_keeps_the_measure_of_the_level()
        and the_compact_region_has_finite_measure()
        and a_unit_step_moves_size_by_a_constant()
        and borel_cantelli_first_half()
    )
