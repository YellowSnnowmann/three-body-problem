"""Scalar steps of h4-k7-clock-element-tube (see the markdown beside it).

The lemma is the first-exit control tube of note 89 section 2 (no gap d
assumed), plus the two osculating-element rates s' = q x T and
b' = T x s + u x (q x T), the drift bounds |s - s0| < 29 lam, |b - b0| < 29 lam
and |e - e0| <= |b - b0| < 29 lam, where e = |b|.  Both clocks of Strategy 2
read this one interface; no Duhamel, no integrated-twice argument, no Sundman
clock enters.

This program checks only the scalar arithmetic and the polynomial vector
identities.  It assumes no calculus, uses no float, and states no sorry.  The
analytic steps J1 to J7 are proved by hand in the .md, because chemlean has no
derivative or integral of a function:

  J1  Newton in the units G(m1+m2) = 1:
        q'' = -q/r^3 + T,  T = gamma (F(x1) - F(x2)),  F(z) = (Y-z)/|Y-z|^3,
        Y'' = -(1+gamma) (mu1 F(x1) + mu2 F(x2)),  |x_i| <= c r,
        rho = 2/r - |u|^2,  rho' = -2 u.T.                 (hand, .md section 2)
  J2  DG(W) = I/|W|^3 - 3 W W^T/|W|^5 and ||DG(W)|| = 2/|W|^3; the mean value
        inequality along the pair segment (FTC, .md sections 3.1 to 3.3).  The
        polynomial identity behind ||DG(W) v|| <= 2 |v| / |W|^3 is checked.
  J3  R'' = (|V|^2 - R'^2)/R + Y.Y''/R >= -|Y''| where R > 0 (Cauchy-Schwarz,
        .md section 3.4).
  J4  rho, R continuous on [0,7]; the set of times where the closed bounds hold
        is closed; the first exit is at 7 because the bounds are strict at the
        exit time (.md section 4).  No gap d enters.  Gives r < 2.04,
        r |u| < 1.008, and the sharp r <= 400/197.
  J5  The elementary rates: s' = q x T (the u x u and q x q terms vanish), and
        b' = T x s + u x (q x T) after the u/r and (q.u) q/r^3 terms cancel
        (.md section 5).  The three triple-product identities are checked here.
  J6  |s'| <= lam r^2 and |b'| <= 2 lam r^2 |u|, integrated over at most 7 time
        units with r <= 400/197 and r|u| < 1008/1000 (.md section 6).  Also the
        reverse-triangle step for e = |b|.
  J7  Time reversal sends w0 to -w0 and keeps rho, r, |u|, R, T, B, |b|, and the
        drift bounds from time 0 (.md section 7).

Every number below is exact rational; no float and no measurement.
"""

from chemlean import *

RHO_LO = exact("985/1000")
C_204 = exact("204/100")
S_1008 = exact("1008/1000")
R_MAX = exact("400/197")
R2_MAX = R_MAX * R_MAX  # (400/197)^2


# ---------------------------------------------------------------- scalar steps


@theorem
def rho_low_bound():
    """|rho - 1| <= 15 lambda and lambda <= 1/1000 give rho >= 985/1000.
    (15 * 1/1000 = 15/1000 and 1 - 15/1000 = 985/1000.)"""
    return 15 * exact("1/1000") == exact("15/1000") and 1 - exact("15/1000") == RHO_LO


@theorem
def rho_is_positive():
    """Symbolic: rho - 1 >= -15 lam, 0 < lam <= 1/1000 give rho > 0 (indeed >= 985/1000)."""
    rho, lam = unknown("rho"), unknown("lam")
    with given(
        rho - 1 >= -15 * lam,
        lam > 0,
        lam <= exact("1/1000"),
        example=[rho == 1, lam == exact("1/2000")],
    ):
        a = show(rho > 0)
        b = show(rho >= RHO_LO)
    return a and b


@theorem
def r_below_2_04():
    """rho >= 985/1000 gives r <= 2/rho <= 2/(985/1000) = 400/197 < 2.04.
    (2 < 2.04 * .985 and 400/197 = 2/.985.)"""
    return R_MAX == 2 / RHO_LO and R_MAX < C_204 and exact("2") < C_204 * RHO_LO


@theorem
def speed_below_1_008():
    """rho r^2 |u|^2 = 1 - (1 - rho r)^2 <= 1 gives r^2 |u|^2 <= 1/rho
    <= 1/(985/1000) < 1.008^2, hence r |u| < 1.008."""
    return exact("1") < S_1008**2 * RHO_LO


@theorem
def the_energy_identity():
    """rho (2r - rho r^2) = 1 - (1 - rho r)^2, an exact identity; with rho > 0 it is <= 1.
    (2r - rho r^2 = r^2 |u|^2 for rho = 2/r - |u|^2, so this is rho r^2 |u|^2 <= 1.)"""
    r, rho = unknown("r"), unknown("rho")
    with given(r > 0, rho > 0, example=[r == 1, rho == 1]):
        return show(rho * (2 * r - rho * r * r) == 1 - (1 - rho * r) ** 2) and show(
            rho * (2 * r - rho * r * r) <= 1
        )


@theorem
def drift_constant_is_14_112():
    """|rho'| <= 2 lambda r|u| < 2 * 1.008 lambda = 2.016 lambda; over at most 7
    time units the drift is at most 7 * 2.016 = 14.112, and 14.112 < 15."""
    return (
        exact("2016/1000") == 2 * S_1008
        and 7 * exact("2016/1000") == exact("14112/1000")
        and exact("14112/1000") < 15
    )


@theorem
def drift_below_fifteen_lambda():
    """Symbolic: lam > 0, 0 <= t <= 7, 0 <= S = r|u| < 1008/1000 and
    |drift| <= 2 lam S t give |drift| <= 15 lam.  Both signs."""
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
        return show(d <= 15 * lam, using=[lam * (15 - 2 * S * t)]) and show(
            d >= -15 * lam, using=[lam * (15 - 2 * S * t)]
        )


@theorem
def tide_is_at_most_lambda_r():
    """|F(x1) - F(x2)| <= 2 P r with P = 1/D^3, T = gamma (F(x1) - F(x2)),
    lambda = 2 gamma P: |T| <= lambda r.  (P > 0, r >= 0, gamma > 0.)"""
    P, D, r, ga, lam, Fn, T = (unknown(n) for n in ("P", "D", "r", "ga", "lam", "Fn", "T"))
    with given(
        P > 0,
        r >= 0,
        ga > 0,
        lam == 2 * ga * P,
        Fn >= 0,
        Fn <= 2 * P * r,
        ga * Fn >= T,
        -ga * Fn <= T,
        example=[P == 1, D == 1, r == 1, ga == 1, lam == 2, Fn == 2, T == 2],
    ):
        return show(lam * r >= T, using=[ga * (2 * P * r - Fn)]) and show(
            -lam * r <= T, using=[ga * (2 * P * r - Fn)]
        )


@theorem
def binding_is_at_most_lambda_r_squared():
    """B = q.T, |q| = r, |T| <= lambda r give |B| <= lambda r^2."""
    B, r, Tn, lam = (unknown(n) for n in ("B", "r", "Tn", "lam"))
    with given(
        r >= 0,
        Tn >= 0,
        lam > 0,
        Tn <= lam * r,
        r * Tn >= B,
        -r * Tn <= B,
        example=[B == 1, r == 1, Tn == 1, lam == 1],
    ):
        return show(lam * r * r >= B, using=[r * (lam * r - Tn)]) and show(
            -lam * r * r <= B, using=[r * (lam * r - Tn)]
        )


@theorem
def outer_acceleration_bound():
    """Y'' = -(1+gamma)(mu1 F1 + mu2 F2), mu1, mu2 > 0, mu1 + mu2 = 1,
    0 <= |F_i| <= P give |Y''| <= (1+gamma) P."""
    al, be, ga, P, A1, A2, Y = (unknown(n) for n in ("al", "be", "ga", "P", "A1", "A2", "Y"))
    with given(
        al > 0,
        be > 0,
        al + be == 1,
        ga > 0,
        P > 0,
        A1 >= 0,
        A1 <= P,
        A2 >= 0,
        A2 <= P,
        (1 + ga) * (al * A1 + be * A2) == Y,
        example=[al == exact("1/2"), be == exact("1/2"), ga == 1, P == 1, A1 == 1, A2 == 1, Y == 2],
    ):
        return show((1 + ga) * P >= Y, using=[(1 + ga) * al * (P - A1), (1 + ga) * be * (P - A2)])


@theorem
def radial_trial_bound_closes():
    """R'' >= -K, R'(0) = w0, 0 <= t <= 7 give R(t) >= R0 + w0 t - K t^2/2.
    If R0 + 7 min(0,w0) - 2.04 c > D + 49 K/2, then R(t) > D + 2.04 c.
    K = (1+gamma)/D^2 >= 0.  Two cases on the sign of w0."""
    R0, w0, t, K, D, c = (unknown(n) for n in ("R0", "w0", "t", "K", "D", "c"))
    with given(
        t >= 0,
        t <= 7,
        K >= 0,
        w0 >= 0,
        R0 - C_204 * c > D + 49 * K / 2,
        example=[R0 == 100, w0 == 0, t == 0, K == 0, D == 1, c == 1],
    ):
        a = show(R0 + w0 * t - K * t * t / 2 > D + C_204 * c)
    with given(
        t >= 0,
        t <= 7,
        K >= 0,
        w0 <= 0,
        R0 + 7 * w0 - C_204 * c > D + 49 * K / 2,
        example=[R0 == 100, w0 == -1, t == 1, K == 0, D == 1, c == 1],
    ):
        b = show(R0 + w0 * t - K * t * t / 2 > D + C_204 * c)
    return a and b


@theorem
def segment_distance_exceeds_D():
    """For z on the pair segment, |z| <= c r < 2.04 c.  If R > D + 2.04 c and c > 0,
    then |Y - z| >= R - |z| > R - 2.04 c > D."""
    R, c, r, D = (unknown(n) for n in ("R", "c", "r", "D"))
    with given(c > 0, r < C_204, R - C_204 * c > D, example=[R == 10, c == 1, r == 1, D == 1]):
        return show(R - c * r > D, using=[c * (C_204 - r)])


# --------------------------------------------------------- element drift steps


@theorem
def seven_r_squared_is_below_29():
    """r <= 400/197 gives 7 r^2 <= 7 (400/197)^2 = 1120000/38809 < 29.
    (The cruder 7 * 2.04^2 = 29.1312 would NOT suffice.)"""
    return exact("1120000/38809") == 7 * R2_MAX and exact("1120000/38809") < 29


@theorem
def seven_twice_r_u_times_r_is_below_29():
    """r <= 400/197 and r|u| < 1008/1000 give 7 * 2 * (r|u|) * r
    < 7 * 2 * (1008/1000) * (400/197) < 29."""
    return 7 * 2 * S_1008 * R_MAX < 29


@theorem
def b_drift_exact_rational():
    """The exact product behind the eccentricity-vector drift:
    7 * 2 * (400/197) * (1008/1000) = 5644800/197000 = 28224/985 = 28.6538... < 29.
    (The drift statement of the .md quotes this exact rational, not only a
    comparison, so it is checked as an equality too.)"""
    exact_b = exact("28224/985")
    return exact_b == 7 * 2 * R_MAX * S_1008 and exact_b < 29


@theorem
def b_rate_below_4_12():
    """|b'| <= 2 lambda r^2 |u| = 2 lambda r (r|u|) < 2 * (400/197) * (1008/1000) lambda
    = 4.0934... lambda < 4.12 lambda (the per-unit-time rate)."""
    return exact("412/100") > 2 * R_MAX * S_1008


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


# ---------------------------------------------- polynomial vector identities


@theorem
def lagrange_identity_squared():
    """|q x u|^2 = |q|^2 |u|^2 - (q.u)^2, an exact polynomial identity in R^3.
    Used for |q x T| <= r |T| and for |s| <= r|u|."""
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


# ------------------------------------------- derivative of the inverse-square field


@theorem
def lagrange_identity_is_a_sum_of_squares():
    """(w.w)(z.z) - (w.z)^2 = |w x z|^2 >= 0, an exact polynomial identity."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(
            rr * zz - s * s
            == (w1 * z2 - w2 * z1) ** 2 + (w1 * z3 - w3 * z1) ** 2 + (w2 * z3 - w3 * z2) ** 2
        )


@theorem
def dg_numerator_square_norm_identity():
    """DG(W)v = v/|W|^3 - 3 (W.v) W/|W|^5 = -v_num/(rr rho^3) with
    v_num = 3 (W.v) W - rr v, rr = W.W.  Exact: |v_num|^2 = 3 rr (W.v)^2 + rr^2 |v|^2."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 3 * rr * s * s + rr * rr * zz)


@theorem
def dg_operator_norm_is_two_over_rho_cubed():
    """DG(W) v = -v_num/(rr rho^3), rr = |W|^2, rho = |W|.  Hence
    ||DG(W) v||^2 = |v_num|^2/(rr^2 rho^6) <= 4 rr^2 |v|^2/(rr^2 rho^6) = (2/rho^3)^2 |v|^2.
    The inequality uses (W.v)^2 <= rr |v|^2 (Lagrange) and rr > 0."""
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
                lagrange_identity_is_a_sum_of_squares,
                dg_numerator_square_norm_identity,
            ],
        )


@theorem
def dg_operator_norm_is_attained():
    """v = W gives v_num = 2 rr W, so |v_num|^2 = 4 rr^3, i.e.
    ||DG(W)W|| = 2 |W| / |W|^3 = 2/|W|^2 (the radial eigenvalue is -2/rho^3
    and |v| = rho).  The constant 2 cannot be lowered."""
    w1, w2, w3 = (unknown(x) for x in ("w1", "w2", "w3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    v1, v2, v3 = 3 * rr * w1 - rr * w1, 3 * rr * w2 - rr * w2, 3 * rr * w3 - rr * w3
    with given(example=[w1 == 1, w2 == 2, w3 == 2]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 4 * rr * rr * rr)


# Prints:
#
#     h4-k7-clock-element-tube: scalar checks pass
#
@main
def main():
    print("h4-k7-clock-element-tube: scalar checks pass")
