"""Exact algebra behind c3-p2-s1-l2-coefficients-are-small-height-algebraic.md.

Checked here, as identities or by exact arithmetic:
  - the Jacobi mass facts and the quadrupole constant c = K mu / (2 m);
  - the Kepler phase moments and |A|^2 = kappa^2 + 2 eps h^2 with its r0 part;
  - a_4 = 2 c Qbar against `planar_phase` (3/64), and a worked start with irrational a_4 in Q(sqrt 2);
  - the Delaunay bracket algebra of the previous attempt (kept: it shows why that route stalls);
  - NEW: the regularised homological operator L0 (Levi-Civita on R^4, KS on R^8) is killed by a
    square-free polynomial with coefficients in Q[nu]; so the projection to its kernel and its
    inverse on its image keep polynomials in (w, p) over Q[nu, 1/nu]. No root of nu, no 1/r, so no
    equation of the centre at any order;
  - NEW: the first tidal generator computed exactly; the s-mean of r is a;
  - NEW: the LC and KS lifts, and the descent of even (LC) or fibre-invariant (KS) polynomials to
    polynomials in q, u, r over Q;
  - NEW: at a rational-r0 start the regularised mean of the tidal term equals the closed form Qbar.
Not checked here: all analysis. Joins by reading are listed at the top of the markdown file.
The named sorries at the end stand for the steps that are not shown.
No float is used in this file.
"""

from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr

from chemlean import *

# ------------------------------------------------------------------ exact arithmetic in Q(sqrt d)


class Q2:
    """x + y sqrt(d) with exact fractions, d a fixed positive non-square integer."""

    d = 2

    def __init__(self, x, y=0):
        self.x = Frac(x)
        self.y = Frac(y)

    def __add__(self, o):
        o = lift(o)
        return Q2(self.x + o.x, self.y + o.y)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.x, -self.y)

    def __sub__(self, o):
        return self + (-lift(o))

    def __rsub__(self, o):
        return lift(o) - self

    def __mul__(self, o):
        o = lift(o)
        return Q2(self.x * o.x + Q2.d * self.y * o.y, self.x * o.y + self.y * o.x)

    __rmul__ = __mul__

    def inv(self):
        n = self.x**2 - Q2.d * self.y**2
        return Q2(self.x / n, -self.y / n)

    def __truediv__(self, o):
        return self * lift(o).inv()

    def __rtruediv__(self, o):
        return lift(o) * self.inv()

    def same(self, o):
        o = lift(o)
        return self.x == o.x and self.y == o.y

    def __repr__(self):
        return f"({self.x} + {self.y} sqrt({Q2.d}))"


def lift(o):
    return o if isinstance(o, Q2) else Q2(o)


def gcd_int(p, q):
    while q:
        p, q = q, p % q
    return p


# ------------------------------------------------------------------ Jacobi mass facts


@theorem
def the_first_moment_of_the_pair_vanishes_and_the_second_is_the_reduced_mass():
    """beta_1 = m2/m, beta_2 = -m1/m. m1 beta_1 + m2 beta_2 = 0 and
    m1 beta_1^2 + m2 beta_2^2 = m1 m2 / m = mu."""
    m1, m2 = unknown("m1"), unknown("m2")
    with given(m1 > 0, m2 > 0):
        m = m1 + m2
        b1, b2 = m2 / m, -m1 / m
        return show(m1 * b1 + m2 * b2 == 0) and show(m1 * b1**2 + m2 * b2**2 == m1 * m2 / m)


@theorem
def the_quadrupole_constant_c_is_k_mu_over_two_m():
    """(1 + m3/m) m = K, and the second-order tidal term has c = (1 + m3/m) mu / 2 = K mu / (2 m)."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        kk = m1 + m2 + m3
        mu = m1 * m2 / m
        return show((1 + m3 / m) * m == kk) and show((1 + m3 / m) * mu / 2 == kk * mu / (2 * m))


@theorem
def example_of_note_16_has_c_nine_sixteenths_and_the_correction_three_sixty_fourths():
    """Masses 1, 3 (inner), 2 (outer): K = 6, mu = 3/4, m = 4, c = 9/16. Circular inner orbit of
    radius 1 and outer direction in the orbital plane: Qbar = <3 (q.e)^2 - q^2> = 3/2 - 1 = 1/2.
    So a_4 = 2 c Qbar = 9/16, and eps = F/(2K) = 9/16 / 12 = 3/64, the constant of `planar_phase`."""
    kk, mu, m = Frac(6), Frac(3, 4), Frac(4)
    c = kk * mu / (2 * m)
    qbar = 3 * Frac(1, 2) - 1
    a4 = 2 * c * qbar
    return (
        show(c == Frac(9, 16))
        and show(qbar == Frac(1, 2))
        and show(a4 == Frac(9, 16))
        and show(a4 / (2 * kk) == Frac(3, 64))
    )


# ------------------------------------------------------------------ Kepler phase moments


@theorem
def the_phase_moments_of_the_kepler_orbit_are_polynomial_in_e_squared():
    """Average over the mean anomaly: dM = (1 - e cos E) dE, <cos^2> = 1/2, <cos> = <cos^3> = 0.
    x = a (cos E - e), y = a sqrt(1-e^2) sin E.
    <(cos E - e)^2 (1 - e cos E)> = 1/2 + 2 e^2, <sin^2 E (1 - e cos E)> = 1/2."""
    e = unknown("e")
    c1, c2, c3 = Frac(0), Frac(1, 2), Frac(0)
    # (cos^2 - 2 e cos + e^2)(1 - e cos) expanded, with cos^k replaced by its mean
    x2 = c2 - 2 * e * c1 + e**2 - e * c3 + 2 * e**2 * c2 - e**3 * c1
    y2 = Frac(1, 2)
    return show(x2 == (1 + 4 * e**2) / 2) and show(y2 == Frac(1, 2))


@theorem
def the_mean_square_tensor_splits_one_plus_four_e_squared():
    """<q q> = (a^2/2) [ (1-e^2) I - h h / (kappa a) + 5 A A / kappa^2 ].
    Pieces: (1-e^2) = h^2/(kappa a), so (1-e^2) h-hat h-hat = h h / (kappa a), and
    5 e^2 P P = 5 A A / kappa^2 with A = kappa e P. Scalar check of the split of 1 + 4 e^2."""
    e2 = unknown("e2")
    return show(1 + 4 * e2 == (1 - e2) + 5 * e2)


@theorem
def laplace_vector_length_squared_is_kappa_squared_plus_two_eps_h_squared():
    """A = u x h - kappa q / r.  |u x h|^2 = u^2 h^2 (u.h = 0), q.(u x h) = h^2.
    |A|^2 = u^2 h^2 - 2 kappa h^2 / r + kappa^2 and eps = u^2/2 - kappa/r."""
    u2, h2, kap, r = (unknown(n) for n in ("u2", "h2", "kappa", "r"))
    with given(r > 0):
        lhs = u2 * h2 - 2 * kap * h2 / r + kap**2
        eps = u2 / 2 - kap / r
        return show(lhs == kap**2 + 2 * eps * h2)


@theorem
def inverse_distance_is_r0_over_q0_so_the_laplace_length_has_an_r0_part():
    """r0 = sqrt(q0), 1/r0 = r0 / q0. Then |A|^2 = alpha - (2 kappa h^2 / q0) r0, alpha rational.
    The coefficient 2 kappa h^2 / q0 is positive for kappa > 0, h != 0. So for irrational r0 the
    number |A|^2 is irrational: |A| rational forces r0 rational, and so does |A| = 0."""
    q0, r0, kap, h2 = (unknown(n) for n in ("q0", "r0", "kappa", "h2"))
    with given(q0 > 0, r0 > 0, r0 * r0 == q0, kap > 0, h2 > 0):
        return show(1 / r0 == r0 / q0) and show(2 * kap * h2 / q0 > 0)


# ------------------------------------------------------------------ a worked start with irrational r0


def a4_of_start(q, u, masses, ehat):
    """a_4 = 2 c Qbar in Q(sqrt 2). The inner pair has masses[0], masses[1]; |q|^2 must equal 2."""
    m1, m2, m3 = masses
    kap, kk, m = m1 + m2, m1 + m2 + m3, m1 + m2
    mu = m1 * m2 / m
    q0 = sum(x * x for x in q)
    assert q0 == Q2.d
    r0 = Q2(0, 1)
    u2 = sum(x * x for x in u)
    h = [q[1] * u[2] - q[2] * u[1], q[2] * u[0] - q[0] * u[2], q[0] * u[1] - q[1] * u[0]]
    uxh = [u[1] * h[2] - u[2] * h[1], u[2] * h[0] - u[0] * h[2], u[0] * h[1] - u[1] * h[0]]
    h2 = sum(x * x for x in h)
    eps = u2 / 2 - kap / r0
    a = kap / (-2 * eps)
    big_a = [lift(uxh[i]) - kap * q[i] / r0 for i in range(3)]
    a2 = sum((big_a[i] * big_a[i] for i in range(3)), Q2(0))
    assert a2.same(kap**2 + 2 * eps * h2)
    e2 = a2 / kap**2
    qq = [
        [
            (a * a / 2)
            * ((1 - e2) * (1 if i == j else 0) - h[i] * h[j] / (kap * a) + 5 * big_a[i] * big_a[j] / kap**2)
            for j in range(3)
        ]
        for i in range(3)
    ]
    tr = qq[0][0] + qq[1][1] + qq[2][2]
    qbar = 3 * sum((ehat[i] * ehat[j] * qq[i][j] for i in range(3) for j in range(3)), Q2(0)) - tr
    return 2 * (kk * mu / (2 * m)) * qbar, eps, a, a2


WORKED_Q = [Frac(1), Frac(1), Frac(0)]
WORKED_U = [Frac(0), Frac(1), Frac(0)]
WORKED_E = [Frac(3, 5), Frac(4, 5), Frac(0)]
A4, EPS, SEMI, A2 = a4_of_start(WORKED_Q, WORKED_U, (Frac(1), Frac(3), Frac(2)), WORKED_E)


def integer_minimal_polynomial(alpha):
    """Primitive-denominator integer polynomial A t^2 + B t + C with root alpha = x + y sqrt 2."""
    x, y = alpha.x, alpha.y
    b, c = -2 * x, x * x - 2 * y * y
    den = 1
    for t in (Frac(1), b, c):
        den = den * t.denominator // gcd_int(den, t.denominator)
    return int(den), int(b * den), int(c * den)


MINPOLY = integer_minimal_polynomial(A4)


@theorem
def worked_start_has_irrational_a4_in_q_of_sqrt_two():
    """q = (1,1,0), u = (0,1,0), masses 1, 3, 2, outer direction (3/5, 4/5, 0). Exact values:
    eps = 1/2 - 2 sqrt 2, a = 4/31 + 16/31 sqrt 2, |A|^2 = 17 - 4 sqrt 2,
    a_4 = 210573/76880 + 4113/19220 sqrt 2. The sqrt 2 part is not 0, so a_4 is not rational."""
    ok1 = EPS.same(Q2(Frac(1, 2), -2))
    ok2 = SEMI.same(Q2(Frac(4, 31), Frac(16, 31)))
    ok3 = A2.same(Q2(17, -4))
    ok4 = A4.same(Q2(Frac(210573, 76880), Frac(4113, 19220)))
    return show(ok1 and ok2 and ok3 and ok4 and A4.y != 0)


@theorem
def worked_a4_is_a_root_of_its_integer_polynomial():
    """alpha = x + y sqrt 2 is a root of t^2 - 2 x t + (x^2 - 2 y^2). Cleared of denominators this is
    A t^2 + B t + C. The Mahler measure is at most |A| + |B| + |C|, so
    h(alpha) <= (1/2) log(|A| + |B| + |C|). The program prints the integers."""
    big_a, big_b, big_c = MINPOLY
    root_ok = (A4 * A4 * big_a + A4 * big_b + big_c).same(0)
    return show(root_ok) and show(big_a > 0)


# ------------------------------------------------------------------ the second Lie bracket


@theorem
def the_one_over_r_squared_terms_of_the_bracket_of_two_trig_polynomials_cancel():
    """Delaunay variables, E the eccentric anomaly, r = 1 - e cos E, d_l = r^-1 d_E, and at fixed l
    d_L F = F_L + e_L (F_e + (sin E / r) F_E). For A, B polynomial in cos E, sin E the terms of
    {A, B} = d_l A d_L B - d_L A d_l B + (g, G terms) that carry 1 / r^2 are
    (A_E / r) (e_L sinE B_E / r) - (e_L sinE A_E / r) (B_E / r) = 0.
    The g, G terms carry at most 1 / r. So {A, B} = P0 + P1 / r with P0, P1 trig polynomials."""
    ae, be, s, el, r = (unknown(n) for n in ("A_E", "B_E", "sinE", "e_L", "r"))
    with given(r != 0):
        return show((ae / r) * (el * s * be / r) - (el * s * ae / r) * (be / r) == 0)


@theorem
def a_bracket_with_a_term_of_type_p0_plus_p1_over_r_has_a_one_over_r_cubed_part():
    """B = P0 + P1 / r. d_E (1/r) = - e sinE / r^2. So B_E has a 1 / r^2 part - e sinE P1 / r^2,
    and the third bracket {chi_1, B} has the 1/r^3 part (-W + e_G sinE chi_1,g)(- e sinE P1) / r^3
    with P1 = f_E (-W + e_G sinE chi_1,g). Written N for the first factor, this is
    - e sinE f_E N^2 / r^3: the cancellation of the type above is not forced here."""
    n, fe, e, s = (unknown(x) for x in ("N", "f_E", "e", "sinE"))
    p1 = fe * n
    coefficient = n * (-(p1 * e * s))
    return show(coefficient == -(e * s * fe * n**2))


# ------------------------------------------------------------------ polynomials over Q[nu, 1/nu]
#
# Section 4 of the markdown. A polynomial in the regularised variables w_1..w_n, p_1..p_n, with
# coefficients Laurent polynomials in nu, is a dict from exponent tuples (n + n + 1 entries, the
# last one the power of nu, which may be negative) to exact fractions.


def padd(f, g, c=1):
    out = dict(f)
    for k, v in g.items():
        out[k] = out.get(k, Frac(0)) + c * v
        if out[k] == 0:
            del out[k]
    return out


def pscale(f, c, nu_shift=0):
    if c == 0:
        return {}
    out = {}
    for k, v in f.items():
        kk = k[:-1] + (k[-1] + nu_shift,)
        out[kk] = v * c
    return out


def pmul(f, g):
    out = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, Frac(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def pvar(n, i):
    """The i-th variable among w_1..w_n (i < n) and p_1..p_n (n <= i < 2n)."""
    k = [0] * (2 * n + 1)
    k[i] = 1
    return {tuple(k): Frac(1)}


def pconst(n, c, nu_power=0):
    k = [0] * (2 * n + 1)
    k[-1] = nu_power
    return {tuple(k): Frac(c)} if c != 0 else {}


def l0(f, n):
    """{f, Gamma_0} for Gamma_0 = |p|^2 / 8 + nu |w|^2: the derivation w_i -> p_i / 4, p_i -> -2 nu w_i."""
    out = {}
    for k, v in f.items():
        for i in range(n):
            if k[i]:  # d/dw_i times p_i / 4
                kk = list(k)
                kk[i] -= 1
                kk[n + i] += 1
                kk = tuple(kk)
                out[kk] = out.get(kk, Frac(0)) + v * k[i] / 4
            if k[n + i]:  # - d/dp_i times 2 nu w_i
                kk = list(k)
                kk[n + i] -= 1
                kk[i] += 1
                kk[-1] += 1
                kk = tuple(kk)
                out[kk] = out.get(kk, Frac(0)) - 2 * v * k[n + i]
    return {k: v for k, v in out.items() if v != 0}


def monomials(n, d):
    """All monomials of degree d in 2n variables, with nu power 0."""
    out = []

    def rec(i, left, acc):
        if i == 2 * n - 1:
            out.append(tuple(acc + [left, 0]))
            return
        for e in range(left + 1):
            rec(i + 1, left - e, acc + [e])

    rec(0, d, [])
    return out


def eigen_ks(d):
    """|2j - d| for j = 0..d, without repeats: the eigenvalues of L0 on degree d are i k omega."""
    return sorted({abs(2 * j - d) for j in range(d + 1)})


def apply_minimal(f, n, d):
    """M_d(L0) f, with M_d(T) = T^[0 in ks] * prod_{k in ks, k > 0} (T^2 + k^2 nu / 2)."""
    ks = eigen_ks(d)
    if 0 in ks:
        f = l0(f, n)
    for k in ks:
        if k > 0:
            f = padd(l0(l0(f, n), n), pscale(f, Frac(k * k, 2), 1))
    return f


def n_poly(d):
    """N_d(T) = prod_{k in ks, k > 0} (T^2 + k^2 nu / 2) as a list of (power of T, coefficient
    c nu^j) with c a fraction: returns {t_power: (c, nu_power)} (each coefficient is a monomial in nu,
    since every factor is homogeneous of weight 2 in T and 1 in nu)."""
    coeffs = {0: (Frac(1), 0)}
    for k in eigen_ks(d):
        if k == 0:
            continue
        new = {}
        for t, (c, j) in coeffs.items():
            for t2, c2, j2 in ((t + 2, c, j), (t, c * Frac(k * k, 2), j + 1)):
                old = new.get(t2, (Frac(0), j2))
                new[t2] = (old[0] + c2, j2)
        coeffs = new
    return coeffs


def poly_in_l0(f, n, coeffs):
    """sum_t c_t nu^j_t L0^t f."""
    out = {}
    power = f
    top = max(coeffs) if coeffs else 0
    for t in range(top + 1):
        if t in coeffs:
            c, j = coeffs[t]
            out = padd(out, pscale(power, c, j))
        power = l0(power, n)
    return out


def projection_and_inverse(g, n, d):
    """Pi_0 g = N(L0) g / N(0) and chi = G(L0) g, G(T) = (N(0) - N(T)) / (N(0) T).
    Then L0 chi = g - Pi_0 g. Both have coefficients in Q[nu, 1/nu]."""
    coeffs = n_poly(d)
    c0, j0 = coeffs[0]
    pi0 = pscale(poly_in_l0(g, n, coeffs), 1 / c0, -j0)
    gco = {t - 1: (-c / c0, j - j0) for t, (c, j) in coeffs.items() if t >= 1}
    chi = poly_in_l0(g, n, gco)
    if 0 not in eigen_ks(d):
        pi0 = {}
    return pi0, chi


# ------------------------------------------------------------------ L0 has a minimal polynomial over Q[nu]


@theorem
def the_homological_operator_of_the_planar_regularised_kepler_problem_has_a_minimal_polynomial_over_q_of_nu():
    """Planar Levi-Civita: Gamma_0 = |p|^2/8 + nu |w|^2 on R^4, L0 f = {f, Gamma_0}.
    On every homogeneous polynomial f of degree d = 1..8 in (w, p):
    M_d(L0) f = 0, M_d(T) = T^[d even] prod_{k = d, d-2, ... > 0} (T^2 + k^2 nu / 2).
    Every coefficient of M_d is in Q[nu]: only omega^2 = nu / 2 occurs, never omega."""
    ok = True
    for d in range(1, 9):
        for mono in monomials(2, d):
            ok = ok and apply_minimal({mono: Frac(1)}, 2, d) == {}
    return show(ok)


@theorem
def the_same_holds_for_the_kustaanheimo_stiefel_oscillator_in_eight_variables():
    """Spatial KS: Gamma_0 = |p|^2/8 + nu |w|^2 on R^8, same derivation. M_d(L0) = 0 on every
    monomial of degree d = 1..4."""
    ok = True
    for d in range(1, 5):
        for mono in monomials(4, d):
            ok = ok and apply_minimal({mono: Frac(1)}, 4, d) == {}
    return show(ok)


@theorem
def a_square_free_minimal_polynomial_gives_projection_and_inverse_over_q_of_nu():
    """If M(T) = T N(T) with N(0) != 0 kills L0, then Pi_0 = N(L0)/N(0) and G(L0),
    G(T) = (N(0) - N(T)) / (N(0) T), satisfy L0 G(L0) = 1 - Pi_0 and L0 Pi_0 = 0.
    Scalar form: T G(T) = 1 - N(T)/N(0) as polynomials, and T N(T) = M(T). Checked here on the
    polynomial identity in T, nu for d = 6 (the eigenvalues k = 2, 4, 6), symbolically."""
    tt, nu = unknown("T"), unknown("nu")
    with given(nu > 0, tt != 0):
        nn = (tt**2 + 4 * nu / 2) * (tt**2 + 16 * nu / 2) * (tt**2 + 36 * nu / 2)
        n0 = (4 * nu / 2) * (16 * nu / 2) * (36 * nu / 2)
        g = (n0 - nn) / (n0 * tt)
        return show(n0 > 0) and show(tt * g == 1 - nn / n0)


# the tidal term of the planar problem in Levi-Civita variables, outer direction (3/5, 4/5)
E1, E2 = Frac(3, 5), Frac(4, 5)
W1, W2, P1, P2 = (pvar(2, i) for i in range(4))
LC_Q1 = padd(pmul(W1, W1), pmul(W2, W2), -1)  # Re w^2
LC_Q2 = pscale(pmul(W1, W2), 2)  # Im w^2
LC_R = padd(pmul(W1, W1), pmul(W2, W2))  # |w|^2 = |q|
QE = padd(pscale(LC_Q1, E1), pscale(LC_Q2, E2))
TIDAL_Q = padd(pscale(pmul(QE, QE), 3), padd(pmul(LC_Q1, LC_Q1), pmul(LC_Q2, LC_Q2)), -1)
TIDAL_G = pmul(LC_R, TIDAL_Q)  # r Q(q): the regularised tidal term, degree 6
PI0_G, CHI_G = projection_and_inverse(TIDAL_G, 2, 6)
PI0_R, CHI_R = projection_and_inverse(LC_R, 2, 2)


@theorem
def the_first_generator_of_the_regularised_tidal_term_is_a_polynomial_over_q_of_nu():
    """g = r Q(q), Q = 3 (q.e)^2 - |q|^2, q = w^2, r = |w|^2. chi = G(L0) g and Pi_0 g satisfy
    L0 chi = g - Pi_0 g and L0 Pi_0 g = 0, exactly, as polynomials in (w, p) over Q[nu, 1/nu].
    No root of nu and no 1/r enters: no equation of the centre can appear."""
    return show(padd(l0(CHI_G, 2), padd(TIDAL_G, PI0_G, -1), -1) == {}) and show(l0(PI0_G, 2) == {})


@theorem
def the_orbit_mean_of_r_is_the_semi_major_axis():
    """Pi_0 r = (|p|^2/8 + nu |w|^2) / (2 nu). On Gamma = 0, |p|^2/8 + nu |w|^2 = kappa, and
    nu = kappa / (2 a), so Pi_0 r = a: the s-mean of r is a, as it must be (dt = r ds)."""
    target = pscale(padd(pscale(padd(pmul(P1, P1), pmul(P2, P2)), Frac(1, 8)), pscale(LC_R, 1, 1)), Frac(1, 2), -1)
    return show(PI0_R == target)


# ------------------------------------------------------------------ the descent to (q, u, r)


@theorem
def levi_civita_lift_is_canonical_and_regularises_the_kinetic_energy():
    """q = w^2 (complex), p_j = sum_i u_i dq_i/dw_j, which is p = 2 conj(w) u. Then
    |p|^2 = 4 r |u|^2, so r (|u|^2/2 - kappa/r - h) = |p|^2/8 - kappa + nu r with nu = -h."""
    w1, w2, u1, u2 = (unknown(n) for n in ("w1", "w2", "u1", "u2"))
    q1, q2, r = w1 * w1 - w2 * w2, 2 * w1 * w2, w1 * w1 + w2 * w2
    p1 = u1 * (2 * w1) + u2 * (2 * w2)  # u . dq/dw1
    p2 = u1 * (-2 * w2) + u2 * (2 * w1)  # u . dq/dw2
    return (
        show(p1 * p1 + p2 * p2 == 4 * r * (u1 * u1 + u2 * u2))
        and show(r * r == q1 * q1 + q2 * q2)
        and show(p1 == 2 * (w1 * u1 + w2 * u2))
        and show(p2 == 2 * (w1 * u2 - w2 * u1))
    )


@theorem
def every_even_quadratic_in_the_levi_civita_variables_is_a_polynomial_in_q_u_and_r():
    """The ten monomials w_i w_j, w_i p_j, p_i p_j, written in q, u, r = |q| with rational
    coefficients. So every polynomial in (w, p) that is even under (w, p) -> (-w, -p) is a
    polynomial over Q in q, u and r."""
    w1, w2, u1, u2 = (unknown(n) for n in ("w1", "w2", "u1", "u2"))
    q1, q2, r = w1 * w1 - w2 * w2, 2 * w1 * w2, w1 * w1 + w2 * w2
    p1, p2 = 2 * (w1 * u1 + w2 * u2), 2 * (w1 * u2 - w2 * u1)
    return (
        show(w1 * w1 == (r + q1) / 2)
        and show(w2 * w2 == (r - q1) / 2)
        and show(w1 * w2 == q2 / 2)
        and show(w1 * p1 == (r + q1) * u1 + q2 * u2)
        and show(w1 * p2 == (r + q1) * u2 - q2 * u1)
        and show(w2 * p1 == q2 * u1 + (r - q1) * u2)
        and show(w2 * p2 == q2 * u2 - (r - q1) * u1)
        and show(p1 * p1 == 2 * (r + q1) * u1 * u1 + 4 * q2 * u1 * u2 + 2 * (r - q1) * u2 * u2)
        and show(p2 * p2 == 2 * (r + q1) * u2 * u2 - 4 * q2 * u1 * u2 + 2 * (r - q1) * u1 * u1)
        and show(p1 * p2 == 2 * (r + q1) * u1 * u2 + 2 * q2 * (u2 * u2 - u1 * u1) - 2 * (r - q1) * u1 * u2)
    )


def ks_matrix(w):
    w1, w2, w3, w4 = w
    return [
        [w1, -w2, -w3, w4],
        [w2, w1, -w4, -w3],
        [w3, w4, w1, w2],
        [w4, -w3, w2, -w1],
    ]


@theorem
def kustaanheimo_stiefel_lift_is_canonical_and_regularises_the_kinetic_energy():
    """q = L(w) w (fourth component 0), dq_i/dw_j = 2 L_ij(w) for i <= 3, p = 2 L(w)^T u with
    u = (u1, u2, u3, 0). Then |q| = |w|^2, |p|^2 = 4 |w|^2 |u|^2 and the bilinear
    w4 p1 - w3 p2 + w2 p3 - w1 p4 vanishes."""
    w = [unknown(f"w{i}") for i in range(1, 5)]
    u = [unknown("u1"), unknown("u2"), unknown("u3"), 0]
    lm = ks_matrix(w)
    q = [sum(lm[i][j] * w[j] for j in range(4)) for i in range(4)]
    r = sum(x * x for x in w)
    p = [2 * sum(lm[i][j] * u[i] for i in range(4)) for j in range(4)]
    grad_ok = True
    q1 = w[0] ** 2 - w[1] ** 2 - w[2] ** 2 + w[3] ** 2
    q2 = 2 * (w[0] * w[1] - w[2] * w[3])
    q3 = 2 * (w[0] * w[2] + w[1] * w[3])
    grads = [
        [2 * w[0], -2 * w[1], -2 * w[2], 2 * w[3]],
        [2 * w[1], 2 * w[0], -2 * w[3], -2 * w[2]],
        [2 * w[2], 2 * w[3], 2 * w[0], 2 * w[1]],
    ]
    for i in range(3):
        for j in range(4):
            grad_ok = grad_ok and show(grads[i][j] == 2 * lm[i][j])
    return (
        grad_ok
        and show(q[0] == q1)
        and show(q[1] == q2)
        and show(q[2] == q3)
        and show(q[3] == 0)
        and show(q1 * q1 + q2 * q2 + q3 * q3 == r * r)
        and show(sum(x * x for x in p) == 4 * r * (u[0] ** 2 + u[1] ** 2 + u[2] ** 2))
        and show(w[3] * p[0] - w[2] * p[1] + w[1] * p[2] - w[0] * p[3] == 0)
    )


@theorem
def the_ks_fibre_invariants_of_w_are_q_and_r():
    """With z1 = w1 + i w4, z2 = w2 - i w3, the fibre acts as z -> e^(i theta) z. Its quadratic
    invariants |z1|^2, |z2|^2, z1 conj(z2) are (r + q1)/2, (r - q1)/2, (q2 + i q3)/2.
    The infinitesimal fibre rotation J w = (-w4, w3, -w2, w1) fixes q (dq . J w = 0) and is
    equivariant for the lift: L(J w)^T u = J L(w)^T u."""
    w1, w2, w3, w4 = (unknown(f"w{i}") for i in range(1, 5))
    u = [unknown("u1"), unknown("u2"), unknown("u3"), 0]
    r = w1 * w1 + w2 * w2 + w3 * w3 + w4 * w4
    q1 = w1 * w1 - w2 * w2 - w3 * w3 + w4 * w4
    q2 = 2 * (w1 * w2 - w3 * w4)
    q3 = 2 * (w1 * w3 + w2 * w4)
    re12 = w1 * w2 - w4 * w3  # Re (w1 + i w4)(w2 + i w3)
    im12 = w1 * w3 + w4 * w2
    jw = [-w4, w3, -w2, w1]
    grads = [
        [2 * w1, -2 * w2, -2 * w3, 2 * w4],
        [2 * w2, 2 * w1, -2 * w4, -2 * w3],
        [2 * w3, 2 * w4, 2 * w1, 2 * w2],
    ]
    fixes_q = all(show(sum(grads[i][j] * jw[j] for j in range(4)) == 0) for i in range(3))

    def lift(wv):
        lm = ks_matrix(wv)
        return [sum(lm[i][j] * u[i] for i in range(4)) for j in range(4)]

    lw = lift([w1, w2, w3, w4])
    lhs = lift(jw)
    rhs = [-lw[3], lw[2], -lw[1], lw[0]]
    equiv = all(show(lhs[j] == rhs[j]) for j in range(4))
    return (
        show(w1 * w1 + w4 * w4 == (r + q1) / 2)
        and show(w2 * w2 + w3 * w3 == (r - q1) / 2)
        and show(re12 == q2 / 2)
        and show(im12 == q3 / 2)
        and fixes_q
        and equiv
    )


# ------------------------------------------------------------------ the regularised mean is the old mean

LC_START_W = (Frac(2), Frac(1))  # w = 2 + i, so q = w^2 = 3 + 4i, r0 = 5 (rational)
LC_START_U = (Frac(1, 2), Frac(1))
LC_KAPPA = Frac(4)  # masses 1, 3 inner


def evaluate(f, wv, pv, nu):
    total = Frac(0)
    for k, v in f.items():
        term = v
        for i in range(2):
            term *= wv[i] ** k[i] * pv[i] ** k[2 + i]
        total += term * nu ** k[-1]
    return total


def lc_point():
    w1, w2 = LC_START_W
    u1, u2 = LC_START_U
    p = (2 * (w1 * u1 + w2 * u2), 2 * (w1 * u2 - w2 * u1))
    r0 = w1 * w1 + w2 * w2
    nu = LC_KAPPA / r0 - (u1 * u1 + u2 * u2) / 2
    q = (w1 * w1 - w2 * w2, 2 * w1 * w2)
    return p, r0, nu, q


def delaunay_qbar_rational_start(q, u, kap, ehat):
    """The closed form of section 2 (J-MEAN) for a planar start with rational r0."""
    r0sq = q[0] ** 2 + q[1] ** 2
    r0 = Frac(5)
    assert r0 * r0 == r0sq
    u2 = u[0] ** 2 + u[1] ** 2
    eps = u2 / 2 - kap / r0
    a = kap / (-2 * eps)
    h3 = q[0] * u[1] - q[1] * u[0]  # spin along z
    hvec = [Frac(0), Frac(0), h3]
    uxh = [u[1] * h3, -u[0] * h3, Frac(0)]
    big_a = [uxh[0] - kap * q[0] / r0, uxh[1] - kap * q[1] / r0, Frac(0)]
    e2 = sum(x * x for x in big_a) / kap**2
    qq = [
        [
            (a * a / 2) * ((1 - e2) * (1 if i == j else 0) - hvec[i] * hvec[j] / (kap * a) + 5 * big_a[i] * big_a[j] / kap**2)
            for j in range(3)
        ]
        for i in range(3)
    ]
    tr = qq[0][0] + qq[1][1] + qq[2][2]
    ev = [ehat[0], ehat[1], Frac(0)]
    return 3 * sum(ev[i] * ev[j] * qq[i][j] for i in range(3) for j in range(3)) - tr


@theorem
def the_regularised_mean_of_the_tidal_term_equals_the_closed_form_of_a4():
    """Start w = 2 + i (q = (3, 4), r0 = 5), u = (1/2, 1), kappa = 4, outer direction (3/5, 4/5).
    Physical-time mean <Q>_t = Pi_0(r Q) / Pi_0(r) at the start, exact in Q. It equals the closed
    form Qbar of section 2 (which used J-MEAN). So J-MEAN holds at this start, by exact algebra."""
    p, r0, nu, q = lc_point()
    lhs = evaluate(PI0_G, LC_START_W, p, nu) / evaluate(PI0_R, LC_START_W, p, nu)
    rhs = delaunay_qbar_rational_start(q, LC_START_U, LC_KAPPA, (E1, E2))
    return show(nu > 0) and show(r0 == 5) and show(lhs == rhs)


# ------------------------------------------------------------------ fields and parity


@theorem
def a_rational_r0_makes_the_quadratic_extension_trivial():
    """If |A| = 0 (circular) then |A|^2 = alpha - (2 kappa h^2 / q0) r0 is 0, so r0 is rational
    whenever h != 0. With Theorem L2 every even d_k is then rational and every odd d_k a rational
    multiple of sqrt(2K). Scalar step: r0 = (alpha q0) / (2 kappa h^2)."""
    al, q0, kap, h2, r0 = (unknown(n) for n in ("alpha", "q0", "kappa", "h2", "r0"))
    with given(q0 > 0, kap > 0, h2 > 0, al * q0 - 2 * kap * h2 * r0 == 0):
        return show(r0 == al * q0 / (2 * kap * h2))


@theorem
def odd_powers_of_s_to_the_minus_half_carry_one_root_of_2k():
    """sqrt(2K) S^(1/2 - n) = sqrt(2 K S) S^(-n): the integral of sqrt(2K) R^(-n - 1/2) from S to
    infinity is sqrt(2K) S^(1/2 - n) / (n - 1/2). Checked as the exponent identity: the S-power of
    sigma S^(-n) with sigma = (2 K S)^(1/2) is 1/2 - n, and the integral of R^(-m) from S to infinity
    (m = n + 1/2) has S-power 1 - m. So an odd k always carries exactly one sqrt(2K)."""
    n = unknown("n")
    with given(n >= 1):
        m = n + Frac(1, 2)
        return show(1 - m == Frac(1, 2) - n) and show(m - 1 > 0)


@theorem
def the_worked_irrational_a4_has_norm_and_trace_with_bounded_denominators():
    """a_4 = x + y sqrt 2 at the worked start. Its trace 2x and norm x^2 - 2y^2 are rationals
    whose common denominator is the leading coefficient of the integer polynomial. This is the
    elementary form of the height bound that a Liouville step uses: no Weil height is needed."""
    big_a, big_b, big_c = MINPOLY
    tr = 2 * A4.x
    nm = A4.x**2 - 2 * A4.y**2
    return show(tr * big_a == -big_b) and show(nm * big_a == big_c) and show(nm != 0)


# ------------------------------------------------------------------ what is not shown


@theorem
def the_regularised_lie_series_is_the_asymptotic_series_of_the_critical_energy():
    """J-SCHEME. The formal Lie-series normal form of Gamma = |p|^2/8 + nu r - kappa + r Phi in the
    Levi-Civita (planar) or KS (spatial) variables, averaged over the oscillator phase with the outer
    variables slow, gives a formal series for S F(0) at the critical shot that is its asymptotic
    series in S^(-1/2). This is the averaging theorem on the infinite horizon (l1's NF_N, in the
    regularised chart). Not shown here. By uniqueness of asymptotic coefficients, it then holds for
    every scheme that is itself asymptotic, including the Delaunay scheme of sections 4 and 5."""
    return sorry("J-SCHEME: the regularised formal series is the asymptotic series of S F(0)")


@theorem
def the_secular_integrals_along_the_outer_parabola_stay_in_the_field_without_logs():
    """J-OUTER. Along the mean outer motion every rate dX/dR has a series in R^(-1/2) whose terms
    decay at least like R^(-3/2), with even terms in Q(r0)((1/R)) and odd terms sqrt(2K R) times
    such. So the integrals from S to infinity have no log S, and land in
    Q(r0)((1/S)) + sqrt(2 K S) Q(r0)((1/S)). Hand argument (section 6), not checked."""
    return sorry("J-OUTER: secular integrals give no log and keep the parity of sqrt(2K S)")


@theorem
def height_of_sums_products_and_inverses():
    """h(a + b) <= h(a) + h(b) + log 2, h(a b) <= h(a) + h(b), h(1/a) = h(a), and for a fixed
    polynomial P over Z, h(P(x)) <= log L(P) + deg(P) max h(x_i) + const: standard facts about the
    absolute logarithmic Weil height, quoted from memory, not re-proved here. Only the Weil form of
    the bound uses this. The elementary norm form (section 7) does not."""
    return sorry("HEIGHT: standard Weil-height inequalities, quoted from memory (Bombieri-Gubler, not read)")


# Prints:
#
#     worked start: a_4 = (210573/76880 + 4113/19220 sqrt(2))
#     integer polynomial A t^2 + B t + C = (6150400, -33691680, 45577161)
#     degree-6 tidal generator: 32 monomials, nu powers from -3 to -1
#
@main
def print_worked_values():
    print("worked start: a_4 =", A4)
    print("integer polynomial A t^2 + B t + C =", MINPOLY)
    nus = sorted({k[-1] for k in CHI_G})
    print(f"degree-6 tidal generator: {len(CHI_G)} monomials, nu powers from {nus[0]} to {nus[-1]}")
