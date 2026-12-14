"""Micro-obligation g1772 for child m0-confinement-bound (consumer CB-15).

Canonical micro-obligation g1772, serving the child `m0-confinement-bound`
(parent M0, LEAF_B.md row M0) and its consumer CB-15 in
`m1-extract-m0-confinement-bound.md`.  Exact hypotheses:

    |x_i - c| <= g;
    |x_j - c| <= g;
    |x_k - c| = R;
    d_ik <= |x_i - c| + |x_k - c|;
    d_jk <= |x_j - c| + |x_k - c|.

Exact conclusion:

    d_ik <= g + R  and  d_jk <= g + R.

Single step, as recorded in the micro-obligation: substitute the endpoint
bounds and add; the same computation for each pair.  Writing ci, cj, ck for
the three distances from the pair centre, the first pair is

    d_ik <= ci + ck <= g + R,

using ci <= g and ck = R for the second inequality; the second pair is the
same with cj <= g in place of ci <= g.

What this program checks, exactly, under the stated assumptions:
  * `g1772`: with the five antecedents above and ci, cj, ck standing for
    |x_i - c|, |x_j - c|, |x_k - c|, both conclusions d_ik <= g + R and
    d_jk <= g + R.  The two pairs are the two conjuncts.
  * `g1772_substituting_the_second_endpoint`: the same implication with the
    pair-centre equality `ck == R` written into the two triangle
    inequalities first, so that the remaining step is only the addition of
    `ci <= g` (or `cj <= g`).  Same claim, cross-check of the encoding only.

What this program does NOT claim:
  * It does not prove that the pair centre c lies on the segment x_i x_j, hence
    that |x_i - c| <= g and |x_j - c| <= g; that is a hand geometric join and
    enters only as an antecedent (D-CB-02 of the m0 extract).
  * It does not prove the triangle inequality d_ik <= |x_i - c| + |x_k - c|
    and d_jk <= |x_j - c| + |x_k - c|; they are metric facts taken as
    antecedents (D-CB-03 of the m0 extract).
  * No `sorry`, no hand join beyond the renaming of the three distances, no
    cited source, no A06, no A15, no wave-integral composition, no float.
    Every quantity is a real unknown; no sign is assumed and no case is
    split, weakened, or dropped.

Joins made by reading (no program checks them): the renaming
ci = |x_i - c|, cj = |x_j - c|, ck = |x_k - c|, and that the conclusion for
each pair is the same computation.  The explicit antecedents are exactly the
five hypotheses of the micro-implication and nothing else.
"""

from chemlean import *

# Lengths.  They are named plainly, with no sign assumed: the implication is
# pure order and uses no positivity.  ci, cj, ck are the three distances of the
# bodies from the pair centre, ci = |x_i - c|, cj = |x_j - c|, ck = |x_k - c|.
g = unknown("g", "m")  # the pair gap bound at the endpoints
R = unknown("R", "m")  # |x_k - c|, the third body's distance from the pair centre
ci = unknown("ci", "m")  # |x_i - c|
cj = unknown("cj", "m")  # |x_j - c|
ck = unknown("ck", "m")  # |x_k - c| = R
d_ik = unknown("d_ik", "m")
d_jk = unknown("d_jk", "m")


@theorem
def g1772():
    """ci <= g, cj <= g, ck = R, d_ik <= ci + ck, d_jk <= cj + ck ==> both <= g + R.

    For the pair i, k: d_ik <= ci + ck, and ci + ck <= g + R because ci <= g
    and ck = R, so d_ik <= g + R by transitivity.  For the pair j, k: the same
    with cj <= g in place of ci <= g.
    """
    with given(ci <= g, cj <= g, ck == R, d_ik <= ci + ck, d_jk <= cj + ck):
        return show(d_ik <= g + R) and show(d_jk <= g + R)


@theorem
def g1772_substituting_the_second_endpoint():
    """The same implication with ck = R substituted into the triangle inequalities first.

    After putting R for ck, d_ik <= ci + R and ci <= g give d_ik <= g + R;
    d_jk <= cj + R and cj <= g give d_jk <= g + R.  This is the same claim,
    written with the substitution already made, and is a cross-check on the
    encoding, not a different or weaker claim.
    """
    with given(ci <= g, cj <= g, ck == R, d_ik <= ci + ck, d_jk <= cj + ck):
        return show(d_ik <= ci + R) and show(d_ik <= g + R) and show(d_jk <= g + R)
