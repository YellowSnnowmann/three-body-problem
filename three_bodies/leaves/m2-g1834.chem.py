"""Micro-obligation g1834, serving consumer H72-05 under child H72.

Canonical micro-obligation g1834.  Exact hypotheses: R > 0, c > 0, S > 0,
R >= c*S, l = 5.  Exact conclusion: R^(-(l+1)/2) <= (1/c) * x^2 * R^(-2).
Single step: apply H72-02, then H72-03 and H72-04, multiplied by R^(-2) > 0.

At l = 5 the left exponent is -(5 + 1)/2 = -3, so the left side is R^(-3)
(H72-02 splits it as R^(-2) * R^(-1)).  From R >= c*S > 0 the reciprocals
reverse (H72-03), giving R^(-1) <= 1/(c*S).  Multiplying that by the positive
factor R^(-2) keeps the order, and 1/(c*S) = x^2/c (H72-04) because
x = S^(-1/2).  Chaining:

    R^(-3) = R^(-2) * R^(-1) <= R^(-2) * 1/(c*S) = (1/c) * x^2 * R^(-2).

The language has no rational power of an unknown (`Unknown.__pow__` accepts only
a whole number), so the symbol x of the micro-obligation, which H72-01 and
H72-04 bind by x = S^(-1/2), is written in the one exact way the language
offers: `x = 1 / sqrt(S)` with chemlean's square root.  For S > 0 that is the
same number as S^(-1/2).  The definition is a symbol binding, not an added
hypothesis: every `given` below is one of the five stated antecedents.

What this program checks, exactly, under the stated assumptions:
  * `the_exponent_for_l_equal_five_is_minus_three`: the exact arithmetic
    (5 + 1)/2 = 3, -(5 + 1)/2 = -3, and -2 + (-1) = -3, with no assumption.
  * `the_power_splits_into_R_minus_two_times_R_minus_one`: under R > 0,
    R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1) at l = 5 (H72-02).
  * `the_reciprocal_bound`: under R > 0, c > 0, S > 0, R >= c*S,
    R^(-1) <= 1/(c*S) (H72-03).
  * `one_over_c_S_is_x_squared_over_c`: under c > 0, S > 0, with
    x = 1/sqrt(S), 1/(c*S) = x^2/c (H72-04).
  * `g1834`: under exactly the five antecedents,
    R^(-(l+1)/2) <= (1/c) * x^2 * R^(-2) at l = 5, with x = S^(-1/2).
  * `an_exact_instance_satisfies_the_conclusion`: one exact rational instance.

What this program does NOT claim:
  * It proves only this scalar order arithmetic.  It makes no claim about the
    flow, a normal form, a remainder bound, or any dynamical fact of node H72,
    and it closes neither child H72 nor consumer H72-05.
  * No `sorry`, no hand join, no cited source, no A06, no A15, no wave-integral
    composition, no composition dependency between theorems, and no float.
    The explicit antecedents are exactly R > 0, c > 0, S > 0, R >= c*S, l = 5,
    and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation and the
binding x = S^(-1/2) that H72-01 and H72-04 give the symbol x.  The exponent
algebra and the order arithmetic hold for every real R > 0 and c*S > 0.
"""

from chemlean import *

# The three real unknowns of the micro-obligation.  The symbol x is bound to
# S^(-1/2) = 1/sqrt(S) inside each theorem that mentions it, as a definition of
# x and not as an added antecedent.
R = unknown("R")
c = unknown("c")
S = unknown("S")


@theorem
def the_exponent_for_l_equal_five_is_minus_three():
    """l = 5 gives (l+1)/2 = 3 and -(l+1)/2 = -3; the exponent step is -2 + (-1) = -3.

    Exact rational arithmetic only, no assumption.  It records that the whole-number
    exponent -(5 + 1) // 2 used below is the exact value of -(l+1)/2 at l = 5, and it
    pins the exponent addition R^(-2) * R^(-1) = R^(-3) of the single step.
    """
    return show((5 + 1) / 2 == 3) and show(-(5 + 1) / 2 == -3) and show(-2 + (-1) == -3)


@theorem
def the_power_splits_into_R_minus_two_times_R_minus_one():
    """R > 0, l = 5  ==>  R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1).   (H72-02)

    At l = 5 the exponent -(l+1)/2 is -(5 + 1)/2 = -3, so the first two expressions
    are the same power of R.  The second equality multiplies two negative powers of
    the nonzero base R and adds the exponents, -2 + (-1) = -3.  R > 0 supplies
    R != 0, which is exactly what makes the negative powers legal.
    """
    with given(R > 0):
        return show(R ** (-(5 + 1) // 2) == R**-3) and show(R**-3 == R**-2 * R**-1)


@theorem
def the_reciprocal_bound():
    """R > 0, c > 0, S > 0, R >= c*S  ==>  R^(-1) <= 1/(c*S).   (H72-03)

    c*S > 0, so R >= c*S > 0 and taking positive reciprocals reverses the order:
    1/R <= 1/(c*S).  This is the only order step; it needs no other hypothesis.
    """
    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300 (the stated direction)
        return show(R**-1 <= 1 / (c * S))  # noqa: SIM300 (the stated direction)


@theorem
def one_over_c_S_is_x_squared_over_c():
    """c > 0, S > 0, x = S^(-1/2)  ==>  1/(c*S) = x^2/c.   (H72-04)

    `x = 1 / sqrt(S)` is the language's exact form of x = S^(-1/2).  Squaring gives
    x^2 = 1/S, so 1/(c*S) = (1/S)/c = x^2/c.  Both statements are the same number.
    """
    with given(c > 0, S > 0):
        x = 1 / sqrt(S)
        return show(1 / (c * S) == x**2 / c)


@theorem
def g1834():
    """R > 0, c > 0, S > 0, R >= c*S, l = 5
         ==>  R^(-(l+1)/2) <= (1/c) * x^2 * R^(-2),  where x = S^(-1/2).

    The obligation.  At l = 5, R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1) (H72-02).
    From R >= c*S > 0, R^(-1) <= 1/(c*S) (H72-03).  Multiplying by the positive
    factor R^(-2) > 0 keeps the order, so R^(-3) <= R^(-2) * 1/(c*S).  Since
    x = S^(-1/2) gives 1/(c*S) = x^2/c (H72-04), the right side is
    (1/c) * x^2 * R^(-2).  The antecedents are exactly the five stated; x is the
    symbol bound by x = S^(-1/2), written here as 1/sqrt(S).
    """
    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300 (the stated direction)
        x = 1 / sqrt(S)
        return show(R ** (-(5 + 1) // 2) <= (1 / c) * x**2 * R**-2)  # noqa: SIM300


@theorem
def the_steps_of_the_single_chain_are_each_true():
    """Under the antecedents, each link of the single-step chain holds separately.

    With x = 1/sqrt(S) and p = R^(-2) > 0:

        R^(-3) = p * R^(-1)                       (H72-02)
        R^(-1) <= 1/(c*S)                         (H72-03)
        p * R^(-1) <= p * (1/(c*S))               (multiply by p > 0)
        p * (1/(c*S)) = (1/c) * x^2 * p           (H72-04)
        R^(-3) <= (1/c) * x^2 * p                 (the chain)

    This theorem spells the single step out in the words of the obligation; it
    calls no other theorem, so there is no composition dependency.
    """
    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300 (the stated direction)
        x = 1 / sqrt(S)
        p = R**-2
        return (
            show(R**-3 == p * R**-1)  # noqa: SIM300 (the stated direction)
            and show(R**-1 <= 1 / (c * S))  # noqa: SIM300 (the stated direction)
            and show(p * R**-1 <= p * (1 / (c * S)))
            and show(p * (1 / (c * S)) == (1 / c) * x**2 * p)
            and show(R**-3 <= (1 / c) * x**2 * p)  # noqa: SIM300 (the stated direction)
        )


@theorem
def an_exact_instance_satisfies_the_conclusion():
    """R = 2, c = 1, S = 1: R >= c*S, and 2^-3 = 1/8 <= (1/1) * 1^2 * 2^-2 = 1/4.

    One exact rational instance meeting the antecedents and the conclusion, so the
    hypotheses are satisfiable together and the claim is non-vacuous.
    """
    return (
        show(2**-3 <= (1 / 1) * 1**2 * 2**-2)
        and show((1 / 1) * 1**2 * 2**-2 == 1 / 4)
        and show(2**-3 == 1 / 8)
    )


@main
def show_it():
    print("g1834 checked")
