"""Exact algebra of b4-r-return-spin-slack-sorries.md.

The file discharges the two named `sorry` steps of r2-g6-r-spin-slack-one-sided-leg:
  r1_tail_imports    the r1 tail facts F1 to F3 on the one-sided leg;
  r_ode_contradiction  r'' <= -c < 0 forces r below the floor.
Everything analytic is written out in the markdown; the standard facts of calculus it uses
(the fundamental theorem of calculus, the integral form of Taylor's theorem, the comparison
test, the substitution rule) are stated and proved in section 7 of the markdown, not here.

Checked here, as polynomial or rational identities and inequalities:
  the Hessian norm |3n(n.z)-z|^2 = |z|^2 + 3(n.z)^2 <= 4|z|^2  (so ||DF|| <= 2/|x|^3);
  the trilinear decomposition of D^3(1/|x|) with n = e3 (the 9 - 15 = -6 step);
  the reduced identity (AB+2PQ)^2 + (AQ+BP)^2 = 1 + 3P^2Q^2 + 6PQAB;
  the reduced bound PQ(PQ+2AB) <= 1, the Cauchy step (Rg+Ch)^2 <= g^2+h^2, the tidal-amplitude
  assembly g^2+h^2 <= 36, the assembly |T| <= 6, and the sharp value T(n,n,n) = -6
  (the constant 6 of ||D^2F|| <= 6/|x|^4);
  the tidal arithmetic 2/(R/2)^3 = 16/R^3 and the outer remainder <= 48 K a^2/R^4;
  the radial first-integral arithmetic (the c2/R^3 bound, the S threshold, the theta bound,
  the v^2 window 3K/(2R) <= v^2 <= 5K/(2R));
  the R-integral: c_J^2 = 8/(27K), the antiderivative (3/2)(2/3) = 1, and the pointwise
  comparison 1/(v^2 rho) <= 2/(3K);
  the ODE arithmetic (the linear step and the falling quadratic).

Named sorry steps: none.
Joins by reading: none. A float run is not used.
"""

from chemlean import *


# ------------------------------------------------------------------ 1. derivative norms
@theorem
def the_hessian_norm_is_at_most_two_over_r_cubed():
    """|n|^2 = 1 implies |3 n (n.z) - z|^2 = |z|^2 + 3 (n.z)^2 <= 4 |z|^2."""
    n1, n2, n3, z1, z2, z3 = (unknown(n) for n in ("n1", "n2", "n3", "z1", "z2", "z3"))
    with given(n1**2 + n2**2 + n3**2 == 1):
        s = n1 * z1 + n2 * z2 + n3 * z3
        w1 = 3 * n1 * s - z1
        w2 = 3 * n2 * s - z2
        w3 = 3 * n3 * s - z3
        ident = show(w1**2 + w2**2 + w3**2 == (z1**2 + z2**2 + z3**2) + 3 * s**2)
        bound = show((z1**2 + z2**2 + z3**2) + 3 * s**2 <= 4 * (z1**2 + z2**2 + z3**2))
        return ident and bound


# ---------------------------------------------------------- 2. the constant 6 (tidal)
@theorem
def the_third_derivative_form_splits_into_the_orthogonal_parts():
    """With n = e3, T = 3[(a.b)c3+(a.c)b3+(b.c)a3] - 15 a3 b3 c3 equals
    3[(a'.b')c3+(a'.c')b3+(b'.c')a3] - 6 a3 b3 c3, a' = (a1, a2), and 9 - 15 = -6."""
    a1, a2, a3, b1, b2, b3, c1, c2, c3 = (
        unknown(n) for n in ("a1", "a2", "a3", "b1", "b2", "b3", "c1", "c2", "c3")
    )
    ab = a1 * b1 + a2 * b2 + a3 * b3
    ac = a1 * c1 + a2 * c2 + a3 * c3
    bc = b1 * c1 + b2 * c2 + b3 * c3
    form = 3 * (ab * c3 + ac * b3 + bc * a3) - 15 * a3 * b3 * c3
    reduced = (
        3 * ((a1 * b1 + a2 * b2) * c3 + (a1 * c1 + a2 * c2) * b3 + (b1 * c1 + b2 * c2) * a3)
        - 6 * a3 * b3 * c3
    )
    return show(form == reduced)


@theorem
def the_reduced_tidal_form_identity():
    """With A^2 = 1-p^2, B^2 = 1-q^2:
    (A B + 2 p q)^2 + (q A + p B)^2 = 1 + 3 p^2 q^2 + 6 p q A B."""
    p, q, a, b = (unknown(name) for name in ("p", "q", "A", "B"))
    with given(a * a == 1 - p**2, b * b == 1 - q**2):
        return show(
            (a * b + 2 * p * q) ** 2 + (q * a + p * b) ** 2
            == 1 + 3 * p**2 * q**2 + 6 * p * q * a * b
        )


@theorem
def the_reduced_tidal_bound_is_one():
    """With A^2 = 1-p^2, B^2 = 1-q^2 and 0 <= p, q <= 1: p q (p q + 2 A B) <= 1."""
    p, q, a, b = (unknown(name) for name in ("p", "q", "A", "B"))
    with given(
        a * a == 1 - p**2,
        b * b == 1 - q**2,
        p >= 0,
        p <= 1,
        q >= 0,
        q <= 1,
        a >= 0,
        b >= 0,
    ):
        return show(p * q * (p * q + 2 * a * b) <= 1)


@theorem
def the_cauchy_step_for_the_maximum_in_the_third_direction():
    """With C^2 = 1 - R^2, C >= 0 and 0 <= R <= 1: (R g + C h)^2 <= g^2 + h^2."""
    sa, c, g, h = (unknown(name) for name in ("R", "C", "g", "h"))
    with given(c * c == 1 - sa**2, c >= 0, sa >= 0, sa <= 1):
        return show((sa * g + c * h) ** 2 <= g**2 + h**2)


@theorem
def the_tidal_amplitude_squared_is_at_most_thirty_six():
    """With A^2 = 1-p^2, B^2 = 1-q^2 and 0 <= p, q <= 1: g^2 + h^2 <= 36 for
    g = 3 (A B + 2 p q) and h = 3 (q A + p B). This is the assembly from the reduced
    identity and the reduced bound PQ(PQ+2AB) <= 1 to the hypothesis g^2+h^2 <= 36 of
    the_tidal_form_is_at_most_six, so no part of Lemma 2.1 is left to arithmetic."""
    p, q, a, b = (unknown(name) for name in ("p", "q", "A", "B"))
    with given(
        a * a == 1 - p**2,
        b * b == 1 - q**2,
        p >= 0,
        p <= 1,
        q >= 0,
        q <= 1,
        a >= 0,
        b >= 0,
    ):
        g = 3 * (a * b + 2 * p * q)
        h = 3 * (q * a + p * b)
        return show(g**2 + h**2 <= 36)


@theorem
def the_tidal_form_is_at_most_six():
    """|T| <= R g + C h, (R g + C h)^2 <= g^2 + h^2 <= 36, R g + C h >= 0 imply |T| <= 6."""
    T, sa, c, g, h = (unknown(name) for name in ("T", "R", "C", "g", "h"))
    with given(
        sa * g + c * h >= T,
        -(sa * g + c * h) <= T,
        (sa * g + c * h) ** 2 <= g**2 + h**2,
        g**2 + h**2 <= 36,
        sa * g + c * h >= 0,
    ):
        lo = show(T <= 6)
        hi = show(T >= -6)
        return lo and hi


@theorem
def the_tidal_form_on_the_axis_is_six():
    """T(n,n,n) = 3(1+1+1) - 15 = -6, so the bound 6 is attained."""
    return show(3 * (1 + 1 + 1) - 15 == -6)


# ------------------------------------------------------------- 3. tidal arithmetic
@theorem
def the_inner_tide_constant_is_sixteen():
    """2/(R/2)^3 = 16/R^3, so |U| <= m3 (16/R^3) |q| <= 16 m3 a/R^3."""
    R = unknown("R", above=0)
    return show(2 / (R / 2) ** 3 == 16 / R**3)


@theorem
def the_outer_remainder_is_forty_eight_k_a_squared():
    """(K/m)(m1+m2)(1/2)(6/rho^4) a^2 <= 48 K a^2/R^4 when 2 rho >= R."""
    K, m1, m2, a, R, rho = (unknown(n) for n in ("K", "m1", "m2", "a", "R", "rho"))
    with given(K > 0, m1 > 0, m2 > 0, a > 0, R > 0, rho > 0, 2 * rho >= R):
        m = m1 + m2
        remainder = (K / m) * (m1 + m2) * exact("1/2") * (6 / rho**4) * a**2
        return show(remainder <= 48 * K * a**2 / R**4)


@theorem
def the_dipole_terms_of_the_outer_expansion_cancel():
    """m1 (m2/m) - m2 (m1/m) = 0, and f K = m m3."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        big_k = m + m3
        f = m * m3 / big_k
        return show(m1 * (m2 / m) - m2 * (m1 / m) == 0) and show(f * big_k == m * m3)


# ------------------------------------------------- 4. radial first integral (F2)
@theorem
def the_radial_error_terms_are_bounded_by_c2_over_r_cubed():
    """R >= 1 implies H2/R^3 + C/R^4 <= (H2 + C)/R^3."""
    h2, c, rr = (unknown(name) for name in ("H2", "C", "R"))
    with given(h2 >= 0, c >= 0, rr >= 1):
        return show(h2 / rr**3 + c / rr**4 <= (h2 + c) / rr**3)


@theorem
def the_radial_error_is_below_half_the_kepler_term():
    """R >= 1 and R K >= 2 (H2 + C) imply (H2 + C)/R^3 <= K/(2 R^2)."""
    h2, c, big_k, rr = (unknown(name) for name in ("H2", "C", "K", "R"))
    with given(h2 >= 0, c >= 0, big_k > 0, rr >= 1, rr * big_k >= 2 * (h2 + c)):
        return show((h2 + c) / rr**3 <= big_k / (2 * rr**2))


@theorem
def the_theta_bound_is_c2_over_r_squared():
    """R >= 1 implies H2/R^2 + 2 C/(3 R^3) <= (H2 + C)/R^2."""
    h2, c, rr = (unknown(name) for name in ("H2", "C", "R"))
    with given(h2 >= 0, c >= 0, rr >= 1):
        return show(h2 / rr**2 + 2 * c / (3 * rr**3) <= (h2 + c) / rr**2)


@theorem
def the_speed_squared_window_is_three_to_five_halves():
    """|v2 - 2K/R| <= c2/R^2 and c2/R <= K/2 imply 3K/(2R) <= v2 <= 5K/(2R)."""
    v2, big_k, c2, rr = (unknown(name) for name in ("v2", "K", "c2", "R"))
    with given(
        big_k > 0,
        c2 >= 0,
        rr > 0,
        v2 * rr * rr - 2 * big_k * rr >= -c2,
        v2 * rr * rr - 2 * big_k * rr <= c2,
        c2 <= big_k * rr / 2,
    ):
        lo = show(v2 >= 3 * big_k / (2 * rr))
        hi = show(v2 <= 5 * big_k / (2 * rr))
        return lo and hi


# ------------------------------------------------------- 5. the R-integral (F3)
@theorem
def the_tail_integral_constant_is_two_thirds():
    """c_J = (2/3) sqrt(2/(3K)) gives c_J^2 = 8/(27 K)."""
    big_k = unknown("K", above=0)
    return show((exact("2/3")) ** 2 * (2 / (3 * big_k)) == 8 / (27 * big_k))


@theorem
def the_antiderivative_of_rho_to_the_minus_five_halves():
    """d/drho (-(2/3) rho^(-3/2)) = rho^(-5/2): the exponent drops by 1 (-3/2 - 1 = -5/2)
    and the coefficient is -(2/3)(-3/2) = 1."""
    drops = show(exact("-3/2") - 1 == exact("-5/2"))
    coefficient = show((exact("-2/3")) * (exact("-3/2")) == 1)
    return drops and coefficient


@theorem
def the_tail_integrand_is_below_the_comparison_integrand():
    """v > 0, rho > 0, v^2 rho >= 3K/2 imply 1/(v^2 rho) <= 2/(3K)."""
    v, rho, big_k = (unknown(n) for n in ("v", "rho", "K"))
    with given(v > 0, rho > 0, big_k > 0, v * v * rho >= 3 * big_k / 2):
        return show(1 / (v**2 * rho) <= 2 / (3 * big_k))


# ------------------------------------------------------------- 6. the ODE step
@theorem
def the_linear_step_of_the_ode_contradiction():
    """r'(t) <= r'(T) - c (t - T) with c > 0 and t >= T."""
    rpt, c, dt = unknown("rpT"), unknown("c"), unknown("dT")
    with given(c > 0, dt >= 0):
        return show(rpt - c * dt <= rpt)


@theorem
def the_quadratic_step_of_the_ode_contradiction():
    """If (c/2) dT^2 - r'(T) dT >= r(T) - d + 1 then r(T) + r'(T) dT - (c/2) dT^2 <= d - 1."""
    rt, rpt, c, dt, d = (unknown(n) for n in ("rT", "rpT", "c", "dT", "d"))
    with given(c > 0, exact("1/2") * c * dt**2 - rpt * dt >= rt - d + 1):
        return show(rt + rpt * dt - exact("1/2") * c * dt**2 <= d - 1)
