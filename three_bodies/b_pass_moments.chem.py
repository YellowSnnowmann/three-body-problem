"""Scalar checks for the planar passage in note 42.

Hand joins are the Kepler energy relation, projection on an arbitrary
unit axis to recover a symmetric matrix, the moment bounds, integration
by parts and the use of the tide in the three-body equations. For the
half-circle integral z = cos(theta), w = sin(theta) and w vanishes at
both endpoints. I read the related primitive in note 18. No outside
paper is used.
"""

from chemlean import *

# x,y are scalar projections of displacement and velocity, D = q dot u.
a, r, k = (unknown(t, above=0) for t in ("semimajor axis", "radius", "kappa"))
x, y, D = (unknown(t) for t in ("position", "velocity", "D"))
f, g = unknown("projected tide"), unknown("q dot tide")
da, db = unknown("semimajor axis rate"), unknown("projected eccentricity rate")
_rates = [(x, y), (r, D / r), (y, -k * x / r**3 + f), (D, k * (1 / r - 1 / a) + g), (a, da)]
B = (1 / r - 1 / a) * x - D * y / k
P = a * (x * D - 2 * r**2 * y) / (2 * k)
error = da * P / a + a * (x * g - 2 * r**2 * f) / (2 * k)


@theorem
def the_first_moment_primitive():
    """Dropping the tide and da leaves the mean displacement -3aB/2."""
    return show(change(P, _rates) == x + 3 * a * B / 2 + error)


@theorem
def the_projected_spin_identity():
    """Write s² using one unit direction, with X,Y the other components."""
    X, Y = unknown("perpendicular position"), unknown("perpendicular velocity")
    return show(
        (x * Y - X * y) ** 2
        == (x**2 + X**2) * y**2 - 2 * (x * y + X * Y) * x * y + (y**2 + Y**2) * x**2
    )


@theorem
def the_second_moment_primitive():
    """Differentiate the qq part before subtracting 5aBP/3."""
    spin2 = r**2 * y**2 - 2 * D * x * y + k * (2 / r - 1 / a) * x**2
    first = a * (D * x**2 - 3 * r**2 * x * y) / (6 * k)
    second = first - 5 * a * B * P / 3
    mean = a * spin2 / (2 * k) + 5 * a**2 * B**2 / 2
    tide = da * second / a + a * (g * x**2 - 3 * r**2 * x * f) / (6 * k)
    tide -= 5 * a * (db * P + B * error) / 3
    rate = change(first, _rates) - 5 * ((da * B + a * db) * P + a * B * change(P, _rates)) / 3
    return show(rate == x**2 - mean + tide)


@theorem
def the_mixed_moment_primitive():
    """A velocity along x times a squared projection on axis (j,m)."""
    X, Y = unknown("q y"), unknown("u y")
    j, m = unknown("axis x"), unknown("axis y")
    q = j * x + m * X
    spin = x * Y - X * y
    return show(change(x * q**2, [(x, y), (X, Y)]) == 3 * y * q**2 + 2 * spin * m * q)


@theorem
def the_inner_mean_at_fixed_direction():
    """The first and mixed means for B=(p,0) give the inner integrand."""
    p, z, s = unknown("p"), unknown("cosine"), unknown("spin")
    mean_x = -3 * p * a / 2
    mixed = s * p * a / 2
    return show(
        -s * (3 * z**2 - 1) * mean_x - 3 * (1 - 2 * z**2) * mixed
        == 3 * p * a * s * (5 * z**2 - 2) / 2
    )


@theorem
def the_inner_half_circle_mean():
    """After including 1+z, the mean of (5z²-2)(1+z) is 1/2."""
    z, w = unknown("cosine"), unknown("sine")
    primitive = w * (8 + 15 * z + 10 * z**2) / 6
    rate = change(primitive, [(w, z), (z, -w)])
    return show(rate + (w**2 + z**2 - 1) * (15 + 20 * z) / 6 == (5 * z**2 - 2) * (1 + z) - 1 / 2)


@theorem
def the_outer_half_circle_mean():
    """The difference from the mean is the derivative of sin(theta) times a polynomial."""
    z, w, p = unknown("cosine"), unknown("sine"), unknown("p")
    X = (1 + 4 * p**2) / 2
    Y = (1 - p**2) / 2
    field = -z * (3 * X + Y - 5 * (X * z**2 + Y * (1 - z**2))) * (1 + z) ** 2
    field += 2 * z * (1 - z**2) * (Y - X) * (1 + z)
    coeff = (5 * p**2 / 2, 15 * p**2 / 2, (39 * p**2 + 1) / 6, (3 * p**2 + 2) / 4, 5 / 6)
    poly = sum(c * z ** (4 - i) for i, c in enumerate(coeff))
    rate = change(w * poly, [(w, z), (z, -w)])
    return show(rate + (w**2 + z**2 - 1) * change(poly, [(z, 1)]) == field - (3 * p**2 + 2) / 4)


@theorem
def the_quadrupole_uses_one_cubic_derivative():
    """T has matrix ((b,c),(c,d)). Differentiate at fixed T and later set b+d=1."""
    b, c, d = (unknown(t) for t in ("xx", "xy", "yy"))
    X, Y = unknown("q y"), unknown("u y")
    spin = x * Y - X * y
    tx = b * x + c * X
    torque = x * (c * x + d * X) - X * tx
    cubic = change(x * torque, [(x, y), (X, Y)])
    return show(3 * (spin * tx + y * torque) == spin * (5 * tx - (b + d) * x) + cubic)


@theorem
def the_quadrupole_has_norm_at_most_three():
    """For unit d and q with d dot q = z, factor 9 minus |b d + c q|²."""
    z = unknown("direction cosine")
    b, c = 3 * (1 - 5 * z**2) / 2, 3 * z
    return show(9 - (b**2 + 2 * z * b * c + c**2) == 9 * (1 - z**2) * (5 * z**2 + 3) / 4)


@theorem
def the_fourth_derivative_coefficient_has_norm_at_most_four():
    """For unit d and q with d dot q = z, factor 16 minus |b d + c q|²."""
    z = unknown("direction cosine")
    b, c = (35 * z**3 - 15 * z) / 2, (3 - 15 * z**2) / 2
    return show(
        16 - (b**2 + 2 * z * b * c + c**2) == 5 * (1 - z**2) * (35 * z**4 + 2 * z**2 + 11) / 4
    )
