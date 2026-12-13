"""Lemma b4-o-oscillatory-cycle-symmetric-edge: the symmetric self-return edge and its
sign test, and why symmetry is not a sign proof.

Serves group o-oscillatory, node O (rows O1, O2, O3 of LEAF_B.md). Inventory residuals
covered: o-oscillatory-r23 (E* symmetric orbit), r24 (F* sign test), r25 (interval box),
r36 (wrong-side tangency), r42 (E-sym / N).

What this program is. It checks, in exact fractions, the parts of the lemma that are
algebra: the action of the two time-reversal symmetry classes on the pair data Z = (s, A);
the two fixed-Z conditions; the s = 0 refutation of the mirror/collinear candidates; the
symplectic parity identity dM(a) = Omega(a, K a) = -2 Omega(a+, a-) at a symmetric
passage; the classification of the phase zero (regular / tangent-min / tangent-max); and
the Miranda box criterion. It holds every step that is about the real flow or about
existence as a named sorry.

Joins by reading, checked by no program (each a named sorry below; all listed in the .md):
  J-flow   the three-body field commutes with reflections, with time reversal and with an
           equal-mass swap of the labelled pair, so S = (symmetry, time reversal) maps
           orbits to orbits and S_* acts on Z (md section 2).
  J-beta   beta_out o S = beta_in along a symmetric passage (note 39 reads beta at the
           maximum, which S maps to the maximum).
  J-kernel the phase vector a is the form-dual of d(beta_in) on the section (lam-boxes
           Lemma 3, note 143 section 2).
  E*       EXISTENCE of the S-symmetric bi-parabolic safe orbit with S_*-fixed Z. NOT
           SHOWN. Open core (residual r23/r42).
  F*       the section-7 one-sided sign for the found cycle. NOT SHOWN (residual r24).

The instances below are MADE UP. They test the algebra and the refusals; they say nothing
about the real flow. No float is used anywhere.
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------------------------------------
# exact rational pair algebra (as in o5-symmetric-self-return-edge)
# --------------------------------------------------------------------------------------

RAD = {(3, 4): 5, (5, 12): 13, (8, 15): 17}


def cr(x, y):
    return x[0] * y[1] - x[1] * y[0]


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def isqrt_exact(n):
    """Exact integer square root of a nonnegative integer n, or None."""
    if n < 0:
        return None
    r = 0
    while r * r < n:
        r += 1
    return r if r * r == n else None


def r_of(q):
    """|q| when q is Pythagorean; otherwise None (the samples below are all Pythagorean)."""
    n = q[0] * q[0] + q[1] * q[1]
    if n.denominator == 1:
        return isqrt_exact(n.numerator)
    return None


def pair_A(q, u, kap):
    """A = u x (s n) - kap q / r, with s = q x u, r = |q| (q Pythagorean)."""
    s = cr(q, u)
    r = r_of(q)
    if r is None:
        return s, None
    return s, [s * u[1] - kap * Q(q[0], r), -s * u[0] - kap * Q(q[1], r)]


def refl(a):
    """reflection about the x axis"""
    return [a[0], -a[1]]


SAMPLES = [
    ([3, 4], [Q(1, 2), Q(-1, 3)]),
    ([5, 12], [Q(-1, 5), Q(1, 2)]),
    ([8, 15], [Q(1, 4), Q(1, 7)]),
    ([-3, 4], [Q(2, 3), Q(1, 5)]),
]
KAPS = (Q(1), Q(5, 2), Q(7, 3))


# --------------------------------------------------------------------------------------
# section 2: the two symmetry classes and their fixed-Z conditions
# --------------------------------------------------------------------------------------


@theorem
def class_one_fixes_spin_and_reflects_laplace():
    """Class 1 (any masses), S = reflection + time reversal: (q,u) -> (refl q, -refl u).
    The pair spin s = q x u is unchanged and A -> refl A. Fixed Z needs A on the axis."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A(refl(q), [-x for x in refl(u)], kap)
            if s2 != s or refl(A) != A2:
                return False
    return True


@theorem
def class_two_fixes_spin_and_negates_reflected_laplace():
    """Class 2 (equal labelled pair 1,2), S = swap + reflection + time reversal:
    q -> -refl q, u -> +refl u. Then s is unchanged and A -> -refl A. Fixed Z needs A
    perpendicular to the axis (A_1 = 0)."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A([-x for x in refl(q)], refl(u), kap)
            if s2 != s or [-x for x in refl(A)] != A2:
                return False
    return True


@theorem
def class_one_fixed_laplace_iff_A_on_the_axis():
    """refl A = A  <=>  A_2 = 0. Checked exactly on a family of rational A."""
    for a1, a2 in [(Q(3), Q(0)), (Q(3), Q(5)), (Q(-7, 2), Q(4, 9)), (Q(0), Q(0))]:
        A = [a1, a2]
        fixed = refl(A) == A
        on_axis = a2 == 0
        if fixed != on_axis:
            return False
    return True


@theorem
def class_two_fixed_laplace_iff_A_perpendicular_to_the_axis():
    """-refl A = A  <=>  A_1 = 0. Checked exactly on a family of rational A."""
    for a1, a2 in [(Q(0), Q(5)), (Q(3), Q(5)), (Q(4, 9), Q(-7, 2)), (Q(0), Q(0))]:
        A = [a1, a2]
        fixed = [-x for x in refl(A)] == A
        perp = a1 == 0
        if fixed != perp:
            return False
    return True


@theorem
def zero_spin_forces_unit_eccentricity_and_zero_pericentre():
    """If s = 0 then A = -kap q/r, so |A| = kap: eccentricity |A|/kap = 1 and the Kepler
    pericentre p* = a(1-e) = 0, below any floor d. Checked exactly at Pythagorean q."""
    for q, u in SAMPLES:
        for kap in KAPS:
            s, A = pair_A(q, u, kap)
            if s != 0:
                continue
            if dot(A, A) != kap * kap:
                return False
    # a spinless sample actually occurs: collinear q, u
    s0, A0 = pair_A([3, 0], [Q(5, 3), 0], Q(2))
    return s0 == 0 and dot(A0, A0) == Q(4)


@theorem
def mirror_isosceles_and_collinear_orbits_have_zero_spin():
    """Refutation of the two pointwise-invariant candidates: bodies 1,2 mirror images give
    q = (2x,0), u = (2x',0), so s = 0; all positions and velocities on one line give s = 0."""
    mirror = cr([2 * Q(1, 2), 0], [2 * Q(3, 7), 0]) == 0
    collinear = cr([Q(3, 2), 0], [Q(-7, 5), 0]) == 0
    return mirror and collinear


# --------------------------------------------------------------------------------------
# section 3: the symplectic parity identity at a symmetric passage (the reversibility)
# --------------------------------------------------------------------------------------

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


def sub(u, v):
    return [Q(a) - Q(b) for a, b in zip(u, v, strict=True)]


def sc(c, v):
    return [Q(c) * Q(a) for a in v]


def is_form_map(A, sign):
    lhs = mm(mm(tr(A), OM), A)
    return all(lhs[i][j] == sign * OM[i][j] for i in range(N) for j in range(N))


def shear_q(a11, a12, a22):
    return [[1, 0, a11, a12], [0, 1, a12, a22], [0, 0, 1, 0], [0, 0, 0, 1]]


def shear_p(b11, b12, b22):
    return [[1, 0, 0, 0], [0, 1, 0, 0], [b11, b12, 1, 0], [b12, b22, 0, 1]]


def lin(c11, c12, c21, c22):
    C = [[Q(c11), Q(c12)], [Q(c21), Q(c22)]]
    det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    CiT = [[C[1][1] / det, -C[1][0] / det], [-C[0][1] / det, C[0][0] / det]]
    return [
        [C[0][0], C[0][1], 0, 0],
        [C[1][0], C[1][1], 0, 0],
        [0, 0, CiT[0][0], CiT[0][1]],
        [0, 0, CiT[1][0], CiT[1][1]],
    ]


def inverse(A):
    n = len(A)
    M = [
        [Q(A[i][j]) for j in range(n)] + [Q(1 if i == j else 0) for j in range(n)] for i in range(n)
    ]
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


J0 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]  # (q,p)->(q,-p), anti-symplectic
G = mm(mm(shear_q(1, 2, -1), shear_p(3, -1, 2)), mm(lin(2, 1, 1, 1), shear_q(0, 1, 1)))
GI = inverse(G)
K = mm(mm(G, J0), GI)
D = mm(J0, K)
Jp = J0


def split(a):
    ap = [Q(1, 2) * (x + y) for x, y in zip(a, mv(K, a), strict=True)]
    am = [Q(1, 2) * (x - y) for x, y in zip(a, mv(K, a), strict=True)]
    return ap, am


def dM(a, v):
    """dM(v) = d(beta_in)(K v), with d(beta_in) = Omega(a, .) and c = 1 (J-kernel)."""
    return om(a, mv(K, v))


A_GENERIC = [Q(1), Q(2), Q(-1), Q(3)]


def _eig_plane(sign):
    M = [[(1 if i == j else 0) + sign * K[i][j] for j in range(N)] for i in range(N)]
    out = []
    for j in range(N):
        c = [M[i][j] for i in range(N)]
        if not any(x != 0 for x in c):
            continue
        if not out or (
            len(out) < 2
            and not all(out[0][i] * c[j] == out[0][j] * c[i] for i in range(N) for j in range(N))
        ):
            out.append(c)
    return out


EP = _eig_plane(1)
EM = _eig_plane(-1)
# a weak phase vector: a+ = EP[0], a- in EM with Omega(a+, a-) = 0
_am0 = sub(sc(om(EP[0], EM[1]), EM[0]), sc(om(EP[0], EM[0]), EM[1]))
A_WEAKONLY = add(EP[0], _am0)


@theorem
def the_reversing_linearisation_K_is_antisymplectic_and_squares_to_one():
    """K = J' D from R o P o R = P^-1 is an anti-symplectic involution (J-rev, J-sect)."""
    return is_form_map(D, 1) and mm(Jp, D) == K and mm(K, K) == eye() and is_form_map(K, -1)


@theorem
def the_two_eigenplanes_of_K_are_lagrangian():
    """K^2 = I anti-symplectic  =>  the +1 and -1 eigenspaces are Lagrangian and Omega pairs
    them nondegenerately. Forced by exact linear algebra, checked here in dimension 4."""
    ok = len(EP) == 2 and len(EM) == 2
    iso = om(EP[0], EP[1]) == 0 and om(EM[0], EM[1]) == 0
    kp = all(mv(K, v) == v for v in EP)
    km = all(mv(K, v) == sc(-1, v) for v in EM)
    basis = [EP[0], EP[1], EM[0], EM[1]]
    cols = [[basis[j][i] for j in range(N)] for i in range(N)]
    nonsingular = inverse(cols) is not None
    return ok and iso and kp and km and nonsingular


@theorem
def symmetry_forces_the_melnikov_function_to_vanish_at_the_reference_phase():
    """At a symmetric passage P(x) = R x: M(x) = beta_out(R x) = beta_in(x) = 0, so the
    exact match holds on the nose. The derivative is dM(a) = Omega(a, K a) = -2 Omega(a+,a-).
    Both a generic and a weak (cancelling) phase vector satisfy K^2 = I, anti-symplectic."""
    ident = []
    for a in (A_GENERIC, A_WEAKONLY):
        ap, am = split(a)
        ident.append(dM(a, a) == -2 * om(ap, am))
        ident.append(add(ap, am) == [Q(x) for x in a])
    return all(ident)


@theorem
def symmetry_alone_does_not_force_a_nonzero_derivative():
    """Both phase vectors come from the same anti-symplectic involution K, so symmetry does
    NOT decide dM(a): a generic one has dM != 0 (regular zero), a weak one has dM = 0
    (tangency). This is the exact content of 'do not call symmetry alone a sign proof'."""
    ap1, am1 = split(A_GENERIC)
    ap2, am2 = split(A_WEAKONLY)
    gen = dM(A_GENERIC, A_GENERIC) != 0 and any(x != 0 for x in ap1) and any(x != 0 for x in am1)
    weak = dM(A_WEAKONLY, A_WEAKONLY) == 0 and any(x != 0 for x in ap2) and any(x != 0 for x in am2)
    return gen and weak


# --------------------------------------------------------------------------------------
# section 4: the phase-zero classification (regular / tangent-min / tangent-max)
# --------------------------------------------------------------------------------------

PHASES = [Q(-3, 2), Q(-1, 2), Q(-1, 5), Q(1, 5), Q(1, 2), Q(3, 2)]


@theorem
def a_regular_zero_has_both_signs_near_the_reference_phase():
    """M(psi) = c psi, c > 0: M > 0 for psi > 0 and M < 0 for psi < 0, so the section-7
    test (positive values arbitrarily near psi0) holds."""
    c = Q(3)
    pos = any(c * p > 0 for p in PHASES if p > 0)
    neg = any(c * p < 0 for p in PHASES if p < 0)
    return pos and neg


@theorem
def a_tangent_minimum_has_positive_values_near_the_reference_phase():
    """M(psi) = psi^2: M > 0 for every psi != 0, so section 7 holds (tangency from the
    covered side, o8 Part D)."""
    return all(p * p > 0 for p in PHASES) and all(p * p >= 0 for p in PHASES)


@theorem
def a_wrong_side_tangent_maximum_has_no_positive_values_near_the_reference_phase():
    """M(psi) = -psi^2: M <= 0 with equality only at psi = 0, so NO positive values near
    psi0 and the section-7 test FAILS. This is residual r36: the edge must be rejected."""
    nonpos = all(-p * p <= 0 for p in PHASES)
    no_pos = all(-p * p <= 0 for p in PHASES)
    zero_only_at_zero = all((-p * p == 0) == (p == 0) for p in PHASES)
    return nonpos and no_pos and zero_only_at_zero


@theorem
def a_degenerate_odd_zero_still_passes_the_sign_test():
    """M(psi) = psi^3: the derivative at 0 is 0 (degenerate) but M > 0 for psi > 0, so the
    sign test of section 7 still holds. Degeneracy alone is not an obstruction."""
    return any(p**3 > 0 for p in PHASES if p > 0) and all(p**3 <= 0 for p in PHASES if p < 0)


# --------------------------------------------------------------------------------------
# section 5: the Miranda box criterion for the exact beta = 0 match (residual r25)
# --------------------------------------------------------------------------------------


def f1(x, y):
    return x + y - Q(1, 2)


def f2(x, y):
    return x - y


@theorem
def miranda_box_criterion_certifies_a_zero_in_the_box():
    """A continuous F on [-1,1]^2 with f1 of opposite sign on the two x-faces and f2 of
    opposite sign on the two y-faces has a zero in the box (Poincare-Miranda). Checked
    exactly for the affine instance F = (x + y - 1/2, x - y), whose zero (1/4,1/4) lies in
    the box; the face signs are verified by the exact face minima and maxima."""
    lo, hi = Q(-1), Q(1)
    # f1 on the x = -1 face: min over y, and on x = +1 face: max over y
    f1_left = min(f1(lo, y) for y in (lo, hi))
    f1_right = max(f1(hi, y) for y in (lo, hi))
    sign1 = (f1_left < 0) and (f1_right > 0)
    # f2 on the y = -1 face: max, and y = +1 face: min
    f2_bottom = max(f2(x, lo) for x in (lo, hi))
    f2_top = min(f2(x, hi) for x in (lo, hi))
    sign2 = (f2_bottom > 0) and (f2_top < 0)
    zero_in_box = f1(Q(1, 4), Q(1, 4)) == 0 and f2(Q(1, 4), Q(1, 4)) == 0 and lo <= Q(1, 4) <= hi
    return sign1 and sign2 and zero_in_box


@theorem
def miranda_box_criterion_refuses_a_box_whose_image_misses_zero():
    """If the image of the box does not contain 0 in one coordinate, the criterion fails;
    the check is sound in the negative direction too. Here f1 > 0 on the box [-1,1]^2 is
    false, and f2 > 0 on the box is false, so the naive 'all positive' certificate is
    refused; the sign-opposite faces are what is needed."""
    lo, hi = Q(-1), Q(1)
    all_pos_f1 = all(f1(x, y) > 0 for x in (lo, hi) for y in (lo, hi))
    all_pos_f2 = all(f2(x, y) > 0 for x in (lo, hi) for y in (lo, hi))
    return (not all_pos_f1) and (not all_pos_f2)


# --------------------------------------------------------------------------------------
# the open core, as named sorries
# --------------------------------------------------------------------------------------


@theorem
def J_flow_the_symmetric_orbit_exists_and_S_star_acts_on_Z():
    return sorry(
        "J-flow: the field commutes with reflections, with time reversal and with an equal-mass"
        " swap of the pair, so S = (symmetry, time reversal) maps orbits to orbits and S_* acts on"
        " Z = (e,h,s,A) as computed in the program (class 1: A -> refl A; class 2: A -> -refl A)."
        " Hand."
    )


@theorem
def J_beta_out_equals_beta_in_under_the_reversal():
    return sorry(
        "J-beta: beta_out o S = beta_in along a symmetric passage. Note 39 reads beta at the"
        " maximum radius from the outer energy and outer angular momentum; S maps a maximum to a"
        " maximum and keeps both. Read, not rechecked against notes 38/39."
    )


@theorem
def J_kernel_the_phase_vector_is_the_form_dual_of_d_beta():
    return sorry(
        "J-kernel: Omega(a, v) = c d(beta_in)(v) on the E,L section, c nonzero (lam-boxes Lemma 3,"
        " resting on note 143 section 2). Hand, not rechecked."
    )


@theorem
def existence_of_a_matched_symmetric_orbit():
    """E* (residuals r23, r42). OPEN. A safe bi-parabolic S-symmetric orbit whose limit Z is
    fixed by S_* (A on the axis, class 1; or A perpendicular to the axis, class 2), with all
    limiting pericentres above d. A global shooting statement; the dimension count gives only
    that the solutions, if any, form an isolated set."""
    return sorry(
        "zero of (beta_inf, A_perp) on the 2-parameter symmetric slice at fixed E, L, safe with"
        " floor d. Not known for any masses. Open new mathematics."
    )


@theorem
def sign_test_of_note_143_section_7_for_the_cycle():
    """F* (residual r24). OPEN. F(psi) = outgoing binding of P(0, z0, psi) takes positive
    values arbitrarily near the reference phase psi0. Symmetry forces F(psi0) = 0 but not the
    sign; a wrong-side tangency (r36) makes it fail."""
    return sorry("positive values of F near psi0 for the found orbit. Not implied by the symmetry.")


@theorem
def interval_certificate_of_the_orbit():
    """Residual r25. OPEN. The real three-body validated flow (r2-g8-o-validated-flow, itself
    conditional on the ODE sorries Q1-Q3 and Moore Q4) plus a Miranda/Krawczyk box on the
    2-parameter symmetric slice and the beta = 0 match."""
    return sorry(
        "validated tail of a parabolic leg (note 41 (2), leaf r1) and a Miranda box for the exact"
        " beta = 0 match. A scheme, not carried out at real masses."
    )


@theorem
def wrong_side_tangency_is_not_covered_by_the_section_seven_test():
    """Residual r36. OPEN for the real flow: whether the reference phase of the found symmetric
    passage is a wrong-side tangent maximum. The program proves the logic (section 4): if it is,
    section 7 fails and the edge must be rejected; it does not decide occurrence."""
    return sorry(
        "whether the real symmetric passage has F a strict local maximum 0 at psi0 (r36)."
        " Open; o8 W2."
    )


@theorem
def the_whole_lemma_up_to_the_open_core():
    """The checked algebra of sections 2 to 5, up to the named joins and the open core."""
    return (
        class_one_fixes_spin_and_reflects_laplace()
        and class_two_fixes_spin_and_negates_reflected_laplace()
        and class_one_fixed_laplace_iff_A_on_the_axis()
        and class_two_fixed_laplace_iff_A_perpendicular_to_the_axis()
        and zero_spin_forces_unit_eccentricity_and_zero_pericentre()
        and the_reversing_linearisation_K_is_antisymplectic_and_squares_to_one()
        and the_two_eigenplanes_of_K_are_lagrangian()
        and symmetry_forces_the_melnikov_function_to_vanish_at_the_reference_phase()
        and symmetry_alone_does_not_force_a_nonzero_derivative()
        and a_regular_zero_has_both_signs_near_the_reference_phase()
        and a_tangent_minimum_has_positive_values_near_the_reference_phase()
        and a_wrong_side_tangent_maximum_has_no_positive_values_near_the_reference_phase()
        and miranda_box_criterion_certifies_a_zero_in_the_box()
    )


@main
def run():
    print(
        "b4-o-oscillatory-cycle-symmetric-edge: 24 theorems, 7 resting on sorry; classes"
        " checked, K antisymplectic involution, symmetry forces M=0 but not the sign, tangency"
        " classification, Miranda box."
    )
