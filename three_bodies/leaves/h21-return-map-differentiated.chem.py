"""Checks for h21-return-map-differentiated (leaf of H21).

Joins by reading (no program checks them):
* the outer vectors of note 95: h = Y x V, A = V x h / K - N, B = |V|^2/2 - K/R, taken in the
  outer orbit plane, so the two-dimensional identities below are those of note 95 line 112;
* the band of note 183 section 1: 0 < b0 <= -B/p^2 <= b1 < K/2, |L| = rho sqrt(K)/p, and
  C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H);
* the shape of the truncated Hamiltonian, a polynomial in p from p^6 on with coefficients smooth
  through p = 0 (sibling leaf h21-equivariant-normal-form, its J2 and J6), and its remainder bound
  with derivatives. These two are the sorries at the end.
The smooth-dependence, Hadamard and Gronwall steps are by hand in the markdown.
"""

from chemlean import *

# ---------------------------------------------------------------- outer Kepler identities


@theorem
def osculating_conic_radius():
    """R W = Q with W = 1 + A.N and Q = h^2/K, for A = V x h/K - Y/R in the orbit plane."""
    y1, y2, v1, v2 = unknown("Y1"), unknown("Y2"), unknown("V1"), unknown("V2")
    k, r = unknown("K"), unknown("R")
    h = y1 * v2 - y2 * v1
    with given(k > 0, r > 0, r**2 == y1**2 + y2**2):
        a1 = v2 * h / k - y1 / r
        a2 = -v1 * h / k - y2 / r
        return show(r + a1 * y1 + a2 * y2 == h**2 / k)


@theorem
def eccentricity_from_energy():
    """|A|^2 = 1 + 2 B h^2 / K^2 with B = |V|^2/2 - K/R."""
    y1, y2, v1, v2 = unknown("Y1"), unknown("Y2"), unknown("V1"), unknown("V2")
    k, r = unknown("K"), unknown("R")
    h = y1 * v2 - y2 * v1
    with given(k > 0, r > 0, r**2 == y1**2 + y2**2):
        a1 = v2 * h / k - y1 / r
        a2 = -v1 * h / k - y2 / r
        b = (v1**2 + v2**2) / 2 - k / r
        return show(a1**2 + a2**2 == 1 + 2 * b * h**2 / k**2)


@theorem
def eccentricity_in_band_variables():
    """With beta = -B/p^2 and eta^2 = p^2 H^2/K, |A|^2 = 1 - 2 beta eta^2 / K."""
    e2, b, hh, k, p = unknown("e2"), unknown("B"), unknown("H"), unknown("K"), unknown("p")
    beta, eta2 = unknown("beta"), unknown("eta2")
    with given(
        k > 0,
        p > 0,
        e2 * k**2 == k**2 + 2 * b * hh**2,
        b == -beta * p**2,
        eta2 * k == p**2 * hh**2,
    ):
        return show(e2 * k == k - 2 * beta * eta2)


# ---------------------------------------------------------------- the outer spin length


@theorem
def scaled_outer_spin_is_near_one():
    """eta = p H/sqrt(K) solves eta^2 + 2 t eta = 1 - q, where t = p C/(rho sqrt K) and
    q = p^2/(rho^2 K), by the definition of C and |L| = rho sqrt(K)/p. If |t|, q <= eps <= 1/8
    then |eta^2 - 1| <= 5 eps."""
    eta, t, q, eps = unknown("eta"), unknown("t"), unknown("q"), unknown("eps")
    with given(
        eta > 0,
        eta**2 + 2 * t * eta == 1 - q,
        t <= eps,
        -eps <= t,
        q >= 0,
        q <= eps,
        eps > 0,
        eps <= exact("1/8"),
    ):
        below_two = show(eta < 2)
    with given(
        eta > 0,
        eta < 2,
        eta**2 + 2 * t * eta == 1 - q,
        t <= eps,
        -eps <= t,
        q >= 0,
        q <= eps,
        eps > 0,
    ):
        return below_two and show(eta**2 <= 1 + 5 * eps) and show(eta**2 >= 1 - 5 * eps)


@theorem
def scaled_definition_of_c_gives_the_eta_equation():
    """rho^2 H^2 + 2 rho C H = |L|^2 - 1 with |L|^2 = rho^2 K/p^2, times p^2/(rho^2 K)."""
    rho, hh, c, k, p = unknown("rho"), unknown("H"), unknown("C"), unknown("K"), unknown("p")
    rk = unknown("sqrtK")
    with given(rho > 0, k > 0, p > 0, rk > 0, rk**2 == k):
        with given(rho**2 * hh**2 + 2 * rho * c * hh == rho**2 * k / p**2 - 1):
            eta = p * hh / rk
            t = p * c / (rho * rk)
            q = p**2 / (rho**2 * k)
            return show(eta**2 + 2 * t * eta == 1 - q)


# ---------------------------------------------------------------- the compact regular domain


@theorem
def band_gives_eccentricity_strictly_inside_zero_one():
    """0 < b0 <= beta <= b1, 2 b1 (1 + d) < K, 0 <= d < 1, |eta^2 - 1| <= d give
    0 < 1 - 2 b1 (1+d)/K <= |A|^2 <= 1 - 2 b0 (1-d)/K < 1."""
    b0, b1, beta, k, d, eta2 = (
        unknown("b0"),
        unknown("b1"),
        unknown("beta"),
        unknown("K"),
        unknown("d"),
        unknown("eta2"),
    )
    with given(
        b0 > 0,
        b0 <= beta,
        beta <= b1,
        k > 0,
        d >= 0,
        d < 1,
        2 * b1 * (1 + d) < k,
        eta2 <= 1 + d,
        eta2 >= 1 - d,
        example=[b0 == 1, beta == 1, b1 == 1, k == 10, d == 0, eta2 == 1],
    ):
        e2 = 1 - 2 * beta * eta2 / k
        return (
            show(e2 >= 1 - 2 * b1 * (1 + d) / k)
            and show(1 - 2 * b1 * (1 + d) / k > 0)
            and show(e2 <= 1 - 2 * b0 * (1 - d) / k)
            and show(1 - 2 * b0 * (1 - d) / k < 1)
        )


@theorem
def conic_factor_is_bounded_below():
    """x^2 + y^2 = 1 and X^2 + Y^2 <= a^2 with a > 0 give W = 1 + X x + Y y >= 1 - a."""
    x, y, bx, by, a = unknown("x"), unknown("y"), unknown("X"), unknown("Y"), unknown("a")
    with given(a > 0, x**2 + y**2 == 1, bx**2 + by**2 <= a**2):
        step = show(a * (a + bx * x + by * y) >= 0, using=[a * x + bx, a * y + by])
    with given(a > 0, a * (a + bx * x + by * y) >= 0):
        return step and show(1 + bx * x + by * y >= 1 - a)


# ---------------------------------------------------------------- powers of p


@theorem
def d_term_in_the_slow_chart():
    """p^12 D, revolution p^-3: spin and b move p^9, outer scaled p^10. In the chart
    u = b/p^2 and v = (C - sigma p)/p^2 this is p^7; X, Y1, phi feel the frame, p^9."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**12 / p**3 == p**9)
            and show(p * p**12 / p**3 == p**10)
            and show(p**9 / p**2 == p**7)
        )


@theorem
def d_term_is_below_the_stated_errors_of_2():
    """Errors of (2) per revolution, Delta = p^3 times O(p): u at p^4; v at p^4 p / p^2 times
    p^3 = p^6; phi at p^3 p^3 = p^6. D gives p^7, p^7, p^9."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**7 / (p**3 * p) == p**3)
            and show(p**7 / (p**3 * p**4 * p / p**2) == p)
            and show(p**9 / (p**3 * p**3) == p**3)
        )


@theorem
def remainder_budget_with_kappa_five():
    """Remainder p^n; slow time p^-3; chart division p^-2 (kappa = 5); C^8 loses p^-24.
    n = N + 29 gives p^N. Checked for N = 4, 8, 12 (exponents must be numbers)."""
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**33 / p**3 / p**2 / p**24 == p**4)
            and show(p**37 / p**3 / p**2 / p**24 == p**8)
            and show(p**41 / p**3 / p**2 / p**24 == p**12)
        )


# ---------------------------------------------------------------- what is not shown here


@theorem
def truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients():
    """E_trunc = -1/(2 I^2) + rho B - sum_{w=6}^{n-1} p^w E_w(zeta; p), E_w smooth in (zeta, p)
    through p = 0 on the compact regular domain, independent of lambda, rotation invariant.
    The p^12 D term is one of these."""
    return sorry(
        "normal form (1) of note 183 with smooth p-dependence: sibling leaf "
        "h21-equivariant-normal-form, its joins J2 and J6 (analyticity of the multipole "
        "series in p), not shown there or here"
    )


@theorem
def remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables():
    """The remainder of (1) and its derivatives to order 9 in zeta are O(p^n) on a smaller
    domain, uniformly, for each fixed n."""
    return sorry(
        "derivative bounds of the remainder of (1): note 183 s.1 'same error estimates hold "
        "with any preassigned finite number of derivatives'; sibling leaf section 4, "
        "proved-conditional there"
    )
