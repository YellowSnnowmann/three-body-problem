"""Join J3 of the seventh-pole leaf: the Legendre drop and the Lucas congruence mod p.

Joins by reading (no program here checks them; the markdown beside this file says more):
  J1  Textbook facts used by hand in the markdown: Lucas' theorem for binomial coefficients, the
      explicit formula P_l(X) = sum_k C(l,k) C(l+k,k) ((X-1)/2)^k, and that F_p[X] has
      Frobenius (a+b)^p = a^p + b^p. None was read here; their proofs in the markdown only use
      what the markdown itself proves, except Lucas for binomials (quoted, and checked below
      for p <= 47 only).
  J2  The step "for every odd prime p" is a hand proof (markdown sections 2 and 3). The program
      checks the same statements for every odd prime p <= 61 (drop) and p <= 47 (Lucas), and
      the algebraic symmetry the proof uses for k <= 6 with an unknown l. The all-p
      step is the named sorry in `drop_for_every_odd_prime`.
  J3  Note 127 was never read. Nothing here uses it.
Exact integer arithmetic only. No float run.
"""

from math import comb, isqrt

from chemlean import *


def primes(lo, hi):
    return [q for q in range(lo, hi + 1) if q > 1 and all(q % d for d in range(2, isqrt(q) + 1))]


def legendre_mod(l, p):
    """P_l mod p as {degree: coefficient}, from sum_k C(l,k) C(l+k,k) ((X-1)/2)^k."""
    inv2 = pow(2, -1, p)
    out = [0] * (l + 1)
    for k in range(l + 1):
        c = comb(l, k) * comb(l + k, k) % p * pow(inv2, k, p) % p
        for d in range(k + 1):  # (X-1)^k = sum C(k,d) X^d (-1)^(k-d)
            out[d] = (out[d] + c * comb(k, d) * (-1) ** (k - d)) % p
    return {d: v for d, v in enumerate(out) if v}


def term(l, k, p):
    return comb(l, k) * comb(l + k, k) % p


@theorem
def term_symmetry_for_small_k_with_unknown_l():
    """prod_{j<=k} (l+j)(l-j+1) is unchanged by l -> -1-l: the polynomial form of the symmetry."""
    l = unknown("l", "m")

    one = quantity("1 m")  # the unit of l is only a label: l is a pure number counted in metres

    def num(x, k):
        r = one**0
        for j in range(1, k + 1):
            r = r * (x + j * one) * (x - (j - 1) * one)
        return r

    return all(num(l, k) == num(-one - l, k) for k in range(1, 7))


@theorem
def termwise_symmetry_mod_p():
    """For k < p and 0 <= l < p: C(l,k)C(l+k,k) = C(p-1-l,k)C(p-1-l+k,k) mod p."""
    return all(
        term(l, k, p) == term(p - 1 - l, k, p)
        for p in primes(3, 61)
        for l in range(p)
        for k in range(p)
    )


@theorem
def terms_above_the_small_index_vanish():
    """For m < k < p: C(p-1-m,k) C(p-1-m+k,k) = 0 mod p (p divides the second factor once p-1-m+k >= p)."""
    return all(
        term(p - 1 - m, k, p) == 0
        for p in primes(3, 61)
        for m in range((p - 1) // 2)
        for k in range(m + 1, p)
    )


@theorem
def legendre_drop_with_sign_plus():
    """For (p-1)/2 < l < p, P_l = + P_(p-1-l) mod p, so s = +1 in the statement."""
    return all(
        legendre_mod(l, p) == legendre_mod(p - 1 - l, p)
        for p in primes(3, 61)
        for l in range((p - 1) // 2 + 1, p)
    )


@theorem
def sign_is_unique():
    """P_m has a nonzero X^m coefficient mod p for m < p/2, so s = -1 never works."""
    return all(
        legendre_mod(m, p).get(m, 0) != 0
        for p in primes(3, 61)
        for m in range((p - 1) // 2 + 1)
    )


@theorem
def lucas_for_legendre_small_primes():
    """P_(p+m) = X^p P_m mod p for 0 <= m < p."""
    return all(
        legendre_mod(p + m, p) == {d + p: v for d, v in legendre_mod(m, p).items()}
        for p in primes(3, 47)
        for m in range(p)
    )


@theorem
def lucas_for_the_pure_power_case():
    """P_p = X^p mod p, the case m = 0, from 1 + 2 ((X-1)/2)^p."""
    return all(legendre_mod(p, p) == {p: 1} for p in primes(3, 61))


@theorem
def lucas_binomial_factorisation():
    """C(p+m,k0+p k1) C(p+m+k0+p k1, k0+p k1) = C(m,k0) C(m+k0,k0) (1 or 2) mod p, k0 <= m."""
    return all(
        comb(p + m, k0 + p * k1) * comb(p + m + k0 + p * k1, k0 + p * k1) % p
        == comb(m, k0) * comb(m + k0, k0) * (1 + k1) % p
        for p in primes(3, 31)
        for m in range(p)
        for k0 in range(m + 1)
        for k1 in (0, 1)
    )


@theorem
def drop_for_every_odd_prime():
    """For every odd prime p: the drop (s = +1) and the Lucas congruence."""
    finite = (
        term_symmetry_for_small_k_with_unknown_l()
        and termwise_symmetry_mod_p()
        and legendre_drop_with_sign_plus()
        and sign_is_unique()
        and lucas_for_legendre_small_primes()
        and lucas_for_the_pure_power_case()
        and lucas_binomial_factorisation()
    )
    return finite and sorry(
        "all p: the markdown's sections 2 and 3, by hand. The l -> -1-l symmetry of "
        "prod (l+j)(l-j+1) for every k, the vanishing of terms k > m, and the Lucas split "
        "of the binomials, are written there and not run for every p"
    )
