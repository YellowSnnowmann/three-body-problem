"""Scalar triangle-flow identities split from note 156.

The connection from this polynomial field to the triangle shape flow is
joined by hand in note 156. The prime operation is built as
``-P*d/dC + C*d/dP``. No external sources were used.
"""

from chemlean import *


def _triangle_flow():
    C, P, d = [unknown(name) for name in ("C", "P", "d")]
    h, k = (3 + d) / 2, (3 - d) / 2
    b = 4 * d * (1 + C)
    c = d**2 - 3 * (C**2 - P**2)
    a = 2 * d * (1 + 3 * C)

    b_prime = -4 * d * P
    c_prime = 12 * C * P
    a_prime = -6 * d * P
    p = b + c
    s = b - c
    p_prime = b_prime + c_prime
    s_prime = b_prime - c_prime
    q = p_prime / 2
    r = -s_prime / 2
    q_prime = 6 * C**2 - 2 * d * C - 6 * P**2
    r_prime = 2 * d * C + 6 * C**2 - 6 * P**2
    return C, P, d, h, k, b, a, p, s, q, r, a_prime, q_prime, r_prime


@theorem
def the_a_prime_identity():
    C, _, _, h, k, _, _, _, _, q, r, a_prime, _, _ = _triangle_flow()
    return show((1 + C) * a_prime == q * k - h * r)


@theorem
def the_q_prime_identity():
    C, _, _, h, _, b, a, p, _, _, _, _, q_prime, _ = _triangle_flow()
    return show((1 + C) * q_prime == b * h + (1 + C) * (a - 2 * p))


@theorem
def the_r_prime_identity():
    C, _, _, _, k, b, a, _, s, _, _, _, _, r_prime = _triangle_flow()
    return show((1 + C) * r_prime == -b * k + (1 + C) * (-a + 2 * s))


@theorem
def the_energy_polynomial_identity():
    C, P, d, _, _, b, a, p, s, q, r, _, _, _ = _triangle_flow()
    E = C**2 + P**2
    return show(a * b - p * s + q * r == d**4 - 8 * d**2 + 2 * d**2 * E + 9 * E**2)
