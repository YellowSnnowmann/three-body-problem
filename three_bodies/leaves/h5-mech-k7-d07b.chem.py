"""K7-D07b: the scalar step from the radial-acceleration identity to R'' >= -|Y''|.

Closes the J4 gap named in MECHANICAL-PROGRESS.md section 7 item 2: the step between
K7-D07 (`R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R`) and the twice-integrated radial bound.
The identity itself is checked in h5-k7-direct-derivative-identities.chem.py
(`d07_radial_acceleration_identity`); the Cauchy inequalities behind its two signs
are checked as the Lagrange identity (`t02_lagrange_identity_plane`) in the same
file. What is new here is the exact scalar deduction:

    R > 0,  b = |V|^2 - R'^2 >= 0,  A = Y.Y'' >= -R|Y''|,  W = |Y''| >= 0
    =>  R'' = b/R + A/R >= -W.

Every claim is an exact rational inequality or exact algebra.  No float is used.
No `sorry`, no new rule, no claim weakened.

Joins by reading:
  * The radial-acceleration identity is taken from the checked K7-D07 program, not
    re-derived here.  Its right-hand side is exactly `b/R + A/R` under the names
    b = |V|^2 - R'^2 and A = Y.Y''; that is a definitional reading of K7-D07, which
    the scalar composition below consumes as a given equality.
  * The hypotheses b >= 0 and A >= -R|Y''| are the conclusions of the Cauchy step
    (K7-T02, checked).  Theorems 1 and 2 below re-check them from the component
    definitions, so this leaf carries that step explicitly as well; the scalar
    composition (theorem 3) is the only part that was still open.
  * The two component lemmas are written in the plane, matching the plane form of
    `d07_radial_acceleration_identity` and `t02_lagrange_identity_plane`.  The
    space form of the Lagrange identity is checked separately in the same file and
    the scalar step is dimension-free.
  * Integrating R'' >= -W twice (K7-A06) is outside this obligation and is not
    claimed here.
"""

from chemlean import *


@theorem
def d07b_velocity_gap_is_nonnegative():
    """b = |V|^2 - R'^2 >= 0, where R = |Y| and R' = (Y.V)/R.

    This is the first sign in the identity: R'^2 = (Y.V)^2/R^2 <= |V|^2.
    Only the plane components are needed; the inequality is the Lagrange identity.
    """
    Y1, Y2, V1, V2 = (unknown(n) for n in ("Y1", "Y2", "V1", "V2"))
    with given(Y1 * Y1 + Y2 * Y2 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2)
        Rp = (Y1 * V1 + Y2 * V2) / R
        b = V1 * V1 + V2 * V2 - Rp * Rp
        return show(b >= 0)


@theorem
def d07b_pairing_with_normal_is_bounded():
    """A = Y.Y'' >= -R|Y''|, where R = |Y| and W = |Y''|.

    This is the second sign in the identity, the Lagrange identity for Y and Y''.
    """
    Y1, Y2, A1, A2 = (unknown(n) for n in ("Y1", "Y2", "A1", "A2"))
    with given(Y1 * Y1 + Y2 * Y2 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2)
        W = sqrt(A1 * A1 + A2 * A2)
        A = Y1 * A1 + Y2 * A2
        return show(A >= -R * W)


@theorem
def d07b_gap_term_over_radius_is_nonnegative():
    """b >= 0 and R > 0 give b/R >= 0, the first term of R''."""
    R, b = (unknown(n) for n in ("R", "b"))
    with given(R > 0, b >= 0):
        return show(b / R >= 0)


@theorem
def d07b_normal_term_over_radius_is_at_least_minus_norm():
    """A >= -R W and R > 0 give A/R >= -W, the second term of R''."""
    R, A, W = (unknown(n) for n in ("R", "A", "W"))
    with given(R > 0, A >= -R * W):
        return show(A / R >= -W)


@theorem
def d07b_radial_acceleration_is_at_least_minus_norm():
    """R'' = b/R + A/R >= -W, given R > 0, b >= 0, W >= 0 and A >= -R W.

    This is the exact J4 step: with the K7-D07 identity supplying
    R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R and b, A, W named as there, it shows
    R'' >= -|Y''|.  The signs of b and of A + R W are added, then divided by R > 0.
    """
    R, b, A, W, Rpp = (unknown(n) for n in ("R", "b", "A", "W", "Rpp"))
    with given(R > 0, b >= 0, W >= 0, A >= -R * W), given(Rpp == b / R + A / R):
        return show(Rpp >= -W)
