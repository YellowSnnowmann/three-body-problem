"""Micro-obligation g0056, serving consumer MS-07 (child `m1o-no-summable-shortcut`, parent M1).

The task, stated exactly:

  Hypotheses:
    d_n = -C / (n + n0)                     for every n >= 0,
    u_{n+1} = u_n + d_n                     for every n >= 0,
    u_0 real.
  Conclusion:
    for every n >= 0,  u_n = u_0 - C * sum_{k=0}^{n-1} 1 / (k + n0).
  Single step:
    induction on n; the empty n = 0 sum is 0 and each step adds d_n.

How the claim is carried.  Chemlean has no expression for `sum_{k=0}^{n-1}` with the length n
an unknown whole number.  The finite sum is therefore carried the way the language carries a
finite count: by `repeats`, which is proof by induction.  The running state is

    u  ->  u + d          the margin, one step adds d_n,
    S  ->  S + t          the partial sum, one step adds the term t = 1/(k+n0),
    k  ->  k + 1          the step index; at a step k is the old index n,

starting from u = u_0, S = 0 (the empty sum) and k = 0.  The induction's invariant is

    u == u_0 - C * S,

which is the conclusion with S the partial sum; the start proves the n = 0 case and one step
proves the n -> n+1 case.  The recurrence hypotheses are put in `each`, never in `keeps`:

    d + C * t == 0     is  d_n = -C * t = -C / (n + n0),
    t * (k + n0) == 1  is  t = 1 / (k + n0),

with k the old index n, and `t` and `d` new numbers at each step while k increments.  These
are exactly the two recurrence hypotheses of the obligation, not the conclusion.  The second
relation is satisfiable at a step only when k + n0 is not zero, so the well-definedness of the
quotient is carried by the hypothesis itself and no separate domain on n0 is added: where
k + n0 is zero the obligation's hypothesis `d_n = -C/(n+n0)` has no value and fails, and the
implication is vacuous there, as it should be.

Joins made by reading: none.  The recurrence (start 0, add the term 1/(k+n0)) is the
definition of the finite partial sum sum_{k=0}^{n-1} 1/(k+n0); `repeats` checks the induction
with its own rule.  No hand join supplies the identity.  No source is used, no other leaf is
composed in, no float is used, there is no A06 integral, no A15 trigonometry and no
wave-integral composition.  No `sorry`, and no desired conclusion is placed among the givens.
"""

from chemlean import *

# Fixed data of the obligation: the constant C (any real), the shift n0, and u_0 real.
C = unknown("C")
n0 = unknown("n0")
u0 = unknown("u_0")

# The running state: the margin u_n, the partial sum S_n, and the old step index k.
u = unknown("u")
S = unknown("S")
k = unknown("k")

# The new numbers of a step: the change d_n and the term 1/(k+n0) with k the old index.
d = unknown("d")
t = unknown("t")


@theorem
def g0056_the_margin_is_the_start_minus_C_times_the_partial_sum():
    """For every n >= 0: u_n = u_0 - C * sum_{k=0}^{n-1} 1/(k+n0).

    `repeats` is proof by induction over the number of steps, so it covers every n >= 0.
    The start u = u_0, S = 0, k = 0 is the empty n = 0 sum.  One step adds d to u, the term
    t = 1/(k+n0) to S, and 1 to the index, with d + C*t = 0, so the invariant
    u == u_0 - C*S is kept: (u_0 - C*S) + d = u_0 - C*(S + t).  Hence after n steps
    u = u_0 - C*S_n where S_n = sum_{k=0}^{n-1} 1/(k+n0).
    """
    return repeats(
        [(u, u + d), (S, S + t), (k, k + 1)],
        start=[(u, u0), (S, 0), (k, 0)],
        keeps=[u == u0 - C * S],
        new=[d, t],
        each=[d + C * t == 0, t * (k + n0) == 1],
    )


@theorem
def the_invariant_reads_as_the_conclusion():
    """With u + C*S == u_0 the same identity as u == u_0 - C*S: the rearrangement is exact.

    This isolates the single algebraic rearrangement of the conclusion (subtract C*S from
    both sides) for every real C, S, u_0 and u.  It is a cross-check of the form of the kept
    invariant, not a separate induction.
    """
    with given(u + C * S == u0):
        return show(u == u0 - C * S)


@theorem
def the_empty_sum_starts_the_margin_at_u0():
    """The n = 0 case directly: S = 0 and u = u_0 give u = u_0 - C*0 = u_0."""
    with given(S == 0, u == u0):
        return show(u == u0 - C * S)
