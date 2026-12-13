"""Rational interval boxes for the binding covector of note 39 (leaf r2-g8-o-lam-boxes, node O3).

Joins by reading (no program checks them; all are listed in r2-g8-o-lam-boxes.md):
  1. H-C: the explicit constant C of note 39 estimate 1 (named sorry `H_C_the_explicit_constant`).
     The sibling leaf r2-g8-o-n39-explicit-const supplies C in its own weighted norm; the chart constant is C*kappa (see the .md).
  2. H-chart: an explicit chart (gamma, chi) with interval-computable Jacobian, in which C holds
     (named sorry `H_chart_an_explicit_chart_for_which_C_holds`).
  3. J3: the form Omega is nondegenerate on the fixed-E section (note 143 section 2), and
     beta is invariant under rotations (named sorries).
  4. The natural interval extension contains the range (Moore). Textbook, named sorry.
The 4-dimensional "chart", H, f, beta and DP below are MADE UP. They test the arithmetic and the
refusals. They say nothing about the real flow. Fractions only: no float is used.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


class Iv:
    """Closed interval with exact rational ends."""

    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo, self.hi = Q(lo), Q(hi)

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __mul__(self, o):
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def mag(self):
        return max(abs(self.lo), abs(self.hi))

    def mig(self):
        return Q(0) if self.lo <= 0 <= self.hi else min(abs(self.lo), abs(self.hi))

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0

    def inverse(self):
        assert self.excludes_zero()
        return Iv(1 / self.hi, 1 / self.lo)

    def contains(self, x):
        return self.lo <= x <= self.hi


ZERO = Iv(0)


def widen(x, eps):
    return Iv(x - eps, x + eps)


def isum(terms):
    t = ZERO
    for u in terms:
        t = t + u
    return t


# ---------- exact rational linear algebra (for the approximate inverse, and for the toy truth) ----------
def solve_exact(A, b):
    """Gauss on Fractions. A is n x n, b a list. Returns x with A x = b."""
    n = len(A)
    M = [[Q(A[i][j]) for j in range(n)] + [Q(b[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [v / piv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                k = M[r][c]
                M[r] = [M[r][j] - k * M[c][j] for j in range(n + 1)]
    return [M[i][n] for i in range(n)]


def inverse_exact(A):
    n = len(A)
    cols = [solve_exact(A, [1 if i == j else 0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def midpoint(m):
    return [[(x.lo + x.hi) / 2 for x in row] for row in m]


def transpose(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]


REFINE = 6


# ---------- the verified solve (Neumaier / Rump style; proof in the md, section 4) ----------
def verified_solve(Mint, bint):
    """Return an interval vector containing M^-1 b for every M in Mint, b in bint; None if no proof.

    R is the exact inverse of the midpoint matrix. E = I - R M (interval matrix). alpha_i = sum_j mag E_ij.
    If max alpha < 1: every M is nonsingular and x = R b + E x lies in R b + [-alpha_i rho, alpha_i rho],
    rho = max_i mag(R b)_i / (1 - max alpha). Then REFINE times: x <- (R b + E x) meet x.
    """
    n = len(Mint)
    R = inverse_exact(midpoint(Mint))
    Rm = [Iv(R[i][j]) for i in range(n) for j in range(n)]
    Rm = [Rm[i * n : (i + 1) * n] for i in range(n)]
    E = [
        [Iv(1 if i == j else 0) - isum([Rm[i][k] * Mint[k][j] for k in range(n)]) for j in range(n)]
        for i in range(n)
    ]
    alpha = [sum((e.mag() for e in row), Q(0)) for row in E]
    if max(alpha) >= 1:
        return None
    Rb = [isum([Rm[i][k] * bint[k] for k in range(n)]) for i in range(n)]
    rho = max(v.mag() for v in Rb) / (1 - max(alpha))
    x = [Rb[i] + Iv(-alpha[i] * rho, alpha[i] * rho) for i in range(n)]
    for _ in range(
        REFINE
    ):  # x = R b + E x for the true x, so x_new = (R b + E x) meet x is still a box around it
        y = [Rb[i] + isum([E[i][j] * x[j] for j in range(n)]) for i in range(n)]
        lo = [max(x[i].lo, y[i].lo) for i in range(n)]
        hi = [min(x[i].hi, y[i].hi) for i in range(n)]
        if any(
            lo[i] > hi[i] for i in range(n)
        ):  # cannot happen if the lemma is right; refuse rather than guess
            return None
        x = [Iv(lo[i], hi[i]) for i in range(n)]
    return x


# ---------- the procedure LAMBOX (md section 3) ----------
def inv_sqrt_upper(S, k=1000):
    """A rational r >= S^(-1/2). m = isqrt(floor(S k^2)) satisfies m^2 <= S k^2, so r = k/m has r^2 S >= 1."""
    m = isqrt(int(S * k * k))
    assert m >= 1
    return Q(k, m)


def lam_chart(box, ix, C, S, S0, domain):
    """Step 1. Chart covector enclosure d(beta) in d(1 - x^2/2) + [-eps, eps]^N. None if refused."""
    if S < S0:
        return None
    if not all(d.lo <= b.lo and b.hi <= d.hi for b, d in zip(box, domain)):
        return None
    eps = C * inv_sqrt_upper(S)
    out = []
    for j, b in enumerate(box):
        main = -b if j == ix else ZERO
        out.append(main + Iv(-eps, eps))
    if not out[ix].excludes_zero():  # x lower bound must beat eps: else d(beta) may vanish on T S_E
        return None
    return out


def lam_cartesian(Gplus, ell):
    """Step 3. lambda G+ = [ell, 0] as an interval row. Row solve = column solve with the transpose."""
    rhs = list(ell) + [ZERO]
    return verified_solve(transpose(Gplus), rhs)


def phase_vector_box(lam, J, f, ds):
    """Step 4 and 5. a = pi(X), X = J lambda, pi = I - f ds/(ds.f), scaled by 1 / max_j |a_j|. None if refused."""
    n = len(lam)
    X = [isum([Iv(J[i][k]) * lam[k] for k in range(n)]) for i in range(n)]
    dsf = isum([Iv(ds[i]) * f[i] for i in range(n)])
    if not dsf.excludes_zero():
        return None
    c = isum([Iv(ds[i]) * X[i] for i in range(n)]) * dsf.inverse()
    a = [X[i] - f[i] * c for i in range(n)]
    N = Iv(max(v.mig() for v in a), max(v.mag() for v in a))
    if N.lo <= 0:
        return None
    return [v * N.inverse() for v in a]


def lam_boxes(box, ix, C, S, S0, domain, Gplus, J, f, ds):
    """Whole procedure on one chart box. Returns (Lam, A) or None. Never guesses."""
    ell = lam_chart(box, ix, C, S, S0, domain)
    if ell is None:
        return None
    lam = lam_cartesian(Gplus, ell)
    if lam is None:
        return None
    a = phase_vector_box(lam, J, f, ds)
    if a is None:
        return None
    return lam, a


def pairing(lam, m, a):
    total = ZERO
    for i, li in enumerate(lam):
        for j, aj in enumerate(a):
            total = total + li * m[i][j] * aj
    return total


# ---------- a made-up 4-dimensional instance (chart c = (E, x, theta), section q1 = S) ----------
J4 = [
    [0, 0, 1, 0],
    [0, 0, 0, 1],
    [-1, 0, 0, 0],
    [0, -1, 0, 0],
]  # X = J4 lambda: Omega(X, v) = lambda v
DS = [1, 0, 0, 0]
S_TOY, S0_TOY, C_TOY = Q(10**4), Q(10**3), Q(3)
KAPPA = Q(
    1, 100
)  # beta = 1 - c2^2/2 + KAPPA c1 c3: the error gradient is at most 2 KAPPA = 1/50 < eps = 3/100
DOMAIN = [Iv(0, 5), Iv(Q(1, 2), 5), Iv(-2, 2)]
BOX_IN = [Iv(1, Q(11, 10)), Iv(1, Q(11, 10)), Iv(Q(-1, 20), Q(1, 20))]
BOX_OUT = [Iv(Q(3, 2), Q(8, 5)), Iv(Q(6, 5), Q(13, 10)), Iv(0, Q(1, 10))]
X_INDEX = 1


def gplus_point(c):
    """[D gamma | f] at a point; gamma(c) = (S, c1 - c2 + c3^2, c2, c3), H = q2 + p1 - p2^2, f = (h_p, -h_q)."""
    c1, c2, c3 = c
    return [[0, 0, 0, 1], [1, -1, 2 * c3, -2 * c3], [0, 1, 0, 0], [0, 0, 1, -1]]


def gplus_box(box):
    c3 = box[2]
    two = Iv(2)
    return [
        [ZERO, ZERO, ZERO, Iv(1)],
        [Iv(1), Iv(-1), two * c3, -(two * c3)],
        [ZERO, Iv(1), ZERO, ZERO],
        [ZERO, ZERO, Iv(1), Iv(-1)],
    ]


def f_point(c):
    return [Q(1), -2 * c[2], Q(0), Q(-1)]


def f_box(box):
    return [Iv(1), -(Iv(2) * box[2]), ZERO, Iv(-1)]


def true_lam_chart(c):
    """beta = 1 - c2^2/2 + KAPPA c1 c3: its chart gradient."""
    return [KAPPA * c[2], -c[1], KAPPA * c[0]]


def true_lam_cart(c):
    G = gplus_point(c)
    return solve_exact(transpose(G), true_lam_chart(c) + [Q(0)])


def true_a(c):
    lam = true_lam_cart(c)
    X = [sum(Q(J4[i][k]) * lam[k] for k in range(4)) for i in range(4)]
    f = f_point(c)
    dsf = sum(Q(DS[i]) * f[i] for i in range(4))
    k = sum(Q(DS[i]) * X[i] for i in range(4)) / dsf
    a = [X[i] - f[i] * k for i in range(4)]
    n = max(abs(v) for v in a)
    return [v / n for v in a], lam


def samples(box):
    pts = lambda b: [b.lo, (b.lo + b.hi) / 2, b.hi]  # noqa: E731
    return [(p, q, r) for p in pts(box[0]) for q in pts(box[1]) for r in pts(box[2])]


def omega(u, v):
    return sum(
        u[i] * sum(Q(J4[i][k]) * v[k] for k in range(4)) for i in range(4)
    )  # u^T Omega0 v, Omega0 = J4


RES_IN = lam_boxes(
    BOX_IN, X_INDEX, C_TOY, S_TOY, S0_TOY, DOMAIN, gplus_box(BOX_IN), J4, f_box(BOX_IN), DS
)
RES_OUT = lam_boxes(
    BOX_OUT, X_INDEX, C_TOY, S_TOY, S0_TOY, DOMAIN, gplus_box(BOX_OUT), J4, f_box(BOX_OUT), DS
)
DP_TOY = [
    [Q(v) for v in row] for row in [[1, 0, 1, 0], [0, 1, 0, 2], [2, 1, 3, 2], [1, 3, 1, 7]]
]  # = S2 S1 of o4: symplectic


# ---------- theorems on the toy: the procedure, its soundness on samples, its refusals ----------
@theorem
def the_inverse_root_bound_is_an_upper_bound():
    # m^2 <= floor(S k^2) <= S k^2, so r = k/m has r^2 S >= 1: r >= S^(-1/2). Hand proof; spot check here.
    return all(
        inv_sqrt_upper(S) ** 2 * S >= 1
        for S in [Q(1), Q(7, 3), Q(10), Q(1234, 5), Q(10**4), Q(10**6 + 1)]
    )


@theorem
def the_toy_boxes_are_produced():
    return RES_IN is not None and RES_OUT is not None


@theorem
def the_chart_covector_contains_the_true_gradient():
    ell = lam_chart(BOX_IN, X_INDEX, C_TOY, S_TOY, S0_TOY, DOMAIN)
    return ell is not None and all(
        all(ell[j].contains(true_lam_chart(c)[j]) for j in range(3)) for c in samples(BOX_IN)
    )


@theorem
def the_cartesian_covector_box_contains_the_true_covector():
    lam, _ = RES_IN
    return all(all(lam[j].contains(true_lam_cart(c)[j]) for j in range(4)) for c in samples(BOX_IN))


@theorem
def the_covector_kills_the_flow_direction_exactly():
    # lambda f = 0 by construction (the last row of G+ is f): exact at every sample.
    return all(
        sum(true_lam_cart(c)[i] * f_point(c)[i] for i in range(4)) == 0 for c in samples(BOX_IN)
    )


@theorem
def the_phase_vector_box_contains_the_scaled_true_phase_vector():
    _, A = RES_IN
    return all(all(A[j].contains(true_a(c)[0][j]) for j in range(4)) for c in samples(BOX_IN))


@theorem
def the_true_phase_vector_is_in_the_section_the_energy_level_and_the_binding_level():
    # ds a = 0, dH a = 0 with grad H = (0, 1, 1, -2 p2), lambda a = 0: exact at every sample.
    ok = True
    for c in samples(BOX_IN):
        a, lam = true_a(c)
        gradH = [Q(0), Q(1), Q(1), -2 * c[2]]
        ok = (
            ok
            and a[0] == 0
            and sum(gradH[i] * a[i] for i in range(4)) == 0
            and sum(lam[i] * a[i] for i in range(4)) == 0
        )
    return ok


@theorem
def the_true_phase_vector_is_the_form_dual_of_the_covector_on_the_energy_section():
    # Omega(a, v) = lambda v for v in T S_E = span(d gamma/dc2, d gamma/dc3): exact at every sample.
    ok = True
    for c in samples(BOX_IN):
        lam = true_lam_cart(c)
        f = f_point(c)
        Xr = [sum(Q(J4[i][k]) * lam[k] for k in range(4)) for i in range(4)]
        k = sum(Q(DS[i]) * Xr[i] for i in range(4)) / sum(Q(DS[i]) * f[i] for i in range(4))
        araw = [Xr[i] - f[i] * k for i in range(4)]  # unscaled pi(X)
        G = gplus_point(c)
        for col in (1, 2):
            v = [Q(G[i][col]) for i in range(4)]
            ok = ok and omega(araw, v) == sum(lam[i] * v[i] for i in range(4))
    return ok


@theorem
def the_sign_pair_encloses_the_true_pairing_and_excludes_zero():
    lam_o, _ = RES_OUT
    _, A_i = RES_IN
    iv = pairing(lam_o, [[Iv(DP_TOY[i][j]) for j in range(4)] for i in range(4)], A_i)
    ok = iv.excludes_zero()
    for ci in samples(BOX_IN):
        a, _ = true_a(ci)
        for co in samples(BOX_OUT):
            lo_true = true_lam_cart(co)
            val = sum(lo_true[i] * sum(DP_TOY[i][j] * a[j] for j in range(4)) for i in range(4))
            ok = ok and iv.contains(val) and val != 0
    return ok


@theorem
def a_large_constant_is_refused_because_the_x_component_reaches_zero():
    # C r_S = 20 * 1/100 = 1/5; x_lo = 1 > 1/5 passes, but C = 120 gives eps = 6/5 > x_lo: refuse.
    return lam_chart(BOX_IN, X_INDEX, Q(120), S_TOY, S0_TOY, DOMAIN) is None


@theorem
def a_small_S_is_refused():
    return lam_chart(BOX_IN, X_INDEX, C_TOY, Q(10), S0_TOY, DOMAIN) is None


@theorem
def a_box_outside_the_domain_of_the_constant_is_refused():
    big = [Iv(0, 9), BOX_IN[1], BOX_IN[2]]
    return lam_chart(big, X_INDEX, C_TOY, S_TOY, S0_TOY, DOMAIN) is None


@theorem
def a_box_too_wide_for_the_inverse_is_refused_not_guessed():
    wide = [
        Iv(1, 2),
        Iv(1, Q(3, 2)),
        Iv(-2, 2),
    ]  # c3 in [-2, 2]: the interval matrix G+ is no longer provably invertible
    return lam_cartesian(gplus_box(wide), [Iv(0), Iv(-1), Iv(0)]) is None


@theorem
def a_flow_not_transverse_to_the_section_is_refused():
    f0 = [Iv(-1, 1), Iv(0), Iv(0), Iv(-1)]
    lam = [Iv(1), Iv(1), Iv(1), Iv(1)]
    return phase_vector_box(lam, J4, f0, DS) is None


@theorem
def the_verified_solve_contains_every_exact_solution_of_a_perturbed_system():
    M0 = [[Q(3), Q(1)], [Q(1), Q(2)]]
    Mi = [[widen(x, Q(1, 20)) for x in row] for row in M0]
    bi = [widen(Q(1), Q(1, 10)), widen(Q(-1), Q(1, 10))]
    out = verified_solve(Mi, bi)
    ok = out is not None
    for da in (-1, 0, 1):
        for db in (-1, 1):
            M = [
                [M0[0][0] + da * Q(1, 20), M0[0][1] + db * Q(1, 20)],
                [M0[1][0] - da * Q(1, 20), M0[1][1] + da * Q(1, 20)],
            ]
            for b0 in (Q(9, 10), Q(11, 10)):
                x = solve_exact(M, [b0, Q(-1) + db * Q(1, 10)])
                ok = ok and all(out[i].contains(x[i]) for i in range(2))
    return ok


@theorem
def a_singular_member_stops_the_verified_solve():
    Mi = [[Iv(1, 3), Iv(1)], [Iv(1), Iv(1, 3)]]  # contains [[1,1],[1,1]], singular
    return verified_solve(Mi, [Iv(1), Iv(1)]) is None


# ---------- identities of the hand proof, symbolic in dimension 4 (n = 2) ----------
l1, l2, l3, l4 = [unknown(n) for n in ("l1", "l2", "l3", "l4")]
h1, h2, h3, h4 = [unknown(n) for n in ("h1", "h2", "h3", "h4")]
s1, s2, s3, s4 = [unknown(n) for n in ("s1", "s2", "s3", "s4")]
v1, v2, v3, v4 = [unknown(n) for n in ("v1", "v2", "v3", "v4")]
LAM, HH, SG, VV = [l1, l2, l3, l4], [h1, h2, h3, h4], [s1, s2, s3, s4], [v1, v2, v3, v4]
XB = [l3, l4, -l1, -l2]  # X = J4 lambda, the field with Omega(X, .) = lambda
FF = [h3, h4, -h1, -h2]  # f = J4 grad H
OM = lambda u, w: u[0] * w[2] + u[1] * w[3] - u[2] * w[0] - u[3] * w[1]  # noqa: E731  u^T Omega0 w
dotp = lambda p, q: sum(a * b for a, b in zip(p, q))  # noqa: E731
NN = dotp(SG, FF)  # ds . f
PIX = [NN * XB[i] - dotp(SG, XB) * FF[i] for i in range(4)]  # N * pi(X)


@theorem
def the_field_of_a_covector_has_that_covector_as_its_form_dual():
    return show(OM(XB, VV) == dotp(LAM, VV)) and show(OM(FF, VV) == dotp(HH, VV))


@theorem
def a_hamiltonian_field_of_a_function_does_not_change_that_function():
    return show(dotp(LAM, XB) == 0)


@theorem
def the_field_of_beta_changes_the_energy_by_minus_beta_along_the_flow():
    return show(dotp(HH, XB) == -dotp(LAM, FF))


@theorem
def the_projected_field_stays_on_the_binding_level_when_lambda_kills_the_flow():
    # N lambda(pi X) = -(ds X)(lambda f): zero when lambda f = 0.
    return show(dotp(LAM, PIX) == -dotp(SG, XB) * dotp(LAM, FF))


@theorem
def the_projected_field_is_in_the_energy_level_when_lambda_kills_the_flow():
    # h . f = 0 identically and h . X = -lambda . f, so h . (N pi X) = -N lambda . f.
    return show(dotp(HH, PIX) == -NN * dotp(LAM, FF))


@theorem
def the_projected_field_is_in_the_section():
    return show(dotp(SG, PIX) == 0)


@theorem
def the_projected_field_has_form_pairing_with_every_vector_of_the_energy_section():
    # N Omega(pi X, v) = N lambda v - (ds X) (grad H . v): equals N lambda v when grad H . v = 0.
    return show(OM(PIX, VV) == NN * dotp(LAM, VV) - dotp(SG, XB) * dotp(HH, VV))


# ---------- unshown steps, each named ----------
@theorem
def H_C_the_explicit_constant():
    return sorry(
        "Hypothesis H-C: for S >= S0 and chart points in the compact domain D, the gradient of"
        " beta - (1 - x^2/2) in the chart (E, x, w, theta) has Euclidean norm at most C S^(-1/2)."
        " This is note 39 estimate 1 with its constant. The leaf r2-g8-o-n39-explicit-const should supply"
        " (C, S0, D); its norm is not the chart's: use C*kappa"
    )


@theorem
def H_chart_an_explicit_chart_for_which_C_holds():
    return sorry(
        "Hypothesis H-chart: gamma (chart to Cartesian section states) and chi (Cartesian to chart)"
        " are interval-evaluable, chi o gamma = id, E is a chart coordinate, x is the radial-speed"
        " coordinate, and C is a constant for THIS chart. Note 39 builds the phase theta from a disk"
        " transverse to the Kepler field; one explicit disk must be chosen"
    )


@theorem
def J3_the_form_is_nondegenerate_on_the_fixed_energy_section():
    return sorry(
        "note 143 section 2, by hand: the section form is nondegenerate; not rechecked in dimension 8"
    )


@theorem
def beta_is_invariant_under_rotation_and_its_extension_by_the_flow_is_smooth():
    return sorry(
        "beta is built from the flow, the energy and the gaps (o4 section 4), so it is rotation"
        " invariant; its extension along the flow near the section is C^1 by transversality. Hand, by reading"
    )


@theorem
def the_natural_interval_extension_contains_the_range():
    return sorry(
        "Moore's inclusion theorem for the operations used here (sum, difference, product, inverse of an"
        " interval excluding 0, composition); textbook, no book opened; each operation is a one-line case check"
    )
