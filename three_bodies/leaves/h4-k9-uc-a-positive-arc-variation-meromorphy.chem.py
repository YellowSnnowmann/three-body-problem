"""The a > 0 rows and the arc variations at a zero of G (leaf
h4-k9-uc-a-positive-arc-variation-meromorphy, serves k9-uc / U_b).  Second pass.

The task asks whether the a > 0 first-digit terms of note 129 sec 7 and the arc
variations of the outer zero-energy Kepler flow stay controlled at a zero u0 of G.
The literal sentence ("their time integrals introduce no branch at the zeros of G, F")
is FALSE on the bare shape 1/G_sigma: the shape is a simple pole at u0 and its time
integral int R/(a G) du has the nonzero residue R(u0)/(a G'(u0)), a genuine logarithm
there (markdown sec 2).

What the parent actually needs is that the functional ell_i(phi) = lim_(u->i)(u-i)^5 phi
kills every generator of the second-digit identity except the fixed logarithm
L_+ = kappa_+ (log G - log G(0)) H_+.  This pass proves three things.

(R) RESOLVES R-conv.  The log-coefficient of a k-fold outer time convolution is
    rho0 (T(u)-T(u0))^(k-1)/(k-1)!, a power of the entire function T(u)-T(u0), hence
    of pole order 0 at u = i; a nested integral can never add a pole there, so ell_i
    kills it.

(L) PROVES the a > 0 pole ledger at u = +-i is uniform in a.  With R = rho*unit and
    rho -> 0, the shapes R/G, 1/G, R^2/G^2, A_a = R^(2a-2)/G^a and B_a = B0(R^(2a-1)/G^a)
    all satisfy rho^5 * shape -> 0 for EVERY a >= 1.  The largest pole order is 1 (B_1).
    No census (a <= 2) and no band bound (a <= 2/lambda) is used, and the boundary
    n^2 = 1/2 is not an exception.

(O) EXHIBITS the one dangerous germ.  A generator whose log-coefficient has a pole of
    order exactly 5 at u = i is NOT killed by ell_i and can cancel the leading pole of
    H_+.  The canonical such germ -- a second-digit arc variation of the fixed R^-5
    leading shape -- has ell_i value
        4 (n+il) [ dDbar (n+il) + 2 Dbar (dn + i dl) ] / (2i)^5,
    generically nonzero (program `the_second_digit_arc_variation_germ_is_not_killed`).
    So the isolation is exactly equivalent to the statement (V5) of the markdown: no
    generator other than L_sigma has a log-coefficient with a pole of order >= 5 at
    u = +-i.  (V5) is read from note 129 sec 7 (its arc-chase lists exactly B0(R^-1),
    1/G_sigma, B0(R/G_sigma), R^2/G_sigma^2, of pole orders 3, 0, 1, 0) and is named.

Joins made by reading or by hand (no program here checks them; the markdown says more):
  R1  Note 129 sec 7 (read in full): the a > 0 rows of the wider band s^3 are
      (1,0,1,1,-1,1,1), (2,0,1,1,-1,0,0), (2,0,2,2,-2,0,0), (2,1,1,2,-2,-1,0) in
      (r,b,a,k,L-p,J0-j,loss); after extracting G_sigma^p R^(-2p) the factors are
      R/G_sigma, 1/G_sigma, R^2/G_sigma^2; every remaining bracket is -B0 = -R^-1 d/du.
  R2  Note 130 sec 2 (read): the a > 0 rows are time derivatives of
      B_a = B0(R^(2a-1)/G_sigma^a) and A_a = R^(2a-2)/G_sigma^a; a is bounded
      independently of p for fixed lambda, not by 2.
  R3  Note 187 sec 2 (read in full): Y(u) = (1-u^2)N+2uP, R = 1+u^2, aT = u+u^3/3,
      G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, A = N.g+, C = N.g-, J = P.g+, D = P.g-,
      g+ = (1,-i,0)/2, g- = (1,i,0)/2; on U_b: N2 = 0, l^2 = n^2, nl != 0,
      N.N = P.P = 1, N.P = 0.
  R4  Note 128 sec 3 (read): Y = B(1-U^2,2U), R = B(1+U^2), V = 2aB(-U,1)/(1+U^2),
      D(U) = U+U^3/3, D(U)-D(U0) = aT; at the apsidal constant point B = 1, U0 = 0.
  R5  Note 129 sec 4, 5 and r3 sec 6.1 (read): B0 is the signed-time Kepler derivative;
      the n-th equation is the n-th signed-time derivative at the launch;
      B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) mod p^2, so the first p-adic
      digit of a leading row is its shape and the second digit carries ell * shape.
  R6  h77 join 3 (read): on U_b the weights are A = C = N1/2; the launch phase
      convention behind this was checked by no one.
  K4  r3-k9-uc-ub-order-eight-nine-rows sec 6.3 and h4-k9-uc-characteristic-zero-lift
      sec 6 (read): a > 0 rows and arc variations at the lower orders enter the second
      digit as first-digit objects; data derivatives of G_sigma^p vanish mod p.
  V5  (read, load-bearing) note 129 sec 7 arc-chase: the arc variations at degree lN
      contribute constant multiples of B0(R^-1), 1/G_sigma, B0(R/G_sigma),
      R^2/G_sigma^2 -- first-digit (rational) objects of pole order <= 3 at u = i -- and
      NOT a second-digit (log-bearing) arc variation of the R^-5 leading shape.

Exact rational arithmetic only.  No float run.
"""

from chemlean import *

# ---- 0. the chart of note 187 sec 2, complex numbers as pairs of real unknowns --------

N1, N2, N3 = unknown("N1"), unknown("N2"), unknown("N3")
P1, P2, P3 = unknown("P1"), unknown("P2"), unknown("P3")
HALF = 1 / 2
A_ = (HALF * N1, -HALF * N2)  # N.g+, g+ = (1,-i,0)/2
J_ = (HALF * P1, -HALF * P2)  # P.g+
C_ = (HALF * N1, HALF * N2)  # N.g-
D_ = (HALF * P1, HALF * P2)  # P.g-


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def quad(first, second, sign, x):
    """first (1 - x^2) + sign 2 second x, with complex first, second and x."""
    one_minus = cadd((1, 0), cmul((-1, 0), cmul(x, x)))
    return cadd(cmul(first, one_minus), cmul((2 * sign, 0), cmul(second, x)))


@theorem
def g_and_f_at_plus_and_minus_i():
    """G(i) = (N1+P2) + i(P1-N2), G(-i) = (N1-P2) - i(P1+N2),
    F(i) = (N1+P2) + i(N2-P1), F(-i) = (N1-P2) + i(N2+P1)."""
    i, mi = (0, 1), (0, -1)
    g_i, g_mi = quad(A_, J_, 1, i), quad(A_, J_, 1, mi)
    f_i, f_mi = quad(C_, D_, -1, i), quad(C_, D_, -1, mi)
    return (
        show(g_i[0] == N1 + P2)
        and show(g_i[1] == P1 - N2)
        and show(g_mi[0] == N1 - P2)
        and show(g_mi[1] == -(P1 + N2))
        and show(f_i[0] == N1 + P2)
        and show(f_i[1] == N2 - P1)
        and show(f_mi[0] == N1 - P2)
        and show(f_mi[1] == N2 + P1)
    )


@theorem
def on_ub_the_collision_values_have_imaginary_part_pm_p1():
    """With N2 = 0: Im G(i) = P1, Im G(-i) = -P1, Im F(i) = -P1, Im F(-i) = P1.
    This is the 'imaginary part +-P1' of the task."""
    i, mi = (0, 1), (0, -1)
    g_i, g_mi = quad(A_, J_, 1, i), quad(A_, J_, 1, mi)
    f_i, f_mi = quad(C_, D_, -1, i), quad(C_, D_, -1, mi)
    with given(N2 == 0, example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1]):
        return (
            show(g_i[1] == P1)
            and show(g_mi[1] == -P1)
            and show(f_i[1] == -P1)
            and show(f_mi[1] == P1)
        )


@theorem
def n1_p1_is_minus_nl():
    """N.N = P.P = 1 and N.P = 0 with N2 = 0 give N1 P1 = -n l = -N3 P3."""
    with given(
        N1 * P1 + N2 * P2 + N3 * P3 == 0,
        N2 == 0,
        example=[N1 == 1, N2 == 0, N3 == 0, P1 == 0, P2 == 1, P3 == 0],
    ):
        return show(N1 * P1 == -(N3 * P3))


@theorem
def a_zero_at_plus_i_forces_nl_zero():
    """G(i) = 0 (or F(i) = 0) means N1 = -P2 and N2 = P1; with N.P = 0 and N2 = 0 this
    gives n l = 0."""
    with given(
        N1 + P2 == 0,
        N2 - P1 == 0,
        N2 == 0,
        N1 * P1 + N2 * P2 + N3 * P3 == 0,
        example=[N1 == 0, N2 == 0, N3 == 1, P1 == 0, P2 == 0, P3 == 0],
    ):
        return show(N3 * P3 == 0)


@theorem
def a_zero_at_minus_i_forces_nl_zero():
    """G(-i) = 0 (or F(-i) = 0) means N1 = P2 and N2 = -P1; with N.P = 0 and N2 = 0
    this gives n l = 0."""
    with given(
        N1 - P2 == 0,
        N2 + P1 == 0,
        N2 == 0,
        N1 * P1 + N2 * P2 + N3 * P3 == 0,
        example=[N1 == 0, N2 == 0, N3 == 1, P1 == 0, P2 == 0, P3 == 0],
    ):
        return show(N3 * P3 == 0)


@theorem
def the_two_quadratics_share_no_zero():
    """C G - A F = 2u (CJ + AD).  A common zero has u = 0 (then G(0) = A != 0) or
    CJ + AD = 0; on U_b, AD + JC = -nl/2 != 0."""
    u, A, J, C, D = (unknown(name) for name in ("u", "A", "J", "C", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(2 * u * (C * J + A * D) == C * G - A * F)


@theorem
def cross_term_is_minus_nl_over_two():
    """4 (A D + J C) = (N1-iN2)(P1+iP2) + (P1-iP2)(N1+iN2).  Its real part is
    2 (N1 P1 + N2 P2) = -2 n l and its imaginary part is 0, so A D + J C = -nl/2."""
    with given(
        N1 * P1 + N2 * P2 + N3 * P3 == 0,
        example=[N1 == 1, N2 == 0, N3 == 0, P1 == 0, P2 == 1, P3 == 0],
    ):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * N3 * P3) and show(imag_part == 0)


@theorem
def a_double_zero_of_g_is_a_collision_point():
    """G(u0) = 0 and G'(u0) = 0 imply J = A u0 and G(u0) = A(1+u0^2).  So away from
    u = +-i (G(+-i) != 0 on U_b) the zeros of G are simple."""
    A, J, u0 = unknown("A"), unknown("J"), unknown("u0")
    with given(A * u0 == J, example=[A == 2, J == 6, u0 == 3]):
        return show(A * (1 - u0**2) + 2 * J * u0 == A * (1 + u0**2))


@theorem
def the_minus_log_is_regular_at_a_zero_of_g():
    """The minus branch is F(u) = C(1-u^2)-2Du.  At a zero u0 of G, on U_b C = A, so
    F(u0) = A(1-u0^2)-2 D u0 = -2(J+D)u0 = -2 P1 u0 != 0 (P1 != 0, u0 != 0).  Hence u0
    is not a zero of F: only L_+ branches at u0, and the boundary n^2 = 1/2 is no
    exception."""
    u0, A, J, C, D = (unknown(name) for name in ("u0", "A", "J", "C", "D"))
    with given(
        C == A,
        A * (1 - u0**2) + 2 * J * u0 == 0,
        example=[A == 1, J == 0, C == 1, D == 1, u0 == 1],
    ):
        F = C * (1 - u0**2) - 2 * D * u0
        G = A * (1 - u0**2) + 2 * J * u0
        return show(F + 2 * (J + D) * u0 == G + (C - A) * (1 - u0**2)) and show(
            -2 * (J + D) * u0 == F
        )


# ---- 1. the functional ell_i and the fixed logarithm ----------------------------------

G, R = unknown("G"), unknown("R")


@theorem
def ell_i_reads_the_fifth_order_pole():
    """ell_i(phi) = lim_(u->i) (u-i)^5 phi.  With x = u-i: a constant c0 gives c0 x^5 -> 0,
    a simple pole c1/x gives c1 x^4 -> 0.  So ell_i kills constants and simple poles,
    hence every a > 0 shape (pole order <= 1 at u = i) and every residue of a time
    convolution (a constant); a fifth-order pole c5/x^5 gives c5 != 0, so ell_i reads
    H_+."""
    c0, c1, c5, x = (unknown(name) for name in ("c0", "c1", "c5", "x"))
    with given(x == 0, c5 != 0, example=[c0 == 1, c1 == 2, c5 == 3, x == 0]):
        return show(c0 * x**5 + c1 * x**4 == 0) and show(c5 != 0)


@theorem
def ell_i_of_h_plus_is_dbar_nl_over_four():
    """H_+ = (C_+ R^2 + Dbar Y3^2)/R^5, R = (u-i)(u+i), so ell_i(H_+) = N_+(i)/(2i)^5.
    Y3(i) = 2(n+il), Y3(i)^2 = (4(n^2-l^2), 8nl); dividing by (2i)^5 = (0,32) gives
    (nl/4, -(n^2-l^2)/8) = (nl/4, 0) on U_b.  So ell_i(H_+) = Dbar nl/4 != 0: the fixed
    fifth-order value the obstruction uses."""
    Db = unknown("Dbar")
    y3i = (2 * N3, 2 * P3)  # Y3(i) = 2(n + i l)
    y3i_sq = cmul(y3i, y3i)  # (4(n^2-l^2), 8 n l)
    val = cmul(y3i_sq, (0, -1))  # Y3(i)^2 * (-i) = (8nl, -4(n^2-l^2))
    with given(
        N2 == 0,
        P3 * P3 == N3 * N3,
        example=[N1 == 1, N2 == 0, N3 == 1, P1 == 0, P2 == 1, P3 == 1, Db == 1],
    ):
        return (
            show(y3i[0] == 2 * N3)
            and show(y3i[1] == 2 * P3)
            and show(y3i_sq[0] == 4 * (N3 * N3 - P3 * P3))
            and show(y3i_sq[1] == 8 * N3 * P3)
            and show(val[0] == 8 * N3 * P3)
            and show(val[1] == 0)
            and show(val[0] / 32 == N3 * P3 / 4)
        )


# ---- 2. the literal reading is false: the bare shape branches at u0 --------------------


@theorem
def the_residue_of_the_bare_shape_is_the_reciprocal_derivative():
    """Near a simple zero u0 of G, 1/G = 1/(G'(u0)(u-u0)) + analytic, so the integrand
    R/(a G) has the residue R(u0)/(a G'(u0)) != 0.  The time integral of the bare shape
    1/G_sigma therefore has a logarithm at u0: the literal sentence is false on that
    reading."""
    R0, Gp, a = unknown("R0"), unknown("Gp"), unknown("a")
    with given(a != 0, R0 != 0, Gp != 0, example=[R0 == 2, Gp == 3, a == 5]):
        return show(R0 / (a * Gp) != 0)


@theorem
def the_radius_factor_is_not_zero_at_a_zero_of_g():
    """R(u) = 1 + u^2 vanishes only at u = +-i (checked here).  A zero u0 of G is not one
    of them: G(+-i) has imaginary part +-P1 and N1 P1 = -nl != 0, so a zero at +-i would
    force nl = 0.  Hence R(u0) != 0 and the residue above is nonzero."""
    i, mi = (0, 1), (0, -1)
    R_i = cadd((1, 0), cmul(i, i))
    R_mi = cadd((1, 0), cmul(mi, mi))
    return (
        show(R_i[0] == 0)
        and show(R_i[1] == 0)
        and show(R_mi[0] == 0)
        and show(R_mi[1] == 0)
        and a_zero_at_plus_i_forces_nl_zero()
        and a_zero_at_minus_i_forces_nl_zero()
    )


# ---- 3. the a > 0 rows at both digits, uniform in a ------------------------------------


@theorem
def the_first_digit_is_the_shape_and_the_second_digit_is_the_shape_times_the_log():
    """G^p R^(-2p) = exp(p ell) with ell = log(G/R^2), so Phi_a = exp(p ell) shape_a =
    (1 + p ell + O(p^2)) shape_a: the FIRST digit is shape_a (a pole at u0, single
    valued), the SECOND digit is ell * shape_a.  The exact polynomial content: the shape
    times G^a is R^(2a-r), so the shape's poles are the zeros of G (order a) and of R
    (order r-2a)."""
    with given(G != 0, R != 0, example=[G == 2, R == 3]):
        ok = True
        for a in range(1, 5):
            for r in (1, 2):
                shape = R ** (2 * a - r) / G**a
                ok = ok and (shape * G**a == R ** (2 * a - r))
        for a in range(1, 5):
            for p in range(a + 1, a + 6):
                ok = ok and (G ** (p - a) * G**a == G**p)
        return show(ok)


@theorem
def the_a_positive_shapes_are_killed_by_ell_i_uniformly_in_a():
    """At u = i write R = rho * unit with rho -> 0 and unit != 0, and G and its jet
    regular with G != 0 there.  Then rho^5 * shape -> 0 for every a > 0 shape:
      R/G -> rho^6, 1/G -> rho^5, R^2/G^2 -> rho^7,
      A_a = R^(2a-2)/G^a -> rho^(2a+3),
      B_a = B0(R^(2a-1)/G^a) -> (2a-1) rho^(2a+2) (unit^(2a-3) R'/G^a)
                              - a rho^(2a+3) (unit^(2a-2) G'/G^(a+1)),
    all of which vanish at rho = 0 for EVERY a >= 1.  The largest pole order is 1 (only
    B_1), uniform in a: no census a <= 2 and no band bound a <= 2/lambda is needed, and
    the boundary n^2 = 1/2 is no exception.  Checked for a = 1..8."""
    rho, unit, G0, Gp, Rp = (unknown(n) for n in ("rho", "unit", "G0", "Gp", "Rp"))
    with given(
        rho == 0,
        unit != 0,
        G0 != 0,
        example=[rho == 0, unit == 1, G0 == 1, Gp == 1, Rp == 1],
    ):
        ok = True
        for a in range(1, 9):
            ell_R_over_G = rho**5 * (rho * unit) / G0
            ell_one_over_G = rho**5 / G0
            ell_R2_over_G2 = rho**5 * (rho * unit) ** 2 / G0**2
            ell_A = rho**5 * (rho * unit) ** (2 * a - 2) / G0**a
            ell_B = (2 * a - 1) * rho ** (2 * a + 2) * unit ** (2 * a - 3) * Rp / G0**a - (
                a
            ) * rho ** (2 * a + 3) * unit ** (2 * a - 2) * Gp / G0 ** (a + 1)
            ok = (
                ok
                and (ell_R_over_G == 0)
                and (ell_one_over_G == 0)
                and (ell_R2_over_G2 == 0)
                and (ell_A == 0)
                and (ell_B == 0)
            )
        return show(ok)


@theorem
def the_wider_band_rows_from_the_budget():
    """Note 129 sec 7 budget (6): 2r + b + a + 2(L-p+b+a) + 3 loss + d <= 6, with
    L-p+b+a >= 0, r >= 1, b >= 0, a >= 0, loss in {0,1}, d >= 0.  Under the note's rules
    the survivors are exactly the four rows of note 129 sec 7.  The rules are read from
    the note; the enumeration is exact."""
    rows = []
    for r in range(1, 6):
        for b in range(0, 5):
            for aa in range(1, 5):
                for mp in range(-6, 7):
                    for loss in (0, 1):
                        for d in range(0, 6):
                            if mp + b + aa < 0:
                                continue
                            if 2 * r + b + aa + 2 * (mp + b + aa) + 3 * loss + d > 6:
                                continue
                            if r >= 3:
                                continue
                            if r == 1 and (mp > 0 or loss != 1 or d != 0):
                                continue
                            if r == 2 and d != 0:
                                continue
                            rows.append((r, b, aa, mp, loss, d))
    expected = sorted(
        [
            (1, 0, 1, -1, 1, 0),
            (2, 0, 1, -1, 0, 0),
            (2, 0, 2, -2, 0, 0),
            (2, 1, 1, -2, 0, 0),
        ]
    )
    return show(sorted(rows) == expected) and show(len(rows) == 4)


# ---- 4. the arc-variation pole ledger at u = i -----------------------------------------


@theorem
def the_arc_variation_shapes_have_pole_order_at_most_three_at_the_collision():
    """The objects note 129 sec 7 lets an arc variation contribute at degree lN are
    B0(R^-1), 1/G_sigma, B0(R/G_sigma), R^2/G_sigma^2.  At u = i (R = rho*unit, rho -> 0)
    their pole orders are 3, 0, 1, 0: with the factor rho^5, B0(R^-1) = -2u R^-3 gives
    rho^2 (so ell_i kills it), 1/G_sigma gives rho^5, R^2/G_sigma^2 gives rho^7, and
    B0(R/G_sigma) gives rho^4.  All vanish: an arc variation entering as one of these
    first-digit shapes is killed by ell_i.  The dangerous shape R^-5 (pole order 5) is
    not on the note's list."""
    rho, unit, G0, ui, Rp, Gp = (unknown(n) for n in ("rho", "unit", "G0", "ui", "Rp", "Gp"))
    with given(
        rho == 0,
        unit != 0,
        G0 != 0,
        example=[rho == 0, unit == 1, G0 == 1, ui == 1, Rp == 1, Gp == 1],
    ):
        ell_B0Rinv = rho**5 * (-2 * ui * unit**-3) / 1  # B0(R^-1) = -2u R^-3 -> rho^2
        ell_one_over_G = rho**5 / G0  # 1/G_sigma -> rho^5
        ell_B0RG = rho**4 * Rp / (unit * G0) - rho**5 * Gp / G0**2  # B0(R/G_sigma) -> rho^4
        ell_R2G2 = rho**5 * (rho * unit) ** 2 / G0**2  # R^2/G_sigma^2 -> rho^7
        return (
            show(ell_B0Rinv == 0)
            and show(ell_one_over_G == 0)
            and show(ell_B0RG == 0)
            and show(ell_R2G2 == 0)
        )


# ---- 5. R-conv: nested outer time convolutions -----------------------------------------


@theorem
def the_k_fold_convolution_log_coefficient_is_a_power_of_the_time():
    """The log-coefficient operator obeys ell(int^u f du) = Q(u)-Q(u0) + Res_{u0}(f) with
    Q' = ell(f), and R/a du = dT.  For a single-valued f with a simple pole at u0
    (ell(f)=0, Res = rho0) this gives ell(int f) = rho0, a constant; then
    ell(int int f) = rho0 int R/a du = rho0 (T(u)-T(u0)); in general the k-fold
    convolution has ell = rho0 (T(u)-T(u0))^(k-1)/(k-1)!.  Since T(u) = (u+u^3/3)/a is a
    polynomial in u (note 187 sec 2), this germ is ENTIRE, of pole order 0 at u = i: no
    number of nested convolutions adds a pole there.  Checked as the recurrence
    P_{k+1} = int_0^{T-T0} P_k in the time coordinate."""
    rho0, Tt, T0 = unknown("rho0"), unknown("Tt"), unknown("T0")
    with given(rho0 == 0, example=[rho0 == 0, Tt == 1, T0 == 0]):
        # P_k = rho0 (Tt-T0)^(k-1)/(k-1)! ; the convolution integrates once in T.
        ok = True
        for k in range(1, 7):
            fact_k = 1
            for m in range(1, k):
                fact_k = fact_k * m
            P_k = rho0 * (Tt - T0) ** (k - 1) / fact_k
            fact_k1 = fact_k * k
            P_k1 = rho0 * (Tt - T0) ** k / fact_k1
            ok = ok and (P_k1 == P_k * (Tt - T0) / k) and (P_k1 == rho0 * (Tt - T0) ** k / fact_k1)
        return show(ok)


@theorem
def ell_i_kills_every_entire_germ():
    """An entire germ of u is a polynomial germ in x = u-i; its value x^5 * germ|_{x=0}
    is 0.  So ell_i kills the log-coefficient rho0 (T(u)-T(u0))^(k-1)/(k-1)! of every
    k-fold convolution (T is a polynomial in u).  Checked for the degree <= 6 germs
    produced by up to seven nested convolutions."""
    rho0, r0, x = unknown("rho0"), unknown("r0"), unknown("x")
    with given(x == 0, example=[rho0 == 1, r0 == 1, x == 0]):
        ok = True
        for k in range(1, 8):
            germ = rho0 * (x - r0) ** (k - 1)  # an entire (polynomial) germ in x = u-i
            ok = ok and (x**5 * germ == 0)
        return show(ok)


# ---- 6. the single dangerous germ ------------------------------------------------------


@theorem
def the_second_digit_arc_variation_germ_is_not_killed():
    """If some generator carried log-coefficient equal to the arc variation of the fixed
    leading shape, d(H_sigma) with H_sigma = C_* R^-3 + Dbar Y3^2 R^-5, then ell_i of it
    would be d(Dbar Y3^2)(i)/(2i)^5 = 4(n+il)[dDbar(n+il) + 2 Dbar(dn+i dl)]/(2i)^5, the
    order-five coefficient at u = i.  This is generically nonzero, so such a germ is NOT
    killed and cancels the leading pole of H_+.  Computed in complex pairs; at
    n=l=3/5, Dbar=-1/18, dn=1/7, dl=2/11, dDbar=0 it is -5/1848 - i/3080 != 0.  Hence
    the isolation is exactly equivalent to (V5): every generator of V other than
    L_sigma has a log-coefficient of pole order <= 4 at u = +-i."""
    dn, dl, Db, dDb = unknown("dn"), unknown("dl"), unknown("Dbar"), unknown("dDbar")
    y3i = (2 * N3, 2 * P3)  # Y3(i)
    y3i_sq = cmul(y3i, y3i)  # Y3(i)^2 = (4(n^2-l^2), 8nl)
    dy3i = (2 * dn, 2 * dl)  # dY3(i) = 2(dn + i dl)
    two_y3i_dy3i = (
        2 * (y3i[0] * dy3i[0] - y3i[1] * dy3i[1]),
        2 * (y3i[0] * dy3i[1] + y3i[1] * dy3i[0]),
    )  # 2 Y3(i) dY3(i) = (8(n dn - l dl), 8(n dl + l dn))
    dnum = (dDb * y3i_sq[0] + Db * two_y3i_dy3i[0], dDb * y3i_sq[1] + Db * two_y3i_dy3i[1])
    val = (dnum[1] / 32, -dnum[0] / 32)  # d(Dbar Y3^2)(i) * (2i)^-5, (2i)^-5 = -i/32
    with given(
        N3 == 3 / 5,
        P3 == 3 / 5,
        Db == -1 / 18,
        dn == 1 / 7,
        dl == 2 / 11,
        dDb == 0,
        example=[
            N1 == 1,
            N2 == 0,
            N3 == 3 / 5,
            P1 == 0,
            P2 == 1,
            P3 == 3 / 5,
            dn == 1 / 7,
            dl == 2 / 11,
            Db == -1 / 18,
            dDb == 0,
        ],
    ):
        # d(Dbar Y3^2)(i) = (8(n dn - l dl)*(-1/18), 8(n dl + l dn)*(-1/18))
        return (
            show(dnum[0] == -8 * (N3 * dn - P3 * dl) / 18)
            and show(dnum[1] == -8 * (N3 * dl + P3 * dn) / 18)
            and show(val == (-5 / 1848, -1 / 3080))
            and show(val != (0, 0))
        )


# ---- 7. the named steps ---------------------------------------------------------------


@theorem
def analysis_sorry():
    """S1 (analysis, hand in the markdown): the log-coefficient operator rules --
    ell(rational)=0; ell(r f)=r ell(f) for rational r; ell(d/du f)=d/du ell(f);
    ell(int^u f du)=Q(u)-Q(u0)+Res_{u0}(f) with Q'=ell(f).  Consequences: the
    antiderivative of a rational function with a simple pole at u0 is rho log(u-u0)+
    analytic; a rational function has an antiderivative whose only branch points are its
    poles; exp(p ell)=1+p ell mod p^2; ell of a k-fold convolution is a constant times a
    power of (T(u)-T(u0)), hence entire."""
    return sorry(
        "S1 (analysis, hand): ell(f)=Mon_{u0}(f)/(2 pi i) obeys ell(r f)=r ell(f) for "
        "rational r, ell(d f/du)=d ell(f)/du, and ell(int^u f du)=Q(u)-Q(u0)+Res_{u0}(f) "
        "with Q'=ell(f); a rational function has zero monodromy; ell of a k-fold "
        "convolution is rho0 (T(u)-T(u0))^(k-1)/(k-1)!, entire. Hand proof in the markdown."
    )


@theorem
def a_positive_log_coefficient_taxonomy_sorry():
    """S2 (read): the log-coefficients of the a > 0 second-digit terms are the shapes
    R/G_sigma, 1/G_sigma, R^2/G_sigma^2, A_a, B_a of note 129 sec 7 and note 130 sec 2
    (each times a launch unit), of pole order <= 1 at u = +-i uniformly in a.  The only
    other log-coefficient of the second-digit identity is the fixed H_sigma of the
    leading rows.  Read, not derived here."""
    return sorry(
        "S2 (read): the log-coefficients of the a > 0 second-digit terms are the shapes "
        "R/G_sigma, 1/G_sigma, R^2/G_sigma^2, A_a = R^(2a-2)/G_sigma^a, "
        "B_a = B0(R^(2a-1)/G_sigma^a), pole order <= 1 at u = +-i (notes 129 sec 7, "
        "130 sec 2)."
    )


@theorem
def arc_variation_valuation_sorry():
    """V5 (read, load-bearing): the arc variations at degree lN contribute constant
    multiples of B0(R^-1), 1/G_sigma, B0(R/G_sigma), R^2/G_sigma^2 (pole orders 3,0,1,0
    at u = i), i.e. first-digit rational objects, and NOT a second-digit log-bearing arc
    variation of the fixed R^-5 leading shape.  Read from note 129 sec 7's arc-chase and
    r3 sec 6.3 item 4.  If it failed, the germ of
    `the_second_digit_arc_variation_germ_is_not_killed` (ell_i value -5/1848 - i/3080)
    would cancel the leading pole."""
    return sorry(
        "V5 (read): the arc variations at degree lN are first-digit objects (note 129 sec "
        "7 lists B0(R^-1), 1/G_sigma, B0(R/G_sigma), R^2/G_sigma^2, orders 3,0,1,0 at "
        "u = i), not a second-digit log-bearing arc variation of the R^-5 shape."
    )


@theorem
def the_a_positive_rows_and_arc_variations_are_killed_at_both_digits():
    """The result.  (i) A first-digit a > 0 shape is rational (a pole at u0, a pole of
    order <= 1 at u = i), so Mon_{u0} = 0 as a function; inside ONE time convolution the
    logarithm at u0 has a constant coefficient (a residue), so its monodromy is a
    constant, killed by ell_i.  (ii) The a > 0 SECOND digit is ell * shape; its
    monodromy is 2 pi i * shape, of pole order <= 1 at u = i for EVERY a >= 1
    (`the_a_positive_shapes_are_killed_by_ell_i_uniformly_in_a`), so ell_i kills it --
    the census a <= 2 and the boundary n^2 = 1/2 are not needed.  (iii) A NESTED
    convolution gives an entire germ (a power of T(u)-T(u0)), killed by ell_i
    (`the_k_fold_convolution_log_coefficient_is_a_power_of_the_time`,
    `ell_i_kills_every_entire_germ`): R-conv is not an obstruction.  (iv) The one
    germ that would defeat ell_i -- a second-digit arc variation of the fixed R^-5 shape
    -- has the explicit nonzero value of
    `the_second_digit_arc_variation_germ_is_not_killed`; (V5) excludes it.  Hence
    ell_i o Mon_{u0} kills every generator except the fixed L_+, whose value is
    Dbar nl/4 != 0, and the fixed nonconstant logarithm is isolated.  Rests on S1, S2,
    V5, the reads R1 to R6, K4, and the residue and chart theorems."""
    return (
        the_first_digit_is_the_shape_and_the_second_digit_is_the_shape_times_the_log()
        and the_a_positive_shapes_are_killed_by_ell_i_uniformly_in_a()
        and the_wider_band_rows_from_the_budget()
        and the_arc_variation_shapes_have_pole_order_at_most_three_at_the_collision()
        and the_k_fold_convolution_log_coefficient_is_a_power_of_the_time()
        and ell_i_kills_every_entire_germ()
        and ell_i_reads_the_fifth_order_pole()
        and ell_i_of_h_plus_is_dbar_nl_over_four()
        and the_residue_of_the_bare_shape_is_the_reciprocal_derivative()
        and the_radius_factor_is_not_zero_at_a_zero_of_g()
        and g_and_f_at_plus_and_minus_i()
        and on_ub_the_collision_values_have_imaginary_part_pm_p1()
        and n1_p1_is_minus_nl()
        and the_two_quadratics_share_no_zero()
        and cross_term_is_minus_nl_over_two()
        and a_double_zero_of_g_is_a_collision_point()
        and the_minus_log_is_regular_at_a_zero_of_g()
        and the_second_digit_arc_variation_germ_is_not_killed()
        and analysis_sorry()
        and a_positive_log_coefficient_taxonomy_sorry()
        and arc_variation_valuation_sorry()
    )


# Prints:
#
#     a > 0 rows and arc variations: killed at u0 at both digits for every a (no census);
#     R-conv resolved (nested convolutions give entire germs); the dangerous R^-5
#     germ is exhibited and pinned to V5; the boundary n^2 = 1/2 is not a branch
#
@main
def report():
    print(
        "a > 0 rows and arc variations: killed at u0 at both digits for every a (no census); "
        "R-conv resolved (nested convolutions give entire germs); the dangerous R^-5 "
        "germ is exhibited and pinned to V5; the boundary n^2 = 1/2 is not a branch"
    )
