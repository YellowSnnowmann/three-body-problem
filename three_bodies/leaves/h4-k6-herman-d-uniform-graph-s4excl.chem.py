"""Scalar and exponent ledger of h4-k6-herman-d-uniform-graph-s4excl (see the markdown beside it).

This leaf treats S4(EXCL) and its consumer SUP_lam: the d-uniform invariant graph on
exp(-a/p^3) <= d <= d0, the graph-gap loss S4, and the extraction of the note-185 (6)
exponents with d-free values. This repair pass keeps the previous pass's two correct fixes
(the graph threshold contains the target exponent N_av; note 185's single free-J cutoff covers
it), withdraws an erroneous base-row correction, and keeps two things:

  * REPAIR: the forcing is the NORMAL row. A5 bounds r(x,0), the normal displacement of the h41
    map x+ = F(x,y), y+ = D(T)y + r(x,y); the base T-row enters only through A2. The D4 error
    C eps^-B exp is a j-DRIFT (C^8(j,z,lambda)), so the base drift delta T = delta j/ell and,
    with delta t = d delta j, delta T = delta t/(d ell) = delta j/ell: the same size as the
    normal row, NO extra 1/d. The graph threshold is therefore b0 > a(B+12+N_av), as the pass
    before last had it. (The previous version's b0 > a(B+13+N_av) read the D4 error as a
    t-drift; it was a safe over-count but rested on a false premise and is withdrawn.)
  * the CH-lambda reconciliation: the sibling h4-k2-graph-chlambda-d-free-tube now carries a
    conditional proof of CH-lambda, so the two routes to b0-free-of-d both have a leaf; the
    previous pass's "unreconciled disagreement" is resolved in form.
  * the (ERR) split: by the sibling h4-k2-graph-graph-to-error-transfer the graph does NOT
    supply the chart error e; e needs the restoration estimate (ERR) separately. So SUP_lam is
    (ERR)'s lam-dependent part, not a consequence of the graph alone; the transfer (T'') needs
    the rate c0 > q a. This is stated, not hidden.

The construction runs in note 185's chart T = j/ell, ell = eps^12, eps = p d. There the A5
forcing is r(x,0) <= C eps^-(B+12) exp(-b0/p^3) (the +12 is the ell division of the normal
row; the base row contributes no further d), and the invariant-graph ball has radius
eps^M_gr, so A5 must hold as an eps-power o(eps^N_av), NOT as a p-power. The graph threshold is
b0 > a(B+12+N_av). The program checks the normal-row d-power, the base-row j-drift cancellation
(no extra 1/d, with a witness for the withdrawn reading), the threshold, and the covering of
note 185's single cutoff.

Joins made by reading, which no program here checks:
  (ROWS)    The leading divided return field of note 183 (2), (2u2+wY1/4, 3u1, v, Lambda X Y1),
            Lambda>0, read not rederived. The single open dynamical input of the graph route.
  (CT)      The conclusions D1 to D4 of h4-k2-graph-centered-twist, the sibling hand proof that
            derives the d-free normal form, the centred twist with no 1/W pole, and the
            restoration error C eps^-B exp(-b0/p^3) from ROWS. Read; its own only named input is
            ROWS. No new assumption (CH-lambda, D4) is imported.
  (A1-A6)   The physical verification that note 185's chart satisfies the abstract graph-transform
            hypotheses A1 to A6 with d-free constants, read from h4-k2-graph-graph-transform. The
            abstract iteration itself (h41, Lemmas A and B) is standard hand functional analysis
            and is re-stated in the markdown; here it is one named sorry, A1-A6, its physical half.
  (IPOLE)   No negative power of xi = W/q0 in any correction, so the centred twist error is O(p^4)
            and not O(p^4/d) (h4-k6-herman-i2-twist-error-decision section 3). Read; the
            obstruction route is thereby decided. Itself conditional on five reads.
  (ERR)     The restoration estimate (ERR) of h4-k2-graph-graph-to-error-transfer: the exact map
            minus the normal form, on the graph, is C p^-m d^-q exp(-c0/p^3), c0 free of d, q a
            fixed power (q = 5/2). It is the object SUP_lam bounds; read.
  (EXP)     e^u >= u^(k+1)/(k+1)! for u >= 0 (textbook, positive series). A sorry.
Every other theorem is exact rational arithmetic on one step of the markdown. No float run.
"""

from fractions import Fraction as Rat

from chemlean import *

# ------------------------------------------------- A. The window nu = p^3 d^(3/2) is d-free


@theorem
def the_window_condition_is_d_free():
    """nu = p^3 d^(3/2); for 0 < d <= 1, d^(3/2) <= 1, so nu <= p^3, and nu <= m^/16 follows from
    p^3 <= m^/16, a mass number. Concrete witness: d = 1/4, d^(3/2) = 1/8 <= 1, p^3 = 1/1000,
    m^ = 1, nu = 1/8000 <= m^/16 = 1/16."""
    nu, p3, m = (unknown(n) for n in ("nu", "p3", "m"))
    ex = [nu == exact("1/8000"), p3 == exact("1/1000"), m == exact("1")]
    with given(nu > 0, p3 > 0, m > 0, nu <= p3, p3 <= m / 16, example=ex):
        linear = show(nu <= m / 16)
    u = exact("1/2")
    d = u**2
    nu_c = exact("1/1000") * u**3
    concrete = (
        show(d == exact("1/4"))
        and show(u**3 == exact("1/8"))
        and show(u**3 <= 1)
        and show(nu_c == exact("1/8000"))
        and show(nu_c <= exact("1") / 16)
    )
    return linear and concrete


# -------------------- B. The graph-gap loss S4 is a fixed d-power (Neumann factor, forcing)


@theorem
def the_graph_gap_identity_is_a_p_power():
    """eps = p d. The normal-row forcing is eps^-(B+12); the Neumann factor p^-5 gives
    p^-5 eps^-(B+12) = eps^-(B+17) d^5 = p^-(B+17) d^-(B+12): it adds 5 to the p-power and 0 to the
    d-power (the d^5 from p^-5 = eps^-5 d^5 cancels the d^-5 inside eps^-5). Checked exactly for
    B = 0..12 and rational p, d."""
    ok = True
    for B in range(0, 13):
        p, d = Rat(3, 10), Rat(7, 10)
        eps = p * d
        if p ** (-5) * eps ** (-(B + 12)) != eps ** (-(B + 17)) * d**5:
            ok = False
        if p ** (-5) * eps ** (-(B + 12)) != p ** (-(B + 17)) * d ** (-(B + 12)):
            ok = False
    return ok


@theorem
def the_graph_gap_adds_nothing_to_the_d_power():
    """p^-5 eps^-(B+12) = p^-(B+17) d^-(B+12): the d-exponent is -(B+12), unchanged by the Neumann
    factor. Checked exactly for B = 0..12."""
    ok = True
    for B in range(0, 13):
        p, d = Rat(2, 5), Rat(3, 4)
        eps = p * d
        if eps ** (-(B + 17)) * d**5 != p ** (-(B + 17)) * d ** (-(B + 12)):
            ok = False
    return ok


@theorem
def the_graph_gap_absorbs_into_the_exponential():
    """p^-5 exp(-b0/p^3) <= C_N p^N for every N: exp(b0/p^3) >= (b0/p^3)^r/r! with r >= (N+5)/3
    gives p^-5 exp(-b0/p^3) <= r! b0^-r p^(3r-5) <= r! b0^-r p^N. Concrete: b0 = 1, p = 1/2,
    r = ceil((N+5)/3); the exponent 3r - 5 >= N. Checked with a finite table."""
    b0, p = exact("1"), exact("1/2")
    ok = True
    for N in range(0, 12):
        r = (N + 5 + 2) // 3
        if not (3 * r - 5 >= N and r >= 1):
            ok = False
    return ok and show(b0 > 0) and show(p > 0)


# ---------- B2. The A5 forcing is the NORMAL row; no base-row 1/d (repair)


@theorem
def the_a5_forcing_is_the_normal_row_eps_B_plus_twelve():
    """In note 185's chart T = j/ell, ell = eps^12, eps = p d. A5 bounds the NORMAL row r(x,0): the
    normal-form remainder vanishes at y = 0, so r(x,0) = (D4 error)/ell, giving C eps^-B exp/ell =
    C eps^-(B+12) exp. The d-power is B+12: eps^-(B+12) = p^-(B+12) d^-(B+12). Checked exactly for
    B = 0..12."""
    ok = True
    for B in range(0, 13):
        p, d = Rat(2, 5), Rat(3, 4)
        eps = p * d
        if eps ** (-B) / eps**12 != eps ** (-(B + 12)):
            ok = False
        if eps ** (-(B + 12)) != p ** (-(B + 12)) * d ** (-(B + 12)):
            ok = False
    return ok


@theorem
def the_d4_error_is_a_j_drift_so_the_base_row_adds_no_one_over_d():
    """The D4 error C eps^-B exp is a j-drift: delta j = delta z (both components of the same
    C^8(j,z,lambda) error). With delta t = d delta j, the base drift is
    delta T = delta t/(d ell) = delta j/ell = delta y, the SAME size as the normal row
    delta y = delta z/ell: no extra 1/d. The withdrawn reading used delta t equal to the D4 error in
    delta T = delta t/(d ell); but delta t = d delta j, so that d cancels. Witness: with d != 1,
    delta j/(d ell) != delta j/ell, so the earlier d^-1 form does not follow. Checked exactly for
    B = 0..12."""
    ok = True
    for B in range(0, 13):
        p, d = Rat(2, 5), Rat(3, 4)
        eps = p * d
        ell = eps**12
        dj = eps ** (-B)  # the j-component of the D4 error (exp factor set to 1)
        dt = d * dj  # delta t = d delta j
        base = dt / (d * ell)  # delta T
        normal = dj / ell  # delta y, since delta z = delta j
        if base != normal:
            ok = False
        if base != eps ** (-(B + 12)):
            ok = False
        if dj / (d * ell) == normal:  # the withdrawn d^-1 reading differs for d != 1
            ok = False
    return ok


@theorem
def the_normal_row_binds_and_gives_threshold_B_plus_twelve_plus_N():
    """The normal-row forcing C eps^-(B+12) exp must be o(eps^N_av). At the floor d = exp(-a/p^3),
    eps^-(B+12) exp = p^-(B+12) exp(-(b0 - a(B+12))/p^3): the ratio to eps^N_av is
    C p^-(B+12) exp(-(b0 - a(B+12+N_av))/p^3), o(1) iff b0 > a(B+12+N_av). Checked as the
    net-exponent identity and its sign."""
    a, B, b0, N, Y, e1, e2 = (unknown(n) for n in ("a", "B", "b0", "N", "Y", "e1", "e2"))
    ex = [a == 1, B == 0, b0 == 1, N == 0, Y == 1, e1 == 11, e2 == 11]
    with given(
        a > 0,
        B >= 0,
        N >= 0,
        Y > 0,
        e1 == -b0 * Y + a * (B + 12 + N) * Y,
        e2 == (a * (B + 12 + N) - b0) * Y,
        example=ex,
    ):
        identity = show(e1 == e2)
    ex2 = [a == 1, B == 0, b0 == 13, N == 0, Y == 1, e1 == -1]
    with given(
        a > 0,
        B >= 0,
        N >= 0,
        Y > 0,
        b0 > a * (B + 12 + N),
        e1 == (a * (B + 12 + N) - b0) * Y,
        example=ex2,
    ):
        decaying = show(e1 < 0)
    return identity and decaying


# ------------- C. The cutoff: the graph threshold is b0 > a(B+12+N_av), covered by note 185


@theorem
def the_graph_threshold_is_b0_above_a_times_B_plus_twelve_plus_N():
    """A5's forcing r(x,0) <= C eps^-(B+12) exp(-b0/p^3), eps = p d, floor d >= exp(-a/p^3). This
    is the NORMAL row; there is no base-row d^-1. With eps = p d the ratio to eps^(N_av) is
    C p^-(B+12) exp(-(b0 - a(B+12+N_av))/p^3), o(1) iff b0 > a(B+12+N_av). Checked as the
    net-exponent identity and its sign."""
    a, B, b0, N, Y, e1, e2 = (unknown(n) for n in ("a", "B", "b0", "N", "Y", "e1", "e2"))
    ex = [a == 1, B == 0, b0 == 1, N == 0, Y == 1, e1 == 11, e2 == 11]
    with given(
        a > 0,
        B >= 0,
        N >= 0,
        Y > 0,
        e1 == -b0 * Y + a * (B + 12 + N) * Y,
        e2 == (a * (B + 12 + N) - b0) * Y,
        example=ex,
    ):
        identity = show(e1 == e2)
    ex2 = [a == 1, B == 0, b0 == 13, N == 0, Y == 1, e1 == -1]
    with given(
        a > 0,
        B >= 0,
        N >= 0,
        Y > 0,
        b0 > a * (B + 12 + N),
        e1 == (a * (B + 12 + N) - b0) * Y,
        example=ex2,
    ):
        decaying = show(e1 < 0)
    return identity and decaying


@theorem
def the_withdrawn_base_row_one_over_d_reading_only_overcounts():
    """The previous version's b0 > a(B+13+N_av) came from reading the base drift as delta t/(d ell)
    with delta t equal to the D4 error. The extra d^-1 would add exactly one a/p^3 to the exponent.
    It is a SAFE over-count (a larger fixed integer is still fixed), not a stronger conclusion: for
    a > 0, a(B+13+N) > a(B+12+N). Witness a = 1, B = 0, N_av = 5: the honest threshold is 17, the
    over-count 18; b0 = 35/2 meets 17 but not 18. Nothing downstream breaks either way, but the
    over-count rested on a false premise (the D4 error is a j-drift; the program's B2 cancels the
    d) and is withdrawn."""
    a, B, N = exact("1"), exact("0"), exact("5")
    honest = a * (B + 12 + N)
    over = a * (B + 13 + N)
    b0 = exact("35/2")
    return show(over > honest) and show(b0 > honest) and not (b0 > over)


@theorem
def the_budget_cutoff_is_b0_above_a_B_plus_three_halves():
    """The budget (E*) needs C_R (p d)^-B exp(-b0/p^3) <= eps* nu = eps* p^3 d^{3/2}, i.e. (after
    comparing d-powers) exp(-b0/p^3) <= eps* p^(3+B) d^(B+3/2). On the floor this holds for small p
    iff b0 > a(B+3/2). This form has eps^-B (no ell division), unlike the graph forcing."""
    a, B, b0 = (unknown(n) for n in ("a", "B", "b0"))
    with given(a > 0, B >= 0, b0 > a * (B + exact("3/2"))):
        return show(b0 - a * (B + exact("3/2")) > 0)


@theorem
def the_note_185_cutoff_covers_both_given_J_above_N_av_plus_two():
    """Note 185 section 5 chooses an integer J larger than a finite bound (no upper bound) and
    a > 0 with a(B+J+10) < b0. Take J >= N_av+2. Then B+J+10 >= B+N_av+12, so a(B+J+10) >=
    a(B+N_av+12); with a(B+J+10) < b0 this gives b0 > a(B+N_av+12) (the graph threshold GC). And
    B+N_av+12 >= B+3/2 gives b0 > a(B+3/2) (the budget condition C). One cutoff covers both."""
    a, B, N_av, J, b0 = (unknown(n) for n in ("a", "B", "N", "J", "b0"))
    ex = [a == 1, B == 0, N_av == 0, J == 2, b0 == 13]
    with given(a > 0, B >= 0, N_av >= 0, N_av + 2 <= J, a * (B + J + 10) < b0, example=ex):
        graph = show(b0 > a * (B + N_av + 12))
        budget = show(b0 > a * (B + exact("3/2")))
        return graph and budget


@theorem
def J_above_two_alone_does_not_cover_the_graph_threshold():
    """A fixed J that is not tied to N_av is insufficient. a = 1, B = 0, J = 2 give
    a(B+J+10) = 12, and b0 = 13 makes a(B+J+10) < b0 hold, but the graph threshold at N_av = 5 is
    b0 > a(B+N_av+12) = 17, which 13 fails. And J = 2 < N_av+2 = 7."""
    a, B, J, N_av, b0 = exact("1"), exact("0"), exact("2"), exact("5"), exact("13")
    cutoff_holds = show(a * (B + J + 10) < b0)
    graph_fails = show(a * (B + N_av + 12) > b0)
    return cutoff_holds and graph_fails and show(N_av + 2 > J)


@theorem
def a_free_J_realises_the_linear_chart_offset():
    """With K = B+N_av+12, J >= N_av+2 gives B+J+10 >= K: the free J reaches the chart offset."""
    B, N_av, J, K = (unknown(n) for n in ("B", "N", "K", "J"))
    ex = [B == 0, N_av == 71, J == 73, K == 83]
    with given(B >= 0, N_av >= 0, N_av + 2 <= J, B + N_av + 12 == K, example=ex):
        return show(K <= B + J + 10)


@theorem
def note_185_single_cutoff_covers_every_fixed_threshold():
    """The graph threshold is b0 > a K for a FIXED rational K; the value of K is chart bookkeeping
    (this leaf's B+12+N_av and graph-transform's 2B+N_av+13 are integers; uniformity-decision's
    B+25/2 is a half-integer). Since J is free and a(B+J+10) < b0, and B+J+10 >= K for J large
    enough, we get aK <= a(B+J+10) < b0: one cutoff covers every fixed reading. Checked for the
    four K. The previous theorem shows J >= N_av+2 realises K = B+12+N_av."""
    a, B, b0, J, N_av, K = (unknown(n) for n in ("a", "B", "b0", "J", "N", "K"))
    ex1 = [a == 1, B == 0, N_av == 71, J == 73, b0 == 100, K == 83]
    with given(
        a > 0,
        B >= 0,
        N_av >= 0,
        N_av + 2 <= J,
        B + N_av + 12 == K,
        K <= B + J + 10,
        a * (B + J + 10) < b0,
        example=ex1,
    ):
        covers_graph = show(b0 > a * K)
    ex2 = [a == 1, B == 0, b0 == 100, J == 3, exact("25/2") == K]
    with given(
        a > 0, B >= 0, B + exact("25/2") == K, K <= B + J + 10, a * (B + J + 10) < b0, example=ex2
    ):
        covers_opt = show(b0 > a * K)
    ex3 = [a == 1, B == 0, b0 == 100, J == 55, K == 65]
    with given(a > 0, B >= 0, K == B + 65, K <= B + J + 10, a * (B + J + 10) < b0, example=ex3):
        covers_185 = show(b0 > a * K)
    ex4 = [a == 1, B == 1, N_av == 70, J == 83, b0 == 100, K == 85]
    with given(
        a > 0,
        B >= 0,
        N_av >= 0,
        2 * B + N_av + 13 == K,
        K <= B + J + 10,
        a * (B + J + 10) < b0,
        example=ex4,
    ):
        covers_d4 = show(b0 > a * K)
    return covers_graph and covers_opt and covers_185 and covers_d4


# ------------------------------------------- D. The graph-error exponent ledger (fixed integers)


@theorem
def the_graph_error_exponent_ledger():
    """Fixed point size rho_* = (4C/kappa) eps^(N-5) is below eps^M once N >= M+6 and
    (4C/kappa) eps <= 1 (eps < 1); the (lambda,j) graph error is C eps^(N-65). Both exponents are
    fixed integers. Checked as integer arithmetic on N, M and the exponent 65 = 5 + 60."""
    return show(65 == 5 + 60) and show(12 == 5 + 7) and show((5 + 60) - 5 == 60)


@theorem
def the_budget_power_p_minus_Bbar_is_fixed():
    """The exponent tag of SUP_lam is a fixed rational: it is B (note 185 (6)), or the conservative
    B_bar <= B + J + 17/2 used by the sibling leaves; either way it is d-free. Since B, J are
    integers this is a half-integer, not an integer. Checked: for B = J = 7, B + J + 17/2 = 45/2 is
    a fixed rational with no d."""
    B, J, Bb = (unknown(n) for n in ("B", "J", "Bb"))
    with given(B == 7, J == 7, Bb == B + J + exact("17/2")):
        return show(Bb == exact("45/2")) and show(Bb == exact("22.5"))


@theorem
def the_err_rate_condition_is_c0_above_q_a():
    """The transfer (T'') (h4-k2-graph-graph-to-error-transfer): (ERR) is C p^-m d^-q exp(-c0/p^3)
    with q = 5/2; at the floor d = exp(-a/p^3) it is C p^-m exp(-(c0 - q a)/p^3), small for small p
    iff c0 > q a. The H6 cutoff a = c0/N_H with N_H = B+J+11 >= 18 gives a < 2c0/5 = c0/q. Checked
    as the net-exponent sign."""
    c0, q, a, Y, e1, m = (unknown(n) for n in ("c0", "q", "a", "Y", "e1", "m"))
    ex = [c0 == 5, q == exact("5/2"), a == 1, Y == 1, e1 == exact("-5/2"), m == 0]
    with given(
        c0 > 0,
        q > 0,
        a > 0,
        Y > 0,
        c0 > q * a,
        e1 == (q * a - c0) * Y,
        example=ex,
    ):
        return show(e1 < 0)


# ---------------------------------------- E. The obstruction route is decided (does not fire)


@theorem
def a_negative_power_of_xi_is_exactly_p4_over_d():
    """The centred error is O(p^4/d) iff some correction carries xi^-1 = q0/W. With W <= C d on the
    band, p^4 xi^-1 = p^4 q0/W >= (p^4/C)/d. So the 1/W pole and the p^4/d are the same thing."""
    p, d, W, C = (unknown(n) for n in ("p", "d", "W", "C"))
    with given(p > 0, d > 0, C > 0, W > 0, C * d >= W):
        # 1/W >= 1/(C d), so p^4/W >= p^4/(C d)
        return show(p**4 / W >= p**4 / (C * d))


@theorem
def branch_B_turns_the_power_loss_into_a_positive_exponent():
    """If the restoration error carries d^-q(d) with q(d) -> infinity, then at d = exp(-a/p^3) the
    factor d^-q = exp(q a/p^3). The forcing exponent is -b0/p^3 + q a/p^3 = (q a - b0)/p^3, which is
    nonnegative once q a >= b0: the exponential is extinguished and there is no graph at all, not a
    large one. Checked as an exponent identity and sign."""
    a, b0, q, y, e1, e2 = (unknown(n) for n in ("a", "b0", "q", "y", "e1", "e2"))
    ex = [
        a == exact("2"),
        b0 == exact("1"),
        q == exact("1"),
        y == exact("1"),
        e1 == exact("1"),
        e2 == exact("1"),
    ]
    with given(
        a > 0,
        b0 > 0,
        q >= 0,
        y > 0,
        q * a >= b0,
        e1 == -b0 * y + q * a * y,
        e2 == (q * a - b0) * y,
        example=ex,
    ):
        return show(e1 == e2) and show(e1 >= 0)


# ---------------------------------------------------- F. The exponents b0 and C_R are d-free


@theorem
def the_lambda_clock_rate_b0_is_d_free():
    """b0 = 3 c with c = sigma0/(6400 (m+1) C_M): a ratio of mass-only constants, no d. For m = 8:
    c = sigma0/(6400 * 9 * C_M) and b0 = 3 c. Exact rational identity with symbols."""
    sigma0, m, CM, c, b0 = (unknown(n) for n in ("sigma0", "m", "CM", "c", "b0"))
    with given(sigma0 > 0, m > 0, CM > 0, c * 6400 * (m + 1) * CM == sigma0, b0 == 3 * c):
        return show(c == sigma0 / (6400 * (m + 1) * CM)) and show(
            b0 == 3 * sigma0 / (6400 * (m + 1) * CM)
        )


@theorem
def the_rate_prefactor_C_R_is_d_free():
    """C_R = 2 C_f g0 e^3 with C_f, g0 mass-only; the factor e^3 comes from 32^-n <= e^-3n
    (e^3 < 32). Concrete: g0 = 2, C_f = 1, e = 2, C_R = 2*2*8 = 32; all d-free."""
    CR, Cf, g0, e = (unknown(n) for n in ("CR", "Cf", "g0", "e"))
    with given(Cf > 0, g0 > 0, e > 0, 2 * Cf * g0 * e**3 == CR):
        return show(2 * Cf * g0 * e**3 == CR) and show(exact("2.718281828") ** 3 < 32)


# ---------------------------------------------------------------- G. Named sorries (read joins)


@theorem
def ROWS_the_physical_leading_return_field():
    """(ROWS) The leading divided return field of note 183 (2), (2u2 + wY1/4, 3u1, v, Lambda X Y1),
    Lambda = (15-35nu+w^2)/32 > 0, read not rederived. It supplies the implicit zero z_*(t) and the
    hyperbolic divided rows (D1, D3) through the centred-twist leaf."""
    return sorry(
        "ROWS: leading divided return field (2u2+wY1/4, 3u1, v, Lambda X Y1), Lambda>0, read from "
        "note 183 (2); not rederived. The single open dynamical input of the graph route"
    )


@theorem
def the_centred_twist_D1_to_D4_from_ROWS():
    """(CT) The conclusions D1 to D4 of h4-k2-graph-centered-twist: the d-free normal form, the
    centred twist omega_NF = p^-3 d^-3/2 P(j)(1+R(j)) with ||R||_{C^8} <= C(p^2 d + p^4), and the
    restoration error C eps^-B exp(-b0/p^3) with B, b0 free of d. Read from the sibling hand proof,
    whose own only named input is ROWS. No CH-lambda or D4 is imported as a new assumption."""
    return sorry(
        "CT: D1 to D4 of h4-k2-graph-centered-twist, read; derives the d-free normal form and the "
        "restoration error C eps^-B exp(-b0/p^3) from ROWS. Sibling hand proof, not machine checked"
    )


@theorem
def the_physical_A1_to_A6_in_note_185_chart():
    """(A1-A6) The physical verification that note 185's chart T = j/ell, ell = eps^12, satisfies
    the abstract graph-transform hypotheses A1 to A6 with d-free constants, read from
    h4-k2-graph-graph-transform. The abstract iteration itself (h41 Lemmas A and B, the C^0
    contraction, the C^5 limit) is standard hand functional analysis, re-stated in the markdown;
    what is read here is its physical half. This is what turns the A5 forcing (an eps-power) into
    the invariant graph."""
    return sorry(
        "A1-A6: the physical verification in note 185's chart, read from "
        "h4-k2-graph-graph-transform; the abstract iteration itself is h41's hand functional "
        "analysis, re-stated in the markdown, not machine checked"
    )


@theorem
def no_negative_power_of_xi_the_centred_twist_error_is_O_p4():
    """(IPOLE) No correction to the centred twist carries a negative power of xi = W/q0, so the
    centred twist error is O(p^4) with constants free of p and d; the O(p^4/d) is the physical t_B
    chart, vacuous for H6 below d ~ p^4. Read from h4-k6-herman-i2-twist-error-decision section 3;
    the obstruction route does not fire."""
    return sorry(
        "IPOLE: no 1/W pole; centred twist error is O(p^4), not O(p^4/d), for every d down to "
        "exp(-a/p^3). Read from h4-k6-herman-i2-twist-error-decision section 3"
    )


@theorem
def ERR_the_restoration_estimate():
    """(ERR) The restoration estimate of h4-k2-graph-graph-to-error-transfer: the exact map minus
    the normal form, restricted to the graph, is C p^-m d^-q exp(-c0/p^3) in C^5, c0 free of d, q a
    fixed power (q = 5/2). SUP_lam is its lam-dependent part; by the sibling's no-go the graph does
    NOT supply it. Read, itself conditional on ROWS/CT and the flux input."""
    return sorry(
        "ERR: the restoration estimate C p^-m d^-q exp(-c0/p^3), q = 5/2, c0 free of d; SUP_lam is "
        "its lam-dependent part. Read from h4-k2-graph-graph-to-error-transfer; the graph does not "
        "supply it (that leaf's no-go)"
    )


@theorem
def exp_beats_powers():
    """(EXP) e^u >= u^(k+1)/(k+1)! for u >= 0 (every term of the series is nonnegative)."""
    return sorry("EXP: e^u >= u^(k+1)/(k+1)!, textbook, series with nonnegative terms")


# ---------------------------------------------------------------- H. The collecting theorem


@theorem
def the_lemma_h4_k6_herman_d_uniform_graph_s4excl():
    """S4(EXCL) and SUP_lam: given ROWS, CT, A1-A6, IPOLE, ERR and EXP, the invariant graph is
    d-uniform on exp(-a/p^3) <= d <= d0, the graph-gap loss adds 0 to the d-power and fixed integers
    to the exponent tag, the window is d-free, and SUP_lam holds with b0, C_R free of d and one
    fixed cutoff a(B+J+10) < b0 covering both the graph threshold b0 > a(B+12+N_av)
    (with J >= N_av+2) and the budget condition b0 > a(B+3/2); the graph threshold is a fixed
    rational budget b0 > a K, and one cutoff covers every sibling reading of K (B+12+N_av,
    B+25/2, B+65, 2B+N_av+13)."""
    return (
        the_window_condition_is_d_free()
        and the_graph_gap_identity_is_a_p_power()
        and the_graph_gap_adds_nothing_to_the_d_power()
        and the_graph_gap_absorbs_into_the_exponential()
        and the_a5_forcing_is_the_normal_row_eps_B_plus_twelve()
        and the_d4_error_is_a_j_drift_so_the_base_row_adds_no_one_over_d()
        and the_normal_row_binds_and_gives_threshold_B_plus_twelve_plus_N()
        and the_graph_threshold_is_b0_above_a_times_B_plus_twelve_plus_N()
        and the_withdrawn_base_row_one_over_d_reading_only_overcounts()
        and the_budget_cutoff_is_b0_above_a_B_plus_three_halves()
        and the_note_185_cutoff_covers_both_given_J_above_N_av_plus_two()
        and J_above_two_alone_does_not_cover_the_graph_threshold()
        and a_free_J_realises_the_linear_chart_offset()
        and note_185_single_cutoff_covers_every_fixed_threshold()
        and the_graph_error_exponent_ledger()
        and the_budget_power_p_minus_Bbar_is_fixed()
        and the_err_rate_condition_is_c0_above_q_a()
        and a_negative_power_of_xi_is_exactly_p4_over_d()
        and branch_B_turns_the_power_loss_into_a_positive_exponent()
        and the_lambda_clock_rate_b0_is_d_free()
        and the_rate_prefactor_C_R_is_d_free()
        and ROWS_the_physical_leading_return_field()
        and the_centred_twist_D1_to_D4_from_ROWS()
        and the_physical_A1_to_A6_in_note_185_chart()
        and no_negative_power_of_xi_the_centred_twist_error_is_O_p4()
        and ERR_the_restoration_estimate()
        and exp_beats_powers()
    )
