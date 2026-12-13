"""Order-seven row of the apsidal arc family (round 2, leaf r2-g6b-order-seven-row, second pass).

Joins by reading (no program here checks them; the markdown beside this file lists them in full):
  J1  Note 129 sec 2 (budget (2)), sec 3 (rules for which rows vanish), sec 4 (rows (3), (4)),
      sec 5 (lifting finite linear systems from F_p to C), sec 7 (rows along an arc).
  J2  Note 130 sec 1 (the a > 0 list, read in full) and sec 2 (weight argument, shapes A_a, B_a).
  J3  Note 187 sec 2 and 4: chart X = 1-u^2, Yh = 2u, R = 1+u^2, a T = u + u^3/3, fixed function
      [A Y3(u)^2 + C Y3(-u)^2] / R^5, Y3 = n X + l Yh.
  J4  A = (N1 - i N2)/2, C = (N1 + i N2)/2 (h77 join 3).
  J5  Frozen weights: along an arc the factor (e.g_sigma)^p is, in F_p[[t]], the constant (e0.g_sigma)^p
      plus terms of t-degree >= p (Frobenius), and equals e0.g_sigma at the selected primes.
  J6  The rows at all j assemble, after lifting, into one identity of functions analytic in (t, T)
      (the form of 129 sec 5 and sec 7, "using for each row its own N = 2p+6+3j").
This file checks polynomial identities and a finite enumeration of the budget. It does not check
any orbit, normal form, residue modulo p, or the analytic moving-chart step.
"""

from chemlean import *

# ---- 1. the order-six fixed function on any apsidal Kepler orbit --------------------------------
# X (even in time) and Yh (odd in time) are the coordinates in the frame N, P of the orbit through
# the arc point; R^2 = X^2 + Yh^2 at every energy.  Y3(+-T) = n X +- l Yh.


@theorem
def fixed_function_numerator_in_orbit_form():
    """A (nX+lYh)^2 + C (nX-lYh)^2 = N1 (n^2+l^2) R^2/2 + N1 (n^2-l^2)(X^2-Yh^2)/2 + 2nl (A-C) X Yh."""
    A, C, n, l, X, Yh = (unknown(s) for s in ("A", "C", "n", "l", "X", "Yh"))
    N1, dAC = A + C, A - C
    lhs = A * (n * X + l * Yh) ** 2 + C * (n * X - l * Yh) ** 2
    rhs = (
        N1 * (n**2 + l**2) * (X**2 + Yh**2) / 2
        + N1 * (n**2 - l**2) * (X**2 - Yh**2) / 2
        + 2 * n * l * dAC * X * Yh
    )
    return show(lhs == rhs)


@theorem
def frozen_equal_weights_leave_only_the_radial_and_the_even_shape():
    """With the weights frozen at A0 = C0 (N2 = 0 at the constant point), for ANY arc values n, l:
    A0 [(nX+lYh)^2 + (nX-lYh)^2] = A0 [(n^2+l^2) R^2 + (n^2-l^2)(X^2-Yh^2)].  No X Yh term at all."""
    A0, n, l, X, Yh = (unknown(s) for s in ("A0", "n", "l", "X", "Yh"))
    lhs = A0 * ((n * X + l * Yh) ** 2 + (n * X - l * Yh) ** 2)
    rhs = A0 * ((n**2 + l**2) * (X**2 + Yh**2) + (n**2 - l**2) * (X**2 - Yh**2))
    return show(lhs == rhs)


@theorem
def parabolic_chart_square_difference_and_product():
    """With X = 1-u^2, Yh = 2u, R = 1+u^2: X^2+Yh^2 = R^2, X^2-Yh^2 = 8-8R+R^2, X Yh = 2u(2-R)."""
    u, R = unknown("u"), unknown("R")
    X, Yh = 1 - u**2, 2 * u
    with given(R == 1 + u**2, example=[u == 2, R == 5]):
        return (
            show(X**2 + Yh**2 == R**2)
            and show(X**2 - Yh**2 == 8 - 8 * R + R**2)
            and show(X * Yh == 2 * u * (2 - R))
        )


@theorem
def the_even_shape_is_twice_x_squared_at_a_complex_collision():
    """Where R^2 = X^2 + Yh^2 = 0: X^2 - Yh^2 = 2 X^2.  (X != 0 there: X = Yh = 0 would make the
    angular momentum X Yh' - Yh X' vanish; that step is by hand.)"""
    X, Yh = unknown("X"), unknown("Yh")
    with given(X**2 + Yh**2 == 0, example=[X == 0, Yh == 0]):
        return show(X**2 - Yh**2 == 2 * X**2)


@theorem
def parabolic_collision_value_of_the_even_shape():
    """At u = +-i: X^2 - Yh^2 = 8, the pole coefficient 4 E' of 187.  Written as divisibility:
    X^2 - Yh^2 - 8 = (1+u^2)(u^2-7), with X = 1-u^2, Yh = 2u."""
    u = unknown("u")
    X, Yh = 1 - u**2, 2 * u
    return show(X**2 - Yh**2 - 8 == (1 + u**2) * (u**2 - 7))


# ---- 2. the a = 0 order-seven row R7c and its signed time function ---------------------------


@theorem
def signed_sum_of_an_odd_function_with_equal_signs():
    """R7c enters with sign factor (sigma i)^(j+1) against (sigma i)^j for row (4).  For h odd in T,
    sum_sigma (sigma i) w_sigma h(sigma T) = i (w_+ + w_-) h(T): A (I h) + C (-I)(-h) = I (A+C) h."""
    A, C, I, h = (unknown(s) for s in ("A", "C", "I", "h"))
    return show(A * (I * h) + C * (-I) * (-h) == I * (A + C) * h)


@theorem
def b0_of_r_minus_two_in_the_chart():
    """B0 = d/dT = (a/R) d/du (since a dT/du = 1+u^2 = R) and d(R^-2)/du = -2 R^-3 (2u).
    So B0(R^-2) = -4 a u / R^4.  Checked here as the product rule for R^-2 = (R^-1)^2 written with
    W = 1/R: d(W^2)/du = 2 W dW/du, dW/du = -W^2 dR/du, dR/du = 2u."""
    W, u, a = unknown("W"), unknown("u"), unknown("a")
    dR = 2 * u
    dW = -(W**2) * dR
    d_W2 = 2 * W * dW
    return show(a * W * d_W2 == -4 * a * u * W**4)


@theorem
def r7c_pole_is_exactly_four_at_both_critical_points():
    """u / R^4 = u / ((u-i)^4 (u+i)^4): the leading coefficient at u = +-i is u/(2u)^4 evaluated
    there, i.e. +-i/16, nonzero.  Checked as divisibility: (2u)^4 - 16 = 16 (1+u^2)(u^2-1), so
    (2u)^4 = 16 at u^2 = -1."""
    u = unknown("u")
    return show((2 * u) ** 4 - 16 == 16 * (1 + u**2) * (u**2 - 1))


# ---- 3. what can break the equal-weight collapse at higher order ------------------------------


@theorem
def sign_dependent_scalars_break_the_collapse():
    """c+ (X+Y)^2 + c- (X-Y)^2 = (c+ + c-)(X^2+Y^2) + 2 (c+ - c-) X Y."""
    cp, cm, X, Y = (unknown(s) for s in ("cp", "cm", "X", "Y"))
    lhs = cp * (X + Y) ** 2 + cm * (X - Y) ** 2
    return show(lhs == (cp + cm) * (X**2 + Y**2) + 2 * (cp - cm) * X * Y)


@theorem
def quartic_shapes_are_not_radial_on_the_degenerate_set():
    """(X+Y)^4 + (X-Y)^4 = 2 (X^2+Y^2)^2 + 8 X^2 Y^2: equal weights do not collapse Y3^4."""
    X, Y = unknown("X"), unknown("Y")
    return show((X + Y) ** 4 + (X - Y) ** 4 == 2 * (X**2 + Y**2) ** 2 + 8 * X**2 * Y**2)


# ---- 4. the budget and the enumeration of rows -----------------------------------------------


@theorem
def budget_identity_difference_from_2p_plus_3j():
    """Delta = 2(L-p)+2r+6b+3(J0-j)+d+c a with J0-j = loss-b+x and m = L-p+b+a equals
    2m + 2r + b + 3 loss + 3x + d + (c-2) a."""
    Lp, r, b, J0mj, d, c, a, loss, x, m = (
        unknown(s) for s in ("Lp", "r", "b", "J0mj", "d", "c", "a", "loss", "x", "m")
    )
    with given(
        J0mj == loss - b + x,
        m == Lp + b + a,
        example=[Lp == 0, r == 1, b == 0, J0mj == 0, d == 0, c == 5, a == 0, loss == 0, x == 0, m == 0],
    ):
        lhs = 2 * Lp + 2 * r + 6 * b + 3 * J0mj + d + c * a
        rhs = 2 * m + 2 * r + b + 3 * loss + 3 * x + d + (c - 2) * a
        return show(lhs == rhs)


def eccentricity_order_allowed(r, lp, a, loss):
    """Is there an order nu <= a in eccentricity, nu = p - L mod 2, at which the frequency-p initial
    component can be nonzero on the circle (every plane)?  lp = L - p.

    loss = 1: the cofactor of the extra p, bounded by the unreduced frequency bound: nu >= p - L.
    loss = 0: reduction mod p.  r = 1: L < p drops (Legendre P_L = P_(p-1-L)), L = p has M_p = 0;
    r = 2, L = p: one multipole > (p-1)/2 drops, total angular degree <= p - 2, so nu >= 2.
    Parity: on the circle frequencies are = L mod 2; each eccentricity power shifts by one.
    Inclination and semimajor axis keep parity, so they never help.
    """
    if loss == 1:
        lo = max(0, -lp)
    elif r == 1:
        if lp <= 0:
            return False
        lo = 0
    elif r == 2 and lp == 0:
        lo = 2
    else:
        lo = max(0, -lp)
    return any((nu + lp) % 2 == 0 for nu in range(lo, a + 1))


def rows(delta_int, amax=0):
    """All (r, b, a, L-p, loss, x, d) with integer budget 2m+2r+b+3loss+3x+d = delta_int that are
    not removed.  Rule V4: d > 0 needs an f B bracket before the first division (x > 0) or a mean
    tide bracket after one (b > 0); static tides have no outer bracket (129 sec 7, 130 sec 1)."""
    out = []
    for r in range(1, 6):
        for b in range(0, 6):
            for a in range(0, amax + 1):
                for m in range(0, 6):
                    for loss in (0, 1):
                        for x in range(0, 3):
                            for d in range(0, r + b):
                                if 2 * m + 2 * r + b + 3 * loss + 3 * x + d != delta_int:
                                    continue
                                lp = m - b - a
                                if d > 0 and b == 0 and x == 0:
                                    continue
                                if not eccentricity_order_allowed(r, lp, a, loss):
                                    continue
                                out.append((r, b, a, lp, loss, x, d))
    return sorted(out)


def positive_a(delta_int):
    return [row for row in rows(delta_int, amax=3) if row[2] > 0]


# Validation against the tables that the notes give.  Entries are (r, b, a, L-p, loss, x, d).
# Note 129 sec 4: order N-1 (Delta 5) one row, order N (Delta 6) two rows, a = 0.
assert rows(5) == [(1, 0, 0, 0, 1, 0, 0)]
assert rows(6) == [(1, 0, 0, 2, 0, 0, 0), (3, 0, 0, 0, 0, 0, 0)]
# Note 130 sec 1: with a > 0 and integer budget <= 5 (difference 4 + lambda a, 5 + lambda a),
# exactly r = 2, L = p - a, loss 0 and r = 1, L = p - a, loss 1 (a = 1, 2, 3 shown).
assert positive_a(4) == [(2, 0, a, -a, 0, 0, 0) for a in (1, 2, 3)]
assert positive_a(5) == [(1, 0, a, -a, 1, 0, 0) for a in (1, 2, 3)]

# New.  Delta 7, a = 0: exactly one row, R7c: two tides, L = p, no jet, one extra p (loss 1).
SEVEN = rows(7)
assert SEVEN == [(2, 0, 0, 0, 1, 0, 0)]
# Delta 8, a = 0 (for the next round): four rows.
EIGHT = rows(8)
assert EIGHT == [
    (1, 0, 0, 0, 1, 1, 0),
    (1, 1, 0, 0, 1, 0, 0),
    (2, 0, 0, 2, 0, 0, 0),
    (4, 0, 0, 0, 0, 0, 0),
]
# a > 0 rows at integer budget 6, a = 1 (difference 6 + a delta_sigma < 8 needs a = 1).
assert [row for row in positive_a(6) if row[2] == 1] == [(1, 0, 1, 1, 0, 0, 0), (3, 0, 1, -1, 0, 0, 0)]


@theorem
def at_order_seven_exactly_one_row_survives_at_a_zero():
    """R7c = (r 2, b 0, L p, loss 1).  The rows R7a (r 1, L p+1, b 1, k 1) and R7b (r 2, L p, b 1,
    k 1) of the first pass are removed: R7a by parity, R7b mod p (and its loss form costs 10)."""
    r7a_like = [row for row in rows(7) if row[0] == 1]
    r7b_like = [row for row in rows(7) if row[0] == 2 and row[1] == 1]
    return show(len(SEVEN) == 1) and show(len(r7a_like) == 0) and show(len(r7b_like) == 0)


@theorem
def the_old_rule_v2_removed_a_live_row():
    """Note 129 sec 3 says 'use loss = 1 for r = 2, L = p, k = 0'.  The first pass removed that row
    for both values of loss.  With loss = 1 it costs exactly 7 and survives."""
    return show((2, 0, 0, 0, 1, 0, 0) in rows(7))


# ---- 5. what is not shown ------------------------------------------------------------------


@theorem
def the_rows_assemble_into_one_analytic_identity():
    """J6 as a step: the equations at t-degree l N(j) + kappa for all j lift to one identity."""
    return sorry(
        "For each kappa < 2l, the equations at t-degrees l N(j) + kappa' (kappa' <= kappa, all j >= 1) "
        "lift (129 sec 5 argument, finite width, decreasing affine solution spaces) to: "
        "sum_i c_i(t) F_i(e(t), z(t); T) = const(t) mod t^(kappa+1), with c_i polynomials over C and "
        "F_i the row functions on the Kepler orbit of the arc point.  Read, not checked."
    )


@theorem
def the_a_positive_rows_have_poles_of_order_at_most_three():
    """Weight argument of 130 sec 2 for the rows (1,0,1,+1) and (3,0,1,-1) at integer budget 6."""
    return sorry(
        "Rows with a > 0 below difference 8: A_a (regular at R = 0), B_a (pole <= 1), and at budget "
        "6 with a = 1: shapes G/R^3, 1/(G R), Y3^2/(G R^3), R^-1/G (pole <= 3).  Derived by hand from "
        "the weight argument of 130 sec 2; not checked."
    )


@theorem
def the_scalar_of_r7c_modulo_p():
    """c7/p mod p, the analogue of M_p/p in (3) of note 129."""
    return sorry(
        "c7 is the coefficient of G_sigma^p R^(-2p-2) at frequency sigma p in the two-tide part of H1 "
        "on the reference circle; it is 0 mod p (129 sec 3).  Its value c7/p mod p is not computed. "
        "On exact U_b the pole of order four forces c7/p = 0; a contradiction would need c7/p != 0 "
        "at infinitely many selected primes, a Fermat-quotient-type statement."
    )


@theorem
def the_order_eight_rows_on_the_exact_degenerate_set():
    """Exact U_b arcs (n^2 = l^2 identically) need the four Delta-8 rows."""
    return sorry(
        "On arcs inside n^2 = l^2 the rows through Delta 7 give no pole of order 5.  At Delta 8 the "
        "row (2,0,0,+2) has shape Y3^2/R^6 per sign; it gives a pole of order 6 iff its two sign "
        "scalars differ.  Its scalars, and those of (4,0,0,0), are not computed."
    )
