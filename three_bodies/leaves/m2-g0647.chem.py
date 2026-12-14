"""Leaf m2-g0647: the class bound at exponent p is below the one at exponent 3.

Canonical micro-obligation g0647, serving consumer `MS-02` of the child
`m1o-no-summable-shortcut` (node M1 of LEAF_B.md).  The exact text is in shard-0.json at
gid `g0647`; its ledger field points to `m1-extract-m1o-no-summable-shortcut.md`, row MS-02,
which was read.  The task text calls the ledger undefined; the row is quoted in the `.md`.

Exact hypotheses (all of them, and nothing else):

    R >= 1;   R > 0;   p is an integer with p >= 3;   c > 0.

Exact conclusion:

    c R^(-p) <= c R^(-3).

Single step, as in the ledger: R^p = R^3 * R^(p-3), and R^(p-3) >= 1 by induction on p-3,
so 1/R^p <= 1/R^3; multiply by c > 0.

How the integer p and the power R^p are written here.  Chemlean has no expression R**(-p)
with p an unknown whole number: an unknown's power must be a literal whole number
(`Unknown.__pow__`), and no exp or log of an unknown is in the language.  So the whole number
p - 3 is carried the way the language carries a finite count, by `repeats`, which is proof by
induction.  Put q = R^(-(p-3)) and start at p = 3, where q = 1:

    p = 3:                  q = 1,               the conclusion is c R^-3 <= c R^-3;
    one step, p -> p + 1:   q -> q / R,          so q = R^(-(p-3)) still.

After p - 3 steps, q = R^(-(p-3)).  This recurrence *is* the definition of R^(-(p-3)); it is
not a fact imported from another leaf and it is not assumed.  `repeats` proves the invariant
at the start and that one step keeps it, hence it holds after any number of steps, that is,
for every integer p >= 3.

The three kept claims are

    q > 0,   q <= 1,   c * q * R^(-3) <= c * R^(-3).

At the state after p - 3 steps, `q = R^(-(p-3))`, so the third claim is

    c * R^(-(p-3)) * R^(-3) <= c * R^(-3),

which is c R^(-p) <= c R^(-3) by the exponent law R^p = R^3 R^(p-3) of the single step.  The
two power bounds q > 0 and q <= 1 are proved inside the induction, not assumed: they are
0 < R^(-(p-3)) <= 1, which is what makes the reciprocal comparison work.

Joins made by reading (no program checks them): none.  The recurrence is the definition of
R^(-(p-3)), and its step is exactly the exponent law of the single step.  No source is used,
no other leaf is composed in, no float is used, there is no A06 integral, no A15 trigonometry,
and no wave-integral composition.  No `sorry`.

The supporting theorem `the_reciprocal_step` states the algebraic core with q written as a
plain unknown in (0, 1]; it is a cross-check of the step, not the obligation, and its wider
assumptions are not the antecedents of g0647.  The theorems `the_p_equals_three_bound` and
`the_p_equals_four_bound` check the first two states directly, without `repeats`.
"""

from chemlean import *

# R is the radius, c the positive constant, q the state R^(-(p-3)).  Every one is a real
# unknown with no value chosen; the only bounds are in the `given` of each theorem.
R = unknown("R")
c = unknown("c")
q = unknown("q")


@theorem
def g0647():
    """R >= 1, R > 0, c > 0, integer p >= 3  ==>  c R^(-p) <= c R^(-3).

    `q` is R^(-(p-3)).  The induction starts at p = 3 with q = 1, where c R^-3 <= c R^-3.
    One step sends p to p + 1 and q to q / R: the next power of the same reciprocal.  The
    invariant is

        q > 0,   q <= 1,   c * q * R^(-3) <= c * R^(-3).

    At the start q = 1, so the third claim is an equality and the first two are 1 > 0 and
    1 <= 1.  One step: q / R > 0 because q > 0 and R > 0; q / R <= q <= 1 because R >= 1;
    and c (q / R) R^-3 <= c q R^-3 <= c R^-3 because c > 0 and 1 / R <= 1.  `repeats` checks
    the start and that one step keeps all three claims, so they hold after any number of
    steps, that is, for every integer p >= 3.  Nothing is assumed beyond R >= 1, R > 0 and
    c > 0; every integer p >= 3 is covered, and none is sampled, bounded above, or dropped.
    """
    with given(R >= 1, R > 0, c > 0):
        return repeats(
            [(q, q / R)],
            start=[(q, 1)],
            keeps=[
                q > 0,
                q <= 1,
                c * q * R ** (-3) <= c * R ** (-3),
            ],
        )


@theorem
def the_reciprocal_step():
    """The arithmetic of the single step, with the power q written as a plain number.

    With R > 0, c > 0 and 0 < q <= 1: c q R^-3 <= c R^-3.  Dividing q by R^3 keeps it at
    most 1, and multiplying by c > 0 keeps the order.  This is the step's arithmetic, with
    `q` standing in for R^(-(p-3)); the two bounds on q for every p >= 3 are what `g0647`
    supplies and machine-checks.  Its assumptions are deliberately wider, so they are not
    the antecedents of g0647 and are not used as such.
    """
    with given(R > 0, c > 0, q > 0, q <= 1):
        return show(c * q * R ** (-3) <= c * R ** (-3))


@theorem
def the_p_equals_three_bound():
    """The first state p = 3, checked without `repeats`: c R^-3 <= c R^-3."""
    with given(R > 0, c > 0):
        return show(c * R ** (-3) <= c * R ** (-3))


@theorem
def the_p_equals_four_bound():
    """The second state p = 4, checked without `repeats`: c R^-4 <= c R^-3.

    Here q = 1/R.  Since R >= 1, 1/R <= 1, so c R^-1 R^-3 = c R^-4 <= c R^-3.
    """
    with given(R >= 1, R > 0, c > 0):
        return show(c * R ** (-4) <= c * R ** (-3))
