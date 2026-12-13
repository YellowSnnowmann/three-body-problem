"""Lemma b4-p-parabolic-a3-prefix-completeness: the finite-prefix completeness of P1's
validated enclosure (`CERT`), and the enclosure-width bounds behind it.

Serves node P1 of LEAF_B.md (locate the last outward leg; the finite prefix that P2 and P3
are checked against). Covers inventory residuals p-parabolic-r4
(`enclosure_width_tends_to_zero_as_precision_grows`) and p-parabolic-r7 (completeness of
`CERT`) of B-NONH-AUDIT.md section 8 (r3-r7: "p1 certified-prefix four sorries; CERT
completeness"). The first is one of the four named `sorry`s of p1-certified-prefix.md
section 7; the second is its completeness claim. Kind: computation / textbook ODE and
interval analysis.

What this program checks (exact arithmetic; no float run):

  A. the discrete accumulation, the part the previous pass left to a hand word:
     - `the_geometric_recursion_keeps_the_bound`: w_{k+1} = A w_k + b (A >= 1, b >= 0)
       keeps w_k <= A^k (w_0 + k b), a `repeats` induction (discrete Gronwall);
     - `the_picard_step_widens_by_at_most_one_over_one_minus_the_step`: the interval-Picard
       fixed-point box has width w <= w_0/(1 - h Lambda) <= (1 + 2 h Lambda) w_0 (route B);
     - `the_guard_keeps_the_width_below_rho`, `the_guard_bounds_the_step_factor`,
       `the_guarded_recursion_keeps_the_bound`: the corrected, guarded quadratic recursion
       w' = (A + K h w) w + b - sl of the mean-value / Taylor step (route A), its induction
       machine-checked (the r2-g10 shape, re-proved here so the leaf does not rest on a read
       theorem for the induction order);
     - `the_accumulated_width_is_at_most_the_factor_times_the_data` and
       `the_width_can_be_made_at_most_rho`: the a posteriori width bound and the arithmetic of
       choosing the precision below any positive rho;
     - `the_plain_factor_is_at_least_one_plus_the_linear_growth`: a plain interval box has
       factor >= 1 + L T >= 1, so it never shrinks to zero width on its own -- the reason the
       additive term (rounding and truncation) must go to zero, and the obstruction to the
       assignment's literal recurrence for the mean-value form.
  B. the tests CERT runs:
     - the sign tests on a step whose enclosure of g = R_k^2 - S0^2 is strictly one-sided;
     - `a_transversal_bracket_has_strictly_opposite_signs` (the input of interval Newton);
     - the interval-Newton algebra (containment, the intersection halving, the width to zero).
  C. the step count is finite.

Joins made by reading, not checked by this program (named sorries below): the Picard
inclusion on a box (r3), the interval-extension width bound and the interval inclusion
theorem, interval Newton's root isolation (r6), the corrected one-step recursion for the
mean-value / Taylor step (r2-g10 S2', route A), the geometric decay of the Taylor remainder
with the order (Cauchy estimates), and 1 + x <= exp x. H-width of the previous pass is
GONE: it was a method hypothesis, false for the plain mean-value form, and it is replaced
by the proved recursion of route A and by the self-contained route B. No source was read.
No float run is used.
"""

from chemlean import *

# ===== A. the discrete accumulation =============================================================

# A.0 the geometric (linear) recursion: the closed form both routes reduce to.

rw, rz, rn = unknown("rw"), unknown("rz"), unknown("rn")
rA, rb, rw0 = unknown("rA"), unknown("rb"), unknown("rw0")


@theorem
def the_geometric_recursion_keeps_the_bound():
    """w_{k+1} = A w_k + b, z_{k+1} = A z_k, z_0 = 1, with A >= 1 and b >= 0, keep
    w_k <= z_k (w_0 + k b), with z_k = A^k. The step factor A = exp(L h) is at least 1, so the
    additive term b is dominated by b z_k and the bound closes."""
    with given(rA >= 1, rb >= 0, rw0 >= 0):
        return repeats(
            [(rw, rA * rw + rb), (rz, rA * rz), (rn, rn + 1)],
            start=[(rw, rw0), (rz, 1), (rn, 0)],
            keeps=[rw >= 0, rz >= 1, rw <= rz * (rw0 + rn * rb)],
        )


# A.1 route B: the interval-Picard fixed-point width. At the fixed point W = X_n + [0,h] F(W),
# so w(W) = w(X_n) + h w(F(W)) <= w(X_n) + h Lambda w(W), i.e. w(W) (1 - h Lambda) <= w(X_n).
# This is a linear recursion with NO truncation term; the only additive terms are rounding and
# the finite-iteration residual, both of which tend to 0. It proves r4 self-containedly.

fpw, fpw0, fphl = unknown("fpw"), unknown("fpw0"), unknown("fphl")


@theorem
def the_picard_step_widens_by_at_most_one_over_one_minus_the_step():
    """w (1 - hl) <= w0 with 0 <= hl <= 1/2 gives w <= w0 (1 + 2 hl). Since
    1/(1 - x) <= 1 + 2 x on [0, 1/2], the interval-Picard box around Phi_h(X_n) has width at
    most w(X_n)/(1 - h Lambda) <= (1 + 2 h Lambda) w(X_n)."""
    with given(fpw >= 0, fpw0 >= 0, fphl >= 0, fphl <= 1 / 2, fpw * (1 - fphl) <= fpw0):
        return show(fpw <= fpw0 * (1 + 2 * fphl))


@theorem
def the_picard_factor_is_at_most_one_plus_twice_the_step():
    """0 <= x <= 1/2 gives 1/(1 - x) <= 1 + 2 x, so the one-step width factor of route B is at
    most 1 + 2 h Lambda."""
    with given(fphl >= 0, fphl <= 1 / 2):
        return show(1 / (1 - fphl) <= 1 + 2 * fphl)


# A.2 route A: the corrected, guarded quadratic recursion of the mean-value / Taylor step.
# w_{k+1} <= (A + K h w_k) w_k + b - sl, with A = exp(hL)(1 + D h^{p+1}) the Jacobian factor,
# K h w the wrapping term (r2-g10 section 2 shows it is unavoidable), b = eps + C h^{p+1} the
# rounding plus truncation, and sl >= 0 slack. Under the guard w_k <= rho the step factor is at
# most E = A + K h rho, and the geometric closed form applies.

gw, gw0, gwb, grho = unknown("gw"), unknown("gw0"), unknown("gwb"), unknown("grho")
gQ, gR, gR1, gQN, gn, gN, gsl, gG, gE = (
    unknown("gQ"),
    unknown("gR"),
    unknown("gR1"),
    unknown("gQN"),
    unknown("gn"),
    unknown("gN"),
    unknown("gsl"),
    unknown("gG"),
    unknown("gE"),
)


@theorem
def the_guard_keeps_the_width_below_rho():
    """The keeps at step k -- w_k <= Q_k (w_0 + k b), Q_k <= QN, k <= N -- with
    QN (w_0 + N b) <= rho give w_k <= rho. So the guard is a consequence of the invariant and
    the a priori choice of parameters, not an extra assumption."""
    with given(
        gwb >= 0,
        gw0 >= 0,
        gQ >= 0,
        gn >= 0,
        gN >= 0,
        gn <= gN,
        gQ <= gQN,
        gw <= gQ * (gw0 + gn * gwb),
        gQN * (gw0 + gN * gwb) <= grho,
    ):
        return show(
            gw <= grho,
            using=[
                gQ * (gw0 + gn * gwb) <= gQ * (gw0 + gN * gwb),
                gQ * (gw0 + gN * gwb) <= gQN * (gw0 + gN * gwb),
            ],
        )


@theorem
def the_guard_bounds_the_step_factor():
    """w_k <= rho gives the step factor A + K h w_k <= A + K h rho =: E. This is the term in
    which the wrapping effect is controlled: the guard caps it."""
    gA, gK, gh = unknown("gA"), unknown("gK"), unknown("gh")
    with given(gK >= 0, gh >= 0, gw >= 0, gw <= grho, gE >= gA + gK * gh * grho):
        return show(gA + gK * gh * gw <= gE)


@theorem
def the_guarded_recursion_keeps_the_bound():
    """w' = (A + K h w) w + b - sl with 0 <= A + K h w <= E, 0 <= sl <= (A + K h w) w + b, for
    k < N: w_k <= Q_k (w_0 + k b), Q_k = E^k, Q_k <= QN = E^N. The keeps at step k give the
    guard w_k <= rho and the step factor G_k = A + K h w_k <= E (the two theorems above), so the
    induction order is not assumed; this is the corrected accumulation that replaces H-width."""
    with given(
        gwb >= 0,
        gw0 >= 0,
        grho >= 0,
        gE >= 1,
        gQN >= 1,
        gN >= 0,
        gQN * (gw0 + gN * gwb) <= grho,
    ):
        return repeats(
            [(gw, gG * gw + gwb - gsl), (gQ, gE * gQ), (gR, gR1), (gn, gn + 1)],
            start=[(gw, gw0), (gQ, 1), (gR, gQN), (gn, 0)],
            keeps=[
                gw >= 0,
                gQ >= 1,
                gR >= 1,
                gQ * gR == gQN,
                gn >= 0,
                gn <= gN,
                gQ <= gQN,
                gw <= gQ * (gw0 + gn * gwb),
            ],
            new=[gsl, gR1, gG],
            each=[
                gG >= 0,
                gG <= gE,
                gsl >= 0,
                gsl <= gG * gw + gwb,
                gn + 1 <= gN,
                gR1 >= 1,
                gE * gR1 == gR,
            ],
            example=[
                gwb == 0,
                gw0 == 0,
                grho == 0,
                gE == 1,
                gQN == 1,
                gN == 1,
                gw == 0,
                gQ == 1,
                gR == 1,
                gn == 0,
                gsl == 0,
                gR1 == 1,
                gG == 1,
            ],
        )


# A.3 the a posteriori width bound and the parameter choice.

hh, hp, Cw, Tw, Nn = unknown("hh"), unknown("hp"), unknown("Cw"), unknown("Tw"), unknown("Nn")
wN, zN, E, bN, w0 = unknown("wN"), unknown("zN"), unknown("E"), unknown("bN"), unknown("w0")


@theorem
def the_total_local_error_is_at_most_C_hp_T():
    """b = C h^{p+1} = C h h^p and N h <= T give N b <= C h^p T: the truncation error summed
    over the run is at most C h^p T."""
    with given(Cw >= 0, hh >= 0, hp >= 0, Tw >= 0, Nn >= 0, Nn * hh <= Tw):
        return show(Nn * (Cw * hh * hp) <= Cw * hp * Tw)


@theorem
def the_accumulated_width_is_at_most_the_factor_times_the_data():
    """w_N <= z_N (w_0 + N b), z_N <= E, N b <= C h^p T and E >= 0 give
    w_N <= E (w_0 + C h^p T). This is the width bound r4 is about, with the wrapping-effect
    factor E stated rather than hidden."""
    with given(E >= 0, w0 >= 0, bN >= 0, bN <= Cw * hp * Tw, wN <= E * (w0 + bN)):
        return show(wN <= E * (w0 + Cw * hp * Tw))


eps0, wadd, rho = unknown("eps0"), unknown("wadd"), unknown("rho")


@theorem
def the_width_can_be_made_at_most_rho():
    """E > 0, eps_0 <= rho/(2E) and w_add <= rho/(2E) give E (eps_0 + w_add) <= rho. With
    eps_0 the start-box / rounding width and w_add the truncation term, the precision and the
    order can be chosen to force the final width below any positive rho. This is a statement
    about the existence of parameters, not a runtime bound."""
    with (
        given(E > 0),
        given(rho >= 0, eps0 >= 0, eps0 <= rho / (2 * E), wadd >= 0, wadd <= rho / (2 * E)),
    ):
        return show(E * (eps0 + wadd) <= rho)


# A.4 the obstruction to the assignment's literal recurrence: a plain interval box has factor
# at least 1 + L T >= 1, so it never shrinks to zero width on its own. The additive term must
# fall to zero, and for the mean-value form the wrapping term K h w cannot be dropped.

bpP, bpn, bpa = unknown("bpP"), unknown("bpn"), unknown("bpa")


@theorem
def the_plain_factor_is_at_least_one_plus_the_linear_growth():
    """(1 + a)^n >= 1 + n a for a >= 0, n >= 0 (Bernoulli). With a = L h and n = N = T/h this
    is (1 + L h)^N >= 1 + L T >= 1: a plain interval box's width factor never falls below 1, so
    its width does not tend to 0 by itself. The additive terms (rounding, truncation, or the
    wrapping term) are what must be controlled; this is the reason the assignment's literal
    recurrence is not a fact about every method."""
    with given(bpa >= 0):
        return repeats(
            [(bpP, bpP * (1 + bpa)), (bpn, bpn + 1)],
            start=[(bpP, 1), (bpn, 0)],
            keeps=[bpn >= 0, bpP >= 1 + bpn * bpa],
        )


# ===== B. the tests CERT runs ===================================================================

# B.1 the sign tests on a non-crossing step.

g, glo, ghi = unknown("g"), unknown("glo"), unknown("ghi")


@theorem
def a_step_enclosure_above_zero_has_no_root():
    """g in [glo, ghi] with glo > 0 gives g > 0: the step is certified root-free."""
    with given(g >= glo, glo > 0):
        return show(g > 0)


@theorem
def a_step_enclosure_below_zero_has_no_root():
    """g in [glo, ghi] with ghi < 0 gives g < 0: the step is certified root-free."""
    with given(g <= ghi, ghi < 0):
        return show(g < 0)


ga, gb, c0, c1 = unknown("ga"), unknown("gb"), unknown("c0"), unknown("c1")


@theorem
def a_transversal_bracket_has_strictly_opposite_signs():
    """g(a) <= -c0 < 0 < c1 <= g(b): the bracket is non-degenerate. With transversality
    g' >= c > 0 on the step, the intermediate value theorem gives a root and the mean value
    theorem gives that it is unique and outward (sign - to +); those two calculus facts are
    named sorries of the interval-Newton leaf."""
    with given(c0 > 0, c1 > 0, ga <= -c0, gb >= c1):
        return show(ga < 0) and show(gb > 0)


# B.2 the interval-Newton algebra (r2-g10 T1, T2, T5): the operator contains the root, the
# intersection halves, and the width tends to zero.

nc, nts, nlo, nhi, nd, ns = (
    unknown("nc"),
    unknown("nts"),
    unknown("nlo"),
    unknown("nhi"),
    unknown("nd"),
    unknown("ns"),
)


@theorem
def the_interval_newton_operator_contains_the_root_right():
    """d = c - t* > 0, g(c) = s d with lo <= s <= hi: the low end c - g/lo is at most t* and the
    high end c - g/hi is at least t*, so t* lies in N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd > 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nlo <= t) and show(nc - gc / nhi >= t)


@theorem
def the_interval_newton_operator_contains_the_root_left():
    """d = c - t* < 0, g(c) = s d with lo <= s <= hi: the ends swap and again t* lies in N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd < 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nhi <= t) and show(nc - gc / nlo >= t)


nw, ncn = unknown("nw"), unknown("ncn")


@theorem
def the_interval_newton_width_halves_at_every_step():
    """w := w/2 and cn := 2 cn keep w * cn <= 1: after k steps the intersection N(X) cap X has
    width at most the initial width / 2^k. Only the intersection halves; N(X) alone can leave X
    (r2-g10 T2, counterexample g = t + 9 t^3)."""
    return repeats(
        [(nw, nw / 2), (ncn, 2 * ncn)],
        start=[(nw, 1), (ncn, 1)],
        keeps=[nw * ncn <= 1, ncn >= 1],
    )


neps = unknown("neps")


@theorem
def the_interval_newton_width_tends_to_zero():
    """A fixed width nw with nw * ncn <= 1 for each ncn, ncn = 2^k passing every number, is at most
    neps for every neps > 0 (Archimedes): the invariant forces the fixed width to be 0. This is the
    arithmetic behind T5; the convergence of the sequence w_k itself is the hand step T5 of
    r2-g10-textbook-interval-newton-crossing, not this lemma."""
    with given(neps > 0, nw >= 0):
        return for_each_n(
            ncn,
            nw <= neps,
            each=[nw * ncn <= 1],
            large=[neps * ncn - 1 >= 0],
            example=[ncn == 2, nw == 1 / 2, neps == 1],
        )


# ===== C. the step count is finite ==============================================================


@theorem
def the_count_of_steps_is_finite():
    """N h >= T and (N - 1) h < T give N < T/h + 1: the run has finitely many steps."""
    with given(hh > 0), given(Tw > 0, Nn * hh >= Tw, (Nn - 1) * hh < Tw):
        return show(Nn < Tw / hh + 1)


# ===== unshown steps (textbook ODE and interval analysis) =======================================


@theorem
def the_picard_inclusion_on_a_box():
    """Residual r3 of p1-certified-prefix (a separate leaf). If X + [0, h] f(B) is inside the
    convex box B, and f is Lipschitz with |Df| <= L on B, then from every start in X there is a
    unique solution on [0, h] and it stays in B. Banach fixed point on C([0, h], B) with a
    weighted norm; Schauder also suffices. Textbook; written out in the md, not read here. This
    is the floor step and the existence input of both width routes."""
    return sorry("the_picard_inclusion_on_a_box")


@theorem
def the_interval_extension_width_bound():
    """The natural interval extension F of a C^1 field satisfies w(F(W)) <= Lambda w(W) on the
    floor region W, with Lambda a finite Lipschitz constant of the expression there (bounded by
    the partial derivatives of f, which are finite since every gap is > d). Textbook interval
    analysis (Moore, Neumaier); quoted, not read. It is a fact about a named extension, unlike
    the previous pass's H-width, which was a made-up recurrence and is false for the plain
    mean-value form."""
    return sorry("the_interval_extension_width_bound")


@theorem
def the_interval_value_contains_the_range():
    """The natural interval extension of a continuous expression on a box contains its range.
    Textbook interval analysis (Moore, Neumaier); quoted, not read. Used for the sign tests and
    the enclosure of the section function."""
    return sorry("the_interval_value_contains_the_range")


@theorem
def the_interval_newton_isolates_the_root():
    """Under transversality (g' >= c > 0 on the step) and a strict bracket, interval Newton gives
    a unique root in a shrinking box (r2-g10-textbook-interval-newton-crossing T1, T2, T5).
    Textbook; not read here. Residual r6 of p1-certified-prefix."""
    return sorry("the_interval_newton_isolates_the_root")


@theorem
def the_corrected_taylor_step_recursion():
    """Route A, the one-step corrected recursion of the mean-value / Taylor step (r2-g10
    S2' and Theorem 4): w(S_h(X)) <= (exp(hL)(1 + D h^{p+1}) + K h w(X)) w(X) + eps + C
    h^{p+1}. The K h w wrapping term is necessary: r2-g10 section 2 gives an exact one-step
    counterexample (f = (sqrt(x^2+y^2), 0), box [3/4, 5/4]^2, h = 1/100) in which the plain
    recurrence w' <= exp(Lh) w + C h^{p+1} is false at every box width. Proved by hand in
    r2-g10-textbook-validated-enclosure-width section 3 (S0, S1, S3) with the standard
    interval-extension facts; not re-derived here."""
    return sorry("the_corrected_taylor_step_recursion")


@theorem
def the_taylor_remainder_decays_with_order():
    """The field is analytic on the compact floor region, so the flow's order-p Taylor remainder
    is bounded by C(p) h^{p+1} with C(p) <= K_0 / R_0^{p+1} (Cauchy estimates on a uniform disc
    of radius R_0 > 0), and C(p) h^{p+1} -> 0 as p -> infinity for 0 < h < R_0. Textbook
    (Lagrange remainder with Cauchy estimates); written out in the md, not read here. This is
    the step that repairs the previous pass's p-selection at fixed h."""
    return sorry("the_taylor_remainder_decays_with_order")


@theorem
def the_exponential_domination():
    """1 + x <= exp(x) for x >= 0, and exp(a)^N = exp(N a). Textbook; quoted, not read. Used
    only to turn the factor (1 + 2 h Lambda)^N into exp(2 Lambda T) and the guarded factor E^N
    into exp(Lam T)."""
    return sorry("the_exponential_domination")
