"""Leaf b4-s2-tail-b4-algebraic-c3rot: C3-rot, no shifting algebraic integral on a fibre.

Exact checks (Fractions, no float) of the algebra behind the hand proof in the .md:

  R1. The three-body acceleration is rotation-equivariant: acc(R_alpha q) = R_alpha acc(q), at an
      exact rational configuration with integer mutual distances, and the exact rational rotation
      (cos, sin) = (3/5, 4/5). This is what lets the rotation act on the fibre M and commute with
      the field, and makes "weight" (rotation Fourier mode) well defined.
  R2. Omega = (q12 x v12) and r12^2 are rotation invariant, so Omega is a function on N (the
      angular velocity of the reduced flow is a weight-0 object).
  T1. Toy model, isotropic planar oscillator (x' = u, y' = w, u' = -x, w' = -y), rotation
      equivariant. Its x-energy E_x = x^2 + u^2 is a first integral whose level set {E_x = c} is an
      invariant curve that is NOT rotation invariant; and g = (x + i y)^2 + (u + i w)^2 is a
      nonconstant weight-2 rational first integral. So the toy "C3-rot" FAILS, exactly as the
      equivalence of the .md predicts.
  T2. The sigma_Z construction on the toy: for Z = {E_x = c} the rotation-angle polynomial P_p(w),
      w = e^{i theta}, has degree 2 in w with the weight-j coefficients; its "product of roots"
      sigma_Z = const/lead equals conj(g)/g, a rational, nonconstant, weight-(-4) first integral.
      Checked by exact complex arithmetic at a rational point.

Joins made by reading (no program checks them; see the .md):

  J-W. The weight (rotation Fourier) decomposition of a rational function on M; a first integral
       splits into weight components, each again a first integral (hand, .md Lemma W).
  J-Z. sigma_Z is a rational first integral of weight -D != 0 (hand, .md Proposition Z; T2 checks
       one instance).
  J-E. C3-rot fails iff M has a non-rotation-invariant invariant algebraic hypersurface; the
       cohomological reformulation (open V in N, k >= 1, semialgebraic u with X_N u = -i k Omega u)
       is the "iff" of c5-s2tail-C3 section 5 (hand).
  J-R. Lemma RR: a closed forward-invariant set meets a rotationally recurrent orbit in whole
       rotation circles (c5-s2tail-C3 section 6, hand).
  J-S. Bruns / Julliard-Tosel: no nonconstant rational first integral on the generic fibre
       (c4-t3-s2-l1, abstract read; proof not read).

Open input, a named sorry (an open problem, not a step of any proof here):

  L1-rot. Every nonconstant rational first integral on a regular negative planar fibre is rotation
          invariant. Equivalently (md Theorem E) C3-rot itself. Implied by L1-fibre = Q2.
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
    """Exact rank of a matrix of Fractions."""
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
COS, SIN = Q(3, 5), Q(4, 5)  # 3-4-5 rotation


@theorem
def acceleration_is_rotation_equivariant():
    """R1. acc(R_alpha q) = R_alpha acc(q), exact, masses (2,3,5), q = (0,0),(3,0),(0,4),
    (cos,sin) = (3/5,4/5). Rotating the configuration rotates the accelerations; the field
    (v, acc) commutes with the rotation, and so does the flow."""
    qr = [rot(p, COS, SIN) for p in CONFIG]
    a = acc(CONFIG, MASSES, DIST)
    ar = acc(qr, MASSES, DIST)
    return [rot(ai, COS, SIN) for ai in a] == ar


@theorem
def pair_angular_velocity_and_distance_are_rotation_invariant():
    """R2. q12 x v12 and |q12|^2 are unchanged by rotation, so Omega = (q12 x v12)/r12^2 is a
    weight-0 function on M, i.e. a function on the reduced fibre N."""
    q12 = (CONFIG[0][0] - CONFIG[1][0], CONFIG[0][1] - CONFIG[1][1])
    v12 = (Q(4), Q(-3))
    r12 = rot(q12, COS, SIN)
    s12 = rot(v12, COS, SIN)
    return cross(r12, s12) == cross(q12, v12) and r12[0] ** 2 + r12[1] ** 2 == (
        q12[0] ** 2 + q12[1] ** 2
    )


# ---------------------------------------------------------- toy: isotropic planar oscillator
# Field x' = u, y' = w, u' = -x, w' = -y. g = (x + i y)^2 + (u + i w)^2.
def osc_g(p):
    """g = (x+iy)^2 + (u+iw)^2 as an exact complex (re, im)."""
    x, y, u, w = p
    return (x * x - y * y + u * u - w * w, 2 * x * y + 2 * u * w)


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def rot4(p, c, s):
    """Rotate (x, y, u, w) by (c, s)."""
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2] * c - p[3] * s, p[2] * s + p[3] * c)


P_TOY = (Q(2), Q(-1), Q(1, 3), Q(5))


@theorem
def x_energy_is_a_first_integral_and_is_not_rotation_invariant():
    """T1a. For the isotropic oscillator, E_x = x^2 + u^2 has d/dt E_x = 2x u + 2u(-x) = 0, so
    {E_x = c} is an invariant curve; and E_x(R_alpha p) != E_x(p) in general, so it is not
    rotation invariant. (d/dt E_x = 0 is the polynomial identity checked below.)"""
    x, _y, u, _w = P_TOY
    de = 2 * x * u + 2 * u * (-x)  # = 0
    ex = x * x + u * u
    exr = rot4(P_TOY, COS, SIN)
    ex_rot = exr[0] ** 2 + exr[2] ** 2
    return de == 0 and ex_rot != ex


@theorem
def the_complex_energy_is_a_weight_two_first_integral():
    """T1b. g = (x+iy)^2 + (u+iw)^2 has d/dt g = 2(x+iy)(u+iw) + 2(u+iw)(-(x+iy)) = 0 (so g is a
    first integral), and g(R_alpha p) = e^{2i alpha} g(p) (weight 2), so g is a nonconstant
    non-rotation-invariant rational first integral. The toy "C3-rot" fails, as the equivalence
    predicts."""
    x, y, u, w = P_TOY
    term1 = cmul((x, y), (u, w))
    term2 = cmul((u, w), (-x, -y))
    dg = (2 * (term1[0] + term2[0]), 2 * (term1[1] + term2[1]))  # = (0, 0)
    e2ia = (COS * COS - SIN * SIN, 2 * COS * SIN)  # e^{2i alpha}
    g = osc_g(P_TOY)
    g_rot = osc_g(rot4(P_TOY, COS, SIN))
    return dg == (0, 0) and g_rot == cmul(e2ia, g) and g != (0, 0)


@theorem
def sigma_Z_for_the_toy_energy_curve_is_conj_g_over_g():
    """T2. For Z = {E_x = c}, with w = e^{i theta} the angle variable, P_p(w) = E_x(R_theta p) - c
    is quadratic in w = e^{2i theta}. Writing A = x^2+u^2, B = y^2+w^2, C = xy+uw, the roots'
    product is const/lead = ((A-B)/4 - i C/2) / ((A-B)/4 + i C/2) = conj(g)/g. This is the sigma_Z
    of .md Proposition Z: rational, nonconstant, and of weight -4."""
    x, y, u, w = P_TOY
    a = x * x + u * u
    b = y * y + w * w
    c = x * y + u * w
    lead = ((a - b) / 4, c / 2)
    const = ((a - b) / 4, -c / 2)
    sigma = cdiv(const, lead)
    g = osc_g(P_TOY)
    conj_g_over_g = cdiv((g[0], -g[1]), g)
    # nonconstant: its rotation by the 3-4-5 angle moves it (weight -4)
    gr = osc_g(rot4(P_TOY, COS, SIN))
    sigma_rot = cdiv((gr[0], -gr[1]), gr)
    return sigma == conj_g_over_g and sigma != (0, 0) and sigma_rot != sigma


@theorem
def uniform_rotation_toy_has_no_weight_k_integral():
    """T3. Toy z' = i z (x' = -y, y' = x) on R^2: the orbits are the circles |z| = const, so every
    invariant function is a function of |z|^2, hence rotation invariant (weight 0): no weight-k
    (k != 0) integral. Equivalently, the rotation generator Y = -y d/dx + x d/dy has kernel of
    dimension 1 on the even-degree monomials of degree <= 4 (spanned by (x^2+y^2)^{deg/2}) and
    dimension 0 on the odd-degree ones; every invariant polynomial is in x^2 + y^2, and a weight-k
    polynomial with k != 0 cannot be constant on a circle. The toy "C3-rot" holds here."""

    def monomials(deg):
        return [(i, deg - i) for i in range(deg + 1)]

    ok = True
    for deg in range(1, 5):
        cols = monomials(deg)
        idx = {m: k for k, m in enumerate(cols)}
        rows = []
        for m in cols:
            i, j = m
            v = [Q(0)] * len(cols)
            if i >= 1:
                v[idx[(i - 1, j + 1)]] += -i
            if j >= 1:
                v[idx[(i + 1, j - 1)]] += j
            rows.append(v)
        kernel = len(cols) - _q_rank(rows)
        ok = ok and kernel == (1 if deg % 2 == 0 else 0)
    return ok


# ------------------------------------------------------------------ named joins and the open input
@theorem
def weight_decomposition_of_a_rational_function():
    """J-W. On M the rotation acts; the Cauchy (Fourier) projection of a rational function onto its
    weight-j part is rational, and X commutes with the rotation, so a first integral splits into
    weight components, each a first integral (hand, .md Lemma W)."""
    return sorry("J-W: rotation Fourier projection is rational and commutes with the field (hand)")


@theorem
def C3_rot_iff_no_weight_k_rational_first_integral():
    """J-Z + J-E. C3-rot on M iff M has no nonconstant rational first integral of weight k != 0
    (equivalently, every rational first integral on M is rotation invariant). Proposition Z gives
    weight-k from a non-rotation-invariant hypersurface; a level set of a weight-k integral gives
    the hypersurface back (hand, .md Theorems E and the reduction)."""
    return sorry("J-Z, J-E: the equivalence C3-rot <=> no weight-k rational first integral (hand)")


@theorem
def lemma_RR_rotational_recurrence():
    """J-R. A closed forward-invariant Z meets a rotationally recurrent orbit in whole rotation
    circles; so the non-rotation-invariant part of Z carries no rotationally recurrent point (C3
    section 6, hand)."""
    return sorry("J-R: Lemma RR (rotational recurrence), c5-s2tail-C3 section 6 (hand)")


@theorem
def bruns_julliard_tosel_generic_fibre():
    """J-S. Bruns / Julliard-Tosel: the generic fibre has no nonconstant rational first integral
    (c4-t3-s2-l1, abstract read; proof not read)."""
    return sorry("J-S: Bruns / Julliard-Tosel on the generic fibre (quoted, not read)")


@theorem
def L1_rot_every_rational_first_integral_is_rotation_invariant():
    """Open input. Every nonconstant rational first integral on a regular negative planar fibre is
    rotation invariant. Equivalent to C3-rot, and implied by L1-fibre (= Q2). Open."""
    return sorry("L1-rot / L1-fibre: per-fibre Bruns, open (not a step of the proof)")


@theorem
def C3_rot_holds_given_L1_rot():
    """The .md reduction: on a fibre whose every rational first integral is rotation invariant,
    C3-rot holds. Conditional on the open input L1-rot; on the generic fibre L1-rot follows from
    J-S."""
    return (
        weight_decomposition_of_a_rational_function()
        and C3_rot_iff_no_weight_k_rational_first_integral()
        and lemma_RR_rotational_recurrence()
        and bruns_julliard_tosel_generic_fibre()
        and L1_rot_every_rational_first_integral_is_rotation_invariant()
    )


@theorem
def the_equivalence_and_its_toy_instances():
    """Collects the exact checks: the rotation acts on the real field (R1, R2), a non-rotation-
    invariant invariant curve forces a weight-k first integral and the toy exhibits both (T1, T2),
    and the rotation-only toy has neither (T3)."""
    return (
        acceleration_is_rotation_equivariant()
        and pair_angular_velocity_and_distance_are_rotation_invariant()
        and x_energy_is_a_first_integral_and_is_not_rotation_invariant()
        and the_complex_energy_is_a_weight_two_first_integral()
        and sigma_Z_for_the_toy_energy_curve_is_conj_g_over_g()
        and uniform_rotation_toy_has_no_weight_k_integral()
    )


# Prints:
#
#     C3-rot equivalence: rotation acts (R1,R2); toy C3-rot fails (T1,T2) and holds (T3).
#
@main
def report():
    print("C3-rot equivalence: rotation acts (R1,R2); toy C3-rot fails (T1,T2) and holds (T3).")
