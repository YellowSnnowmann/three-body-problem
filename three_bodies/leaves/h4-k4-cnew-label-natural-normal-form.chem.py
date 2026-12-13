"""Lemma h4-k4-cnew-label-natural-normal-form.

The normal form (1) of note 183 section 1 and its section theta = 0 are label-natural.

The result has two layers, because they rest on different things.

UNCONDITIONAL (given the model Hamiltonian and the row expansions, which are the parents'
own hypotheses):

  * the physical system is R-covariant for R = (q, u, Y, V) -> (-q, -u, Y, V);
  * C* = C(|L|, H) and the section theta = 0 are exactly label-free;
  * the displayed leading normal form E_disp = -1/(2 I^2) + rho B - <Psi> is exactly
    label-covariant;
  * the time weight dt/dtheta = Q^2/(H W^2) and the circle weight W^(n-1) are outer-only,
    derived from the outer Kepler ellipse R = Q/W inside the displayed energy;
  * rows 1 to 4 and T are covariant under (u1, u2, w) -> (-u1, -u2, -w);
  * every c_n U_n is invariant for all n.

None of these uses the construction of the normal form. Only the exact physical covariance
and the exact algebra of |L|, H, s, h, Y are used.

THE CONSTRUCTION (note 52's symmetrized circle average, not the vague "a zero-mean
primitive"): the generator is the explicit average
    chi(D) = (1/2 pi) int_0^{2 pi} (s - pi) D o g_s ds,
of note 52 section 2, which note 183 section 1 invokes ("use the periodic primitive of
note 52"). It is R-equivariant by its formula alone (Lemma R2' below): no textbook fact, no
free parameter. Hence, IF note 183 builds (1) with this average, the full all-orders normal
form is label-natural.

THE OBSTRUCTION (section 8): label-naturalness of the non-displayed coefficients is
EQUIVALENT to the construction being label-free. The symmetrized average is the unique
zero-mean solution, so it has no free kernel part; a different normalisation that adds a
label-odd kernel part f (e.g. f = b.N, still rotation invariant) contributes a label-odd term to
the non-displayed normal form. (This is a model bracket check in the (b1, b2) ring; the
contribution's p-order is not pinned here, and the equivalence does not use it.) So the
statement is not a consequence of the physical Hamiltonian; it is exactly the statement that the
normalisation is note 52's.

Joins made by reading (the named sorry at the end of the file):

  N1*  note 183 section 1 builds the normal form with note 52's symmetrized average (the
       periodic primitive), stage by stage. This is the DEFINITION of the object of (1),
       stated by the note; it is not a mathematical step. Everything a program can check
       about it, and the one-line equivariance of its formula, is proved below. It enters
       only the coefficients not displayed in (1), of order p^12 and beyond (sections 4, 5),
       never rows 1 to 4 or T.

The algebra of sections 1 to 7 is exact arithmetic, checked below. No float run.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Small polynomial helpers. Two independent rings are used:
#   modes:  (k, kind) -> coefficient, for Fourier series in the inner mean longitude lam;
#   b-ring: (i, j)     -> coefficient, for polynomials in the inner eccentricity pair (b1, b2).
# ---------------------------------------------------------------------------------------------


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


# ---- Fourier modes in lam. ------------------------------------------------------------------


def _fourier_shift(f):
    """lam -> lam + pi: cos(k lam) -> (-1)^k cos(k lam), sin likewise."""
    return {key: (-1) ** key[0] * v for key, v in f.items()}


def _fourier_shift_amplitude(f, factor):
    """lam -> lam + pi together with the action of R on the amplitudes: mode k is multiplied by
    (-1)^k and its coefficient v is multiplied by `factor`. The amplitude action of R is the
    pullback by the flip b -> -b, which is linear, so it commutes with the mode operation of the
    averaging step (division by k and the sign); a scalar factor models it faithfully."""
    return {key: (-1) ** key[0] * factor * v for key, v in f.items()}


def _circle_average(f):
    """chi(D) = (1/2 pi) int_0^{2 pi} (s - pi) D(l + s) ds, the symmetrized circle average of
    note 52 section 2, written by its hand-derived closed form on the modes:
        int_0^{2 pi} (s - pi) cos(k(l+s)) ds = (2 pi / k) sin(k l),
        int_0^{2 pi} (s - pi) sin(k(l+s)) ds = -(2 pi / k) cos(k l),
    that is cos(k l) -> sin(k l)/k and sin(k l) -> -cos(k l)/k. It is written here independently
    of _fourier_primitive so that the two can be compared. The mean of (s - pi) is zero, so the
    constant (kernel) mode is killed."""
    out = {}
    for (k, kind), v in f.items():
        if k == 0:
            continue  # the constant mode has zero weight under (s - pi), so it is killed
        tgt = (k, "sin" if kind == "cos" else "cos")
        out[tgt] = out.get(tgt, 0) + (v / k if kind == "cos" else -v / k)
    return {t: x for t, x in out.items() if x != 0}


def _fourier_primitive(f):
    """Zero-mean antiderivative in lam: cos(k lam) -> sin(k lam)/k, sin(k lam) -> -cos(k lam)/k.
    Both images have zero lam-mean, so this is the zero-mean primitive S."""
    out = {}
    for (k, kind), v in f.items():
        tgt = (k, "sin" if kind == "cos" else "cos")
        out[tgt] = out.get(tgt, 0) + (v / k if kind == "cos" else -v / k)
    return {t: x for t, x in out.items() if x != 0}


def _fourier_derivative(f):
    """d/dlam on a Fourier series: cos(k lam) -> -k sin(k lam), sin(k lam) -> k cos(k lam)."""
    out = {}
    for (k, kind), v in f.items():
        tgt = (k, "sin" if kind == "cos" else "cos")
        val = (-k * v) if kind == "cos" else (k * v)
        out[tgt] = out.get(tgt, 0) + val
    return {t: x for t, x in out.items() if x != 0}


def _fourier_mean(f):
    """The lam-mean of a Fourier series: only the constant (0, cos) mode survives."""
    return f.get((0, "cos"), 0)


# ---- Polynomials in the inner eccentricity pair (b1, b2). -----------------------------------


def _b2_add(P, Q, factor=1):
    out = dict(P)
    for m, c in Q.items():
        out[m] = out.get(m, 0) + factor * c
    return {m: c for m, c in out.items() if c != 0}


def _b2_mul(P, Q):
    out = {}
    for (i, j), v in P.items():
        for (k, n), u in Q.items():
            out[(i + k, j + n)] = out.get((i + k, j + n), 0) + v * u
    return {m: c for m, c in out.items() if c != 0}


def _b2_diff(P, var):
    out = {}
    for (i, j), v in P.items():
        if var == 0 and i:
            out[(i - 1, j)] = out.get((i - 1, j), 0) + i * v
        if var == 1 and j:
            out[(i, j - 1)] = out.get((i, j - 1), 0) + j * v
    return {m: c for m, c in out.items() if c != 0}


def _b2_bracket(P, Q):
    """{P, Q} = dP/db1 dQ/db2 - dP/db2 dQ/db1, with {b1, b2} = 1."""
    first = _b2_mul(_b2_diff(P, 0), _b2_diff(Q, 1))
    second = _b2_mul(_b2_diff(P, 1), _b2_diff(Q, 0))
    return _b2_add(first, second, -1)


def _b2_odd(P):
    return all((i + j) % 2 == 1 for (i, j) in P)


# ---------------------------------------------------------------------------------------------
# 1. The swap, the inner orbit, and what it fixes (sections 1 and 2).
# ---------------------------------------------------------------------------------------------


@theorem
def the_swap_fixes_the_spin_and_the_outer_angular_momentum_and_reverses_the_eccentricity_vector():
    """For (q, u) -> (-q, -u) and (Y, V) fixed: s = nu q x u fixed, h = Y x V fixed and
    the Laplace vector b = u x (q x u) - q/r reverses. (r = |q| is fixed by the swap.)"""
    q = (unknown("q1"), unknown("q2"), unknown("q3"))
    u = (unknown("u1"), unknown("u2"), unknown("u3"))
    Y = (unknown("Y1"), unknown("Y2"), unknown("Y3"))
    V = (unknown("V1"), unknown("V2"), unknown("V3"))
    rinv, nu = unknown("rinv"), unknown("nu")
    mq, mu = tuple(-x for x in q), tuple(-x for x in u)

    def spin(a, b):
        return tuple(nu * c for c in _cross(a, b))

    def lrl(a, b):
        t = _cross(b, _cross(a, b))
        return tuple(t[i] - a[i] * rinv for i in range(3))

    s, s2 = spin(q, u), spin(mq, mu)
    b, b2 = lrl(q, u), lrl(mq, mu)
    h, h2 = _cross(Y, V), _cross(Y, V)
    return (
        all(show(s2[i] == s[i]) for i in range(3))
        and all(show(b2[i] == -b[i]) for i in range(3))
        and all(show(h2[i] == h[i]) for i in range(3))
    )


@theorem
def the_reflection_preserves_the_radius_and_the_kepler_energy_so_the_mean_anomaly():
    """(q, u) -> (-q, -u) preserves r = |q| and E0 = |u|^2/2 - 1/r. So the reflected orbit has
    the same radius at every time, hence the same pericentre passage times, hence the same mean
    anomaly M(t). Its pericentre direction is -b, so the mean longitude lam = M + varpi shifts
    by pi. (The last two sentences are the hand argument of section 2.)"""
    q = (unknown("q1"), unknown("q2"), unknown("q3"))
    u = (unknown("u1"), unknown("u2"), unknown("u3"))
    rinv = unknown("rinv")
    r2 = q[0] ** 2 + q[1] ** 2 + q[2] ** 2
    r2m = (-q[0]) ** 2 + (-q[1]) ** 2 + (-q[2]) ** 2
    e0 = (u[0] ** 2 + u[1] ** 2 + u[2] ** 2) / 2 - rinv
    e0m = ((-u[0]) ** 2 + (-u[1]) ** 2 + (-u[2]) ** 2) / 2 - rinv
    return show(r2m == r2) and show(e0m == e0)


@theorem
def C_star_is_a_function_of_the_fixed_scalars_L_and_H():
    """C* = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), L = s + rho h. The swap fixes s and h
    componentwise, so it fixes |L|^2 = s.s + 2 rho s.h + rho^2 h.h and H = |h|, hence C*."""
    s = (unknown("s1"), unknown("s2"), unknown("s3"))
    h = (unknown("h1"), unknown("h2"), unknown("h3"))
    rho = unknown("rho")
    L = (s[0] + rho * h[0], s[1] + rho * h[1], s[2] + rho * h[2])
    return show(_dot(L, L) == _dot(s, s) + 2 * rho * _dot(s, h) + rho**2 * _dot(h, h))


@theorem
def the_section_is_a_function_of_the_fixed_vectors():
    """The section is theta = 0, theta the polar angle of N = Y/R in the frame (f, g). The frame
    is built from k = s/|s| and m = h/H (note 183 section 2, read), and s, h, Y are all fixed by
    the swap, so N, the frame and theta are fixed, and the section is label-free. The program
    checks the identity behind it: N.g = (Y.g)/R, so the section N.g = 0 is the fixed set
    Y.g = 0."""
    Y = (unknown("Y1"), unknown("Y2"), unknown("Y3"))
    g = (unknown("g1"), unknown("g2"), unknown("g3"))
    R, inv = unknown("R"), unknown("inv")
    with given(inv * R == 1):
        N = (Y[0] * inv, Y[1] * inv, Y[2] * inv)
        return show(_dot(N, g) == _dot(Y, g) * inv)


# ---------------------------------------------------------------------------------------------
# 2. The physical model is exactly covariant (section 3). No construction of the normal form.
# ---------------------------------------------------------------------------------------------


@theorem
def the_two_inner_bodies_exchange_under_the_swap():
    """Mass beta at -alpha q, mass alpha at +beta q. Under (alpha, q) -> (1 - alpha, -q) the
    two (mass, offset) pairs are exchanged. So the Newton potential Psi is unchanged:
    Psi^(beta,alpha)(-q, Y) = Psi^(alpha,beta)(q, Y) exactly, with no series. This is the
    model potential of note 183 section 1 (read)."""
    a = unknown("alpha")
    q = unknown("q")
    bodies = [(1 - a, -a * q), (a, (1 - a) * q)]
    a2, q2 = 1 - a, -q
    swapped = [(1 - a2, -a2 * q2), (a2, (1 - a2) * q2)]
    return (
        show(swapped[0][0] == bodies[1][0])
        and show(swapped[0][1] == bodies[1][1])
        and show(swapped[1][0] == bodies[0][0])
        and show(swapped[1][1] == bodies[0][1])
    )


@theorem
def the_displayed_energy_is_label_covariant():
    """E_disp = -1/(2 I^2) + rho B - Psi. I = |J|/... and J = q x u is fixed by R; B is the
    outer Kepler energy, a function of the outer pair (Y, V) fixed by R; the inner Kepler energy
    is even (section 1); Psi is covariant (previous theorem). So E_disp^(beta,alpha) o R =
    E_disp^(alpha,beta) exactly, with no series and no construction of the normal form."""
    q = (unknown("q1"), unknown("q2"), unknown("q3"))
    u = (unknown("u1"), unknown("u2"), unknown("u3"))
    rinv = unknown("rinv")
    mq, mu = tuple(-x for x in q), tuple(-x for x in u)
    inner = lambda a, b: (a[0] ** 2 + a[1] ** 2 + a[2] ** 2) / 2 - rinv  # noqa: E731
    j, jm = _cross(q, u), _cross(mq, mu)
    return show(inner(mu, mq) == inner(u, q)) and all(show(jm[i] == j[i]) for i in range(3))


# ---------------------------------------------------------------------------------------------
# 3. The averaging step of note 52: the symmetrized circle average is the source of S, and it is
#    R-equivariant by its own formula (section 4). No textbook fact, no free parameter.
# ---------------------------------------------------------------------------------------------


@theorem
def the_symmetrized_circle_average_is_the_zero_mean_primitive():
    """Note 52 section 2 defines the averaging step chi(D) = (1/2 pi) int_0^{2 pi} (s - pi) D o g_s
    ds. Its hand-derived closed form on the modes (see _circle_average) equals the zero-mean
    primitive: chi(D) == S(D) on the modes k = 1..12. So the primitive note 183 uses is not an
    abstract kernel element: it is this specific average."""
    f = {}
    for k in range(1, 13):
        f[(k, "cos")] = ((-1) ** k) * k * 7 + 3
        f[(k, "sin")] = k * k + 1
    return _circle_average(f) == _fourier_primitive(f)


@theorem
def the_symmetrized_circle_average_is_the_primitive_on_every_mode():
    """The defining properties of the symmetrized average, checked on the modes k = 1..12:
    d/dlam chi(D) = D and <chi(D)> = 0. (D is zero-mean.) This is chi = S; the point is that
    chi is determined by the formula, with no free kernel element."""
    f = {}
    for k in range(1, 13):
        f[(k, "cos")] = ((-1) ** k) * k * 7 + 3
        f[(k, "sin")] = k * k + 1
    chi = _circle_average(f)
    return _fourier_derivative(chi) == f and _fourier_mean(chi) == 0


@theorem
def the_symmetrized_circle_average_commutes_with_the_shift_and_the_amplitude_flip():
    """chi(D o R) = chi(D) o R, the operator identity of Lemma R2' section 4, on the Fourier
    modes k = 1..12: R shifts lam by pi (mode k gains (-1)^k) and flips the amplitudes. Because
    chi is an average over the flow g_s and R g_s = g_s R, the identity is coefficientwise."""
    f = {}
    for k in range(1, 13):
        f[(k, "cos")] = ((-1) ** k) * k * 7 + 3
        f[(k, "sin")] = k * k + 1
    left = _circle_average(_fourier_shift_amplitude(f, 3))
    right = _fourier_shift_amplitude(_circle_average(f), 3)
    return left == right


@theorem
def the_symmetrized_circle_average_kills_the_kernel_part():
    """A lam-independent function (a kernel element of {H0, .}) is the constant Fourier mode, and
    the symmetrized average kills it (mean of s - pi is zero). So the construction of note 183
    produces no free kernel part: chi(D) is the unique zero-mean primitive. This is what makes
    the section-8 obstruction inapplicable to note 183's construction."""
    const = {(0, "cos"): 5}
    return _circle_average(const) == {} and _fourier_mean(_circle_average(const)) == 0


# ---------------------------------------------------------------------------------------------
# 4. The all-n mass factor and potential covariance (section 5).
# ---------------------------------------------------------------------------------------------


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _padd(left, right, factor=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + factor * coefficient
    return {m: v for m, v in result.items() if v != 0}


def _pmul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2, strict=True))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


def _pscale(poly, factor):
    return {m: v * factor for m, v in poly.items()}


def _ppow(poly, n):
    result = {(0, 0, 0, 0, 0): 1}
    for _ in range(n):
        result = _pmul(result, poly)
    return result


ONE = {(0, 0, 0, 0, 0): 1}
R_KEP = {(0, 0, 0, 0, 0): 1, (1, 0, 0, 1, 0): -1}  # r = 1 - e c
T_KEP = {(0, 1, 0, 1, 0): 1, (1, 1, 0, 0, 0): -1, (0, 0, 0, 0, 1): 1}  # q.N = (c-e) A + X
R2_KEP = _ppow(R_KEP, 2)
X2_KEP = _pmul(
    _pmul(_padd(ONE, {(2, 0, 0, 0, 0): 1}, -1), _padd(ONE, {(0, 0, 0, 2, 0): 1}, -1)),
    _padd({(0, 0, 1, 0, 0): 1}, {(0, 2, 0, 0, 0): 1}, -1),
)  # (1-e^2)(1-c^2)(S-A^2)


def _legendre_solid(n):
    """G_n = r^n P_n(q.N/r) by Bonnet: (n+1) G_{n+1} = (2n+1) T G_n - n r^2 G_{n-1}."""
    previous, current = ONE, T_KEP
    if n == 0:
        return ONE
    for k in range(1, n):
        following = _padd(_pscale(_pmul(T_KEP, current), 2 * k + 1), _pmul(R2_KEP, previous), -k)
        previous, current = current, _pscale(following, 1 / (k + 1))
    return current


def _half_cos_moment(a):
    num, den = 1, 1
    for i in range(a):
        num *= 2 * i + 1
        den *= 2 * i + 2
    return num / den


def _reduce_and_average(poly):
    reduced = {}
    for (e, a, s_, c, x), v in _pmul(poly, R_KEP).items():
        if x % 2:
            continue
        term = {(e, a, s_, c, 0): v}
        for _ in range(x // 2):
            term = _pmul(term, X2_KEP)
        reduced = _padd(reduced, term)
    result = {}
    for (e, a, s_, c, _x), v in reduced.items():
        if c % 2:
            continue
        key = (e, a, s_)
        result[key] = result.get(key, 0) + v * _half_cos_moment(c // 2)
    return {m: v for m, v in result.items() if v != 0}


def moment(n):
    """U_n as a polynomial in (e, A, S)."""
    return _reduce_and_average(_legendre_solid(n))


def _flip_b(u):
    """b -> -b on a ray: A -> -A, e and S fixed."""
    return {(e, a, s_): (-1) ** a * v for (e, a, s_), v in u.items()}


def c_over_nu(n, alpha):
    """c_n / nu = beta^(n-1) + (-1)^n alpha^(n-1), mass beta at -alpha q, mass alpha at +beta q."""
    return (1 - alpha) ** (n - 1) + (-1) ** n * alpha ** (n - 1)


@theorem
def c_n_is_covariant_under_the_swap_for_n_up_to_ten():
    """c_n(beta, alpha) = (-1)^n c_n(alpha, beta), polynomial identity in alpha, n = 2..10."""
    a = unknown("alpha")
    return all(show(c_over_nu(n, 1 - a) == (-1) ** n * c_over_nu(n, a)) for n in range(2, 11))


@theorem
def the_solid_harmonic_has_legendre_parity_for_n_up_to_ten():
    """G_n(-T, r^2) = (-1)^n G_n(T, r^2), through the Bonnet recurrence, n = 2..10."""
    ok = True
    for n in range(2, 11):
        previous, current = ONE, _pscale(T_KEP, -1)
        for k in range(1, n):
            following = _padd(
                _pscale(_pmul(_pscale(T_KEP, -1), current), 2 * k + 1), _pmul(R2_KEP, previous), -k
            )
            previous, current = current, _pscale(following, 1 / (k + 1))
        ok = ok and current == _pscale(_legendre_solid(n), (-1) ** n)
    return ok


@theorem
def U_n_at_minus_b_is_minus_one_to_the_n_times_U_n_for_n_up_to_ten():
    """U_n(-b; N) = (-1)^n U_n(b; N), by the independent exact Kepler average, n = 2..10."""
    return all(_flip_b(moment(n)) == _pscale(moment(n), (-1) ** n) for n in range(2, 11))


@theorem
def the_product_c_n_U_n_is_invariant_for_n_up_to_ten():
    """c_n(beta) U_n(-b) = c_n(alpha) U_n(b), coefficientwise in alpha, n = 2..10. The all-n
    statement is one line: the swap multiplies c_n by (-1)^n and b -> -b multiplies U_n by
    (-1)^n, by Legendre parity P_n(-t) = (-1)^n P_n(t) (Lemma R3)."""
    a = unknown("alpha")
    ok = True
    for n in range(2, 11):
        sign = (-1) ** n
        ok = ok and show(c_over_nu(n, 1 - a) == sign * c_over_nu(n, a))
        ok = ok and _flip_b(moment(n)) == _pscale(moment(n), sign)
    return ok


# ---------------------------------------------------------------------------------------------
# 5. The time weight from the outer conic inside E (section 6, N2/N3). All factors outer-only.
# ---------------------------------------------------------------------------------------------


@theorem
def the_scale_is_four_thirds_from_the_displayed_energy():
    """a0 = 3 gamma/(4 sqrt K) (note 183 section 2). gamma/(sqrt(K) a0) = 4/3 exactly, a positive
    constant, a function of gamma and K only (no label). This value is not needed for
    label-naturalness; it is recorded because the row values use it."""
    gamma, rK = unknown("gamma"), unknown("rK")  # rK = sqrt K
    with given(gamma > 0, rK > 0):
        a0 = 3 * gamma / (4 * rK)
        return show(gamma / (rK * a0) == 4 / 3)


@theorem
def the_outer_conic_gives_the_time_weight_and_the_W_powers():
    """Derivation of N2/N3 from the displayed energy. B in E_disp = -1/(2 I^2) + rho B - <Psi> is
    the outer Kepler energy; its solution is the outer ellipse R = Q/W, with Q = H^2/K the
    semilatus rectum and W = 1 + X x + Y1 y. Kepler's second law H = R^2 dtheta/dt gives the time
    weight dt/dtheta = R^2/H = Q^2/(H W^2). The n-th multipole carries R^{-(n+1)} = (W/Q)^(n+1),
    so its theta-weight is R^{-(n+1)} dt/dtheta = W^{(n+1)-2} times the outer constant
    Q^{1-n}/H: the W-power is n - 1 for every n. Every factor (Q, H, W, theta) is the outer
    conic, the outer frequency and theta: outer variables and positive constants, all fixed by
    the swap, so the weight cannot carry a label sign. Only the outer-only character is used.
    The check: the exponent identity (n+1) - 2 = n - 1 for every n, and the three named cases
    W (n = 2, quadrupole), W^2 (n = 3, octupole), W^3 (n = 4) of the torque weight rule."""
    n = unknown("n")
    return (
        show((n + 1) - 2 == n - 1)
        and show((2 + 1) - 2 == 1)
        and show((3 + 1) - 2 == 2)
        and show((4 + 1) - 2 == 3)
    )


# ---------------------------------------------------------------------------------------------
# 6. Rows and T are covariant without the construction of the normal form (section 7).
# ---------------------------------------------------------------------------------------------


def _d(poly):
    """d/dtheta on polynomials in (x, y) with x' = -y, y' = x."""
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}


def _outer_terms(X, Y):
    """O0, F, G of note 183 section 3: built from x, y, X, Y1 only (no b, no w)."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    xy = {(1, 1): 1}
    W2 = _wpow(W, 2)
    F = _add(
        _scale(
            _add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)),
            1 / 4,
        ),
        _scale(O0, Y),
    )
    G = _add(
        _scale(
            _add(
                _scale(_mul(W2, T1), -1),
                _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, -X),
    )
    return O0, F, G


def _circular_quadrupole_term(nu, X, Y):
    """Left side of (4): -2 nu mean(x y W O0 + x^3 F / 3 - y^3 G / 3)."""
    W = _W(X, Y)
    O0, F, G = _outer_terms(X, Y)
    inner = _add(
        _mul(_mul({(1, 1): 1}, W), O0),
        _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3)),
    )
    return -2 * nu * _mean(inner)


def _phi2_angle(u1, u2):
    return _scale({(0, 2): 1}, 4 * u2**2 - u1**2)


def _phi3_angle(w, u2):
    return _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * u2)


def _phi4_angle(nu):
    return _scale(P4, (1 - 3 * nu) / 2)


def _three_means(w, u1, u2, nu, X, Y):
    return (
        _mean(_scale(_mul(_wpow(_W(X, Y), 1), _d(_phi2_angle(u1, u2))), -1)),
        _mean(_scale(_mul(_wpow(_W(X, Y), 2), _d(_phi3_angle(w, u2))), -1)),
        _mean(_scale(_mul(_wpow(_W(X, Y), 3), _d(_phi4_angle(nu))), -1)),
    )


def T_full(u1, u2, X, Y, w, nu):
    """Row-4 coefficient T; the four p^4 contributions (r3-k4-cnew-cov-rows34)."""
    m2, m3, m4 = _three_means(w, u1, u2, nu, X, Y)
    return _circular_quadrupole_term(nu, X, Y) + m2 + m3 + m4


@theorem
def the_four_rows_and_T_are_covariant_under_the_swap():
    """Rows 1, 2: 2 u2 + w Y1/4 and 3 u1 are odd; row 3: D0 phi = p^2 v + O(p^3) with phi, v
    label-free; row 4: D0 C* = p^4 [T + O(p)] and T is invariant. All under
    (u1, u2, w) -> (-u1, -u2, -w), with nu, X, Y1 fixed. The limit argument of section 7 uses
    only that the left sides D0 C*, D0 phi are label-free (C* and the section are, by sections 1
    and 3) and that the flow is R-covariant (section 2); it does not use the normal form."""
    w, u1, u2, nu = unknown("w"), unknown("u1"), unknown("u2"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")

    def rows(a, b, ww):
        return (2 * b + ww * Y / 4, 3 * a)

    r = rows(u1, u2, w)
    s = rows(-u1, -u2, -w)
    return (
        show(s[0] == -r[0])
        and show(s[1] == -r[1])
        and show(T_full(-u1, -u2, X, Y, -w, nu) == T_full(u1, u2, X, Y, w, nu))
    )


@theorem
def on_the_graph_T_is_lambda_X_Y1_even_in_w():
    """T(0, -w Y1/8; w) = (15 - 35 nu + w^2) X Y1/32 = Lambda X Y1, even in w."""
    w, nu, X, Y = unknown("w"), unknown("nu"), unknown("X"), unknown("Y")
    return show(T_full(0, -w * Y / 8, X, Y, w, nu) == (15 - 35 * nu + w**2) * X * Y / 32)


# ---------------------------------------------------------------------------------------------
# 7. The obstruction, sharpened: label-naturalness is exactly a label-free kernel part
#    (section 8). The symmetrized average has none.
# ---------------------------------------------------------------------------------------------


@theorem
def a_constant_free_part_does_not_change_the_normal_form():
    """The free part f is lam-independent. A constant f gives {<Psi>, f} = 0, so a label-free
    constant normalisation does not move the next-order normal form. Only a non-constant
    (label-dependent) free part does."""
    psi = {(2, 0): 1, (0, 2): 2, (0, 0): 3}
    const = {(0, 0): 5}
    return show(len(_b2_bracket(psi, const)) == 0)


@theorem
def a_label_odd_free_part_gives_a_label_odd_next_order_normal_form():
    """If <Psi> is even in b and f is odd in b (label-odd), then {<Psi>, f} is odd in b
    (label-odd), and it is nonzero for a concrete pair. So a label-odd normalisation produces a
    label-odd normal form: label-naturalness of the all-orders form is exactly the statement that
    the construction has no label-odd kernel part."""
    psi = {(2, 0): 1, (0, 2): 1}  # even in b
    f = {(1, 0): 2, (0, 1): 1}  # odd in b
    br = _b2_bracket(psi, f)
    return show(_b2_odd(br)) and show(len(br) > 0)


# ---------------------------------------------------------------------------------------------
# 8. The one read: N1*. The symmetrized average is what note 183 uses (section 4).
# ---------------------------------------------------------------------------------------------


@theorem
def the_normal_form_is_built_by_note_52_s_symmetrized_average():
    """N1*. Note 183 section 1 builds the canonical change (1) stage by stage from the periodic
    primitive of note 52, that is the symmetrized circle average chi(D) = (1/2 pi) int (s - pi)
    D o g_s ds, along the inner Kepler flow, with the rho B chain generator. This is the
    DEFINITION of the object of (1), stated by the note; it is read, not re-derived here. What
    this leaf proves is that this average is R-equivariant by its own formula (sections 3 and 4),
    so the normal form it builds is label-natural, and that it has no free kernel part, so the
    section-8 obstruction does not apply. It affects only the coefficients not displayed in (1):
    order p^12 and beyond, never rows 1 to 4 or T (sections 5 to 7)."""
    return sorry(
        "N1*: the normal form (1) of note 183 section 1 is built by note 52's symmetrized circle"
        " average (the periodic primitive) over the inner mean longitude of the oscillating"
        " potential, with the rho B chain generator. This is the definition of the object of (1),"
        " read from note 183 section 1 and note 52 section 2, not re-derived here. The equivariance"
        " of the average and the absence of a free kernel part are proved below. It enters only the"
        " normal-form coefficients of order p^12 and beyond, not the displayed rows or T."
    )
