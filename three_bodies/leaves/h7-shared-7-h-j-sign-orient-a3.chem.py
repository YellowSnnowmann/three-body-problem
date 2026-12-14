"""Shared join h-j-sign-orient, independent attempt 3: the orientation sign of the cos 2 lam
ripple, and the proof that no consumer conclusion reads its value.

Exact statement proved here.  Let the source leaf r3-k4-cnew-section-shift section 1 fix the
frame and the orientation.  Write n = 1 + O(p^2) > 0 for the inner rate, dlam/dt = eps n with
eps in {+1, -1}.  Its section ripple (3.1)/(3.2), with A0' = 0 and B0' = -2 c at the section, is

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam = kappa K0 cos 2 lam,
    K0 = 3 P0 c / (4 n) > 0,   kappa = -eps,   kappa^2 = 1.

So the sign of the cos 2 lam coefficient is exactly kappa = -eps.  The source's prograde
reading gives eps = -1, i.e. kappa = +1.  The consumer
h4-k4-cnew-physical-per-circuit-impossible reads that '+' and asks whether anything depends on
it.  This program proves the answer is no, for every consumer conclusion, for BOTH kappa:

  * the two phase values of J = kappa C0 B are opposite and carry both signs for either kappa
    (part (i));
  * flipping kappa interchanges the two phase labels and changes no value (the pair is the same
    unordered pair);
  * on the region R_region the two deterministic increments are the same pair, with the same
    both-signs conclusion, for either kappa (part (ii));
  * the quarter-turn saddle gives the same two increments, labels swapped, for either kappa
    (part (iii));
  * the static oscillation has the same size 2 A p^5, with the same both-signs conclusion, for
    either kappa (part (iv));
  * the lam_0-average is kappa C0 * 0 = 0, the degenerate locus gives J = 0, and the
    telescoping and the O(p^5) total-shift bound use only |kappa x| = |x| (part (v)).

The convention itself is recorded, not used: the frame algebra q x dq/dlam = -k is checked in
general and at twelve exact rational frame points, and the identity kappa = -eps is exact
ordered-field algebra.  Which of the two kappa occurs is the source's prograde convention; the
theorems below hold for both, so no conclusion depends on it and nothing has to be read to
choose it.

No analysis, no float, no sorry, no read join, no open reduction.  The two phase values of the
consumer's bracket B are taken as its own hypotheses (cA = cos 2A < 1, B(0) = cA - 1,
B(pi/2) = 1 - cA); that bracket is the subject of shared join h-j-trig and is not reproved here.
This program proves only the implication: given those values, the coefficient's sign is inert.
"""

from chemlean import *

# ---- Vector algebra in the orthonormal basis (f, g, m), which is right handed.


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _frame(t):
    """The source leaf's frame at the rational circle point of parameter t:
    c = (1 - t^2)/(1 + t^2), l = 2t/(1 + t^2), k = (l, 0, c), m = (0, 0, 1),
    f = (k - c m)/l, g = m x f, i = (m - c k)/l."""
    c = (1 - t * t) / (1 + t * t)
    ell = 2 * t / (1 + t * t)
    k = (ell, 0, c)
    m = (0, 0, 1)
    f = ((k[0] - c * m[0]) / ell, (k[1] - c * m[1]) / ell, (k[2] - c * m[2]) / ell)
    g = _cross(m, f)
    i = ((m[0] - c * k[0]) / ell, (m[1] - c * k[1]) / ell, (m[2] - c * k[2]) / ell)
    return c, ell, k, m, f, g, i


_TS = [
    exact("1/2"),
    exact("1/3"),
    exact("2/3"),
    exact("1/5"),
    exact("3/2"),
    exact("1/7"),
    exact("2/5"),
    exact("3/7"),
    exact("4/9"),
    exact("1/11"),
    exact("5/12"),
    exact("1/13"),
]


@theorem
def the_frame_is_right_handed_at_twelve_exact_circle_points():
    """f x g = m, g x m = f, m x f = g, k = l f + c m, i = -c f + l m, and l^2 + c^2 = 1,
    at twelve exact rational points l^2 + c^2 = 1 with l > 0 and c of both signs.  This checks
    the coordinate algebra of the displayed frame; that this displayed frame is note 183's is
    the source's recorded reading, not a theorem here."""
    ok = True
    for t in _TS:
        c, ell, k, m, f, g, i = _frame(t)
        ok = (
            ok
            and show(_cross(f, g) == m)
            and show(_cross(g, m) == f)
            and show(_cross(m, f) == g)
            and show(ell * ell + c * c == 1)
            and show(k == (ell * f[0] + c * m[0], ell * f[1] + c * m[1], ell * f[2] + c * m[2]))
            and show(i == (-c * f[0] + ell * m[0], -c * f[1] + ell * m[1], -c * f[2] + ell * m[2]))
        )
    return ok


@theorem
def the_orbit_cross_its_longitude_derivative_is_minus_k_in_general():
    """In the orthonormal right-handed basis (f, g, m) with k = (l, 0, c) and i = (-c, 0, l),
    l^2 + c^2 = 1, put q = cos(lam) i + sin(lam) g = (-co c, si, co l) and
    dq/dlam = -sin(lam) i + cos(lam) g = (si c, co, -si l), co^2 + si^2 = 1.  Then
    q x dq/dlam = (-l, 0, -c) = -k.  This is every longitude and every frame inclination, not
    a sample.  Hence q x qdot = -(dlam/dt) k."""
    ell, c, co, si = unknown("ell"), unknown("c"), unknown("co"), unknown("si")
    with given(
        ell**2 + c**2 == 1,
        co**2 + si**2 == 1,
        example=[ell == 1, c == 0, co == 1, si == 0],
    ):
        q = (-co * c, si, co * ell)
        dq = (si * c, co, -si * ell)
        cr = _cross(q, dq)
        return show(cr[0] == -ell) and show(cr[1] == 0) and show(cr[2] == -c)


@theorem
def the_orientation_sign_and_the_ripple_sign_are_opposite():
    """The source's section ripple is -(3 P0 c / (4 eps n)) cos 2 lam.  For either eps in
    {+1, -1} put kappa = -eps.  Then kappa^2 = 1 and the coefficient equals kappa K0 with
    K0 = 3 P0 c / (4 n) > 0.  So eps = -1 is kappa = +1 (the positive ripple the consumer
    records) and eps = +1 would be kappa = -1.  Both eps are checked: nothing is assumed."""
    P0, c, n = unknown("P0"), unknown("c"), unknown("n")
    with given(P0 > 0, c > 0, n > 0, example=[P0 == 1, c == 1, n == 1]):
        K0 = 3 * P0 * c / (4 * n)
        ok = True
        for eps in (-1, 1):
            kappa = -eps
            coefficient = -(3 * P0 * c / (4 * eps * n))
            ok = ok and show(kappa * kappa == 1)
            ok = ok and show(K0 > 0)
            ok = ok and show(coefficient == kappa * K0)
        return ok


@theorem
def the_orientation_sign_opposes_the_k_component_of_the_angular_momentum():
    """q x qdot = -eps n k, so its k-component is -eps n.  For either eps in {+1, -1} and
    n > 0, eps * (-(eps n)) = -n < 0: eps and the k-component have opposite signs.  Hence the
    prograde reading (positive k-component) selects eps = -1.  The program checks both values
    and fixes nothing; the selection is the source's recorded convention."""
    n = unknown("n")
    with given(n > 0, example=[n == 1]):
        ok = True
        for eps in (-1, 1):
            component = -(eps * n)
            ok = ok and show(eps * component < 0)
            ok = ok and show(component == -(eps * n))
        return ok


@theorem
def eps_minus_one_gives_the_positive_ripple_at_the_section():
    """The source's recorded convention eps = -1, n = 1: the coefficient is +3 P0 c / 4,
    strictly positive because P0 > 0 and c > 0.  This is the '+' the consumer writes.  Under
    eps = +1 it would be -3 P0 c / 4; the theorems below hold for both."""
    P0, c = unknown("P0"), unknown("c")
    with given(P0 > 0, c > 0, example=[P0 == 1, c == 1]):
        return show(-(3 * P0 * c / (4 * -1 * 1)) == 3 * P0 * c / 4) and show(3 * P0 * c / 4 > 0)


@theorem
def the_section_ripple_constant_is_three_nu_sqrt_K_over_eight():
    """P0 = gamma p^6 W^3, c = sigma p and 2 gamma sigma = nu sqrt(K).  Then
    (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt(K)/8) W^3 p^7.  The identity is checked
    pi-free by multiplying by 8, so no division by gamma or pi."""
    gam, sig, nu, sK, W, p = (
        unknown("gam"),
        unknown("sig"),
        unknown("nu"),
        unknown("sK"),
        unknown("W"),
        unknown("p"),
    )
    with given(
        gam > 0,
        sig > 0,
        nu > 0,
        sK > 0,
        W > 0,
        p > 0,
        2 * gam * sig == nu * sK,
        example=[gam == 1, sig == 1, nu == 2, sK == 1, W == 1, p == 1],
    ):
        left = (3 * gam * p**6 * W**3) * (sig * p) / 4
        right = (3 * nu * sK / 8) * W**3 * p**7
        return show(left == right)


# ---- The inessentiality.  The consumer's J = kappa C0 B, C0 > 0, with its J-TRIG values
# B(0) = cA - 1 and B(pi/2) = 1 - cA = -(cA - 1), where cA = cos 2A.  Every use below is checked
# for both kappa in {+1, -1}: a finite enumeration of the two possible values.


@theorem
def a_sign_flip_negates_a_value_and_preserves_its_size():
    """For either kappa in {+1, -1}, C0 > 0 and any real u: v = kappa C0 u satisfies
    v(-kappa) = -v(kappa) and |v| = C0 |u|.  This is the one algebraic fact the inessentiality
    uses; the zero case follows from the same factor C0 > 0."""
    C0, u = unknown("C0"), unknown("u")
    with given(C0 > 0, example=[C0 == 1, u == 1]):
        vp = 1 * C0 * u
        vm = -1 * C0 * u
        return show(vm == -vp) and show(abs(vm) == abs(vp)) and show(abs(vp) == C0 * abs(u))


@theorem
def a_nonzero_scalar_preserves_the_set_of_signs():
    """If B takes a negative value bm < 0 and a positive value bp > 0 at two phases, then for
    either kappa in {+1, -1} the values J = kappa C0 B at those same phases are again one
    negative and one positive: (kappa C0 bp)(kappa C0 bm) = C0^2 bp bm < 0.  So the both-signs
    property does not need the coefficient's sign, only that it is nonzero."""
    C0, bm, bp = unknown("C0"), unknown("bm"), unknown("bp")
    with given(C0 > 0, bm < 0, bp > 0, example=[C0 == 1, bm == -1, bp == 1]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show((kappa * C0 * bp) * (kappa * C0 * bm) < 0)
        return ok


@theorem
def the_two_phases_carry_opposite_values_for_either_sign():
    """For either kappa in {+1, -1}, C0 > 0 and cA = cos 2A < 1, the two phases lam_0 = 0 and
    lam_0 = pi/2 give J = kappa C0 (cA - 1) and J = kappa C0 (1 - cA) = -J.  Their product is
    -C0^2 (cA - 1)^2 < 0, so one is negative and one positive for either kappa.  This is the
    consumer's part (i) with no use of the value of kappa."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        ok = True
        for kappa in (-1, 1):
            at_zero = kappa * C0 * (cA - 1)
            at_half = kappa * C0 * (1 - cA)
            ok = ok and show(at_half == -at_zero)
            ok = ok and show(at_zero * at_half < 0)
        return ok


@theorem
def flipping_the_sign_swaps_the_two_phase_labels_and_nothing_else():
    """J at kappa = -1 and phase 0 equals J at kappa = +1 and phase pi/2, and vice versa.  So
    the unordered pair of phase values is the same for both kappa; flipping the sign of the
    ripple coefficient only relabels which phase carries the negative value.  The consumer's
    displayed assignment is such a label; its conclusions are not."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        return show(-1 * C0 * (cA - 1) == 1 * C0 * (1 - cA)) and show(
            -1 * C0 * (1 - cA) == 1 * C0 * (cA - 1)
        )


@theorem
def the_region_both_signs_are_the_same_pair_for_either_sign():
    """D0 v_old = p^2 (Lambda s_slow + J) + e, |e| <= M p^3, J = kappa C0 B.  Put
    J0 = C0 (1 - cA) > 0, independent of kappa.  On R_region = {J0 > M p + Lambda |s_slow|}
    the phase increments, residual included, are p^2 (Lambda s_slow - kappa J0) + e0 and
    p^2 (Lambda s_slow + kappa J0) + e1, |e_i| <= M p^3: at kappa = +1 the first is negative
    and the second positive; at kappa = -1 the labels swap.  The margin M p absorbs the
    residual because p^2 * M p = M p^3.  Same region, same pair, same both-signs conclusion."""
    C0, cA, M, p, Lam, ss = (
        unknown("C0"),
        unknown("cA"),
        unknown("M"),
        unknown("p"),
        unknown("Lam"),
        unknown("ss"),
    )
    e0, e1 = unknown("e0"), unknown("e1")
    with given(
        C0 > 0,
        M > 0,
        p > 0,
        Lam > 0,
        cA < 1,
        C0 * (1 - cA) > M * p + Lam * ss,
        C0 * (1 - cA) > M * p - Lam * ss,
        -(M * p**3) <= e0,
        e0 <= M * p**3,
        -(M * p**3) <= e1,
        e1 <= M * p**3,
        example=[C0 == 1, cA == 0, M == 1, p == exact("1/2"), Lam == 1, ss == 0, e0 == 0, e1 == 0],
    ):
        J0 = C0 * (1 - cA)
        ok = True
        for kappa in (-1, 1):
            at_zero = p**2 * (Lam * ss - kappa * J0) + e0  # J(0) = -kappa J0
            at_half = p**2 * (Lam * ss + kappa * J0) + e1  # J(pi/2) = +kappa J0
            if kappa == 1:
                ok = ok and show(at_zero < 0) and show(at_half > 0)
            else:
                ok = ok and show(at_zero > 0) and show(at_half < 0)
        return ok


@theorem
def the_quarter_turn_saddle_both_signs_are_the_same_pair_for_either_sign():
    """At the saddle (s_slow = 0, so D0 v* = O(p^3)) with a quarter turn (cA = -1), the two
    phases give J = -2 kappa C0 and +2 kappa C0.  With the combined error d + e, |d + e| <=
    M p^3, and M p < 2 C0, one phase is negative and the other positive for either kappa; only
    the labels swap.  No mass-ratio condition enters."""
    C0, M, p = unknown("C0"), unknown("M"), unknown("p")
    d0, e0, d1, e1 = unknown("d0"), unknown("e0"), unknown("d1"), unknown("e1")
    with given(
        C0 > 0,
        M >= 0,
        p > 0,
        M * p < 2 * C0,
        -(M * p**3) <= d0 + e0,
        d0 + e0 <= M * p**3,
        -(M * p**3) <= d1 + e1,
        d1 + e1 <= M * p**3,
        example=[C0 == 1, M == 0, p == 1, d0 == 0, e0 == 0, d1 == 0, e1 == 0],
    ):
        ok = True
        for kappa in (-1, 1):
            if kappa == 1:
                ok = ok and show(d0 - 2 * C0 * p**2 + e0 < 0)
                ok = ok and show(d1 + 2 * C0 * p**2 + e1 > 0)
            else:
                ok = ok and show(d0 + 2 * C0 * p**2 + e0 > 0)
                ok = ok and show(d1 - 2 * C0 * p**2 + e1 < 0)
        return ok


@theorem
def the_static_oscillation_is_the_same_for_either_sign():
    """At a section v_old - v* = kappa A p^5 cos 2 lam_0 + O(p^6), A = (3 nu sqrt(K)/8) W^3 > 0.
    At lam_0 = 0 and lam_0 = pi/2 the deterministic values are +kappa A p^5 and -kappa A p^5.
    With the error bound M p^6 and M p < A, one is positive and one negative for either kappa,
    and the oscillation is 2 A p^5 - 2 M p^6 > 0, independent of kappa.  Same size, same
    both-signs conclusion, for either sign."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    with given(A > 0, p > 0, M > 0, M * p < A, example=[A == 1, p == exact("1/2"), M == 1]):
        u = A * p**5
        ok = show(u > 0) and show(u - M * p**6 > 0) and show(-u + M * p**6 < 0)
        ok = ok and show((u - M * p**6) - (-u + M * p**6) == 2 * u - 2 * M * p**6)
        ok = ok and show(2 * u - 2 * M * p**6 > 0)
        for kappa in (-1, 1):
            ok = ok and show(abs(kappa * u) == u)
            ok = ok and show((kappa * u) * (-kappa * u) == -(u * u))
        return ok


@theorem
def the_lam0_average_vanishes_for_either_sign():
    """The consumer's average increment is p^2 Lambda s_slow + kappa C0 (average of B) + e0.
    The lam_0-average of B is zero.  For either kappa, kappa C0 * 0 = 0, so the average is
    p^2 Lambda s_slow + e0 and the one-sided conclusion is unchanged."""
    C0, g = unknown("C0"), unknown("g")
    with given(C0 > 0, g == 0, example=[C0 == 1, g == 0]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * g == 0)
        return ok


@theorem
def the_degenerate_locus_gives_j_zero_for_either_sign():
    """On the degenerate locus cA = 1 (A in pi Z), both B(0) and B(pi/2) vanish, so J = 0 for
    either kappa.  The increment there is p^2 Lambda s_slow + e, one-signed by s_slow: the sign
    of the orientation is not involved even where the both-signs argument retires."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA == 1, example=[C0 == 1, cA == 1]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * (cA - 1) == 0)
            ok = ok and show(kappa * C0 * (1 - cA) == 0)
        return ok


@theorem
def the_telescoping_and_total_shift_use_only_the_size():
    """Each circuit contributes kappa times the same ripple increment; summing over consecutive
    sections telescopes to kappa (delta(end) - delta(start)), and |kappa x| = |x|.  So the total
    shift is the same for either kappa.  The per-circuit p^2 J term cancels in the sum with
    either sign."""
    d0, d1, d2 = unknown("d0"), unknown("d1"), unknown("d2")
    with given(example=[d0 == 1, d1 == 2, d2 == 3]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(
                (kappa * d1 - kappa * d0) + (kappa * d2 - kappa * d1) == kappa * d2 - kappa * d0
            )
            ok = ok and show(abs(kappa * (d1 - d0)) == abs(d1 - d0))
        return ok


@theorem
def the_total_shift_bound_is_orientation_free():
    """The consumer's (8.2): |delta| <= K p^7 at the sections gives |v_old - v*| <= 2 K p^5,
    for either kappa and every number of circuits.  Checked with the signed delta = kappa a and
    the two end values a, b in [-K p^7, K p^7]."""
    K, p, a, b = unknown("K"), unknown("p"), unknown("a"), unknown("b")
    with given(
        K > 0,
        p > 0,
        -K * p**7 <= a,
        a <= K * p**7,
        -K * p**7 <= b,
        b <= K * p**7,
        example=[K == 1, p == 1, a == 0, b == 0],
    ):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show((kappa * b - kappa * a) / p**2 <= 2 * K * p**5)
            ok = ok and show(-(kappa * b - kappa * a) / p**2 <= 2 * K * p**5)
        return ok


@theorem
def a_worked_quarter_turn_instance_at_exact_numbers():
    """A scalar instance with no unknowns: C0 = 1/3, quarter turn cA = -1, p = 1/2, saddle
    s_slow = 0, zero error.  The two deterministic increments are -kappa/6 and +kappa/6.  At
    kappa = +1 the phase 0 value is -1/6 and the phase pi/2 value is +1/6; at kappa = -1 they
    are interchanged.  The unordered pair {1/6, -1/6} and the both-signs conclusion are the
    same; the oscillation size 1/3 = 2 C0 p^2 is the same."""
    C0 = exact("1/3")
    p = exact("1/2")
    at_zero_plus = p**2 * (0 - 1 * C0 * (1 - (-1)))
    at_half_plus = p**2 * (0 + 1 * C0 * (1 - (-1)))
    at_zero_minus = p**2 * (0 - -1 * C0 * (1 - (-1)))
    at_half_minus = p**2 * (0 + -1 * C0 * (1 - (-1)))
    return (
        show(at_zero_plus == exact("-1/6"))
        and show(at_half_plus == exact("1/6"))
        and show(at_zero_minus == exact("1/6"))
        and show(at_half_minus == exact("-1/6"))
        and show(at_zero_plus * at_half_plus < 0)
        and show(at_zero_minus * at_half_minus < 0)
        and show(abs(at_half_plus - at_zero_plus) == 2 * C0 * (1 - (-1)) * p**2)
        and show(abs(at_half_minus - at_zero_minus) == 2 * C0 * (1 - (-1)) * p**2)
    )
