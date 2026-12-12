"""Exact rational bounds for the diameter test.

This module evaluates the constants stated in note 17 for each choice of
inner pair. All inputs and outputs are exact fractions. Joins by reading:
the formulas defining the constants and the theorem that turns the energy
threshold into a diameter bound are supplied by note 17; this file checks
neither the mechanics nor those joins.
"""

from fractions import Fraction


def _rational(value, name):
    """Convert an integer or Fraction to Fraction, rejecting inexact inputs."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an integer or Fraction, not {type(value).__name__}")
    return Fraction(value)


def diameter_bounds(masses, gravity, cutoff, initial_diameter):
    """Return the greatest energy threshold and diameter bound over all three pairs.

    `masses` has three positive rational entries. `gravity`, `cutoff`, and
    `initial_diameter` are positive rationals, with `initial_diameter >= cutoff`.
    The result is a dictionary with `threshold`, `diameter`, and a `pairs`
    list containing the exact constants for each unordered pair.
    """
    masses = tuple(_rational(mass, f"mass {i}") for i, mass in enumerate(masses))
    if len(masses) != 3:
        raise ValueError("exactly three masses are required")
    gravity = _rational(gravity, "gravity")
    cutoff = _rational(cutoff, "cutoff")
    initial_diameter = _rational(initial_diameter, "initial_diameter")
    if any(mass <= 0 for mass in masses):
        raise ValueError("masses must be positive")
    if gravity <= 0 or cutoff <= 0:
        raise ValueError("gravity and cutoff must be positive")
    if initial_diameter < cutoff:
        raise ValueError("initial_diameter must be at least cutoff")

    diameter_ratio = initial_diameter / cutoff
    pairs = []
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        mi, mj, mk = masses[i], masses[j], masses[k]
        pair_mass = mi + mj
        gamma = mk / pair_mass
        nu = mi * mj / pair_mass**2
        lambda_ = gamma / nu
        K = 1 + gamma
        P = 1 + lambda_
        U = 1 + 2 * P
        V = 1 + 2 * P * K / lambda_
        H = diameter_ratio * V + (K / lambda_) * (diameter_ratio + 5) * U
        C = max(10, diameter_ratio, V, H, P, K, 1 / nu)
        S = 10**16 * C**2
        eta = gamma / S**3
        L = 10**5 * S**3 / nu
        threshold = gravity * mi * mj / cutoff * (Fraction(1, 2) - eta / 1000)
        pairs.append(
            {
                "pair": (i, j),
                "third": k,
                "gamma": gamma,
                "nu": nu,
                "lambda": lambda_,
                "K": K,
                "P": P,
                "U": U,
                "V": V,
                "H": H,
                "C": C,
                "S": S,
                "eta": eta,
                "L": L,
                "threshold": threshold,
                "diameter": cutoff * (L + 3 * P),
            }
        )

    return {
        "threshold": max(row["threshold"] for row in pairs),
        "diameter": max(row["diameter"] for row in pairs),
        "pairs": pairs,
    }
