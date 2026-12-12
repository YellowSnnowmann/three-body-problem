"""Scalar checks for the planar apsidal mean in note 20.

Joined by reading: the rotating planar quadrupole has entries proportional
to w*C and w*D, with c=cos(phi), s=sin(phi), and w=1+e*c; a full-turn
integral is the endpoint difference of the displayed primitives. The inner
ellipse has semimajor axis a and eccentricity e_i, and its offset vector has
length a*e_i. The matrix trace calculation is planar. Note 18 was read; no
external source is used.
"""

from chemlean import *

_c, _s, _e = (unknown(name) for name in ("cos(phi)", "sin(phi)", "eccentricity"))
_rates = [(_c, -_s), (_s, _c)]
_w = 1 + _e * _c
_C = _c**2 - _s**2
_D = 2 * _c * _s
_primitive_C = _c * _s + _e * _s * (1 - 2 * _s**2 / 3)
_primitive_D = _s**2 - 2 * _e * _c**3 / 3


@theorem
def the_cosine_harmonic_has_a_primitive():
    """Differentiate the primitive to obtain (1+e cos(phi)) cos(2phi)."""
    with given(_c**2 + _s**2 == 1, example=[_c == 1, _s == 0]):
        return show(change(_primitive_C, _rates) == _w * _C)


@theorem
def the_sine_harmonic_has_a_primitive():
    """Differentiate the primitive to obtain (1+e cos(phi)) sin(2phi)."""
    with given(_c**2 + _s**2 == 1, example=[_c == 1, _s == 0]):
        return show(change(_primitive_D, _rates) == _w * _D)


@theorem
def the_planar_mean_trace_is_one_plus_three_halves_eccentricity_squared():
    """Trace the planar matrix with offset length a*e_i."""
    a, e_i, x, y = (unknown(name) for name in ("a", "e_i", "offset x", "offset y"))
    offset_squared = x**2 + y**2
    m_xx = (a**2 - offset_squared) / 2 + 5 * x**2 / 2
    m_yy = (a**2 - offset_squared) / 2 + 5 * y**2 / 2
    trace = m_xx + m_yy
    with given(offset_squared == a**2 * e_i**2):
        return show(trace == a**2 * (1 + 3 * e_i**2 / 2))


@theorem
def angular_momentum_gives_the_trace_derivative():
    """Using e_i^2=1-G^2/L^2, differentiate the mean trace in G."""
    a, G, L = (unknown(name) for name in ("a", "G", "L"))
    with given(L > 0):
        trace = a**2 * (1 + 3 * (1 - G**2 / L**2) / 2)
        return show(change(trace, [(G, 1)]) == -3 * a**2 * G / L**2)
