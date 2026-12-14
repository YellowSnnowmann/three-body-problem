"""Scalar parts of the algebraic obstruction in notes 33 and 34.

The ring and field arguments, the Newtonian coordinate transformation,
the angular-momentum fibres, volume and the topological steps are hand
joins. The free-flight scalars a,b,c,p,q stand for x.x, x.v, v.v,
x.P and v.P with P held fixed. All identities use exact arithmetic.
"""

from chemlean import *


def _five():
    return [unknown(s) for s in ("a", "b", "c", "p", "q")]


@theorem
def reversing_velocities_cancels_the_constant_cofactor():
    """Rates are those of a factor and its reversed copy after normalization."""
    f, g, k = unknown("F"), unknown("reversal"), unknown("cofactor")
    return show(change(f * g, [(f, k * f), (g, -k * g)]) == 0)


@theorem
def the_gram_determinant_does_not_change_on_a_line():
    """x moves at fixed v."""
    a, b, c, _, _ = _five()
    return show(change(a * c - b**2, [(a, 2 * b), (b, c)]) == 0)


@theorem
def the_primitive_has_the_required_numerator():
    """After clearing the radius and Gram determinant in D0(R/r)=x.P/r³."""
    a, b, c, p, q = _five()
    gram = a * c - b**2
    numerator = b * p - a * q
    rate = change(numerator, [(a, 2 * b), (b, c), (p, q)])
    return show(a * rate - b * numerator == p * gram)


@theorem
def the_two_shears_have_different_degrees():
    """x changes by s v + t w. Compare the Gram and the s term of the numerator."""
    a, b, c, p, q = _five()
    s, t, d, e, f, g = [unknown(v) for v in ("s", "t", "x dot w", "v dot w", "w dot w", "w dot P")]
    aa = a + 2 * s * b + 2 * t * d + s**2 * c + 2 * s * t * e + t**2 * f
    bb = b + s * c + t * e
    pp = p + s * q + t * g
    gram = (a * c - b**2) + 2 * t * (c * d - b * e) + t**2 * (c * f - e**2)
    slope = c * p - b * q + t * (c * g - e * q)
    return show(aa * c - bb**2 == gram) and show(change(bb * pp - aa * q, [(s, 1)]) == slope)


@theorem
def a_third_axis_cannot_mix_two_different_rates():
    """Take a determinant in the basis of the two velocity columns."""
    a, b, c, d, _ = _five()
    return show(a * c * b - b * d * a == a * b * (c - d))


@theorem
def turning_toward_the_normal_lowers_the_spin_cost():
    """Moving fraction s of the squared spin to the largest inertia axis."""
    s, small, large = unknown("fraction"), unknown("old cost"), unknown("normal cost")
    with given(s >= 0, large <= small):
        return show((1 - s) * small + s * large <= small)


@theorem
def along_a_collinear_arc_the_reciprocal_is_strictly_convex():
    """A signed gap y>0 on the unit Jacobi circle obeys y''=-y."""
    y, z = unknown("gap", above=0), unknown("gap rate")
    first = change(1 / y, [(y, z)])
    second = change(first, [(y, z), (z, -y)])
    return show(second == 1 / y + 2 * z**2 / y**3) and show(1 / y + 2 * z**2 / y**3 > 0)
