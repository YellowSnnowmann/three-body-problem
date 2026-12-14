"""Leaf m2-g3820: under the gate no switch through the shared body can happen.

Canonical micro-obligation g3820, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-09"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g3820.

Exact hypotheses: p > 0, l == y*p, y < t, t < 1, l >= p.
Exact conclusion: the switch state is impossible: S2C-06 gives l < p while S2C-07
gives y >= 1.
Single step: contradiction of l < p with l >= p (equivalently y < 1 with y >= 1).

The five hypotheses are jointly unsatisfiable, so chemlean's `given` refuses to assume
them all at once (it insists some case meet everything given).  The impossible state is
therefore written in the two equivalent forms chemlean can check without assuming a
false thing:

  * `g3820` proves the negation of the conjunction of all five antecedents -- every
    antecedent is written out, and on every case one conjunct fails; and
  * `the_switch_rule_is_excluded_by_the_gate` proves the equivalent implication
    H1..H4 -> not H5 with the first four hypotheses as `given`, whose given set is
    satisfiable.

The gate gives `l < p` (the chain S2C-03, S2C-04, S2C-05 below, as in S2C-06); the
switch rule gives `y >= 1` (S2C-07); the two bounds `l < p` and `l >= p` cannot both
hold.  The equivalent ratio form is checked too: the gate gives `y < 1` (S2C-08), and
`y < 1` with `y >= 1` cannot both hold.

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic over the real unknowns `p`, `l`, `y`, `t`: one substitution, two
multiplications by the positive number `p`, transitivity, and the exclusion of
`x < p` with `x >= p`.  There is no flow, no hand join, no cited source, no integral
(A06), no trigonometry (A15) and no wave composition.  No float is used.  The
antecedents are exactly those of the micro-implication: `p > 0`, `l == y*p`, `y < t`,
`t < 1`, `l >= p`, with no `given` added and no case dropped.  The desired conclusion
is not among the givens: `l >= p` is the switch rule, the negation of the conclusion
"no switch", not the conclusion itself.
"""

from fractions import Fraction as Q

from chemlean import *

# The four quantities of the micro-obligation.  The Python name is `ell`; the
# quantity is the `l` of the obligation (ruff's E741 forbids a bare `l`).
ell, y, t, p = unknown("l"), unknown("y"), unknown("t"), unknown("p")

# The two quantities of the strict-order chain S2C-05.
a, b, c = unknown("a"), unknown("b"), unknown("c")


# --- S2C-03: substitute l = y*p, then multiply y < t by p > 0 --------------------------------


@theorem
def s2c_03_the_gate_ratio_scales_the_gap():
    """l == y*p, y < t and p > 0 give l < t*p.

    Replace l by y*p, then multiply both sides of y < t by the positive number p.
    """
    with given(ell == y * p, y < t, p > 0):
        return show(ell < t * p)


# --- S2C-04: multiply t < 1 by p > 0 --------------------------------------------------------


@theorem
def s2c_04_a_factor_below_one_shrinks_the_product():
    """t < 1 and p > 0 give t*p < p.

    Multiply both sides of t < 1 by the positive number p, and write 1*p as p.
    """
    with given(t < 1, p > 0):
        return show(t * p < p)


# --- S2C-05: transitivity of < --------------------------------------------------------------


@theorem
def s2c_05_a_chain_of_strict_orders_is_strict():
    """a < b and b < c give a < c, for every triple of reals."""
    with given(a < b, b < c):
        return show(a < c)


# --- S2C-06: the gate gives l < p -----------------------------------------------------------


@theorem
def s2c_06_the_gate_puts_the_gap_below_p():
    """l == y*p, y < t, t < 1, p > 0  ==>  l < p.

    The chain l = y*p < t*p < p: S2C-03 gives l < t*p, S2C-04 gives t*p < p, and
    S2C-05 joins them.
    """
    with given(ell == y * p, y < t, t < 1, p > 0):
        return show(
            ell < p,
            using=[
                s2c_03_the_gate_ratio_scales_the_gap(),
                s2c_04_a_factor_below_one_shrinks_the_product(),
            ],
        )


# --- S2C-07: the switch rule gives y >= 1 ---------------------------------------------------


@theorem
def s2c_07_the_switch_rule_forces_the_ratio_at_least_one():
    """p > 0, l == y*p and l >= p give y >= 1.

    Divide `l >= p` by the positive number `p`: `l / p >= 1`.  Substitute `l = y*p`:
    `y*p / p = y`, so `y >= 1`.
    """
    with given(p > 0, ell == y * p, ell >= p):
        return show(y >= 1)


# --- S2C-08: the gate gives y < 1 -----------------------------------------------------------


@theorem
def s2c_08_the_gate_forces_the_ratio_below_one():
    """y < t and t < 1 give y < 1, by transitivity of <."""
    with given(y < t, t < 1):
        return show(y < 1)


# --- The two contradictions ----------------------------------------------------------------


@theorem
def a_strict_below_and_an_at_least_cannot_both_hold():
    """For every real x and p, not (x < p and x >= p).

    The two bounds are mutually exclusive: x < p and x >= p together give x < x.
    """
    return show(not (ell < p and ell >= p))


@theorem
def a_below_one_and_an_at_least_one_cannot_both_hold():
    """For every real y and t, not (y < 1 and y >= 1).

    The ratio form of the same exclusion: y < 1 and y >= 1 together give y < y.
    """
    return show(not (y < 1 and y >= 1))


@theorem
def the_switch_rule_is_excluded_by_the_gate():
    """l == y*p, y < t, t < 1 and p > 0 give not (l >= p).

    S2C-06 gives l < p; the two bounds cannot both hold, so l >= p fails.  The four
    givens are satisfiable, so this is a legal implication; the fifth hypothesis,
    l >= p, is the conclusion negated and is not dropped.
    """
    with given(ell == y * p, y < t, t < 1, p > 0):
        return show(
            not (ell >= p),
            using=[
                s2c_06_the_gate_puts_the_gap_below_p(),
                a_strict_below_and_an_at_least_cannot_both_hold(),
            ],
        )


@theorem
def the_ratio_switch_rule_is_excluded_by_the_gate():
    """l == y*p, y < t, t < 1 and p > 0 give not (y >= 1) on the equivalent ratio route.

    S2C-08 gives y < 1; y < 1 with y >= 1 cannot both hold.  This is the "equivalently
    y < 1 with y >= 1" form of the same contradiction.
    """
    with given(ell == y * p, y < t, t < 1, p > 0):
        return show(
            not (y >= 1),
            using=[
                s2c_08_the_gate_forces_the_ratio_below_one(),
                a_below_one_and_an_at_least_one_cannot_both_hold(),
            ],
        )


# --- g3820: the impossible switch state -----------------------------------------------------


@theorem
def g3820():
    """The five hypotheses cannot all hold.

    p > 0, l == y*p, y < t, t < 1, l >= p are jointly unsatisfiable.  Written as the
    negation of their conjunction: every antecedent is present, and on every case one
    conjunct fails.  S2C-06 gives l < p under the first four; S2C-07 gives y >= 1 under
    p > 0, l == y*p and l >= p; either bound contradicts l >= p / the gate.  The two
    implications checked above name those contradictions; here the negation is closed
    directly over every case, so no false hypothesis is assumed.
    """
    return show(not (p > 0 and ell == y * p and y < t and t < 1 and ell >= p))


# --- Non-vacuity: an exact rational instance of the four satisfiable hypotheses -------------


P0, L0, Y0, T0 = Q(1), Q(1, 2), Q(1, 2), Q(3, 4)


@theorem
def an_exact_instance_meets_the_four_hypotheses_and_refutes_the_fifth():
    """p = 1, l = 1/2, y = 1/2, t = 3/4: H1..H4 hold and l >= p fails.

    The first four hypotheses are satisfiable and the switch rule fails there, so the
    span of the implication is non-empty and the impossible state is real only when the
    switch rule is added.
    """
    return P0 > 0 and L0 == Y0 * P0 and Y0 < T0 and T0 < 1 and not (L0 >= P0) and not (Y0 >= 1)


@main
def show_it():
    print("g3820 checked")
