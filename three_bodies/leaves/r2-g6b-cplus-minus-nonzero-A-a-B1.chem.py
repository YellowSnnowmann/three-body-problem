"""A_a, B_1 and the radial scalar of note 187 s.4 (leaf r2-g6b-cplus-minus-nonzero-A-a-B1).

Joins by reading, not checked here (all listed in the markdown):
  J1. The first orders 4 + a*delta (A_a) and 5 + a*delta (B_a), delta = lambda + v, from
      note 130 s.1 and s.3 (read, not rederived).
  J2. The bound a*lambda <= 2 from (2) of note 130 with r = 2, b = 0 (read).
  J3. The structure of the B_1 scalar: multiplier * (e.g_sigma)^p * E_sigma times common
      nonzero factors (note 130 s.2, read; the extraction as in (4) of note 129 is quoted).
      The multiplier itself is rederived by hand in the markdown; its arithmetic is checked
      below at concrete primes only.
  J4. The radial residue (3) of note 129 (statement read, derivation not rechecked).
  J5. Pole orders of the base functions: recomputed by hand in the markdown; the list of
      base functions is from note 187 s.3, s.4 and note 130 s.2.
Integer checks at named primes are exact computations, not proofs for every prime.
"""

from math import comb

from chemlean import *

# ---------------------------------------------------------------- 1. the counting


@theorem
def tie_equation_is_a_minus_one_times_delta_equals_one():
    """4 + a d = 5 + d is the same as (a-1) d = 1."""
    a, d = unknown("a"), unknown("d")
    with given(4 + a * d == 5 + d):
        return show((a - 1) * d == 1)


@theorem
def tie_below_six_forces_delta_below_one():
    """5 + d < 6 is d < 1."""
    d = unknown("d")
    with given(5 + d < 6):
        return show(d < 1)


@theorem
def tie_with_delta_below_one_forces_a_above_two():
    """d > 0, d < 1 and (a-1) d = 1 give a > 2."""
    a, d = unknown("a"), unknown("d")
    with given(d > 0, d < 1, (a - 1) * d == 1):
        show((a - 2) * d == 1 - d)
        show((a - 2) * d > 0)
        return show(a > 2)


@theorem
def a_equal_one_never_ties():
    """a = 1 gives 4 + d < 5 + d, so A_1 always comes strictly before B_1."""
    d = unknown("d")
    with given(d > 0):
        return show(4 + 1 * d < 5 + d)


@theorem
def a_equal_two_ties_only_at_order_six():
    """a = 2 and 4 + 2 d = 5 + d give d = 1 and the common order 6, not below six."""
    d = unknown("d")
    with given(4 + 2 * d == 5 + d):
        show(d == 1)
        return show(5 + d == 6)


@theorem
def delta_at_a_tie_is_one_over_a_minus_one():
    """For a >= 3 the tie value d = 1/(a-1) is at most 1/2."""
    a, d = unknown("a"), unknown("d")
    with given(a >= 3, d > 0, (a - 1) * d == 1):
        show(a - 1 >= 2)
        show(d * 2 <= 1)
        return show(d <= 1 / 2)


@theorem
def tie_example_lambda_one_half_a_three():
    """lambda = 1/2, a = 3, d = 1/2: 4 + 3/2 = 5 + 1/2 = 11/2 < 6 and a*lambda = 3/2 < 2."""
    return show(4 + 3 * (1 / 2) == 5 + 1 / 2) and show(5 + 1 / 2 < 6) and show(3 * (1 / 2) < 2)


@theorem
def a_above_two_below_six_needs_lambda_below_two_thirds():
    """4 + a d < 6, d >= lambda > 0, a >= 3 give 3 lambda < 2."""
    a, d, lam = unknown("a"), unknown("d"), unknown("lam")
    with given(lam > 0, d >= lam, a >= 3, 4 + a * d < 6):
        show(a * d >= a * lam)
        show(a * lam < 2)
        show(3 * lam <= a * lam)
        return show(3 * lam < 2)


@theorem
def lambda_one_allows_only_a_below_two():
    """lambda = 1, d >= 1: 4 + a d < 6 gives a < 2."""
    a, d = unknown("a"), unknown("d")
    with given(a >= 1, d >= 1, 4 + a * d < 6):
        show(a * d >= a)
        return show(a < 2)


@theorem
def b_one_starts_before_every_higher_b():
    """For d > 0 and a >= 2: 5 + d < 5 + a d."""
    a, d = unknown("a"), unknown("d")
    with given(d > 0, a >= 2):
        show((a - 1) * d > 0)
        return show(5 + d < 5 + a * d)


@theorem
def a_a_orders_increase_with_a():
    """For d > 0 and a < b: 4 + a d < 4 + b d, so at most one A_a per sign at a given order."""
    a, b, d = unknown("a"), unknown("b"), unknown("d")
    with given(d > 0, a < b):
        show((b - a) * d > 0)
        return show(4 + a * d < 4 + b * d)


# ---------------------------------------------------------------- 2. the B_1 multiplier


@theorem
def kepler_first_order_in_eccentricity_x():
    """x = cos E - e with E = M + e sin M, to first order: cos M - e s^2 - e.
    With s^2 + c^2 = 1 this equals c + (e/2)(c^2 - s^2) - 3e/2 (cos 2M = c^2 - s^2)."""
    s, c, e = unknown("s"), unknown("c"), unknown("e")
    with given(s**2 + c**2 == 1):
        return show(c - e * s**2 - e == c + (e / 2) * (c**2 - s**2) - 3 * e / 2)


@theorem
def kepler_first_order_in_eccentricity_y():
    """y = sqrt(1-e^2) sin E to first order is s + e s c = s + (e/2) sin 2M."""
    s, c, e = unknown("s"), unknown("c"), unknown("e")
    return show(s + e * s * c == s + (e / 2) * (2 * s * c))


PRIMES = [13, 101, 1009, 1093, 3511, 10007]


def _inv(x, p):
    return pow(x % p, p - 2, p)


@theorem
def legendre_top_coefficient_has_one_p_and_cofactor_minus_one():
    """binom(2p-2, p-1) is divisible by p, not by p^2, and binom/p = -1 mod p (named primes)."""
    ok = True
    for p in PRIMES:
        b = comb(2 * p - 2, p - 1)
        ok = ok and b % p == 0 and b % (p * p) != 0 and (b // p) % p == p - 1
    return show(ok)


@theorem
def b_one_multiplier_is_one_half_mod_p_at_named_primes():
    """alpha = 1/3, gamma = 2/3: M_(p-1) * (binom/p) / 2^(p-1) * (p-1)/2 = 1/2 mod p."""
    ok = True
    for p in PRIMES:
        a3, g3 = _inv(3, p), 2 * _inv(3, p)
        m = (a3 * pow(-g3, p - 1, p) + g3 * pow(a3, p - 1, p)) % p
        b = (comb(2 * p - 2, p - 1) // p) % p
        mult = m * b * _inv(pow(2, p - 1, p), p) * (p - 1) * _inv(2, p) % p
        ok = ok and m == 1 and mult == _inv(2, p)
    return show(ok)


@theorem
def b_one_scalar_structure_from_note_130():
    """The B_1 scalar is the multiplier times (e.g_sigma)^p E_sigma times common nonzero factors."""
    return sorry(
        "note 130 s.2 structure: the scalar of B_1 is the frequency sigma*p part of the top "
        "Legendre term after extracting the factors of (4) of note 129 and one p; read, the "
        "extraction itself is quoted. The multiplier is 1/2 mod p for every large p by the hand "
        "argument in the markdown (Wilson-type congruence); chemlean has no modular arithmetic "
        "for every p, so only named primes are checked above"
    )


# ---------------------------------------------------------------- 3. the radial scalar


@theorem
def sigma_squared_is_one_so_the_radial_sign_cancels():
    """c_sigma = i sigma h_sigma multiplies f'(sigma T) = sigma f'(T): net i sigma^2 h = i h."""
    s, h = unknown("s"), unknown("h")
    with given(s**2 == 1):
        return show(s * s * h == h)


@theorem
def sum_of_the_two_projections_is_the_first_component():
    """(N1 - i N2)/2 + (N1 + i N2)/2 = N1: real and imaginary parts."""
    n1, n2 = unknown("n1"), unknown("n2")
    return show((n1 + n1) / 2 == n1) and show((-n2 + n2) / 2 == 0)


@theorem
def apsidal_launch_with_first_component_zero_meets_note_187():
    """N = (0, 3/5, 4/5), P = (3/5, -16/25, 12/25) in binary axes (k = third axis).
    Unit, orthogonal, nl and n^2 - l^2 nonzero, A, C nonzero, A + C = 0,
    AD + JC = -nl/2, discriminants A^2 + J^2 and C^2 + D^2 nonzero."""
    i = turn(1 / 4)
    n1, n2, n3 = 0, 3 / 5, 4 / 5
    p1, p2, p3 = 3 / 5, -16 / 25, 12 / 25
    n, l = n3, p3
    a_ = (n1 - i * n2) / 2
    c_ = (n1 + i * n2) / 2
    j_ = (p1 - i * p2) / 2
    d_ = (p1 + i * p2) / 2
    return (
        show(n1**2 + n2**2 + n3**2 == 1)
        and show(p1**2 + p2**2 + p3**2 == 1)
        and show(n1 * p1 + n2 * p2 + n3 * p3 == 0)
        and show(n * l == 48 / 125)
        and show(n**2 - l**2 == 256 / 625)
        and show(a_ * c_ == 9 / 100)
        and show(a_ + c_ == 0)
        and show(a_ * d_ + j_ * c_ == -n * l / 2)
        and show((a_ * a_ + j_ * j_).im != 0)
        and show((c_ * c_ + d_ * d_).im != 0)
    )


@theorem
def mass_moment_quotient_vanishes_at_wieferich_primes():
    """alpha = 1/3, gamma = 2/3: M_p/p = 0 mod p at p = 1093 and 3511 (2^(p-1) = 1 mod p^2),
    and not at 13, 101, 1009, 10007. 1093 = 1 mod 4, so i lies in its prime field."""
    vanish, stay = [1093, 3511], [13, 101, 1009, 10007]
    ok = 1093 % 4 == 1
    for p in vanish + stay:
        # M_p * 3^p = (-2)^p + 2 ; M_p/p = 0 mod p iff p^2 divides 2 - 2^p
        num = (-2) ** p + 2
        hit = num % (p * p) == 0
        ok = ok and hit == (p in vanish) and (pow(2, p - 1, p * p) == 1) == (p in vanish)
    return show(ok)


@theorem
def radial_scalar_is_frobenius_of_first_component():
    """c_+ - c_- = -i c (M_p/p) [(e.g_+)^p + (e.g_-)^p] = -i c (M_p/p) e_1(t^p) mod p."""
    return sorry(
        "reading of (3) of note 129 (statement read, derivation quoted) with the signed-time "
        "convention of note 187 s.2; then the freshman's dream and Fermat on series with "
        "coefficients in the prime field (textbook)"
    )
