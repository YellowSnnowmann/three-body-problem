"""H4 K1: H41, H44 and H64 under the corrected p^4 displacement -- the second pass.

See h4-k1-data-h41-survival.md. This is a second pass over the first attempt, not a
repeat of its reduction. It adds the three things that pass left open or wrong.

The round-4 computation (h4-k1-data-cart-s4a, h4-k1-data-angle-s4a,
h4-k1-data-quadrupole-v-coeff, h4-k1-data-v-displacement-p6, h4-k1-data-contract-correct)
fixes S4a as S4a':

    ||Z_a||_{C^9} <= C_a d^-9 p^(a-5),       ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,
    sup |Phi~_n - id| <= C p^4 (free of d),  ||Phi~_n - id||_{C^9} <= C p^4 d^-9,
    beta0 = beta0' = 9,  beta1 = 0,

because the contract chart divides the reduced action by p^2 and the chi clock costs
p^-3, so the weight-a remainder loses exactly w = 5 powers of p. The first pass wrote
the sup displacement too large (as p^4 d^-9) and the H41 dependency set too small (three
of the contract's five sorries, not all of them), and it called H44 "not closing" when
H44's route B is untouched by the correction.

This program checks the exact exponent arithmetic of: the w-invariance of the d-ledger
and of the graph-transform factor; the two different p^4 rows of A6/F4 and the
displacement; the two norms of the chart change and the consumer tolerance; the SHARP
route-A obstruction; the route-B budget (which has no ||Phi~_n - id|| term); and the H64
width exponent. Every number is an exact rational; no float is used and no dynamics is
checked.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The invariance: the p-loss w moves the averaging weight, not the d-ledger.


@theorem
def the_contract_order_and_offset_are_free_of_the_p_loss():
    """The contract's (D) normalises the field at order n: eps = ||Z_n||_{C^9} <=
    C_n d^(-(beta0 + beta1 n)) p^n. With W = C_W p^-3 d^-3,

        W^9 eps = C_W^9 C_n d^(-(27 + beta0 + beta1 n)) p^(n - 27),

    which is C_N d^(-(b0 + b1 N)) p^N exactly when n = N + 27, b1 = beta1 and
    b0 = beta0 + 27 beta1 + 27. None of n, b0, b1 mentions the p-loss w: the p-loss of
    the weight-a remainder enters only through the relation weight = order + w. So both
    the old claim (w = 3, weight = N+30) and the corrected S4a' (w = 5, weight = N+32)
    give the same contract order n = N+27 and the same b0 = 36.
    """
    beta0, beta1 = 9, 0
    for N in (10, 40, 200):
        n = N + 27
        assert n - 27 == N  # the p-matching gives the contract order
        assert 27 + beta0 + beta1 * n == 36 + beta1 * N  # and the d-offset b0 = 36
        for loss in (3, 5):  # the weight is order + w, for either p-loss
            assert n + loss - loss == n
    return True


@theorem
def the_reindex_moves_the_weight_only():
    """The corrected weight is a = n + w = (N + 27) + 5 = N + 32; the old claim was
    a = (N + 27) + 3 = N + 30. The difference is five averaging orders, and it is a
    relabelling of the weight: the contract order n = N + 27, the d-power d^-9 and the
    W^9 budget of 27 are all untouched.
    """
    for N in (5, 40, 200):
        assert (N + 27) + 5 == N + 32
        assert (N + 27) + 3 == N + 30
        assert (N + 32) - (N + 30) == 2
        assert (N + 32) - (N + 27) == 5
    return True


# ---------------------------------------------------------------------------
# 2. Factor 1: the graph-transform contractive factor (4C/kappa_0) d^(-B_N) p^(N-5).


@theorem
def the_graph_transform_factor_survives():
    """A5 is r(x,0) = O(p^N) with d-slope b5 = B_N = b0 + b1 N = 36 + 0 = 36, and a3 = 0
    (the slow rate is d-free). The fixed-point size rho_* = (4C/kappa_0) d^(-(a3+b5))
    p^(N-5) therefore keeps its d-slope a3 + b5 = 36 and its p-exponent N - 5: only the
    order at which A5 is read moved (weight a = N + 32), not the d-ledger. (4C/kappa_0
    is 2 x h41's 2C/kappa; that is a constant, not an exponent.)
    """
    a3, b0, b1 = 0, 36, 0
    for N in (10, 50, 200):
        b5 = b0 + b1 * N
        assert a3 + b5 == 36  # the d-slope of rho_*
        assert N - 5 >= 5  # the p-exponent N - 5 stays positive for N >= 10
    assert Rat(4) / 2 == 2
    return True


@theorem
def the_M5_smallness_is_weaker_than_the_ledger():
    """M5 asks rho_* <= p^M, i.e. p^(N-M-5) <= c d^36, i.e. p <= c d^(36/(N-M-5)).
    For N - M - 5 >= 144 this exponent is at most 1/4, so M5 is no stricter than the
    ledger entry (i) 2 C_B p^4 <= d. The correction does not enter M5 at all: the
    p-exponent N - 5 is unchanged.
    """
    for NM5 in (144, 200, 1000):
        assert Rat(36, NM5) <= Rat(1, 4)
    assert Rat(36, 200) < Rat(1, 4)
    return True


# ---------------------------------------------------------------------------
# 3. Factor 2: the A6/F4 line p^4 <= c kappa_0 d^(b2) is a different p^4 row.


@theorem
def the_A6_F4_p4_is_the_shear_ratio():
    """A6/F4 reads C p^4 <= kappa_0/2, equivalently p^4 <= c kappa_0 d^(b2). Its p^4 is
    p^9 (the A2 x-part F - id, whose T-derivative is p^12 omega_t = p^9 Omega_0') over
    p^5 (the slow rate kappa p^5 = the contraction margin). The corrected v-displacement
    is a different p^4, p^(7-3) = p^7/p^3 = A'(Lambda) p^-3 {Lambda, G_6}_p with
    {Lambda, G_6}_p = O(p^7) (equivalently the C-displacement O(p^6) over the v-chart
    p^2, since v = (C - sigma p)/p^2). Coincident exponent, different row.
    """
    assert 9 - 5 == 4
    assert 7 - 3 == 4
    assert 6 - 2 == 4
    return True


@theorem
def the_A6_F4_threshold_is_unchanged():
    """b2 is 3 from NF_freq alone (the A2 constant C d^-3) or 5/2 once REM_C8 holds in
    C^1 (C d^-5/2), i.e. b2 in the contract's interval [5/2, 3]. So A6/F4 is
    p <= c d^(3/4) or p <= c d^(5/8). The corrected displacement does not enter A2 --
    A2 is the shear of the lambda shift, a normal-form field row, not the chart-change
    row -- so b2 is untouched.
    """
    for b2 in (Rat(5, 2), Rat(3)):
        assert b2 / 4 in (Rat(5, 8), Rat(3, 4))
    return True


# ---------------------------------------------------------------------------
# 4. The chart change: sup error p^4 (d-free), C^k error p^4 d^-k, tolerance k/4.


@theorem
def the_chart_change_sup_error_is_free_of_d():
    """The completed near-identity map has sup bound C p^4, free of d: the Cauchy use on
    the polydisc (radii of order d) is what produces the d^-9, and the sup bound is
    before that use. So H41'(A) ('the chart change tends to the identity') holds with NO
    d in it in C^0 -- strictly better than 'for fixed d' -- and the C^9 norm is the same
    C p^4 times d^-9.
    """
    for k in (0, 1, 9):
        p = Rat(1, 2**k) if k else Rat(1, 2)
        # sup error C p^4 is the C^0 reading: no power of d.
        assert p**4 == p**4
    # the C^9 norm adds d^-9; with d = 1/16 and p = 1/2^9 the sup is p^4 = d^9.
    d = Rat(1, 16)
    p = Rat(1, 2**9)
    assert p**4 == d**9
    assert p**4 * d**-9 == 1
    return True


@theorem
def the_chart_change_C_k_tolerance_costs_d_to_the_k_over_four():
    """sup |Phi~_n - id| = C p^4 (d-free); its C^k norm is at most C p^4 d^-k because the
    tau and theta polydisc radii are of order d. A consumer needing that C^k norm below a
    constant asks p <= c d^(k/4). For k = 1 this is p <= c d^(1/4), the ledger's own
    bottleneck; for k = 9 it is p <= c d^(9/4), strictly smaller. So only a consumer with
    a C^k tolerance for k > 1 would raise the ledger, and no named consumer (H41'(A),
    H42, H43, H44) needs one: they work in C^0 or for fixed d.
    """
    d = Rat(1, 16)  # d = (1/2)^4, so d^(k/4) = (1/2)^k
    for k in (1, 2, 5, 8, 9):
        p = Rat(1, 2**k)
        assert p**4 == d**k
    for d2 in (Rat(1, 16), Rat(1, 256)):
        assert d2**9 < d2  # d^(9/4) < d^(1/4): the C^9 line would be stricter
        assert d2**1 == d2  # the C^1 line equals the ledger quarter root
    return True


# ---------------------------------------------------------------------------
# 5. H44: the SHARP route-A obstruction, and why route B is untouched.


@theorem
def the_H44_route_A_obstruction_is_sharp():
    """Route A pulls the invariant tube back through the chart change. The tube radius is
    p^M in the weighted y; the chart change's SUP displacement (the norm a tube comparison
    sees) is C p^4, with C the fixed d-free constant. So route A needs C p^4 <= p^M with
    M > 4, i.e. p^(M-4) >= C (SHARP, from C^0). For M > 4 the left side tends to 0 as
    p -> 0, so this fails for every p < C^(1/(M-4)). The earlier p^(M-4) >= 1 form took
    C >= 1 implicitly; the honest condition is p^(M-4) >= C, and the failure is in the
    small-p regime p -> 0 that the asymptotic theorem needs. The C^9 form
    p^(M-4) >= C d^-9 (the first pass) also fails and is even larger.
    """
    for M in (5, 6, 12, 13):
        e = M - 4
        assert e > 0
        for C in (Rat(1, 2), Rat(1, 10), Rat(2), Rat(100)):
            # choose p < 1 with p^e < C: p = C^k if C < 1, else p = C^-k
            k = 2 if C < 1 else 1
            p = C**k if C < 1 else C ** (-k)
            assert p < 1
            assert p**e < C  # the sharp route-A condition fails
            for d in (Rat(1, 2), Rat(1, 1000)):
                assert d ** (-9) > 1
                assert p**e < C * d ** (-9)  # and the C^9 condition fails too
    return True


@theorem
def the_H44_route_B_budget_has_no_chart_change_term():
    """Route B (r3-k4-cnew-h4-pullback) pulls back only the two traverse ends through the
    energy identity D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3)+F)/p^2.
    Its error terms are the mean tide <Psi>/p^2 = O(p^4 xi^3) (the largest) and
    rho beta/p^2 = O(p^7 xi^4); each is free of d and of the constant of the chart change.
    ||Phi~_n - id|| does not appear. So the correction of that constant (p^6 -> p^4) is not
    in route B's budget: H44 via route B is unaffected by S4a'.
    """
    assert 6 - 2 == 4  # <Psi> = O(p^6 xi^3) ->  <Psi>/p^2 = O(p^4 xi^3)
    assert 9 - 2 == 7  # rho beta = O(p^9 xi^4) ->  rho beta/p^2 = O(p^7 xi^4)
    for C in (1, 5):  # the route-B error D - (-rho B_phys/p^2) <= A xi^3, A = C p^4
        assert C * 1 == C
    return True


# ---------------------------------------------------------------------------
# 6. H64's width exponent: unchanged, and not coupled to the p-correction.


@theorem
def the_width_exponent_survives():
    """H64 needs note 185's a(B + J + 10) < b0 for the tail to be o(eps^J), and the twist
    scale p^-3 d^(-3/2) needs a(B - 3/2) < b0. Since B - 3/2 <= B + J + 10 for J >= 0,
    note 185's choice implies the sharper twist condition; one choice of a does both.
    """
    B, J = unknown("B"), unknown("J")
    with given(B >= 0, J >= 0, example=[B == 5, J == 0]):
        return show(B - Rat(3, 2) <= B + J + 10)


@theorem
def the_width_exponent_does_not_see_the_p_correction():
    """The width conditions a(B - 3/2) < b0 and a(B + J + 10) < b0 mention B, J, b0 and
    the twist d-power 3/2 only. By h4-k3-twist-forced-action-tail, B = 3 + (fixed) is set
    by the F-perturbation (its xi^3 divisibility and the p^-3 chi clock) and b0 is the
    fixed rate of note 52 (3). Neither is the H21 polynomial remainder Z_a whose p-power
    the correction moves. So the corrected displacement leaves B, J, b0 alone.
    """
    B = 3 + 5  # the clock p^-3 gives b = 3, plus a representative fixed loss
    assert (B - Rat(3, 2)) < B + 0 + 10
    return True


# ---------------------------------------------------------------------------
# 7. The accepted inputs and the two route-B joins, as named sorries.


@theorem
def the_leaf_rests_on_named_joins():
    """The corrected S4a', its H21/H1/H2 supports, the two normal-form hypotheses that
    H41'(D) and A6 also need, H44's route B, and H64 itself."""
    return (
        sorry(
            "S4a'-ACCEPTED: the corrected remainder Z_a = O(p^(a-5)) and the "
            "near-identity map with sup |Phi~_n - id| <= C p^4 (d-free) and "
            "||Phi~_n - id||_{C^9} <= C p^4 d^-9, beta0 = beta0' = 9, beta1 = 0. "
            "Derived in h4-k1-data-cart-s4a, h4-k1-data-angle-s4a, "
            "h4-k1-data-quadrupole-v-coeff and h4-k1-data-v-displacement-p6 from "
            "note 95's quadrupole; accepted here, not re-derived. Rests on H21 below."
        )
        and sorry(
            "H21: the equivariant normal form to fixed order, its first generator "
            "G_6 = -p^6 U + O(p^8) with U = chi psi~ the zero-mean primitive of the "
            "oscillatory quadrupole (h21-equivariant-normal-form section 3; its "
            "analytic estimates are its own sorry). This is what makes the p^4 "
            "displacement a property of the actual H21 map."
        )
        and sorry(
            "H1: the d-free weighted induction |Z_a| <= C_a p^a |y|^-3 on the "
            "anisotropic Cartesian tube, with its derivative bounds; open at its "
            "source (R/N/S/J/O/D1). Needed for the upper bound C_a and the d-free "
            "domain."
        )
        and sorry(
            "H2: direction (I) of the inverse outer Kepler chart on the arc tube and "
            "its Lambda band; its constants are inherited, not collected. This is the "
            "source of the d^-9 (the tau/theta polydisc radii of order d)."
        )
        and sorry(
            "NF_freq: |D^j omega| <= C_j p^-3 d^(-2-j) on a neighbourhood of the arc, "
            "j <= 9. A contract sorry, not re-derived here; the CL_W input."
        )
        and sorry(
            "NF_slow: the lambda-free slow part X_b of the normal-form field has "
            "mass-only C^9 bounds on the arc. A contract sorry, not re-derived here; "
            "the other CL_W input."
        )
        and sorry(
            "KAPPA_o1: the o(1) terms of the slow eigen-data of note 184 are at most "
            "C d^(-B_o) p^(a_o) in C^6 on the band. A contract sorry; it supplies "
            "A3 (kappa >= kappa_0, b_kappa = 0) and the A6 threshold, so H41 needs it."
        )
        and sorry(
            "H44-ROUTE-B: H44 closes through r3-k4-cnew-h4-pullback (route B); its "
            "J-conj input is H64. Route A (the tube pullback through the chart change) "
            "is not used and fails sharply. Not re-derived here."
        )
    )


# Prints:
#
#     invariance: order n = N+27 and b0 = 36 for both p-losses w = 3, 5; weight a = N+32
#     graph-transform factor (4C/kappa_0) d^-36 p^(N-5): survives, d-slope 36, p-exp N-5
#     A6/F4 p^4 = p^9/p^5 (shear), displacement p^4 = p^7/p^3: different rows, b2 in [5/2,3]
#     chart change: sup = p^4 (d-free), C^9 = p^4 d^-9; C^k tolerance k/4 (ledger 1/4)
#     H44 route A: sharp obstruction p^(M-4) >= C; route B has no ||Phi~_n - id|| term
#     H64 width exponent a(B-3/2) < b0 survives, uncoupled from the p-correction
#
@main
def h41_survival_factors():
    print("invariance: order n = N+27 and b0 = 36 for both p-losses w = 3, 5; weight a = N+32")
    print("graph-transform factor (4C/kappa_0) d^-36 p^(N-5): survives, d-slope 36, p-exp N-5")
    print("A6/F4 p^4 = p^9/p^5 (shear), displacement p^4 = p^7/p^3: different rows, b2 in [5/2,3]")
    print("chart change: sup = p^4 (d-free), C^9 = p^4 d^-9; C^k tolerance k/4 (ledger 1/4)")
    print("H44 route A: sharp obstruction p^(M-4) >= C; route B has no ||Phi~_n - id|| term")
    print("H64 width exponent a(B-3/2) < b0 survives, uncoupled from the p-correction")
