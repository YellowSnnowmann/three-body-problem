"""Exact arithmetic checks for the Euler growth-rate quartic field."""

import sys
from fractions import Fraction as F
from operator import eq
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_field as field
from b_euler_exit import MODE


def test_quartic_relation_and_coefficients():
    rate = field.RATE
    assert rate**4 + (2 - MODE) * rate**2 + (1 + 2 * MODE) * (1 - MODE) == 0
    assert field.ZERO.coeffs == (F(0),) * 4
    assert field.ONE.coeffs == (F(1), F(0), F(0), F(0))
    assert rate.coeffs == (F(0), F(1), F(0), F(0))
    assert field.ONE == 1 and eq(1, field.ONE) and hash(field.ONE) == hash(1)
    assert F(0) == field.ZERO and eq(F(0), field.ZERO) and hash(field.ZERO) == hash(F(0))


def test_field_arithmetic_and_reverse_operators():
    rate = field.RATE
    value = field.rational(F(3, 7)) + 2 * rate - rate**2
    assert value - value == field.ZERO
    assert 3 + rate == rate + 3
    assert 3 - rate == -(rate - 3)
    assert F(2, 3) * rate == rate * F(2, 3)
    assert (rate + 1) / 2 == (rate + 1) * F(1, 2)
    assert 2 / (rate + 1) * (rate + 1) == 2
    assert rate**0 == field.ONE
    assert rate**-1 * rate == field.ONE
    assert (rate + 1) ** 3 == (rate + 1) * (rate + 1) * (rate + 1)


def test_exact_sign_at_positive_rate():
    rate = field.RATE
    assert field.ZERO.sign() == 0
    assert field.ONE.sign() == 1
    assert (-field.ONE).sign() == -1
    assert (rate - F(3, 2)).sign() > 0
    assert (rate - F(7, 4)).sign() < 0
    assert ((rate - F(3, 2)) ** 2).sign() == 1
    assert ((rate - F(3, 2)) * (rate - F(7, 4))).sign() < 0


def test_zero_division_and_exact_inputs():
    with pytest.raises(ZeroDivisionError):
        field.ONE / field.ZERO
    with pytest.raises(ZeroDivisionError):
        field.ZERO.inverse()
    with pytest.raises(TypeError, match="integer or Fraction"):
        field.rational(0.5)
    with pytest.raises(TypeError, match="four exact rational"):
        field.Element((1, 2, 3))
