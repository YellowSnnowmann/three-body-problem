"""Leaf m2-g3707: the S2 switch-certificate-carry invariant.

Micro-obligation g3707, consumer S2C-15 (child s2-switch-certificate-carry, under
parent S2).

Exact hypotheses: c > 0; the start is (m, n) = (e, 0); each step sends
(m, n) -> (m - c, n + 1).  Exact conclusion: after any number of steps,
m <= e - c*n.

The proof is one finite induction (`repeats`) on the invariant m <= e - c*n.
At the start m = e and n = 0, so m <= e - c*n is e <= e.  A step replaces m by
m - c and n by n + 1; the claim it must keep becomes
    m - c <= e - c*(n + 1) = (e - c*n) - c,
which is the same bound with c taken from both sides.  So the invariant is kept
by every step and holds after any number of them.

JOINS BY READING (no program checks them):
  J1. The pair (m, n), the start (e, 0) and the step (m, n) -> (m - c, n + 1)
      are the abstract switch-certificate-carry data named by S2C-15.  The
      program proves only the arithmetic invariant of that data; it does not
      model the switch or the certificate it carries.
  J2. "After any number of steps" is read exactly as the induction that
      `repeats` performs: one start case, and one step from numbers nobody has
      chosen.  Nothing outside the program is assumed.

No source is quoted or relied on.  No float run is used.  This file adds no
`sorry`; every case is decided by chemlean's own arithmetic search.
"""

from chemlean import *

c, e = unknown("c"), unknown("e")
m, n = unknown("m"), unknown("n")


@theorem
def the_invariant_survives_every_step():
    """From (m, n) = (e, 0), each step (m - c, n + 1) keeps m <= e - c*n.

    The start is e <= e.  A step subtracts c from m and adds 1 to n, so the
    right side e - c*n falls by c as well; the bound is unchanged.  Requires
    only c > 0, the hypothesis of the micro-implication.
    """
    with given(c > 0):
        return repeats(
            [(m, m - c), (n, n + 1)],
            start=[(m, e), (n, 0)],
            keeps=[m <= e - c * n],
        )
