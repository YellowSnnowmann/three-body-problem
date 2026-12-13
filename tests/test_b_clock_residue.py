"""Exact radial specialization of the prime clock residue in notes 124, 127 and 179.

The connection to the normal form and the logarithmic derivative is by hand.

The size-one restriction checks only the formal algebra. It makes no claim
about radial survival or a physical orbit.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_poly import add, derivative, evaluate, multiply, scale, variable
from b_eccentric_clock import Clock


class _RadialClock(Clock):
    def __init__(self, first=1, second=2, third=1):
        super().__init__(first, second, third, 1, size=2)
        self.size = 1
        self.inner = {"A", "D", "r"}
        self.table = {
            (left, right): value
            for (left, right), value in self.table.items()
            if left in self.inner and right in self.inner
        }

    def hamiltonian(self, limit):
        series = super().hamiltonian(limit)
        for degree in range(2, limit // 2):
            moment = self.first * (-self.second / self.m) ** degree
            moment += self.second * (self.first / self.m) ** degree
            series[2 * degree + 2] = {("r",) * (degree + 1): -self.third * moment}
        return series

    def _gradient(self, order, poly):
        dz = derivative(poly, "z0")
        radial = scale(add(multiply(variable("z0"), dz), scale(poly, -order)), F(1, 2))
        return [radial], [dz]


def _mod(value, prime):
    value = F(value)
    assert value.denominator % prime
    return value.numerator * pow(value.denominator, -1, prime) % prime


def _expected_residue(prime):
    a, b = F(1), F(2)
    moment = a * (-b / (a + b)) ** (prime - 2) + b * (a / (a + b)) ** (prime - 2)
    K, c, f, m, A, r = F(4), F(1), F(3, 4), F(3), F(3), F(6)
    return _mod(-K * c * moment * A / (f * m) * (r - A), prime)


def test_radial_prime_residues_from_clock_energy():
    clock = _RadialClock()
    series = clock.energy(18)
    assert clock.bracket(series, clock.hamiltonian(18), 18) == {}
    hamiltonian = clock.hamiltonian(18)
    for polynomial in (*hamiltonian.values(), *series.values()):
        mean, primitive = clock.split(polynomial)
        assert add(mean, clock._rates(primitive)) == polynomial
        assert clock._rates(mean) == {}

    values = {"A": F(3), "D": F(0), "r": F(6), "e0": F(1), "z0": F(2)}
    evaluated = {order: evaluate(poly, values) for order, poly in series.items()}
    assert all(value.denominator % 5 for order, value in evaluated.items() if order <= 13)
    assert all(value.denominator % 7 for order, value in evaluated.items() if order <= 17)
    for prime, order in ((5, 14), (7, 18)):
        assert _mod(prime * evaluated[order], prime) == _expected_residue(prime)

    second_pole_values = {"A": F(3), "D": F(3), "r": F(3), "e0": F(1), "z0": F(2)}
    second_pole = {order: evaluate(poly, second_pole_values) for order, poly in series.items()}
    for order, value in second_pole.items():
        if order < 17:
            scaled = 25 * value
            assert scaled.denominator % 5
            assert _mod(scaled, 5) == 0
    assert _mod(25 * second_pole[17], 5) == 4


def test_equal_mass_p7_first_and_second_poles():
    clock = _RadialClock(1, 1, 1)
    series = clock.energy(22)
    assert clock.bracket(series, clock.hamiltonian(22), 22) == {}

    moving = {"A": F(2), "D": F(2), "r": F(2), "e0": F(1), "z0": F(2)}
    moving_values = {order: evaluate(poly, moving) for order, poly in series.items()}
    assert all(value.denominator % 7 for order, value in moving_values.items() if order < 19)
    assert moving_values[19] == F(9203011597, 9450)
    assert _mod(7 * moving_values[19], 7) == 4

    resting = {"A": F(2), "D": F(0), "r": F(4), "e0": F(1), "z0": F(2)}
    resting_values = {order: evaluate(poly, resting) for order, poly in series.items()}
    for order, value in resting_values.items():
        if order < 22:
            scaled = 49 * value
            assert scaled.denominator % 7
            assert _mod(scaled, 7) == 0
    assert _mod(49 * resting_values[22], 7) == 5

    # Note 179, j=1. For any radial speed w, the extra term uses
    # (log R)'' = -K-w² at unit radius. Here A=m=2, c=1, f=2/3
    # and both h's are one. This probes the order after the first pole.
    for prime in (5, 7):
        for w in (1, 2, 3):
            values = {**resting, "z0": F(w)}
            coefficient = evaluate(series[2 * prime + 6], values)
            assert _mod(prime * coefficient, prime) == -12 * (3 + w**2) % prime
