"""The textbook calculus base of the two-clock osculating route (see the markdown beside it).

The lemma isolates the non-derived analytic facts of the route to core k7-clock:
the four lifted-clock calculus sorries and the Binet elimination.  This program

  * machine-checks the facts that are algebraic, i.e. that do not need a
    derivative or an integral:
      F4  the Lagrange identity |q x u|^2 + (q.u)^2 = |q|^2 |u|^2, in the plane
          and in space, and Cauchy-Schwarz on the circle;
      F8  pi < 3.1416 and pi < 22/7 (chemlean's own certified pi);
      the elementary inequalities used by the lifted-clock estimates
          (1 - x)^{3/2} >= 1 - 3x/2 and 1/(1 - x) <= 1 + x + 2x^2;
      the algebra of the Binet elimination;
      the algebraic core of the elimination of F6 (the lift): the continuous lift of
          the angle of a nonvanishing C^1 planar vector is a theorem of F1, F2, F3
          and the one-point angle F6'.  The Wronskian combinations A = C cos phi +
          S sin phi and B = C sin phi - S cos phi are constant (A' = B' = 0), the
          initial data give A(0) = 1, B(0) = 0, and the inverse combinations recover
          (C, S) = (cos phi, sin phi).  The cross-product identity
          kappa = (X Z' - Z X')/e^2 = C S' - S C' is checked too;
      the reduction of the turn integrals (F7) to the even cos-moments;
      the two lifted-clock turn-time constants:  the CONSTANT-e value below 6.53
          (the leaf's number), and the DRIFT-AUGMENTED value 6.63 > 6.53 and < 7.
  * names, as sorries, the facts chemlean cannot carry.  They are exactly the
    residual this leaf isolates (one of them, F6', is the one-point case of F9):
      F1  the fundamental theorem of calculus / Newton-Leibniz rule
      F2  the chain rule (with the sin, cos derivative identities)
      F3  the product rule
      F5  positivity and continuity of the angular clock, and its C^1 inverse
      F6' the angle of ONE nonzero vector (the one-point case of F9; supplies F6)
      F7  the turn integrals of u, u^2, u^3 with u = 1 - e cos theta
      F9  the trigonometric circle: sin, cos, pi, and the polar parametrisation.

Facts F4 and F8 are therefore NOT residuals: the lemma's clause that all of its
facts "cannot be machine-checked" is false for them.  F7 is derived from F1, F2
and F9 in the markdown (expanding in cos and using the periodic integrals).  F6
is derived from F1, F2, F3 and F9 (through its one-point case F6').  So the
irreducible non-machine-checked calculus base is F1, F2, F3, together with the
trigonometric circle F9, the F5 inverse and the non-calculus J-top facts.

THE DRIFT CORRECTION (this pass).  The route's u = rho r = 1 - e(t) cos theta has
a DRIFTING eccentricity, |e - e0| <= 29 lambda.  So the constant-e turn integrals
F7 do NOT give the route's turn integral:  the correct input is the drift-shift
29 lambda * int_0^{2 pi} |cos t| dt = 116 lambda, which note 89 section 3 kept and
h4-k7-clock-lifted-periapsis section 6 dropped.  With it the lifted-clock constant
is 6.6263... > 6.53 (and < 7), not 6.53.  The two theorems below machine-check both.

Every number is an exact rational; no float is used.
"""

from chemlean import *

A_MAX = exact("21168/1000000")  # a = 1 - rho^{3/2} <= 21.168 * 1e-3
D_REM = 8 * exact("1/1000")  # the lifted-clock remainder bound, 8 lambda
LAM = exact("1/1000")  # lambda <= 1/1000


# ----------------------------------------------- F4: Lagrange / Cauchy-Schwarz


@theorem
def lagrange_identity_in_the_plane():
    """F4 (plane): (q1 u2 - q2 u1)^2 + (q1 u1 + q2 u2)^2 = (q1^2 + q2^2)(u1^2 + u2^2)."""
    q1, q2, u1, u2 = (unknown(x) for x in ("q1", "q2", "u1", "u2"))
    s = q1 * u2 - q2 * u1
    y = q1 * u1 + q2 * u2
    qq = q1 * q1 + q2 * q2
    uu = u1 * u1 + u2 * u2
    with given(example=[q1 == 1, q2 == 2, u1 == 3, u2 == 4]):
        return show(s * s + y * y == qq * uu)


@theorem
def lagrange_identity_in_space():
    """F4 (space): |q x u|^2 + (q.u)^2 = |q|^2 |u|^2, componentwise."""
    q1, q2, q3, u1, u2, u3 = (unknown(x) for x in ("q1", "q2", "q3", "u1", "u2", "u3"))
    s1 = q2 * u3 - q3 * u2
    s2 = q3 * u1 - q1 * u3
    s3 = q1 * u2 - q2 * u1
    qu = q1 * u1 + q2 * u2 + q3 * u3
    qq = q1 * q1 + q2 * q2 + q3 * q3
    uu = u1 * u1 + u2 * u2 + u3 * u3
    with given(example=[q1 == 1, q2 == 2, q3 == 3, u1 == 4, u2 == 5, u3 == 6]):
        return show(s1 * s1 + s2 * s2 + s3 * s3 + qu * qu == qq * uu)


@theorem
def cauchy_schwarz_on_the_circle():
    """F4 (circle): (c ct + d st)^2 <= c^2 + d^2 when ct^2 + st^2 = 1.
    The difference is the square (c st - d ct)^2."""
    c, d, ct, st = (unknown(n) for n in ("c", "d", "ct", "st"))
    with given(
        ct * ct + st * st == 1,
        example=[c == 1, d == 2, ct == 1, st == 0],
    ):
        return show(
            (c * ct + d * st) ** 2 <= c * c + d * d,
            using=[(c * st - d * ct) ** 2],
        )


# --------------------------------------------------------- F8: the pi bounds


@theorem
def pi_below_3_1416():
    """F8: pi < 3.1416, from chemlean's certified bound on pi."""
    return pi < exact("31416/10000")


@theorem
def pi_below_22_over_7():
    """F8: pi < 22/7 is also certified.  Note 22/7 = 3.142857... > 3.1416, so the
    weaker Archimedean bound 22/7 does not give pi < 3.1416; it is quoted here
    only to show the certified pi is sharper than both."""
    return pi < exact("22/7")


# ----------------------- elementary inequalities used by the lifted-clock estimates


@theorem
def convexity_three_halves_upper_range():
    """For 0 <= x <= 3/4: (1 - x)^3 >= (1 - 3x/2)^2, i.e. x^2 (3/4 - x) >= 0.
    Both sides are non-negative there, so taking square roots gives
    (1 - x)^{3/2} >= 1 - 3x/2.  (For 3/4 <= x <= 1 the right side is negative
    and the left is not, so the inequality is immediate; see the markdown.)"""
    x = unknown("x")
    with given(x >= 0, x <= exact("3/4"), example=[x == exact("1/2")]):
        return show(
            (1 - x) ** 3 >= (1 - exact("3/2") * x) ** 2,
            using=[x * x * (exact("3/4") - x)],
        )


@theorem
def reciprocal_quadratic_on_0_to_half():
    """For 0 <= y <= 1/2: 1/(1 - y) <= 1 + y + 2 y^2.
    Cross-multiplied: (1 + y + 2 y^2)(1 - y) = 1 + y^2 - 2 y^3 >= 1."""
    y = unknown("y")
    with given(y >= 0, y <= exact("1/2"), example=[y == exact("1/2")]):
        return show(
            (1 + y + 2 * y * y) * (1 - y) >= 1,
            using=[-y * y * (2 * y - 1)],
        )


# ------------------------------------- the regularity lower bounds of section 2


@theorem
def sqrt3_half_exceeds_866_over_1000():
    """(866/1000)^2 = 749956/1000000 < 3/4, so sqrt(3)/2 > 866/1000."""
    return exact("749956/1000000") == exact("866/1000") ** 2 and exact("866/1000") ** 2 < exact(
        "3/4"
    )


@theorem
def e_min_and_h_min_are_positive():
    """Lifted clock: e >= sqrt(3)/2 - 29 lambda > 866/1000 - 29/1000 = 837/1000 > 0.
    Binet clock: h >= 1/2 - 29 lambda = 471/1000 > 0.  All exact."""
    return (
        exact("866/1000") - 29 * LAM == exact("837/1000")
        and exact("837/1000") > 0
        and exact("1/2") - 29 * LAM == exact("471/1000")
        and exact("471/1000") > 0
    )


@theorem
def rho_min_is_positive():
    """rho >= 1 - 14.112 lambda >= 1 - 14112/1000000 = 985888/1000000 > 9858/10000 > 0."""
    return (
        1 - exact("14112/1000000") == exact("985888/1000000")
        and exact("985888/1000000") > exact("9858/10000")
        and exact("9858/10000") > 0
    )


# ------------------------------------------- the algebra of the Binet elimination


@theorem
def radial_equation_from_lagrange():
    """The radial equation is the Lagrange identity plus Newton.  With
    y = q.u = r r_dot, |u|^2 = U = (y/r)^2 + h^2/r^2 (F4), B = q.T = r T_r,
    and y' = U - 1/r + B, one has  r_ddot = y'/r - y^2/r^3 = h^2/r^3 - 1/r^2 + T_r.
    Cross-multiplied by r^3 to avoid division:  h^2 - r + T_r r^3 = y' r^2 - y^2."""
    r, y, h, U, B, tr, yprime = (unknown(n) for n in ("r", "y", "h", "U", "B", "tr", "yprime"))
    with given(
        U * r * r == y * y + h * h,
        yprime * r == U * r - 1 + B * r,
        r * tr == B,
        example=[r == 1, y == 0, h == 1, U == 1, B == 0, tr == 0, yprime == 0],
    ):
        return show(h * h - r + tr * r * r * r == yprime * r * r - y * y)


@theorem
def binet_elimination_times_h_squared_u_squared():
    """The Binet elimination (multiplied form).  With ' = d/dphi,
    r_ddot = -h h' u' u^2 - h^2 u^2 u''  (from r_dot = -h u' and d/dt = h u^2 d/dphi)
    and r_ddot = h^2 u^3 - u^2 + T_r  (the radial equation, u = 1/r), the two give
    h^2 u^2 (u'' + u) = u^2 - h h' u' u^2 - T_r."""
    h, hp, u, up, upp, tr, rdd = (unknown(n) for n in ("h", "hp", "u", "up", "upp", "tr", "rdd"))
    with given(
        rdd == -h * hp * up * u * u - h * h * u * u * upp,
        rdd == h * h * u**3 - u * u + tr,
        example=[h == 1, hp == 0, u == 1, up == 0, upp == 0, tr == 0, rdd == 0],
    ):
        return show(h * h * u * u * (upp + u) == u * u - h * hp * up * u * u - tr)


@theorem
def binet_elimination_divided_form():
    """The divided form u'' + u = 1/h^2 - h' u'/h - T_r/(h^2 u^2), h > 0, u > 0."""
    h, hp, u, up, upp, tr, rdd = (unknown(n) for n in ("h", "hp", "u", "up", "upp", "tr", "rdd"))
    with given(
        h > 0,
        u > 0,
        rdd == -h * hp * up * u * u - h * h * u * u * upp,
        rdd == h * h * u**3 - u * u + tr,
        example=[h == 1, hp == 0, u == 1, up == 0, upp == 0, tr == 0, rdd == 0],
    ):
        return show(
            upp + u == 1 / (h * h) - hp * up / h - tr / (h * h * u * u),
            using=[h * h * u * u * (upp + u) - (u * u - h * hp * up * u * u - tr)],
        )


# --------------------- the algebraic core of the elimination of F6 (the lift)


@theorem
def angular_rate_is_cross_over_e_squared():
    """For (X, Z) with e^2 = X^2 + Z^2 > 0, C = X/e, S = Z/e, the angular rate
    kappa = C S' - S C' equals (X Z' - Z X') / e^2.  Cross-multiplied, using the
    product rule for X = C e, Z = S e (so X' = C' e + C e', Z' = S' e + S e'):"""
    X, Z, e, c, s, cp, sp, xp, zp, ep = (
        unknown(n) for n in ("X", "Z", "e", "c", "s", "cp", "sp", "xp", "zp", "ep")
    )
    with given(
        c * e == X,
        s * e == Z,
        cp * e + c * ep == xp,
        sp * e + s * ep == zp,
        example=[
            X == 1,
            Z == 0,
            e == 1,
            c == 1,
            s == 0,
            cp == 0,
            sp == 1,
            xp == 0,
            zp == 1,
            ep == 0,
        ],
    ):
        return show(X * zp - Z * xp == e * e * (c * sp - s * cp))


@theorem
def left_wronskian_combination_is_constant():
    """A = C cos phi + S sin phi.  With C' = -kappa S, S' = kappa C,
    (cos phi)' = -kappa sin phi, (sin phi)' = kappa cos phi, every term of A'
    cancels:  A' = C' cos phi - C sin phi phi' + S' sin phi + S cos phi phi' = 0."""
    c, s, cf, sf, k, cp, sp = (unknown(n) for n in ("c", "s", "cf", "sf", "k", "cp", "sp"))
    dcf = -sf * k
    dsf = cf * k
    with given(
        cp == -k * s,
        sp == k * c,
        example=[c == 1, s == 0, cf == 1, sf == 0, k == 1, cp == 0, sp == 1],
    ):
        return show(cp * cf + c * dcf + sp * sf + s * dsf == 0)


@theorem
def right_wronskian_combination_is_constant():
    """B = C sin phi - S cos phi has the same vanishing derivative under the same
    relations:  B' = C' sin phi + C cos phi phi' - S' cos phi + S sin phi phi' = 0."""
    c, s, cf, sf, k, cp, sp = (unknown(n) for n in ("c", "s", "cf", "sf", "k", "cp", "sp"))
    dcf = -sf * k
    dsf = cf * k
    with given(
        cp == -k * s,
        sp == k * c,
        example=[c == 1, s == 0, cf == 1, sf == 0, k == 1, cp == 0, sp == 1],
    ):
        return show(cp * sf + c * dsf - sp * cf - s * dcf == 0)


@theorem
def wronskian_data_at_zero_is_one_and_zero():
    """At t = 0 the chosen branch has (C0, S0) = (cos th0, sin th0), so
    A(0) = C0 cos th0 + S0 sin th0 = cos^2 + sin^2 = 1 and B(0) = C0 sin th0 -
    S0 cos th0 = cos sin - sin cos = 0."""
    cf0, sf0 = (unknown(n) for n in ("cf0", "sf0"))
    c0, s0 = cf0, sf0
    with given(cf0 * cf0 + sf0 * sf0 == 1, example=[cf0 == 1, sf0 == 0]):
        return show(c0 * cf0 + s0 * sf0 == 1 and c0 * sf0 - s0 * cf0 == 0)


@theorem
def wronskian_reconstruction_recovers_the_angle():
    """The two constant combinations invert: if A = C cos phi + S sin phi and
    B = C sin phi - S cos phi with cos^2 + sin^2 = 1, then C = A cos phi + B sin phi
    and S = A sin phi - B cos phi.  With A = 1, B = 0 this gives C = cos phi,
    S = sin phi, i.e. (X, Z) = e (cos phi, sin phi)."""
    c, s, cf, sf = (unknown(n) for n in ("c", "s", "cf", "sf"))
    a = c * cf + s * sf
    b = c * sf - s * cf
    with given(cf * cf + sf * sf == 1, example=[c == 1, s == 0, cf == 1, sf == 0]):
        return show(a * cf + b * sf == c and a * sf - b * cf == s)


# ------------------------- F7: the turn integrals reduce to the cos-moments


@theorem
def odd_cos_moments_drop_from_the_turn_integrals():
    """F7, reduced.  Write the four moments I_k = int_0^{2 pi} cos^k t dt.  Expanding
    u = 1 - e cos t, u^2, u^3 in powers of cos t gives
        int u   = I_0 - e I_1,
        int u^2 = I_0 - 2 e I_1 + e^2 I_2,
        int u^3 = I_0 - 3 e I_1 + 3 e^2 I_2 - e^3 I_3.
    The odd moments vanish, I_1 = I_3 = 0, so only I_0 and I_2 survive: with
    I_0 = 2 pi and I_2 = pi this is exactly F7.  The algebraic vanishing is checked
    here; the values I_0 = 2 pi, I_2 = pi are the FTC facts (F1, F9)."""
    e, i0, i1, i2, i3 = (unknown(n) for n in ("e", "i0", "i1", "i2", "i3"))
    with given(i1 == 0, i3 == 0):
        return show(
            i0 - e * i1 == i0
            and i0 - 2 * e * i1 + e * e * i2 == i0 + e * e * i2
            and i0 - 3 * e * i1 + 3 * e * e * i2 - e**3 * i3 == i0 + 3 * e * e * i2
        )


# ------------- the lifted-clock turn-time constant: constant e, and drifting e


@theorem
def turn_time_below_6_53_from_the_base():
    """The leaf's constant: given the three constant-e turn integrals (F7) and
    pi < 3.1416 (F8), the lifted-clock bound is
    t_m <= pi [2 + 2a + d(2+e^2) + 4a^2 + 4ad(2+e^2) + 2d^2(2+3e^2)]
    with a <= 0.021168, d = 0.008, e <= 1 (so 2+e^2 <= 3, 2+3e^2 <= 5).  The constant
    is 2.070800465..., and pi times it is below 6.53.  This is only the arithmetic
    after F7/F8, and it assumes e CONSTANT over the turn."""
    a, d, e = A_MAX, D_REM, exact("1")
    two_e2 = 2 + e * e
    two_3e2 = 2 + 3 * e * e
    c_ub = 2 + 2 * a + d * two_e2 + 4 * a * a + 4 * a * d * two_e2 + 2 * d * d * two_3e2
    return c_ub == exact("2022266079/976562500") and pi * c_ub < exact("653/100")


@theorem
def drift_shift_of_the_turn_integral_is_116_lambda():
    """The eccentricity-drift term of the route's turn integral.  u = rho r =
    1 - e(t) cos theta with |e - e0| <= 29 lambda, so u <= v := 1 - e0 cos t +
    29 lambda |cos t|, and the drift shift of int_0^{2 pi} u is
    29 lambda * int_0^{2 pi} |cos t| dt = 29 lambda * 4 = 116 lambda.
    (The moment int_0^{2 pi} |cos t| dt = 4 is the same FTC fact as int |sin| = 4.)"""
    return exact("116/1000") == 29 * LAM * 4


@theorem
def lifted_constant_with_drift_exceeds_6_53_and_is_below_7():
    """The corrected constant.  With the drifting e, u <= v and (u, v >= 0) u^k <= v^k,
    so the drift-augmented moments bound the route's:
        int v   = 2 pi + 116 lambda,
        int v^2 = 2 pi + e0^2 pi + 232 lambda + 841 lambda^2 pi
                <= 3 pi + 232 lambda + 841 lambda^2 pi               (e0 <= 1),
        int v^3 = 2 pi + 3 e0^2 pi + 580 lambda + 2523 lambda^2 pi
                  + (24389*8/3) lambda^3
                <= 5 pi + 580 lambda + 2523 lambda^2 pi + (24389*8/3) lambda^3.
    With x = a + d u <= a + d v < 1/2, dt/dtheta <= u (1 + x + 2 x^2) =
    (1+a+2a^2) u + (d+4ad) u^2 + 2 d^2 u^3, so
        t_m <= (1+a+2a^2) int v + (d+4ad) int v^2 + 2 d^2 int v^3 = 6.6263...
    This is > 6.53 and < 7.  So the constant-e number 6.53 is NOT what this
    computation gives; the honest lifted-clock constant is 6.63, still inside the
    parent's window 7."""
    lam, a, d = LAM, A_MAX, D_REM
    coef_u = 1 + a + 2 * a * a
    coef_u2 = d + 4 * a * d
    coef_u3 = 2 * d * d
    iv = 2 * pi + 116 * lam
    iv2 = 3 * pi + 232 * lam + 841 * lam * lam * pi
    iv3 = 5 * pi + 580 * lam + 2523 * lam * lam * pi + exact("24389") * 8 / 3 * lam**3
    bound = coef_u * iv + coef_u2 * iv2 + coef_u3 * iv3
    return bound > exact("653/100") and bound < exact("7")


# -------------------------------------- the named sorries: the irreducible base


@theorem
def sorry_newton_leibniz_ftc():
    """F1.  If F is C^1 on [a,b] then int_a^b F' = F(b) - F(a); if g is continuous
    then t -> int_a^t g is C^1 with derivative g(t); the integral is additive and
    monotone on non-negative integrands, and the substitution rule holds for a
    strictly increasing C^1 change of variable.  Classical; no source read; not
    expressible in chemlean (no derivative or integral)."""
    return sorry("F1: FTC / Newton-Leibniz rule, variable upper limit, additivity, substitution")


@theorem
def sorry_chain_rule():
    """F2.  If psi is C^1 at t and f is C^1 at psi(t), then (f o psi)' = f'(psi) psi'.
    Its standard corollaries, all used by the route: the elementary derivatives of
    |x|, 1/x, sqrt(x), sin, cos and the angle atan2(Z,X), and the clock conversion
    d/dt = (h/r^2) d/dphi.  (sin and cos are needed for the lift of section 3 and
    for the antiderivatives behind F7.)  Classical; no source read; chemlean has no
    derivative."""
    return sorry("F2: chain rule and its standard corollaries")


@theorem
def sorry_product_rule():
    """F3.  (f g)' = f' g + f g' for C^1 f, g.  Used for q.u, q x u, u x s, rho, X, Z,
    the spin, the eccentricity vector, and (in the F6 core) C = X/e, S = Z/e.
    Classical; no source read; chemlean has no derivative."""
    return sorry("F3: product rule")


@theorem
def sorry_angular_clock_positivity_and_c1_inverse():
    """F5.  If h, r are continuous on [a,b], r >= r_min > 0, h >= h_min > 0, then
    phi_dot = h/r^2 is continuous and >= h_min/r_max^2 > 0.  Hence
    Phi(t) = Phi(a) + int_a^t phi_dot is C^1 and strictly increasing, with a C^1
    inverse, and d/dphi = (r^2/h) d/dt.  The continuity/positivity half is
    elementary; the C^1 inverse is the one-dimensional inverse function theorem
    (reducible to F1 plus the order/continuity facts; see the markdown).  No
    source read; not expressible in chemlean."""
    return sorry("F5: positive continuous angular clock and its C^1 inverse")


@theorem
def sorry_angle_of_one_nonzero_vector():
    """F6'.  For every nonzero (x0, z0) in R^2 there is a real th0 with
    (x0, z0) = |(x0, z0)| (cos th0, sin th0).  This is the one-point angle (atan2 at
    a single vector), the F2 corollary applied at the initial instant.  It is the
    one-point case of F9's polar parametrisation.  No source read; no topology or
    trig existence in chemlean."""
    return sorry("F6': the angle of one nonzero vector exists")


@theorem
def sorry_trigonometric_circle():
    """F9.  sin and cos are the unit-speed arclength parametrisation of the unit
    circle, equivalently the solution of y'' = -y with y(0) = 0, y'(0) = 1; pi is
    half the circumference; and the parametrisation closes up at 2 pi, so
    sin(theta + 2 pi) = sin theta and cos(theta + 2 pi) = cos theta.  The route
    uses: the polar parametrisation (every unit vector is (cos theta, sin theta),
    whose one-point case is F6'), the periodic values sin 2 pi = sin 0 = 0 and
    cos 2 pi = cos 0 = 1 (behind F7), and cos^2 + sin^2 = 1 (behind the lift of
    section 3 and the circle form of F4).  Pythagoras is ALSO a theorem of F1 and
    F2 -- (cos^2 + sin^2)' = 0 by the sin, cos derivatives of F2, so the sum is
    constant, equal to 1 at 0 -- but the definition of sin, cos and the number pi,
    with its closure at 2 pi, are geometry, not calculus, and are not among F1 to
    F3.  No source read; not expressible in chemlean."""
    return sorry("F9: the trigonometric circle (sin, cos, pi, the polar parametrisation)")


@theorem
def sorry_turn_integral_of_u():
    """F7 (i).  int_0^{2 pi} (1 - e cos t) dt = 2 pi for every real e.
    Derived in the markdown and reduced here to the even cos-moments; chemlean has
    no integral, so it is a named sorry here."""
    return sorry("F7 (i): integral of u = 1 - e cos t over a turn is 2 pi")


@theorem
def sorry_turn_integral_of_u_squared():
    """F7 (ii).  int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).
    Derived in the markdown; a named sorry in chemlean."""
    return sorry("F7 (ii): integral of u^2 over a turn is pi (2 + e^2)")


@theorem
def sorry_turn_integral_of_u_cubed():
    """F7 (iii).  int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2).
    Derived in the markdown; a named sorry in chemlean."""
    return sorry("F7 (iii): integral of u^3 over a turn is pi (2 + 3 e^2)")


# Prints:
#
#     h4-k7-clock-osculating-calculus-base: base facts pass; lifted 6.63 with drift; 9 sorries
#
@main
def main():
    print(
        "h4-k7-clock-osculating-calculus-base: base facts pass; lifted 6.63 with drift; 9 sorries"
    )
