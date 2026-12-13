"""Exact direct launches in radial and shape coordinates for note 146.

The asymptotic separation estimate of note 146 and its connection to the
physical scaling of note 113 are hand joins. The certified local fate and
the choice of finite precision are hand joins to note 138. No outside
sources are used. A returned ``None`` means the fate remains inconclusive.
"""

import b_euler_plane

_RADIAL = (0, 0, 1, 0)
_TRANSVERSE = (0, 0, 0, 1)


def launch(x, y, u, w):
    """Return exact ordered physical rows from normalized ``(x,y,u,w)``."""
    return b_euler_plane.launch(x, y, u, w, _RADIAL, _TRANSVERSE)


def classify(x, y, u, w):
    """Return hit, escape, stay, or ``None`` for the exact planar launch.

    Refinement precision is the square of the largest numerator or
    denominator bit length among normalized ``x,y,u,w``. The geometric
    guard of note 138 raises ValueError outside the local domain.
    """
    return b_euler_plane.classify(x, y, u, w, _RADIAL, _TRANSVERSE)
