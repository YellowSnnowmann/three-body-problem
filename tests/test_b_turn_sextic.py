"""Exact checks for the turn sextic classifier in note 106.

Joins by reading: note 106's polynomial model and its relation to the turn
inequality. The dynamical argument is not checked here. No outside sources
are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_turn_sextic as sextic


def test_coefficients_are_exact_and_ascending():
    result = sextic.coefficients(1, 2, 3, 4, 5, 6)
    assert result == (
        F(1),
        F(2),
        F(13),
        F(5, 3),
        F(137, 24),
        F(2, 5),
        F(59, 72),
    )

    fractions = (F(1, 7), F(-2, 5), F(3, 11), F(5, 13), F(-7, 17), F(2, 19))
    assert all(isinstance(value, F) for value in sextic.coefficients(*fractions))


def test_classifies_strictly_positive_and_negative_polynomials():
    # With g=72 the polynomial is 1 + 36 x^2 + 12 x^4 + x^6.
    assert sextic.classify(1, 0, 0, 0, 72, 0) == "clear"
    assert sextic.classify(-1, 0, 0, 0, 0, 0) == "breach"


def test_repeated_roots_and_degree_drop_are_unresolved():
    # This is half of (x + x^3/6)^2: nonnegative with repeated real roots.
    assert sextic.classify(0, 0, 0, 0, 1, 0) == "unresolved"
    # A positive constant is not a degree-six certificate.
    assert sextic.classify(1, 0, 0, 0, 0, 0) == "unresolved"


def test_rejects_inexact_coefficients():
    with pytest.raises(TypeError):
        sextic.coefficients(1.0, 0, 0, 0, 0, 0)
    with pytest.raises(TypeError):
        sextic.classify(1, 0, 0.5, 0, 0, 0)


def test_repeated_zero_with_negative_sign_and_with_later_sign_change():
    assert sextic.classify(0, 0, 0, 0, -1, 0) == "breach"
    assert sextic.classify(0, 0, -2, 0, 1, 0) == "breach"
    # A repeated root at zero and a positive leading term.
    assert sextic.classify(0, 0, 1, 0, 1, 0) == "unresolved"


def test_equal_mass_turns_with_opposite_transverse_velocity():
    # Note 106. d = 1, m = 2/3, e = 1/2, a = 2, |s| = 1.
    for speed, expected in ((8, "clear"), (-8, "breach")):
        args = (1, 0, 5 * speed, 0, -15, F(49, 4))
        assert sextic.classify(*args) == expected
        poly = sextic.coefficients(*args)
        assert poly[0] == 1
        if speed < 0:
            assert sum(poly) < 0
        else:
            assert all(x >= 0 for x in poly)


def test_generalized_coefficients_match_endpoint_and_zero_section_polynomials():
    args = (1, 2, 3, 4, 5, 6)
    assert sextic.coefficients(*args, t=F(1)) == sextic.coefficients(*args)
    assert sextic.coefficients(2, 3, 4, 5, 6, 7, t=F(0)) == (
        F(2),
        F(0),
        F(0),
        F(1, 2),
        F(1, 2),
        F(1, 2),
        F(23, 24),
    )


def test_zero_section_classifies_relative_to_the_exact_minimum():
    # At t=0, P = p + x^3 + x^6. Its minimum is p - 1/4.
    common = (0, 6, 0, 0, 72, 0)
    assert sextic.classify(F(1, 2), *common[1:], t=F(0)) == "clear"
    assert sextic.classify(F(1, 4), *common[1:], t=F(0)) == "unresolved"
    assert sextic.classify(0, *common[1:], t=F(0)) == "breach"


@pytest.mark.parametrize("t", (F(-1, 2), F(3, 2)))
def test_both_apis_reject_section_parameters_outside_unit_interval(t):
    with pytest.raises(ValueError):
        sextic.coefficients(1, 0, 0, 0, 72, 0, t=t)
    with pytest.raises(ValueError):
        sextic.classify(1, 0, 0, 0, 72, 0, t=t)


def test_both_apis_require_exact_rational_section_parameter():
    for t in (0.5, True):
        with pytest.raises(TypeError):
            sextic.coefficients(1, 0, 0, 0, 72, 0, t=t)
        with pytest.raises(TypeError):
            sextic.classify(1, 0, 0, 0, 72, 0, t=t)


def test_fixed_level_margin_is_the_exact_even_threshold():
    e, mu = F(4, 5), F(9, 10)
    margin = sextic.planar_margin(e, mu)
    assert margin == F(4706312, 216225)
    args = (0, F(96, 10), 0, F(-23328, 100), F(5568, 100))
    assert sextic.classify(margin, *args) == "unresolved"
    assert sextic.classify(margin + F(1, 10**12), *args) == "clear"
    assert sextic.classify(margin - F(1, 10**12), *args) == "breach"
    assert sextic.planar_margin(F(1, 2), F(1, 3)) == 0
    with pytest.raises(ValueError):
        sextic.planar_margin(1, mu)
