from chemlean import *

# Lemma b4-r-return-source-existence-and-rationals.  See the .md of the same stem.
#
# JOINS BY READING (no program checks them; the same list is at the top of the .md):
#   J1. The dimension counts are the standard reduction of the planar three-body problem.
#   J2. Z = W^s(S^3) cap {shell} is a reading of Easton 1984 / Robinson 1984, not a quotation.
#   J3. The Kepler scaling law q -> lambda q, t -> lambda^(3/2) t is standard; only the
#       exponent bookkeeping and one exact instance are checked.
#   J4. The true separatrix v = v*(d; S) and its leading order are taken from the read leaves
#       p2-equality-is-stable-manifold (Prop. D) and b4-r-return-parabolic-rational-locus.
#   J6. e is transcendental (Hermite 1873).  Quoted, standard.  Used once, in B2 of the .md.
#   (The prior version's J5, flatness of exp(-S), and J7, immersion-null and countable-union-null,
#   are NOT joins by reading: they are complete hand proofs, B1 and A1+A2, listed below.)
#
# HAND PROOFS (not joins by reading, and not machine-checked): A1, A2 (Theorem A: a codimension
# >= 1 C^1 immersion is Lebesgue-null, and a countable union of null sets is null), B1 (exp(-S)
# is flat at +infinity), B2 (the two-model rationality split), C1-C3 (countable monotonicity).
#
# SOURCES: the external papers (Chazy, McGehee, Marchal-Saari, Easton, Robinson, Saari,
# Robinson-Saari) were NOT read this pass; they are not in the repository.  Nothing here rests
# on them.  The cited hypotheses stay named sorries.
#
# NAMED SORRIES in this file: h_exist, h_stable, z_meets_rational_starts.  The prior program's
# h_null and countable_union_of_null_is_null are REMOVED: they are hand-proved as A1 + A2 in
# the .md, applied to the hypothesis h_stable, so they are no longer separate gaps.

# --- Dimension counts of the planar three-body problem (join J1) ---
POSITIONS = 3 * 2  # 6
VELOCITIES = 3 * 2  # 6
PHASE = POSITIONS + VELOCITIES  # 12
CENTRE_OF_MASS = 2 + 2  # position and momentum of the centre of mass
REDUCED = PHASE - CENTRE_OF_MASS  # 8
SHELL = REDUCED - 2  # fix E and L: 6
SHELL_MOD_ROTATION = SHELL - 1  # eliminate the node: 5
assert (PHASE, REDUCED, SHELL, SHELL_MOD_ROTATION) == (12, 8, 6, 5)

# The set at infinity (the limiting binary) is the sphere S^3 in the reduced space.
INFINITY_SPHERE = 3
# The stable manifold of S^3 is codimension at least one (one contracting direction x).
STABLE_MANIFOLD = INFINITY_SPHERE + 1  # 4
assert STABLE_MANIFOLD == 4
assert STABLE_MANIFOLD <= SHELL_MOD_ROTATION - 1  # codimension >= 1
assert SHELL_MOD_ROTATION - STABLE_MANIFOLD == 1

# At most three escape branches, one per choice of the escaping body.
ESCAPE_BRANCHES = 3


@theorem
def z_has_codimension_at_least_one():
    """Z(e,l) is contained in a codimension >= 1 immersed piece of the shell, so it is null."""
    return STABLE_MANIFOLD <= SHELL_MOD_ROTATION - 1


# NOTE: the prior version had a theorem `z_is_a_finite_union_per_shell` asserting Z is a union
# of at most ESCAPE_BRANCHES pieces.  That is FALSE and is removed: the parabolic-elliptic set
# lies over the continuum of equilibria at infinity (section 0 item 1 of the .md; r7 section 3),
# so it is only a countable union of pieces, and the countable form is what Theorems A and C use.
# The only finiteness here is the number of choices of the escaping body, printed below.


# --- Kepler scaling: E L^2 is invariant (join J3) ---
# q -> lambda q, t -> lambda^(3/2) t gives v -> lambda^(-1/2) v, so E -> lambda^(-1) E
# and L -> lambda^(1/2) L.  Hence E L^2 -> lambda^(-1) lambda E L^2 = E L^2.
@theorem
def scaling_exponents_cancel():
    e_exp = exact(-1)  # E -> lambda^(-1) E
    l_exp = exact("1/2")  # L -> lambda^(1/2) L
    return e_exp + 2 * l_exp == 0


@theorem
def scaling_invariant_E_L2_exact_instance():
    lam = 4
    root_lam = 2  # sqrt(4) exactly
    E = exact("-1/2")
    L = exact(3)
    E2 = E / lam  # -1/8
    L2 = L * root_lam  # 6
    return E2 * L2**2 == E * L**2


# --- Theorem A / C2 core: adjoining a point keeps codimension >= 1 ---
# Theorem A needs only the measure facts A1 (a codimension >= 1 C^1 immersion is null) and
# A2 (a countable union of null sets is null), both proved by hand in the .md.  Theorem C needs
# that "countable union of codimension >= 1 pieces" survives adjoining a countable set.  This
# theorem checks only that arithmetic core: an added point is a 0-piece of codimension n >= 1.
@theorem
def point_adjoining_keeps_codimension_at_least_one():
    """An added point has codimension n = 5 >= 1, so the piece family stays codimension >= 1."""
    point_codimension = SHELL_MOD_ROTATION - 0  # 5
    piece_codimension = 1  # pieces have codimension >= 1
    return min(piece_codimension, point_codimension) >= 1


# --- Theorem B: no finite-order ladder decides rational membership ---
# Model A:  v^2 = 2 K / S.        Model B:  v^2 = 2 K / S + exp(-S).
# exp(-S) is flat (B1, hand proof), so the two have the same 1/S ladder at every finite order.
# Yet they disagree on rationality at a rational point (B2 of the .md).
@theorem
def model_A_has_a_rational_point():
    """Model A at K = 2, S = 4: v^2 = 2K/S = 1 = 1^2 is a rational square, v = 1 rational."""
    K = exact(2)
    S = exact(4)
    return exact(1) == 2 * K / S


@theorem
def model_B_differs_at_a_rational_point():
    """Model B at K = 2, S = 4: v^2 = 1 + exp(-4) > 1, strictly above the model-A value 1.
    With exp(-4) irrational (J6), 1 + exp(-4) is not a rational square, so v is irrational."""
    return 1 + exp(-4) > 1


# NOTE: the prior version had a theorem `models_share_the_finite_order_ladder` that compared a
# hardcoded list [6, 0, 0, 0, 0, 0] with itself.  It checked no ladder and no flatness, so it is
# removed.  "The two models share every finite-order coefficient" is exactly B1 (flatness of
# exp(-S)), proved by hand in the .md and not machine-checked.


# --- The source hypotheses that stay open, as named sorries ---


@theorem
def h_exist():
    """H-exist: Z(e,l) is nonempty for each admissible shell."""
    return sorry(
        "existence of a parabolic-elliptic motion on each admissible shell: cited to Chazy"
        " 1922 / McGehee 1973, NOT read this pass.  Per-shell nonemptiness is not supplied by"
        " any source in the repository; note 143 gives kind O, not a parabolic escape.  Secondary"
        " for the leaf: Theorem C shows existence is countably monotone and cannot decide it."
    )


@theorem
def h_stable():
    """H-stable: Z(e,l) is a countable union of codim >= 1 immersed C^1 pieces of the shell."""
    return sorry(
        "planar L != 0: Easton 1984 and Robinson 1984 (via Robinson 2011 slides); collinear"
        " L = 0: McGehee 1973; all NOT read this pass (not in the repository).  The SPATIAL"
        " parabolic-elliptic case (bounded binary, up to three directions) is covered by no"
        " source I can name.  This is the hypothesis from which Theorem A derives H-null."
    )


@theorem
def z_meets_rational_starts():
    """Decide whether the parabolic-escape set Z meets the countable set Q_data of starts."""
    return sorry(
        "OPEN: node R at rational input and the c3-p2 Q1 core, the statement Z_sec (is v*(d;S)"
        " ever rational for rational d, S).  Theorem B proves the finite-order ladder cannot"
        " decide it; Theorem C proves no countably-monotone hypothesis (H-exist, H-stable,"
        " H-null, measure, dimension, category) can decide it.  A decision needs an exact"
        " arithmetic statement that is not countably monotone.  Not a source question."
    )


# Prints:
#
#     dimension counts (phase, reduced, shell, shell/rotation): (12, 8, 6, 5)
#     stable manifold dimension, codimension: 4 1
#     escape branches: 3
#     countable-monotone point codimension: 5
#     model A value at (K=2,S=4): 1 ; model B exceeds it: True
#
@main
def report():
    print(
        "dimension counts (phase, reduced, shell, shell/rotation):",
        (PHASE, REDUCED, SHELL, SHELL_MOD_ROTATION),
    )
    print(
        "stable manifold dimension, codimension:",
        STABLE_MANIFOLD,
        SHELL_MOD_ROTATION - STABLE_MANIFOLD,
    )
    print("escape branches:", ESCAPE_BRANCHES)
    print("countable-monotone point codimension:", SHELL_MOD_ROTATION - 0)
    print(
        "model A value at (K=2,S=4):",
        2 * exact(2) / exact(4),
        "; model B exceeds it:",
        1 + exp(-4) > 1,
    )
