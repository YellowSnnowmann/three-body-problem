"""Scalar steps of h4-k7-clock-direct-first-exit (see the markdown beside it).

The lemma is the first-exit bootstrap of note 89 section 2, restated so that
no positive gap d is assumed: the only hypothesis is a classical solution on
[0,7].  This program checks only the scalar steps and one polynomial identity.
It assumes no calculus and states no sorry.  The analytic steps J1 to J5 are
proved by hand in the .md, because chemlean has no derivative of a function and
no integral:

  J1  Newton in the units G(m1+m2) = 1:
        q'' = -q/r^3 + T,  T = gamma (F(x1) - F(x2)),  F(z) = (Y-z)/|Y-z|^3,
        Y'' = -(1+gamma) (mu1 F(x1) + mu2 F(x2)),  |x_i| <= c r,
        rho = 2/r - |u|^2,  rho' = -2 u.T.            (hand, .md section 2)
  J2  DG(W) = I/|W|^3 - 3 W W^T/|W|^5 and ||DG(W)|| = 2/|W|^3; the mean value
        inequality along the pair segment (FTC, .md sections 3.1 to 3.3).  The
        polynomial identity behind ||DG(W) v|| <= 2 |v| / |W|^3 is checked below.
  J3  R'' = (|V|^2 - R'^2)/R + Y.Y''/R >= -|Y''| where R > 0 (Cauchy-Schwarz,
        .md section 3.4).
  J4  rho, R continuous on [0,7]; the set of times where the closed bounds hold
        is closed; the first exit is at 7 because the bounds are strict at the
        exit time (.md section 5).  No gap d enters.
  J5  Time reversal sends w0 to -w0 and keeps rho, r, |u|, R, T, B, |Y''|
        (.md section 8).

Every number below is exact rational; no float and no measurement.
"""

from chemlean import *

RHO_LO = exact("985/1000")
C_204 = exact("204/100")
S_1008 = exact("1008/1000")


# ---------------------------------------------------------------- scalar steps


@theorem
def rho_low_bound():
    """|rho - 1| <= 15 lambda and lambda <= 1/1000 give rho >= 985/1000.
    (Here 15 * 1/1000 = 15/1000 and 1 - 15/1000 = 985/1000.)"""
    return 15 * exact("1/1000") == exact("15/1000") and 1 - exact("15/1000") == RHO_LO


@theorem
def rho_is_at_least_985_over_1000():
    """Symbolic form: rho - 1 >= -15 lambda, 0 < lambda <= 1/1000 give rho >= 985/1000."""
    rho, lam = unknown("rho"), unknown("lam")
    with given(
        rho - 1 >= -15 * lam,
        lam > 0,
        lam <= exact("1/1000"),
        example=[rho == 1, lam == exact("1/2000")],
    ):
        return show(rho >= RHO_LO)


@theorem
def r_below_2_04():
    """rho >= 985/1000 gives r <= 2/rho <= 2/(985/1000) < 2.04.  (2 < 2.04 * .985.)"""
    return exact("2") < C_204 * RHO_LO


@theorem
def speed_below_1_008():
    """rho >= 985/1000 and rho r^2 |u|^2 = 1 - (1 - rho r)^2 <= 1 give
    r^2 |u|^2 <= 1/rho <= 1/(985/1000) < 1.008^2, hence r |u| < 1.008."""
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
    """|rho'| <= 2 lambda |u| |T| / lambda = 2 lambda r |u| < 2 * 1.008 lambda = 2.016 lambda;
    over at most 7 time units the drift is at most 7 * 2.016 = 14.112, and 14.112 < 15."""
    return (
        exact("2016/1000") == 2 * S_1008
        and 7 * exact("2016/1000") == exact("14112/1000")
        and exact("14112/1000") < 15
    )


@theorem
def drift_below_fifteen_lambda():
    """Symbolic form: lam > 0, 0 <= t <= 7, 0 <= S = r|u| < 1008/1000 and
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
def jacobian_numerator_square_norm_identity():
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
def jacobian_operator_norm_is_two_over_rho_cubed():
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
                jacobian_numerator_square_norm_identity,
            ],
        )


@theorem
def jacobian_operator_norm_is_attained():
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
#     h4-k7-clock-direct-first-exit: scalar first-exit checks pass
#
@main
def main():
    print("h4-k7-clock-direct-first-exit: scalar first-exit checks pass")
