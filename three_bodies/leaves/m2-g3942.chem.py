"""Micro-obligation g3942 (ledger row R7-E17) for consumer child r7-soft-exclusion-impossible.

Exact hypotheses: sets Z, Q; Q nonempty.
Exact conclusion: (Z union Q) intersected with Q is nonempty.
Single step: existential instantiation: choose p in Q; R7-E15 gives p in (Z union Q)
intersected with Q.

How sets are carried.  chemlean has no set type, so membership at a point x is carried by its
indicator: iZ is 1 when x is in Z and 0 otherwise, and likewise iQ.  The Boolean law
iS * (1 - iS) = 0 is what it means for iS to be an indicator of a set; it says the same thing
for every set and is the encoding of "set", not an extra hypothesis about Z or Q.  The union
and intersection indicators at x are the standard forms

    union at x         iZ + iQ - iZ * iQ
    intersection at x  (union at x) * iQ

so `x in (Z u Q) n Q` is the equation `(iZ + iQ - iZ * iQ) * iQ = 1`.

How nonemptiness is carried.  Nonemptiness is an existential statement, so it is carried by
its witness.  Q nonempty is instantiated by choosing a point p and taking `p in Q`; that is
exactly the existential instantiation the ledger names as this obligation's single step, and
it is a rule of proof, not an extra hypothesis.  The conclusion is proved by exhibiting the
same p in the intersection: once `p in (Z u Q) n Q` is shown, p is a witness of the
intersection's nonemptiness.  Nothing about the size of the universe is assumed; the kernel
theorem is pointwise for an arbitrary p and arbitrary sets Z, Q.

What this program checks, exactly:
  * `the_boolean_kernel_of_the_membership_equivalence`: R7-E15 pointwise.  For every point p
    of arbitrary sets Z, Q, the indicator of `(Z u Q) n Q` at p equals the indicator of Q at
    p.  Its only givens are the Boolean indicator laws; it assumes no set relation between Z
    and Q.
  * `the_four_row_truth_table_of_the_kernel`: the same Boolean identity ((z or q) and q) iff q
    on its four truth-table rows, as named in the ledger.
  * `g3942_the_micro_implication`: the micro-implication after existential instantiation.
    The chosen witness p of Q has iQ = 1; the intersection indicator at p is shown to be 1.
    Its explicit antecedent is exactly `p in Q`, the instantiated form of `Q nonempty`; it
    assumes nothing about p's membership in Z.
  * `every_finite_universe_case_holds`: a check, not the proof.  It visits every Z and every
    nonempty Q among the subsets of a four-point universe, chooses p in Q, and confirms that
    p lies in (Z u Q) n Q.  A finite universe cannot replace the pointwise theorem, which
    covers every point of an arbitrary universe.

What this program does NOT claim:
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The desired
    conclusion `(intersection indicator) = 1` is not assumed anywhere; the only givens are
    the Boolean indicator law in the kernel theorem and `iQ = 1` in the instantiation theorem.
  * It does not prove child r7, nor any other row of the R7 ledger, and it does not close
    parent R.

Joins made by reading: none.  The passage from the pointwise kernel plus the chosen witness to
the nonemptiness conclusion is the existential instantiation that the ledger assigns to this
micro-obligation, and the program carries it out by exhibiting the witness.
"""

from chemlean import *

# --- R7-E15: the Boolean kernel at an arbitrary point -------------------------------------------


@theorem
def the_boolean_kernel_of_the_membership_equivalence():
    """R7-E15 pointwise: for every point p of arbitrary sets Z, Q,

        p in (Z u Q) n Q  iff  p in Q,

    written with indicators: `(iZ + iQ - iZ*iQ) * iQ = iQ`.

    The only givens are the Boolean indicator laws for Z and Q.  No relation between Z and Q
    is assumed; z and q range over every pair of indicator values.
    """
    iZ = unknown("iZ")
    iQ = unknown("iQ")
    with given(iZ * (1 - iZ) == 0, iQ * (1 - iQ) == 0):
        iUnion = iZ + iQ - iZ * iQ
        return show(iUnion * iQ == iQ)


@theorem
def the_four_row_truth_table_of_the_kernel():
    """The four-row truth table of R7-E15: ((z or q) and q) equals q on every row.

    This is the finite Boolean check named in the ledger.  The symbolic theorem above is the
    proof; this check confirms each of the four rows of the table.
    """
    for z in (0, 1):
        for q in (0, 1):
            left = (z or q) and q
            if bool(left) != bool(q):
                return False
    return True


# --- R7-E17: existential instantiation of Q nonempty --------------------------------------------


@theorem
def g3942_the_micro_implication():
    """Q nonempty implies (Z u Q) n Q nonempty, by existential instantiation.

    Choose the point p that Q's nonemptiness supplies; for that p, `iQ = 1`.  This given is the
    instantiated antecedent `p in Q`, not an extra hypothesis.  The union indicator at p is

        iZ + 1 - iZ*1 = 1,

    so the intersection indicator at p is `1 * 1 = 1`.  Thus p is in (Z u Q) n Q, an exhibited
    witness of its nonemptiness.  The membership iZ of p in Z is arbitrary, so every case of
    the sets is covered.
    """
    iZ = unknown("iZ")
    iQ = unknown("iQ")
    with given(iQ == 1):
        iUnion = iZ + iQ - iZ * iQ
        return show(iUnion * iQ == 1)


# --- Check over every subset of a finite universe -----------------------------------------------


@theorem
def every_finite_universe_case_holds():
    """A check, not the proof: every Z and every nonempty Q among the subsets of
    {0, 1, 2, 3} satisfies (Z u Q) n Q nonempty.

    There are 16 subsets Z and 15 nonempty subsets Q, so 240 cases.  For each, the program
    chooses p in Q (existential instantiation on the concrete set) and checks p in
    (Z u Q) n Q.  The pointwise theorem above is what proves the arbitrary-universe case; this
    loop only confirms that no finite trace of the statement is missing.
    """
    universe = frozenset(range(4))
    subsets = tuple(frozenset(i for i in universe if (mask >> i) & 1) for mask in range(1 << 4))
    seen = 0
    for z_set in subsets:
        for q_set in subsets:
            if not q_set:
                continue
            p = next(iter(q_set))
            if p not in (z_set | q_set) & q_set:
                return False
            seen += 1
    return seen == 16 * 15


# Prints:
#
#     g3942 checked
#
@main
def show_it():
    print("g3942 checked")
