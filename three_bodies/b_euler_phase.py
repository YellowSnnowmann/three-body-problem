"""Exact Euler-shape launches for note 113.

I read the coordinates in notes 67 section 1 and 65 section 1. The joins to
their physical scaling, note 68's exit graph and the uniform error estimate
in note 113 section 5 are by hand. I read b_euler_field and the projector
formula in note 65. No external sources are used.
"""

from fractions import Fraction as F

from b_euler_exit import MODE
from b_euler_field import RATE

MASSES = (F(1657, 2050), F(4193, 18450), F(1, 100))
XI = (F(-19, 82), F(63, 82), F(52, 41))
SHAPE = (F(171913, 29625503), -F(1107, 17879), F(16772, 17879))
INERTIA = F(32549, 168100)
SECOND_INERTIA = F(136477957, 14072113925)
LENGTH_SCALE = 484
VELOCITY_SCALE = 22


def _fraction(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError(f"{name} must be an integer or Fraction")
    return F(value)


def launch(e, t, h, s):
    """Return the exact planar mass-position-velocity rows for one phase.

    ``t`` is the tangent of half the true anomaly. The output uses note 65's
    physical scaling: positions divided by 484 and velocities multiplied by 22.
    """
    e, t, h, s = (
        _fraction(value, name)
        for value, name in zip((e, t, h, s), ("e", "t", "h", "s"), strict=True)
    )
    if not 0 < e < 1:
        raise ValueError("e must lie strictly between 0 and 1")
    if t <= 0 or h <= 0:
        raise ValueError("t and h must be positive")

    cosine = (1 - t**2) / (1 + t**2)
    sine = 2 * t / (1 + t**2)
    radius = 1 / (1 + e * cosine)
    P = e * sine
    eta = SECOND_INERTIA / INERTIA
    a = eta * h**2 * (1 + s**2)

    X = (radius, F(0))
    W = (F(0), F(0))
    V = (P * (1 - a) / (1 + a), 1 / radius)
    U = (2 * P * h * s / (1 + a), 2 * P * h / (1 + a))

    rows = []
    for mass, xi, shape in zip(MASSES, XI, SHAPE, strict=True):
        position = tuple((xi * x + shape * w) / LENGTH_SCALE for x, w in zip(X, W, strict=True))
        velocity = tuple(VELOCITY_SCALE * (xi * v + shape * u) for v, u in zip(V, U, strict=True))
        rows.append((mass, position, velocity))
    return tuple(rows)


def quick_exit(e, t, h, s):
    """Certify hit or escape for launch(e,t,h,s), returning None near the boundary.

    Compare the growing projection divided by P*h to the two-sided
    error of note 113. The estimate holds uniformly in the phase t.
    """
    e, t, h, s = (
        _fraction(value, name)
        for value, name in zip((e, t, h, s), ("e", "t", "h", "s"), strict=True)
    )
    if not (0 < e <= F(1, 10**40) and F(1, 2) <= t <= 1 and 0 < h <= F(1, 100) and -2 <= s <= 2):
        raise ValueError("outside the small elliptic family of note 113")

    a = SECOND_INERTIA / INERTIA * h**2 * (1 + s**2)
    omega_squared = RATE**2 + 2 - MODE
    numerator = (RATE**2 + MODE - 1) * s + 2 * RATE
    denominator = (1 + a) * RATE * (RATE**2 + omega_squared)
    error = denominator * (10**16 * e)
    if (numerator - error).sign() > 0:
        return "escape"
    if (numerator + error).sign() < 0:
        return "hit"
    return None
