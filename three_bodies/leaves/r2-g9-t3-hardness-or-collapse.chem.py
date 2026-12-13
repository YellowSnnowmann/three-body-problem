from chemlean import *

# Lemma r2-g9-t3-hardness-or-collapse. Finite models of the two proved pieces, and
# the unshown steps as named sorries. The two open statements H and C are sorries
# on purpose: they are NOT proved here, and nothing is bent to make them pass.
#
# JOINS BY READING (no program checks them):
#   J1. Theorem 1 of t3-necessary-semidecidability (decision iff B, P, O each r.e. rel X).
#       Read; used in the form "a decision method makes B decidable rel X".
#   J2. Note 27 (program-input Sigma_2 hardness of boundedness). Header and section 4
#       read, NOT verified. Only hypothesis N27 below rests on it. Sorry `n27_program_hardness`.
#   J3. That the finite models below match the md statements is read, not checked.
# Sources: t3 md sections 4 and 6 (read); notes/5 section 4 (read); notes/27 (header,
# section 4 and 5 read); Moore 1990, Smith 2006, Tao, Sitnikov/Moser, Xia: NOT read, named
# from memory only. Nothing rests on them.

# ---- Theorem A (finite model): a decider for B, composed with a computable many-one
# reduction f from S into X, decides S. Toy: S = evens, B = multiples of 4 in an
# index set, f(n) = 2n.
S = lambda n: n % 2 == 0
f = lambda n: 2 * n
B = lambda x: x % 4 == 0
decide_B = lambda x: B(x)  # the hypothetical decision method read as B-decider
assert all(decide_B(f(n)) == S(n) for n in range(200))
assert all(S(n) == B(f(n)) for n in range(200))

# ---- Theorem E (finite model): a Sigma_1 family of balls (centre, radius, class),
# sound on every real in the ball. Points y_n covered by some ball are decided; the
# covered set W then separates S by two r.e. sets. Toy on a grid of integers.
balls = [(10 * c, 4, ("B" if c % 2 == 0 else "notB")) for c in range(0, 60, 3)]
ys = {n: 10 * n for n in range(60)}
covered = [n for n in ys if any(abs(ys[n] - c) < r for c, r, _ in balls)]
read = {n: next(k for c, r, k in balls if abs(ys[n] - c) < r) for n in covered}
assert all((read[n] == "B") == (n % 2 == 0) for n in covered)
uncovered = [n for n in ys if n not in covered]
assert len(uncovered) > 0 and len(covered) + len(uncovered) == 60


@theorem
def decision_makes_B_delta1():
    """Finite model: a decider on X gives B decidable and any reduction into X transfers it."""
    return all(decide_B(f(n)) == S(n) for n in range(200))


@theorem
def robust_scheme_leaves_program_points_uncovered():
    """Finite model of Theorem E: covered points are decided, so some points stay uncovered."""
    return len(uncovered) > 0 and all((read[n] == "B") == (n % 2 == 0) for n in covered)


@theorem
def n27_program_hardness():
    """Hypothesis N27: n -> program for a real start y_n in X, y_n in B iff n in S, S Sigma_2-complete."""
    return sorry("n27_program_hardness: note 27 hand proof, read in part, not verified (J2)")


@theorem
def H_rational_start_hardness_OPEN():
    """H: a computable map n -> rational start in X with x_n in B iff n in S, S undecidable."""
    return sorry(
        "H_rational_start_hardness_OPEN: needs a universal machine inside the flow driven "
        "by a finite rational; no source gives it; NOT proved, NOT refuted"
    )


@theorem
def C_collapse_OPEN():
    """C: B, P and O are each decidable relative to X."""
    return sorry(
        "C_collapse_OPEN: would give a finite certificate of boundedness for every bounded "
        "rational start (KAM-type) and of its failure; NOT proved, NOT refuted"
    )
