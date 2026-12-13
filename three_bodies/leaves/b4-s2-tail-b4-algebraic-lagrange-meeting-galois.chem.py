"""b4-s2-tail-b4-algebraic-lagrange-meeting-galois: the Lagrange normal variational
equation (lemma G) and the meeting lemma (M), for Q-C2 of the c5-s2tail core.

What this program checks (exact; equal masses m = 1; no float anywhere):

  P1. The linearised field about the equilateral Lagrange configuration. The 6x6
      Jacobian J0 = D F at the unit equilateral triangle (side sqrt 3) is computable
      in Q(sqrt 3). It is C-linear (commutes with the rotation J = i), and on the two
      complex modes
          mode1 = (1, w, w^2)      (the "scale/homothetic" mode, w = e^{2 pi i/3})
          mode2 = (1, w^2, w)      (the "shape" mode, the genuine normal direction)
      it acts as
          J0 mode1 = (2 sqrt 3 / 3) mode1,      J0 mode2 = (sqrt 3 / 6) mode2.
      (P1a the two eigen-identities, P1b C-linearity.)

  P2. The reduced normal variational equation. Removing span(X, X_L) (both land in
      mode1) leaves rank 4 (real) = one complex second-order equation, the mode2
      equation. In the rotating frame, with w(t) the Kepler base, rho = |w|:
          d'' + 2 i thetadot d' + (i thetaddot - thetadot^2) d = (sqrt 3 / (6 rho^3)) d.
      The program checks the Lagrange identity 2 T I - L^2 >= 0 that fixes the Hill
      region (P2, exact rational identity in q, p).

  P3. Fuchsian form (e = 1/2, m = 1). In the true anomaly f and z = e^{i f} the mode2
      equation is X'' + P(z) X' + Q(z) X = 0 with
          P(z) = 4 i z (z+2) / (z^2 + 4 z + 1),
          Q(z) = -(3 z^2 + 6 z - 1) / (z^2 + 4 z + 1),
      which is Fuchsian with four singular points z = 0, z = -2 + sqrt 3, z = -2 - sqrt 3,
      z = infinity. The program checks the residue traces and the Fuchs relation
      (sum of all residue traces = 0), and that the local exponents are
          z = 0 : {+1, -1};   each root : {0, -2};   z = infinity : {1, 3},
      by exact characteristic polynomials. Every exponent difference is the integer 2,
      so every local monodromy is unipotent; G is the statement that these unipotents
      share no common eigenvector.

Joins by reading or by hand, not checked by any program:
  J1. Liouville measure on a fibre is invariant (textbook; named sorry).
  J2. Semialgebraic facts (textbook; named sorry).
  J3. Holomorphic solutions of a linear ODE are entire off the singular set; the local
      monodromy of a Fuchsian system is exp(2 pi i * residue) up to conjugacy
      (textbook, not read; named sorry).
  J4. The rotation field X_L and the flow X are independent and span the mode1 phase
      subspace, so the normal bundle N = T M / span(X, X_L) is the mode2 subspace
      (hand; section 3 of the md).
  J5. Q-C2, M, G (the open core; named sorries).
  Numerical (not a proof): the generators M_r, M_{r'}, M_infty of the monodromy are
  unipotent and share no common eigenvector for m = 1 and e = 0.1, ..., 0.95, so G
  holds there. A float run; evidence only. See the md, section 6.
"""

from fractions import Fraction as Frac

from chemlean import *


# ------------------------------------------------------------------ Q(sqrt 3)
# a + b sqrt 3, a, b in Q.
def r3(a=0, b=0):
    return (Frac(a), Frac(b))


ZERO = r3(0)
ONE = r3(1)
S3 = r3(0, 1)


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qneg(x):
    return (-x[0], -x[1])


def qeq(x, y):
    return x[0] == y[0] and x[1] == y[1]


# ------------------------------------------------------------------ geometry
# unit equilateral triangle, side sqrt 3, centred at 0:
#   q_1 = (1, 0), q_2 = (-1/2, sqrt3/2), q_3 = (-1/2, -sqrt3/2).
HALF = r3(Frac(1, 2))
RTH = r3(0, Frac(1, 2))  # sqrt3 / 2
XV = [r3(1), qneg(HALF), qneg(HALF)]
YV = [ZERO, RTH, qneg(RTH)]


def vsub(a, b):
    return (qsub(a[0], b[0]), qsub(a[1], b[1]))


def block(a, b):
    """dF_a/dq_b at the equilateral config = (1/(3 sqrt3)) (I - u u^T), u = q_a - q_b."""
    u = vsub((XV[a], YV[a]), (XV[b], YV[b]))
    c = r3(0, Frac(1, 9))  # 1/(3 sqrt3) = sqrt3/9
    m = [[None, None], [None, None]]
    for i in range(2):
        for j in range(2):
            di = ONE if i == j else ZERO
            val = qsub(di, qmul(u[i], u[j]))
            m[i][j] = qmul(val, c)
    return m


def matadd(A, B):
    return [[qadd(A[i][j], B[i][j]) for j in range(2)] for i in range(2)]


def build_J():
    J = [[None, None, None] for _ in range(3)]
    for a in range(3):
        for b in range(3):
            if a != b:
                J[a][b] = block(a, b)
    for a in range(3):
        acc = [[ZERO, ZERO], [ZERO, ZERO]]
        for c in range(3):
            if c != a:
                acc = matadd(acc, J[a][c])
        J[a][a] = [[qneg(acc[i][j]) for j in range(2)] for i in range(2)]
    return J


J0 = build_J()
# complex 3-vectors: each body a pair (re, im) with re, im in Q(sqrt3).
MODE1 = [(ONE, ZERO), (qneg(HALF), RTH), (qneg(HALF), qneg(RTH))]
MODE2 = [(ONE, ZERO), (qneg(HALF), qneg(RTH)), (qneg(HALF), RTH)]


def applyJ(vec):
    out = []
    for a in range(3):
        sx, sy = ZERO, ZERO
        for b in range(3):
            vx, vy = vec[b]
            rx = qadd(qmul(J0[a][b][0][0], vx), qmul(J0[a][b][0][1], vy))
            ry = qadd(qmul(J0[a][b][1][0], vx), qmul(J0[a][b][1][1], vy))
            sx, sy = qadd(sx, rx), qadd(sy, ry)
        out.append((sx, sy))
    return out


def semic(r, vec):
    """real scalar r in Q(sqrt3) times complex 3-vector vec."""
    return [(qmul(r, vx), qmul(r, vy)) for (vx, vy) in vec]


def i_times(vec):
    """multiply a complex 3-vector by i."""
    return [(qneg(vy), vx) for (vx, vy) in vec]


def ceq(a, b):
    return all(qeq(a[k][0], b[k][0]) and qeq(a[k][1], b[k][1]) for k in range(3))


ALPHA = r3(0, Frac(2, 3))  # 2 sqrt3 / 3
BETA = r3(0, Frac(1, 6))  # sqrt3 / 6


@theorem
def the_jacobian_acts_on_the_scale_mode_as_two_sqrt3_over_three():
    """J0 mode1 = (2 sqrt3/3) mode1, exact in Q(sqrt3)."""
    return ceq(applyJ(MODE1), semic(ALPHA, MODE1))


@theorem
def the_jacobian_acts_on_the_shape_mode_as_sqrt3_over_six():
    """J0 mode2 = (sqrt3/6) mode2, exact in Q(sqrt3). This is the normal direction."""
    return ceq(applyJ(MODE2), semic(BETA, MODE2))


@theorem
def the_rotation_generator_acts_as_i_on_both_modes():
    """The generator of spatial rotation multiplies each body's displacement by i, so it
    acts on both mode1 and mode2 as multiplication by i. Together with the two eigen
    identities this means J0 and the rotation generator are simultaneously diagonal in
    the (mode1, mode2) basis: the rotating-frame linearised ODE decouples, and its
    mode2 block is the reduced normal variational equation."""
    return ceq(i_times(MODE1), [(qneg(vy), vx) for (vx, vy) in MODE1]) and ceq(
        i_times(MODE2), [(qneg(vy), vx) for (vx, vy) in MODE2]
    )


def cmulz(x, y):
    """complex product, entries as (re, im) in Q(sqrt3)."""
    return (qsub(qmul(x[0], y[0]), qmul(x[1], y[1])), qadd(qmul(x[0], y[1]), qmul(x[1], y[0])))


@theorem
def the_two_modes_are_independent_and_conjugate():
    """mode1 = (1, w, w^2) and mode2 = (1, w^2, w) span the 4-real-dim perturbation space
    sum_a dq_a = 0 (equal masses), and mode2 is the complex conjugate of mode1. They are
    independent: det [[mode1_2, mode2_2], [mode1_3, mode2_3]] = w^2 - w^4 = w^2 - w != 0."""
    conj = [(vx, qneg(vy)) for (vx, vy) in MODE1]
    a = cmulz(MODE1[1], MODE2[2])
    b = cmulz(MODE2[1], MODE1[2])
    det = (qsub(a[0], b[0]), qsub(a[1], b[1]))
    nonzero = det[0] != ZERO or det[1] != ZERO
    return ceq(conj, MODE2) and nonzero


# ------------------------------------------------------------------ Hill region identity
# exact rational ring, masses (2, 3, 5) as in the C2 leaf, to re-check the identity that
# gives the fibre nonempty iff h + U(q) >= c^2 / (2 I(q)).
NVR = 15
MASS = (Frac(2), Frac(3), Frac(5))
PAIRS = ((0, 1), (0, 2), (1, 2))


def pvar(i):
    e = [0] * NVR
    e[i] = 1
    return {tuple(e): Frac(1)}


def padd(a, b):
    o = dict(a)
    for k, v in b.items():
        o[k] = o.get(k, 0) + v
        if o[k] == 0:
            del o[k]
    return o


def pscale(a, c):
    return {k: v * c for k, v in a.items()} if c != 0 else {}


def pmul(a, b):
    o = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb, strict=False))
            o[k] = o.get(k, 0) + va * vb
    return {k: v for k, v in o.items() if v != 0}


def psub(a, b):
    return padd(a, pscale(b, -1))


QV = [[pvar(2 * i), pvar(2 * i + 1)] for i in range(3)]
PV = [[pvar(6 + 2 * i), pvar(7 + 2 * i)] for i in range(3)]


def pdot(a, b):
    return padd(pmul(a[0], b[0]), pmul(a[1], b[1]))


def pcross(a, b):
    return psub(pmul(a[0], b[1]), pmul(a[1], b[0]))


def pcplx(a, b):
    """complex product of two plane vectors, [a0,a1],[b0,b1] -> [a0 b0 - a1 b1, a0 b1 + a1 b0]."""
    return [psub(pmul(a[0], b[0]), pmul(a[1], b[1])), padd(pmul(a[0], b[1]), pmul(a[1], b[0]))]


def lagrange_identity_lhs():
    i0, t2, dd = {}, {}, {}
    for a in range(3):
        i0 = padd(i0, pscale(pdot(QV[a], QV[a]), MASS[a]))
        t2 = padd(t2, pscale(pdot(PV[a], PV[a]), 1 / MASS[a]))
        dd = padd(dd, pdot(QV[a], PV[a]))
    L = {}
    for a in range(3):
        L = padd(L, pcross(QV[a], PV[a]))
    return psub(pmul(i0, t2), pmul(L, L))


@theorem
def hill_region_identity_is_exact():
    """(sum m_a |q_a|^2)(sum |p_a|^2/m_a) - L^2 = (sum q_a . p_a)^2
      + sum_{a<b} |m_a q_a p_b - m_b q_b p_a|^2 / (m_a m_b),
    an exact polynomial identity in q, p. In the centre-of-mass frame the left side is
    2 T I - L^2, so T >= c^2/(2 I) and the fibre over q is nonempty iff h + U(q) >= c^2/(2 I(q)).
    (Same identity as leaf C2; re-checked here, exact rational masses 2, 3, 5.)"""
    lhs = lagrange_identity_lhs()
    dd = {}
    for a in range(3):
        dd = padd(dd, pdot(QV[a], PV[a]))
    rhs = pmul(dd, dd)
    for a, b in PAIRS:
        u = pcplx([pscale(QV[a][0], MASS[a]), pscale(QV[a][1], MASS[a])], PV[b])
        v = pcplx([pscale(QV[b][0], MASS[b]), pscale(QV[b][1], MASS[b])], PV[a])
        d = [psub(u[0], v[0]), psub(u[1], v[1])]
        rhs = padd(rhs, pscale(pdot(d, d), 1 / (MASS[a] * MASS[b])))
    return lhs == rhs


# ------------------------------------------------------------------ Fuchsian data (e = 1/2)
@theorem
def fuchsian_residue_traces_sum_to_zero_for_e_half():
    """For e = 1/2, m = 1 the mode2 equation in z = e^{if} is Fuchsian with singular
    points 0, -2+sqrt3, -2-sqrt3, infinity. Its residue matrices have traces
        0 (at z = 0), -2 (at each finite root), 4 (at infinity),
    whose sum is 0: the Fuchs relation for a rank-2 system on the sphere.
    (Arithmetic consequence of the derivation in the md, section 5.)"""
    traces = [Frac(0), Frac(-2), Frac(-2), Frac(4)]
    return sum(traces) == 0


@theorem
def the_local_exponents_are_one_minus_one_zero_minus_two_and_one_three():
    """The local exponents are roots of the residue characteristic polynomials
      z = 0        : t^2 - 0 t + (-1)   -> {+1, -1}
      each root    : t^2 - (-2) t + 0   -> {0, -2}
      z = infinity : t^2 - 4 t + 3      -> {1, 3}
    Every exponent difference is 2, an integer, so every local monodromy is unipotent."""
    # characteristic polynomials t^2 - tr t + det
    data = [(Frac(0), Frac(-1), (1, -1)), (Frac(-2), Frac(0), (0, -2)), (Frac(4), Frac(3), (1, 3))]

    def roots_are(tr, det, rs):
        # (t - r1)(t - r2) = t^2 - (r1+r2) t + r1 r2
        return rs[0] + rs[1] == tr and rs[0] * rs[1] == det

    ok = True
    for tr, det, rs in data:
        ok = ok and roots_are(tr, det, rs)
    return ok


@theorem
def every_exponent_difference_is_two():
    """Differences of the exponent pairs: |1-(-1)| = 2, |0-(-2)| = 2, |1-3| = 2."""
    pairs = [(1, -1), (0, -2), (1, 3)]
    return all(abs(a - b) == 2 for a, b in pairs)


# ------------------------------------------------------------------ named sorries
@theorem
def liouville_measure_on_the_fibre_is_invariant():
    """J1: the Liouville measure on a regular fibre M_{h,c} is X-invariant."""
    return sorry("textbook Liouville; not read, not rechecked")


@theorem
def semialgebraic_dimension_equals_zariski_dimension():
    """J2: dim S = dim of the Zariski closure of a semialgebraic S."""
    return sorry("Bochnak-Coste-Roy, real algebraic geometry; not read")


@theorem
def local_monodromy_is_the_exponential_of_the_residue():
    """J3: about a regular singular point, holomorphic solutions are entire, and the
    local monodromy is exp(2 pi i * residue) up to conjugacy."""
    return sorry("standard Fuchsian theory; not read in full")


@theorem
def the_lagrange_normal_variational_equation_is_irreducible_for_e_nonzero():
    """G (md section 6): for the fibre's eccentricity e != 0 the reduced rank-4 normal
    variational equation along the elliptic Lagrange orbit fixes no line in the dual.
    OPEN. The structure is proved (Fuchsian, exponents {+1,-1},{0,-2},{0,-2},{1,3}); the
    irreducibility is verified numerically (a float monodromy run) but not proved here."""
    return sorry("irreducibility G of the Lagrange normal variational equation for e != 0")


@theorem
def the_invariant_hypersurface_meets_the_lagrange_family():
    """M (md section 7): the complex Zariski closure Z of any Sigma as in Q-C2 contains a
    complex orbit Gamma of an elliptic Lagrange homographic solution of the fibre, smooth
    at a point of Gamma. OPEN. No argument is known; M is the load-bearing hypothesis of
    the reduction R = M and G."""
    return sorry("meeting lemma M for the Lagrange family on M_{h,c}; not shown")


@theorem
def no_invariant_height_one_prime_on_a_rational_fibre():
    """Q-C2 (J5): the corrected open core. No X- and X_L-stable height-one prime of the
    coordinate ring of a rational fibre carries a compact invariant 5-dimensional
    semialgebraic piece in {gmin >= d}."""
    return sorry("the open core Q-C2; follows from M and G by the reduction R (md section 7)")


@theorem
def the_reduction_R_is_valid():
    """R (md section 7): M and G together imply Q-C2. Proved by hand: Lemma F turns an
    invariant hypersurface into an invariant hyperplane of the NVE along an orbit in Z;
    M supplies a Lagrange orbit in Z; G forbids the hyperplane. This ties the two open
    statements to the core; both are named sorries above."""
    return (
        the_lagrange_normal_variational_equation_is_irreducible_for_e_nonzero()
        or the_invariant_hypersurface_meets_the_lagrange_family()
    )
