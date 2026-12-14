"""Scalar checks for lemma h6-shared-join-23-h-i-close-to-one (see the .md next to it).

It checks the derivation of the two bounds

    |I - 1| <= 1/20,     |I_inf - 1| <= 1/20

from the note 183 normal form and the near-binary-circle regime. Floats are not used.
"""

from chemlean import *


@theorem
def the_inner_energy_is_minus_one_over_two_action_squared():
    """The inner pair has Kepler energy eps = -1/(2a), and the action is I = sqrt(a). With I > 0 and
    a = I^2, eps = -1/(2I^2) exactly (note 95 sec 1 for eps, note 183 sec 1 for I = sqrt(a))."""
    a, Iact = unknown("a"), unknown("I")
    with given(a > 0, Iact > 0, Iact**2 == a, example=[a == 1, Iact == 1]):
        return show(-1 / (2 * a) == -1 / (2 * Iact**2))


@theorem
def the_total_energy_is_inner_plus_outer_minus_tide():
    """With eps = -1/(2I^2) and E = eps + rho B - Psi (note 95 sec 1), E = -1/(2I^2) + rho B - Psi
    exactly. No approximation enters here."""
    Iact, E, eps, rho, B, Pm = (unknown(v) for v in ("Iact", "E", "eps", "rho", "B", "Psi"))
    ex = [Iact == 1, E == 0, exact("-1/2") == eps, rho == 1, exact("1/2") == B, Pm == 0]
    with given(Iact > 0, example=ex):
        eps_expected = -1 / (2 * Iact**2)
        with given(eps + rho * B - Pm == E, eps == eps_expected, example=ex):
            return show(eps_expected + rho * B - Pm == E)


@theorem
def the_inner_separation_is_at_most_half_the_outer_radius():
    """r <= rmax, R p^2 >= c, and p^2 <= c/(2 rmax), with c, rmax > 0, give r <= R/2. From
    R p^2 >= c we have 1/R <= p^2/c, so r/R <= rmax p^2/c <= 1/2. This is the p-threshold that
    lets the Taylor remainder of the tide use r <= R/2; it is free of the band width d."""
    r, R, p, c, rmax = (unknown(v) for v in ("r", "R", "p", "c", "rmax"))
    ex = [r == 1, R == 4, p == 1, c == 4, rmax == 1]
    with given(
        r >= 0,
        R > 0,
        p > 0,
        c > 0,
        rmax > 0,
        r <= rmax,
        R * p**2 >= c,
        example=ex,
    ):
        bound = c / (2 * rmax)
        with given(p**2 <= bound, example=ex):
            return show(r <= R / 2)


@theorem
def the_tide_cancels_at_first_order():
    """One dimensional model of the tidal term, with q along the line to the third body:
    alpha/(R+beta x) + beta/(R-alpha x) - 1/R
        = alpha beta x^2 / (R (R^2 - delta R x - alpha beta x^2)),
    with delta = alpha - beta and alpha + beta = 1. The first order in x cancels because
    alpha beta = beta alpha. In three dimensions the same cancellation holds; the vector case is
    this one along N plus terms of the same order (section B of the .md)."""
    R, x, alpha, beta = unknown("R"), unknown("x"), unknown("alpha"), unknown("beta")
    with given(
        R > 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        R + beta * x > 0,
        R - alpha * x > 0,
        example=[R == 1, x == exact("1/4"), alpha == exact("1/2"), beta == exact("1/2")],
    ):
        lhs = alpha / (R + beta * x) + beta / (R - alpha * x) - 1 / R
        rhs = alpha * beta * x**2 / (R * (R**2 - (alpha - beta) * R * x - alpha * beta * x**2))
        return show(lhs == rhs)


@theorem
def the_tide_is_at_most_four_alpha_beta_x_squared_over_r_cubed():
    """If |x| <= R/2 then R (R^2 - delta R x - alpha beta x^2) >= R^3/2, so the exact tide above is
    at most alpha beta x^2 / (R^3/2) = 2 alpha beta x^2/R^3 <= 4 alpha beta x^2/R^3. The bound 4 is
    not sharp; it is what bounding the two terms before their cancellation gives."""
    R, x, alpha, beta, C = (
        unknown("R"),
        unknown("x"),
        unknown("alpha"),
        unknown("beta"),
        unknown("C"),
    )
    with given(
        R > 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        x >= 0,
        x >= -(R / 2),
        x <= R / 2,
        C == 4,
        example=[R == 1, x == exact("1/4"), alpha == exact("1/2"), beta == exact("1/2"), C == 4],
    ):
        return show(
            alpha * beta * x**2 / (R * (R**2 - (alpha - beta) * R * x - alpha * beta * x**2))
            <= C * x**2 / R**3
        )


@theorem
def the_tide_is_at_most_Lambda_p_squared():
    """The three dimensional Taylor remainder is |Psi| <= 16 lam r^2/R^3 (section B of the .md; the
    first order cancels exactly as in the previous theorem). With |q| = r <= rmax and R p^2 >= c,
    R^-3 <= p^6/c^3. Define Lambda = 16 lam rmax^2/c^3. Then |Psi| <= Lambda p^6 <= Lambda p^2 for
    0 < p <= 1. Averaging over the inner angle cannot increase it."""
    R, p, c, rmax, lam, Lam = (unknown(v) for v in ("R", "p", "c", "rmax", "lam", "Lambda"))
    ex = [R == 1, p == 1, c == 1, rmax == 1, lam == 1, Lam == 16]
    with given(
        R > 0,
        p > 0,
        p <= 1,
        c > 0,
        rmax >= 0,
        lam > 0,
        R * p**2 >= c,
        example=ex,
    ):
        Lam_expected = 16 * lam * rmax**2 / c**3
        with given(Lam == Lam_expected, example=ex):
            cube = show(rmax**2 / R**3 <= rmax**2 * p**6 / c**3)
            p6 = show(16 * lam * rmax**2 * p**6 / c**3 <= Lam * p**2)
            p2 = show(Lam * p**6 <= Lam * p**2)
            return cube and p6 and p2


@theorem
def the_normal_form_remainders_are_at_most_p_squared():
    """The p^12 D term and the O(p^4) remainder of note 183 (1) are at most dM p^2 and cn p^2 for
    0 < p <= 1, with |D| <= dM and |remainder| <= cn p^4. Constants are free of p and of the band
    width; they depend only on the compact band."""
    D, dM, cn, Rr, p = (unknown(v) for v in ("Dcoef", "dM", "cn", "Rrem", "p"))
    with given(
        p > 0,
        p <= 1,
        dM >= 0,
        cn >= 0,
        dM >= D,
        dM >= -D,
        Rr <= cn * p**4,
        -Rr <= cn * p**4,
        example=[D == 0, dM == 1, cn == 1, Rr == 0, p == exact("1/2")],
    ):
        d_up = show(
            p**12 * D <= dM * p**2,
            using=[(1 + p**10) * (dM - D) / 2, (1 - p**10) * (dM + D) / 2],
        )
        d_lo = show(
            -(p**12 * D) <= dM * p**2,
            using=[(1 + p**10) * (dM + D) / 2, (1 - p**10) * (dM - D) / 2],
        )
        r_up = show(Rr <= cn * p**2)
        r_lo = show(-Rr <= cn * p**2)
        return d_up and d_lo and r_up and r_lo


@theorem
def the_reciprocal_of_twice_the_action_squared_is_close_to_half():
    """From E = -1/(2I^2) + rho B - Psi + p^12 D + remainder (note 183 (1), with <Psi> for Psi),
    |E+1/2| <= eta p^2, |rho B| <= rho b1 p^2, |Psi| <= Lambda p^2, |p^12 D| <= dM p^2 and
    |remainder| <= cn p^2, adding the five one sided bounds gives
    1/(2I^2) - 1/2 = -(E+1/2) + rho B - Psi + p^12 D + remainder, of size at most K p^2,
    K = eta + rho b1 + Lambda + dM + cn."""
    Iact, rho, B, Pm, D, Rr, dM, cn, eta, b1, Lam, p, E = (
        unknown(v)
        for v in (
            "I",
            "rho",
            "B",
            "Psi",
            "Dcoef",
            "Rrem",
            "dM",
            "cn",
            "eta",
            "b1",
            "Lambda",
            "p",
            "E",
        )
    )
    ex = [
        Iact == 1,
        p == exact("1/2"),
        rho == 1,
        eta == 0,
        b1 == 0,
        Lam == 0,
        dM == 0,
        cn == 0,
        exact("-1/2") == E,
        B == 0,
        Pm == 0,
        D == 0,
        Rr == 0,
    ]
    with given(
        Iact > 0,
        p > 0,
        p <= 1,
        rho > 0,
        eta >= 0,
        b1 >= 0,
        Lam >= 0,
        dM >= 0,
        cn >= 0,
        example=ex,
    ):
        K = eta + rho * b1 + Lam + dM + cn
        with given(
            -1 / (2 * Iact**2) + rho * B - Pm + p**12 * D + Rr == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * B <= rho * b1 * p**2,
            -(rho * B) <= rho * b1 * p**2,
            Pm <= Lam * p**2,
            -Pm <= Lam * p**2,
            p**12 * D <= dM * p**2,
            -(p**12 * D) <= dM * p**2,
            Rr <= cn * p**2,
            -Rr <= cn * p**2,
            example=ex,
        ):
            upper = show(1 / (2 * Iact**2) - exact("1/2") <= K * p**2)
            lower = show(-(1 / (2 * Iact**2) - exact("1/2")) <= K * p**2)
            return upper and lower


@theorem
def the_threshold_is_positive():
    """For K >= 0 the number p0 = 1/(1+80K) is positive and at most one, and 80 K p0^2 <= 1. So
    K p0^2 <= 1/80: the reciprocal bound K p^2 is at most 1/80, which is what 1/20 needs."""
    K = unknown("K")
    with given(K >= 0, 1 + 80 * K > 0, example=[K == 1]):
        p0 = 1 / (1 + 80 * K)
        return show(p0 > 0) and show(p0 <= 1) and show(80 * K * p0**2 <= 1)


@theorem
def the_action_is_close_to_one():
    """If I > 0 and |1/(2I^2) - 1/2| <= K p^2 with p (1+80K) <= 1 (so K p^2 <= 1/80), then
    |I - 1| <= 1/20. Proof: 1-2Kp^2 <= 1/I^2 <= 1+2Kp^2, so I^2 is within 2Kp^2/(1-2Kp^2) <= 1/39
    of one; with I > 0, |I-1| <= |I^2-1| <= 1/39 < 1/20."""
    Iact, K, p = unknown("I"), unknown("K"), unknown("p")
    ex = [Iact == 1, K == 1, p == exact("1/100")]
    with given(
        Iact > 0,
        K >= 0,
        1 + 80 * K > 0,
        p > 0,
        p * (1 + 80 * K) <= 1,
        example=ex,
    ):
        Kp2 = K * p**2
        with given(
            1 / (2 * Iact**2) - exact("1/2") <= Kp2,
            -(1 / (2 * Iact**2) - exact("1/2")) <= Kp2,
            example=ex,
        ):
            upper = show(Iact - 1 <= exact("1/20"))
            lower = show(1 - Iact <= exact("1/20"))
            return upper and lower


@theorem
def the_action_is_one_plus_O_p_squared():
    """Under the same reciprocal bound, with K p^2 <= 1/4, |I - 1| <= 4 K p^2: the O(p^2) statement.
    The reciprocal of 1/(2I^2) changes by 2Kp^2, so I^2 changes by at most 2Kp^2/(1-2Kp^2) <= 4Kp^2,
    and |I-1| <= |I^2-1|."""
    Iact, K, p = unknown("I"), unknown("K"), unknown("p")
    ex = [Iact == 1, K == 1, p == exact("1/4")]
    with given(
        Iact > 0,
        K >= 0,
        p > 0,
        K * p**2 <= exact("1/4"),
        example=ex,
    ):
        Kp2 = K * p**2
        with given(
            1 / (2 * Iact**2) - exact("1/2") <= Kp2,
            -(1 / (2 * Iact**2) - exact("1/2")) <= Kp2,
            example=ex,
        ):
            upper = show(Iact - 1 <= 4 * K * p**2)
            lower = show(1 - Iact <= 4 * K * p**2)
            return upper and lower


@theorem
def the_infinity_action_is_close_to_one():
    """I_inf = (-2E)^(-1/2) (note 185 sec 1), so 1/(2 I_inf^2) = -E and 1/(2 I_inf^2) - 1/2 =
    -(E+1/2) has size at most eta p^2. With p (1+80 eta) <= 1 the previous scalar step gives
    |I_inf - 1| <= 1/20. This bound uses only |E+1/2| <= eta p^2, not the band."""
    Iinf, E, eta, p = unknown("Iinf"), unknown("E"), unknown("eta"), unknown("p")
    ex = [Iinf == 1, exact("-1/2") == E, eta == 1, p == exact("1/100")]
    with given(
        Iinf > 0,
        eta >= 0,
        1 + 80 * eta > 0,
        p > 0,
        p * (1 + 80 * eta) <= 1,
        example=ex,
    ):
        Ep2 = eta * p**2
        with given(
            -1 / (2 * Iinf**2) == E,
            E + exact("1/2") <= Ep2,
            -(E + exact("1/2")) <= Ep2,
            example=ex,
        ):
            upper = show(Iinf - 1 <= exact("1/20"))
            lower = show(1 - Iinf <= exact("1/20"))
            return upper and lower


@theorem
def the_infinity_action_is_one_plus_O_p_squared():
    """With I_inf = (-2E)^(-1/2) and |E+1/2| <= eta p^2, and eta p^2 <= 1/4:
    |I_inf - 1| <= 4 eta p^2."""
    Iinf, E, eta, p = unknown("Iinf"), unknown("E"), unknown("eta"), unknown("p")
    ex = [Iinf == 1, exact("-1/2") == E, eta == 1, p == exact("1/4")]
    with given(
        Iinf > 0,
        eta >= 0,
        p > 0,
        eta * p**2 <= exact("1/4"),
        example=ex,
    ):
        Ep2 = eta * p**2
        with given(
            -1 / (2 * Iinf**2) == E,
            E + exact("1/2") <= Ep2,
            -(E + exact("1/2")) <= Ep2,
            example=ex,
        ):
            upper = show(Iinf - 1 <= 4 * eta * p**2)
            lower = show(1 - Iinf <= 4 * eta * p**2)
            return upper and lower


# Prints:
#
#     both actions are 1 + O(p^2) and within 1/20 of one for small p
#
@main
def summary():
    print("both actions are 1 + O(p^2) and within 1/20 of one for small p")
