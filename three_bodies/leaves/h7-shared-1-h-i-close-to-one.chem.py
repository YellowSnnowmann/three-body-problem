"""Scalar and algebraic checks for the synthesized lemma h7-shared-1-h-i-close-to-one (see the
.md next to it). It synthesizes attempts a1, a2 and a3.

It checks the two bounds

    |I - 1| <= 1/20,     |I_inf - 1| <= 1/20,

and their `O(p^2)` forms, for the inner action `I` of the note 185 section 1 coordinates (the
changed action the consumer uses) and for the action at infinity `I_inf = (-2E)^(-1/2)`. The
physical inner action `I_phys = sqrt(a)` is checked on a second, exact route that uses no normal
form. Floats are not used; every number is exact.

The only non-algebraic input is the note 183/185 normal-form energy identity with its remainder
and mean-tide sizes, which is an explicit hypothesis (N3) of the changed-action theorems below;
see section "What is joined by reading" of the .md. The physical tide bound is exact algebra, not
a Taylor remainder.
"""

from chemlean import *

# ------------------------------------------------- 1. the exact physical inner-energy identity


@theorem
def the_physical_inner_energy_is_minus_one_over_two_action_squared():
    """The inner pair has Kepler energy eps = |u|^2/2 - 1/r = -1/(2a) for an ellipse of semimajor
    axis a (note 95 section 1 for eps). The physical inner action is I_phys = sqrt(a), so a = I^2
    and eps = -1/(2I^2) exactly. No approximation enters."""
    a, Iact = unknown("a"), unknown("Iphys")
    with given(a > 0, Iact > 0, Iact**2 == a, example=[a == 1, Iact == 1]):
        return show(-1 / (2 * a) == -1 / (2 * Iact**2))


@theorem
def the_physical_total_energy_is_inner_plus_outer_minus_tide():
    """Note 95 section 1 defines the conserved total energy by E = eps + rho B - Psi. With
    eps = -1/(2 I_phys^2) this gives E = -1/(2 I_phys^2) + rho B - Psi exactly, for the physical
    inner action. This is a definition, not the note 183 normal form."""
    Iact, E, eps, rho, B, Pm = (unknown(v) for v in ("Iphys", "E", "eps", "rho", "B", "Psi"))
    ex = [Iact == 1, E == 0, eps == exact("-1/2"), rho == 1, exact("1/2") == B, Pm == 0]
    with given(Iact > 0, example=ex):
        eps_expected = -1 / (2 * Iact**2)
        with given(eps + rho * B - Pm == E, eps == eps_expected, example=ex):
            return show(eps_expected + rho * B - Pm == E)


# ------------------------------------------------- 2. the tide, from its definition


@theorem
def the_first_order_tide_terms_cancel():
    """Write f(s) = 1/|Y + s q|. Then f(beta) = f(0) + beta f'(0) + e1 and
    f(-alpha) = f(0) - alpha f'(0) + e2. The tidal bracket is
        alpha f(beta) + beta f(-alpha) - f(0).
    With alpha + beta = 1, the f(0) terms cancel and the first-order terms cancel because
    alpha beta = beta alpha, leaving alpha e1 + beta e2. This is the exact cancellation; the
    remainder bounds are in the .md (section B)."""
    alpha, beta, f0, d, e1, e2 = (
        unknown("alpha"),
        unknown("beta"),
        unknown("f0"),
        unknown("df"),
        unknown("e1"),
        unknown("e2"),
    )
    ex = [alpha == exact("1/2"), beta == exact("1/2"), f0 == 1, d == 0, e1 == 0, e2 == 0]
    with given(alpha + beta == 1, example=ex):
        lhs = alpha * (f0 + beta * d + e1) + beta * (f0 - alpha * d + e2) - f0
        rhs = alpha * e1 + beta * e2
        return show(lhs == rhs)


@theorem
def the_inverse_distance_difference_is_small():
    """For A > 0, R > 0, r >= 0 with A >= R/2 and |R - A| <= (4 beta + beta^2) r,
    |1/A - 1/R| = |R - A|/(A R) <= (4 beta + beta^2) r / (R^2/2) = (8 beta + 2 beta^2) r/R^2.
    This is the exact algebraic replacement for a Taylor remainder: no derivative, no analysis
    base. The hypothesis A >= R/2 holds for A = |Y + beta q| when r <= R/2."""
    A, R, r, beta = unknown("A"), unknown("R"), unknown("r"), unknown("beta")
    ex = [A == 1, R == 1, r == 0, beta == exact("1/2")]
    with given(
        A > 0,
        R > 0,
        r >= 0,
        beta > 0,
        A >= R / 2,
        (4 * beta + beta**2) * r >= R - A,
        (4 * beta + beta**2) * r >= A - R,
        example=ex,
    ):
        upper = show((8 * beta + 2 * beta**2) * r / R**2 >= 1 / A - 1 / R)
        lower = show((8 * beta + 2 * beta**2) * r / R**2 >= -(1 / A - 1 / R))
        return upper and lower


@theorem
def the_tide_is_at_most_Lambda_p_squared():
    """The exact tide is Psi = lam [alpha/A + beta/B - 1/R] with A = |Y + beta q|, B = |Y - alpha q|
    and alpha + beta = 1. With r = |q| <= R/2, both A and B are at least R/2, and the difference
    of squares gives |R - A| <= (4 beta + beta^2) r and |R - B| <= (4 alpha + alpha^2) r
    (section B of the .md). Hence, by the previous theorem,
        |alpha/A + beta/B - 1/R| <= [16 alpha beta + 2 alpha beta(alpha + beta)] r/R^2
                                   = 18 alpha beta r/R^2.
    With r <= rmax and R p^2 >= c, r/R^2 <= rmax p^4/c^2, so
    |Psi| <= Lambda p^4 <= Lambda p^2 for 0 < p <= 1, Lambda = 18 alpha beta lam rmax/c^2.
    The mean over the inner angle satisfies |<Psi>| <= sup |Psi| <= Lambda p^2."""
    alpha, beta, lam, r, R, p, c, rmax, Lam, Psi = (
        unknown("alpha"),
        unknown("beta"),
        unknown("lam"),
        unknown("r"),
        unknown("R"),
        unknown("p"),
        unknown("c"),
        unknown("rmax"),
        unknown("Lambda"),
        unknown("Psi"),
    )
    dA, dB = unknown("dA"), unknown("dB")
    ex = [
        alpha == exact("1/2"),
        beta == exact("1/2"),
        lam == 1,
        r == 1,
        R == 1,
        p == 1,
        c == 1,
        rmax == 1,
        Lam == exact("9/2"),
        Psi == 0,
        dA == 0,
        dB == 0,
    ]
    with given(
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        lam > 0,
        r >= 0,
        r <= rmax,
        R > 0,
        p > 0,
        p <= 1,
        c > 0,
        R * p**2 >= c,
        example=ex,
    ):
        Lam_expected = 18 * alpha * beta * lam * rmax / c**2
        r_claim = r / R**2 <= rmax * p**4 / c**2
        p4_claim = Lam * p**4 <= Lam * p**2
        dA_claim = dA <= (8 * beta + 2 * beta**2) * r / R**2
        dA_lo = -dA <= (8 * beta + 2 * beta**2) * r / R**2
        dB_claim = dB <= (8 * alpha + 2 * alpha**2) * r / R**2
        dB_lo = -dB <= (8 * alpha + 2 * alpha**2) * r / R**2
        combo_claim = alpha * dA + beta * dB <= 18 * alpha * beta * r / R**2
        combo_lo = -(alpha * dA + beta * dB) <= 18 * alpha * beta * r / R**2
        step_claim = 18 * alpha * beta * lam * r / R**2 <= Lam * p**2
        with given(Lam == Lam_expected, example=ex):
            rstep = show(r_claim)
            p4 = show(p4_claim)
        with given(
            Lam == Lam_expected,
            dA_claim,
            dA_lo,
            dB_claim,
            dB_lo,
            r_claim,
            p4_claim,
            example=ex,
        ):
            combo = show(combo_claim)
            combo2 = show(combo_lo)
            step = show(step_claim)
        with given(
            Psi == lam * (alpha * dA + beta * dB),
            combo_claim,
            combo_lo,
            step_claim,
            example=ex,
        ):
            upper = show(Psi <= Lam * p**2)
            lower = show(-Psi <= Lam * p**2)
            return rstep and p4 and combo and combo2 and step and upper and lower


# ------------------------------------------------- 3. the normal-form remainder bounds


@theorem
def the_normal_form_remainders_are_at_most_p_squared():
    """In note 183 (1), E = -1/(2I^2) + rho B - <Psi> + p^12 D + R_nf, the coefficient D is
    bounded on the compact band, |D| <= dM, and the remainder is O(p^n) for any fixed n; take
    n = 4, |R_nf| <= cn p^4. For 0 < p <= 1, |p^12 D| <= dM p^2 and |R_nf| <= cn p^2. All
    constants are free of p and of the band width."""
    D, dM, cn, Rr, p = (unknown(v) for v in ("Dcoef", "dM", "cn", "Rnf", "p"))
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
            p**12 * D <= dM * p**2, using=[(1 + p**10) * (dM - D) / 2, (1 - p**10) * (dM + D) / 2]
        )
        d_lo = show(
            -(p**12 * D) <= dM * p**2,
            using=[(1 + p**10) * (dM + D) / 2, (1 - p**10) * (dM - D) / 2],
        )
        r_up = show(Rr <= cn * p**2)
        r_lo = show(-Rr <= cn * p**2)
        return d_up and d_lo and r_up and r_lo


# ------------------------------------------------- 4. the two reciprocal bounds


@theorem
def the_changed_reciprocal_bound():
    """For the action I of the note 185 section 1 coordinates, the source identity is
        E = -1/(2I^2) + rho B - <Psi> + p^12 D + R_nf.
    With |E+1/2| <= eta p^2, |rho B| <= rho b1 p^2, |<Psi>| <= Lambda p^2, |p^12 D| <= dM p^2
    and |R_nf| <= cn p^2, the rearrangement
        1/(2I^2) - 1/2 = -(E+1/2) + rho B - <Psi> + p^12 D + R_nf
    has size at most K p^2, K = eta + rho b1 + Lambda + dM + cn."""
    Iact, rho, B, Pm, D, Rr, dM, cn, eta, b1, Lam, p, E = (
        unknown(v)
        for v in (
            "I",
            "rho",
            "B",
            "Psi",
            "Dcoef",
            "Rnf",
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
        Iact > 0, p > 0, p <= 1, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, dM >= 0, cn >= 0, example=ex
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
def the_physical_reciprocal_bound():
    """On the exact physical route, E = -1/(2 I_phys^2) + rho B - Psi (note 95, no normal form).
    With |E+1/2| <= eta p^2, |rho B| <= rho b1 p^2 and |Psi| <= Lambda p^2,
        1/(2 I_phys^2) - 1/2 = -(E+1/2) + rho B - Psi
    has size at most K_phys p^2, K_phys = eta + rho b1 + Lambda. The normal-form D and remainder
    do not enter. This route proves the same bound for the physical action, so the conclusion is
    not an artifact of the coordinate change."""
    Ip, rho, B, Pm, eta, b1, Lam, p, E = (
        unknown(v) for v in ("Iphys", "rho", "B", "Psi", "eta", "b1", "Lambda", "p", "E")
    )
    ex = [
        Ip == 1,
        p == exact("1/2"),
        rho == 1,
        eta == 0,
        b1 == 0,
        Lam == 0,
        exact("-1/2") == E,
        B == 0,
        Pm == 0,
    ]
    with given(Ip > 0, p > 0, p <= 1, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, example=ex):
        K = eta + rho * b1 + Lam
        with given(
            -1 / (2 * Ip**2) + rho * B - Pm == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * B <= rho * b1 * p**2,
            -(rho * B) <= rho * b1 * p**2,
            Pm <= Lam * p**2,
            -Pm <= Lam * p**2,
            example=ex,
        ):
            upper = show(1 / (2 * Ip**2) - exact("1/2") <= K * p**2)
            lower = show(-(1 / (2 * Ip**2) - exact("1/2")) <= K * p**2)
            return upper and lower


# ------------------------------------------------- 5. the scalar step, every case


@theorem
def the_threshold_is_positive():
    """For K >= 0, the threshold p0 = 1/(1 + 80K) is positive and at most one, and
    80 K p0^2 <= 1. Hence for 0 < p <= p0, K p^2 <= 1/80, which is what 1/20 needs."""
    K = unknown("K")
    with given(K >= 0, 1 + 80 * K > 0, example=[K == 1]):
        p0 = 1 / (1 + 80 * K)
        return show(p0 > 0) and show(p0 <= 1) and show(80 * K * p0**2 <= 1)


@theorem
def the_action_is_within_one_twentieth():
    """If y > 0 and |1/(2y^2) - 1/2| <= eps with 0 <= eps <= 1/80, then |y - 1| <= 1/39 < 1/20.
    Proof: 1 - 2 eps <= 1/y^2 <= 1 + 2 eps; hence |y^2 - 1| <= 2 eps/(1 - 2 eps) <= (1/40)/(39/40)
    = 1/39; and |y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1| for y > 0."""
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
        upper = show(y - 1 <= exact("1/20"))
        lower = show(1 - y <= exact("1/20"))
        return upper and lower


@theorem
def the_action_is_one_plus_O_p_squared():
    """Under the same reciprocal bound with 0 <= eps <= 1/4, |y - 1| <= 4 eps: the O(p^2) form.
    The reciprocal 1/(2y^2) is within 2 eps of 1/2, so y^2 is within 2 eps/(1 - 2 eps) <= 4 eps
    of one, and |y - 1| <= |y^2 - 1|."""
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
        upper = show(y - 1 <= 4 * eps)
        lower = show(1 - y <= 4 * eps)
        return upper and lower


# ------------------------------------------------- 6. the action at infinity


@theorem
def the_infinity_action_is_within_one_twentieth():
    """I_inf = (-2E)^(-1/2) (note 185 section 1), so 1/(2 I_inf^2) = -E and
    1/(2 I_inf^2) - 1/2 = -(E+1/2), of size at most eta p^2. For 0 < p <= p_inf = 1/(1 + 80 eta)
    this is at most 1/80, so |I_inf - 1| <= 1/20. Only |E+1/2| <= eta p^2 is used, not the band."""
    Iinf, E, eta, p = unknown("Iinf"), unknown("E"), unknown("eta"), unknown("p")
    ex = [Iinf == 1, exact("-1/2") == E, eta == 0, p == exact("1/100")]
    with given(Iinf > 0, eta >= 0, p > 0, p * (1 + 80 * eta) <= 1, example=ex):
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
    """With I_inf = (-2E)^(-1/2), |E+1/2| <= eta p^2, and eta p^2 <= 1/4:
    |I_inf - 1| <= 4 eta p^2."""
    Iinf, E, eta, p = unknown("Iinf"), unknown("E"), unknown("eta"), unknown("p")
    ex = [Iinf == 1, exact("-1/2") == E, eta == 0, p == exact("1/4")]
    with given(Iinf > 0, eta >= 0, p > 0, eta * p**2 <= exact("1/4"), example=ex):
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
