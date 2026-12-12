"""Exact starts for the integer sequence in note 63.

I read the mass decomposition in note 53 and the scalar identities
in b_integer_phase. The interpretation of the phase coefficient,
its irrationality for all m and the connection to the dynamics are
hand joins in note 63. This generates initial data only.
"""

from dataclasses import dataclass
from fractions import Fraction as F

Vector = tuple[F, F]
Body = tuple[F, Vector, Vector]


@dataclass(frozen=True)
class Launch:
    """Centre-frame data, mass constants, signed outer spin and section radius."""

    rows: tuple[Body, Body, Body]
    epsilon: F
    kappa: F
    total: F
    n: F
    f: F
    nu: F
    h: F
    section: F

    @property
    def energy(self):
        """Exact centre energy, including both outer interactions."""
        # The inner binding is epsilon/2. The outer kinetic energy is f K/S.
        c = self.rows[2][0]
        s = self.section
        return (
            -self.epsilon / 2
            + self.f * self.total / s
            - c / (s + self.epsilon / self.kappa)
            - self.epsilon * c / abs(s - 1 / self.kappa)
        )

    @property
    def leading_square(self):
        """Rational square of the positive leading phase coefficient in note 63."""
        return self.kappa / (64 * self.total**10 * self.nu**3)


def launch(m, ratio, N):
    """Use r=2^m, third-to-second mass ratio lambda and positive integer N."""
    if type(m) is not int or m < 2:
        raise ValueError("integer m at least two required")
    if type(N) is not int or N <= 0:
        raise ValueError("positive integer N required")
    if type(ratio) not in (int, F):
        raise TypeError("exact rational mass ratio required")
    if not 0 < ratio < 1:
        raise ValueError("mass ratio must be between zero and one")
    r = 2**m
    rate = 1 + F(1, r**2)
    kappa = rate**2
    epsilon = kappa - 1
    c = ratio * epsilon
    total = kappa + c
    n, f, nu = epsilon / kappa, kappa * c / total, epsilon / kappa**2
    h = F(8, 5) + n / f * (1 - rate)
    s = (N**2 + h**2) / (2 * total)
    if s == 1 / kappa:
        raise ValueError("initial collision")

    # The pair centre is -c/K times Y. Offsets inside the pair are signed.
    def body(mass, inner, outer):
        position = (inner + outer * s, F(0))
        velocity = (outer * N / s, inner * rate + outer * h / s)
        return mass, position, velocity

    rows = (
        body(F(1), -epsilon / kappa, -c / total),
        body(epsilon, 1 / kappa, -c / total),
        body(c, F(0), kappa / total),
    )
    return Launch(rows, epsilon, kappa, total, n, f, nu, h, s)
