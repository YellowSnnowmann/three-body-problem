"""h4-k5-tie-degenerate-launches-cover (fourth pass): the degenerate apsidal launches of the
note-187 tie.

Slug h4-k5-tie-degenerate-launches-cover (core k5-tie; node H7/H77 of LEAF_B.md; the repair of
note 187).  The lemma: assemble the launches note 187 cannot reach -- U_a (nl -> 0), U_b
(x = n^2 - l^2 -> 0 with N2 -> 0), U_c (low-spin plunge) -- into the note-187 contradiction as
cases, or record each precisely open; prove at least one case closes and name the residual.

THIS PASS KEEPS THE THIRD PASS'S REFUTATION OF THE SECOND PASS'S NEAR-U_b CLOSURE.  The second
pass compared the fifth-order pole at BOTH critical points u = +-i and claimed the octupole
Duhamel row O7 contributes s*beta*w^2 at u = +i and -s*beta*conj(w)^2 at u = -i (a conjugate pair
WITH A SIGN FLIP), so the sum of the two conditions is s*beta*(w^2 - conj(w)^2) = 4 i s beta nl,
nonzero because |nl| >= mu; hence the O7 scalar s = 0 and then x = 0.  THAT SIGN FLIP IS FALSE.

The O7 row is an integral: its time function is (1/G_s)(T) . int_0^T W_s(s) ds, whose leading
pole comes from the integrand W R of pole SIX (r3-k9-uc-ub-order-ten-row-J5 sec 7), so the
leading factor at the collision is power SIX.  A sixth power does not flip sign between u = +i
and u = -i: (-2i)^-6 = (2i)^-6.  So O7's pole-five coefficient at u = -i is the SAME scalar times
conj(w)^2, with the SAME constant as at u = +i -- a conjugate pair with NO sign flip.

Consequences, all checked or derived below:
  * Adding the two conditions NO LONGER gives s*beta*4 i nl; it gives 2 s*beta*x.  The second
    pass's mechanism (force s = 0 via nl != 0) is invalid.
  * The corrected addition plus difference gives -c_D x^2 = 2 i nl*(sigma x) - x*(c_D x
    + 2 i sigma nl) = 0, hence x^2 = 0 to every t-order where only the D row and O7 sit at pole
    five, i.e. to t-order below 2l.  Therefore kappa_0 = ord_t x >= l (x = O(s), s = t^l), NOT
    >= 2l.  The excluded strip is theta < 1, NOT the second pass's theta < 2.
  * The exact U_b set (x = 0 identically) forces the O7 scalar to vanish and leaves differences
    6, 7, 8 without a contradiction; the first fixed nonzero scalar is the difference-nine
    logarithm (K4/K5, unwritten).
  * U_a (nl -> 0) provably stops at Sigma; U_c is outside note 187.

THIS PASS GOES PAST the third pass.  Three new results:
  * Lemma A (flip parity): a row with singular factor R^-m has pole-coefficient ratio (-1)^m
    between u = -i and u = +i.  The D row is m = 5 (flips); O7 is the integral of a pole-six
    integrand, so m = 6 (does not flip).  The parity is the power of the singular factor, not the
    pole order.  Machine-checked.
  * Theorem B (leading pair): for rho = ord_t x > l the t-order-l conditions FORCE the O7 scalar
    sigma = 0 (since x^{(l)} = 0 and w_0^2 = 2 i n_0 l_0 != 0), after which the D row alone at
    order rho forces x^{(rho)} = 0, contradicting rho = ord_t x.  So rho in (l, 2l) is EXCLUDED and
    the open part of the near-U_b band is the single knife-edge rho = l, not the interval
    [l, 2l).  The third pass only wrote that rho = l "is not excluded".
  * Theorem C (order 2l): at the knife-edge the sum of the two critical-point conditions is a
    tautology below t-order 2l but is LIVE at 2l, where it is 2 sigma beta_0 x^{(l)} plus the
    difference-eight rows' pole-five sum.  The two-tide row's pole-six condition forces c_+ = c_-
    (killing its own pole-five sum), the M_p/p rows vanish (J2), and the only other candidate is
    the M_p/p^2 row (S-Mp2), whose pole is 1 + 2k by Lemma PC(b).  If that pole is <= 4 the
    knife-edge closes and the boundary becomes theta < 2; if it is EXACTLY FIVE the boundary
    stays theta < 1; if it is >= 7 the row is unique at that top pole at t-order 2l, so its
    scalar is forced to vanish before it reaches pole five, and the knife-edge again closes.
    The surviving branch is the single pole count equal to five.

The program checks the polynomial / rational / pair-complex identities.  chemlean has no power
series, so the analytic steps (pole orders, the R^-6 integral, the pole table, the t-order rule,
K4/K5, the kick) are named `sorry` here and written out in the markdown.

Joins made by reading (the markdown lists each with its source and read/quoted status):
  J1  chart G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, Y3(u) = n(1-u^2)+2lu, g_s = (1,-s i,0)/2,
      A = N.g_+, C = N.g_-, J = P.g_+, D = P.g_-, AD+JC = -nl/2.  Note 187 sec 2, h77 sec 0. Read.
  J2  rows, order rules, Laurent read-offs.  Notes 129 (2)-(4), 130 sec 1, 187 sec 2-4, through
      the r2/r3 k5/k9 leaves.  Read.
  J3  radial column scalar kappa_p e_1(t^p), a possibly zero multiple of phi.  Leaf
      h4-k5-tie-radial-column-dichotomy, given NF/OR/ID/AR/W0.  Read.
  J4  the Delta <= 8 pole table CORRECTED to include O7 (diff 7, pole 5); the t-order rule.
      r2-g6b-order-seven-row sec 4.3-5 (read in full); r3-k9-uc-ub-order-ten-row-J5 sec 6-7
      (read in full).  Read.
  J5  near-coincident minor m = 3, one-power 1/|nl| loss; merged-limit kernel Result 3.
      r2-g6b-near-coincident-minor, r2-g6b-merged-limit-kernel.  Read in full.
  J6  low-spin plunge point-mass identities and the near/mid split P0(mu,S,sense); KM.
      r2-g6b-low-spin-plunge-Uc, r3-k9-uc-uc-p0-threshold-computation.  Read in full.
  J7  Q-fixed quantifier and bad set B(A).  r3-k5-tie-wieferich-per-prime-audit sec 2, 3, 5. Read.
"""

from fractions import Fraction

from chemlean import *

u = unknown("u")
A, C = unknown("A"), unknown("C")
J, D = unknown("J"), unknown("D")
n, l = (unknown(x) for x in ("n", "l"))  # noqa: E741
N1, N2 = (unknown(x) for x in ("N1", "N2"))
A0, D129 = unknown("A0"), unknown("D129")
Gh, E, delta = unknown("Gh"), unknown("E"), unknown("delta")


def R(x):
    return 1 + x**2


def X(x):
    return 1 - x**2


def Yh(x):
    return 2 * x


def Y3(x):
    return n * (1 - x**2) + 2 * l * x


def G(x):
    return A * (1 - x**2) + 2 * J * x


def F(x):
    return C * (1 - x**2) - 2 * D * x


def cm(x, y):  # complex numbers as (re, im) pairs
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cneg(x):
    return (-x[0], -x[1])


def cpow(x, k):
    r = (Fraction(1), Fraction(0))
    for _ in range(k):
        r = cm(r, x)
    return r


I2 = (Fraction(0), Fraction(2))
INV2I = (Fraction(0), Fraction(-1, 2))  # 1/(2i) = -i/2
I2M5 = cpow(INV2I, 5)  # (2i)^-5 = -i/32
I2M6 = cpow(INV2I, 6)  # (2i)^-6 = -1/64
INVNEGI2 = cneg(INV2I)  # 1/(-2i) = i/2
NEGI2 = cneg(I2)  # -2i


# =====================================================================================
# 0. the two exact chart identities (J1)
# =====================================================================================


@theorem
def cross_identity_AF_minus_CG():
    """A F - C G = -2 u (AD + JC) = nl u, since AD + JC = -nl/2 (J1)."""
    return show(A * F(u) - C * G(u) == -2 * u * (A * D + J * C))


@theorem
def rho_fourth_is_the_sum_of_squares():
    """(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2 = rho^4."""
    return show((n**2 - l**2) ** 2 + (2 * n * l) ** 2 == (n**2 + l**2) ** 2)


@theorem
def order_six_pair_splits_into_two_products():
    """P+ = N1 x + N2 y, P- = N1 x - N2 y with x = n^2-l^2, y = 2nl."""
    x = n**2 - l**2
    y = 2 * n * l
    Pp = N1 * x + N2 * y
    Pm = N1 * x - N2 * y
    return show(Pp + Pm == 2 * N1 * x) and show(Pp - Pm == 2 * N2 * y)


# =====================================================================================
# 1. THE CORRECTED O7 POLE PAIR (the refutation of the second pass)
# =====================================================================================


@theorem
def odd_power_of_two_i_flips_even_power_does_not():
    """(-2i)^-5 = -(2i)^-5 (odd power flips) but (-2i)^-6 = (2i)^-6 (even power does not).

    The leading factor at the collision u = +-i is (u -+ i)^-m; between the two points it is
    (2i)^-m at +i and (-2i)^-m at -i.  For m odd that flips, for m even it does not."""
    return (
        show(cpow(INVNEGI2, 5) == cneg(I2M5))
        and show(cpow(INVNEGI2, 6) == I2M6)
        and show((Fraction(-1, 64), Fraction(0)) == I2M6)
        and show((Fraction(0), Fraction(-1, 32)) == I2M5)
    )


@theorem
def order_six_row_is_proportional_to_R_minus_five():
    """Note 187 sec 4: the order-six fixed function is
    Phi_D = [A Y3(u)^2 + C Y3(-u)^2] / R^5, and Y3(u)^2 + Y3(-u)^2 = 2[n^2(1-u^2)^2 + 4l^2u^2].
    Its pole-five leading factor is R^-5, i.e. power FIVE: it flips sign between u = +-i."""
    return (
        show(Y3(u) ** 2 + Y3(-u) ** 2 == 2 * (n**2 * (1 - u**2) ** 2 + 4 * l**2 * u**2))
        and show(X(u) ** 2 - Yh(u) ** 2 == 8 + (u**2 + 1) * (u**2 - 7))
        and show(X(u) ** 2 - Yh(u) ** 2 == 2 * X(u) ** 2 - R(u) ** 2)
    )


@theorem
def collision_values_of_the_even_shape():
    """At u^2 = -1: X^2 - Yh^2 = 8 and X^2 = 4 (as the fixed values, since X^2-4 = (u^2+1)(u^2-3)).
    Also Y3(u) +- Y3(-u) = 2n(1-u^2) +- 4lu, so Y3(i) = 2w and Y3(-i) = 2 conj(w)."""
    return (
        show(X(u) ** 2 == 4 + (u**2 + 1) * (u**2 - 3))
        and show(Y3(u) - Y3(-u) == 4 * l * u)
        and show(Y3(u) + Y3(-u) == 2 * n * (1 - u**2))
    )


@theorem
def D_row_pole_pair_flips_sign():
    """The D row's pole-five coefficients (on U_b, A = C): 8 A x (2i)^-5 at u = +i and the
    NEGATIVE of that at u = -i, because the leading factor R^-5 is power five."""
    x = n**2 - l**2
    plus = cm((8 * A0 * x, 0), I2M5)
    minus = cm((8 * A0 * x, 0), cneg(I2M5))
    return show(plus == cm((8 * A0 * x, 0), I2M5)) and show(minus == cneg(plus))


@theorem
def O7_emerges_with_power_six_and_does_not_flip():
    """O7's time function is (1/G_s) int_0^T W_s ds; the integrand W R has pole six, so the
    leading factor at the collision is power SIX.  Its leading coefficient is proportional to
    Y3(+-i)^2 = 4 w^{+-2} times that factor, with the SAME scalar.  Since (-2i)^-6 = (2i)^-6,
    the two coefficients are c w^2 at +i and c conj(w)^2 at -i, with the same c -- NO flip."""
    w2 = (n**2 - l**2, 2 * n * l)  # w^2
    w2c = (n**2 - l**2, -2 * n * l)  # conj(w)^2
    plus = cm(w2, I2M6)
    minus = cm(w2c, I2M6)  # the SAME constant (2i)^-6, not its negative
    return (
        show(plus == cm((n**2 - l**2, 2 * n * l), I2M6))
        and show(minus == cm((n**2 - l**2, -2 * n * l), I2M6))
        and show(cpow(INVNEGI2, 6) == I2M6)
    )


@theorem
def sum_and_difference_of_w_squared():
    """w^2 + conj(w)^2 = 2 Re(w^2) = 2x;  w^2 - conj(w)^2 = 4 i nl."""
    w2 = (n**2 - l**2, 2 * n * l)
    w2c = (n**2 - l**2, -2 * n * l)
    return show(cadd(w2, w2c) == (2 * (n**2 - l**2), 0)) and show(
        cadd(w2, cneg(w2c)) == (0, 4 * n * l)
    )


@theorem
def the_second_pass_addition_is_false():
    """The second pass added the two conditions WITH a sign flip on O7, getting
    s*beta*(w^2 - conj w^2) = 4 i s beta nl.  With the same-sign O7 the sum is
    s*beta*(w^2 + conj w^2) = 2 s beta x (real), proportional to x, not to nl."""
    sb = unknown("sb")  # the common scalar s*beta
    x = n**2 - l**2
    w2 = (x, 2 * n * l)
    w2c = (x, -2 * n * l)
    true_sum = cadd(cm((sb, 0), w2), cm((sb, 0), w2c))  # sb*(w^2 + conj w^2)
    false_sum = cadd(cm((sb, 0), w2), cm((sb, 0), cneg(w2c)))  # sb*(w^2 - conj w^2)
    return (
        show(true_sum == (2 * sb * x, 0))
        and show(false_sum == (0, 4 * sb * n * l))
        and show(cadd(true_sum, cneg(false_sum)) == (2 * sb * x, -4 * sb * n * l))
    )


@theorem
def corrected_sum_is_a_tautology_at_the_live_order():
    """The corrected same-sign O7 makes the two critical-point conditions NOT independent.  At a
    t-order k with l <= k < 2l the coefficient x^{(k-l)} is already 0 (forced by the D row alone
    at order k-l < l), so the sum sigma*(w^2 + conj(w)^2)^{(k-l)} = 2 sigma x^{(k-l)} = 0 is the
    identity 0 = 0.  The second pass's sum, 4 i sigma nl^{(k-l)}, is nonzero and forced
    sigma = 0.  This is the whole refutation of its near-U_b closure."""
    sb = unknown("sb")
    with given(n**2 - l**2 == 0, example=[n == 1, l == 1]):
        w2 = (n**2 - l**2, 2 * n * l)
        w2c = (n**2 - l**2, -2 * n * l)
        corrected_sum = cadd(cm((sb, 0), w2), cm((sb, 0), w2c))
        second_sum = cadd(cm((sb, 0), w2), cm((sb, 0), cneg(w2c)))
        return show(corrected_sum == (0, 0)) and show(second_sum == (0, 4 * sb * n * l))


@theorem
def formal_solution_at_kappa_one_exists():
    """The corrected bound kappa_0 >= l does not improve.  The pair's first equation at t-order l
    is c_D x_l + 2 i s_b nl^{(0)} = 0, ONE equation in the two unknowns x_l, s_b (nl^{(0)} != 0
    because |nl| >= mu), solved by x_l = -2 i s_b nl^{(0)} / c_D != 0 for s_b != 0.  So
    kappa_0 = l is not excluded; the second pass's blanket kappa_0 >= 2l was wrong."""
    cD, sb, nl0 = unknown("cD"), unknown("sb"), unknown("nl0")
    with given(cD != 0, nl0 != 0, sb != 0, example=[cD == 1, sb == 1, nl0 == 1]):
        xl = -2 * sb * nl0 / cD
        return show(cD * xl + 2 * sb * nl0 == 0) and show(xl != 0)


@theorem
def corrected_bound_is_theta_at_least_one():
    """The D row alone forces kappa_0 >= l (x = O(s), s = t^l).  With the band |x| >= mu s^theta
    one has kappa_0 <= l theta, so l theta >= l, i.e. theta >= 1.  The excluded strip is
    theta < 1, NOT the second pass's theta < 2."""
    k0, ll, th = unknown("k0"), unknown("ll"), unknown("th")
    with given(k0 >= ll, k0 <= ll * th, ll > 0, example=[k0 == 1, ll == 1, th == 2]):
        return show(ll <= k0) and show(ll <= ll * th)


# =====================================================================================
# 1b. THE FLIP PARITY, THE LEADING PAIR, AND THE KNIFE-EDGE (this pass, new)
# =====================================================================================


@theorem
def power_of_two_i_flip_parity():
    """Lemma A.  A row whose collision singularity is (analytic) . R^-m has pole-coefficient
    ratio (-1)^m between u = -i and u = +i, because (u + i)^-m = (2i)^-m at u = i and
    (u - i)^-m = (-2i)^-m = (-1)^m (2i)^-m at u = -i.  So (-2i)^-m = (-1)^m (2i)^-m: odd m
    flips, even m does not.  The D row has m = 5 (flips); O7 is the integral of a pole-SIX
    integrand, so its effective m is 6 (does not flip).  The flip parity is the power of the
    singular factor, NOT the pole order."""
    return (
        show(cpow(INVNEGI2, 5) == cneg(I2M5))
        and show(cpow(INVNEGI2, 6) == I2M6)
        and show(cpow(INVNEGI2, 7) == cneg(cpow(INV2I, 7)))
        and show(cpow(INVNEGI2, 8) == cpow(INV2I, 8))
    )


@theorem
def order_six_pole_coefficients_in_A_C():
    """2 P_+ = 2A w^2 + 2C conj(w)^2 = 2(N1 x + N2 y) and 2 P_- = 2A conj(w)^2 + 2C w^2 =
    2(N1 x - N2 y), with 2A = N1 - i N2, 2C = N1 + i N2, w^2 = x + i y, x = n^2 - l^2, y = 2nl.
    Hence P_+ = N1 x + N2 y and P_- = N1 x - N2 y: the order-six pole pair, machine-checked."""
    twoA = (N1, -N2)
    twoC = (N1, N2)
    x = n**2 - l**2
    y = 2 * n * l
    w2 = (x, y)
    w2c = (x, -y)
    Pp = cadd(cm(twoA, w2), cm(twoC, w2c))
    Pm = cadd(cm(twoA, w2c), cm(twoC, w2))
    return show(Pp == (2 * (N1 * x + N2 * y), 0)) and show(Pm == (2 * (N1 * x - N2 * y), 0))


@theorem
def leading_pair_at_order_l_forces_sigma_zero():
    """Theorem B(ii), first step.  At t-order l, with l < rho = ord_t x so x^{(l)} = 0, the two
    critical-point conditions read sigma beta_0 w_0^2 = 0 and sigma beta_0 conj(w_0^2) = 0.  Their
    imaginary parts are +- 2 sigma beta_0 n_0 l_0, and n_0 l_0 != 0; with beta_0 != 0 this forces
    sigma = 0, i.e. the O7 row is ABSENT.  (K is the nonzero constant beta_0 . 2 n_0 l_0.)"""
    sb, K = unknown("sb"), unknown("K")
    with given(sb * K == 0, K != 0, example=[sb == 0, K == 1]):
        return show(sb == 0)


@theorem
def O7_scalar_witnesses_the_imaginary_part():
    """w_0^2 = 2 i n_0 l_0 because x(0) = n_0^2 - l_0^2 = 0.  As a pair it is (0, 2 n_0 l_0),
    purely imaginary, so sigma beta_0 times it is (0, 2 sigma beta_0 n_0 l_0): the coefficient
    the order-l conditions kill."""
    sb, b0, n0, l0 = unknown("sb"), unknown("b0"), unknown("n0"), unknown("l0")
    with given(n0**2 == l0**2):
        w2 = (n0**2 - l0**2, 2 * n0 * l0)
        return show(w2 == (0, 2 * n0 * l0)) and show(
            cm((sb * b0, 0), w2) == (0, 2 * sb * b0 * n0 * l0)
        )


@theorem
def knife_edge_is_the_only_survivor():
    """Theorem B.  The D row alone gives rho >= l (theta >= 1).  The leading pair (D, O7) gives:
    rho < l excluded (D alone); rho in (l, 2l) EXCLUDED (at order l, x^{(l)} = 0 forces sigma = 0,
    then the D row alone at order rho forces x^{(rho)} = 0, contradicting rho = ord_t x); rho = l
    is NOT excluded by the pair (one equation in the two unknowns x^{(l)}, sigma at order l, then
    one equation per order in (l,2l) introducing one new unknown x^{(k)}).  So a near-U_b arc
    inside any band theta in [1,2) has rho = l exactly: the open part is the knife-edge
    x = s/q(t), NOT the interval rho in [l, 2l)."""
    return (
        power_of_two_i_flip_parity()
        and leading_pair_at_order_l_forces_sigma_zero()
        and O7_scalar_witnesses_the_imaginary_part()
        and formal_solution_at_kappa_one_exists()
        and corrected_bound_is_theta_at_least_one()
        and sorry(
            "S-leadpair: below t-order 2l the only rows at pole five at the moving collision are "
            "the order-six D row (difference 6) and O7 (difference 7); every other row of the pole "
            "table 4.3 has pole <= 4 (the pole-table part of S-O7power; r2-g6b-order-seven-row "
            "sec 4.3-5 and r3-k9-uc-ub-order-ten-row-J5 sec 7)."
        )
    )


@theorem
def two_tide_row_pole_six_flips_but_forces_cplus_eq_cminus():
    """Theorem C, step 1.  The Delta-8 two-tide row's pole-six coefficient comes only from
    2(c_+ - c_-) X Yh / R^6 (the (c_+ + c_-) part is 2(c_+ + c_-) R^-4, pole four).  X Yh / R^6
    has (u-i)^-6 coefficient 4i(2i)^-6 and (u+i)^-6 coefficient -4i(2i)^-6: it FLIPS (X Yh is odd
    in u), but both are the SAME nonzero constant times (c_+ - c_-), so either pole-six condition
    forces c_+ = c_-.  After that the row is 2 c n^2 R^-4, pole four, no pole-five contribution."""
    plus = cm((0, 4), I2M6)
    minus = cm((0, -4), I2M6)
    return (
        show(plus == cm((0, 4), cpow(INVNEGI2, 6)))
        and show(minus == cneg(plus))
        and show(plus != (0, 0))
        and show(minus != (0, 0))
    )


@theorem
def order_two_l_sum_is_live_and_proportional_to_sigma_xl():
    """Theorem C, step 2.  At the knife-edge rho = l, the sum of the two critical-point conditions
    is the tautology 2 sigma beta_0 x^{(k-l)} = 0 for every t-order k < 2l (k - l < l = rho) and
    becomes LIVE at k = 2l.  The O7 part of the sum is sigma beta_0 (w^2 + conj w^2) = 2 sigma
    beta_0 x, coefficient-wise, so at order 2l it carries x^{(l)} != 0."""
    sb, b0 = unknown("sb"), unknown("b0")
    x = n**2 - l**2
    w2 = (x, 2 * n * l)
    w2c = (x, -2 * n * l)
    return (
        show(cadd(cm((sb * b0, 0), w2), cm((sb * b0, 0), w2c)) == (2 * sb * b0 * x, 0))
        and corrected_sum_is_a_tautology_at_the_live_order()
    )


@theorem
def square_zero_eliminates_the_knife_edge():
    """Theorem C, step 3.  The order-l difference equation gives x^{(l)} = -K sigma with
    K = 2 i beta_0 n_0 l_0 / c_D != 0; substituting into the order-2l sum sigma x^{(l)} = 0 gives
    sigma^2 = 0, hence sigma = 0 and then x^{(l)} = 0, contradicting rho = l.  The prover checks
    the pure square-zero elimination; the substitution itself is the named step S-elim."""
    sb = unknown("sb")
    with given(sb * sb == 0, example=[sb == 0]):
        return show(sb == 0)


@theorem
def mp2_pole_ladder_trichotomy():
    """Lemma PC(b): B0^k(R^{-1}) has pole 1 + 2k, with k a nonnegative integer tower depth.  The
    M_p/p^2 pole count therefore has exactly three branches: pole <= 3 (k <= 1), pole = 5 (k = 2),
    and pole >= 7 (k >= 3).  This is the arithmetic of the corrected Theorem C case split; in
    particular an odd pole above five is at least seven, so there is no pole-six branch."""
    k = unknown("k")
    with given(k >= 0, k <= 1, example=[k == 0]):
        low = show(1 + 2 * k <= 3)
    with given(k == 2, example=[k == 2]):
        five = show(1 + 2 * k == 5)
    with given(k >= 3, example=[k == 3]):
        high = show(1 + 2 * k >= 7)
    return low and five and high


@theorem
def knife_edge_closes_given_SMp2():
    """Theorem C, corrected trichotomy.  The difference-eight M_p/p^2 row (1,0,0,0,2,0,0) has
    pole 1 + 2k (Lemma PC(b), k a nonnegative integer).  If its pole is <= 4 (k <= 1), the
    order-2l sum is live and the knife-edge closes: sigma = 0 and x^{(l)} = 0, contradicting
    rho = l, so the near-U_b boundary becomes theta < 2.  If its pole is EXACTLY FIVE (k = 2),
    the order-2l sum carries the extra pole-five unknown M_p/p^2, the knife-edge survives, and
    the boundary stays theta < 1.  If its pole is >= 7 (k >= 3), the row is the unique row at
    that top pole at t-order 2l, so that top-pole condition forces its scalar to vanish before
    it can contribute at pole five; the sum then again closes the knife-edge and the boundary
    becomes theta < 2.  So the knife-edge closes UNLESS the M_p/p^2 pole is exactly five: the
    whole extension past theta < 1 is one pole count of one row."""
    return (
        two_tide_row_pole_six_flips_but_forces_cplus_eq_cminus()
        and order_two_l_sum_is_live_and_proportional_to_sigma_xl()
        and square_zero_eliminates_the_knife_edge()
        and mp2_pole_ladder_trichotomy()
        and sorry(
            "S-Mp2: the pole order at the moving collision of the difference-eight row "
            "(1,0,0,0,2,0,0) (M_p/p^2, shape 'a B0 tower on R^{-1}', scalar M_p/p^2).  It is "
            "1 + 2k if the tower is B0^k(R^{-1}) (h4-k5-tie-first-survivor-pole-ladder, Lemma "
            "PC(b)); the value of k for this row is not stated in r2/r3 and the row is flagged "
            "'unknown' in r3-k9-uc-ub-order-eight-nine-rows sec 2.  Not computed here."
        )
        and sorry(
            "S-elim: the substitution of the linear order-l relation x^{(l)} = -K sigma (K != 0) "
            "into the bilinear order-2l sum sigma x^{(l)} = 0, giving sigma^2 = 0 and then "
            "sigma = 0, x^{(l)} = 0.  Elementary algebra over the field; chemlean checks the pure "
            "square-zero step and the coefficient identities but cannot chain a bilinear "
            "elimination."
        )
    )


@theorem
def note_187_contradiction_on_F_ord():
    """Section 1 assembly.  On F_ord, per prime outside the finite bad set B(A), the order-six
    pole pair P_+, P_- has determinant 8 i nl (n^2 - l^2); the tie sign kappa_-/kappa_+ = (-1)^n q
    and the Q-fixed quantifier are read.  N1 = 0 makes both poles present and nonzero
    (P_+- = +-2 N2 nl, nl != 0, N2^2 >= l^2 > 0); the Wieferich primes are the absent radial case
    (present-or-absent, no infinitude used).  Nothing here reaches U_a, U_b or U_c."""
    return (
        cross_identity_AF_minus_CG()
        and order_six_pair_splits_into_two_products()
        and order_six_pole_coefficients_in_A_C()
        and sorry(
            "S-tie: the tie sign in one convention, kappa_-/kappa_+ = (-1)^n q, and the pair "
            "doubling on Sigma; read from r3-k5-tie-single-convention-derivation and "
            "r3-k5-tie-reality-parity-principle (join J3, the count n = k)."
        )
        and sorry(
            "S-Qfixed: the arc and its finite derivative list are fixed BEFORE the prime; the "
            "transfer to F_p outside B(A) (r3-k5-tie-wieferich-per-prime-audit sec 2, 3, 5)."
        )
    )


# =====================================================================================
# 2. U_b is outside note 187's hypotheses (scope)
# =====================================================================================


@theorem
def ub_x_vanishes_so_the_pair_dies():
    """On U_b = {n^2 = l^2, N2 = 0}: x = 0 and both order-six poles P+- vanish, so the
    hypothesis |x| >= m_x > 0 of note 187 fails."""
    x = n**2 - l**2
    y = 2 * n * l
    with given(n**2 == l**2, N2 == 0):
        return show(x == 0) and show(N1 * x + N2 * y == 0) and show(N1 * x - N2 * y == 0)


@theorem
def ub_witness_n_equals_l_three_fifths():
    """The exact witness n = l = 3/5, N = (4/5,0,3/5): x = 0, P+- = 0, nl = 9/25 != 0."""
    n0, l0 = Fraction(3, 5), Fraction(3, 5)
    N1_0, N2_0 = Fraction(4, 5), Fraction(0)
    x = n0**2 - l0**2
    y = 2 * n0 * l0
    return show(x == 0) and show(N1_0 * x + N2_0 * y == 0) and show(n0 * l0 == Fraction(9, 25))


@theorem
def ub_data_is_A_equals_C_equals_N1_over_2():
    """A = (N1 - i N2)/2 and C = (N1 + i N2)/2; on U_b (N2 = 0) both equal N1/2."""
    twoA = (N1, -N2)
    twoC = (N1, N2)
    with given(N2 == 0):
        return show(twoA == (N1, 0)) and show(twoC == (N1, 0)) and show(twoA == twoC)


# =====================================================================================
# 3. U_b: the exact set -- differences 6, 7, 8 give no contradiction
# =====================================================================================


@theorem
def ub_exact_set_pole_five_is_x_times_eight():
    """On the exact set x = 0 identically: the order-six function collapses to A0*K(t)*R^-3 (the
    same shape C_sigma/R^3 as the lower r = 3 row), so the R^(-5) coefficient vanishes."""
    with given(n**2 == l**2):
        coef = A0 * D129 * (n**2 - l**2) * (X(u) ** 2 - Yh(u) ** 2)
        return show(coef == 0)


@theorem
def delta_eight_two_tide_row_splits():
    """The Delta-8 two-tide row on U_b is n^2[c_+(X+Yh)^2 + c_-(X-Yh)^2]/R^6
    = n^2[(c_+ + c_-) R^2 + 2(c_+ - c_-) X Yh]/R^6."""
    cp, cn = unknown("cp"), unknown("cn")
    lhs = cp * (X(u) + Yh(u)) ** 2 + cn * (X(u) - Yh(u)) ** 2
    rhs = (cp + cn) * (X(u) ** 2 + Yh(u) ** 2) + 2 * (cp - cn) * X(u) * Yh(u)
    return show(lhs == rhs)


@theorem
def delta_eight_collision_XYh_is_nonzero():
    """At u = i, X = 2 and Yh = 2i, so X*Yh = 4i != 0.  Carried as pairs: (2,0)*(0,2)=(0,4)."""
    return show(cm((2, 0), (0, 2)) == (0, 4)) and show((0, 4) != (0, 0))


@theorem
def delta_eight_one_equation_two_unknowns():
    """After the pole-6 condition forces c_+ = c_-, the pole-4 equation is 2 c + gamma = 0
    (c = c_+ = c_-, gamma the four-tide scalar): one equation, two unknowns; both the trivial
    (0,0) and the nonzero (1,-2) solve it, so no contradiction."""
    return show(2 * 0 + 0 == 0) and show(2 * 1 + (-2) == 0)


@theorem
def level_arithmetic_Q10_is_one_level_below_the_order_seven_row():
    """N(j) + 4 = N(j+1) + 1 with N(j) = 2p + 6 + 3j.  The order-ten single tide sits one power
    of p below the difference-seven equation at j+1; it is not the leading obstruction."""
    j = unknown("j")
    p = unknown("p")
    N = 2 * p + 6 + 3 * j
    return show(2 * p + 6 + 3 * (j + 1) + 1 == N + 4)


# =====================================================================================
# 4. U_a: the merged kernel, the one-power loss, and the Sigma obstruction
# =====================================================================================


@theorem
def normalised_quadratics_differ_by_delta_u():
    """Fh - Gh = delta u, with Fh = F/C, Gh = G/A and delta = nl/(AC).  This is the normalised
    form of A F - C G = nl u (J1: A D + J C = -nl/2), and the program checks the division, not
    only the underlying cross identity."""
    with given(
        -n * l / 2 == A * D + J * C,
        A != 0,
        C != 0,
        example=[A == 1, C == 1, J == 0, D == 0, n == 1, l == 0],
    ):
        return show(F(u) / C - G(u) / A == n * l * u / (A * C))


@theorem
def nl_zero_merges_the_quadratics():
    """On nl = 0 (Sigma contains these), A F - C G = nl u = 0, so F = (C/A) G: the two signed
    quadratics have the SAME zero set.  The disjoint-pole comparison of note 187 cannot run."""
    with given(A * D + J * C == 0):
        return show(A * F(u) - C * G(u) == 0) and show(A * F(u) == C * G(u))


@theorem
def psi_telescoping_change_of_coordinates():
    """E^a - Gh^a = delta u S_a, S_1 = 1, S_2 = E+Gh, S_3 = E^2+EGh+Gh^2."""
    with given(Gh + delta * u == E):
        d = delta * u
        return (
            show(E - Gh == d)
            and show(E**2 - Gh**2 == d * (E + Gh))
            and show(E**3 - Gh**3 == d * (E**2 + E * Gh + Gh**2))
        )


@theorem
def ua_change_of_coordinates_is_unit_lower_triangular():
    """c_G phi_G + c_F (phi_G + psi) = (c_G + c_F) phi_G + c_F psi: the change of coordinates
    (c_G, c_F) -> (s_a, delta c_F) is unit lower triangular, so the leading kernel is the sum
    coordinate s_a = 0, not a relation on the difference coordinate."""
    cG, cF, phiG, psi = (unknown(t) for t in ("cG", "cF", "phiG", "psi"))
    return show(cG * phiG + cF * (phiG + psi) == (cG + cF) * phiG + cF * psi)


@theorem
def pole_ratio_identity_at_the_two_zeros():
    """z1 z2 = -1 and z1^3(z1 R(z2)^2 - z2 R(z1)^2) = R(z1)^3 (Result 3: no rank drop)."""
    z1 = unknown("z1")
    with given(z1 != 0):
        z2 = -1 / z1
        return show(z1**3 * (z1 * R(z2) ** 2 - z2 * R(z1) ** 2) == R(z1) ** 3)


# =====================================================================================
# 5. U_c: outside note 187, and the point-mass picture
# =====================================================================================


@theorem
def uc_plunge_radius_identity():
    """a = K S/(2K-T), r_p = 2a - S = S T/(2K-T)."""
    S, T, K = (unknown(x) for x in ("S", "T", "K"))
    with given(2 * K - T != 0):
        a = K * S / (2 * K - T)
        return show(2 * a - S == S * T / (2 * K - T))


@theorem
def uc_semilatus_is_ST_over_K():
    """K P = S T (semi-latus rectum P = S T/K)."""
    S, T, K, P = (unknown(x) for x in ("S", "T", "K", "P"))
    with given(K * P == S * T, K != 0, example=[K == 2, P == 3, S == 3, T == 2]):
        return show(P == S * T / K)


@theorem
def uc_scope_fails_the_transverse_floor():
    """U_c (S T <= C0 Lg) is outside note 187's family: T >= mu and S > 0 would need
    S mu <= S T <= C0 Lg, which fails for large S because Lg = (ln S)^(2/3) grows slower than S."""
    S, T, mu = (unknown(x) for x in ("S", "T", "mu"))
    with given(mu <= T, S > 0, example=[S == 2, T == 3, mu == 1]):
        return show(S * mu <= S * T)


@theorem
def uc_pointmass_departs_from_a_fixed_apocentre():
    """The point-mass outer orbit at apocentre S with squared transverse speed T has binding
    B = T/(2S) - K/S.  Shown as the identity 2S B = T - 2K."""
    S, T, K = (unknown(x) for x in ("S", "T", "K"))
    with given(S != 0, example=[S == 10, T == 1, K == 2]):
        B = T / (2 * S) - K / S
        return show(2 * S * B == T - 2 * K)


# =====================================================================================
# 6. assembly: what closes, what is open
# =====================================================================================


@theorem
def near_strip_theta_below_one_closes():
    """The corrected near-U_b exclusion.  The D row alone forces x^{(k)} = 0 at every t-order
    k < l, because nothing else has pole five below t-order l (the difference-7 O7 row first
    contributes at t-order l).  So kappa_0 >= l, i.e. x = O(s).  Adding O7 does NOT improve this:
    with the true same-sign O7 the two critical-point conditions coincide at every order below
    2l -- their sum is 2 sigma x^{(k-l)} = 0, an identity.  The excluded strip is
    |x| >= mu s^theta with theta < 1; theta in [1,2) is NOT.  The second pass's theta < 2 came
    from a FALSE sign flip on O7.  The analytic inputs are the corrected pole table (only the D
    row and O7 at pole five below difference 8), the O7 leading structure (power six, no flip),
    and the t-order rule; the named `sorry` S-O7power collects them."""
    return (
        odd_power_of_two_i_flips_even_power_does_not()
        and order_six_row_is_proportional_to_R_minus_five()
        and O7_emerges_with_power_six_and_does_not_flip()
        and sum_and_difference_of_w_squared()
        and the_second_pass_addition_is_false()
        and corrected_sum_is_a_tautology_at_the_live_order()
        and formal_solution_at_kappa_one_exists()
        and corrected_bound_is_theta_at_least_one()
        and sorry(
            "S-O7power: (i) the CORRECTED pole table -- below difference 8 the rows of the "
            "apsidal family have pole <= 4 at the moving collision except the order-six D row "
            "(difference 6, pole 5, the only such row below t-order l) and O7 (difference 7, "
            "pole 5; r3-k9 sec 7); every other row of the table 4.3 is at pole <= 4.  (ii) O7's "
            "time function is (1/G_s)(T) int_0^T W_s ds with W R of pole six, so its leading "
            "factor at the collision is power SIX, and its two critical-point coefficients are "
            "the SAME scalar times Y3(+-i)^2 = 4 w^{+-2}: a conjugate pair with NO sign flip.  "
            "(iii) The t-order rule: difference-7 rows first contribute at t-order l, "
            "difference-8 rows at t-order 2l, so below t-order l the only pole-five row is the D "
            "row, and below t-order 2l the only pole-five rows are the D row and O7.  (iv) The "
            "descent of notes 125/126 accepts the adjoined reciprocal of x*s^(-theta) and "
            "s^(1/d) (note 130 sec 4, read not rederived)."
        )
    )


@theorem
def ub_exact_set_stays_open():
    """On the EXACT set x = 0 identically: differences 6, 7 and 8 give no contradiction.  At 6
    and 7 the live rows are the order-six D row (collapses to R^-3) and R7c (pole 4, scalar
    c7/p unknown) plus O7 (pole 5, scalar unknown); both unknown scalars are merely forced to
    vanish.  At 8 the M_p/p rows vanish and the two-tide row leaves one equation in two
    unknowns.  The first fixed nonzero scalar is the difference-nine logarithm, resting on the
    unwritten K4/K5.  So the exact set is open (S-exactUb)."""
    return (
        ub_x_vanishes_so_the_pair_dies()
        and ub_exact_set_pole_five_is_x_times_eight()
        and delta_eight_two_tide_row_splits()
        and delta_eight_collision_XYh_is_nonzero()
        and delta_eight_one_equation_two_unknowns()
        and level_arithmetic_Q10_is_one_level_below_the_order_seven_row()
        and sorry(
            "S-exactUb: exclusion of the exact U_b set (x = 0 on the whole arc).  The first fixed "
            "nonzero scalar is at difference nine, the second-digit logarithm "
            "g D_bar A (log G - log G(0)) H_+ of r3-k9-uc-ub-order-eight-nine-rows sec 6.  That "
            "step rests on K4 (arc variations and lower rows are meromorphic at the zeros of G, "
            "F) and K5 (the second-digit lift over all n).  As its own reader warns, if K4/K5 "
            "held the argument would exclude every a = 0 launch with alpha != gamma, A != 0, "
            "nl != 0, so it is a warning, not a result."
        )
    )


@theorem
def ua_case_stops_at_sigma():
    """U_a (nl -> 0).  The near-coincident minor is m = 3 with exactly one power 1/|nl| loss; the
    merged-limit kernel is the sum coordinate s_a = 0 and there is no second-order resonance.
    On the exact symmetric set Sigma (nl = 0) the two quadratics merge, F = (C/A)G, and the
    reflection symmetry makes the rows add: the pole comparison runs on one quadratic and gives
    nothing.  Residual: (R) the actual right-hand side r, (R2) the descent coverage.  Named
    S-rankUa, S-ratioUa, S-descUa."""
    return (
        normalised_quadratics_differ_by_delta_u()
        and nl_zero_merges_the_quadratics()
        and ua_change_of_coordinates_is_unit_lower_triangular()
        and pole_ratio_identity_at_the_two_zeros()
        and sorry(
            "S-rankUa: the 7x7 minor of the near-coincident quadratics is nl^3 times a polynomial "
            "with leading coefficient -6 D_S(t)/(AC)^9 != 0, so m = 3 exactly and the loss is one "
            "power 1/|nl| (r2-g6b-near-coincident-minor; its t^2 = -1 case is a sympy step)."
        )
        and sorry(
            "S-ratioUa: the relation c_- = -c_+(1+O(nl)) of h77 A' is false for a general r "
            "(r2-g6b-merged-limit-kernel Result 2(iii)); the true content is s_a = O(|r|), "
            "c_F = O(|r|/|nl|), and the condition d_G/d_psi = O(1) on r."
        )
        and sorry(
            "S-descUa: the descent constants delta, gamma are not computed; the coverage "
            "eps kappa_w < 1 holds iff the 2P+1 independence holds up to the rational-height "
            "bound of note 125 (r2-g6b-uniform-reciprocal-bound-descent)."
        )
    )


@theorem
def uc_case_is_outside_187_and_reduced():
    """U_c (low-spin plunge) is outside note 187's family (T >= mu fails for large S); the
    point-mass picture holds exactly.  Residual: KM (the return-map decision), Rem (kick
    remainder with exact exponent), a certified P0(mu,S,sense) with error bounds, exact spin
    tracking and the distance floor.  Named S-kickUc, S-P0Uc, S-spinUc."""
    return (
        uc_plunge_radius_identity()
        and uc_semilatus_is_ST_over_K()
        and uc_scope_fails_the_transverse_floor()
        and uc_pointmass_departs_from_a_fixed_apocentre()
        and sorry(
            "S-kickUc: the real-orbit kick delta(B) = -(A_1/rho) sin(alpha) with "
            "A_1 ~ exp(-n P^(3/2)/(3 sqrt K)) and a same-exponent remainder, and f changes sign "
            "in the inner phase.  Open."
        )
        and sorry(
            "S-P0Uc: no certified P0(mu, S, sense) with error bounds.  P0 is a function of the "
            "inner floor margin and the prograde/retrograde sense (fixed-P0 refuted; all numbers "
            "float evidence)."
        )
        and sorry(
            "S-spinUc: exact spin tracking and the distance floor on the surviving bounded set "
            "are open.  KM, the return-map decision problem, is open."
        )
    )


@theorem
def the_degenerate_launches_cover_is_honestly_reduced():
    """The verdict.  The second pass's near-U_b closure used a FALSE sign flip for O7; the
    corrected same-sign structure gives only kappa_0 >= l (x = O(s)), so the strip theta < 1
    closes and the strip theta in [1,2) is open.  THIS PASS goes past that: the leading pair
    (D, O7) excludes every arc with rho = ord_t x in (l, 2l) (Theorem B), so the open part of the
    band is the single knife-edge rho = l, decided at t-order 2l (Theorem C): it closes unless
    the M_p/p^2 row has pole exactly five (S-Mp2, S-elim).  U_b's exact set is open (S-exactUb).
    U_a stops at Sigma (S-rankUa/S-ratioUa/S-descUa).  U_c is outside 187
    (S-kickUc/S-P0Uc/S-spinUc).  The note-187 contradiction on F_ord is assembled with S-tie,
    S-Qfixed.  No case closes unconditionally, so this leaf remains reduced and is not closed.
    Nothing is discarded; no claim is widened."""
    return (
        near_strip_theta_below_one_closes()
        and knife_edge_is_the_only_survivor()
        and knife_edge_closes_given_SMp2()
        and note_187_contradiction_on_F_ord()
        and ub_exact_set_stays_open()
        and ua_case_stops_at_sigma()
        and uc_case_is_outside_187_and_reduced()
    )


# Prints: h4-k5-tie-degenerate-launches-cover: polynomial identities verified
@main
def check_the_degenerate_launches_cover():
    print("h4-k5-tie-degenerate-launches-cover: polynomial identities verified")
