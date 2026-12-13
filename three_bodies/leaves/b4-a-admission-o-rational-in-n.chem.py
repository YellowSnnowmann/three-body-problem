"""Lemma b4-a-admission-o-rational-in-n: the O-rule admission interface.

The hand proof is b4-a-admission-o-rational-in-n.md. The flow, the section Sigma, the flux
measure mu, the first-return map F and the recursion theory are NOT modelled here. What is
checked in exact arithmetic:

  1. the recurrence counting (md section 2): a start whose peak exceeds S1 and grows for K steps
     clears any bound B once K (lam - 1) S1 >= B; the one-step Bernoulli bound closing the
     induction; n disjoint copies of equal measure v > 0 do not fit inside a set of measure mu.
     The sharpness of lam > 1: with lam = 1 the growth factor is 1, so no bound is cleared.
  2. the planar dimension counts (md section 1).
  3. one exact flux fact (md section 3): on a codim-1 section {a.y = 0} of a 4-dim symplectic
     vector space, the flux 3-form i_X(Omega^2) is nonzero exactly when X is transverse (a.X != 0).
     Made-up instances; they say nothing about the real flow.
  4. the exponent arithmetic of note 182 (md section 9).
  5. the level arithmetic (md section 4): the entry predicate is Sigma_2 and its complement Pi_2.
     The two-model check (md section 5, Corollary 5.3): the class bound "Ent is Sigma_2" is
     satisfied by a model in which Ent is Sigma_1 and by one in which it is not, so the class
     bound does not decide Sigma_1.
  6. the criterion's core (md section 5, Theorem 5.2): over a finite model, if exactly one of a
     positive and a negative semi-decision halts on each point, the dovetail decides; and, with
     exact rational weights, a set of measure zero contains no ball (md section 6.1, no robust
     verifier).

Joins by reading (no program checks them), also listed in the md:
  R1-R6 the [Flux] and [Reg] reads (md section 3);
  J-post Post's theorem: decidable iff c.e. and co-c.e. (md section 5);
  J-level the closed = Pi_1 / open = Sigma_1 convention (md section 4);
  J-comp the flow and the first-return map are computable (md section 4);
  J-sign a1 + a4: the sign tower (md section 7). It rests on two named sorries in
    those leaves, not re-proved here: a1 sqrt_independence and a4
    the_decision_is_correct_for_every_tower;
  J-182 note 182 read (md section 9);
  J-local-N: N is a finite list of rational polynomial inequalities (md section 1).
Sources read in this repo: leaves r2-g8-o-rational-start-in-N, r2-g8-o-finite-cycle-rule,
b4-o-oscillatory-c4-flux-null, c3-p2-s2-l1-decidable-iff-computable-separation,
b4-o-oscillatory-c8-pi2-trichotomy, b4-a-admission-m1-hardness,
b4-o-oscillatory-cycle-rational-entry, o1, o2, r7, a1, a4; note 182 read. No float run.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# ---------------------------------------------------------------- 1. the recurrence counting

M_w, M_u, S1, B = (unknown(x) for x in ("M_w", "M_u", "S1", "B"))
K, lam = unknown("K", above=-1), unknown("lam", above=1)


@theorem
def a_grown_peak_clears_the_bound():
    """M_w > S1 > 0, M_u >= (1 + K (lam - 1)) M_w and K (lam - 1) S1 >= B give M_u > B."""
    with given(
        M_w > S1,
        S1 > 0,
        M_u >= (1 + K * (lam - 1)) * M_w,
        K * (lam - 1) * S1 >= B,
        K >= 0,
        lam > 1,
        example=[M_w == 3, S1 == 2, K == 1, lam == 2, M_u == 6, B == 2],
    ):
        return show(M_u > B)


@theorem
def one_step_of_the_bernoulli_bound():
    """lam > 1 and K >= 0 give lam (1 + K (lam - 1)) >= 1 + (K + 1) (lam - 1).

    The difference is K (lam - 1)^2, so the peak bound M(F^k y) >= (1 + k (lam - 1)) M(y) closes
    under one more application of (N3)."""
    with given(
        lam > 1,
        K >= 0,
        example=[lam == 2, K == 3],
    ):
        return show(lam * (1 + K * (lam - 1)) >= 1 + (K + 1) * (lam - 1))


@theorem
def the_growth_ratio_must_exceed_one():
    """At lam = 1 the growth factor 1 + K (lam - 1) is 1 for every K >= 0.

    This is the sharpness of (N3): FIN, MEAS and INJ alone do not force nullness, because a
    first-return map on a positive-measure N has all three and no geometric peak growth."""
    with given(
        K >= 0,
        example=[K == 7],
    ):
        return show(1 + K * (1 - 1) == 1)


mu, v, n, q = (unknown(x) for x in ("mu", "v", "n", "q"))


@theorem
def too_many_disjoint_copies_overfill_the_set():
    """mu <= q v, n >= q + 1, v > 0 give n v > mu: n disjoint copies of measure v do not fit."""
    with given(
        mu <= q * v,
        n >= q + 1,
        v > 0,
        example=[mu == 4, v == 1, q == 4, n == 6],
    ):
        return show(n * v > mu)


# ---------------------------------------------------------------- 2. dimension counts (md s.1)

POSITIONS = 3 * 2  # three bodies in the plane
VELOCITIES = 3 * 2
PHASE = POSITIONS + VELOCITIES  # 12
CENTRE_OF_MASS = 2 + 2  # position and momentum of the centre of mass
REDUCED = PHASE - CENTRE_OF_MASS  # 8
SHELL = REDUCED - 2 - 1  # fix E and L (2), remove rotation (1): 5
SECTION = SHELL - 1  # R = S1 is one equation: 4
assert (PHASE, REDUCED, SHELL, SECTION) == (12, 8, 5, 4)


@theorem
def the_section_is_one_dimension_below_the_shell():
    """A nondegenerate single equation R = S1 lowers the dimension by exactly one."""
    return SHELL - SECTION == 1


# ------------------------------------------------------- 3. exact flux linear algebra (md s.3)

# Omega on coordinates (q1, q2, p1, p2); the section is {a.y = 0}, tangent space ker a.
OM = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def om(u, w):
    return sum(Q(u[i]) * Q(OM[i][j]) * Q(w[j]) for i in range(4) for j in range(4))


def dot(a, w):
    return sum(Q(a[i]) * Q(w[i]) for i in range(4))


def ker_basis(a):
    """A basis of ker(a) in R^4 (a is a nonzero covector)."""
    piv = next(i for i in range(4) if a[i] != 0)
    basis = []
    for i in range(4):
        if i == piv:
            continue
        e = [Q(1 if j == i else 0) for j in range(4)]
        c = Q(a[i]) / Q(a[piv])
        if c != 0:
            e = [e[j] - c * (Q(1) if j == piv else Q(0)) for j in range(4)]
        basis.append(e)
    return basis


def flux3(a, X):
    """i_X(Omega^2) = 2 (i_X Omega) wedge Omega, evaluated on a basis of ker(a) = T{a.y=0}."""
    b1, b2, b3 = ker_basis(a)
    return 2 * (om(X, b1) * om(b2, b3) - om(X, b2) * om(b1, b3) + om(X, b3) * om(b1, b2))


FLUX_CASES = [
    ([1, 0, 0, 0], [1, 2, 3, 5]),  # a.X = 1, transverse
    ([1, 0, 0, 0], [0, 2, 3, 5]),  # a.X = 0, tangent
    ([0, 1, 0, 0], [3, 1, -2, 4]),  # a.X = 1, transverse
    ([0, 1, 0, 0], [3, 0, -2, 4]),  # a.X = 0, tangent
    ([1, 2, 0, 1], [2, -1, 5, 1]),  # a.X = 1, transverse
    ([1, 2, 0, 1], [2, -1, 5, 0]),  # a.X = 0, tangent
    ([2, -1, 3, 1], [1, 1, 0, 1]),  # a.X = 4 - 1 + 0 + 1 = 4, transverse
    ([2, -1, 3, 1], [1, 2, 0, -4]),  # a.X = 2 - 2 + 0 - 4 = -4, transverse
]


@theorem
def flux_is_nondegenerate_exactly_when_transverse():
    """For each made-up (a, X): flux3(a, X) != 0  iff  a.X != 0."""
    return all((flux3(a, X) != 0) == (dot(a, X) != 0) for a, X in FLUX_CASES)


@theorem
def flux_vanishes_on_a_tangent_field():
    """The tangent instances all give flux 0, the transverse instances all give flux != 0."""
    tangent = [(a, X) for a, X in FLUX_CASES if dot(a, X) == 0]
    transverse = [(a, X) for a, X in FLUX_CASES if dot(a, X) != 0]
    return (
        all(flux3(a, X) == 0 for a, X in tangent)
        and all(flux3(a, X) != 0 for a, X in transverse)
        and len(transverse) >= 4
    )


# ------------------------------- 4. sign-tower depth and note-182 exponents (md s.7, s.9)

# A rational start has at most three pairwise distances, each the square root of a positive
# rational, so its energy lies in a tower of at most three quadratic steps: degree <= 2^3.
assert 2**3 == 8

delta = unknown("delta", above=0)


@theorem
def the_note_182_threshold_lies_inside_the_parabolic_end():
    """0 < delta < 1/2 gives 1/2 < 1/2 + delta < 3/2.

    The note-182 eccentricity threshold is R^(-(1/2+delta)); its exponent is strictly above the
    marginal 1/2 and strictly below the parabolic 3/2, so the threshold is strictly larger than
    the parabolic rate R^(-3/2) and the parabolic end is not covered (md s.9)."""
    with given(
        delta > 0,
        delta < 1 / 2,
        example=[delta == 1 / 4],
    ):
        return show(1 / 2 + delta > 1 / 2) and show(1 / 2 + delta < 3 / 2)


# =============================================================================================
# 5. Level arithmetic (md s.4): the entry predicate is Sigma_2, its complement Pi_2.
# =============================================================================================
# A prefix over "E" (exists) and "A" (forall) in front of a matrix level: "D" decidable,
# "S" Sigma_1 (open), "P" Pi_1 (closed).  Reuses the bookkeeping of b4-o-oscillatory-c8.


def level(prefix, matrix):
    """(kind, n) with kind 'S' or 'P' for the quantifier prefix over the matrix."""
    kind, n = {"D": ("S", 0), "S": ("S", 1), "P": ("P", 1)}[matrix]
    for step in reversed(prefix):
        want = "S" if step == "E" else "P"
        if n == 0:
            kind, n = want, 1
        elif kind == want:
            pass
        else:
            kind, n = want, n + 1
    return kind, n


def neg(c):
    return ("P" if c[0] == "S" else "S", c[1])


# "G^n(x) in N" is a closed condition on a computable state, hence Pi_1.  So
#   entry    = exists n [G^n(x) in N]          (Sigma_2)
#   non-entry = forall n [G^n(x) not in N]     (Pi_2)
assert level("E", "P") == ("S", 2)
assert level("A", "S") == ("P", 2)
assert neg(("S", 2)) == ("P", 2)


@theorem
def the_entry_predicate_is_sigma2():
    """x enters N iff exists n with G^n(x) in N; the matrix is a closed (Pi_1) condition, so
    the whole is Sigma_2.  This is the O-rule form of md Proposition 4.2."""
    return level("E", "P") == ("S", 2)


@theorem
def the_non_entry_predicate_is_pi2():
    """x does not enter N iff forall n, G^n(x) is not in N; that is Pi_2."""
    return level("A", "S") == ("P", 2) and neg(level("E", "P")) == ("P", 2)


# The class bound "Ent in Sigma_2, non-Ent in Pi_2" is SILENT on "Ent in Sigma_1".  Model A
# (Sigma_1 = all subsets): Ent is Sigma_1.  Model B (Sigma_1 small): Ent is not.  Both satisfy
# the class bound (Sigma_2 = all subsets, so Ent in Sigma_2 in both).  This is md Corollary 5.3,
# the same separation b4-o-oscillatory-c8 uses for O.
U3 = [0, 1, 2]
Ent = {2}
POW3 = frozenset(frozenset(s) for s in [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)])
SMALL3 = frozenset(frozenset(s) for s in [(), (0,), (1,), (0, 1)])


def is_class_model(sigma1, sigma2):
    """The class bound: Sigma_1 <= Sigma_2; Ent in Sigma_2; (U \\ Ent) in Pi_2 (= complements)."""
    pi2 = frozenset(S for S in POW3 if (frozenset(U3) - S) in sigma2)
    bound = (
        sigma1 <= sigma2 and frozenset(Ent) in sigma2 and (frozenset(U3) - frozenset(Ent)) in pi2
    )
    return bound


@theorem
def sigma2_does_not_decide_sigma1():
    """Two models satisfy the class bound yet disagree on whether Ent is Sigma_1, so
    `Ent in Sigma_2` does NOT entail `Ent not in Sigma_1` (md Corollary 5.3)."""
    return (
        is_class_model(POW3, POW3)  # model A: Sigma_1 = all subsets, Ent is Sigma_1
        and is_class_model(SMALL3, POW3)  # model B: Sigma_1 small, Ent is not Sigma_1
        and (frozenset(Ent) in POW3)
        and (frozenset(Ent) not in SMALL3)
    )


# =============================================================================================
# 6. The criterion's core (md s.5, Theorem 5.2) and no robust verifier (md s.6.1).
# =============================================================================================


def dovetail(pos, neg_):
    """Run the positive and negative searches stage by stage; return True iff the positive one
    halts first.  pos, neg_ are the halting stages (None = never)."""
    s = 0
    while s <= 64:
        if pos is not None and pos <= s:
            return True
        if neg_ is not None and neg_ <= s:
            return False
        s += 1
    return None


@theorem
def two_semi_decisions_give_a_decision():
    """Over a finite model: for every point on which exactly one of the positive and the negative
    semi-decision halts, the dovetail returns the correct answer (membership).  This is the
    algorithmic core of Post's theorem (md Theorem 5.2); the general statement is the read J-post.
    """
    stages = [None, 0, 1, 2]
    for p, m in product(stages, stages):
        if (p is None) == (m is None):  # exactly one halts
            continue
        want = p is not None
        if dovetail(p, m) != want:
            return False
    return True


# A set of measure zero contains no ball: with exact rational weights on atoms, a set that
# contains a ball (a nonempty set of atoms) has positive weight.  Finite shadow of md Corollary 2.2
# and section 6.1 (no robust verifier accepts a member by an open condition).
WEIGHTS = [Q(1), Q(2), Q(3)]
BALLS = [frozenset({0, 1}), frozenset({1, 2}), frozenset({0, 1, 2})]


def mass(subset):
    return sum(WEIGHTS[i] for i in subset)


@theorem
def a_null_set_contains_no_ball():
    """For every set S of atoms: if mass(S) = 0 then S contains no ball, hence has empty interior.
    The interior of a set of measure zero is empty at every atom, which is what blocks a robust
    (open-ball) verifier for membership (md Corollary 2.2, section 6.1)."""
    subsets = [frozenset(i for i in range(3) if mask >> i & 1) for mask in range(8)]
    return all(not (mass(S) == 0 and any(ball <= S for ball in BALLS)) for S in subsets)


# --------------------------------------------- 7. one exact instance of disjointness (md s.2)

# mu(N) = 10, v = mu(V_B) = 3: n = 4 copies give 4 v = 12 > 10. Exact, no float.
assert 4 * 3 > 10
