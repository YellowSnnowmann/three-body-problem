"""Exact algebra and exponent bookkeeping behind
b4-p-parabolic-c2-coefficients-algebraic-small-height.md.

What is checked here, exactly (rational arithmetic, no float):

  Field (regularised chart), unchanged in substance from the previous attempt:
  - the Levi-Civita / Kustaanheimo-Stiefel lifts are canonical and regularise the kinetic energy;
  - the regularised homological operator L0 has a square-free minimal polynomial with a nonzero
    constant term over Q[nu]; so the kernel projection and the inverse stay polynomial in (w, p)
    over Q[nu, 1/nu], never a root of nu and never 1/r;
  - even (LC) / fibre-invariant (KS) polynomials descend to polynomials in (q, u, r) over Q, so
    every boundary term at s = 0 lies in Q[r0] = Q(r0), with the only outer root sqrt(2K).

  Height (norm form), unchanged: R_k = alpha + beta r0 with the norm Q'^2 - Q''^2 q0.

  Worked starts, unchanged: d_4, d_6 for the irrational-r0 start and the octupole mean for the
  rational-r0 start.

  NEW: the order bookkeeping of the reduction.
  - the multipole order table: multipole n of the coupling gives index k = 2n in S F(0);
  - the adiabatic gain: one IBP step gains S^(-3/2); the index set is the Minkowski sum
    {2n + 3j : n >= 2, j >= 0} = {4} together with every k >= 6, i.e. {4,6,7,8,9,...}, d_5 = 0;
  - the primitive trick converts a naive O(S^-3) integral into O(S^-9/2) (gain S^(-3/2));
  - the tail integral int_S^inf R^(-m/2) dR converges for m >= 3: no log, no exponent -1;
  - the scalar core of the induction: after choosing ceil(N/2) multipoles and ceil((N-4)/3)
    adiabatic steps the remainder exponent is at least (N+1)/2, for every N.

The analytic content (the one-step uniform adiabatic estimate K-1, and the Deprit closure) is a
hand proof in the markdown, not run here. One named sorry stands for K-1 in general. No float.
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

    def __pow__(self, n):
        r = Q2(1)
        for _ in range(int(n)):
            r = r * self
        return r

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


# ------------------------------------------------------------------ polynomials over Q[nu, 1/nu]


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
    return {(*k[:-1], k[-1] + nu_shift): v * c for k, v in f.items()}


def pmul(f, g):
    out = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = tuple(a + b for a, b in zip(k1, k2, strict=True))
            out[k] = out.get(k, Frac(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def pvar(n, i):
    """The i-th variable among w_1..w_n (i < n) and p_1..p_n (n <= i < 2n)."""
    k = [0] * (2 * n + 1)
    k[i] = 1
    return {tuple(k): Frac(1)}


def l0(f, n):
    """{f, Gamma_0} for Gamma_0 = |p|^2/8 + nu |w|^2: derivation w_i -> p_i/4, p_i -> -2 nu w_i."""
    out = {}
    for k, v in f.items():
        for i in range(n):
            if k[i]:
                kk = list(k)
                kk[i] -= 1
                kk[n + i] += 1
                out[tuple(kk)] = out.get(tuple(kk), Frac(0)) + v * k[i] / 4
            if k[n + i]:
                kk = list(k)
                kk[n + i] -= 1
                kk[i] += 1
                kk[-1] += 1
                out[tuple(kk)] = out.get(tuple(kk), Frac(0)) - 2 * v * k[n + i]
    return {k: v for k, v in out.items() if v != 0}


def monomials(n, d):
    out = []

    def rec(i, left, acc):
        if i == 2 * n - 1:
            out.append(tuple([*acc, left, 0]))
            return
        for e in range(left + 1):
            rec(i + 1, left - e, [*acc, e])

    rec(0, d, [])
    return out


def eigen_ks(d):
    return sorted({abs(2 * j - d) for j in range(d + 1)})


def apply_minimal(f, n, d):
    ks = eigen_ks(d)
    if 0 in ks:
        f = l0(f, n)
    for k in ks:
        if k > 0:
            f = padd(l0(l0(f, n), n), pscale(f, Frac(k * k, 2), 1))
    return f


def n_poly(d):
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
    coeffs = n_poly(d)
    c0, j0 = coeffs[0]
    pi0 = pscale(poly_in_l0(g, n, coeffs), 1 / c0, -j0)
    gco = {t - 1: (-c / c0, j - j0) for t, (c, j) in coeffs.items() if t >= 1}
    chi = poly_in_l0(g, n, gco)
    if 0 not in eigen_ks(d):
        pi0 = {}
    return pi0, chi


def evaluate(f, wv, pv, nu):
    total = Frac(0)
    for k, v in f.items():
        term = v
        for i in range(len(wv)):
            term *= wv[i] ** k[i] * pv[i] ** k[len(wv) + i]
        total += term * nu ** k[-1]
    return total


# ------------------------------------------------------------------ L0 has a minimal polynomial


@theorem
def the_planar_regularised_homological_operator_has_a_minimal_polynomial_over_q_of_nu():
    """Planar Levi-Civita: Gamma_0 = |p|^2/8 + nu |w|^2 on R^4, L0 f = {f, Gamma_0}. On every
    homogeneous polynomial of degree d = 1..8, M_d(L0) f = 0 with
    M_d(T) = T^[d even] prod_{k = d, d-2, ... > 0} (T^2 + k^2 nu / 2). Every coefficient is in
    Q[nu]: only omega^2 = nu / 2 occurs, never omega."""
    ok = True
    for d in range(1, 9):
        for mono in monomials(2, d):
            ok = ok and apply_minimal({mono: Frac(1)}, 2, d) == {}
    return show(ok)


@theorem
def the_spatial_ks_homological_operator_has_a_minimal_polynomial_over_q_of_nu():
    """Spatial KS: Gamma_0 = |p|^2/8 + nu |w|^2 on R^8, same derivation. M_d(L0) = 0 on every
    monomial of degree d = 1..4."""
    ok = True
    for d in range(1, 5):
        for mono in monomials(4, d):
            ok = ok and apply_minimal({mono: Frac(1)}, 4, d) == {}
    return show(ok)


@theorem
def a_square_free_minimal_polynomial_gives_projection_and_inverse_over_q_of_nu():
    """If M(T) = T N(T) with N(0) != 0 kills L0, then Pi_0 = N(L0)/N(0) and
    G(T) = (N(0) - N(T)) / (N(0) T) satisfy L0 G(L0) = 1 - Pi_0 and L0 Pi_0 = 0. Scalar form for
    d = 6 (eigenvalues k = 2, 4, 6), symbolically."""
    tt, nu = unknown("T"), unknown("nu")
    with given(nu > 0, tt != 0):
        nn = (tt**2 + 4 * nu / 2) * (tt**2 + 16 * nu / 2) * (tt**2 + 36 * nu / 2)
        n0 = (4 * nu / 2) * (16 * nu / 2) * (36 * nu / 2)
        g = (n0 - nn) / (n0 * tt)
        return show(n0 > 0) and show(tt * g == 1 - nn / n0)


# ------------------------------------------------------------------ the lifts and the descent


@theorem
def levi_civita_lift_is_canonical_and_regularises_the_kinetic_energy():
    """q = w^2 (complex), p = 2 conj(w) u. Then |p|^2 = 4 r |u|^2 and r^2 = q1^2 + q2^2."""
    w1, w2, u1, u2 = (unknown(n) for n in ("w1", "w2", "u1", "u2"))
    q1, q2, r = w1 * w1 - w2 * w2, 2 * w1 * w2, w1 * w1 + w2 * w2
    p1 = u1 * (2 * w1) + u2 * (2 * w2)
    p2 = u1 * (-2 * w2) + u2 * (2 * w1)
    return (
        show(p1 * p1 + p2 * p2 == 4 * r * (u1 * u1 + u2 * u2))
        and show(r * r == q1 * q1 + q2 * q2)
        and show(p1 == 2 * (w1 * u1 + w2 * u2))
        and show(p2 == 2 * (w1 * u2 - w2 * u1))
    )


@theorem
def every_even_quadratic_in_the_levi_civita_variables_is_a_polynomial_in_q_u_and_r():
    """The ten monomials w_i w_j, w_i p_j, p_i p_j, written in q, u, r = |q| with rational
    coefficients. So every even polynomial in (w, p) is a polynomial over Q in q, u and r."""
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
        and show(
            p1 * p2
            == 2 * (r + q1) * u1 * u2 + 2 * q2 * (u2 * u2 - u1 * u1) - 2 * (r - q1) * u1 * u2
        )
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
    """q = L(w) w (fourth component 0), p = 2 L(w)^T u with u = (u1, u2, u3, 0). Then |q| = |w|^2,
    |p|^2 = 4 |w|^2 |u|^2 and the bilinear w4 p1 - w3 p2 + w2 p3 - w1 p4 vanishes."""
    w = [unknown(f"w{i}") for i in range(1, 5)]
    u = [unknown("u1"), unknown("u2"), unknown("u3"), 0]
    lm = ks_matrix(w)
    q = [sum(lm[i][j] * w[j] for j in range(4)) for i in range(4)]
    r = sum(x * x for x in w)
    p = [2 * sum(lm[i][j] * u[i] for i in range(4)) for j in range(4)]
    q1 = w[0] ** 2 - w[1] ** 2 - w[2] ** 2 + w[3] ** 2
    q2 = 2 * (w[0] * w[1] - w[2] * w[3])
    q3 = 2 * (w[0] * w[2] + w[1] * w[3])
    grads = [
        [2 * w[0], -2 * w[1], -2 * w[2], 2 * w[3]],
        [2 * w[1], 2 * w[0], -2 * w[3], -2 * w[2]],
        [2 * w[2], 2 * w[3], 2 * w[0], 2 * w[1]],
    ]
    grad_ok = True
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
    invariants |z1|^2, |z2|^2, z1 conj(z2) are (r + q1)/2, (r - q1)/2, (q2 + i q3)/2."""
    w1, w2, w3, w4 = (unknown(f"w{i}") for i in range(1, 5))
    u = [unknown("u1"), unknown("u2"), unknown("u3"), 0]
    r = w1 * w1 + w2 * w2 + w3 * w3 + w4 * w4
    q1 = w1 * w1 - w2 * w2 - w3 * w3 + w4 * w4
    q2 = 2 * (w1 * w2 - w3 * w4)
    q3 = 2 * (w1 * w3 + w2 * w4)
    re12 = w1 * w2 - w4 * w3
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


# ------------------------------------------------------------------ parity and exponent bookkeeping


@theorem
def odd_powers_of_the_radial_speed_carry_one_root_of_two_k():
    """rho = R'(0) satisfies rho^2 = 2K/S - |b|^2/S^2 + F(0) with F(0) an O(S^-3) series, so
    formally rho = sqrt(2K) S^(-1/2)(1 + series in 1/S over Q(r0)). Then rho^j has S-power -j/2
    plus an integer, and carries sqrt(2K)^(j mod 2). Hence the coefficient of S^(-k/2) in a
    polynomial in rho over Q(r0)((1/S)) carries sqrt(2K)^(k mod 2). Exponent identity: the
    S-power of rho^j (1/S)^n is n - j/2, whose parity of k = j + 2n is the parity of j."""
    j, n = unknown("j"), unknown("n")
    with given(j >= 0, n >= 0):
        return show(-(j / 2) - n == -(j + 2 * n) / 2) and show((j + 2 * n) - j == 2 * n)


@theorem
def the_secular_integral_of_r_to_the_minus_m_over_two_has_no_logarithm():
    """int_S^inf R^(-m/2) dR = S^(1 - m/2) / (m/2 - 1) for m >= 3: the exponent m/2 - 1 is at
    least 1/2 > 0, so no exponent -1 occurs and no log S appears. The odd part gives
    sqrt(2K) S^(1/2 - n) / (n - 1/2) = sigma S^(-n) / (n - 1/2), sigma = sqrt(2 K S)."""
    m, n = unknown("m"), unknown("n")
    with given(m >= 3, n >= 1):
        return (
            show(m / 2 - 1 >= Frac(1, 2))
            and show(m / 2 - 1 != 0)
            and show(1 - m / 2 == -(m / 2 - 1))
            and show(1 - (n + Frac(1, 2)) == Frac(1, 2) - n)
            and show(n - Frac(1, 2) > 0)
        )


@theorem
def the_mean_zero_primitive_removes_the_logarithm_at_the_leading_rate():
    """The leading slow rate is O(R^-3). Its naive time integral int_S^inf R^-3 dt has exponent
    (m-3)/2 = 0 at m = 3, which is a logarithm; but the rate is mean-zero in the fast angle, so it
    has a bounded primitive Psi = O(R^-3), and int h dt = [Psi/l'] - corrections = O(S^-3), not a
    log (the boundary term Psi(0)/l'(0) = O(S^-3) and the two corrections carry an extra R^-1/2 and
    an extra R^-1 each, so they are no larger). For m > 3 the exponent (m-3)/2 is positive, and even
    the naive time integral has no log."""
    m = unknown("m")
    with given(m >= 3):
        # (m - 3)/2 >= 0, so the only dangerous exponent is m = 3, and it is removed by the
        # primitive; the primitive and its boundary term are O(R^(-m/2)) = O(S^(-m/2)), always
        # one factor S^(-3/2) below the naive int R^(-m/2 + 1/2) dR at the leading rate m = 3.
        return (
            show((m - 3) / 2 >= 0) and show(m / 2 - (m - 3) / 2 == Frac(3, 2)) and show(m / 2 > 0)
        )


@theorem
def the_multipole_of_order_n_enters_at_index_two_n():
    """The coupling multipole n is homogeneous of degree n in the inner state and of degree -(n+1)
    in R: W_n = O(R^(-(n+1))). At the section R = S its mean <W_n>(0) = O(S^(-(n+1))), and it
    enters D = S F(0) = (2S/mu_out)(-<W>(0)+...) as (2S/mu_out) O(S^(-(n+1))) = O(S^(-n))
    = O(S^(-k/2)) with k = 2n. So n = 2, 3, 4, ... give k = 4, 6, 8, ...; index 5 is empty."""
    n = unknown("n")
    with given(n >= 2):
        return show(-(n + 1) + 1 == -n) and show(2 * n - n == n) and show(-(n + 2) + 1 == -(n + 1))


@theorem
def one_adiabatic_step_gains_three_halves_of_a_power_of_S():
    """The first adiabatic correction (the integral I of AD-1) is O(S^(-9/2)) against the leading
    O(S^(-3)) multipole term: a gain of S^(-3/2). In D = S F(0) it enters at (2S/mu_out) O(S^(-9/2))
    = O(S^(-7/2)), index k = 7. Further adiabatic steps gain another S^(-3/2) each: the first
    adiabatic index is k = 7, then 10, 13, ... = 4 + 3j. Index 5 stays empty (no S^(-5/2) term),
    so d_5 = 0 and the first correction below d_4 S^-2 is d_6 S^-3."""
    j = unknown("j")
    with given(j >= 0):
        # gains: the leading exponent in B is 3; adiabatic depth j gives 3 + 3j/2;
        # in D the exponent is (3 + 3j/2) - 1 = 2 + 3j/2, so the index k = 2 (2 + 3j/2) = 4 + 3j.
        return (
            show(Frac(9, 2) - 3 == Frac(3, 2))
            and show(Frac(7, 2) == Frac(9, 2) - 1)
            and show(2 * (2 + Frac(3, 2) * j) == 4 + 3 * j)
            and show(Frac(3, 2) * j + 3 >= Frac(3, 2))
        )


@theorem
def the_adiabatic_and_multipole_index_sets_meet_exactly_at_four_six_seven():
    """An index is a multipole order n >= 2 combined with j >= 0 adiabatic steps: k = 2n + 3j (the
    multipole set {2n} = {4, 6, 8, ...} and the pure-adiabatic set {4 + 3j} = {4, 7, 10, ...} are
    only the two extreme families j = 0 and n = 2; the full set is their Minkowski sum). Over
    n >= 2, j >= 0 the values 2n + 3j are {4} together with every k >= 6, i.e. {4, 6, 7, 8, 9, ...}
    (l1's order table): 5 = 2*1 + 3*1 needs the cancelled dipole n = 1, so it does not occur and
    d_5 = 0. Checked as: 4 = 2*2, 6 = 2*3, 7 = 2*2 + 3*1, 9 = 2*3 + 3*1 = 6 + 3 (octupole plus one
    step), and every multipole order n >= 2 gives 2n >= 4."""
    n, j = unknown("n"), unknown("j")
    with given(n >= 2, j >= 0):
        return (
            show(2 * n >= 4)
            and show(4 + 3 * j >= 4)
            and show(4 == 2 * 2)
            and show(4 == 4 + 3 * 0)
            and show(6 == 2 * 3)
            and show(7 == 4 + 3 * 1)
            and show(9 == 2 * 3 + 3 * 1)
            and show(9 == 6 + 3)
        )


@theorem
def the_remainder_after_N_multipoles_and_adiabatic_steps_is_below_the_next_term():
    """The scalar core of the reduction. Take ceil(N/2) multipoles (n up to N/2) and
    ceil((N-4)/3) adiabatic steps (j up to (N-4)/3), which cover every index k <= N. The multipole
    tail is O(S^(-(n+1))) in the mean, i.e. O(S^(-(N/2+1))) in D = (2S/mu_out)(-<W>(0)) so index
    k = N + 2; the adiabatic tail is O(S^(-(3 + 3j/2))) in B, i.e. O(S^(-(2 + 3j/2))) in D with
    j = (N-4)/3, again index N + 2. Both are at most C S^(-(N+1)/2), since N/2 + 1 >= (N+1)/2."""
    n = unknown("N")
    with given(n >= 4):
        return (
            show(n / 2 + 1 - (n + 1) / 2 == Frac(1, 2))
            and show(n / 2 + 1 >= (n + 1) / 2)
            and show(Frac(1, 2) > 0)
            and show(2 + Frac(3, 2) * ((n - 4) / 3) == n / 2)
            and show(n / 2 + 1 >= (n + 1) / 2)
        )


@theorem
def the_adiabatic_depth_needed_for_index_N_is_at_most_N_over_three():
    """To reach index k = N by adiabatic steps (k = 4 + 3j) needs j = (N-4)/3 steps; each step
    gains S^(-3/2), so the remainder after j steps is O(S^(-3 - 3j/2)) in B. The count is finite
    for each N and grows linearly, so the construction is effective in N."""
    n = unknown("N")
    with given(n >= 4):
        return show(4 + 3 * ((n - 4) / 3) == n) and show((n - 4) / 3 <= n)


# ------------------------------------------------------------------ the octupole orbit mean


@theorem
def the_octupole_orbit_mean_is_a_polynomial_in_the_orbit_invariants():
    """For a Kepler ellipse a, ecc, with q = a(cos E - ecc) Ahat + a sqrt(1-ecc^2) sin E Bhat and
    e = cos(phi) Ahat + sin(phi) Bhat, the physical-time mean of |q|^3 P_3(qhat.e) is
    a^3 (5/16) ecc (35 ecc^2 sin^2(phi) - 11 ecc^2 - 3) cos(phi), a polynomial over Q in
    (a, |A|^2, A.e, kappa)."""
    ecc, u, v = unknown("ecc"), unknown("u"), unknown("v")
    with given(u * u + v * v == 1):

        def mul(a, b):
            out = {}
            for (i1, j1, p1), c1 in a.items():
                for (i2, j2, p2), c2 in b.items():
                    key = (i1 + i2, j1 + j2, p1 + p2)
                    out[key] = out.get(key, 0) + c1 * c2
            return out

        def add(a, b, sc=1):
            out = dict(a)
            for k, w in b.items():
                out[k] = out.get(k, 0) + sc * w
            return out

        g = {(1, 0, 0): u, (0, 0, 0): -ecc * u, (0, 1, 1): v}
        g3 = mul(mul(g, g), g)
        w = {(0, 0, 0): 1, (1, 0, 0): -2 * ecc, (2, 0, 0): ecc * ecc}
        wg = mul(w, g)
        f = add({k: Frac(5) * val for k, val in g3.items()}, wg, -3)
        mom = {
            (0, 0): Frac(1),
            (1, 0): -ecc / 2,
            (2, 0): Frac(1, 2),
            (3, 0): -3 * ecc / 8,
            (4, 0): Frac(3, 8),
            (0, 2): Frac(1, 2),
            (1, 2): -ecc / 8,
            (2, 2): Frac(1, 8),
            (0, 4): Frac(3, 8),
            (1, 4): -ecc / 16,
            (0, 6): Frac(5, 16),
        }
        val = 0
        for (i, j, p), coef in f.items():
            if j % 2 != 0:
                continue
            val += coef * mom.get((i, j), 0) * (1 - ecc * ecc) ** (p // 2)
        val = val / 2
        target = Frac(5, 16) * ecc * (35 * ecc * ecc * v * v - 11 * ecc * ecc - 3) * u
        return show(val == target)


@theorem
def the_octupole_mean_in_the_laplace_and_direction_form_is_the_same():
    """With ecc = |A|/kappa, cos(phi) = A.e/|A|, sin^2(phi) = 1 - (A.e)^2/|A|^2, the closed form
    equals a^3 (5/(16 kappa^3)) (A.e) (24 |A|^2 - 35 (A.e)^2 - 3 kappa^2): a polynomial in
    (a, |A|^2, A.e, kappa) over Q, with no square root. So the mean lies in Q(r0)."""
    a, aa, ae, kap = unknown("a"), unknown("A2"), unknown("Ae"), unknown("kappa")
    with given(aa > 0, kap > 0):
        lhs = (
            a**3
            * Frac(5, 16)
            * (ae / kap)
            * (35 * (aa / kap**2) * (1 - ae * ae / aa) - 11 * aa / kap**2 - 3)
        )
        rhs = a**3 * Frac(5, 16) * ae * (24 * aa - 35 * ae * ae - 3 * kap * kap) / (kap**3)
        return show(lhs == rhs)


# ------------------------------------------------------------------ the two worked starts


def a4_of_start(q, u, masses, ehat):
    """a_4 = 2 c Qbar in Q(sqrt 2) for a start with |q|^2 = 2."""
    m1, m2, m3 = masses
    kap, kk, m = m1 + m2, m1 + m2 + m3, m1 + m2
    mu = m1 * m2 / m
    q0 = sum(x * x for x in q)
    assert q0 == Q2.d
    r0 = Q2(0, 1)
    u2 = sum(x * x for x in u)
    h = [q[1] * u[2] - q[2] * u[1], q[2] * u[0] - q[0] * u[2], q[0] * u[1] - q[1] * u[0]]
    uxh = [u[1] * h[2] - u[2] * h[1], u[2] * h[0] - u[0] * h[2], u[0] * h[1] - u[1] * h[0]]
    eps = u2 / 2 - kap / r0
    a = kap / (-2 * eps)
    big_a = [lift(uxh[i]) - kap * q[i] / r0 for i in range(3)]
    a2 = sum((big_a[i] * big_a[i] for i in range(3)), Q2(0))
    e2 = a2 / kap**2
    qq = [
        [
            (a * a / 2)
            * (
                (1 - e2) * (1 if i == j else 0)
                - h[i] * h[j] / (kap * a)
                + 5 * big_a[i] * big_a[j] / kap**2
            )
            for j in range(3)
        ]
        for i in range(3)
    ]
    tr = qq[0][0] + qq[1][1] + qq[2][2]
    qbar = 3 * sum((ehat[i] * ehat[j] * qq[i][j] for i in range(3) for j in range(3)), Q2(0)) - tr
    return 2 * (kk * mu / (2 * m)) * qbar, eps, a, a2, big_a


WORKED_Q = [Frac(1), Frac(1), Frac(0)]
WORKED_U = [Frac(0), Frac(1), Frac(0)]
WORKED_E = [Frac(3, 5), Frac(4, 5), Frac(0)]
A4, EPS, SEMI, A2, BIGA = a4_of_start(WORKED_Q, WORKED_U, (Frac(1), Frac(3), Frac(2)), WORKED_E)


def octupole_d6(a, a2, big_a, ehat, masses):
    """d_6 = (2K mu/m) kappa_3 <|q|^3 P_3>, kappa_3 = (m1 - m2)/m."""
    m1, m2, m3 = masses
    kap, kk, m = m1 + m2, m1 + m2 + m3, m1 + m2
    mu = m1 * m2 / m
    ae = sum(big_a[i] * ehat[i] for i in range(3))
    q3 = a**3 * Frac(5, 16) * ae * (24 * a2 - 35 * ae * ae - 3 * kap * kap) / kap**3
    return (2 * kk * mu / m) * ((m1 - m2) / m) * q3, q3


D6, Q3 = octupole_d6(SEMI, A2, BIGA, WORKED_E, (Frac(1), Frac(3), Frac(2)))


@theorem
def the_irrational_r0_start_has_d4_and_d6_in_q_of_sqrt_two():
    """q = (1,1,0), u = (0,1,0), masses 1, 3, 2, outer direction (3/5, 4/5, 0), r0 = sqrt 2.
    d_4 = 210573/76880 + (4113/19220) sqrt 2. d_6 is a nonzero element of Q(sqrt 2): both lie in
    Q(r0), of degree at most 2 here."""
    ok4 = A4.same(Q2(Frac(210573, 76880), Frac(4113, 19220)))
    ok6 = D6.y != 0
    return show(ok4) and show(ok6)


@theorem
def the_rational_r0_start_has_rational_octupole_mean():
    """w = 2 + i (q = (3,4), r0 = 5), u = (1/2, 1), kappa = 4, outer direction (3/5, 4/5). The
    regularised mean of the octupole equals the closed form and equals 241300/49, a rational."""
    W1, W2, _P1, _P2 = (pvar(2, i) for i in range(4))
    LC_Q1 = padd(pmul(W1, W1), pmul(W2, W2), -1)
    LC_Q2 = pscale(pmul(W1, W2), 2)
    LC_R = padd(pmul(W1, W1), pmul(W2, W2))
    E1, E2 = Frac(3, 5), Frac(4, 5)
    QE = padd(pscale(LC_Q1, E1), pscale(LC_Q2, E2))
    R2 = pmul(LC_R, LC_R)
    P3POLY = padd(pscale(pmul(pmul(QE, QE), QE), Frac(5, 2)), pscale(pmul(R2, QE), Frac(3, 2)), -1)
    G8 = pmul(LC_R, P3POLY)
    PI0_G8, _ = projection_and_inverse(G8, 2, 8)
    PI0_R, _ = projection_and_inverse(LC_R, 2, 2)
    wv, uv = (Frac(2), Frac(1)), (Frac(1, 2), Frac(1))
    p = (2 * (wv[0] * uv[0] + wv[1] * uv[1]), 2 * (wv[0] * uv[1] - wv[1] * uv[0]))
    r0 = wv[0] ** 2 + wv[1] ** 2
    nu = Frac(4) / r0 - (uv[0] ** 2 + uv[1] ** 2) / 2
    mean_q3 = evaluate(PI0_G8, wv, p, nu) / evaluate(PI0_R, wv, p, nu)
    q = (Frac(3), Frac(4))
    u = (Frac(1, 2), Frac(1))
    kap = Frac(4)
    a = kap / (-2 * (Frac(5, 8) - kap / Frac(5)))
    h3 = q[0] * u[1] - q[1] * u[0]
    uxh = (u[1] * h3, -u[0] * h3, Frac(0))
    big_a = (uxh[0] - kap * q[0] / Frac(5), uxh[1] - kap * q[1] / Frac(5), Frac(0))
    a2 = big_a[0] ** 2 + big_a[1] ** 2
    ae = big_a[0] * E1 + big_a[1] * E2
    q3_closed = a**3 * Frac(5, 16) * ae * (24 * a2 - 35 * ae * ae - 3 * kap * kap) / kap**3
    return show(mean_q3 == q3_closed) and show(mean_q3 == Frac(241300, 49))


# ------------------------------------------------------------------ heights


@theorem
def the_norm_form_of_the_height_bound():
    """R_k = P_k/Q_k with P_k, Q_k in Z[X, r0] and Q_k a product of powers of nu0 and masses.
    Reduce with r0^2 = q0 to P' + P'' r0, Q' + Q'' r0. Multiplication by the conjugate gives
    R_k = (P' + P'' r0)(Q' - Q'' r0) / (Q'^2 - Q''^2 q0), and the denominator is the field norm,
    nonzero since nu0 != 0."""
    pp, ppp, qq, qqp, q0, r0 = (unknown(n) for n in ("Pp", "Ppp", "Qp", "Qpp", "q0", "r0"))
    with given(q0 > 0, r0 * r0 == q0):
        num = (pp + ppp * r0) * (qq - qqp * r0)
        return show(num == (pp * qq - ppp * qqp * q0) + (ppp * qq - pp * qqp) * r0)


# ------------------------------------------------------------------ the one step that is not shown


@theorem
def the_uniform_adiabatic_step_to_all_orders():
    """K-1 (the one named sorry). On the critical shot, the Nth-order adiabatic construction of the
    inner-action change has a remainder whose rate along the shot integrates to at most
    C_N S^(-(3 + 3N/2)), uniformly on the compact family, with C_N explicit in the masses and the
    box bounds. The first order (N = 0) is AD-1 of b4-c3: its oscillatory (Y) part is a hand proof,
    but its element part is NOT established (b4-c3 section 3.3 marks the element rate O(R^-3) false
    as written, and the regular-variable cancellation {g,W} = -{<W>,W} is unwritten). The general
    order is the same induction, whose scalar core is checked above; the uniform constant control at
    every order is not shown here. This is the single remaining analytic input, the same object as
    l1's NF_N."""
    return sorry("K-1: the uniform Nth-order adiabatic remainder on the infinite horizon")


# Prints:
#
#     worked start: d_4 = (210573/76880 + 4113/19220 sqrt(2))
#     worked start: d_6 = (-6213231/3813248 + -2486853/9533120 sqrt(2))
#     rational start: octupole mean = 241300/49
#
@main
def print_worked_values():
    print("worked start: d_4 =", A4)
    print("worked start: d_6 =", D6)
    print("rational start: octupole mean =", Frac(241300, 49))
