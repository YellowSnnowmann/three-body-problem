"""Scalar bookkeeping for H64 (leaf r2-g6c-h64-width-exponent-choice).

Notation: eps = p d with 0 < p <= 1 and 0 < d <= 1, q = 1/p, L = log q.
This file checks only arithmetic: that every power of p and d met in the
requirements is a power of eps, that a geometric sum does not depend on the
length, that a larger exponent J covers every smaller one, and that the choice
a (m + 10) < b0 makes the exponential remainder small. It proves no estimate
of notes 183 to 185. Those are the named sorries at the end.
"""

from chemlean import *


@theorem
def the_slow_gap_p5_dominates_eps5():
    """p^5 >= (p d)^5, so a gap kappa p^5 is at least kappa eps^5."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show(p**5 >= (p * d) ** 5)


@theorem
def the_slow_gap_with_one_power_of_d_dominates_eps6():
    """d p^5 >= (p d)^6 (the case a3 = 1 of r2-g2)."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show(d * p**5 >= (p * d) ** 6)


@theorem
def the_area_density_dominates_eps3():
    """2 pi p^2 d is at least 2 pi eps^3."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show(p**2 * d >= (p * d) ** 3)


@theorem
def an_inverse_power_of_d_is_an_inverse_power_of_eps():
    """p <= 1 gives eps = p d <= d, so 1/d <= 1/eps."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show(p * d <= d) and show(1 / d <= 1 / (p * d))


@theorem
def the_frequency_scale_eps3_covers_the_leading_period():
    """p^-3 d^(-3/2) <= eps^-3: with s = sqrt(d), s^2 = d, s <= 1: 1/(p^3 s^3) <= 1/(p^3 s^6)."""
    p, s = unknown("p", above=0), unknown("s", above=0)
    with given(p <= 1, s <= 1):
        return show(1 / (p**3 * s**3) <= 1 / (p**3 * s**6))


@theorem
def the_frequency_derivative_is_eps9_after_scaling_by_eps12():
    """eps^12 times eps^-3 is eps^9."""
    e = unknown("e", above=0)
    return show(e**12 * e ** (-3) == e**9)


@theorem
def the_base_shear_is_a_factor_p4_below_the_slow_gap_for_a3_zero():
    """eps^9 = p^4 d^9 p^5 <= p^4 (p^5): the ratio to the gap is at most p^4."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show((p * d) ** 9 <= p**4 * p**5)


@theorem
def the_base_shear_is_a_factor_p4_below_the_slow_gap_for_a3_one():
    """eps^9 <= p^4 (d p^5): the ratio to the gap d p^5 is at most p^4."""
    p, d = unknown("p", above=0), unknown("d", above=0)
    with given(p <= 1, d <= 1):
        return show((p * d) ** 9 <= p**4 * (d * p**5))


@theorem
def the_geometric_sum_has_a_bound_free_of_the_length():
    """If S (1-r) <= 1 then (1 + r S)(1-r) <= 1: the sums of r^l over l <= n are at most 1/(1-r) for every n."""
    r, s = unknown("r"), unknown("s")
    with given(r > 0, r < 1, s >= 0, s * (1 - r) <= 1):
        return show((1 + r * s) * (1 - r) <= 1)


@theorem
def a_larger_exponent_covers_a_smaller_one():
    """For 0 < eps <= 1, eps^J = eps^n eps^(J-n) <= eps^n when J >= n."""
    big, small, w = unknown("big", above=0), unknown("small", above=0), unknown("w", above=0)
    with given(w <= 1, big == small * w):
        return show(big <= small)


@theorem
def the_unscaling_of_the_error_adds_twelve_powers():
    """If the scaled zero error E / eps^12 must be at most u = eps^(M+5), then E <= eps^12 u = eps^(M+17)."""
    e, big, u = unknown("e", above=0), unknown("E"), unknown("u", above=0)
    with given(big / e**12 <= u):
        return show(big <= e**12 * u)


@theorem
def the_exponential_choice_beats_every_fixed_power_of_eps():
    """eps = p d, d >= exp(-a q^3), L = log q <= q. With m = B + J, 10 a q^2 >= m, a (m+10) < b0:
    m log(1/eps) <= m L + m a q^3 <= a (m+10) q^3, so
    m log(1/eps) - b0 q^3 <= -(b0 - a (m+10)) q^3 < 0.
    Hence eps^(-m) exp(-b0 q^3) <= exp(-(b0 - a(m+10)) q^3), a bound that tends to zero
    faster than every power of p, uniformly in d."""
    a, m, b0, q, ll, le = (unknown(v) for v in ("a", "m", "b0", "q", "L", "Le"))
    with given(
        a > 0, m > 0, q > 0, ll >= 0, ll <= q, 10 * a * q * q >= m, a * (m + 10) < b0,
        le <= ll + a * q**3,
        example=[a == 1, m == 1, b0 == 12, q == 4, ll == 1, le == 3],
    ):
        return (
            show(m * ll <= 10 * a * q**3)
            and show(m * le <= a * (m + 10) * q**3)
            and show(m * le - b0 * q**3 <= -(b0 - a * (m + 10)) * q**3)
            and show(-(b0 - a * (m + 10)) * q**3 < 0)
        )


@theorem
def a_polynomial_number_of_circuits_of_drift_stays_below_d():
    """Drift over a window is at most p^-k exp(-b0 q^3); log d >= -a q^3 and a k' <= ... :
    with k L <= k q <= a q^3 (a q^2 >= k) and b0 >= 2a:
    k L - b0 q^3 <= -a q^3 - (b0 - 2a) q^3 <= log d - (b0 - 2a) q^3."""
    a, k, b0, q, ll, ld = (unknown(v) for v in ("a", "k", "b0", "q", "L", "ld"))
    with given(a > 0, k > 0, q > 0, ll >= 0, ll <= q, a * q * q >= k, b0 >= 2 * a, ld >= -a * q**3):
        return show(k * ll - b0 * q**3 <= ld - (b0 - 2 * a) * q**3)


@theorem
def open_joins():
    """Inputs read from notes 183 to 185 and from the sibling leaves, named so --sorries lists them."""
    return (
        sorry("I1: (1) of note 185, F = O(exp(-b0/p^3) xi^3) with n_D derivatives, b0 = b0(n_D); read, not derived")
        and sorry("I2: (5) twist formula with relative error O(p^4) in C^8, uniform in d; sibling r2-g2-scaled-secular-d-powers has float evidence for O(p^4/d)")
        and sorry("I3: (6) C eps^-B exp(-b0/p^3) in C^8 for the lifted return map; B depends on derivative counts only; the triangular structure removes any exp(period) factor; read")
        and sorry("I4: graph iteration, zero threshold and tube entry of note 184 with eps in place of p, gaps kappa d^a3 p^5, a3 in {0,1}; read")
        and sorry("I5: area density 2 pi p^2 d on the approximate graph and the cost of coordinates in the primitive as fixed powers; read")
        and sorry("I6: invariant circle theorem with C^4 smallness of phi; source status as in note 184 and h43; not reopened")
        and sorry("I7: number of circuits in a window is polynomial in 1/p, and per-circuit drift is p^-5 times the F-error; read")
    )
