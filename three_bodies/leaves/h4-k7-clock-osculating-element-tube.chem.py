"""Scalar steps of h4-k7-clock-osculating-element-tube (see the markdown beside it).

The lemma is the first-exit control tube of note 89 section 2, plus the two
osculating-element rates s' = q x T and b' = T x s + u x (q x T) and the drift
bounds |s - s0| <= 29 lam, |e - e0| <= 29 lam, with e^2 = 1 - rho |s|^2.
No Duhamel, no integrated-twice argument, no Sundman clock: the periapsis is
reached from the element drift alone.

This program checks only the scalar arithmetic and the polynomial vector
identities.  It assumes no calculus, uses no float, and states no sorry.  The
analytic steps J1 to J7 are proved by hand in the .md, because chemlean has no
derivative or integral of a function:

  J1  Newton in the units G(m1+m2) = 1:
        q'' = -q/r^3 + T,  T = gamma (F(x1) - F(x2)),  F(z) = (Y-z)/|Y-z|^3,
        Y'' = -(1+gamma)(mu1 F(x1) + mu2 F(x2)),  |x_i| <= c r,
        rho = 2/r - |u|^2,  rho' = -2 u.T.                 (hand, .md section 2)
  J2  DG(W) = I/|W|^3 - 3 W W^T/|W|^5 and ||DG(W)|| = 2/|W|^3; the mean value
        inequality along the pair segment (FTC, .md sections 3.1 to 3.3).  The
        polynomial identity behind ||DG(W) v|| <= 2 |v| / |W|^3 is checked.
  J3  R'' = (|V|^2 - R'^2)/R + Y.Y''/R >= -|Y''| where R > 0 (Cauchy-Schwarz,
        .md section 3.4).
  J4  rho, R continuous on [0,7]; the set of times where the closed bounds hold
        is closed; the first exit is at 7 because the bounds are strict at the
        exit time (.md section 4).  No gap d enters.  Gives r < 2.04,
        r |u| < 1.008.
  J5  The elementary rates: s' = q x T (the u x u and q x q terms vanish), and
        b' = T x s + u x (q x T) after the u/r and (q.u) q/r^3 terms cancel
        (.md section 5).  The three triple-product identities are checked here.
  J6  |s'| <= lam r^2, |b'| <= 2 lam r^2 |u|, integrated over at most 7 time
        units with r <= 400/197 and r|u| < 1008/1000 (.md section 6).  Also the
        identity e^2 = 1 - rho |s|^2, checked here in its polynomial pieces.
  J7  Time reversal sends w0 to -w0 and keeps rho, r, |u|, R, T, |b|, and the
        drift bounds from time 0 (.md section 7).
"""

from chemlean import *

RHO_LO = exact("985/1000")
C_204 = exact("204/100")
S_1008 = exact("1008/1000")
R_MAX = exact("400/197")
R2_MAX = R_MAX * R_MAX  # (400/197)^2


# ------------------------------------------------------------ scalar constants


@theorem
def rho_low_bound():
    """|rho - 1| <= 15 lambda and lambda <= 1/1000 give rho >= 985/1000, hence rho > 0."""
    return (
        15 * exact("1/1000") == exact("15/1000") and 1 - exact("15/1000") == RHO_LO and RHO_LO > 0
    )


@theorem
def rho_is_positive():
    """Symbolic: rho - 1 >= -15 lam, 0 < lam <= 1/1000 give rho > 0."""
    rho, lam = unknown("rho"), unknown("lam")
    with given(
        rho - 1 >= -15 * lam,
        lam > 0,
        lam <= exact("1/1000"),
        example=[rho == 1, lam == exact("1/2000")],
    ):
        return show(rho > 0)


@theorem
def r_below_2_04():
    """rho >= 985/1000 gives r <= 2/rho <= 2/(985/1000) = 400/197 < 2.04."""
    return R_MAX == 2 / RHO_LO and R_MAX < C_204 and exact("2") < C_204 * RHO_LO


@theorem
def speed_below_1_008():
    """rho r^2 |u|^2 = 1 - (1 - rho r)^2 <= 1 gives r |u| < 1.008."""
    return exact("1") < S_1008**2 * RHO_LO


@theorem
def the_energy_identity():
    """rho (2r - rho r^2) = 1 - (1 - rho r)^2, an exact identity."""
    r, rho = unknown("r"), unknown("rho")
    with given(r > 0, rho > 0, example=[r == 1, rho == 1]):
        return show(rho * (2 * r - rho * r * r) == 1 - (1 - rho * r) ** 2)


@theorem
def drift_constant_is_14_112():
    """|rho'| <= 2 lam r|u| < 2 * 1.008 lam = 2.016 lam; over 7 time units, 14.112 < 15."""
    return (
        exact("2016/1000") == 2 * S_1008
        and 7 * exact("2016/1000") == exact("14112/1000")
        and exact("14112/1000") < 15
    )


@theorem
def seven_r_squared_is_below_29():
    """r <= 400/197 gives 7 r^2 <= 7 (400/197)^2 = 1120000/38809 < 29."""
    return exact("1120000/38809") == 7 * R2_MAX and exact("1120000/38809") < 29


@theorem
def seven_twice_r_u_times_r_is_below_29():
    """r <= 400/197 and r|u| < 1008/1000 give 7 * 2 * (r|u|) * r
    < 7 * 2 * (1008/1000) * (400/197) < 29."""
    return 7 * 2 * S_1008 * R_MAX < 29


# ------------------------------------------------------------ symbolic drifts


@theorem
def drift_below_fifteen_lambda():
    """lam > 0, 0 <= t <= 7, 0 <= S = r|u| < 1008/1000 and |drift| <= 2 lam S t
    give |drift| <= 15 lam.  Both signs."""
    lam, S, t, d = (unknown(n) for n in ("lam", "S", "t", "d"))
    with given(
        lam > 0,
        S >= 0,
        S < S_1008,
        t >= 0,
        t <= 7,
        d <= 2 * lam * S * t,
        d >= -2 * lam * S * t,
        example=[lam == 1, S == 1, t == 1, d == 0],
    ):
        a = show(d <= 15 * lam, using=[lam * (15 - 2 * S * t)])
        b = show(d >= -15 * lam, using=[lam * (15 - 2 * S * t)])
    return a and b


@theorem
def angular_momentum_drift_below_29_lambda():
    """lam > 0, 0 <= t <= 7, 0 <= R2 = r^2 <= (400/197)^2, |ds| <= lam R2 t
    give |ds| <= 29 lam.  Both signs."""
    lam, R2, t, ds = (unknown(n) for n in ("lam", "R2", "t", "ds"))
    with given(
        lam > 0,
        R2 >= 0,
        R2 <= R2_MAX,
        t >= 0,
        t <= 7,
        ds <= lam * R2 * t,
        ds >= -lam * R2 * t,
        example=[lam == 1, R2 == 1, t == 1, ds == 0],
    ):
        a = show(ds <= 29 * lam, using=[lam * (29 - R2 * t)])
        b = show(ds >= -29 * lam, using=[lam * (29 - R2 * t)])
    return a and b


@theorem
def eccentricity_vector_drift_below_29_lambda():
    """lam > 0, 0 <= t <= 7, 0 <= Rm = r <= 400/197, 0 <= S = r|u| < 1008/1000
    and |db| <= 2 lam Rm S t give |db| <= 29 lam.  Both signs."""
    lam, Rm, S, t, db = (unknown(n) for n in ("lam", "Rm", "S", "t", "db"))
    with given(
        lam > 0,
        Rm >= 0,
        Rm <= R_MAX,
        S >= 0,
        S < S_1008,
        t >= 0,
        t <= 7,
        db <= 2 * lam * Rm * S * t,
        db >= -2 * lam * Rm * S * t,
        example=[lam == 1, Rm == 1, S == 1, t == 1, db == 0],
    ):
        a = show(db <= 29 * lam, using=[lam * (29 - 2 * Rm * S * t)])
        b = show(db >= -29 * lam, using=[lam * (29 - 2 * Rm * S * t)])
    return a and b


@theorem
def eccentricity_drift_from_vector_drift():
    """e = |b|: | |b(t)| - |b(0)| | <= |b(t) - b(0)| <= 29 lam (reverse triangle).
    Written with unknowns: |e - e0| <= |m - m0| and |m - m0| <= 29 lam."""
    e, e0, m, m0, lam = (unknown(n) for n in ("e", "e0", "m", "m0", "lam"))
    with given(
        lam > 0,
        m - m0 <= 29 * lam,
        m0 - m <= 29 * lam,
        e >= 0,
        e0 >= 0,
        e - e0 <= m - m0,
        e0 - e <= m0 - m,
        example=[e == 0, e0 == 0, m == 0, m0 == 0, lam == 1],
    ):
        a = show(e - e0 <= 29 * lam)
        b = show(e0 - e <= 29 * lam)
    return a and b


# -------------------------------------------------- polynomial vector identities


@theorem
def lagrange_identity_squared():
    """|q x u|^2 = |q|^2 |u|^2 - (q.u)^2, an exact polynomial identity in R^3."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    qq = q1 * q1 + q2 * q2 + q3 * q3
    uu = u1 * u1 + u2 * u2 + u3 * u3
    qu = q1 * u1 + q2 * u2 + q3 * u3
    c1 = q2 * u3 - q3 * u2
    c2 = q3 * u1 - q1 * u3
    c3 = q1 * u2 - q2 * u1
    with given(example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3]):
        return show(c1 * c1 + c2 * c2 + c3 * c3 == qq * uu - qu * qu)


@theorem
def q_cross_q_cross_u():
    """q x (q x u) = (q.u) q - (q.q) u, the triple-product identity (componentwise)."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    qq = q1 * q1 + q2 * q2 + q3 * q3
    qu = q1 * u1 + q2 * u2 + q3 * u3
    # s = q x u
    s1 = q2 * u3 - q3 * u2
    s2 = q3 * u1 - q1 * u3
    s3 = q1 * u2 - q2 * u1
    # q x s
    x1 = q2 * s3 - q3 * s2
    x2 = q3 * s1 - q1 * s3
    x3 = q1 * s2 - q2 * s1
    with given(example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3]):
        return (
            show(x1 == qu * q1 - qq * u1)
            and show(x2 == qu * q2 - qq * u2)
            and show(x3 == qu * q3 - qq * u3)
        )


@theorem
def u_cross_q_cross_u():
    """u x (q x u) = (u.u) q - (u.q) u, componentwise."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    uu = u1 * u1 + u2 * u2 + u3 * u3
    qu = q1 * u1 + q2 * u2 + q3 * u3
    s1 = q2 * u3 - q3 * u2
    s2 = q3 * u1 - q1 * u3
    s3 = q1 * u2 - q2 * u1
    x1 = u2 * s3 - u3 * s2
    x2 = u3 * s1 - u1 * s3
    x3 = u1 * s2 - u2 * s1
    with given(example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3]):
        return (
            show(x1 == uu * q1 - qu * u1)
            and show(x2 == uu * q2 - qu * u2)
            and show(x3 == uu * q3 - qu * u3)
        )


@theorem
def triple_product_u_q_T():
    """u x (q x T) = (u.T) q - (u.q) T, componentwise."""
    q1, q2, q3, u1, u2, u3, t1, t2, t3 = (
        unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3", "t1", "t2", "t3")
    )
    uT = u1 * t1 + u2 * t2 + u3 * t3
    uq = u1 * q1 + u2 * q2 + u3 * q3
    # q x T
    w1 = q2 * t3 - q3 * t2
    w2 = q3 * t1 - q1 * t3
    w3 = q1 * t2 - q2 * t1
    # u x w
    x1 = u2 * w3 - u3 * w2
    x2 = u3 * w1 - u1 * w3
    x3 = u1 * w2 - u2 * w1
    with given(
        example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3, t1 == 0, t2 == 1, t3 == 1]
    ):
        return (
            show(x1 == uT * q1 - uq * t1)
            and show(x2 == uT * q2 - uq * t2)
            and show(x3 == uT * q3 - uq * t3)
        )


@theorem
def u_cross_s_dot_q_is_s_squared():
    """(u x (q x u)).q = |q|^2 |u|^2 - (q.u)^2 = |s|^2, so the cross term in
    |b|^2 = |u x s|^2 - 2 (u x s).q / r + 1 equals |s|^2."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    qq = q1 * q1 + q2 * q2 + q3 * q3
    uu = u1 * u1 + u2 * u2 + u3 * u3
    qu = q1 * u1 + q2 * u2 + q3 * u3
    s1 = q2 * u3 - q3 * u2
    s2 = q3 * u1 - q1 * u3
    s3 = q1 * u2 - q2 * u1
    # y = u x s
    y1 = u2 * s3 - u3 * s2
    y2 = u3 * s1 - u1 * s3
    y3 = u1 * s2 - u2 * s1
    with given(example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3]):
        return show(y1 * q1 + y2 * q2 + y3 * q3 == qq * uu - qu * qu)


@theorem
def u_cross_s_squared_is_u_squared_times_s_squared():
    """|u x (q x u)|^2 = |u|^2 |s|^2, since u.s = 0 (so the (u.s)^2 term drops)."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    uu = u1 * u1 + u2 * u2 + u3 * u3
    qu = q1 * u1 + q2 * u2 + q3 * u3
    qq = q1 * q1 + q2 * q2 + q3 * q3
    s2 = qq * uu - qu * qu
    s1 = q2 * u3 - q3 * u2
    s2c = q3 * u1 - q1 * u3
    s3 = q1 * u2 - q2 * u1
    y1 = u2 * s3 - u3 * s2c
    y2 = u3 * s1 - u1 * s3
    y3 = u1 * s2c - u2 * s1
    with given(example=[q1 == 1, q2 == 2, q3 == 2, u1 == 1, u2 == 0, u3 == 3]):
        return show(y1 * y1 + y2 * y2 + y3 * y3 == uu * s2)


@theorem
def eccentricity_identity_symbolic():
    """With A = |u x s|^2 = U S2, P = (u x s).q = S2, U = |u|^2, S2 = |s|^2:
    |u x s - q/r|^2 = A - 2 P/r + 1 = 1 + (U - 2/r) S2 = 1 - (2/r - U) S2."""
    r, U, S2, A, P = (unknown(n) for n in ("r", "U", "S2", "A", "P"))
    with given(
        r > 0,
        A == U * S2,
        P == S2,
        example=[r == 1, U == 1, S2 == 1, A == 1, P == 1],
    ):
        a = show(A - 2 * P / r + 1 == 1 - (2 / r - U) * S2)
        b = show(1 + (U - 2 / r) * S2 == 1 - (2 / r - U) * S2)
    return a and b


@theorem
def dg_numerator_square_norm_identity():
    """DG(W)v = v/|W|^3 - 3 (W.v) W/|W|^5 = -v_num/(rr rho^3) with
    v_num = 3 (W.v) W - rr v; exact: |v_num|^2 = 3 rr (W.v)^2 + rr^2 |v|^2."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 3 * rr * s * s + rr * rr * zz)


@theorem
def dg_operator_norm_is_at_most_two_over_rho_cubed():
    """||DG(W) v||^2 = |v_num|^2/(rr^2 rho^6) <= (2/rho^3)^2 |v|^2, from the
    Lagrange identity (W.v)^2 <= rr |v|^2 and rr > 0."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(rr > 0, example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(
            v1 * v1 + v2 * v2 + v3 * v3 <= 4 * rr * rr * zz,
            using=[
                (w1 * z2 - w2 * z1) ** 2 + (w1 * z3 - w3 * z1) ** 2 + (w2 * z3 - w3 * z2) ** 2,
                dg_numerator_square_norm_identity,
            ],
        )


# Prints:
#
#     h4-k7-clock-osculating-element-tube: scalar checks pass
#
@main
def main():
    print("h4-k7-clock-osculating-element-tube: scalar checks pass")
