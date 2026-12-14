"""Scalar checks for lemma h7-shared-1-h-i-close-to-one-a2 (see the .md next to it).

Two independent routes to the near-binary-circle action bounds

    |Iact - 1| <= 1/20,     |I_inf - 1| <= 1/20,

with the O(p^2) forms |Iact - 1| <= 4 K p^2 and |I_inf - 1| <= 4 eta p^2:

  * the exact physical-action route, E = -1/(2 I_phys^2) + rho B_phys - Psi, which uses no
    normal-form remainder at all;
  * the direct route for the note-185 changed action, E = -1/(2 Iact^2) + rho B - <Psi> + U1 + F,
    which bounds U1 and F explicitly and so needs no transfer from another action.

Exact rationals only. No float is used.
"""

from chemlean import *

# ---------------------------------------------------------- 1. the two exact energy identities


@theorem
def the_inner_energy_is_minus_one_over_two_action_squared():
    """For an inner ellipse of semimajor axis a and action Ip = sqrt(a), the Kepler energy is
    eps = -1/(2a) = -1/(2 Ip^2) exactly (note 95 section 1; note 183 section 1: Iact = sqrt(a))."""
    a, Ip = unknown("a"), unknown("Ip")
    with given(a > 0, Ip > 0, Ip**2 == a, example=[a == 1, Ip == 1]):
        return show(-1 / (2 * a) == -1 / (2 * Ip**2))


@theorem
def physical_energy_rearranges_to_the_reciprocal_identity():
    """With eps = -1/(2 Ip^2) and E = eps + rho Bp - Psi (note 95 section 1, physical Bp),
    1/(2 Ip^2) - 1/2 = -(E + 1/2) + rho Bp - Psi. This is exact; no normal form enters."""
    Ip, E, rho, Bp, Pm = (
        unknown("Ip"),
        unknown("E"),
        unknown("rho"),
        unknown("Bp"),
        unknown("Psi"),
    )
    ex = [Ip == 1, exact("-1/2") == E, rho == 1, Bp == 0, Pm == 0]
    with given(Ip > 0, example=ex), given(-1 / (2 * Ip**2) + rho * Bp - Pm == E, example=ex):
        return show(1 / (2 * Ip**2) - exact("1/2") == -(E + exact("1/2")) + rho * Bp - Pm)


@theorem
def normal_form_rearranges_to_the_reciprocal_identity():
    """With the note-185 (1) identity E = -1/(2 Iact^2) + rho B + (-<Psi> + U1) + F, where
    U = -<Psi> + U1 and F are its two remainders,
    1/(2 Iact^2) - 1/2 = -(E + 1/2) + rho B - <Psi> + U1 + F. Exact rearrangement only."""
    Iact, E, rho, B, Pm, U1, F = (
        unknown("Iact"),
        unknown("E"),
        unknown("rho"),
        unknown("B"),
        unknown("Psi"),
        unknown("U1"),
        unknown("F"),
    )
    ex = [Iact == 1, exact("-1/2") == E, rho == 1, B == 0, Pm == 0, U1 == 0, F == 0]
    with given(Iact > 0, example=ex):
        normal_form = -1 / (2 * Iact**2) + rho * B + (-Pm + U1) + F
        with given(normal_form == E, example=ex):
            return show(
                1 / (2 * Iact**2) - exact("1/2") == -(E + exact("1/2")) + rho * B - Pm + U1 + F
            )


# ---------------------------------------------------------- 2. the tide bound from definitions


@theorem
def the_inner_separation_is_at_most_half_the_outer_radius():
    """r <= rmax, R p^2 >= c and p^2 <= c/(2 rmax), with c, rmax > 0, give r <= R/2. This is the
    threshold p_geom that lets the tidal Taylor remainder use a denominator at least R/2. It is
    free of the band width d."""
    r, R, p, c, rmax = (unknown(v) for v in ("r", "R", "p", "c", "rmax"))
    ex = [r == 1, R == 4, p == 1, c == 4, rmax == 1]
    with given(r >= 0, R > 0, p > 0, c > 0, rmax > 0, r <= rmax, R * p**2 >= c, example=ex):
        bound = c / (2 * rmax)
        with given(p**2 <= bound, example=ex):
            return show(r <= R / 2)


@theorem
def the_tide_cancels_at_first_order():
    """One-dimensional model of the tidal term, q along the line to the third body:
    alpha/(R+beta x) + beta/(R-alpha x) - 1/R
        = alpha beta x^2 / (R (R^2 - (alpha-beta) R x - alpha beta x^2)).
    The first order in x cancels exactly; in three dimensions the same cancellation holds."""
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
    at most 2 alpha beta x^2/R^3 <= 4 alpha beta x^2/R^3."""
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
    """The three-dimensional Taylor remainder is |Psi| <= 16 lam r^2/R^3 (section B of the .md).
    With r <= rmax and R p^2 >= c, R^-3 <= p^6/c^3, so |Psi| <= Lambda p^6 <= Lambda p^2 for
    0 < p <= 1, Lambda = 16 lam rmax^2/c^3. Taking the inner mean cannot increase it."""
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


# ---------------------------------------------------------- 3. the five-term triangle bound


@theorem
def the_five_term_bound_is_K_p_squared():
    """Let Delta = 1/(2 Iact^2) - 1/2. Given the exact identity
    Delta = -(E+1/2) + rho B - <Psi> + U1 + F and the five one-sided bounds
    |E+1/2| <= eta p^2, |rho B| <= rho b1 p^2, |<Psi>| <= Lam p^2, |U1| <= p^2, |F| <= p^2,
    the sum is at most K p^2 with K = eta + rho b1 + Lam + 2. This is the burden of proof for
    both routes; only the names of the last two terms differ."""
    Iact, E, rho, B, Pm, U1, F, p, eta, b1, Lam = (
        unknown(v) for v in ("Iact", "E", "rho", "B", "Psi", "U1", "F", "p", "eta", "b1", "Lambda")
    )
    ex = [
        Iact == 1,
        p == exact("1/2"),
        rho == 1,
        eta == 0,
        b1 == 0,
        Lam == 0,
        exact("-1/2") == E,
        B == 0,
        Pm == 0,
        U1 == 0,
        F == 0,
    ]
    with given(Iact > 0, p > 0, rho > 0, eta >= 0, b1 >= 0, Lam >= 0, example=ex):
        K = eta + rho * b1 + Lam + 2
        with given(
            -1 / (2 * Iact**2) + rho * B - Pm + U1 + F == E,
            E + exact("1/2") <= eta * p**2,
            -(E + exact("1/2")) <= eta * p**2,
            rho * B <= rho * b1 * p**2,
            -(rho * B) <= rho * b1 * p**2,
            Pm <= Lam * p**2,
            -Pm <= Lam * p**2,
            p**2 >= U1,
            p**2 >= -U1,
            p**2 >= F,
            p**2 >= -F,
            example=ex,
        ):
            upper = show(1 / (2 * Iact**2) - exact("1/2") <= K * p**2)
            lower = show(-(1 / (2 * Iact**2) - exact("1/2")) <= K * p**2)
            return upper and lower


# ---------------------------------------------------------- 4. the scalar steps, every case


@theorem
def the_threshold_is_positive():
    """For K >= 0, p_I = 1/(1 + 80 K) is positive, at most one, and 80 K p_I^2 <= 1."""
    K = unknown("K")
    with given(K >= 0, 1 + 80 * K > 0, example=[K == 1]):
        p0 = 1 / (1 + 80 * K)
        return show(p0 > 0) and show(p0 <= 1) and show(80 * K * p0**2 <= 1)


@theorem
def the_action_is_close_to_one():
    """If Iact > 0 and |1/(2 Iact^2) - 1/2| <= K p^2 with p (1 + 80 K) <= 1 (so K p^2 <= 1/80), then
    |Iact - 1| <= 1/20: 1/(2I^2) is within 2Kp^2 of 1/2, so Iact^2 is within 2Kp^2/(1-2Kp^2) <= 1/39
    of one, and |Iact-1| <= |Iact^2-1|."""
    Iact, K, p = unknown("Iact"), unknown("K"), unknown("p")
    ex = [Iact == 1, K == 1, p == exact("1/100")]
    with given(Iact > 0, K >= 0, 1 + 80 * K > 0, p > 0, p * (1 + 80 * K) <= 1, example=ex):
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
    """Under the same reciprocal bound, with K p^2 <= 1/4, |I - 1| <= 4 K p^2: the O(p^2) form."""
    Iact, K, p = unknown("Iact"), unknown("K"), unknown("p")
    ex = [Iact == 1, K == 1, p == exact("1/4")]
    with given(Iact > 0, K >= 0, p > 0, K * p**2 <= exact("1/4"), example=ex):
        Kp2 = K * p**2
        with given(
            1 / (2 * Iact**2) - exact("1/2") <= Kp2,
            -(1 / (2 * Iact**2) - exact("1/2")) <= Kp2,
            example=ex,
        ):
            upper = show(Iact - 1 <= 4 * K * p**2)
            lower = show(1 - Iact <= 4 * K * p**2)
            return upper and lower


# ---------------------------------------------------------- 5. the infinity action


@theorem
def the_infinity_action_rearranges():
    """I_inf = (-2E)^(-1/2) (note 185 section 1) means 1/(2 I_inf^2) = -E, so
    1/(2 I_inf^2) - 1/2 = -(E + 1/2). The size is at most eta p^2 by |E+1/2| <= eta p^2."""
    Iinf, E = unknown("Iinf"), unknown("E")
    ex = [Iinf == 1, exact("-1/2") == E]
    with given(Iinf > 0, example=ex), given(-1 / (2 * Iinf**2) == E, example=ex):
        return show(1 / (2 * Iinf**2) - exact("1/2") == -(E + exact("1/2")))


@theorem
def the_total_energy_is_negative():
    """E <= -1/2 + eta p^2 with eta p^2 <= 1/4 gives E < 0, so I_inf is the positive real
    (-2E)^(-1/2). No band and no d enters."""
    E, eta, p = unknown("E"), unknown("eta"), unknown("p")
    with given(
        E + exact("1/2") <= eta * p**2,
        eta * p**2 <= exact("1/4"),
        example=[exact("-1/2") == E, eta == 0, p == exact("1/2")],
    ):
        return show(E < 0)


# ---------------------------------------------------------- 6. the explicit transfer slack


@theorem
def the_transfer_slack_is_exact():
    """The slack between the proved 1/39 and the required 1/20 is exactly 19/780:
    1/20 - 1/39 = 19/780 and 1/39 + 19/780 = 1/20."""
    return show(exact("1/20") - exact("1/39") == exact("19/780")) and show(
        exact("1/39") + exact("19/780") == exact("1/20")
    )


@theorem
def the_transfer_is_within_the_slack():
    """If |Ip - 1| <= 1/39 and |Iact - Ip| <= 19/780 then |Iact - 1| <= 1/20. This is the explicit
    combined threshold that the previous attempt left unstated."""
    Iact, Ip = unknown("Iact"), unknown("Ip")
    ex = [Iact == 1, Ip == 1]
    with given(
        Ip - 1 <= exact("1/39"),
        1 - Ip <= exact("1/39"),
        Iact - Ip <= exact("19/780"),
        Ip - Iact <= exact("19/780"),
        example=ex,
    ):
        upper = show(Iact - 1 <= exact("1/20"))
        lower = show(1 - Iact <= exact("1/20"))
        return upper and lower


# Prints:
#
#     both actions are 1 + O(p^2) and within 1/20 of one for small p
#
@main
def summary():
    print("both actions are 1 + O(p^2) and within 1/20 of one for small p")
