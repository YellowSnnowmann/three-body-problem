"""Finite exact check of the passage hypothesis of note 143 (leaf o4 of LEAF_B.md, node O3).

Joins by reading (no program checks them; all are in o4-derivative-or-sign-test-checkable.md):
  1. The validated flow tube, the event time and the variational enclosure of the real
     three-body flow on P_i are NOT computed here. They are the named sorry
     `the_flow_tube_and_variational_enclosure_are_sound`. The numbers below are a toy.
  2. The covector box for d(beta) at the two section states is the named sorry
     `the_binding_covector_box_is_certified` (explicit constants of note 39 estimate 1).
  3. The symplectic duality of note 143 section 2 is read, not rechecked in dimension n.
     Here only its two-dimensional algebra is a theorem.
  4. The toy "passage" below is a made-up symplectic matrix. It is a test of the checker
     arithmetic and of the isometry invariance. It says nothing about the real flow.
No outside source was read. Fractions only: no float is used, so nothing here is a float guess.
"""

from fractions import Fraction as Q

from chemlean import *


class Iv:
    """Closed interval with exact rational ends."""

    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        assert lo <= hi
        self.lo, self.hi = Q(lo), Q(hi)

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __mul__(self, o):
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0

    def contains(self, x):
        return self.lo <= x <= self.hi


def pairing(lam, m, a):
    """Interval enclosure of lam . m . a, with every entry an Iv."""
    total = Iv(0)
    for i, li in enumerate(lam):
        for j, aj in enumerate(a):
            total = total + li * m[i][j] * aj
    return total


def certify(cert, d):
    """The finite check of the md, section 3. True means every condition holds strictly."""
    gaps_clear = all(g.lo > d for g in cert["gap_lower_bounds"])
    peri_clear = cert["pericentre"].lo > d
    transverse = cert["flow_speed_through_section"].excludes_zero()
    nonzero = pairing(cert["lambda_out"], cert["dP"], cert["a_in"]).excludes_zero()
    return gaps_clear and peri_clear and transverse and nonzero


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_vec(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


def vec_mat(w, A):
    return [sum(w[k] * A[k][j] for k in range(len(w))) for j in range(len(A[0]))]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def widen(x, eps):
    return Iv(x - eps, x + eps)


# --- A made-up exact symplectic 4x4 matrix (a shear composed with a rotation of the p-plane). ---
J4 = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
S1 = [[1, 0, 0, 0], [0, 1, 0, 0], [2, 1, 1, 0], [1, 3, 0, 1]]  # p += K q with K symmetric
S2 = [[1, 0, 1, 0], [0, 1, 0, 2], [0, 0, 1, 0], [0, 0, 0, 1]]  # q += K p with K symmetric
M = mat_mul(S2, S1)
lam_out = [Q(1), Q(-2), Q(0), Q(1, 3)]  # a made-up covector for d(beta_out)
a_in = [Q(0), Q(1), Q(1, 2), Q(0)]  # a made-up characteristic direction

R2 = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]  # exact rotation, 3-4-5
Z2 = [[Q(0), Q(0)], [Q(0), Q(0)]]
R4 = [[R2[0][0], R2[0][1], 0, 0], [R2[1][0], R2[1][1], 0, 0], [0, 0, R2[0][0], R2[0][1]], [0, 0, R2[1][0], R2[1][1]]]
R4inv = [[R4[j][i] for j in range(4)] for i in range(4)]  # transpose = inverse


def conj(Mx, i):
    """R^i M R^-i, the passage between the i-th images of the edges."""
    out = Mx
    for _ in range(i):
        out = mat_mul(mat_mul(R4, out), R4inv)
    return out


def rot_vec(v, i):
    for _ in range(i):
        v = mat_vec(R4, v)
    return v


def rot_cov(w, i):
    for _ in range(i):
        w = vec_mat(w, R4inv)
    return w


def omega(u, v):
    return dot(u, mat_vec(J4, v))


def toy_cert(Mx, lam, a, eps):
    return {
        "gap_lower_bounds": [Iv(Q(3, 2), Q(5, 2)), Iv(Q(11, 10), Q(2)), Iv(Q(7, 5), Q(3))],
        "pericentre": Iv(Q(6, 5), Q(7, 5)),
        "flow_speed_through_section": Iv(Q(1, 2), Q(3, 2)),
        "dP": [[widen(Mx[i][j], eps) for j in range(4)] for i in range(4)],
        "lambda_out": [widen(x, eps) for x in lam],
        "a_in": [widen(x, eps) for x in a],
    }


pair_exact = dot(lam_out, mat_vec(M, a_in))


@theorem
def the_toy_matrix_is_symplectic_so_the_duality_has_content():
    return mat_mul(mat_mul([[M[j][i] for j in range(4)] for i in range(4)], J4), M) == J4


@theorem
def the_toy_certificate_passes_with_floor_one():
    return certify(toy_cert(M, lam_out, a_in, Q(1, 100)), Q(1)) is True


@theorem
def the_enclosure_contains_the_exact_pairing():
    iv = pairing(toy_cert(M, lam_out, a_in, Q(1, 100))["lambda_out"], toy_cert(M, lam_out, a_in, Q(1, 100))["dP"], toy_cert(M, lam_out, a_in, Q(1, 100))["a_in"])
    return iv.contains(pair_exact) and pair_exact != 0


@theorem
def a_floor_above_the_smallest_gap_bound_is_refused():
    # gap bound 11/10 is not strictly above d = 11/10: the check must say no.
    return certify(toy_cert(M, lam_out, a_in, Q(1, 100)), Q(11, 10)) is False


@theorem
def a_pairing_interval_through_zero_is_refused():
    # a huge width cannot prove a sign: the check must say no, never guess.
    return certify(toy_cert(M, lam_out, a_in, Q(5)), Q(1)) is False


@theorem
def a_tangent_pair_is_refused_even_with_tiny_width():
    # a_in chosen with lam . M . a = 0 exactly: the sign test cannot pass.
    a0 = [Q(0), Q(0), Q(0), Q(0)]
    mva = mat_vec(M, [Q(1), Q(0), Q(0), Q(0)])
    # build a with lam.M.a = 0 : take a = (x, 0, 0, 0) shifted along a second axis
    w = vec_mat(lam_out, M)
    a_tan = [w[1], -w[0], Q(0), Q(0)]
    assert dot(w, a_tan) == 0 and a0 and mva
    return certify(toy_cert(M, lam_out, a_tan, Q(1, 10**6)), Q(1)) is False


@theorem
def one_check_serves_all_powers_of_the_rotation():
    # Same exact pairing for R^i M R^-i, lam R^-i, R^i a: i = 0..8, no interval widening here.
    return all(dot(rot_cov(lam_out, i), mat_vec(conj(M, i), rot_vec(a_in, i))) == pair_exact for i in range(9))


@theorem
def the_rotated_passage_is_still_symplectic():
    return all(mat_mul(mat_mul([[conj(M, i)[b][c] for b in range(4)] for c in range(4)], J4), conj(M, i)) == J4 for i in range(5))


# --- Scalar identities (polynomial, proved by chemlean) ---
x1, x2, y1, y2, c, s = [unknown(n) for n in ("x1", "x2", "y1", "y2", "c", "s")]
m11, m12, m21, m22 = [unknown(n) for n in ("m11", "m12", "m21", "m22")]
a1, a2, b1, b2 = [unknown(n) for n in ("a1", "a2", "b1", "b2")]


@theorem
def a_rotation_keeps_every_gap():
    # |R r|^2 = (c^2 + s^2) |r|^2: with c^2 + s^2 = 1 the gaps, hence the clearance, are unchanged.
    return show((c * x1 - s * x2) ** 2 + (s * x1 + c * x2) ** 2 == (c**2 + s**2) * (x1**2 + x2**2))


@theorem
def a_rotation_keeps_the_angular_momentum():
    # (R r) x (R v) = (c^2 + s^2) r x v.
    rx, ry = c * x1 - s * x2, s * x1 + c * x2
    vx, vy = c * y1 - s * y2, s * y1 + c * y2
    return show(rx * vy - ry * vx == (c**2 + s**2) * (x1 * y2 - x2 * y1))


@theorem
def the_form_is_invariant_under_a_rotation_of_the_plane():
    # Omega(Ra, Rb) = (c^2 + s^2) Omega(a, b) for the area form of one degree of freedom.
    ra = (c * a1 - s * a2, s * a1 + c * a2)
    rb = (c * b1 - s * b2, s * b1 + c * b2)
    return show(ra[0] * rb[1] - ra[1] * rb[0] == (c**2 + s**2) * (a1 * b2 - a2 * b1))


@theorem
def duality_in_one_degree_of_freedom():
    # Omega(M a, b) = Omega(a, adj(M) b) for every 2x2 M; adj(M) = M^-1 when det M = 1.
    ma = (m11 * a1 + m12 * a2, m21 * a1 + m22 * a2)
    adjb = (m22 * b1 - m12 * b2, -m21 * b1 + m11 * b2)
    return show(ma[0] * b2 - ma[1] * b1 == a1 * adjb[1] - a2 * adjb[0])


@theorem
def the_flow_tube_and_variational_enclosure_are_sound():
    return sorry(
        "validated integration of the three-body flow and its variational equation on P_i by"
        " Picard-Lindelof or Taylor models with outward-rounded rational interval arithmetic,"
        " event time by interval Newton; the md states it (section 3, items T1-T4) and proves the"
        " enclosure logic by hand; no program here runs the real flow"
    )


@theorem
def the_binding_covector_box_is_certified():
    return sorry(
        "an explicit-constant form of note 39 estimate 1: d(beta) at a section state lies in a"
        " rational box around d(1 - x^2/2); the constants of O(S^(-1/2)) are not in notes 38/39"
    )


@theorem
def the_duality_in_dimension_n_is_note_143_section_2():
    return sorry("kernel of the form on the hypersurface beta = 0 is the phase line; note 143 section 2, by hand")
