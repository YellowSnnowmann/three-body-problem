"""Exact inner Poisson bracket closure for the generators in note 122.

The clock change and its dynamical interpretation are hand joins. This test
checks the algebraic brackets symbolically in the quotient r^2=q.q.
"""

import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_eccentric_clock import _table

NVAR = 8  # q0,q1,q2,u0,u1,u2,r,lambda
ZERO = (0,) * NVAR


def _add(a, b):
    result = dict(a)
    for monomial, coefficient in b.items():
        result[monomial] = result.get(monomial, F(0)) + coefficient
    return {m: c for m, c in result.items() if c}


def _scale(a, coefficient):
    return {m: coefficient * c for m, c in a.items() if coefficient * c}


def _mul(a, b):
    result = {}
    for left, x in a.items():
        for right, y in b.items():
            monomial = tuple(i + j for i, j in zip(left, right, strict=True))
            result[monomial] = result.get(monomial, F(0)) + x * y
    return {m: c for m, c in result.items() if c}


def _var(index):
    powers = [0] * NVAR
    powers[index] = 1
    return {tuple(powers): F(1)}


def _derivative(poly, index):
    result = {}
    for powers, coefficient in poly.items():
        if powers[index]:
            reduced = list(powers)
            reduced[index] -= 1
            result[tuple(reduced)] = coefficient * powers[index]
    return result


def _reduce(poly):
    """Use q2^2 = r^2 - q0^2 - q1^2 as a monic normal form."""
    pending = dict(poly)
    result = {}
    while pending:
        powers, coefficient = pending.popitem()
        if not coefficient:
            continue
        if powers[2] < 2:
            result[powers] = result.get(powers, F(0)) + coefficient
            continue
        base = list(powers)
        base[2] -= 2
        for index, factor in ((6, 1), (0, -1), (1, -1)):
            replacement = base.copy()
            replacement[index] += 2
            key = tuple(replacement)
            pending[key] = pending.get(key, F(0)) + factor * coefficient
    return {m: c for m, c in result.items() if c}


def _bracket(left, right):
    result = {}
    for axis in range(3):
        q_index, u_index = axis, axis + 3
        result = _add(
            result,
            _add(
                _mul(_derivative(left, q_index), _derivative(right, u_index)),
                _scale(_mul(_derivative(left, u_index), _derivative(right, q_index)), -1),
            ),
        )
        chain = _add(
            _mul(_derivative(left, 6), _derivative(right, u_index)),
            _scale(_mul(_derivative(left, u_index), _derivative(right, 6)), -1),
        )
        q_over_r = tuple(
            power + (1 if j == axis else 0) - (1 if j == 6 else 0) for j, power in enumerate(ZERO)
        )
        result = _add(result, _mul({q_over_r: F(1)}, chain))
    return _reduce(result)


def _generators():
    q = tuple(_var(i) for i in range(3))
    u = tuple(_var(i + 3) for i in range(3))
    r, lam = _var(6), _var(7)
    q2 = sum_polys(_mul(x, x) for x in q)
    u2 = sum_polys(_mul(x, x) for x in u)
    dot = sum_polys(_mul(x, y) for x, y in zip(q, u, strict=True))
    A = _scale(_mul(r, _add(u2, lam)), F(1, 2))
    result = {"r": r, "D": dot, "A": A}
    result.update({f"q{i}": value for i, value in enumerate(q)})
    result.update({f"P{i}": _mul(r, value) for i, value in enumerate(u)})
    for i, j in combinations(range(3), 2):
        result[f"L{i}{j}"] = _add(_mul(q[i], u[j]), _scale(_mul(q[j], u[i]), -1))
    for i in range(3):
        result[f"C{i}"] = _scale(
            _add(_mul(_add(lam, _scale(u2, -1)), q[i]), _scale(_mul(dot, u[i]), 2)),
            F(1, 2),
        )
    assert _reduce(_add(q2, _scale(_mul(r, r), -1))) == {}
    return result


def sum_polys(polys):
    result = {}
    for poly in polys:
        result = _add(result, poly)
    return result


def _at_lambda(poly, value):
    result = {}
    for powers, coefficient in poly.items():
        monomial = (*powers[:7], 0)
        result[monomial] = result.get(monomial, F(0)) + coefficient * value ** powers[7]
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def _expand_table_entry(entry, generators, lam):
    result = {}
    for monomial, coefficient in entry.items():
        term = {ZERO: coefficient}
        for name in monomial:
            term = _mul(term, _at_lambda(generators[name], lam))
        result = _add(result, term)
    return result


def _interpolate_table_pair(left_name, right_name, generators):
    values = {}
    for lam in (F(1), F(2)):
        table = _table(3, lam)
        values[lam] = _reduce(
            _expand_table_entry(table.get((left_name, right_name), {}), generators, lam)
        )
    constant = _add(_scale(values[F(1)], 2), _scale(values[F(2)], -1))
    slope = _add(values[F(2)], _scale(values[F(1)], -1))
    return _add(constant, _mul(_var(7), slope))


def test_inner_brackets_match_the_clock_table_at_two_lambda_values():
    generators = _generators()
    names = tuple(generators)
    for left_name in names:
        for right_name in names:
            bracket = _bracket(generators[left_name], generators[right_name])
            expected = _interpolate_table_pair(left_name, right_name, generators)
            assert _reduce(_add(bracket, _scale(expected, -1))) == {}, (left_name, right_name)
