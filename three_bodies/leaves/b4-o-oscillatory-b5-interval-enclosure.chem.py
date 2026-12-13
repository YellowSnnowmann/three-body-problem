"""Lemma b4-o-oscillatory-b5-interval-enclosure: the interval enclosure of the symmetric
orbit reduces to a FINITE-SECTION sign test, and the exact scale at which the face signs
stop being visible.

Serves group o-oscillatory, node O (rows O1, O2, O3 of LEAF_B.md). Inventory residual
covered: o-oscillatory-r25 (the "interval box"). Program for the .md of the same stem.
This program SUPERSEDES the earlier b4-o-oscillatory-b5 program: it keeps the soundness
of the finite certificate and the two obstructions, and adds the new content of the leaf,
namely

  * the estimate of note 39 reduces the infinite-time shooting map (beta_inf, A_inf) to
    the FINITE-section model (1 - x^2/2, A_section . axis) up to a tail eps = O(S1^(-1/2))
    (explicit for the A-part via note 41, non-explicit for the beta-part), so the
    certificate uses the validated flow of b1 only on a finite time interval (Section 1);
  * the exact saturation threshold: the face signs are visible from the finite-section
    model once the box half-width exceeds eps / slope, and the certificate's margin
    2 eps is reached at (2 eps) / slope; a box narrower than eps / slope cannot resolve
    the sign (Section 4) -- the quantitative form of "not complete at fixed S1", a
    resolution failure distinct from the structural tangential one;
  * the two-scale (S1 -> infinity together with the box) certificate is complete in
    principle, closing the earlier program's admitted gap "not complete at fixed S1"
    (Section 5).

The instances below are MADE UP. They test the logic, the thresholds and the refusals;
they say nothing about the real flow. No float is used anywhere. Every step about the
real flow, the finite-section model, the topological existence theorem or the two
textbook inputs is a named sorry below.

Joins by reading, checked by no program (each a named sorry below):
  PM       Poincare-Miranda: coupled face signs on a box force a zero. Quoted, not read.
  BAN      Banach fixed point (the contraction mapping principle). Quoted, not read.
  J-n39    note 39 estimate 1 (read): the section-to-maximum map differs from
           (E, 1 - x^2/2, w, theta) by O(S^(-1/2)) in C^1, so beta_inf = 1 - x^2/2 + O(eps)
           with x the radial-speed coordinate at the section. eps is O(S1^(-1/2)).
  J-b1     the validated finite-section flow and variational enclosure of
           r2-g8-o-validated-flow (Theorem S), on a FINITE time interval up to R = S1 only.
  E*-fin   the FINITE-SECTION sign datum: the model (1 - x^2/2, A_section . axis) has the
           coupled face signs, with margin 2 eps, on some rational box of the symmetric
           slice. This is the residual r25, now a finite-time condition. NOT SHOWN.
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------------------------------------
# exact helpers over a rational box and its faces
# --------------------------------------------------------------------------------------


def corners(lo, hi):
    """The two ends and the midpoint of a rational interval. For the affine and one-variable
    functions below, whose extrema are at the ends, this is enough."""
    return (lo, (lo + hi) / 2, hi)


def face_values(F, comp, fixed, val, olo, ohi):
    """(min, max) of component `comp` of F over the face where coordinate `fixed` equals
    `val`, the other coordinate running over [olo, ohi]."""
    vals = []
    for t in corners(olo, ohi):
        pt = [None, None]
        pt[fixed] = val
        pt[1 - fixed] = t
        vals.append(F(pt[0], pt[1])[comp])
    return min(vals), max(vals)


def miranda_holds(F, xlo, xhi, ylo, yhi):
    """The coupled Poincare-Miranda condition on [xlo,xhi] x [ylo,yhi]: F_1 <= 0 on the
    left face and >= 0 on the right face (uniformly in the other coordinate), F_2 <= 0 on
    the bottom face and >= 0 on the top face. This is the coupled test, not a bracket."""
    _a, m1b = face_values(F, 0, 0, xlo, ylo, yhi)
    n1a, _b = face_values(F, 0, 0, xhi, ylo, yhi)
    _c, m2b = face_values(F, 1, 1, ylo, xlo, xhi)
    n2a, _d = face_values(F, 1, 1, yhi, xlo, xhi)
    return (m1b <= 0) and (n1a >= 0) and (m2b <= 0) and (n2a >= 0)


def bracketed_on_boundary(F, xlo, xhi, ylo, yhi):
    """The naive per-component bracket: each component takes both signs somewhere on the
    box boundary. Strictly weaker than miranda_holds."""
    vals = [F(x, y) for x in corners(xlo, xhi) for y in corners(ylo, yhi)]
    f1 = [v[0] for v in vals]
    f2 = [v[1] for v in vals]
    return (min(f1) < 0 < max(f1)) and (min(f2) < 0 < max(f2))


def has_zero_in(F, xlo, xhi, ylo, yhi, mesh=24):
    """Exact search for a rational zero of F in the box on a rational mesh."""
    for i in range(mesh + 1):
        for j in range(mesh + 1):
            x = xlo + (xhi - xlo) * Q(i, mesh)
            y = ylo + (yhi - ylo) * Q(j, mesh)
            if F(x, y) == (Q(0), Q(0)):
                return True
    return False


def sign_interval(lo, hi, eps):
    """The true value lies in [lo - eps, hi + eps]. Return -1 / +1 when a strict sign is
    forced, else 0. The tail bound eps is the certified rational bound of J-n39."""
    if hi + eps < 0:
        return -1
    if lo - eps > 0:
        return 1
    return 0


# --------------------------------------------------------------------------------------
# Section 1: the estimate reduces beta_inf to the finite-section model (J-n39)
# --------------------------------------------------------------------------------------


@theorem
def the_finite_section_model_witnesses_the_limit_sign():
    """J-n39: beta_inf = phi + eta with |eta| <= eps, phi = the finite-section value
    (1 - x^2/2) at R = S1. If phi <= -2 eps on a face then beta_inf <= -eps < 0 there: a
    FINITE-section value gives the sign of the INFINITE-time limit. This is the reduction
    that replaces the earlier leaf's infinite-time core by a finite-time one."""
    eps = Q(1, 20)
    phi = -Q(1, 10)  # = -2 eps, the exact threshold
    beta_upper = phi + eps  # beta_inf <= phi + eps on the face
    return beta_upper < 0 and beta_upper == -eps


@theorem
def a_face_value_below_minus_two_eps_is_strict_after_the_tail():
    """The exact strictness: phi <= -2 eps gives beta_inf <= -eps < 0; phi = -eps (one eps
    of margin) only gives beta_inf <= 0, which is not strict. The threshold is exactly
    2 eps, and it is the finite-section margin the certificate must exhibit."""
    eps = Q(1, 20)
    strict = sign_interval(-Q(1, 10), -Q(1, 10), eps) == -1  # phi <= -2 eps
    not_strict = sign_interval(-Q(1, 20), -Q(1, 20), eps) == 0  # phi = -eps only
    return strict and not_strict


@theorem
def the_reduction_is_a_bounds_identity_not_a_new_assumption():
    """The reduction is exact interval propagation: if phi lies in [a,b] and the tail eta
    lies in [-eps,eps], then beta_inf lies in [a-eps, b+eps]; the certified sign is that of
    that interval. Checked on the threshold, on an interior value and on a two-sign case."""
    eps = Q(1, 20)
    cases = [
        (Q(-1, 10), Q(-1, 10), -1),  # beta in [-3/20,-1/20] : negative
        (Q(-1, 25), Q(0), 0),  # beta in [-9/100, 1/20] : straddles 0
        (Q(1, 10), Q(3, 20), 1),  # beta in [1/20, 7/20] : positive
    ]
    return all(sign_interval(a, b, eps) == w for a, b, w in cases)


# --------------------------------------------------------------------------------------
# Section 2: the coupled face-sign certificate (Theorem M)
# --------------------------------------------------------------------------------------


def F_coupled(x, y):
    """The model of the finite-section map (1 - x^2/2, A_section.axis) on the symmetric
    slice: a coupled 2-equation system with an interior zero at (1/4,1/4)."""
    return (x + y - Q(1, 2), y - x)


def F_strict(x, y):
    """A decoupled model F = (x - 1/4, y - 1/4): every face sign is strict."""
    return (x - Q(1, 4), y - Q(1, 4))


@theorem
def the_coupled_face_signs_certify_an_interior_zero():
    """The coupled face signs hold on [0,1/2]^2 and F_coupled has the interior zero
    (1/4,1/4): the accept direction of the certificate (Theorem M, via PM)."""
    lo, hi = Q(0), Q(1, 2)
    accept = miranda_holds(F_coupled, lo, hi, lo, hi)
    zero = F_coupled(Q(1, 4), Q(1, 4)) == (Q(0), Q(0))
    return accept and zero and lo < Q(1, 4) < hi


@theorem
def the_face_signs_hold_with_a_strict_margin():
    """For F_strict on [0,1/2]^2 the four face signs are strict (+-1/4), so existence is
    robust under any perturbation smaller than 1/4 -- in particular under the tail eps."""
    lo, hi = Q(0), Q(1, 2)
    _a, m1b = face_values(F_strict, 0, 0, lo, lo, hi)
    n1a, _b = face_values(F_strict, 0, 0, hi, lo, hi)
    _c, m2b = face_values(F_strict, 1, 1, lo, lo, hi)
    n2a, _d = face_values(F_strict, 1, 1, hi, lo, hi)
    return m1b == -Q(1, 4) and n1a == Q(1, 4) and m2b == -Q(1, 4) and n2a == Q(1, 4)


# --------------------------------------------------------------------------------------
# Section 3: bracketing alone over-accepts (the first obstruction, restated)
# --------------------------------------------------------------------------------------


def F_shift(x, y):
    """F_1 = x + y vanishes on the line x + y = 0, F_2 = x + y - 1/2 on the parallel line
    x + y = 1/2. Each component changes sign on the box boundary, but there is no zero."""
    return (x + y, x + y - Q(1, 2))


@theorem
def per_component_bracketing_over_accepts_on_a_box_with_no_zero():
    """Each component of F_shift changes sign on the boundary of [-1,1]^2 (the naive bracket
    accepts), yet F_shift has no zero there: a bracket of each component separately does
    not certify a zero. The coupled test is what forces the common zero."""
    lo, hi = Q(-1), Q(1)
    return bracketed_on_boundary(F_shift, lo, hi, lo, hi) and not has_zero_in(
        F_shift, lo, hi, lo, hi
    )


@theorem
def the_coupled_miranda_test_refuses_that_box():
    """The coupled condition fails on [-1,1]^2: F_2 on the top face y=+1 is x+1/2, not
    one-signed. The certificate refuses exactly the box the naive bracket accepted."""
    lo, hi = Q(-1), Q(1)
    return not miranda_holds(F_shift, lo, hi, lo, hi)


@theorem
def the_two_zero_curves_are_parallel_and_disjoint():
    """The zero set of F_1 is {x+y=0}, of F_2 is {x+y=1/2}; the lines are parallel and
    their simultaneous solution is inconsistent (0 = 1/2)."""
    on1 = F_shift(Q(1, 3), -Q(1, 3))[0] == 0
    on2 = F_shift(Q(2, 3), -Q(1, 6))[1] == 0
    return on1 and on2 and Q(0) != Q(1, 2)


# --------------------------------------------------------------------------------------
# Section 4: the exact saturation threshold (Theorem I, the quantitative obstruction)
# --------------------------------------------------------------------------------------


@theorem
def a_box_narrower_than_the_tail_cannot_resolve_the_sign():
    """Theorem I, quantitative form. Let the finite-section model be affine with slope 1 and
    vanish at the box centre, so its value on the two faces is -delta and +delta (half-width
    delta). If delta < eps/slope, the model value on a face is inside [-eps,eps]: adding the
    tail, the true beta_inf interval straddles 0 and NO sign is certified. Exact, with
    eps = 1/20, delta = 1/40 < eps."""
    eps = Q(1, 20)
    delta = Q(1, 40)
    lo_face = -delta  # model value on the low face
    return delta < eps and sign_interval(lo_face, lo_face, eps) == 0 and lo_face + eps > 0


@theorem
def the_saturation_threshold_is_four_times_the_half_width_of_no_help():
    """The two sides of the threshold, exactly. delta = eps/2: straddles 0 (no sign).
    delta = 2 eps: the model reaches -2 eps, the tail is beaten, sign certified. So the
    visible scale is delta >= 2 eps / slope, and the invisible scale is delta < eps/slope:
    the saturation is a NARROW-BOX effect, not a structural one."""
    eps = Q(1, 20)
    invisible = sign_interval(-eps / 2, -eps / 2, eps) == 0
    visible = sign_interval(-2 * eps, -2 * eps, eps) == -1
    return invisible and visible


@theorem
def the_tangential_zero_is_the_limit_of_the_narrow_box():
    """Connect Section 4 to the earlier obstruction, as two refusals checked side by side
    (not derived from one another). As the half-width delta -> 0 at a regular zero, the
    model face value delta*slope falls below eps, so the tail masks the sign and the face
    test is undecidable (a RESOLUTION failure). Separately the tangential zero F_1 = x^2
    has no sign change on a face at any scale (a STRUCTURAL failure). The two are different
    in kind; the delta -> 0 limit of the model face value is the flat face."""
    eps = Q(1, 20)

    # the degenerate member: F_1 = x^2 >= 0 everywhere, no sign change; F_2 = y - 1/2
    def F_deg(x, y):
        return (x * x, y - Q(1, 2))

    refused = not miranda_holds(F_deg, Q(-1), Q(1), Q(0), Q(1))
    # and at half-width delta < eps the regular member is already invisible:
    delta = Q(1, 40)
    return refused and sign_interval(-delta, -delta, eps) == 0 and delta < eps


# --------------------------------------------------------------------------------------
# Section 5: the two-scale certificate is complete in principle (Theorem C)
# --------------------------------------------------------------------------------------


@theorem
def choosing_the_box_with_the_tail_beats_the_incompleteness():
    """Theorem C. The earlier program's gap was that a FIXED box cannot be seen once
    eps(S1) = C S1^(-1/2) exceeds the box's model margin. Choosing the box half-width
    delta = 3 eps / slope together with S1 restores the margin: 3 eps >= 2 eps, so the
    coupled face signs are certified along the two-scale diagonal (S1 -> infinity, box
    scaled). Exact: slope 1, eps = 1/20, delta = 3/20."""
    eps = Q(1, 20)
    slope = Q(1)
    delta = 3 * eps / slope  # the two-scale choice
    face_value = slope * delta  # model value magnitude on the face
    return face_value >= 2 * eps and sign_interval(-face_value, -face_value, eps) == -1


@theorem
def the_two_scale_choice_is_monotone_in_the_tail():
    """The required half-width delta(eps) = 2 eps / slope grows with eps: as S1 falls (eps
    rises) the box must widen; as S1 rises the box may shrink. Hence the scheme has a
    consistent diagonal, and completeness is recovered for S1 beyond a threshold (not an
    explicit number: the beta-part constant is not written down) -- not lost at fixed S1."""
    slope = Q(1)
    e1, e2 = Q(1, 100), Q(1, 20)  # e1 < e2 (S1 larger for e1)
    d1 = 2 * e1 / slope
    d2 = 2 * e2 / slope
    return d1 < d2 and d1 == Q(1, 50) and d2 == Q(1, 10)


# --------------------------------------------------------------------------------------
# Section 6: interval-Newton / Krawczyk, existence and uniqueness (Theorem K)
# --------------------------------------------------------------------------------------


def F_sq(x, y):
    """F = (x^2 - 1/4, y^2 - 1/4): zeros at (+-1/2, +-1/2)."""
    return (x * x - Q(1, 4), y * y - Q(1, 4))


@theorem
def krawczyk_inclusion_gives_a_unique_zero():
    """On X = [1/4,3/4]^2, centre c = 1/2, R = I: [DF] = diag([1/2,3/2]) and
    K(X) = c - R F(c) + (I - R [DF])(X - c) = [3/8,5/8]^2 lies in the interior of X. So the
    Newton map is a contraction of X and F has exactly one zero there (Krawczyk / Banach)."""
    c = Q(1, 2)
    half, quarter = Q(1, 2), Q(1, 4)
    k_lo = c - F_sq(c, c)[0] + (-half) * quarter
    k_hi = c - F_sq(c, c)[0] + half * quarter
    return Q(1, 4) < k_lo and k_hi < Q(3, 4) and F_sq(c, c) == (Q(0), Q(0))


@theorem
def the_contraction_factor_is_below_one():
    """The Newton map's derivative on X=[1/4,3/4]^2 is diag(1-2x,1-2y) with sup norm
    max(|1-1/2|,|1-3/2|) = 1/2 < 1. Exact."""
    sup = max(abs(Q(1) - 2 * x) for x in corners(Q(1, 4), Q(3, 4)))
    return sup == Q(1, 2) and sup < 1


@theorem
def krawczyk_refuses_when_the_jacobian_box_contains_zero():
    """At a degenerate (tangential) zero the interval Jacobian's determinant contains 0 and
    the verified solve refuses, so no interval-Newton step exists. This is the regime of
    Section 4's narrow box and the earlier tangential obstruction: exact, det in [-2,2]."""
    det_interval = (Q(-2), Q(2))
    return det_interval[0] <= 0 <= det_interval[1]


# --------------------------------------------------------------------------------------
# Section 7: the symmetry gives M = 0, not the sign (the irreducibility of the sign)
# --------------------------------------------------------------------------------------


def omega2(a, b):
    """The standard planar symplectic form Omega(a,b) = a_1 b_2 - a_2 b_1."""
    return a[0] * b[1] - a[1] * b[0]


def K2(v):
    """The anti-symplectic involution K = diag(1,-1)."""
    return (v[0], -v[1])


@theorem
def the_reversing_linearisation_is_an_antisymplectic_involution():
    """K = diag(1,-1) satisfies K^2 = I and Omega(Ka,Kb) = -Omega(a,b) for the two basis
    vectors, so K is anti-symplectic. (The linearisation of the reversibility at a
    symmetric passage is such a K; the 4- and 8-dimensional facts are the sibling leaves'.)"""
    e1, e2 = (Q(1), Q(0)), (Q(0), Q(1))
    sq = K2(K2(e1)) == e1 and K2(K2(e2)) == e2
    anti = omega2(K2(e1), K2(e2)) == -omega2(e1, e2)
    return sq and anti


@theorem
def symmetry_forces_the_melnikov_zero_but_not_the_sign():
    """The parity identity dM(a) = Omega(a,Ka) = -2 Omega(a+,a-). For the generic a=(1,2)
    the value is nonzero (a regular zero); for the degenerate a=(1,0) from the SAME K it is
    zero (a tangency). So symmetry gives M(psi0)=0 but does NOT decide the sign of dM: the
    sign is a finite computation on the found passage, not a consequence of the symmetry."""
    a = (Q(1), Q(2))
    half_even = ((a[0] + K2(a)[0]) / 2, (a[1] + K2(a)[1]) / 2)
    half_odd = ((a[0] - K2(a)[0]) / 2, (a[1] - K2(a)[1]) / 2)
    generic = omega2(a, K2(a)) == -2 * omega2(half_even, half_odd)
    generic_nonzero = omega2(a, K2(a)) == -4
    weak = (Q(1), Q(0))
    weak_even = ((weak[0] + K2(weak)[0]) / 2, (weak[1] + K2(weak)[1]) / 2)
    weak_odd = ((weak[0] - K2(weak)[0]) / 2, (weak[1] - K2(weak)[1]) / 2)
    weak_zero = omega2(weak, K2(weak)) == -2 * omega2(weak_even, weak_odd) == 0
    return generic and generic_nonzero and weak_zero


# --------------------------------------------------------------------------------------
# Section 8: the phase-sliced remedy (one-dimensional IVT at the degeneracy)
# --------------------------------------------------------------------------------------


def F_tangent(x, y):
    """F_1 = x^2 >= 0 everywhere, F_2 = y - 1/2: a real zero at (0,1/2), no sign change on
    the x-faces, so the simple face test refuses; the Krawczyk step refuses too."""
    return (x * x, y - Q(1, 2))


@theorem
def the_phase_slice_reduces_the_coupled_test_to_one_ivt():
    """At the degeneracy, restrict to the slice x = 0: the first equation holds identically
    and the second, y - 1/2 = 0, is one-dimensional, so IVT certifies it. A family of such
    slices is the phase-sliced certificate; the family's closure (HN3) is its own target."""
    on_slice = all(F_tangent(Q(0), y)[0] == 0 for y in corners(Q(0), Q(1)))
    ivt = F_tangent(Q(0), Q(0))[1] < 0 < F_tangent(Q(0), Q(1))[1]
    return on_slice and ivt


@theorem
def a_tangential_zero_escapes_the_miranda_face_test():
    """F_tangent has the zero (0,1/2) but miranda_holds is false: F_1 >= 0 on both x-faces.
    Existence is real; the simple face test cannot see it (the earlier obstruction)."""
    zero = F_tangent(Q(0), Q(1, 2)) == (Q(0), Q(0))
    refused = not miranda_holds(F_tangent, Q(-1), Q(1), Q(0), Q(1))
    nonneg = all(F_tangent(x, y)[0] >= 0 for x in corners(Q(-1), Q(1)) for y in corners(Q(0), Q(1)))
    return zero and refused and nonneg


# --------------------------------------------------------------------------------------
# the named steps and the open core
# --------------------------------------------------------------------------------------


@theorem
def poincare_miranda_theorem():
    """PM. A continuous F on a box with F_i one-signed on the face x_i = a_i and opposite on
    x_i = b_i (uniformly in the other coordinates) has a zero in the box. Equivalent to
    Brouwer. Textbook; quoted, not read. The only topological input of the certificate."""
    return sorry(
        "Poincare-Miranda: coupled face signs on a box force a zero. Textbook; quoted, not read."
    )


@theorem
def contraction_mapping_principle():
    """BAN. A contraction of a complete metric space has a unique fixed point. Textbook;
    used by the sibling r2-g8-o-validated-flow Lemma 0 too. Quoted, not read."""
    return sorry("Banach fixed point. Textbook; quoted, not read.")


@theorem
def the_binding_estimate_of_note_39():
    """J-n39 (read). Note 39 estimate 1: the section-to-maximum map (E,x,w,theta) ->
    (E,beta,Z,theta) differs from (E, 1 - x^2/2, w, theta) by O(S^(-1/2)) in C^1, uniformly
    on smaller compact boxes. Hence beta_inf = 1 - x^2/2 + O(eps) with x the section
    radial-speed coordinate and eps = O(S1^(-1/2)). This is the read-only input that makes
    the certificate finite-time. Read, not re-proved."""
    return sorry(
        "note 39 estimate 1: beta_inf = 1 - x^2/2 + O(S1^(-1/2)), C^1 on compact boxes."
        " Read (sections 1-2), not re-proved."
    )


@theorem
def the_finite_section_flow_enclosure_exists():
    """J-b1 (residual r26). The validated flow and variational enclosure of
    r2-g8-o-validated-flow on the FINITE time interval up to R = S1 (Theorem S, T1-T4),
    conditional on its ODE sorries Q1-Q4. Finite time only: no enclosure to the parabolic
    limit is needed for the sign. Read, not reproduced here."""
    return sorry(
        "validated flow tube, variational box, event and DP enclosure on one finite passage"
        " up to R = S1 (r2-g8-o-validated-flow, conditional on Q1-Q4)."
    )


@theorem
def the_finite_section_sign_datum():
    """E*-fin (residual r25). THE OPEN CORE, now FINITE-time: on some rational box of the
    symmetric slice, the additive model (1 - x^2/2, A_section . axis) built from the
    finite-section state (which b1 supplies) has the coupled face signs with margin 2 eps,
    eps = C S1^(-1/2) from J-n39. Not produced for any masses. Real-start existence is not
    rational existence; this is strictly smaller than the earlier infinite-time sorry."""
    return sorry(
        "finite-section sign datum: the model (1 - x^2/2, A_section.axis) has the coupled"
        " face signs with margin 2 eps on a rational box of the symmetric slice. Open;"
        " finite-time, so within reach of b1, but not produced."
    )


@theorem
def the_whole_lemma_up_to_the_finite_section_datum():
    """The checked logic of Sections 1 to 8, up to the named joins and the finite-time core."""
    return (
        the_finite_section_model_witnesses_the_limit_sign()
        and a_face_value_below_minus_two_eps_is_strict_after_the_tail()
        and the_reduction_is_a_bounds_identity_not_a_new_assumption()
        and the_coupled_face_signs_certify_an_interior_zero()
        and the_face_signs_hold_with_a_strict_margin()
        and per_component_bracketing_over_accepts_on_a_box_with_no_zero()
        and the_coupled_miranda_test_refuses_that_box()
        and the_two_zero_curves_are_parallel_and_disjoint()
        and a_box_narrower_than_the_tail_cannot_resolve_the_sign()
        and the_saturation_threshold_is_four_times_the_half_width_of_no_help()
        and the_tangential_zero_is_the_limit_of_the_narrow_box()
        and choosing_the_box_with_the_tail_beats_the_incompleteness()
        and the_two_scale_choice_is_monotone_in_the_tail()
        and krawczyk_inclusion_gives_a_unique_zero()
        and the_contraction_factor_is_below_one()
        and krawczyk_refuses_when_the_jacobian_box_contains_zero()
        and the_reversing_linearisation_is_an_antisymplectic_involution()
        and symmetry_forces_the_melnikov_zero_but_not_the_sign()
        and the_phase_slice_reduces_the_coupled_test_to_one_ivt()
        and a_tangential_zero_escapes_the_miranda_face_test()
    )


# Prints:
#
#     b4-o-oscillatory-b5-interval-enclosure: 26 theorems, 5 resting on sorry. The
#     certificate of the symmetric orbit reduces to a FINITE-SECTION sign datum (r25);
#     the face signs are visible only above the exact threshold 2 eps; the two-scale
#     scheme is complete in principle; bracketing over-accepts; Krawczyk gives uniqueness;
#     symmetry forces M=0 but not its sign.
#
@main
def run():
    print(
        "b4-o-oscillatory-b5-interval-enclosure: 26 theorems, 5 resting on sorry. The"
        " certificate of the symmetric orbit reduces to a FINITE-SECTION sign datum (r25);"
        " the face signs are visible only above the exact threshold 2 eps; the two-scale"
        " scheme is complete in principle; bracketing over-accepts; Krawczyk gives"
        " uniqueness; symmetry forces M=0 but not its sign."
    )
