"""Leaf f3-cp-structure: the exact algebra behind the shape of the completely parabolic set.

See `f3-cp-structure.md` of the same name for the whole argument. This file checks only the
algebra. Everything else is a hand step, named in the .md.

JOINS BY READING (no program here checks them):
 J1. The reduced equations (s' = w, w' = -(nu/2) w + grad_T U(s) - |w|^2 s, nu' = |w|^2 / 2) are
     derived by hand in section 2 of the .md. Only the radial law nu' = |w|^2 / 2 is checked here,
     in the variables of `fact_zero_push.chem.py`, squared (`radial_law_squared`).
 J2. That the Riemannian Hessian of U on the sphere at a central configuration is
     D^2 U + lam (mass metric), with lam = U / I. Section 4 of the .md.
 J3. That for a collinear central configuration x the mass-weighted Laplacian m^-1 L, with weights
     w_ij = m_i m_j / r_ij^3, has eigenvectors 1 (value 0), x (value lam) and a third one y (value
     mu3), and that the Hessian in the bending direction y is (lam - mu3) |y|^2. Section 4 of the .md.
 J4. Positivity of the polynomial below is shown here for all positive a, b, m1, m2, m3. That it is
     the numerator of D - A B is checked here too (`gap_is_the_polynomial`).
Sources: none. Saari and Hulkower (1981), McGehee (1974), Moeckel: NOT read, nothing rests on them.
"""

from chemlean import *

a, b = unknown("a", above=0), unknown("b", above=0)
m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
c = a + b
M = m1 + m2 + m3

# Collinear order 1, 2, 3 with r12 = a, r23 = b, r13 = a + b. G = 1.
acc1 = m2 / a**2 + m3 / c**2
acc2 = -m1 / a**2 + m3 / b**2
acc3 = -m1 / c**2 - m2 / b**2
A = (m1 + m2) / a**3 - m3 * (1 / b**2 - 1 / c**2) / a
B = (m2 + m3) / b**3 - m1 * (1 / a**2 - 1 / c**2) / b

# The weighted Laplacian: w_ij = m_i m_j / r_ij^3. T is the trace of m^-1 L, D the sum of its
# 2 by 2 principal minors, so the nonzero eigenvalues are the roots of mu^2 - T mu + D.
w12, w13, w23 = m1 * m2 / a**3, m1 * m3 / c**3, m2 * m3 / b**3
D = M * (w12 * w13 + w12 * w23 + w13 * w23) / (m1 * m2 * m3)

num = (
    a**8 * m2 * m3
    + a**8 * m3**2
    + 4 * a**7 * b * m2 * m3
    + 4 * a**7 * b * m3**2
    + 6 * a**6 * b**2 * m2 * m3
    + 6 * a**6 * b**2 * m3**2
    - 5 * a**5 * b**3 * m1 * m3
    + 3 * a**5 * b**3 * m2 * m3
    + 3 * a**5 * b**3 * m3**2
    - 11 * a**4 * b**4 * m1 * m3
    + 3 * a**3 * b**5 * m1**2
    + 3 * a**3 * b**5 * m1 * m2
    - 5 * a**3 * b**5 * m1 * m3
    + 6 * a**2 * b**6 * m1**2
    + 6 * a**2 * b**6 * m1 * m2
    + 4 * a * b**7 * m1**2
    + 4 * a * b**7 * m1 * m2
    + b**8 * m1**2
    + b**8 * m1 * m2
)


@theorem
def collinear_relative_accelerations():
    """x2'' - x1'' = -a A and x3'' - x2'' = -b B. So x'' = -lam x gives lam = A = B."""
    return show(acc2 - acc1 == -a * A) and show(acc3 - acc2 == -b * B)


@theorem
def gap_is_the_polynomial():
    """D - A B = num / (a^5 b^5 (a + b)^4), identically."""
    return show((D - A * B) * a**5 * b**5 * c**4 == num)


# The sum of squares that shows num > 0. Each piece is >= 0; what is left has only plus signs.
_sq = [
    (m3 * a**4 - m1 * b**4) ** 2,  # m3^2 a^8 - 2 m1 m3 a^4 b^4 + m1^2 b^8
    6 * (m3 * a**3 * b - m1 * a * b**3) ** 2,  # 6 m3^2 a^6 b^2 - 12 m1 m3 a^4 b^4 + 6 m1^2 a^2 b^6
    a * b * (2 * m3 * a**3 - exact("5/4") * m1 * a * b**2) ** 2,  # -5 m1 m3 a^5 b^3
    a * b * (2 * m1 * b**3 - exact("5/4") * m3 * a**2 * b) ** 2,  # -5 m1 m3 a^3 b^5
]
_rest = (
    a**8 * m2 * m3
    + 4 * a**7 * b * m2 * m3
    + 6 * a**6 * b**2 * m2 * m3
    + 3 * a**5 * b**3 * m2 * m3
    + 3 * a**5 * b**3 * m3**2
    - exact("25/16") * a**5 * b**3 * m3**2
    + 3 * a**4 * b**4 * m1 * m3
    + 3 * a**3 * b**5 * m1**2
    - exact("25/16") * a**3 * b**5 * m1**2
    + 3 * a**3 * b**5 * m1 * m2
    + 6 * a**2 * b**6 * m1 * m2
    + 4 * a * b**7 * m1 * m2
    + b**8 * m1 * m2
)


@theorem
def num_splits_into_squares_and_plus_terms():
    """num = the four squares above + a sum of terms that are all above 0."""
    return show(num == _sq[0] + _sq[1] + _sq[2] + _sq[3] + _rest)


@theorem
def plus_terms_are_positive():
    """Each term left is a positive coefficient times positive names (25/16 < 3)."""
    return show(_rest > 0)


@theorem
def euler_gap_is_positive():
    """D > A B for every collinear configuration, central or not."""
    return show(
        num > 0, using=[num_splits_into_squares_and_plus_terms(), plus_terms_are_positive()]
    ) and show(D - A * B > 0, using=[gap_is_the_polynomial(), num > 0])


@theorem
def euler_middle_eigenvalue():
    """At an Euler central configuration lam = A = B, lam > 0 and lam mu3 = D. With D > A B, lam < mu3.

    Here A, B, D stand for the values of the formulas above at that configuration (an Euler root is
    irrational, so no example can be written with the formulas themselves). D > A B is
    `euler_gap_is_positive`. So the Hessian in the bending direction, (lam - mu3) |y|^2 by J3, is
    below 0.
    """
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    Av, Bv, Dv = unknown("A"), unknown("B"), unknown("D")
    with given(lam == Av, lam == Bv, lam * mu3 == Dv, Dv > Av * Bv):
        return show(lam < mu3, using=[lam**2 < lam * mu3])


@theorem
def euler_line_hessian_is_positive():
    """Along the line the Hessian is <D^2U z, z> + lam |z|^2 = 2 z.L z + lam |z|^2 > 0."""
    q, lam, z2 = unknown("zLz", above=0), unknown("lam", above=0), unknown("|z|^2", above=0)
    return show(2 * q + lam * z2 > 0)


@theorem
def lagrange_hessian_is_positive():
    """Equilateral side r, lam = M / r^3. In distance coordinates L = sum m_ij (1/r_ij + lam r_ij^2/(2M)).

    dL/dr_ij = m_ij (-1/r^2 + lam r / M) = 0, and d^2L/dr_ij^2 = m_ij (2/r^3 + lam/M) = 3 m_ij / r^3.
    """
    r, mij = unknown("r", above=0), unknown("mij", above=0)
    lam = M / r**3
    return (
        show(mij * (-1 / r**2 + lam * r / M) == 0)
        and show(mij * (2 / r**3 + lam / M) == 3 * mij / r**3)
        and show(3 * mij / r**3 > 0)
    )


@theorem
def positive_h_gives_an_unstable_root():
    """h > 0: at lam = 0 the block is -h < 0, at lam = 1 + h it is > 0."""
    nu, h = unknown("nu", above=0), unknown("h", above=0)

    def block(x):
        return x**2 + nu / 2 * x - h

    return show(block(0) < 0) and show(block(1 + h) > 0)


@theorem
def negative_h_gives_two_stable_roots():
    """h < 0: two roots with sum -nu/2 < 0 and product -h > 0, so Re of each is below 0.

    Real roots: same sign, sum negative. Complex roots: real part -nu/4. Shown here: the block has
    no root at lam >= 0, since there each term is >= 0 and -h > 0.
    """
    nu, h, x = unknown("nu", above=0), unknown("h"), unknown("x")
    with given(x >= 0, h < 0):
        return show(x**2 + nu / 2 * x - h > 0)


# --- The radial law of the reduced flow, in the variables of fact_zero_push. ---
#
# nu = M^(3/4) rho^(1/2) u, |w|^2 = M^(3/2) rho (2 W - u^2), d tau = M^(-3/4) rho^(-3/2) dt.
# Then d(nu^2)/d tau = nu |w|^2. Squared, to stay free of roots: k = M^(3/2).
_rho, _u, _W = unknown("rho", above=0), unknown("u"), unknown("W", above=0)
_k = unknown("k", above=0)


@theorem
def radial_law_squared():
    """(d(nu^2)/d tau)^2 = nu^2 |w|^4, with d/d tau = k^(1/2) rho^(3/2) d/dt.

    nu^2 = k rho u^2, and (rho u^2)' = u (2 W - u^2) from rho' = u, rho u' = W - u^2.
    """
    moves = [(_rho, _u), (_u, (_W - _u**2) / _rho)]
    dP = change(_rho * _u**2, moves)
    lhs = (_k * dP) ** 2 * _k * _rho**3
    nu2 = _k * _rho * _u**2
    w2 = _k * _rho * (2 * _W - _u**2)
    return show(dP == _u * (2 * _W - _u**2)) and show(lhs == nu2 * w2**2)
