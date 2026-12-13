"""Scalar checks for note 178's angular momentum record and reconstruction.

The joins from these identities to the spatial geometry, the descent, and
the reconstruction procedure are by hand. No external sources were used.
"""

from chemlean import *


@theorem
def the_inner_spin_recovers_the_outer_momentum():
    """With L=(a,0,n*S3), the stated H and V recover L from Y cross V."""
    a, n, v = [unknown(name) for name in ("a", "n", "v")]
    f, R = unknown("f", above=0), unknown("R", above=0)
    S1, S2, S3 = [unknown(name) for name in ("S1", "S2", "S3")]
    S = (S1, S2, S3)
    H1, H2 = (a - n * S1) / f, -n * S2 / f
    V = (H2 / R, -H1 / R, v)
    cross = (-R * V[1], R * V[0], 0)
    recovered = tuple(n * S[i] + f * cross[i] for i in range(3))
    return show(cross == (H1, H2, 0)) and show(recovered == (a, 0, n * S3))


@theorem
def square_root_variation_is_bounded_by_the_squared_variation():
    """For x>=y>=0, (x-y)^2 <= |x^2-y^2|."""
    x, y = unknown("x"), unknown("y")
    with given(x >= y, y >= 0):
        return (
            show((x - y) ** 2 <= (x - y) * (x + y))
            and show((x - y) * (x + y) == x**2 - y**2)
            and show(abs(x**2 - y**2) == x**2 - y**2)
        )
