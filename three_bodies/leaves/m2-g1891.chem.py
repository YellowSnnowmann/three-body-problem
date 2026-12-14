"""Leaf m2-g1891: the dyadic block floor ``sum_{n=N+1}^{2N} C/n >= C/2``.

Canonical micro-obligation g1891, consumer MS-04 of child ``m1o-no-summable-shortcut``
under parent M1. Ledger entry: undefined. The wording is row MS-04 of
``m1-extract-m1o-no-summable-shortcut.md``, read and matched here.

Exact hypotheses: N >= 1; C > 0.
Exact conclusion: sum_{n=N+1}^{2N} C/n >= C/2.
Single step: N terms, each n <= 2N so C/n >= C/(2N); the sum >= N * C/(2N) = C/2.

STATUS: this leaf does **not** close the obligation. chemlean has no finite sum and no
bounded induction: a ``repeats`` proof holds after *any* number of steps, and its result
cannot be taken at one chosen step count. The last step -- applying the k-term
aggregation at k = N -- therefore cannot be stated or checked. The program proves the
three checkable parts and no more:

  1. ``each_term_is_at_least_the_block_floor``: from n <= 2 N, n > 0, N > 0, C > 0, in
     multiplied form ``C * (2 N) >= C * n``.
  2. ``the_floor_terms_sum_to_the_block_floor``: by ``repeats``, for every count k, k
     terms each >= C/(2N) aggregate to ``total * (2 N) >= k * C`` (start 0, one term per
     step).
  3. ``the_block_arithmetic_reaches_C_over_2``: from N > 0 and an aggregate
     ``S * (2 N) >= N * C``, in multiplied form ``S * 2 >= C``.

The unbridged step is (2) at count = N, that is ``total * (2 N) >= N * C``. chemlean
refuses to instantiate a ``repeats`` result at a chosen step count (exact error in
``m2-g1891.md``), and it refuses a ``while`` over an unknown N. Theorems 1 to 3 are true
as stated; none of them is the micro-obligation, and no false claim is asserted.

Joins made by reading (no program checks them): the identification of the first N
abstract terms with C/(N+1), ..., C/(2N), and the instantiation at k = N. **Neither is
made here.** They are listed as the blocker, not used as a join, so this leaf claims no
closure.

No ``sorry``, no cited source, no integral (A06), no trigonometry (A15), no composition
with another leaf, and no float.

"""

from chemlean import *

N = unknown("N")
C = unknown("C")
n = unknown("n")
term = unknown("term")
total = unknown("total")
count = unknown("count")
S = unknown("S")


@theorem
def each_term_is_at_least_the_block_floor():
    """Given n <= 2 N, n > 0, N > 0, C > 0: C * (2 N) >= C * n.

    This is ``C/n >= C/(2N)`` in multiplied form. Multiplying ``n <= 2N`` by ``C > 0``
    gives it directly. Since n > 0 and N > 0, dividing by the positive ``2 N n`` recovers
    ``C/n >= C/(2N)``.
    """
    with given(n <= 2 * N, n > 0, N > 0, C > 0):
        return show(C * n <= C * (2 * N))


@theorem
def the_floor_terms_sum_to_the_block_floor():
    """For every count k >= 0: k terms each >= C/(2N) aggregate to at least k C/(2N).

    ``count`` and ``total`` start at 0. Each step adds 1 to ``count`` and one ``term`` to
    ``total``. The kept claim ``total * (2 N) >= count * C`` is the aggregated bound
    multiplied by 2N; ``count >= 0`` is kept so that the multiplication is sound.
    ``each`` assumes ``term * (2 N) >= C``, the per-term bound, at every step.

    ``repeats`` checks this for every step count. It does not choose one, so it does not
    by itself give the N-term case; see the module docstring.
    """
    with given(N > 0, C > 0):
        return repeats(
            [(count, count + 1), (total, total + term)],
            start=[(count, 0), (total, 0)],
            keeps=[total * (2 * N) >= count * C, count >= 0],
            new=[term],
            each=[term * (2 * N) >= C],
        )


@theorem
def the_block_arithmetic_reaches_C_over_2():
    """Given N > 0 and S * (2 N) >= N * C: S * 2 >= C.

    This is the last arithmetic move, conditional on the aggregated bound at the N-term
    block. It does not supply that bound. ``N * (2 S - C) >= 0`` with ``N > 0`` gives
    ``2 S - C >= 0``.
    """
    with given(N > 0, S * (2 * N) >= N * C):
        return show(S * 2 >= C)
