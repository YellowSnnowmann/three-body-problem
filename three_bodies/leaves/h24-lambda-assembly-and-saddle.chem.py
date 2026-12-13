"""H24: assembly of Lambda, and the saddle split of the normal linearization.

Checked here, in exact algebra (no floats):
  * Lambda = (15 - 35 nu + w^2)/32 from (4) and the three terms of
    h24-slow-row-correction-terms, with w^2 = 25 (1 - 4 nu)/16; Lambda >= 25/128 for 0 <= nu <= 1/4;
  * d(X Y1)/d phi = |A|^2 at phi = 0 and phi = pi;
  * the fast matrix [[0,2],[3,0]]: characteristic polynomial l^2 - 6, zero u1 = 0, u2 = -w Y1/8;
  * the derivative of T along the fast graph equals the Schur entry S21 = tphi - t2 b/2;
  * row scaling: det(J_p - p^2 k) = p^4 det N_p(k) for ANY 4x4 matrix (no model, no inverse);
  * det N_0(k) = -6 (k^2 - S21) and det(J_inf - l) = (l^2 - 6) l^2 for any upper right block;
  * the telescoping identity and term bound behind the Lipschitz bound for det;
  * the sign tests that, with the intermediate value theorem and degree four, place
    exactly one simple real eigenvalue near each of -sqrt6, -p^2 r, p^2 r, sqrt6.

Joins made by reading, checked by no program here (the markdown lists them as J1, J2, J4):
  * J1: T on the fast graph is Lambda X Y1 (sibling leaf h24-slow-row-correction-terms, itself conditional);
  * J2: the rows (2) of note 183 hold with remainders that are C^1 with the stated O(p) sizes;
  * J4: note 184 section 3: the section map in (lambda, t, z) has the triangular form, and |A| is a
    C^1 function of (t, z) with bounded derivatives and |A| >= 1/2 on the band.
The old join "implicit function step" is gone: it is replaced by the sign tests below.
"""

from chemlean import *


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def det4(m):
    total = 0
    for j in range(4):
        minor = [[m[i][k] for k in range(4) if k != j] for i in range(1, 4)]
        total = total + (-1) ** j * m[0][j] * det3(minor)
    return total


# ---- 1. Lambda ----------------------------------------------------------------


@theorem
def lambda_assembly():
    """5 nu/16 + 0 + w^2/32 + 15 (1 - 3 nu)/32 is (15 - 35 nu + w^2)/32; with delta^2 = 1 - 4 nu it is (265 - 660 nu)/512."""
    nu, delta = unknown("nu"), unknown("delta")
    w = 5 * delta / 4
    with given(delta**2 == 1 - 4 * nu):
        t4 = 5 * nu / 16
        t1 = 0
        t2 = w**2 / 32
        t3 = 15 * (1 - 3 * nu) / 32
        lam = (15 - 35 * nu + w**2) / 32
        return show(t4 + t1 + t2 + t3 == lam) and show(lam == (265 - 660 * nu) / 512)


@theorem
def lambda_positive():
    """For 0 <= nu <= 1/4: Lambda = (265 - 660 nu)/512 >= 25/128 > 0."""
    nu = unknown("nu")
    with given(nu >= 0, nu <= 1 / 4):
        lam = (265 - 660 * nu) / 512
        return show(lam >= 25 / 128) and show(lam > 0)


# ---- 2. Alignment and the fast block -------------------------------------------


@theorem
def alignment_derivative():
    """d/dphi of |A|^2 sin cos is |A|^2 (cos^2 - sin^2), which is |A|^2 when sin = 0."""
    A2, s, c = unknown("A2"), unknown("s"), unknown("c")
    with given(s**2 + c**2 == 1, s == 0):
        d = A2 * (c * c - s * s)
        return show(d == A2) and show(c**2 == 1)


@theorem
def fast_block():
    """[[0,2],[3,0]]: det(M - l) = l^2 - 6, det M = -6; zero of the fast rows is u1 = 0, u2 = -w Y1/8."""
    lam, w, y1 = unknown("l"), unknown("w"), unknown("y1")
    detM_l = (-lam) * (-lam) - 2 * 3
    u1, u2 = 0, -w * y1 / 8
    return (
        show(detM_l == lam**2 - 6)
        and show(0 * 0 - 2 * 3 == -6)
        and show(2 * u2 + w * y1 / 4 == 0)
        and show(3 * u1 == 0)
    )


@theorem
def graph_derivative_is_schur_entry():
    """With b = w|A|cos(phi0)/4 and dz/dphi = -w|A|cos(phi0)/8: t_phi + t2 dz/dphi = t_phi - t2 b/2 = S21."""
    tphi, t2, w, ac = (unknown(n) for n in ("tphi", "t2", "w", "ac"))
    b = w * ac / 4
    dz = -w * ac / 8
    return show(dz == -b / 2) and show(tphi + t2 * dz == tphi - t2 * b / 2)


# ---- 3. The model polynomial (kept from the first attempt) ---------------------


@theorem
def characteristic_polynomial_of_the_model():
    """det(J - l) = (l^2 - 6) l^2 - p^4 tphi (l^2 - 6) - p^4 b (l t1 + 3 t2) for the model Jacobian."""
    lam, p, b, t1, t2, tphi = (unknown(n) for n in ("l", "p", "b", "t1", "t2", "tphi"))
    p2 = p * p
    J = [
        [0 - lam, 2, b, 0],
        [3, 0 - lam, 0, 0],
        [0, 0, 0 - lam, p2],
        [p2 * t1, p2 * t2, p2 * tphi, 0 - lam],
    ]
    chi = (lam**2 - 6) * lam**2 - p2 * p2 * tphi * (lam**2 - 6) - p2 * p2 * b * (lam * t1 + 3 * t2)
    return show(det4(J) == chi)


# ---- 4. The perturbed matrix: scaling, limits, Lipschitz, signs ----------------


@theorem
def row_scaling():
    """For ANY entries e_ij: det(J_p - p^2 k I) = p^4 det N_p(k), where J_p has its last two rows times p^2
    and N_p(k) = [[E11 - p^2 k, E12], [E21, E22 - k]] in 2x2 blocks."""
    p, k = unknown("p"), unknown("k")
    e = [[unknown(f"e{i}{j}") for j in range(4)] for i in range(4)]
    p2 = p * p
    J = [
        [e[0][0] - p2 * k, e[0][1], e[0][2], e[0][3]],
        [e[1][0], e[1][1] - p2 * k, e[1][2], e[1][3]],
        [p2 * e[2][0], p2 * e[2][1], p2 * (e[2][2] - k), p2 * e[2][3]],
        [p2 * e[3][0], p2 * e[3][1], p2 * e[3][2], p2 * (e[3][3] - k)],
    ]
    N = [
        [e[0][0] - p2 * k, e[0][1], e[0][2], e[0][3]],
        [e[1][0], e[1][1] - p2 * k, e[1][2], e[1][3]],
        [e[2][0], e[2][1], e[2][2] - k, e[2][3]],
        [e[3][0], e[3][1], e[3][2], e[3][3] - k],
    ]
    return show(det4(J) == p2 * p2 * det4(N))


@theorem
def slow_limit_determinant():
    """N_0(k) = [[0,2,b,0],[3,0,0,0],[0,0,-k,1],[t1,t2,tphi,-k]] has det -6 (k^2 - S21), S21 = tphi - b t2/2."""
    k, b, t1, t2, tphi = (unknown(n) for n in ("k", "b", "t1", "t2", "tphi"))
    N0 = [[0, 2, b, 0], [3, 0, 0, 0], [0, 0, -k, 1], [t1, t2, tphi, -k]]
    return show(det4(N0) == -6 * (k**2 - (tphi - b * t2 / 2)))


@theorem
def fast_limit_determinant():
    """J_inf = [[M, B],[0, 0]] with M = [[0,2],[3,0]] and any B: det(J_inf - l) = (l^2 - 6) l^2."""
    lam = unknown("l")
    b = [[unknown(f"b{i}{j}") for j in range(2)] for i in range(2)]
    J = [
        [-lam, 2, b[0][0], b[0][1]],
        [3, -lam, b[1][0], b[1][1]],
        [0, 0, -lam, 0],
        [0, 0, 0, -lam],
    ]
    return show(det4(J) == (lam**2 - 6) * lam**2)


@theorem
def telescoping():
    """prod(a_i + e_i) - prod(a_i) is a sum of four terms, each with one factor e_i and three factors a_j or a_j + e_j."""
    a = [unknown(f"a{i}") for i in range(4)]
    e = [unknown(f"e{i}") for i in range(4)]
    lhs = (a[0] + e[0]) * (a[1] + e[1]) * (a[2] + e[2]) * (a[3] + e[3]) - a[0] * a[1] * a[2] * a[3]
    rhs = (
        e[0] * (a[1] + e[1]) * (a[2] + e[2]) * (a[3] + e[3])
        + a[0] * e[1] * (a[2] + e[2]) * (a[3] + e[3])
        + a[0] * a[1] * e[2] * (a[3] + e[3])
        + a[0] * a[1] * a[2] * e[3]
    )
    return show(lhs == rhs)


@theorem
def telescoping_term_bound():
    """If |x| <= eps and |y|,|z|,|u| <= m + eps (m, eps >= 0), then |x y z u| <= eps (m + eps)^3 (in squares)."""
    x, y, z, u, m, eps = (unknown(n) for n in ("x", "y", "z", "u", "m", "eps"))
    with given(
        x * x <= eps * eps,
        y * y <= (m + eps) ** 2,
        z * z <= (m + eps) ** 2,
        u * u <= (m + eps) ** 2,
        m >= 0,
        eps >= 0,
    ):
        return show((x * y * z * u) ** 2 <= (eps * (m + eps) ** 3) ** 2)


@theorem
def slow_sign_tests():
    """g_0(k) = -6 (k^2 - r^2). If |g_p - g_0| <= eps < 6 r d with 0 < d < r, then g_p(+-(r + d)) < 0 and
    g_p(+-(r - d)) > 0 (g_0 is even, so one computation serves both signs of k)."""
    r, d, eps, err = (unknown(n) for n in ("r", "d", "eps", "err"))
    with given(r > 0, d > 0, d < r, eps < 6 * r * d, err >= -eps, err <= eps):
        g0_out = -6 * ((r + d) ** 2 - r**2)
        g0_in = -6 * ((r - d) ** 2 - r**2)
        return show(g0_out + err < 0) and show(g0_in + err > 0)


@theorem
def fast_sign_tests():
    """f(l) = (l^2 - 6) l^2. If |chi_p - f| <= eps < 3 s with 0 < s <= 3, then chi_p > 0 where l^2 = 6 + s
    and chi_p < 0 where l^2 = 6 - s."""
    s, eps, err = unknown("s"), unknown("eps"), unknown("err")
    with given(s > 0, s <= 3, eps < 3 * s, err >= -eps, err <= eps):
        above = (6 + s - 6) * (6 + s)
        below = (6 - s - 6) * (6 - s)
        return show(above + err > 0) and show(below + err < 0)


@theorem
def slow_roots():
    """If S21 = Lambda |A|^2 = r^2 with r > 0, then k^2 - S21 = (k - r)(k + r)."""
    k, r = unknown("k"), unknown("r")
    with given(r > 0):
        return show(k**2 - r**2 == (k - r) * (k + r)) and show(2 * r > 0)


@theorem
def map_multipliers():
    """Eigenvalue l of J_p gives the multiplier 1 + Delta l of I + Delta J_p; for 0 < Delta |l| < 2 it is
    above 1 when l > 0 and in (-1, 1) when l < 0."""
    D, l = unknown("D"), unknown("l")
    with given(D > 0, l > 0):
        up = show(1 + D * l > 1)
    with given(D > 0, l < 0, D * l > -2):
        down = show(1 + D * l < 1) and show(1 + D * l > -1)
    return up and down


@theorem
def saddle_algebra():
    """All the checked algebra, plus the three joins that no program here checks."""
    return (
        lambda_assembly()
        and lambda_positive()
        and alignment_derivative()
        and fast_block()
        and graph_derivative_is_schur_entry()
        and characteristic_polynomial_of_the_model()
        and row_scaling()
        and slow_limit_determinant()
        and fast_limit_determinant()
        and telescoping()
        and telescoping_term_bound()
        and slow_sign_tests()
        and fast_sign_tests()
        and slow_roots()
        and map_multipliers()
        and sorry(
            "J1: on the fast graph T = Lambda X Y1 for all |A|, phi near the alignments, i.e. (4) plus the three"
            " terms of h24-slow-row-correction-terms (that leaf is itself conditional on its completeness sorry)"
        )
        and sorry(
            "J2: rows (2) of note 183 hold with C^1 remainders on a fixed neighbourhood of (1): value and first"
            " derivatives O(p) in rows u1,u2, O(p^3) in row phi, p^4 O(p) in row C (note 183 section 1, by reading)"
        )
        and sorry(
            "J4: note 184 section 3: the section map in (lambda, t, z) is (lambda + omega, t, Z) with the remainder"
            " dropped, and |A| is a C^1 function of (t, z) with bounded derivatives, |A| >= 1/2 on the band"
        )
    )
