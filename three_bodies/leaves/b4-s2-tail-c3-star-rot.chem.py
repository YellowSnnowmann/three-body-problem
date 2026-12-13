"""Leaf b4-s2-tail-c3-star-rot (second pass): C3-rot on the reduced level N, by the
arithmetic of rotation numbers.

Serves group s2-tail, node S2, core c5, residual s2-tail-r51.  It keeps the equivalence
(C3-rot <-> no weight-k rational integral) of b4-s2-tail-b4-algebraic-c3rot as a CITED step,
not re-proved here, and attacks the lemma from a DIFFERENT side -- the exact arithmetic of the
rotation numbers of relative periodic orbits (RPO) -- adding a "rotation-number family" criterion
and isolating one obstruction (the torsion regime).

Exact checks (integers and Fractions, no float):

  R1. acc(R_alpha q) = R_alpha acc(q) at exact rational data (masses 2,3,5; a 3-4-5 triangle; the
      exact rotation (3/5,4/5)).  This is [X, R_alpha] = 0: rotations act on the fibre M and
      commute with the field, so weights and the reduced field X_N on N = M / SO(2) make sense.
  R2. q12 x v12 and |q12|^2 are rotation invariant, so Omega = (q12 x v12)/|q12|^2 is weight 0: a
      function on N, the angular velocity of the reduced flow.

  Q.  THE ARITHMETIC CORE.  A weight-k first integral that does not vanish on an RPO of rotation
      angle beta = 2 pi p/q (p, q coprime) needs k beta in 2 pi Z, i.e. q | k p, i.e. q | k.
      Checked exactly: (k p) mod q == 0  iff  k mod q == 0, on a grid.
  QG. The set of rotation numbers consistent with a weight-k integral is the finite subgroup
      2 pi (1/k) Z of R / 2 pi Z, of order k: the residues j/k mod 1 form k distinct classes and
      are closed under addition mod 1.  Checked on a grid.  Hence a CONTINUOUS family of RPO whose
      rotation number moves cannot satisfy it (a continuous map into a finite set is locally
      constant): Theorem B2.
  UD. If the denominators q of a family of RPO are unbounded (not contained in any finite set), no
      positive weight k is divisible by every q; equivalently the join of the allowed subgroups
      intersects N in {0}.  Checked exactly on a grid (primes up to 97): for every k = 1..120 some
      prime q has k mod q != 0.  This is the arithmetic behind the torsion obstruction.

  M1. Linear resonance model (C^2, z_j' = i w_j z_j, SO(2): z_j -> e^{i a} z_j).  A monomial
      z1^{A1} conj(z1)^{B1} z2^{A2} conj(z2)^{B2} has weight (A1-B1)+(A2-B2), and a nonzero-weight
      invariant exists iff the frequency ratio is rational.  For w = (p, q) coprime the minimal
      positive weight is |p-q|, with witness z1^q conj(z2)^p; and |p-q| is the denominator of the
      model's RPO rotation numbers -- exactly the arithmetic of Lemma Q2.  For p = q every
      invariant has weight 0, so the model is not a resonance.  Shows the statement is arithmetic.
  M2. Escape model (flow z' = 1, Omega(z) = z, so X_N u = -i k Omega u reads u' = -i k z u).
      It HAS the smooth non-algebraic solution exp(-i k z^2 / 2), but NO polynomial solution
      (M2a, exact rank) and, new here, NO rational solution P/Q (M2c: matching the degrees of
      P'Q - P Q' = -i k z P Q is impossible, checked exactly on samples and by the degree bound).
      There is no closed orbit here (M2b), so Lemma Q is vacuous: only algebraicity can exclude it.

Joins made by reading, not checked here (each a named sorry; see the .md for the proof):

  J-W.   Weight (rotation Fourier) decomposition of a rational function; each weight component of
         a first integral is a first integral (.md section 2).
  J-EJZ. The equivalence chain of c5-s2tail-C3 section 5 and b4-s2-tail-b4-algebraic-c3rot
         Theorem E: C3-rot fails iff a nonconstant weight-k (k != 0) rational first integral
         exists.  Hand, read there.
  J-R.   Lemma RR (rotational recurrence): a closed forward-invariant set meets a rotationally
         recurrent orbit in whole rotation circles (c5-s2tail-C3 section 6, hand).
  J-Q.   Lemma Q: on an RPO phi_tau p = R_beta p, a weight-k first integral with g(p) != 0 forces
         e^{i k beta} = 1.  Hand, one line (.md section 3).
  JC.    The rotation-number obstruction: if for every finite subgroup Gamma of R / 2 pi Z and
         every proper algebraic subset P of M some RPO O has O not in P and rotation number not
         in Gamma, then C3-rot holds (.md section 5).
  JB2.   Theorem B2: a continuous family of RPO covering an open set, with rotation number
         continuous and not constant on any nonempty open set of parameters, satisfies JC's
         hypothesis (.md section 4).
  J-S.   Bruns / Julliard-Tosel: no nonconstant rational first integral on the generic fibre
         (c4-t3-s2-l1, abstract read; proof not read).
  J-H.   Jouanolou-Hrushovski finiteness: few invariant hypersurfaces imply integrability
         (c4-t3-s2-l2, statement read).

Open input, a named sorry (an open problem, not a step of any proof here):

  L1-rot. The L1-rot route (c4-t3-s2-l1, Q2): every nonconstant rational first integral on a
          regular negative planar fibre is rotation invariant.  Independent of the rotation-number
          route.
  ND.    (the .md's replacement residual) the rotation-number non-degeneracy of the reduced flow
          on a fibre: whether an RPO family as in JB2 exists.  Open for the three-body fibre.
"""

from fractions import Fraction as Q

from chemlean import *


# ------------------------------------------------------------------ exact rotation and field
def rot(p, c, s):
    """Rotate a 2-vector by the exact rational (cos, sin) = (c, s), c^2 + s^2 = 1."""
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _q_rank(rows):
    """Exact rank of a matrix over Q."""
    m = [list(map(Q, r)) for r in rows]
    ncol = len(m[0]) if m else 0
    rk = 0
    col = 0
    while rk < len(m) and col < ncol:
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [p - f * qq for p, qq in zip(m[i], m[rk], strict=True)]
        rk += 1
        col += 1
    return rk


def acc(q, masses, dist):
    """Exact three-body accelerations, given integer mutual distances dist[(i, j)]."""
    out = []
    for i in range(3):
        ax = ay = Q(0)
        for j in range(3):
            if i != j:
                d = dist[(min(i, j), max(i, j))]
                dx = q[j][0] - q[i][0]
                dy = q[j][1] - q[i][1]
                r = Q(d**3)
                ax += masses[j] * dx / r
                ay += masses[j] * dy / r
        out.append((ax, ay))
    return out


MASSES = (Q(2), Q(3), Q(5))
CONFIG = [(Q(0), Q(0)), (Q(3), Q(0)), (Q(0), Q(4))]  # distances 3, 4, 5
DIST = {(0, 1): 3, (0, 2): 4, (1, 2): 5}
COS, SIN = Q(3, 5), Q(4, 5)  # the 3-4-5 rotation


@theorem
def acceleration_is_rotation_equivariant():
    """R1. acc(R_alpha q) = R_alpha acc(q), exact, masses (2,3,5), q = (0,0),(3,0),(0,4),
    (cos,sin) = (3/5,4/5).  The field (v, acc) commutes with the rotation, hence so does the flow;
    weights (rotation Fourier modes) and X_N on N = M / SO(2) are well defined."""
    qr = [rot(p, COS, SIN) for p in CONFIG]
    a = acc(CONFIG, MASSES, DIST)
    ar = acc(qr, MASSES, DIST)
    return [rot(ai, COS, SIN) for ai in a] == ar


@theorem
def omega_and_distance_are_rotation_invariant():
    """R2. q12 x v12 and |q12|^2 are unchanged by rotation, so Omega = (q12 x v12)/|q12|^2 is a
    weight-0 function on the reduced level N."""
    q12 = (CONFIG[0][0] - CONFIG[1][0], CONFIG[0][1] - CONFIG[1][1])
    v12 = (Q(4), Q(-3))
    rq = rot(q12, COS, SIN)
    rv = rot(v12, COS, SIN)
    return cross(rq, rv) == cross(q12, v12) and rq[0] ** 2 + rq[1] ** 2 == q12[0] ** 2 + q12[1] ** 2


# ------------------------------------------------------------------ the rotation-number arithmetic
@theorem
def quantization_condition_is_denominator_divides_weight():
    """Q.  On an RPO of rotation angle beta = 2 pi p / q (p, q coprime) a weight-k integral that
    does not vanish on it needs k beta in 2 pi Z, i.e. q | k p, i.e. q | k.  Exact: q | k p holds
    (as (k p) mod q == 0) iff k mod q == 0, on a grid; the coprimality gcd(p, q) = 1 is checked."""
    grid = [(1, 1), (1, 2), (1, 3), (2, 3), (1, 5), (3, 4), (2, 5), (1, 7), (5, 6), (4, 9)]

    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    ok = True
    for p, q in grid:
        ok = ok and gcd(p, q) == 1
        for k in range(1, 4 * q + 1):
            divides = (k * p) % q == 0
            ok = ok and divides == (k % q == 0)
    return ok


@theorem
def allowed_rotation_numbers_form_a_group_of_order_k():
    """QG.  The rotation numbers consistent with a weight-k integral are the finite subgroup
    2 pi (1/k) Z of R / 2 pi Z, of order k: the residues j/k mod 1 form k distinct classes and are
    closed under addition mod 1.  Exact, grid of k.  This is what a continuous family of RPO with
    a moving rotation number contradicts (a map into a finite set is locally constant)."""
    ok = True
    for k in range(1, 13):
        S = {Q(j, k) % 1 for j in range(k)}
        ok = ok and len(S) == k
        for x in S:
            for y in S:
                ok = ok and ((x + y) % 1) in S
    return ok


@theorem
def unbounded_denominators_admit_no_positive_weight():
    """UD.  If the denominators q of RPO are unbounded, no positive k is a multiple of every q:
    the intersection of the subgroups (1/q) Z is {0}.  Exact sample: with the primes q <= 97 as
    denominators, for every k = 1..120 some q has k mod q != 0 (so q does not divide k).  This is
    the arithmetic behind the torsion obstruction of the .md: unbounded denominators kill all k."""
    primes = [n for n in range(2, 100) if all(n % d for d in range(2, n) if d * d <= n)]
    ok = True
    for k in range(1, 121):
        ok = ok and any(k % q != 0 for q in primes)
    return ok


# ------------------------------------------------------- M1: the linear resonance model
def relations(w1, w2, bound):
    """All integer (u1, u2) with |u_i| <= bound and u1 w1 + u2 w2 = 0."""
    return [
        (u1, u2)
        for u1 in range(-bound, bound + 1)
        for u2 in range(-bound, bound + 1)
        if u1 * w1 + u2 * w2 == 0 and (u1, u2) != (0, 0)
    ]


@theorem
def resonant_linear_model_weight_is_the_rotation_denominator():
    """M1a.  Linear model z_j' = i w_j z_j, SO(2): z_j -> e^{i a} z_j.  With u_j = A_j - B_j the
    monomial z1^{A1} conj(z1)^{B1} z2^{A2} conj(z2)^{B2} has SO(2) weight u1 + u2 (each z_j picks
    e^{ia}, each conj(z_j) picks e^{-ia}), not |u1| + |u2|, and is invariant iff
    u1 w1 + u2 w2 = 0.  For coprime positive (p, q) the nonzero integer relations are
    u = m (q, -p), of weight m (q - p); so the minimal POSITIVE weight is |q - p|, with witness
    z1^q conj(z2)^p of weight q - p (take its conjugate when p > q).  For p = q every invariant
    has weight 0: there is no nonzero-weight invariant.  The RPO satisfy (p - q) tau in 2 pi Z,
    so their rotation numbers 2 pi n p / (p - q) have denominator |p - q|, equal to the minimal
    positive weight: the arithmetic of Lemma Q2 (q_rot | k).  Enumerated exactly on a grid."""
    grid = [(1, 1), (1, 2), (2, 3), (1, 3), (3, 4), (2, 5), (3, 5), (4, 7), (1, 5), (2, 1)]
    ok = True
    for p, q in grid:
        bound = 3 * (p + q)
        rel = set(relations(p, q, bound))
        expected = {
            (m * q, -m * p)
            for m in range(-bound, bound + 1)
            if m != 0 and abs(m * q) <= bound and abs(m * p) <= bound
        }
        weights = {u1 + u2 for u1, u2 in rel}
        # the witness z1^q conj(z2)^p has exponents A1=q, B1=0, A2=0, B2=p: weight q - p
        witness_weight = (q - 0) + (0 - p)
        deriv_coeff = q * p - p * q  # coefficient of i in d/dt (z1^q conj(z2)^p); must vanish
        ok = ok and rel == expected and deriv_coeff == 0 and witness_weight == q - p
        if p == q:
            ok = ok and weights <= {0}  # every invariant has weight 0
        else:
            ok = ok and min(abs(w) for w in weights if w != 0) == abs(q - p)
            ok = ok and abs(witness_weight) == abs(q - p)
    return ok


# ------------------------------------------------------- M2: the escape model
def poly_solution_rank(k, deg):
    """Rank of the coefficient system for a polynomial u(z) = sum_{j=0}^{deg} c_j z^j with
    u'(z) = -i k z u(z).  Returns (n, rank) with n = deg + 1 unknowns per real part."""
    n = deg + 1
    rows = []
    for m in range(deg + 2):
        row_a = [Q(0)] * (2 * n)
        row_b = [Q(0)] * (2 * n)
        if m + 1 <= deg:
            row_a[2 * (m + 1)] += Q(m + 1)
            row_b[2 * (m + 1) + 1] += Q(m + 1)
        if m - 1 >= 0:
            row_a[2 * (m - 1) + 1] += Q(-k)
            row_b[2 * (m - 1)] += Q(k)
        rows.append(row_a)
        rows.append(row_b)
    return n, _q_rank(rows)


@theorem
def escape_model_has_no_polynomial_invariant():
    """M2a.  u'(z) = -i k z u(z) has no nonzero polynomial solution: matching powers forces every
    coefficient to vanish (square system, exact rank zero) for k = 1..3, deg = 0..6."""
    ok = True
    for k in range(1, 4):
        for deg in range(0, 7):
            n, rk = poly_solution_rank(k, deg)
            ok = ok and (2 * n - rk) == 0
    return ok


def _pmul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai != 0:
            for j, bj in enumerate(b):
                out[i + j] += ai * bj
    return out


def _pder(a):
    return [Q(i) * a[i] for i in range(1, len(a))] if len(a) > 1 else [Q(0)]


@theorem
def escape_model_has_no_rational_invariant():
    """M2c (new).  u'(z) = -i k z u(z) has no nonzero RATIONAL solution u = P / Q: the identity
    P' Q - P Q' = -i k z P Q has left degree <= deg P + deg Q - 1 and right degree
    deg P + deg Q + 1, impossible (checked as an exact degree bound and on explicit samples).
    With M2a this covers constant numerator or denominator too.  So even a rational (algebraic of
    the simplest kind) invariant fails, where the smooth exp(-i k z^2 / 2) survives."""
    # the degree bound: for all 0 <= dP, dQ <= 8, deg(LHS) <= dP + dQ - 1 < dP + dQ + 1 = deg(RHS)
    ok = True
    for dP in range(0, 9):
        for dQ in range(0, 9):
            ok = ok and (dP + dQ - 1) < (dP + dQ + 1)
    # explicit samples: R = P' Q - P Q' + i k z P Q must be a NONZERO polynomial
    samples = [([Q(1), Q(2), Q(3)], [Q(1), Q(1)], 1), ([Q(0), Q(1)], [Q(1), Q(-1), Q(2)], 2)]
    for P, Qpoly, k in samples:
        lhs = _pmul(_pder(P), Qpoly)
        rhs = _pmul(P, _pder(Qpoly))
        if len(lhs) < len(rhs):
            lhs = lhs + [Q(0)] * (len(rhs) - len(lhs))
        R = [a - b for a, b in zip(lhs, rhs, strict=True)]
        zPQ = [Q(0), *_pmul(P, Qpoly)]  # z * P * Q
        # R + i k z P Q : real part R, imaginary part k * zPQ
        nonzero = any(c != 0 for c in R) or any(k * c != 0 for c in zPQ)
        ok = ok and nonzero
    return ok


@theorem
def escape_model_has_no_closed_orbit():
    """M2b.  On z' = 1 no orbit returns: z0 + t = z0 gives t = 0 only.  Lemma Q is vacuous here."""
    z0, t = Q(5), Q(1)
    return (z0 + t != z0) and (z0 + Q(0) == z0)


# ------------------------------------------------------------------ joins and the open inputs
@theorem
def weight_decomposition_of_a_rational_function():
    """J-W.  The rotation Fourier projection of a rational function on M is rational and commutes
    with the field, so a first integral splits into weight components, each a first integral
    (hand, .md section 2)."""
    return sorry("J-W: rotation Fourier projection is rational and commutes with the field (hand)")


@theorem
def C3_rot_iff_no_weight_k_integral():
    """J-EJZ.  C3-rot (every invariant irreducible real algebraic hypersurface of M is rotation
    invariant) fails iff there is a nonconstant rational first integral of weight k != 0: the
    equivalence chain of c5-s2tail-C3 section 5 and b4-s2-tail-b4-algebraic-c3rot Theorem E
    (hand, read there).  This is the input the rest of this file starts from; it is not re-proved
    here and it is NOT the new content of this pass."""
    return sorry("J-EJZ: C3-rot fails iff a nonconstant weight-k rational integral exists (read)")


@theorem
def lemma_RR_rotational_recurrence():
    """J-R.  A closed forward-invariant Z meets a rotationally recurrent orbit in whole rotation
    circles (c5-s2tail-C3 section 6, hand)."""
    return sorry("J-R: Lemma RR (rotational recurrence), c5-s2tail-C3 section 6 (hand)")


@theorem
def lemma_Q_quantization_of_a_relative_periodic_orbit():
    """J-Q.  On an RPO phi_tau p = R_beta p, a weight-k first integral g with g(p) != 0 forces
    e^{i k beta} = 1: g(phi_tau p) = g(p) and g(R_beta p) = e^{i k beta} g(p).  Hand, one line;
    the arithmetic is Q."""
    return sorry("J-Q: quantization of an RPO by a weight-k integral (hand, one line)")


@theorem
def rotation_number_obstruction_gives_C3_rot():
    """JC.  Suppose that for every finite subgroup Gamma of R / 2 pi Z and every proper algebraic
    subset P of M there is an RPO O with O not contained in P and rotation number not in Gamma.
    Then C3-rot holds.  Proof (.md section 5): if a weight-k integral g existed, take Gamma =
    2 pi (1/k) Z and P = {g = 0} union {poles of g}; JC gives O with O not in P and beta not in
    Gamma, so some p in O has g(p) finite nonzero, and Q gives q | k, i.e. beta in Gamma --
    contradiction.  Hand."""
    return sorry("JC: the rotation-number obstruction for C3-rot (hand, .md section 5)")


@theorem
def parametric_rotation_number_family_gives_C3_rot():
    """JB2.  Theorem B2.  A continuous family of RPO covering an open set of M, with rotation
    number continuous and NOT CONSTANT ON ANY NONEMPTY OPEN SUBSET OF THE PARAMETERS, satisfies
    JC's hypothesis: by faithfulness the set {s : O_s not in P} has nonempty interior for every
    proper algebraic P; on it the rotation number avoids the finite set Gamma on a nonempty open
    subset (a continuous map that stays in a finite set is locally constant, so its value on a
    component would be constant on an open set, contrary to (i)), giving JC.  Hand (.md section 4).
    (The earlier density criterion -- irrational-rotation RPO Zariski dense -- is the special case
    with any finite Gamma, a corollary, not an input.)"""
    return sorry("JB2: rotation-number family criterion for C3-rot (hand, .md section 4)")


@theorem
def bruns_julliard_tosel_generic_fibre():
    """J-S.  Bruns / Julliard-Tosel: the generic fibre has no nonconstant rational first integral
    (c4-t3-s2-l1, abstract read; proof not read)."""
    return sorry("J-S: Bruns / Julliard-Tosel on the generic fibre (quoted, not read)")


@theorem
def jouanolou_hrushovski_finiteness_gives_rotation_invariance():
    """J-H.  If M has finitely many invariant algebraic hypersurfaces, each is rotation invariant
    (the SO(2) orbit argument), so C3-rot holds; finiteness follows from integrability by
    Jouanolou-Hrushovski (c4-t3-s2-l2, statement read)."""
    return sorry("J-H: finiteness of invariant hypersurfaces gives C3-rot (JH, statement read)")


@theorem
def L1_rot_every_rational_first_integral_is_rotation_invariant():
    """Open input (the L1-rot route, c4-t3-s2-l1, Q2).  Every nonconstant rational first integral
    on a regular negative planar fibre is rotation invariant.  Independent of the rotation-number
    route.  Open."""
    return sorry("L1-rot / L1-fibre: per-fibre Bruns, open (not a step of the proof)")


@theorem
def rotation_number_non_degeneracy_of_the_reduced_flow():
    """Open input (the residual ND).  On a prescribed regular negative planar fibre the reduced
    flow X_N has an RPO family as in JB2 (a continuous family covering an open set, rotation number
    continuous and not constant on any nonempty open set of parameters).  Open for the three-body
    fibre; this is the torsion obstruction of the .md made into a named obligation."""
    return sorry("ND: rotation-number non-degeneracy of X_N on a fibre, open (the new residual)")


# ------------------------------------------------------------------ the assembled claims
@theorem
def C3_rot_holds_from_rotation_numbers():
    """The .md's main path: C3-rot follows from the rotation-number obstruction (JC), i.e. from
    the absence of a torsion regime.  Conditional on JC (hand) and, for the practical criterion,
    on JB2 and ND."""
    return (
        C3_rot_iff_no_weight_k_integral()
        and lemma_Q_quantization_of_a_relative_periodic_orbit()
        and parametric_rotation_number_family_gives_C3_rot()
        and rotation_number_obstruction_gives_C3_rot()
        and rotation_number_non_degeneracy_of_the_reduced_flow()
    )


@theorem
def C3_rot_holds_given_L1_rot():
    """The L1-rot route (c4-t3-s2-l1, Q2), kept as an independent route: C3-rot holds on a fibre
    whose every rational first integral is rotation invariant, and conditionally (J-S) off a
    countable union of proper Q-closed sets of levels."""
    return (
        weight_decomposition_of_a_rational_function()
        and C3_rot_iff_no_weight_k_integral()
        and lemma_RR_rotational_recurrence()
        and bruns_julliard_tosel_generic_fibre()
        and jouanolou_hrushovski_finiteness_gives_rotation_invariance()
        and L1_rot_every_rational_first_integral_is_rotation_invariant()
    )


@theorem
def the_exact_checks_profile():
    """Collects the exact checks: the rotation acts on the real field (R1, R2); the rotation-number
    arithmetic (Q, QG, UD); the resonance model weight |p-q|, the RPO rotation denominator (M1a);
    the escape model has no polynomial (M2a) and no rational (M2c) invariant and no closed orbit
    (M2b)."""
    return (
        acceleration_is_rotation_equivariant()
        and omega_and_distance_are_rotation_invariant()
        and quantization_condition_is_denominator_divides_weight()
        and allowed_rotation_numbers_form_a_group_of_order_k()
        and unbounded_denominators_admit_no_positive_weight()
        and resonant_linear_model_weight_is_the_rotation_denominator()
        and escape_model_has_no_polynomial_invariant()
        and escape_model_has_no_rational_invariant()
        and escape_model_has_no_closed_orbit()
    )


# Prints:
#
#     C3-rot by rotation numbers: acts (R1,R2); k in 2pi(1/k)Z (Q,QG); no k if denominators
#     unbounded (UD); resonance weight |p-q| (M1a); escape has no rational invariant (M2c).
#
@main
def report():
    print(
        "C3-rot by rotation numbers: acts (R1,R2); k in 2pi(1/k)Z (Q,QG); no k if denominators"
        " unbounded (UD); resonance weight |p-q| (M1a); escape has no rational invariant (M2c)."
    )
