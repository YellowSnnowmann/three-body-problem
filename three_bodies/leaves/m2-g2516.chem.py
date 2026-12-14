"""Micro-obligation g2516, ledger row H71-E04 for consumer child H71 ("Exclude a last outward
leg with no return" / the (3)-exclusion) under H7.  See m2-g2516.md.

The exact claim, from m1-extract-h71.md row H71-E04 and from shard-1.json at gid g2516:

    H: -5*h <= t_launch <= 5*h;  -h <= t - t_launch <= h.
    C: -6*h <= t <= 6*h  (equivalently  abs(t) <= 6*h).
    Step: add the two interval inclusions componentwise: -5h + (-h) = -6h and 5h + h = 6h;
    a real interval is the absolute-value bound.

The antecedents are stated exactly as above -- four order inequalities over the three real
unknowns `t`, `t_launch`, `h`.  The lower launch bound and the upper launch bound are two
separate `given` claims; together with the two bounds on `t - t_launch` they are exactly the
micro-implication's hypotheses, and nothing else is assumed.  `abs(t)` is the chemlean square
root of `t**2`; the absolute-value form of the conclusion needs `h >= 0`, which is *not* a
hypothesis but a consequence of the launch bounds (`-5*h <= t_launch <= 5*h` forces
`-5*h <= 5*h`, hence `h >= 0`).  The program obtains it from the same givens, so the `abs`
conjunct is proved, not assumed.

JOINS MADE BY READING: none.  The single step is componentwise addition of two real intervals,
carried out by the existing chemlean proof search (`show`) and no new rule.  There is no
`sorry`, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float run.  The result is independent of `chi` and of arc
completeness, so it holds over both complete and incomplete arcs of length `4 pi`.  The desired
conclusion is not hidden among the givens: neither `-6*h <= t` nor `t <= 6*h` nor
`abs(t) <= 6*h` is a `given` claim.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: three real unknowns.  The four hypotheses
# below are carried as `given` claims on the theorem and nothing else is assumed.
t = unknown("t")
t_launch = unknown("t_launch")
h = unknown("h")


@theorem
def the_launch_window_plus_the_drift_puts_t_in_a_twice_wider_window():
    """-5h <= t_launch <= 5h and -h <= t - t_launch <= h  give  -6h <= t <= 6h and abs(t) <= 6h.

    Add the two inclusions componentwise.  The lower end: -5h + (-h) = -6h <= t_launch +
    (t - t_launch) = t.  The upper end: t = t_launch + (t - t_launch) <= 5h + h = 6h.  The
    launch bounds also force h >= 0, since -5h <= 5h; with h >= 0 the real interval
    -6h <= t <= 6h is exactly the absolute-value bound abs(t) <= 6h.  All three conjuncts are
    shown for every real value of the unknowns meeting the hypotheses; no case is taken by hand
    and none is dropped.
    """
    with (
        given(-5 * h <= t_launch),
        given(t_launch <= 5 * h),
        given(-h <= t - t_launch),
        given(t - t_launch <= h),
    ):
        return show(-6 * h <= t) and show(t <= 6 * h) and show(abs(t) <= 6 * h)
