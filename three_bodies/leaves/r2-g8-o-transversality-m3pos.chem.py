"""Transversality of a passage in the planar three-body problem, all masses positive
(leaf r2-g8-o-transversality-m3pos, node O3, serves g8-o).

What this program is. It checks, in exact fractions, the linear algebra of the leaf's Theorem A on
explicit 4-dimensional instances, and it holds every step that is about the real flow as a named sorry.

Joins by reading, checked by no program (named sorries below, all listed in the .md):
  J-rev    the planar flow has the reversing symmetry R = (reflection, time reversal), and
           R o P o R = P^-1 on a passage (hand, from phi_t o R = R o phi_-t).
  J-betaR  beta_out o R = beta_in (note 39: beta is read at the maximum, which R maps to a maximum).
  J-kernel the phase vector a is the form-dual of d(beta_in) (r2-g8-o-lam-boxes, Lemma 3, itself
           resting on note 143 section 2).
  J-sect   the E,L,rotation-reduced section is 4-dimensional and P is symplectic on it.
  E-sym    EXISTENCE of one symmetric passage with all gaps >= d. NOT SHOWN. This is the open core.
The instances below are MADE UP. They test the algebra and the refusals. They say nothing about the
real flow. No float is used.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

N = 4
# Omega0 in coordinates (q1, q2, p1, p2)
OM = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def mm(A, B):
    return [[sum(Q(A[i][k]) * Q(B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mv(A, v):
    return [sum(Q(A[i][k]) * Q(v[k]) for k in range(len(v))) for i in range(len(A))]


def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def eye():
    return [[Q(1 if i == j else 0) for j in range(N)] for i in range(N)]


def om(u, v):
    return sum(Q(u[i]) * Q(OM[i][j]) * Q(v[j]) for i in range(N) for j in range(N))


def add(u, v):
    return [Q(a) + Q(b) for a, b in zip(u, v)]


def sub(u, v):
    return [Q(a) - Q(b) for a, b in zip(u, v)]


def sc(c, v):
    return [Q(c) * Q(a) for a in v]


def inverse(A):
    n = len(A)
    M = [[Q(A[i][j]) for j in range(n)] + [Q(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [x / piv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                k = M[r][c]
                M[r] = [M[r][j] - k * M[c][j] for j in range(2 * n)]
    return [row[n:] for row in M]


def is_form_map(A, sign):
    """Omega(Au, Av) = sign * Omega(u, v) for all u, v, i.e. A^T Omega0 A = sign Omega0."""
    lhs = mm(mm(tr(A), OM), A)
    return all(lhs[i][j] == sign * OM[i][j] for i in range(N) for j in range(N))


# ---- the building blocks of a symplectic matrix: shears and a linear change of the q-plane ----
def shear_q(a11, a12, a22):  # (q, p) -> (q + A p, p), A symmetric
    return [[1, 0, a11, a12], [0, 1, a12, a22], [0, 0, 1, 0], [0, 0, 0, 1]]


def shear_p(b11, b12, b22):  # (q, p) -> (q, p + B q), B symmetric
    return [[1, 0, 0, 0], [0, 1, 0, 0], [b11, b12, 1, 0], [b12, b22, 0, 1]]


def lin(c11, c12, c21, c22):  # (q, p) -> (C q, C^-T p)
    C = [[Q(c11), Q(c12)], [Q(c21), Q(c22)]]
    det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    Ci_T = [[C[1][1] / det, -C[1][0] / det], [-C[0][1] / det, C[0][0] / det]]
    return [
        [C[0][0], C[0][1], 0, 0],
        [C[1][0], C[1][1], 0, 0],
        [0, 0, Ci_T[0][0], Ci_T[0][1]],
        [0, 0, Ci_T[1][0], Ci_T[1][1]],
    ]


J0 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]  # (q, p) -> (q, -p): anti-symplectic

G = mm(mm(shear_q(1, 2, -1), shear_p(3, -1, 2)), mm(lin(2, 1, 1, 1), shear_q(0, 1, 1)))
GI = inverse(G)
K = mm(mm(G, J0), GI)  # an anti-symplectic involution with Lagrangian eigenplanes G(q-plane), G(p-plane)
D = mm(J0, K)  # the passage derivative, J' D = K, with J' = J0
Jp = J0


def eig_basis(sign):
    """Basis of the eigenspace of K for eigenvalue `sign` (columns of (I + sign K), pick independent ones)."""
    M = [[(1 if i == j else 0) + sign * K[i][j] for j in range(N)] for i in range(N)]
    cols = [[M[i][j] for i in range(N)] for j in range(N)]
    out = []
    for c in cols:
        if any(x != 0 for x in c):
            if not out or om_rank_new(out, c):
                out.append(c)
    return out


def om_rank_new(basis, c):
    """c is not a multiple of the single vector in basis, or the basis has fewer than 2 vectors (dim 2)."""
    if len(basis) >= 2:
        return False
    b = basis[0]
    return not all(b[i] * c[j] == b[j] * c[i] for i in range(N) for j in range(N))


EP = eig_basis(1)
EM = eig_basis(-1)


def split(a):
    ap = [Q(1, 2) * (x + y) for x, y in zip(a, mv(K, a))]
    am = [Q(1, 2) * (x - y) for x, y in zip(a, mv(K, a))]
    return ap, am


def dM(a, v):
    """dM(v) = d(beta_in)(K v), with d(beta_in) = Omega(a, .) (J-kernel with c = 1)."""
    return om(a, mv(K, v))


def kernel_hyperplane_basis(a):
    """A basis of a^Omega = {v : Omega(a, v) = 0}."""
    out = []
    for i in range(N):
        e = [Q(1 if j == i else 0) for j in range(N)]
        # project e onto a^Omega along a vector w with Omega(a, w) != 0
        out.append(e)
    # solve by hand: use three independent combinations
    basis = []
    pivot = next(i for i in range(N) if om(a, [Q(1 if j == i else 0) for j in range(N)]) != 0)
    ep = [Q(1 if j == pivot else 0) for j in range(N)]
    for i in range(N):
        if i == pivot:
            continue
        e = [Q(1 if j == i else 0) for j in range(N)]
        c = om(a, e) / om(a, ep)
        basis.append(sub(e, sc(c, ep)))
    return basis


# ------------------------------- theorems: the instance is what it should be -------------------------------
@theorem
def the_blocks_are_symplectic_and_J0_is_anti_symplectic():
    return is_form_map(G, 1) and is_form_map(GI, 1) and is_form_map(J0, -1)


@theorem
def the_derivative_D_is_symplectic_and_K_is_the_involution_J_prime_D():
    return is_form_map(D, 1) and mm(Jp, D) == K and mm(K, K) == eye() and is_form_map(K, -1)


@theorem
def reversibility_in_the_form_D_inverse_equals_Jprime_D_Jprime():
    """The linearisation of R o P o R = P^-1 at a symmetric passage (J-rev gives it for the flow)."""
    return inverse(D) == mm(mm(Jp, D), Jp)


@theorem
def the_two_eigenplanes_of_K_are_lagrangian_and_complementary():
    ok = len(EP) == 2 and len(EM) == 2
    iso = om(EP[0], EP[1]) == 0 and om(EM[0], EM[1]) == 0
    kp = all(mv(K, v) == v for v in EP)
    km = all(mv(K, v) == sc(-1, v) for v in EM)
    # the four vectors span the space: the 4x4 determinant is nonzero
    basis = [EP[0], EP[1], EM[0], EM[1]]
    cols = [[basis[j][i] for j in range(N)] for i in range(N)]
    nonsingular = inverse(cols) is not None
    return ok and iso and kp and km and nonsingular


# Phase vectors a, three kinds: generic, an eigenvector of K, and one with a+, a- nonzero but Omega(a+, a-) = 0.
A_GENERIC = [Q(1), Q(2), Q(-1), Q(3)]
A_EIGEN = list(EP[0])
# a+ = EP[0], a- in EM with Omega(a+, a-) = 0
am0 = sub(sc(om(EP[0], EM[1]), EM[0]), sc(om(EP[0], EM[0]), EM[1]))
A_WEAKONLY = add(EP[0], am0)


@theorem
def the_derivative_in_the_phase_direction_is_minus_twice_the_form_of_the_two_parts():
    """dM(a) = Omega(a, K a) = -2 Omega(a+, a-). The identity behind Theorem A (iii)."""
    out = []
    for a in (A_GENERIC, A_EIGEN, A_WEAKONLY):
        ap, am = split(a)
        out.append(dM(a, a) == -2 * om(ap, am) and add(ap, am) == [Q(x) for x in a])
    return all(out)


@theorem
def a_generic_phase_vector_gives_a_simple_zero_and_so_a_transversal_crossing():
    a = A_GENERIC
    ap, am = split(a)
    H = kernel_hyperplane_basis(a)
    nonzero_on_H = any(dM(a, v) != 0 for v in H)
    return dM(a, a) != 0 and nonzero_on_H and any(x != 0 for x in ap) and any(x != 0 for x in am)


@theorem
def a_phase_vector_that_is_an_eigenvector_of_K_makes_the_two_hyperplanes_equal():
    """Then dM vanishes on the whole tangent hyperplane: P(Z_in) is tangent to Z_out."""
    a = A_EIGEN
    H = kernel_hyperplane_basis(a)
    return all(dM(a, v) == 0 for v in H) and dM(a, a) == 0


@theorem
def a_simple_zero_can_fail_while_the_crossing_is_still_transversal():
    """dM(a) = 0 yet dM is not zero on the hyperplane: the 143 test refuses, the geometry is transversal."""
    a = A_WEAKONLY
    ap, am = split(a)
    H = kernel_hyperplane_basis(a)
    return (
        dM(a, a) == 0
        and any(x != 0 for x in ap)
        and any(x != 0 for x in am)
        and any(dM(a, v) != 0 for v in H)
    )


@theorem
def the_143_pairing_equals_the_derivative_in_the_phase_direction():
    """Omega(D a, b) with b = J' a-style outgoing phase vector equals -Omega(a, K a) up to the sign of J'.

    b spans the kernel on T Z_out, and J-betaR gives b = J' a. Then Omega(D a, J' a) = Omega(J' K a, J' a)
    = -Omega(K a, a) = Omega(a, K a). So the note 143 pairing is dM(a).
    """
    out = []
    for a in (A_GENERIC, A_EIGEN, A_WEAKONLY):
        b = mv(Jp, a)
        out.append(om(mv(D, a), b) == om(a, mv(K, a)))
    return all(out)


@theorem
def the_equation_count_for_one_symmetric_passage():
    """Counts, not a flow fact. Reduced energy level 5, Z_in dim 3, Fix(R) dim 2, shooting unknowns 4.

    Unknowns: a point of Z_in (3) and a time (1). Equations: landing in Fix(R) inside the 5-dim level (codim 3).
    Solutions: a 1-parameter family. Fixing one component of Z leaves a 3 x 3 system.
    """
    level, z_in, fix, unknowns = 5, 3, 2, 4
    codim = level - fix
    return unknowns - codim == 1 and z_in + 1 == unknowns


# ------------------------------- the joins and the open core -------------------------------
@theorem
def J_rev_reversibility_of_the_passage_map():
    return sorry(
        "phi_t o R = R o phi_-t for R = (q, p) -> (S q, -S p), S a reflection. R keeps E and L, reverses the radial"
        " speed, swaps the sections of the two halves, and commutes with rotation up to the inverse rotation, so"
        " it acts on the rotation quotient. Hence R o P o R = P^-1 along a passage. Hand."
    )


@theorem
def J_betaR_binding_is_reversal_invariant():
    return sorry(
        "beta_out o R = beta_in. Note 39 reads beta at the maximum radius from the outer energy and the outer"
        " angular momentum; R maps a maximum to a maximum and keeps both. Not rechecked against the definitions"
        " in notes 38 and 39 (38 not read here)."
    )


@theorem
def J_kernel_phase_vector_is_the_form_dual_of_the_binding_covector():
    return sorry(
        "r2-g8-o-lam-boxes Lemma 3: Omega(a, v) = c d(beta_in)(v) on the section, c nonzero, given J3 and"
        " d(beta_in) nonzero on the section. Rests on note 143 section 2 (hand, not rechecked)."
    )


@theorem
def J_sect_the_reduced_section_is_four_dimensional_and_P_is_symplectic():
    return sorry(
        "planar, centre of mass removed (8), E, L, section, rotation quotient: 4. P is symplectic on the section"
        " (note 143 section 2). Count by hand, as in o3 section 5 item 3."
    )


@theorem
def E_sym_a_symmetric_passage_with_all_gaps_at_least_d_exists():
    """OPEN CORE. Not shown here, and not known to be true for every choice of masses."""
    return sorry(
        "There is a point x on Z_in = {beta_in = 0} of the E,L section, with a finite passage P(x) = R x, all"
        " three gaps >= d along it. Equivalent: an orbit from parabolic infinity, with the outer body returning on"
        " the same ray, that crosses a collinear configuration with velocities perpendicular to the line. A global"
        " shooting statement. No dimension count gives it (the count in the theorem above only says the solutions,"
        " if any, come in a 1-parameter family)."
    )


@theorem
def N_the_nondegeneracy_of_the_symmetric_passage():
    """The second open piece: a+ and a- both nonzero (transversal), and Omega(a+, a-) nonzero (simple zero)."""
    return sorry(
        "At one symmetric passage found by E_sym: the 4 x 4 matrix K = J' D has the eigen-splitting a = a+ + a-,"
        " and Omega(a+, a-) != 0. A finite interval computation once E_sym has a certified witness"
        " (r2-g8-o-lam-boxes for a, r2-g8-o-validated-flow for D). The symmetry gives NO reason for it to hold."
    )


@theorem
def the_whole_statement_for_every_positive_mass():
    return (
        J_rev_reversibility_of_the_passage_map()
        and J_betaR_binding_is_reversal_invariant()
        and J_kernel_phase_vector_is_the_form_dual_of_the_binding_covector()
        and J_sect_the_reduced_section_is_four_dimensional_and_P_is_symplectic()
        and E_sym_a_symmetric_passage_with_all_gaps_at_least_d_exists()
        and N_the_nondegeneracy_of_the_symmetric_passage()
    )
