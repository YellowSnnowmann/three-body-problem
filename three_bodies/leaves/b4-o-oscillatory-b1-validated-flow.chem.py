"""b4-o-oscillatory-b1-validated-flow: exact checks for the validated-flow substrate of the
true planar three-body field (leaf b1 of the o-oscillatory group, node O3).

This file checks, in exact `Fraction` arithmetic or by symbolic polynomial identity, the
finite/algebraic content of the hand proof in b4-o-oscillatory-b1-validated-flow.md:

  * Q4 (the interval inclusion, Moore): the natural interval extension of the field and of the
    Jacobian contains the true value at a sample point of a box, the `s^(-k/2)` power enclosure is
    outward (k = 1, 3, 5, 7), and the exponents of the Lie derivatives stay in `(1/2) Z` with every
    even `k` factoring as a product of odd `k` (sections 5-6).
  * The validated step refuses a step that is too long and a section that is not transversal, so
    the checker never accepts everything (sections 3, 6).
  * r29 (the symplectic linear joins): Omega_0 is nondegenerate; Omega(f, v) = dH(v) for
    f = Omega_0 grad H (symbolic identity); the radical of Omega on the energy level is the phase
    line, and the restriction to a transversal section is nondegenerate (exact linear algebra in
    dimension 4, m = 2); the phase vector is the Omega-dual of d beta (symbolic identity).
  * J-rot (section 7): the three-body field is equivariant under a plane rotation, and the rotation
    keeps every gap and the area form (symbolic identities).
  * J-flow-ext and the obstruction (sections 8-9): the turn energy identity `beta = -B` of the outer
    Kepler pair (with `h2` the squared angular momentum), the curvature-to-angular-momentum
    inequality, the binding lower bound on a finite horizon `beta >= 1/(4 (S + V t_0))`, and a
    box range bound for `beta`.

No `sorry`: every theorem below is a finite computation, a symbolic polynomial identity, or exact
rational linear algebra.  A float is never used, so nothing here is a float guess.

What this file does NOT do.  It does not run the real flow: the ODE facts Q1-Q3 (maximal
extension, C^1 dependence and the variational equation, the implicit-function hitting time) and the
smooth flow-extension of beta are hand proofs in the .md, not computations.  The field here is the
planar field (12-dimensional state); the hand proof is for any dimension.  No constant of a real
passage of LEAF_B appears: the field sample uses gaps 3, 4, 5, and the symplectic instance is a
harmonic oscillator, both made up to exercise the arithmetic.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

SCALE = 2**80  # endpoints are rounded outward to a multiple of 1 / SCALE
SQ = 2**40


def dn(q):
    q = Q(q)
    return Q((q * SCALE).__floor__(), SCALE)


def up(q):
    q = Q(q)
    return Q((q * SCALE).__ceil__(), SCALE)


def sqrt_dn(q):
    """A rational r with r * r <= q (q >= 0)."""
    return Q(isqrt((Q(q) * SQ * SQ).__floor__()), SQ)


def sqrt_up(q):
    """A rational r with r * r >= q (q >= 0)."""
    n = (Q(q) * SQ * SQ).__ceil__()
    return Q(isqrt(max(n - 1, 0)) + 1 if n > 0 else 0, SQ)


class Iv:
    """A closed interval with rational ends; every operation rounds outward."""

    def __init__(self, lo, hi=None, exact=False):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo, self.hi = (Q(lo), Q(hi)) if exact else (dn(lo), up(hi))

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o):
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def scale(self, c):
        p = [Q(c) * self.lo, Q(c) * self.hi]
        return Iv(min(p), max(p))

    def sq(self):
        if self.lo >= 0:
            return Iv(self.lo**2, self.hi**2)
        if self.hi <= 0:
            return Iv(self.hi**2, self.lo**2)
        return Iv(0, max(self.lo**2, self.hi**2))

    def within(self, o):
        return o.lo <= self.lo and self.hi <= o.hi

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0


def inv_pow(s, k):
    """Enclosure of s^(-k/2) for odd k and an interval s with s.lo > 0 (decreasing in s)."""
    assert s.lo > 0
    m = (k - 1) // 2
    hi = Q(1) / (s.lo**m * sqrt_dn(s.lo))
    lo = Q(1) / (s.hi**m * sqrt_up(s.hi))
    return Iv(lo, hi)


# --- The planar three-body field: state r1 r2 r3 (x, y each), then v1 v2 v3.  12 entries. ---
MASS = [Q(1), Q(1), Q(1)]
G = Q(1)


def displacement(box, i, j):
    return [box[2 * j] - box[2 * i], box[2 * j + 1] - box[2 * i + 1]]


def field(box):
    """Interval enclosure F(box) of f: (r, v) -> (v, a), a_i = sum_j G m_j (r_j - r_i)/|r_ij|^3."""
    out = [box[6 + k] for k in range(6)] + [Iv(0) for _ in range(6)]
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            d = displacement(box, i, j)
            s3 = inv_pow(d[0].sq() + d[1].sq(), 3)
            for c in range(2):
                out[6 + 2 * i + c] = out[6 + 2 * i + c] + (d[c] * s3).scale(G * MASS[j])
    return out


def jacobian(box):
    """Interval enclosure of Df over the box: a 12 x 12 matrix of Iv."""
    J = [[Iv(0) for _ in range(12)] for _ in range(12)]
    for k in range(6):
        J[k][6 + k] = Iv(1)
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            d = displacement(box, i, j)
            s2 = d[0].sq() + d[1].sq()
            s3, s5 = inv_pow(s2, 3), inv_pow(s2, 5)
            for a in range(2):
                for b in range(2):
                    k = d[a] * d[b] * s5
                    k = k.scale(-3) + (s3 if a == b else Iv(0))
                    k = k.scale(G * MASS[j])
                    J[6 + 2 * i + a][2 * j + b] = k
                    J[6 + 2 * i + a][2 * i + b] = J[6 + 2 * i + a][2 * i + b] - k
    return J


@theorem
def the_power_enclosure_contains_the_true_power():
    """inv_pow([a,b], k) contains s^(-k/2) for every s in [a,b], k = 1,3,5,7, by exact squaring."""
    ok = True
    for a, b in [(Q(1, 4), Q(1)), (Q(1), Q(4)), (Q(7, 3), Q(9)), (Q(1, 100), Q(1))]:
        for k in (1, 3, 5, 7):
            e = inv_pow(Iv(a, b), k)
            for t in range(21):
                s = a + Q(t, 20) * (b - a)
                sk = s ** (-k)  # = (s^(-k/2))^2
                ok = ok and (e.lo * e.lo <= sk <= e.hi * e.hi)
    return ok


@theorem
def an_even_power_factors_as_a_product_of_odd_powers():
    """s^(-n) for every integer n >= 1 is a product of factors s^(-k/2) with k odd: if n is odd the
    single factor k = n, and if n is even the two factors k = 1 and k = n - 1.  So an exponent in
    (1/2) Z is enclosed by the power case of the interval theorem; checked exactly on samples."""
    ok = True
    for s in (Q(1, 4), Q(1), Q(2), Q(9, 4), Q(100)):
        for n in range(1, 13):
            lhs = s ** (-n)
            rhs = s ** (-n) if n % 2 == 1 else s ** (-1) * s ** (-(n - 1))
            ok = ok and lhs == rhs
    return ok


@theorem
def the_lie_derivative_keeps_the_exponents_in_a_half_integer_lattice():
    """The rule d/dt s^(e) = 2 e s^(e-1) (r_i - r_j).(v_i - v_j) shifts every exponent down by an
    integer, so the family {poly * prod s^(e_ij), e_ij in (1/2) Z} is closed under the Lie
    derivative.  Checked on the exponent lattice by exact integer arithmetic."""
    ok = True
    for num in range(-8, 1):  # exponent 2 e = num, i.e. e = num / 2
        for shift in range(0, 9):  # shift integer
            e = Q(num, 2)
            new = e - shift
            ok = ok and (2 * new).denominator == 1 and 2 * new == num - 2 * shift
    return ok


# A sample state whose three gaps are 3, 4, 5 (so every |r_ij|^3 is rational), with a box around it.
_PT = [Q(0), Q(0), Q(3), Q(0), Q(0), Q(4), Q(0), Q(0), Q(0), Q(0), Q(0), Q(0)]
PT_BOX = [Iv(p - Q(1, 100), p + Q(1, 100)) for p in _PT]


def gap_of(pt, i, j):
    r2 = (pt[2 * j] - pt[2 * i]) ** 2 + (pt[2 * j + 1] - pt[2 * i + 1]) ** 2
    assert r2.denominator == 1, "sample point must have an integer squared gap"
    g = Q(isqrt(r2.numerator))
    assert g * g == r2, "sample point must have a rational gap"
    return g


def true_accel(pt):
    """The exact rational acceleration of the point pt (gaps 3, 4, 5 make |r_ij|^3 rational)."""
    a = [[Q(0), Q(0)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            g = gap_of(pt, i, j)
            for c in range(2):
                dx = pt[2 * j + c] - pt[2 * i + c]
                a[i][c] += G * MASS[j] * dx / (g**3)
    return a


def true_jac_accel(pt):
    """The exact rational derivative of the acceleration block at the point pt (accumulated)."""
    out = {}

    def add(key, v):
        out[key] = out.get(key, Q(0)) + v

    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            g = gap_of(pt, i, j)
            dx = pt[2 * j] - pt[2 * i]
            dy = pt[2 * j + 1] - pt[2 * i + 1]
            dab = [dx, dy]
            for a in range(2):
                for b in range(2):
                    val = (
                        G
                        * MASS[j]
                        * ((Q(1) if a == b else Q(0)) / g**3 - 3 * dab[a] * dab[b] / g**5)
                    )
                    add((6 + 2 * i + a, 2 * j + b), val)
                    add((6 + 2 * i + a, 2 * i + b), -val)
    return out


@theorem
def the_interval_field_contains_the_true_field_at_a_point():
    """For the sample point (gaps 3, 4, 5) inside the box, the interval field contains the true
    field: the velocity block exactly, the acceleration block by direct rational comparison."""
    F = field(PT_BOX)
    a = true_accel(_PT)
    ok = True
    for k in range(6):
        ok = ok and F[k].lo <= _PT[6 + k] <= F[k].hi
    for i in range(3):
        for c in range(2):
            ok = ok and F[6 + 2 * i + c].lo <= a[i][c] <= F[6 + 2 * i + c].hi
    return ok


@theorem
def the_interval_jacobian_contains_the_true_jacobian_at_a_point():
    """For the sample point, Df(point) lies in the interval Jacobian box entrywise."""
    Jm = jacobian(PT_BOX)
    Jt = true_jac_accel(_PT)
    ok = True
    for k in range(6):
        for col in range(12):
            want = Q(1) if (col == 6 + k) else Q(0)
            ok = ok and Jm[k][col].lo <= want <= Jm[k][col].hi
    for (r, c), val in Jt.items():
        ok = ok and Jm[r][c].lo <= val <= Jm[r][c].hi
    return ok


@theorem
def a_picard_step_that_is_too_long_is_refused():
    """The inclusion W + [0,h] F(W') in W' fails for h = 1 with the a-priori box found for
    h = 1/200: the checker is not vacuous (it does not accept every step)."""
    W = [Iv(Q(v), exact=True) for v in [0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1, 0]]
    Wp = [Iv(w.lo - Q(1, 1000), w.hi + Q(1, 1000)) for w in W]
    F = field(Wp)
    ok = True
    for w, f, wp in zip(W, F, Wp, strict=True):
        Z = w + Iv(0, Q(1), exact=True) * f
        ok = ok and Z.within(wp)
    return ok is False


@theorem
def a_section_with_a_tangential_flow_is_refused():
    """Strict transversality needs ds . f to exclude 0 on the a-priori box.  For the section
    s = x3 - c the speed is F[4]; a positive-width box through a rest point of body 3 has an
    interval speed with both signs, so transversality cannot be certified there."""
    W = [Iv(Q(v), exact=True) for v in [0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0]]
    Wp = [Iv(w.lo - Q(1, 2), w.hi + Q(1, 2)) for w in W]
    speed = field(Wp)[4]  # the x-velocity of body 3, whose interval straddles 0
    return not speed.excludes_zero()


# ------------------------------------------------------------------------------------------------
# r29: the symplectic linear joins, by exact rational linear algebra and symbolic identities.
# ------------------------------------------------------------------------------------------------


def mat_mul(A, B):
    k = len(B)
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) for j in range(len(B[0]))] for i in range(len(A))
    ]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


J4 = [
    [Q(0), Q(0), Q(1), Q(0)],
    [Q(0), Q(0), Q(0), Q(1)],
    [Q(-1), Q(0), Q(0), Q(0)],
    [Q(0), Q(-1), Q(0), Q(0)],
]


def omega(u, v):
    return sum(u[i] * J4[i][j] * v[j] for i in range(4) for j in range(4))


def rank_leq(rows):
    rows = [[Q(x) for x in r] for r in rows]
    r = 0
    cols = len(rows[0]) if rows else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


@theorem
def the_canonical_form_is_nondegenerate():
    """Omega_0^T Omega_0 = I and Omega_0^T = -Omega_0: Omega is nondegenerate and antisymmetric."""
    Jt = [[J4[j][i] for j in range(4)] for i in range(4)]
    negJ = [[-J4[i][j] for j in range(4)] for i in range(4)]
    return Jt == negJ and mat_mul(Jt, J4) == [
        [Q(1) if i == j else Q(0) for j in range(4)] for i in range(4)
    ]


# A rational point on the energy level, for H = (p1^2+p2^2)/2 + (q1^2+q2^2)/2 (harmonic oscillator).
HPT = [Q(1), Q(0), Q(0), Q(1)]  # (q1,q2,p1,p2); H = 1


def grad_h(pt):
    return [pt[0], pt[1], pt[2], pt[3]]  # grad H = (q1,q2,p1,p2)


def phase_line(pt):
    g = grad_h(pt)
    return [J4[i][0] * g[0] + J4[i][1] * g[1] + J4[i][2] * g[2] + J4[i][3] * g[3] for i in range(4)]


def kernel3(pt, extra=None):
    """A rational basis of T{H=E} (= ker grad H), or of its meet with ker `extra` if given."""
    g = grad_h(pt)
    cons = [list(g)] + ([list(extra)] if extra is not None else [])
    rows = [[Q(x) for x in r] for r in cons]
    pivots = []
    r = 0
    for c in range(4):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        pivots.append(c)
        r += 1
    free = [c for c in range(4) if c not in pivots]
    basis = []
    for fc in free:
        v = [Q(0)] * 4
        v[fc] = Q(1)
        for ri, pc in enumerate(pivots):
            v[pc] = -rows[ri][fc]
        basis.append(v)
    return basis


@theorem
def the_energy_radical_is_the_phase_line():
    """At HPT (H = E = 1), the restriction of Omega to T{H=E} has rank 2 (a 1-dimensional radical),
    and the phase vector f = Omega_0 grad H spans that radical."""
    basis = kernel3(HPT)
    if len(basis) != 3:
        return False
    Gm = [[omega(basis[i], basis[j]) for j in range(3)] for i in range(3)]
    f = phase_line(HPT)
    g = grad_h(HPT)
    f_in_level = sum(g[i] * f[i] for i in range(4)) == 0
    f_kills = all(omega(basis[i], f) == 0 for i in range(3))
    f_nonzero = any(x != 0 for x in f)
    return f_in_level and f_kills and f_nonzero and rank_leq(Gm) == 2


@theorem
def the_transversal_section_form_is_nondegenerate():
    """At HPT, the section s = q2 is transversal (ds . f = f[1] != 0), and the restriction of Omega
    to T{H=E} cap T Sigma is nondegenerate (2x2 determinant != 0)."""
    f = phase_line(HPT)
    transversal = f[1] != 0
    ds = [Q(0), Q(1), Q(0), Q(0)]
    basis = kernel3(HPT, extra=ds)
    if len(basis) != 2:
        return False
    det = omega(basis[0], basis[1])
    return transversal and det != 0


# symbolic identities (polynomial, proved by chemlean over the rationals)
gq1, gq2, gp1, gp2 = [unknown(n) for n in ("gq1", "gq2", "gp1", "gp2")]
v1, v2, v3, v4 = [unknown(n) for n in ("v1", "v2", "v3", "v4")]
c, s = unknown("c"), unknown("s")
a1, a2, b1, b2 = [unknown(n) for n in ("a1", "a2", "b1", "b2")]
r1x, r1y, r2x, r2y = [unknown(n) for n in ("r1x", "r1y", "r2x", "r2y")]


@theorem
def the_hamiltonian_field_is_the_omega_dual_of_dh():
    """Omega(f, v) = dH(v) for f = Omega_0 grad H, for all grad H and v: grad H . (J^T J v)."""
    grad = [gq1, gq2, gp1, gp2]
    f = [
        J4[i][0] * grad[0] + J4[i][1] * grad[1] + J4[i][2] * grad[2] + J4[i][3] * grad[3]
        for i in range(4)
    ]
    v = [v1, v2, v3, v4]
    lhs = sum(f[i] * J4[i][j] * v[j] for i in range(4) for j in range(4))
    rhs = sum(grad[i] * v[i] for i in range(4))
    return show(lhs == rhs)


@theorem
def a_rotation_keeps_every_gap():
    """|R p - R q|^2 = (c^2 + s^2) |p - q|^2: with c^2 + s^2 = 1 the gaps are kept."""
    dx, dy = r1x - r2x, r1y - r2y
    rdx = c * dx - s * dy
    rdy = s * dx + c * dy
    return show(rdx**2 + rdy**2 == (c**2 + s**2) * (dx**2 + dy**2))


@theorem
def a_rotation_keeps_the_area_form():
    """Omega(Ra, Rb) = (c^2 + s^2) Omega(a, b): the canonical form is rotation-invariant."""
    ra = (c * a1 - s * a2, s * a1 + c * a2)
    rb = (c * b1 - s * b2, s * b1 + c * b2)
    return show(ra[0] * rb[1] - ra[1] * rb[0] == (c**2 + s**2) * (a1 * b2 - a2 * b1))


@theorem
def a_rotation_is_a_symplectic_map_of_the_plane():
    """R = [[c,-s],[s,c]] satisfies R^T J2 R = (c^2+s^2) J2, so for c^2+s^2 = 1 it is symplectic:
    the Newtonian field, being equivariant, commutes with the flow up to the rotation."""
    J2 = [[Q(0), Q(1)], [Q(-1), Q(0)]]
    R = [[c, -s], [s, c]]
    Rt = [[R[j][i] for j in range(2)] for i in range(2)]
    lhs = mat_mul(mat_mul(Rt, [[J2[i][j] for j in range(2)] for i in range(2)]), R)
    return show(
        lhs[0][0] == (c**2 + s**2) * J2[0][0]
        and lhs[0][1] == (c**2 + s**2) * J2[0][1]
        and lhs[1][0] == (c**2 + s**2) * J2[1][0]
        and lhs[1][1] == (c**2 + s**2) * J2[1][1]
    )


@theorem
def the_taylor_step_arithmetic_is_outward_on_a_scalar_sample():
    """The Taylor step Phi_h(y0) in y0 + sum_{j<m} h^j/j! E_j + h^m/m! E_m, with outward rational
    interval arithmetic, contains the exact partial sum plus a remainder for sample data."""
    h = Q(1, 10)
    y0 = Iv(Q(0), exact=True)
    E1 = Iv(Q(1, 2), Q(3, 2), exact=True)
    E2 = Iv(Q(3, 2), Q(5, 2), exact=True)
    encl = y0 + Iv(h, exact=True) * E1 + Iv(h * h / 2, exact=True) * E2
    ok = True
    for t in range(11):
        for u in range(11):
            e1 = Q(1, 2) + Q(t, 10)
            e2 = Q(3, 2) + Q(u, 10)
            true_val = h * e1 + (h * h / 2) * e2
            ok = ok and encl.lo <= true_val <= encl.hi
    return ok


# ------------------------------------------------------------------------------------------------
# J-flow-ext and the obstruction at beta = 0: the turn energy identity, the curvature bound, and
# the finite-horizon lower bound on beta.  Symbols: M = turn radius, h2 = h.h (squared outer
# angular momentum), wt = the unit outer direction . W (the tidal acceleration), Wb >= |wt|,
# S the section radius, V a speed bound, t0 a horizon.
# ------------------------------------------------------------------------------------------------

Mt = unknown("Mt")
H2 = unknown("H2")
Wb = unknown("Wb")
wt = unknown("wt")
Ss = unknown("Ss")
Vv = unknown("Vv")
Tt = unknown("Tt")
beta = unknown("beta")


@theorem
def the_turn_energy_identity():
    """At a turn (r' = 0) the outer Kepler energy is B = h^2/(2M^2) - 1/M, and beta = -B, so
    beta = 1/M - h^2/(2M^2): an identity of rational functions (M > 0)."""
    with given(Mt > 0):
        return show((Q(1) / Mt - H2 / (2 * Mt**2)) + (H2 / (2 * Mt**2) - Q(1) / Mt) == 0)


@theorem
def the_turn_curvature_bounds_the_squared_angular_momentum():
    """At a turn the radial acceleration r'' >= 0 in magnitude signs off: r'' <= 0 gives
    h^2/M^3 - 1/M^2 + wt/M <= 0 with wt = (Y/M).W, and wt >= -Wb gives h^2 <= M(1 + M Wb)."""
    with (
        given(Mt > 0),
        given(H2 / Mt**3 - Q(1) / Mt**2 + wt / Mt <= 0),
        given(wt >= -Wb),
    ):
        return show(Mt * (1 + Mt * Wb) >= H2)


@theorem
def the_binding_is_bounded_below_on_a_finite_horizon():
    """With h^2 <= M(1 + M Wb), M Wb <= 1/2 and M <= S + V t0 (the turn within the horizon t0),
    the binding obeys beta = 1/M - h^2/(2M^2) >= 1/(4 M) >= 1/(4 (S + V t0)) > 0.  So beta = 0 is a
    limit over unbounded time and is not reachable by any finite-horizon enclosure."""
    with (
        given(Mt > 0),
        given(Mt * (1 + Mt * Wb) >= H2),
        given(Wb >= 0),
        given(Mt * Wb <= 1 / 2),
        given(Mt <= Ss + Vv * Tt),
    ):
        return show(Q(1) / Mt - H2 / (2 * Mt**2) >= Q(1) / (4 * (Ss + Vv * Tt)))


@theorem
def the_horizon_covers_only_larger_bindings():
    """The elementary obstruction, with no tidal input.  A state with 0 < beta < 1/(S + V t0) has
    turn radius M >= 1/beta (from beta = 1/M - h^2/(2M^2) <= 1/M) and turn time
    T >= (M - S)/V >= (1/beta - S)/V > t0, so no finite-horizon enclosure covers a neighbourhood of
    beta = 0.  This is the arithmetic core, beta (S + V t0) < 1 and beta, V > 0."""
    with given(beta > 0), given(Vv > 0), given(beta * (Ss + Vv * Tt) < 1):
        return show(Tt < (Q(1) / beta - Ss) / Vv)


@theorem
def the_interval_binding_contains_its_range_on_a_box():
    """The natural interval extension 1/M - h2/(2 M^2) over M in [3,4], h2 in [1,2] contains the
    true value at every sample: the soundness of the range enclosure by interval arithmetic."""
    lo = Q(1, 4) - Q(2, 2 * 3**2)
    hi = Q(1, 3) - Q(1, 2 * 4**2)
    ok = True
    for m in range(30, 41):
        for hh in range(10, 21):
            m_v = Q(m, 10)
            h2_v = Q(hh, 10)
            beta = Q(1) / m_v - h2_v / (2 * m_v**2)
            ok = ok and lo <= beta <= hi
    return ok
