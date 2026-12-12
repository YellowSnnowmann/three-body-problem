"""A primitive for the elliptic Kepler mean, checked as a scalar identity.

Joined by reading: x and y are the projections of q+a*ecc and
r*u*sqrt(a/kappa), respectively; h=1-r/a and
g=-q·u/sqrt(kappa*a). The rotating-coordinate equations are
x'=y, y'=-x, h'=g, g'=-h.
"""

from chemlean import *

x, y, h, g = (unknown(name) for name in ("x", "y", "h", "g"))
_rates = [(x, y), (y, -x), (h, g), (g, -h)]
c = x * h + y * g
M = (x**2 + y**2) / 2 + 2 * c**2
P = (
    -x * y / 2
    + 2 * c * y
    + (c**2 - M) * g
    - c * (x * g + y * h) / 2
    + (g * x**2 + 2 * h * x * y + 2 * g * y**2) / 3
)


@theorem
def the_projected_eccentricity_is_constant():
    """The projection c=xh+yg is constant under simultaneous rotation."""
    return change(c, _rates) == 0


@theorem
def the_projected_mean_is_constant():
    """M=(x²+y²)/2+2c² is constant under simultaneous rotation."""
    return change(M, _rates) == 0


@theorem
def the_mean_anomaly_primitive():
    """Differentiate P to obtain (1-h)((x-c)²-M)."""
    return change(P, _rates) == (1 - h) * ((x - c) ** 2 - M)
