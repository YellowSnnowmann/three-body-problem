"""Micro-obligation g1453, for consumers H5-33 and HMS-10 (child h5-hyperbolic-max-step, parent H5).

Ledger entry: undefined.  The exact statement is row H5-33 of `m1-extract-h5.md`, which is
also row HMS-10 of `m1-extract-h5-hyperbolic-max-step.md`; both rows were read.

Exact hypotheses:
    c >= 1;  mu >= 0;  r0 >= 0;
    Mj <= mu  or  Mj <= r0 * c^(-(n-j))  or  Mj <= r0 * c^(-j);
    min(j, n-j) <= n-j;  min(j, n-j) <= j.
Exact conclusion:  Mj <= max(mu, r0 * c^(-min(j, n-j))).
Single step: case split; c >= 1 reverses each exponent comparison.

WHY THE LITERAL OBLIGATION IS NOT PROVED HERE
  A chemlean claim may hold powers only with whole-number exponents.  A base raised to an
  unknown exponent is rejected before proof search ("the power of an unknown has to be a whole
  number").  So `c ** (-(n - j))`, `c ** (-j)` and `c ** (-min(j, n - j))`, with `n` and `j`
  free reals, are not terms of the claim language.  The single step also needs that `c >= 1`
  makes the map `x -> c**x` nondecreasing, i.e. `c^(-(n-j)) <= c^(-min)` from `min <= n-j`;
  chemlean has no rule that produces this for an unknown exponent (`exp` and `log` of an
  unknown are not in the language either).  Supplying `c^(-(n-j)) <= c^(-min)` as a `given`
  would add antecedents that H5-33 does not list.  Hence the literal obligation cannot be
  discharged with the existing rules under exactly its stated antecedents.

WHAT THIS PROGRAM DOES PROVE
  Naming the three powers `P = c^(-(n-j))`, `Q = c^(-j)`, `S = c^(-min(j,n-j))`, the whole
  argument except for the two exponent facts is exact order algebra, and it is checked here:

  * `the_flat_maximum_covers_the_three_ways` (S-free): from the exact three-way disjunction
    alone, `Mj <= max(mu, r0*P, r0*Q)`.  This is the entire case split; it adds no antecedent.
  * `the_flat_maximum_is_the_scaled_maximum`: with `r0 >= 0`,
    `max(mu, r0*P, r0*Q) == max(mu, r0*max(P,Q))`.  This is the `min`-to-`max` half of the
    single step, done by order algebra on nonnegative `r0`.
  * `the_scaled_core`: from the same disjunction, `P <= S`, `Q <= S` and `r0 >= 0`,
    `Mj <= max(mu, r0*S)`.  The two extra hypotheses `P <= S`, `Q <= S` are exactly
    what the exponent comparison supplies; they are named, not hidden.
  * `the_min_scale_inequalities_are_needed`: an exact instance where the `P`-disjunct holds but
    the `S`-conclusion fails once `P > S`, so the extra hypotheses are load-bearing, not
    removable.
  * `the_exponents_are_ordered_for_a_sample_index_pair`: the exact index pair `c = 2, n = 5,
    j = 2` satisfies `2^(-(n-j)) <= 2^(-min)` and `2^(-j) <= 2^(-min)`, so the gap facts are
    true for that pair and the `min` computation is right.
  * `literal_integer_exponent_comparison` and `several_literal_exponent_gaps`: when the
    exponent gap is a literal whole number, `c >= 1` DOES give `c^(-big) <= c^(-small)` in
    chemlean.  The only obstruction is that the obligation's gap `(n-j) - min(j,n-j)` is a
    symbolic integer, not a literal one.

No `sorry`, no hand join inside the checked theorems, no cited source, no A06 integral, no A15
trigonometry, no composition with another leaf, and no float.  No desired conclusion is written
as a `given`; the `P <= S`, `Q <= S` of `the_scaled_core` are the exponent comparison exposed as
hypotheses, not the conclusion.  The one join made by reading is the identification of `P,Q,S`
with the three real powers and the monotonicity that gives `P <= S`, `Q <= S`; it is stated
openly below and is the reason this leaf reports a gap, not a proof of g1453.
"""

from chemlean import *

# Mj, mu, r0 are the obligation's reals.  P, Q, S stand for the three real powers
# c^(-(n-j)), c^(-j), c^(-min(j,n-j)); their ordering P <= S, Q <= S is the exponent fact
# chemlean cannot express for a symbolic exponent.  They are named here, not assumed.
Mj, mu, r0, P, Q, S = (unknown(name) for name in ("Mj", "mu", "r0", "P", "Q", "S"))
c = unknown("c")


@theorem
def the_flat_maximum_covers_the_three_ways():
    """The case split, S-free: if `Mj <= mu or Mj <= r0 P or Mj <= r0 Q`, then

        Mj <= max(mu, r0 P, r0 Q).

    The three disjuncts are the three cases of the single step.  The maximum of the three right
    sides is at least whichever one the case lands on, so it is at least `Mj`.  No positivity of
    `r0`, `P` or `Q` is used: `max` is an upper bound on its arguments outright.
    """
    with given(Mj <= mu or Mj <= r0 * P or Mj <= r0 * Q):
        return show(Mj <= max(mu, r0 * P, r0 * Q))


@theorem
def the_flat_maximum_is_the_scaled_maximum():
    """With `r0 >= 0`, `max(mu, r0 P, r0 Q) == max(mu, r0 * max(P, Q))`.

    This is the `min`-to-`max` half of the single step: `r0 * c^(-min) = r0 * max(c^(-(n-j)),
    c^(-j)) = max(r0 c^(-(n-j)), r0 c^(-j))`, because `-min(j,n-j) = max(-(n-j), -j)` and `r0`
    is nonnegative.  It is pure order algebra on the three right sides.
    """
    with given(r0 >= 0):
        return show(max(mu, r0 * P, r0 * Q) == max(mu, r0 * max(P, Q)))


@theorem
def the_scaled_core():
    """The core with the scale `S` named: if `Mj <= mu or Mj <= r0 P or Mj <= r0 Q`, and
    `P <= S`, `Q <= S`, `r0 >= 0`, then

        Mj <= max(mu, r0 S).

    `P <= S` and `Q <= S` are the two exponent comparisons `c^(-(n-j)) <= c^(-min)` and
    `c^(-j) <= c^(-min)` exposed as hypotheses.  Together with `r0 >= 0` they give `r0 P <= r0 S`
    and `r0 Q <= r0 S`, so each of the three disjuncts lands below `max(mu, r0 S)`.  This is the
    single step with only the real-exponent facts left out.
    """
    with given(
        Mj <= mu or Mj <= r0 * P or Mj <= r0 * Q,
        P <= S,
        Q <= S,
        r0 >= 0,
    ):
        return show(Mj <= max(mu, r0 * S))


@theorem
def the_min_scale_inequalities_are_needed():
    """The hypotheses `P <= S`, `Q <= S` are not removable.

    Exact instance: `mu = 0`, `r0 = 1`, `P = 4`, `Q = 0`, `Mj = 3`, `S = 1`.  The `P`-disjunct
    `Mj <= r0 P` holds (`3 <= 4`), so the three-way hypothesis holds, but the conclusion
    `Mj <= max(mu, r0 S)` fails (`3 <= 1` is false).  So dropping `P <= S` (here `4 <= 1`,
    false) breaks the implication; the exponent comparison is exactly the missing premise.
    """
    return show(max(0, 1 * 4, 1 * 0) >= 3 and not (max(0, 1 * 1) >= 3))


@theorem
def the_exponents_are_ordered_for_a_sample_index_pair():
    """The gap facts hold for the exact index pair `c = 2, n = 5, j = 2`.

    Here `n-j = 3` and `min(j,n-j) = min(2,3) = 2`, so `P = 2^(-3)`, `Q = 2^(-2)` and
    `S = 2^(-2)`.  Then `P <= S` (`1/8 <= 1/4`), `Q <= S` (`1/4 <= 1/4`), and the `min` is
    computed correctly.  This is one pair, exact fraction arithmetic; it is a check of the gap
    facts, not a proof of them for all pairs.
    """
    return show(
        min(2, 5 - 2) == 2
        and 2 ** (-min(2, 5 - 2)) >= 2 ** (-(5 - 2))
        and 2 ** (-min(2, 5 - 2)) >= 2 ** (-2)
    )


@theorem
def literal_integer_exponent_comparison():
    """When the exponent gap is a literal whole number, `c >= 1` gives `c^(-3) <= c^(-1)`.

    `c^(-1) - c^(-3) = (c^2 - 1)/c^3 >= 0` for `c >= 1`.  chemlean proves this because `-3`
    and `-1` are literal integers.  The obligation has the same inequality with a symbolic
    exponent gap, which chemlean rejects before search; this theorem shows the mathematics is
    sound and isolates the obstruction to expressibility.
    """
    with given(c >= 1):
        return show(c ** (-3) <= c ** (-1))


@theorem
def several_literal_exponent_gaps():
    """Several literal integer exponent gaps at once, all from `c >= 1`.

    `c^(-3) <= c^(-1)`, `c^(-5) <= c^(-2)`, and the trivial `c^(-4) <= c^(-4)`.  This is the
    exponent monotonicity the single step uses, for literal differences; it does not extend to
    a symbolic `(n-j) - min(j,n-j)` in chemlean's grammar.
    """
    with given(c >= 1):
        return show(c ** (-3) <= c ** (-1) and c ** (-5) <= c ** (-2) and c ** (-4) <= c ** (-4))
