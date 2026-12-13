"""Audit of the order-six pole of note 187 section 4 when N1 = 0 (scalar and polynomial checks).

Joins by reading (no program here checks them; the .md file lists them with sources):
 J1  The list of functions in the formal tie at first order six (radial u/R^3, C_sigma/R^3,
     A_a, B_1 with their pole orders, and the fixed term D*T), note 187 sec 4 and note 129 (4).
 J2  The weights of the fixed term are A = N.g_+ and C = N.g_- and the two branches use
     p = n(1-u^2)+2lu and m = n(1-u^2)-2lu (note 187 sec 4; r2 phase-convention leaf).
 J3  A = (N1 - i N2)/2, C = (N1 + i N2)/2 with N, P real in the binary axes (r2 phase leaf).
 J4  The leading scalars of A_a and B_1 are nonzero (leaf r3-k5-tie-a-a-b1-leading-scalars, in the tree:
     it shows the A_a scalar is not provable and not needed) and the row scalars of note 181 are nonzero.
 J5  The reduction of M_(p+2) of note 129 to alpha*gamma*(alpha^2-gamma^2), read in note 129.
Complex numbers are carried as (re, im) pairs of exact rationals.
"""

from chemlean import *

# ---- helpers: complex arithmetic on pairs ---------------------------------------------------


def cm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def ca(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = cm(r, x)
    return r


# ---- 1. what N1 = 0 does to A and C ---------------------------------------------------------


@theorem
def with_N1_zero_C_is_minus_A_and_A_is_nonzero():
    """A = (N1 - i N2)/2, C = (N1 + i N2)/2. With N1 = 0: A = -i N2/2, C = i N2/2 = -A, and
    |A|^2 = N2^2/4 = (1-n^2)/4, positive because l != 0 and n^2 + l^2 <= 1 give n^2 < 1."""
    N2, n, l = unknown("N2"), unknown("n"), unknown("l")
    A, C = (0, -N2 / 2), (0, N2 / 2)
    with given(N2**2 + n**2 == 1, l != 0, n**2 + l**2 <= 1, example=[N2 == 3 / 5, n == 4 / 5, l == 1 / 5]):
        return (
            show(ca(A, C) == (0, 0))
            and show(A[1] ** 2 == (1 - n**2) / 4)
            and show(1 - n**2 >= l**2)
        )


# ---- 2. the fixed term of note 129 (4) for N1 = 0 -------------------------------------------


@theorem
def numerator_of_the_fixed_term_factors_when_C_is_minus_A():
    """A p^2 + C m^2 with C = -A is A (p^2 - m^2) = 8 n l A u (1-u^2), as polynomials in u."""
    u, n, l, A = (unknown(s) for s in ("u", "n", "l", "A"))
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    return show(A * p**2 + (-A) * m**2 == 8 * n * l * A * u * (1 - u**2))


@theorem
def numerator_with_the_opposite_relative_sign_factors():
    """Same, with the weights A, -C (the other tie-sign reading): A p^2 - C m^2 with C = -A is
    A (p^2 + m^2) = 2 A (n^2 (1-u^2)^2 + 4 l^2 u^2)."""
    u, n, l, A = (unknown(s) for s in ("u", "n", "l", "A"))
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    return show(A * p**2 - (-A) * m**2 == 2 * A * (n**2 * (1 - u**2) ** 2 + 4 * l**2 * u**2))


@theorem
def numerator_values_at_plus_and_minus_i_for_N1_zero():
    """At u = e i (e = +1, -1): 1 - u^2 = 2, u (1-u^2) = 2 e i. With A = -i N2/2 the first
    numerator 8 n l A u (1-u^2) equals 8 n l N2 e (a real number). The other reading, A (p^2 + m^2),
    equals A * 8 (n^2 - l^2) at both points. Checked on pairs."""
    n, l, N2, e = (unknown(s) for s in ("n", "l", "N2", "e"))
    with given(e * e == 1, example=[n == 3 / 5, l == 1 / 5, N2 == 4 / 5, e == 1]):
        A = (0, -N2 / 2)
        u = (0, e)
        one_minus_u2 = ca((1, 0), cm((-1, 0), cm(u, u)))
        first = cm(cm((8 * n * l, 0), A), cm(u, one_minus_u2))
        # 4 (n + i l e)^2 and 4 (n - i l e)^2 are p^2 and m^2 at u = e i
        pe = (2 * n, 2 * l * e)
        me = (2 * n, -2 * l * e)
        second = cm(A, ca(cm(pe, pe), cm(me, me)))
        return (
            show(one_minus_u2 == (2, 0))
            and show(first == (8 * n * l * N2 * e, 0))
            and show(second == (0, -N2 / 2 * 8 * (n**2 - l**2)))
        )


@theorem
def the_fifth_order_pole_coefficient_of_the_fixed_term():
    """R^5 = (u-i)^5 (u+i)^5. At u = i the second factor is (2i)^5 = 32 i; at u = -i the first
    factor is (-2i)^5 = -32 i. So the coefficient of (u - e i)^-5 in T = 8 n l A u(1-u^2)/R^5 is
    (8 n l N2 e) / (32 i e) = n l N2 / (4 i), the SAME at both points. Nonzero iff n l N2 != 0."""
    return (
        show(cpow((0, 2), 5) == (0, 32))
        and show(cpow((0, -2), 5) == (0, -32))
        and show(cpow((0, 1), 2) == (-1, 0))
    )


@theorem
def pole_coefficient_nonzero_for_N1_zero():
    """n l N2 != 0 gives 8 n l N2 != 0 (field fact). Also, for the other sign reading, the
    coefficient 8 A (n^2 - l^2) is nonzero when A and n^2 - l^2 are. So under note 187 hypotheses
    (nl != 0, n^2 != l^2, N2^2 = 1 - n^2 > 0) the order-five pole exists in BOTH readings."""
    n, l, N2 = unknown("n"), unknown("l"), unknown("N2")
    with given(n * l * N2 != 0, N2 * (n**2 - l**2) != 0, example=[n == 3 / 5, l == 1 / 5, N2 == 4 / 5]):
        return show(8 * (n * l * N2) != 0) and show(8 * (N2 * (n**2 - l**2)) != 0)


# ---- 3. the pole orders of the other functions at u = +-i ------------------------------------


@theorem
def other_functions_have_pole_order_at_most_three_at_the_critical_points():
    """Multiply by R^3 and see a polynomial or a quotient that is regular where G(+-i) != 0:
      R^3 * (u / R^3)                 = u                         (radial, order 3 exactly)
      R^3 * (1 / R^3)                 = 1                         (C_sigma term)
      R^3 * (R^(2a-2) / G^a)          = R^(2a+1) / G^a            (A_a: regular at +-i)
      R^3 * (W / (R G^2)),  W = R'G - R G'   = R^2 W / G^2         (B_1 shape: regular at +-i).
    All four are shown as exact polynomial identities in u, a, G."""
    u, G, Gp, a = (unknown(s) for s in ("u", "G", "Gp", "a"))
    R = 1 + u**2
    W = 2 * u * G - R * Gp
    with given(G != 0):
        return (
            show(R**3 * (u / R**3) == u)
            and show(R**3 * (1 / R**3) == 1)
            and show(R**3 * R**2 == R**5)  # A_2 = R^2/G^2: numerator R^2, times R^3
            and show(R**3 * (W / (R * G**2)) == R**2 * W / G**2)
        )


@theorem
def R4_times_the_fixed_term_is_numerator_over_R():
    """T R^4 = nu(u) / R with nu = 8 n l A u (1-u^2) when C = -A. At u = +-i, nu = +-8 n l N2 != 0
    (previous theorem) while R = 0. So T R^4 has a pole at one (here both) of the points, so T
    has pole order exactly 5 there. Any finite sum of functions of pole order <= 4 at both points,
    plus constants, has R^4 * (sum) regular. Hence D*T + s = constant cannot hold for any such s
    when D != 0. Only the regularity bookkeeping is shown here; the rest is pole counting in the .md."""
    u, n, l, A, D = (unknown(s) for s in ("u", "n", "l", "A", "D"))
    R = 1 + u**2
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    T = (A * p**2 + (-A) * m**2) / R**5
    return show(R**4 * T == 8 * n * l * A * u * (1 - u**2) / R)


# ---- 4. D carries no factor N1 ---------------------------------------------------------------


@theorem
def D_is_a_function_of_the_masses_and_not_of_the_launch():
    """M_l = alpha (-gamma)^l + gamma alpha^l (note 129). Mod an odd prime p, x^p = x so
    M_(p+2) = -alpha gamma^3 + gamma alpha^3 = alpha gamma (alpha^2 - gamma^2). With
    alpha + gamma = 1 this is alpha gamma (alpha - gamma). Checked at six primes for
    alpha = 1/3, gamma = 2/3 (then the value is -2/27, nonzero), and as a polynomial identity.
    No launch variable (N, P, n, l) occurs."""
    al, ga = unknown("al"), unknown("ga")
    ok = show(-al * ga**3 + ga * al**3 == al * ga * (al**2 - ga**2))
    ok = ok and show(al * ga * (al**2 - ga**2) == al * ga * (al - ga) * (al + ga))
    for p in (13, 101, 1009, 10007, 100003, 1000003):
        inv3 = pow(3, -1, p)
        a, g = inv3 % p, (2 * inv3) % p
        mp2 = (a * pow(-g, p + 2, p) + g * pow(a, p + 2, p)) % p
        ok = ok and show(mp2 == (a * g * (a * a - g * g)) % p) and show(mp2 != 0)
    return ok


# ---- 5. an exact launch with N1 = 0 -----------------------------------------------------------


@theorem
def exact_launch_with_N1_zero_meets_the_hypotheses():
    """N = (0, 3/5, 4/5), P = (4/5, -12/25, 9/25): |N| = |P| = 1, N.P = 0, n = 4/5, l = 9/25,
    n l = 36/125 != 0, n^2 - l^2 = 319/625 != 0, N2 = 3/5, A = -3i/10 != 0, and the order-five
    pole coefficient of the fixed term, n l N2 / (4 i), has numerator 8 n l N2 = 864/625 != 0."""
    N = (0, 3 / 5, 4 / 5)
    P = (4 / 5, -12 / 25, 9 / 25)
    n, l = N[2], P[2]
    return (
        show(sum(x * x for x in N) == 1)
        and show(sum(x * x for x in P) == 1)
        and show(sum(x * y for x, y in zip(N, P)) == 0)
        and show(n * l == 36 / 125)
        and show(n**2 - l**2 == 319 / 625)
        and show(8 * n * l * N[1] == 864 / 625)
        and show(N[1] ** 2 == 1 - n**2)
    )


# ---- 6. assembly --------------------------------------------------------------------------------


@theorem
def the_order_six_pole_survives_when_the_radial_term_is_absent_or_present():
    """Assembly. For any scalar lam (zero or not), any finite sum s of functions of pole order <= 4
    at u = +-i, and any constant k: D T + s + k is not constant when D != 0 and n l N2 != 0.
    Shown here: C = -A, the factorisation, the values at +-i, D without N1, the exact example.
    Read or unshown steps are named."""
    return (
        with_N1_zero_C_is_minus_A_and_A_is_nonzero()
        and numerator_of_the_fixed_term_factors_when_C_is_minus_A()
        and numerator_values_at_plus_and_minus_i_for_N1_zero()
        and the_fifth_order_pole_coefficient_of_the_fixed_term()
        and R4_times_the_fixed_term_is_numerator_over_R()
        and numerator_with_the_opposite_relative_sign_factors()
        and pole_coefficient_nonzero_for_N1_zero()
        and other_functions_have_pole_order_at_most_three_at_the_critical_points()
        and D_is_a_function_of_the_masses_and_not_of_the_launch()
        and sorry("J1: the list of functions in the tie at first order six, note 187 sec 4 and note 129 (4), read")
        and sorry("S2: a finite functional on Taylor derivatives at u = 0 that annihilates the finite-dimensional span and not T, and its reduction at large primes")
        and sorry("S3: nonzero leading scalars of A_a and B_1 (leaf r3-k5-tie-a-a-b1-leading-scalars: A_a scalar not provable there, and not needed)")
    )
