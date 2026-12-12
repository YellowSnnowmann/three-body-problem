"""Exact initial tests for the pericentre clearance bound in note 103.

Joins by reading: the energy, outer-vector and clearance comparisons are
those stated in note 103. The returned bounded diameter applies only until
the first breach of the distance floor. No external sources are used.
"""

from fractions import Fraction
from math import isqrt

from b_forced_diameter import _pair_candidates, _rational


def classify(rows, gravity=1, cutoff=Fraction(1, 1000), slack=Fraction(1, 2)):
    """Classify an exact three-body start by note 103, or return None.

    Rows contain ``(mass, position, velocity)`` in physical units, in a
    common two or three dimensional space. The result gives the qualifying
    pair and kind; bounded results also include their exact diameter bound.
    """
    from b_high_binding import _dot, _sign

    slack = _rational(slack, "slack")
    if not 0 < slack <= 1:
        raise ValueError("slack must lie in (0, 1]")

    for data in _pair_candidates(rows, gravity, cutoff):
        m1, m2, m3 = data.masses
        pair_mass = m1 + m2
        R2 = _dot(data.outer_position, data.outer_position)
        gamma = m3 / pair_mass
        K = 1 + gamma
        nu = m1 * m2 / pair_mass**2
        lambda_ = gamma / nu
        rho = lambda_ / K
        P = data.h_squared / (gravity * sum(data.masses) * cutoff)
        H = isqrt(P.numerator // P.denominator)
        C = max(Fraction(10), lambda_, K, 1 / nu, 1 / gamma)
        if H < C**160 or slack < C**90 / H:
            continue

        gap = slack * gamma / P**3
        energy_threshold = gravity * m1 * m2 / cutoff * (Fraction(-1, 2) + 2 * gamma / P**3 - gap)
        if not data.binding_at_least(-energy_threshold):
            continue

        s_dot_N_squared = _dot(data.inner_spin, data.outer_position) ** 2 / (
            gravity * pair_mass * cutoff * R2
        )
        scaled_outer_speed = data.outer_speed_squared * cutoff / (2 * gravity * pair_mass)
        # J is represented as rational coefficients times square roots of R2.
        J_terms = [
            (rho * scaled_outer_speed, Fraction(1)),
            (-rho * K * cutoff / R2, R2),
            (
                -gamma * cutoff**3 / (4 * R2**2) * (1 - 3 * s_dot_N_squared),
                R2,
            ),
        ]
        below_bound = _sign([*J_terms, (gap / 2, Fraction(1))])
        if below_bound < 0:
            return {
                "pair": data.pair,
                "kind": "bounded_until_breach",
                "diameter": 16 * C * cutoff / gap,
            }
        above_hit = _sign([*J_terms, (gap / 8, Fraction(1))])
        if above_hit <= 0:
            return {"pair": data.pair, "kind": "hit"}
        return {"pair": data.pair, "kind": "hit_or_escape"}
    return None
