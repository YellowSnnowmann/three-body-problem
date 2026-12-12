"""Scalar identities for the Taylor rank test and level reduction in notes 35 and 36.

The wedge identity is checked on one product of components. Antisymmetrizing
gives the wedge by hand. The series, radical reduction, linear algebra,
invariant sets, time rescaling and finite searches are hand joins.
"""

from chemlean import *


def _masses():
    return [unknown(s) for s in ("m1", "m2", "m3")]


@theorem
def relative_acceleration_uses_the_three_pair_forces():
    """One spatial component. f_ij points from i toward j for i<j."""
    a, b, c = _masses()
    u, v, w = [unknown(s) for s in ("f12", "f13", "f23")]
    first = b * u + c * v
    second = -a * u + c * w
    third = -a * v - b * w
    return (
        show(a * first + b * second + c * third == 0)
        and show(second - first == -(a + b) * u + c * (w - v))
        and show(third - first == -(a + c) * v - b * (u + w))
    )


@theorem
def subtracting_the_centre_gives_the_sum_over_pairs():
    """Expand total mass times a component of the centre moment."""
    a, b, c = _masses()
    x, y, z, u, v, w = [unknown(s) for s in ("x1", "x2", "x3", "v1", "v2", "v3")]
    centre = (a + b + c) * (a * x * u + b * y * v + c * z * w) - (a * x + b * y + c * z) * (
        a * u + b * v + c * w
    )
    pairs = a * b * (x - y) * (u - v) + a * c * (x - z) * (u - w) + b * c * (y - z) * (v - w)
    return show(centre == pairs)


@theorem
def the_inverse_cube_satisfies_the_series_equation():
    """Write W=r². Extract the coefficient of t^(n-1) by convolution by hand."""
    r, dr = unknown("r", above=0), unknown("dr")
    n, i = unknown("n"), unknown("i")
    w, f = r**2, 1 / r**3
    dw, df = change(w, [(r, dr)]), change(f, [(r, dr)])
    return show(2 * w * df + 3 * dw * f == 0) and show(2 * (n - i) + 3 * i == 2 * n + i)


@theorem
def the_energy_spin_product_survives_scaling():
    """Potential and kinetic terms are divided by s² and spin is multiplied by s."""
    s = unknown("s", above=0)
    t, u, spin = unknown("T"), unknown("U"), unknown("L")
    return show((t / s**2 - u / s**2) * (s**2 * spin / s) ** 2 == (t - u) * spin**2)
