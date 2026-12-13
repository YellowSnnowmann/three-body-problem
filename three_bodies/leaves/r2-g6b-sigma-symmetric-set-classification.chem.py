"""Scalar identities for the symmetric set Sigma (G6b, round 2, second attack).

Joins by reading, not checked here (the .md file gives each in full):
(J1) Newton's equations are O(3)-equivariant and time-reversal invariant, and
     solutions are unique, so a state fixed by (time reversal, g) is symmetric.
(J2) A linear isometry between the spans of two lists of vectors with equal Gram
     matrices extends to an element of O(3).
(J3) Frame of notes 130 sec 5 and 181 sec 1: first axis along the inner
     separation q, second along its transverse velocity, third the binary normal k.
     At the constant point g_sigma = (1, -sigma*i, 0)/2 (note 181 sec 1).
(J4) A, C, J, D, G, F, R, u and the order-six weights are those of note 187.
(K1) The sigma-structure of the row multipliers (notes 129 (3)-(4), 130 sec 2,
     177 (1), 181 sec 2): each outer derivative carries the division factor
     -A/(sigma i); otherwise sigma enters only through h_sigma, g_sigma, E_sigma.
     It enters the theorems below as a hypothesis (kp == km), never as a sorry.

Complex numbers are written by their real and imaginary parts, so every claim is
a real polynomial claim. No sorry.
"""

from chemlean import *


@theorem
def gram_conditions_for_apsidal_launch_frame():
    """r=(rho,0,0), rdot=(0,w,0), rho,w>0. The Gram conditions V.r=0 and
    Y.rdot=0 give V_1=0 and Y_2=0, whatever the third components are."""
    rho, w, v1, y2 = (unknown(s) for s in ("rho", "w", "v1", "y2"))
    with given(rho > 0, w > 0, rho * v1 == 0, w * y2 == 0):
        return show(v1 == 0) and show(y2 == 0)


@theorem
def perpendicular_placement_violates_gram_condition():
    """If the projection of N lies along rdot (Y_2 != 0), then Y.rdot = w*Y_2 != 0,
    so no (T,g) symmetry exists (Theorem 1 of the note)."""
    w, y2 = unknown("w"), unknown("y2")
    with given(w > 0, y2 != 0):
        return show(w * y2 != 0)


@theorem
def mirror_and_half_turn_swap_the_signed_vectors():
    """g_sigma has real part (1/2,0,0) and imaginary part (0,-sigma/2,0).
    diag(1,-1,1) and diag(1,-1,-1) both flip the second component, which turns
    the imaginary part of g_sigma into that of g_{-sigma}; the real part is kept."""
    s = unknown("sigma")
    with given(s * s == 1):
        im_second_after = -(-s / 2)
        im_second_of_minus_sigma = -(-s) / 2
        return show(im_second_after == im_second_of_minus_sigma)


@theorem
def two_quadratics_coincide_on_sigma():
    """If C = A and D = -J (the Sigma values) then F = G for every u."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(C == A, D == -J):
        return show(F == G)


@theorem
def signed_eccentricity_factors_tie_at_an_apsis():
    """E_2 = -v1*v2 (note 130 sec 5) and h_+ - h_- = -i*D (note 177) vanish when
    v1 = 0 and D = q.u = 0, i.e. at an inner apsis."""
    v1, v2, D = unknown("v1"), unknown("v2"), unknown("D")
    with given(v1 == 0, D == 0):
        return show(-v1 * v2 == 0) and show(-D == 0)


@theorem
def signed_terms_double_on_sigma():
    """Signed convention: on Sigma the minus term at -T equals the plus term at T
    (both are X). With kp == km (hypothesis K1) the two add to 2*kp*X, nonzero
    when kp and X are."""
    kp, km, X = unknown("kp"), unknown("km"), unknown("X")
    with given(kp == km, kp != 0, X != 0):
        return show(kp * X + km * X == 2 * kp * X) and show(2 * kp * X != 0)


@theorem
def unsigned_bookkeeping_gives_the_same_doubling():
    """Unsigned convention, row two: multiplier q*kp for sigma=+ and -q*km for
    sigma=- (the factor -A/(sigma i) flips sign with sigma), and the unsigned
    derivative of the minus function at -T is -X'. The sum is again 2*q*kp*X'."""
    q, kp, km, Xd = unknown("q"), unknown("kp"), unknown("km"), unknown("Xd")
    with given(kp == km):
        plus = (q * kp) * Xd
        minus = (-q * km) * (-Xd)
        return show(plus + minus == 2 * q * kp * Xd)


@theorem
def dropping_the_sigma_of_the_division_factor_would_cancel():
    """The slip of the first attempt: same multiplier q*kp for both signs with the
    unsigned derivative -X' gives zero. This is why the factor -A/(sigma i) matters."""
    q, kp, Xd = unknown("q"), unknown("kp"), unknown("Xd")
    return show((q * kp) * Xd + (q * kp) * (-Xd) == 0)


@theorem
def values_at_the_critical_points_give_the_discriminant():
    """G = A(1-u^2) + 2Ju with J = i*j (j real on Sigma). G(i) = 2A - 2j and
    G(-i) = 2A + 2j, and their product is 4A^2 - 4j^2 = 4(A^2 + J^2), the
    discriminant. So the zeros are simple iff none of them is at u = +-i."""
    A, j = unknown("A"), unknown("j")
    return show((2 * A - 2 * j) * (2 * A + 2 * j) == 4 * A**2 - 4 * j**2)


@theorem
def discriminant_on_sigma_l():
    """Sigma_l: A = N1/2, j = -eps/2 with eps^2 = 1 and N1^2 + n^2 = 1.
    Then 4(A^2 + J^2) = -n^2."""
    N1, n, eps = unknown("N1"), unknown("n"), unknown("eps")
    with given(eps * eps == 1, N1 * N1 + n * n == 1):
        A, j = N1 / 2, -eps / 2
        return show(4 * A**2 - 4 * j**2 == -(n**2))


@theorem
def discriminant_on_sigma_n():
    """Sigma_n: A = N1/2 with N1^2 = 1, j = -P2/2 with P2^2 + l^2 = 1.
    Then 4(A^2 + J^2) = l^2."""
    N1, P2, l = unknown("N1"), unknown("P2"), unknown("l")
    with given(N1 * N1 == 1, P2 * P2 + l * l == 1):
        A, j = N1 / 2, -P2 / 2
        return show(4 * A**2 - 4 * j**2 == l**2)


@theorem
def zeros_on_sigma_l_are_simple_and_off_the_critical_points():
    """On Sigma_l, G(iy) = (N1(1+y^2) + 2 eps y)/2 is real. At a zero y:
    (N1 y + eps)^2 = n^2 (so G'(iy) = -i(N1 y + eps) is not zero) and
    (1 - y^2)^2 = n^2 (1 + y^2)^2 (so R(iy) = 1 - y^2 is not zero)."""
    N1, n, eps, y = unknown("N1"), unknown("n"), unknown("eps"), unknown("y")
    with given(eps * eps == 1, N1 * N1 + n * n == 1, N1 * y**2 + 2 * eps * y + N1 == 0, n != 0):
        return (
            show((N1 * y + eps) ** 2 == n**2)
            and show((1 - y**2) ** 2 == n**2 * (1 + y**2) ** 2)
            and show((N1 * y + eps) ** 2 > 0)
            and show((1 - y**2) ** 2 > 0)
        )


@theorem
def complex_conjugate_squares_add_to_a_real():
    """(a+ib)^2 + (a-ib)^2: real part 2a^2 - 2b^2, imaginary part 2ab - 2ab = 0."""
    a, b = unknown("a"), unknown("b")
    return show((a**2 - b**2) + (a**2 - b**2) == 2 * a**2 - 2 * b**2) and show(2 * a * b - 2 * a * b == 0)


@theorem
def order_six_fifth_pole_on_sigma():
    """187 sec 4 weights A, C with A = C on Sigma. At u = i: n(1-u^2) +- 2lu = 2n +- 2il,
    so the pole coefficient is A[(2n+2il)^2 + (2n-2il)^2] = 8A(n^2 - l^2); the
    same at u = -i. Shown nonzero here for A > 0, n^2 - l^2 > 0; the next
    theorem covers the other sign patterns."""
    A, n, l = unknown("A"), unknown("n"), unknown("l")
    with given(A > 0, n**2 - l**2 > 0):
        coeff = A * (2 * (2 * n) ** 2 - 2 * (2 * l) ** 2)
        return show(coeff == 8 * A * (n**2 - l**2)) and show(coeff > 0)


@theorem
def order_six_fifth_pole_on_sigma_other_signs():
    """The same for the other sign patterns of A and n^2 - l^2: the product of
    two nonzero reals is nonzero (here: negative times positive and so on)."""
    A, d = unknown("A"), unknown("d")
    with given(A < 0, d > 0):
        neg_pos = show(8 * A * d < 0)
    with given(A > 0, d < 0):
        pos_neg = show(8 * A * d < 0)
    with given(A < 0, d < 0):
        neg_neg = show(8 * A * d > 0)
    return neg_pos and pos_neg and neg_neg


@theorem
def tilt_controls_the_difference_on_nl_zero():
    """With nl = 0: (n^2 - l^2)^2 = (n^2 + l^2)^2, so the tilt bound n^2 + l^2 >= mu
    of note 186 (2) bounds |n^2 - l^2| below on Sigma."""
    n, l, mu = unknown("n"), unknown("l"), unknown("mu")
    with given(n * l == 0, n**2 + l**2 >= mu, mu > 0):
        return show((n**2 - l**2) ** 2 == (n**2 + l**2) ** 2) and show((n**2 - l**2) ** 2 >= mu**2)


@theorem
def antisymmetric_phase_kills_the_order_six_pole():
    """Contrast (not Sigma): on l = 0 with N1 = 0 one has C = -A, and the weights give
    A[(2n)^2] + C[(2n)^2] = 0 at u = +-i. The order-six pole of 187 sec 4 is lost."""
    A, C, n = unknown("A"), unknown("C"), unknown("n")
    with given(C == -A):
        return show(A * (2 * n) ** 2 + C * (2 * n) ** 2 == 0)
