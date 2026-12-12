"""Exact fixed-energy launch arcs for a very light, distant third body.

All inputs and outputs are integers or :class:`fractions.Fraction`.  The
Jacobi inner vector is ``q = x_2 - x_1`` and the outer vector is the third
body relative to the centre of mass of bodies 1 and 2.  Returned Cartesian
rows are ``(mass, position, velocity)`` in the barycentric frame.

The step from this launch data to the dynamics in note 24 is by hand.
The point-mass outer energy parameter b alone does not decide the orbit.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector: TypeAlias = tuple[Q, Q]
Body: TypeAlias = tuple[Q, Vector, Vector]

_H = Q(8, 5)


def _fraction(value: int | Fraction, name: str) -> Q:
    if not isinstance(value, int | Fraction):
        raise TypeError(f"{name} must be an integer or Fraction")
    return Q(value)


@dataclass(frozen=True)
class Launch:
    """One exact section state and its conserved quantities."""

    epsilon: Q
    lam: Q
    m: int
    parameter: Q
    S: Q
    p: Q
    v: Q
    b: Q
    rows: tuple[Body, Body, Body]
    energy: Q
    momentum: Vector
    angular_momentum: Q

    @property
    def safe(self) -> bool:
        """Whether the launch is outward, noncollisional, and inner elliptic."""
        inner_kepler_energy = self.p**2 / 2 - Q(1, 2) - self.epsilon
        return (
            self.v > 0
            and 1 / (1 + self.epsilon) < self.S
            and inner_kepler_energy < 0
            and self.angular_momentum > 0
        )


def launch(
    epsilon: int | Fraction,
    lam: int | Fraction,
    m: int,
    parameter: int | Fraction = 0,
) -> Launch:
    """Build a rational launch on the fixed energy and angular momentum arc.

    The masses are ``1, epsilon, lam*epsilon``.  ``m`` is a positive integer,
    ``S=(m^2+h^2)/2`` and ``v0=m/S``.  The rational parameter is restricted to
    ``(f/n)*parameter**2 < 1`` so the third body's radial velocity is outward.
    """
    eps, lam_, t = (
        _fraction(epsilon, "epsilon"),
        _fraction(lam, "lambda"),
        _fraction(parameter, "parameter"),
    )
    if eps <= 0 or lam_ <= 0:
        raise ValueError("epsilon and lambda must be positive")
    if not isinstance(m, int) or m < 2:
        raise ValueError("m must be an integer at least 2")
    if t < 0:
        raise ValueError("the parameter must be nonnegative")

    pair_mass = 1 + eps
    total_mass = pair_mass + lam_ * eps
    n = eps / pair_mass
    f = pair_mass * lam_ * eps / total_mass
    ratio = f / n
    if ratio * t**2 >= 1:
        raise ValueError("parameter is outside the outward branch")

    S = (m**2 + _H**2) / 2
    v0 = Q(m) / S
    p = 2 * ratio * t * v0 / (1 + ratio * t**2)
    v = v0 * (1 - ratio * t**2) / (1 + ratio * t**2)

    q: Vector = (Q(1), Q(0))
    u: Vector = (p, Q(1))
    Y: Vector = (S, Q(0))
    V: Vector = (v, _H / S)

    # Set the total centre of mass and its velocity to zero.
    centre: Vector = (-lam_ * eps * S / total_mass, Q(0))
    centre_velocity: Vector = (-lam_ * eps * v / total_mass, -lam_ * eps * _H / (total_mass * S))
    x1 = (centre[0] - eps * q[0] / pair_mass, Q(0))
    x2 = (centre[0] + q[0] / pair_mass, Q(0))
    x3 = (centre[0] + Y[0], Q(0))
    u1 = (centre_velocity[0] - eps * u[0] / pair_mass, centre_velocity[1] - eps / pair_mass)
    u2 = (centre_velocity[0] + u[0] / pair_mass, centre_velocity[1] + 1 / pair_mass)
    u3 = (centre_velocity[0] + V[0], centre_velocity[1] + V[1])
    masses = (Q(1), eps, lam_ * eps)
    rows: tuple[Body, Body, Body] = (
        (masses[0], x1, u1),
        (masses[1], x2, u2),
        (masses[2], x3, u3),
    )

    energy = _energy(rows)
    momentum = tuple(sum((mass * vel[k] for mass, _, vel in rows), Q(0)) for k in range(2))
    angular_momentum = sum(
        (mass * (pos[0] * vel[1] - pos[1] * vel[0]) for mass, pos, vel in rows), Q(0)
    )
    K = total_mass
    b = -((v**2 + (_H / S) ** 2) / 2 - K / S) / eps
    return Launch(eps, lam_, m, t, S, p, v, b, rows, energy, momentum, angular_momentum)


def _energy(rows: tuple[Body, Body, Body]) -> Q:
    kinetic = sum((mass * (vel[0] ** 2 + vel[1] ** 2) / 2 for mass, _, vel in rows), Q(0))
    potential = Q(0)
    for i in range(3):
        mi, pi, _ = rows[i]
        for j in range(i + 1, 3):
            mj, pj, _ = rows[j]
            dx, dy = pi[0] - pj[0], pi[1] - pj[1]
            # All section positions are collinear, so each positive distance is rational.
            if dy != 0 or dx == 0:
                raise ArithmeticError("expected distinct collinear section positions")
            distance = abs(dx)
            potential -= mi * mj / distance
    return kinetic + potential


@dataclass(frozen=True)
class ParameterBand:
    """Certified rational parameter brackets for ``b`` in ``[beta, 2*beta]``.

    Each target bracket ``(lo, hi)`` satisfies ``b(lo) <= target <= b(hi)``.
    ``interval`` is the guaranteed interior parameter interval between those
    two target brackets.
    """

    beta: Q
    beta_bracket: tuple[Q, Q]
    twice_beta_bracket: tuple[Q, Q]

    @property
    def interval(self) -> tuple[Q, Q]:
        """The rational interval whose launches satisfy beta <= b <= 2 beta."""
        return self.beta_bracket[1], self.twice_beta_bracket[0]


def bracket_b_band(
    epsilon: int | Fraction,
    lam: int | Fraction,
    m: int,
    beta: int | Fraction,
    *,
    bits: int = 96,
) -> ParameterBand:
    """Bracket the increasing-branch parameters where ``b=beta`` and ``b=2 beta``.

    Bisection is exact rational arithmetic.  A request is rejected unless the
    whole target band occurs before the radial speed reaches zero.
    """
    beta_ = _fraction(beta, "beta")
    if beta_ <= 0 or bits < 1:
        raise ValueError("beta and bits must be positive")
    zero = launch(epsilon, lam, m, 0)
    if beta_ <= zero.b:
        raise ValueError("beta must exceed the launch value b(0)")

    eps, lam_ = zero.epsilon, zero.lam
    pair_mass, total_mass = 1 + eps, 1 + eps + lam_ * eps
    ratio = lam_ * pair_mass**2 / total_mass
    if zero.b + zero.v**2 / (2 * eps) <= 2 * beta_:
        raise ValueError("the target band is not reached on the outward branch")
    # Search up to the exact turning endpoint, which may be irrational.
    low, outside = Q(0), Q(1)
    while ratio * outside**2 < 1:
        outside *= 2
    while True:
        high = (low + outside) / 2
        if ratio * high**2 >= 1:
            outside = high
        elif launch(eps, lam_, m, high).b < 2 * beta_:
            low = high
        else:
            break

    def bracket(target: Q) -> tuple[Q, Q]:
        lo, hi = Q(0), high
        for _ in range(bits):
            mid = (lo + hi) / 2
            if launch(eps, lam_, m, mid).b < target:
                lo = mid
            else:
                hi = mid
        return lo, hi

    beta_bracket = bracket(beta_)
    twice_beta_bracket = bracket(2 * beta_)
    if beta_bracket[1] >= twice_beta_bracket[0]:
        raise ValueError("increase bits to separate the parameter brackets")
    return ParameterBand(beta_, beta_bracket, twice_beta_bracket)
