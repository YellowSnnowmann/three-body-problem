"""Scalar Euler shape-flow identities split from note 148.

The identification of this polynomial vector field with the reduced shape
flow is joined by hand in note 148. The prime operation is built by hand as
``-P*d/dC + C*d/dP``. No external sources were used.
"""

from chemlean import *


def _shape_flow():
    C, P, D = [unknown(name) for name in ("C", "P", "D")]
    m = 3 * D + 1
    b = (1 + C) * (m + C)
    c = 3 * D * m / 4 + D * C - (C**2 - P**2) / 2
    a = ((2 - D) * m + (3 * m + 1 - D) * C + 2 * (C**2 + P**2)) / 2

    b_prime = -P * (m + 1 + 2 * C)
    c_prime = P * (2 * C - D)
    a_prime = -P * (3 * m + 1 - D) / 2
    p = b + c
    s = b - c
    p_prime = b_prime + c_prime
    s_prime = b_prime - c_prime
    q = p_prime / 2
    r = -s_prime / 2

    b_second = -C * (m + 1 + 2 * C) + 2 * P**2
    c_second = C * (2 * C - D) - 2 * P**2
    q_prime = (b_second + c_second) / 2
    r_prime = -(b_second - c_second) / 2
    return C, P, D, b, c, a, p, s, q, r, a_prime, q_prime, r_prime


@theorem
def the_a_prime_identity():
    C, _, D, _, _, _, _, _, q, r, a_prime, _, _ = _shape_flow()
    return show((1 + C) * a_prime == q * (1 - D) - (1 + 2 * D) * r)


@theorem
def the_q_prime_identity():
    C, _, D, b, _, a, p, _, _, _, _, q_prime, _ = _shape_flow()
    return show((1 + C) * q_prime == b * (1 + 2 * D) + (1 + C) * (a - 2 * p))


@theorem
def the_r_prime_identity():
    C, _, D, b, _, a, _, s, _, _, _, _, r_prime = _shape_flow()
    return show((1 + C) * r_prime == -b * (1 - D) + (1 + C) * (-a + 2 * s))


@theorem
def the_energy_polynomial_identity():
    C, P, D, b, _, a, p, s, q, r, _, _, _ = _shape_flow()
    return show(
        16 * (a * b - p * s + q * r)
        == (3 * D + 1) ** 2 * (9 * D**2 - 8 * D)
        + 4 * D * (D + 3) * (C**2 + P**2)
        + 4 * (C**2 + P**2) ** 2
    )
