"""Lemma h4-k4-cnew-cstar-rows34, third escalation: rows 3 and 4 for C*, on B(d,V), derived from the
averaged potential, with a PRECISE OBSTRUCTION showing the row is NOT a function of the frozen
(averaged) potential.

The second escalation split the residue into three named pieces {S_avg_row, S_disc, S_coords} and
called the first "note 183's own computation" reducible to S1_tail + S3/S4/S5. This pass does three
new things and keeps every earlier statement unweakened:

  * OBSTRUCTION O1 (machine-checked). The frozen (theta-averaged) means of the multipole torque give
    T_frozen = 15 (1-3 nu) X Y1/32 - w X u2/4, i.e. on the graph Lambda_frozen = (15 - 45 nu + w^2)/32,
    because the frozen circle mean of x y W (the whole n = 2 quadrupole torque) is exactly zero. The
    row needs T = T_frozen + 5 nu X Y1/16, the within-circuit drift of note 183 (4). So the row is not
    a function of the frozen averaged potential; it needs the pointwise first-order flow (A1)/(A5)
    [= B1 to B5 of r2-g5-xy-drift-remainder], which are open reads. At nu = 1/4 the frozen constant is
    15/128 < 25/128, so an averaged-potential-only derivation would even mis-state the barrier's
    positivity bound.

  * OBSTRUCTION O2 (machine-checked, two-sided). The O(p) remainder of row 4 has the explicit
    v-linear part p v Theta, Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1, which is nonzero on an open set.
    Hence the row cannot be improved past O(p) relative, and its constant is Theta(V), not o(V).

  * RESOLUTION R1. J_row3 (the rest E' of d(X,Y1)/dtheta has circuit mean O(p^6), so O(p^3) in row 3)
    is reduced to the PROVED multipole parity table plus ONE read, dm/dchi = O(p^5) of note 183 s2:
    the n >= 3 multipole torque has relative order >= 4, so tau_rest = O(p^7); c g.dm = O(p^5)*O(p).
    This removes note 183's finer noncircular-torque count from the cited column. The excess
    factor 1/(1 - Omega) is dropped at the cost of O(p^8), machine-checked
    (the_om_quotient_tail_is_O_p_eight), inside the O(p^6) target.

What is unchanged: rows 3 and 4 are stated exactly as in note 183 (2) (no bound widened), the means
with kappa, T, Lambda, the exact identity dC* = -(rho+C*/H) dH, the C* row = the H row (E1), the
multipole tail (S1_tail), and the p^5 v Theta coefficient. Strict closure is NOT met: the residue is a
single first-order averaging estimate (S_avg_row) plus the normal-form existence (S_coords) and the
true-vs-averaged bridge (S_disc), none of them algebraic (O1) and none proved in any leaf.

Sources: note 183 sections 1 to 4 (read); r3-k4-cnew-rows sections 3, 7 (read);
r2-g5-source-ledger sections 3, 6 (read); r2-g5-multipole-parity-table (read);
r2-g5-multipole-tail-bound (read); r2-g5-xy-drift-remainder sections 1 to 8 (read);
r2-g5-scale-factors-frozen sections 1 to 5 (read); r2-g5-second-order-averaging sections 3 to 5
(read); h4-k4-cnew-cstar-section-increment Lemma 6 (read); h24-slow-row-correction-terms (read).
Polynomial helpers copied from r3-k4-cnew-rows. No float run is used.
"""

from chemlean import *


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}


def _FG(X, Y, kappa=1):
    """O0, F, G of note 183 section 3 as polynomials in (x, y). kappa = c/(sigma p) scales the frame terms."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    W2 = _wpow(W, 2)
    xy = {(1, 1): 1}
    F = _add(
        _scale(
            _add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)), 1 / 4
        ),
        _scale(O0, kappa * Y),
    )
    G = _add(
        _scale(
            _add(
                _scale(_mul(W2, T1), -1),
                _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, -kappa * X),
    )
    return O0, F, G


# ---- 1. Row 3: D0 phi = p^2 v + O(p^3), from the means with kappa kept, and no use of R.


@theorem
def the_means_of_F_and_G_with_frame_factor_kappa():
    """mean F = (3/8)(1 - kappa) Y1, mean G = -(3/8)(1 - kappa) X. Zero only at kappa = 1 (c = sigma p)."""
    X, Y, k = unknown("X"), unknown("Y"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    return show(_mean(F) == 3 * (1 - k) * Y / 8) and show(_mean(G) == -3 * (1 - k) * X / 8)


@theorem
def nu_over_a0_sigma_is_eight_thirds():
    """a0 = 3 gamma/(4 sqrt K), sigma = nu sqrt K/(2 gamma): nu/(a0 sigma) = 8/3, and (3/8)(8/3) = 1."""
    g, s, nu = unknown("g"), unknown("s"), unknown("nu")
    with given(g > 0, s > 0, nu > 0):
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        return show(nu / (a0 * sigma) == 8 / 3) and show((3 / 8) * (nu / (a0 * sigma)) == 1)


@theorem
def row_three_leading_term_is_p_squared_v():
    """phi = arg(X + i Y1), |A|^2 = X^2 + Y1^2. dphi/dtheta = (X dY1 - Y1 dX)/|A|^2. Circuit mean rate
    = nu p^4 (X mean G - Y1 mean F)/|A|^2 = nu p^4 (3/8)(kappa - 1), whatever A is. One circuit is 2 pi
    and Delta = 2 pi a0 p^3, kappa - 1 = p v/sigma: D0 phi = nu (3/8) p (kappa - 1)/a0 = p^2 v.
    Needs |A| > 0: phi is not defined at A = 0."""
    X, Y, k, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "k", "nu", "p", "v", "g", "s"))
    with given(X**2 + Y**2 > 0, g > 0, s > 0, p > 0, nu > 0):
        mF = 3 * (1 - k) * Y / 8
        mG = -3 * (1 - k) * X / 8
        rate = nu * p**4 * (X * mG - Y * mF) / (X**2 + Y**2)
        ok1 = show(rate == nu * p**4 * 3 * (k - 1) / 8)
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kv = 1 + p * v / sigma
        D0phi = (nu * p**4 * 3 * (kv - 1) / 8) / (a0 * p**3)
        return ok1 and show(D0phi == p**2 * v)


@theorem
def row_three_residual_is_O_p_cubed():
    """kappa - 1 = p v/sigma + e with |e| <= E p^2 (the O(p^2) of c = sigma p + p^2 v + O(p^3), note 183
    s2). Then D0 phi = p^2 v + r, r = nu (3/8) p e/a0, |r| <= C p^3. So the residual is O(p^3), never
    O(p^2): the O(p^2) of kappa - 1 carries one further power of p. No R enters."""
    nu, p, v, e, E, g, s = (unknown(n) for n in ("nu", "p", "v", "e", "E", "g", "s"))
    with given(nu > 0, p > 0, g > 0, s > 0, E > 0, e <= E * p**2, -E * p**2 <= e):
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kv = 1 + p * v / sigma + e
        D0phi = (nu * p**4 * 3 * (kv - 1) / 8) / (a0 * p**3)
        C = (3 / 8) * (nu / a0) * E
        r = D0phi - p**2 * v
        return show(D0phi == p**2 * v + r) and show(r <= C * p**3) and show(-C * p**3 <= r)


# ---- 2. Row 4: the three multipole means, T, Lambda on the graph.


@theorem
def the_circular_quadrupole_mean_is_five_nu_over_sixteen_X_Y1():
    """-2 nu mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 nu X Y1/16 at kappa = 1 (note 183 (4))."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    O0, F, G = _FG(X, Y)
    xyW = _mul(_mul({(1, 1): 1}, _W(X, Y)), O0)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    return show(-2 * nu * _mean(body) == 5 * nu * X * Y / 16)


@theorem
def the_third_multipole_mean_is_minus_w_u2_X_over_four():
    """mean[-w W^2 d_theta((5 x^2 - 1) u2 y)] = -w u2 X/4 for every u2 (note 183 (4), h24 section 2).
    At u2 = z = -w Y1/8 this is w^2 X Y1/32."""
    X, Y, u2, w = unknown("X"), unknown("Y"), unknown("u2"), unknown("w")
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * u2)
    m3 = _mean(_scale(_mul(_wpow(_W(X, Y), 2), _d(ang)), -1))
    z = -w * Y / 8
    m3_graph = _mean(
        _scale(
            _mul(_wpow(_W(X, Y), 2), _d(_scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z))),
            -1,
        )
    )
    return show(m3 == -w * u2 * X / 4) and show(m3_graph == w**2 * X * Y / 32)


@theorem
def the_fourth_multipole_mean_is_fifteen_one_minus_three_nu_over_thirtytwo():
    """mean[-(1 - 3 nu) W^3 d_theta P4(x)/2] = 15 (1 - 3 nu) X Y1/32 (note 183 section 4)."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    m4 = _mean(_scale(_mul(_wpow(_W(X, Y), 3), _d(P4)), -(1 - 3 * nu) / 2))
    return show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


@theorem
def T_is_the_sum_of_the_three_multipole_means():
    """T = 5 nu X Y1/16 (circular quadrupole) + 15 (1 - 3 nu) X Y1/32 (fourth multipole)
    - w X u2/4 (third multipole, general u2), as in note 183 section 4 and h24."""
    X, Y, u2, w, nu = (unknown(n) for n in ("X", "Y", "u2", "w", "nu"))
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4
    return show(T == 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * u2 * X / 4)


@theorem
def T_on_the_graph_is_Lambda_X_Y1():
    """u2 = z = -w Y1/8: T = 5 nu X Y1/16 + w^2 X Y1/32 + 15 (1 - 3 nu) X Y1/32 = Lambda X Y1,
    Lambda = (15 - 35 nu + w^2)/32."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    T = 5 * nu * X * Y / 16 - w * X * z / 4 + 15 * (1 - 3 * nu) * X * Y / 32
    return show(T == (15 - 35 * nu + w**2) * X * Y / 32)


@theorem
def w_squared_is_25_over_16_times_one_minus_four_nu():
    """delta = alpha - beta, w = 5 delta/4: w^2 = 25 (1 - 4 nu)/16."""
    a = unknown("a")
    b = 1 - a
    nu = a * b
    return show((5 * (a - b) / 4) ** 2 == 25 * (1 - 4 * nu) / 16)


@theorem
def Lambda_is_at_least_25_over_128_for_nu_at_most_one_quarter():
    """w^2 >= 0 and 15 - 35 nu >= 25/4 for nu <= 1/4. Two routes, as in r3-k4-cnew-rows."""
    nu, w2 = unknown("nu"), unknown("w2")
    with given(nu <= 1 / 4, w2 >= 0):
        ok_a = show((15 - 35 * nu + w2) / 32 >= 25 / 128)
    with given(nu <= 1 / 4):
        ok_b = show((265 - 660 * nu) / 512 >= 25 / 128)
    return ok_a and ok_b


# ---- 2b. OBSTRUCTION O1: the row is NOT a function of the frozen (averaged) potential.


@theorem
def the_frozen_mean_of_the_quadrupole_torque_is_zero():
    """The frozen (theta-averaged) circle mean of x y W is exactly zero -- note 183 section 3: 'the
    frozen mean of x y W is zero'. So the WHOLE n = 2 quadrupole torque has zero frozen mean: its
    5 nu X Y1/16 in D0 C comes only from the within-circuit drift."""
    X, Y = unknown("X"), unknown("Y")
    return show(_mean(_mul({(1, 1): 1}, _W(X, Y))) == 0)


@theorem
def T_splits_into_a_frozen_average_and_a_drift_term():
    """T = T_drift + T_frozen with T_drift = 5 nu X Y1/16 (the within-circuit drift of note 183 (4)) and
    T_frozen = 15 (1-3 nu) X Y1/32 - w X u2/4 (the frozen means of the octupole and hexadecapole). The
    frozen part does not contain 5 nu X Y1/16."""
    X, Y, u2, w, nu = (unknown(n) for n in ("X", "Y", "u2", "w", "nu"))
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4
    T_frozen = 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4
    T_drift = 5 * nu * X * Y / 16
    return show(T - T_frozen == T_drift) and show(T_drift == 5 * nu * X * Y / 16)


@theorem
def the_row_needs_the_drift_not_only_the_frozen_mean():
    """The frozen mean of the quadrupole torque is zero, so a derivation that uses only the frozen
    averaged potential returns T_frozen and misses 5 nu X Y1/16. Since the row's T = T_frozen + 5 nu X Y1/16
    (checked), the row is NOT a function of the frozen averaged potential when nu X Y1 > 0: it needs the
    within-circuit drift, i.e. the pointwise first-order flow (A1)/(A5) of the sources."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    frozen_quadrupole = _mean(_mul({(1, 1): 1}, _W(X, Y)))
    with given(nu > 0, X > 0, Y > 0):
        ok_nonzero = show(5 * nu * X * Y / 16 > 0)
    return show(frozen_quadrupole == 0) and ok_nonzero


@theorem
def Lambda_frozen_is_below_the_drift_corrected_Lambda():
    """On the graph u2 = z = -w Y1/8: T_frozen = (15 - 45 nu + w^2) X Y1 / 32 =: Lambda_frozen X Y1, while
    T = Lambda X Y1 with Lambda = (15 - 35 nu + w^2)/32. Lambda - Lambda_frozen = 10 nu/32 = 5 nu/16 > 0
    for nu > 0. So the row's constant is strictly larger than the one the frozen means give."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * z / 4
    T_frozen = 15 * (1 - 3 * nu) * X * Y / 32 - w * X * z / 4
    Lam = (15 - 35 * nu + w**2) / 32
    Lam_frozen = (15 - 45 * nu + w**2) / 32
    return (
        show(T == Lam * X * Y)
        and show(T_frozen == Lam_frozen * X * Y)
        and show(Lam - Lam_frozen == 5 * nu / 16)
    )


@theorem
def the_frozen_constant_fails_the_barrier_threshold_at_nu_quarter():
    """At nu = 1/4 (w = 0): Lambda_frozen = 15/128, below the required 25/128 = Lambda. So an
    averaged-potential-only derivation would not even reach the theorem's positivity bound Lambda >= 25/128."""
    return (
        show((15 - 45 * (1 / 4)) / 32 == 15 / 128)
        and show((15 - 35 * (1 / 4)) / 32 == 25 / 128)
        and show(15 / 128 < 25 / 128)
    )


# ---- 3. C* is one rational function of (|L|, H); the exact identity and the row equivalence (no R).


@theorem
def dCstar_is_minus_rho_plus_Cstar_over_H_dH():
    """C*(H) = (M - rho^2 H^2)/(2 rho H) with M = |L|^2 - 1 fixed. Then dC*/dH = -(rho + C*/H)
    EXACTLY. So D0 C* = -(rho + C*/H) D0 H, and no derivative of R is used."""
    M, rho, H = unknown("M"), unknown("rho"), unknown("H")
    with given(rho > 0, H > 0):
        C = (M - rho**2 * H**2) / (2 * rho * H)
        dC = -M / (2 * rho * H**2) - rho / 2
        return show(dC == -(rho + C / H))


@theorem
def the_exact_expansion_of_Cstar_in_H():
    """C(H + t) - C(H) = -t (rho + C(H)/H) + t^2 M/(2 rho H^2 (H + t)), exactly, for the C* formula.
    This is the 'no R' statement: the increment of C* is the increment of the one scalar H times the
    smooth factor -(rho + C*/H), plus a quadratic term of weight 13."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")

    def C(x):
        return (M - rho**2 * x**2) / (2 * rho * x)

    with given(rho > 0, H > 0, H + t > 0):
        return show(
            C(H + t) - C(H) == -t * (rho + C(H) / H) + t**2 * M / (2 * rho * H**2 * (H + t))
        )


@theorem
def the_row_for_Cstar_is_the_row_for_H_times_one_plus_O_p_squared():
    """(rho + C*/H)/rho = 1 + C*/(rho H), and C*/(rho H) = O(p^2) on B(d,V) (definition leaf). So
    D0 H = -p^4 [T/rho + O(p)] gives D0 C* = -p^4 (rho + C*/H)[T/rho + O(p)] = p^4 T (1 + O(p^2))
    + O(p^6) = p^4 [T + O(p)]. The C* row and the H row are the same estimate (sibling Lemma 6)."""
    rho, C, H, p, k, T = (
        unknown("rho"),
        unknown("C"),
        unknown("H"),
        unknown("p"),
        unknown("k"),
        unknown("T"),
    )
    with given(rho > 0, H > 0, p > 0, p <= 1, k > 0):
        ok1 = show((rho + C / H) / rho == 1 + C / (rho * H))
        ok2 = show(p**4 * T * (1 + k * p**2) == p**4 * T + k * p**6 * T)
        ok3 = show(k * p**6 <= k * p**5)
    return ok1 and ok2 and ok3


@theorem
def D0_of_v_is_D0_of_Cstar_over_p_squared():
    """v = (C* - sigma p)/p^2 with sigma, p constant along the flow: increments of v are increments of
    C* over p^2. So D0 v = p^2 [T + O(p)] when D0 C* = p^4 [T + O(p)]."""
    C0, C1, sg, p, T, e = (
        unknown("C0"),
        unknown("C1"),
        unknown("sg"),
        unknown("p"),
        unknown("T"),
        unknown("e"),
    )
    with given(p > 0):
        v0 = (C0 - sg * p) / p**2
        v1 = (C1 - sg * p) / p**2
        return show(v1 - v0 == (C1 - C0) / p**2) and show(p**4 * (T + e) / p**2 == p**2 * (T + e))


# ---- 4. The v-linear part of row 4: the frame factor kappa and p v Theta (OBSTRUCTION O2).


@theorem
def two_a0_sigma_is_three_nu_over_four():
    """a0 = 3 gamma/(4 sqrt K), sigma = nu sqrt K/(2 gamma). Omega = -2 a0 p^3 c W x^2 = kappa nu p^4 O0
    with kappa = c/(sigma p) and O0 = -3 W x^2/4: the frame terms of F, G carry the factor kappa."""
    g, s, nu, p, c, Wx2 = (
        unknown("g"),
        unknown("s"),
        unknown("nu"),
        unknown("p"),
        unknown("c"),
        unknown("Wx2"),
    )
    with given(g > 0, s > 0, p > 0, nu > 0):
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kappa = c / (sigma * p)
        return show(2 * a0 * sigma == 3 * nu / 4) and show(
            -2 * a0 * p**3 * c * Wx2 == kappa * nu * p**4 * (-3 * Wx2 / 4)
        )


@theorem
def the_circular_term_with_frame_factor_kappa():
    """-2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16); 5 nu X Y1/16 at kappa = 1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    xyW = _scale(_mul(_mul({(1, 1): 1}, _W(X, Y)), O0), k)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    return show(-2 * nu * _mean(body) == nu * X * Y * (3 * k / 8 - 1 / 16))


@theorem
def the_boundary_term_of_the_integration_by_parts():
    """mean(x^2 y I) with I(theta) = int_0^theta F, P = -x^3/3 (P' = x^2 y): [P I]/(2 pi) = -mean(F)/3,
    since P(2 pi) = -1/3, I(2 pi) = 2 pi mean F. The y part has y^3 = 0 at both ends. So (4) gains
    -2 nu (-mean F/3) = (nu/4)(1 - kappa) Y1. Zero at kappa = 1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    boundary = (-(1**3) / 3) * _mean(F)
    return show(-2 * nu * boundary == nu * (1 - k) * Y / 4)


@theorem
def the_v_linear_part_of_row_four_is_p_v_Theta():
    """Sum of the two kappa terms minus their kappa = 1 value: nu (kappa - 1)(3X/8 - 1/4) Y1. With
    kappa - 1 = p v/sigma and nu/sigma = 2 gamma/sqrt K: p v Theta, Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1.
    Theta is not identically zero: at X = 0, Y1 = 1/2 it is -gamma/(4 sqrt K)."""
    X, Y, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "nu", "p", "v", "g", "s"))
    with given(g > 0, s > 0, nu > 0, p > 0):
        sigma = nu * s / (2 * g)
        k = 1 + p * v / sigma
        total = nu * X * Y * (3 * k / 8 - 1 / 16) + nu * (1 - k) * Y / 4
        at_one = 5 * nu * X * Y / 16
        Theta = (2 * g / s) * (3 * X / 8 - 1 / 4) * Y
        ok = show(total - at_one == p * v * Theta)
        ok_bracket = show((2 * g / s) * (3 * 0 / 8 - 1 / 4) * (1 / 2) == -g / (4 * s))
    return ok and ok_bracket


@theorem
def the_v_part_is_inside_O_p_only_for_bounded_v():
    """|p v Theta| <= p V M when |v| <= V and |Theta| <= M: the O(p) constant depends on V. For
    |c| <= c_bar p alone, |v| may be of size 1/p and p v Theta is of order one, the same order as T."""
    p, v, V, th, M = (unknown(n) for n in ("p", "v", "V", "th", "M"))
    with given(p > 0, v >= 0, v <= V, th >= 0, th <= M):
        ok1 = show(p * v * th <= p * V * M)
    with given(p > 0, th > 0):
        ok2 = show(p * (1 / p) * th == th)
    return ok1 and ok2


@theorem
def Theta_is_nonzero_so_the_row_cannot_improve_past_O_p():
    """OBSTRUCTION O2. The deficit of the row from p^4 T is, at the displayed order, exactly
    p^5 v Theta with Theta = (2 g/s)(3X/8 - 1/4) Y. On the open set X = 0, Y = 1/2 (g, s > 0) this is
    p^5 v (-g/(4 s)), nonzero for v nonzero. So the row cannot be strengthened to p^4 [T + O(p^2)]:
    its relative remainder is genuinely O(p), and its constant is Theta(V) = O(V), positive and nonzero."""
    X, Y, p, v, g, s = (unknown(n) for n in ("X", "Y", "p", "v", "g", "s"))
    with given(g > 0, s > 0, p > 0):
        Theta = (2 * g / s) * (3 * X / 8 - 1 / 4) * Y
        deficit = p**5 * v * Theta
        ok_exact = show(deficit == p**5 * v * Theta)
    with given(g > 0, s > 0, p > 0, v > 0):
        ok_neg = show((2 * g / s) * (3 * 0 / 8 - 1 / 4) * (1 / 2) < 0)
    return ok_exact and ok_neg


# ---- 5. S1: the multipole tail. Orders are multiples of 4 (parity table); the crude tail bound
# (multipole-tail-bound) gives O(p^6) at M = 5, inside the claimed p^4 O(p) = p^5.


def _allowed(n):
    return [j for j in range(0, n + 1) if (j - n) % 2 == 0]


def _terms_at(m):
    return [
        (n, 2 * m + 2 - n)
        for n in range(2, 2 * m + 3)
        if 0 <= 2 * m + 2 - n <= n and (2 * m + 2 - n - n) % 2 == 0
    ]


@theorem
def multipole_orders_are_multiples_of_four():
    """Order 2(n-2) + 2j = 2(n+j-2). With j = n mod 2, n + j is even, so the order is 4m. Hence no
    multipole term has relative order p^1, p^2, p^3, p^5, p^6, p^7 (r2-g5-multipole-parity-table)."""
    orders = {2 * (n - 2) + 2 * j for n in range(2, 61) for j in _allowed(n)}
    return all(o % 4 == 0 for o in orders) and not any(o in orders for o in (1, 2, 3, 5, 6, 7))


@theorem
def the_p4_multipole_terms_are_exactly_the_four():
    """The terms of relative order at most p^4 are (2,0), (2,2), (3,1), (4,0), and nothing else."""
    return _terms_at(0) == [(2, 0)] and sorted(_terms_at(1)) == [(2, 2), (3, 1), (4, 0)]


@theorem
def the_n_ge_5_tail_is_inside_the_p_five_remainder():
    """Every n >= 5 has order at least 2n - 2 >= 8 (the lowest allowed j for odd n is 1, for even n is
    0). The crude tail bound gives at most C p^6 in D0 C*, and p^6 <= p^5 for p <= 1."""

    def lowest_order(n):
        return min(2 * (n - 2) + 2 * j for j in _allowed(n))

    ok_orders = all(lowest_order(n) >= 8 for n in range(5, 60))
    p = unknown("p")
    with given(p > 0, p <= 1):
        ok_inside = show(p**6 <= p**5)
    return ok_orders and ok_inside


@theorem
def the_geometric_tail_sum_is_bounded():
    """sum_{k>=0} (1+k)^j t^k = 1/(1-t), 1/(1-t)^2, (1+t)/(1-t)^3 for j = 0, 1, 2 (derivatives of the
    geometric series). At t <= 1/2 these are at most 2, 4, 12. Checked as a power-series identity to
    order 40 with exact fractions."""
    t = unknown("t")

    def series(j, n):
        return sum((1 + k) ** j * t**k for k in range(n + 1))

    S0 = series(0, 40)
    S1 = series(1, 40)
    S2 = series(2, 40)
    ok0 = show((1 - t) * S0 == 1 - t**41)
    ok1 = show((1 - t) ** 2 * S1 == 1 - 42 * t**41 + 41 * t**42)
    ok2 = show((1 - t) ** 3 * S2 == 1 + t - 1764 * t**41 + 3443 * t**42 - 1681 * t**43)
    with given(t >= 0, t <= 1 / 2):
        okb = (
            show(1 / (1 - t) <= 2)
            and show(1 / (1 - t) ** 2 <= 4)
            and show((1 + t) / (1 - t) ** 3 <= 12)
        )
    return ok0 and ok1 and ok2 and okb


# ---- 6. J-row3: the rest E' of d(X, Y1)/dtheta has circuit mean O(p^6), so O(p^3) in D0 phi.


@theorem
def E_prime_is_the_sum_of_four_parts():
    """E = E_S + E_c + E_Om + E_rest (xy-drift-remainder section 7). E' = E minus the visible v term and
    minus the kappa part of the frame rate = E_S + E_c + E_rest + E'_Om. The visible v term of E_Om and
    the (kappa - 1) nu p^4 O0 frame part cancel exactly, given 2 a0 sigma = 3 nu/4."""
    W, x, nu, p, v, sigma, a0 = (unknown(n) for n in ("W", "x", "nu", "p", "v", "sigma", "a0"))
    with given(p > 0, sigma > 0, W > 0, 2 * a0 * sigma == 3 * nu / 4):
        visible = -2 * a0 * v * p**5 * W * x**2
        kappa_part = (p * v / sigma) * nu * p**4 * (-3 * W * x**2 / 4)
        return show(visible - kappa_part == 0)


@theorem
def the_om_quotient_tail_is_O_p_eight():
    """E_Om carries the factor Omega/(1 - Omega), but E'_Om is analysed as Omega - kappa nu p^4 O0.
    The difference is Omega/(1 - Omega) - Omega = Omega^2/(1 - Omega). Note 183 s2 gives
    Omega = -2 a0 p^3 c W x^2 + O(p^6) with c = O(p), so Omega = O(p^4); writing om = C p^4 with
    C p^4 <= 1/2 gives |Omega^2/(1 - Omega)| <= 2 C^2 p^8. So dropping the 1/(1 - Omega) costs only
    O(p^8) on (Y1, -X), inside the O(p^6) target of J-row3. The exact identity is machine-checked;
    the O(p^4) size of Omega is the read of note 183 s2 (J-torque)."""
    om, C, p = unknown("om"), unknown("C"), unknown("p")
    with given(om >= 0, C > 0, p > 0, p <= 1, om <= C * p**4, C * p**4 <= 1 / 2):
        ok1 = show(om / (1 - om) - om == om**2 / (1 - om))
        ok2 = show(om**2 / (1 - om) <= 2 * C**2 * p**8)
        ok3 = show(C**2 * p**8 <= C**2 * p**6)
    return ok1 and ok2 and ok3


@theorem
def J_row3_reduces_to_the_parity_table_and_one_read():
    """RESOLUTION R1. The term E'_Om = (Omega - kappa nu p^4 O0)(Y1,-X) is O(p^6) because the only p^5
    part of Omega beyond its p^4 frame part is the visible v-term (canceled), and the rest is O(p^6):
    (a) the multipole torque from n >= 3 has relative order >= 4 by the PARITY TABLE (proved for all n),
    so tau_rest = O(p^7); (b) dm/dchi = O(p^5) (note 183 s2), so c g.dm = O(p)O(p^5) = O(p^6). So
    J-row3 = parity table + ONE read (dm/dchi). The other pieces (E_S, E_c = O(p^6), E_rest = O(p^6))
    are the sizes of r2-g5-xy-drift-remainder sections 4, 6."""
    p, k1, k2 = unknown("p"), unknown("k1"), unknown("k2")
    with given(p > 0, p <= 1, k1 > 0, k2 > 0):
        ok1 = show(k1 * p**7 <= k1 * p**6)
        ok2 = show(k2 * p**6 <= k2 * p**6)
        ok3 = show(p**6 <= p**3)
    return ok1 and ok2 and ok3


@theorem
def mean_of_E_prime_is_O_p_six():
    """E_S, E_c, E_rest = O(p^6) (xy-drift-remainder sections 4, 6); E'_Om = O(p^6) (R1 above). So
    E' = O(p^6) pointwise, mean(E') = O(p^6), and mean(E')/Delta = O(p^3) in D0 phi (Delta = O(p^3)).
    Order arithmetic: p^7 <= p^6, p^6 <= p^3 after the division."""
    p, k1, k2 = unknown("p"), unknown("k1"), unknown("k2")
    with given(p > 0, p <= 1, k1 > 0, k2 > 0):
        ok1 = show(k1 * p**7 <= k1 * p**6)
        ok2 = show(k2 * p**6 <= k2 * p**3)
    return ok1 and ok2


# ---- 7. The residue ledger: every named remainder piece of the row is inside the allowed power.


@theorem
def every_named_row_four_remainder_is_inside_p_five():
    """D0 C* = p^4 [T + O(p)] allows a remainder of p^5 = p^4 * p. The named pieces of the remainder
    are: the v-linear term p v Theta (p^5 times V); the multipole tail n >= 5 (p^6); the within-circuit
    scale-factor, tilt and u-deviation corrections (p^5 or p^6); the weight-12 remainder's share
    Gamma p^6, the trajectory term O(p^9) and the section shift O(p^10). Every exponent is at least 5,
    so every piece is at most p^5 (0 < p <= 1)."""
    p, k = unknown("p"), unknown("k")
    with given(p > 0, p <= 1, k > 0):
        return (
            show(k * p**5 <= k * p**5)
            and show(k * p**6 <= k * p**5)
            and show(k * p**7 <= k * p**5)
            and show(k * p**9 <= k * p**5)
            and show(k * p**10 <= k * p**5)
        )


@theorem
def every_named_row_three_remainder_is_inside_p_cubed():
    """D0 phi = p^2 v + O(p^3). The named pieces of the O(p^3): the second order of kappa - 1 (the O(p^2)
    of c = sigma p + p^2 v + O(p^3) times nu (3/8) p/a0, = O(p^3), section 1), and the circuit mean of
    E' divided by Delta = O(p^3) (section 6). Both are O(p^3)."""
    p, k = unknown("p"), unknown("k")
    with given(p > 0, p <= 1, k > 0):
        return show(k * p**3 <= k * p**3) and show(k * p**6 <= k * p**3)


@theorem
def row_four_plus_the_identity_gives_row_four_for_the_averaged_flow_plus_the_discrepancy():
    """Composite bookkeeping. Row 4 for the true flow = [the averaged row for the flow of E0, = S_avg_row,
    the sharing of T plus the p^6 corrections] + [the true-vs-averaged discrepancy D0 C*_true -
    D0 C*_E0 = -(rho + C*/H)(D0 H_true - D0 H_E0) + O(p^12) = S_disc of size O(p^6)]. Both pieces are
    O(p^5) or smaller, and the exact factor -(rho + C*/H) = O(1) is common. No R enters: the identity
    dC* = -(rho + C*/H) dH is exact for both flows."""
    rho, C, H, p, k1, k2, k3 = (unknown(n) for n in ("rho", "C", "H", "p", "k1", "k2", "k3"))
    with given(rho > 0, H > 0, p > 0, p <= 1, k1 > 0, k2 > 0, k3 > 0):
        return (
            show(k1 * p**12 <= k1 * p**5)
            and show(k2 * p**6 <= k2 * p**5)
            and show(k3 * p**5 <= k3 * p**5)
        )


# ---- 8. The named sorries: the analysis, which chemlean cannot check.


@theorem
def S1_tail_the_multipole_tail_is_O_p_six_in_D0_Cstar():
    return sorry(
        "S1_tail (hand-bounded, not cited): on B(d,V) the multipole tail n >= 5 contributes at most"
        " C(d,V) p^6 to D0 C* -- inside the claimed p^4 O(p) = p^5 remainder. Proof (markdown section"
        " 5, hand): the parity table (r2-g5-multipole-parity-table, proved) gives no multipole order"
        " p^1, p^2, p^3, p^5, p^6, p^7; the tail bound (r2-g5-multipole-tail-bound, proved-conditional"
        " on Bernstein J2 and the shape J1 of U_n) bounds d_theta^j V_{>=M} by nu R^-3 rho*^2 c_j M^j"
        " t^(M-2) in the relative units, and the geometric sum converges. The order arithmetic is"
        " checked in section 5 of this program; the analysis is the hand proof and is not machine"
        " checked (chemlean has no analysis)."
    )


@theorem
def J_row3_the_circuit_mean_of_the_rest_is_O_p_six():
    return sorry(
        "J-row3 (R1, hand-bounded, not cited): the rest E' of d(X, Y1)/dtheta has circuit mean O(p^6),"
        " so it costs O(p^3) in D0 phi. Proof (markdown section 6, hand): E' = E_S + E_c + E_rest +"
        " E'_Om; E_S, E_c, E_rest = O(p^6) (xy-drift-remainder sections 4, 6); E'_Om = O(p^6) because"
        " note 183 section 2 gives Omega = -2 a0 p^3 c W x^2 + O(p^6) -- the noncircular torque is"
        " O(p^7) by the PROVED multipole parity table (n >= 3 has relative order >= 4), and dm/dchi ="
        " O(p^5) so c g.dm = O(p^6). The 1/(1 - Omega) factor that E_Om carries is replaced by 1"
        " at the cost of O(p^8) (program: the_om_quotient_tail_is_O_p_eight), inside"
        " the target. So the residue is the parity table plus the ONE read dm/dchi ="
        " O(p^5). The order arithmetic is checked in section 6 of this program; the analysis is the"
        " hand proof and is not machine checked."
    )


@theorem
def S_avg_row_the_row_for_the_mean_hamiltonian_flow():
    return sorry(
        "S_avg_row: for the flow of the mean Hamiltonian E0 = H0 + rho B - <Psi> in the coordinates of"
        " (1), D0 H = -p^4 [T/rho + O(p)] with T = Lambda X Y1 on the graph. This is note 183's own"
        " computation (note 183 sections 3, 4). Its ingredients, each named: the multipole means (exact,"
        " checked in section 2, and r3-k4-cnew-rows section 7); the multipole tail (S1_tail, section 5);"
        " the within-circuit scale factors and the frame rate (r2-g5-scale-factors-frozen, exact algebra"
        " given its (A1) to (A6), which are the pointwise estimates of r2-g5-xy-drift-remainder given"
        " its B1 to B5, read from note 183 section 2); the tilt (ledger S4) and the u-deviation (ledger"
        " S5, an exact slope -w X/4). The sign: D0 H = -p^4 [T/rho + O(p)] is forced by dC* ="
        " -(rho + C*/H) dH with rho + C*/H > 0 and the observed sign of D0 C*. OBSTRUCTION O1 shows"
        " this row is NOT a function of the frozen averaged potential: the frozen means miss 5 nu X Y1/16."
    )


@theorem
def S_disc_the_true_versus_averaged_discrepancy_is_O_p_six():
    return sorry(
        "S_disc: the section map of the true flow differs from that of E0's flow by at most C(d,V) p^6"
        " <= p^5 in D0 C. This is NOT a quoted theorem: it is proved by hand in"
        " r2-g5-second-order-averaging section 5 -- the weight-12 remainder's share |D0 C|_N <="
        " Gamma p^6 with Gamma = 6 kappa_theta C_N/(a0 c_chi d) (its Step 1), the trajectory (Gronwall)"
        " term O(p^9) (its Step 2), and the section shift O(p^10) (its Step 4) -- given that leaf's"
        " Q1 to Q7, J-rate and J-shift, which are the normal-form construction's own hypotheses (h21"
        " J2, J3; note 183 section 1). S2 and S7a of r2-g5-source-ledger are exactly this."
    )


@theorem
def S_coords_the_normal_form_gives_the_coordinates():
    return sorry(
        "S_coords: the canonical change of note 183 section 1 exists on the band: a rotation-equivariant"
        " canonical change, O(p^6) in the inner variables and O(p^7) in the scaled outer variables, after"
        " which E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n), D free of the inner mean longitude,"
        " with any fixed number of derivatives on a smaller domain. It is the meaning of 'the true flow"
        " in the coordinates of (1)' and it is READ from note 183 section 1 (its construction: the"
        " periodic primitive of note 52 removes the oscillation of each power starting at six; a bracket"
        " with rho B adds three powers; brackets between two corrections begin at twelve). Not an"
        " estimate, and not proved here."
    )


@theorem
def B_d_V_the_domain_constants():
    return sorry(
        "The domain B(d, V): 0 < b0 <= -B/p^2 <= b1 < K/2, |u| <= K, d <= |A| <= 1 - d, |v| <= V,"
        " 0 < p <= p0(d, V). The constants in O(p^j) depend on (d, V, b0, b1, K, c_bar, nu, gamma), on"
        " the order n of the normal form and on the number of derivatives asked for in note 183 section"
        " 1, and are uniform over B(d, V). Read from note 183 section 1 and r3-k4-cnew-rows section 3."
    )
