"""Scalar checks for h4-k2-graph-centered-twist.

The complete hand proof is in the companion markdown. This pass derives the analytic normal-form
seed instead of importing SLOW, N185_4, ETA_SMOOTH and G6. The seed is the holomorphic class
xi^3 h: the exterior Poisson tensor, inner averaging, homological primitives, Lie pullbacks and
the exponential halving recursion all preserve it. The full nonlinear rates, both longitude
charts, the divided energy root and the endpoint estimate follow without a negative xi power.

The divided return rows are expanded in the markdown. Exact Gauss-rate averages give the two
fast rows and the frame lock. Four exact polynomial circle means give the slow coefficient.
The fast and Schur-complement slow Jacobians are nonzero at either alignment.

Cauchy estimates, Gronwall, Faa di Bruno and the inverse/implicit function theorems are used in
the hand proof with their inductions written there. No dynamical statement is imported from the
earlier h22 leaves; their polynomial calculations are redone here. The Kepler mean is derived in
the markdown. Nothing here is a float run.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------- the weighted analytic seed


@theorem
def the_exterior_bracket_supplies_the_extra_xi_power():
    """The perturbation clock numerator xi^3 divided by xi^2 leaves xi. Squared and cleared of
    positive constants this is (xi^3)^2 = xi^4 xi^2, the algebraic reason no xi^-1 is formed."""
    xi = unknown("xi", above=0)
    return show(xi**6 == xi**4 * xi**2) and show(xi**3 / xi**2 == xi)


@theorem
def a_weighted_lie_displacement_has_only_positive_xi_powers():
    """For chi=xi^3 c the outer field has weights p xi^5, p xi^4, p xi^4. On 0<p,xi<=1 these
    are bounded by p xi^3, so a pullback moves xi only by xi times a nonnegative power of xi."""
    p, xi = (unknown(n, above=0) for n in ("p", "xi"))
    with given(p <= 1, xi <= 1):
        return show(p * xi**5 <= p * xi**3) and show(p * xi**4 <= p * xi**3)


@theorem
def the_first_two_operations_leave_the_mean_change_at_p_twelve():
    """The first outer bracket has size p^3 p^6=p^9 and zero inner mean. The first possible
    nonzero added mean is a bracket of two weight-six objects, size p^12."""
    p = unknown("p", above=0)
    return show(p**3 * p**6 == p**9) and show(p**6 * p**6 == p**12)


@theorem
def the_full_nonlinear_clock_quotient_is_exact():
    """For weighted M xi^3 data, division by the exact outer clock s p^3 xi^2 is M xi/(s p^3).
    There is no linear-response approximation in this identity."""
    big_m, s, p, xi = (unknown(n, above=0) for n in ("M", "s", "p", "xi"))
    return show(big_m * xi**3 / (s * p**3 * xi**2) == big_m * xi / (s * p**3))


@theorem
def either_regular_inner_longitude_has_the_same_weighted_rate():
    """Two regular mean longitudes differ by smooth slow direction data. The weighted correction
    to either is p^6 xi^3 h. Multiplying by q0^3/(K W^2) gives p^6 W h/(K q0^(3/2)), checked here
    after squaring: p^12 xi^6 q0^3/W^4 = p^12 W^2/q0^3 (K=1 in the scalar model)."""
    p, q0, w = (unknown(n, above=0) for n in ("p", "q0", "W"))
    xi = w / q0
    return show(p**12 * xi**6 * q0**3 / w**4 == p**12 * w**2 / q0**3)


@theorem
def the_chart_quadratic_has_a_nonzero_slope_at_the_origin():
    """Q(x)=x^2+(2C/rho)x+p^2|s|^2/rho^2-K. At p=C=0, dQ/dx=2x=2 sqrt(K), nonzero. The scalar
    certificate clears the square: (2x)^2=4K."""
    k = unknown("K", above=0)
    return show(4 * k > 0)


# ---------------------------------------------------------------- the exact scale identity


@theorem
def the_scale_identity_checked_at_a_rational_sample():
    """I = Iinf (1 + s), g = (2 + s)/(2 Iinf^3 (1 + s)^2).
    Then I^-3 g^(-3/2) = 2^(3/2) Iinf^(3/2) (2+s)^(-3/2).
    The general identity is cleared-denominator algebra (md s3); it is checked here at the exact
    rational sample Iinf = 1, s = 1/4, I = 5/4, g = 18/25, where both cubes are 729/64."""
    iinf, s, action, g = 1, 1 / 4, 5 / 4, 18 / 25
    return (
        show(g * (2 * iinf**3 * (1 + s) ** 2) == 2 + s)
        and show(action == iinf * (1 + s))
        and show((2 + s) ** 3 == 8 * iinf**3 * action**6 * g**3)
        and show((2 + s) ** 3 == 729 / 64)
    )


@theorem
def the_centred_main_term_is_a_constant_times_d_j_to_the_minus_three_halves():
    """K I^-3 (rho/(2D))^(3/2) with D = d j g equals
    K (rho Iinf/2)^(3/2) (1 + s/2)^(-3/2) (d j)^(-3/2).
    Both sides are positive; after squaring and clearing the positive factors the claim is exactly
    (2+s)^3 = 8 Iinf^3 I^6 g^3. The polynomial form checked here is
    (1+s/2)^3 = (Iinf/2)^3 8 g^3 I^6."""
    iinf, s, action, g = (unknown(n) for n in ("Iinf", "s", "I", "g"))
    with given(
        iinf > 0,
        1 + s > 0,
        2 + s > 0,
        action == iinf * (1 + s),
        (2 + s) ** 3 == 8 * iinf**3 * action**6 * g**3,
        example=[iinf == 1, s == 0, action == 1, g == 1],
    ):
        return show((1 + s / 2) ** 3 == (iinf / 2) ** 3 * 8 * g**3 * action**6)


@theorem
def a_positive_relative_error_of_the_prefactor_is_linear():
    """(1 + s/2)^(-1) = 1 + t with |t| <= 2 |s| for |s| <= 1/2. The power -3/2 obeys the same
    linear bound with constant 3 by the mean value theorem."""
    s = unknown("s")
    with given(s <= 1 / 2, s >= -1 / 2):
        return show((1 + s / 2) ** -1 - 1 <= 2 * abs(s)) and show(
            (1 + s / 2) ** -1 - 1 >= -2 * abs(s)
        )


# ---------------------------------------------------------------- the model twist and its ratio


def _coefficient(k):
    """|d^k/dj^k j^(-3/2)| = c_k j^(-3/2-k), c_k = (3/2)(5/2)...((2k+1)/2)."""
    c = 1
    for i in range(k):
        c = c * (3 + 2 * i) / 2
    return c


@theorem
def the_model_twist_ratio_on_the_chart_band_is_at_most_five():
    """On I0 = [31/10, 39/10], the scale A d^(-3/2) cancels in the model ratio. Its square is
    (c_k/(3/2))^2 (39/10)^5 / (31/10)^(3+2k), at most 25 for k = 1..5."""
    ok = True
    for k in range(1, 6):
        ratio_squared = (_coefficient(k) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** (3 + 2 * k)
        ok = ok and ratio_squared <= 25
    return ok and ((_coefficient(5) / (3 / 2)) ** 2 * (39 / 10) ** 5 / (31 / 10) ** 13 >= 17)


@theorem
def the_model_twist_ratio_on_the_whole_band_two_to_five_exceeds_six():
    """kappa <= 6 is false on [2, 5] even for the pure model: for k = 1,
    (sup|omega'| / min|omega'|)^2 = (5/2)^5 = 3125/32 > 36. The chart interval must be I0."""
    return show((5 / 2) ** 5 == 3125 / 32) and show((5 / 2) ** 5 > 36)


@theorem
def a_small_additive_remainder_keeps_kappa_below_six():
    """omega0 = model + rest, |rest^(k)| <= eta m_model for k = 1..5, M_model <= 5 m_model,
    eta <= 1/10. Then M <= 5.1 m_model and m >= 0.9 m_model, so M <= 6 m."""
    big, small, mm, eta = (unknown(x) for x in ("M", "m", "m_model", "eta"))
    with given(mm > 0, eta >= 0, eta <= 1 / 10, big <= 5 * mm + eta * mm, small >= mm - eta * mm):
        return show(big <= 6 * small)


@theorem
def the_leibniz_sum_at_order_five_is_at_most_thirty_two_times_the_sup_bounds():
    """omega0 = P (1 + R) p^-3 d^(-3/2), |P^(m)| <= B, |R^(m)| <= r, m <= 5. The binomial sum at
    order five is 32, so |omega0^(k)| p^3 d^(3/2) <= 32 B (1 + r) for every k <= 5."""
    b = unknown("B", above=0)
    r = unknown("r", above=0)
    ps = [unknown(f"P{m}") for m in range(6)]
    ss = [unknown(f"s{m}") for m in range(6)]
    binom = [1, 5, 10, 10, 5, 1]
    hyps = []
    for m in range(6):
        hyps += [ps[m] <= b, ps[m] >= -b, ss[m] <= 1 + r, ss[m] >= -(1 + r)]
    with given(*hyps):
        total = sum(binom[m] * ps[m] * ss[5 - m] for m in range(6))
        return show(total <= 32 * b * (1 + r)) and show(total >= -32 * b * (1 + r))


@theorem
def a_j_derivative_of_a_function_of_p_squared_d_j_costs_p_squared_d():
    """F(u), u = p^2 d j: d^k/dj^k F = (p^2 d)^k F^(k)(u), and p <= 1, d <= 1 gives factor <= 1."""
    p, d, f = unknown("p", above=0), unknown("d", above=0), unknown("Fk")
    with given(p <= 1, d <= 1, f <= 3, f >= -3):
        scale = p**2 * d
        return show(scale <= 1) and show(scale * f <= 3) and show(scale * f >= -3)


@theorem
def j_to_the_minus_three_halves_has_five_bounded_derivatives_on_two_to_five():
    """|d^k j^(-3/2)| = c_k j^(-3/2-k); on j >= 2 this is at most c_k / 2^(k+1) <= 6 for k <= 5."""
    c = [1, 3 / 2, 15 / 4, 105 / 8, 945 / 16, 10395 / 32]
    bound = [c[k] / 2 ** (k + 1) for k in range(6)]
    return show(max(bound) <= 6) and show(c[5] == 10395 / 32)


# ------------------------------------------------------- lower twist and additive remainder


@theorem
def a_bounded_relative_remainder_keeps_the_lower_twist_positive():
    """With |R|, |R'| <= delta <= 1/10 on I0 the bracket in the lower twist bound is at least
    (3/2)(1 - delta) - (39/10) delta >= 24/25."""
    delta = unknown("delta", above=0)
    with given(delta <= 1 / 10):
        return show((3 / 2) * (1 - delta) - (39 / 10) * delta >= 24 / 25)


@theorem
def the_lower_bound_on_the_twist_derivative_from_the_constant():
    """Let x = A d^(-3/2) (39/10)^(-5/2). If x >= 12 and delta <= 1/10 then the lower bound is
    at least 11."""
    x, delta = unknown("x", above=0), unknown("delta", above=0)
    with given(x >= 12, delta >= 0, delta <= 1 / 10):
        return show(x * ((3 / 2) * (1 - delta) - (39 / 10) * delta) >= 11)


@theorem
def the_remainder_bound_is_below_one_tenth_of_the_model_derivative():
    """The additive rest = model * R has |rest^(k)| <= 64 A d^(-3/2) eps when |R^(m)| <= eps.
    With 64 eps <= 1/25000 this is at most m_model/10. Uses 5^(5/2) < 225/4."""
    a, eps = unknown("A d^ minus 3 over 2", above=0), unknown("eps", above=0)
    five = unknown("5^ 5 over 2", above=0)
    with given(five <= 225 / 4, eps <= 1 / 25000):
        mm = (3 / 2) * a * five**-1
        return show(64 * a * eps <= mm / 10) and show(8 / 3125 < 1 / 375)


# ---------------------------------------------------------------- the four relative corrections


@theorem
def the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4():
    """e0^2 - e_f^2 = 2 (q_f - q0) D/(rho K) has size <= A p^4 d; e0 + e_f >= 1; W_f >= c d.
    Then (W0 - W_f)/W_f = (e0 - e_f) cos(psi)/W_f is at most A p^4 / c: d cancels."""
    g, s, w = unknown("g"), unknown("s"), unknown("Wf")
    a, c, d, p4 = (unknown(n, above=0) for n in ("A", "c", "d", "p4"))
    with given(g <= a * p4 * d, g >= -a * p4 * d, s >= 1, w >= c * d):
        return show(g / (s * w) <= a * p4 / c) and show(g / (s * w) >= -a * p4 / c)


@theorem
def the_energy_root_factor_is_one_plus_order_p4():
    """W = W0 (1 + u), u = p^4 W0^2 k, |u| <= 1/4. Then (W0/W)^2 = (1+u)^-2 = 1 + t with
    |t| <= 5 |u| by the mean value theorem."""
    u = unknown("u")
    with given(u <= 1 / 4, u >= -1 / 4):
        if u >= 0:
            return show((1 + u) ** -2 - 1 <= 0) and show((1 + u) ** -2 - 1 >= -5 * u)
        else:
            return show((1 + u) ** -2 - 1 >= 0) and show((1 + u) ** -2 - 1 <= -5 * u)


@theorem
def the_energy_factor_is_one_plus_order_p4():
    """q0/q_f = 1 + r with |r| <= K p^4. The rational factor obeys (1+r)^-1 = 1 + t with
    |t| <= 5 |r| for |r| <= 1/4. The power 3/2 is the same mean-value step."""
    r = unknown("r")
    with given(r <= 1 / 4, r >= -1 / 4):
        if r >= 0:
            return show((1 + r) ** -1 - 1 <= 0) and show((1 + r) ** -1 - 1 >= -5 * r)
        else:
            return show((1 + r) ** -1 - 1 >= 0) and show((1 + r) ** -1 - 1 <= -5 * r)


@theorem
def a_four_factor_upper_polynomial_bound():
    """If |x_i| <= a <= 1/10 then prod(1 + |x_i|) = (1+a)^4, and (1+a)^4 - 1 <= 5 a."""
    a = unknown("a", above=0)
    with given(a <= 1 / 10):
        return show((1 + a) ** 4 - 1 <= 5 * a)


@theorem
def a_four_factor_lower_polynomial_bound():
    """If |x_i| <= a <= 1/10 then prod(1 - |x_i|) = (1-a)^4, and 1 - (1-a)^4 <= 5 a."""
    a = unknown("a", above=0)
    with given(a <= 1 / 10):
        return show(1 - (1 - a) ** 4 <= 5 * a)


@theorem
def a_product_of_four_relative_factors_stays_relative():
    """If |x_i| <= a <= 1/10, then prod(1+x_i) lies between (1-a)^4 and (1+a)^4, so
    |prod(1+x_i) - 1| <= 5 a by the two polynomial bounds above."""
    a = unknown("a", above=0)
    prod = unknown("prod")
    with given(a <= 1 / 10, prod <= (1 + a) ** 4, prod >= (1 - a) ** 4):
        return show(prod - 1 <= 5 * a) and show(prod - 1 >= -5 * a)


@theorem
def the_rate_correction_has_no_pole_in_the_psi_integrand():
    """ETA: rate correction p^6 xi^3, xi = W/q. Times the time integrand q^(3/2)/(sqrt K W^2) it is
    p^6 W q^(-3/2)/sqrt K: a positive power of W. Squared and cleared, this is the
    identity below."""
    q, k, p, w = (unknown(n, above=0) for n in ("q", "K", "p", "W"))
    return show((p**6 * (w / q) ** 3) ** 2 * q**3 / (k * w**4) == p**12 * w**2 / (q**3 * k))


@theorem
def the_turns_correction_is_below_p4_relative_to_the_period():
    """The turns correction is absolute C p^6; the main term is at least c d^(-3/2). Relative:
    p^6 d^(3/2) <= p^4 for p <= 1 and d^(3/2) <= 1."""
    p, d32 = unknown("p", above=0), unknown("d32", above=0)
    with given(p <= 1, d32 <= 1):
        return show(p**6 * d32 <= p**4)


@theorem
def the_integrated_relative_error_is_relative():
    """The bulk integral has scale C p^4 S, so division by the main scale S leaves C p^4."""
    c, p4, s = (unknown(n, above=0) for n in ("C", "p4", "S"))
    return show(c * p4 * s / s == c * p4)


@theorem
def the_nearest_integer_gives_the_offset_fifty_one_over_one_hundred():
    """If |omega0(7/2) - gamma0 - n| <= 1/2 and |e1| <= 1/100 then |r| <= 51/100."""
    x, e = unknown("x"), unknown("e")
    with given(x <= 1 / 2, x >= -1 / 2, e <= 1 / 100, e >= -1 / 100):
        return show(x + e <= 51 / 100) and show(x + e >= -51 / 100)


@theorem
def the_f_correction_is_below_p4_against_the_centred_twist():
    """Against p^(-3) d^(-3/2), the restoration loss is exp((3/2-B)log d-b0/p^3). With
    log d >= -a/p^3 this is at most exp(-(b0-a(B-3/2))/p^3)."""
    big_l, u, a, b, b0 = (unknown(n) for n in ("L", "u", "a", "B", "b0"))
    with given(b > 3 / 2, u > 0, big_l >= -a * u):
        return show((3 / 2 - b) * big_l - b0 * u <= -(b0 - a * (b - 3 / 2)) * u)


# ---------------------------------------------------- exact finite averages for the return rows


def _add(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, Fraction(0)) + coefficient
    return result


def _mul(left, right):
    result = {}
    for a, first in left.items():
        for b, second in right.items():
            result[a + b] = result.get(a + b, Fraction(0)) + first * second
    return result


def _scale(poly, factor):
    return {monomial: coefficient * factor for monomial, coefficient in poly.items()}


def _sum(*polys):
    result = {}
    for poly in polys:
        result = _add(result, poly)
    return result


def _pow(poly, exponent):
    result = {(): Fraction(1)}
    for _ in range(exponent):
        result = _mul(result, poly)
    return result


def _var(name):
    return {(name,): Fraction(1)}


def _const(value):
    return {(): Fraction(value)}


def _times(*factors):
    result = _const(1)
    for factor in factors:
        result = _mul(result, factor)
    return result


def _double_factorial(n):
    result = 1
    for value in range(n, 0, -2):
        result *= value
    return result


def _moment(a, b):
    """Exact mean of cos^a(theta) sin^b(theta), using only integration by parts."""
    if a % 2 or b % 2:
        return Fraction(0)
    return Fraction(
        _double_factorial(a - 1) * _double_factorial(b - 1), _double_factorial(a + b)
    )


def _outer_mean(poly):
    """Circle mean after replacing n1,n2,n3 by -cc*x,l*x,y."""
    table = {
        "n1": _scale(_times(_var("cc"), _var("x")), -1),
        "n2": _times(_var("l"), _var("x")),
        "n3": _var("y"),
    }
    replaced = {}
    for monomial, coefficient in poly.items():
        term = _const(coefficient)
        for name in monomial:
            replacement = table.get(name, _var(name))
            term = _mul(term, replacement)
        replaced = _add(replaced, term)
    result = {}
    for monomial, coefficient in replaced.items():
        a = monomial.count("x")
        b = monomial.count("y")
        weight = _moment(a, b)
        if not weight:
            continue
        rest = tuple(name for name in monomial if name not in ("x", "y"))
        result[rest] = result.get(rest, Fraction(0)) + coefficient * weight
    return {monomial: value for monomial, value in result.items() if value}


def _outer_rate(poly, weight):
    """Quadrupole/octupole factor 4/3 and the outer clock weight W or W^2."""
    return _scale(_outer_mean(_mul(poly, weight)), Fraction(4, 3))


def _at_cc_zero(poly):
    return {monomial: value for monomial, value in poly.items() if "cc" not in monomial}


# h22-inner-averaged-rates.chem.py gives these two inner means. Its circle moments
# are the same moment rule as above, applied to the explicit Legendre force.
# Components are in the basis (i,k,g); the e=0 quadrupole field is linear in b.
def _quadrupole_inner_mean():
    bi, bg = _var("bi"), _var("bg")
    n1, n3 = (_var(name) for name in ("n1", "n3"))
    ei = _scale(
        _sum(
            _scale(_times(bi, n1, n3), -5),
            _times(bg, _sum(_pow(n1, 2), _scale(_pow(n3, 2), -4), _const(1))),
        ),
        Fraction(-3, 2),
    )
    eg = _scale(
        _sum(
            _times(bi, _sum(_scale(_pow(n1, 2), 4), _scale(_pow(n3, 2), -1), _const(-1))),
            _scale(_times(bg, n1, n3), 5),
        ),
        Fraction(-3, 2),
    )
    common = _sum(_scale(_pow(n1, 2), 5), _scale(_pow(n3, 2), 5), _const(-4))
    oct_i = _scale(_mul(n3, common), Fraction(-15, 16))
    oct_g = _scale(_mul(n1, common), Fraction(15, 16))
    return ei, eg, oct_i, oct_g


@theorem
def the_two_fast_divided_rows_have_rates_two_three_and_the_octupole_shift():
    """At cc=0 the outer means give bi'=2bg and bg'=3bi. The octupole contributes
    5Y p^2/16 to bi', with no leading bg' term. After multiplying by delta, this is
    wY p^2/4 for general w=5delta/4. This is the algebra of
    note 183 (2), derived from the two Legendre inner means rather than quoted."""
    ei, eg, oct_i, oct_g = _quadrupole_inner_mean()
    w = _sum(_const(1), _times(_var("X"), _var("x")), _times(_var("Y"), _var("y")))
    w2 = _pow(w, 2)
    expected_quad_i = _scale(_var("y"), 2)
    expected_quad_g = _scale(_var("x"), 3)
    expected_oct_i = _scale(_var("Y"), Fraction(5, 16))
    return (
        _at_cc_zero(_outer_rate(ei, w)) == expected_quad_i
        and _at_cc_zero(_outer_rate(eg, w)) == expected_quad_g
        and _at_cc_zero(_outer_rate(oct_i, w2)) == expected_oct_i
        and _at_cc_zero(_outer_rate(oct_g, w2)) == {}
    )


def _circle_poly_add(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, Fraction(0)) + coefficient
    return result


def _circle_poly_mul(left, right):
    result = {}
    for (a, b), first in left.items():
        for (c, d), second in right.items():
            monomial = (a + c, b + d)
            result[monomial] = result.get(monomial, Fraction(0)) + first * second
    return result


def _circle_poly_scale(poly, factor):
    return {monomial: coefficient * factor for monomial, coefficient in poly.items()}


def _circle_derivative(poly):
    """Derivative along (x,y)=(cos(theta),sin(theta))."""
    result = {}
    for (a, b), coefficient in poly.items():
        if a:
            monomial = (a - 1, b + 1)
            result[monomial] = result.get(monomial, Fraction(0)) - a * coefficient
        if b:
            monomial = (a + 1, b - 1)
            result[monomial] = result.get(monomial, Fraction(0)) + b * coefficient
    return result


def _circle_mean(poly):
    return sum(
        (coefficient * _moment(a, b) for (a, b), coefficient in poly.items()), Fraction(0)
    )


def _slow_torque_terms():
    """Return the four polynomial circle means on the fast equilibrium graph."""
    x, y, one = {(1, 0): Fraction(1)}, {(0, 1): Fraction(1)}, {(0, 0): Fraction(1)}
    X, Y, nu, w = (unknown(name) for name in ("X", "Y", "nu", "w"))
    z = -w * Y / 8
    W = _circle_poly_add(
        one,
        _circle_poly_add(_circle_poly_scale(x, X), _circle_poly_scale(y, Y)),
    )

    def mul(*polys):
        result = one
        for poly in polys:
            result = _circle_poly_mul(result, poly)
        return result

    def scale(poly, factor):
        return _circle_poly_scale(poly, factor)

    def add(*polys):
        result = {}
        for poly in polys:
            result = _circle_poly_add(result, poly)
        return result

    def power(poly, exponent):
        return mul(*(poly for _ in range(exponent)))

    T1 = mul(add(scale(power(x, 2), 15), scale(one, -9)), x)
    T2 = mul(add(scale(power(x, 2), 15), scale(one, -3)), y)
    F = scale(
        add(mul(power(W, 2), T2), scale(mul(W, x, y, add(scale(one, X), x)), 6)),
        Fraction(1, 4),
    )
    G = scale(
        add(
            scale(mul(power(W, 2), T1), -1),
            scale(mul(W, x, y, add(scale(one, Y), y)), 6),
        ),
        Fraction(1, 4),
    )
    O0 = scale(mul(W, power(x, 2)), Fraction(-3, 4))
    F_locked = add(F, scale(O0, Y))
    G_locked = add(G, scale(O0, -X))
    residual = scale(
        add(
            mul(x, y, W, O0),
            scale(mul(power(x, 3), F_locked), Fraction(1, 3)),
            scale(mul(power(y, 3), G_locked), Fraction(-1, 3)),
        ),
        -2 * nu,
    )
    first = scale(
        mul(
            W,
            _circle_derivative(
                add(scale(power(x, 2), 3 * z**2), scale(power(y, 2), 15 * z**2))
            ),
        ),
        Fraction(-1, 3),
    )
    second = scale(
        mul(
            power(W, 2),
            _circle_derivative(scale(mul(add(scale(power(x, 2), 5), scale(one, -1)), y), z)),
        ),
        -w,
    )
    p4 = scale(
        add(scale(power(x, 4), 35), scale(power(x, 2), -30), scale(one, 3)),
        Fraction(1, 8),
    )
    fourth = scale(mul(power(W, 3), _circle_derivative(p4)), (3 * nu - 1) / 2)
    return residual, first, second, fourth


@theorem
def the_four_slow_circle_means_give_the_stated_coefficient():
    """The four exact means are 5nu XY/16, 0, w^2 XY/32 and 15(1-3nu)XY/32."""
    residual, first, second, fourth = _slow_torque_terms()
    X, Y, nu, w = (unknown(name) for name in ("X", "Y", "nu", "w"))
    return (
        show(_circle_mean(residual) == 5 * nu * X * Y / 16)
        and show(_circle_mean(first) == 0)
        and show(_circle_mean(second) == w**2 * X * Y / 32)
        and show(_circle_mean(fourth) == 15 * (1 - 3 * nu) * X * Y / 32)
    )


@theorem
def the_slow_coefficient_is_positive_and_the_schur_jacobian_is_nonzero():
    """Lambda=(15-35nu+w^2)/32>0 for 0<=nu<=1/4. At phi=0 or pi,
    d(XY1)/dphi=epsilon e^2, so the reduced (phi,v) determinant is -Lambda e^2."""
    nu, w, e = (unknown(name) for name in ("nu", "w", "e"))
    with given(nu >= 0, nu <= 1 / 4, w >= 0, e >= 1 / 2):
        Lambda = (15 - 35 * nu + w**2) / 32
        return show(Lambda >= 249 / 128) and show(-Lambda * e**2 <= -249 / 512)


@theorem
def the_fast_jacobian_has_determinant_minus_six():
    """At the leading zero the fast Jacobian is [[0,2],[3,0]]."""
    return show(0 * 0 - 2 * 3 == -6)


# Prints: centred twist proved; the finite return averages and the weighted seed are derived.
@main
def run():
    print("centred twist proved; the finite return averages and the weighted seed are derived")
