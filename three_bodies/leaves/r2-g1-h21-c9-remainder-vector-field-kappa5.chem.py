"""Exponent bookkeeping for r2-g1-h21-c9-remainder-vector-field-kappa5 (see the .md of the same name).

Joins by reading, not checked here (the markdown lists them as J1 to J6):
  J1  the tube of fixed width in the scaled variables, with sup |R| <= C p^n there;
  J2  the Poisson tensor in the scaled variables has C^9-bounded entries (outer block times p/rho);
  J3  the chart functions have the gradient sizes stated in section 2 and are C^9 bounded after the
      stated power of p is taken out (note 184 section 2, h21-return-map-differentiated section 3);
  J4  the truncated field g, in theta-time, is bounded in C^9 in the slow rows and by p^-3 in lambda,
      and Theta >= Theta_min > 0 (h21-return-map-differentiated section 4);
  J5  SO(3) invariance of R, so the reduced chart brackets equal the full ones.
Checked below: only powers of p. Exponents must be numbers; n = 12, 20, 30 are checked. A float run is
not used.
"""

from chemlean import *


@theorem
def slow_rows_cost_five_powers():
    """Rows u, v, t: chart gradient p^-2, bracket of R is p^n, clock p^-3. So p^(n-5)."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**12 * p**-2 * p**-3 == p**7)
            and show(p**20 * p**-2 * p**-3 == p**15)
            and show(p**30 * p**-2 * p**-3 == p**25)
        )


@theorem
def energy_row_costs_five_powers_too():
    """Row e = (E_tr + 1/2)/p^2: {E_tr, R} is p^n, then p^-2 and p^-3. Same eps."""
    p = unknown("p")
    with given(p > 0):
        return show(p**12 * p**-2 * p**-3 == p**7) and show(p**30 * p**-2 * p**-3 == p**25)


@theorem
def frame_and_outer_rows_are_cheaper():
    """Rows with O(1) gradient (phi, outer slow variables, lambda direct bracket): p^n * p^-3 = p^(n-3),
    and the outer-outer block carries p/rho: p^(n+1) * p^-3 = p^(n-2). All are at most p^(n-5)."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**12 * p**-3 == p**9)
            and show(p**13 * p**-3 == p**10)
            and show(p**9 <= p**7)
            and show(p**10 <= p**7)
        )


@theorem
def clock_perturbation_in_slow_rows_is_cheap():
    """Quotient of brackets. The correction -g d/(c + d) with g bounded, d = {theta, R} = O(p^n),
    c = p^3 Theta: size p^n / p^3 = p^(n-3). At most p^(n-5)."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**12 / p**3 == p**9) and show(p**9 <= p**7) and show(p**30 / p**3 == p**27)


@theorem
def lambda_row_costs_six_powers_unless_clock_is_outer_only():
    """lambda row: leading rate g_lambda = p^-3 w. Clock error d = {theta, R}.
    If d = O(p^n) (theta depends on the frame, hence on spin): p^-3 * p^-3 * p^n = p^(n-6).
    If d = O(p^(n+1)) (theta a function of the outer variables only): p^(n-5).
    The direct bracket {lambda, R} / p^3 is p^(n-3) in both cases."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**12 * p**-3 * p**-3 == p**6)
            and show(p**20 * p**-3 * p**-3 == p**14)
            and show(p**13 * p**-3 * p**-3 == p**7)
            and show(p**21 * p**-3 * p**-3 == p**15)
            and show(6 == 5 + 1)
        )


@theorem
def kappa_does_not_depend_on_n():
    """The loss is the sum of fixed scalings: 3 (clock) + 2 (chart division) [+ 1 for the lambda row].
    n enters only in p^n. So n - kappa = n - 5 for every n; the check is the exponent identity for
    three values of n. The derivative order 9 is fixed before n and costs no power of p."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**9 * p**-5 == p**4)
            and show(p**19 * p**-5 == p**14)
            and show(p**29 * p**-5 == p**24)
            and show(3 + 2 == 5)
        )


@theorem
def if_the_tube_were_in_unscaled_outer_variables_the_loss_is_still_fixed():
    """Warning case. A fixed-width tube in Y (not in Y~ = p^2 Y) costs p^-2 per Y~ derivative, so at most
    p^-18 more in C^9. Still independent of n: 5 + 18 = 23."""
    p = unknown("p")
    with given(p > 0):
        return show(p**30 * p**-5 * p**-18 == p**7) and show(5 + 2 * 9 == 23)


@theorem
def cauchy_estimates_and_faa_di_bruno_give_c9_bounds_of_the_composite():
    """sup |R| <= C p^n on a tube of width delta gives |D^a R| <= a! delta^-|a| C p^n on width delta/2,
    for |a| <= 10; the k-th derivative in z of (D R) o Phi is a sum of terms each with one factor
    D^i (D R) = O(p^n) and factors D^j Phi = O(1); the quotient by c + d is a smooth function."""
    return sorry(
        "calculus: Cauchy estimates, Faa di Bruno, derivative of a quotient; hand proof in section 4 "
        "of the markdown. Linear in R, so the constant is K * C with K independent of n"
    )


@theorem
def the_chart_gradients_and_the_truncated_field_are_as_stated():
    """J3 and J4: gradient sizes of u, v, t, e (p^-2), phi, lambda, theta (1); g bounded; Theta > 0."""
    return sorry(
        "hand joins J3, J4: h21-return-map-differentiated sections 3 and 4 and note 184 section 2; "
        "not reproved here"
    )
