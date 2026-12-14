"""Finite exact checks for the shared join h6-shared-join-22-h-exponential-remainder-absorbed.

The join is the exponential-remainder absorption, proved in the .md beside this file:

  Let b0 > 0, p_F = b0/2, and C_f >= 0 with |F| <= C_f exp(-b0/p^3) xi^3 for every state
  with 0 < p <= p_F and xi >= 0.  Then for every such state
    (1) exp(-b0/p^3) <= p^6,
    (2) exp(-b0/p^3)/p^2 <= p^4,
    (3) |F|/p^2 <= C_f p^4 xi^3.

This program checks only finite exact algebra:
  * the threshold algebra: from b0 > 0 and 0 < p <= b0/2, the cubic clears, 6 p^3 <= b0^3,
    which after multiplying by p^6/b0^3 gives 6 p^9 <= p^6 b0^3, and the three-quarter form
    6 p^9 <= (3/4) p^6 b0^3;
  * the absorption algebra: if a nonnegative factor E obeys E <= p^6, then for C >= 0,
    p > 0 and xi >= 0, C E xi^3 / p^2 <= C p^4 xi^3;
  * a concrete exact instance, b0 = 1, p = 1/2, xi = 3, C = 7.

What is NOT checked here: B1, the power-series lower bound e^u >= u^3/6 for u >= 0, and hence
the passage from B1 to exp(-b0/p^3) <= 6 p^9/b0^3.  Chemlean has no proof rule for exp of an
unknown, so that step is the hand proof of the .md (section A.1-A.2).  The concrete exp
comparison below uses exp on an exact number and is evidence only, never the proof.

Joins by reading: none.  The hypothesis |F| <= C_f exp(-b0/p^3) xi^3 is note 185 (1), the
input every consumer already carries; this file does not read another leaf or note.

Floats are not used.  There is no named sorry.
"""

from chemlean import *


@theorem
def the_threshold_clears_the_cubic_power():
    """From b0 > 0 and 0 < p <= b0/2: p^3 <= b0^3/8, so 6 p^3 <= (3/4) b0^3 <= b0^3.  This is
    the algebra of the threshold in section A.2: it makes 6 p^9/b0^3 <= p^6."""
    b0, p = unknown("b0"), unknown("p")
    with given(b0 > 0, p > 0, p <= b0 / 2, example=[b0 == 1, p == exact("1/2")]):
        return show(6 * p**3 <= b0**3)


@theorem
def the_threshold_gives_the_p_nine_bound():
    """Multiplying 6 p^3 <= b0^3 by the positive p^6/b0^3 gives 6 p^9 <= p^6 b0^3, i.e.
    exp(-b0/p^3) <= 6 p^9/b0^3 <= p^6 once B1 supplies the first inequality."""
    b0, p = unknown("b0"), unknown("p")
    with given(b0 > 0, p > 0, p <= b0 / 2, example=[b0 == 1, p == exact("1/2")]):
        return show(6 * p**9 <= p**6 * b0**3)


@theorem
def the_three_quarter_form():
    """The sharper cleared form 6 p^9 <= (3/4) p^6 b0^3, from 6 p^3 <= (3/4) b0^3.  Since B1 is
    strict, the true exponential factor is strictly below (3/4) p^6 at the endpoint p = b0/2."""
    b0, p = unknown("b0"), unknown("p")
    with given(b0 > 0, p > 0, p <= b0 / 2, example=[b0 == 1, p == exact("1/2")]):
        return show(6 * p**9 <= (3 / 4) * p**6 * b0**3)


@theorem
def the_absorption_under_the_exponential_threshold():
    """Let E >= 0 be the exponential factor, with E <= p^6.  Then E/p^2 <= p^4, and multiplying
    by C xi^3 >= 0 gives C E xi^3 / p^2 <= C p^4 xi^3.  This is SJE(2) and SJE(3), with E
    standing for exp(-b0/p^3) because chemlean cannot name exp of an unknown."""
    E, C, p, xi = (unknown(n) for n in ("E", "C", "p", "xi"))
    with given(
        E >= 0,
        p**6 >= E,
        C >= 0,
        p > 0,
        xi >= 0,
        example=[E == 0, C == 1, p == exact("1/2"), xi == 1],
    ):
        return show(C * E * xi**3 / p**2 <= C * p**4 * xi**3)


@theorem
def the_concrete_exponential_bound_is_below_p_six():
    """The exact instance b0 = 1, p = 1/2: exp(-b0/p^3) = exp(-8) <= (1/2)^6 = p^6.  Evidence
    only; the general proof is the hand step B1 plus the threshold algebra above."""
    b0, p = exact(1), exact("1/2")
    return show(exp(-b0 / p**3) <= p**6)


@theorem
def the_concrete_absorption_holds():
    """The exact instance b0 = 1, p = 1/2, xi = 3, C = 7: C exp(-b0/p^3) xi^3 / p^2 <= C p^4 xi^3.
    Evidence only, not the proof."""
    b0, p, C, xi = exact(1), exact("1/2"), exact(7), exact(3)
    return show(C * exp(-b0 / p**3) * xi**3 / p**2 <= C * p**4 * xi**3)
