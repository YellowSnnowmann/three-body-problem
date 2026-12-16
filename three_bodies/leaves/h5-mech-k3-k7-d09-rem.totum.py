"""K3-D09-rem: the lifted-angle remainder after substituting X = e cos, Z = e sin.

This is the hand step of h4-k7-clock-lifted-hit.md section 5, the line before (11):

    rem = theta' - l/r = [ cos theta (l'y + l B) + sin theta (rho' r) ] / e,

where the exact numerator identity K7-D09 (checked in
h5-k7-direct-derivative-identities.totum.py, `d09_angle_numerator_identity`) has
already given

    N := X (l' y + l B) + Z rho' r,        theta' = l/r + N/e^2.

What is new here is the substitution `X = e c`, `Z = e s` with `c^2 + s^2 = 1`
and `e > 0`, and the exact cancellation of one factor of `e`:

    N/e^2 = [ c (l' y + l B) + s (rho' r) ] / e.

Every claim is an exact rational identity under declared equalities.  No float is
used, no `sorry`, no new rule, no claim weakened.  `e`, `l`, and `r` are declared
above zero, which is the hypothesis `e > 0`, `l > 0`, and the domain condition
`r > 0` that `l/r` needs.

This is a conditional lemma: the rate `theta' = l/r + N/e^2` is a hypothesis here,
not something this program proves.

Joins by reading (also in h5-mech-k3-k7-d09-rem.md):
  * K7-D09's numerator identity is checked in
    h5-k7-direct-derivative-identities.totum.py (`d09_angle_numerator_identity`),
    but the passage from that numerator to the rate `theta' = l/r + N/e^2` is the
    hand step of h4-k7-clock-lifted-hit.totum.py section 4(c) / section 1 lemma.
    That source program is not fully closed: it rests 11 theorems on named sorries
    (FTC/elementary integrals, one integration by parts, the lift's global
    existence, and the angle-time change of variables).  None of those is used
    here.  This leaf consumes `N` and `theta' = l/r + N/e^2` as hypotheses, so it
    is proved conditional on that hand step and claims no closure of it; it does
    not re-derive the derivative.
  * The circle identity `X^2 + Z^2 = e^2` is taken from
    h4-k7-clock-lifted-hit.totum.py (`circle_identity`).  Theorem
    `rem_xy_on_the_circle` below re-checks the part that the substitution supplies:
    `X = e c`, `Z = e s`, `c^2 + s^2 = 1` give `X^2 + Z^2 = e^2`.
  * The interpretation of `c`, `s` as `cos theta`, `sin theta` is the name of the
    lift in section 4(b) of the source leaf; only `c^2 + s^2 = 1` enters the
    algebra, and it enters only through `rem_xy_on_the_circle`.
"""

from totum import *


@theorem
def rem_xy_on_the_circle():
    """X = e c, Z = e s and c^2 + s^2 = 1 give X^2 + Z^2 = e^2.

    This is the substitution side of the checked circle identity
    (`circle_identity` in h4-k7-clock-lifted-hit.totum.py): the point (X, Z) that
    the lift writes as e (cos, sin) really lies on the circle of radius e.
    """
    e, c, s, X, Z = (unknown(n) for n in ("e", "c", "s", "X", "Z"))
    with given(
        e * c == X,
        e * s == Z,
        c * c + s * s == 1,
        example=[e == 1, c == 1, s == 0, X == 1, Z == 0],
    ):
        return show(e * e == X * X + Z * Z)


@theorem
def rem_numerator_over_e_squared():
    """N = X (l' y + l B) + Z (rho' r), X = e c, Z = e s, e > 0
    =>  N / e^2 = [c (l' y + l B) + s (rho' r)] / e.

    One factor of e cancels from each term and one from the denominator.
    """
    e = unknown("e", above=0)
    c, s, X, Z, ell, ellp, y, B, rho, rhop, r, N = (
        unknown(n) for n in ("c", "s", "X", "Z", "l", "lp", "y", "B", "rho", "rhop", "r", "N")
    )
    with given(
        e * c == X,
        e * s == Z,
        c * c + s * s == 1,
        X * (ellp * y + ell * B) + Z * rhop * r == N,
        example=[
            e == 1,
            c == 1,
            s == 0,
            X == 1,
            Z == 0,
            ell == 1,
            ellp == 0,
            y == 1,
            B == 0,
            rho == 1,
            rhop == 0,
            r == 1,
            N == 0,
        ],
    ):
        return show(N / (e * e) == (c * (ellp * y + ell * B) + s * (rhop * r)) / e)


@theorem
def rem_rate_split():
    """theta' = l/r + N/e^2 gives theta' - l/r = N/e^2, for r > 0 and e > 0."""
    r, e = unknown("r", above=0), unknown("e", above=0)
    ell, N, theta = (unknown(n) for n in ("l", "N", "theta"))
    with given(
        ell / r + N / (e * e) == theta,
        example=[r == 1, e == 1, ell == 0, N == 0, theta == 0],
    ):
        return show(theta - ell / r == N / (e * e))


@theorem
def rem_identity():
    """The obligation: with e > 0, X = e c, Z = e s, c^2 + s^2 = 1, l > 0,
    r > 0, N = X (l' y + l B) + Z (rho' r) and theta' = l/r + N/e^2,

        theta' - l/r = [c (l' y + l B) + s (rho' r)] / e.

    This is lifted-hit section 5, the exact rewrite behind (11).  It is pure
    algebra: `rem_rate_split` removes l/r, `rem_numerator_over_e_squared`
    substitutes X, Z and cancels e.
    """
    e, ell, r = unknown("e", above=0), unknown("l", above=0), unknown("r", above=0)
    c, s, X, Z, ellp, y, B, rho, rhop, N, theta = (
        unknown(n) for n in ("c", "s", "X", "Z", "lp", "y", "B", "rho", "rhop", "N", "theta")
    )
    with given(
        e * c == X,
        e * s == Z,
        c * c + s * s == 1,
        X * (ellp * y + ell * B) + Z * rhop * r == N,
        ell / r + N / (e * e) == theta,
        example=[
            e == 1,
            ell == 1,
            r == 1,
            c == 1,
            s == 0,
            X == 1,
            Z == 0,
            ellp == 0,
            y == 1,
            B == 0,
            rho == 1,
            rhop == 0,
            N == 0,
            theta == 1,
        ],
    ):
        return show(theta - ell / r == (c * (ellp * y + ell * B) + s * (rhop * r)) / e)


@theorem
def rem_is_bounded_by_the_two_coefficients():
    """The form (11) consumes: with c^2 + s^2 = 1,
    [c A + s C]^2 <= A^2 + C^2 for A = l' y + l B and C = rho' r.

    This is the exact Cauchy step on the circle quoted in lifted-hit section 5;
    included so the rewrite above is connected to the bound that follows it.
    """
    c, s, A, C = (unknown(n) for n in ("c", "s", "A", "C"))
    with given(
        c * c + s * s == 1,
        example=[c == 1, s == 0, A == 0, C == 0],
    ):
        return show((c * A + s * C) ** 2 <= A * A + C * C)
