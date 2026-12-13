"""Scalar polynomial checks for the round section in note 142.

The joins by reading are the geometric meaning of the stereographic vector,
the cyclic permutation of the checked cross-product component, and the use of
these identities in `b_section_round.py`. No outside sources are used.
"""

from chemlean import *


@theorem
def the_raw_stereographic_vector_has_the_stated_squared_length():
    """Expand the squared length of (2x, 2y, 1-x^2-y^2)."""
    x, y = unknown("x"), unknown("y")
    return show((2 * x) ** 2 + (2 * y) ** 2 + (1 - x**2 - y**2) ** 2 == (1 + x**2 + y**2) ** 2)


@theorem
def the_x_component_of_the_double_cross_product_expands():
    """Check the x component of N cross (h cross N) by expansion."""
    nx, ny, nz, hx, hy, hz = (unknown(name) for name in ("nx", "ny", "nz", "hx", "hy", "hz"))
    lhs = ny * (hx * ny - hy * nx) - nz * (hz * nx - hx * nz)
    rhs = hx * (nx**2 + ny**2 + nz**2) - nx * (hx * nx + hy * ny + hz * nz)
    return show(lhs == rhs)


@theorem
def the_linear_correction_has_the_stated_cross_product_coefficient():
    """Expand the change in ((q+(c,0,0)) cross u) dot N."""
    qx, qy, qz, ux, uy, uz, nx, ny, nz, c = (
        unknown(name) for name in ("qx", "qy", "qz", "ux", "uy", "uz", "nx", "ny", "nz", "c")
    )
    before = (qy * uz - qz * uy) * nx + (qz * ux - qx * uz) * ny + (qx * uy - qy * ux) * nz
    after = (
        (qy * uz - qz * uy) * nx + (qz * ux - (qx + c) * uz) * ny + ((qx + c) * uy - qy * ux) * nz
    )
    coefficient = uy * nz - uz * ny
    return show(after - before == c * coefficient)
