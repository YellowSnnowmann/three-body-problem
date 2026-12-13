"""Exact enclosure checks for the complex Gram arithmetic in note 173."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_gram_complex import Complex


def _encloses(interval, value):
    assert interval.lo <= value <= interval.hi


def _encloses_complex(value, real, imag):
    _encloses(value.real, real)
    _encloses(value.imag, imag)


def test_complex_add_subtract_multiply_and_divide_enclose_rational_results():
    bits = 160
    a, b = F(1, 3), F(-2, 5)
    c, d = F(3, 7), F(5, 11)
    z = Complex(Interval(a, bits), Interval(b, bits))
    w = Complex(Interval(c, bits), Interval(d, bits))

    _encloses_complex(z + w, a + c, b + d)
    _encloses_complex(z - w, a - c, b - d)
    _encloses_complex(z * w, a * c - b * d, a * d + b * c)
    denominator = c**2 + d**2
    _encloses_complex(z / w, (a * c + b * d) / denominator, (b * c - a * d) / denominator)
    _encloses_complex(z.conjugate(), a, -b)


def test_rational_scalar_operations_work_on_both_sides():
    bits = 160
    real, imag = F(2, 7), F(-3, 8)
    z = Complex(Interval(real, bits), Interval(imag, bits))
    scalar = F(5, 6)
    norm = real**2 + imag**2

    _encloses_complex(z + scalar, real + scalar, imag)
    _encloses_complex(scalar + z, real + scalar, imag)
    _encloses_complex(z - scalar, real - scalar, imag)
    _encloses_complex(scalar - z, scalar - real, -imag)
    _encloses_complex(z * scalar, scalar * real, scalar * imag)
    _encloses_complex(scalar * z, scalar * real, scalar * imag)
    _encloses_complex(z / scalar, real / scalar, imag / scalar)
    _encloses_complex(scalar / z, scalar * real / norm, -scalar * imag / norm)
    _encloses_complex(-z, -real, -imag)


def test_complex_magnitude_bounds_enclose_the_component_norms():
    bits = 120
    real, imag = F(3, 7), F(-5, 9)
    z = Complex(Interval(real, bits), Interval(imag, bits))

    assert z.bound() >= abs(real) + abs(imag)
    assert z.lower() <= max(abs(real), abs(imag))
    assert Complex(Interval(0, bits), Interval(F(1, 1 << 200), bits)).lower() == 0
