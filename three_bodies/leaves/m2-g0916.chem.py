"""Micro-obligation g0916 for consumer H77R-07 (`h77-degenerate-apsidal-cases`).

Canonical micro-obligation g0916, serving the child h77-degenerate-apsidal-cases (a leaf under
H7, node H77, in LEAF_B.md), ledger row H77R-07, supplying C21.  Exact hypotheses: n, l, N1, N2
real; P+ = (n^2-l^2) N1 + 2 nl N2; P- = (n^2-l^2) N1 - 2 nl N2; nl = 0.  Exact conclusion:
P+ = P- and P+ = (n^2-l^2) N1.  Single step: substitute nl = 0 in both definitions.

Read the conclusion as the row it serves.  Row H77R-07 of
m1-extract-h77-degenerate-apsidal-cases.md is the exact `nl = 0` collapse of the child's
section 3 (C21).  The child's section 2 defines the two signed pole products
P+ = (n^2-l^2) N1 + 2 nl N2 and P- = (n^2-l^2) N1 - 2 nl N2, and its section 3 notes that at
nl = 0 both branches reduce to the same number.  This file checks only that reduction.  It
does not prove that a pole survives, that the branches are independent, the vanishing
condition "iff N1 = 0", or any symmetry, pole-count or dynamical fact of the child.

What this program checks, exactly, under the stated assumptions:
  * `the_cross_term_vanishes`: under nl == 0, 2 nl N2 == 0.  This is the substitution's effect
    on the shared cross term: when the product nl is zero, so is the whole term 2 nl N2.
  * `positive_branch_reduces`: under P+ == (n^2-l^2) N1 + 2 nl N2 and nl == 0,
    P+ == (n^2-l^2) N1.  This is the substitution of nl = 0 in the definition of P+, with the
    cross term removed.
  * `negative_branch_reduces`: under P- == (n^2-l^2) N1 - 2 nl N2 and nl == 0,
    P- == (n^2-l^2) N1.  This is the same substitution in the definition of P-, with its cross
    term removed.
  * `g0916`: under the exact four hypotheses of the row, P+ == P- and P+ == (n^2-l^2) N1.  The
    two branch reductions give each side the same value (n^2-l^2) N1, so they are equal and each
    is that value.

The arithmetic is chemlean's exact polynomial rule over the reals, not a float.  Every quantity
is a real unknown.  What this program does NOT claim:
  * It does not prove `P+ = (n^2-l^2) N1` vanishes iff N1 = 0; that would need n^2 != l^2 and is
    C21's accompanying remark, not row H77R-07's conclusion.  This file proves only the two
    equalities stated.
  * It does not prove that the fifth-order pole survives, that P+ and P- are independent, that
    a branch pair does not merge, or anything about the orbit, the apsidal map, the near-
    coincident quadratics, or the symmetry set Sigma.  Those are dropped pieces of the child.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly the two definitions and nl = 0; nothing else is assumed.  That n and l come from an
apsidal launch, that N1 and N2 are inner-phase data, or that the branches are labelled by a
signed pole is not used: the identities hold for real unknowns, and the child's readings are
joins of its own, not of this claim.
"""

from chemlean import *


@theorem
def the_cross_term_vanishes():
    """Under nl == 0:  2 * n * l * N2 == 0.

    The cross term in both definitions is 2 nl N2.  When the product nl is zero, multiplying
    by 2 and by N2 keeps it zero.  This is the substitution's effect on the shared term, before
    either branch is looked at.
    """
    n, ell, N2 = unknown("n"), unknown("l"), unknown("N2")
    with given(n * ell == 0):
        return show(2 * n * ell * N2 == 0)


@theorem
def positive_branch_reduces():
    """Under P+ == (n^2-l^2) N1 + 2 nl N2 and nl == 0:  P+ == (n^2-l^2) N1.

    Substitute nl = 0 in the definition of P+.  The added cross term 2 nl N2 is zero, so the
    right side is (n^2-l^2) N1.  This is the substitution of the step for the positive branch.
    """
    n, ell, N1, N2, Pp = (unknown(s) for s in ("n", "l", "N1", "N2", "Pp"))
    with given(Pp == (n**2 - ell**2) * N1 + 2 * n * ell * N2, n * ell == 0):
        return show(Pp == (n**2 - ell**2) * N1)


@theorem
def negative_branch_reduces():
    """Under P- == (n^2-l^2) N1 - 2 nl N2 and nl == 0:  P- == (n^2-l^2) N1.

    Substitute nl = 0 in the definition of P-.  The subtracted cross term 2 nl N2 is zero, so
    the right side is (n^2-l^2) N1.  This is the substitution of the step for the negative
    branch.
    """
    n, ell, N1, N2, Pm = (unknown(s) for s in ("n", "l", "N1", "N2", "Pm"))
    with given(Pm == (n**2 - ell**2) * N1 - 2 * n * ell * N2, n * ell == 0):
        return show(Pm == (n**2 - ell**2) * N1)


@theorem
def g0916():
    """Under the row's four hypotheses:  P+ == P- and P+ == (n^2-l^2) N1.

    The positive branch reduces to (n^2-l^2) N1 and so does the negative branch.  Both are equal
    to the same number, hence P+ = P-, and P+ is that number.  This is the exact conclusion of
    g0916, the nl = 0 collapse of section 3 (ledger row H77R-07, supplying C21).
    """
    n, ell, N1, N2, Pp, Pm = (unknown(s) for s in ("n", "l", "N1", "N2", "Pp", "Pm"))
    with given(
        Pp == (n**2 - ell**2) * N1 + 2 * n * ell * N2,
        Pm == (n**2 - ell**2) * N1 - 2 * n * ell * N2,
        n * ell == 0,
    ):
        return show(Pp == Pm) and show(Pp == (n**2 - ell**2) * N1)
