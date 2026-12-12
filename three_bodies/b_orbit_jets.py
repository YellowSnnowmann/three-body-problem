"""Exact finite-field Taylor jets for generic Newton three-body starts.

The prime and radical signs define a homomorphism from a localized subring of the start's
multiquadratic coefficient ring into a finite field. A nonzero minor after this reduction proves
that the corresponding minor over the real algebraic numbers was nonzero.
Note 35 gives the hand argument for this reduction and the Newton recurrence.
The simple matrix implementation below serves as a check on the packed version
in b_polynomial_rank. No numerical orbit integration is used.

The program checks square-class relations among the distances. Identifying the reduced
roots with the positive real branch, and the Taylor coefficients with those of motion
relative to body 1, are hand joins.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "what_staying_needs.csv"


def _fraction(x):
    if isinstance(x, float):
        raise TypeError("float inputs are not exact")
    return x if isinstance(x, Fraction) else Fraction(x)


def _prime(n):
    return n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))


def _mod(x, p):
    x = _fraction(x)
    den = x.denominator % p
    if den == 0:
        raise ZeroDivisionError("input denominator vanishes modulo prime")
    return (x.numerator % p) * pow(den, -1, p) % p


def _square_fraction(x):
    x = _fraction(x)
    a, b = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if a * a == x.numerator and b * b == x.denominator:
        return Fraction(a, b)
    return None


def _root_assignment(values, p):
    residues = [_mod(v, p) for v in values]
    base = []
    for a in residues:
        if not a:
            return None
        r = pow(a, (p + 1) // 4, p)
        if r * r % p != a:
            return None
        base.append(r)
    constraints = []
    for mask in range(1, 1 << len(values)):
        product = Fraction(1)
        for i, value in enumerate(values):
            if mask >> i & 1:
                product *= value
        exact = _square_fraction(product)
        if exact is not None:
            constraints.append((mask, _mod(exact, p)))
    for signs in itertools.product((1, -1), repeat=len(values)):
        roots = tuple((s * r) % p for s, r in zip(signs, base, strict=True))
        if all(
            math.prod(roots[i] for i in range(len(values)) if mask >> i & 1) % p == target
            for mask, target in constraints
        ):
            return roots
    return None


def prime_and_roots(rows, minimum=1009):
    """Choose p=3 mod 4 and the reductions of the three positive distance roots."""
    dimension = len(rows[0][1])
    squared = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        squared.append(
            sum(
                (_fraction(rows[i][1][k]) - _fraction(rows[j][1][k])) ** 2 for k in range(dimension)
            )
        )
    if any(value == 0 for value in squared):
        raise ValueError("the start has a collision")
    n = max(1009, minimum)
    if n % 2 == 0:
        n += 1
    while True:
        if n % 4 == 3 and _prime(n):
            try:
                roots = _root_assignment(squared, n)
            except ZeroDivisionError:
                roots = None
            if roots is not None:
                try:
                    for mass, pos, vel in rows:
                        for value in (mass, *pos, *vel):
                            _mod(value, n)
                except ZeroDivisionError:
                    pass
                else:
                    return n, roots
        n += 2


def _state(rows, p):
    d = len(rows[0][1])
    masses = [_mod(row[0], p) for row in rows]
    positions = [[_mod(x, p) for x in row[1]] for row in rows]
    velocities = [[_mod(x, p) for x in row[2]] for row in rows]
    q = [[(positions[i][k] - positions[0][k]) % p for k in range(d)] for i in (1, 2)]
    w = [[(velocities[i][k] - velocities[0][k]) % p for k in range(d)] for i in (1, 2)]
    return masses, q, w


def _series_dot(a, b, n, p):
    d = len(a[0])
    return sum(a[i][k] * b[n - i][k] for i in range(n + 1) for k in range(d)) % p


def _jets(rows, p, roots, order):
    """Taylor coefficients of q2,q3,w2,w3, with coefficient t^n (no factorial)."""
    masses, q0, w0 = _state(rows, p)
    q = [[list(q0[i]), list(w0[i])] for i in range(2)]
    distance_sq = [[root * root % p] for root in roots]
    invcube = [[pow(root, -3, p)] for root in roots]
    # Store the three pair displacement series as combinations of the two relative series.
    difference = []
    for n in range(order):
        # Pair 12 is q2, 13 is q3, 23 is q3-q2.
        difference.append([(q[1][n][k] - q[0][n][k]) % p for k in range(len(q[0][0]))])
        pair_series = [*q, difference]
        forces = []
        for pair, norm, factors in zip(pair_series, distance_sq, invcube, strict=True):
            if n:
                norm_n = _series_dot(pair, pair, n, p)
                norm.append(norm_n)
                total = sum((2 * n + i) * norm[i] * factors[n - i] for i in range(1, n + 1))
                factors.append(-total * pow(2 * n * norm[0], -1, p) % p)
            forces.append(
                [
                    sum(pair[i][k] * factors[n - i] for i in range(n + 1)) % p
                    for k in range(len(q[0][0]))
                ]
            )
        # q2''=-(m1+m2)F12 + m3(F23-F13); q3''=-(m1+m3)F13-m2(F12+F23).
        acc = [
            [
                (
                    -(masses[0] + masses[1]) * forces[0][k]
                    + masses[2] * (forces[2][k] - forces[1][k])
                )
                % p
                for k in range(len(q[0][0]))
            ],
            [
                (
                    -(masses[0] + masses[2]) * forces[1][k]
                    - masses[1] * (forces[0][k] + forces[2][k])
                )
                % p
                for k in range(len(q[0][0]))
            ],
        ]
        for i in range(2):
            q[i].append([x * pow((n + 1) * (n + 2), -1, p) % p for x in acc[i]])
    # Return individual scalar series in the agreed state ordering.
    d = len(q[0][0])
    position = [[q[i][n][k] for n in range(order + 1)] for i in range(2) for k in range(d)]
    velocity = [
        [(n + 1) * q[i][n + 1][k] % p for n in range(order + 1)] for i in range(2) for k in range(d)
    ]
    return position + velocity


def _monomial_exponents(nvars, degree):
    if nvars < 1 or degree < 0:
        raise ValueError("nvars must be positive and degree nonnegative")

    def compositions(total, slots):
        if slots == 1:
            yield (total,)
        else:
            for first in range(total + 1):
                yield from ((first, *tail) for tail in compositions(total - first, slots - 1))

    return [exp for total in range(degree + 1) for exp in compositions(total, nvars)]


def _rank(matrix, p):
    a = [row[:] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [x * inv % p for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                c = a[r][col]
                a[r] = [(x - c * y) % p for x, y in zip(a[r], a[rank], strict=True)]
        rank += 1
        if rank == m:
            break
    return rank


def jet_matrix(rows, degree, jet_order, minimum_prime=1009):
    """Return (p, roots, exponents, matrix) for all state monomials through degree.

    The rows of the matrix are Taylor coefficients 0 through ``jet_order``. This implementation
    performs ordinary convolution, intended for small cross-checks.
    """
    if not isinstance(degree, int) or degree < 0:
        raise ValueError("degree must be a nonnegative integer")
    if not isinstance(jet_order, int) or jet_order < 0:
        raise ValueError("jet_order must be a nonnegative integer")
    d = len(rows[0][1])
    if d not in (2, 3) or any(len(r[1]) != d or len(r[2]) != d for r in rows):
        raise ValueError("all three states must have one common dimension, either 2 or 3")
    p, roots = prime_and_roots(rows, max(minimum_prime, jet_order + 2))
    exponents = _monomial_exponents(4 * d, degree)
    scalar = _jets(rows, p, roots, jet_order)
    columns = []
    for exponent in exponents:
        values = [1] + [0] * jet_order
        for variable, power in zip(scalar, exponent, strict=True):
            for _ in range(power):
                conv = [0] * (jet_order + 1)
                for i in range(jet_order + 1):
                    for j in range(jet_order + 1 - i):
                        conv[i + j] += values[i] * variable[j]
                values = [x % p for x in conv]
        columns.append(values)
    matrix = [[columns[c][r] for c in range(len(columns))] for r in range(jet_order + 1)]
    return p, roots, exponents, matrix
