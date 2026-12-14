"""Leaf m2-g2243: the scan count grows, and the total work is at most c times the last scan.

Canonical micro-obligation g2243, consumer `T2-M10` of child `T2`.  Ledger entry: undefined.

Exact hypotheses:

    N(s) = min(n, s) * |W_s|;
    min(n, s) is nondecreasing in s;
    |W_s| is nondecreasing in s;
    c >= 1.

Exact conclusion:

    N(s) <= N(s + 1) for all s;
    sum_{s=1}^{c} N(s) <= c * N(c).

Single step: a product of nondecreasing naturals is nondecreasing; a sum of at most c terms,
each at most N(c), is at most c * N(c).

Both factors are counts: `min(n, s)` is a minimum of two naturals and `|W_s|` is an absolute
value, so each is at least 0.  That is the definition of `N`, not a further hypothesis, and it
is the only reading of the word "naturals" used below.  Monotonicity is what the micro-
implication assumes, so it enters as `given` or as `each` at every step and is never shown.

Joins made by reading (no program checks them): none.  Every step is order arithmetic on the
unknowns below.  There is no flow, no composition with another leaf, no cited source, no
definite integral (A06), no trigonometry (A15), no wave composition, and no float.  No claim is
weakened and no case is dropped: the arguments hold for arbitrary consecutive indices and for
every c >= 1.
"""

from chemlean import *


@theorem
def the_scan_count_does_not_decrease():
    """Under 0 <= m <= m' and 0 <= w <= w':  m * w <= m' * w'.

    `m`, `m'` stand for two consecutive values `min(n, s)`, `min(n, s + 1)` of the first factor,
    and `w`, `w'` for two consecutive values `|W_s|`, `|W_{s + 1}|` of the second.  The two
    nondecreasing antecedents say exactly `m <= m'` and `w <= w'`; the two factors are counts,
    so `m, m', w, w' >= 0`.  Since `s` is arbitrary, this is `N(s) <= N(s + 1)` for every `s`.

    Multiply `m <= m'` by `w >= 0`: `m w <= m' w`.  Multiply `w <= w'` by `m' >= 0`:
    `m' w <= m' w'`.  Chaining gives `m w <= m' w'`.
    """
    m, m_next, w, w_next = unknown("m"), unknown("m_next"), unknown("w"), unknown("w_next")
    with given(m >= 0, m <= m_next, w >= 0, w <= w_next):
        return show(m * w <= m_next * w_next)


@theorem
def the_total_work_is_at_most_c_times_the_last_scan_count():
    """Under the two nondecreasing antecedents:  sum_{s=1}^{c} N(s) <= c * N(c) for every c >= 1.

    The induction runs over the length `c` of the sum.  `count` is the number of terms so far,
    `mm` and `ww` are the current factors `min(n, count)` and `|W_count|`, and `total` is the sum
    so far, so the invariant `total <= count * mm * ww` says `sum_{s=1}^{count} N(s) <= count *
    N(count)`.  It starts at `count = 1` with `total = N(1)`, and so holds after any number of
    further steps, that is for every `c >= 1`.

    A step takes the next pair of factors `mmn, wwn` with `mm <= mmn` and `ww <= wwn` (the two
    monotone antecedents, assumed at every step as the micro-implication assumes them) and adds
    `mmn * wwn = N(count + 1)` to `total`.  From `total <= count * mm * ww`, the monotonicity of
    both nonnegative factors, and `count >= 0`, comes `total <= count * mmn * wwn`; adding
    `mmn * wwn` to both sides gives `total + mmn * wwn <= (count + 1) * mmn * wwn`.  The
    nonnegativity of the factors is kept too, being needed to multiply the two inequalities.
    """
    count, total = unknown("count"), unknown("total")
    mm, ww = unknown("mm"), unknown("ww")
    mm_next, ww_next = unknown("mm_next"), unknown("ww_next")
    mm_first, ww_first = unknown("mm_first"), unknown("ww_first")
    with given(mm_first >= 0, ww_first >= 0):
        return repeats(
            [
                (count, count + 1),
                (mm, mm_next),
                (ww, ww_next),
                (total, total + mm_next * ww_next),
            ],
            start=[
                (count, 1),
                (mm, mm_first),
                (ww, ww_first),
                (total, mm_first * ww_first),
            ],
            keeps=[total <= count * mm * ww, count >= 0, mm >= 0, ww >= 0],
            new=[mm_next, ww_next],
            each=[mm <= mm_next, ww <= ww_next],
        )
