"""Micro-obligation g2783 for child P2, consumer P2-04.

Canonical micro-obligation g2783, serving the child
`b4-p-parabolic-b2-computable-separation-equivalence` (consumer P2-04, ledger entry
undefined).  Exact hypotheses:

    Delta = v - vs,  An = v - A,  abs(vs - A) <= e.

Exact conclusion:

    abs(Delta - An) <= e.

Single step, as recorded in the micro-obligation: substitute the two definitions into the
difference,

    Delta - An = (v - vs) - (v - A) = A - vs,

so abs(Delta - An) = abs(A - vs) = abs(vs - A) <= e, the last inequality being the
antecedent.

What this program checks, exactly, under the stated antecedent:
  * `g2783`: under abs(vs - A) <= e, with Delta and An written as the two definitions,
    the implication abs(Delta - An) <= e.
  * `g2783_with_the_difference_expanded`: the same implication with the substitution carried
    out by hand in the conclusion, abs((v - vs) - (v - A)) <= e.  Same claim, cross-check of
    the encoding only.

What this program does NOT claim:
  * It does not identify Delta or An with any physical quantity; the two definitions are
    antecedents of the micro-implication and are written as the exact expressions here.
  * No `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
    wave-integral composition, no float.  Every quantity is a real unknown.

Joins made by reading (no program checks them): none.  The antecedent is exactly the one
listed above; no case is split off, weakened, or dropped.  The sign symmetry
abs(A - vs) = abs(vs - A) is not assumed separately: it is the identity of the two squares,
(A - vs)^2 = (vs - A)^2, which the exact prover checks.
"""

from chemlean import *


@theorem
def g2783():
    """Delta = v - vs, An = v - A, abs(vs - A) <= e  ==>  abs(Delta - An) <= e.

    Substitute the two definitions: Delta - An = (v - vs) - (v - A) = A - vs.  Then
    abs(Delta - An) = abs(A - vs) = abs(vs - A) <= e, using the antecedent.
    """
    v, vs, A, e = [unknown(n) for n in ("v", "vs", "A", "e")]
    Delta = v - vs
    An = v - A
    with given(abs(vs - A) <= e):
        return show(abs(Delta - An) <= e)


@theorem
def g2783_with_the_difference_expanded():
    """The same implication, with the substitution carried out in the conclusion.

    This is a cross-check on the encoding, not a different or weaker claim: the antecedent
    is the same abs(vs - A) <= e, and the conclusion is the same difference written out,
    abs((v - vs) - (v - A)) <= e.
    """
    v, vs, A, e = [unknown(n) for n in ("v", "vs", "A", "e")]
    with given(abs(vs - A) <= e):
        return show(abs((v - vs) - (v - A)) <= e)
