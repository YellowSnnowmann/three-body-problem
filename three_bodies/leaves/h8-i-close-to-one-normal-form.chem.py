"""Exact scalar algebra for h8-i-close-to-one-normal-form.

The physical and normal-form routes have separate outer energies, positions, tides,
geometry constants and thresholds. Neither route transfers an estimate to the other.
The consumer's quantitative E-identity is not an input or output of this program.
"""

from chemlean import *

# --------------------------------------------------------- 1. the two exact rearrangements


@theorem
def the_physical_reciprocal_rearrangement():
    """The exact physical identity rearranges without any normal-form object."""
    Ip, E, rho, Bp, Pp = (unknown(v) for v in ("Iphys", "E", "rho", "Bp", "Psip"))
    ex = [Ip == 1, exact("-1/2") == E, rho == 1, Bp == 0, Pp == 0]
    with given(Ip > 0, example=ex), given(-1 / (2 * Ip**2) + rho * Bp - Pp == E, example=ex):
        return show(1 / (2 * Ip**2) - exact("1/2") == -(E + exact("1/2")) + rho * Bp - Pp)


@theorem
def the_normal_form_reciprocal_rearrangement():
    """The normal-form identity uses Bn and the mean normal-form tide only."""
    In, E, rho, Bn, Pn, D, Rn, p = (
        unknown(v) for v in ("I", "E", "rho", "Bn", "meanPsin", "Dcoef", "Rnf", "p")
    )
    ex = [In == 1, exact("-1/2") == E, rho == 1, Bn == 0, Pn == 0, D == 0, Rn == 0, p == 1]
    with given(In > 0, p > 0, example=ex):
        identity = -1 / (2 * In**2) + rho * Bn - Pn + p**12 * D + Rn
        with given(identity == E, example=ex):
            return show(
                1 / (2 * In**2) - exact("1/2")
                == -(E + exact("1/2")) + rho * Bn - Pn + p**12 * D + Rn
            )


@theorem
def the_infinity_reciprocal_rearrangement():
    """The definition of I_inf gives its reciprocal identity exactly."""
    Iinf, E = unknown("Iinf"), unknown("E")
    ex = [Iinf == 1, exact("-1/2") == E]
    with given(Iinf > 0, example=ex), given(-1 / (2 * Iinf**2) == E, example=ex):
        return show(1 / (2 * Iinf**2) - exact("1/2") == -(E + exact("1/2")))


# --------------------------------------------------------- 2. each geometry derives r <= R/2


@theorem
def the_physical_geometric_threshold_derives_the_tide_geometry():
    """p <= sqrt(cp/(2 rmaxp)) is used in squared form; it implies rp <= Rp/2."""
    rp, Rp, p, cp, rmaxp = (unknown(v) for v in ("rp", "Rp", "p", "cp", "rmaxp"))
    ex = [rp == 1, Rp == 4, p == 1, cp == 4, rmaxp == 1]
    with (
        given(
            rp >= 0,
            Rp > 0,
            p > 0,
            cp > 0,
            rmaxp > 0,
            rp <= rmaxp,
            Rp * p**2 >= cp,
            example=ex,
        ),
        given(p**2 <= cp / (2 * rmaxp), example=ex),
    ):
        return show(rp <= Rp / 2)


@theorem
def the_normal_form_geometric_threshold_derives_the_tide_geometry():
    """The same implication is proved again for the independent normal-form data."""
    rn, Rn, p, cn, rmaxn = (unknown(v) for v in ("rn", "Rn", "p", "cngeom", "rmaxn"))
    ex = [rn == 1, Rn == 4, p == 1, cn == 4, rmaxn == 1]
    with (
        given(
            rn >= 0,
            Rn > 0,
            p > 0,
            cn > 0,
            rmaxn > 0,
            rn <= rmaxn,
            Rn * p**2 >= cn,
            example=ex,
        ),
        given(p**2 <= cn / (2 * rmaxn), example=ex),
    ):
        return show(rn <= Rn / 2)


# --------------------------------------------------------- 3. exact first-order tide bounds


@theorem
def the_physical_inverse_distance_difference_is_small():
    """Ap >= Rp/2 and the exact distance difference give the physical inverse-distance bound."""
    Ap, Rp, rp, beta = (unknown(v) for v in ("Ap", "Rp", "rp", "beta"))
    ex = [Ap == 1, Rp == 1, rp == 0, beta == exact("1/2")]
    with given(
        Ap > 0,
        Rp > 0,
        rp >= 0,
        beta > 0,
        Ap >= Rp / 2,
        (4 * beta + beta**2) * rp >= Rp - Ap,
        (4 * beta + beta**2) * rp >= Ap - Rp,
        example=ex,
    ):
        upper = show((8 * beta + 2 * beta**2) * rp / Rp**2 >= 1 / Ap - 1 / Rp)
        lower = show((8 * beta + 2 * beta**2) * rp / Rp**2 >= -(1 / Ap - 1 / Rp))
        return upper and lower


@theorem
def the_normal_form_inverse_distance_difference_is_small():
    """The normal-form estimate is separate and does not cite physical geometry."""
    An, Rn, rn, beta = (unknown(v) for v in ("An", "Rn", "rn", "beta"))
    ex = [An == 1, Rn == 1, rn == 0, beta == exact("1/2")]
    with given(
        An > 0,
        Rn > 0,
        rn >= 0,
        beta > 0,
        An >= Rn / 2,
        (4 * beta + beta**2) * rn >= Rn - An,
        (4 * beta + beta**2) * rn >= An - Rn,
        example=ex,
    ):
        upper = show((8 * beta + 2 * beta**2) * rn / Rn**2 >= 1 / An - 1 / Rn)
        lower = show((8 * beta + 2 * beta**2) * rn / Rn**2 >= -(1 / An - 1 / Rn))
        return upper and lower


@theorem
def the_physical_tide_is_at_most_Lambda_p_squared():
    """Exact physical tide algebra gives |Psip| <= Lambdap p^2 on its own band."""
    alpha, beta, lam, rp, Rp, p, cp, rmaxp, Lamp, Psip = (
        unknown(v)
        for v in ("alpha", "beta", "lam", "rp", "Rp", "p", "cp", "rmaxp", "Lambdap", "Psip")
    )
    dAp, dBp = unknown("dAp"), unknown("dBp")
    ex = [
        alpha == exact("1/2"),
        beta == exact("1/2"),
        lam == 1,
        rp == 1,
        Rp == 1,
        p == 1,
        cp == 1,
        rmaxp == 1,
        Lamp == exact("9/2"),
        Psip == 0,
        dAp == 0,
        dBp == 0,
    ]
    with given(
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        lam > 0,
        rp >= 0,
        rp <= rmaxp,
        Rp > 0,
        p > 0,
        p <= 1,
        cp > 0,
        Rp * p**2 >= cp,
        example=ex,
    ):
        Lamp_expected = 18 * alpha * beta * lam * rmaxp / cp**2
        radial = rp / Rp**2 <= rmaxp * p**4 / cp**2
        power = Lamp * p**4 <= Lamp * p**2
        dAp_hi = dAp <= (8 * beta + 2 * beta**2) * rp / Rp**2
        dAp_lo = -dAp <= (8 * beta + 2 * beta**2) * rp / Rp**2
        dBp_hi = dBp <= (8 * alpha + 2 * alpha**2) * rp / Rp**2
        dBp_lo = -dBp <= (8 * alpha + 2 * alpha**2) * rp / Rp**2
        combo_hi = alpha * dAp + beta * dBp <= 18 * alpha * beta * rp / Rp**2
        combo_lo = -(alpha * dAp + beta * dBp) <= 18 * alpha * beta * rp / Rp**2
        step = 18 * alpha * beta * lam * rp / Rp**2 <= Lamp * p**2
        with given(Lamp == Lamp_expected, example=ex):
            radial_proof = show(radial)
            power_proof = show(power)
        with given(
            Lamp == Lamp_expected,
            dAp_hi,
            dAp_lo,
            dBp_hi,
            dBp_lo,
            radial,
            power,
            example=ex,
        ):
            combo_proof = show(combo_hi)
            combo_lower_proof = show(combo_lo)
            step_proof = show(step)
        with given(
            Psip == lam * (alpha * dAp + beta * dBp),
            combo_hi,
            combo_lo,
            step,
            example=ex,
        ):
            upper = show(Psip <= Lamp * p**2)
            lower = show(-Psip <= Lamp * p**2)
            return (
                radial_proof
                and power_proof
                and combo_proof
                and combo_lower_proof
                and step_proof
                and upper
                and lower
            )


@theorem
def the_normal_form_tide_is_at_most_Lambda_n_p_squared():
    """The pointwise normal-form tide has its own independent Lambda_n bound."""
    alpha, beta, lam, rn, Rn, p, cn, rmaxn, Lamn, Psin = (
        unknown(v)
        for v in ("alpha", "beta", "lam", "rn", "Rn", "p", "cngeom", "rmaxn", "Lambdan", "Psin")
    )
    dAn, dBn = unknown("dAn"), unknown("dBn")
    ex = [
        alpha == exact("1/2"),
        beta == exact("1/2"),
        lam == 1,
        rn == 1,
        Rn == 1,
        p == 1,
        cn == 1,
        rmaxn == 1,
        Lamn == exact("9/2"),
        Psin == 0,
        dAn == 0,
        dBn == 0,
    ]
    with given(
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        lam > 0,
        rn >= 0,
        rn <= rmaxn,
        Rn > 0,
        p > 0,
        p <= 1,
        cn > 0,
        Rn * p**2 >= cn,
        example=ex,
    ):
        Lamn_expected = 18 * alpha * beta * lam * rmaxn / cn**2
        radial = rn / Rn**2 <= rmaxn * p**4 / cn**2
        power = Lamn * p**4 <= Lamn * p**2
        dAn_hi = dAn <= (8 * beta + 2 * beta**2) * rn / Rn**2
        dAn_lo = -dAn <= (8 * beta + 2 * beta**2) * rn / Rn**2
        dBn_hi = dBn <= (8 * alpha + 2 * alpha**2) * rn / Rn**2
        dBn_lo = -dBn <= (8 * alpha + 2 * alpha**2) * rn / Rn**2
        combo_hi = alpha * dAn + beta * dBn <= 18 * alpha * beta * rn / Rn**2
        combo_lo = -(alpha * dAn + beta * dBn) <= 18 * alpha * beta * rn / Rn**2
        step = 18 * alpha * beta * lam * rn / Rn**2 <= Lamn * p**2
        with given(Lamn == Lamn_expected, example=ex):
            radial_proof = show(radial)
            power_proof = show(power)
        with given(
            Lamn == Lamn_expected,
            dAn_hi,
            dAn_lo,
            dBn_hi,
            dBn_lo,
            radial,
            power,
            example=ex,
        ):
            combo_proof = show(combo_hi)
            combo_lower_proof = show(combo_lo)
            step_proof = show(step)
        with given(
            Psin == lam * (alpha * dAn + beta * dBn),
            combo_hi,
            combo_lo,
            step,
            example=ex,
        ):
            upper = show(Psin <= Lamn * p**2)
            lower = show(-Psin <= Lamn * p**2)
            return (
                radial_proof
                and power_proof
                and combo_proof
                and combo_lower_proof
                and step_proof
                and upper
                and lower
            )


# --------------------------------------------------------- 4. remainder and reciprocal sums


@theorem
def the_normal_form_remainders_are_at_most_p_squared():
    """The two normal-form remainders are O(p^2) for 0 < p <= 1."""
    D, dM, cn, Rn, p = (unknown(v) for v in ("Dcoef", "dM", "cn", "Rnf", "p"))
    with given(
        p > 0,
        p <= 1,
        dM >= 0,
        cn >= 0,
        dM >= D,
        dM >= -D,
        Rn <= cn * p**4,
        -Rn <= cn * p**4,
        example=[D == 0, dM == 1, cn == 1, Rn == 0, p == exact("1/2")],
    ):
        d_up = show(
            p**12 * D <= dM * p**2,
            using=[(1 + p**10) * (dM - D) / 2, (1 - p**10) * (dM + D) / 2],
        )
        d_lo = show(
            -(p**12 * D) <= dM * p**2,
            using=[(1 + p**10) * (dM + D) / 2, (1 - p**10) * (dM - D) / 2],
        )
        r_up = show(Rn <= cn * p**2)
        r_lo = show(-Rn <= cn * p**2)
        return d_up and d_lo and r_up and r_lo


@theorem
def the_physical_reciprocal_bound():
    """Only physical Bp and Psip enter the physical reciprocal estimate."""
    Ip, rho, Bp, Pp, eta, b1p, Lamp, p, E = (
        unknown(v) for v in ("Iphys", "rho", "Bp", "Psip", "eta", "b1p", "Lambdap", "p", "E")
    )
    ex = [
        Ip == 1,
        p == exact("1/2"),
        rho == 1,
        eta == 0,
        b1p == 0,
        Lamp == 0,
        exact("-1/2") == E,
        Bp == 0,
        Pp == 0,
    ]
    with given(Ip > 0, p > 0, rho > 0, eta >= 0, b1p >= 0, Lamp >= 0, example=ex):
        Kp = eta + rho * b1p + Lamp
        with given(
            -1 / (2 * Ip**2) + rho * Bp - Pp == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * Bp <= rho * b1p * p**2,
            -(rho * Bp) <= rho * b1p * p**2,
            Pp <= Lamp * p**2,
            -Pp <= Lamp * p**2,
            example=ex,
        ):
            upper = show(1 / (2 * Ip**2) - exact("1/2") <= Kp * p**2)
            lower = show(-(1 / (2 * Ip**2) - exact("1/2")) <= Kp * p**2)
            return upper and lower


@theorem
def the_changed_reciprocal_bound():
    """Only normal-form Bn and meanPsin enter the changed reciprocal estimate."""
    In, rho, Bn, Pn, D, Rn, dM, cn, eta, b1n, Lamn, p, E = (
        unknown(v)
        for v in (
            "I",
            "rho",
            "Bn",
            "meanPsin",
            "Dcoef",
            "Rnf",
            "dM",
            "cn",
            "eta",
            "b1n",
            "Lambdan",
            "p",
            "E",
        )
    )
    ex = [
        In == 1,
        p == exact("1/2"),
        rho == 1,
        eta == 0,
        b1n == 0,
        Lamn == 0,
        dM == 0,
        cn == 0,
        exact("-1/2") == E,
        Bn == 0,
        Pn == 0,
        D == 0,
        Rn == 0,
    ]
    with given(In > 0, p > 0, rho > 0, eta >= 0, b1n >= 0, Lamn >= 0, dM >= 0, cn >= 0, example=ex):
        Kn = eta + rho * b1n + Lamn + dM + cn
        with given(
            -1 / (2 * In**2) + rho * Bn - Pn + p**12 * D + Rn == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * Bn <= rho * b1n * p**2,
            -(rho * Bn) <= rho * b1n * p**2,
            Pn <= Lamn * p**2,
            -Pn <= Lamn * p**2,
            p**12 * D <= dM * p**2,
            -(p**12 * D) <= dM * p**2,
            Rn <= cn * p**2,
            -Rn <= cn * p**2,
            example=ex,
        ):
            upper = show(1 / (2 * In**2) - exact("1/2") <= Kn * p**2)
            lower = show(-(1 / (2 * In**2) - exact("1/2")) <= Kn * p**2)
            return upper and lower


# --------------------------------------------------------- 5. thresholds and both conclusions


@theorem
def the_action_threshold_is_positive():
    """pK = 1/(1+80K) is in (0,1], and p <= pK gives Kp^2 <= 1/80 <= 1/4."""
    K = unknown("K")
    with given(K >= 0, 1 + 80 * K > 0, example=[K == 1]):
        pK = 1 / (1 + 80 * K)
        return show(pK > 0) and show(pK <= 1) and show(80 * K * pK**2 <= 1)


@theorem
def the_action_is_within_one_twentieth():
    """A reciprocal error at most 1/80 gives |y-1| <= 1/20 for every y > 0."""
    y, eps = unknown("y"), unknown("eps")
    ex = [y == 1, eps == 0]
    with (
        given(y > 0, eps >= 0, eps <= exact("1/80"), example=ex),
        given(
            1 / (2 * y**2) - exact("1/2") <= eps,
            -(1 / (2 * y**2) - exact("1/2")) <= eps,
            example=ex,
        ),
    ):
        return show(y - 1 <= exact("1/20")) and show(1 - y <= exact("1/20"))


@theorem
def the_action_is_one_plus_O_p_squared():
    """A reciprocal error eps <= 1/4 gives |y-1| <= 4 eps for every y > 0."""
    y, eps = unknown("y"), unknown("eps")
    ex = [y == 1, eps == 0]
    with (
        given(y > 0, eps >= 0, eps <= exact("1/4"), example=ex),
        given(
            1 / (2 * y**2) - exact("1/2") <= eps,
            -(1 / (2 * y**2) - exact("1/2")) <= eps,
            example=ex,
        ),
    ):
        return show(y - 1 <= 4 * eps) and show(1 - y <= 4 * eps)


@theorem
def the_infinity_action_has_both_bounds():
    """The infinity route needs only the energy band and its own threshold."""
    Iinf, E, eta, p = unknown("Iinf"), unknown("E"), unknown("eta"), unknown("p")
    ex = [Iinf == 1, exact("-1/2") == E, eta == 0, p == exact("1/100")]
    with (
        given(Iinf > 0, eta >= 0, p > 0, p * (1 + 80 * eta) <= 1, example=ex),
        given(
            -1 / (2 * Iinf**2) == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            example=ex,
        ),
    ):
        close = show(Iinf - 1 <= exact("1/20")) and show(1 - Iinf <= exact("1/20"))
        asymptotic = show(Iinf - 1 <= 4 * eta * p**2) and show(1 - Iinf <= 4 * eta * p**2)
        return close and asymptotic


# Prints:
#
#     separate physical and normal-form routes give both O(p^2) and 1/20 bounds
#
@main
def summary():
    print("separate physical and normal-form routes give both O(p^2) and 1/20 bounds")
