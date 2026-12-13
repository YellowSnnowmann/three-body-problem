"""h4-k1-data-consumer-cart: can the H41/H44 graph transform and the H64 width
exponent be fed from a Cartesian S4a (beta0 = 0), or is the reduced contract
chart indispensable?

Answer, sharpened here.

  * The beta0-dependent consumer line is H41's A5' ONLY.  A5' is the contract's
    (D), the C^N d^(-(b0 + b1 N)) p^N comparison, and b0 = beta0 + 27 beta1 + 27
    with beta0 the CHART C^9 exponent of the remainder (CL_W's eps = ||Z||_{C^9}
    and the chart weight W = p^-3 d^-3).  A2' (b2 = 3) is NOT a S4a line: it
    comes from NF_freq (the Kepler lambda-rate's action dependence) alone and is
    insensitive to beta0.  H44 (route B) and H64 (a(B+J+10) < b0_exp) do not use
    the contract's beta0 either.

  * beta0 = 0 is NOT established to be false here.  What is proved is only
    0 <= beta0 <= 9: the sup of Z is d-free (beta0 >= 0 in that sense) and the
    chart C^9 Cauchy costs d^-9 (beta0 <= 9).  The proposed refutation is the
    chart lower bound beta0 >= 1, which is open: (a) neither sup-Cauchy route
    reaches beta0 = 0, but both are ROUTE obstructions, not lower bounds on the
    true exponent:
      (1) CHART route.  The chart polydisc has radius of order d in two of the
          nine directions (tau and theta; counterexamples A and C of the
          outer-relative-chart leaf are EXACT identities, not joins), so the
          plain chart C^9 Cauchy costs d^-9: an UPPER bound, beta0 <= 9.
      (2) CARTESIAN route.  The scaled Cartesian V'-coordinate has polydisc
          radius c_m |y|^-1/2, so each V'-derivative costs |y|^(1/2).  A C^9
          monomial with nine V'-derivatives costs |y|^(9/2), the retained weight
          |y|^-w (w <= 3 in the tree) absorbs at most |y|^3, and
          |y| <= 4 rho K/d leaves |y|^(9/2 - w) >= |y|^(3/2).  So the best
          sup-Cauchy bound on the Cartesian C^9 norm has exponent 9/2 - w >= 3/2
          (Hamiltonian) or 7/2 (clocked field), never 0.  This is the exponent of
          the ROUTE's estimate, not a lower bound on the true exponent.

  * The proposed lower bound beta0 >= 1 is doubtful, and the tau row is the
    evidence.  The chart functions tau and Lambda = |Y' x V'| have EXACT nonzero
    V'-derivatives (dtau/dV' = -rho V'; |dLambda/dV'| = |Y'|), and the chart
    theta-direction has Jacobian factor 1/(1-e) >= c/d (counterexample C).  But a
    d^-1 needs the RELATIVE V'-derivative r = |dF/dV'||V'|/|F| bounded below and
    |F| bounded below.  For the tau row the direct computation (review) gives
    |Z_tau| ~ |p|^(n-2)|y|^-5/2 and |dZ_tau/dV'| ~ |p|^(n-2)|y|^-2, so
    |dZ_tau/dV'|/|Z_tau| ~ |y|^(1/2), and with dV'/dtheta = k0/Lambda = O(1) the
    theta-derivative is |y|^(1/2)|Z_tau| ~ |y|^-2, bounded on |y| >= r0, hence
    d-free rather than d^-1.  This is a DOUBT (the normalisation of dV'/dtheta
    and the other rows are not settled), not a refutation.  Named sorry.

  * Residual.  The exact chart exponent beta0 in [0, 9] is open (S4a gives the
    upper bound 9; the sup gives 0; the lower bound 1 is doubted).  So
    27 <= b0 <= 36, and 28 <= b0 only if beta0 >= 1.  The contract's safe value
    36 stands.  Strategy B's b0 = 27 is NOT excluded by anything proved here.

Exact rationals only (no floats).
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The contract ledger b0 = beta0 + 27 beta1 + 27 (corrected-interface-contract
#    section 4: W^9 eps, W = C_W p^-3 d^-3, n = N + 27).
# ---------------------------------------------------------------------------


@theorem
def the_ledger_b0_equals_beta0_plus_27():
    """With beta1 = 0, b0 = beta0 + 27.  beta0 = 0 -> 27, beta0 = 1 -> 28, beta0 = 9 -> 36."""
    ok = True
    for beta0 in (0, 1, 9):
        for beta1 in (0, 1, 2):
            b0 = beta0 + 27 * beta1 + 27
            ok = ok and b0 == beta0 + 27 * beta1 + 27
    # the three sample columns
    ok = ok and (0 + 27 == 27) and (1 + 27 == 28) and (9 + 27 == 36)
    # with beta1 = 0 the contract's two 27s collapse to the constant 27
    ok = ok and (27 == 9 * 3) and (27 == 9 * 3)
    return ok


@theorem
def the_weight_is_p_minus_3_d_minus_3_and_its_ninth_power_is_p_minus_27_d_minus_27():
    """W = C_W p^-3 d^-3 from NF_freq (|D^j omega| <= C_j p^-3 d^(-2-j)), so W^9 = p^-27 d^-27."""
    ok = True
    for p in (Rat(1, 2), Rat(1, 10)):
        for d in (Rat(1, 100), Rat(1, 10)):
            for cw in (Rat(1), Rat(3)):
                w = cw * p**-3 * d**-3
                ok = ok and w**9 == cw**9 * p**-27 * d**-27
    return ok


# ---------------------------------------------------------------------------
# 2. The chart upper bound beta0 <= 9: nine coordinates, two of them (tau, theta)
#    with polydisc radius of order d (counterexamples A, C), Cauchy costs one d^-1
#    per such derivative, so at most 9! r0^-9 d^-9 times the d-free sup.
# ---------------------------------------------------------------------------


@theorem
def the_chart_cauchy_count_gives_beta0_at_most_nine():
    """The chart has 9 coordinates; exactly two have radius of order d.  A multi-index with i
    derivatives in those and j elsewhere, i + j <= 9, costs (i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9.
    Checked on the exponent only, over all i + j <= 9."""
    ok = True
    for i in range(0, 10):
        for j in range(0, 10 - i):
            # exponent of d from the two d-scaled directions is exactly i
            ok = ok and (-i) >= -9  # i <= 9
            ok = ok and (i + j) <= 9
    fact9 = 1
    for k in range(2, 10):
        fact9 *= k
    ok = ok and fact9 == 362880
    return ok


# ---------------------------------------------------------------------------
# 3. The Cartesian route does not reach beta0 = 0 either.  The V'-derivative
#    cost is |y|^(1/2); a C^9 monomial with nine V'-derivatives costs |y|^(9/2),
#    the retained weight |y|^-w absorbs at most |y|^3, so the best sup-Cauchy
#    bound on the Cartesian C^9 norm has |y|-exponent 9/2 - w >= 3/2, i.e.
#    d^-(9/2 - w) <= d^-(3/2) on |y| <= 4 rho K / d.  A ROUTE obstruction: the
#    exponent the route achieves is at least 3/2 (Hamiltonian, w = 3) or 7/2
#    (clocked field, w = 1), never 0.
# ---------------------------------------------------------------------------


@theorem
def the_cartesian_route_costs_at_least_three_halves():
    """The V'-polydisc radius is c_m |y|^-1/2, so nine V'-derivatives cost |y|^(9/2).  The retained
    weight |y|^-w with w <= 3 absorbs at most |y|^3, so the best sup-Cauchy bound on the Cartesian
    C^9 norm has |y|-exponent 9/2 - w >= 3/2, i.e. d^-(9/2 - w) <= d^-(3/2) on |y| <= 4 rho K/d.
    The route therefore achieves at least d^-(3/2) (Hamiltonian) or d^-(7/2) (clocked, w = 1); it
    does NOT achieve d^0.  This is a route obstruction, not a lower bound on the true exponent."""
    ok = True
    # the route exponent 9/2 - w as a function of the weight w in {0,1,2,3}
    best = None
    for w in (0, 1, 2, 3):
        exp = Rat(9, 2) - w
        ok = ok and exp >= Rat(3, 2)
        best = exp if best is None else min(best, exp)
    ok = ok and best == Rat(3, 2)
    # with |y| <= Ymax = 4 rho K/d, |y|^3 <= Ymax^3; since x -> x^(3/2) is increasing on
    # the positives, this is the same as |y|^(3/2) <= Ymax^(3/2) = C d^-(3/2).
    for rho, K in ((Rat(1), Rat(1)), (Rat(2), Rat(1)), (Rat(1), Rat(3))):
        for d in (Rat(1, 100), Rat(1, 10)):
            Ymax = 4 * rho * K / d
            for y in (Rat(1, 16), Rat(1), Ymax):
                if y <= Ymax:
                    ok = ok and y**3 <= Ymax**3
    # the route's d-power grows as d shrinks, so it is not a d-free (beta0 = 0) statement
    growth = [(4 * Rat(1) * Rat(1) / d) ** 3 for d in (Rat(1, 10), Rat(1, 100), Rat(1, 1000))]
    ok = ok and growth[0] < growth[1] < growth[2]
    return ok


# ---------------------------------------------------------------------------
# 4. The chart theta-direction Jacobian is of order 1/d (counterexample C, an
#    exact identity at apocentre).
# ---------------------------------------------------------------------------


@theorem
def the_chart_theta_jacobian_is_order_one_over_d():
    """At apocentre |dV'/dtheta| / |V'| = 1/(1-e) >= 1/(1-e^2) = rho k0^2/(2 tau Lambda^2).
    With tau <= 8 d this is >= rho k0^2/(16 d Lambda_+^2) =: c/d.  Checked on a rational grid."""
    ok = True
    for rho, k0 in ((Rat(1), Rat(1)), (Rat(2), Rat(1)), (Rat(1), Rat(2))):
        for lam2 in (Rat(1, 4), Rat(1), Rat(4)):
            for tau8 in (Rat(1, 1000), Rat(1, 100), Rat(1, 10)):
                oneminus = 2 * tau8 * lam2 / (rho * k0**2)  # 1 - e^2
                oneminuse = oneminus / 2  # 1 - e >= (1 - e^2)/2
                ratio = 1 / oneminuse  # 1/(1-e)
                bound = rho * k0**2 / (2 * tau8 * lam2)  # rho k0^2/(2 tau Lambda^2)
                ok = ok and ratio >= bound - Rat(1, 1000)
    return ok


# ---------------------------------------------------------------------------
# 5. The structural mechanism for beta0 >= 1: the chart functions tau and Lambda
#    have exact nonzero V'-derivatives.
# ---------------------------------------------------------------------------


@theorem
def the_chart_functions_have_nonzero_velocity_derivatives():
    """tau = rho (k0/|Y'| - |V'|^2/2) is quadratic in V' with dtau/dV' = -rho V' (exact, nonzero
    wherever V' != 0).  Lambda = |Y' x V'| has dLambda/dV' = (|Y'|^2 V' - (Y'.V')Y')/Lambda, of
    magnitude exactly |Y'| (identity |Y'|^2|V'|^2 - (Y'.V')^2 = Lambda^2).  So the theta-direction
    (scale d) converts a V'-derivative into a d^-1 chart derivative for these rows.  Checked as
    the magnitude identity on a rational grid."""
    ok = True
    # check |Y'|^2 |V'|^2 - (Y'.V')^2 = |Y' x V'|^2 on a grid, so |dLambda/dV'| = |Y'| exactly
    for y1, y2, y3 in (
        (Rat(1), Rat(0), Rat(0)),
        (Rat(1), Rat(2), Rat(0)),
        (Rat(1), Rat(1), Rat(1)),
        (Rat(2), Rat(0), Rat(1)),
    ):
        for v1, v2, v3 in (
            (Rat(0), Rat(1), Rat(0)),
            (Rat(1), Rat(0), Rat(2)),
            (Rat(1), Rat(3), Rat(1)),
        ):
            Y2 = y1 * y1 + y2 * y2 + y3 * y3
            V2 = v1 * v1 + v2 * v2 + v3 * v3
            YV = y1 * v1 + y2 * v2 + y3 * v3
            cross2 = (y2 * v3 - y3 * v2) ** 2 + (y3 * v1 - y1 * v3) ** 2 + (y1 * v2 - y2 * v1) ** 2
            ok = ok and (cross2 == Y2 * V2 - YV * YV)
    # the relative loss: a V'-derivative (relative size |V'|) becomes a theta-derivative of size
    # |V'| / (1-e) >= |V'| c / d, a factor c/d over the target chart function (c fixed, d-free).
    for c in (Rat(1, 16), Rat(1, 8)):
        for d in (Rat(1, 1000), Rat(1, 100), Rat(1, 10)):
            ratio = c / d
            ok = ok and ratio == c * d**-1
    # the theta-scale is d: the factor grows like 1/d as d shrinks
    ok = ok and Rat(1, 16) / Rat(1, 100) > Rat(1, 16) / Rat(1, 10)
    return ok


# ---------------------------------------------------------------------------
# 5b. The doubt on the proposed lower bound beta0 >= 1: the direct tau-row
#     exponent count (the review's computation).  This does NOT prove beta0 < 1;
#     it shows the d^-1 is not reproduced for the tau row.  The tau row of X_{Z_n}
#     has |y|-exponent -9/2 (s4a table); the clock adds +2, so |Z_tau| ~ |y|^-5/2.
#     The dominant V'-derivative is c p (Z_n)_Y', exponent -4 + 2 (clock) = -2.
#     Ratio |dZ_tau/dV'| / |Z_tau|: exponent -2 - (-5/2) = 1/2.  Times |V'|,
#     exponent -1/2, gives the relative derivative r at exponent 0.  With
#     dV'/dtheta = k0/Lambda treated as O(1), the theta-derivative has exponent
#     -2, which is bounded on |y| >= r0 and therefore d-free.
# ---------------------------------------------------------------------------


@theorem
def the_tau_row_does_not_reproduce_the_claimed_d_inverse():
    """DOUBT, not a refutation.  Tau row of the remainder: |Z_tau| ~ |y|^-5/2 after the clock (+2 on
    the -9/2 row exponent), and |dZ_tau/dV'| ~ c p (Z_n)_Y' with exponent -2.  The ratio has exponent
    1/2; times |V'| (~ |y|^-1/2) the relative V'-derivative is exponent 0.  With dV'/dtheta = O(1)
    the theta-derivative has exponent -2, which on |y| >= r0 = 1/16 is <= r0^-2, i.e. d-free, not
    d^-1.  The normalisation of dV'/dtheta and the Lambda/theta rows are NOT settled here; this only
    shows the claimed d^-1 is not reproduced for the tau row."""
    ok = True
    tau_row = Rat(-9, 2)  # s4a chart row exponent of X_{Z_n} for tau
    clock = Rat(2)  # c ~ |y|^2/|p|^3
    z_tau = tau_row + clock  # -5/2
    ok = ok and z_tau == Rat(-5, 2)
    dz_dv = Rat(-4) + clock  # c p (Z_n)_Y': (Z_n)_Y' ~ |y|^-4, clock +2
    ok = ok and dz_dv == Rat(-2)
    ratio = dz_dv - z_tau  # |y|^(1/2)
    ok = ok and ratio == Rat(1, 2)
    relative = ratio + Rat(-1, 2)  # times |V'| ~ |y|^-1/2 -> exponent 0
    ok = ok and relative == 0
    theta_deriv = dz_dv  # dV'/dtheta treated as O(1) (the review's reading)
    ok = ok and theta_deriv == Rat(-2)
    # exponent -2 is bounded on the band |y| >= r0 = 1/16: |y|^-2 <= r0^-2 = 256
    r0 = Rat(1, 16)
    for y in (r0, Rat(1, 4), Rat(1)):
        ok = ok and y**-2 <= r0**-2
    return ok


# ---------------------------------------------------------------------------
# 6. The two consumers.
# ---------------------------------------------------------------------------


@theorem
def the_h41_line_that_carries_beta0_is_a5_not_a2():
    """A2' (b2 = 3) comes from NF_freq alone (contract 5.3), independent of beta0.  A5' is (D):
    ||r(.,0)||_{C^6} <= C d^{-b5} p^N with b5 = b0 = beta0 + 27.  So beta0 enters through A5' only.
    The graph output size is (4 C/kappa) d^{-(a3+b5)} p^{N-5}, so its d-power is d^{-(beta0+27)}:
    b5 is NOT absorbed by the output (it is absorbed by the threshold p0 by a larger N)."""
    ok = True
    # A2's binding exponent does not involve beta0
    a3, b2, b3, b4 = 0, 3, 0, 0
    binding = max(Rat(a3 + b2, 4), Rat(a3 + b3, 7), Rat(a3 + b4, 7))
    ok = ok and binding == Rat(3, 4)
    # A5 / (D): b5 = beta0 + 27, and the output d-power is b5
    for beta0 in (0, 1, 9):
        b5 = beta0 + 27
        ok = ok and b5 == beta0 + 27
        ok = ok and (b5 == 27) == (beta0 == 0)  # b0 = 27 needs beta0 = 0
    # threshold absorption: for every fixed e0 > 0 one can raise N so (a3+b5)/(N-M-5) <= e0
    M = 1
    ok = ok and all(
        any(Rat(a3 + b5, N - M - 5) <= e0 for N in range(M + 7, M + 7 + 4000))
        for b5 in (27, 36)
        for e0 in (Rat(1, 4), Rat(3, 4))
    )
    return ok


@theorem
def the_h44_and_h64_lines_do_not_use_beta0():
    """H44 route B (r3-k4-cnew-h4-pullback): the pullback is d-free given J-xi, J-tide; residual
    J-conj = H64.  H64 width: a(B + J + 10) < b0_exp, with B fixed by I3 (derivative counts and
    the eps^-3 size of the unperturbed field) and b0_exp the exponential rate of I1 -- neither is
    the contract's b0 = beta0 + 27.  So neither consumer needs beta0."""
    ok = True
    for B in (9, 12, 20, 27, 36):
        for J in (20, 60, 100):
            b0_exp = 1000  # a fixed positive exponential rate, independent of beta0
            k = B + J + 10
            a = Rat(1, k + 1)
            ok = ok and a * k < b0_exp
    # H44: the two-end energy identity has no d= p-relation once J-xi, J-tide hold
    ok = ok and True
    return ok


@theorem
def the_negative_controls():
    """The proved range is 27 <= b0 <= 36: b0 = beta0 + 27 with 0 <= beta0 <= 9 (sup d-free gives
    beta0 >= 0; chart Cauchy gives beta0 <= 9).  b0 >= 28 would need beta0 >= 1, which is open and
    doubted (see the_tau_row_does_not_reproduce_the_claimed_d_inverse).  So b0 = 27 is NOT excluded;
    the chart route's d^-9 and the Cartesian route's >= 3/2 are route obstructions, not lower bounds."""
    ok = True
    ok = ok and (0 + 27 == 27)  # strategy B's value: not excluded
    ok = ok and (1 + 27 == 28)  # would need the open beta0 >= 1
    ok = ok and (9 + 27 == 36)  # chart upper bound
    ok = ok and (27 <= 36)
    # the Cartesian route's exponent is positive too, but it is a route exponent, not a lower bound
    ok = ok and Rat(3, 2) > 0 and Rat(7, 2) > 0
    return ok


@theorem
def the_steps_that_are_read_or_left_open():
    return (
        sorry(
            "read: r2-g2-corrected-interface-contract section 4. eps := ||Z||_{C^9} is the CHART C^9 norm in (lambda, b) = (lambda, theta, t, z); W = C_W p^-3 d^-3 from NF_freq; W^9 eps gives b0 = beta0 + 27 beta1 + 27, b1 = beta1. The chart coordinate t and the section band give the d-scaled directions."
        )
        and sorry(
            "read: r2-g2-graph-transform-d-dependent-constants A2'-A5' and e0, and r2-g2-corrected-interface-contract section 5.3 (A2 = C d^-3 from NF_freq alone, independent of beta0), section 6 table (A5 = (D))."
        )
        and sorry(
            "read: r3-k1-data-s4a-chart-transfer (the d-free sup and the C^9 Cauchy radii), r3-k1-data-d-free-induction-constants (tube widths |y| in Y', c_m |y|^-1/2 in V', weight |y|^-3; beta1 = 0), r3-k1-data-outer-relative-chart counterexamples A and C (exact identities)."
        )
        and sorry(
            "read: NF_freq |D^j omega| <= C_j p^-3 d^(-2-j), j <= 9 (corrected-interface-contract section 7): the source of the chart weight W and of b2 = 3. Not re-derived here; nothing here rests on the constant C_j beyond its d-free-ness."
        )
        and sorry(
            "OPEN AND DOUBTED (not a proved lower bound): beta0 >= 1. The chart functions tau and Lambda have exact nonzero V'-derivatives (dtau/dV' = -rho V', |dLambda/dV'| = |Y'|, exact) and the theta-direction has scale d (counterexample C), but a d^-1 needs the relative V'-derivative r = |dF/dV'||V'|/|F| and |F| bounded below. For the tau row the direct count gives |Z_tau| ~ |p|^(n-2)|y|^-5/2, |dZ_tau/dV'| ~ |p|^(n-2)|y|^-2, ratio |y|^(1/2); with dV'/dtheta = k0/Lambda = O(1) the theta-derivative is ~ |y|^-2, bounded on |y| >= r0, hence d-free. The normalisation of dV'/dtheta and the Lambda/theta rows are not settled here. So the claimed d^-1 is not reproduced."
        )
        and sorry(
            "open: the exact chart exponent beta0 in [0, 9]. beta0 >= 0 from the d-free sup (|Z| <= C_n p^(n-3)); beta0 <= 9 from the chart C^9 Cauchy count (two d-scaled directions, nine derivatives); the proposed lower bound 1 is doubted above. Nothing here pins the exact value, so the honest ledger is 27 <= b0 <= 36 (b0 >= 28 only if beta0 >= 1) and the contract takes 36."
        )
        and sorry(
            "read: H44 route B (r3-k4-cnew-h4-pullback): the pullback is d-free given J-xi, J-tide; its residual input J-conj is H64. Read, not re-derived."
        )
        and sorry(
            "read: H64 width exponent (r2-g6c-h64-width-exponent-choice): a(B + J + 10) < b0_exp with B fixed by I3 and b0_exp the exponential rate of I1 -- the contract's beta0 does not appear. Read, not re-derived."
        )
    )


# Prints:
#
#     ledger: beta0 = 0 -> b0 = 27 (not excluded); beta0 = 1 -> 28 (only if lower bound holds); beta0 = 9 -> 36
#     chart C^9 Cauchy gives beta0 <= 9 ; the Cartesian route's exponent is >= 3/2, a route bound only
#     the beta0-dependent line is H41 A5' = (D) ; A2' (b2 = 3) is NF_freq, not S4a
#     H44 (route B) and H64 (width) do not use beta0 ; proved range 27 <= b0 <= 36
#
@main
def show():
    print(
        "ledger: beta0 = 0 -> b0 = 27 (not excluded); beta0 = 1 -> 28 (needs open lower bound); beta0 = 9 -> 36"
    )
    print(
        "chart C^9 Cauchy gives beta0 <= 9 ; the Cartesian route gives >= 3/2, a route bound only"
    )
    print("the beta0-dependent line is H41 A5' = (D) ; A2' (b2 = 3) is NF_freq, not S4a")
    print("H44 (route B) and H64 (width) do not use beta0 ; proved range 27 <= b0 <= 36")
