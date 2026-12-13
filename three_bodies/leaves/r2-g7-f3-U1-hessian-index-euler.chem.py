"""Leaf r2-g7-f3-U1-hessian-index-euler: the algebra behind "each Euler CC is a saddle of U-tilde".

See `r2-g7-f3-U1-hessian-index-euler.md` for the whole argument. This file checks the algebra only.

JOINS BY READING (no program here checks them):
 J1. Hessian of U-tilde = U sqrt(I) at a critical point equals the Hessian of U on {I = 1, centre 0},
     which is D^2 U + lam M on the tangent space, lam = U / I. Rotation direction is in the kernel.
 J2. D^2 of 1/|d| at d = (dx, 0) is diag(2, -1) / |dx|^3 (planar). Hence on a collinear configuration
     D^2 U (v, v) = sum w_ij [2 (du_ij)^2 - (dy_ij)^2], w_ij = m_i m_j / r_ij^3.
 J3. The two tangent directions (longitudinal, transverse) are both given by the third eigenvector y3
     of N = M^-1 L (M-orthogonal to 1 and x), so each Hessian is one number times |y3|^2.
 J4. lam mu3 = D: product of the nonzero eigenvalues of N is e2(N), because det N = 0.
Sources: Smale, Palmore, Moeckel: named, NOT read, nothing rests on them.
"""

from chemlean import *

a, b = unknown("a", above=0), unknown("b", above=0)
m1, m2, m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
c = a + b
M = m1 + m2 + m3

# Collinear order 1, 2, 3 with r12 = a, r23 = b, r13 = a + b. G = 1.
A = (m1 + m2) / a**3 - m3 * (1 / b**2 - 1 / c**2) / a
B = (m2 + m3) / b**3 - m1 * (1 / a**2 - 1 / c**2) / b

w12, w13, w23 = m1 * m2 / a**3, m1 * m3 / c**3, m2 * m3 / b**3
# N = M^-1 L, rows (L has row sums 0):
N = [
    [(w12 + w13) / m1, -w12 / m1, -w13 / m1],
    [-w12 / m2, (w12 + w23) / m2, -w23 / m2],
    [-w13 / m3, -w23 / m3, (w13 + w23) / m3],
]
T = N[0][0] + N[1][1] + N[2][2]
D = M * (w12 * w13 + w12 * w23 + w13 * w23) / (m1 * m2 * m3)


def minor(i, j):
    return N[i][i] * N[j][j] - N[i][j] * N[j][i]


def det3():
    return (
        N[0][0] * (N[1][1] * N[2][2] - N[1][2] * N[2][1])
        - N[0][1] * (N[1][0] * N[2][2] - N[1][2] * N[2][0])
        + N[0][2] * (N[1][0] * N[2][1] - N[1][1] * N[2][0])
    )


@theorem
def trace_is_sum_of_pair_terms():
    """T = sum over pairs (m_i + m_j) / r_ij^3."""
    return show(T == (m1 + m2) / a**3 + (m1 + m3) / c**3 + (m2 + m3) / b**3)


@theorem
def second_symmetric_function_is_D():
    """e2(N) = sum of the three 2x2 principal minors = D (matrix-tree form)."""
    return show(minor(0, 1) + minor(0, 2) + minor(1, 2) == D)


@theorem
def determinant_vanishes():
    """det N = 0, so the nonzero eigenvalues are the roots of mu^2 - T mu + D (J4)."""
    return show(det3() == 0)


@theorem
def row_sums_vanish():
    """N 1 = 0: the vector 1 is the eigenvector for 0."""
    return all(show(N[i][0] + N[i][1] + N[i][2] == 0) for i in range(3))


@theorem
def euler_relations_for_x():
    """x = (0, a, a + b) shifted: L x = lam M x gives lam = A (first gap) and lam = B (second gap).

    (L x)_2/m2 - (L x)_1/m1 = lam (x2 - x1) = lam a, and likewise lam b for the second gap.
    The left sides are a A and b B (this is the difference of accelerations).
    """
    x1, x2, x3 = 0 * a, a, a + b
    Lx = [
        [N[i][0] * x1 + N[i][1] * x2 + N[i][2] * x3 for i in range(3)][k] for k in range(3)
    ]
    return show(Lx[1] - Lx[0] == a * A) and show(Lx[2] - Lx[1] == b * B)


# Sum of squares that shows the gap polynomial is above 0.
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
_sq = [
    (m3 * a**4 - m1 * b**4) ** 2,
    6 * (m3 * a**3 * b - m1 * a * b**3) ** 2,
    a * b * (2 * m3 * a**3 - exact("5/4") * m1 * a * b**2) ** 2,
    a * b * (2 * m1 * b**3 - exact("5/4") * m3 * a**2 * b) ** 2,
]
_rest = (
    a**8 * m2 * m3
    + 4 * a**7 * b * m2 * m3
    + 6 * a**6 * b**2 * m2 * m3
    + 3 * a**5 * b**3 * m2 * m3
    + (3 - exact("25/16")) * a**5 * b**3 * m3**2
    + 3 * a**4 * b**4 * m1 * m3
    + (3 - exact("25/16")) * a**3 * b**5 * m1**2
    + 3 * a**3 * b**5 * m1 * m2
    + 6 * a**2 * b**6 * m1 * m2
    + 4 * a * b**7 * m1 * m2
    + b**8 * m1 * m2
)


@theorem
def gap_is_the_polynomial():
    """D - A B = num / (a^5 b^5 (a + b)^4), identically."""
    return show((D - A * B) * a**5 * b**5 * c**4 == num)


@theorem
def num_splits():
    """num = four squares + terms with positive coefficients (only 'a^8 m3^2' and 'a^6 b^2 m3^2' etc. are absorbed)."""
    return show(num == _sq[0] + _sq[1] + _sq[2] + _sq[3] + _rest)


@theorem
def rest_is_positive():
    return show(_rest > 0)


@theorem
def gap_is_positive():
    """D > A B for every collinear configuration, central or not."""
    return show(num > 0, using=[num_splits(), rest_is_positive()]) and show(
        D - A * B > 0, using=[gap_is_the_polynomial(), num > 0]
    )


@theorem
def transverse_negative_longitudinal_positive():
    """At an Euler CC: lam = A = B > 0, lam mu3 = D > A B = lam^2, so mu3 > lam.

    Transverse Hessian (lam - mu3)|y3|^2 < 0. Longitudinal (2 mu3 + lam)|y3|^2 > 0 since mu3, lam > 0.
    A, B, D stand for the formulas' values at the CC (an Euler root is irrational).
    """
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    Av, Bv, Dv, y2 = unknown("A"), unknown("B"), unknown("D"), unknown("|y3|^2", above=0)
    with given(lam == Av, lam == Bv, lam * mu3 == Dv, Dv > Av * Bv):
        return (
            show(lam < mu3, using=[lam**2 < lam * mu3])
            and show((lam - mu3) * y2 < 0)
            and show((2 * mu3 + lam) * y2 > 0)
        )


# --- Equal masses, exactly. x = (-s, 0, s), s^2 = 1/2 (I = 2 s^2 = 1). r = sqrt 2, w = 1/s^3 = 2 r.
r = unknown("r", above=0)


@theorem
def equal_mass_eigenpairs():
    """L = [[9w/8, -w, -w/8], [-w, 2w, -w], [-w/8, -w, 9w/8]], w = 2 r, r^2 = 2.

    x = (-1, 0, 1): eigenvalue lam = 5 w/4 = 5 r / 2. y3 = (1, -2, 1): mu3 = 3 w = 6 r.
    """
    w = unknown("w", above=0)
    Lm = [[9 * w / 8, -w, -w / 8], [-w, 2 * w, -w], [-w / 8, -w, 9 * w / 8]]

    def apply(v):
        return [sum(Lm[i][j] * v[j] for j in range(3)) for i in range(3)]

    x, y = [-1, 0, 1], [1, -2, 1]
    lam, mu3 = 5 * w / 4, 3 * w
    ok = all(show(apply(x)[i] == lam * x[i]) for i in range(3))
    ok = ok and all(show(apply(y)[i] == mu3 * y[i]) for i in range(3))
    ok = ok and all(show(apply([1, 1, 1])[i] == 0) for i in range(3))
    # CC equation at body 1: acc_1 = 1/s^2 + 1/(4 s^2) = lam * s  <=>  5/(4 s^3) = lam.
    return ok


@theorem
def equal_mass_hessian_values():
    """With r > 0 and w = 2 r: lam = 5 r / 2, mu3 = 6 r; longitudinal 2 mu3 + lam = 29 r / 2 and
    transverse lam - mu3 = -7 r / 2. At r = sqrt 2 (I = 1) these are 29 sqrt2 / 2 and -7 sqrt2 / 2
    for a unit y3 in the mass metric."""
    with given(r > 0):
        lam, mu3 = 5 * (2 * r) / 4, 3 * (2 * r)
        return (
            show(lam == 5 * r / 2)
            and show(mu3 == 6 * r)
            and show(2 * mu3 + lam == 29 * r / 2)
            and show(lam - mu3 == -7 * r / 2)
            and show(lam - mu3 < 0)
            and show(2 * mu3 + lam > 0)
        )


@theorem
def equal_mass_lam_is_U_over_I():
    """s = 1/r. U / I = (5 / (2 s)) / (2 s^2) = 5 r^3 / 4, and 5 r^3/4 - 5 r/2 = (5 r / 4)(r^2 - 2),
    which is 0 at r^2 = 2, i.e. at I = 2 s^2 = 1."""
    s = 1 / r
    return show((5 / (2 * s)) / (2 * s**2) - 5 * r / 2 == 5 * r / 4 * (r**2 - 2)) and show(
        2 * s**2 * r**2 == 2
    )
