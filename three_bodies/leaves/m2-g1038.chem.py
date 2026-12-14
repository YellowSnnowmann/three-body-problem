"""Micro-obligation g1038 for consumer H61-04 (note 185 section 2, "One exponentially
accurate coordinate", under parent H6, note 185 section 1).

Exact hypotheses: u >= 0; db >= 0; c1 >= 0; c2 >= 0; rho > 0;
u <= c1*p^6*x^3; db <= c2*p^9*x^4; p^9*x^4 <= X*p^6*x^3.
Exact conclusion: u + rho*db <= (c1 + rho*c2*X)*p^6*x^3.
Single step: add u <= c1*p^6*x^3 to rho*db <= rho*c2*p^9*x^4 and apply H61-03 under rho > 0.

What this program checks, exactly, under those assumptions: the single scalar addition of the
two size bounds after the second is multiplied by the positive weight rho and the order
p^9*x^4 <= X*p^6*x^3 is absorbed with the nonnegative factor rho*c2.  It is the combined size
of the error in D, H61-04 of the micro-ledger m1-extract-h61.md.  The arithmetic is chemlean's
exact real polynomial order rule, not a float.  Every quantity is a real unknown.

What this program does NOT claim:
  * It does not prove the analytic estimates that give u <= c1*p^6*x^3 and
    db <= c2*p^9*x^4 in the first place; those sizes are the dropped joins of the child.
  * It does not prove H61-03's own derivation from p <= 1 and x <= X; the order
    p^9*x^4 <= X*p^6*x^3 is an explicit hypothesis here, exactly as the micro-implication
    states it, and is used only as such.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no composition with another leaf, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly the eight listed above; nothing else is assumed.
"""

from chemlean import *


@theorem
def g1038():
    """Under u >= 0, db >= 0, c1 >= 0, c2 >= 0, rho > 0,
    u <= c1*p^6*x^3, db <= c2*p^9*x^4, p^9*x^4 <= X*p^6*x^3:
    u + rho*db <= (c1 + rho*c2*X)*p^6*x^3.

    Multiply db <= c2*p^9*x^4 by rho > 0, multiply p^9*x^4 <= X*p^6*x^3 by rho*c2 >= 0,
    chain the two to rho*db <= rho*c2*X*p^6*x^3, and add u <= c1*p^6*x^3.
    """
    u, db, c1, c2, rho, p, x, X = (
        unknown(name) for name in ("u", "db", "c1", "c2", "rho", "p", "x", "X")
    )
    with given(
        u >= 0,
        db >= 0,
        c1 >= 0,
        c2 >= 0,
        rho > 0,
        u <= c1 * p**6 * x**3,
        db <= c2 * p**9 * x**4,
        p**9 * x**4 <= X * p**6 * x**3,
    ):
        return show(
            u + rho * db <= (c1 + rho * c2 * X) * p**6 * x**3,
            using=[
                c1 * p**6 * x**3 - u,
                c2 * p**9 * x**4 - db,
                X * p**6 * x**3 - p**9 * x**4,
            ],
        )
