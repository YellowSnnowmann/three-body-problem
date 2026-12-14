"""Micro-obligation g0845 for consumer S2C-10 (`m1-extract-s2-switch-certificate-carry.md`).

Canonical micro-obligation g0845, serving child S2 "s2-switch-certificate-carry" (under parent
S2) through ledger row S2C-10 of three_bodies/leaves/m1-extract-s2-switch-certificate-carry.md.
Exact hypothesis: E == Ep + T - U.  Exact conclusion: Ep - E == U - T.  Single step: move Ep and
E across the identity.

Row S2C-10 of m1-extract-s2-switch-certificate-carry.md is "margin identity": with the Jacobi
split E = Ep + T - U (pair energy Ep, far-body kinetic T, far-body pull U), the margin
Ep - E is exactly U - T.  The row is pure linear algebra checked by `show`, exactly the same
`show` that appears inside `the_margin_is_the_far_pull_minus_the_far_motion` in
three_bodies/leaves/s2-switch-certificate-carry.chem.py (`with given(E == Ep + T - U): return
show(Ep - E == U - T)`) and in b4-s2-tail-small-finites.chem.py.  This file checks only that
arithmetic.  It does not prove that E has the Jacobi split, that Ep, T, U are the named energies,
or any dynamical fact of child S2; those are the child's reading and are not assumed here.

What this program checks, exactly, under the stated assumption:
  * `g0845`: E == Ep + T - U implies Ep - E == U - T.
  * `g0845_by_the_named_step`: the same implication, proving in addition the rearranged form
    E + U == Ep + T that the named step (add U to both sides, move Ep across) produces, before
    the conclusion Ep - E == U - T.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown; the claim is linear algebra between reals, so no unit enters and no positivity is
needed.  What this program does NOT claim:
  * It does not prove the Jacobi split E = Ep + T - U, nor that Ep, T, U are pair energy, far
    kinetic energy and far pull, nor any conclusion about child S2.  It proves only the
    algebra of row S2C-10.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedent is exactly
E == Ep + T - U; --evidence lists that one equation and no others.
"""

from chemlean import *


@theorem
def g0845():
    """Under E == Ep + T - U: Ep - E == U - T.

    Move Ep and E across the identity: subtract E and add U to both sides of E = Ep + T - U to
    get E + U = Ep + T, then subtract E and T to get Ep - E = U - T.  Both moves are exact
    linear steps, so this is the exact conclusion of row S2C-10.  Same `show` as
    `the_margin_is_the_far_pull_minus_the_far_motion` in s2-switch-certificate-carry.chem.py.
    """
    Ep = unknown("Ep")
    T = unknown("T")
    U = unknown("U")
    E = unknown("E")
    with given(E == Ep + T - U):  # noqa: SIM300 (exact ledger orientation)
        return show(Ep - E == U - T)


@theorem
def g0845_by_the_named_step():
    """The same implication, through the rearranged form the named step produces.

    First show E + U == Ep + T (add U to both sides), then the conclusion Ep - E == U - T
    (subtract E and T).  The conclusion is the same as in `g0845`; the extra shown form exposes
    the step the ledger names.  The antecedent is the same single equation.
    """
    Ep = unknown("Ep")
    T = unknown("T")
    U = unknown("U")
    E = unknown("E")
    with given(E == Ep + T - U):  # noqa: SIM300 (exact ledger orientation)
        return show(Ep + T == E + U) and show(Ep - E == U - T)
