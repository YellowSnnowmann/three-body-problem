"""Shared join H-J-SIGN-ORIENT, independent attempt a2: the ripple sign and its inessentiality.

The exact statement, as the task gives it and as
h4-k4-cnew-physical-per-circuit-impossible section 2 carries it:

    the torque route fixes the sign + of the cos 2 lam ripple by the orientation eps = -1;
    nothing depends on the sign because the bracket B carries both signs.

This file proves it by a route different from h6-shared-join-31 (which enumerated six consumer
uses E1-E6).  The new route is a single exact equivariance:

    B(lam_0 + pi/2) = -B(lam_0)          for every lam_0 and every advance A,
    hence   J_{-kappa}(lam_0) = J_{+kappa}(lam_0 + pi/2),     J_kappa := kappa C0 B,

with kappa in {+1, -1} the sign of the ripple coefficient.  Flipping the sign of the ripple is
exactly shifting the free inner phase lam_0 by a quarter turn at the same slow data.  Since
lam_0 is a free coordinate of the section (the consumer's J-NFLAM), every quantity that varies
over lam_0 is unchanged as a function; only phase-locked labels move.  This covers all the
consumer's conclusions at once, for every lam_0, not only the two displayed phases.

Notation.  kappa is the ripple-coefficient sign.  The consumer's slow variable is written
S = X Y1 (its own text calls it s); the two are kept apart here so that no statement about the
sign kappa can be mistaken for one about the slow variable S.  This was a real defect of the
prior attempt.

The program checks, exactly and for every case:

  * the sign relation: with P0, c, n > 0 and eps in {+1, -1}, the primitive coefficient
    -(3 P0 c / (4 eps n)) equals kappa K0 with kappa = -eps and K0 = 3 P0 c / (4 n) > 0; so
    eps = -1 is kappa = +1 and eps = +1 is kappa = -1.  The constant matches the consumer's
    (3 nu sqrt K/8) W^3 p^7;
  * the equivariance: the quarter-turn shift (cos 2 lam_0, sin 2 lam_0) -> (-cos 2 lam_0,
    -sin 2 lam_0) negates B, checked algebraically for all cA, sA, c0, s0 and at exact rational
    turns through `turn`; hence J_{-kappa}(lam_0) = J_{+kappa}(lam_0 + pi/2);
  * each consumer conclusion for either kappa, with the consumer's error term carried
    explicitly: the two phases carry opposite values; the region pair (error included, fixing
    the prior review's point (a)); the quarter-turn saddle pair (error included); the static
    oscillation; the zero lam_0-average; the degenerate locus; the telescoping and total-shift
    bound;
  * the one sign-dependent item the consumer displays, namely which phase carries the negative
    value, is shown to be sign-dependent and is not a conclusion.

It proves no dynamics.  The prograde identification that fixes eps = -1 is the source's read
convention, and the quarter-turn negation of cos and sin is the consumer's trig join J-TRIG
(proved in h6-shared-join-30 from power series, itself not strictly closed by the real-analysis
base).  Those are the two read inputs; this program checks the algebra around them and adds no
new read join.  No sorry, no open reduction, no float.
"""

from chemlean import *


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


# ---- 0. The source's coordinates: q x dq/dlam = -k for every longitude and inclination. ---------


@theorem
def the_orbit_cross_its_longitude_derivative_is_minus_k_in_general():
    """In the source's frame coordinates k = (ell, 0, c), g = (0, 1, 0), i = (-c, 0, ell), with
    ell^2 + c^2 = 1, take q = cos(lam) i + sin(lam) g = (-co c, si, co ell) and
    dq/dlam = -sin(lam) i + cos(lam) g = (si c, co, -si ell), with co^2 + si^2 = 1.  Then
    q x dq/dlam = (-ell, 0, -c) = -k.  This is every longitude (co, si on the unit circle) and
    every inclination c, not a sample.  The coordinates themselves are the source's frame
    representation, read from section 1; this theorem checks the algebra inside them, not that
    the frame is right handed."""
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


# ---- 1. The torque sign: eps = -1 is kappa = +1. ------------------------------------------------


@theorem
def the_ripple_sign_is_minus_the_orientation_sign():
    """The source's zero-mean primitive at the section is, with P0, c, n > 0 and dlam/dt = eps n,

        C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam.

    For either eps in {+1, -1} put kappa = -eps and K0 = 3 P0 c / (4 n) > 0.  Then kappa^2 = 1,
    the coefficient equals kappa K0, and eps = -1 is kappa = +1 while eps = +1 is kappa = -1.
    So the sign of the ripple is exactly the orientation sign, and eps = -1 fixes the sign +.
    Both eps are checked; nothing is assumed about kappa."""
    P0, c, n = unknown("P0"), unknown("c"), unknown("n")
    with given(P0 > 0, c > 0, n > 0):
        K0 = 3 * P0 * c / (4 * n)
        ok = True
        for eps in (-1, 1):
            kappa = -eps
            coefficient = -(3 * P0 * c / (4 * eps * n))
            ok = ok and show(kappa * kappa == 1)
            ok = ok and show(K0 > 0)
            ok = ok and show(coefficient == kappa * K0)
        # eps = -1 gives the strictly positive coefficient; eps = +1 its negative.
        ok = ok and show(-(3 * P0 * c / (4 * -1 * n)) > 0)
        ok = ok and show(-(3 * P0 * c / (4 * 1 * n)) < 0)
        return ok


@theorem
def the_section_ripple_constant_is_three_nu_sqrt_K_over_eight():
    """P0 = gamma p^6 W^3, c = sigma p, and 2 gamma sigma = nu sqrt(K).  Then, at eps = -1 and
    n = 1, (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt(K)/8) W^3 p^7, the consumer's
    leading coefficient in (2.1).  The identity is checked pi-free by multiplying by 8."""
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


# ---- 2. The equivariance: a quarter-turn phase shift negates B. ---------------------------------
#
# B(lam_0) = cos 2(lam_0 + A) - cos 2 lam_0 = (cA - 1) cos 2 lam_0 - sA sin 2 lam_0,
# with cA = cos 2A, sA = sin 2A.  The shift lam_0 -> lam_0 + pi/2 sends
# (cos 2 lam_0, sin 2 lam_0) -> (-cos 2 lam_0, -sin 2 lam_0).  Hence B -> -B.


@theorem
def the_quarter_turn_shift_negates_the_bracket_algebraically():
    """For every cA, sA, c0, s0, define B = (cA - 1) c0 - sA s0.  The quarter-turn shift sends
    c0 -> -c0 and s0 -> -s0.  Then the shifted bracket is B' = (cA - 1)(-c0) - sA(-s0) = -B.
    This is the exact algebraic content of B(lam_0 + pi/2) = -B(lam_0), and it holds for every
    advance and every phase, not only at two sample phases."""
    cA, sA, c0, s0 = unknown("cA"), unknown("sA"), unknown("c0"), unknown("s0")
    with given(cA * cA + sA * sA == 1, c0 * c0 + s0 * s0 == 1):
        B = (cA - 1) * c0 - sA * s0
        shifted = (cA - 1) * (-c0) - sA * (-s0)
        return show(shifted == -B)


@theorem
def the_half_turn_negates_both_cosines_and_sines_at_exact_turns():
    """cos(2 pi s + pi) = -cos(2 pi s) and sin(2 pi s + pi) = -sin(2 pi s) at several exact
    rational turns s: turn(s + 1/2).re = -turn(s).re and turn(s + 1/2).im = -turn(s).im.
    A spot check of the half-turn identity; the every-angle proof is the addition formula of
    the consumer's J-TRIG (h6-shared-join-30)."""
    ok = True
    for s in (1 / 7, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 10):
        ok = ok and (turn(s + 1 / 2).re == -turn(s).re)
        ok = ok and (turn(s + 1 / 2).im == -turn(s).im)
    return ok


@theorem
def the_quarter_turn_shift_negates_the_bracket_at_exact_turns():
    """B(lam_0) = cos 2(lam_0 + A) - cos 2 lam_0, computed through `turn` at exact rational
    angles lam_0 = 2 pi l, A = 2 pi a.  Check B(l + 1/4) = -B(l) at several (l, a).  This is
    the exact shadow of the algebraic theorem above and of the consumer's J-TRIG."""
    ok = True
    for ell, a in ((0, 0), (1 / 7, 1 / 5), (1 / 3, 1 / 4), (2 / 5, 1 / 6), (3 / 10, 1 / 7)):
        B = turn(2 * (ell + a)).re - turn(2 * ell).re
        B_shift = turn(2 * ((ell + 1 / 4) + a)).re - turn(2 * (ell + 1 / 4)).re
        ok = ok and (B_shift == -B)
    return ok


@theorem
def the_sign_flip_is_the_quarter_turn_shift():
    """J_kappa(lam_0) := kappa C0 B(lam_0), with kappa in {+1, -1} and B' = -B under the
    quarter-turn shift.  Then J_{-kappa}(lam_0) = -kappa C0 B = kappa C0 B' = J_{+kappa}(lam_0 +
    pi/2), for every lam_0.  So changing the ripple sign is not a physical change: it is the
    relabeling lam_0 -> lam_0 + pi/2 at the same slow data."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1, B == 1]):
        Bs = -B  # the bracket at the shifted phase
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(-kappa * C0 * B == kappa * C0 * Bs)
        return ok


# ---- 3. Every consumer conclusion for either kappa, error carried explicitly. -------------------


@theorem
def the_two_phases_carry_opposite_values_for_either_sign():
    """With J = kappa C0 B, B(0) = cA - 1 and B(pi/2) = 1 - cA (the consumer's J-TRIG), the two
    phase values are kappa C0 (cA - 1) and kappa C0 (1 - cA) = -kappa C0 (cA - 1).  Their
    product is -C0^2 (cA - 1)^2 < 0 when cA < 1, for either kappa.  So B cares not about the
    sign: the value pair is negated and relabeled, and both signs still occur."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1):
        ok = True
        for kappa in (-1, 1):
            at_zero = kappa * C0 * (cA - 1)
            at_half = kappa * C0 * (1 - cA)
            ok = ok and show(at_half == -at_zero)
            ok = ok and show(at_zero * at_half < 0)
        return ok


@theorem
def the_region_pair_carries_the_error_for_either_sign():
    """The prior review's point (a): carry the consumer's residual explicitly.  At fixed slow
    data D0 v_old = p^2 (Lambda S + J) + eps with |eps| <= M p^3 and J = kappa C0 B.  Put
    J0 = C0 (1 - cA) > 0.  At lam_0 = 0, J = -kappa J0; at lam_0 = pi/2, J = +kappa J0.  On
    R_region, J0 > M p + Lambda |S| (written as the two inequalities J0 > Mp + Lambda S and
    J0 > Mp - Lambda S), and |eps_0|, |eps_1| <= M p^3.  Then for kappa = +1 the phase 0
    increment is negative and the phase pi/2 increment positive; for kappa = -1 the two are
    interchanged.  The error is added, not omitted: the bounds are
    p^2 (Lambda S -+ J0) +- M p^3 = p^2 (Lambda S -+ J0 +- M p)."""
    C0, cA, M, p, Lam, S = (
        unknown("C0"),
        unknown("cA"),
        unknown("M"),
        unknown("p"),
        unknown("Lam"),
        unknown("S"),
    )
    e0, e1 = unknown("e0"), unknown("e1")
    with given(
        C0 > 0,
        M > 0,
        p > 0,
        Lam > 0,
        cA < 1,
        C0 * (1 - cA) > M * p + Lam * S,
        C0 * (1 - cA) > M * p - Lam * S,
        -(M * p**3) <= e0,
        e0 <= M * p**3,
        -(M * p**3) <= e1,
        e1 <= M * p**3,
    ):
        J0 = C0 * (1 - cA)
        ok = True
        for kappa in (-1, 1):
            at_zero = p**2 * (Lam * S - kappa * J0) + e0
            at_half = p**2 * (Lam * S + kappa * J0) + e1
            if kappa == 1:
                ok = ok and show(at_zero < 0) and show(at_half > 0)
            else:
                ok = ok and show(at_zero > 0) and show(at_half < 0)
        return ok


@theorem
def the_quarter_turn_saddle_pair_carries_the_error_for_either_sign():
    """At the saddle (S = 0) with a quarter turn (cA = -1), J = -2 kappa C0 at lam_0 = 0 and
    +2 kappa C0 at lam_0 = pi/2.  With the combined error d + e, |d + e| <= M p^3, and
    M p < 2 C0, one phase is negative and the other positive for either kappa; only the labels
    swap.  The error is carried explicitly, as in the consumer's own theorem."""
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
    ):
        ok = True
        for kappa in (-1, 1):
            at_zero = d0 + (-2 * kappa * C0) * p**2 + e0
            at_half = d1 + (2 * kappa * C0) * p**2 + e1
            if kappa == 1:
                ok = ok and show(at_zero < 0) and show(at_half > 0)
            else:
                ok = ok and show(at_zero > 0) and show(at_half < 0)
        return ok


@theorem
def the_static_oscillation_is_the_same_for_either_sign():
    """At a section v_old - v* = kappa A p^5 cos 2 lam_0 + O(p^6), A > 0.  At lam_0 = 0 the
    deterministic value is kappa A p^5; at lam_0 = pi/2 it is -kappa A p^5.  With error at most
    M p^6 and M p < A, one phase is at least A p^5 - M p^6 > 0 and the other at most
    -A p^5 + M p^6 < 0, for either kappa.  The oscillation is 2 A p^5 - 2 M p^6 > 0, independent
    of kappa.  This is the consumer's part (iv), including its size."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    with given(A > 0, p > 0, M > 0, M * p < A):
        u = A * p**5
        ok = show(u - M * p**6 > 0) and show(-u + M * p**6 < 0)
        ok = ok and show((u - M * p**6) - (-u + M * p**6) == 2 * u - 2 * M * p**6)
        ok = ok and show(2 * u - 2 * M * p**6 > 0)
        for kappa in (-1, 1):
            # the two deterministic values kappa u and -kappa u are the same pair {u, -u}.
            ok = ok and show(abs(kappa * u) == u)
            ok = ok and show((kappa * u) * (-kappa * u) == -(u * u))
        return ok


@theorem
def the_average_increment_is_sign_free():
    """The consumer's average increment is p^2 Lambda S + kappa C0 avg B + e0, and avg B = 0
    (the consumer's H-J-AVG join).  Whatever kappa, kappa C0 * 0 = 0, so the average is
    p^2 Lambda S + e0 for either sign."""
    C0, avgB = unknown("C0"), unknown("avgB")
    with given(C0 > 0, avgB == 0):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * avgB == 0)
        return ok


@theorem
def the_degenerate_locus_is_sign_free():
    """On cA = 1 both B(0) = cA - 1 and B(pi/2) = 1 - cA vanish, so J = kappa C0 * 0 = 0 for
    either kappa.  The increment there is p^2 Lambda S + eps, one-signed by the slow variable S;
    the sign of the ripple is not involved even where the both-signs argument retires."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA == 1):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * (cA - 1) == 0)
            ok = ok and show(kappa * C0 * (1 - cA) == 0)
        return ok


@theorem
def the_telescoping_and_total_shift_are_sign_free():
    """The ripple at each section is kappa times the kappa-independent ripple; consecutive
    increments telescope to kappa (delta_end - delta_start), and |kappa x| = |x|, kappa^2 = 1.
    So the total shift is bounded by 2 K p^7 in C (O(p^5) in v) for either sign, and the
    per-circuit p^2 J term cancels in the sum for either sign.  Checked symbolically and with
    the signed end values kappa a, kappa b."""
    d0, d1, d2 = unknown("d0"), unknown("d1"), unknown("d2")
    K, p, a, b = unknown("K"), unknown("p"), unknown("a"), unknown("b")
    with given(
        K > 0,
        p > 0,
        -K * p**7 <= a,
        a <= K * p**7,
        -K * p**7 <= b,
        b <= K * p**7,
    ):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(
                (kappa * d1 - kappa * d0) + (kappa * d2 - kappa * d1) == kappa * d2 - kappa * d0
            )
            ok = ok and show(abs(kappa * (d1 - d0)) == abs(d1 - d0))
            ok = ok and show((kappa * b - kappa * a) / p**2 <= 2 * K * p**5)
            ok = ok and show(-(kappa * b - kappa * a) / p**2 <= 2 * K * p**5)
        return ok


# ---- 4. The adversarial finding: fixed-phase labels are sign-dependent. -------------------------


@theorem
def the_fixed_phase_labels_are_the_only_sign_dependent_items():
    """At the fixed phase lam_0 = 0 the two signs give opposite values:
    J_{+1}(0) = C0 (cA - 1) < 0 and J_{-1}(0) = -C0 (cA - 1) > 0 when cA < 1, and their product
    is -C0^2 (cA - 1)^2 < 0.  So a statement pinned to the phase lam_0 = 0, such as "the value
    there is negative", genuinely depends on kappa.  The same holds for the displayed phase
    assignments of the consumer's (3.1)-(3.2) and sections 5 and 6.  These are exactly the
    items the consumer does not use as conclusions; the equivariance theorem shows every
    conclusion that varies over lam_0 is sign-free."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1):
        plus = C0 * (cA - 1)
        minus = -C0 * (cA - 1)
        return show(plus < 0) and show(minus > 0) and show(plus * minus < 0)


# Prints:
#
#     Shared join H-J-SIGN-ORIENT (a2): eps = -1 fixes the ripple coefficient to +K0, and the
#     sign flip kappa -> -kappa is exactly the free-phase shift lam_0 -> lam_0 + pi/2, because
#     B(lam_0 + pi/2) = -B(lam_0).  Every consumer conclusion that varies over lam_0 is therefore
#     the same for either sign; only the displayed fixed-phase labels swap.
#
@main
def report():
    print("Shared join H-J-SIGN-ORIENT (a2): eps = -1 fixes the ripple coefficient to +K0, and the")
    print(
        "sign flip kappa -> -kappa is exactly the free-phase shift lam_0 -> lam_0 + pi/2, because"
    )
    print("B(lam_0 + pi/2) = -B(lam_0).  Every consumer conclusion that varies over lam_0 is")
    print("therefore the same for either sign; only the displayed fixed-phase labels swap.")
