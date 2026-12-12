"""Finite exact coding and shadow intervals for note 27."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_return_code as code  # noqa: E402


def test_finite_symbol_is_the_least_candidate_and_streams_by_finite_calls() -> None:
    calls = []

    def predicate(n, t):
        calls.append((n, t))
        return n >= 3 or t < n

    first = code.return_symbol(predicate, 2, F(3, 7))
    assert first == code.ReturnSymbol(2, 3, F(3, 7))
    assert first.radius_band == (F(192, 7), F(384, 7))
    assert set(calls) == {(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)}

    stream = code.return_symbols(predicate, F(2, 5))
    assert [next(stream).n for _ in range(5)] == [1, 2, 3, 3, 3]


def test_shadow_budget_and_dyadic_interior_point() -> None:
    budget = code.shadow_budget(F(1, 3), [0, 1, 2])
    assert budget.lower_length == F(1, 3**4 * 2**15)
    assert F(1, 2**budget.bits) < budget.lower_length
    point = code.choose_dyadic_interior(0, budget.lower_length, budget)
    assert point.denominator & (point.denominator - 1) == 0
    assert 0 < point < budget.lower_length

    symbol = code.ReturnSymbol(4, 2, F(5, 11))
    assert code.shadow_budget(F(2, 5), [symbol]).word == (2,)


def test_invalid_inputs_fail_explicitly() -> None:
    with pytest.raises(ValueError, match="stage"):
        code.return_symbol(lambda _n, _t: True, -1, 1)
    with pytest.raises(ValueError, match="stage"):
        code.return_symbol(lambda _n, _t: True, True, 1)
    with pytest.raises(ValueError, match="positive"):
        code.return_symbol(lambda _n, _t: True, 0, 0)
    with pytest.raises(TypeError, match="Fraction"):
        code.return_symbol(lambda _n, _t: True, 0, 0.5)
    with pytest.raises(ValueError, match="0 < c < 1"):
        code.shadow_budget(1, [0])
    with pytest.raises(ValueError, match="nonnegative"):
        code.shadow_budget(F(1, 2), [-1])
    with pytest.raises(ValueError, match="nonnegative"):
        code.shadow_budget(F(1, 2), [True])

    budget = code.shadow_budget(F(1, 2), [0])
    with pytest.raises(ValueError, match="ordered"):
        code.choose_dyadic_interior(1, 1, budget)
    with pytest.raises(ValueError, match="shorter"):
        code.choose_dyadic_interior(0, budget.lower_length / 2, budget)
