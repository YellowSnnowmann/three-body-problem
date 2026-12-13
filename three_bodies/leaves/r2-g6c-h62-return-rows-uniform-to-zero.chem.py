"""Scalar checks for leaf r2-g6c-h62-return-rows-uniform-to-zero (note 185 s.3 end).

Joins by reading, not checked here (all listed in the markdown): the structure
hypothesis S (the slow rates in theta are C^k on the closed domain
S^1 x Z x [0, t1], with a Taylor expansion in p; this is notes 183 s.2 to s.4,
185 s.3, and the sibling leaves); HU for the p^12 xi^3 part of U; the ODE
theorem on smooth dependence and Taylor expansion in a parameter; the value of
Lambda (leaf h24-lambda-assembly-and-saddle). This file checks only
 (a) exponent counts: what the p^12 xi^3 part of U costs per revolution and
     per divided row, and that the rows keep O(p) room;
 (b) circle moments: the parity zeros that make the lower limit of a primitive
     irrelevant (the hand join at theta = pi);
 (c) the identity behind the circuit time (1-e^2)^(-3/2), which shows what does
     NOT stay bounded as t -> 0 (the clock, not the rows);
 (d) the four by four determinant at k = 0, whose value is 6 S21.
Nothing here is analysis. No float is used.
"""

from fractions import Fraction
from math import comb

from chemlean import *

# ---- (a) exponents.  A quantity is p^n; we carry only the integer n.

M_EXP = 12  # U contains a part M xi^3 with M = p^12
CHI_RATE_P = 3  # dchi/dtime = sqrt(K q0) p^3 xi^2
DELTA_P = 3  # Delta = 2 pi a0 p^3


@theorem
def u_part_cost_per_revolution():
    """Per unit chi, divide the physical rate by the chi rate; chi range of one
    revolution is 2 pi.  Rates from note 185 s.3: inner elements and h: M xi^3;
    A and the extra N rate: p M xi^3 and p M xi^4."""
    b_c = M_EXP - CHI_RATE_P  # inner elements, h  (b and C)
    a = 1 + M_EXP - CHI_RATE_P  # A
    n_extra = 1 + M_EXP - CHI_RATE_P  # extra N rate (with one more xi)
    return all([show(b_c == 9), show(a == 10), show(n_extra == 10)])


@theorem
def u_part_in_divided_rows_is_far_below_O_p():
    """Rows of note 183 (2) and note 184 s.3.  u = b/p^2.  Rows u1,u2 are divided
    by Delta; the C row and the v row (v = (C - sigma p)/p^2) by Delta p^4 and
    Delta p^2 (after dividing C by p^2); the phi row by Delta p^2."""
    dC, db, dA = 9, 9, 10
    row_u = db - 2 - DELTA_P  # delta u = delta b / p^2, divided by Delta
    row_C = dC - DELTA_P - 4  # D0 C = p^4 [T + O(p)]
    row_v = (dC - 2) - DELTA_P - 2  # delta v = delta C / p^2, divided by Delta p^2
    row_phi = dA - DELTA_P - 2
    return all(
        [
            show(row_u == 4),
            show(row_C == 2),
            show(row_v == 2),
            show(row_phi == 5),
            show(min(row_u, row_C, row_v, row_phi) >= 1),
        ]
    )


@theorem
def pointwise_rates_are_consistent_with_the_rows():
    """db/dchi = O(p^5) means du/dchi = O(p^3), and a revolution (Delta = p^3)
    gives the O(1) row  D0 u = 2 u2 + ...;  dC/dchi = O(p^3) gives
    dv/dchi = O(p) since v = (C - sigma p)/p^2."""
    return all(
        [
            show(5 - 2 == 3),
            show(3 - DELTA_P == 0),
            show(3 - 2 == 1),
        ]
    )


@theorem
def the_C_row_needs_cancellation_not_only_a_bound():
    """Pointwise dC/dchi is p^3, the row is p^3 * p^4 per revolution: four powers
    must cancel.  They do by the zero frozen mean of x y W (section 3 of the
    markdown); a bound alone is not enough, and the cancellation must hold with
    every derivative in z and t."""
    return show(3 + 4 == 7)


@theorem
def pointwise_rate_of_A_is_p4_and_its_mean_is_p5():
    """d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5); the phi row needs Delta p^2 = p^5
    per revolution, so the p^4 part must have zero mean, as F, G do."""
    return show(DELTA_P + 2 == 5)


# ---- (b) circle moments.  mean(x^i y^j), x = cos, y = sin, exact.


def moment(i, j):
    """Mean over the circle of x^i y^j."""
    if i % 2 == 1 or j % 2 == 1:
        return Fraction(0)
    a, b = i // 2, j // 2
    return Fraction(comb(2 * a, a) * comb(2 * b, b), 4 ** (a + b) * comb(a + b, a))


@theorem
def moment_formula_matches_known_values():
    return all(
        [
            show(moment(2, 0) == Fraction(1, 2)),
            show(moment(4, 0) == Fraction(3, 8)),
            show(moment(2, 2) == Fraction(1, 8)),
            show(moment(0, 0) == 1),
        ]
    )


@theorem
def frozen_mean_of_xyW_is_zero_for_every_X_Y():
    """mean(x y W) with W = 1 + X x + Y y is mean(xy) + X mean(x^2 y) + Y mean(x y^2).
    Each coefficient is zero, so the mean is zero for EVERY X, Y."""
    return all([show(moment(1, 1) == 0), show(moment(2, 1) == 0), show(moment(1, 2) == 0)])


@theorem
def derivatives_of_the_frozen_integrand_have_zero_mean():
    """d/dX (x y W) = x^2 y and d/dY (x y W) = x y^2; the scale factor s of
    section 3 multiplies x y W, so d/ds gives x y W again.  All have zero mean.
    These are the coefficients that multiply the constant of a primitive."""
    return all(
        [
            show(moment(2, 1) == 0),
            show(moment(1, 2) == 0),
            show(moment(1, 1) + 0 * moment(2, 1) == 0),
        ]
    )


@theorem
def primitive_constant_drops_out_of_a_circle_mean():
    """mean(g (P + c)) = mean(g P) + c mean(g).  With mean(g) = 0 the constant c,
    which is what a change of lower limit from 0 to pi adds, drops out."""
    g_P, g, c = (unknown(n) for n in ("gP", "g", "c"))
    with given(g == 0):
        return show(g_P + c * g == g_P)


@theorem
def odd_degree_moments_vanish_up_to_degree_six():
    """Parity: this is why every quadrupole to hexadecapole entry is covered."""
    ok = True
    for i in range(0, 7):
        for j in range(0, 7):
            if i % 2 == 1 or j % 2 == 1:
                ok = ok and show(moment(i, j) == 0)
    return ok


# ---- (c) the clock does not stay bounded: what is NOT claimed.


@theorem
def antiderivative_identity_for_the_circuit_time():
    """With W = 1 + e c:  (1 - e^2) = W - (e c + e^2).  Hence
    1/W^2 = [ d/dpsi ( - e sin psi / W ) + 1/W ] / (1 - e^2), and the circle
    integral of 1/W^2 is 2 pi (1 - e^2)^(-3/2) once int 1/W = 2 pi (1 - e^2)^(-1/2).
    This checks the polynomial step only; the last integral is textbook."""
    e, c = unknown("e"), unknown("c")
    W = 1 + e * c
    return show(1 - e**2 == W - (e * c + e**2))


@theorem
def one_minus_e0_squared_is_two_x():
    """e0^2 = 1 - 2x: the circuit time is (2x)^(-3/2) up to constants, so the
    angular rows stay regular at x = 0 (e0 = 1) while the physical period and
    the frequency omega(t, z) of note 184 s.3 do not."""
    x = unknown("x")
    e0 = unknown("e0")
    with given(e0**2 == 1 - 2 * x):
        return show(1 - e0**2 == 2 * x)


@theorem
def e0_is_regular_in_x_near_zero():
    """d e0 / dx = -1/e0 from e0^2 = 1 - 2x, and e0 >= 7/8 for x <= 1/8 gives
    |d e0/dx| <= 8/7: no loss of derivative at t = 0."""
    e0, de = unknown("e0"), unknown("de")
    with given(e0 >= Fraction(7, 8), e0 * de == -1, de <= 0):
        return show(-de <= Fraction(8, 7))


# ---- (d) the nondegeneracy that carries the zero to t = 0.


def det4(m):
    """Leibniz determinant of a 4x4 matrix of expressions."""
    from itertools import permutations

    total = 0
    for perm in permutations(range(4)):
        sign = 1
        seen = list(perm)
        for i in range(4):
            while seen[i] != i:
                j = seen[i]
                seen[i], seen[j] = seen[j], seen[i]
                sign = -sign
        term = sign
        for i in range(4):
            term = term * m[i][perm[i]]
        total = total + term
    return total


@theorem
def limit_determinant_at_k_zero_is_six_S21():
    """N_0(0) = [[0,2,b,0],[3,0,0,0],[0,0,0,1],[t1,t2,tphi,0]] has determinant
    6 (tphi - t2 b / 2) = 6 S21.  With S21 = Lambda e^2 (leaf h24) and
    e >= 3/4 this is >= 6 Lambda (9/16) > 0 for every t in [0, t1]."""
    b, t1, t2, tp = (unknown(n) for n in ("b", "t1", "t2", "tphi"))
    m = [[0, 2, b, 0], [3, 0, 0, 0], [0, 0, 0, 1], [t1, t2, tp, 0]]
    return show(det4(m) == 6 * tp - 3 * b * t2)


@theorem
def lambda_e_squared_is_bounded_below_uniformly():
    """S21 = Lambda e^2, Lambda >= 25/128 (leaf h24), e >= 3/4: S21 >= 225/2048."""
    lam, e = unknown("Lambda"), unknown("e")
    with given(lam >= Fraction(25, 128), e >= Fraction(3, 4)):
        return show(lam * e**2 >= Fraction(25, 128) * Fraction(9, 16))


# ---- the steps that are not programs.


@theorem
def structure_hypothesis_S():
    """S. In theta, with F omitted, the slow right side is C^k on the closed
    set S^1 x Z x [0, t1], has a Taylor expansion in p with C^k coefficients,
    and its coefficients are polynomial in (W, x, y, X, Y1, e0(t)) times
    smooth factors (q0, l, 1/(1-Omega), frame terms)."""
    return sorry("S: notes 183 s.2-4 and 185 s.3, sibling leaves h21..h24 and r2-g6c-h62-angular-root and -perturbation-rates; read, not re-derived")


@theorem
def hypothesis_form_of_U():
    """HU for the p^12 xi^3 part: U = p^12 xi^3 u, u bounded in C^k, xi = 0 included."""
    return sorry("HU of leaf r2-g6c-h62-angular-root-to-apocentre (H61 owns it); read, not derived")


@theorem
def smooth_dependence_and_taylor_in_a_parameter():
    """Textbook: for z' = Phi(theta, z, mu), Phi in C^k on a compact set, the
    flow map over a fixed interval is C^k in (z, mu), and Taylor in p holds
    with a C^(k-1) remainder; the variational equation has coefficients of size
    p^3 so the flow derivative is 1 + O(p^3) (Gronwall)."""
    return sorry("textbook ODE differentiability and Gronwall; hypotheses checked in the markdown")
