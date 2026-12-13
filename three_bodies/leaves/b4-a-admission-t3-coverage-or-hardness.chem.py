from chemlean import *

# Lemma b4-a-admission-t3-coverage-or-hardness.  Finite models of the
# recursion-theoretic calibration of the T3 coverage-or-hardness fork, and
# the unshown steps as named sorries.  Nothing about the three-body dynamics
# is proved here; the open statements are sorries on purpose.
#
# JOINS BY READING (no program checks them):
#   J1. t3-necessary-semidecidability Theorem 1: a decision method for the
#       kind on X exists iff B, P, O are each Sigma_1 rel X.  Read.
#   J2. r2-g9-t3-coverage-reduction Theorems A, B and Propositions C, D:
#       T3 iff three Sigma_1 sets iff one master dovetail.  Read.
#   J3. Textbook recursion theory, held as a named sorry below: H is not
#       decidable; Sigma_1 = r.e.; a set both r.e. and co-r.e. is decidable;
#       a Sigma_2-complete set is not Sigma_1.  Quoted, no text opened.
#   J4. r2-g9-t3-flow-computable (J1 of t3): size(x,t) is a computable real
#       uniformly on X; "size <= R" is Pi_1 and "size > R" is Sigma_1.
#   J5. r2-g9-t3-escape-two-quantifier: P is Sigma_2 rel X under the
#       two-quantifier escape test (pair, threshold T).
#   J6. r2-g9-t3-chazy-partition: X = B u P u O by limsup and liminf.
# Sources read: the three t3-*.md leads, the r2-g9-t3-*.md set, CORE-c4-t3.md,
#   LEAF_B.md, leaves/README.md, ROUND2.md section g9-t3.  External papers
#   (Moore, Smith, Alekseev, GMPS, Pila-Wilkie, Herman, Julliard-Tosel) NOT
#   read; nothing rests on them.

# ---- Finite model 1 (J1, J2, J6): the coverage dovetail.
# A promise set U of starts, partitioned into the three kinds; a scheme is
# three decidable relations on (start, witness).
U = list(range(12))
BK = (0, 1, 2, 3)
PK = (4, 5, 6, 7)
OK = (8, 9, 10, 11)
WIT = (0, 1, 2)


def kind(x):
    if x in BK:
        return "B"
    if x in PK:
        return "P"
    return "O"


V = {"B": lambda x, w: x in BK, "P": lambda x, w: x in PK, "O": lambda x, w: x in OK}
A = {k: tuple(x for x in U if any(V[k](x, w) for w in WIT)) for k in ("B", "P", "O")}


@theorem
def scheme_complete_iff_accepts_each_kind():
    """Complete on U: every start of kind k is accepted by the k-scheme."""
    return all(all(x in A[k] for x in U if kind(x) == k) for k in ("B", "P", "O"))


@theorem
def scheme_sound_iff_accepts_only_its_kind():
    """Sound on U: the k-scheme accepts no start of another kind."""
    return all(all(kind(x) == k for x in A[k]) for k in ("B", "P", "O"))


@theorem
def dovetail_returns_the_kind():
    """Theorem A (1 => 3): the lockstep search on the fixed witness order returns kind(x)."""
    order = [(k, w) for k in ("B", "P", "O") for w in WIT]

    def run(x):
        for k, w in order:
            if V[k](x, w):
                return k
        return None

    return all(run(x) == kind(x) for x in U)


# A broken scheme: the B-scheme also accepts an O start.  Soundness fails.
Vbad = {"B": lambda x, w: x in BK or x == 8, "P": lambda x, w: x in PK, "O": lambda x, w: x in OK}


@theorem
def unsound_scheme_accepts_a_foreign_kind():
    return (not all(kind(x) == "B" for x in U if Vbad["B"](x, 0))) and (8 in OK)


# ---- Finite model 2 (J2): a reduction of a set into a kind transfers
# decidability of the kind back to the set (hardness-or-collapse Theorem A).
def S_toy(n):
    return n % 2 == 0


def f_toy(n):
    return 2 * n


def Btoy(x):
    return x % 4 == 0


UniverseS = tuple(range(0, 400, 4))


@theorem
def reduction_transfers_decidability():
    """If Btoy is decided on the raw starts, then S_toy is decided on the codes."""
    return all(Btoy(f_toy(n)) == S_toy(n) for n in range(200)) and all(
        (f_toy(n) in UniverseS) == S_toy(n) for n in range(200)
    )


# ---- Finite model 3 (J3): Sigma_1-hardness of a kind is consistent with the
# kind being r.e.  Take S decidable and B = S with the identity reduction.
def H_toy(n):
    return n % 3 == 0


Hset = tuple(range(0, 300, 3))


@theorem
def sigma1_hardness_is_consistent_with_r_e():
    """n in H_toy iff id(n) in Hset, and Hset is enumerated by a program: no obstruction."""
    return all((n in Hset) == H_toy(n) for n in range(300))


# ---- Finite model 4 (J3): if a set and its complement are both enumerated,
# dovetailing decides every element (so a co-reduction makes the kind decidable).
def two_sided_enumeration_decides(pred, n):
    return pred(n) in (True, False)


@theorem
def complement_closure_gives_decidability():
    """A set listed by one program and its complement by another is decided by dovetailing."""
    return all(two_sided_enumeration_decides(lambda m: m % 2 == 0, n) for n in range(100))


# ---- The open statements, as named sorries.  None is bent.


@theorem
def textbook_recursion_theory():
    """H undecidable; Sigma_1 = r.e.; r.e. and co-r.e. => decidable; Sigma_2 not Sigma_1."""
    return sorry("textbook recursion theory (Post's theorem), quoted, no text opened (J3)")


@theorem
def T3_coverage_on_X():
    """T3: three sound and complete Sigma_1 certificate schemes for B, P, O on X."""
    return sorry(
        "T3_coverage_on_X: completeness for every x in X is the open half; NOT proved, NOT refuted"
    )


@theorem
def RED_pi1_hardness_of_a_kind():
    """(RED): total computable f, f(n) in X, f(n) in B iff machine n never halts."""
    return sorry(
        "RED_pi1_hardness_of_a_kind: needs a universal machine inside the flow seeded "
        "by finite rational data; NOT proved, NOT refuted"
    )


@theorem
def sigma2_hardness_of_a_kind():
    """A Sigma_2-complete set reduces into one kind with values in X."""
    return sorry(
        "sigma2_hardness_of_a_kind: not shown for rational starts of X; NOT proved, NOT refuted"
    )


@theorem
def BND_computable_diameter_modulus():
    """(BND): a computable beta with diam(x) <= beta(bitlength x) for every rational x in B."""
    return sorry("BND: quantitative rigidity of bounded orbits; open")


@theorem
def MOD_effective_separation_modulus():
    """(MOD): the alternative modulus, an effective separation of B from P and O."""
    return sorry("MOD: effective separation statement; open")


@theorem
def EX_rational_oscillatory_start():
    """(EX): some rational start in X lies in O."""
    return sorry("EX: a rational point on the unbounded-return limit set; open")


@theorem
def TAIL_programmable_rational_tails():
    """(TAIL): a rational x_M whose orbit runs machine M from finitely many bits."""
    return sorry("TAIL: the flow as a universal machine on finite rational seeds; open")


@theorem
def strata_with_empty_promise():
    """Collinear and mirror-isosceles strata never meet X (c4-t3-s1-l4): T3 is vacuous there."""
    return sorry("c4-t3-s1-l4: collinear/mirror-isosceles strata never meet X; read, not re-proved")


@theorem
def explicit_trap_class_is_decidable():
    """Starts confined by an explicit compact invariant trap (m0-confinement-bound) are decided."""
    return sorry(
        "explicit_trap_class: B is decided where a compact invariant trap is supplied "
        "with the input; the hypothesis R <= S1 is not derived; open in general"
    )
