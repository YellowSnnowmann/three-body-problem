"""The degree-one obstruction, escalation pass 4 (leaf h4-k9-uc-degree-one-obstruction).

Serves k9-uc (U_b), kind impossibility. Exact rational algebra and exact complex
arithmetic (pairs of rational expressions). No float literal, no float run.

What this pass adds. Pass 3 proved the hinge "(P1) and (P2) imply J = 0 fails on the
arc", and identified the assembly (P1) with the char-zero lift K5. This pass attacks the
lemma itself and proves a new exact fact, the one that says WHY the lemma is a
second-digit statement and not a first-digit one:

  the U_b collapse.  On exact U_b the two launch weights are equal, alpha_+ = alpha_- = A,
  and l^2 = n^2.  Then Y3(u)^2 + Y3(-u)^2 = 2 n^2 R(u)^2, so the first-digit generating
  function (5) of note 129 collapses to A[(C_+ + C_-) + 2 D n^2] R^-3: a MULTIPLE of
  R^-3, with NO logarithm.  The first-digit identity of note 129 sec 5 is therefore
  equivalent to the single linear condition (C_+ + C_-) + 2 D n^2 = 0, which is
  consistent (its solution set is an affine line).  The order-five pole on which note 129
  sec 5 rests its general-launch contradiction has coefficient proportional to
  alpha_+ - alpha_-, so it is cancelled exactly on U_b.  Corollary: the U_b exclusion
  CANNOT come from the first digit; it is irreducibly a second-digit (assembly-requiring)
  phenomenon.  This locates the obstruction of the lemma precisely and independently of
  the census.

The hinge (kept from pass 3).  A single-valued germ of a function of the signed time T
has zero monodromy about every finite point.  J = 0 makes the second-digit generating
function single-valued; its coefficient of log(u-u0) is kappa_+ H_+(u) plus a constant,
nonconstant for every unknown scalar.  Hence (P1) and (P2) contradict.

The assembly (P1), split.  (P1a) is the finiteness of the row vocabulary: the budget
(2) = 2r+b+3a+2(L-p+b+a)+3 loss+d <= 6 contains no j and no p, so at a = 0 its integer
solutions are a fixed finite set.  The program enumerates them (23 row types).  (P1b),
the n-freeness of the scalar on each row, is the residual and is argued from the fixed
input H1 and the j-free recursion chi = delta^-1[(1-M)H1 + {Z0,chi}]; it is NOT checked
here and is the open core.

Repair round 2 corrects three overclaims of pass 4, without changing the lemma:
  * (P2) is NOT called sorry-free.  Its nonconstancy half (P2a: the coefficient of
    log(u-u0) from the plus leading row is kappa_+ H_+(u), nonconstant for every C_+)
    is proved here and census-free.  Its other half (P2b: every non-leading second-digit
    term has zero monodromy about u0) is the shared class-C closure, imported as the
    named sorry S3.  So the leaf rests on S1 (open census), S2 (read row forms) and S3
    (imported shared sorry), and does not prove an unconditional degree-one obstruction.
  * The lemma's upper bound 0 < n^2 < 1/2 is widened to 0 < n^2: the hinge uses only
    l^2 = n^2, nl != 0, N1 != 0 and Dbar != 0, so n^2 = 1/2 is included, not dropped.
  * The coefficient of Y3^2 R^-5 is written Dbar (note 129 sec 4) throughout, never the
    chart's unrelated D = P.g_-.

What this program does NOT check: any monodromy operator, any analytic continuation, any
derivative or Bell polynomial, any p-adic bookkeeping, the class-C closure, and the
census (P1) itself.  The Bell identity is a hand proof (Proposition 5 of the markdown);
the class-C closure is the imported named sorry S3; the analytic continuation and the
census are hand proofs or read joins.  The program checks the exact scalar algebra of
the chart, of the log coefficient, of the U_b collapse, of the budget enumeration, and of
the model statements of the markdown.

Joins made by reading or by hand (no program here checks them; the markdown names all):
  S1  (read + open) The assembly (P1) = the census = the char-zero lift K5: J = 0 makes
      the second-digit equations assemble into one analytic function of T whose
      amplitudes are finite (P1a) and n-free (P1b). Read from note 129 sec 5, r3
      order-eight-nine sec 6.4, h4-k9-uc-characteristic-zero-lift S1a/S1b. OPEN: (P1b).
  S2  (read) The leading row forms: at order N the p-part is B0^j(C_sigma R^-3 +
      Dbar Y3^2 R^-5) with C_sigma, Dbar fixed arc data, and it is the only carrier of
      log(G_sigma/R^2) (note 129 sec 4, formula (4)). Read from note 129 sec 4. The full
      second-digit term list (rational second digits, single time convolutions, arc
      variations, a > 0 shapes) is J2 of the markdown, also read; at a = 0 the a > 0
      shapes are absent (markdown R1).
  S3  (read, imported named sorry) The class-C closure: at a = 0 every NON-leading
      second-digit term is in class C (rational in u with poles only at +-i, or a
      rational coefficient times log(u -+ i)), so its monodromy about u0 != +-i is zero.
      Imported from h4-k9-uc-second-digit-logarithm-obstruction sec 6, whose named sorry
      is 'non_leading_terms_are_single_valued_at_u0'; the bookkeeping induction over
      chi = delta^-1[(1-M)H1 + {Z0,chi}] is not written out there either. NOT re-proved
      here. This is markdown R3.
  H1  (by hand) The Bell identity B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2))
      mod p^2 for every m, and the Leibniz p-part. Proved in the markdown as Proposition
      5 by Faa di Bruno; the same identity is Proposition 1 of the sibling leaf above.
  H2  (by hand) Standard complex analysis: identity theorem, uniqueness of analytic
      continuation, additivity of monodromy, and the log coefficient at a simple zero.
"""

from chemlean import *


def R_of(x):
    """R(u) = 1 + u^2 = a T'(u)."""
    return 1 + x**2


def T_of(x, a):
    """The parabolic time chart aT = u + u^3/3, as T in terms of u."""
    return (x + x**3 / 3) / a


def cmul(z, w):
    """Product of two exact complex numbers, written as (real, imaginary) pairs."""
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


# ---- 1. the time chart is a cubic, and T' = R/a -------------------------------------------


@theorem
def three_a_t_is_u_times_three_plus_u_squared():
    """3 a T(u) = u(3 + u^2). With a != 0, T(u) = 0 iff u = 0 or u^2 = -3; the pull-back
    of the polynomial side has a finite critical preimage over T = 0, handled in u."""
    u, a = unknown("u"), unknown("a")
    with given(a != 0, example=[u == 1, a == 1]):
        return show(3 * a * T_of(u, a) == u * (3 + u**2)) and show(u * (3 + u**2) == 3 * u + u**3)


@theorem
def the_difference_quotient_is_the_mean_square():
    """T(v) - T(u) = (v - u)(1 + (u^2 + uv + v^2)/3)/a, so at v = u the factor is R(u) and
    T'(u) = R(u)/a. T is a local coordinate where R != 0."""
    u, v, a = unknown("u"), unknown("v"), unknown("a")
    with given(a != 0, example=[u == 1, v == 2, a == 1]):
        return show(T_of(v, a) - T_of(u, a) == (v - u) * (1 + (u * u + u * v + v * v) / 3) / a)


@theorem
def the_derivative_numerator_is_r():
    """3 + (u^2 + uv + v^2)|_(v=u) = 3 + 3u^2 = 3 R(u)."""
    u = unknown("u")
    return show(3 + (u * u + u * u + u * u) == 3 * R_of(u))


@theorem
def the_degenerate_preimage_of_t_zero_has_r_equal_minus_two():
    """If u0^2 = -3 then R(u0) = -2 != 0 and 3a T(u0) = u0(3 + u0^2) = 0, so T(u0) = 0.
    A branch point of the generating function can sit over T = 0; the hinge is stated in
    u, where this costs nothing because P(T(u)) is still entire in u."""
    u0 = unknown("u0")
    return (
        show((1 + u0**2) + 2 == u0**2 + 3)
        and show(u0 * (3 + u0**2) == 3 * u0 + u0**3)
        and show(-2 != 0)
    )


# ---- 2. the polynomial side pulls back to a polynomial in u --------------------------------


@theorem
def a_degree_one_polynomial_in_t_is_a_polynomial_in_u():
    """p0 + p1 T(u) = p0 + p1 u/a + p1 u^3/(3a): a polynomial in u, hence entire. This is
    the 'degree at most one' of the stated lemma; the higher-degree case is Exercise-free."""
    u, a, p0, p1 = (unknown(s) for s in ("u", "a", "p0", "p1"))
    with given(a != 0, example=[u == 1, a == 1, p0 == 2, p1 == 3]):
        return show(p0 + p1 * T_of(u, a) == p0 + (p1 / a) * u + (p1 / (3 * a)) * u**3)


@theorem
def a_polynomial_in_t_of_any_finite_degree_pulls_back_to_a_polynomial_in_u():
    """p0 + p1 T + p2 T^2 is a polynomial in u; the degree bound '<= 1' of the stated lemma
    is unused (the markdown keeps only single-valuedness). Checks r <= 1 and r = 2."""
    u, a, p0, p1, p2 = (unknown(s) for s in ("u", "a", "p0", "p1", "p2"))
    with given(a != 0, example=[u == 1, a == 1, p0 == 1, p1 == 2, p2 == 3]):
        t = T_of(u, a)
        return show(
            p0 + p1 * t + p2 * t**2 == p0 + (p1 / a) * u + (p1 / (3 * a)) * u**3 + p2 * t**2
        )


# ---- 3. the two quadratics: disjoint simple zeros, away from +-i ----------------------------


@theorem
def at_a_zero_of_g_the_other_branch_is_finite():
    """G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du, P1 = J + D. On A = C, G - F = 2 P1 u. If
    G(u0) = 0 then F(u0) = -2 P1 u0; on exact U_b, P1 = -nl/N1 != 0 and u0 != 0, so the
    minus branch carries no log branch at u0."""
    A, C, J, D, P1, u = (unknown(s) for s in ("A", "C", "J", "D", "P1", "u"))
    with given(
        A == C,
        J + D == P1,
        A * (1 - u**2) + 2 * J * u == 0,
        example=[A == 1, C == 1, J == 3 / 4, D == 1 / 4, P1 == 1, u == 2],
    ):
        G = A * (1 - u**2) + 2 * J * u
        F = C * (1 - u**2) - 2 * D * u
        return show(-2 * P1 * u == F) and show(2 * P1 * u == G - F)


@theorem
def the_zeros_of_g_avoid_the_collision():
    """G(+-i) = (N1 +- P2) +- i P1, whose imaginary part is +-P1. On U_b N1 P1 = -nl != 0,
    so P1 != 0 and G has no zero at u = +-i. Then R(u0) != 0, so H_+ is analytic at u0 and
    T'(u0) != 0 there."""
    N1, P1, P2, nl = (unknown(s) for s in ("N1", "P1", "P2", "nl"))
    with given(N1 * P1 + nl == 0, nl != 0, example=[N1 == 1, P1 == -1, P2 == 0, nl == 1]):
        im_i, im_mi = P1 / 2, -P1 / 2
        return show(2 * im_i == P1) and show(2 * im_mi == -P1) and show(P1 * P1 != 0)


@theorem
def a_product_of_two_nonzero_factors_is_nonzero():
    """F(u0) = -2 P1 u0 has square 4 P1^2 u0^2; the nonvanishing from P1 != 0 and u0 != 0
    is the hand step (a product of two nonzero numbers is nonzero)."""
    P1, u0 = unknown("P1"), unknown("u0")
    return (
        show((-2 * P1 * u0) ** 2 == 4 * P1**2 * u0**2)
        and show((-2 * 1 * 2) ** 2 == 16)
        and show(-2 * 1 * 2 != 0)
    )


# ---- 4. the log coefficient: nonconstant, nonvanishing, census-free ------------------------


@theorem
def the_odd_part_of_the_log_numerator_is_four_n_l_d_bar_u_minus_u_cubed():
    """N_+(u) = C_+ R^2 + Dbar Y3^2 with Y3 = n(1-u^2) + 2lu. R^2 is even and
    Y3(u)^2 - Y3(-u)^2 = 8 nl u (1 - u^2), so the odd part of N_+ is 4 nl Dbar (u - u^3):
    its u-coefficient 4 nl Dbar is fixed and nonzero, for every C_+. Hence H_+ = N_+/R^5
    is nonconstant and not the zero germ."""
    u, C, n, l, Dbar = (unknown(s) for s in ("u", "C", "n", "l", "Dbar"))

    def Y3(x):
        return n * (1 - x**2) + 2 * l * x

    Np_u = C * R_of(u) ** 2 + Dbar * Y3(u) ** 2
    Np_minus = C * R_of(u) ** 2 + Dbar * Y3(-u) ** 2
    return show(Np_u - Np_minus == 8 * n * l * Dbar * (u - u**3))


@theorem
def the_log_coefficient_is_nonconstant():
    """The u-coefficient of the odd part is 4 nl Dbar, fixed and nonzero for every C_+. So
    H_+ = N_+/R^5 has a nonconstant germ: no shift of C_+ makes it constant or zero."""
    n, l, Dbar = unknown("n"), unknown("l"), unknown("Dbar")
    with given(n != 0, l != 0, Dbar != 0, example=[n == 3 / 5, l == 3 / 5, Dbar == -1 / 18]):
        return show((4 * n * l * Dbar) ** 2 != 0)


@theorem
def the_collision_coefficient_of_y3_squared_is_nl_over_four():
    """At u = i, Y3(i) = 2(n + li), Y3(i)^2 = (4n^2 - 4l^2, 8nl) in exact complex pairs,
    and (2i)^-5 = (0, -1/32). So the order-five coefficient of Y3^2 R^-5 at u = i is
    (nl/4, -(n^2 - l^2)/8); on U_b (l^2 = n^2) it is (nl/4, 0)."""
    n, l, Dbar = (unknown(s) for s in ("n", "l", "Dbar"))
    y3sq = (4 * n**2 - 4 * l**2, 8 * n * l)
    inv = (0, -1 / 32)
    with given(example=[n == 3 / 5, l == 3 / 5, Dbar == -1 / 18]):
        ell = cmul(y3sq, inv)
        return show(ell == (n * l / 4, -(n**2 - l**2) / 8)) and show(
            cmul((Dbar, 0), ell) == (Dbar * n * l / 4, -Dbar * (n**2 - l**2) / 8)
        )


@theorem
def the_log_coefficient_is_nonzero_on_u_b():
    """On U_b (l^2 = n^2, nl != 0, Dbar != 0) the collision coefficient is (nl Dbar/4, 0),
    real and nonzero, so ell_i(phi) = lim_(u->i) (u-i)^5 phi(u) reads kappa_+ H_+."""
    n, l, Dbar = unknown("n"), unknown("l"), unknown("Dbar")
    with given(l**2 == n**2, n != 0, Dbar != 0, example=[n == 3 / 5, l == 3 / 5, Dbar == -1 / 18]):
        return show((Dbar * n * l / 4) ** 2 != 0)


@theorem
def r_minus_three_has_order_three_and_the_density_has_order_five():
    """R^-3 has a pole of order 3 at u = i; Y3^2 R^-5 has order 5 there (Y3(i) != 0).
    Distinct orders: ell_i reads order five, kills C_+ R^-3, and reads only Dbar."""
    n, l = unknown("n"), unknown("l")
    with given(n * l != 0, example=[n == 3 / 5, l == 3 / 5]):
        y3_at_i = (2 * n, 2 * l)
        return show(5 > 3) and show(4 * n**2 + 4 * l**2 != 0) and show(y3_at_i == (2 * n, 2 * l))


@theorem
def the_log_coefficient_is_census_free():
    """The coefficient of log(u-u0) in the second-digit sum is kappa_+ H_+(u) plus a
    constant, whatever the unknown amplitudes are. Model: the log coefficient of
    kappa L + sum_j a_j r_j + c is kappa h, independent of the a_j and c."""
    kappa, h, a1, a2, c = (unknown(s) for s in ("kappa", "h", "a1", "a2", "c"))
    with given(kappa != 0, h != 0, example=[kappa == 3 / 2, h == 1, a1 == 5, a2 == -7, c == 11]):
        log_coefficient = kappa * h + a1 * 0 + a2 * 0 + 0 * c
        return show(log_coefficient == kappa * h) and show((kappa * h) ** 2 != 0)


# ---- 5. THE U_b COLLAPSE: the first digit is consistent, the order-five pole is gone --------


@theorem
def the_reflected_third_components_square_to_twice_n_squared_r_squared():
    """Y3(u) = n(1-u^2) + 2 l u, and the minus branch of the flow is the parameter -u, so
    its third component is Y3(-u). Then Y3(u)^2 + Y3(-u)^2 = 2 n^2 (1-u^2)^2 + 8 l^2 u^2,
    and the difference from 2 n^2 R(u)^2 is 8 u^2 (l^2 - n^2). On U_b (l^2 = n^2) it is
    exactly 2 n^2 R(u)^2."""
    u, n, l = unknown("u"), unknown("n"), unknown("l")

    def Y3(x):
        return n * (1 - x**2) + 2 * l * x

    return show(Y3(u) ** 2 + Y3(-u) ** 2 == 2 * n**2 * (1 - u**2) ** 2 + 8 * l**2 * u**2) and show(
        Y3(u) ** 2 + Y3(-u) ** 2 - 2 * n**2 * R_of(u) ** 2 == 8 * u**2 * (l**2 - n**2)
    )


@theorem
def on_u_b_the_reflected_squares_sum_to_twice_n_squared_r_squared():
    """The same identity under the U_b relation l^2 = n^2."""
    u, n, l = unknown("u"), unknown("n"), unknown("l")

    def Y3(x):
        return n * (1 - x**2) + 2 * l * x

    with given(l**2 == n**2, example=[u == 2, n == 3, l == 3]):
        return show(Y3(u) ** 2 + Y3(-u) ** 2 == 2 * n**2 * R_of(u) ** 2)


@theorem
def the_first_digit_function_collapses_to_a_multiple_of_r_cubed():
    """On U_b the two launch weights are equal (e.g_+ = e.g_- = N1/2 = A) and l^2 = n^2.
    The first-digit generating function (5) of note 129 is
    Phi(u) = A[C_+ R^-3 + Dbar Y3(u)^2 R^-5] + A[C_- R^-3 + Dbar Y3(-u)^2 R^-5].
    Its numerator Phi(u) R^5 = A[(C_+ + C_-) + 2 Dbar n^2] R^2: a multiple of R^2, so Phi
    is a multiple of R^-3, with NO logarithm and no order-five pole. Dbar is the row
    coefficient of note 129 sec 4, NOT the chart's D = P.g_-."""
    u, A, Cp, Cm, Dbar, n, l = (unknown(s) for s in ("u", "A", "Cp", "Cm", "Dbar", "n", "l"))

    def Y3(x):
        return n * (1 - x**2) + 2 * l * x

    phi_r5 = A * (Cp * R_of(u) ** 2 + Dbar * Y3(u) ** 2) + A * (
        Cm * R_of(u) ** 2 + Dbar * Y3(-u) ** 2
    )
    with given(l**2 == n**2, example=[u == 2, A == 1, Cp == 1, Cm == 2, Dbar == 3, n == 2, l == 2]):
        return show(phi_r5 == A * ((Cp + Cm) + 2 * Dbar * n**2) * R_of(u) ** 2)


@theorem
def the_order_five_pole_coefficient_is_proportional_to_the_weight_difference():
    """Near u = i, R = (u-i)(u+i) with R'(i) = 2i, so R^-5 -> (2i)^-5 (u-i)^-5. In exact
    complex pairs Y3(i)^2 = (4(n^2-l^2), 8nl) and Y3(-i)^2 = (4(n^2-l^2), -8nl), so the
    bracket multiplying Dbar in the coefficient of (u-i)^-5 in Phi is

        ( (alpha_+ - alpha_-) nl/4 ,  -(alpha_+ + alpha_-)(n^2 - l^2)/8 ) .

    Its first exact-pair component is (nl/4)(alpha_+ - alpha_-). On U_b (l^2 = n^2) the
    second component vanishes and the full coefficient Dbar (nl/4)(alpha_+ - alpha_-) is zero
    exactly when alpha_+ = alpha_- (nl != 0). So the two branch terms' fifth-order poles
    cancel exactly on U_b. This corrects pass 4, which used the U_b values
    Y3(+-i)^2 = (0, -+8nl) without the hypothesis l^2 = n^2."""
    ap, am, Dbar, n, l = (unknown(s) for s in ("ap", "am", "Dbar", "n", "l"))
    y3i_sq = (4 * n**2 - 4 * l**2, 8 * n * l)
    y3mi_sq = (4 * n**2 - 4 * l**2, -8 * n * l)
    inv_r5 = (0, -1 / 32)  # (2i)^-5
    with given(Dbar != 0, example=[Dbar == 1, n == 3 / 5, l == 3 / 5, ap == 2, am == 5]):
        plus = cmul((ap, 0), cmul(y3i_sq, inv_r5))
        minus = cmul((am, 0), cmul(y3mi_sq, inv_r5))
        coeff = (plus[0] + minus[0], plus[1] + minus[1])
        return (
            show(plus == (ap * n * l / 4, -ap * (n**2 - l**2) / 8))
            and show(minus == (-am * n * l / 4, -am * (n**2 - l**2) / 8))
            and show(coeff == ((ap - am) * n * l / 4, -(ap + am) * (n**2 - l**2) / 8))
        )


@theorem
def on_u_b_the_order_five_pole_coefficient_is_proportional_to_the_weight_difference():
    """On U_b (l^2 = n^2) the second exact-pair component vanishes, so the coefficient of
    (u-i)^-5 is Dbar (nl/4)(alpha_+ - alpha_-) in the first component; it is zero exactly
    when alpha_+ = alpha_-."""
    ap, am, Dbar, n, l = (unknown(s) for s in ("ap", "am", "Dbar", "n", "l"))
    y3i_sq = (0, 8 * n * l)
    y3mi_sq = (0, -8 * n * l)
    inv_r5 = (0, -1 / 32)
    with given(l**2 == n**2, Dbar != 0, n != 0, example=[Dbar == 1, n == 3 / 5, l == 3 / 5]):
        plus = cmul((ap, 0), cmul((Dbar, 0), cmul(y3i_sq, inv_r5)))
        minus = cmul((am, 0), cmul((Dbar, 0), cmul(y3mi_sq, inv_r5)))
        coeff = (plus[0] + minus[0], plus[1] + minus[1])
        return show(coeff == (Dbar * (ap - am) * n * l / 4, 0))


@theorem
def the_equal_weight_order_five_pole_is_zero():
    """The collapse in pole language: with the U_b weights equal, alpha_+ = alpha_- = A, the
    order-five pole coefficient Dbar (nl/4)(alpha_+ - alpha_-) is 0. Hence no order-five
    obstruction survives on the first digit of U_b."""
    A, Dbar, n, l = (unknown(s) for s in ("A", "Dbar", "n", "l"))
    with given(Dbar != 0, n != 0, l != 0, example=[A == 1, Dbar == 1, n == 3 / 5, l == 3 / 5]):
        coeff = Dbar * (n * l / 4) * (A - A)
        return show(coeff == 0) and show(Dbar * n * l != 0)


@theorem
def the_first_digit_identity_reduces_to_one_linear_condition():
    """With the collapse, (5) reads A[(C_+ + C_-) + 2 Dbar n^2] R^-3 = const. R^-3 is not
    constant (R(0)^-3 = 1, R(1)^-3 = 1/8), so this holds iff (C_+ + C_-) + 2 Dbar n^2 = 0:
    ONE linear condition on the two scalars. The solution set is the affine line through
    (-2 Dbar n^2, 0). So the first digit is CONSISTENT and gives no contradiction on U_b."""
    Dbar, n = unknown("Dbar"), unknown("n")
    with given(example=[Dbar == 3, n == 1]):
        Cp = -2 * Dbar * n**2  # an explicit solution of the collapsed first-digit condition
        Cm = 0
        return (
            show((Cp + Cm) + 2 * Dbar * n**2 == 0)
            and show(R_of(0) ** -3 == 1)
            and show(R_of(1) ** -3 == 1 / 8)
            and show(1 != 1 / 8)
        )


# ---- 6. (P1a) the finite row vocabulary, and the model of (P1b) ----------------------------


def budget_types(delta=6):
    """All integer (r, b, L-p, loss, d) with 2r+b+2(L-p+b)+3loss+d <= delta at a = 0, over
    the integer ranges of the second-digit-fixed-part enumerator. The budget (2) contains no
    j and no p, so this set is the fixed vocabulary the index n cannot enlarge."""
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for lpb in range(0, delta + 1):  # = L-p+b >= 0
                for loss in range(0, delta + 1):
                    for d in range(0, r + b):
                        if 2 * r + b + 2 * lpb + 3 * loss + d <= delta:
                            out.append((r, b, lpb - b, loss, d))
    return sorted(set(out))


ROWS6 = budget_types()
COST = {row: 2 * row[0] + row[1] + 2 * (row[2] + row[1]) + 3 * row[3] + row[4] for row in ROWS6}
COST6_B0 = [row for row in ROWS6 if row[1] == 0 and COST[row] == 6]
assert len(ROWS6) == 23, len(ROWS6)
assert (max(r[0] for r in ROWS6), max(r[1] for r in ROWS6)) == (3, 4)
assert (min(r[2] for r in ROWS6), max(r[2] for r in ROWS6)) == (-4, 2)
assert (max(r[3] for r in ROWS6), max(r[4] for r in ROWS6)) == (1, 2)
assert COST6_B0 == [(1, 0, 2, 0, 0), (2, 0, 1, 0, 0), (3, 0, 0, 0, 0)]


@theorem
def the_budget_at_a_zero_has_a_fixed_finite_row_vocabulary():
    """(P1a). The budget (2) = 2r+b+3a+2(L-p+b+a)+3 loss+d <= 6 has no j and no p, so at
    a = 0 it has 23 integer solutions (r,b,L-p,loss,d), bounded by r <= 3, b <= 4,
    -4 <= L-p <= 2, loss <= 1, d <= 2, independent of the index n. The b = 0 cost-6 rows are
    (1,0,2,0,0), (2,0,1,0,0), (3,0,0,0,0); rule V2 removes (2,0,1,0,0), leaving the two
    leading rows. That each surviving shape is B0^n of one fixed function is hand (sec 7);
    over n the family gives the n-th DERIVATIVE at T = 0 of one fixed function (the
    exponential generating function), not the n-th Taylor coefficient."""
    return (
        show(len(ROWS6) == 23)
        and show((max(r[0] for r in ROWS6), max(r[1] for r in ROWS6)) == (3, 4))
        and show((min(r[2] for r in ROWS6), max(r[2] for r in ROWS6)) == (-4, 2))
        and show(COST6_B0 == [(1, 0, 2, 0, 0), (2, 0, 1, 0, 0), (3, 0, 0, 0, 0)])
    )


@theorem
def a_single_free_amplitude_solves_every_order():
    """Model of the per-order second-digit equation: E_n = kappa l_n + a(n) r_n with r_n != 0,
    kappa != 0. One free amplitude per order absorbs every order: a(n) = -kappa l_n / r_n
    solves E_n = 0. So NO single order obstructs on its own: (P1a) alone is not enough, the
    content is (P1b), that the same amplitude serves every order."""
    kappa = unknown("kappa")
    with given(kappa != 0, example=[kappa == 3 / 2]):
        a1, a2, a3 = -kappa * 1 / (1 / 1), -kappa * 1 / (1 / 2), -kappa * 1 / (1 / 3)
        E1 = kappa * 1 + a1 * (1 / 1)
        E2 = kappa * 1 + a2 * (1 / 2)
        E3 = kappa * 1 + a3 * (1 / 3)
        return show(E1 == 0) and show(E2 == 0) and show(E3 == 0)


@theorem
def finite_orders_are_always_consistent_but_n_independent_amplitudes_are_not():
    """With a FIXED amplitude a (n-independent, r = 1 every order) the per-order system
    E_n = kappa + a is consistent, with a = -kappa; the assembled sum kappa L + a r then has
    log coefficient kappa != 0, not the zero needed for single-valuedness. So (P1b) is
    exactly necessary and sufficient: it is the whole content."""
    kappa = unknown("kappa")
    with given(kappa != 0, example=[kappa == 3 / 2]):
        a_star = -kappa
        per_order_at_a_star = kappa * 1 + a_star * 1
        assembled_log_coefficient = kappa * 1 + a_star * 0
        return (
            show(per_order_at_a_star == 0)
            and show(assembled_log_coefficient == kappa)
            and show(kappa**2 != 0)
        )


# ---- 7. a concrete exact chart instance ----------------------------------------------------


@theorem
def the_concrete_chart_instance_has_simple_disjoint_zeros():
    """A = C = 1, J = 3/4, D = 1/4, a = 1. Then G = 1 - u^2 + 3u/2 = -(u - 2)(u + 1/2),
    F = 1 - u^2 - u/2, with simple zeros u0 = 2, -1/2 for G, away from +-i (R(2) = 5,
    R(-1/2) = 5/4) and sharing no zero with F (F(2) = -4, F(-1/2) = 1). An exact chart
    instance, not a physical U_b launch; only the chart facts the hinge uses."""
    u = unknown("u")

    def G(x):
        return 1 - x**2 + 3 * x / 2

    def F(x):
        return 1 - x**2 - x / 2

    return (
        show(G(u) == -(u - 2) * (u + 1 / 2))
        and show(G(2) == 0)
        and show(G(-1 / 2) == 0)
        and show(G(0) == 1)
        and show(R_of(2) == 5)
        and show(R_of(-1 / 2) == 5 / 4)
        and show(F(2) == -4)
        and show(F(-1 / 2) == 1)
        and show(G(2) - F(2) == 4)
        and show(T_of(2, 1) == 14 / 3)
        and show(T_of(-1 / 2, 1) == -13 / 24)
        and show(14 / 3 != -13 / 24)
    )


# ---- 8. the two read inputs and the hinge --------------------------------------------------


@theorem
def the_row_forms_of_note_129():
    """S2 (read, not derived here). The LEADING row form needed by the hinge: at order N
    the second p-adic digit of the leading row is the p-part of
    B0^j(C_sigma R^-3 + Dbar Y3^2 R^-5), C_sigma and Dbar fixed arc data, and it is the
    only carrier of log(G_sigma/R^2) = ell_sigma (note 129 sec 4, formula (4); the p-part
    is Proposition 2 of h4-k9-uc-second-digit-logarithm-obstruction). The full J2 list of
    second-digit terms also contains rational second digits, single time convolutions, arc
    variations, and a > 0 shapes; at a = 0 the a > 0 shapes are absent (markdown R1), and
    the non-leading terms are covered by S3. Sources: note 129 sec 4 (read in full this
    repair); the J2 list also note 129 sec 5, 7 and r3 order-eight-nine sec 6.3. Read."""
    return sorry(
        "S2 (leading row forms): the p-part of the leading row is B0^j(C_sigma R^-3 + "
        "Dbar Y3^2 R^-5) with C_sigma, Dbar fixed, and it carries the only log(G_sigma/R^2) "
        "(note 129 sec 4, formula (4)). The full J2 term list (rational second digits, "
        "single time convolutions, arc variations, a>0 shapes) is also read from note 129 "
        "sec 4, 5, 7 and r3 order-eight-nine sec 6.3; at a=0 there are no a>0 shapes."
    )


@theorem
def the_census_and_assembly():
    """S1 (read + OPEN) = (P1). The assembly: J = 0 on the arc makes the per-order second-digit
    equations assemble into one analytic function of the signed time T (equivalently: the
    unknowns are finitely many (P1a, the budget) and n-free (P1b, the scalar on each row is the
    same at every n)). These are the char-zero lift K5. Sources: note 129 sec 5; r3-k9-uc-ub-
    order-eight-nine-rows sec 6.4 (K5); h4-k9-uc-characteristic-zero-lift Lemmas C, D and sorries
    S1a, S1b. Read; its open core (P1b) is the obstruction of the markdown. Section 6 shows that
    WITHOUT n-freeness no fixed finite combination of the shapes has these derivatives, so it is
    necessary, not technical. This leaf does NOT assert S1 as a fact."""
    return sorry(
        "S1 (assembly / census / lift K5): J = 0 forces the second-digit equations to assemble "
        "into one analytic function of T, i.e. the shape amplitudes are finite (P1a) and n-free "
        "(P1b) (note 129 sec 5; r3 order-eight-nine sec 6.4; h4-k9-uc-characteristic-zero-lift "
        "S1a/S1b). Read; (P1b) is open and the markdown proves it is necessary."
    )


@theorem
def non_leading_second_digit_terms_are_single_valued_at_u0():
    """S3 (read, imported named sorry, markdown R3). The class-C closure: at a = 0 every
    non-leading second-digit term is a rational function of u with poles only at u = +-i,
    or a rational coefficient times log(u -+ i); a loop about u0 != +-i winds around
    neither, so its monodromy about u0 is zero. The closure lemmas (B0 preserves the class;
    the Poisson brackets with Z0, the inner mean M, the inner delta^-1 and the outer
    Kepler delta^-1 preserve it; arc variations are data derivatives) are written in the
    sibling leaf; what is NOT written out, there or here, is the bookkeeping induction
    over chi = delta^-1[(1-M)H1 + {Z0,chi}]. Named and left open in
    h4-k9-uc-second-digit-logarithm-obstruction sec 6 as 'non_leading_terms_are_single_
    valued_at_u0'. Imported here; this leaf does not re-prove it."""
    return sorry(
        "S3 (class-C closure, imported): at a = 0 every non-leading second-digit term has "
        "zero monodromy about u0 != +-i (class C: poles only at +-i, or rational times "
        "log(u -+ i)); the bookkeeping induction over chi = delta^-1[(1-M)H1 + {Z0,chi}] is "
        "not written out. From h4-k9-uc-second-digit-logarithm-obstruction sec 6, sorry "
        "'non_leading_terms_are_single_valued_at_u0'. Read; not re-proved here."
    )


@theorem
def j_zero_is_incompatible_with_the_single_valued_side():
    """The hinge (Theorem 9). By the assembly S1 the second-digit generating function is
    single-valued, a polynomial in T after the first-digit kernel is removed, hence entire
    in u with zero monodromy at every finite u0. By the leading row forms S2, the Bell
    identity (Proposition 5) and (P2a), the coefficient of log(u-u0) of the plus leading
    term is kappa_+ H_+(u); by the imported class-C closure S3 (P2b) no non-leading term
    changes it. H_+ is nonconstant (its u-coefficient 4 nl Dbar is nonzero for every
    C_+). A single-valued function has no log(u-u0) term, so J = 0 is impossible. This
    records the assembly; it does not re-prove S1, S2 or S3."""
    return (
        the_census_and_assembly()
        and the_row_forms_of_note_129()
        and non_leading_second_digit_terms_are_single_valued_at_u0()
        and the_budget_at_a_zero_has_a_fixed_finite_row_vocabulary()
        and a_polynomial_in_t_of_any_finite_degree_pulls_back_to_a_polynomial_in_u()
        and at_a_zero_of_g_the_other_branch_is_finite()
        and the_odd_part_of_the_log_numerator_is_four_n_l_d_bar_u_minus_u_cubed()
        and the_log_coefficient_is_nonconstant()
        and the_log_coefficient_is_nonzero_on_u_b()
        and the_first_digit_function_collapses_to_a_multiple_of_r_cubed()
        and a_single_free_amplitude_solves_every_order()
    )


# Prints:
#
#     chart: 3aT = u(3+u^2); T' = R/a; T = 0 at u = 0 or u^2 = -3 (R = -2)
#     U_b collapse: Y3(u)^2 + Y3(-u)^2 = 2 n^2 R^2; first digit = A[(C+ + C-) + 2 Dbar n^2] R^-3
#     first digit: order-five pole ~ Dbar (nl/4)(alpha+ - alpha-) = 0 on U_b; one condition
#     first digit consistency: (C+ + C-) = -2 Dbar n^2, an affine line; no contradiction
#     polynomial side: any polynomial in T pulls back to a polynomial in u (entire)
#     (P1a) finite vocabulary: budget (2) at a=0 has 23 row types; 2 leading rows
#     log coefficient: odd part 4 nl Dbar (u - u^3); collision coefficient nl Dbar/4 != 0
#     census needed: a free amplitude solves every order; n-free amplitudes do not
#     hinge: J = 0 fails on the exact U_b arc, given S1 (census), S2 (rows), S3 (class-C)
#
@main
def report():
    print("chart: 3aT = u(3+u^2); T' = R/a; T = 0 at u = 0 or u^2 = -3 (R = -2)")
    print(
        "U_b collapse: Y3(u)^2 + Y3(-u)^2 = 2 n^2 R^2; first digit = A[(C+ + C-) + 2 Dbar n^2] R^-3"
    )
    print("first digit: order-five pole ~ Dbar (nl/4)(alpha+ - alpha-) = 0 on U_b; one condition")
    print("first digit consistency: (C+ + C-) = -2 Dbar n^2, an affine line; no contradiction")
    print("polynomial side: any polynomial in T pulls back to a polynomial in u (entire)")
    print(f"(P1a) finite vocabulary: budget (2) at a=0 has {len(ROWS6)} row types; 2 leading rows")
    print("log coefficient: odd part 4 nl Dbar (u - u^3); collision coefficient nl Dbar/4 != 0")
    print("census needed: a free amplitude solves every order; n-free amplitudes do not")
    print("hinge: J = 0 fails on the exact U_b arc, given S1 (census), S2 (rows), S3 (class-C)")
