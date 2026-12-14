"""Micro-obligation g1809 for consumer H23-E02 (child `h23-outer-eccentricity-drift`).

Canonical micro-obligation g1809, serving consumer H23-E02 of the child
`h23-outer-eccentricity-drift` (row H23-E02 of
m1-extract-h23-outer-eccentricity-drift.md).  The ledger entry for this obligation was
supplied as `OMITTED-LEDGER`: the exact text lives in `shard-1.json` at `gid g1809`, which is
not present in this worktree, so the claim below is transcribed from the shard task exactly,
with no row drawn from memory.

Exact hypotheses:  s > 0, n > 0, p > 0.
Exact conclusion:  (s^2 n/4) * s^2 / (s/p)^4 = n p^4 / 4.

Single step: (s/p)^4 = s^4/p^4, so the left side is (s^4 n/4)(p^4/s^4) = n p^4/4.

Read as the row it serves.  Row H23-E02 of m1-extract-h23-outer-eccentricity-drift.md is the
acceleration prefactor of the eccentricity rate: with eps = K nu/4 and H = s/p, the factor
eps K / H^4 is nu p^4 / 4.  This file checks only that scalar identity.  It does not show that
the prefactor is the correct normalisation of the whole rate, nor any dynamical fact of the
child; those rest on the hand analysis and are not used here.  The consumer's enclosing
theorem also carries g > 0 for the torque and Omega constants; that hypothesis is unused by
this scalar identity and is not an antecedent of this micro-implication, so it is not carried.

What this program checks, exactly, under the stated assumptions:
  * `g1809`: under s > 0, n > 0, p > 0,
        (s^2 n/4) * s^2 / (s/p)^4 = n p^4 / 4.
  * `the_quotient_step`: under s > 0 and p > 0, (s/p)^4 = s^4/p^4, the one rewrite the
    single step uses.  s > 0 and p > 0 make s/p and p nonzero, so the quotient is a power
    of a quotient of nonzero reals.

What this program does NOT claim:
  * It does not prove any dynamical or geometric fact of the child; no composition step is
    used.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.
  * No join is made by reading: the only antecedents are s > 0, n > 0, p > 0.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def the_quotient_step():
    """With s > 0 and p > 0: (s/p)^4 = s^4/p^4.

    This is the one rewrite of the single step.  Positivity of s and p makes s/p, s and p
    nonzero, so raising the quotient to the fourth power distributes over numerator and
    denominator.
    """
    s = unknown("s")
    p = unknown("p")
    with given(s > 0, p > 0):
        return show((s / p) ** 4 == s**4 / p**4)


@theorem
def g1809():
    """s > 0, n > 0, p > 0  ==>  (s^2 n/4) * s^2 / (s/p)^4 = n p^4 / 4.

    Expanding (s/p)^4 = s^4/p^4 makes the left side (s^4 n/4)(p^4/s^4); cancelling s^4 > 0
    leaves n p^4/4.  This is the exact conclusion of g1809, the acceleration prefactor of
    row H23-E02.
    """
    s = unknown("s")
    n = unknown("n")
    p = unknown("p")
    with given(s > 0, n > 0, p > 0):
        return show((s**2 * n / 4) * s**2 / (s / p) ** 4 == n * p**4 / 4)
