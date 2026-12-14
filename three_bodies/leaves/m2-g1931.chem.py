"""Lemma g1931 (H21R-02): the ordinary return-map speed norm identity.

Statement.  With k > 0, r > 0, r^2 = y1^2 + y2^2,
    h  = y1 v2 - y2 v1,
    a1 = v2 h/k - y1/r,
    a2 = -v1 h/k - y2/r,
    b  = (v1^2 + v2^2)/2 - k/r,
then a1^2 + a2^2 = 1 + 2 b h^2/k^2.

This is one rational identity: expand the two squares, use r^2 = y1^2 + y2^2, and
collect over k^2.  Nothing else is used.

Joins by reading (no program here checks them):
  * None of the mathematics: the single theorem below is the whole step.  The
    identity is checked as an exact rational identity in the seven unknowns under
    exactly the antecedents of the micro-obligation.
  * Only the reading of the claim against its consumer H21R-02: that this is the
    speed norm of the differentiated return map.  No physical fact enters the proof.

Sources: none.  This is algebra; no source was read or quoted.
"""

from chemlean import *


@theorem
def g1931_speed_norm_identity():
    """a1^2 + a2^2 = 1 + 2 b h^2/k^2 under the stated definitions and r^2 = y1^2 + y2^2.

    Expand both squares.  The cross terms sum to -2 h (v2 y1 - v1 y2)/(k r)
    = -2 h^2/(k r) since v2 y1 - v1 y2 = h; the radial squares give
    (y1^2 + y2^2)/r^2 = 1 by the given r^2 = y1^2 + y2^2.  Together with the
    v^2 h^2/k^2 terms this is 1 + (v1^2 + v2^2) h^2/k^2 - 2 h^2/(k r), which is the
    right-hand side once b is put in.
    """
    y1, y2, v1, v2, k, r = (unknown(n) for n in ("y1", "y2", "v1", "v2", "k", "r"))
    with given(k > 0, r > 0, r**2 == y1**2 + y2**2):
        h = y1 * v2 - y2 * v1
        a1 = v2 * h / k - y1 / r
        a2 = -v1 * h / k - y2 / r
        b = (v1**2 + v2**2) / 2 - k / r
        return show(a1**2 + a2**2 == 1 + 2 * b * h**2 / k**2)
