"""Lemma h4-k4-cnew-row4-v-completion: the p^5 v coefficient of D0 C* is Theta.

What this program checks (exact rational arithmetic on circle means of trigonometric
polynomials in x = cos theta, y = sin theta).

The exact integrand of the row is, from note 183 section 3 (= h332 (3.1)),

    D0 C* = mean_theta [ -2 W x y (1 + C/(rho H)) a^2 l^2 (p^2 Q)^(-3/2) / (1 - Omega) ],

with W = 1 + X x + Y1 y, Omega = -2 a0 p^3 c W x^2 + O(p^6) = kappa nu p^4 O0 + O(p^5),
kappa = c/(sigma p), O0 = -3 W x^2/4. The slow entries X, Y1 drift as d(X,Y1)/dtheta = nu p^4 (F,G)
to leading order, and F, G are the explicit note 183 section 3 polynomials, whose frame terms are
kappa O0 Y1 and -kappa O0 X.

The organising identity proved here is a formal-power-series reduction (theorem
`the_p5_v_coefficient_is_the_kappa_derivative_of_the_p4_coefficient`):

    if D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6)  with  kappa = 1 + p v/sigma,

then the coefficient of p^5 v in D0 C* is exactly Q'(1)/sigma, and R contributes nothing at p^5 v
(since p^5 R(1 + p v/sigma) = p^5 R(1) + p^6 (v/sigma) R'(1) + ...). This isolates the whole
computation to the ONE scalar Q(kappa): the p^4 coefficient, read as a function of the frame factor.

The program then computes Q(kappa) from its sources and its derivative:

    Q(kappa) = -2 nu kappa A - (2 nu/3)(B + kappa C) + (nu/4)(1 - kappa) Y1,

where A = mean(x y W O0) (the explicit-Omega source), B, C are the kappa-free / kappa-linear parts
of the drift source mean(x^3 F_out - y^3 G_out) and mean(x^3 O0 Y1 + y^3 O0 X), and the last term is
the boundary term of the integration by parts, (2 nu/3) mean F with mean F = (3/8)(1 - kappa) Y1.
It shows

    A = -3 X Y1/32,   C = -9 X Y1/32,   B = 3 X Y1/32,   Q(1) = 5 nu X Y1/16 (note 183 (4)),

    Q'(1) = -2 nu A - (2 nu/3) C - (nu/4) Y1 = nu (3 X/8 - 1/4) Y1 =: Theta_tilde,

so the coefficient of p^5 v is

    Theta = Theta_tilde / sigma = (2 gamma/sqrt K)(3 X/8 - 1/4) Y1.

Theta is not zero: it vanishes exactly on X = 2/3 (or Y1 = 0), and is -gamma/(4 sqrt K) at
X = 0, Y1 = 1/2. So the sources do not cancel; row 4 is NOT uniform over |c| <= c_bar p
(there v can be ~ 1/p), and holds on B(d, V) with a constant at least V max|Theta|.

The program also checks, as order counts, that the task-named non-frame sources cannot reach p^5 v:
the l^2 and H-a^2-p^2Q scale-factor v-parts are O(p^3) v (hence O(p^7) v in D0 C);
Omega^2 is O(p^8); the scale-factor within-circuit variation has zero mean (the primitive argument)
for a general
degree-4 polynomial; and the second-order averaging (weight-12) share is Gamma p^6, a different
power from p^5, so it cannot enter the p^5 v coefficient.

What the program does NOT check (named sorry below):

  - J_integrand: that D0 C* is exactly the circle mean above (note 183 section 3 / h332 (3.1));
  - J_drift: that d(X,Y1)/dtheta = nu p^4 (F,G) + E with F, G the note 183 section 3 polynomials
    (frame terms kappa O0 Y1, -kappa O0 X) and the drift remainder E's v-part O(p^6) v;
  - J_rows: that D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6) on B(d, V), equivalently
    p^4 [Q(kappa) + p R(kappa) + O(p^2)], i.e. the p^4 coefficient is Q(kappa) as an object (row 4
    with its v-dependence), and the p^5 level R(kappa) reaches the p^5 v coefficient only at p^6 v;
  - J_old: the section-shift formula and R1 for v_old.

Polynomial helpers copied from r3-k4-cnew-rows.chem.py (same conventions: (a, b) is the power of
(x, y), x = cos theta, y = sin theta).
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


def _FG(X, Y, kappa=1):
    """O0, F, G of note 183 section 3 as polynomials in (x, y); kappa scales the frame terms."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    W2 = _wpow(W, 2)
    xy = {(1, 1): 1}
    F = _add(
        _scale(
            _add(
                _mul(W2, {(2, 1): 15, (0, 1): -3}),
                _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, kappa * Y),
    )
    G = _add(
        _scale(
            _add(
                _scale(_mul(W2, {(3, 0): 15, (1, 0): -9}), -1),
                _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, -kappa * X),
    )
    return O0, F, G


def _A(X, Y):
    """A = mean(x y W O0): the explicit-Omega source of Q(kappa)."""
    O0, _, _ = _FG(X, Y)
    return _mean(_mul(_mul({(1, 1): 1}, _W(X, Y)), O0))


def _B(X, Y):
    """B = mean(x^3 F_out - y^3 G_out): the kappa-free part of the drift source."""
    _, F0, G0 = _FG(X, Y, 0)
    return _mean(_add(_scale(_mul({(3, 0): 1}, F0), 1), _scale(_mul({(0, 3): 1}, G0), -1)))


def _C(X, Y):
    """C = mean(x^3 O0 Y1 + y^3 O0 X): the kappa-linear part of the drift source."""
    O0, _, _ = _FG(X, Y)
    return _mean(_add(_scale(_mul({(3, 0): 1}, O0), Y), _scale(_mul({(0, 3): 1}, O0), X)))


def _meanF(X, Y, kappa):
    """mean F with the frame terms scaled by kappa."""
    _, F, _ = _FG(X, Y, kappa)
    return _mean(F)


# ---- 1. The p^4 coefficient is affine in kappa, and its value at kappa = 1.


@theorem
def the_means_A_B_C():
    """A = -3 X Y1/32, C = -9 X Y1/32, B = 3 X Y1/32, so B + C = -3 X Y1/16 and Q(1) = 5 nu X Y1/16
    (note 183 (4))."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    A, B, C = _A(X, Y), _B(X, Y), _C(X, Y)
    Q1 = -2 * nu * A - (2 * nu / 3) * (B + C)
    return (
        show(A == -3 * X * Y / 32)
        and show(C == -9 * X * Y / 32)
        and show(B == 3 * X * Y / 32)
        and show(5 * nu * X * Y / 16 == Q1)
    )


@theorem
def the_mean_F_is_the_boundary_source():
    """mean F = (3/8)(1 - kappa) Y1. Its kappa-part (the boundary term) is the third source
    of Q'."""
    X, Y, kappa = unknown("X"), unknown("Y"), unknown("kappa")
    return show(_meanF(X, Y, kappa) == (3 / 8) * (1 - kappa) * Y)


@theorem
def the_p4_coefficient_is_affine_in_kappa():
    """Q(kappa) = -2 nu kappa A - (2 nu/3)(B + kappa C) + (nu/4)(1 - kappa) Y1, affine in kappa.
    The three kappa-linear pieces are the explicit Omega (-2 nu kappa A), the frame terms of the
    drift (-(2 nu/3) kappa C) and the boundary term ((nu/4)(1 - kappa) Y1)."""
    X, Y, nu, kappa = unknown("X"), unknown("Y"), unknown("nu"), unknown("kappa")
    A, B, C = _A(X, Y), _B(X, Y), _C(X, Y)
    meanF = _meanF(X, Y, kappa)
    Q = -2 * nu * kappa * A - (2 * nu / 3) * (B + kappa * C) + (2 * nu / 3) * meanF
    affine = (-2 * nu * A - (2 * nu / 3) * (B + C)) + (kappa - 1) * (
        -2 * nu * A - (2 * nu / 3) * C - (nu / 4) * Y
    )
    return show(meanF == (3 / 8) * (1 - kappa) * Y) and show(affine == Q)


# ---- 2. The formal-power-series reduction: coefficient of p^5 v = Q'(1)/sigma.


@theorem
def the_p5_v_coefficient_is_the_kappa_derivative_of_the_p4_coefficient():
    """The organising identity. If D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6) with
    kappa = 1 + p v/sigma, Q(kappa) = q0 + q1 (kappa-1) + q2 (kappa-1)^2 and R linear,
    then D0 C* = q0 p^4 + (q1/sigma) p^5 v + q2 p^6 v^2/sigma^2
                 + R(1) p^5 + R'(1) p^6 v/sigma + ...,
    so the coefficient of p^5 v is q1/sigma = Q'(1)/sigma, and R (the p^5 level) contributes
    nothing at p^5 v: its v-dependence is p^6 v, one power higher."""
    p, v, s, q0, q1, q2, r0, r1 = (
        unknown(n) for n in ("p", "v", "s", "q0", "q1", "q2", "r0", "r1")
    )
    with given(s > 0):
        kappa = 1 + p * v / s
        Q = q0 + q1 * (kappa - 1) + q2 * (kappa - 1) ** 2
        R = r0 + r1 * (kappa - 1)
        D0C = p**4 * Q + p**5 * R
        expanded = (
            q0 * p**4
            + (q1 / s) * p**5 * v
            + (q2 / s**2) * p**6 * v**2
            + r0 * p**5
            + (r1 / s) * p**6 * v
        )
        return show(expanded == D0C)


@theorem
def the_kappa_derivative_is_Theta_tilde():
    """Q'(1) = -2 nu A - (2 nu/3) C - (nu/4) Y1 = nu (3 X/8 - 1/4) Y1 =: Theta_tilde. This is the
    whole scalar content: the coefficient of p^5 v is Theta_tilde/sigma."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    A, C = _A(X, Y), _C(X, Y)
    dQ = -2 * nu * A - (2 * nu / 3) * C - (nu / 4) * Y
    return show(dQ == nu * (3 * X / 8 - 1 / 4) * Y)


@theorem
def the_three_derivative_sources():
    """The three sources of Q'(1), none cancelling another:
    explicit Omega: -2 nu A = 3 nu X Y1/16;
    frame terms of the drift: -(2 nu/3) C = 3 nu X Y1/16;
    boundary term: -(nu/4) Y1.
    The first two have the same value and reinforce; the third is opposite and smaller (it has no
    Y1-X product)."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    A, C = _A(X, Y), _C(X, Y)
    omega = -2 * nu * A
    drift = -(2 * nu / 3) * C
    boundary = -(nu / 4) * Y
    return (
        show(omega == 3 * nu * X * Y / 16)
        and show(drift == 3 * nu * X * Y / 16)
        and show(omega + drift == 3 * nu * X * Y / 8)
        and show(omega + drift + boundary == nu * (3 * X / 8 - 1 / 4) * Y)
    )


@theorem
def the_p5_v_coefficient_is_Theta():
    """With kappa = c/(sigma p) and c = sigma p + p^2 v, kappa - 1 = p v/sigma, so the coefficient
    of p^5 v in D0 C* is Q'(1)/sigma = (1/sigma) nu (3 X/8 - 1/4) Y1
    = (2 gamma/sqrt K)(3 X/8 - 1/4) Y1 =: Theta."""
    X, Y, nu, g, s = (unknown(n) for n in ("X", "Y", "nu", "g", "s"))
    with given(g > 0, s > 0, nu > 0):
        sigma = nu * s / (2 * g)
        Theta_tilde = nu * (3 * X / 8 - 1 / 4) * Y
        lhs = Theta_tilde / sigma
        rhs = (2 * g / s) * (3 * X / 8 - 1 / 4) * Y
        return show(lhs == rhs)


@theorem
def Theta_vanishes_exactly_on_X_equals_two_thirds():
    """Theta = (2 gamma/sqrt K)(3 X/8 - 1/4) Y1 is zero exactly when X = 2/3 or Y1 = 0.
    At X = 0, Y1 = 1/2 it is -gamma/(4 sqrt K) < 0. So it is not identically zero on the band."""
    g, s = unknown("g"), unknown("s")
    with given(g > 0, s > 0):
        Y = 1 / 2
        return (
            show(3 * 0 / 8 - 1 / 4 == -1 / 4)
            and show(3 * (2 / 3) / 8 - 1 / 4 == 0)
            and show((2 * g / s) * (-1 / 4) * Y < 0)
        )


@theorem
def the_sources_reinforce_not_cancel():
    """The two O0 sources have the same sign for every X Y1 > 0 (both +3 nu X Y1/16); they
    reinforce. They can only cancel against the boundary term, which is -(nu/4) Y1, with no X
    factor. Hence the
    total nu(3X/8 - 1/4)Y1 vanishes only at X = 2/3, not for all X: the sources do not cancel
    Theta."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    with given(nu > 0, Y > 0):
        total = nu * (3 * X / 8 - 1 / 4) * Y
        return show(total == nu * (3 * X / 8) * Y - nu * Y / 4) and show(
            total / (nu * Y) == 3 * X / 8 - 1 / 4
        )


# ---- 3. The task-named non-frame sources are below p^5 v.


@theorem
def the_scale_factor_variation_has_zero_mean():
    """For any polynomial f of degree at most 4 on the circle, mean(f * df/dtheta) = 0. This is the
    note 183 section 3 step: the within-circuit correction to the scale factors is proportional
    to the primitive of W x y, and mean((primitive) * (its derivative)) = 0. So the scale-factor
    variation contributes nothing to Q(kappa), at any order."""
    coeffs = {}
    for a in range(5):
        for b in range(5 - a):
            coeffs[(a, b)] = unknown(f"c_{a}_{b}")
    return show(_mean(_mul(coeffs, _d(coeffs))) == 0)


@theorem
def the_l2_v_part_is_p3():
    """c = sigma p + p^2 v, so l^2 = 1 - c^2 has v-linear part -2 sigma p^3 v and quadratic part
    -p^4 v^2. The v-linear part is p^3 times the bounded factor -2 sigma v, so in D0 C (where l^2
    multiplies an O(p^4) mean) it is O(p^7) v, below p^5 v."""
    s, p, v = unknown("s"), unknown("p"), unknown("v")
    c = s * p + p**2 * v
    l2 = 1 - c**2
    l2_0 = 1 - (s * p) ** 2
    return show(l2 - l2_0 == -2 * s * p**3 * v - p**4 * v**2) and show(
        -2 * s * p**3 * v - p**4 * v**2 == p**3 * (-2 * s * v - p * v**2)
    )


@theorem
def the_H_v_dependence_makes_the_scale_factor_v_part_p3():
    """C = sigma p + p^2 v and dC = -(rho + C/H) dH give dH/dv = O(p^2). Write H = H0 + p^2 v
    (H0 = sqrt(K)/p). Then p^2 Q = p^2 H^2/K has v-part 2 p^4 H0 v/K + p^6 v^2/K = p^3 (2 p H0 v/K)
    + O(p^6 v^2), i.e. p^3 times a bounded factor. So (p^2 Q)^(-3/2) and the H-scale factors have
    v-part O(p^3) v, hence O(p^7) v in D0 C, below p^5 v."""
    p, v, H0, K = unknown("p"), unknown("v"), unknown("H0"), unknown("K")
    H = H0 + p**2 * v
    with given(K > 0):
        p2Q = p**2 * H**2 / K
        p2Q_0 = p**2 * H0**2 / K
        ok1 = show(p2Q - p2Q_0 == 2 * p**4 * H0 * v / K + p**6 * v**2 / K)
    return ok1 and show(p**4 * H0 == p**3 * (p * H0)) and show(p**6 * v**2 == p**3 * (p**3 * v**2))


@theorem
def the_p7_v_terms_are_below_p5v():
    """For 0 < p <= 1 and |v| <= V: p^7 V <= p^5 V, and p^6 V <= p^5 V. So any source at O(p^6) v,
    O(p^7) v or higher is below the p^5 v level and cannot change the coefficient of p^5 v."""
    p, V = unknown("p"), unknown("V")
    with given(p > 0, p <= 1, V >= 0):
        return show(p**7 * V <= p**5 * V) and show(p**6 * V <= p**5 * V)


@theorem
def the_primitives_of_the_integration_by_parts():
    """The drift source uses the integration by parts with primitives -x^3/3 and y^3/3 (note 183
    section 3): d/dtheta[(1 - x^3)/3] = -3 x^2 (-y)/3 = x^2 y and
    d/dtheta[y^3/3] = 3 y^2 x/3 = x y^2.
    Hence the circuit mean of the W-drift is -2 nu [(1/3) mean(x^3 F - y^3 G) - (1/3) mean F]
    (the -mean F/3 is the boundary term, since y^3/3(2 pi) - y^3/3(0) = 0 but (1-x^3)/3 does not
    vanish at theta = 2 pi). These two antiderivative facts are checked here."""
    prim_x = _add({(0, 0): 1 / 3}, {(3, 0): -1 / 3})  # (1 - x^3)/3
    prim_y = {(0, 3): 1 / 3}  # y^3/3
    return show(_mean(_add(_d(prim_x), _scale({(2, 1): 1}, -1))) == 0) and show(
        _mean(_add(_d(prim_y), _scale({(1, 2): 1}, -1))) == 0
    )


@theorem
def the_Omega_squared_is_below_p5v():
    """Omega = kappa nu p^4 O0 is O(p^4), so Omega^2 is O(p^8) and p^8 <= p^5 for 0 < p <= 1:
    the beyond-leading part of 1/(1 - Omega) carries no term at p^5 v. So it is not a source."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**8 <= p**5)


@theorem
def the_second_order_averaging_share_is_at_a_different_power():
    """The weight-12 normal-form remainder of the second-order averaging
    (r2-g5-second-order-averaging section 5) adds at most Gamma p^6 to D0 C. A p^6 term is at a
    DIFFERENT power of p from p^5, so it contributes nothing to the p^5 v coefficient (its own
    v-dependence, if any, is p^6(1 + O(p v)) = p^6 + O(p^7 v)). Since p^6 <= p^5 and p^7 v <= p^5 v
    for p <= 1, |v| <= V, it is inside the claimed remainder. This disposes of the non-frame source
    the task names (besides the scale factors handled above)."""
    p, G, V = unknown("p"), unknown("G"), unknown("V")
    with given(p > 0, p <= 1, G >= 0, V >= 0):
        return show(G * p**6 <= G * p**5) and show(G * p**7 * V <= G * p**5 * V)


# ---- 4. Row 4 on B(d, V), and the failure of uniformity over |c| <= c_bar p.


@theorem
def the_v_part_is_O_p_only_for_bounded_v():
    """|p v Theta| <= p V M when |v| <= V and |Theta| <= M. For |c| <= c_bar p one has
    v = (c - sigma p)/p^2 + O(1), of size (c_bar - sigma)/p; then p v Theta = ((c_bar - sigma) +
    O(p)) Theta is of order one, the same order as T. So the O(p) of row 4 is uniform only for
    bounded v, and the constant grows at least linearly in V."""
    p, v, V, th, M, cbar, sig = (unknown(n) for n in ("p", "v", "V", "th", "M", "cbar", "sig"))
    with given(p > 0, v >= 0, v <= V, th >= 0, th <= M):
        ok1 = show(p * v * th <= p * V * M)
    with given(p > 0, th > 0):
        ok2 = show(p * (1 / p) * th == th)
    with given(p > 0, sig < cbar, th > 0):
        ok3 = show(p * ((cbar - sig) / p) * th == (cbar - sig) * th)
    return ok1 and ok2 and ok3


@theorem
def row_four_constant_is_at_least_linear_in_V():
    """The p^5 v part p v Theta of D0 C* is O(p) with constant V max|Theta|. So the O(p) constant
    of row 4 on B(d, V) is at least V max|Theta| = V (2 gamma/sqrt K) max|3X/8 - 1/4| |Y1| > 0.
    This is the honest row-4 constant: a fixed-d, V-linear one."""
    g, s, V = unknown("g"), unknown("s"), unknown("V")
    with given(g > 0, s > 0, V > 0):
        M_theta = (2 * g / s) * (1 / 4)  # max|3X/8 - 1/4| at least 1/4 (X = 0), |Y1| = 1/2
        Y = 1 / 2
        return show(M_theta * Y == g / (4 * s)) and show(V * g / (4 * s) > 0)


# ---- 5. Per-circuit monotonicity: the J term takes both signs and telescopes (for the parent).
#     (The full per-circuit obstruction is carried by the sibling leaves; recorded here as the
#      consequence of the non-uniformity, so the parent uses the summed statement.)


@theorem
def the_per_circuit_J_takes_both_signs():
    """J = (nu K/(4 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]. With the advance lam_1 - lam_0 a
    quarter turn mod pi, cos 2 lam_1 = -cos 2 lam_0, so the bracket is -2 cos 2 lam_0. At fixed slow
    data the inner longitude lam_0 is free; lam_0 = 0 gives -2, lam_0 = pi/2 gives +2. So both signs
    of the per-circuit increment of v_old occur."""
    t = unknown("t")
    with given(t >= -1, t <= 1):
        return (
            show(-2 * t <= 2) and show(-2 * t >= -2) and show(-2 * 1 == -2) and show(-2 * (-1) == 2)
        )


@theorem
def the_J_terms_telescope():
    """sum_{j<N} [cos 2 lam_{j+1} - cos 2 lam_j] = cos 2 lam_N - cos 2 lam_0, for N = 1, 2, 3.
    So the per-circuit J terms telescope and the summed (Lipschitz) statement survives."""
    a = [unknown(f"c{j}") for j in range(4)]
    one = a[1] - a[0]
    two = (a[1] - a[0]) + (a[2] - a[1])
    three = (a[1] - a[0]) + (a[2] - a[1]) + (a[3] - a[2])
    return show(one == a[1] - a[0]) and show(two == a[2] - a[0]) and show(three == a[3] - a[0])


# ---- 6. Named sorries: what the program does not check.


@theorem
def J_integrand():
    return sorry(
        "J-integrand: D0 C* is exactly the circle mean of note 183 section 3"
        " (equivalently h332 (3.1)):"
        " -2 x y W (1 + C/(rho H)) a^2 l^2 (p^2 Q)^(-3/2) / (1 - Omega), along the true flow in the"
        " coordinates of (1), with Omega = -2 a0 p^3 c W x^2 + O(p^6) = kappa nu p^4 O0 + O(p^5),"
        " O0 = -3 W x^2/4, kappa = c/(sigma p). The only c-dependence of the p^4 coefficient is"
        " then through Omega (term (4)) and the scale factors (H, C, l); the scale factors'"
        " within-circuit variation has zero mean (checked above) and their slow value contributes"
        " O(p^3) v. Read from note 183 section 3 and h332 (3.1); not derived here."
    )


@theorem
def J_drift():
    return sorry(
        "J-drift: d(X, Y1)/dtheta = nu p^4 (F, G) + E with F, G the note 183 section 3 polynomials"
        " (frame terms kappa O0 Y1, -kappa O0 X, no other c-dependence at O(1)), so the drift"
        " source mean(x^3 F - y^3 G) = B + kappa C and mean F = (3/8)(1 - kappa) Y1; and the drift"
        " remainder E's v-part is O(p^6) v (E_S, E_c, E_rest are O(p^6) with v-part O(p^7) v;"
        " E_Om is the (kappa-1) frame part already counted). Read from"
        " r2-g5-xy-drift-remainder (B1 to B5, S1 to S3, and F_c - F_0 = O(c^2)) and note 183"
        " section 3; not derived here."
    )


@theorem
def J_rows():
    return sorry(
        "J-rows: D0 C* = p^4 Q(kappa) + p^5 R(kappa) + O(p^6) on B(d, V), equivalently"
        " p^4 [Q(kappa) + p R(kappa) + O(p^2)]: the p^4 coefficient is exactly Q(kappa)"
        " and the p^5 level is R(kappa), which reaches the p^5 v coefficient only at"
        " p^6 v and so is not needed there. This is the row-4 statement with its"
        " v-dependence; its v-free part is S1_tail, J_row3, S_avg_row, S_disc, S_coords, B_d_V of"
        " h4-k4-cnew-cstar-rows34, and it is equivalent (Lemma 6 of"
        " h4-k4-cnew-cstar-section-increment) to the H row, i.e. to the quoted first-order"
        " averaging bridge of note 183 (1). Not shown here."
    )


@theorem
def J_old():
    return sorry(
        "J-old: the section-shift formula C_old - C* = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p))"
        " + O(p^8) at the sections, giving D0 v_old = D0 v* + p^2 J + O(p^3) with both signs of J"
        " (r3-k4-cnew-section-shift; h4-k4-cnew-exact-section-ripple reduces its sorries to S-NF,"
        " S-H, S-band). Rests on R1 of the ledger. No program here checks it."
    )
