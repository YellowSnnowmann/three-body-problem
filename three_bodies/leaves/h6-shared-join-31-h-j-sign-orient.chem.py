"""Shared join 31, h-j-sign-orient: the sign of the cos 2 lam ripple and why no consumer needs it.

The source leaf r3-k4-cnew-section-shift section 1 fixes the orientation of the inner
longitude: the inner orbit is q = cos lam i + sin lam g, so q x dq/dlam = i x g = -k; the
inner spin is along +k, so q x qdot is along +k, hence dlam/dt = eps n with eps = -1 and
n = 1 + O(p^2) > 0.  Section 3's zero-mean primitive then gives, at the section,

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam = +(3/4) P0 c cos 2 lam
                  = (3 nu sqrt(K)/8) W^3 p^7 cos 2 lam     (eps = -1, n = 1),

with P0 = gamma p^6 W^3 and c = sigma p.  The consumer
h4-k4-cnew-physical-per-circuit-impossible reads this sign, and uses it in no conclusion:
its bracket B = cos 2(lam_0 + A) - cos 2 lam_0 carries both signs, and every conclusion it
draws is a both-signs or a size statement.

This program checks, exactly and for every case:

  * the frame algebra: the frame (f, g, m) is right handed, k = l f + c m, i = -c f + l m,
    so q x dq/dlam = i x g = -k for a general longitude (cos^2 + sin^2 = 1), at exact
    rational frame points and in the general orthonormal-basis coordinates;
  * the spin alignment: writing dlam/dt = eps n with n > 0, the k-component of q x qdot is
    -eps n, which is positive only for eps = -1; and the ripple coefficient
    -(3 P0 c / (4 eps n)) equals s K0 with K0 = 3 P0 c / (4 n) > 0 and s = -eps, so the
    source's eps = -1 is s = +1 and its eps = +1 would be s = -1;
  * the constant: (3/4) P0 c with P0 = gamma p^6 W^3, c = sigma p and 2 gamma sigma =
    nu sqrt(K) is (3 nu sqrt(K)/8) W^3 p^7;
  * the inessentiality, for either s in {+1, -1}: the two phases carry opposite values of
    J = s C0 B, the pair at s = -1 is the pair at s = +1 with the phases swapped, the
    region R_region and its both-signs conclusion are the same pair, the quarter-turn
    saddle gives the same two increments, the static oscillation has the same size
    2 A p^5, the lam_0 average vanishes, the degenerate locus gives J = 0, and the
    telescoping / total-shift bound uses only |s x| = |x|.

It proves no analysis.  The two phase values of B are the consumer's existing trig join
J-TRIG (cos 0 = 1, cos pi = -1, cos(pi + x) = -cos x); the program uses only their exact
consequence B(pi/2) = -B(0), taken as cA - 1 and 1 - cA with cA = cos 2A.  The convention
itself is read from the source leaf; nothing here re-derives it and no conclusion uses its
value.  No float, no sorry, no new read join.
"""

from chemlean import *

# ---- Vector algebra in the orthonormal basis (f, g, m), which is right handed.


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _frame(t):
    """The source leaf's frame at the rational circle point of parameter t:
    k = (l, 0, c), m = (0, 0, 1), f = (k - c m)/l, g = m x f, i = (m - c k)/l."""
    c = (1 - t * t) / (1 + t * t)
    ell = 2 * t / (1 + t * t)
    k = (ell, 0, c)
    m = (0, 0, 1)
    f = ((k[0] - c * m[0]) / ell, (k[1] - c * m[1]) / ell, (k[2] - c * m[2]) / ell)
    g = _cross(m, f)
    i = ((m[0] - c * k[0]) / ell, (m[1] - c * k[1]) / ell, (m[2] - c * k[2]) / ell)
    return c, ell, k, m, f, g, i


_TS = [1 / 2, 1 / 3, 2 / 3, 1 / 5, 3 / 2, 1 / 7, 2 / 5, 3 / 7, 4 / 9, 1 / 11, 5 / 12, 1 / 13]


@theorem
def the_frame_is_right_handed_and_k_is_l_f_plus_c_m_at_twelve_points():
    """f x g = m, g x m = f, m x f = g, k = l f + c m, i = -c f + l m, and l^2 + c^2 = 1.
    Twelve exact rational points of the circle l^2 + c^2 = 1 with l > 0 and c of both signs.
    This is the frame of the source leaf section 1; it is checked here so that the identity
    q x dq/dlam = -k does not rest on a read frame."""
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
    """In the orthonormal right-handed basis (f, g, m), with k = (l, 0, c) and
    i = (-c, 0, l) and l^2 + c^2 = 1, take q = cos(lam) i + sin(lam) g = (-co c, si, co l)
    and dq/dlam = -sin(lam) i + cos(lam) g = (si c, co, -si l), with co^2 + si^2 = 1.
    Then q x dq/dlam = (-l, 0, -c) = -k.  This is every longitude (co, si on the unit circle)
    and every frame inclination c, not a sample.  Hence q x qdot = -(dlam/dt) k."""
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
def the_spin_alignment_selects_eps_minus_one():
    """dlam/dt = eps n with n > 0.  q x qdot = -(dlam/dt) k = -eps n k.  The inner spin is
    along +k, so the k-component of q x qdot is positive.  For eps = +1 that component is
    -n < 0; for eps = -1 it is +n > 0.  So the prograde convention selects eps = -1.
    Both possible signs are checked; nothing is assumed about eps."""
    n = unknown("n")
    with given(n > 0, example=[n == 1]):
        ok = True
        for eps in (-1, 1):
            component = -(eps * n)  # k-component of q x qdot when dlam/dt = eps n
            # eps and the k-component have opposite signs: eps * component = -n < 0.
            # Hence eps = +1 gives a negative component and eps = -1 a positive one.
            ok = ok and show(eps * component < 0)
        return ok


@theorem
def the_ripple_sign_is_the_orientation_sign():
    """The zero-mean primitive at the section is C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam.
    For either eps in {+1, -1} write s = -eps (so s = -1/eps, s^2 = 1).  Then the coefficient
    equals s K0 with K0 = 3 P0 c / (4 n) > 0.  Thus eps = -1 is s = +1 (positive ripple) and
    eps = +1 would be s = -1.  The sign is exactly the orientation sign, and nothing else."""
    P0, c, n = unknown("P0"), unknown("c"), unknown("n")
    with given(P0 > 0, c > 0, n > 0, example=[P0 == 1, c == 1, n == 1]):
        K0 = 3 * P0 * c / (4 * n)
        ok = True
        for eps in (-1, 1):
            s = -eps
            coefficient = -(3 * P0 * c / (4 * eps * n))
            ok = ok and show(s * s == 1)
            ok = ok and show(coefficient == s * K0)
            ok = ok and show(K0 > 0)
        return ok


@theorem
def eps_minus_one_gives_the_positive_ripple_at_the_section():
    """The source's eps = -1 with n = 1: the coefficient is +3 P0 c / 4, strictly positive
    because P0 > 0 and c > 0.  Under eps = +1 it would be -3 P0 c / 4.  This is the sign the
    consumer records as '+', and the only place its value is used."""
    P0, c = unknown("P0"), unknown("c")
    with given(P0 > 0, c > 0, example=[P0 == 1, c == 1]):
        return show(-(3 * P0 * c / (4 * -1 * 1)) == 3 * P0 * c / 4) and show(3 * P0 * c / 4 > 0)


@theorem
def the_section_ripple_constant_is_three_nu_sqrt_K_over_eight():
    """P0 = gamma p^6 W^3, c = sigma p, and 2 gamma sigma = nu sqrt(K).  Then
    (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt(K)/8) W^3 p^7.  The coefficient
    identity is checked pi-free by multiplying both sides by 8, so no division by gamma."""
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


# ---- The inessentiality: everything the consumer concludes is the same for s = +1 and s = -1.
#
# The consumer's J = s C0 B, with C0 = (nu K/(4 pi gamma)) W^3 > 0 and, by its J-TRIG join,
# B(lam_0 = 0) = cA - 1 and B(lam_0 = pi/2) = 1 - cA = -(cA - 1), where cA = cos 2A.
# The two phase values of J are therefore s C0 (cA - 1) and -s C0 (cA - 1).


@theorem
def the_two_phases_carry_opposite_values_for_either_orientation():
    """For either s in {+1, -1}, C0 > 0 and cA < 1, the two phases lam_0 = 0 and lam_0 = pi/2
    give J = s C0 (cA - 1) and J = -s C0 (cA - 1).  Their product is
    -C0^2 (cA - 1)^2 < 0, so one is negative and one positive, for either s.  This is the
    both-signs statement of the consumer's part (i) without any use of the value of s."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        ok = True
        for s in (-1, 1):
            at_zero = s * C0 * (cA - 1)
            at_half = s * C0 * (1 - cA)
            ok = ok and show(at_half == -at_zero)
            ok = ok and show(at_zero * at_half < 0)
        return ok


@theorem
def flipping_the_orientation_swaps_the_two_phases_and_nothing_else():
    """The pair of phase values at s = -1 is the pair at s = +1 with the two phases
    interchanged: J(-1, 0) = J(+1, pi/2) and J(-1, pi/2) = J(+1, 0).  So flipping the
    orientation relabels the two phases and leaves the set of values unchanged.  The
    consumer's displayed assignment (which phase is negative) flips; no later step uses it."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        return show(-1 * C0 * (cA - 1) == C0 * (1 - cA)) and show(
            -1 * C0 * (1 - cA) == C0 * (cA - 1)
        )


@theorem
def the_region_both_signs_are_the_same_pair_for_either_orientation():
    """D0 v_old = p^2 (Lambda s_slow + J) + eps with |eps| <= M p^3, J = s C0 B.  Put
    J0 = C0 (1 - cA) > 0, independent of s.  On R_region = {J0 > M p + Lambda |s_slow|}
    the pair of deterministic increments at the two phases is
    p^2 (Lambda s_slow - s J0), p^2 (Lambda s_slow + s J0): at s = +1 the first is negative
    and the second positive, at s = -1 the labels swap.  Same region, same pair, either s."""
    C0, cA, M, p, Lam, ss = (
        unknown("C0"),
        unknown("cA"),
        unknown("M"),
        unknown("p"),
        unknown("Lam"),
        unknown("ss"),
    )
    with given(
        C0 > 0,
        M > 0,
        p > 0,
        Lam > 0,
        cA < 1,
        C0 * (1 - cA) > M * p + Lam * ss,
        C0 * (1 - cA) > M * p - Lam * ss,
        example=[C0 == 1, cA == 0, M == 1, p == exact("1/2"), Lam == 1, ss == 0],
    ):
        J0 = C0 * (1 - cA)
        ok = True
        for s in (-1, 1):
            at_zero = p**2 * (Lam * ss - s * J0)  # J at lam_0 = 0 is -s J0
            at_half = p**2 * (Lam * ss + s * J0)  # J at lam_0 = pi/2 is +s J0
            if s == 1:
                ok = ok and show(at_zero < 0) and show(at_half > 0)
            else:
                ok = ok and show(at_zero > 0) and show(at_half < 0)
        return ok


@theorem
def the_quarter_turn_saddle_both_signs_are_the_same_pair_for_either_orientation():
    """At the saddle (s_slow = 0, so D0 v* = O(p^3)) with a quarter turn (cA = -1), J takes
    the values -2 s C0 and +2 s C0 at the two phases, C0 > 0.  With the combined error
    d + e, |d + e| <= M p^3, and M p < 2 C0, one phase is negative and the other positive
    for either s; only the labels swap.  No mass-ratio condition enters."""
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
        for s in (-1, 1):
            # J at phase 0 is -2 s C0, at phase pi/2 is +2 s C0; add d + e to each.
            if s == 1:
                ok = ok and show(d0 - 2 * C0 * p**2 + e0 < 0)
                ok = ok and show(d1 + 2 * C0 * p**2 + e1 > 0)
            else:
                ok = ok and show(d0 + 2 * C0 * p**2 + e0 > 0)
                ok = ok and show(d1 - 2 * C0 * p**2 + e1 < 0)
        return ok


@theorem
def the_static_oscillation_is_the_same_for_either_orientation():
    """At a section v_old - v* = s A p^5 cos 2 lam_0 + O(p^6) with A = (3 nu sqrt(K)/8) W^3 > 0.
    At lam_0 = 0 and lam_0 = pi/2 the deterministic values are +s A p^5 and -s A p^5.  With the
    error bound M p^6 and M p < A, one is positive and one negative for either s, and the
    oscillation between the two phases is 2 A p^5 - 2 M p^6 > 0, independent of s.  So the
    consumer's part (iv) has the same size and the same both-signs conclusion under either sign."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    with given(A > 0, p > 0, M > 0, M * p < A, example=[A == 1, p == exact("1/2"), M == 1]):
        u = A * p**5
        # The two deterministic phase values are {u, -u} for either sign; the error is at
        # most M p^6 either way.  Guaranteed bounds: u - M p^6 > 0 at the phase with +u,
        # and -u + M p^6 < 0 at the phase with -u.  Their separation is the oscillation.
        ok = show(u > 0) and show(u - M * p**6 > 0) and show(-u + M * p**6 < 0)
        ok = ok and show((u - M * p**6) - (-u + M * p**6) == 2 * u - 2 * M * p**6)
        ok = ok and show(2 * u - 2 * M * p**6 > 0)
        for s in (-1, 1):
            # s u and -s u are the same pair {u, -u}, in one order or the other.
            ok = ok and show(abs(s * u) == u)
            ok = ok and show((s * u) * (-s * u) == -(u * u))
        return ok


@theorem
def the_lam0_average_vanishes_for_either_orientation():
    """The consumer's average increment is p^2 Lambda s_slow + s C0 (average of B) + e0.
    The lam_0-average of B is zero (the consumer's elementary integral).  Whatever the sign,
    s C0 * 0 = 0: the average is p^2 Lambda s_slow + e0 for either s, and the one-sided
    conclusion is unchanged."""
    C0, g = unknown("C0"), unknown("g")
    with given(C0 > 0, g == 0, example=[C0 == 1, g == 0]):
        ok = True
        for s in (-1, 1):
            ok = ok and show(s * C0 * g == 0)
        return ok


@theorem
def the_degenerate_locus_gives_j_zero_for_either_orientation():
    """On the degenerate locus cA = 1 (A in pi Z), B = 0 at both phases, so J = s C0 * 0 = 0
    for either sign.  The increment there is p^2 Lambda s_slow + e, one-signed by s_slow:
    the sign of the orientation is not involved even where the both-signs argument retires."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA == 1, example=[C0 == 1, cA == 1]):
        ok = True
        for s in (-1, 1):
            ok = ok and show(s * C0 * (cA - 1) == 0)
            ok = ok and show(s * C0 * (1 - cA) == 0)
        return ok


@theorem
def the_telescoping_and_total_shift_use_only_the_size():
    """Each circuit contributes s times the same ripple increment; summing over consecutive
    sections telescopes to s (delta(end) - delta(start)), and |s x| = |x|.  So the total shift
    is bounded by 2 K p^7 in C, i.e. O(p^5) in v, for either sign.  The per-circuit p^2 J term
    cancels in the sum with either sign."""
    d0, d1, d2 = unknown("d0"), unknown("d1"), unknown("d2")
    with given(example=[d0 == 1, d1 == 2, d2 == 3]):
        ok = True
        for s in (-1, 1):
            ok = ok and show((s * d1 - s * d0) + (s * d2 - s * d1) == s * d2 - s * d0)
            ok = ok and show(abs(s * (d1 - d0)) == abs(d1 - d0))
        return ok


@theorem
def the_size_bound_on_the_total_shift_is_orientation_free():
    """The consumer's (8.2): |delta| <= K p^7 at the sections gives |v_old - v*| <= 2 K p^5,
    for either sign and every number of circuits.  Checked with the signed delta = s a and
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
        for s in (-1, 1):
            ok = ok and show((s * b - s * a) / p**2 <= 2 * K * p**5)
            ok = ok and show(-(s * b - s * a) / p**2 <= 2 * K * p**5)
        return ok
