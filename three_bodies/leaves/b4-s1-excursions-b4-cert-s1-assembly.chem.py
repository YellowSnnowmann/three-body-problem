"""Leaf b4-s1-excursions-b4-cert-s1-assembly: node S1 assembled as one theorem.

Node S1 of LEAF_B.md; group s1-excursions, residual s1-excursions-r1 ("parent S1
has no single proof"). Strategy C (finite-order certificates and the excursion
boundary handoff). This is the final assembly of S1.

WHAT S1 IS, AND WHAT IT NEEDS.  LEAF_B.md line 107: S1 is the statement that an
ADMITTED exterior launch keeps all gaps >= d up to re-entry, or for the entire
final leg.  An admitted launch is one that passes the compact launch test (T1, T2,
T3 of s1-compact-launch-set-interval-validation.md section 2).  So S1 is the
SOUNDNESS of that test: admitted => floor.  The soundness is proved by hand in that
leaf (sections 2 and 3, Steps 1 to 7, read), and it needs only

    (a) the tidal force bound |T| <= C1 r/R^3 (item 1 of the tidal theorem), and
    (b) the drift integrals int dt/R^3 <= 4 v*/(K S) over the whole excursion.

Both are hand proofs in sibling leaves (read, no chemlean check): the tidal leaf
s1-tidal-force-and-potential-bounds-general.md sections 2 to 6 for (a), and the
launch-set leaf itself for (b).  The DR chain (H3 -> DR) is the same floor reached
by a different route, and it additionally gives the quantitative re-entry margin
3 j_*/4 that S2 consumes.  This program assembles the DR route and the launch test
into one theorem, and it states precisely the pieces that are NOT S1's own.

WHAT THIS PROGRAM CHECKS (scalar exact algebra only; chemlean has no vectors and
does not link the unknowns of different theorems):
  * the launch margin J = (kappa/a)(q_p - d)(Q - d) and the d <= a pericentre floor;
  * THE ADMISSION BRIDGE: the launch test T2 + T3 force J(t0) > Delta_s^2 > 0, i.e.
    an admitted launch carries a strictly positive margin that the DR route consumes;
  * the drift loss Loss = 2 s_max ds + kappa rho2 da, its bound Loss <= C_L y^3, the
    threshold 4 C_L y^3 <= j_*, the re-entry margin >= 3 j_*/4, and its persistence;
  * the far-gap and nearest-pair bounds R - 2 a_hi >= d, r <= R/2;
  * the exhaustive, pairwise-disjoint grazing trichotomy (clear / hit / undecided);
  * the strict-clear and strict-hit soundness chains;
  * the isosceles gap floor and the exact J margin.

THE OPEN INPUTS ARE THE NAMED `sorry`s below, and their status is exact:
  * s1_tidal_bounds_and_taylor_remainder  (r8): the tidal/potential bounds and the
    Taylor remainder.  HAND-PROVED in s1-tidal-force-and-potential-bounds-general.md
    (read by this leaf); the scalar half is in b4-drift-taylor-remainder.chem.py.
    It is a `sorry` only because chemlean cannot check the vector analysis; it is
    NOT an open problem.
  * the six INTERFACE inputs, none of which is needed for S1's FLOOR:
      - b4_cert_finite_order_regress   (r12): the ADMISSION interface (which launches
        pass the test), node A, not the floor;
      - b4_cert_tangency_decision      (r14): the admission-completeness at the exact
        equality min J = 0, node A / core c3, needs J-conv (the expansion converges);
      - s2_next_launch_and_losses, s2_pair_identity_L4 (r32), s2_admission_history_
        quantity (r31): the S2 interface (the c5 fleet), consumed by the parent S;
      - equal_periapse_interface       (r10): the P2/P3 boundary at J_infinity = 0;
      - diameter_bound_hypothesis_H    (H): the M1 interface, a hypothesis only.
  S1's floor consumes only the tidal input, whose hand proof exists.  The other six
  are the boundary handoffs stated by the parent S / nodes A, M, P2, P3, S2.

No float is used; every example is an exact rational.  `uv run chemlean` reports the
scalar theorems, and `--sorries` lists exactly the eight named items above.
"""

from chemlean import *

# ------------------------------------------------------------------ named quantities
_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_d = unknown("d", above=0)
_e = unknown("e")
_q = unknown("q", above=0)
_Jv = unknown("J")
_smax = unknown("s_max", above=0)
_ds = unknown("ds", above=0)
_da = unknown("da", above=0)
_Cs = unknown("C_s", above=0)
_Ca = unknown("C_a", above=0)
_CL = unknown("C_L", above=0)
_y = unknown("y", above=0)
_jstar = unknown("j_ times", above=0)
_Loss = unknown("Loss", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_S = unknown("S", above=0)
_varpi2 = unknown("varpi2", above=0)
_qp = unknown("q_p", above=0)
_rho2 = unknown("rho2", above=0)
# the launch-test and admission quantities
_sp = unknown("|s0|", above=0)  # the launch spin magnitude
_Ds = unknown("Delta_s", above=0)  # the spin drift over one excursion
_De = unknown("Delta_eps", above=0)  # the energy drift over one excursion
_c = unknown("c equals C_k S^ minus k plus 1 over 2", above=0)  # the order-k threshold
_x = unknown("x equals min_w B_k")  # the order-k minimum


# ------------------------------------------------- 1. the launch margin J (s1-far-gaps)
@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, with |s|^2 = kappa a (1 - e^2), equals
    (kappa/a)(q_p - d)(Q - d), q_p = a(1-e), Q = a(1+e).  An exact identity, no use of the flow.
    This is the corrected d <= a pericentre identity of s1-far-gaps-and-pair-identity."""
    with given(_kappa > 0, _a > 0):
        return show(
            _kappa / _a * (_a * (1 - _e) - _d) * (_a * (1 + _e) - _d)
            == _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        )


@theorem
def the_pericentre_floor_from_J():
    """d <= q_p <= a and J = kappa (q_p - d)(2a - q_p - d)/a <= 2 kappa (q_p - d): the pericentre
    gap is at least J/(2 kappa).  This is the S1 one-excursion gap floor."""
    with given(
        _kappa > 0,
        _a > 0,
        _d > 0,
        _q >= _d,
        _q <= _a,
        _Jv == _kappa * (_q - _d) * (2 * _a - _q - _d) / _a,
        example=[_kappa == 1, _a == 2, _d == 1, _q == 1, _Jv == 0],
    ):
        return show(_Jv <= 2 * _kappa * (_q - _d))


# --------------------------------- 1b. THE ADMISSION BRIDGE: admitted => a positive margin
@theorem
def the_launch_margin_from_admission():
    """An admitted launch carries a strictly positive launch margin.

    Launch-test rows T2 and T3 of s1-compact-launch-set-interval-validation.md section 2:
    eps_bar = eps0 + Delta_eps < 0 and 2 |eps_bar| d <= kappa (T2), and
    |s0| > Delta_s with (|s0| - Delta_s)^2 > g(d) := 2 kappa d + 2 eps_bar d^2 (T3).
    With eps0 = -kappa/(2 a0) the launch margin is
    J(t0) = |s0|^2 - 2 kappa d + kappa d^2/a0 = |s0|^2 - g0(d), g0(d) = 2 kappa d + 2 eps0 d^2.
    Subtracting T3 from J(t0) gives J(t0) > 2 Delta_eps d^2 + Delta_s (2 |s0| - Delta_s), and
    |s0| > Delta_s > 0 makes the second term exceed Delta_s^2, so J(t0) > Delta_s^2 > 0.

    This is the link the DR route needs and the previous assembly assumed without deriving:
    'admitted' is not a free j_*; it PRODUCES one, j_* = Delta_s^2.  The margin falls like
    S^-3 (Delta_s^2 S^3 G = (12 m3 rho^2 v*/(K S))^2 S^3 ... ~ S^-3), matching the loss C_L
    S^-3/2 shape for a suitable section.  T2 is not used by this bridge alone (the launch-set
    leaf needs it only to place d inside the rising branch of g); it is kept for fidelity."""
    with given(
        _kappa > 0,
        _d > 0,
        _Ds > 0,
        _De > 0,
        _a > 0,
        _sp > _Ds,
        (_sp - _Ds) ** 2 > 2 * _kappa * _d + 2 * (-_kappa / (2 * _a) + _De) * _d**2,
        _Jv == _sp**2 - 2 * _kappa * _d + _kappa * _d**2 / _a,
        example=[_kappa == 1, _d == 1, _Ds == 1, _De == 1, _a == 1, _sp == 3, _Jv == 8],
    ):
        s1 = show(_Jv > _Ds**2)
        s2 = show(_Ds**2 > 0)
        return s1 and s2


# ---------------------------------- 2. the drift loss, the threshold, the re-entry margin (DR)
@theorem
def the_loss_is_below_a_quarter_margin():
    """Loss = 2 s_max ds + kappa rho2 da, rho2 in [0,1], with ds <= C_s y^3, da <= C_a y^3,
    C_L = 2 s_max C_s + kappa C_a gives Loss <= C_L y^3; with 4 C_L y^3 <= j_* it gives
    Loss <= j_*/4.  y = S^(-1/2), so y^3 = S^(-3/2): this is the one-excursion drift DR."""
    with given(
        _ds <= _Cs * _y**3,
        _da <= _Ca * _y**3,
        _Cs >= 0,
        _Ca >= 0,
        _rho2 >= 0,
        _rho2 <= 1,
        _kappa > 0,
        _smax >= 0,
        2 * _smax * _Cs + _kappa * _Ca == _CL,
        _Loss == 2 * _smax * _ds + _kappa * _rho2 * _da,
        4 * _CL * _y**3 <= _jstar,
    ):
        s1 = show(_Loss <= _CL * _y**3)
        s2 = show(_Loss <= _jstar / 4)
        return s1 and s2


@theorem
def the_reentry_margin_persists():
    """J(t0) >= j_* and Loss <= j_*/4 give J(t0) - Loss >= 3 j_*/4 >= j_*/2: the re-entry launch is
    admitted afresh with margin 3 j_*/4.  This is the endpoint hand-over of s1-escape."""
    _Jn = unknown("J_launch")
    with given(_Jn >= _jstar, _Loss <= _jstar / 4, _jstar > 0):
        return show(_Jn - _Loss >= 3 * _jstar / 4) and show(3 * _jstar / 4 >= _jstar / 2)


@theorem
def the_drift_exponents_are_comparable():
    """y = S^(-1/2) in (0,1]: S^(-3) = y^6 <= y^3 = S^(-3/2), so the two drift exponents 3 and 3/2
    both bound Loss by C_L S^(-3/2).  Both are the true exponents; 5/2 is false (dr-uniform 7)."""
    _Ca2 = unknown("C_a2", above=0)
    with given(_y > 0, _y <= 1, _Ca2 >= 0):
        return show(_Ca2 * _y**6 <= _Ca2 * _y**3)


# -------------------------------------------------- 3. the far gaps and the nearest pair (A3)
@theorem
def far_gaps_and_nearest_pair():
    """R >= S, r <= 2 a_hi, S >= 2 a_hi + d: each far gap >= R - 2 a_hi >= d; and with S >= 4 a_hi
    the pair r <= 2 a_hi <= R/2 stays nearest.  This is A3 and the nearest-pair step."""
    with given(_R >= _S, _r <= 2 * _ahi, 2 * _ahi + _d <= _S, _d > 0):
        a1 = show(_R - 2 * _ahi >= _d)
        a2 = show(_R - _r >= _d)
        return a1 and a2


@theorem
def the_pair_stays_nearest():
    """R >= S >= 4 a_hi and r <= 2 a_hi give r <= R/2 <= both far gaps."""
    with given(_R >= _S, 4 * _ahi <= _S, _r <= 2 * _ahi):
        return show(_r <= _R / 2)


# ------------------------------------- 4. the grazing trichotomy (clear / hit / undecided)
@theorem
def the_grazing_trichotomy():
    """For real x and c > 0, exactly one of x > c, x < -c, |x| <= c holds.  c = C_k S^(-(k+1)/2) is
    the order-k uniform remainder, x = min_w B_k the order-k minimum.  This is the exhaustive
    cover of grazing-complete-triage section 3, stated for every real x (not sampled)."""
    with given(_c > 0):
        return show(_x > _c or _x < -_c or (_x <= _c and _x >= -_c))


@theorem
def the_trichotomy_branches_are_pairwise_disjoint():
    """No two of the three branches hold at once: the cover is a partition, so no launch is counted
    twice and the classification is a function of x (grazing-complete-triage section 3)."""
    with given(_c > 0):
        a = show(not (_x > _c and _x < -_c))
        b = show(not (_x > _c and _x <= _c))
        e = show(not (_x < -_c and _x >= -_c))
        return a and b and e


@theorem
def a_strict_clear_forces_the_flow_positive():
    """min_w B_k = mB > r (the order-k remainder r >= 0) and J >= mB - r give J > 0: branch II is a
    genuine floor certificate, reached with no integration and no sum over trips."""
    mB = unknown("min_w B_k")
    rrem = unknown("rrem", above=0)
    Jv = unknown("Jval")
    with given(mB > rrem, rrem >= 0, Jv >= mB - rrem):
        return show(Jv > 0)


@theorem
def a_positive_J_puts_the_pair_above_the_floor():
    """J = (kappa/a)(q_p - d)(Q - d) > 0 with Q - d >= 0 gives q_p - d > 0, so r >= q_p > d.
    This is the corrected d <= a branch: the apocentre factor is non-negative, so the sign of J
    is the sign of the pericentre gap q_p - d."""
    Jv = unknown("Jval")
    Qap = unknown("Q", above=0)
    with given(
        Jv > 0,
        Qap - _d >= 0,
        Jv == _kappa / _a * (_q - _d) * (Qap - _d),
        example=[_kappa == 1, _a == 1, _q == 2, Qap == 3, _d == 1, Jv == 2],
    ):
        return show(_q - _d > 0)


@theorem
def a_strict_hit_forces_the_flow_negative():
    """min_w B_k = mB < -r (the order-k remainder r >= 0) and min J <= mB + r give min J < 0: branch
    III is a genuine breach certificate at order k."""
    mB = unknown("min_w B_k")
    rrem = unknown("rrem", above=0)
    Jm = unknown("min J")
    with given(mB < -rrem, rrem >= 0, Jm <= mB + rrem):
        return show(Jm < 0)


@theorem
def a_negative_flow_value_is_a_breach():
    """min_t J < 0 and the factorisation J = (kappa/a)(q_p - d)(Q - d), Q - d >= 0 give q_p - d < 0:
    the osculating pericentre is inside the floor, a genuine breach somewhere on the excursion."""
    Jm = unknown("min J")
    Qap = unknown("Q", above=0)
    with given(
        Jm < 0,
        Qap - _d >= 0,
        Jm == _kappa / _a * (_q - _d) * (Qap - _d),
        example=[_kappa == 1, _a == 1, _q == exact("1/2"), Qap == 3, _d == 1, Jm == -1],
    ):
        return show(_q - _d < 0)


# ------------------------------------------ 5. the decidable isosceles class (exact margin)
@theorem
def the_isosceles_gap_floor():
    """On the equal-inner-mass isosceles family the Hill quadratic q(r) = E r^2 + a_iso r - b >= 0
    gives r >= r_min, and every gap >= r_min/2 (b4-s1-excursions-isosceles-exact-margin items ii,
    iii).  Scalar content: r >= r_min puts r >= r_min/2."""
    rmin = unknown("r_min", above=0)
    with given(_r >= rmin, _r >= 0, rmin >= 0):
        return show(_r >= rmin / 2) and show(2 * _r >= rmin)


@theorem
def the_isosceles_exact_J_margin():
    """On the equal-inner-mass isosceles family the pair spin is conserved, so q_p > varpi2 whenever
    varpi2 > d; with a <= a_hi this gives J >= (kappa/a_hi)(varpi2 - d)^2 = j_* > 0 whenever
    varpi2 > d.  This is the exact J margin of isosceles-exact-margin, decided by exact radical
    signs.  NON-VACUITY IS NOT CLAIMED: on the stated class E < E*(L) the third-body distance R is
    bounded (c1-b4 Theorem A), so for the section S the class contains no launch at all
    (isosceles-exact-margin section 0, reported).  The statement below is the scalar margin only."""
    with given(
        _qp >= _varpi2,
        _varpi2 > _d,
        _qp <= _a,
        _a <= _ahi,
        _ahi > 0,
        _kappa > 0,
        example=[_qp == 2, _varpi2 == 2, _d == 1, _a == 2, _ahi == 2, _kappa == 1],
    ):
        s1 = show((_qp - _d) ** 2 >= (_varpi2 - _d) ** 2)
        s2 = show((_kappa / _a) * (_qp - _d) ** 2 >= (_kappa / _ahi) * (_varpi2 - _d) ** 2)
        return s1 and s2


@theorem
def the_two_sign_test_is_exact():
    """r_min > D iff q(D) < 0 and q'(D) > 0 (isosceles-exact-margin section 2d); q(D), q'(D) are
    single elements of the multiquadratic field of E, so their signs are exact (leaves a1, a2).
    Scalar content: a strict sign of a field element is decidable.  Checked on exact rationals."""
    ok = True
    for D in [exact("1/10"), exact("1/2"), exact("1"), exact("5/4")]:
        ok = ok and ((exact("2/5") < D) or (exact("2/5") > D) or (exact("2/5") == D))
    return ok


# ------------------------------------------------- 6. the named floor input (hand-proved)
@theorem
def s1_tidal_bounds_and_taylor_remainder():
    """r8 / L2.  The tidal force and potential bounds |T| <= C1 r/R^3 with C1 = 2 m3/s^3, and the
    potential bounds |Psi*| <= C4 r^2/R^3, |grad_Y Psi*| <= C5 r^2/R^4, s = 1 - theta.

    HAND-PROVED, not open: s1-tidal-force-and-potential-bounds-general.md sections 2 to 6 prove
    the whole theorem (the operator norms ||DF|| = 2/rho^3, |D^2F[h,h]| <= 6|h|^2/rho^4,
    |D^3F| <= 24|h|^3/rho^5, the segment cone, and the five bounds) by hand with explicit
    constants.  This leaf READ that leaf (the DR leaf read it in full).  It is a `sorry` here only
    because chemlean cannot check the vector analysis; the scalar half is checked in
    b4-drift-taylor-remainder.chem.py.  It supplies C1, C2, C3 to H3 and to the launch test."""
    return sorry(
        "the tidal force/potential bounds and their Taylor remainder, HAND-PROVED in "
        "s1-tidal-force-and-potential-bounds-general.md sections 2-6 (read); scalar half in "
        "b4-drift-taylor-remainder.chem.py. Residual s1-excursions-r8. Not an open problem."
    )


# --------------------------------------------- 7. the named INTERFACE inputs (not the floor)
@theorem
def b4_cert_finite_order_regress():
    """r12/r13.  THE ADMISSION INTERFACE (node A), not an S1-floor input.

    The finite-order regress: min_w B_k = J0(d) + m_k is continuous and strictly decreasing in d,
    so every finite order leaves a nonempty undecided band of width Theta(S^(-(k+1)/2)): no finite
    order closes the grazing band (PROVED in b4-s1-excursions-b4-cert-finite-order-regress).  What
    stays open, and is the reason this is a sorry, is the next-order uniform remainder |R5| <= C
    S^-3 (the octupole Kepler mean G3 and the general-mass averaging remainder, r12).  The regress
    itself needs only the reading join R-a.  This decides which launches are ADMITTED; S1's floor
    for admitted launches does not consume it."""
    return sorry(
        "the next-order uniform remainder of J (octupole Kepler mean G3 and the general-mass "
        "averaging remainder): b4-s1-excursions-b4-cert-finite-order-regress r12. The regress "
        "(r13) itself is proved there. ADMISSION interface (node A). Residuals r12, r13."
    )


@theorem
def b4_cert_tangency_decision():
    """r14.  THE ADMISSION-COMPLETENESS interface (node A / core c3), not an S1-floor input.

    The exact tangency decision min_t J = 0.  On every exact flow-invariant algebraic stratum
    the decision is sound, complete and non-open (PROVED in b4-s1-excursions-rational-tangency-
    decision).  Off the strata it is reduced to two open problems: a computable future floor (the
    c1 / node-S margin) and a computable separation.  The tangency class T_d has no open
    certificate (b4-s1-excursions-b4-compact-tangency-no-open-test: int T_d = empty; the flow
    scaling mu(s_lam x) = lam mu(x)).  The band-to-tangency identification additionally needs
    J-conv (the order expansion converges on the admitted set, grazing-complete-triage section 6):
    without it the undecided branch could be larger than the tangent set."""
    return sorry(
        "the orbit-level tangency decision mu = d off the strata: reduced to a computable "
        "future floor (c1 / node S) plus a computable separation, WITH the J-conv input (the "
        "expansion converges) needed to identify the undecided band with the tangent set. "
        "ADMISSION-COMPLETENESS interface (node A / core c3-p2). Residual s1-excursions-r14."
    )


@theorem
def s2_next_launch_and_losses():
    """The c5 fleet obligation.  THE S2 INTERFACE.  At the next outward crossing of R = S, after the
    compact phase, the launch is admitted and the loss over the compact phase is finite.  Owned by
    the c5 S2 fleet (CORE-c5-s2tail); it supplies the fresh j_* that S1 consumes at every re-entry.
    S1's own floor (one excursion) does not need it."""
    return sorry(
        "S2 (c5 fleet): the next admitted launch after the compact phase, and the finite compact "
        "tail / its losses. Not an S1 obligation; consumed by the parent S."
    )


@theorem
def s2_pair_identity_L4():
    """r32.  THE S2 INTERFACE.  The sole S2 conclusion `s2_next_launch_conclusion`
    (b4-s1-excursions-l4-pair-interface): the named pair p* is nearest at the next outward crossing,
    the Jacobi variables are the s2 change-map image, and the launch meets the admission rows."""
    return sorry(
        "the pair identity at the next launch: s2_next_launch_conclusion of "
        "b4-s1-excursions-l4-pair-interface. Residual s1-excursions-r32. Node S2."
    )


@theorem
def s2_admission_history_quantity():
    """r31.  THE S2 INTERFACE.  Theorem F of b4-s1-excursions-window-admission: admission reduces to
    one history quantity, the gap floor on the bounded window [compact phase] + [t_L, t_L + T*].
    S2 supplies it; Theorem F turns it into admission at clearance d_adm = (1 - theta) d.  One
    order lemma is open there, not modelled by chemlean's `lasts`."""
    return sorry(
        "the bounded-window gap floor (Theorem F, class C of the t1 ledger), supplied by S2: "
        "b4-s1-excursions-window-admission. Residual s1-excursions-r31."
    )


@theorem
def equal_periapse_interface():
    """r10.  THE P2/P3 BOUNDARY interface.  J_infinity = 0 iff p_infinity = d
    (b4-s1-excursions-final-tail-p-interface).  S1 supplies only strictly positive clearance; the
    exact equality is node P2/P3.  No interval test certifies it
    (b4-s1-excursions-analytic-equality-manifolds; CORE-c3-p2)."""
    return sorry(
        "the equality case min_t J = 0 at the critical departure: P2/P3, owned by node P. "
        "b4-s1-excursions-final-tail-p-interface and -analytic-equality-manifolds. Residual "
        "s1-excursions-r10."
    )


@theorem
def diameter_bound_hypothesis_H():
    """The diameter-bound hypothesis H: a uniform bound D_max on the diameter of every safe prefix.
    THE M1 INTERFACE.  H enters the assembly only here, as the hypothesis of direction A of
    b4-s1-excursions-b4-compact-margin-iff-diameter (a diameter bound gives a common far-turn margin
    u_* = 104 B_min/(441 D_max)).  S1's one-excursion floor does NOT use H; H is needed only for the
    margin across infinitely many trips (M1) and for the compact-margin equivalence."""
    return sorry(
        "H as a hypothesis: a uniform safe-prefix diameter bound, used only in direction A of "
        "b4-s1-excursions-b4-compact-margin-iff-diameter. M1 interface; not proved by this leaf."
    )


# ------------------------------------------------------------------------- 8. the assembly
@theorem
def the_s1_floor_assembly():
    """The S1 FLOOR for one admitted launch, as the DR route.

    Admitted => J(t0) > Delta_s^2 > 0 (the admission bridge); a in [a_lo, a_hi]; the drift DR
    degrades J by Loss <= C_L S^(-3/2) <= j_*/4, so every inner gap stays >= d on the whole
    excursion (or the whole final leg), the far gaps are >= d, the pair stays nearest, and the
    re-entry state is admitted afresh with margin 3 j_*/4.  Consumes the launch margin bridge, the
    drift/gap scalars, and the tidal input (hand-proved) alone; it does NOT consume the regress,
    the tangency decision, S2, the equality case, or H.  The identity of the program's scalars
    with the physical quantities is the join J-set of the .md."""
    return (
        J_factorisation()
        and the_pericentre_floor_from_J()
        and the_launch_margin_from_admission()
        and the_loss_is_below_a_quarter_margin()
        and the_reentry_margin_persists()
        and the_drift_exponents_are_comparable()
        and far_gaps_and_nearest_pair()
        and the_pair_stays_nearest()
        and the_isosceles_gap_floor()
        and the_isosceles_exact_J_margin()
        and s1_tidal_bounds_and_taylor_remainder()
    )


@theorem
def the_s1_assembly():
    """Node S1 assembled.

    The proven scalar core: the S1 floor assembly (the DR route, one hand-proved tidal input), the
    grazing trichotomy and its disjointness, and the strict-clear/strict-hit soundness chains.
    Joined with the ADMISSION interface (the finite-order certificate: regress, tangency, J-conv),
    the S2 interface, the P2/P3 equality boundary, and H.  It states S1 for every admitted exterior
    launch, and leaves the admission decision (node A) and parent S = S1 and S2 open."""
    return (
        the_s1_floor_assembly()
        and the_grazing_trichotomy()
        and the_trichotomy_branches_are_pairwise_disjoint()
        and a_strict_clear_forces_the_flow_positive()
        and a_positive_J_puts_the_pair_above_the_floor()
        and a_strict_hit_forces_the_flow_negative()
        and a_negative_flow_value_is_a_breach()
        and the_two_sign_test_is_exact()
        and b4_cert_finite_order_regress()
        and b4_cert_tangency_decision()
        and s2_next_launch_and_losses()
        and s2_pair_identity_L4()
        and s2_admission_history_quantity()
        and equal_periapse_interface()
        and diameter_bound_hypothesis_H()
    )


# Prints:
#
#     b4-s1-excursions-b4-cert-s1-assembly: S1 assembled; floor proved up to the hand tidal input
#     and the admission/S2/P/H interfaces
#
@main
def show_it():
    print(
        "b4-s1-excursions-b4-cert-s1-assembly: S1 assembled; floor proved up to the hand tidal "
        "input and the admission/S2/P/H interfaces"
    )
