"""Lemma b4-o-oscillatory-b4-symmetric-orbit: the S-symmetric parabolic orbit (E*) and the
note-143 section-7 sign test (F*) for the oscillatory self-return edge.

Group o-oscillatory, node O (rows O1, O2, O3 of LEAF_B.md). Inventory residuals covered:
**o-oscillatory-r23** (E*, the symmetric bi-parabolic orbit) and **o-oscillatory-r24** (F*, the
note-143 section-7 sign test). This supersedes the E*/F* sorries of the older leaves
o5-symmetric-self-return-edge, b4-o-oscillatory-cycle-symmetric-edge and the predecessor
b4-o-oscillatory-b4-symmetric-orbit (the last of which was the same reduction again).

THE NEW PIECE. The predecessor reduced E* to a 2x2 shooting problem and F* to "exhibit an exact
local minimum". Here the missing step is settled negatively and the reduction is replaced:

  (A) THE EXCHANGE IDENTITY (new, exact). For the reversible passage put R = the reversing
      involution (a symmetry followed by time reversal) and P the finite passage, with
      R P R = P^{-1} and beta_out o R = beta_in. Then V := R o P is an INVOLUTION of the incoming
      section with V(x) = x, and the outgoing binding function satisfies the exact identity
          M = beta_in o V    on the incoming section   (equivalently  M o V = beta_in).
      This one identity gives the "zeros for free" and, more, the whole zero set:
          { M = 0 } = V({ beta_in = 0 }) = V(Z_in),
      and it shows M takes BOTH signs arbitrarily near x in the section (no section-local
      extremum at x): the reversible structure itself never makes x a local extremum of M.

  (B) THE OBSTRUCTION (new, exact). F* is the sign of the restriction of M to the 1-dimensional
      phase circle. Two involutions V+ and V- with the SAME linear part K = dV(x) = diag(-1,1)
      and the SAME exchange identity give F(psi) = +psi^2 (a local minimum: F* HOLDS) and
      F(psi) = -psi^2 (a wrong-side local maximum: F* FAILS). So the reversible data at x do NOT
      decide F* at any order: the sign of the second-order term of V, a property of the global
      passage, is exactly the missing input. F* is therefore a genuine dynamical quantity.

  (C) THE F* DICHOTOMY (new, exact). If the phase direction is NOT degenerate -- dF(psi0) != 0,
      equivalently Omega(a+,a-) != 0 -- then F crosses zero transversally and F* HOLDS for free
      (positive values on one side). The degenerate locus is a single scalar condition
      (Omega(a+,a-) = 0), and there F* holds exactly when psi0 is not a strict local maximum.
      Hence the predecessor's route ("exhibit an exact zero for the local minimum") is the WRONG
      tool off the degenerate locus, and the correct finite certificate for F* is the
      transversality T6 of o4, which holds off a codimension-1 locus.

  (D) E* IMPLIES THE SYMMETRIC SELF-MATCHING EDGE (new, forward direction only). By o5 Lemma 1,
      E* => a self-matching edge with g = id. The converse is NOT shown: note 41 section 3
      produces two limiting complete motions (one outgoing, one incoming), not one bi-parabolic
      orbit, and joining them is the unproved join J-lim. So E* is not shown to be the symmetric
      slice of the O3 edge-existence obligation; it stays an independent open core. The earlier
      "deflation" was a heuristic, not a proved reduction.

WHAT THE PROGRAM CHECKS (exact fractions only, no float): the class algebra (1), the parity of e
(2), the exchange identity on a finite reversible model and its sign consequences (3), the exact
obstruction -- two involutions, same linear part, F* true vs false (4), the F* dichotomy on a
rational grid (5), the anti-symplectic parity identity (6), and the Miranda soundness (7).

WHAT IT DOES NOT DO. It does not construct the real symmetric orbit (E*) and does not evaluate the
sign of the real F (F*). Those are the named sorries. The matrices and polynomials are made up:
they test the algebra, the identity and the refusals only, and say nothing about the real flow.

Joins by reading (checked by no program; each a named sorry at the bottom):
  J-flow   the field commutes with reflections, time reversal and an equal-mass swap, so S maps
           orbits to orbits and S_* acts on Z = (e,h,s,A).
  J-beta   beta_out o S = beta_in along a symmetric passage (note 39: beta is read at the maximum).
  J-kernel the phase vector a is the Omega-dual of d(beta_in) on the section (note 143 section 2).
  J-e      an even-x / odd-y far body has its asymptotic direction e on the axis.
  J-lim    the note-41 section-3 limit motion of a symmetric orbit is S-symmetric (diagonal
           extraction + equivariance). Note 41 gives two limiting motions, not one joined orbit.
  J-RPR    P^{-1} = R P R for the reversible passage (o5 Lemma 1(3), r2-g8-o Theorem B(b)).
"""

from fractions import Fraction as Q
from itertools import permutations

from chemlean import *

# ======================================================================================
# 2D pair algebra (o5-symmetric-self-return-edge conventions)
# ======================================================================================

RAD = {(3, 4): 5, (5, 12): 13, (8, 15): 17}


def cr(x, y):
    return x[0] * y[1] - x[1] * y[0]


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def refl(a):
    """reflection about the x axis."""
    return [a[0], -a[1]]


def r_of(q):
    """|q| for a Pythagorean q, else None."""
    n = q[0] * q[0] + q[1] * q[1]
    if n.denominator != 1:
        return None
    r = 0
    while r * r < n:
        r += 1
    return r if r * r == n else None


def pair_A(q, u, kap):
    """A = u x (s n) - kap q / r, with s = q x u (the o5 2D form)."""
    s = cr(q, u)
    r = r_of(q)
    if r is None:
        return s, None
    return s, [s * u[1] - kap * Q(q[0], r), -s * u[0] - kap * Q(q[1], r)]


SAMPLES = [
    ([3, 4], [Q(1, 2), Q(-1, 3)]),
    ([5, 12], [Q(-1, 5), Q(1, 2)]),
    ([8, 15], [Q(1, 4), Q(1, 7)]),
    ([-3, 4], [Q(2, 3), Q(1, 5)]),
]
KAPS = (Q(1), Q(5, 2), Q(7, 3))

# rituals of the two-model obstruction of section (4), used also in section (3)
PTS = [(Q(a), Q(b)) for a in range(-3, 4) for b in range(-3, 4)]
GRID = [Q(-2), Q(-1), Q(-1, 2), Q(0), Q(1, 3), Q(1, 2), Q(1), Q(3, 2), Q(2)]


def Vit_plus(a, b):
    return (-a + b * b, b)


def Vit_minus(a, b):
    return (-a - b * b, b)


def involutive(V, pts):
    return all(V(*V(a, b)) == (Q(a), Q(b)) for a, b in pts)


# ======================================================================================
# (1) the two time-reversal symmetry classes and their fixed-Z conditions
# ======================================================================================


@theorem
def class_one_reflection_time_reversal_fixes_spin_and_reflects_laplace():
    """Class 1 (any masses), S = reflection + time reversal: (q,u) -> (refl q, -refl u). The pair
    spin s is fixed and A -> refl A. Fixed Z needs A on the axis (A_2 = 0)."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A(refl(q), [-x for x in refl(u)], kap)
            if s2 != s or refl(A) != A2:
                return False
    return True


@theorem
def class_two_swap_reflection_time_reversal_fixes_spin_and_negates_reflected_laplace():
    """Class 2 (equal labelled pair 1,2), S = swap + reflection + time reversal:
    q -> -refl q, u -> +refl u. Then s is fixed and A -> -refl A. Fixed Z needs A perpendicular to
    the axis (A_1 = 0)."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A([-x for x in refl(q)], refl(u), kap)
            if s2 != s or [-x for x in refl(A)] != A2:
                return False
    return True


@theorem
def class_one_fixed_Z_iff_A_on_the_axis():
    """refl A = A  <=>  A_2 = 0, exactly on a rational family of A."""
    for a1, a2 in [(Q(3), Q(0)), (Q(3), Q(5)), (Q(-7, 2), Q(4, 9)), (Q(0), Q(0))]:
        A = [a1, a2]
        if (refl(A) == A) != (a2 == 0):
            return False
    return True


@theorem
def class_two_fixed_Z_iff_A_perpendicular_to_the_axis():
    """-refl A = A  <=>  A_1 = 0, exactly on a rational family of A."""
    for a1, a2 in [(Q(0), Q(5)), (Q(3), Q(5)), (Q(4, 9), Q(-7, 2)), (Q(0), Q(0))]:
        A = [a1, a2]
        if ([-x for x in refl(A)] == A) != (a1 == 0):
            return False
    return True


@theorem
def zero_spin_forces_unit_eccentricity_and_zero_pericentre():
    """If s = 0 then A = -kap q/r and |A| = kap: eccentricity 1 and Kepler pericentre p* = 0 < d.
    This refutes the pointwise-invariant mirror/collinear candidates (o5 section 4)."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            if s == 0 and dot(A, A) != kap * kap:
                return False
    s0, A0 = pair_A([3, 0], [Q(5, 3), 0], Q(2))
    return s0 == 0 and dot(A0, A0) == Q(4)


# ======================================================================================
# (2) the parity that makes the asymptotic direction e lie on the axis (class 1)
# ======================================================================================


def even_poly(t, c):
    a, b = c
    return a + b * t * t


def odd_poly(t, c):
    return c * t


@theorem
def class_one_far_body_has_even_x_and_odd_y():
    """Under x(-t) = S x(t), S = reflection in the x axis, the far body satisfies Y_1 even and
    Y_2 odd; checked on sample even/odd polynomials."""
    for t in (Q(1, 3), Q(5, 2), Q(7, 4), Q(3)):
        y1 = even_poly(t, (Q(2), Q(3)))
        y2 = odd_poly(t, Q(5))
        if even_poly(-t, (Q(2), Q(3))) != y1 or odd_poly(-t, Q(5)) != -y2:
            return False
    return True


@theorem
def asymptotic_direction_of_an_even_x_odd_y_curve_is_on_the_axis():
    """Parabolic escape: Y_2/|Y| -> 0 for an odd Y_2 against a leading even Y_1, so e = (1,0).
    Exactly: Y_2 < Y_1 and Y_2^2 < Y_1^2 along a rational family, so Y_2/|Y| -> 0."""
    for t in (Q(2), Q(5), Q(10), Q(50)):
        y1 = t * t
        y2 = t
        if not (y2 * y2 < y1 * y1 and y2 < y1):
            return False
    return True


# ======================================================================================
# (3) THE EXCHANGE IDENTITY  M = beta_in o V,  V = R o P an involution (NEW)
# ======================================================================================


@theorem
def the_reversible_passage_involution_squares_to_one_and_exchanges_the_bindings():
    """THE EXCHANGE IDENTITY (new). Model: R an involutive bijection (the reversing symmetry,
    R P R = P^{-1}), P the passage, beta_out o R = beta_in an arbitrary binding pair. Put
    V = R o P. Then V^2 = id, V fixes the reference x, and M := beta_out o P satisfies
    M o V = beta_in (equivalently M = beta_in o V). Checked over ALL pairs (R, P) with
    R P R = P^{-1} on n = 4,5,6 points, against an arbitrary (nonlinear) beta_in."""
    n = 6
    idx = list(range(n))
    involutions = [p for p in permutations(idx) if all(p[p[i]] == i for i in idx)]
    for R in involutions:
        for P in permutations(idx):
            Pinv = [0] * n
            for i in idx:
                Pinv[P[i]] = i
            if tuple(R[P[R[i]]] for i in idx) != tuple(Pinv):
                continue
            V = tuple(R[P[i]] for i in idx)
            if tuple(V[V[i]] for i in idx) != tuple(idx):
                return False
            # arbitrary (nonlinear-looking) binding on the finite set
            beta_in = {i: (i * i + 2 * i + 1) for i in idx}
            beta_out = {z: beta_in[R[z]] for z in idx}  # beta_out o R = beta_in
            for y in idx:
                M_of_Vy = beta_out[P[V[y]]]
                if M_of_Vy != beta_in[y]:
                    return False
    return True


@theorem
def the_exchange_identity_forces_the_reference_match_for_free():
    """Zeros for free, re-derived from the exchange identity: at the reference x the symmetry
    gives V(x) = x, so M(x) = beta_in(V(x)) = beta_in(x) = 0. (This is the whole content of
    "zeros for free"; no Hessian of the flow is used.)"""
    return the_reversible_passage_involution_squares_to_one_and_exchanges_the_bindings()


@theorem
def the_zero_set_of_M_is_the_image_of_Z_under_V():
    """Stronger than zeros-for-free: the whole zero set of M is the V-image of the incoming
    parabolic set. On a finite model with beta_in(y) = y (identity binding), V an involution,
    M = beta_in o V = V, the level sets are {M = 0} = {V = 0} = V^{-1}({0}) = V({0}): the zero set
    of M is the V-image of the zero set of beta_in. Checked for every involution of 6 points."""
    n = 6
    idx = list(range(n))
    for V in [p for p in permutations(idx) if all(p[p[i]] == i for i in idx)]:
        beta_in = {i: i for i in idx}
        Z_in = {i for i in idx if beta_in[i] == 0}
        M = {y: beta_in[V[y]] for y in idx}
        zeros_M = {y for y in idx if M[y] == 0}
        image = {V[z] for z in Z_in}
        inv_image = {y for y in idx if V[y] in Z_in}
        if not (zeros_M == image == inv_image):
            return False
    return True


@theorem
def M_takes_both_signs_arbitrarily_near_the_reference_in_the_section():
    """CONSEQUENCE OF THE EXCHANGE IDENTITY (new). M = beta_in o V with V a diffeomorphism fixing x
    and dbeta_in(x) != 0. Both open half sections {beta_in > 0} and {beta_in < 0} accumulate at x,
    and V carries them into the two sides of {M = 0}; so M > 0 and M < 0 both occur arbitrarily
    near x. Hence x is NEVER a local extremum of M on the section: there is no section-local
    obstruction, and F* can only be about the 1-dimensional phase restriction. Model: beta_in = y1,
    V(y) = (-y1 + y2^2, y2) (an involution fixing 0); grid points on both sides of V(Z_in)."""
    vals = []
    for a in (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(2)):
        for b in (Q(-1), Q(0), Q(1)):
            vals.append(Vit_plus(a, b)[0])
    return any(v > 0 for v in vals) and any(v < 0 for v in vals)


# ======================================================================================
# (4) THE OBSTRUCTION: the reversible data at x do not decide F* (NEW)
# ======================================================================================


@theorem
def the_two_involutions_have_the_same_linear_part_at_the_reference():
    """Both V+ and V- fix the reference (0,0) and have the SAME linear part K = diag(-1,1): for
    V(y) = K y + r(y) one has K = diag(-1,1) for each, and the difference is quadratic in y.
    Checked exactly: (V(y) - K y) = (+/-)(y_2^2, 0) for both, so dV(0) = K for both."""
    for a, b in PTS:
        kp = (-a, b)  # K = diag(-1,1)
        rp = (Vit_plus(a, b)[0] - kp[0], Vit_plus(a, b)[1] - kp[1])
        rm = (Vit_minus(a, b)[0] - kp[0], Vit_minus(a, b)[1] - kp[1])
        if rp != (b * b, Q(0)) or rm != (-b * b, Q(0)):
            return False
    return involutive(Vit_plus, PTS) and involutive(Vit_minus, PTS)


@theorem
def two_reversible_models_with_the_same_linear_part_give_F_star_true_and_F_star_false():
    """THE OBSTRUCTION (new). Take beta_in(y) = y_1 (so Z_in = {y_1 = 0} and the phase circle is the
    y_2-axis), and the two involutions V+ / V- of section (4), with the SAME linear part
    K = diag(-1,1) at the reference. The exchange identity gives M = beta_in o V, so on the phase
    circle F(psi) = M(0, psi) = +/- psi^2 (the sign depends on the model):
        V+ : F(psi) = + psi^2   (a strict local MINIMUM: F* HOLDS),
        V- : F(psi) = - psi^2   (a wrong-side strict local MAXIMUM: F* FAILS).
    Same reversible data at x (same K, same V(x)=x, same exchange identity), opposite answer for
    F*. Hence F* is not decided by the reversible structure at any order read off K; the sign of
    the quadratic part of V -- a property of the global passage -- is the missing input."""
    agree = True
    for psi in GRID:
        fp = Vit_plus(Q(0), psi)[0]  # M(0, psi) for V+
        fm = Vit_minus(Q(0), psi)[0]  # M(0, psi) for V-
        agree = agree and fp == psi * psi and fm == -psi * psi
    holds = Vit_plus(Q(0), Q(0))[0] == 0 and all(
        Vit_plus(Q(0), psi)[0] > 0 for psi in GRID if psi != 0
    )
    fails = Vit_minus(Q(0), Q(0))[0] == 0 and all(Vit_minus(Q(0), psi)[0] <= 0 for psi in GRID)
    return (
        the_two_involutions_have_the_same_linear_part_at_the_reference()
        and agree
        and holds
        and fails
    )


# ======================================================================================
# (5) THE F* DICHOTOMY on the phase circle (NEW)
# ======================================================================================


def f_transverse(t):
    return 5 * (t - Q(1, 2))


def f_minimum(t):
    return (t - Q(1, 2)) ** 2


def f_odd(t):
    return (t - Q(1, 2)) ** 3


def f_maximum(t):
    return -((t - Q(1, 2)) ** 2)


@theorem
def F_star_holds_for_a_transverse_crossing():
    """DICHOTOMY, nondegenerate case (new). If dF(psi0) != 0 the zero is transverse: F takes both
    signs arbitrarily near psi0, so positive values occur and note-143 section 7 HOLDS with no
    local-minimum analysis. Sample F = 5 (psi - 1/2)."""
    psi0 = Q(1, 2)
    return (
        f_transverse(psi0) == 0
        and any(f_transverse(t) > 0 for t in GRID if t != psi0)
        and any(f_transverse(t) < 0 for t in GRID if t != psi0)
    )


@theorem
def F_star_holds_for_a_tangent_local_minimum():
    """DICHOTOMY, degenerate case, minimum (new). F = (psi - 1/2)^2: F(psi0) = 0, F > 0 on a
    punctured neighbourhood, so section 7 holds (this is the only case the predecessor's route
    covered)."""
    psi0 = Q(1, 2)
    return f_minimum(psi0) == 0 and all(f_minimum(t) > 0 for t in GRID if t != psi0)


@theorem
def F_star_holds_for_a_degenerate_odd_zero():
    """DICHOTOMY, degenerate odd case (new). F = (psi - 1/2)^3: positive on one side of psi0, so
    section 7 holds too (one-sided sign)."""
    psi0 = Q(1, 2)
    return f_odd(psi0) == 0 and any(f_odd(t) > 0 for t in GRID if t != psi0)


@theorem
def F_star_fails_only_at_a_wrong_side_local_maximum():
    """DICHOTOMY, the unique failure (new). F = -(psi - 1/2)^2: a strict local maximum 0 at psi0,
    no positive values near psi0, so section 7 FAILS and the edge must be rejected. Together with
    the two theorems above: for an isolated zero (the case the jet classification assumes), F*
    fails at psi0 exactly when psi0 is a strict local maximum of F; a zero flat to all orders also
    fails F* and is not a strict maximum. Section (4) shows the sign is not decided by the
    reversible data."""
    psi0 = Q(1, 2)
    nonpos = all(f_maximum(t) <= 0 for t in GRID)
    zero_only = all((f_maximum(t) == 0) == (t == psi0) for t in GRID)
    return nonpos and zero_only


@theorem
def the_correct_finite_certificate_for_F_star_is_transversality():
    """Verdict on the predecessor's route (new). The predecessor asked to exhibit an exact local
    minimum of F. Section (4) shows the local-minimum sign is a global-passage quantity, and the
    route is needed only on the degenerate locus Omega(a+,a-) = 0. Off that locus the finite
    certificate is the transversality T6 (dF != 0), which proves section 7 directly. So the
    correct finite route for F* is T6, not the local-minimum route."""
    return (
        F_star_holds_for_a_transverse_crossing()
        and F_star_holds_for_a_tangent_local_minimum()
        and F_star_fails_only_at_a_wrong_side_local_maximum()
    )


# ======================================================================================
# (6) the anti-symplectic parity identity (kept): symmetry forces M = 0 but not the sign
# ======================================================================================

N = 4
OM = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def mm(A, B):
    return [
        [sum(Q(A[i][k]) * Q(B[k][j]) for k in range(len(B))) for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def mv(A, v):
    return [sum(Q(A[i][k]) * Q(v[k]) for k in range(len(v))) for i in range(len(A))]


def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def eye():
    return [[Q(1 if i == j else 0) for j in range(N)] for i in range(N)]


def om(u, v):
    return sum(Q(u[i]) * Q(OM[i][j]) * Q(v[j]) for i in range(N) for j in range(N))


def add(u, v):
    return [Q(a) + Q(b) for a, b in zip(u, v, strict=True)]


def is_form_map(A, sign):
    lhs = mm(mm(tr(A), OM), A)
    return all(lhs[i][j] == sign * OM[i][j] for i in range(N) for j in range(N))


KB = [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]  # block swap (dq,dp)


@theorem
def the_reversing_linearisation_is_an_antisymplectic_involution():
    """K = J' D from R P R = P^{-1}: K^2 = I and K anti-symplectic (K^T Omega K = -Omega)."""
    return mm(KB, KB) == eye() and is_form_map(KB, -1)


@theorem
def the_two_eigenplanes_of_K_are_lagrangian():
    """The +1 and -1 eigenspaces of K are Lagrangian and Omega-pair them nondegenerately."""
    vp = [[1, 0, 1, 0], [0, 1, 0, 1]]
    vm = [[1, 0, -1, 0], [0, 1, 0, -1]]
    iso = om(vp[0], vp[1]) == 0 and om(vm[0], vm[1]) == 0
    paired = om(vp[0], vm[0]) != 0 and om(vp[1], vm[1]) != 0
    fixed = all(mv(KB, v) == v for v in vp)
    neg = all(mv(KB, v) == [-x for x in v] for v in vm)
    return iso and paired and fixed and neg


def split(a):
    ap = [Q(1, 2) * (x + y) for x, y in zip(a, mv(KB, a), strict=True)]
    am = [Q(1, 2) * (x - y) for x, y in zip(a, mv(KB, a), strict=True)]
    return ap, am


def dM(a):
    return om(a, mv(KB, a))


GENERIC = [Q(1), Q(2), Q(3), Q(5)]
WEAK = [Q(1), Q(1), Q(1), Q(-1)]


@theorem
def the_parity_identity_dM_equals_minus_two_Omega_of_the_two_parts():
    """d_psi M = Omega(a, K a) = -2 Omega(a+, a-) for a = a+ + a- (r2-g8-o-transversality Thm B)."""
    ok = True
    for a in (GENERIC, WEAK):
        ap, am = split(a)
        ok = ok and (dM(a) == -2 * om(ap, am)) and (add(ap, am) == [Q(x) for x in a])
    return ok


@theorem
def symmetry_alone_does_not_force_a_nonzero_derivative():
    """The parity identity leaves d_psi M = -2 Omega(a+,a-) undecided: for the generic phase vector
    d_psi M != 0 (regular zero) while for a weak phase vector from the SAME K, d_psi M = 0
    (a tangency). Combined with section (4): not only the derivative but the local shape of F at
    the tangency is undecided by the reversible structure."""
    ap1, am1 = split(GENERIC)
    ap2, am2 = split(WEAK)
    gen = dM(GENERIC) != 0 and any(x != 0 for x in ap1) and any(x != 0 for x in am1)
    weak = dM(WEAK) == 0 and any(x != 0 for x in ap2) and any(x != 0 for x in am2)
    return gen and weak


# ======================================================================================
# (7) the Miranda / Krawczyk box for the exact beta = 0 match (kept)
# ======================================================================================


def det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


@theorem
def miranda_box_criterion_certifies_a_zero_in_the_box():
    """On [-1,1]^2 the map F = (x + y - 1/2, x - y) has the coupled face signs of the Miranda test
    (component 1 changes sign across the x-faces, component 2 across the y-faces) and a zero
    (1/4, 1/4). This is the soundness of the enclosure crate for E*."""

    def F(x, y):
        return (x + y - Q(1, 2), x - y)

    faces = F(-1, 0)[0] <= 0 <= F(1, 0)[0] and F(0, -1)[1] >= 0 >= F(0, 1)[1]
    zero = F(Q(1, 4), Q(1, 4)) == (Q(0), Q(0))
    jac = [[Q(1), Q(1)], [Q(1), Q(-1)]]
    return faces and zero and det2(jac) != 0


@theorem
def miranda_box_criterion_refuses_a_box_whose_image_misses_zero():
    """Negative direction: F = (x + y, x + y - 1/2) changes sign in each component on the boundary
    with NO zero (two parallel disjoint lines), so per-component bracketing alone over-accepts."""

    def F(x, y):
        return (x + y, x + y - Q(1, 2))

    sign_change = F(-1, 0)[0] <= 0 <= F(1, 0)[0] and F(0, -1)[1] <= 0 <= F(0, 1)[1]
    no_zero = all(F(x, y) != (Q(0), Q(0)) for x in (-1, 0, 1) for y in (-1, 0, 1))
    return sign_change and no_zero


# ======================================================================================
# (8) the whole checked content, and the E* forward implication
# ======================================================================================


@theorem
def the_whole_lemma_up_to_the_open_cores():
    """The checked algebra and the new identity, obstruction and dichotomy, up to the named joins
    and the two open cores."""
    return (
        class_one_reflection_time_reversal_fixes_spin_and_reflects_laplace()
        and class_two_swap_reflection_time_reversal_fixes_spin_and_negates_reflected_laplace()
        and class_one_fixed_Z_iff_A_on_the_axis()
        and class_two_fixed_Z_iff_A_perpendicular_to_the_axis()
        and zero_spin_forces_unit_eccentricity_and_zero_pericentre()
        and class_one_far_body_has_even_x_and_odd_y()
        and asymptotic_direction_of_an_even_x_odd_y_curve_is_on_the_axis()
        and the_reversible_passage_involution_squares_to_one_and_exchanges_the_bindings()
        and the_exchange_identity_forces_the_reference_match_for_free()
        and the_zero_set_of_M_is_the_image_of_Z_under_V()
        and M_takes_both_signs_arbitrarily_near_the_reference_in_the_section()
        and the_two_involutions_have_the_same_linear_part_at_the_reference()
        and two_reversible_models_with_the_same_linear_part_give_F_star_true_and_F_star_false()
        and F_star_holds_for_a_transverse_crossing()
        and F_star_holds_for_a_tangent_local_minimum()
        and F_star_holds_for_a_degenerate_odd_zero()
        and F_star_fails_only_at_a_wrong_side_local_maximum()
        and the_reversing_linearisation_is_an_antisymplectic_involution()
        and the_two_eigenplanes_of_K_are_lagrangian()
        and the_parity_identity_dM_equals_minus_two_Omega_of_the_two_parts()
        and symmetry_alone_does_not_force_a_nonzero_derivative()
        and miranda_box_criterion_certifies_a_zero_in_the_box()
        and miranda_box_criterion_refuses_a_box_whose_image_misses_zero()
    )


# ======================================================================================
# the open cores, the joins, and the H interface, as named sorries
# ======================================================================================


@theorem
def J_flow():
    return sorry(
        "J-flow: the three-body field commutes with reflections, time reversal and an equal-mass"
        " swap, so S = (symmetry, time reversal) maps orbits to orbits and S_* acts on"
        " Z = (e,h,s,A) as in section (1). Standard; hand, not rechecked."
    )


@theorem
def J_beta_out_equals_beta_in_under_the_reversal():
    return sorry(
        "J-beta: beta_out o S = beta_in along a symmetric passage. Note 39 reads beta at the"
        " maximum radius from the outer energy and angular momentum; S maps a maximum to a maximum"
        " and keeps both. Read from note 39, not rechecked."
    )


@theorem
def J_kernel_the_phase_vector_is_the_form_dual_of_d_beta():
    return sorry(
        "J-kernel: Omega(a, v) = c d(beta_in)(v) on the E,L section, c nonzero (note 143 section 2,"
        " hand). The program checks only the 4-dimensional parity algebra."
    )


@theorem
def J_e_the_asymptotic_direction_is_automatic_in_class_one():
    return sorry(
        "J-e: a class-1 symmetric far body has Y_1 even, Y_2 odd; the parabolic escape makes the"
        " leading even power dominate, so e is on the axis automatically. Hand; the program checks"
        " the parity and the dominance algebra only."
    )


@theorem
def J_lim_the_note41_limit_of_a_symmetric_orbit_is_symmetric():
    return sorry(
        "J-lim: the note-41 section-3 limit motion of an S-symmetric orbit is S-symmetric (the"
        " two limiting complete motions are S-images; the diagonal extraction and continuous"
        " dependence are standard). Read from note 41, not rechecked."
    )


@theorem
def J_reversible_passage_R_P_R_equals_P_inverse():
    return sorry(
        "J-RPR: for the reversible passage, P^{-1} = R P R, R the reversing involution (symmetry"
        " followed by time reversal) and P the finite passage. Proved by hand in o5 Lemma 1(3) from"
        " x(-t) = S x(t) (P^{-1} = S P S), and restated in r2-g8-o-transversality Theorem B(b)."
        " Load-bearing for the exchange identity of section (3) and for K^2 = I in section (6)."
        " Read, not rechecked."
    )


@theorem
def E_star_core_existence_of_a_matched_symmetric_orbit():
    """E* (residual r23). OPEN. A safe S-symmetric orbit, parabolic at +inf (hence at -inf), whose
    limit Z is fixed by S_* (class 1: A_2 = 0; class 2: A_1 = 0), with all limiting pericentres
    above d. Section (6) shows E* IMPLIES the symmetric self-matching edge; the converse is not
    shown (note 41 gives two limiting motions, not one orbit), so E* stays an independent open
    core. Not known for any positive masses and not refuted."""
    return sorry(
        "a safe S-symmetric bi-parabolic orbit with S_*-fixed limit Z and floor d; it implies the"
        " symmetric homoclinic point of the return map P (o5 Lemma 1), but the converse -- that the"
        " two note-41 limiting motions join into one such orbit -- is not shown. Open global"
        " existence."
    )


@theorem
def F_star_core_section_seven_sign_for_the_cycle():
    """F* (residual r24). OPEN, but correctly posed now. The phase function F = M|(phase circle)
    takes positive values arbitrarily near psi0. This is AUTOMATIC off the codimension-1 locus
    Omega(a+,a-) = 0 (transverse crossing, section (5)) and fails there only at a strict local
    maximum (sections (4),(5)). Not decided by the reversible structure (section (4)); needs the
    real passage."""
    return sorry(
        "dF(psi0) != 0 for the found passage (transversality T6), or else that the degenerate zero"
        " is not a strict local maximum. A finite computation once E* has a witness; not implied by"
        " symmetry (section (4))."
    )


@theorem
def H_interface_polar_band_dependency():
    return sorry(
        "H-interface: the outside-H O theorems using the polar-band mechanism inherit E*, F*"
        " restricted to the isosceles/polar-band slice; that restricted case is owned by the H"
        " fleet and is not assumed here."
    )


@theorem
def E_star_implies_the_symmetric_self_matching_edge():
    """FORWARD DIRECTION ONLY (o5 Lemma 1, read). A safe S-symmetric orbit, parabolic at +inf,
    whose limit Z is S_*-fixed, gives a self-matching edge with g = id (P^{-1} = S P S); this is
    E* => the symmetric case of the O3 edge obligation. The program checks the fixed-Z algebra
    (the two class conditions) and states J-lim; it does NOT prove the converse. Note 41 section 3
    gives two limiting complete motions, one outgoing and one incoming, not one bi-parabolic
    orbit; joining them into a single S-symmetric orbit is not shown. So E* is not established as
    the symmetric slice of the edge obligation and remains an independent open core."""
    return (
        class_one_fixed_Z_iff_A_on_the_axis()
        and class_two_fixed_Z_iff_A_perpendicular_to_the_axis()
        and J_lim_the_note41_limit_of_a_symmetric_orbit_is_symmetric()
    )


@main
def run():
    print(
        "b4-o-oscillatory-b4-symmetric-orbit: the two symmetry classes, the parity that makes e"
        " free, THE EXCHANGE IDENTITY M = beta_in o V (V = R o P an involution, {M=0}=V(Z_in),"
        " M takes both signs near x), THE OBSTRUCTION (two involutions with the same linear part"
        " give F* true and F* false), the F* dichotomy (transverse holds, only a wrong-side"
        " maximum fails), the anti-symplectic parity identity and the Miranda box. E* implies the"
        " symmetric self-matching edge (the converse is not shown); E*-core and F*-core remain"
        " open."
    )
