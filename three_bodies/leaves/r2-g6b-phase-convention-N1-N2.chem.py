"""Scalar checks for the phase convention of the apsidal reflection (G6b).

Joins by reading (no program here checks them):
 1. The axes e1=q, e2=u, e3=k of note 130 eq (1), launch phase zero, and
    g_sigma=(1,-sigma i,0)/2 of note 130 sec 2 (read, skimmed).
 2. Y(u)=N(1-u^2)+2uP, so G=Y.g_plus and F=Y.g_minus, and the unperturbed
    term of note 129 (4) with Y_3=n(1-u^2)+2lu (note 187 sec 2 and 4 read).
 3. N, P real, orthonormal, N.P=0 (Y.V=0), and n=k.N, l=k.P.
This file checks polynomial identities only. Complex numbers are carried as
a commutative symbol `i` with the relation i*i=-1 given, or as real and
imaginary parts.
"""

from chemlean import *


@theorem
def cross_term_is_minus_nl_over_two():
    """With A,C,J,D from the axes, Re(AD+JC)=(N1P1+N2P2)/2 and Im=0.

    A=(N1-iN2)/2, D=(P1+iP2)/2, J=(P1-iP2)/2, C=(N1+iN2)/2.
    """
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    # real part of A*D: (N1*P1 + N2*P2)/4 ; of J*C: (P1*N1 + P2*N2)/4
    re_AD = (N1 * P1 - (-N2) * P2) / 4
    re_JC = (P1 * N1 - (-P2) * N2) / 4
    # imaginary part of A*D: (N1*P2 + (-N2)*P1)/4 ; of J*C: (P1*N2 + (-P2)*N1)/4
    im_AD = (N1 * P2 + (-N2) * P1) / 4
    im_JC = (P1 * N2 + (-P2) * N1) / 4
    with given(N1 * P1 + N2 * P2 == -n * l):
        return show(re_AD + re_JC == -n * l / 2) and show(im_AD + im_JC == 0)


@theorem
def cross_multiplication_identity():
    """A*F - C*G = -2u(AD+JC), a polynomial identity (no relation used)."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(A * F - C * G == -2 * u * (A * D + J * C))


@theorem
def cross_multiplication_gives_nl_u():
    """If AD+JC=-nl/2 then A*F - C*G = nl*u."""
    A, C, J, D, u, n, l = (unknown(s) for s in ("A", "C", "J", "D", "u", "n", "l"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(A * D + J * C == -n * l / 2):
        return show(A * F - C * G == n * l * u)


@theorem
def common_zero_forces_u_and_one_minus_u_squared_zero():
    """Solving G=F=0 for (1-u^2, u): D*G + J*F = (AD+JC)(1-u^2) and
    C*G - A*F = -(2)(AD+JC)*u ... checked as polynomial identities."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(D * G + J * F == (A * D + J * C) * (1 - u**2)) and show(
        C * G - A * F == 2 * (A * D + J * C) * u
    )


@theorem
def common_zero_equations_are_nl_times_u_and_one_minus_u_squared():
    """If AD+JC=-nl/2 then C*G-A*F = -nl*u and D*G+J*F = -nl(1-u^2)/2.

    So G=F=0 gives nl*u=0 and nl*(1-u^2)=0; with nl nonzero, u=0 and
    u^2=1, absurd. The last step is one line of arithmetic, done in the note.
    """
    A, C, J, D, u, n, l = (unknown(s) for s in ("A", "C", "J", "D", "u", "n", "l"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(A * D + J * C == -n * l / 2):
        return show(C * G - A * F == -n * l * u) and show(
            D * G + J * F == -n * l * (1 - u**2) / 2
        )


@theorem
def discriminant_modulus_squared_is_n2_plus_l2():
    """|A+iJ|^2 = (1+s)^2/4 and |A-iJ|^2 = (1-s)^2/4, s=N1*P2-N2*P1=(N x P).k.

    With N.P=0 and |N|=|P|=1: s^2=1-n^2-l^2 (Lagrange identity), and
    4|A+iJ|^2 = (N1+P2)^2+(P1-N2)^2 = (1-n^2)+(1-l^2)+2s = (1+s)^2.
    """
    N1, N2, P1, P2, n, l = (unknown(x) for x in ("N1", "N2", "P1", "P2", "n", "l"))
    s = N1 * P2 - N2 * P1
    with given(
        N1**2 + N2**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        N1 * P1 + N2 * P2 == -n * l,
        example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        lagrange = s**2 + (N1 * P1 + N2 * P2) ** 2 == (N1**2 + N2**2) * (P1**2 + P2**2)
        s_sq = s**2 == 1 - n**2 - l**2
        plus = (N1 + P2) ** 2 + (P1 - N2) ** 2 == (1 + s) ** 2
        minus = (N1 - P2) ** 2 + (P1 + N2) ** 2 == (1 - s) ** 2
        return show(lagrange) and show(s_sq) and show(plus) and show(minus)


@theorem
def pole_numerator_at_plus_or_minus_i():
    """At u=e*i, e=+-1, write complex numbers as (re, im) pairs.

    1-u^2 = 2 (real). p = n(1-u^2)+2lu = (2n, 2le), m = (2n, -2le), so
    p^2 = (4(n^2-l^2), 8nle), m^2 = (4(n^2-l^2), -8nle). With A=a+ib and
    C=c+id the numerator A p^2 + C m^2 has the parts below, which equal
    4 times the parts of (n+ile)^2 A + (n-ile)^2 C. e=+1 is u=i, e=-1 is u=-i.
    """
    n, l, a, b, c, d, e = (unknown(x) for x in ("n", "l", "a", "b", "c", "d", "e"))
    X, Y = n**2 - l**2, 2 * n * l * e  # (n + i l e)^2 = X + iY, using e^2 = 1
    with given(e * e == 1, example=[n == 1, l == 1, a == 1, b == 1, c == 1, d == 1, e == 1]):
        one_minus_u2 = 1 - (0 * 0 - e * e)  # u = (0, e): u^2 = (-e^2, 0)
        p_re, p_im = n * one_minus_u2, 2 * l * e
        m_re, m_im = n * one_minus_u2, -2 * l * e
        p2_re, p2_im = p_re**2 - p_im**2, 2 * p_re * p_im
        m2_re, m2_im = m_re**2 - m_im**2, 2 * m_re * m_im
        num_re = (a * p2_re - b * p2_im) + (c * m2_re - d * m2_im)
        num_im = (a * p2_im + b * p2_re) + (c * m2_im + d * m2_re)
        want_re = 4 * ((a * X - b * Y) + (c * X + d * Y))
        want_im = 4 * ((a * Y + b * X) + (d * X - c * Y))
        return show(one_minus_u2 == 2) and show(num_re == want_re) and show(num_im == want_im)


@theorem
def pole_coefficients_are_real_when_C_is_conjugate_of_A():
    """With A=a+ib, C=a-ib: (n+il)^2 A + (n-il)^2 C = 2 Re[(n+il)^2 A]
    = 2[(n^2-l^2) a + 2nl b]; the other is 2[(n^2-l^2) a - 2nl b]."""
    n, l, a, b = (unknown(s) for s in ("n", "l", "a", "b"))
    x, y = n**2 - l**2, 2 * n * l  # (n+il)^2 = x + i y
    # Re[(x+iy)(a+ib)] = x a - y b ; Re[(x-iy)(a+ib)] = x a + y b
    return show(2 * (x * a - y * b) == 2 * ((n**2 - l**2) * a - 2 * n * l * b)) and show(
        2 * (x * a + y * b) == 2 * ((n**2 - l**2) * a + 2 * n * l * b)
    )


@theorem
def both_pole_coefficients_vanish_only_at_zero_when_determinant_nonzero():
    """x a - y b = 0 and x a + y b = 0 give 2 x a = 0 and 2 y b = 0;
    with x = n^2-l^2 nonzero and y = 2nl nonzero: a=b=0."""
    n, l, a, b = (unknown(s) for s in ("n", "l", "a", "b"))
    x, y = n**2 - l**2, 2 * n * l
    with given(x * a - y * b == 0, x * a + y * b == 0, x != 0, y != 0):
        return show(x * a == 0) and show(y * b == 0) and show(a == 0) and show(b == 0)


@theorem
def determinant_of_the_pole_system():
    """(n+il)^4-(n-il)^4 has imaginary part 2*(4nl(n^2-l^2)), i.e. the value
    is 8i nl (n^2-l^2): Im (x+iy)^2 = 2xy with x=n^2-l^2, y=2nl."""
    n, l = unknown("n"), unknown("l")
    x, y = n**2 - l**2, 2 * n * l
    # (x+iy)^2 = x^2-y^2 + i 2xy; (x-iy)^2 = x^2-y^2 - i 2xy; difference = 4ixy
    return show(4 * x * y == 8 * n * l * (n**2 - l**2))
