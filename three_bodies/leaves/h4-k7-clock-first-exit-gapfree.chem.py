"""Machine-checked steps of h4-k7-clock-first-exit-gapfree (see the markdown beside it).

The lemma is the first-exit bootstrap of note 89 section 2, with the gap hypothesis
"d > 0 on [0,7]" removed: the only hypothesis is that a classical solution exists on
[0,7].  This program checks, with chemlean's own rules:

  * the Newton-to-relative-equation steps, by ``change`` (the prover's derivative
    rule): q'' = -q/r^3 + T, Y'' = -(1+gamma)(mu1 F(x1)+mu2 F(x2)), rho' = -2 u.T,
    and R'' = (|V|^2 - R'^2)/R + Y.Y''/R;
  * the sharp field bound |DG(W) v| <= 2 |v| / |W|^3, as a polynomial identity and
    inequality (Lagrange), with its sharpness;
  * the scalar consequences of the closed conditions: rho >= 985/1000, r < 2.04,
    r |u| < 1.008, |T| <= lam r, |B| <= lam r^2, |Y''| <= (1+gamma)/D^2;
  * the first-exit step itself, by ``lasts`` (the prover's motion rule): with
    |rho'| <= 2.016 lam and R'' >= -K on [0,T], the closed region is invariant and
    the two bounds are strict at the horizon.

Only the segment mean-value bound |F(x1) - F(x2)| <= 2 r / D^3 is NOT machine-checkable
(it is an integral, and chemlean has no integral); it is proved by hand in the .md.
Every number below is exact.  No float and no measurement.  No ``sorry``.
"""

from chemlean import *

RHO_LO = exact("985/1000")  # 1 - 15 lambda with 15 lambda <= 15/1000
C_204 = exact("204/100")  # the radius cap 2.04
S_1008 = exact("1008/1000")  # the speed cap 1.008


# ===========================================================================
# A. Newton's law to the relative equations, machine-checked by `change`.
#    `change(formula, rates)` is the prover's own derivative rule: it returns the
#    rate of `formula` when each unknown changes at the given rate.  Equating two
#    of these checks the differential identity with no hand algebra.
# ===========================================================================


def _vsub(a, b):
    return [a[i] - b[i] for i in range(3)]


def _vnorm(a):
    return sqrt(sum(c * c for c in a))


def _newton_setup():
    """Unknowns for the three bodies and their velocities, and the Newton rates."""
    m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
    M = m1 + m2
    mu1, mu2, ga = m1 / M, m2 / M, m3 / M
    x = [[unknown(f"x{j}{i}") for i in (1, 2, 3)] for j in (1, 2, 3)]
    v = [[unknown(f"v{j}{i}") for i in (1, 2, 3)] for j in (1, 2, 3)]
    return m1, m2, m3, mu1, mu2, ga, x, v


@theorem
def pair_equation_from_newton():
    """Subtracting the two pair equations gives q'' = -q/r^3 + T, T = gamma(F1-F2).

    F(z) = (x3-z)/|x3-z|^3.  The mutual terms cancel: mu2(-q) - mu1(q) = -(mu1+mu2)q.
    """
    m1, m2, m3, mu1, mu2, ga, x, v = _newton_setup()
    x1, x2, x3 = x
    v1, v2, v3 = v
    r = _vnorm(_vsub(x1, x2))
    d31, d32 = _vnorm(_vsub(x3, x1)), _vnorm(_vsub(x3, x2))
    with given(m1 > 0, m2 > 0, m3 > 0, r > 0, d31 > 0, d32 > 0):
        q = _vsub(x1, x2)
        u = _vsub(v1, v2)
        F1 = [c / d31**3 for c in _vsub(x3, x1)]
        F2 = [c / d32**3 for c in _vsub(x3, x2)]
        T = [ga * (F1[i] - F2[i]) for i in range(3)]
        a1 = [mu2 * (-q[i]) / r**3 + ga * F1[i] for i in range(3)]
        a2 = [mu1 * (q[i]) / r**3 + ga * F2[i] for i in range(3)]
        rates = [(x1[i], v1[i]) for i in range(3)]
        rates += [(x2[i], v2[i]) for i in range(3)]
        rates += [(x3[i], v3[i]) for i in range(3)]
        rates += [(v1[i], a1[i]) for i in range(3)]
        rates += [(v2[i], a2[i]) for i in range(3)]
        rates += [(v3[i], -mu1 * F1[i] - mu2 * F2[i]) for i in range(3)]
        return all(show(change(u[i], rates) == -q[i] / r**3 + T[i]) for i in range(3))


@theorem
def centre_equation_from_newton():
    """Y = x3 - (mu1 x1 + mu2 x2), Y'' = -(1+gamma)(mu1 F(x1) + mu2 F(x2))."""
    m1, m2, m3, mu1, mu2, ga, x, v = _newton_setup()
    x1, x2, x3 = x
    v1, v2, v3 = v
    r = _vnorm(_vsub(x1, x2))
    d31, d32 = _vnorm(_vsub(x3, x1)), _vnorm(_vsub(x3, x2))
    with given(m1 > 0, m2 > 0, m3 > 0, r > 0, d31 > 0, d32 > 0):
        q = _vsub(x1, x2)
        F1 = [c / d31**3 for c in _vsub(x3, x1)]
        F2 = [c / d32**3 for c in _vsub(x3, x2)]
        a1 = [mu2 * (-q[i]) / r**3 + ga * F1[i] for i in range(3)]
        a2 = [mu1 * (q[i]) / r**3 + ga * F2[i] for i in range(3)]
        rates = [(x1[i], v1[i]) for i in range(3)]
        rates += [(x2[i], v2[i]) for i in range(3)]
        rates += [(x3[i], v3[i]) for i in range(3)]
        rates += [(v1[i], a1[i]) for i in range(3)]
        rates += [(v2[i], a2[i]) for i in range(3)]
        rates += [(v3[i], -mu1 * F1[i] - mu2 * F2[i]) for i in range(3)]
        V = [v3[i] - (mu1 * v1[i] + mu2 * v2[i]) for i in range(3)]
        rhs = [-(1 + ga) * (mu1 * F1[i] + mu2 * F2[i]) for i in range(3)]
        return all(show(change(V[i], rates) == rhs[i]) for i in range(3))


@theorem
def clock_rate_is_minus_two_u_dot_T():
    """rho = 2/r - |u|^2, r' = q.u/r, u' = -q/r^3 + T  =>  rho' = -2 u.T."""
    q = [unknown(f"q{i}") for i in (1, 2, 3)]
    u = [unknown(f"u{i}") for i in (1, 2, 3)]
    Tv = [unknown(f"T{i}") for i in (1, 2, 3)]
    r = unknown("r")
    s = q[0] * u[0] + q[1] * u[1] + q[2] * u[2]
    with given(r > 0):
        rho = 2 / r - (u[0] * u[0] + u[1] * u[1] + u[2] * u[2])
        rates = [(q[i], u[i]) for i in range(3)]
        rates += [(u[i], Tv[i] - q[i] / r**3) for i in range(3)]
        rates += [(r, s / r)]
        return show(change(rho, rates) == -2 * (u[0] * Tv[0] + u[1] * Tv[1] + u[2] * Tv[2]))


@theorem
def radius_second_rate_is_scalar_projection():
    """R = |Y|, R' = (Y.V)/R, Y'' = A  =>  R'' = (|V|^2 - R'^2)/R + (Y.A)/R.

    The first term is nonnegative by Cauchy-Schwarz, so R'' >= (Y.A)/R >= -|A|.
    """
    Y = [unknown(f"Y{i}") for i in (1, 2, 3)]
    V = [unknown(f"V{i}") for i in (1, 2, 3)]
    A = [unknown(f"A{i}") for i in (1, 2, 3)]
    R = _vnorm(Y)
    with given(R > 0):
        Rdot = (Y[0] * V[0] + Y[1] * V[1] + Y[2] * V[2]) / R
        rates = [(Y[i], V[i]) for i in range(3)]
        rates += [(V[i], A[i]) for i in range(3)]
        rhs = (V[0] * V[0] + V[1] * V[1] + V[2] * V[2] - Rdot * Rdot) / R + (
            Y[0] * A[0] + Y[1] * A[1] + Y[2] * A[2]
        ) / R
        return show(change(Rdot, rates) == rhs)


@theorem
def radial_acceleration_is_at_least_minus_abs_A():
    """(|V|^2 - R'^2)/R >= 0 and (Y.A)/R >= -|A| give R'' >= -|A| (Cauchy-Schwarz)."""
    V2, Rd, YA, R, Am = (unknown(n) for n in ("V2", "Rdot2", "YA", "R", "Am"))
    with given(
        R > 0, V2 - Rd >= 0, YA + R * Am >= 0, example=[V2 == 1, Rd == 0, YA == -1, R == 1, Am == 1]
    ):
        return show((V2 - Rd) / R + YA / R >= -Am)


# ===========================================================================
# B. The field derivative and its sharp operator norm (polynomial identities).
# ===========================================================================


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
    """DG(W)v = -v_num/(rr rho^3) with v_num = 3 (W.v) W - rr v, rr = W.W:
    |v_num|^2 = 3 rr (W.v)^2 + rr^2 |v|^2."""
    w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("w1", "w2", "w3", "z1", "z2", "z3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    zz = z1 * z1 + z2 * z2 + z3 * z3
    s = w1 * z1 + w2 * z2 + w3 * z3
    v1, v2, v3 = 3 * s * w1 - rr * z1, 3 * s * w2 - rr * z2, 3 * s * w3 - rr * z3
    with given(example=[w1 == 1, w2 == 2, w3 == 2, z1 == 1, z2 == 0, z3 == 3]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 3 * rr * s * s + rr * rr * zz)


@theorem
def jacobian_operator_norm_is_two_over_rho_cubed():
    """|DG(W) v|^2 = |v_num|^2/(rr^2 rho^6) <= 4 rr^2 |v|^2/(rr^2 rho^6) = (2/rho^3)^2 |v|^2,
    by (W.v)^2 <= rr |v|^2 (Lagrange) and rr > 0."""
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
    """v = W gives v_num = 2 rr W, so |v_num|^2 = 4 rr^3: the constant 2 is sharp."""
    w1, w2, w3 = (unknown(x) for x in ("w1", "w2", "w3"))
    rr = w1 * w1 + w2 * w2 + w3 * w3
    v1, v2, v3 = 3 * rr * w1 - rr * w1, 3 * rr * w2 - rr * w2, 3 * rr * w3 - rr * w3
    with given(example=[w1 == 1, w2 == 2, w3 == 2]):
        return show(v1 * v1 + v2 * v2 + v3 * v3 == 4 * rr * rr * rr)


# ===========================================================================
# C. Scalar consequences of the two closed conditions (note 89 section 2).
# ===========================================================================


@theorem
def lambda_threshold_is_985_over_1000():
    """15 * 1/1000 = 15/1000, and 1 - 15/1000 = 985/1000, so 15 lambda <= .015."""
    return 15 * exact("1/1000") == exact("15/1000") and 1 - exact("15/1000") == RHO_LO


@theorem
def rho_is_at_least_985_over_1000():
    """|rho - 1| <= 15 lambda, with 0 < lambda <= 1/1000, gives rho >= 985/1000."""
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
    """rho (2r - rho r^2) = 1 - (1 - rho r)^2, and with rho > 0 it is <= 1."""
    r, rho = unknown("r"), unknown("rho")
    with given(r > 0, rho > 0, example=[r == 1, rho == 1]):
        return show(rho * (2 * r - rho * r * r) == 1 - (1 - rho * r) ** 2) and show(
            rho * (2 * r - rho * r * r) <= 1
        )


@theorem
def drift_constant_is_14_112():
    """|rho'| = 2 |u.T| <= 2 lambda r |u| < 2 * 1.008 lambda = 2.016 lambda; over
    at most 7 time units the drift is at most 7 * 2.016 = 14.112, and 14.112 < 15."""
    return (
        exact("2016/1000") == 2 * S_1008
        and exact("14112/1000") == 7 * exact("2016/1000")
        and exact("14112/1000") < 15
    )


@theorem
def drift_below_fifteen_lambda():
    """lam > 0, 0 <= S = r|u| < 1008/1000, 0 <= t <= 7, |drift| <= 2 lam S t give
    |drift| <= 15 lam.  Both signs."""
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
def drift_is_strict_at_the_exit_time():
    """14.112 lambda < 15 lambda strictly when 0 < lambda <= 1/1000.  Both signs."""
    lam, x = unknown("lam"), unknown("x")
    with given(
        lam > 0,
        lam <= exact("1/1000"),
        x >= 0,
        x <= exact("14112/1000") * lam,
        example=[lam == exact("1/2000"), x == 0],
    ):
        return show(x < 15 * lam, using=[(15 - exact("14112/1000")) * lam])


@theorem
def tide_is_at_most_lambda_r():
    """|F(x1) - F(x2)| <= 2 P r with P = 1/D^3, T = gamma (F(x1) - F(x2)),
    lambda = 2 gamma P: |T| <= lambda r."""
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
    0 <= |F_i| <= P give |Y''| <= (1+gamma) P  (a convex combination)."""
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
def pair_offset_from_centre_is_at_most_c_r():
    """x_i = +/- mu_j q so |x_i| = mu_j r <= c r, since c >= mu_j, r >= 0."""
    mu, c, r, x = (unknown(n) for n in ("mu", "c", "r", "x"))
    with given(mu >= 0, c >= mu, r >= 0, x <= mu * r, example=[mu == 1, c == 1, r == 1, x == 1]):
        return show(c * r >= x, using=[r * (c - mu)])


@theorem
def segment_distance_exceeds_D():
    """For z on the pair segment, |z| <= c r < 2.04 c.  If R > D + 2.04 c and c > 0,
    then |Y - z| >= R - |z| > R - 2.04 c > D."""
    R, c, r, D = (unknown(n) for n in ("R", "c", "r", "D"))
    with given(c > 0, r < C_204, R - C_204 * c > D, example=[R == 10, c == 1, r == 1, D == 1]):
        return show(R - c * r > D, using=[c * (C_204 - r)])


@theorem
def forcing_bound_below_39_2():
    """|1-rho| < 15 lambda, r < 2.04, |B| <= lambda r^2 give
    |f| <= |1-rho| r + r |B| < (15 * 2.04 + 2.04^3) lambda < 39.2 lambda."""
    return exact("392/10") > 15 * C_204 + C_204**3


# ===========================================================================
# D. The first-exit step, machine-checked by `lasts`.
#    `lasts(rates, never_falls=[...], throughout=[...])` proves that a region is
#    invariant: if it holds at the start, it holds at every later moment, with
#    the claims in `always` (if any) preserved.  The `throughout` facts are the
#    rate bounds (derived by hand from Newton in the .md, using the segment
#    mean-value bound).  This replaces the hand topology (closed set, sup,
#    continuity) that the previous writing of this lemma used.
# ===========================================================================


@theorem
def first_exit_region_is_invariant():
    """Given, on [0,T] with T <= 7: |rho'| <= 2.016 lam, R' = P, P' = A >= -K, then
    |rho - 1| <= 2.016 lam T and R >= R0 + w0 t - K t^2/2 throughout [0,T].

    The region is {|rho-1| <= 2.016 lam t, R >= R0 + w0 t - K t^2/2, P >= w0 - K t};
    its boundary claims have nonnegative rate, so it cannot be left."""
    rho, nu = unknown("rho"), unknown("rho_rate")
    R, P, A = unknown("R"), unknown("R_rate"), unknown("R_rate2")
    t, T = unknown("t"), unknown("T")
    lam = unknown("lambda", above=0)
    K = unknown("K", above=0)
    R0, w0 = unknown("R0"), unknown("w0")
    C = exact("2016/1000") * lam
    return lasts(
        [(rho, nu), (R, P), (P, A), (t, 1)],
        always=[],
        never_falls=[
            P - w0 + K * t >= 0,
            R - R0 - w0 * t + K * t * t / 2 >= 0,
            C * t - (rho - 1) >= 0,
            C * t + (rho - 1) >= 0,
        ],
        throughout=[nu <= C, nu >= -C, A >= -K, t >= 0, t <= T],
        so=[C * T - (rho - 1) >= 0, C * T + (rho - 1) >= 0],
    )


@theorem
def radial_conclusion_from_condition_one():
    """Condition (1): R0 + 7 min(0,w0) - 2.04 c > D + 49 K/2, with K = (1+gamma)/D^2,
    gives R(t) >= R0 + w0 t - K t^2/2 > D + 2.04 c for every t <= 7 (both signs of w0)."""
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


# Prints:
#
#     h4-k7-clock-first-exit-gapfree: scalar first-exit checks pass
#
@main
def main():
    print("h4-k7-clock-first-exit-gapfree: scalar first-exit checks pass")
