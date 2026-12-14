"""Micro-obligation g0285 for child m0-confinement-bound (consumer CB-20).

Canonical micro-obligation g0285, serving the child `m0-confinement-bound`
(parent M0, LEAF_B.md row M0) and its consumer CB-20 in
`m1-extract-m0-confinement-bound.md`.  Exact hypotheses:

    D = max(d_ij, d_ik, d_jk);
    d_ij < S1 + a;
    d_ik < S1 + a;
    d_jk < S1 + a.

Exact conclusion:

    D < S1 + a.

Single step, as recorded in the micro-obligation: a maximum of finitely many
numbers each < X is < X.  The maximum of three numbers is one of them; whichever
one it is, it is below S1 + a, so the maximum is below S1 + a.

What this program checks, exactly, under the stated assumptions:
  * `g0285`: with D = max(d_ij, d_ik, d_jk) and each of the three distances
    below S1 + a, the implication D < S1 + a.  The maximum is split by
    chemlean's own case rule.
  * `g0285_with_the_bound_as_an_unknown`: the same implication with the bound
    X = S1 + a carried as a single plain unknown X and each distance below X.
    Same claim, cross-check of the encoding only.

What this program does NOT claim:
  * It does not prove that the diameter of the three bodies equals
    max(d_ij, d_ik, d_jk); that definition is an antecedent of the
    micro-implication and is written as the exact maximum here.
  * No `sorry`, no hand join, no cited source, no A06, no A15, no wave-integral
    composition, no float.  Every quantity is a real unknown; no sign of S1 + a
    is assumed.

Joins made by reading (no program checks them): none.  The antecedents are
exactly the three strict bounds and the definition of D as the maximum; no case
is split off, weakened, or dropped.
"""

from chemlean import *


@theorem
def g0285():
    """D = max(d_ij, d_ik, d_jk), each distance < S1 + a  ==>  D < S1 + a.

    Chemlean splits the maximum into its finitely many cases.  On the case
    D = d_ij the first bound gives D < S1 + a; on D = d_ik the second; on
    D = d_jk the third.  So in every case D < S1 + a.
    """
    d_ij, d_ik, d_jk, S1, a = [unknown(n) for n in ("d_ij", "d_ik", "d_jk", "S1", "a")]
    X = S1 + a
    with given(d_ij < X, d_ik < X, d_jk < X):
        D = max(d_ij, d_ik, d_jk)
        return show(D < X)


@theorem
def g0285_with_the_bound_as_an_unknown():
    """The same implication with the common bound carried as one unknown X.

    This is a cross-check on the encoding, not a different or weaker claim:
    X = S1 + a is one real number, each distance is below X, and D is their
    maximum, so D < X.
    """
    d_ij, d_ik, d_jk, X = [unknown(n) for n in ("d_ij", "d_ik", "d_jk", "X")]
    with given(d_ij < X, d_ik < X, d_jk < X):
        D = max(d_ij, d_ik, d_jk)
        return show(D < X)
