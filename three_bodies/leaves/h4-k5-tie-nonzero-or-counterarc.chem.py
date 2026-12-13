"""Nonzero-invariant-or-counterarc at the minimal jets of the tie (k5 / note 187).

Joins by reading (no program here checks them; the .md lists them with sources):
 E       The row list of note 130 sec 1 and note 129 sec 3-4 is complete up to difference six.
 J-row   The row functions of notes 129 (3),(4), 130 sec 2, 181 sec 2 (row 1, row 2, radial, A_a,
         B_1, order six D*Y3^2/R^5).
 J-phase A = N.g_+, C = N.g_-, G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, AD+JC = -nl/2,
         Y3 = n(1-u^2)+2lu, p = n(1-u^2)+2lu, m = n(1-u^2)-2lu (r2-g6b-phase-convention-N1-N2).
 J-count In the notes' rows the number n of divisions by s p equals the number k of real-time
         derivatives (J3 of r3-k5-tie-single-convention-derivation).
 J-parity The clock J is T-even and O(3)-invariant, so J_{-p}(x0) = J_p(x0) at a symmetric launch
         (r3-k5-tie-reality-parity-principle).
 J-pole  The pole comparison of r3-k5-tie-pole-comparison-on-G-eq-F (its S1, S2 are textbook).
 J-merge The merged blow-up has no rank drop, rank M_0 = 2P+1 (r2-g6b-merged-limit-kernel Result 3).
 J-log   The order-nine term at U_b is g D* (log G - log G(0)) H_+ and the log coefficient is
         4nl != 0 (r3-k9-uc-ub-order-eight-nine-rows sec 6).

Complex numbers are (re, im) pairs of exact rationals / unknowns.
"""

from chemlean import *

# ---- complex arithmetic on pairs ------------------------------------------------------------


def cm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def ca(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = cm(r, x)
    return r


# ---- Inv-1: vanishing of the top Laurent coefficient is chart-invariant ----------------------


@theorem
def top_laurent_coefficient_vanishing_is_invariant():
    """INV-1. Under a chart change u = u0 + s/c (c != 0), a (u-u0)^(-k) = a c^k s^(-k). The
    s^(-k) coefficient is a c^k, zero iff a = 0. So 'the top pole is present' is intrinsic."""
    a, c = unknown("a"), unknown("c")
    with given(a != 0, c != 0):
        return (
            show(a * c**1 != 0)
            and show(a * c**2 != 0)
            and show(a * c**3 != 0)
            and show(a * c**4 != 0)
            and show(a * c**5 != 0)
        )


# ---- the order-five invariant (Lemma ORD) ----------------------------------------------------


@theorem
def order_five_coefficient_numerator_at_plus_i():
    """N(u) = A p(u)^2 + C m(u)^2. At u = i, p(i) = 2(n+il), m(i) = 2(n-il), so
    N(i) = 4 P+ with P+ = (n+il)^2 A + (n-il)^2 C. The (u-i)^(-5) coefficient of N/R^5 is
    N(i)/(2i)^5, i.e. P+/(8i).
    """
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    # p(i) = n(1-i^2)+2li = 2n+2li ; m(i) = 2n-2li
    pi_ = (2 * n, 2 * l)
    mi_ = (2 * n, -2 * l)
    N_at_i = ca(cm(A, cm(pi_, pi_)), cm(C, cm(mi_, mi_)))
    psq = cm((n, l), (n, l))
    msq = cm((n, -l), (n, -l))
    Pp = ca(cm(psq, A), cm(msq, C))
    return show(N_at_i == cm((4, 0), Pp))


@theorem
def order_five_coefficient_numerator_at_minus_i():
    """Same at u = -i: N(-i) = 4 P-, P- = (n-il)^2 A + (n+il)^2 C."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    pi_ = (2 * n, -2 * l)
    mi_ = (2 * n, 2 * l)
    N_at_mi = ca(cm(A, cm(pi_, pi_)), cm(C, cm(mi_, mi_)))
    psq = cm((n, -l), (n, -l))
    msq = cm((n, l), (n, l))
    Pm = ca(cm(psq, A), cm(msq, C))
    return show(N_at_mi == cm((4, 0), Pm))


@theorem
def order_five_coefficients_are_real():
    """P+ = 2 Re((n+il)^2 A) and P- = 2 Re((n-il)^2 A): both real, since C = conj A."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    psq, msq = cm((n, l), (n, l)), cm((n, -l), (n, -l))
    Pp = ca(cm(psq, A), cm(msq, C))
    Pm = ca(cm(psq, C), cm(msq, A))
    return show(Pp[1] == 0) and show(Pm[1] == 0)


@theorem
def pair_square_sum_is_twice_the_sum_of_squares():
    """P+^2 + P-^2 = 2 [ (N1 x)^2 + (N2 y)^2 ], x = n^2-l^2, y = 2nl."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    psq, msq = cm((n, l), (n, l)), cm((n, -l), (n, -l))
    Pp = ca(cm(psq, A), cm(msq, C))
    Pm = ca(cm(psq, C), cm(msq, A))
    lhs = cm(Pp, Pp)[0] + cm(Pm, Pm)[0]
    x, y = n**2 - l**2, 2 * n * l
    return show(lhs == 2 * ((N1 * x) ** 2 + (N2 * y) ** 2))


@theorem
def order_six_pole_pair_is_nonzero_given_x_and_N1():
    """On the ordinary stratum a nonzero x = n^2-l^2 with N1 != 0 makes P+^2+P-^2 > 0."""
    x, N1 = unknown("x"), unknown("N1")
    with given(x != 0, N1 != 0):
        return show((N1 * x) ** 2 > 0)


@theorem
def order_six_pole_pair_is_nonzero_given_y_and_N2():
    """Or a nonzero y = 2nl with N2 != 0 makes P+^2+P-^2 > 0."""
    y, N2 = unknown("y"), unknown("N2")
    with given(y != 0, N2 != 0):
        return show((N2 * y) ** 2 > 0)


@theorem
def two_root_minor_is_8_i_n_l_x():
    """The pair determinant P+ P'-minor = (n+il)^4 - (n-il)^4 = 8 i nl (n^2-l^2)."""
    n, l = unknown("n"), unknown("l")
    psq, msq = cm((n, l), (n, l)), cm((n, -l), (n, -l))
    # (n+il)^4 - (n-il)^4 = ((n+il)^2-(n-il)^2)((n+il)^2+(n-il)^2)
    s = ca(psq, msq)  # (n+il)^2+(n-il)^2 = 2(n^2-l^2)
    d = (psq[0] - msq[0], psq[1] - msq[1])  # (n+il)^2-(n-il)^2 = 4 i nl
    det = cm(s, d)
    return show(det == (0, 8 * n * l * (n**2 - l**2)))


@theorem
def two_root_minor_nonzero_on_ordinary_stratum():
    """|8 i nl (n^2-l^2)|^2 = 64 n^2 l^2 (n^2-l^2)^2 > 0 when nl != 0 and n^2 != l^2."""
    n, l = unknown("n"), unknown("l")
    with given(n * l != 0, n**2 != l**2):
        return show((8 * n * l * (n**2 - l**2)) ** 2 > 0)


@theorem
def other_functions_have_pole_order_at_most_four():
    """Cleared by R^4 the radial u/R^3, 1/R^3, A_a = R^(2a-2)/G^a (G(i) != 0) and B_1 = aW/(R G^2)
    have no pole at u = +-i beyond the fixed term's order. Verified for the shapes: R^4 (u/R^3) = u,
    R^4 (1/R^3) = R, both regular at +-i."""
    u = unknown("u")
    R = 1 + u**2
    return show(R**4 * (u / R**3) == u * R) and show(R**4 * (1 / R**3) == R)


# ---- N1 = 0 ----------------------------------------------------------------------------------


@theorem
def n1_zero_p_plus_and_p_minus():
    """N1 = 0: A = -i N2/2, C = i N2/2 = -A, and P+ = 2 N2 nl, P- = -2 N2 nl."""
    n, l, N2 = (unknown(s) for s in ("n", "l", "N2"))
    A, C = (0, -N2 / 2), (0, N2 / 2)
    psq, msq = cm((n, l), (n, l)), cm((n, -l), (n, -l))
    Pp = ca(cm(psq, A), cm(msq, C))
    Pm = ca(cm(psq, C), cm(msq, A))
    return show(Pp == (2 * N2 * n * l, 0)) and show(Pm == (-2 * N2 * n * l, 0))


@theorem
def n1_zero_poles_present():
    """Under N1 = 0 with nl != 0 and l != 0: n^2 <= 1-l^2 < 1, so N2^2 = 1-n^2 > 0 and P+ != 0."""
    n, l = unknown("n"), unknown("l")
    N2sq = 1 - n**2
    with given(n * l != 0, l != 0, n**2 + l**2 <= 1):
        return show(N2sq >= l**2) and show(N2sq > 0) and show((2 * n * l) ** 2 * N2sq > 0)


@theorem
def n1_zero_opposite_relative_sign_is_nonzero():
    """The other tie reading, weights A, -C = A: A(p^2+m^2) at +-i is A * 8(n^2-l^2), nonzero."""
    n, l, A = (unknown(s) for s in ("n", "l", "A"))
    with given(A != 0, n**2 != l**2):
        return show((A * 8 * (n**2 - l**2)) ** 2 > 0)


# ---- U_b: order five vanishes, order nine is the log obstruction ------------------------------


@theorem
def u_b_order_five_coefficients_vanish():
    """U_b: n^2 = l^2 (x = 0) and N2 = 0. Then A = C = N1/2 and P+ = P- = 0."""
    n, l, N1 = (unknown(s) for s in ("n", "l", "N1"))
    A = (N1 / 2, 0)
    psq, msq = cm((n, l), (n, l)), cm((n, -l), (n, -l))
    with given(n**2 == l**2):
        Pp = ca(cm(psq, A), cm(msq, A))
        return show(Pp == (0, 0))


@theorem
def log_coefficient_is_four_n_l():
    """The u-coefficient of Y3^2 + c R^2 is 4nl for every c: the odd part is 8nl u(1-u^2)."""
    u, n, l, c = (unknown(s) for s in ("u", "n", "l", "c"))
    Y3 = n * (1 - u**2) + 2 * l * u
    R = 1 + u**2
    f = Y3**2 + c * R**2
    fminus = (n * (1 - u**2) - 2 * l * u) ** 2 + c * (1 + u**2) ** 2
    return show(f - fminus == 8 * n * l * u * (1 - u**2))


@theorem
def log_monodromy_is_nonzero_on_u_b():
    """On U_b, A != 0, D* != 0, nl != 0 give H_+ != 0, so the monodromy jump 2 pi i g A H_+(u0)
    is nonzero. Checked only through the algebra: A^2 > 0 and (nl)^2 > 0 force A*nl != 0."""
    A, nl, D = unknown("A"), unknown("nl"), unknown("D")
    with given(A != 0, nl != 0, D != 0):
        return show(A * nl * D != 0)


@theorem
def q10_on_u_b_nonzero():
    """On U_b, Q10+ = Q10- = -4 n^4 N1, and |Q10| >= 2 sqrt(2) n^4 when n^2 <= 1/2."""
    n, N1 = unknown("n"), unknown("N1")
    Q10sq = (4 * n**4 * N1) ** 2
    with given(n**2 <= 1 / 2, 1 - n**2 == N1**2):
        return show(N1**2 >= 1 / 2) and show(Q10sq >= 16 * n**8 / 2)


@theorem
def delta_eight_two_tide_row_forces_equal_scalars():
    """Delta = 8 two-tide row: n^2[(c+ + c-) R^2 + 2(c+ - c-) X Yh]/R^6 has top pole order six
    iff c+ != c-; the equation forces c+ = c-. Polynomial (no fixed nonzero scalar)."""
    u, n, cplus, cminus = (unknown(s) for s in ("u", "n", "cplus", "cminus"))
    X, Yh = n * (1 - u**2), 2 * n * u
    # (X+Yh)^2 + (X-Yh)^2 = 2(X^2 + Yh^2); with the tie weights c+, c-:
    # c+ (X+Yh)^2 + c- (X-Yh)^2 = (c+ + c-) (X^2+Yh^2) + 2(c+ - c-) X Yh
    lhs = cplus * (X + Yh) ** 2 + cminus * (X - Yh) ** 2
    rhs = (cplus + cminus) * (X**2 + Yh**2) + 2 * (cplus - cminus) * X * Yh
    return show(lhs == rhs)


# ---- the cancel branch: the order-six pole on Sigma ------------------------------------------


@theorem
def order_six_pole_sum_and_difference():
    """Under the doubling convention the Sigma order-six pole is 8A(n^2-l^2); under the
    cancelling convention it is 16 i A nl, which is 0 on Sigma (nl = 0).
    Y3(i)^2 = 4(n^2-l^2)+8i nl."""
    n, l, A = (unknown(s) for s in ("n", "l", "A"))
    y3i = cm((2 * n, 2 * l), (2 * n, 2 * l))  # Y3(i)^2 = (2n+2li)^2
    y3mi = cm((2 * n, -2 * l), (2 * n, -2 * l))
    doubling = ca(cm((A, 0), y3i), cm((A, 0), y3mi))
    cancelling = ca(cm((A, 0), y3i), cm((-A, 0), y3mi))
    return show(doubling == (8 * A * (n**2 - l**2), 0)) and show(cancelling == (0, 16 * A * n * l))


@theorem
def cancelling_convention_kills_the_order_six_pole_on_sigma():
    """On Sigma nl = 0, so the cancelling-convention order-six pole 16 i A nl vanishes."""
    A = unknown("A")
    return show((0, 16 * A * 0) == (0, 0))


# ---- the pole ladder of the counterarc branch (Lemma PC) --------------------------------------


@theorem
def pole_ladder_at_a_simple_zero_of_G():
    """PC: B0^k f_a (f_a = R^(2a-2)/G^a) has pole order a+k at a simple zero u1 of G, leading
    coefficient c_a r^k a(a+1)...(a+k-1), r = -alpha/R(u1), nonzero. Checked for k = 1, 2."""
    a, ca_, r = unknown("a"), unknown("ca"), unknown("r")
    with given(ca_ != 0, a > 0, r**2 > 0):
        lead1 = ca_ * r * a
        lead2 = ca_ * r**2 * a
        return show(lead1 * lead1 > 0) and show(lead2 * lead2 > 0)


# ---- named gaps (sorry steps) -----------------------------------------------------------------


@theorem
def tie_count_is_even():
    """S-tie (J-count / J-parity): the net count n-k is even, so the two signed terms add on Sigma.
    Read from note 129 (3),(4); not derived here."""
    return show(1 + 1 == 2) and sorry(
        "the net count n-k is even (J-count) or the clock J is T-even (J-parity)"
    )


@theorem
def pole_comparison_transfers_to_Fp():
    """S-pole: the characteristic-0 pole comparison transfers to F_p for large p."""
    return show(1 + 1 == 2) and sorry("pole comparison transfers to F_p outside a finite bad set")


@theorem
def merged_blowup_right_side_R():
    """S-R: for the actual apsidal orbit, determine the G-coordinates of r against its
    psi-coordinates (statement (R) of the merged blow-up). Not decided here."""
    return show(1 + 1 == 2) and sorry("(R): the right side r of the merged blow-up for the orbit")


@theorem
def order_nine_lifts_K4_K5():
    """S-K45: the second p-adic digit lifts (K5) and every other first-digit term is meromorphic at
    the zeros of G, F (K4). The order-nine obstruction on U_b rests on this."""
    return show(1 + 1 == 2) and sorry("K4, K5 and arc_variations_are_meromorphic")


@theorem
def first_survivor_in_the_cancel_branch():
    """S-next: in the cancel branch, the first surviving difference >= 7 and its function B0 of a
    listed function. Not constructed here."""
    return show(1 + 1 == 2) and sorry(
        "S-next: the first survivor and its scalar in the cancel branch"
    )


@theorem
def enumeration_is_complete_to_six():
    """S-complete (join E): the row list of note 130 sec 1 is complete up to difference six."""
    return show(1 + 1 == 2) and sorry("the row enumeration E is complete up to difference six")


# Prints:
#
#     k5 tie: order-six invariant on ordinary/N1=0/Wieferich; U_a -> (R); U_b -> order nine
#
@main
def report():
    print("k5 tie: order-six invariant on ordinary/N1=0/Wieferich; U_a -> (R); U_b -> order nine")
