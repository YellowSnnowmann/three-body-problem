"""Leaf m2-g1701: an unstable row grows the maximum by at least 1 + g/2.

Canonical micro-obligation g1701 for the consumer `HMS-04` of the child
`h5-hyperbolic-max-step` (parent `H5`, from `LEAF_B.md`). Ledger entry: undefined.

Joins made by reading, which no program here checks:

- The scalar names below stand for the row's quantities: `M` is the source maximum
  `|y| = M`, `v` the component magnitude on the unstable row, `a` the row rate, `th`
  the relative error rate, `eps` the absolute error, `mu` the small floor, and
  `g` the lower rate bound. The obligation's phrase "unstable row" is the `+` sign in
  the row, so the row's exact statement is `v >= (1+a)*M - (th*a*M + eps)`, which is
  the last antecedent here. This dictionary is a reading, not an algebra step.
- No other join: there is no source, no `sorry`, no hand join, no A06/A15 or wave
  integral, no float, and no composition with another leaf. The program checks the
  scalar implication from exactly its stated antecedents.

Exact hypotheses (exactly the antecedents of the micro-implication):

    g > 0;  g <= a;  a <= 1/8;  th > 0;  th <= 1/8;  k = g/2;
    mu > 0;  M > mu;  eps >= 0;  eps <= th*g*mu;
    v >= (1 + a)*M - (th*a*M + eps).

Exact conclusion:

    v >= (1 + k)*M.

Single step: `eps < th*g*M <= th*a*M`, so
`v >= (1 + a - 2*th*a)*M >= (1 + g*(1 - 2*th))*M >= (1 + g/2)*M`, using `a >= g`
and `1 - 2*th >= 3/4`.
"""

from chemlean import *

g = unknown("g")
a = unknown("a")
th = unknown("th")
k = unknown("k")
mu = unknown("mu")
M = unknown("M")
eps = unknown("eps")
v = unknown("v")

# A single exact witness satisfying every antecedent, so the assumptions are consistent.
# It plays no part in the proof; it only shows the givens do not contradict each other.
EX = [
    g == 1 / 8,
    a == 1 / 8,
    th == 1 / 8,
    k == 1 / 16,
    mu == 1,
    M == 2,
    eps == 1 / 64,
    v == 9 / 4,
]


@theorem
def the_error_is_below_the_row_bound():
    """g > 0, g <= a, th > 0, mu > 0, M > mu, eps >= 0, eps <= th*g*mu  ==>  eps < th*a*M.

    This is the strict first link of the single step: `eps <= th*g*mu < th*g*M <= th*a*M`.
    The middle inequality uses `mu < M` and `th*g > 0`; the last uses `g <= a` and `th*M > 0`.
    """
    with given(
        g > 0,
        g <= a,
        th > 0,
        mu > 0,
        mu < M,
        eps >= 0,
        eps <= th * g * mu,
        example=EX,
    ):
        return show(eps < th * a * M)


@theorem
def the_coefficient_clears_the_gap():
    """g > 0, g <= a, th > 0, th <= 1/8  ==>  (1 + a - 2*th*a) >= (1 + g/2).

    The algebra step of the single step. `a*(1 - 2*th) >= g*(1 - 2*th)` because `a >= g`
    and `1 - 2*th > 0`; and `g*(1 - 2*th) >= g/2` because `1 - 2*th >= 3/4`.
    """
    with given(
        g > 0,
        g <= a,
        th > 0,
        th <= 1 / 8,
        example=EX,
    ):
        return show(1 + a - 2 * th * a >= 1 + g / 2)


@theorem
def the_unstable_row_grows_by_one_plus_g_over_two():
    """All eleven antecedents  ==>  v >= (1 + k)*M, where k = g/2.

    From the row bound and `eps < th*a*M`:
    `v > (1 + a - 2*th*a)*M`. The coefficient bound gives
    `(1 + a - 2*th*a)*M >= (1 + g/2)*M`, and `k = g/2` substitutes. So `v >= (1 + k)*M`.
    """
    with given(
        g > 0,
        g <= a,
        a <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        k == g / 2,
        mu > 0,
        mu < M,
        eps >= 0,
        eps <= th * g * mu,
        v >= (1 + a) * M - (th * a * M + eps),
        example=EX,
    ):
        return show(v >= (1 + k) * M)
