"""Scalar checks for the shared join h6-shared-join-40-h-j-lambda-bounds.

The join is the two-sided bound on the slow-field coefficient of note 183 (5),

    Lambda = (15 - 35 nu + w^2)/32,          25/128 <= Lambda <= 265/512,

hence `0 < Lambda <= 1`.  The consumer
h4-k4-cnew-physical-per-circuit-impossible carries it in S-ROWS (its program, docstring of
`S_ROWS_the_new_variable_has_the_refined_row`) and divides by `Lambda` when it writes the
both-signs region `R_region = {|s| < (J0 - M p)/Lambda}`; it also uses the cap in the
membership condition `rho_A >= (M + Lambda S) p/C0`.

The parameters are the physical mass ratios of note 101 section 1: two positive fractions
alpha, beta with alpha + beta = 1, the products

    nu = alpha beta,        delta = alpha - beta,        w = 5 delta / 4,

so that `delta^2 = 1 - 4 nu` and `w^2 = 25 (1 - 4 nu)/16` (exact algebra below).  The program
checks, in exact rational arithmetic:

  * the bound `0 < nu <= 1/4` and `0 <= w^2 < 25/16` on the physical mass range;
  * the closed form `Lambda = (265 - 660 nu)/512`;
  * the lower bound `Lambda >= 25/128` (equality at equal masses, nu = 1/4, w = 0);
  * the upper bound `Lambda <= 265/512` (equality only at nu = 0, w^2 = 25/16);
  * `265/512 < 1`, so `0 < Lambda <= 1`;
  * the same two-sided bound from the weaker hypothesis box `0 <= nu <= 1/4`, `0 <= w^2 <= 25/16`,
    which is what a citer who does not carry the mass relation needs.

No dynamics and no limit appear: `Lambda` is a function of two real parameters and the proof is
the arithmetic of a downward parabola in `nu` at fixed `w^2`.  There is no sorry, no float, and
no read join.
"""

from chemlean import *

# ---------------------------------------------------------------- 1. The mass range of note 101


@theorem
def the_mass_ratios_are_in_the_unit_interval():
    """Positive mass fractions with alpha + beta = 1 lie in (0, 1): alpha = 1 - beta > 0 and
    alpha < 1 because beta > 0.  Note 101 section 1 fixes positive mass ratios."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha > 0, beta > 0, alpha + beta == 1):
        return show(alpha < 1) and show(beta < 1) and show(alpha > 0) and show(beta > 0)


@theorem
def nu_is_the_product_and_lies_between_zero_and_a_quarter():
    """nu = alpha beta with alpha, beta > 0 and alpha + beta = 1 satisfies 0 < nu <= 1/4.  The
    upper end is the AM-GM bound 4 alpha beta <= (alpha + beta)^2 = 1, equality at alpha = beta."""
    alpha, beta = unknown("alpha"), unknown("beta")
    nu = alpha * beta
    with given(alpha > 0, beta > 0, alpha + beta == 1):
        return show(nu > 0) and show(4 * nu <= (alpha + beta) ** 2) and show(nu <= 1 / 4)


@theorem
def delta_squared_is_one_minus_four_nu():
    """With delta = alpha - beta and alpha + beta = 1, delta^2 = 1 - 4 alpha beta = 1 - 4 nu.
    This is (alpha + beta)^2 - 4 alpha beta = (alpha - beta)^2."""
    alpha, beta = unknown("alpha"), unknown("beta")
    nu = alpha * beta
    delta = alpha - beta
    with given(alpha + beta == 1):
        return show(delta**2 == 1 - 4 * nu) and show((alpha + beta) ** 2 - 4 * nu == delta**2)


@theorem
def w_squared_is_between_zero_and_twentyfive_sixteenths():
    """w = 5 delta / 4 with delta^2 = 1 - 4 nu and 0 <= nu <= 1/4: 0 <= w^2 <= 25/16.  This is
    the box used by the upper bound."""
    nu, d2 = unknown("nu"), unknown("d2")
    with given(d2 == 1 - 4 * nu, nu >= 0, nu <= 1 / 4):
        w2 = 25 * d2 / 16
        return show(w2 >= 0) and show(w2 <= 25 / 16)


@theorem
def w_squared_is_strictly_below_the_cap_for_positive_masses():
    """For nu > 0 and nu <= 1/4 the relation delta^2 = 1 - 4 nu gives w^2 < 25/16: the cap is
    attained only on the degenerate boundary nu = 0."""
    nu, d2 = unknown("nu"), unknown("d2")
    with given(d2 == 1 - 4 * nu, nu > 0, nu <= 1 / 4):
        w2 = 25 * d2 / 16
        return show(w2 < 25 / 16)


@theorem
def w_squared_is_the_exact_mass_relation():
    """w^2 = 25 (1 - 4 nu)/16 exactly, from w = 5 delta/4 and delta^2 = 1 - 4 nu.  This is the
    relation the closed form Lambda = (265 - 660 nu)/512 needs."""
    nu, d2 = unknown("nu"), unknown("d2")
    with given(d2 == 1 - 4 * nu):
        w2 = 25 * d2 / 16
        return show(w2 == 25 * (1 - 4 * nu) / 16)


# ---------------------------------------------------------------- 2. Lambda: closed form


@theorem
def lambda_is_the_closed_form_in_nu():
    """Lambda = (15 - 35 nu + w^2)/32 with w^2 = 25 (1 - 4 nu)/16 equals (265 - 660 nu)/512.
    Multiplying out: 512 Lambda = 16 (15 - 35 nu) + 25 (1 - 4 nu) = 265 - 660 nu."""
    nu, d2 = unknown("nu"), unknown("d2")
    with given(d2 == 1 - 4 * nu):
        w2 = 25 * d2 / 16
        lam = (15 - 35 * nu + w2) / 32
        return show(lam == (265 - 660 * nu) / 512) and show(
            lam == (15 - 35 * nu + 25 * (1 - 4 * nu) / 16) / 32
        )


@theorem
def lambda_is_decreasing_in_nu():
    """On the closed form, 0 <= nu <= nu' gives Lambda(nu') <= Lambda(nu): the slope -660/512 is
    negative.  Hence the extrema of the range are at the two endpoints."""
    nu, nu2 = unknown("nu"), unknown("nu2")
    with given(nu <= nu2):
        return show((265 - 660 * nu2) / 512 <= (265 - 660 * nu) / 512)


# ---------------------------------------------------------------- 3. The two-sided bound


@theorem
def lambda_is_at_least_twentyfive_over_128():
    """0 < nu <= 1/4 gives Lambda = (265 - 660 nu)/512 >= (265 - 165)/512 = 100/512 = 25/128,
    equality at nu = 1/4.  Since 25/128 > 0, this is also Lambda > 0."""
    nu = unknown("nu")
    with given(nu > 0, nu <= 1 / 4):
        lam = (265 - 660 * nu) / 512
        return show(lam >= 25 / 128) and show(lam > 0) and show(25 / 128 > 0)


@theorem
def lambda_is_at_most_265_over_512():
    """nu >= 0 gives Lambda = (265 - 660 nu)/512 <= 265/512, equality at nu = 0.  Together with
    the lower bound, 25/128 <= Lambda <= 265/512."""
    nu = unknown("nu")
    with given(nu >= 0):
        lam = (265 - 660 * nu) / 512
        return show(lam <= 265 / 512)


@theorem
def the_upper_end_is_below_one():
    """265/512 < 1 (265 < 512).  With Lambda <= 265/512 this gives Lambda <= 1, and with
    Lambda >= 25/128 > 0 it gives 0 < Lambda <= 1."""
    nu = unknown("nu")
    with given(nu >= 0, nu <= 1 / 4):
        lam = (265 - 660 * nu) / 512
        return show(265 / 512 < 1) and show(lam <= 1) and show(lam > 0)


@theorem
def the_mass_parameter_range_gives_the_two_sided_bound():
    """The full physical statement.  Let alpha, beta > 0 with alpha + beta = 1, nu = alpha beta,
    delta = alpha - beta, w = 5 delta/4 and Lambda = (15 - 35 nu + w^2)/32.  Then

        25/128 <= Lambda <= 265/512   and   0 < Lambda <= 1.

    Every step is the chain checked above: 0 < nu <= 1/4, w^2 = 25 (1 - 4 nu)/16, the closed
    form, its monotonicity, and 265/512 < 1."""
    alpha, beta = unknown("alpha"), unknown("beta")
    nu = alpha * beta
    delta = alpha - beta
    w2 = (5 * delta / 4) ** 2
    lam = (15 - 35 * nu + w2) / 32
    with given(alpha > 0, beta > 0, alpha + beta == 1):
        return (
            show(nu > 0)
            and show(nu <= 1 / 4)
            and show(w2 == 25 * (1 - 4 * nu) / 16)
            and show(lam == (265 - 660 * nu) / 512)
            and show(lam >= 25 / 128)
            and show(lam <= 265 / 512)
            and show(lam > 0)
            and show(lam <= 1)
        )


# ---------------------------------------------------------------- 4. The weaker hypothesis box


@theorem
def the_parameter_box_also_gives_the_two_sided_bound():
    """A citer who carries only the parameter box 0 <= nu <= 1/4 and 0 <= w^2 <= 25/16 still
    gets 25/128 <= Lambda <= 265/512.  The lower bound uses only w^2 >= 0; the upper uses
    nu >= 0 and w^2 <= 25/16.  This covers every instance of the mass relation, since that
    relation gives w^2 <= 25/16."""
    nu, w2 = unknown("nu"), unknown("w2")
    lam = (15 - 35 * nu + w2) / 32
    with given(nu >= 0, nu <= 1 / 4, w2 >= 0, w2 <= 25 / 16):
        return show(lam >= 25 / 128) and show(lam <= 265 / 512) and show(lam > 0) and show(lam <= 1)


# ---------------------------------------------------------------- 5. The endpoints, checked


@theorem
def equal_masses_attain_the_lower_end():
    """At equal masses alpha = beta = 1/2: nu = 1/4, delta = 0, w = 0, Lambda = 25/128.  The
    lower end is attained, so the bound is sharp."""
    nu = 1 / 4
    d2 = 1 - 4 * nu
    w2 = 25 * d2 / 16
    lam = (15 - 35 * nu + w2) / 32
    return (
        show(d2 == 0)
        and show(w2 == 0)
        and show(lam == 25 / 128)
        and show((265 - 660 * nu) / 512 == 25 / 128)
    )


@theorem
def a_vanishing_mass_attains_the_upper_end():
    """At alpha = 1, beta = 0: nu = 0, delta = 1, w^2 = 25/16, Lambda = 265/512.  This is the
    boundary of the positive mass range; for positive masses nu > 0 and the upper bound is
    strict.  The non-strict cap 265/512 is still correct."""
    nu = 0
    d2 = 1 - 4 * nu
    w2 = 25 * d2 / 16
    lam = (15 - 35 * nu + w2) / 32
    return (
        show(d2 == 1)
        and show(w2 == 25 / 16)
        and show(lam == 265 / 512)
        and show((265 - 660 * nu) / 512 == 265 / 512)
    )


# ---------------------------------------------------------------- 6. The consumer's instance


@theorem
def the_consumer_S_ROWS_instance_is_this_bound():
    """S-ROWS of h4-k4-cnew-physical-per-circuit-impossible states Lambda = (15 - 35 nu + w^2)/32
    with 25/128 <= Lambda <= 265/512 and 0 < Lambda <= 1.  That is verbatim theorem
    `the_mass_parameter_range_gives_the_two_sided_bound`; the consumer adds no hypothesis and
    drops no case.  The program checks the rational end values the consumer divides by:
    Lambda > 0 is what makes R_region = {|s| < (J0 - M p)/Lambda} well formed."""
    nu, w2, J0, M, p, S, C0 = (unknown(n) for n in ("nu", "w2", "J0", "M", "p", "S", "C0"))
    lam = (15 - 35 * nu + w2) / 32
    lam_lo = 25 / 128
    lam_hi = 265 / 512
    with given(
        nu >= 0,
        nu <= 1 / 4,
        w2 >= 0,
        w2 <= 25 / 16,
        p > 0,
        M > 0,
        S > 0,
        C0 > 0,
        M * p < J0,
        example=[
            nu == 0,
            w2 == 0,
            J0 == 2,
            M == 1,
            p == 1,
            S == 1,
            C0 == 1,
        ],
    ):
        region = (J0 - M * p) / lam
        return (
            show(lam_lo <= lam)
            and show(lam <= lam_hi)
            and show(lam > 0)
            and show(lam <= 1)
            and show(region > 0)
            and show((M + lam * S) * p == M * p + lam * S * p)
        )
