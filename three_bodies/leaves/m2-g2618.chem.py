"""Micro-obligation g2618 for consumer H21R-06 (child `h21-return-map-differentiated`).

Exact hypotheses: eta > 0, eta < 2, eta^2 + 2 t eta = 1 - q, -eps <= t <= eps,
0 <= q <= eps, eps > 0.
Exact conclusion: eta^2 <= 1 + 5 eps.

Single step: eta^2 = 1 - q - 2 t eta <= 1 + 2 eps eta < 1 + 4 eps <= 1 + 5 eps.

The three links of the chain, each shown from the hypotheses alone:

  * `eta^2 <= 1 + 2 eps eta`: the equality rewrites `eta^2` as `1 - q - 2 t eta`.
    Since `q >= 0` we have `-q <= 0`; since `t >= -eps` and `eta > 0` we have
    `-2 t eta <= 2 eps eta` (the product `2 eta (t + eps)` is nonnegative).
    Adding `1` to both gives the link.
  * `2 eps eta < 4 eps`: from `eta < 2`, multiply by `2 eps > 0`.
  * `4 eps <= 1 + 5 eps` written as `4 eps <= 5 eps`: from `eps > 0`.

Joins made by reading (no program checks them): none.  The claim is scalar algebra of the
four real unknowns eta, t, q, eps.  No case is dropped: the hypotheses force eta > 0 and
eps > 0, and the sign facts used are exactly q >= 0 and t + eps >= 0.  No `sorry`, no hand
join, no cited source, no A06 (definite integral), no A15 (trigonometry), no composition
with another leaf, and no float.  The explicit antecedents are exactly those of the
micro-implication; no `given` carries any part of the conclusion.
"""

from chemlean import *


@theorem
def g2618_eta_squared_bounded_by_one_plus_five_eps():
    """With the six hypotheses of g2618: eta^2 <= 1 + 5 eps.

    Rewrite eta^2 with the given equality.  The two negative terms are bounded by the
    two sign facts q >= 0 and t >= -eps, which gives eta^2 <= 1 + 2 eps eta.  Then
    eta < 2 with eps > 0 gives 2 eps eta < 4 eps, and eps > 0 gives 4 eps <= 5 eps.
    Chaining the three closes the claim.
    """
    eta, t, q, eps = unknown("eta"), unknown("t"), unknown("q"), unknown("eps")
    with given(
        eta > 0,
        eta < 2,
        eta**2 + 2 * t * eta == 1 - q,
        t >= -eps,
        t <= eps,
        q >= 0,
        q <= eps,
        eps > 0,
    ):
        return (
            show(eta**2 <= 1 + 2 * eps * eta)
            and show(2 * eps * eta < 4 * eps)
            and show(4 * eps <= 5 * eps)
            and show(
                eta**2 <= 1 + 5 * eps,
                using=[
                    eta**2 <= 1 + 2 * eps * eta,
                    2 * eps * eta < 4 * eps,
                    4 * eps <= 5 * eps,
                ],
            )
        )
