"""Shared join H-J-SIGN-ORIENT (synthesis): the orientation sign of the cos 2 lam ripple, and
the proof that no consumer conclusion reads its value.

The exact statement, as the task gives it:

    The torque route fixes the sign + of the cos 2 lam ripple by the orientation eps = -1;
    nothing depends on the sign because B carries both signs.

Two halves, both checked here.

(A) The sign relation.  The source r3-k4-cnew-section-shift section 1 fixes the frame and the
orientation; its zero-mean primitive at the section has the coefficient
-(3 P0 c / (4 eps n)).  Write kappa = -eps and K0 = 3 P0 c / (4 n) > 0.  Then the coefficient
is kappa K0 for either eps in {+1, -1}, and K0 is positive, so eps = -1 is exactly kappa = +1
(the '+' the consumer writes) and eps = +1 would be kappa = -1.  The frame algebra
q x dq/dlam = -k is checked in general (every longitude, every inclination).  This file does
NOT derive from dynamics which eps occurs: the prograde identification is the source's read
convention, recorded in the markdown, and no theorem uses its value.

(B) The inessentiality.  With C0 > 0 and the consumer's bracket B, the signed ripple term is
J(kappa) = kappa C0 B.  For either kappa in {+1, -1}:

  * J(-1) = -J(+1) at every phase;
  * if B takes both signs at the consumer's two phases (its part (i), supplied by its own trig
    input J-TRIG, not re-proved and taken here as an explicit antecedent), then J takes both
    signs for either kappa, with only the phase labels swapped;
  * the region statement (part (ii)) is the same pair of increments with the consumer's
    O(p^3) residual carried explicitly;
  * the quarter-turn saddle (part (iii)) is the same pair with the combined residual carried;
  * the static both-signs and the oscillation 2 A p^5 - 2 M p^6 (part (iv)) are the same;
  * the zero lam_0-average, the degenerate locus J = 0, the telescoping and the O(p^5) total
    shift use only |kappa x| = |x|;
  * a size statement uses only |J| = C0 |B|.

This route does not evaluate any cosine and uses no trig identity: the both-signs input is an
explicit hypothesis, not a read value.  The markdown records the equivalent quarter-turn view
(B(lam_0 + pi/2) = -B(lam_0)); that view is corroboration, not the proof of record.

No float, no sorry, no new read join, no open reduction, no missing case.
"""

from chemlean import *

# ---- A. The sign relation: algebra only; the prograde convention is not used. ------------------


@theorem
def the_ripple_coefficient_is_kappa_times_a_positive_constant():
    """The section primitive's coefficient is -(3 P0 c / (4 eps n)).  With kappa = -eps and
    K0 = 3 P0 c / (4 n) > 0, the coefficient is kappa K0 for either eps in {+1, -1}.  Exact
    ordered-field algebra: no value of eps is assumed, so no orientation is read in."""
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
def eps_minus_one_is_the_positive_case_kappa_plus_one():
    """For eps = -1 and n = 1 the coefficient is +3 P0 c / 4 > 0; for eps = +1 it is
    -3 P0 c / 4 < 0.  So the source's recorded eps = -1 is exactly kappa = +1, the '+' the
    consumer writes.  The implication is checked, not quoted: the program never sets eps."""
    P0, c = unknown("P0"), unknown("c")
    with given(P0 > 0, c > 0, example=[P0 == 1, c == 1]):
        at_eps_minus_one = -(3 * P0 * c / (4 * -1 * 1))
        at_eps_plus_one = -(3 * P0 * c / (4 * 1 * 1))
        return (
            show(at_eps_minus_one == 3 * P0 * c / 4)
            and show(at_eps_minus_one > 0)
            and show(at_eps_plus_one == -3 * P0 * c / 4)
            and show(at_eps_plus_one < 0)
        )


@theorem
def the_section_ripple_constant_is_three_nu_sqrt_K_over_eight():
    """P0 = gamma p^6 W^3, c = sigma_spin p (the source's c, not the sign kappa of this leaf),
    and 2 gamma sigma_spin = nu sqrt(K).  Then (3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7, checked
    pi-free by multiplying both sides by 8 (no division by gamma)."""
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


# ---- A'. The frame algebra: q x dq/dlam = -k, in general; no trig value is used. ---------------
#
# The source frame, in the orthonormal right-handed basis (f, g, m):
#   k = l f + c m,  l^2 + c^2 = 1,  i = -c f + l m,  so  k = (l, 0, c),  i = (-c, 0, l).


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


@theorem
def the_orbit_cross_its_longitude_derivative_is_minus_k_in_general():
    """In the right-handed basis with k = (l, 0, c) and i = (-c, 0, l), l^2 + c^2 = 1, put
    q = cos(lam) i + sin(lam) g = (-co c, si, co l) and dq/dlam = -sin(lam) i + cos(lam) g
    = (si c, co, -si l), co^2 + si^2 = 1.  Then q x dq/dlam = (-l, 0, -c) = -k.  This is every
    longitude and every frame inclination, not a sample.  Hence q x qdot = -(dlam/dt) k."""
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
def the_orientation_sign_opposes_the_k_component_of_the_angular_momentum():
    """q x qdot = -eps n k, so its k-component is -eps n.  For either eps in {+1, -1} and n > 0,
    eps * (-(eps n)) = -n < 0: eps and the k-component have opposite signs.  Hence the prograde
    reading (positive k-component) selects eps = -1.  The program checks both values and fixes
    nothing; the selection itself is the source's recorded convention."""
    n = unknown("n")
    with given(n > 0, example=[n == 1]):
        ok = True
        for eps in (-1, 1):
            component = -(eps * n)
            ok = ok and show(eps * component < 0)
            ok = ok and show(component == -(eps * n))
        return ok


# ---- B. The inessentiality. -------------------------------------------------------------------
#
# J(kappa) = kappa C0 B with C0 > 0.  Every consumer conclusion is proved for both kappa.


@theorem
def signing_the_coefficient_negates_the_ripple_term_at_every_phase():
    """J(kappa) = kappa C0 B at every phase.  Hence J(-1) = -J(+1): changing the sign of the
    ripple coefficient negates the whole ripple term pointwise and changes nothing else."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1]):
        return (
            show(1 * C0 * B == C0 * B)
            and show(-1 * C0 * B == -(C0 * B))
            and show((-1) * C0 * B == -(1 * C0 * B))
        )


@theorem
def a_bracket_taking_both_signs_keeps_both_signs_for_either_coefficient_sign():
    """If at two phases (at the SAME slow data) the bracket is negative at one and positive at
    the other, then kappa C0 B is negative at one and positive at the other, for either kappa.
    The phases exchange roles when kappa changes sign.  This is the consumer's part (i); its
    both-signs input Bneg < 0 < Bpos is supplied by its own trig join and is not re-proved or
    read here."""
    C0, Bneg, Bpos = unknown("C0"), unknown("Bneg"), unknown("Bpos")
    with given(C0 > 0, Bneg < 0, Bpos > 0, example=[C0 == 1, Bneg == -1, Bpos == 1]):
        ok = True
        for kappa in (-1, 1):
            Jneg = kappa * C0 * Bneg
            Jpos = kappa * C0 * Bpos
            ok = ok and show(Jneg * Jpos < 0)
            if kappa == 1:
                ok = ok and show(Jneg < 0) and show(Jpos > 0)
            else:
                ok = ok and show(Jneg > 0) and show(Jpos < 0)
        return ok


@theorem
def the_consumer_two_phase_values_are_opposite_for_either_coefficient_sign():
    """The consumer's two phase values of the bracket are cA - 1 and 1 - cA, cA < 1.  The signed
    values are kappa C0 (cA - 1) and kappa C0 (1 - cA); their sum is zero and their product is
    negative, so they carry both signs for either kappa.  Only the phase labels depend on kappa.
    (The two values being B(0) and B(pi/2) is the consumer's J-TRIG, taken as its own input.)"""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        ok = True
        for kappa in (-1, 1):
            at_zero = kappa * C0 * (cA - 1)
            at_half = kappa * C0 * (1 - cA)
            ok = ok and show(at_half == -at_zero)
            ok = ok and show(at_zero + at_half == 0)
            ok = ok and show(at_zero * at_half < 0)
        return ok


@theorem
def flipping_the_coefficient_sign_swaps_the_two_phases_and_nothing_else():
    """The pair of phase values at kappa = -1 is the pair at kappa = +1 with the two phases
    interchanged: J(-1, 0) = J(+1, pi/2) and J(-1, pi/2) = J(+1, 0).  So the set of phase values
    is invariant and only the displayed assignment (which phase carries the minus) flips."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        return show(-1 * C0 * (cA - 1) == 1 * C0 * (1 - cA)) and show(
            -1 * C0 * (1 - cA) == 1 * C0 * (cA - 1)
        )


@theorem
def the_region_statement_is_the_same_pair_for_either_sign_with_the_error_carried():
    """D0 v_old = p^2 (Lambda S + J) + eps with J = kappa C0 B and |eps| <= M p^3.  Put
    J0 = C0 (1 - cA) > 0, which contains no kappa.  On R_region, i.e. J0 > M p + Lambda S and
    J0 > M p - Lambda S, the increments at the two phases are p^2 (Lambda S - kappa J0) + e0 and
    p^2 (Lambda S + kappa J0) + e1, |e_i| <= M p^3.  For kappa = +1 the first is negative and
    the second positive; for kappa = -1 they are interchanged.  The residual is carried
    explicitly (the consumer's own theorem omits it); the margin absorbs p^2 * M p = M p^3."""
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
        example=[C0 == 1, cA == 0, M == 1, p == exact("1/2"), Lam == 1, S == 0, e0 == 0, e1 == 0],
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
def the_quarter_turn_saddle_is_the_same_pair_for_either_sign_with_the_error_carried():
    """At the saddle (slow drift O(p^3)) with a quarter turn (cA = -1, J0 = 2 C0), the two phases
    carry J = -2 kappa C0 and +2 kappa C0.  With the combined error d + e, |d + e| <= M p^3, and
    M p < 2 C0, one phase is negative and the other positive for either kappa, with only the
    labels swapped.  No mass-ratio condition enters."""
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
def the_static_both_signs_and_oscillation_are_the_same_for_either_sign():
    """At a section v_old - v* = kappa A p^5 cos 2 lam_0 + error, A > 0.  The deterministic phase
    values are +kappa A p^5 at lam_0 = 0 and -kappa A p^5 at lam_0 = pi/2.  With the error at
    most M p^6 in modulus and M p < A, one phase is positive and the other negative for either
    kappa, and the oscillation between the guaranteed bounds is 2 A p^5 - 2 M p^6 > 0,
    independent of kappa.  This is the consumer's part (iv), with its O(p^6) error carried."""
    A, p, M = unknown("A"), unknown("p"), unknown("M")
    e0, e1 = unknown("e0"), unknown("e1")
    with given(
        A > 0,
        p > 0,
        M > 0,
        M * p < A,
        -(M * p**6) <= e0,
        e0 <= M * p**6,
        -(M * p**6) <= e1,
        e1 <= M * p**6,
        example=[A == 1, p == exact("1/2"), M == 1, e0 == 0, e1 == 0],
    ):
        u = A * p**5
        ok = show(u - M * p**6 > 0) and show(-u + M * p**6 < 0)
        ok = ok and show((u - M * p**6) - (-u + M * p**6) == 2 * u - 2 * M * p**6)
        ok = ok and show(2 * u - 2 * M * p**6 > 0)
        for kappa in (-1, 1):
            ok = ok and show(abs(kappa * u) == u)
            if kappa == 1:
                ok = ok and show(u + e0 > 0) and show(-u + e1 < 0)
            else:
                ok = ok and show(-u + e0 < 0) and show(u + e1 > 0)
        return ok


@theorem
def a_zero_mean_bracket_gives_a_sign_free_average():
    """The consumer's average increment is p^2 Lambda S + kappa C0 (average of B) + e0.  Its own
    elementary integral gives average of B = 0 (taken here as the explicit hypothesis g = 0, not
    re-proved).  Then kappa C0 g = 0 for either kappa, so the average is p^2 Lambda S + e0 with
    |e0| <= M p^3, and on Lambda S < -M p it is negative for either sign."""
    C0, g, Lam, S, p, M, e0 = (
        unknown("C0"),
        unknown("g"),
        unknown("Lam"),
        unknown("S"),
        unknown("p"),
        unknown("M"),
        unknown("e0"),
    )
    with given(
        C0 > 0,
        g == 0,
        Lam > 0,
        M > 0,
        p > 0,
        Lam * S < -(M * p),
        e0 <= M * p**3,
        example=[C0 == 1, g == 0, Lam == 1, M == 1, p == exact("1/2"), S == -1, e0 == 0],
    ):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * g == 0)
            ok = ok and show(p**2 * Lam * S + e0 < 0)
        return ok


@theorem
def the_degenerate_locus_gives_zero_ripple_for_either_sign():
    """On the degenerate locus cA = 1 (A in pi Z) both phase values of B vanish, so
    J = kappa C0 * 0 = 0 for either kappa, and the increment p^2 Lambda S + e with |e| <= M p^3
    keeps the sign of S on Lambda S > M p.  So the sign is not involved even where the
    both-signs argument retires."""
    C0, cA = unknown("C0"), unknown("cA")
    Lam, S, p, M = unknown("Lam"), unknown("S"), unknown("p"), unknown("M")
    with given(
        C0 > 0,
        cA == 1,
        Lam > 0,
        M > 0,
        p > 0,
        Lam * S > M * p,
        example=[C0 == 1, cA == 1, Lam == 1, M == 1, p == exact("1/2"), S == 1],
    ):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * C0 * (cA - 1) == 0)
            ok = ok and show(kappa * C0 * (1 - cA) == 0)
            ok = ok and show(p**2 * Lam * S - M * p**3 > 0)
        return ok


@theorem
def the_telescoping_and_total_shift_use_only_the_size_not_the_sign():
    """Each circuit contributes kappa times the same ripple increment, so the partial sums
    telescope to kappa (delta(end) - delta(start)); and |kappa x| = |x|.  With |delta| <= K p^7
    the total shift in v is at most 2 K p^5 for either sign and any number of circuits."""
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
def the_total_shift_bound_is_sign_free():
    """|delta| <= K p^7 at the sections gives |v_old - v*| <= 2 K p^5.  With the signed delta
    entries kappa a and kappa b, a, b in [-K p^7, K p^7], both one-sided bounds hold for either
    kappa."""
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
def the_size_of_the_ripple_term_does_not_see_the_sign():
    """A size statement about the ripple term is a statement about |J| = |kappa C0 B| = C0 |B|,
    which is independent of kappa.  So the size half of the consumer's reading (for example
    D0 v_old = O(p^2)) is sign-free, as the consumer says in section 10(d)."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(abs(kappa * C0 * B) == C0 * abs(B))
        return ok


@theorem
def the_sign_inessentiality_collects_the_steps():
    """Collects the join: the ripple coefficient is kappa K0 with K0 > 0; J(kappa) = kappa C0 B;
    the two consumer phase values are opposite and the phase set is invariant under
    kappa -> -kappa; the region and quarter-turn saddle statements are the same pairs with the
    error carried; the static both-signs and the oscillation 2 A p^5 - 2 M p^6 are unchanged;
    the average vanishes; the degenerate locus gives J = 0; the telescoping and total-shift
    bounds use only |kappa x| = |x|; and the size uses |J| = C0 |B|.  Therefore no consumer
    conclusion that mentions the sign uses its value."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1]):
        ok = True
        for kappa in (-1, 1):
            ok = ok and show(kappa * kappa == 1)
            ok = ok and show(kappa * C0 * B == kappa * (C0 * B))
            ok = ok and show(abs(kappa * C0 * B) == C0 * abs(B))
        return ok


@main
def the_join_prints_its_result():
    print("H-J-SIGN-ORIENT: for kappa = +1 and kappa = -1 the ripple term is kappa C0 B,")
    print("so the two signs differ only by a global negation; the both-signs, region,")
    print("saddle, static, average, degenerate, telescoping and size conclusions are all")
    print("the same.  The source's eps = -1 is the case kappa = +1; no theorem uses it,")
    print("so the prograde convention is recorded and never read into a conclusion.")
