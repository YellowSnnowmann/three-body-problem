"""Micro-obligation g0384 for consumer SH-03 (child S1, LEAF_B row S1).

Exact hypotheses: kappa > 0, a > 0, e >= 0, e < 1, d > 0; A = a*(1-e) - d; A >= 0;
J = kappa*a*(1-e^2) - kappa*d*(2 - d/a).
Exact conclusion: 2*kappa*A - J = kappa*A*(A+2*d)/a >= 0, hence A >= J/(2*kappa).
Single step: substitute A; expand A*(A+2d); SH-01 would give J from the same factorisation; the
right side is >= 0 because A >= 0, d > 0, a > 0, kappa > 0.

Joins made by reading, which no program here checks:

- None. Every claim below is a polynomial identity or a sign consequence checked by chemlean's own
  search from the stated hypotheses. The file is self-contained: it does not call SH-01, A06, A15,
  any composition lemma, or any other leaf, and it reads no outside source. Nothing rests on a
  source.
- The task's one-line sketch wrote the expansion as A*(A+2d) = (a-d)^2 - a^2*e^2. That is not the
  expansion of A*(A+2d): (a-d)^2 - a^2*e^2 = J*a/kappa, the SH-01 product, while
  A*(A+2d) = (a*(1-e) - d)*(a*(1-e) + d) = (a*(1-e))^2 - d^2. The file proves the correct
  expansion, and proves the stated conclusion from it. The conclusion itself is true; only the
  intermediate sketch was miswritten.
- The file does not assume its conclusion. A >= 0 is an antecedent of the obligation, and J is the
  defining expression; no inequality relating A and J is given.

No sorry. No hand join. No float. No case is dropped: kappa, a, d, e are unknowns and the claims
hold for every value meeting the hypotheses.
"""

from chemlean import *

# A witness that the hypotheses have a model: a = 2, e = 0, d = 1, kappa = 1 gives A = 1 >= 0 and
# J = 1/2, and then 2*kappa*A - J = 3/2 = kappa*A*(A+2*d)/a and A = 1 >= 1/4 = J/(2*kappa).
MODEL_A = 1
MODEL_J = exact("1/2")


@theorem
def the_model_meets_the_hypotheses():
    """Non-vacuity: kappa=1, a=2, e=0, d=1 meets every hypothesis, with A = 1 and J = 1/2."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    with given(kappa == 1, a == 2, e == 0, d == 1):
        A = a * (1 - e) - d
        J = kappa * a * (1 - e * e) - kappa * d * (2 - d / a)
        return (
            show(kappa > 0)
            and show(a > 0)
            and show(e >= 0)
            and show(e < 1)
            and show(d > 0)
            and show(A >= 0)
            and show(A == MODEL_A)
            and show(J == MODEL_J)
        )


@theorem
def the_product_A_times_A_plus_2d_is_a_difference_of_squares():
    """Substitute A: A*(A+2d) = (a*(1-e) - d)*(a*(1-e) + d) = (a*(1-e))^2 - d^2."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    A = a * (1 - e) - d
    with given(
        kappa > 0, a > 0, e >= 0, e < 1, d > 0, A >= 0, example=[kappa == 1, a == 2, e == 0, d == 1]
    ):
        return show(A + 2 * d == a * (1 - e) + d) and show(
            A * (A + 2 * d) == (a * (1 - e)) ** 2 - d**2
        )


@theorem
def two_kappa_A_minus_J_is_kappa_A_A_plus_2d_over_a():
    """Clearing a > 0: (2*kappa*A - J)*a = kappa*A*(A+2d), which is the identity times a."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    A = a * (1 - e) - d
    with given(
        kappa > 0, a > 0, e >= 0, e < 1, d > 0, A >= 0, example=[kappa == 1, a == 2, e == 0, d == 1]
    ):
        J = kappa * a * (1 - e * e) - kappa * d * (2 - d / a)
        return show((2 * kappa * A - J) * a == kappa * A * (A + 2 * d)) and show(
            2 * kappa * A - J == kappa * A * (A + 2 * d) / a
        )


@theorem
def the_right_side_is_nonnegative():
    """A >= 0 and d > 0 make A + 2d > 0; with a > 0 and kappa > 0, kappa*A*(A+2d)/a >= 0."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    A = a * (1 - e) - d
    with given(
        kappa > 0, a > 0, e >= 0, e < 1, d > 0, A >= 0, example=[kappa == 1, a == 2, e == 0, d == 1]
    ):
        return show(A + 2 * d > 0, using=[d > 0]) and show(kappa * A * (A + 2 * d) / a >= 0)


@theorem
def A_is_at_least_J_over_two_kappa():
    """With 2*kappa*A - J >= 0 and kappa > 0, dividing by 2*kappa > 0 gives A >= J/(2*kappa)."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    A = a * (1 - e) - d
    with given(
        kappa > 0, a > 0, e >= 0, e < 1, d > 0, A >= 0, example=[kappa == 1, a == 2, e == 0, d == 1]
    ):
        J = kappa * a * (1 - e * e) - kappa * d * (2 - d / a)
        identity = (2 * kappa * A - J) * a == kappa * A * (A + 2 * d)
        return show(
            A >= J / (2 * kappa),  # noqa: SIM300
            using=[identity, kappa * A * (A + 2 * d) / a >= 0],
        )


@theorem
def g0384_holds_in_every_case():
    """All the pieces of g0384 together, for every kappa, a, e, d meeting the hypotheses."""
    kappa, a, e, d = unknown("kappa"), unknown("a"), unknown("e"), unknown("d")
    A = a * (1 - e) - d
    with given(
        kappa > 0, a > 0, e >= 0, e < 1, d > 0, A >= 0, example=[kappa == 1, a == 2, e == 0, d == 1]
    ):
        J = kappa * a * (1 - e * e) - kappa * d * (2 - d / a)
        identity = (2 * kappa * A - J) * a == kappa * A * (A + 2 * d)
        return (
            show(A * (A + 2 * d) == (a * (1 - e)) ** 2 - d**2)
            and show(2 * kappa * A - J == kappa * A * (A + 2 * d) / a, using=[identity])
            and show(kappa * A * (A + 2 * d) / a >= 0)
            and show(A >= J / (2 * kappa), using=[identity, kappa * A * (A + 2 * d) / a >= 0])  # noqa: SIM300
        )
