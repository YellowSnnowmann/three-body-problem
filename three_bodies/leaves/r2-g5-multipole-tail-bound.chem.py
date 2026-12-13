"""Lemma r2-g5-multipole-tail-bound: arithmetic of the geometric tail bound.

Joins made by reading, not checked here (see the top of the markdown file):
  J1. U_n(b;N) is the inner-orbit average of |rho|^n P_n(rho.N/|rho|) with a fixed shift
      rho = q - lambda b, |lambda| <= 1, and N(theta) = cos(theta) k + sin(theta) g with the
      inner ellipse frozen (the rule of note 183 section 3).
  J2. Bernstein's inequality for real trigonometric polynomials (quoted, not read here).
  J3. The finite parity table for n = 5, 6 (h24 section 4), quoted.
No outside source is read by this program.
"""

from fractions import Fraction as Rat

from chemlean import *


def _half_coefficients(count):
    """a_k = (1/2)_k / k! = C(2k,k)/4^k, the coefficients of (1 - t)^(-1/2)."""
    out = [Rat(1)]
    for k in range(1, count):
        out.append(out[-1] * Rat(2 * k - 1, 2 * k))
    return out


@theorem
def legendre_fourier_coefficients_are_positive_and_sum_to_one():
    """P_n(cos phi) = sum_k a_k a_(n-k) cos((n-2k) phi), all coefficients > 0, sum 1.

    The sum is the coefficient of t^n in (1-t)^(-1/2) squared, i.e. in (1-t)^(-1) = 1.
    So |P_n(cos phi)| <= 1 for real phi. Checked here for n <= 60.
    """
    a = _half_coefficients(61)
    ok = True
    for n in range(61):
        terms = [a[k] * a[n - k] for k in range(n + 1)]
        ok = ok and all(t > 0 for t in terms) and sum(terms) == 1
    return show(ok)


@theorem
def legendre_series_matches_the_fourier_form_at_low_degree():
    """P_2(cos phi) = (3 cos 2phi + 1)/4: a_0 a_2 = 3/8 twice, a_1^2 = 1/4."""
    a = _half_coefficients(3)
    return show(a[0] * a[2] == Rat(3, 8)) and show(a[1] * a[1] == Rat(1, 4))


def _series_product(left, right, order):
    out = [Rat(0)] * order
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j < order:
                out[i + j] += x * y
    return out


@theorem
def the_tail_sums_have_closed_forms():
    """sum_k (k+1)^j t^k = 1/(1-t), 1/(1-t)^2, (1+t)/(1-t)^3 for j = 0, 1, 2.

    Checked as power series up to t^50 (the identities are classical). At t = 1/2 they
    are 2, 4, 12.
    """
    order = 50
    one_minus = [Rat(1), Rat(-1)] + [Rat(0)] * (order - 2)
    s0 = [Rat(1)] * order
    s1 = [Rat(k + 1) for k in range(order)]
    s2 = [Rat((k + 1) ** 2) for k in range(order)]
    p1 = _series_product(one_minus, s0, order)
    p2 = _series_product(one_minus, _series_product(one_minus, s1, order), order)
    p3 = _series_product(
        one_minus, _series_product(one_minus, _series_product(one_minus, s2, order), order), order
    )
    unit = [Rat(1)] + [Rat(0)] * (order - 1)
    plus = [Rat(1), Rat(1)] + [Rat(0)] * (order - 2)
    half = Rat(1, 2)
    return (
        show(p1 == unit)
        and show(p2 == unit)
        and show(p3 == plus)
        and show(Rat(1) / (1 - half) == 2)
        and show(Rat(1) / (1 - half) ** 2 == 4)
        and show((1 + half) / (1 - half) ** 3 == 12)
    )


@theorem
def the_index_shift_inequality():
    """(M + k)^j <= M^j (1 + k)^j for M >= 1, k >= 0 (M + k <= M (1 + k)); checked, j <= 2."""
    ok = all(
        (m + k) ** j <= m**j * (1 + k) ** j
        for m in range(1, 80)
        for k in range(0, 80)
        for j in range(3)
    )
    return show(ok)


@theorem
def the_corrected_geometric_constant_is_attained_at_M_equals_5():
    """For rho* <= 5/2 and M >= 5, M^j (5/2)^(M-2) <= 5^j (5/2)^3 4^(M-5), j = 0, 1, 2.

    The ratio f(M+1)/f(M) = ((M+1)/M)^j (5/8) <= (6/5)^2 (5/8) = 9/10 < 1 for M >= 5.
    The program checks that ratio bound exactly and the inequality for 5 <= M <= 200.
    """
    ratio_ok = Rat(6, 5) ** 2 * Rat(5, 8) < 1
    ok = all(
        Rat(m) ** j * Rat(5, 2) ** (m - 2) <= Rat(5) ** j * Rat(5, 2) ** 3 * Rat(4) ** (m - 5)
        for m in range(5, 201)
        for j in range(3)
    )
    return show(ratio_ok) and show(ok)


@theorem
def the_original_form_needs_a_polynomial_factor():
    """The claimed C_M <= C (2/R0)^(M-5) is not implied: M^j (2/R0)^(M-2) / (2/R0)^(M-5)
    = M^j (2/R0)^3 grows without bound in M for j >= 1. With ratio 4/R0 it is bounded."""
    r0 = Rat(100)
    return show(Rat(10**6) * (2 / r0) ** 3 == 8) and show(Rat(10**9) * (2 / r0) ** 3 > 7000)


@theorem
def the_relative_order_count_of_the_n_th_term():
    """With R >= R0/p^2 and rho* = 2: term n over term 2 is <= (2 p^2/R0)^(n-2).

    So n = 4 is relative p^4, n = 5 is p^6, n = 7 is p^10. Exponent 2(n-2) = 2n-4.
    """
    return show(all(2 * (n - 2) == 2 * n - 4 for n in range(2, 50))) and show(
        [2 * n - 4 for n in (4, 5, 6, 7)] == [4, 6, 8, 10]
    )


@theorem
def bernstein_for_the_trigonometric_polynomial_and_the_orbit_average():
    """Open as a program: quoted, not re-derived (join J2) and the form of U_n (join J1)."""
    return sorry(
        "Bernstein: a real trigonometric polynomial T of degree n has sup|T^(j)| <= n^j sup|T|;"
        " P_n(s cos(theta - theta0)) is one with sup <= 1 for 0 <= s <= 1. And the n-th term"
        " of the averaged potential is that function times |rho|^n, averaged over the inner orbit"
    )


@theorem
def the_finite_parity_improvement_for_n_5_and_6():
    """Open as a program: n = 5 and n = 6 reach p^8 only through the parity table of h24."""
    return sorry(
        "n = 5: circle part P5(0) P5(x) = 0 and the e part is p^8; n = 6 is p^8. Quoted from"
        " h24-slow-row-correction-terms section 4, not re-derived here"
    )
