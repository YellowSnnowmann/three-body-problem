"""K7 direct-clock chain: exact derivative identities, one micro-obligation each.

These are the derivative rows of three_bodies/leaves/K7-MICRO-LEDGER.md (K7-D01,
D02, D03, D04, D05, D06, D07, D08, D09, and the K7-A09 product/quotient rule, plus the
K7-T02 Lagrange norm identity, the convexity bound behind K7-N01, and the K7-D10 constant
arithmetic).  The ledger
marked the derivative rows BLOCKER on the reading that chemlean has no derivative
rule.  It does have one for a formula in unknowns: `change(formula, rates)` is
the exact chain rule of src/chemlean/prover.py, and `show` checks the result as a
rational identity.  A theorem below is therefore an exact derivative identity
under *declared* rates.  What is NOT checked, and is stated as the join, is that
the declared rates are the physical ones: Newton's law `q'' = -q/r^3 + T` and its
consequences.  That law is the leaf's own hypothesis (H3'), not a calculus gap.

Every number is exact.  No float appears.  No `sorry`, no new rule, no claim bent.

Joins by reading (also in MECHANICAL-PROGRESS.md):
  * Newton's law in the pair frame, q'' = -q/r^3 + T, and u = q'.  Declared below
    as the rates of q and u; taken from h4-k7-clock-direct-input-packet.
  * The Sundman clock dt/dtau = r (h4-k7-clock-direct-sundman-oscillator).
  * l = sqrt(rho), l' = rho'/(2l), and e^2 = X^2 + Z^2 (h4-k7-clock-lifted-hit).
  * |rem| <= 8 lambda and rho >= 1 - 14.112 lambda (lifted-hit, arithmetic already
    checked there); used only in d09_theta_rate_positive.
"""

from chemlean import *

LAM = exact("1/1000")


# ------------------------------------------------- exact derivative identities in components


@theorem
def d01_rho_rate_is_minus_two_u_dot_T():
    """rho = 2/r - |u|^2, r = |q|, q' = u, u' = -q/r^3 + T.  Then rho' = -2 u.T.

    Exactly `change(rho, rates) == -2 (u1 T1 + u2 T2)`, with r a square root, so the
    quotient rule and the root rule are applied by the checker.
    """
    q1, q2, u1, u2, T1, T2 = (unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        rho = 2 / r - (u1 * u1 + u2 * u2)
        uT = u1 * T1 + u2 * T2
        rates = [(q1, u1), (q2, u2), (u1, -q1 / r**3 + T1), (u2, -q2 / r**3 + T2)]
        return show(change(rho, rates) == -2 * uT)


@theorem
def d02_y_rate_is_u_squared_minus_one_over_r_plus_B():
    """y = q.u, q' = u, u' = -q/r^3 + T.  Then y' = |u|^2 - 1/r + q.T.

    The Kepler term cancels: q.(-q/r^3) = -|q|^2/r^3 = -1/r.
    """
    q1, q2, u1, u2, T1, T2 = (unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        y = q1 * u1 + q2 * u2
        U = u1 * u1 + u2 * u2
        B = q1 * T1 + q2 * T2
        rates = [(q1, u1), (q2, u2), (u1, -q1 / r**3 + T1), (u2, -q2 / r**3 + T2)]
        return show(change(y, rates) == U - 1 / r + B)


@theorem
def d03_eps_rate_is_u_dot_T():
    """eps = |u|^2/2 - 1/r, q' = u, u' = -q/r^3 + T.  Then eps' = u.T.

    The Kepler terms cancel exactly: the kinetic part gives -q.u/r^3 and the
    potential part gives +q.u/r^3.
    """
    q1, q2, u1, u2, T1, T2 = (unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        eps = (u1 * u1 + u2 * u2) / 2 - 1 / r
        uT = u1 * T1 + u2 * T2
        rates = [(q1, u1), (q2, u2), (u1, -q1 / r**3 + T1), (u2, -q2 / r**3 + T2)]
        return show(change(eps, rates) == uT)


@theorem
def d04_eccentricity_vector_rate():
    """s = q x u, b = u x s - q/r, q' = u, u' = -q/r^3 + T.  Then
    b' = T x s + u x (q x T): the Kepler terms cancel, componentwise in the plane.

    This is the identity behind |de/dt| <= |b'| <= 4.113 lambda (K7-D04, D10).
    The terminal arithmetic is `d10_eccentricity_drift_constants` below.
    """
    q1, q2, u1, u2, T1, T2 = (unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2"))
    with given(q1 * q1 + q2 * q2 > 0):
        r = sqrt(q1 * q1 + q2 * q2)
        S = q1 * u2 - q2 * u1
        Q = q1 * T2 - q2 * T1
        b1 = u2 * S - q1 / r
        b2 = -u1 * S - q2 / r
        rates = [(q1, u1), (q2, u2), (u1, -q1 / r**3 + T1), (u2, -q2 / r**3 + T2)]
        lhs1 = change(b1, rates)
        lhs2 = change(b2, rates)
        return show(lhs1 == T2 * S + u2 * Q) and show(lhs2 == -T1 * S - u1 * Q)


@theorem
def a09_product_and_quotient_rule():
    """change(f g) = f' g + f g', and change(f/g) = (f' g - f g')/g^2 for g != 0.

    The two rules K7-A09 names, checked as exact identities rather than quoted.
    """
    f, g, fp, gp = (unknown(n) for n in ("f", "g", "fp", "gp"))
    with given(g != 0):
        product = show(change(f * g, [(f, fp), (g, gp)]) == fp * g + f * gp)
        quotient = show(change(f / g, [(f, fp), (g, gp)]) == (fp * g - f * gp) / (g * g))
    return product and quotient


# ------------------------------------------------------ the Sundman clock (D05, D06)


@theorem
def d05_sundman_radial_rate_is_y():
    """dt/dtau = r and r_t = y/r give r_tau = r r_t = y.

    This is the chain rule for the reparametrisation, with the declared clock rate.
    """
    r, y = unknown("r"), unknown("y")
    with given(r > 0):
        return show(change(r, [(r, r * (y / r))]) == y)


@theorem
def d06_regularised_oscillator():
    """r_tautau + r = 1 + f with f = (1-rho) r + r B, given rho r = 2 - U r,
    r_t = y/r and y_t = U - 1/r + B.

    Compute r_tautau = r y_t by the chain rule, then the exact algebra.
    """
    r, y, U, B, rho = (unknown(n) for n in ("r", "y", "U", "B", "rho"))
    with given(r > 0, rho * r == 2 - U * r):
        y_t = U - 1 / r + B
        r_tautau = change(y, [(y, r * y_t)])
        f = (1 - rho) * r + r * B
        return show(r_tautau + r == 1 + f)


# --------------------------------------------------------- the outer radius (D07, T02)


@theorem
def d07_radial_acceleration_identity():
    """R = |Y|, V = Y', A = Y''.  Then R'' = (|V|^2 - R'^2)/R + (Y.A)/R.

    Both derivatives are taken by `change`, so this is the second-derivative chain
    rule written for the scalar radius, not the vector Y''.
    """
    Y1, Y2, V1, V2, A1, A2 = (unknown(n) for n in ("Y1", "Y2", "V1", "V2", "A1", "A2"))
    with given(Y1 * Y1 + Y2 * Y2 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2)
        rates = [(Y1, V1), (Y2, V2), (V1, A1), (V2, A2)]
        Rp = change(R, rates)
        Rpp = change(Rp, rates)
        VV = V1 * V1 + V2 * V2
        YA = Y1 * A1 + Y2 * A2
        return show(Rpp == (VV - Rp * Rp) / R + YA / R)


@theorem
def t02_lagrange_identity_plane():
    """(W.V)^2 <= |W|^2 |V|^2 in the plane, the completing square W1 V2 - W2 V1."""
    W1, W2, V1, V2 = (unknown(n) for n in ("W1", "W2", "V1", "V2"))
    return show(
        (W1 * V1 + W2 * V2) ** 2 <= (W1 * W1 + W2 * W2) * (V1 * V1 + V2 * V2),
        using=[(W1 * V2 - W2 * V1) ** 2],
    )


@theorem
def t02_lagrange_identity_space():
    """(W.V)^2 <= |W|^2 |V|^2 in space, the sum of the three completing squares.

    This is the Lagrange identity behind |DG(W)v| <= 2|v|/|W|^3 in K7-T02.
    """
    W1, W2, W3, V1, V2, V3 = (unknown(n) for n in ("W1", "W2", "W3", "V1", "V2", "V3"))
    return show(
        (W1 * V1 + W2 * V2 + W3 * V3) ** 2
        <= (W1 * W1 + W2 * W2 + W3 * W3) * (V1 * V1 + V2 * V2 + V3 * V3),
        using=[
            (W1 * V2 - W2 * V1) ** 2,
            (W2 * V3 - W3 * V2) ** 2,
            (W3 * V1 - W1 * V3) ** 2,
        ],
    )


# ---------------------------------------------------------- the angle rate (D08, D09)


@theorem
def d08_oscillator_energy_has_zero_derivative():
    """w'' + w = 0 makes E = (w')^2 + w^2 satisfy E' = 2 w' (w'' + w) = 0.

    The derivative is exact.  That a zero derivative makes E constant (and zero
    from zero data) is the mean-value/uniqueness step, still a named join.
    """
    w, v = unknown("w"), unknown("v")
    return show(change(v * v + w * w, [(w, v), (v, -w)]) == 0)


@theorem
def d09_angle_numerator_identity():
    """X = 1 - rho r, Z = l y, l^2 = rho, l' = rho'/(2l), r' = y/r, y' = U - 1/r + B.
    Then X Z' - Z X' = l e^2/r + X l B + X l' y + Z rho' r, with e^2 = X^2 + Z^2.

    This is the full chain-rule numerator of the lifted angle's rate.  The step
    theta' = (X Z' - Z X')/e^2 is the derivative of the polar angle, still a named
    join (the trig/atan derivative); the numerator here is exact.
    """
    r, rho, ell, y, U, B, rp, yp, ellp, rhop = (
        unknown(n) for n in ("r", "rho", "l", "y", "U", "B", "rp", "yp", "lp", "rhop")
    )
    with given(
        r > 0,
        rho > 0,
        ell > 0,
        ell * ell == rho,
        rho * r == 2 - U * r,
        rp * r == y,
        yp * r == U * r - 1 + B * r,
        2 * ell * ellp == rhop,
    ):
        X = 1 - rho * r
        Z = ell * y
        e2 = X * X + Z * Z
        Xp = change(X, [(rho, rhop), (r, rp)])
        Zp = change(Z, [(ell, ellp), (y, yp)])
        return show(X * Zp - Z * Xp == ell * e2 / r + X * ell * B + X * ellp * y + Z * rhop * r)


@theorem
def l_lower_bound_from_rho():
    """rho >= 1 - 14.112 lambda gives l = sqrt(rho) >= 9929/10000, since
    (9929/10000)^2 = 98585041/10^8 < 985888/10^6 = 1 - 14.112 lambda."""
    return (exact("9929/10000") ** 2 <= 1 - exact("14112/1000000")) and (
        1 - exact("14112/1000000") == exact("985888/1000000")
    )


@theorem
def d09_theta_rate_is_above_478():
    """With l >= 9929/10000, 0 < r <= 2.04 and |rem| <= 8 lambda,
    theta' = l/r + rem >= 0.478 > 0, so the angle clock is strictly increasing.

    Exact: 9929/20400 - 8/1000 = 48829/102000 > 478/1000.
    """
    ell, r, rem = unknown("l"), unknown("r"), unknown("rem")
    with given(
        ell >= exact("9929/10000"),
        r > 0,
        r <= exact("204/100"),
        rem <= 8 * LAM,
        rem >= -8 * LAM,
        example=[ell == 1, r == 1, rem == 0],
    ):
        return show(ell / r + rem >= exact("478/1000"))


@theorem
def a_max_convexity_bound():
    """For 0 <= x <= 1: (1-x)^{3/2} >= 1 - 3x/2.

    The convexity step behind rho^{3/2} >= 1 - 21.168 lambda, i.e. a = 1 - rho^{3/2}
    <= A_MAX, used by lifted-hit and the safe-prefix constants.
    """
    x = unknown("x")
    with given(x >= 0, x <= 1, example=[x == exact("1/4")]):
        return show(sqrt((1 - x) ** 3) >= 1 - 3 * x / 2)


# -------------------------------------------------------- the eccentricity drift (D10)


@theorem
def d10_eccentricity_drift_constants():
    """2 * 2.04 * 1.008 = 4.11264 <= 4.113, and 4.113 * 7 = 28.791.

    The terminal arithmetic of |de/dt| <= 4.113 lambda and |e - e0| <= 28.791 lambda.
    """
    return 2 * exact("204/100") * exact("1008/1000") <= exact("4113/1000") and exact(
        "4113/1000"
    ) * 7 == exact("28791/1000")


# Prints:
#
#     h5-k7-direct-derivative-identities: 16 exact derivative/arithmetic obligations checked
#
@main
def main():
    print("h5-k7-direct-derivative-identities: 16 exact derivative/arithmetic obligations checked")
