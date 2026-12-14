"""Shared join H-J-SIGN-ORIENT (independent attempt 1): the sign of the cos 2 lam ripple is
inert, for every consumer conclusion, with both signs quantified and every case checked.

The source r3-k4-cnew-section-shift section 1 fixes the orientation eps = -1 of the inner
longitude.  Its zero-mean primitive at the section has the coefficient
-(3 P0 c / (4 eps n)); writing sigma = -eps and K0 = 3 P0 c / (4 n) > 0, that coefficient is
sigma K0.  So the source's eps = -1 is the case sigma = +1, and sigma = -1 is what eps = +1
would give.  The consumer h4-k4-cnew-physical-per-circuit-impossible records the '+'.

This program proves the inessentiality, and nothing else.  It never fixes eps and never
evaluates a cosine: for every sigma in {+1, -1} it derives every consumer conclusion that
mentions the ripple sign from exactly the same data, so the value of the sign is not a premise
of any of them.  Concretely, with C0 > 0 and the bracket B = cos 2(lam_1) - cos 2(lam_0):

  * the signed ripple term is J(sigma) = sigma C0 B, and J(-1) = -J(+1) at every phase;
  * if the bracket takes both signs at the consumer's two phases (its part (i), supplied by
    its own trig input J-TRIG, not re-proved here), then sigma C0 B takes both signs for
    either sigma, with only the phase labels swapped (its part (i));
  * the region statement (part (ii)) is the same pair with the signs swapped, and now carries
    the consumer's O(p^3) error explicitly;
  * the quarter-turn saddle statement (part (iii)) is the same pair with the error carried;
  * the static both-signs and the oscillation size 2 A p^5 - 2 M p^6 (part (iv)) are unchanged;
  * the zero lam_0-average, the degenerate locus J = 0, and the telescoping / O(p^5) total
    shift all use only |sigma x| = |x|.

No trig value is used: the both-signs input enters as the explicit hypothesis B(phase 0) < 0 <
B(phase pi/2), which is the consumer's own part (i).  The source's eps = -1 is recorded in
section A as algebra (it is the case sigma = +1) and its value is used by nothing below.

No float, no sorry, no read join, no open reduction.
"""

from chemlean import *

# ---- A. The source's sign is the orientation sign; recorded, and used by nothing. -------------


@theorem
def the_ripple_coefficient_is_sigma_times_a_positive_constant():
    """The section primitive's coefficient is -(3 P0 c / (4 eps n)).  With sigma = -eps and
    K0 = 3 P0 c / (4 n) > 0, the coefficient is sigma K0 for either eps in {+1, -1}.  This is
    exact ordered-field algebra: no value of eps is assumed, so no orientation is read in."""
    P0, c, n = unknown("P0"), unknown("c"), unknown("n")
    with given(P0 > 0, c > 0, n > 0, example=[P0 == 1, c == 1, n == 1]):
        K0 = 3 * P0 * c / (4 * n)
        ok = True
        for eps in (-1, 1):
            sigma = -eps
            coefficient = -(3 * P0 * c / (4 * eps * n))
            ok = ok and show(sigma * sigma == 1)
            ok = ok and show(coefficient == sigma * K0)
            ok = ok and show(K0 > 0)
        return ok


@theorem
def the_source_orientation_eps_minus_one_is_the_positive_case_sigma_plus_one():
    """For eps = -1 and n = 1 the coefficient is +3 P0 c / 4, strictly positive because P0 > 0
    and c > 0; for eps = +1 it would be negative.  So the source's recorded eps = -1 is exactly
    sigma = +1.  The implication is checked, not quoted: the program never sets eps."""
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
    """P0 = gamma p^6 W^3, c = sigma_spin p (the source's c, not the sign sigma of this leaf),
    and 2 gamma sigma_spin = nu sqrt(K).  Then (3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7.  Checked
    pi-free by multiplying both sides by 8, so no division by gamma."""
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


# ---- B. The inessentiality. -------------------------------------------------------------------
#
# Throughout, C0 = (nu K/(4 pi gamma)) W^3 > 0 is the consumer's positive coefficient and the
# signed ripple term is J = sigma C0 B with B the bracket.  A consumer conclusion that names the
# sign is one of: "the bracket takes both signs", "the increment takes both signs", "the
# oscillation has size 2 A p^5", "the average is ...", "the degenerate locus has J = 0", or a
# size bound.  Each is proved below for sigma = +1 and sigma = -1 from the same data.


@theorem
def signing_the_coefficient_negates_the_ripple_term_at_every_phase():
    """J(sigma) = sigma C0 B at every phase B.  Hence J(-1) = -J(+1): changing the sign of the
    ripple coefficient negates the whole ripple term pointwise and changes nothing else.  This
    is the exact sense in which the sign is a global relabelling, not new dynamics."""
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
    the other, then sigma C0 B is negative at one and positive at the other, for either sigma.
    The phases exchange roles when sigma changes sign.  This is the consumer's part (i); its
    both-signs input B(0) < 0 < B(pi/2) is supplied by its own trig join and is not re-proved
    or read here."""
    C0, Bneg, Bpos = unknown("C0"), unknown("Bneg"), unknown("Bpos")
    with given(C0 > 0, Bneg < 0, Bpos > 0, example=[C0 == 1, Bneg == -1, Bpos == 1]):
        ok = True
        for sigma in (-1, 1):
            Jneg = sigma * C0 * Bneg
            Jpos = sigma * C0 * Bpos
            ok = ok and show(Jneg * Jpos < 0)
            if sigma == 1:
                ok = ok and show(Jneg < 0) and show(Jpos > 0)
            else:
                ok = ok and show(Jneg > 0) and show(Jpos < 0)
        return ok


@theorem
def the_consumer_two_phase_values_are_opposite_for_either_coefficient_sign():
    """The consumer's two phase values of the bracket are cA - 1 and 1 - cA, cA = cos 2A < 1.
    The signed values at the two phases are sigma C0 (cA - 1) and sigma C0 (1 - cA); their sum
    is zero, so they carry both signs for either sigma.  Only the phase labels depend on sigma."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        ok = True
        for sigma in (-1, 1):
            at_zero = sigma * C0 * (cA - 1)
            at_half = sigma * C0 * (1 - cA)
            ok = ok and show(at_half == -at_zero)
            ok = ok and show(at_zero + at_half == 0)
            ok = ok and show(at_zero * at_half < 0)
        return ok


@theorem
def flipping_the_coefficient_sign_swaps_the_two_phases_and_nothing_else():
    """The pair of phase values at sigma = -1 is the pair at sigma = +1 with the two phases
    interchanged: J(-1, 0) = J(+1, pi/2) and J(-1, pi/2) = J(+1, 0).  So the set of phase values
    is invariant and only the displayed assignment (which phase carries the minus) flips."""
    C0, cA = unknown("C0"), unknown("cA")
    with given(C0 > 0, cA < 1, example=[C0 == 1, cA == 0]):
        return show(-1 * C0 * (cA - 1) == 1 * C0 * (1 - cA)) and show(
            -1 * C0 * (1 - cA) == 1 * C0 * (cA - 1)
        )


@theorem
def the_region_statement_is_the_same_pair_for_either_sign_with_the_error_carried():
    """D0 v_old = p^2 (Lambda s_slow + J) + eps with J = sigma C0 B and |eps| <= M p^3.
    Put J0 = C0 (1 - cA) > 0, which contains no sign.  On R_region, i.e. J0 > M p + Lambda s_slow
    and J0 > M p - Lambda s_slow, the increments at the consumer's two phases are
    p^2 (Lambda s_slow - sigma J0) + e0 and p^2 (Lambda s_slow + sigma J0) + e1, |e_i| <= M p^3.
    For sigma = +1 the first is negative and the second positive; for sigma = -1 they are
    interchanged.  The error is carried explicitly (the consumer's own theorem omits it)."""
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
        for sigma in (-1, 1):
            at_zero = p**2 * (Lam * ss - sigma * J0) + e0
            at_half = p**2 * (Lam * ss + sigma * J0) + e1
            if sigma == 1:
                ok = ok and show(at_zero < 0) and show(at_half > 0)
            else:
                ok = ok and show(at_zero > 0) and show(at_half < 0)
        return ok


@theorem
def the_quarter_turn_saddle_is_the_same_pair_for_either_sign_with_the_error_carried():
    """At the saddle (slow drift O(p^3)) with a quarter turn (cA = -1, J0 = 2 C0), the two phases
    carry J = -2 sigma C0 and +2 sigma C0.  With the combined error d + e, |d + e| <= M p^3, and
    M p < 2 C0, one phase is negative and the other positive for either sigma, with only the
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
        for sigma in (-1, 1):
            if sigma == 1:
                ok = ok and show(d0 - 2 * C0 * p**2 + e0 < 0)
                ok = ok and show(d1 + 2 * C0 * p**2 + e1 > 0)
            else:
                ok = ok and show(d0 + 2 * C0 * p**2 + e0 > 0)
                ok = ok and show(d1 - 2 * C0 * p**2 + e1 < 0)
        return ok


@theorem
def the_static_both_signs_and_oscillation_are_the_same_for_either_sign():
    """At a section v_old - v* = sigma A p^5 cos 2 lam_0 + error, A > 0.  The deterministic phase
    values are +sigma A p^5 at lam_0 = 0 and -sigma A p^5 at lam_0 = pi/2.  With the error at
    most M p^6 in modulus and M p < A, one phase is positive and the other negative for either
    sigma, and the oscillation between the guaranteed bounds is 2 A p^5 - 2 M p^6 > 0,
    independent of sigma.  This is the consumer's part (iv), with its O(p^6) error carried."""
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
        for sigma in (-1, 1):
            if sigma == 1:
                ok = ok and show(u + e0 > 0) and show(-u + e1 < 0)
            else:
                ok = ok and show(-u + e0 < 0) and show(u + e1 > 0)
        return ok


@theorem
def a_zero_mean_bracket_gives_a_sign_free_average():
    """The consumer's average increment is p^2 Lambda s_slow + sigma C0 (average of B) + e0.  Its
    own elementary integral gives average of B = 0 (taken here as the explicit hypothesis g = 0,
    not re-proved).  Then sigma C0 g = 0 for either sigma, so the average is p^2 Lambda s_slow +
    e0 with |e0| <= M p^3, and on Lambda s_slow < -M p it is negative for either sign."""
    C0, g, Lam, ss, p, M, e0 = (
        unknown("C0"),
        unknown("g"),
        unknown("Lam"),
        unknown("ss"),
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
        Lam * ss < -(M * p),
        e0 <= M * p**3,
        example=[C0 == 1, g == 0, Lam == 1, M == 1, p == exact("1/2"), ss == -1, e0 == 0],
    ):
        ok = True
        for sigma in (-1, 1):
            ok = ok and show(sigma * C0 * g == 0)
            ok = ok and show(p**2 * Lam * ss + e0 < 0)
        return ok


@theorem
def the_degenerate_locus_gives_zero_ripple_for_either_sign():
    """On the degenerate locus cA = 1 (A in pi Z) both phase values of B vanish, so J =
    sigma C0 * 0 = 0 for either sigma, and the increment p^2 Lambda s + e with |e| <= M p^3 keeps
    the sign of s on Lambda s > M p.  So the sign is not involved even where the both-signs
    argument retires."""
    C0, cA = unknown("C0"), unknown("cA")
    Lam, ss, p, M = unknown("Lam"), unknown("ss"), unknown("p"), unknown("M")
    with given(
        C0 > 0,
        cA == 1,
        Lam > 0,
        M > 0,
        p > 0,
        Lam * ss > M * p,
        example=[C0 == 1, cA == 1, Lam == 1, M == 1, p == exact("1/2"), ss == 1],
    ):
        ok = True
        for sigma in (-1, 1):
            ok = ok and show(sigma * C0 * (cA - 1) == 0)
            ok = ok and show(sigma * C0 * (1 - cA) == 0)
            ok = ok and show(p**2 * Lam * ss - M * p**3 > 0)
        return ok


@theorem
def the_telescoping_and_total_shift_use_only_the_size_not_the_sign():
    """Each circuit contributes sigma times the same ripple increment, so the partial sums
    telescope to sigma (delta(end) - delta(start)); and |sigma x| = |x|.  With |delta| <= K p^7
    the total shift in v is at most 2 K p^5 for either sign and any number of circuits."""
    d0, d1, d2 = unknown("d0"), unknown("d1"), unknown("d2")
    with given(example=[d0 == 1, d1 == 2, d2 == 3]):
        ok = True
        for sigma in (-1, 1):
            ok = ok and show(
                (sigma * d1 - sigma * d0) + (sigma * d2 - sigma * d1) == sigma * d2 - sigma * d0
            )
            ok = ok and show(abs(sigma * (d1 - d0)) == abs(d1 - d0))
        return ok


@theorem
def the_total_shift_bound_is_sign_free():
    """|delta| <= K p^7 at the sections gives |v_old - v*| <= 2 K p^5.  With the signed delta
    entries sigma a and sigma b, a, b in [-K p^7, K p^7], both one-sided bounds hold for either
    sigma."""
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
        for sigma in (-1, 1):
            ok = ok and show((sigma * b - sigma * a) / p**2 <= 2 * K * p**5)
            ok = ok and show(-(sigma * b - sigma * a) / p**2 <= 2 * K * p**5)
        return ok


@theorem
def the_size_of_the_ripple_term_does_not_see_the_sign():
    """A size statement about the ripple term is a statement about |J| = |sigma C0 B| =
    C0 |B|, which is independent of sigma.  So the size half of the consumer's reading (for
    example D0 v_old = O(p^2)) is sign-free, as it says."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1]):
        ok = True
        for sigma in (-1, 1):
            ok = ok and show(abs(sigma * C0 * B) == C0 * abs(B))
        return ok


@theorem
def the_sign_inessentiality_collects_the_steps():
    """Collects the join: the ripple coefficient is sigma K0 with K0 > 0; J(sigma) = sigma C0 B;
    the two consumer phase values are opposite and the phase set is invariant under sigma ->
    -sigma; the region and quarter-turn saddle statements are the same pairs with the error
    carried; the static both-signs and the oscillation 2 A p^5 - 2 M p^6 are unchanged; the
    average vanishes; the degenerate locus gives J = 0; the telescoping and total-shift bounds
    use only |sigma x| = |x|; and the size uses |J| = C0 |B|.  Therefore no consumer conclusion
    that mentions the sign uses its value: the sign is a recorded convention, not a premise."""
    C0, B = unknown("C0"), unknown("B")
    with given(C0 > 0, example=[C0 == 1]):
        ok = True
        for sigma in (-1, 1):
            ok = ok and show(sigma * sigma == 1)
            ok = ok and show(sigma * C0 * B == sigma * (C0 * B))
            ok = ok and show(abs(sigma * C0 * B) == C0 * abs(B))
        return ok


@main
def the_join_prints_its_result():
    print("H-J-SIGN-ORIENT: for sigma = +1 and sigma = -1 the ripple term is sigma C0 B,")
    print("so the two signs differ only by a global negation; the both-signs, region,")
    print("saddle, static, average, degenerate, telescoping and size conclusions are all")
    print("the same.  The source's eps = -1 is the case sigma = +1, and no theorem uses it.")
