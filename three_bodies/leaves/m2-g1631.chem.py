"""Leaf m2-g1631: the smallest of the three gaps is the gap of some pair.

Micro-obligation g1631, consumer CB-14 of child `m0-confinement-bound` (under parent M0).

The stated claim (supplied with the leaf; the micro-ledger text is the one recorded at gid
g1631):

    H: g = min(r_12, r_13, r_23).
    C: some pair {i,j} has r_ij = g, so d_ij = g for the chosen pair.
    Step: a finite minimum of three values is attained by one of them.

`r_ij` is the gap of pair {i,j}; `d_ij` is the distance between the two bodies of that pair,
which is the same number under its distance name.  The mathematical content of the conclusion
is the disjunction "r_12 = g, or r_13 = g, or r_23 = g"; the clause "so d_ij = g for the
chosen pair" is that equality with the pair's distance written `d` instead of `r`, a renaming
and not an added hypothesis.  No step here is a join, a cited source, a float, A06, A15, a
wave-integral composition, or a `sorry`.

Proof shape.  `min` is not a primitive of the language: like `max` in
`examples/by_cases.chem.py` it is Python's builtin run on the comparisons `r < s`, and asking
one of those takes cases.  So `min(r_12, r_13, r_23)` is evaluated once per order of the three
gaps, and on each such path it is one of `r_12`, `r_13`, `r_23`.  The antecedent `g == min(...)`
then reads `g == r_ij` for the pair the comparisons selected, and the conclusion follows by
the same case split.  Every order of the three gaps is one of these paths, ties included, so
every case is covered and none is dropped.  A `min` of three values is a finite minimum, and
the comparison order used here is exactly the finite search that finds it.
"""

from chemlean import *

# The three gaps and their smallest value.  These are the antecedent's names and nothing else.
r12 = unknown("r12")
r13 = unknown("r13")
r23 = unknown("r23")
g = unknown("g")


@theorem
def a_nearest_pair_attains_the_minimum_gap():
    """g = min(r_12, r_13, r_23)  ==>  r_12 = g or r_13 = g or r_23 = g.

    `min` asks its comparisons, so this theorem is run once for each order of the three gaps.
    On a path the minimum is the gap those comparisons selected, and the antecedent says `g`
    equals it, so that disjunct holds.  The `or` asks its disjuncts in order, so a later path
    carries the earlier ones as false and the selected pair supplies the true one.  Every order
    of the three gaps is one of these paths; ties are on a path too, and none is dropped.
    """
    with given(g == min(r12, r13, r23)):
        return show((r12 == g) or (r13 == g) or (r23 == g))


@theorem
def the_chosen_nearest_pair_has_distance_g():
    """The same statement with the pair's distance written `d_ij` instead of its gap `r_ij`.

    For each pair the distance between its two bodies is its gap, so `d_12`, `d_13`, `d_23`
    are the same numbers as `r_12`, `r_13`, `r_23` under the distance name.  This assigns the
    name and proves nothing new: some pair has `d_ij = g`.
    """
    d12, d13, d23 = r12, r13, r23  # the distance of a pair is its gap: a name, not a number
    with given(g == min(r12, r13, r23)):
        return show((d12 == g) or (d13 == g) or (d23 == g))


@theorem
def the_minimum_is_attained_as_a_zero_difference():
    """g = min(r_12, r_13, r_23)  ==>  (r_12 - g) * (r_13 - g) * (r_23 - g) = 0.

    This is the same case coverage written as one claim: over the reals a product is zero
    exactly when one of its factors is zero, so the equality says one of the three gaps equals
    `g`.  On every path of the minimum one factor is zero, and the product is zero.
    """
    with given(g == min(r12, r13, r23)):
        return show((r12 - g) * (r13 - g) * (r23 - g) == 0)


@theorem
def an_exact_instance_attains_its_minimum_gap():
    """r_12 = 7, r_13 = 5, r_23 = 9, g = 5: g = min and the pair {1,3} attains it.

    Exact whole numbers only.  This is non-vacuity evidence for the theorems above; it is not a
    different or weaker claim and it adds no hypothesis.
    """
    r12_0, r13_0, r23_0, g0 = 7, 5, 9, 5
    return (
        g0 == min(r12_0, r13_0, r23_0)
        and (r12_0 == g0 or r13_0 == g0 or r23_0 == g0)
        and r13_0 == g0
        and (r12_0 - g0) * (r13_0 - g0) * (r23_0 - g0) == 0
    )
