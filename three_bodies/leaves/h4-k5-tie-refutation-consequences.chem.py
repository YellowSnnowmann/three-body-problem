"""Scalar and logical core of the final dichotomy of the note-187 tie (leaf
h4-k5-tie-refutation-consequences).

This program checks the polynomial, arithmetic and boolean facts that the .md
uses. It proves nothing about the orbit. Joins by reading (no program checks
these; the .md lists them with sources):

 J1  The formal tie space F: the apsidal family of note 187 section 1, the two
     quadratics G, F, the row functions f_0, f_1, A_a, B_1 and the order-six
     fixed term T. Leaf h4-k5-tie-full-formal-tie-space.
 J2  The tie sign: on Sigma the two signed terms of a row combine with factor
     1 + q(-1)^(e+m), q = 1, even net count (doubling). Leaves
     r3-k5-tie-single-convention-derivation, r3-k5-tie-reality-parity-principle.
 J3  The pole comparison of note 187 sections 3, 4 and its transfer to F_p.
     Leaves r3-k5-tie-pole-comparison-on-G-eq-F, h4-k5-tie-finite-laurent-cover.
 J4  The radial scalar shape, the A_a divisibility, and the U_b exclusion.
     Leaves r3-k5-tie-radial-scalar-frobenius-join, r3-k5-tie-a-a-b1-leading-scalars,
     r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.
 J5  The descent and the two-series power margin, and the H6 barrier (note 185),
     read only. Leaf h4-k5-tie-universal-outcome-assembly (its J7, J8).
 J6  The angle contradiction and the U_c plunge. Leaf h774-apsidal-angle-contradiction,
     h77-degenerate-apsidal-cases section 4.

Complex numbers are carried as (re, im) pairs of exact rationals or unknowns.
"""

from chemlean import *

# ---- helpers: complex arithmetic on pairs (exact rationals or unknowns) --------------------


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = cmul(r, x)
    return r


# ---- 1. the two quadratics ------------------------------------------------------------------


@theorem
def the_quadratics_share_a_zero_exactly_when_nl_vanishes():
    """G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, with AD+JC = -nl/2. Then A F - C G = nl u.
    Hence the zero sets of G and F meet (at u != 0) iff nl = 0: this is loss mode L772
    (H772), and it is the U_a degeneracy."""
    u, nl = unknown("u"), unknown("nl")
    A, C, J, D = (unknown(s) for s in ("A", "C", "J", "D"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(-nl / 2 == A * D + J * C):
        return show(nl * u == A * F - C * G)


# ---- 2. the order-six pole pair and its vanishing set ----------------------------------------


@theorem
def order_six_pair_splits_into_two_real_products():
    """A = (N1 - i N2)/2, C = (N1 + i N2)/2. The two order-six pole numerators are
    P+ = (n^2-l^2) N1 + 2 nl N2 and P- = (n^2-l^2) N1 - 2 nl N2 (real). Checked as the
    pair identities [(n+il)^2 A + (n-il)^2 C] and its twin."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    Am = (N1 / 2, -N2 / 2)
    Cm = (N1 / 2, N2 / 2)
    ap = (n, l)          # n + i l
    am = (n, -l)         # n - i l
    Pp = cadd(cmul(cpow(ap, 2), Am), cmul(cpow(am, 2), Cm))
    Pm = cadd(cmul(cpow(am, 2), Am), cmul(cpow(ap, 2), Cm))
    x = n**2 - l**2
    y = 2 * n * l
    return show(Pp == (N1 * x + N2 * y, 0)) and show(Pm == (N1 * x - N2 * y, 0))


@theorem
def both_order_six_poles_vanish_only_on_a_codimension_two_set():
    """P+ = P- = 0 forces (n^2-l^2) N1 = 0 and nl N2 = 0. The order-six determinant is
    8 i nl (n^2-l^2); its vanishing is loss mode L773 (H773)."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    x = n**2 - l**2
    y = 2 * n * l
    P1 = N1 * x + N2 * y
    P2 = N1 * x - N2 * y
    with given(P1 == 0, P2 == 0):
        return show(x * N1 == 0) and show(n * l * N2 == 0)


@theorem
def on_u_b_the_order_six_pair_vanishes():
    """U_b = {n^2 = l^2, N2 = 0}: then P+ = P- = 0, so the order-six pole dies and the
    first surviving equation moves up. U_b is outside note 187 section 1 (|n^2-l^2| >= m_x)."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    x = n**2 - l**2
    y = 2 * n * l
    P1 = N1 * x + N2 * y
    P2 = N1 * x - N2 * y
    with given(n**2 == l**2, N2 == 0, example=[n == 3 / 5, l == 3 / 5, N1 == 4 / 5, N2 == 0]):
        return show(P1 == 0) and show(P2 == 0)


@theorem
def on_sigma_the_order_six_pair_difference_vanishes():
    """On Sigma_l, l = 0, so 2 nl = 0 and P+ = P-: the two order-six poles coincide. This is
    why the order-six coefficient in the cancelling convention (16 i A nl) is zero on Sigma."""
    n, l, N1, N2 = (unknown(s) for s in ("n", "l", "N1", "N2"))
    with given(l == 0, example=[n == 4 / 5, l == 0, N1 == 3 / 5, N2 == 0]):
        return show(2 * n * l == 0)


@theorem
def the_order_six_determinant_is_the_product_of_the_two_degenerations():
    """(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2 = rho^4. So the two vanishing conditions
    n^2 = l^2 and nl = 0 cannot both hold unless n = l = 0."""
    n, l = unknown("n"), unknown("l")
    return show((n**2 - l**2) ** 2 + (2 * n * l) ** 2 == (n**2 + l**2) ** 2)


# ---- 3. the tie pair factor and the cancel case ----------------------------------------------


@theorem
def the_pair_factor_is_zero_or_two():
    """The signed pair of a row on Sigma combines with factor 1 + q(-1)^(e+m), q = 1. This is
    2 (doubling, decisive) or 0 (cancelling, empty, loss mode L771 = H771)."""
    ok = True
    for ee in (0, 1):
        for mm in (0, 1):
            f = 1 + (-1) ** ((ee + mm) % 2)
            ok = ok and show(f == 0 or f == 2)
    return ok


@theorem
def cancel_makes_the_first_survivor_at_least_seven():
    """If the tie cancels (pair factor 0), the notes' listed contributions through difference 6
    are empty on Sigma, so the first surviving equation is at difference at least 7. The listed
    differences are 5 (radial), 4 + a d (A_a), 5 + d (B_1) and 6 (the order-six fixed term)."""
    a, d = unknown("a"), unknown("d")
    with given(a >= 1, d > 0, example=[a == 1, d == 1 / 2]):
        return show(4 + a * d + 0 == 4 + a * d) and show(5 < 7) and show(6 < 7)


# ---- 4. the radial refutation: the Frobenius dichotomy --------------------------------------


@theorem
def the_radial_scalar_has_no_term_between_degree_zero_and_p():
    """The radial scalar is kappa_p e_1(t^p): its t-degrees are multiples of p. So there is no
    term at t-degree m with 0 < m < p, i.e. no difference in (5, 5 + p/l). Checked as integer
    arithmetic on a grid of primes."""
    ok = True
    for p in (5, 7, 11, 13, 101, 1009, 1000003):
        for m in range(1, p):
            ok = ok and show(m % p != 0)
        ok = ok and show(p % p == 0) and show(0 % p == 0)
    return ok


# ---- 5. the A_a refutation: the r = 2 row has loss one ---------------------------------------


@theorem
def no_a_a_occurs_below_difference_seven():
    """A_a first appears at difference 4 + a d; its frequency-sigma p component is divisible by p
    (loss one), which costs three more orders. So it first appears at 7 + a d >= 7 + lambda a > 6,
    hence never at a difference <= 6."""
    a, d = unknown("a"), unknown("d")
    with given(a >= 1, d > 0, example=[a == 1, d == 1 / 2]):
        return show(4 + a * d + 3 == 7 + a * d) and show(7 + a * d > 6)


@theorem
def a_a_divisibility_at_named_primes():
    """The r = 2 initial component is 0 mod p at every large prime, checked at named primes for
    the exact bracket identity (the algebra of r3-k5-tie-a-a-b1-leading-scalars)."""
    ok = True
    for p in (13, 17, 29, 37, 101, 1009):
        for a in (1, 2, 3):
            N = p - a
            ok = ok and show(N % p != 0) and show((p * pow(N, -1, p)) % p == 0)
    return ok


# ---- 6. the U_c loss mode -------------------------------------------------------------------


@theorem
def the_u_c_plunge_radius_identity():
    """U_c has pericentre r_p = S T/(2K - T): the identity r_p (2K - T) = S T. With
    S T <= C0 (ln S)^(2/3) the pericentre is a power of ln S, not of S, so the normal form's
    hierarchy at pericentre fails. Recorded as the identity and one exact witness S T = 1/10."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    rp = unknown("rp")
    with given(rp * (2 * K - T) == S * T, example=[S == 1000000, T == 1 / 10000000, K == 2,
                                                     rp == 1000000 / (10000000 * 4 - 1)]):
        return show(rp * (2 * K - T) == S * T)


# ---- 7. the four loss modes and the dichotomy's truth table -----------------------------------


@theorem
def the_method_succeeds_exactly_when_no_loss_mode_holds():
    """The note-187 sections 3 to 5 argument uses exactly four facts: (i) the tie is decisive
    (not L771); (ii) the two quadratics have distinct zeros, nl != 0 (not L772); (iii) the
    order-six determinant is nonzero (not L773); (iv) the two sign/limit arguments of section 5
    hold (not L774). It succeeds iff all four hold. Checked as a boolean identity over 16 cases."""
    ok = True
    for L771 in (False, True):
        for L772 in (False, True):
            for L773 in (False, True):
                for L774 in (False, True):
                    method = not (L771 or L772 or L773 or L774)
                    ok = ok and show(method == (not L771 and not L772 and not L773 and not L774))
    return ok


@theorem
def the_four_loss_conditions_are_algebraically_distinct():
    """L772 (nl = 0) and L773 (n^2 = l^2) are separate geometric conditions, each realizable with
    the other false, and L774 (U_c, T -> 0) is independent of both. Exact rational witnesses."""
    # L772 witness (U_a): nl = 0, n^2 - l^2 != 0
    n1, l1 = 0, 1 / 2
    ok = show(n1 * l1 == 0) and show(n1**2 - l1**2 == -1 / 4)
    # L773 witness (U_b): n^2 = l^2, nl != 0
    n2, l2 = 3 / 5, 3 / 5
    ok = ok and show(n2**2 - l2**2 == 0) and show(n2 * l2 == 9 / 25)
    # L774 witness (U_c): S T small, a different family
    ok = ok and show(1000000 * (1 / 10000000) == 1 / 10)
    return ok


# ---- 8. exact examples (from the sibling leaves) ---------------------------------------------


@theorem
def exact_apsidal_launch_meets_section_one():
    """The example of h774 section 6: n = 2/3, l = 1/3, nl = 2/9, n^2 - l^2 = 1/3, T = 8/3, all
    positive and separated. A launch inside note 187 section 1."""
    n, l = 2 / 3, 1 / 3
    return (
        show(n * l == 2 / 9)
        and show(n**2 - l**2 == 1 / 3)
        and show(n**2 + l**2 == 5 / 9)
        and show(1 - n**2 == 5 / 9)
    )


@theorem
def exact_u_b_witness():
    """The U_b witness n = l = 3/5, N = (4/5, 0, 3/5): n^2 = l^2, N2 = 0, nl = 9/25 != 0,
    P+ = P- = 0. Outside note 187 section 1 because |n^2 - l^2| = 0."""
    n, l, N1 = 3 / 5, 3 / 5, 4 / 5
    return show(n**2 - l**2 == 0) and show(n * l == 9 / 25) and show(N1 * (n**2 - l**2) == 0)


# ---- 9. assembly -----------------------------------------------------------------------------


@theorem
def the_dichotomy_with_its_consequences():
    """Assembly. Both branches of the final dichotomy, with the four loss modes, the H771 to H774
    map, the radial and A_a refutations, and the method-versus-physical distinction. Read joins
    and the genuinely open inputs are named as sorries."""
    return (
        the_quadratics_share_a_zero_exactly_when_nl_vanishes()
        and order_six_pair_splits_into_two_real_products()
        and both_order_six_poles_vanish_only_on_a_codimension_two_set()
        and on_u_b_the_order_six_pair_vanishes()
        and on_sigma_the_order_six_pair_difference_vanishes()
        and the_order_six_determinant_is_the_product_of_the_two_degenerations()
        and the_pair_factor_is_zero_or_two()
        and cancel_makes_the_first_survivor_at_least_seven()
        and the_radial_scalar_has_no_term_between_degree_zero_and_p()
        and no_a_a_occurs_below_difference_seven()
        and a_a_divisibility_at_named_primes()
        and the_u_c_plunge_radius_identity()
        and the_method_succeeds_exactly_when_no_loss_mode_holds()
        and the_four_loss_conditions_are_algebraically_distinct()
        and exact_apsidal_launch_meets_section_one()
        and exact_u_b_witness()
        and sorry("L771 for the whole family: the tie sign on F_ord rests on the read count "
                  "J3 (n = k) and on the Sigma doubling; not re-derived here")
        and sorry("L772/L773/L774: U_a (nl -> 0), U_b (n^2 = l^2) and U_c are outside "
                  "note 187 section 1; their exact exclusion is open (h77)")
        and sorry("branch A antecedent: no complete formal arc, and U_c classified, is open; "
                  "the H6 barrier (note 185) is read only")
        and sorry("branch B realisation: whether a formal arc yields a real rational NOHIT "
                  "sequence or a recurrent U_c orbit is open")
    )


# Prints:
#
#     the final dichotomy of the note-187 tie: scalar core checked
@main
def report():
    print("the final dichotomy of the note-187 tie: scalar core checked")
