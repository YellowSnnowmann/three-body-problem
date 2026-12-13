"""Scalar algebra for the full-trip torque reduction in note 105.

The joins by reading are the multipole expansion giving the matrix 2M and its
Jacobi-frame interpretation, the use of the two sampled linear forms along the
trip, the radial substitution z^2=1/R-1/M, and the conversion of the Taylor
remainder into a torque bound. No outside sources are used.
"""

from chemlean import *


@theorem
def the_matrix_torque_reduces_to_two_cross_products():
    """Check the matrix identity componentwise for independent vectors."""
    sx, sy, sz, ax, ay, az, nx, ny, nz, a, e, inverse_m = (
        unknown(name)
        for name in (
            "sx",
            "sy",
            "sz",
            "Ax",
            "Ay",
            "Az",
            "Nx",
            "Ny",
            "Nz",
            "a",
            "e",
            "inverse mass",
        )
    )
    s, A, N = (sx, sy, sz), (ax, ay, az), (nx, ny, nz)
    dot_s = sx * nx + sy * ny + sz * nz
    dot_A = ax * nx + ay * ny + az * nz
    twice_MN = tuple(
        a**2 * (1 - e**2) * N[i] - a * inverse_m * s[i] * dot_s + 5 * a**2 * A[i] * dot_A
        for i in range(3)
    )
    lhs = (
        twice_MN[1] * nz - twice_MN[2] * ny,
        twice_MN[2] * nx - twice_MN[0] * nz,
        twice_MN[0] * ny - twice_MN[1] * nx,
    )
    sxn = (sy * nz - sz * ny, sz * nx - sx * nz, sx * ny - sy * nx)
    axn = (ay * nz - az * ny, az * nx - ax * nz, ax * ny - ay * nx)
    rhs = tuple(-a * inverse_m * dot_s * sxn[i] + 5 * a**2 * dot_A * axn[i] for i in range(3))
    return all(show(lhs[i] == rhs[i]) for i in range(3))


@theorem
def the_two_sampled_linear_forms_have_the_even_sum():
    """Cancel the cross terms between the plus and minus samples."""
    x, y, p, q, t, v = (unknown(name) for name in ("x", "y", "p", "q", "t", "v"))
    plus = (t * x + v * y) * (t * p + v * q)
    minus = (t * x - v * y) * (t * p - v * q)
    return show(plus + minus == 2 * (t**2 * x * p + v**2 * y * q))


@theorem
def the_radial_substitution_has_the_stated_quadratic_form():
    """Use z^2=1/R-1/M to factor the squared-radius difference."""
    b, z, j = (unknown(name) for name in ("b", "z", "j"))
    inverse_R = b + z**2
    inverse_M = b
    return show(
        2 * (inverse_R - inverse_M) - j * (inverse_R**2 - inverse_M**2)
        == z**2 * (2 - j * (2 * b + z**2))
    )


@theorem
def the_osculating_pericentres_have_the_stated_spin_difference():
    """Substitute the two energy formulas and factor by p1-p0."""
    p0, p1, I0, I1, m = (unknown(name) for name in ("p0", "p1", "I0", "I1", "m"))
    s0_squared = 2 * m * p0 + 2 * I0 * p0**2
    s1_squared = 2 * m * p1 + 2 * I1 * p1**2
    return s1_squared - s0_squared == (2 * m + 2 * I0 * p0 + 2 * I1 * p1) * (
        p1 - p0
    ) + 2 * p0 * p1 * (I1 - I0)


@theorem
def the_third_moment_is_expressed_by_the_second():
    """Eliminate x^2+z^2 between the displayed moments."""
    x, z, b = (unknown(name) for name in ("x", "z", "b"))
    M2 = (x**2 + z**2) / 2 + 2 * b**2
    M3 = -5 * b**3 / 2 - 15 * b * (x**2 + z**2) / 8
    return 5 * b**3 - 15 * b * M2 / 4 == M3
