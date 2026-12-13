"""Leaf B, node M2: the note-107 handover gate re-derived from Newton's equations.

The companion file `b4-m2-transfers-gate-from-first-principles.md` gives the full hand
proof.  This program checks, for every value of its unknowns, the polynomial and order facts
that the derivation uses.  Nothing here cites note 107, note 92 or any other leaf: every
identity is re-derived in the companion file and verified here.

What is checked for every value (with the stated signs):

  A.  The two integrals of motion used:
      * `inertia_identity_one_dimensional` - M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2.
      * `two_t_i_minus_l_squared_is_a_sum_of_squares` - the Lagrange identity, so 2 T I - L^2 is a
        sum of squares in the centre frame (2 T I >= L^2 in the plane; the space case is the same
        identity in any orthonormal frame).
      * `four_t_w_leq_u_squared` - 4 T (U - T) <= U^2, since U^2 - 4 T (U - T) = (U - 2T)^2.

  B.  The band estimates:
      * `band_inertia_identity` and `band_inertia_nonneg` - M I <= p^2 (A y^2 + B h^2) in the band.
      * `band_potential` - U <= (A/y + B)/p in the band.

  C.  The gate itself:
      * `derivative_identity` - y^3 F_h'(y) = 2 A B (A + B y) (y^3 - h^2).
      * `F1_endpoints` - F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B).
      * `F_below_one` - F_1(t) > F_1(1) for 0 < t < 1.
      (The monotonicity that turns the two endpoint checks into y < t in the band is the hand
      step of section C of the companion file: F_h falls on (0, h^(2/3)) and rises after, so its
      maximum on [t, 1+h] is an endpoint.)

  D.  The fractional-spin Cauchy step and the pair-energy bound:
      * `amgm_identity` - (XW + ZV)^2 - 4 X V Z W = (XW - ZV)^2, the AM-GM behind the step.
      * `spin_frame_identity` - A y^2 + M n (y - y^2) = n (M y - m_i y^2).
      * `spin_frame_max` - n (M y - m_i y^2) is largest at y = M / (2 m_i).
      * `quadratic_max` - completing the square in 1/p.
      * `eta_algebra` - (A+B)^2 C / (2 M L^2) - W = -W (1 - (A+B)^2 C / K).

  E.  The gap bound and positivity of its denominator:
      * `gap_completion` - the quadratic in y, completing the square.
      * `denominator_positive` - (A/t + B)^2 (A t^2 + B h^2) >= B^2 D, so the gate (1) at t gives
        1 - B^2 D / K > 0.

  F.  The note-92 concavity step:
      * `kepler_radial_identity` - |q|^2 |q'|^2 - (q . q')^2 = |q x q'|^2, the radial identity.

Names: G = 1, masses m_i, m_j, m_k > 0; p = min(r_ij, r_ik); l = r_jk; y = l/p;
m = m_j + m_k; M = m_i + m; A = m_j m_k; B = m_i m; n = A/m; f = B/M;
K = 2 W M L^2; F_h(y) = (A/y + B)^2 (A y^2 + B h^2); D = A t^2 + B h^2.
No float is used, and no step rests on a run.
"""

from chemlean import *

mi, mj, mk = (unknown(n) for n in ("mi", "mj", "mk"))
A, B, t, h, K = (unknown(n) for n in ("A", "B", "t", "h", "K"))
M = unknown("M")
p, y = unknown("p"), unknown("y")
rij, rik = unknown("rij"), unknown("rik")
xi, xj, xk = (unknown(n) for n in ("xi", "xj", "xk"))
yi, yj, yk = (unknown(n) for n in ("yi", "yj", "yk"))
ui, vi = unknown("ui"), unknown("vi")
uj, vj = unknown("uj"), unknown("vj")
uk, vk = unknown("uk"), unknown("vk")


# --- A. The two integrals of motion -------------------------------------------------------------


@theorem
def inertia_identity_one_dimensional():
    """Centre-frame inertia: M I = m_i m_j (x_i-x_j)^2 + m_i m_k (x_i-x_k)^2 + m_j m_k (x_j-x_k)^2.
    This is M I = sum over pairs m_a m_b r_ab^2, checked in one coordinate (it holds coordinate by
    coordinate, hence in space)."""
    with given(mi > 0, mj > 0, mk > 0):
        g = (mi * xi + mj * xj + mk * xk) / (mi + mj + mk)
        inertia = mi * (xi - g) ** 2 + mj * (xj - g) ** 2 + mk * (xk - g) ** 2
        pairs = mi * mj * (xi - xj) ** 2 + mi * mk * (xi - xk) ** 2 + mj * mk * (xj - xk) ** 2
        return show((mi + mj + mk) * inertia == pairs)


@theorem
def two_t_i_minus_l_squared_is_a_sum_of_squares():
    """The Lagrange identity in the plane, three bodies, centre frame:
    2 T I - L^2 = (sum m_a (x_a.u_a + y_a.v_a))^2 + sum_{a<b} m_a m_b |z_a w_b - z_b w_a|^2,
    a sum of squares, so 2 T I >= L^2.  Here T = (1/2) sum m_a |v_a|^2, I = sum m_a |r_a|^2 and
    L = sum m_a (x_a v_a - y_a u_a)."""
    with given(mi > 0, mj > 0, mk > 0):
        kin = (mi * (ui**2 + vi**2) + mj * (uj**2 + vj**2) + mk * (uk**2 + vk**2)) / 2
        inertia = mi * (xi**2 + yi**2) + mj * (xj**2 + yj**2) + mk * (xk**2 + yk**2)
        ang = mi * (xi * vi - yi * ui) + mj * (xj * vj - yj * uj) + mk * (xk * vk - yk * uk)
        radial = mi * (xi * ui + yi * vi) + mj * (xj * uj + yj * vj) + mk * (xk * uk + yk * vk)

        def sq(a, b):
            (za, ya, wa, va), (zb, yb, wb, vb) = a, b
            re = za * wb - ya * vb - zb * wa + yb * va
            im = za * vb + ya * wb - zb * va - yb * wa
            return re**2 + im**2

        cross = (
            mi * mj * sq((xi, yi, ui, vi), (xj, yj, uj, vj))
            + mi * mk * sq((xi, yi, ui, vi), (xk, yk, uk, vk))
            + mj * mk * sq((xj, yj, uj, vj), (xk, yk, uk, vk))
        )
        return show(2 * kin * inertia - ang**2 == radial**2 + cross)


@theorem
def four_t_w_leq_u_squared():
    """With W = U - T: U^2 - 4 T (U - T) = (U - 2T)^2 >= 0, so 4 T W <= U^2."""
    u, tt = unknown("U"), unknown("T")
    return show(u**2 - 4 * tt * (u - tt) == (u - 2 * tt) ** 2)


# --- B. The band estimates ---------------------------------------------------------------------


@theorem
def band_inertia_identity():
    """M I = p^2 (A y^2 + B h^2) minus the telescoping sum
    m_i m_j (h p - r_ij)(h p + r_ij) + m_i m_k (h p - r_ik)(h p + r_ik)
    + m_j m_k (y p - r_jk)(y p + r_jk), with r_jk = y p.  Checked as an identity; the sign is then
    from the band hypotheses below."""
    with given(mi > 0, mj > 0, mk > 0):
        a = mj * mk
        b = mi * (mj + mk)
        m = mi + mj + mk
        rjk = y * p
        inertia = (mi * mj * rij**2 + mi * mk * rik**2 + mj * mk * rjk**2) / m
        telescoped = (
            mi * mj * (h * p - rij) * (h * p + rij)
            + mi * mk * (h * p - rik) * (h * p + rik)
            + mj * mk * (y * p - rjk) * (y * p + rjk)
        )
        return show(m * inertia - p**2 * (a * y**2 + b * h**2) == -telescoped)


@theorem
def band_inertia_nonneg():
    """In the band p <= r_ij, r_ik <= h p and r_jk = y p, with h, p, y > 0 and r_ij, r_ik >= 0:
    M I <= p^2 (A y^2 + B h^2)."""
    with given(
        mi > 0, mj > 0, mk > 0, p > 0, h > 0, y > 0, rij >= 0, rik >= 0, rij <= h * p, rik <= h * p
    ):
        lower = mi * mj * (h * p - rij) * (h * p + rij) + mi * mk * (h * p - rik) * (h * p + rik)
        return show(lower >= 0)


@theorem
def band_potential():
    """In the band r_ij, r_ik >= p and r_jk = y p: U <= (A/y + B)/p, where
    U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk."""
    with given(mi > 0, mj > 0, mk > 0, p > 0, y > 0, rij >= p, rik >= p):
        a = mj * mk
        b = mi * (mj + mk)
        potential = mi * mj / rij + mi * mk / rik + mj * mk / (y * p)
        return show(potential <= (a / y + b) / p)


# --- C. The gate -------------------------------------------------------------------------------


@theorem
def derivative_identity():
    """y^3 F_h'(y) = 2 A B (A + B y) (y^3 - h^2), so the sign of F_h' is the sign of y^3 - h^2."""
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def F1_endpoints():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B), the two endpoint values at h = 1."""
    with given(A > 0, B > 0):
        one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
        two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
        return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def F_below_one():
    """F_1(t) > F_1(1) for 0 < t < 1: cleared, (A+Bt)^2 (At^2+B) > (A+B)^3 t^2.  So on (0,1]
    the endpoint t = 1 is the larger one."""
    with given(A > 0, B > 0, t > 0, t < 1):
        return show((A + B * t) ** 2 * (A * t**2 + B) - (A + B) ** 3 * t**2 > 0)


# --- D. The fractional-spin Cauchy step and the pair-energy bound -------------------------------


@theorem
def amgm_identity():
    """(X W + Z V)^2 - 4 X V Z W = (X W - Z V)^2 >= 0 for X, V, Z, W >= 0, i.e. the AM-GM step
    X W + Z V >= 2 sqrt(X U Z W) (here V plays U)."""
    X, V, Z, W = (unknown(n) for n in ("X", "V", "Z", "W"))
    with given(X >= 0, V >= 0, Z >= 0, W >= 0):
        return show((X * W + Z * V) ** 2 - 4 * X * V * Z * W == (X * W - Z * V) ** 2)


@theorem
def spin_frame_identity():
    """A y^2 + M n (y - y^2) = n (M y - m_i y^2), with A = m_j m_k, n = A/m, m = M - m_i."""
    with given(mi > 0, mj > 0, mk > 0):
        a = mj * mk
        big_m = mi + mj + mk
        n = a / (mj + mk)
        return show(a * y**2 + big_m * n * (y - y**2) == n * (big_m * y - mi * y**2))


@theorem
def spin_fraction_potential():
    """The fraction y applied to the pair potential: y (A/l) = A/p when l = y p."""
    ell = unknown("ell")
    with given(A > 0, p > 0, y > 0, ell == y * p):
        return show(y * (A / ell) == A / p)


@theorem
def spin_frame_max():
    """The downward parabola n (M y - m_i y^2) does not decrease on [0, M/(2 m_i)]: for z >= y
    with z + y <= M / m_i, M z - m_i z^2 >= M y - m_i y^2."""
    z = unknown("z")
    with given(mi > 0, M > 0, z >= y, y >= 0, mi * (z + y) <= M):
        return show(M * z - mi * z**2 >= M * y - mi * y**2)


@theorem
def quadratic_max():
    """Completing the square in 1/p: M L^2/(2 C) x^2 - (A+B) x + (A+B)^2 C/(2 M L^2)
    = M L^2/(2 C) (x - (A+B) C/(M L^2))^2 >= 0."""
    x, Lx, C = unknown("x"), unknown("L"), unknown("C")
    with given(M > 0, Lx > 0, C > 0):
        lhs = M * Lx**2 / (2 * C) * x**2 - (A + B) * x + (A + B) ** 2 * C / (2 * M * Lx**2)
        rhs = M * Lx**2 / (2 * C) * (x - (A + B) * C / (M * Lx**2)) ** 2
        return show(lhs == rhs)


@theorem
def eta_algebra():
    """(A+B)^2 C / (2 M L^2) - W = -W (1 - (A+B)^2 C / K), with K = 2 W M L^2."""
    Lx, C, W = unknown("L"), unknown("C"), unknown("W")
    with given(W > 0, M > 0, Lx > 0):
        kk = 2 * W * M * Lx**2
        return show((A + B) ** 2 * C / (2 * M * Lx**2) - W == -W * (1 - (A + B) ** 2 * C / kk))


# --- E. The gap bound and positivity of its denominator ----------------------------------------


@theorem
def gap_completion():
    """With c = M L^2/(2 D): 4 c (W l^2 - A l - B l y + c y^2)
    = (2 c y - B l)^2 + (4 c W - B^2) l^2 - 4 c A l, the square completing y."""
    c, W, ell = unknown("c"), unknown("W"), unknown("ell")
    with given(c > 0):
        lhs = 4 * c * (W * ell**2 - A * ell - B * ell * y + c * y**2)
        rhs = (2 * c * y - B * ell) ** 2 + (4 * c * W - B**2) * ell**2 - 4 * c * A * ell
        return show(lhs == rhs)


@theorem
def denominator_positive():
    """(A/t + B)^2 (A t^2 + B h^2) >= B^2 (A t^2 + B h^2) = B^2 D for A, B, t > 0, so the gate
    (1) at t gives K > B^2 D, i.e. 1 - B^2 D / K > 0."""
    with given(A > 0, B > 0, t > 0, h > 0):
        return show((A / t + B) ** 2 * (A * t**2 + B * h**2) - B**2 * (A * t**2 + B * h**2) >= 0)


# --- F. The note-92 concavity step -------------------------------------------------------------


@theorem
def kepler_radial_identity():
    """|q|^2 |q'|^2 - (q . q')^2 = |q x q'|^2 for planar q, q': the identity that makes the radial
    function f(r) = 2 e r^2 + 2 mu r - |c|^2 nonnegative, with e the pair energy and c = q x q'."""
    qx, qy, ux, uy = (unknown(n) for n in ("qx", "qy", "ux", "uy"))
    return show(
        (qx**2 + qy**2) * (ux**2 + uy**2) - (qx * ux + qy * uy) ** 2 == (qx * uy - qy * ux) ** 2
    )


@main
def report():
    print("all identities of the note-107 gate re-derived and checked exactly")
