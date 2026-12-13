"""h6-rewrite-k3-k7-return-inv: the exact reciprocal form of the lifted-angle rate.

Rewrite of the flagged row K7-RETURN-INV (`h5-mech-k3-k7-return-inv`).  It discharges the hand
step between equations (10) and (12) of `h4-k7-clock-lifted-hit.md` section 6.1.  With l > 0,
l^2 = rho > 0, r > 0, u = rho r, the lifted-angle rate theta' = l/r + rem with rem >= -8 lam,
and the parent's own [0,7] estimates (section 2, equation (5))

    rho >= 1 - 14.112 lam,     r <= 2.04,     lam <= 1/1000,

the exact statement is

    1/theta' <= r/(l - 8 lam r) = u/(l^3 - 8 lam u)  and  d <= u/(l^3 - 8 lam u),

where d = dt/dtheta obeys d theta' = 1, and l^3 is rho^{3/2} exactly because l > 0 and
l^2 = rho.  In particular

    l - 8 lam r >= 99/100 - 1632/100000 = 97368/100000 > 0.

WHY THE REWRITE.  The literal abstract implication -- with r unrestricted -- is FALSE, and the
last theorem below is an exact counterexample with every other hypothesis kept: l = 1, r = 1000,
lam = 1/1000, rem = 0 give 1/theta' = 1000 > -1000/7 = r/(l - 8 lam r).  The bound r <= 2.04 is
not a new assumption invented here: it is the parent's equation (5), and it is exactly what makes
the denominator positive.  This is order algebra on positive reals plus exact rational arithmetic.
No square-root monotonicity rule is used (the positive-root interface l > 0, l^2 = rho writes
rho^{3/2} as l^3), no trigonometry, no integral, no FTC, no new prover rule, and no float.

The downstream change-of-variables and periodicity row K7-I13 is a separate open obligation.  The
pointwise majorant proved here is sufficient input for that integral bound, not the integral bound
itself, and this program does not claim it.
"""

from chemlean import *

LAM_MAX = exact("1/1000")  # lam <= 1/1000, hypothesis (H1)
RHO_DRIFT = exact("14112/1000")  # 14.112, section 2 equation (5)
R_MAX = exact("204/100")  # r <= 2.04, section 2 equation (5)
L_GUARD = exact("99/100")  # l >= 99/100
EIGHT_LAM_R_MAX = exact("1632/100000")  # 8 lam r <= 8 (1/1000) (204/100)
DEN_FLOOR = exact("97368/100000")  # 99/100 - 1632/100000

# The exact arithmetic of the [0,7] constants, checked as plain numbers.
assert exact("985888/1000000") == 1 - RHO_DRIFT * LAM_MAX
assert exact("9801/10000") == L_GUARD * L_GUARD
assert 985888 / 1000000 >= 9801 / 10000
assert 8 * LAM_MAX * R_MAX == EIGHT_LAM_R_MAX
assert L_GUARD - EIGHT_LAM_R_MAX == DEN_FLOOR
assert DEN_FLOOR > 0


# ------------------------------------------------------- the reciprocal step, and its exactness


@theorem
def reciprocal_reverses_on_positives():
    """For 0 < a <= x, the reciprocal is order-reversing: 1/x <= 1/a.

    Cross-multiplied by the positive product a x this is a - x <= 0.  This is the whole analytic
    content of the step; no three-body fact is used.
    """
    x, a = unknown("x"), unknown("a")
    with given(
        a > 0,
        x >= a,
        example=[x == 2, a == 1],
    ):
        return show(1 / x <= 1 / a, using=[x - a])


@theorem
def reciprocal_reversal_is_exact():
    """Conversely, for x > 0 and a > 0, 1/x <= 1/a gives a <= x.

    With the theorem above this is an equivalence, so the reciprocal bound keeps all of the
    order information on the positive side and is not a weakened inequality.
    """
    x, a = unknown("x"), unknown("a")
    with given(  # noqa: SIM117 -- 1/x may only be built once x > 0 is given
        a > 0,
        x > 0,
        example=[x == 2, a == 1],
    ):
        with given(
            1 / x <= 1 / a,
            example=[x == 2, a == 1],
        ):
            return show(a <= x)


# ------------------------------------------------ the rate lower bound and the [0,7] constants


@theorem
def rate_is_at_least_l_minus_8_lam_over_r():
    """theta' = l/r + rem with rem >= -8 lam gives theta' >= (l - 8 lam r)/r.

    Exact: (l - 8 lam r)/r = l/r - 8 lam <= l/r + rem = theta'.  Division by r is licensed by
    r > 0.
    """
    ell, r, lam, rem = (unknown(n) for n in ("l", "r", "lam", "rem"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        rem >= -8 * lam,
        example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, th == 1],
        ):
            return show(th >= (ell - 8 * lam * r) / r)


@theorem
def eight_lam_r_upper_bound():
    """lam <= 1/1000 and r <= 2.04 give 8 lam r <= 1632/100000."""
    r, lam = unknown("r"), unknown("lam")
    with given(
        r > 0,
        r <= R_MAX,
        lam > 0,
        lam <= LAM_MAX,
        example=[r == 1, lam == LAM_MAX],
    ):
        return show(8 * lam * r <= EIGHT_LAM_R_MAX)


@theorem
def l_is_at_least_99_over_100():
    """l > 0 and l^2 = rho >= 1 - 14.112 lam >= 0.985888 > (99/100)^2 give l >= 99/100.

    The step is the positive-root order: l^2 >= (99/100)^2 and l > 0, so l >= 99/100.  No square
    root of an unknown is taken; the square hint below is a search formula, not an assumption.
    """
    ell, lam, rho = (unknown(n) for n in ("l", "lam", "rho"))
    with given(
        ell > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        lam > 0,
        lam <= LAM_MAX,
        example=[ell == 1, lam == LAM_MAX, rho == 1],
    ):
        return show(ell >= L_GUARD, using=[ell - L_GUARD])


@theorem
def denominator_floor():
    """In the [0,7] setting, l - 8 lam r >= 97368/100000 exactly.

    l >= 99/100 and 8 lam r <= 1632/100000 give l - 8 lam r >= 99/100 - 1632/100000, which is
    97368/100000 by the exact arithmetic checked at the top of the program.
    """
    ell, r, lam, rho = (unknown(n) for n in ("l", "r", "lam", "rho"))
    with given(
        ell > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r > 0,
        r <= R_MAX,
        lam > 0,
        lam <= LAM_MAX,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1],
    ):
        l_lower = ell >= L_GUARD
        product = 8 * lam * r <= EIGHT_LAM_R_MAX
        return show(ell - 8 * lam * r >= DEN_FLOOR, using=[l_lower, product])


@theorem
def denominator_is_positive():
    """l - 8 lam r > 0 in the [0,7] setting; the floor 97368/100000 is above zero."""
    ell, r, lam, rho = (unknown(n) for n in ("l", "r", "lam", "rho"))
    with given(
        ell > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r > 0,
        r <= R_MAX,
        lam > 0,
        lam <= LAM_MAX,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1],
    ):
        return show(ell - 8 * lam * r > 0, using=[ell - L_GUARD])


@theorem
def theta_rate_is_positive_on_the_window():
    """The parent's theta' > 0 is not an extra assumption: it follows from (5) and (10).

    theta' >= (l - 8 lam r)/r >= 97368/(100000 r) > 0 because r > 0.
    """
    ell, r, lam, rem, rho = (unknown(n) for n in ("l", "r", "lam", "rem", "rho"))
    with given(
        ell > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r > 0,
        r <= R_MAX,
        lam > 0,
        lam <= LAM_MAX,
        rem >= -8 * lam,
        example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, th == 1],
        ):
            return show(th > 0, using=[ell - L_GUARD])


# ---------------------------------------------------- the two exact forms of the return bound


@theorem
def return_bound_r_form():
    """1/theta' <= r/(l - 8 lam r) in the parent's [0,7] setting.

    theta' >= (l - 8 lam r)/r and l - 8 lam r > 0; dividing the positive r makes the lower
    bound (l - 8 lam r)/r positive, so the reciprocal reverses the order:
    1/theta' <= 1/((l - 8 lam r)/r) = r/(l - 8 lam r).
    """
    ell, r, lam, rem, rho, u = (unknown(n) for n in ("l", "r", "lam", "rem", "rho", "u"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        lam <= LAM_MAX,
        rho > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r <= R_MAX,
        u == rho * r,
        rem >= -8 * lam,
        example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, u == 1],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, u == 1, th == 1],
        ):
            return show(1 / th <= r / (ell - 8 * lam * r), using=[ell - L_GUARD])


@theorem
def l_cubed_is_rho_times_l():
    """l > 0 and l^2 = rho give l^3 = rho l, the positive-root form of rho^{3/2}.

    This is the only place the notation rho^{3/2} enters: by the positive-root interface,
    l = sqrt(rho) and l^3 = rho l = rho^{3/2}.  No square root of an unknown is taken.
    """
    ell, rho = unknown("l"), unknown("rho")
    with given(
        ell > 0,
        ell * ell == rho,
        example=[ell == 1, rho == 1],
    ):
        return show(ell**3 == rho * ell)


@theorem
def dtdtheta_is_the_reciprocal_rate():
    """d theta' = 1 and theta' > 0 give d = 1/theta', so d is dt/dtheta."""
    d, th = unknown("d"), unknown("th")
    with given(
        d > 0,
        th > 0,
        d * th == 1,
        example=[d == 1, th == 1],
    ):
        return show(d == 1 / th)


@theorem
def two_forms_cross_multiplied():
    """The r-form and u-form have the same value: r (l^3 - 8 lam u) = u (l - 8 lam r).

    This is the exact r/u equivalence, cross-multiplied so that it needs no division.  With
    u = rho r and rho = l^2, both sides are r l^3 - 8 lam rho r^2.
    """
    ell, r, lam, rho, u = (unknown(n) for n in ("l", "r", "lam", "rho", "u"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        ell * ell == rho,
        u == rho * r,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1, u == 1],
    ):
        return show(
            r * (ell**3 - 8 * lam * u) == u * (ell - 8 * lam * r),
            using=[rho - ell * ell, u - rho * r],
        )


@theorem
def the_two_forms_agree():
    """r/(l - 8 lam r) = u/(l^3 - 8 lam u), with u = rho r and rho = l^2.

    Multiply numerator and denominator by l^2 = rho > 0:
    r/(l - 8 lam r) = (l^2 r)/(l^3 - 8 lam l^2 r) = u/(l^3 - 8 lam u).
    """
    ell, r, lam, rho, u = (unknown(n) for n in ("l", "r", "lam", "rho", "u"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        rho > 0,
        ell * ell == rho,
        u == rho * r,
        ell - 8 * lam * r > 0,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1, u == 1],
    ):
        return show(
            r / (ell - 8 * lam * r) == u / (ell**3 - 8 * lam * u),
            using=[rho - ell * ell, u - rho * r],
        )


@theorem
def u_denominator_is_positive():
    """l^3 - 8 lam u > 0 in the r-form's positive setting, since u = l^2 r.

    l^3 - 8 lam u = l^2 (l - 8 lam r) > 0.  So the u-form divides by a positive number too.
    """
    ell, r, lam, rho, u = (unknown(n) for n in ("l", "r", "lam", "rho", "u"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        rho > 0,
        ell * ell == rho,
        u == rho * r,
        ell - 8 * lam * r > 0,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1, u == 1],
    ):
        return show(
            ell**3 - 8 * lam * u > 0,
            using=[rho - ell * ell, u - rho * r],
        )


@theorem
def return_bound_u_form():
    """1/theta' <= u/(l^3 - 8 lam u), with u = rho r and l^2 = rho.

    l^3 is rho^{3/2} exactly because l > 0 and l^2 = rho.  The right side is the parent's
    u/(rho^{3/2} - 8 lam u) with rho^{3/2} written l^3.
    """
    ell, r, lam, rem, rho, u = (unknown(n) for n in ("l", "r", "lam", "rem", "rho", "u"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        lam <= LAM_MAX,
        rho > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r <= R_MAX,
        u == rho * r,
        rem >= -8 * lam,
        example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, u == 1],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, u == 1, th == 1],
        ):
            return show(
                1 / th <= u / (ell**3 - 8 * lam * u),
                using=[ell - L_GUARD, rho - ell * ell, u - rho * r],
            )


@theorem
def dtdtheta_bound_u_form():
    """dt/dtheta <= u/(l^3 - 8 lam u), where (dt/dtheta) theta' = 1 and theta' > 0.

    This is the parent's equation (12), with rho^{3/2} written l^3.
    """
    ell, r, lam, rem, rho, u, d = (unknown(n) for n in ("l", "r", "lam", "rem", "rho", "u", "d"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        lam <= LAM_MAX,
        rho > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r <= R_MAX,
        u == rho * r,
        rem >= -8 * lam,
        d > 0,
        example=[ell == 1, r == 1, lam == LAM_MAX, rem == 0, rho == 1, u == 1, d == 1],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            d * th == 1,
            example=[
                ell == 1,
                r == 1,
                lam == LAM_MAX,
                rem == 0,
                rho == 1,
                u == 1,
                d == 1,
                th == 1,
            ],
        ):
            return show(
                d <= u / (ell**3 - 8 * lam * u),
                using=[ell - L_GUARD, rho - ell * ell, u - rho * r],
            )


# ------------------------------------------- the exact statement, and the consumer's one use


@theorem
def pointwise_return_inv_exact():
    """The exact statement of K7-RETURN-INV, with every hypothesis and conclusion in one place.

    For all reals l, r, lam, rho, u, rem, th, d with l > 0, r > 0, lam > 0, lam <= 1/1000,
    rho > 0, l^2 = rho, rho >= 1 - 14.112 lam, r <= 2.04, u = rho r, rem >= -8 lam,
    th = l/r + rem, th > 0, d > 0 and d th = 1:

        1/th <= r/(l - 8 lam r)  and  1/th <= u/(l^3 - 8 lam u)
        and  d <= u/(l^3 - 8 lam u)  and  l - 8 lam r >= 97368/100000.

    This is equation (12) in both the r-form and the u-form.  The change of variables and the
    periodic integration (K7-I13) are not part of this pointwise statement.
    """
    ell, r, lam, rho, u, rem, d = (unknown(n) for n in ("l", "r", "lam", "rho", "u", "rem", "d"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        lam <= LAM_MAX,
        rho > 0,
        ell * ell == rho,
        rho >= 1 - RHO_DRIFT * lam,
        r <= R_MAX,
        u == rho * r,
        rem >= -8 * lam,
        d > 0,
        example=[ell == 1, r == 1, lam == LAM_MAX, rho == 1, u == 1, rem == 0, d == 1],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            d * th == 1,
            example=[
                ell == 1,
                r == 1,
                lam == LAM_MAX,
                rho == 1,
                u == 1,
                rem == 0,
                d == 1,
                th == 1,
            ],
        ):
            return (
                show(1 / th <= r / (ell - 8 * lam * r), using=[ell - L_GUARD])
                and show(
                    1 / th <= u / (ell**3 - 8 * lam * u),
                    using=[ell - L_GUARD, rho - ell * ell, u - rho * r],
                )
                and show(
                    d <= u / (ell**3 - 8 * lam * u),
                    using=[ell - L_GUARD, rho - ell * ell, u - rho * r],
                )
                and show(ell - 8 * lam * r >= DEN_FLOOR, using=[ell - L_GUARD])
            )


# ---------------------------------------- why the r bound is needed: an exact counterexample


@theorem
def literal_wording_is_false_without_the_r_bound():
    """Without r <= 2.04 the literal implication is false.  Exact counterexample.

    l = 1, r = 1000, lam = 1/1000, rem = 0, rho = 1, u = 1000, theta' = 1/1000, d = 1000.
    Every hypothesis of the exact statement holds except r <= 2.04, and all three conclusions
    fail: l - 8 lam r = 1 - 8 = -7 < 0, so

        1/theta' = 1000 > -1000/7 = r/(l - 8 lam r) = u/(l^3 - 8 lam u),

    and d = 1000 > -1000/7 as well.  Every number is an exact fraction; this is a true
    arithmetic statement, not a float run.  It shows that theta' > 0 alone does not make the
    lower bound (l - 8 lam r)/r positive, and it is the reason r <= 2.04 is carried as a
    hypothesis.
    """
    ell = exact("1")
    r = exact("1000")
    lam = exact("1/1000")
    rho = ell * ell
    u = rho * r
    rem = exact("0")
    th = ell / r + rem
    d = exact("1000")
    return (
        ell > 0
        and r > 0
        and lam > 0
        and lam <= LAM_MAX
        and rho > 0
        and ell * ell == rho
        and rho >= 1 - RHO_DRIFT * lam
        and r > R_MAX
        and u == rho * r
        and rem >= -8 * lam
        and th == ell / r + rem
        and th > 0
        and d > 0
        and d * th == 1
        and 1 / th > r / (ell - 8 * lam * r)
        and 1 / th > u / (ell**3 - 8 * lam * u)
        and d > u / (ell**3 - 8 * lam * u)
    )


# Prints:
#
#     h6-rewrite-k3-k7-return-inv: 1/theta' <= r/(l - 8 lam r) = u/(rho^{3/2} - 8 lam u),
#     with l - 8 lam r >= 97368/100000; false without r <= 2.04
#
@main
def main():
    print(
        "h6-rewrite-k3-k7-return-inv: 1/theta' <= r/(l - 8 lam r) = "
        "u/(rho^{3/2} - 8 lam u), with l - 8 lam r >= 97368/100000; "
        "false without r <= 2.04"
    )
