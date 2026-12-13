"""h5-mech-k3-k7-return-inv: the reciprocal form of the lifted-angle rate, section 6.1.

Obligation (source: `three_bodies/leaves/h4-k7-clock-lifted-hit.md`, the hand step between
equations (10) and (12) of section 6.1; ledger row K7-RETURN-INV).  With l > 0, l^2 = rho > 0,
r > 0, u = rho r, and the lifted-angle rate theta' = l/r + rem, where the remainder obeys
rem >= -8 lam (the `cauchy_gives_remainder_below_8_lam` bound of the parent, supplied here as a
given), and theta' > 0, the reciprocal obeys

    1/theta' <= r / (l - 8 lam r) = u / (rho^{3/2} - 8 lam u),

so that dt/dtheta <= u / (rho^{3/2} - 8 lam u), the bound the parent uses.

THE WORDING NEEDS THE PARENT'S [0,7] BOUNDS, AND THIS LEAF SAYS SO.  The literal abstract
implication -- with only l > 0, l^2 = rho, r > 0, rem >= -8 lam and theta' > 0 -- is FALSE.
`theta' > 0` does not make the denominator l - 8 lam r positive: theta' >= (l - 8 lam r)/r is a
lower bound, and a positive number may have a negative lower bound.  The counterexample
`literal_wording_needs_a_bound_on_r` below is exact: l = 1, r = 1000, lam = 1/1000, rem = 0
give theta' = 1/1000 > 0, rem >= -8 lam (indeed |rem| <= 8 lam), and
1/theta' = 1000 > -1000/7 = r/(l - 8 lam r).
What the parent actually uses is stronger: on [0,7] it has (section 2, (5))

    rho >= 1 - 14.112 lam,     r <= 2.04,     lam <= 1/1000,

which make l >= 99/100 and 8 lam r <= 1632/100000 = 0.01632, hence l - 8 lam r > 0.  With those
bounds the implication is true and is proved here exactly, in both the r-form and the u-form.  No
case is dropped: the parent's hypotheses are exactly the ones its section 2 supplies.

The three numerical ingredients of the parent's section 2 are taken here as `given`; they are
`r_and_ru_bounds`-style consequences of (5), not re-derived.  The one new arithmetic fact is
`l - 8 lam r > 0`, proved below from them.  Every number is exact rational.  No float, no
`sorry`, no new rule, and no claim weakened relative to the parent's use.
"""

from chemlean import *

LAM_MAX = exact("1/1000")  # lam <= 1/1000  (hypothesis (H1))
RHO_DRIFT = exact("14112/1000")  # 14.112: |rho - 1| <= 14.112 lam on [0,7]  (section 2, (5))
R_MAX = exact("204/100")  # r < 2.04 on [0,7]
L_GUARD = exact("99/100")  # l >= 99/100, from rho >= 1 - 14.112 lam and lam <= 1/1000


# ------------------------------------------------ the order step and the rate lower bound


@theorem
def reciprocal_reverses_on_positives():
    """For 0 < a <= x, the reciprocal is order-reversing: 1/x <= 1/a.

    Cross-multiplied by the positive product a x: a - x <= 0.  This is the whole analytic
    content of the reciprocal step; nothing about three bodies is used.
    """
    x, a = unknown("x"), unknown("a")
    with given(
        a > 0,
        x >= a,
        example=[x == 2, a == 1],
    ):
        return show(1 / x <= 1 / a, using=[x - a])


@theorem
def rate_is_at_least_l_minus_8_lam_over_r():
    """theta' = l/r + rem with rem >= -8 lam gives theta' >= (l - 8 lam r)/r.

    Exact: (l - 8 lam r)/r = l/r - 8 lam <= l/r + rem = theta'.  Division by r is licensed
    by r > 0.
    """
    ell, r, lam, rem = (unknown(n) for n in ("l", "r", "lam", "rem"))
    with given(
        ell > 0,
        r > 0,
        lam > 0,
        rem >= -8 * lam,
        example=[ell == 1, r == 1, lam == exact("1/1000"), rem == 0],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            example=[ell == 1, r == 1, lam == exact("1/1000"), rem == 0, th == 1],
        ):
            return show(th >= (ell - 8 * lam * r) / r)


# ------------------------------------------- the denominator is positive in the [0,7] setting


@theorem
def denominator_is_positive():
    """l - 8 lam r > 0, from l^2 = rho >= 1 - 14.112 lam, r <= 2.04, lam <= 1/1000.

    l > 0 and l^2 >= (99/100)^2 (since 1 - 14.112 lam >= 1 - 0.014112 > 0.9801 = (99/100)^2)
    give l >= 99/100.  Also 8 lam r <= 8 * (1/1000) * (204/100) = 1632/100000, and
    99/100 - 1632/100000 = 97368/100000 > 0, so l - 8 lam r > 0.
    Exact arithmetic: 99/100 - 1632/100000 > 0.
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
        return show(ell - 8 * lam * r > 0, using=[ell - L_GUARD])


# ---------------------------------------------------- the two exact forms of the return bound


@theorem
def return_bound_r_form():
    """1/theta' <= r/(l - 8 lam r), in the parent's [0,7] setting.

    theta' >= (l - 8 lam r)/r and l - 8 lam r > 0; dividing the positive r makes the lower
    bound (l - 8 lam r)/r positive, so the order reverses:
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
        example=[
            ell == 1,
            r == 1,
            lam == LAM_MAX,
            rem == 0,
            rho == 1,
            u == 1,
        ],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            example=[
                ell == 1,
                r == 1,
                lam == LAM_MAX,
                rem == 0,
                rho == 1,
                u == 1,
                th == 1,
            ],
        ):
            return show(1 / th <= r / (ell - 8 * lam * r), using=[ell - L_GUARD])


@theorem
def return_bound_u_form():
    """1/theta' <= u/(l^3 - 8 lam u), with u = rho r and l^2 = rho.

    l^3 is rho^{3/2} exactly, because l = sqrt(rho) > 0 and l^2 = rho.  The right side is the
    parent's `u/(rho^{3/2} - 8 lam u)` with rho^{3/2} written l^3.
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
        example=[
            ell == 1,
            r == 1,
            lam == LAM_MAX,
            rem == 0,
            rho == 1,
            u == 1,
        ],
    ):
        th = unknown("th")
        with given(
            th == ell / r + rem,
            th > 0,
            example=[
                ell == 1,
                r == 1,
                lam == LAM_MAX,
                rem == 0,
                rho == 1,
                u == 1,
                th == 1,
            ],
        ):
            return show(
                1 / th <= u / (ell**3 - 8 * lam * u),
                using=[ell - L_GUARD, rho - ell * ell, u - rho * r],
            )


@theorem
def the_two_forms_agree():
    """r/(l - 8 lam r) = u/(l^3 - 8 lam u), with u = rho r and rho = l^2.

    r/(l - 8 lam r) = (l^2 r)/(l^3 - 8 lam l^2 r) = u/(l^3 - 8 lam u); multiply numerator and
    denominator by l^2 = rho > 0.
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
def dtdtheta_bound_u_form():
    """dt/dtheta <= u/(l^3 - 8 lam u), where (dt/dtheta) theta' = 1 and theta' > 0.

    dt/dtheta is one over theta'.  The conclusion is the parent's eq (12), with rho^{3/2}
    written l^3.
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
        example=[
            ell == 1,
            r == 1,
            lam == LAM_MAX,
            rem == 0,
            rho == 1,
            u == 1,
            d == 1,
        ],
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


# ----------------------------------------- why the literal wording needs the parent's r bound


@theorem
def literal_wording_needs_a_bound_on_r():
    """The abstract implication is false without the parent's bound on r.  Exact counterexample.

    l = 1, r = 1000, lam = 1/1000, rem = 0.  Then l^2 = 1 > 0, u = 1000, rem >= -8 lam
    (indeed |rem| <= 8 lam), theta' = 1/1000 + 0 = 1/1000 > 0, but l - 8 lam r = 1 - 8 = -7 < 0,
    so

        1/theta' = 1000 > -1000/7 = r/(l - 8 lam r).

    Every number is an exact fraction; this is a true arithmetic statement, not a float run.
    It shows that `theta' > 0` alone does not give the denominator positivity: the parent's
    r <= 2.04 must be used, and `return_bound_r_form` uses it.  Choosing rem = 0 (rather than a
    positive rem) also satisfies the full two-sided bound |rem| <= 8 lam, so the refutation does
    not depend on which half of that bound the dependency is read as supplying.
    """
    ell = exact("1")
    r = exact("1000")
    lam = exact("1/1000")
    rem = exact("0")
    rho = ell * ell
    u = rho * r
    th = ell / r + rem
    return (
        ell > 0
        and rho > 0
        and rho == ell * ell
        and u == rho * r
        and rem >= -8 * lam
        and th > 0
        and 1 / th > r / (ell - 8 * lam * r)
    )


# Prints:
#
#     h5-mech-k3-k7-return-inv: 1/theta' <= u/(rho^{3/2} - 8 lam u) in the [0,7] setting;
#     the literal wording without r <= 2.04 is refuted by an exact counterexample
#
@main
def main():
    print(
        "h5-mech-k3-k7-return-inv: 1/theta' <= u/(rho^{3/2} - 8 lam u) in the [0,7] setting; "
        "the literal wording without r <= 2.04 is refuted by an exact counterexample"
    )
