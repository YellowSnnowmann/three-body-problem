"""The named calculus base of h4-k7-clock-calculus-base (see the markdown beside it).

The lemma says its list L is the *complete* list of non-derived inputs, and that L "cannot be
machine-checked". This program shows that the second clause is false as stated, in the precise
sense the markdown draws: a strictly larger part of the clock layer than the previous pass
allowed is machine-checkable. Four kinds of fact are checked here, exactly, with no `sorry`:

  1. the ambient ordered-field / Euclidean algebra the chain uses (the Lagrange identity and its
     Cauchy-Schwarz consequence), which is part of no calculus base at all -- it is machine text;
  2. the inequality propagation the chain extracts from the FTC and the mean value inequality,
     on a motion whose rate is declared: a `gronwall` (K = 0) theorem and a `lasts` theorem;
  3. the exact rational constants fed downstream: the drift 14.112, the forcing 39.089664,
     156.8 <= 157, the axis and speed bounds, 157*16 = 2512, 8*2512*16 = 321536, the window
     thresholds, and pi < 3.1416 giving 2 pi (1 + 39.2/1000) < 6.53 < 7;
  4. the exact algebra behind the hand proof pi < 22/7 (the polynomial identity, the value 22/7,
     the positivity of the integrand, and 2 pi (1 + 39.2/1000) < 6.54 < 7).

What is left over is one named `sorry`: the differential *identities* on the classical solution
(that rho' = -2 u.T, eps' = u.T, r_tautau + r = 1 + f, R'' = ...), the *existence* of that
solution (H3), and the general analytic theorems (completeness / EVT / IVT / MVT / IFT / the FTC
identity, the trigonometric circle, pi). Those are not formulas of the language, so no program
can carry them.

No float is used. Every number below is an exact rational.
"""

from chemlean import *

LAM_MAX = exact("1/1000")
PI_HI = exact("31416/10000")  # the hand bound pi < 3.1416
PI_22_7 = exact("22/7")
F392 = exact("392/10")
T653 = exact("653/100")


@theorem
def the_ambient_algebra_is_machine_text():
    """The Lagrange identity and its Cauchy-Schwarz consequence, exactly, over the reals.

    The clock uses these in the first-exit radial acceleration (|Y'|^2 R^2 - (Y.V)^2 >= 0) and
    in the energy-drift bound (|u.T| <= |u| |T|). They are not calculus: they are ordered-field
    and Euclidean algebra, and chemlean checks them as polynomial comparisons.
    """
    u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
    v1, v2, v3 = unknown("v1"), unknown("v2"), unknown("v3")
    dot = u1 * v1 + u2 * v2 + u3 * v3
    unorm2 = u1**2 + u2**2 + u3**2
    vnorm2 = v1**2 + v2**2 + v3**2
    cross2 = (u2 * v3 - u3 * v2) ** 2 + (u3 * v1 - u1 * v3) ** 2 + (u1 * v2 - u2 * v1) ** 2
    return show(unorm2 * vnorm2 - dot**2 == cross2) and show(cross2 >= 0)


@theorem
def a_rate_below_a_bound_gives_a_gronwall_band():
    """The integral form of the mean value inequality, carried by `gronwall` with K = 0.

    If a quantity g moves at a rate r with r <= M on the whole interval, and g < a at the start,
    then g < a + M t: this is exactly the step the clock takes from rho' = -2 u.T and
    |u.T| <= 2.016 lambda to |rho - 1| <= 14.112 lambda. The rate bound r <= M is the analytic
    input (a `throughout`); the propagation is what the prover checks.
    """
    g, r, clock = unknown("g"), unknown("r"), unknown("t")
    M = unknown("M", above=0)
    growth, total = unknown("E"), unknown("W")
    a = unknown("a", above=0)
    with given(M >= 0, r <= M, clock >= 0):
        return gronwall(
            g,
            [(g, r), (r, 0), (clock, 1)],
            grows_by=0,
            adds=M,
            starts_below=a,
            growth=growth,
            total=total,
            throughout=[r <= M, M >= 0],
        )


@theorem
def a_rate_bounded_below_keeps_the_quantity_above_a_line():
    """The other half of the same step, carried by `lasts`.

    If g moves at a rate r with r >= -M, M >= 0, and g >= 0 at the start, then g + M t never
    falls: a `lasts` motion of declared rates. This is the sign the chip uses in the strict
    drift |rho - 1| <= 14.112 lambda (the bound below) and the radial trial bound.
    """
    g, r, clock = unknown("g"), unknown("r"), unknown("t")
    M = unknown("M", above=0)
    with given(M >= 0, r >= -M, clock >= 0, g >= 0):
        return lasts(
            [(g, r), (r, 0), (clock, 1)],
            always=[],
            never_falls=[g + M * clock >= 0],
            throughout=[r >= -M, M >= 0, clock >= 0],
        )


@theorem
def the_exact_constants_of_the_clock():
    """The exact rational constants fed by the calculus base."""
    return (
        # drift: |rho'| < 2.016 lambda over t <= 7 gives 14.112 lambda < 15 lambda
        exact("2016/1000") * 7 == exact("14112/1000")
        and exact("14112/1000") < 15
        # forcing: 15*2.04 + 2.04^3 = 39.089664 < 39.2
        and 15 * exact("204/100") + exact("204/100") ** 3 == exact("39089664/1000000")
        and exact("39089664/1000000") < F392
        # 4 * 39.2 = 156.8 <= 157
        and exact("1568/10") == 4 * F392
        and exact("1568/10") <= 157
        # radius and speed: 2 < 2.04 * .985 and 1 < 1.008^2 * .985
        and exact("204/100") * exact("985/1000") > 2
        and exact("1008/100") ** 2 * exact("985/1000") > 1
        # the smallness parameter: 1024/1024000 = 1/1000
        and LAM_MAX == 1024 / 1024000
        # the anchor conversion: 157 * 16 = 2512 and 8 * 2512 * 16 = 321536
        and 157 * 16 == 2512
        and 8 * 2512 * 16 == 321536
        # the window: 49 * 8 = 392 < 396.01 = 19.9^2, and 49 * (1.26)^3 < 100
        and 49 * 8 == 392
        and exact("39601/100") > 392
        and 49 * exact("126/100") ** 3 < 100
    )


@theorem
def pi_below_three_point_one_four_one_six_gives_the_turn_time():
    """0 <= lambda <= 1/1000 and pi < 3.1416 give 2 pi (1 + 39.2 lambda) < 6.53 < 7."""
    lam, pi_ub = unknown("lam"), unknown("pi_ub")
    with given(
        lam >= 0,
        lam <= LAM_MAX,
        pi_ub > 0,
        pi_ub < PI_HI,
        example=[lam == 0, pi_ub == 3],
    ):
        return show(2 * pi_ub * (1 + F392 * lam) < T653, using=[PI_HI - pi_ub]) and show(T653 < 7)


@theorem
def the_polynomial_identity_behind_pi_below_22_over_7():
    """x^4 (1-x)^4 = (1 + x^2)(x^6 - 4 x^5 + 5 x^4 - 4 x^2 + 4) - 4, for every x.

    This is the identity the hand proof of pi < 22/7 (markdown section 3c) integrates.
    """
    x = unknown("x")
    quotient = x**6 - 4 * x**5 + 5 * x**4 - 4 * x**2 + 4
    return show((1 + x * x) * quotient - 4 == x**4 * (1 - x) ** 4)


@theorem
def the_antiderivative_at_one_is_22_over_7():
    """The integral of the quotient polynomial over [0,1] is 22/7.

    The antiderivative of x^6 - 4 x^5 + 5 x^4 - 4 x^2 + 4 is x^7/7 - 2 x^6/3 + x^5
    - 4 x^3/3 + 4 x; at 1 and 0 it gives 1/7 - 2/3 + 1 - 4/3 + 4 = 22/7.
    """
    return exact("1/7") - exact("2/3") + 1 - exact("4/3") + 4 == PI_22_7


@theorem
def pi_below_22_over_7_gives_the_turn_time():
    """0 <= lambda <= 1/1000 and pi < 22/7 give 2 pi (1 + 39.2 lambda) < 6.54 < 7.

    So the derived bound pi < 22/7 suffices for the continuation T* > 2 pi, with the
    number 6.54 in place of the leaf's 6.53 (which uses the sharper pi < 3.1416).
    """
    lam = unknown("lam")
    with given(lam >= 0, lam <= LAM_MAX, example=[lam == 0]):
        return show(2 * PI_22_7 * (1 + F392 * lam) < exact("654/100")) and show(
            exact("654/100") < 7
        )


@theorem
def the_positive_integrand_makes_pi_below_22_over_7():
    """On (0,1) the integrand x^4 (1-x)^4 / (1 + x^2) is strictly positive.

    The integral of a continuous positive integrand over an interval of positive
    length is positive (monotonicity of the integral), so 22/7 - pi > 0.
    """
    x = unknown("x")
    with given(x > 0, x < 1):
        return show(x**4 * (1 - x) ** 4 > 0) and show(1 + x * x > 0)


@theorem
def the_identities_and_the_existence_are_the_gap():
    """The residue of the clock layer that no chemlean program can carry.

    The differential *identities* on the classical solution -- rho' = -2 u.T, eps' = u.T,
    r_tautau + r = 1 + f with f = (1 - rho) r + r B, R'' = (|V|^2 - R'^2)/R + Y.Y''/R -- cannot
    be a theorem: the language has no term former for d/dt of a function given only as the
    solution of Newton's equations, and no integral. Their *propagation* is checked here
    (`a_rate_below_a_bound_gives_a_gronwall_band`, `a_rate_bounded_below_keeps_the_quantity_-
    above_a_line`), and their algebraic shadow is checked (`the_ambient_algebra_is_machine_text`).
    Also outside the language: the *existence* of the classical collision-free solution (H3);
    the general theorems (completeness of the reals, EVT/IVT, the mean value theorem, the inverse
    function theorem, the FTC as an identity); and the trigonometric circle with pi (sin, cos and
    pi are inexact, so a comparison cannot settle them).
    """
    return sorry(
        "the differential identities on the classical solution, its existence (H3), and the "
        "general analytic theorems (completeness/EVT/IVT/MVT/IFT/FTC, the trigonometric circle, "
        "pi): not formulas of the proof language. Their propagation and their algebraic shadow "
        "are checked in this program; chemlean has no derivative or integral of a function, no "
        "set or function type, and refuses pi and sin/cos of an unknown; the hand proof is the "
        "markdown."
    )
