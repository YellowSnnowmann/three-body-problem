"""Lemma p3-limit-binary-rational-condition: what the equality rho_inf = d gives, exactly.

Joins made by reading (no program checks them). Numbered as in the .md file.
  J1  Hypotheses H1 to H5 of p3-limit-binary-exists.md hold (zero-speed departure: E < 0, R -> inf,
      R' -> 0, no collision). They are hypotheses here, not results.
  J2  Total energy is conserved, and the Jacobi split of the energy is exact (checked below at
      rational samples; the algebra is textbook).
  J3  Note 132 (statement read, proof not audited) and the first-leg notes 125, 126 behind it are
      not used by this file at all. This file only checks the arithmetic of the corrected statement.
  J4  The size R^(-3/2) of the element error is the upper bound of p3-limit-binary-exists.md.
      That it is attained is hand, leading order, unproved.
Samples are checks, not proofs. A float run is not used.
"""

from fractions import Fraction as Q

from chemlean import *


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c * x for x in a)


# Triangles with rational sides (3-4-5 and 13-14-15), so that all three distances are rational.
TRI = [
    ((Q(0), Q(0), Q(0)), (Q(3), Q(0), Q(0)), (Q(3), Q(4), Q(0)), (Q(3), Q(4), Q(5))),
    ((Q(0), Q(0), Q(0)), (Q(14), Q(0), Q(0)), (Q(5), Q(12), Q(0)), (Q(14), Q(13), Q(15))),
]
MASSES = [(Q(1), Q(2), Q(3)), (Q(5, 3), Q(5, 3), Q(7, 2)), (Q(2), Q(1, 3), Q(4))]
VELS = [((Q(1, 2), Q(-1), Q(2)), (Q(3), Q(1, 3), Q(-1, 5))), ((Q(-2), Q(5), Q(1, 7)), (Q(1), Q(1), Q(1)))]


def _rt(x):
    """Exact rational square root of a rational square (the sample distances are chosen so)."""
    from math import isqrt

    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    assert a * a == n and b * b == d
    return Q(a, b)


@theorem
def the_jacobi_split_of_the_total_energy_is_exact():
    """E = M_in eps + (M_out/2)|Y'|^2 - m3 (m1/rho1 + m2/rho2), eps = |u|^2/2 - m/r,
    M_in = m1 m2/m, M_out = m m3/K, with the centre of mass at rest. Exact at rational samples.
    Hence, when R' -> 0, |h|/R -> 0 and rho_i -> inf, M_in eps -> E (see the .md, part A)."""
    for x1, x2, x3, _ in TRI:
        for m1, m2, m3 in MASSES:
            for v1, v2 in VELS:
                m, K = m1 + m2, m1 + m2 + m3
                v3 = mul(-1 / m3, add(mul(m1, v1), mul(m2, v2)))
                dist = lambda p, q: _rt(dot(sub(p, q), sub(p, q)))
                r, rho1, rho2 = dist(x1, x2), dist(x3, x1), dist(x3, x2)
                E = (
                    sum(mi * dot(v, v) / 2 for mi, v in ((m1, v1), (m2, v2), (m3, v3)))
                    - m1 * m2 / r - m1 * m3 / rho1 - m2 * m3 / rho2
                )
                q, u = sub(x2, x1), sub(v2, v1)
                c12 = mul(1 / m, add(mul(m1, x1), mul(m2, x2)))
                Y = sub(x3, c12)
                Yp = sub(v3, mul(1 / m, add(mul(m1, v1), mul(m2, v2))))
                eps = dot(u, u) / 2 - m / r
                rhs = (m1 * m2 / m) * eps + (m * m3 / K) * dot(Yp, Yp) / 2 - m3 * (m1 / rho1 + m2 / rho2)
                if E != rhs or dot(Y, Y) == 0:
                    return False
    return True


@theorem
def the_limit_semi_major_axis_is_fixed_by_the_energy():
    """eps_inf = E/M_in with M_in = m1 m2/m, a_inf = m/(2|eps_inf|)  give  a_inf = m1 m2/(2|E|).
    So a_inf is algebraic whenever E is, with no assumption on the departure beyond H1 to H5."""
    m1, m2, E = unknown("m1", above=0), unknown("m2", above=0), unknown("E")
    a, eps = unknown("a", above=0), unknown("eps")
    with given(E < 0, eps < 0):
        with given(eps * (m1 * m2 / (m1 + m2)) == E, a == (m1 + m2) / (-2 * eps)):
            return show(a == m1 * m2 / (-2 * E))


@theorem
def equality_forces_the_limit_eccentricity_to_be_an_explicit_number():
    """rho_inf = a_inf (1 - e_inf) = d with a_inf = m1 m2/(2|E|) give e_inf = 1 - 2 d |E|/(m1 m2).
    So e_inf is algebraic of degree at most that of E, a fixed number, not a function of R."""
    a, e, d = unknown("a", above=0), unknown("e"), unknown("d", above=0)
    m1m2, nE = unknown("m1m2", above=0), unknown("nE", above=0)
    with given(a == m1m2 / (2 * nE), a * (1 - e) == d):
        return show(e == 1 - 2 * d * nE / m1m2)


@theorem
def noncircular_limit_is_decided_by_the_data_alone():
    """e_inf = 1 - d/a_inf with a_inf = m1m2/(2 nE): e_inf > 0 iff 2 d nE < m1m2; e_inf >= 0 iff 2 d nE <= m1m2.
    So under equality, 'noncircular' is a strict inequality between two numbers of the start."""
    d, nE, m1m2, e = unknown("d", above=0), unknown("nE", above=0), unknown("m1m2", above=0), unknown("e")
    with given(e == 1 - 2 * d * nE / m1m2):
        with given(2 * d * nE < m1m2):
            forward = show(e > 0)
        with given(e > 0):
            backward = show(2 * d * nE < m1m2)
        return forward and backward


@theorem
def the_limit_spin_square_is_algebraic_under_equality():
    """e^2 = 1 - 2|eps| s^2/m^2 gives s^2 = m^2 (1 - e^2)/(2|eps|), with |eps| = nE/M_in."""
    e, s2, m, ae = unknown("e"), unknown("s2"), unknown("m", above=0), unknown("ae", above=0)
    with given(e**2 == 1 - 2 * ae * s2 / m**2):
        return show(s2 == m**2 * (1 - e**2) / (2 * ae))


@theorem
def a_fixed_power_of_the_radius_beats_the_known_element_error_only_if_the_exponent_is_small():
    """Note 132 needs C >= 3 (section 2) and the elements are known only to R^(-3/2).
    With x = R^(-1/2) in (0,1): R^(-C) = x^(2C) <= x^6 < x^3 = R^(-3/2).
    So the element error is always larger than the distance R^(-C) that note 132 uses."""
    x = unknown("x", above=0)
    with given(x < 1):
        return show(x**6 < x**3)


@theorem
def p3_limit_binary_rational_condition():
    """Corrected statement. Under H1 to H5 and equality rho_inf = d: a_inf, e_inf, s_inf^2 are fixed
    algebraic numbers, given above. Note 132 does not follow from this to exclude equality, because
    the record X(R) also depends on the binary phase at time t(R) and on the angle between the
    apse line and Y, and is only R^(-3/2) close to any Kepler record of the limit elements.
    The missing links are named below and are not shown."""
    return sorry(
        "H_phase: a statement that, under equality, X(R) lies within R^(-C) of an algebraic tuple "
        "of bounded degree and height for some integer R in a range; not implied by the algebraic "
        "limit elements, and not proved or refuted here"
    )
