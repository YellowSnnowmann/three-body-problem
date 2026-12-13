"""Lemma t3-rational-halting-reduction: what a halting reduction for rational starts needs.

The question (task): is there a total computable map M -> x_M, x_M a rational start in X
(E < 0, no hit, no positive-speed escape), with x_M in B iff M halts and x_M in O iff M does not?
Answer here: NOT decided. The statement is cut down; see the .md. Open pieces are named sorries.

What the program holds:
  1. A finite model of the proof of "no computable modulus" (Prop 2 in the md): from a computable
     bound beta on the orbit size of halting machines, run M and the orbit side by side to decide
     halting. The model checks the procedure on toy machines. It is not the proof.
  2. The one arithmetic step of the retained-fraction remark (Remark 4): a real-number inequality,
     proved by the prover.
  3. The joins that nothing here checks, as sorries.

JOINS BY READING (no program checks them):
  J1. size(x, t) is a computable real, uniformly in a rational x in X (sorry flow_computable_on_X).
  H27. Note 27 sections 1 to 4 (the tower of graphs, the two-sided derivative bound (1) and the
       two children per symbol). Taken as hypothesis. Section 4 and 5 read, sections 1 to 3 read for
       statements only, no estimate re-derived. Sorry note27_tower.
  AL. Alekseev: oscillatory motions have measure zero. Cited from memory, NOT read. Only Remark 5
       uses it, and nothing else rests on it. Sorry alekseev_measure_zero.
  Sources: notes/27 (read), notes/5 section 2b and 2c (read), t3-necessary-semidecidability (read),
  LEAF_B.md (read). Moore 1990, Guardia-Martin-Paradela-Seara: named in note 5, not read.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. Finite model of Prop 2: no computable modulus for halting orbits.
#
# A toy machine is its halting time (None = never). The toy "orbit size" at time t is
# t + 1 if the machine never halts (unbounded, swinging), and min(t, h) + 1 if it halts at h
# (bounded by h + 1). The procedure of the proof: given a bound beta(M), run M for s steps and look
# at the orbit size at time s. Stop with "halts" if M has halted. Stop with "does not halt" if the
# orbit size exceeded beta(M). If every halting machine obeys the bound this always stops.
# ---------------------------------------------------------------------------


def size(h, t):
    return t + 1 if h is None else min(t, h) + 1


def decide(h, beta):
    s = 0
    while True:
        if h is not None and h <= s:
            return True
        if size(h, s) > beta:
            return False
        s += 1


machines = [None, 0, 1, 5, 17, 40, None, 3]
# Here every halting machine's orbit size stays within beta(h) = h + 1, a computable bound.
# So beta = h + 1 is a bound that the toy obeys, and the procedure decides correctly.
# (In the real case a computable beta would decide the halting problem. So none obeys it.)
for h in machines:
    beta = (h + 1) if h is not None else 3  # for a non-halting machine beta is anything
    assert decide(h, beta) == (h is not None)

# The toy family does obey a computable bound, and that is exactly why it is a toy:
# a halting problem it can decide is not the halting problem.


@theorem
def toy_modulus_decides():
    """In the toy, a computable bound on halting orbits decides halting: the shape of Prop 2."""
    return all(decide(h, (h + 1) if h is not None else 3) == (h is not None) for h in machines)


# ---------------------------------------------------------------------------
# 2. Remark 4: the retained fraction of a parent interval, arithmetic only.
#
# One symbol n gives u = beta / 4^n. Note 27 section 2 has at most A / e children and each has
# length at most B * e * u, with e = (eps u)^(3/2) (the count upper bound A is NOT in note 27,
# which states only "at least"). The fraction kept is at most A B u. If A B u <= 1/2 it is
# at most 1/2.
# ---------------------------------------------------------------------------

A, B, e, u = (unknown(n, above=0) for n in ("A", "B", "e", "u"))


@theorem
def retained_fraction_at_most_half():
    """If A B u <= 1/2 then (A / e) (B e u) <= 1/2: the children fill at most half the parent."""
    with given(A * B * u <= 1 / 2, example=[A == 1, B == 1, e == 1, u == 1 / 2]):
        return show((A / e) * (B * e * u) <= 1 / 2)


@theorem
def retained_fraction_after_k_steps():
    """Kept fractions of 1/2 per step multiply to 2^-k, which tends to 0. Finite check, k <= 12."""
    return all((1 / 2) ** k <= 1 / 2 ** k for k in range(1, 13))


# ---------------------------------------------------------------------------
# 3. Joins that no program checks.
# ---------------------------------------------------------------------------


@theorem
def flow_computable_on_X():
    """The size at a rational time is a computable real, uniformly, for rational starts in X."""
    return sorry("flow_computable_on_X: validated Taylor integration on the interval of existence (J1)")


@theorem
def note27_tower():
    """Note 27 sections 1 to 4: the graph tower, two-sided derivative bound, two children per symbol."""
    return sorry("note27_tower: hand proof of note 27, estimates of notes 23 to 26 not re-derived (H27)")


@theorem
def count_upper_bound():
    """The number of admissible integers per symbol is at most A (eps u)^(-3/2). Not in note 27."""
    return sorry("count_upper_bound: needs the range of 2P on the s band over 2 pi (eps u)^(3/2); not shown")


@theorem
def alekseev_measure_zero():
    """Oscillatory motions form a Lebesgue-null set. Cited from memory, not read (AL)."""
    return sorry("alekseev_measure_zero: Alekseev's theorem, not read; only Remark 5 of the md uses it")


@theorem
def rational_point_on_the_limit_set():
    """OPEN: some rational start in X has an unbounded code (O meets Q). The core of the reduction."""
    return sorry("rational_point_on_the_limit_set: note 5 section 2b: no reason known for or against")


@theorem
def programmable_rational_tails():
    """OPEN: the rational start can be built so the flow itself runs M after f stops (needs a machine, not a tape)."""
    return sorry("programmable_rational_tails: a total computable f ends after finitely many steps; the flow must do the rest")
