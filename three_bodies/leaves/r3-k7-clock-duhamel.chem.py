"""Algebra of the lemma r3-k7-clock-duhamel (see the markdown beside it).

Joins by reading, which no program here checks: (1) the calculus facts: the fundamental theorem of calculus
(F(t) = int_0^t h has F' = h for h continuous), the product rule, and "a C^1 function with zero derivative on an
interval is constant"; chemlean has no derivative of a function, so each derivative below is written out by hand
as a symbol and only the real-number algebra between the symbols is checked; (2) the angle-difference formulas
for sin and cos, classical. No source was read for this file; the proof is elementary.
"""

from chemlean import *


@theorem
def sine_of_a_difference_splits():
    """sin(t - z) = sin t cos z - cos t sin z, and cos(t - z) = cos t cos z + sin t sin z."""
    t, z = unknown("t"), unknown("z")
    return sorry("classical angle-difference formulas, not in the prover; used by hand (markdown section 2)")


@theorem
def first_derivative_of_g():
    """g = s A - c B, with A' = f c, B' = f s, s' = c, c' = -s. Then g' = c A + s B (the f terms cancel)."""
    s, c, A, B, f = (unknown(n) for n in ("s", "c", "A", "B", "f"))
    dA, dB, ds, dc = f * c, f * s, c, -s
    g1 = ds * A + s * dA - (dc * B + c * dB)
    return show(g1 == c * A + s * B)


@theorem
def second_derivative_of_g():
    """g' = c A + s B gives g'' = f - g when c^2 + s^2 = 1."""
    s, c, A, B, f = (unknown(n) for n in ("s", "c", "A", "B", "f"))
    dA, dB, ds, dc = f * c, f * s, c, -s
    g2 = dc * A + c * dA + ds * B + s * dB
    with given(c * c + s * s == 1):
        return show(g2 == f - (s * A - c * B))


@theorem
def energy_of_the_difference_is_constant():
    """w'' = -w gives d/dtau (w'^2 + w^2) = 2 w' w'' + 2 w w' = 0."""
    w, v = unknown("w"), unknown("v")
    dv = -w
    return show(2 * v * dv + 2 * w * v == 0)


@theorem
def zero_energy_means_zero():
    """If w'^2 + w^2 = 0 then w = 0 (and w' = 0)."""
    w, v = unknown("w"), unknown("v")
    with given(v * v + w * w == 0):
        return show(w == 0) and show(v == 0)


@theorem
def the_difference_of_equations_is_homogeneous():
    """delta'' = f - delta and g'' = f - g give (delta - g)'' = -(delta - g)."""
    d2, g2, d, g, f = (unknown(n) for n in ("d2", "g2", "d", "g", "f"))
    with given(d2 == f - d, g2 == f - g):
        return show(d2 - g2 == -(d - g))


@theorem
def initial_values_of_g_vanish():
    """At tau = 0 the integrals A and B over [0, 0] are 0, so g(0) = s A - c B = 0 and g'(0) = c A + s B = 0."""
    s, c, A, B = (unknown(n) for n in ("s", "c", "A", "B"))
    with given(A == 0, B == 0):
        return show(s * A - c * B == 0) and show(c * A + s * B == 0)
