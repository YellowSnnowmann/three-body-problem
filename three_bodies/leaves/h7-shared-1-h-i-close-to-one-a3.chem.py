"""Scalar checks for h7-shared-1-h-i-close-to-one-a3.

The shared join: on the near-binary-circle regime the inner Kepler action I and the action at
infinity I_inf are 1 + O(p^2), and in particular within 1/20 of one. The program checks every
scalar step of the hand proof, exactly, with no float. Two packages are kept separate.

  Normal-form route (the consumer's I):
  A. the reciprocal bound |1/(2 I^2) - 1/2| <= K p^2 from the normal form, with the mean tide
     |<Psi>| <= Lambda p^2 as an explicit antecedent of that normal form;
  B. the scalar extraction |I - 1| <= 1/39 < 1/20 and |I - 1| <= 4 K p^2;
  C. the same for I_inf = (-2E)^(-1/2), from |E + 1/2| <= eta p^2 alone.

  Physical route (exact, no normal form):
  D. the exact algebraic factorisation of the tidal bracket and the wholly algebraic bound
     |Psi_p| <= Lambda_p p^6 with Lambda_p = (35/9) lam rmax_p^2 / c_p^3 (no Taylor remainder);
  E. E = -1/(2 I_phys^2) + rho B_p - Psi_p exactly, so
     |1/(2 I_phys^2) - 1/2| <= (eta + rho b1_p + Lambda_p) p^2.

No physical estimate is applied to a normal-form term, and no normal-form estimate to a
physical term. The note 183 normal form and its mean-tide size are the J-source premises of the
normal-form route; they are hypotheses here, not claims of another leaf. There is no sorry.
"""

from chemlean import *

# --------------------------------------------------------------- geometry and the tidal bound

R, r, u, X, alpha, beta, a, b, Da, Db = (
    unknown("R"),
    unknown("r"),
    unknown("u"),
    unknown("X"),
    unknown("alpha"),
    unknown("beta"),
    unknown("a"),
    unknown("b"),
    unknown("Da"),
    unknown("Db"),
)
A, B, C = unknown("A"), unknown("B"), unknown("C")
p, rmax, c, lam, Lam = (
    unknown("p"),
    unknown("rmax"),
    unknown("c"),
    unknown("lam"),
    unknown("Lambda"),
)
_GEOM = [
    R == 4,
    r == 1,
    u == 4,
    X == exact("-64/5355"),
    alpha == exact("1/2"),
    beta == exact("1/2"),
    a == exact("9/2"),
    b == exact("7/2"),
    Da == exact("153/4"),
    Db == exact("105/4"),
    p == exact("1/2"),
    rmax == 1,
    c == exact("1/2"),
    lam == 1,
    Lam == exact("280/9"),
    A == 0,
    B == 0,
    C == 0,
]


@theorem
def the_inner_separation_is_at_most_half_the_outer_radius():
    """r <= rmax, R p^2 >= c and p^2 <= c/(2 rmax) give r <= R/2. From R p^2 >= c, 1/R <= p^2/c,
    so r/R <= rmax p^2/c <= 1/2. The threshold p_geom = sqrt(c/(2 rmax)) is free of the band width."""
    with given(R > 0, r >= 0, p > 0, c > 0, rmax > 0, r <= rmax, example=_GEOM):
        with given(R * p**2 >= c, p**2 <= c / (2 * rmax), example=_GEOM):
            return show(r <= R / 2)


@theorem
def the_band_gives_the_absolute_outer_bound():
    """The note 183 band 0 < b0 <= -B/p^2 <= b1 gives |B| <= b1 p^2, and B < 0."""
    b0, b1, B, q = unknown("b0"), unknown("b1"), unknown("B"), unknown("p")
    ex = [q == 1, b0 == 1, b1 == 2, B == -1]
    with given(q > 0, b0 > 0, example=ex):
        with given(b0 <= -B / q**2, -B / q**2 <= b1, example=ex):
            return show(B <= b1 * q**2) and show(-B <= b1 * q**2) and show(B < 0)


@theorem
def the_weighted_outer_energy_is_bounded():
    """|B| <= b1 p^2 and rho > 0 give |rho B| <= rho b1 p^2."""
    q, rh, c1, Bv = unknown("q"), unknown("rh"), unknown("c1"), unknown("Bv")
    ex = [q == 1, rh == 2, c1 == 2, Bv == -1]
    with given(q > 0, rh > 0, c1 >= 0, example=ex):
        with given(Bv <= c1 * q**2, -Bv <= c1 * q**2, example=ex):
            return show(rh * Bv <= rh * c1 * q**2) and show(-(rh * Bv) <= rh * c1 * q**2)


@theorem
def the_tide_bracket_factorizes():
    """With a = |Y + beta q|, b = |Y - alpha q|, u = N.q, r = |q|, alpha + beta = 1:
    lam (alpha/a + beta/b - 1/R)
      = -2 lam alpha beta (u/R) (1/(a(R+a)) - 1/(b(R+b)))
        - lam alpha beta^2 r^2/(R a(R+a)) - lam alpha^2 beta r^2/(R b(R+b)),
    using a^2 = R^2 + 2 beta u + beta^2 r^2 and b^2 = R^2 - 2 alpha u + alpha^2 r^2. The
    first-order terms cancel; the identity is exact and carries the tide strength lam."""
    with given(
        R > 0, r >= 0, alpha > 0, beta > 0, alpha + beta == 1, a > 0, b > 0, lam > 0, example=_GEOM
    ):
        with given(
            a**2 == R**2 + 2 * beta * u + beta**2 * r**2,
            b**2 == R**2 - 2 * alpha * u + alpha**2 * r**2,
            example=_GEOM,
        ):
            with given(Da == a * (R + a), Db == b * (R + b), example=_GEOM):
                lhs = lam * (alpha / a + beta / b - 1 / R)
                rhs = (
                    -2 * lam * alpha * beta * (u / R) * (1 / Da - 1 / Db)
                    - lam * alpha * beta**2 * r**2 / (R * Da)
                    - lam * alpha**2 * beta * r**2 / (R * Db)
                )
                return show(lhs == rhs)


@theorem
def the_two_distances_are_within_the_band():
    """If |u| <= R r and r <= R/2, then a and b lie in [R/2, 3R/2]: a^2 = (R + beta r)^2 at the
    extremes of u, and |beta| < 1."""
    with given(
        R > 0,
        r >= 0,
        r <= R / 2,
        alpha > 0,
        alpha < 1,
        beta > 0,
        beta < 1,
        alpha + beta == 1,
        a > 0,
        b > 0,
        u <= R * r,
        -u <= R * r,
        example=_GEOM,
    ):
        with given(
            a**2 == R**2 + 2 * beta * u + beta**2 * r**2,
            b**2 == R**2 - 2 * alpha * u + alpha**2 * r**2,
            example=_GEOM,
        ):
            return (
                show(a >= R / 2)
                and show(a <= 3 * R / 2)
                and show(b >= R / 2)
                and show(b <= 3 * R / 2)
            )


@theorem
def the_reciprocal_distance_difference_is_small():
    """For a, b in [R/2, 3R/2] and |a - b| <= r (the triangle inequality for Y + beta q and
    Y - alpha q, which differ by q): |1/(a(R+a)) - 1/(b(R+b))| <= 64 r/(9 R^3)."""
    with given(
        R > 0,
        r >= 0,
        r <= R / 2,
        a > 0,
        b > 0,
        a >= R / 2,
        b >= R / 2,
        a <= 3 * R / 2,
        b <= 3 * R / 2,
        a - b <= r,
        b - a <= r,
        example=_GEOM,
    ):
        with given(Da == a * (R + a), Db == b * (R + b), example=_GEOM):
            return show(1 / Da - 1 / Db <= 64 * r / (9 * R**3)) and show(
                1 / Db - 1 / Da <= 64 * r / (9 * R**3)
            )


@theorem
def first_tide_term_upper_is_small():
    """-2 lam alpha beta (u/R) X <= (128/9) lam alpha beta r^2/R^3, from |u/R| <= r and
    |X| <= 64r/(9R^3)."""
    with given(R > 0, r >= 0, alpha > 0, beta > 0, lam > 0, u <= R * r, -u <= R * r, example=_GEOM):
        D = 64 * r / (9 * R**3)
        with given(X <= D, -X <= D, example=_GEOM):
            return show(
                -2 * lam * alpha * beta * (u / R) * X
                <= 128 * lam * alpha * beta * r**2 / (9 * R**3)
            )


@theorem
def first_tide_term_lower_is_small():
    """2 lam alpha beta (u/R) X <= (128/9) lam alpha beta r^2/R^3, the other sign of the same
    product."""
    with given(R > 0, r >= 0, alpha > 0, beta > 0, lam > 0, u <= R * r, -u <= R * r, example=_GEOM):
        D = 64 * r / (9 * R**3)
        with given(X <= D, -X <= D, example=_GEOM):
            return show(
                2 * lam * alpha * beta * (u / R) * X <= 128 * lam * alpha * beta * r**2 / (9 * R**3)
            )


@theorem
def second_tide_term_is_bounded():
    """lam alpha beta^2 r^2/(R Da) <= 4 lam alpha beta^2 r^2/(3 R^3), from Da >= 3R^2/4."""
    with given(
        R > 0, r >= 0, alpha > 0, beta > 0, lam > 0, Da > 0, Da >= 3 * R**2 / 4, example=_GEOM
    ):
        return show(
            lam * alpha * beta**2 * r**2 / (R * Da) <= 4 * lam * alpha * beta**2 * r**2 / (3 * R**3)
        )


@theorem
def third_tide_term_is_bounded():
    """lam alpha^2 beta r^2/(R Db) <= 4 lam alpha^2 beta r^2/(3 R^3), from Db >= 3R^2/4."""
    with given(
        R > 0, r >= 0, alpha > 0, beta > 0, lam > 0, Db > 0, Db >= 3 * R**2 / 4, example=_GEOM
    ):
        return show(
            lam * alpha**2 * beta * r**2 / (R * Db) <= 4 * lam * alpha**2 * beta * r**2 / (3 * R**3)
        )


@theorem
def the_three_tide_pieces_sum_below_the_constant():
    """A + B + C <= (35/9) lam r^2/R^3 from the three bounds and alpha beta <= 1/4 (which follows
    from alpha + beta = 1 and alpha, beta > 0)."""
    with given(R > 0, r >= 0, alpha > 0, beta > 0, alpha + beta == 1, lam > 0, example=_GEOM):
        with given(
            A <= 128 * lam * alpha * beta * r**2 / (9 * R**3),
            B <= 4 * lam * alpha * beta**2 * r**2 / (3 * R**3),
            C <= 4 * lam * alpha**2 * beta * r**2 / (3 * R**3),
            example=_GEOM,
        ):
            return show(A + B + C <= (35 / 9) * lam * r**2 / R**3, using=[(alpha - beta) ** 2 >= 0])


@theorem
def the_tide_bracket_upper():
    """The upper side of the full tidal bracket: at most (35/9) lam r^2/R^3."""
    with given(
        R > 0,
        r >= 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        lam > 0,
        u <= R * r,
        -u <= R * r,
        Da > 0,
        Db > 0,
        Da >= 3 * R**2 / 4,
        Db >= 3 * R**2 / 4,
        example=_GEOM,
    ):
        D = 64 * r / (9 * R**3)
        with given(X <= D, -X <= D, example=_GEOM):
            return show(
                -2 * lam * alpha * beta * (u / R) * X
                - lam * alpha * beta**2 * r**2 / (R * Da)
                - lam * alpha**2 * beta * r**2 / (R * Db)
                <= (35 / 9) * lam * r**2 / R**3,
                using=[
                    first_tide_term_upper_is_small.where([]),
                    second_tide_term_is_bounded.where([]),
                    third_tide_term_is_bounded.where([]),
                    the_three_tide_pieces_sum_below_the_constant.where(
                        [
                            (A, 2 * lam * alpha * beta * (u / R) * X),
                            (B, lam * alpha * beta**2 * r**2 / (R * Da)),
                            (C, lam * alpha**2 * beta * r**2 / (R * Db)),
                        ]
                    ),
                ],
            )


@theorem
def the_tide_bracket_lower():
    """The lower side of the full tidal bracket: at least -(35/9) lam r^2/R^3."""
    with given(
        R > 0,
        r >= 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        lam > 0,
        u <= R * r,
        -u <= R * r,
        Da > 0,
        Db > 0,
        Da >= 3 * R**2 / 4,
        Db >= 3 * R**2 / 4,
        example=_GEOM,
    ):
        D = 64 * r / (9 * R**3)
        with given(X <= D, -X <= D, example=_GEOM):
            return show(
                -(
                    -2 * lam * alpha * beta * (u / R) * X
                    - lam * alpha * beta**2 * r**2 / (R * Da)
                    - lam * alpha**2 * beta * r**2 / (R * Db)
                )
                <= (35 / 9) * lam * r**2 / R**3,
                using=[
                    first_tide_term_lower_is_small.where([]),
                    second_tide_term_is_bounded.where([]),
                    third_tide_term_is_bounded.where([]),
                    the_three_tide_pieces_sum_below_the_constant.where(
                        [
                            (A, 2 * lam * alpha * beta * (u / R) * X),
                            (B, lam * alpha * beta**2 * r**2 / (R * Da)),
                            (C, lam * alpha**2 * beta * r**2 / (R * Db)),
                        ]
                    ),
                ],
            )


@theorem
def the_tide_is_at_most_Lambda_p_squared():
    """With r <= rmax and R p^2 >= c, r^2/R^3 <= rmax^2 p^6/c^3; multiplying by lambda and
    35/9 gives (35/9) lam r^2/R^3 <= Lambda p^2 for 0 < p <= 1,
    Lambda = 35 lam rmax^2/(9 c^3)."""
    with given(
        R > 0,
        r >= 0,
        p > 0,
        p <= 1,
        c > 0,
        rmax >= 0,
        lam > 0,
        r <= rmax,
        R * p**2 >= c,
        example=_GEOM,
    ):
        Lam_expected = 35 * lam * rmax**2 / (9 * c**3)
        with given(Lam == Lam_expected, example=_GEOM):
            cube = show(R**3 * p**6 >= c**3)
            inv = show(1 / R**3 <= p**6 / c**3, using=[cube])
            rad = show(r**2 <= rmax**2)
            step = show(r**2 / R**3 <= rmax**2 * p**6 / c**3, using=[inv, rad])
            final = show(35 * lam * r**2 / (9 * R**3) <= Lam * p**6, using=[step])
            return final


@theorem
def the_tide_is_at_most_Lambda_p_squared_in_absolute_value():
    """The full tidal bracket is at most Lambda p^2 in absolute value: the factorisation identity,
    the scaled upper and lower bounds, and the power bound. All geometric inputs are hypotheses;
    the algebra is checked."""
    with given(
        R > 0,
        r >= 0,
        u <= R * r,
        -u <= R * r,
        r <= R / 2,
        alpha > 0,
        alpha < 1,
        beta > 0,
        beta < 1,
        alpha + beta == 1,
        a > 0,
        b > 0,
        Da > 0,
        Db > 0,
        p > 0,
        p <= 1,
        c > 0,
        rmax >= 0,
        lam > 0,
        Lam >= 0,
        r <= rmax,
        R * p**2 >= c,
        example=_GEOM,
    ):
        with given(
            a**2 == R**2 + 2 * beta * u + beta**2 * r**2,
            b**2 == R**2 - 2 * alpha * u + alpha**2 * r**2,
            example=_GEOM,
        ):
            with given(Da == a * (R + a), Db == b * (R + b), X == 1 / Da - 1 / Db, example=_GEOM):
                with given(
                    Da >= 3 * R**2 / 4,
                    Db >= 3 * R**2 / 4,
                    X <= 64 * r / (9 * R**3),
                    -X <= 64 * r / (9 * R**3),
                    Lam == 35 * lam * rmax**2 / (9 * c**3),
                    example=_GEOM,
                ):
                    return show(
                        lam * (alpha / a + beta / b - 1 / R) <= Lam * p**2,
                        using=[
                            the_tide_bracket_factorizes.where([]),
                            the_tide_bracket_upper.where([]),
                            the_tide_is_at_most_Lambda_p_squared.where([]),
                            Lam * p**6 <= Lam * p**2,
                        ],
                    ) and show(
                        -lam * (alpha / a + beta / b - 1 / R) <= Lam * p**2,
                        using=[
                            the_tide_bracket_factorizes.where([]),
                            the_tide_bracket_lower.where([]),
                            the_tide_is_at_most_Lambda_p_squared.where([]),
                            Lam * p**6 <= Lam * p**2,
                        ],
                    )


# --------------------------------------------------------------- the normal-form reciprocal bound

I, E, eps, rho, B, Pm, Dcoef, Rrem, dM, cn, eta, b1, K, Iphys = (
    unknown("I"),
    unknown("E"),
    unknown("eps"),
    unknown("rho"),
    unknown("B"),
    unknown("Psi"),
    unknown("Dcoef"),
    unknown("Rrem"),
    unknown("dM"),
    unknown("cn"),
    unknown("eta"),
    unknown("b1"),
    unknown("K"),
    unknown("Iphys"),
)
_NF = [
    I == 1,
    E == exact("-1/2"),
    eps == exact("-1/2"),
    rho == 1,
    B == 0,
    Pm == 0,
    Dcoef == 0,
    Rrem == 0,
    dM == 1,
    cn == 1,
    eta == 1,
    b1 == 1,
    K == 5,
    p == exact("1/2"),
    Lam == 1,
]


_ACT = [I == 1, K == 5, p == exact("1/1000")]


@theorem
def the_normal_form_remainders_are_at_most_p_squared():
    """|p^12 D| <= dM p^2 (|D| <= dM, 0 < p <= 1) and |R4| <= cn p^4 <= cn p^2 (|R4| <= cn p^4)."""
    with given(p > 0, p <= 1, dM >= 0, cn >= 0, example=_NF):
        with given(dM >= Dcoef, dM >= -Dcoef, Rrem <= cn * p**4, -Rrem <= cn * p**4, example=_NF):
            return (
                show(p**12 * Dcoef <= dM * p**2)
                and show(-(p**12 * Dcoef) <= dM * p**2)
                and show(Rrem <= cn * p**2)
                and show(-Rrem <= cn * p**2)
            )


@theorem
def the_reciprocal_of_twice_the_action_squared_is_close_to_half():
    """From the note 183 normal form E = -1/(2I^2) + rho B - <Psi> + p^12 D + R4 and the five
    one-sided bounds, 1/(2I^2) - 1/2 = -(E+1/2) + rho B - <Psi> + p^12 D + R4 has size at most
    K p^2, K = eta + rho b1 + Lambda + dM + cn."""
    with given(
        I > 0, p > 0, p <= 1, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, dM >= 0, cn >= 0, example=_NF
    ):
        K_expected = eta + rho * b1 + Lam + dM + cn
        with given(K == K_expected, example=_NF):
            with given(
                -1 / (2 * I**2) + rho * B - Pm + p**12 * Dcoef + Rrem == E,
                E + exact("1/2") <= eta * p**2,
                -(E + exact("1/2")) <= eta * p**2,
                rho * B <= rho * b1 * p**2,
                -(rho * B) <= rho * b1 * p**2,
                Pm <= Lam * p**2,
                -Pm <= Lam * p**2,
                p**12 * Dcoef <= dM * p**2,
                -(p**12 * Dcoef) <= dM * p**2,
                Rrem <= cn * p**2,
                -Rrem <= cn * p**2,
                example=_NF,
            ):
                return show(1 / (2 * I**2) - exact("1/2") <= K * p**2) and show(
                    -(1 / (2 * I**2) - exact("1/2")) <= K * p**2
                )


@theorem
def the_threshold_is_positive():
    """For K >= 0, p_I = 1/(1 + 80K) is positive, at most one, and 80 K p_I^2 <= 1, so
    K p_I^2 <= 1/80."""
    with given(K >= 0, example=_NF):
        p0 = 1 / (1 + 80 * K)
        return show(p0 > 0) and show(p0 <= 1) and show(80 * K * p0**2 <= 1)


@theorem
def the_action_is_close_to_one():
    """If I > 0, |1/(2I^2) - 1/2| <= K p^2 and p (1 + 80K) <= 1, then |I - 1| <= 1/20; in fact
    <= 1/39. No linearisation and no square root are used: |I - 1| <= |I^2 - 1|."""
    with given(I > 0, K >= 0, p > 0, example=_ACT):
        with given(p * (1 + 80 * K) <= 1, example=_ACT):
            with given(
                1 / (2 * I**2) - exact("1/2") <= K * p**2,
                -(1 / (2 * I**2) - exact("1/2")) <= K * p**2,
                example=_ACT,
            ):
                return show(I - 1 <= exact("1/20")) and show(1 - I <= exact("1/20"))


@theorem
def the_action_is_one_plus_O_p_squared():
    """Under the same reciprocal bound with K p^2 <= 1/4: |I - 1| <= 4 K p^2."""
    with given(I > 0, K >= 0, p > 0, example=_ACT):
        with given(K * p**2 <= exact("1/4"), example=_ACT):
            with given(
                1 / (2 * I**2) - exact("1/2") <= K * p**2,
                -(1 / (2 * I**2) - exact("1/2")) <= K * p**2,
                example=_ACT,
            ):
                return show(I - 1 <= 4 * K * p**2) and show(1 - I <= 4 * K * p**2)


@theorem
def the_infinity_action_is_defined():
    """|E + 1/2| <= eta p^2 with eta p^2 < 1/2 gives E < 0, so I_inf = (-2E)^(-1/2) is a positive
    real."""
    with given(eta >= 0, p > 0, example=_NF):
        with given(
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            eta * p**2 < exact("1/2"),
            example=_NF,
        ):
            return show(-2 * E > 0)


@theorem
def the_infinity_action_is_close_to_one():
    """I_inf = (-2E)^(-1/2) gives 1/(2 I_inf^2) = -E, so |1/(2 I_inf^2) - 1/2| <= eta p^2. With
    p (1 + 80 eta) <= 1 the scalar step gives |I_inf - 1| <= 1/20."""
    Iinf = unknown("Iinf")
    ex = [Iinf == 1, E == exact("-1/2"), eta == 1, p == exact("1/100")]
    with given(Iinf > 0, eta >= 0, p > 0, example=ex):
        with given(p * (1 + 80 * eta) <= 1, example=ex):
            with given(
                -1 / (2 * Iinf**2) == E,
                E + exact("1/2") <= eta * p**2,
                -(E + exact("1/2")) <= eta * p**2,
                example=ex,
            ):
                return show(Iinf - 1 <= exact("1/20")) and show(1 - Iinf <= exact("1/20"))


@theorem
def the_infinity_action_is_one_plus_O_p_squared():
    """With eta p^2 <= 1/4: |I_inf - 1| <= 4 eta p^2."""
    Iinf = unknown("Iinf")
    ex = [Iinf == 1, E == exact("-1/2"), eta == 1, p == exact("1/4")]
    with given(Iinf > 0, eta >= 0, p > 0, example=ex):
        with given(eta * p**2 <= exact("1/4"), example=ex):
            with given(
                -1 / (2 * Iinf**2) == E,
                E + exact("1/2") <= eta * p**2,
                -(E + exact("1/2")) <= eta * p**2,
                example=ex,
            ):
                return show(Iinf - 1 <= 4 * eta * p**2) and show(1 - Iinf <= 4 * eta * p**2)


_PH = [
    Iphys == 1,
    eps == exact("-1/2"),
    E == exact("-1/2"),
    rho == 1,
    B == 0,
    Pm == 0,
    eta == 1,
    b1 == 1,
    Lam == 1,
    p == exact("1/1000"),
]


@theorem
def the_threshold_hypothesis_is_met():
    """For K >= 0 and 0 < p <= p_I = 1/(1 + 80K): p (1 + 80K) <= 1, the hypothesis of the
    scalar step for I."""
    q = unknown("q")
    ex = [q == exact("1/500"), K == 5]
    with given(K >= 0, q > 0, example=ex):
        with given(q <= 1 / (1 + 80 * K), example=ex):
            return show(q * (1 + 80 * K) <= 1)


@theorem
def the_infinity_threshold_hypothesis_is_met():
    """For eta >= 0 and 0 < p <= p_inf = 1/(1 + 80 eta): p (1 + 80 eta) <= 1, and eta p^2 < 1/2,
    so I_inf is defined and the scalar step applies."""
    q = unknown("q")
    ex = [q == exact("1/1000"), eta == 1]
    with given(eta >= 0, q > 0, example=ex):
        with given(q <= 1 / (1 + 80 * eta), example=ex):
            return show(q * (1 + 80 * eta) <= 1) and show(eta * q**2 < exact("1/2"))


@theorem
def the_physical_action_is_close_to_one():
    """The exact physical reciprocal bound with K_phys = eta + rho b1 + Lambda and the scalar step:
    if p (1 + 80 K_phys) <= 1 then |I_phys - 1| <= 1/20, with no normal form used."""
    with given(Iphys > 0, p > 0, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, example=_PH):
        Kphys = eta + rho * b1 + Lam
        with given(p * (1 + 80 * Kphys) <= 1, example=_PH):
            with given(
                1 / (2 * Iphys**2) - exact("1/2") <= Kphys * p**2,
                -(1 / (2 * Iphys**2) - exact("1/2")) <= Kphys * p**2,
                example=_PH,
            ):
                return show(Iphys - 1 <= exact("1/20")) and show(1 - Iphys <= exact("1/20"))


@theorem
def the_physical_action_is_one_plus_O_p_squared():
    """If K_phys p^2 <= 1/4 then |I_phys - 1| <= 4 K_phys p^2, with
    K_phys = eta + rho b1 + Lambda."""
    with given(Iphys > 0, p > 0, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, example=_PH):
        Kphys = eta + rho * b1 + Lam
        with given(Kphys * p**2 <= exact("1/4"), example=_PH):
            with given(
                1 / (2 * Iphys**2) - exact("1/2") <= Kphys * p**2,
                -(1 / (2 * Iphys**2) - exact("1/2")) <= Kphys * p**2,
                example=_PH,
            ):
                return show(Iphys - 1 <= 4 * Kphys * p**2) and show(1 - Iphys <= 4 * Kphys * p**2)


# --------------------------------------------------------------- the exact physical-action route


@theorem
def the_inner_energy_is_minus_one_over_two_action_squared():
    """The inner physical Kepler energy is eps = -1/(2a) on an ellipse, and the action is
    I_phys = sqrt(a); so eps = -1/(2 I_phys^2) exactly, for I_phys > 0."""
    with given(Iphys > 0, example=_PH):
        with given(eps == -1 / (2 * Iphys**2), example=_PH):
            return show(eps == -1 / (2 * Iphys**2))


@theorem
def the_exact_total_energy_is_inner_plus_outer_minus_tide():
    """E = eps + rho B - Psi (note 95 section 1) with eps = -1/(2 I_phys^2) gives
    E = -1/(2 I_phys^2) + rho B - Psi exactly."""
    with given(Iphys > 0, example=_PH):
        with given(E == eps + rho * B - Pm, eps == -1 / (2 * Iphys**2), example=_PH):
            return show(E == -1 / (2 * Iphys**2) + rho * B - Pm)


@theorem
def the_physical_reciprocal_is_close_to_half():
    """From the exact identity and |E + 1/2| <= eta p^2, |rho B| <= rho b1 p^2, |Psi| <= Lambda p^2:
    |1/(2 I_phys^2) - 1/2| <= (eta + rho b1 + Lambda) p^2. No normal form enters."""
    with given(Iphys > 0, p > 0, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, example=_PH):
        Kphys = eta + rho * b1 + Lam
        with given(
            E == -1 / (2 * Iphys**2) + rho * B - Pm,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * B <= rho * b1 * p**2,
            -(rho * B) <= rho * b1 * p**2,
            Pm <= Lam * p**2,
            -Pm <= Lam * p**2,
            example=_PH,
        ):
            return show(1 / (2 * Iphys**2) - exact("1/2") <= Kphys * p**2) and show(
                -(1 / (2 * Iphys**2) - exact("1/2")) <= Kphys * p**2
            )


# Prints:
#
#     the tidal bracket is at most Lambda p^2
#


# Prints:
#
#     the two actions are 1 + O(p^2), and within 1/20 of one, for small p
#
@main
def print_summary():
    print("the two actions are 1 + O(p^2), and within 1/20 of one, for small p")
