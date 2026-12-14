from chemlean import *

# b4-p-parabolic-a4-effective-section-constants
#
# Node P (parabolic), residuals p-parabolic-r8, r9, r10: the three
# p1-effective-section `sorry`s
#   r8  kepler_flow_variation_bounds
#   r9  neighbourhood_segment_in_D_prime     <- DISCHARGED modulo reading join J8
#   r10 transport_estimate_with_B
# with the constants DERIVED, not asserted, and read off the H16 (note 16)
# quadrupole expansion. This program holds every exact algebraic core.
#
# WHAT CHANGED (this attempt). r9 used to rest on the mean value theorem. It no
# longer does. `neighbourhood_segment_in_D_prime` is now a PROVED theorem: the
# difference of the inner energy and of the inner spin along the segment is
# bounded by PURE ALGEBRA from the reverse-triangle inequality for the Euclidean
# norm (`the_reverse_triangle_bounds_the_norm_change`) and the Lagrange identity
# for the cross product (`the_cross_product_norm_is_at_most_the_product`), with
# no mean value theorem and no derivative. r8 and r10 keep a named `sorry`; each
# is now a single, precisely stated general real-analysis principle (a
# generalised Gronwall, and the scalar integration of a differential inequality),
# proved in full by hand in the .md and shown there to be OUTSIDE chemlean's
# rules (chemlean's `gronwall` takes a fixed coefficient only, docs/specs/
# growth.md "What it does not do"; a vector-norm budget is refused, demonstrated
# in the .md section 5).
#
# JOINS BY READING (no program checks them); see the .md, "Joins":
#   J1. Notes 15 and 16 are hand proofs; read in full in this worktree. H16 =
#       note 16. Its quadrupole (tidal-tensor) expansion, sections 3 and 4,
#       supplies the constants 8, 40 and 64.
#   J2. Banach (1938): a symmetric trilinear form attains its norm on the
#       diagonal. Quoted from memory, NOT read. Used only to pass
#       ||D^3(1/r)|| <= 6/r^4; the scalar inequality |15c^3-9c| <= 6 is proved
#       here.
#   J3. Units K = G(m1+m2+m3) = 1 by rescaling time; then G m_k <= 1 and, on
#       the section, m = min(R1,R2) >= 1.
#   J4. Elementary calculus, named per theorem where used: the product rule,
#       the fundamental theorem of calculus for a C^1 map, the Cauchy-Schwarz /
#       reverse-triangle inequality for the Euclidean norm, and the Lagrange
#       identity for the cross product. Of these the reverse triangle and the
#       Lagrange identity are MACHINE-CHECKED here (Parts B1 and B2); only the
#       product rule + FTC remain, and only in the two named `sorry`s.
#   J5. The H16 quadrupole (tidal-tensor) expansion of the third-body forcing,
#       note 16 sections 3 and 4, read and used for the constants 8, 40, 64.
#   J6. The compact family is fixed by (masses, W, sigma, L, H) with eps0 < 0;
#       S0 depends on eps0.
#   J7. The downstream use of these bounds (note 16 sections 3-4, cone, graph)
#       is not re-derived; only the three residual inputs are.
#   J8 (r9). The passage from an actual state to the scalars of Part B:
#       eps(z)-eps(y) = (|u(z)|^2-|u(y)|^2)/2 + kappa(1/r(y)-1/r(z)), h = |q x u|,
#       with |u(z)| <= |u(y)| + |z-y| and |r(z)-r(y)| <= |z-y| (B1). Exact algebra
#       plus this reading step; no program checks the passage from (q, u) to eps, h.
#   J9. The Lip(DPhi) expression in the .md section 2.4 is read from
#       p1-effective-section section 3.4; only the M2 correction is this leaf's.
#   J10 (r10). The .md section 4.2 chain-rule decomposition and the section 4.3
#       integration steps are hand steps inside the named r10 `sorry`.
# No float is used. Every number in this program is exact.


# ---------------------------------------------------------------------------
# Part A. R8. Exact geometry, the operator-norm bound, and the algebra on
# D' = {eps <= -w1, h >= h1}.
# ---------------------------------------------------------------------------


@theorem
def the_inner_energy_is_bounded_below_by_the_squared_spin():
    """eps = |u|^2/2 - kappa/r >= h^2/(2r^2) - kappa/r
    = (h/r - kappa/h)^2/2 - kappa^2/(2h^2) >= -kappa^2/(2h^2). x = 1/r."""
    h, k, x = unknown("h", above=0), unknown("kappa", above=0), unknown("1 over r", above=0)
    with given(h > 0):
        return show(
            h**2 * x**2 / 2 - k * x + k**2 / (2 * h**2) >= 0,
            using=[(h * x - k / h) ** 2 >= 0],
        )


@theorem
def the_periapse_is_at_least_half_the_semilatus_rectum():
    """r_per = p/(1+e) with 0 <= e < 1 gives r_per > p/2, p = h^2/kappa."""
    p, e = unknown("p", above=0), unknown("e", above=0)
    with given(e < 1):
        return show(p / (1 + e) > p / 2)


@theorem
def the_pair_speed_is_bounded_by_the_periapse():
    """|u|^2 = 2(eps + kappa/r) <= 2 kappa/r1 on D' (eps <= 0, r >= r1), so
    |u| <= sqrt(2 kappa/r1) = u1."""
    k, r1, r, eps, u2 = (
        unknown("kappa", above=0),
        unknown("r1", above=0),
        unknown("r", above=0),
        unknown("eps"),
        unknown("|u|^2", above=0),
    )
    with given(
        k > 0,
        r1 > 0,
        r >= r1,
        eps <= 0,
        u2 == 2 * (eps + k / r),
        example=[k == 4, r1 == 1, r == 2, eps == -1, u2 == 2],
    ):
        return show(u2 <= 2 * k / r1)


@theorem
def the_speed_is_bounded_by_the_square_root_of_the_periapse():
    """From |u|^2 <= u1^2 with u1 >= 0 follows |u| <= u1 = sqrt(2 kappa/r1)."""
    u2, u1 = unknown("|u|^2", above=0), unknown("u1", above=0)
    with given(u2 <= u1**2, u1 >= 0, example=[u2 == 1, u1 == 2]):
        return show(sqrt(u2) <= u1)


@theorem
def the_period_is_bounded_by_the_section():
    """Kepler's third law P = 2 pi kappa (-2 eps)^(-3/2) <= P1 =
    2 pi kappa (2 w1)^(-3/2), since -2 eps >= 2 w1."""
    k, s, t, pi, P, P1 = (
        unknown("kappa", above=0),
        unknown("2 w1", above=0),
        unknown("minus 2 eps", above=0),
        unknown("pi", above=0),
        unknown("P", above=0),
        unknown("P1", above=0),
    )
    with given(
        k > 0,
        s > 0,
        t >= s,
        pi > 0,
        P == 2 * pi * k / t**3,
        P1 == 2 * pi * k / s**3,
        example=[k == 1, s == 1, t == 2, pi == 3, P == 3 / 4, P1 == 6],
    ):
        return show(P <= P1)


@theorem
def the_field_is_bounded_by_the_periapse():
    """|F| = |(u, -kappa q/r^3)| <= |u| + kappa/r^2 <= u1 + kappa/r1^2 = Fm."""
    k, r1, r, u, F, Fm, u1 = (
        unknown("kappa", above=0),
        unknown("r1", above=0),
        unknown("r", above=0),
        unknown("|u|", above=0),
        unknown("|F|", above=0),
        unknown("Fm", above=0),
        unknown("u1", above=0),
    )
    with given(
        k > 0,
        r1 > 0,
        r >= r1,
        u <= u1,
        F == u + k / r**2,
        Fm == u1 + k / r1**2,
        example=[k == 1, r1 == 1, r == 2, u == 1, F == 5 / 4, Fm == 3, u1 == 2],
    ):
        return show(F <= Fm)


@theorem
def the_polar_revolution_integral_is_four_pi_kappa_squared_over_h_cubed():
    """The rational core of R8's integral: with p = h^2/kappa,
    (2 kappa/h)(1/p) = 2 kappa^2/h^3, and the angular integral of
    (1 + e cos phi)/p over one revolution is 2 pi/p (Kepler's polar relation,
    textbook). Times 2 pi gives 4 pi kappa^2/h^3."""
    h, k = unknown("h", above=0), unknown("kappa", above=0)
    with given(h > 0, k > 0):
        return show((2 * k / h) * (k / h**2) == 2 * k**2 / h**3)


@theorem
def the_diagonal_of_the_third_derivative_of_one_over_r_is_at_most_six():
    """15 c^3 - 9 c lies in [-6, 6] on [-1, 1]: 6 - 15c^3 + 9c =
    (1-c)(15 c^2 + 15 c + 6) with the quadratic positive (discriminant
    225 - 360 < 0), and oddness gives the other side. This passes
    ||D^3(1/r)|| <= 6/r^4 through J2."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(
            15 * c**3 - 9 * c <= 6,
            using=[
                (1 - c) * (15 * c**2 + 15 * c + 6) == 6 - 15 * c**3 + 9 * c,
                15 * c**2 + 15 * c + 6 > 0,
            ],
        ) and show(
            15 * c**3 - 9 * c >= -6,
            using=[
                (1 + c) * (15 * c**2 - 15 * c + 6) == 6 + 15 * c**3 - 9 * c,
                15 * c**2 - 15 * c + 6 > 0,
            ],
        )


@theorem
def the_tidal_tensor_operator_norm_is_two_kappa_over_r_cubed():
    """R8, machine-checked core. The linearised Kepler field's position block is
    G = -kappa (I - 3 qhat qhat^T)/r^3, so (G a)_i = -kappa (a_i - 3 (q.a) q_i /
    |q|^2)/r^3 and |G a|^2 r^6 = kappa^2 (|a|^2 + 3 (q.a)^2/|q|^2) <= 4 kappa^2
    |a|^2 by Cauchy-Schwarz (the fact |q|^2 |a|^2 >= (q.a)^2, which is the
    Lagrange identity |q x a|^2 >= 0). Hence ||G|| <= 2 kappa/r^3 <= 2 kappa/r1^3.
    The Cauchy-Schwarz step is given here and machine-checked in
    `the_cross_product_norm_is_at_most_the_product`."""
    a1, a2, a3 = (unknown(n) for n in ("a1", "a2", "a3"))
    q1, q2, q3 = (unknown(n) for n in ("q1", "q2", "q3"))
    qq = unknown("|q|^2", above=0)
    kappa = unknown("kappa", above=0)
    r = unknown("r", above=0)
    aa = a1**2 + a2**2 + a3**2
    qa = q1 * a1 + q2 * a2 + q3 * a3
    g1 = -kappa * (a1 - 3 * qa * q1 / qq) / r**3
    g2 = -kappa * (a2 - 3 * qa * q2 / qq) / r**3
    g3 = -kappa * (a3 - 3 * qa * q3 / qq) / r**3
    with given(
        kappa > 0,
        r > 0,
        qq > 0,
        qq == q1**2 + q2**2 + q3**2,
        qq * aa - qa**2 >= 0,
        example=[a1 == 1, a2 == 0, a3 == 0, q1 == 1, q2 == 0, q3 == 0, qq == 1, kappa == 1, r == 1],
    ):
        return show((g1**2 + g2**2 + g3**2) * r**6 <= 4 * kappa**2 * aa)


@theorem
def the_pointwise_variation_norm_grows_at_most_by_the_field_norm():
    """R8, machine-checked core. For one column j = (a,b) of the first variation
    (j' = DF(q) j = (b, G a)) the logarithmic rate of |j|^2 is
    2(a.b) + 2(b.G a) <= (1 + 2 kappa/r^3) |j|^2, using |G a| <= 2 kappa |a|/r^3
    (`the_tidal_tensor_operator_norm_...`), the Cauchy-Schwarz facts a.b <=
    |a||b| and b.(G a) <= |b||G a|, and 2 X Y <= X^2 + Y^2. Here |a|=A, |b|=Bv.
    This is the estimate the (generalised) Gronwall step integrates."""
    ab, bGa, A, Bv, k, r = (
        unknown(n, above=0) for n in ("a dot b", "b dot Ga", "|a|", "|b|", "kappa", "r")
    )
    with given(
        k > 0,
        r > 0,
        ab <= A * Bv,
        bGa <= Bv * (2 * k * A / r**3),
        example=[ab == 1, bGa == 1, A == 1, Bv == 1, k == 1, r == 1],
    ):
        return show(2 * ab + 2 * bGa <= (1 + 2 * k / r**3) * (A**2 + Bv**2))


@theorem
def the_gronwall_exponent_is_the_period_plus_the_polar_integral():
    """R8 exponent. With I = 4 pi kappa^2/h^3, h >= h1 and P <= P1:
    I <= 4 pi kappa^2/h1^3 and P + I <= P1 + 4 pi kappa^2/h1^3. This is the
    exponent E0 of M1 = exp(E0)."""
    k, h, h1, pi, P, P1, polar = (
        unknown("kappa", above=0),
        unknown("h", above=0),
        unknown("h1", above=0),
        unknown("pi", above=0),
        unknown("P", above=0),
        unknown("P1", above=0),
        unknown("polar", above=0),
    )
    with given(
        k > 0,
        h > 0,
        h1 > 0,
        h >= h1,
        pi > 0,
        P <= P1,
        polar == 4 * pi * k**2 / h**3,
        example=[k == 1, h == 2, h1 == 1, pi == 3, P == 1, P1 == 2, polar == 3 / 2],
    ):
        return show(polar <= 4 * pi * k**2 / h1**3) and show(
            P + polar <= P1 + 4 * pi * k**2 / h1**3
        )


@theorem
def the_second_variation_bound_carries_three_factors_of_the_first_variation():
    """R8 corrected. U(t) = D^2 phi_t, U(0) = 0, obeys
    ||U(t)|| <= int_0^t ||Psi(t,s)|| ||D^2F(s)|| ||J(s)||^2 ds with
    ||Psi(t,s)|| <= M1, ||D^2F|| <= L2 and ||J(s)|| <= M1, so three factors
    of M1: M2 = L2 P1 M1^3. The old p1-effective-section M2 = L2 P1 M1^2
    drops the propagator factor and is too small (it is not an upper bound)."""
    M1, L2, P1 = (unknown(n, above=0) for n in ("M1", "L2", "P1"))
    with given(M1 >= 1, L2 > 0, P1 > 0, example=[M1 == 2, L2 == 1, P1 == 1]):
        return show(L2 * P1 * M1**3 >= L2 * P1 * M1**2)


@theorem
def the_period_derivatives_are_the_stated_rational_multiples():
    """R8. With s^2 = 2 w1, P1 = 2 pi kappa/s^3, Pp = 6 pi kappa/s^5 and
    Ppp = 30 pi kappa/s^7 (the derivatives of P in eps), Pp = 3 P1/s^2 and
    Ppp = 5 Pp/s^2. So |dP/d eps| <= Pp and |d^2P/d eps^2| <= Ppp on D'."""
    k, s, pi, P1, Pp, Ppp = (
        unknown("kappa", above=0),
        unknown("s", above=0),
        unknown("pi", above=0),
        unknown("P1", above=0),
        unknown("Pp", above=0),
        unknown("Ppp", above=0),
    )
    with given(
        k > 0,
        s > 0,
        pi > 0,
        P1 == 2 * pi * k / s**3,
        Pp == 6 * pi * k / s**5,
        Ppp == 30 * pi * k / s**7,
        example=[k == 1, s == 1, pi == 3, P1 == 6, Pp == 18, Ppp == 90],
    ):
        return show(Pp == 3 * P1 / s**2) and show(Ppp == 5 * Pp / s**2)


@theorem
def the_frequency_derivative_is_bounded_by_the_spin_floor():
    """R8. |omega'| = 3 sqrt(-2 eps)/(2 pi kappa) <= 3/(2 pi h1), since
    sqrt(-2 eps) <= kappa/h1 (from eps >= -kappa^2/(2 h1^2))."""
    k, h1, t, pi = (
        unknown("kappa", above=0),
        unknown("h1", above=0),
        unknown("sqrt minus 2 eps", above=0),
        unknown("pi", above=0),
    )
    with given(k > 0, h1 > 0, pi > 0, t <= k / h1, example=[k == 1, h1 == 1, t == 1, pi == 3]):
        return show(3 * t / (2 * pi * k) <= 3 / (2 * pi * h1))


@theorem
def the_square_root_of_the_energy_is_bounded_by_the_spin_floor():
    """From eps >= -kappa^2/(2 h1^2) and eps <= 0: sqrt(-2 eps) <= kappa/h1."""
    eps, k, h1 = unknown("eps"), unknown("kappa", above=0), unknown("h1", above=0)
    with given(
        eps >= -(k**2) / (2 * h1**2),
        eps <= 0,
        k > 0,
        h1 > 0,
        example=[eps == -1 / 4, k == 1, h1 == 1],
    ):
        return show(sqrt(-2 * eps) <= k / h1)


# ---------------------------------------------------------------------------
# Part B. R9. The neighbourhood segment in D' -- NOW PROVED, without the mean
# value theorem. B1 and B2 are the elementary norm facts; B3 is the scalar
# algebra for eps and h; B4 bounds the two difference constants by Gm; B5 is
# the assembly.
# ---------------------------------------------------------------------------


# --- B1. The reverse-triangle inequality for the Euclidean norm. ------------


@theorem
def the_reverse_triangle_bounds_the_norm_change():
    """(|w| - |u|)^2 <= |w - u|^2 for vectors in R^3, component form. Expanding
    leaves |w| |u| >= w.u, which is the Lagrange identity |w x u|^2 >= 0. Hence
    | |w| - |u| | <= |w - u|: the norm is 1-Lipschitz. This REPLACES the mean
    value theorem in R9."""
    a1, a2, a3, b1, b2, b3 = (unknown(n) for n in ("u1", "u2", "u3", "w1", "w2", "w3"))
    aa = a1**2 + a2**2 + a3**2
    bb = b1**2 + b2**2 + b3**2
    d1, d2, d3 = b1 - a1, b2 - a2, b3 - a3
    dd = d1**2 + d2**2 + d3**2
    with given(
        dd > 0, aa > 0, bb > 0, example=[a1 == 1, a2 == 0, a3 == 0, b1 == 2, b2 == 0, b3 == 0]
    ):
        return show((sqrt(bb) - sqrt(aa)) ** 2 <= dd)


@theorem
def the_speed_change_is_at_most_the_state_change():
    """|w| <= |u| + |w - u| in component form: the triangle inequality, the
    direction of B1 that bounds |u(z)| by |u(y)| + |z - y|. Written with the
    squared norms, so no root appears in the hypothesis."""
    a1, a2, a3, b1, b2, b3 = (unknown(n) for n in ("u1", "u2", "u3", "w1", "w2", "w3"))
    aa = a1**2 + a2**2 + a3**2
    bb = b1**2 + b2**2 + b3**2
    d1, d2, d3 = b1 - a1, b2 - a2, b3 - a3
    dd = d1**2 + d2**2 + d3**2
    return show(sqrt(bb) <= sqrt(aa) + sqrt(dd))


# --- B2. The cross-product norm. --------------------------------------------


@theorem
def the_cross_product_norm_is_at_most_the_product():
    """|a x b| <= |a| |b| in component form: the Lagrange identity
    |a|^2 |b|^2 - |a x b|^2 = (a.b)^2 >= 0, then take roots. Machine-checked."""
    a1, a2, a3, b1, b2, b3 = (unknown(n) for n in ("a1", "a2", "a3", "b1", "b2", "b3"))
    c1 = a2 * b3 - a3 * b2
    c2 = a3 * b1 - a1 * b3
    c3 = a1 * b2 - a2 * b1
    aa = a1**2 + a2**2 + a3**2
    bb = b1**2 + b2**2 + b3**2
    with given(aa > 0, bb > 0, example=[a1 == 1, a2 == 0, a3 == 0, b1 == 1, b2 == 0, b3 == 0]):
        return show(sqrt(c1**2 + c2**2 + c3**2) <= sqrt(aa) * sqrt(bb))


@theorem
def a_cross_product_with_one_short_factor_is_small():
    """|q' x du| <= Qm rho given |q'| <= Qm and |du| <= rho (component form),
    the spin half of the difference bound. Uses B2 and monotonicity of sqrt."""
    q1, q2, q3 = (unknown(n) for n in ("q1", "q2", "q3"))
    d1, d2, d3 = (unknown(n) for n in ("du1", "du2", "du3"))
    Qm = unknown("Qm", above=0)
    rho = unknown("rho", above=0)
    qq = q1**2 + q2**2 + q3**2
    dd = d1**2 + d2**2 + d3**2
    c1 = q2 * d3 - q3 * d2
    c2 = q3 * d1 - q1 * d3
    c3 = q1 * d2 - q2 * d1
    with given(
        Qm > 0,
        rho > 0,
        qq <= Qm**2,
        dd <= rho**2,
        example=[q1 == 1, q2 == 0, q3 == 0, d1 == 1, d2 == 0, d3 == 0, Qm == 1, rho == 1],
    ):
        return show(
            sqrt(c1**2 + c2**2 + c3**2) <= Qm * rho, using=[qq * dd - (c1**2 + c2**2 + c3**2) >= 0]
        )


# --- B3. The scalar algebra for the two differences. ------------------------


@theorem
def the_speed_squared_growth_is_bounded():
    """(b^2 - a^2)/2 <= rho (u1 + rho/2) when a <= u1 and b <= a + rho. The
    kinetic half of the energy difference: b <= a + rho is B1, and the rest is
    exact algebra."""
    a, b, u1, rho = (unknown(n, above=0) for n in ("a", "b", "u1", "rho"))
    with given(u1 > 0, rho > 0, a <= u1, b <= a + rho, example=[a == 1, b == 1, u1 == 2, rho == 1]):
        return show((b**2 - a**2) / 2 <= rho * (u1 + rho / 2))


@theorem
def the_reciprocal_difference_is_bounded():
    """kappa (1/R - 1/R2) <= 2 kappa rho / r1^2 when R >= r1, R2 >= r1/2 and
    R2 - R <= rho. The potential half of the energy difference: on the segment
    r >= r1/2, and |r(z) - r(y)| <= |z - y| <= rho is B1 for the position."""
    R, R2, r1, rho, k = (unknown(n, above=0) for n in ("R", "R2", "r1", "rho", "kappa"))
    with given(
        k > 0,
        r1 > 0,
        rho > 0,
        R >= r1,
        R2 >= r1 / 2,
        R2 - R <= rho,
        example=[R == 2, R2 == 2, r1 == 1, rho == 1, k == 1],
    ):
        return show(k * (1 / R - 1 / R2) <= 2 * k * rho / r1**2)


@theorem
def the_energy_difference_is_bounded_by_the_gradient_constant():
    """eps(z) - eps(y) <= rho (u1 + rho/2) + 2 kappa rho/r1^2, with
    |u(y)| <= u1, |u(z)| <= |u(y)| + rho, r(y) >= r1, r(z) >= r1/2,
    r(z) - r(y) <= rho. The two halves are B3a and B3b; this assembles them.
    Compare the old MVT route: there the same conclusion came from a gradient
    bound, |grad eps| <= Gm, with the MVT. Here it comes from algebra."""
    a, b, u1, rho, R, R2, r1, k = (
        unknown(n, above=0) for n in ("a", "b", "u1", "rho", "R", "R2", "r1", "kappa")
    )
    with given(
        k > 0,
        r1 > 0,
        rho > 0,
        u1 > 0,
        a <= u1,
        b <= a + rho,
        R >= r1,
        R2 >= r1 / 2,
        R2 - R <= rho,
        example=[a == 1, b == 1, u1 == 2, rho == 1, R == 2, R2 == 2, r1 == 1, k == 1],
    ):
        return show(
            (b**2 - a**2) / 2 + k * (1 / R - 1 / R2) <= rho * (u1 + rho / 2) + 2 * k * rho / r1**2,
            using=[(b - a) * (b + a) == b**2 - a**2],
        )


@theorem
def the_spin_difference_is_bounded_by_the_gradient_constant():
    """h(z) - h(y) <= rho (Qm + u1), from |q' x du| <= Qm rho and |dq x u| <=
    rho u1 (both B2 with a norm bound) and the exact identity
    q' x u' - q x u = q' x (u' - u) + (q' - q) x u."""
    Qm, u1, rho, h, h2 = (unknown(n, above=0) for n in ("Qm", "u1", "rho", "h", "h2"))
    qp_du, dq_u = (unknown(n, above=0) for n in ("|q' x du|", "|dq x u|"))
    with given(
        Qm > 0,
        u1 > 0,
        rho > 0,
        h2 >= h - (qp_du + dq_u),
        qp_du <= Qm * rho,
        dq_u <= rho * u1,
        example=[Qm == 1, u1 == 1, rho == 1, h == 1, h2 == 1, qp_du == 1, dq_u == 1],
    ):
        return show(h - h2 <= rho * (Qm + u1))


# --- B4. The two difference constants fit inside Gm. ------------------------


@theorem
def the_two_difference_constants_fit_inside_Gm():
    """Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1 bounds both the energy
    difference constant u1 + rho/2 + 2 kappa/r1^2 and the spin difference
    constant Qm + u1, where Qm = r_max + r1/2 bounds |q| on the segment and
    rho <= r1/2. This is the algebraic spine of R9."""
    k, r1, u1, rmax, Gm, rho, Qm = (
        unknown(n, above=0) for n in ("kappa", "r1", "u1", "r_max", "Gm", "rho", "Qm")
    )
    with given(
        k > 0,
        r1 > 0,
        u1 > 0,
        Gm == 4 * k / r1**2 + rmax + 2 * u1 + r1 + 1,
        Qm == rmax + r1 / 2,
        rho <= r1 / 2,
        example=[
            k == 1,
            r1 == 1,
            u1 == 2,
            rmax == 1,
            Gm == 4 + 1 + 4 + 1 + 1,
            rho == 1 / 2,
            Qm == 3 / 2,
        ],
    ):
        return show(u1 + rho / 2 + 2 * k / r1**2 <= Gm) and show(Qm + u1 <= Gm)


# --- B5. The segment lies in D'. --------------------------------------------


@theorem
def the_gradient_of_the_inner_energy_is_bounded_on_the_ball():
    """The ball around D has r >= r1/2 and |u| <= u1 + r1/2, so
    |grad eps| <= kappa/r^2 + |u| <= 4 kappa/r1^2 + u1 + r1/2. Kept for the
    inhabitant's reading; R9 no longer needs it."""
    k, r1, r, u, u1, geps = (
        unknown("kappa", above=0),
        unknown("r1", above=0),
        unknown("r", above=0),
        unknown("|u|", above=0),
        unknown("u1", above=0),
        unknown("|grad eps|", above=0),
    )
    with given(
        k > 0,
        r1 > 0,
        r >= r1 / 2,
        u <= u1 + r1 / 2,
        geps == k / r**2 + u,
        example=[k == 1, r1 == 2, r == 1, u == 2, u1 == 1, geps == 3],
    ):
        return show(geps <= 4 * k / r1**2 + u1 + r1 / 2)


@theorem
def the_gradient_of_the_spin_is_bounded_on_the_ball():
    """The ball around D has |q| <= r_max + r1/2 and |u| <= u1 + r1/2, so
    |grad h| <= |q| + |u| <= r_max + u1 + r1. Kept for the inhabitant's reading."""
    rmax, r1, q, u, u1, gh = (
        unknown("r_max", above=0),
        unknown("r1", above=0),
        unknown("|q|", above=0),
        unknown("|u|", above=0),
        unknown("u1", above=0),
        unknown("|grad h|", above=0),
    )
    with given(
        rmax > 0,
        r1 > 0,
        q <= rmax + r1 / 2,
        u <= u1 + r1 / 2,
        gh == q + u,
        example=[rmax == 1, r1 == 2, q == 2, u == 2, u1 == 1, gh == 4],
    ):
        return show(gh <= rmax + u1 + r1)


@theorem
def the_neighbourhood_radius_is_positive():
    """rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm) > 0 for positive data."""
    r1, w0, h0, Gm = (unknown(n, above=0) for n in ("r1", "w0", "h0", "Gm"))
    with given(r1 > 0, w0 > 0, h0 > 0, Gm > 0, example=[r1 == 2, w0 == 1, h0 == 2, Gm == 1]):
        return show(min(r1 / 2, (w0 / 2) / Gm, (h0 / 2) / Gm) > 0)


@theorem
def the_segment_lies_in_D_prime():
    """R9, assembled and NO mean value theorem. Let y, y' be states of
    D = {eps <= -w0, h >= h0} with |y - y'| < rho, rho = min(r1/2, (w0/2)/Gm,
    (h0/2)/Gm), Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1, |u(y)| <= u1,
    r(y) >= r1. Every point z of the segment is within |z - y| < rho, so:
      * r(z) >= r1/2, |u(z)| <= u1 + rho, |q(z)| <= Qm = r_max + r1/2
        (B1 for the position and the speed);
      * eps(z) - eps(y) <= rho (u1 + rho/2) + 2 kappa rho/r1^2 <= Gm rho
        (B3 assembled, B4);
      * h(y) - h(z) <= rho (Qm + u1) <= Gm rho (B2, B3, B4);
    so eps(z) <= -w0 + w0/2 = -w1 and h(z) >= h0 - h0/2 = h1. This is the
    residual r9, formerly a `sorry` resting on the MVT."""
    eps0, eps1, hbase, hz = (unknown(n) for n in ("eps y", "eps z", "h y", "h z"))
    u1, r1, rmax, Gm, rho, w0, h0, k = (
        unknown(n, above=0) for n in ("u1", "r1", "r_max", "Gm", "rho", "w0", "h0", "kappa")
    )
    with given(
        k > 0,
        u1 > 0,
        r1 > 0,
        Gm > 0,
        rho > 0,
        w0 > 0,
        h0 > 0,
        Gm == 4 * k / r1**2 + rmax + 2 * u1 + r1 + 1,
        rho <= r1 / 2,
        Gm * rho <= w0 / 2,
        Gm * rho <= h0 / 2,
        eps0 <= -w0,
        hbase >= h0,
        eps1 - eps0 <= rho * (u1 + rho / 2) + 2 * k * rho / r1**2,
        hbase - hz <= rho * (rmax + r1 / 2 + u1),
        example=[
            eps0 == -9,
            eps1 == -65 / 8,
            hbase == 9,
            hz == 7,
            u1 == 1,
            r1 == 2,
            rmax == 2,
            Gm == 8,
            rho == 1 / 2,
            w0 == 8,
            h0 == 8,
            k == 1,
        ],
    ):
        return show(eps1 <= -w0 / 2) and show(hz >= h0 / 2)


@theorem
def the_segment_endpoint_stays_in_the_margin():
    """The scalar core of B5, recorded on its own: if eps <= -w0 and
    eps' <= eps + Gm rho with Gm rho <= w0/2, then eps' <= -w0/2; and if
    h >= h0 and h' >= h - Gm rho with Gm rho <= h0/2, then h' >= h0/2."""
    e, ep = unknown("eps"), unknown("eps2")
    h, hp = unknown("h", above=0), unknown("h2", above=0)
    Gm, rho, w0, h0 = (unknown(n, above=0) for n in ("Gm", "rho", "w0", "h0"))
    with given(
        e <= -w0,
        ep <= e + Gm * rho,
        Gm * rho <= w0 / 2,
        h >= h0,
        hp >= h - Gm * rho,
        Gm * rho <= h0 / 2,
        example=[e == -4, ep == -3, h == 4, hp == 3, Gm == 1, rho == 1, w0 == 2, h0 == 2],
    ):
        return show(ep <= -w0 / 2) and show(hp >= h0 / 2)


@theorem
def the_near_pair_lipschitz_term_fits_in_B():
    """For |y-y'| <= rho the DPhi Lipschitz bound gives
    |DPhi(y)-DPhi(y')| |T_1| <= Lip(DPhi) dist |T_1| <= B dist |T_1|, since
    B >= B0 >= Lip(DPhi) and dist >= 0."""
    B0, B, rho, dist, Lip = (unknown(n, above=0) for n in ("B0", "B", "rho", "dist", "Lip"))
    with given(
        rho > 0,
        B >= B0,
        B >= Lip,
        dist <= rho,
        dist >= 0,
        example=[B0 == 1, B == 4, rho == 1, dist == 1, Lip == 1],
    ):
        return show(Lip * dist <= B * dist)


@theorem
def the_far_pair_lipschitz_term_fits_in_B():
    """For dist >= rho, |DPhi(y)-DPhi(y')| <= 2 sup|DPhi| <= 2 B0 and
    2 B0 <= (2 B0/rho) dist <= B dist, since B rho >= 2 B0 and dist >= rho > 0.
    This is the entry the earlier leaf had as 2 sup|Phi|/rho (state, not
    differential); the honest entry is 2 B0/rho."""
    B0, B, rho, dist = (unknown(n, above=0) for n in ("B0", "B", "rho", "dist"))
    with given(
        rho > 0,
        B * rho >= 2 * B0,
        dist >= rho,
        example=[B0 == 1, B == 4, rho == 1, dist == 1],
    ):
        return show(2 * B0 <= B * dist)


@theorem
def the_ball_keeps_the_pair_away_from_collision():
    """On the r1/2-ball around D, |q| >= r1/2 (since |q0| >= r1 on D and
    |q - q0| <= r1/2), so r >= r1/2 and the non-collision hypothesis holds."""
    r1, q, q0 = (unknown(n, above=0) for n in ("r1", "q", "q0"))
    with given(r1 > 0, q0 >= r1, abs(q - q0) <= r1 / 2, example=[r1 == 2, q0 == 2, q == 2]):
        return show(q >= r1 / 2)


# ---------------------------------------------------------------------------
# Part C. R10. The H16 quadrupole expansion and the transport estimate.
# ---------------------------------------------------------------------------


@theorem
def the_tidal_tensor_has_operator_norm_two():
    """The quadrupole (tidal) tensor 3 l l^T - I has eigenvalues 2, -1, -1,
    so its operator norm is 2; in a diagonal direction c it is |3c^2 - 1|,
    which lies in [1, 2] on [-1, 1]. This is the 2/|X|^3 of H16 section 3."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(3 * c**2 - 1 <= 2) and show(3 * c**2 - 1 >= -2)


@theorem
def the_quadrupole_tidal_force_is_bounded_by_eight_over_m_squared():
    """H16 section 3, read off the quadrupole: T = G m_k(X1/|X1|^3 -
    X2/|X2|^3), and |Xi| >= m/2, so |T| <= G m_k(4/m^2 + 4/m^2) <= 8/m^2
    (G m_k <= 1)."""
    x1, x2, m, Gmk, T = (
        unknown("|X1|", above=0),
        unknown("|X2|", above=0),
        unknown("m", above=0),
        unknown("G m_k", above=0),
        unknown("|T|", above=0),
    )
    with given(
        x1 >= m / 2,
        x2 >= m / 2,
        m >= 1,
        Gmk <= 1,
        T == Gmk * (1 / x1**2 + 1 / x2**2),
        example=[x1 == 1, x2 == 1, m == 2, Gmk == 1, T == 2],
    ):
        return show(T <= 8 / m**2)


@theorem
def the_quadrupole_derivative_is_bounded_by_forty():
    """H16 section 3, read off the quadrupole: |D(X/|X|^3)| <= 2/|X|^3, the
    two ends move by at most 5z/4 + D each, and there are two bodies, so
    |Delta T| <= G m_k * 2 * (2/|X|^3) * (5z/4 + D) <= 40(z+D)/m^2 using
    |X| >= m/2, m >= 1, G m_k <= 1."""
    x, m, Gmk, z, D, dT = (
        unknown("|X|", above=0),
        unknown("m", above=0),
        unknown("G m_k", above=0),
        unknown("z", above=0),
        unknown("D", above=0),
        unknown("|Delta T|", above=0),
    )
    with given(
        x >= m / 2,
        m >= 1,
        Gmk <= 1,
        dT == Gmk * 2 * (2 / x**3) * (5 * z / 4 + D),
        example=[x == 1, m == 2, Gmk == 1, z == 1, D == 1, dT == 9],
    ):
        return show(dT <= 40 * (z + D) / m**2)


@theorem
def the_energy_difference_is_bounded_by_five_J():
    """H16 section 3. The total-energy difference per unit f is at most
    2w0/sqrt(S) + 15w/(4 sqrt(S)) + (5z+4D)/m^2; with J = max(1, f/n) this
    gives |Delta eps| <= 5 J[(w0+w)/sqrt(S) + (z+D)/m^2] (2 + 15/4 <= 5 and
    5z+4D <= 5(z+D))."""
    w0, w, z, D, m, rt, J, deps = (
        unknown("w0", above=0),
        unknown("w", above=0),
        unknown("z", above=0),
        unknown("D", above=0),
        unknown("m", above=0),
        unknown("sqrt S", above=0),
        unknown("J", above=0),
        unknown("|Delta eps|", above=0),
    )
    with given(
        rt > 0,
        m > 0,
        J >= 1,
        deps <= J * (2 * w0 / rt + 15 * w / (4 * rt) + (5 * z + 4 * D) / m**2),
        example=[w0 == 1, w == 1, z == 1, D == 1, m == 2, rt == 10, J == 2, deps == 1],
    ):
        return show(deps <= 5 * J * ((w0 + w) / rt + (z + D) / m**2))


@theorem
def the_transport_derivative_is_bounded_by_C():
    """H16 section 3. Along the moving angle the difference derivative is at
    most B^2|Delta eps| + B d|T1| + B|Delta T| <= C[(w0+w)/sqrt(S) +
    (z+D)/m^2] with C = 64 J B^2. The quadrupole constants 8 and 40 enter;
    5 + 48 <= 64 closes the combination."""
    w0, w, z, D, d, m, rt, J, B, deps, T1, dT, C = (
        unknown(n, above=0)
        for n in (
            "w0",
            "w",
            "z",
            "D",
            "d",
            "m",
            "sqrt S",
            "J",
            "B",
            "|Delta eps|",
            "|T1|",
            "|Delta T|",
            "C",
        )
    )
    with given(
        rt > 0,
        m > 0,
        B >= 1,
        J >= 1,
        d <= D,
        C == 64 * J * B**2,
        deps <= 5 * J * ((w0 + w) / rt + (z + D) / m**2),
        T1 <= 8 / m**2,
        dT <= 40 * (z + D) / m**2,
        example=[
            w0 == 1,
            w == 1,
            z == 1,
            D == 1,
            d == 1,
            m == 2,
            rt == 10,
            J == 1,
            B == 1,
            deps == 1,
            T1 == 1,
            dT == 1,
            C == 64,
        ],
    ):
        return show(B**2 * deps + B * d * T1 + B * dT <= C * ((w0 + w) / rt + (z + D) / m**2))


@theorem
def the_transport_integral_closes():
    """H16 section 3. Integrating the pointwise bound with
    w0 t <= 2z, int w ds <= z and int ds/m^2 <= 8/sqrt(S) gives
    D <= C[3z + 8(z+D)]/sqrt(S)."""
    z, D, C, rt, w0, t, W, budget = (
        unknown(n, above=0) for n in ("z", "D", "C", "sqrt S", "w0", "t", "W", "budget")
    )
    with given(
        rt > 0,
        C > 0,
        w0 * t <= 2 * z,
        W <= z,
        budget <= 8 / rt,
        D <= C * ((w0 * t + W) / rt + (z + D) * budget),
        example=[
            z == 1,
            D == 1 / 100,
            C == 1,
            rt == 100,
            w0 == 1,
            t == 1,
            W == 1,
            budget == 1 / 100,
        ],
    ):
        return show(D <= C * (3 * z + 8 * (z + D)) / rt)


@theorem
def the_transport_inequality_closes_for_a_large_section():
    """R10 closing step: D <= c(3z + 8(z+D)) with c = C/sqrt(S) <= 1/20000
    gives D <= z/1000. D(1-8c) <= 11 c z and 1 - 8c >= 99/100."""
    D, z, c = (unknown(n, above=0) for n in ("D", "z", "C over sqrt S"))
    with given(
        c <= 1 / 20000,
        D <= c * (3 * z + 8 * (z + D)),
        example=[D == 1, z == 100000, c == 1 / 30000],
    ):
        return show(D <= z / 1000, using=[D * (1 - 8 * c) <= 11 * c * z, 1 - 8 * c >= 99 / 100])


# ---------------------------------------------------------------------------
# Part D. Where B is polynomial in the data and where it is exponential.
# ---------------------------------------------------------------------------


@theorem
def B_is_between_the_first_and_third_power_of_the_gronwall_factor():
    """Every entry of the max defining B is a fixed rational function of
    (kappa, w1, h1) except M1 and M2 = L2 P1 M1^3. Hence, with C_alg the
    rational factor, M1 <= B <= C_alg M1^3, so log B = Theta(kappa^2/h1^3)
    as h1 -> 0: B is polynomial in the data height except for the single
    exponential factor exp(P1 + 4 pi kappa^2/h1^3)."""
    M1, B, Calg = (unknown(n, above=0) for n in ("M1", "B", "C_alg"))
    with given(
        M1 >= 1, Calg >= 1, B >= M1, B <= Calg * M1**3, example=[M1 == 2, B == 10, Calg == 2]
    ):
        return show(M1 <= B) and show(B <= Calg * M1**3)


@theorem
def the_part_two_spin_floor_gives_the_exponent_16384():
    """In Part 2, sigma = n sqrt(kappa d)/4 gives h1 = sqrt(kappa d)/16, so
    4 pi kappa^2/h1^3 = 16384 pi sqrt(kappa)/d^(3/2). With u = sqrt(kappa),
    v = sqrt(d): 4 pi u^4 * 4096/(u^3 v^3) = 16384 pi u/v^3."""
    u, v, pi = (unknown(n, above=0) for n in ("sqrt kappa", "sqrt d", "pi"))
    with given(u > 0, v > 0, pi > 0, example=[u == 1, v == 1, pi == 3]):
        return show(4 * pi * u**4 * 4096 / (u**3 * v**3) == 16384 * pi * u / v**3)


@theorem
def the_note_15_family_exponent_is_768_pi_sqrt_six_over_nine():
    """In K = 1 units the note 15 pair has kappa' = 2/3 and h1' = 1/(2 sqrt 6),
    so 4 pi kappa'^2/h1'^3 = (16 pi/9)(2 sqrt 6)^3 = 768 pi sqrt 6/9. Only
    the exact rational part is checked here; sqrt 6 = 2.449... is by reading."""
    return 2**3 * 6 == 48 and 4 * (2 / 3) ** 2 * 48 == 768 / 9


@theorem
def the_generic_threshold_is_far_above_the_special_family_threshold():
    """Size. With pi > 314/100 and sqrt 6 > 2449/1000 the exponent is
    > 656; then B^4 >= exp(4*656) > 2^2624 > 10^780. Only the exact integer
    parts are checked; the rescaling is by reading (J3)."""
    return 2**2624 > 10**780 and 768 * 314 * 2449 > 656 * 9 * 100 * 1000 and 2449**2 < 6 * 1000**2


# ---------------------------------------------------------------------------
# Part E. The two remaining real-analysis steps, named `sorry`. Each is a
# single general principle, proved in full by hand in the .md, and shown there
# to be outside chemlean's rules.
# ---------------------------------------------------------------------------


@theorem
def kepler_flow_variation_bounds():
    """R8. The constants are derived above: on D', eps >= -kappa^2/(2h1^2),
    r >= r1, |u| <= u1, P <= P1, |F| <= Fm, the polar integral is
    4 pi kappa^2/h^3, ||G|| <= 2 kappa/r^3 (machine-checked), the pointwise
    variation inequality is machine-checked, the third-derivative diagonal is
    at most 6, and the second variation carries three factors of M1.

    The one remaining step is a GENERALISED GRONWALL: from |J(t)|' <= L(t)|J(t)|
    with L(t) = 1 + 2 kappa/r(t)^3 and |J(0)| = 1, conclude
    |J(t)| <= exp(int_0^t L) <= M1 = exp(P1 + 4 pi kappa^2/h1^3), PROVED BY HAND
    in the .md (integrating factor), and from U' = DF U + D^2F[J,J] the same for
    ||U|| <= M2 = L2 P1 M1^3.

    It is a named `sorry` because chemlean cannot check it: its `gronwall`
    (docs/specs/growth.md) takes a FIXED coefficient K, and this K(t) is a
    function of the moving state r(t); and the moving object is a 6x6 matrix,
    not a scalar formula. With the crude constant bound L = 1 + 2 kappa/r1^3
    chemlean can state a DIFFERENT theorem with the exponent L*P1, not the
    integrated exponent P1 + 4 pi kappa^2/h1^3."""
    return sorry("kepler_flow_variation_bounds")


@theorem
def transport_estimate_with_B():
    """R10. The quadrupole constants 8, 40 and 64, the derivative bound
    B^2|Delta eps| + B d|T1| + B|Delta T| <= C[...], the integration and the
    closing scalar are derived above.

    The one remaining step is the SCALAR INTEGRATION of a differential
    inequality: from |d/dt Delta U(theta,t)| <= Q(t) for every theta, with
    Delta U(theta,0) = 0 and Q independent of theta, conclude
    sup_theta |Delta U(theta,t)| <= int_0^t Q, PROVED BY HAND in the .md
    (fundamental theorem of calculus, then the supremum of an angle-independent
    bound). It is a named `sorry` because chemlean cannot check it: the moving
    object Delta U is vector-valued, and the rate of its norm needs the
    Cauchy-Schwarz inequality between the solution and its rate, which the
    prover's polynomial search does not close (demonstrated in the .md)."""
    return sorry("transport_estimate_with_B")
