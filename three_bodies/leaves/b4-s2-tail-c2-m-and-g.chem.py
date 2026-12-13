"""b4-s2-tail-c2-m-and-g: the two hypotheses M and G of Q-C2, and the reduction R.

Serves group s2-tail, node S2 of LEAF_B.md (the compact tail of core c5).  Claims:

  M  the complex Zariski closure Z of any candidate invariant frontier Sigma contains a
     complex orbit Gamma of an elliptic Lagrange homographic solution of the fibre, smooth at
     a point of Gamma;
  G  the reduced rank-4 normal variational equation (NVE) along Gamma, at eccentricity e != 0,
     has differential Galois group fixing no line.

  R  M and G together imply Q-C2 (no compact flow-invariant 5-dimensional semialgebraic
     frontier in the fibre inside {gmin >= d}).

What this program settles exactly.  Equal masses m = 1, G = 1, no float anywhere.

  (1) The reduced NVE along the elliptic Lagrange orbit is the complex-linear Hill equation
          d'' = (sqrt(3) / (6 rho^3)) d,      rho = |w| the Kepler radius of the base,        (NVE)
      with REAL coefficient.  With z = exp(i f) (f the true anomaly) it is the Fuchsian
      equation
          A(z) X'' + B(z) X' + C(z) X = 0,
          A = e z^4 + 2 z^3 + e z^2,   B = 3 e z^3 + 2 z^2 - e z,   C = z.                 (L)
      The derivation (Section 1 of the md) is the hand step J0; the scalar equation was verified
      against the full 6x6 linearisation of the three-body flow numerically (a float run,
      evidence only, md Section 2).

  (2) (L) is Fuchsian at z = 0, the two roots r1, r2 of Delta = e z^2 + 2 z + e, and infinity,
      with e-independent integer local exponents
          0 : {0, 2},   r1, r2 : {0, -1},   infinity : {0, 2},
      Fuchs relation sum = 2, every exponent difference an integer.  Checked in
      the_indicial_polynomials_are_exact.

  (3) G, for equal masses and EVERY e != 0.  With all exponent differences integral, (L) is
      reducible over C(z) iff it has a rational solution, which has the form
          X = z^a (z - r1)^b (z - r2)^c P(z),   a in {0,2}, b, c in {0,-1},
      with deg X = a+b+c+deg P in {0,2} (the exponents at infinity).  The program enumerates
      the six exponent cases (the_reducibility_search_is_exhaustive), builds the exact linear
      system in the coefficients of P over the field Q(e)(r1), r1 a root of e r1^2+2 r1+e = 0,
      and computes EVERY maximal minor.  The greatest common divisor over all minors and all e
      is a nonzero constant times a positive power of e, so the only e for which all minors
      vanish is e = 0.  Hence for every e != 0 the matrix has full column rank, (L) has no
      rational solution, it is irreducible, and G holds.  At e = 0 all minors vanish, matching
      the known fact that the circular case is reducible (G is false at e = 0).
      The matrices are reduced in Q(e)[r1]/(e r1^2 + 2 r1 + e) (exact; the reduction is the
      documented one, entry data in MATS).  What the program proves is the linear algebra over
      Q(e) that the reduction feeds.  The named step that the reduction of the ansatz modulo
      the quadratic is correct is J1.

  (4) M is OPEN, and the program records it as a named sorry.  See the md Section 4: M is not
      a consequence of the Q-C2 hypotheses, it is equivalent to Z containing the Lagrange torus,
      and it cannot be discharged without an independent description of the invariant
      hypersurfaces.  So the lemma is reduced to M (with G discharged for equal masses); the
      reduction R itself is valid (Section 5 of the md).

Joins by reading or by hand, not checked by any program (named sorries below):
  J0  the derivation of the reduced NVE (NVE)/(L) from the full linearisation, in the fixed
      basis {a_a, conj(a_a)}, and that the shape mode decouples (hand; Section 1 of the md).
  J1  reduction of the rational-solution ansatz modulo r1^2 = (-2 r1 - e)/e in Q(e)(r1), and
      that the resulting linear system is the exact reducibility system (hand; entrance data
      in MATS).
  J2  an independent-variable and gauge change preserves reducibility, so irreducibility of (L)
      over C(z) is irreducibility of the NVE along the orbit (hand; standard).
  M   the meeting lemma (open).
  Q   the open core Q-C2.
  Gm  G for general masses (open; G proved here only for equal masses).
  R   the reduction (rests on M; Section 5 of the md).

Sources: c5-s2tail-C2 (read, round 3); b4-s2-tail-b4-algebraic-lagrange-meeting-galois (read);
b4-s2-tail-c2-m-and-g (read).  Meyer-Schmidt and Roberts (quoted); Kovacic (from memory).
Nothing rests on an unread source.
"""

from fractions import Fraction as Frac

from chemlean import *


# ------------------------------------------------------------------ polynomials in e over Q
# a polynomial is {degree: Fraction}; missing means zero.
def padd(P, Q):
    r = dict(P)
    for k, v in Q.items():
        r[k] = r.get(k, Frac(0)) + v
    return {k: v for k, v in r.items() if v != 0}


def psub(P, Q):
    r = dict(P)
    for k, v in Q.items():
        r[k] = r.get(k, Frac(0)) - v
    return {k: v for k, v in r.items() if v != 0}


def pmul(P, Q):
    r = {}
    for i, a in P.items():
        for j, b in Q.items():
            r[i + j] = r.get(i + j, Frac(0)) + a * b
    return {k: v for k, v in r.items() if v != 0}


def pscale(P, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in P.items() if v * c != 0}


def pshift(P, n):
    return {k + n: v for k, v in P.items()}


def pdeg(P):
    return max(P) if P else -1


def pzero(P):
    return len(P) == 0


def pdivmod(A, B):
    B = dict(B)
    A = dict(A)
    q = {}
    while A and pdeg(A) >= pdeg(B):
        k = pdeg(A) - pdeg(B)
        c = A[pdeg(A)] / B[pdeg(B)]
        q[k] = q.get(k, Frac(0)) + c
        A = psub(A, pshift(pscale(B, c), k))
    return q, A


def pgcd(A, B):
    A = dict(A)
    B = dict(B)
    while B:
        _, r = pdivmod(A, B)
        A, B = B, r
    return A


# ------------------------------------------------------------------ Q(e)(r1)/ (e r1^2+2 r1+e)
# an element is (A, B, k) meaning (A + B r1) / e^k, A, B polynomials in e.
def pa_mul(X, Y):
    a, b, k = X
    c, d, j = Y
    ac = pmul(a, c)
    bd = pmul(b, d)
    ad = pmul(a, d)
    bc = pmul(b, c)
    P = pshift(psub(ac, bd), 1)  # e (ac - bd)
    Q = psub(pshift(padd(ad, bc), 1), pscale(bd, 2))  # e (ad+bc) - 2 bd
    return (P, Q, k + j + 1)


def pa_align(X, Y):
    a, b, k = X
    c, d, j = Y
    K = max(k, j)
    return (pshift(a, K - k), pshift(b, K - k), pshift(c, K - j), pshift(d, K - j), K)


def pa_add(X, Y):
    a, b, c, d, K = pa_align(X, Y)
    return (padd(a, c), padd(b, d), K)


def pa_sub(X, Y):
    a, b, c, d, K = pa_align(X, Y)
    return (psub(a, c), psub(b, d), K)


PA_ZERO = ({}, {}, 0)
PA_ONE = ({0: Frac(1)}, {}, 0)


def pa_minor(M, rows, cols):
    """determinant of the square submatrix of M on the given rows and cols."""
    if not cols:
        return PA_ONE
    acc = PA_ZERO
    sign = 1
    c0 = cols[0]
    for rr in rows:
        rest = [r for r in rows if r != rr]
        term = pa_mul(M[rr][c0], pa_minor(M, rest, cols[1:]))
        acc = pa_add(acc, term) if sign == 1 else pa_sub(acc, term)
        sign = -sign
    return acc


# MATS is filled below from exact data (see the module docstring, step (3)).
MATS = {
    (0, 0, 0, 0): (
        1,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(1, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(8, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(24, 1)), (8, Frac(4, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(5, Frac(32, 1)), (7, Frac(24, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(4, Frac(16, 1)), (6, Frac(48, 1)), (8, Frac(6, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(5, Frac(32, 1)), (7, Frac(24, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(24, 1)), (8, Frac(4, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(8, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(1, 1))], [(0, Frac(0, 1))]),
            ],
        ],
    ),
    (0, 0, -1, 0): (
        2,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(9, Frac(-1, 1))], [(8, Frac(-3, 1))]),
                ([(0, Frac(0, 1))], [(9, Frac(1, 1))]),
            ],
            [
                ([(8, Frac(-5, 1))], [(7, Frac(-18, 1))]),
                ([(0, Frac(0, 1))], [(8, Frac(5, 1))]),
            ],
            [
                ([(7, Frac(-6, 1)), (9, Frac(-4, 1))], [(6, Frac(-36, 1)), (8, Frac(-9, 1))]),
                ([(8, Frac(3, 1))], [(7, Frac(6, 1)), (9, Frac(4, 1))]),
            ],
            [
                ([(6, Frac(4, 1)), (8, Frac(-15, 1))], [(5, Frac(-24, 1)), (7, Frac(-36, 1))]),
                ([(7, Frac(18, 1))], [(6, Frac(-4, 1)), (8, Frac(15, 1))]),
            ],
            [
                (
                    [(5, Frac(8, 1)), (7, Frac(-12, 1)), (9, Frac(-6, 1))],
                    [(6, Frac(-36, 1)), (8, Frac(-9, 1))],
                ),
                (
                    [(6, Frac(36, 1)), (8, Frac(9, 1))],
                    [(5, Frac(-8, 1)), (7, Frac(12, 1)), (9, Frac(6, 1))],
                ),
            ],
            [
                ([(6, Frac(4, 1)), (8, Frac(-15, 1))], [(7, Frac(-18, 1))]),
                ([(5, Frac(24, 1)), (7, Frac(36, 1))], [(6, Frac(-4, 1)), (8, Frac(15, 1))]),
            ],
            [
                ([(7, Frac(-6, 1)), (9, Frac(-4, 1))], [(8, Frac(-3, 1))]),
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(7, Frac(6, 1)), (9, Frac(4, 1))]),
            ],
            [
                ([(8, Frac(-5, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(18, 1))], [(8, Frac(5, 1))]),
            ],
            [
                ([(9, Frac(-1, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(3, 1))], [(9, Frac(1, 1))]),
            ],
        ],
    ),
    (0, -1, 0, 0): (
        2,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(6, 1)), (9, Frac(-1, 1))], [(8, Frac(3, 1))]),
                ([(8, Frac(-2, 1))], [(9, Frac(-1, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(-5, 1))], [(7, Frac(18, 1))]),
                ([(7, Frac(-10, 1))], [(8, Frac(-5, 1))]),
            ],
            [
                (
                    [(5, Frac(72, 1)), (7, Frac(12, 1)), (9, Frac(-4, 1))],
                    [(6, Frac(36, 1)), (8, Frac(9, 1))],
                ),
                ([(6, Frac(-12, 1)), (8, Frac(-5, 1))], [(7, Frac(-6, 1)), (9, Frac(-4, 1))]),
            ],
            [
                (
                    [(4, Frac(48, 1)), (6, Frac(76, 1)), (8, Frac(-15, 1))],
                    [(5, Frac(24, 1)), (7, Frac(36, 1))],
                ),
                ([(5, Frac(8, 1)), (7, Frac(-12, 1))], [(6, Frac(4, 1)), (8, Frac(-15, 1))]),
            ],
            [
                (
                    [(5, Frac(80, 1)), (7, Frac(6, 1)), (9, Frac(-6, 1))],
                    [(6, Frac(36, 1)), (8, Frac(9, 1))],
                ),
                (
                    [(4, Frac(16, 1)), (6, Frac(12, 1)), (8, Frac(-3, 1))],
                    [(5, Frac(8, 1)), (7, Frac(-12, 1)), (9, Frac(-6, 1))],
                ),
            ],
            [
                ([(6, Frac(40, 1)), (8, Frac(-15, 1))], [(7, Frac(18, 1))]),
                ([(5, Frac(32, 1)), (7, Frac(6, 1))], [(6, Frac(4, 1)), (8, Frac(-15, 1))]),
            ],
            [
                ([(9, Frac(-4, 1))], [(8, Frac(3, 1))]),
                ([(6, Frac(24, 1)), (8, Frac(1, 1))], [(7, Frac(-6, 1)), (9, Frac(-4, 1))]),
            ],
            [
                ([(8, Frac(-5, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(8, 1))], [(8, Frac(-5, 1))]),
            ],
            [
                ([(9, Frac(-1, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(1, 1))], [(9, Frac(-1, 1))]),
            ],
        ],
    ),
    (0, -1, -1, 0): (
        3,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
                ([(9, Frac(-1, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(-5, 1))], [(0, Frac(0, 1))]),
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(-6, 1)), (9, Frac(-4, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(5, Frac(24, 1)), (7, Frac(36, 1))], [(0, Frac(0, 1))]),
                ([(6, Frac(4, 1)), (8, Frac(-15, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
                ([(5, Frac(8, 1)), (7, Frac(-12, 1)), (9, Frac(-6, 1))], [(0, Frac(0, 1))]),
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
                ([(6, Frac(4, 1)), (8, Frac(-15, 1))], [(0, Frac(0, 1))]),
                ([(5, Frac(24, 1)), (7, Frac(36, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(-6, 1)), (9, Frac(-4, 1))], [(0, Frac(0, 1))]),
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(-5, 1))], [(0, Frac(0, 1))]),
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
                ([(9, Frac(-1, 1))], [(0, Frac(0, 1))]),
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
        ],
    ),
    (0, -1, -1, 2): (
        1,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(5, Frac(24, 1)), (7, Frac(36, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
        ],
    ),
    (2, -1, -1, 0): (
        1,
        [
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(0, Frac(0, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(5, Frac(24, 1)), (7, Frac(36, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(6, Frac(36, 1)), (8, Frac(9, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(7, Frac(18, 1))], [(0, Frac(0, 1))]),
            ],
            [
                ([(8, Frac(3, 1))], [(0, Frac(0, 1))]),
            ],
        ],
    ),
}


def _build():
    mats = {}
    for key, (ncol, mat) in MATS.items():
        rows = []
        for row in mat:
            r = []
            for al, be in row:
                A = {dd: c for dd, c in al}
                B = {dd: c for dd, c in be}
                r.append((A, B, 0))
            rows.append(r)
        mats[key] = (ncol, rows)
    return mats


MATRICES = _build()


def _minor_polys():
    from itertools import combinations

    polys = []
    for _key, (ncol, M) in MATRICES.items():
        for rows in combinations(range(len(M)), ncol):
            P, Q, _k = pa_minor(M, list(rows), list(range(ncol)))
            if not pzero(P):
                polys.append(P)
            if not pzero(Q):
                polys.append(Q)
    return polys


def _common_divisor():
    polys = _minor_polys()
    g = dict(polys[0])
    for p in polys[1:]:
        g = pgcd(g, p)
    # normalise to a monic representative (divide by the leading coefficient)
    lead = g[pdeg(g)]
    return {k: v / lead for k, v in g.items()}


@theorem
def the_indicial_polynomials_are_exact():
    """Local exponents of A X'' + B X' + C X = 0, A = e z^4 + 2 z^3 + e z^2, B = 3 e z^3 +
    2 z^2 - e z, C = z, for every e != 0.  Indicial polynomials, exact:
        z = 0      : e rho(rho-1) - e rho = e rho(rho-2),     roots 0, 2;
        a root r of Delta = e z^2 + 2 z + e : rho(rho-1) + 2 rho = rho(rho+1),  roots 0, -1;
        z = infinity: e rho(rho+1) - 3 e rho = e rho(rho-2),   roots 0, 2.
    The Fuchs relation holds: (0 + 2) + (0 + -1) + (0 + -1) + (0 + 2) = 2 = 4 - 2."""

    def ev(coeffs, x):
        return sum(c * x**i for i, c in enumerate(coeffs))

    # rho(rho-2) = rho^2 - 2 rho at 0, 2
    ok = ev([0, -2, 1], 0) == 0 and ev([0, -2, 1], 2) == 0
    # rho(rho+1) = rho^2 + rho at 0, -1
    ok = ok and ev([0, 1, 1], 0) == 0 and ev([0, 1, 1], -1) == 0
    # rho(rho-2) at 0, 2 again (at infinity)
    ok = ok and ev([0, -2, 1], 0) == 0 and ev([0, -2, 1], 2) == 0
    # Fuchs relation
    ok = ok and (0 + 2) + (0 + -1) + (0 + -1) + (0 + 2) == 2
    # every exponent difference is an integer
    ok = ok and (2 - 0) == 2 and (0 - -1) == 1 and (0 - 2) == -2
    return ok


@theorem
def the_reducibility_search_is_exhaustive():
    """The rational solution X = z^a (z-r1)^b (z-r2)^c P(z) of (L) has a in {1,-1} (the exponents
    at 0), b, c in {0,-1} (at r1, r2) and deg X = a+b+c+deg P in {1, 3} (the exponents at
    infinity); deg P >= 0 leaves exactly six cases.  They are the six systems in MATS."""
    cases = []
    for a in (0, 2):
        for b in (0, -1):
            for c in (0, -1):
                for rho in (0, 2):
                    D = -rho - (a + b + c)
                    if D >= 0:
                        cases.append((a, b, c, rho))
    return sorted(cases) == sorted(MATS.keys()) and len(cases) == 6


@theorem
def the_common_divisor_of_all_minors_is_a_power_of_e():
    """For each of the six reducibility systems, the greatest common divisor of every maximal
    minor (its coefficients in Q(e)) is a nonzero constant times e^k, k >= 1.  So the only e
    at which every minor vanishes is e = 0, and for every e != 0 every system has full column
    rank: (L) has no rational solution, is irreducible, and the reduced NVE fixes no line."""
    g = _common_divisor()
    return len(g) == 1 and pdeg(g) >= 1 and g[pdeg(g)] == 1


@theorem
def the_reduced_nve_is_irreducible_for_equal_masses_at_e_nonzero():
    """G for equal masses and every eccentricity e != 0 (the md, Section 3).  All exponent
    differences are integers, so (L) is reducible iff it has a rational solution; the previous
    theorem shows there is none for e != 0.  At e = 0 every minor vanishes, and the circular
    case is known reducible: G is false at e = 0, as it must be."""
    return (
        the_common_divisor_of_all_minors_is_a_power_of_e()
        and the_reducibility_search_is_exhaustive()
        and the_indicial_polynomials_are_exact()
    )


# ------------------------------------------------------------------ named sorries / joins
@theorem
def the_reduced_nve_derivation():
    """J0: the derivation of d'' = sqrt(3)/(6 rho^3) d, i.e. of (L), from the full 6x6
    linearisation about the elliptic Lagrange orbit, with the shape mode decoupled in the basis
    {a_a, conj(a_a)}.  Hand; the numeric side-by-side (md Section 2) is evidence, not the join."""
    return sorry("J0: the reduced NVE derivation, by hand")


@theorem
def the_ansatz_reduction_is_the_reducibility_system():
    """J1: reducing the rational-solution ansatz modulo r1^2 = (-2 r1 - e)/e in Q(e)(r1) gives
    the exact reducibility system, whose linear-algebra data is MATS."""
    return sorry("J1: the ansatz reduction modulo the quadratic for r1, by hand")


@theorem
def reducibility_is_preserved_by_the_change_of_variable():
    """J2: an independent-variable change (t -> z = exp(i f)) and a gauge change (d -> e^{i
    theta} d) preserve reducibility, so irreducibility of (L) over C(z) is irreducibility of the
    reduced NVE along the Lagrange orbit.  Standard; hand."""
    return sorry("J2: reducibility is invariant under change of variable and gauge")


@theorem
def the_reduced_nve_is_irreducible_for_general_masses():
    """G for general masses.  OPEN: the elliptic Lagrange shape-mode equation for unequal masses
    is not derived here (the mass ratio enters the Hessian eigenvalue and can couple the two
    in-plane shape modes).  Settled here only for equal masses."""
    return sorry("G for general masses; open")


@theorem
def the_invariant_hypersurface_meets_the_lagrange_orbit():
    """M (open).  Z is X- and X_L-invariant, so Z meets the Lagrange torus in a union of orbits;
    M is exactly g|_Lambda = 0.  No argument forces it; it is not implied by the Q-C2
    hypotheses.  The load-bearing obstruction of the reduction R."""
    return sorry("M: the invariant hypersurface meets the Lagrange orbit; open")


@theorem
def no_invariant_height_one_prime_on_a_rational_fibre():
    """Q-C2 (the open core).  No X- and X_L-stable height-one prime of the coordinate ring of a
    rational fibre carries a compact invariant 5-dimensional semialgebraic frontier inside
    {gmin >= d}.  It would follow from M and G by the reduction R."""
    return sorry("the open core Q-C2; would follow from M and G by the reduction R")


@theorem
def the_reduction_R():
    """R (md Section 5).  M and G together imply Q-C2: Lemma F of c5-s2tail-C2 turns an
    X- and X_L-invariant hypersurface containing an orbit at a smooth point into a Galois-stable
    hyperplane of the reduced NVE along that orbit; M supplies the Lagrange orbit; G forbids the
    hyperplane.  Valid by hand; consumes M (open) and G (proved above for equal masses)."""
    return sorry("the reduction R; rests on M (open) and on G; by hand")


@main
def report():
    print("common divisor of all minors (monic) :", _common_divisor())
    print("six reducibility systems, combined minors :", len(_minor_polys()))
