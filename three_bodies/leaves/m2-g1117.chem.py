"""Micro-obligation g1117: the launch-margin factorisation J = kappa (q-d)(Q-d)/a.

Consumer B4A2-07 of child `b4-m1-margin-a2-margin-iff-bounded-diameter` (parent M1, LEAF_B.md).
Ledger: undefined; the claim is quoted from the task and from row B4A2-07 of
m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md.

Exact hypotheses: q = a(1-e); Q = a(1+e).
Exact conclusion: kappa a(1-e^2) - 2 kappa d + kappa d^2/a = kappa (q-d)(Q-d)/a.
Single step: expand (q-d)(Q-d), substitute q, Q, and collect over a.

The product expands as q Q - (q + Q) d + d^2.  Substituting q = a(1-e) and Q = a(1+e)
gives q + Q = 2a and q Q = a^2 (1 - e^2), so the product is a^2 (1 - e^2) - 2 a d + d^2.
Multiplying by kappa/a gives kappa a (1 - e^2) - 2 kappa d + kappa d^2/a, the left side.
This is exact rational algebra on the five reals a, e, d, kappa, q, Q.

The written conclusion divides by a, so a must be nonzero for the expression to be defined;
`a` is declared `above=0` (the Kepler semi-major axis is positive).  This is a domain
condition on the written fraction, not a mathematical hypothesis of the implication: the
cleared identity `the_factorisation_cleared` below holds for every real a, including a = 0,
and a throwaway probe (outside this file) showed that a != 0 alone, negative a included,
suffices for the exact quotient form.  The explicit antecedents of every theorem are exactly
the two equations q = a(1-e) and Q = a(1+e); no conclusion is among them.

Joins made by reading (no program checks them): none.  No source is used, no float is used,
there is no definite integral (A06), no trigonometry (A15), no wave-integral composition, and
no `sorry`.  Every case is covered: the identities are universal over their stated unknowns,
and the only excluded point of the quotient form, a = 0, is a point where that form is
undefined.
"""

from chemlean import *

a = unknown("a", above=0)
e = unknown("e")
d = unknown("d")
kappa = unknown("kappa")
q = unknown("q")
Q = unknown("Q")


@theorem
def the_product_expands_and_collects():
    """(q - d)(Q - d) = q Q - (q + Q) d + d^2, for all reals q, Q, d.

    This is the first half of the single step: expand the product and collect the
    terms in d.  It holds with no hypothesis, so it covers every sign of q, Q, d.
    """
    return show((q - d) * (Q - d) == q * Q - (q + Q) * d + d**2)


@theorem
def the_endpoint_sums_and_product():
    """q = a(1-e), Q = a(1+e): q + Q = 2a and q Q = a^2 (1 - e^2).

    The second half of the single step: substitute the two definitions.  Adding them
    gives q + Q = 2a; multiplying them and using the difference of squares gives
    q Q = a^2 (1 - e^2).  No sign of e is assumed, so every e is covered.
    """
    with given(q == a * (1 - e), Q == a * (1 + e)):  # noqa: SIM300
        return show(q + Q == 2 * a) and show(q * Q == a**2 * (1 - e**2))


@theorem
def the_factorisation_cleared():
    """q = a(1-e), Q = a(1+e):
    kappa a^2 (1-e^2) - 2 kappa a d + kappa d^2 = kappa (q-d)(Q-d).

    The conclusion of `g1117` multiplied through by a.  It contains no division, so it
    holds for every real a, including a = 0; it is the exact "expand and collect over a"
    content before the quotient is taken.
    """
    with given(q == a * (1 - e), Q == a * (1 + e)):  # noqa: SIM300
        return show(
            kappa * a**2 * (1 - e**2) - 2 * kappa * a * d + kappa * d**2
            == kappa * (q - d) * (Q - d)
        )


@theorem
def g1117_launch_margin_factorisation():
    """The micro-obligation g1117, exactly.

    For all reals a, e, d, kappa, q, Q with a > 0, q = a(1-e), Q = a(1+e):

        kappa a (1 - e^2) - 2 kappa d + kappa d^2/a = kappa (q - d)(Q - d) / a.

    Expand (q-d)(Q-d) to q Q - (q+Q) d + d^2, substitute q = a(1-e), Q = a(1+e) to get
    a^2 (1 - e^2) - 2 a d + d^2, and divide by a > 0.  The antecedents are exactly the
    two equations for q and Q; the conclusion is not among them.  No case is split off
    or dropped, because the claim is an identity in the five reals under those two
    equations and the nonzero denominator.
    """
    with given(q == a * (1 - e), Q == a * (1 + e)):  # noqa: SIM300
        return show(
            kappa * a * (1 - e**2) - 2 * kappa * d + kappa * d**2 / a
            == kappa * (q - d) * (Q - d) / a
        )
