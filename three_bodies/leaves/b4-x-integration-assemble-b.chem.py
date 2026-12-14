"""Leaf b4-x-integration-assemble-b: the composition  A & S & R & M  =>  B, on one normalisation.

Group x-integration, residual id x-integration-r2 (the assembly implication A & S & R & M => B, one
of the nine missing assembly implications of B-NONH-AUDIT.md section 11 and LEAF_B.md). Serves node
B of LEAF_B.md, "Safe and bounded", whose children in the tree are
  A  verify the initial state meets the certificate,
  S  keep the distance floor at every time (S1 excursions, S2 compact segments),
  R  exclude a last outward leg with no return,
  M  keep a common positive margin on all turns (M0, M1, M2).

SECOND PASS, NOT A REPEAT. The first pass wrote the implication as two arithmetic directions and
named SEVEN steps (A, S, R, M, two hand joins, and the status). This pass attacks the lemma itself:

  * B is split into its three clauses EXIST, SAFE and STAY, and each is charged to a child. SAFE
    (NOHIT(d) at every time) is S by definition -- no join. EXIST follows from SAFE and STAY by ODE
    continuation (a named hand join). STAY (one uniform diameter bound) is the whole content and
    comes from R and M. The first pass did not separate these, so it charged safety to the t1
    induction.
  * The content of STAY is the CASE ANALYSIS over the four time regimes (before the first launch;
    off-excursion; an excursion that turns; a final outward leg with a radius bound already in
    hand), plus the switch times between them. The first pass ignored the off-excursion and
    bounded-tail regimes, and its J5 silently assumed the nearest pair never switches. Here every
    regime is stated and bounded, and the switch times are bounded too: at a tie two gaps equal the
    nearest gap rho <= P/e, so the diameter there is <= 2 P/e, which closes K3's kink caveat.
  * The turn-level identity is stated as an EQUIVALENCE MG <=> BR (both directions machine-checked):
    M is not cheaper than boundedness. Together with the strict expansion of the round trip
    (the_round_trip_is_expansive) this is the PRECISE OBSTRUCTION -- the implication is not a
    reduction, so it cannot be closed by reworking this leaf; the four children are as hard as B.
  * The two hand joins of the first pass are treated honestly. J5 (the trip maximum is at a turn) is
    PROVED by hand below (a calculus lemma, with the pair-fixed hypothesis, for every smooth piece).
    J6 (the trips cover the line) is t1-invariant-set-induction Theorem A, which is itself proved by
    hand; it is named as a join by reading, not as a sorry.

WHAT THIS PROGRAM CHECKS (exact rational arithmetic; NO float literal, NO float run):
  1. the two leaves' lower sandwich constants (104/441, 275/686) are one positive pair, 104/441 <=
     275/686, so the composition may use the single safe constant c = 104/441;
  2. the section S1 = 8 P/e is one positive number, the turn threshold of R and M and the launch
     section of S2 (identity S1/8 = P/e checked);
  3. direction A (the CONVERSE, bounded => margin, K3 / c2-m1-a1): one uniform turn-radius bound
     D_max gives one margin u >= c B_min/D_max, uniform in the turn index, nothing summed;
  4. direction B (the FORWARD direction, margin => turn bound, K3): the one margin u_* gives one
     turn radius bound R <= P/e + B_max/u_*, uniform in the turn index;
  5. direction B gives the radius bound, and A and B read the SAME u = E_pair - E and the SAME
     S1 = 8 P/e (the mismatched-normalisation discharge);
  6. the bounded-tail regime (M0): R <= S1 gives every distance <= S1 + 2 P/e
     (m0-confinement-bound);
  6b. a nearest-pair switch is harmless: at a tie two gaps equal the nearest gap rho <= P/e, so the
     third gap is <= 2 P/e and every distance there is <= S1 + 2 P/e (closes K3's kink caveat);
  7. the four regimes fit in ONE number D_star (a machine-checked case split);
  8. the trip-time bookkeeping (t1-invariant-set-induction): T_n >= n tau0 -> infinity;
  9. the launch margin J enters R and M only through the floor d (J-peri);
 10. the round trip bound -> margin -> bound is strictly EXPANSIVE (slope >= 441/104 > 1), so it
     has no positive fixed point: the precise obstruction to any "solve for the bound" reading.

NAMED SORRIES (the four open node inputs; the two hand joins are listed in the .md, not here):
  A_the_decidable_start, S_the_all_time_floor, R_no_last_outward_leg, M_one_margin_for_every_trip.
The status theorem what_the_assembly_leaves_open is the honest status and is also a sorry.

SOURCES (read by this agent, or quoted and marked). Read in full: LEAF_B.md, CONTINUE.md,
three_bodies/leaves/README.md, ROUND2.md, B-NONH-AUDIT.md section 11,
c2-m1-a1-margin-iff-bounded-apocentres.md, r2-g4-ledger-K3-margin-from-diameter-bound.md,
t1-invariant-set-induction.md, m0-confinement-bound.md, b4-x-integration-assemble-m.md,
b4-x-integration-spine.md, b4-x-integration-fix-s1-s2-drift.md, t1-hypothesis-ledger.md (R and M
rows), CORE-c1-drift.md and CORE-c2-m1.md (heads). Quoted, not read: GMPS, Chazy, Herman, notes
89/108/132/178. Nothing here rests on a quoted source.
"""

from chemlean import *

# --- the one normalisation, fixed once --------------------------------------------------

_c = 104 / 441  # K3 direction A lower constant, = 8/9 - 32/49
_c2 = 275 / 686  # c2-m1-a1 lower constant, = 1/2 - 34/343
_C2 = 345 / 343  # c2-m1-a1 upper constant of the same sandwich, = 1 + 2/343

_e = unknown("e", above=0)  # e = -E > 0
_P = unknown("P", above=0)  # P = m1 m2 + m1 m3 + m2 m3
_S1 = unknown("S1", above=0)  # the section S1 = 8 P/e
_Bmin = unknown("B_min", above=0)  # least of the three B_k = G m_k (M - m_k)
_Bmax = unknown("B_max", above=0)  # greatest of the three
_Bk = unknown("B_k", above=0)  # the B of the far body at the turn or the switch considered
_Dmax = unknown("D_max", above=0)  # a uniform turn-radius bound (BR), over every far turn
_R = unknown("R_n", above=0)  # the far-body distance at a turn (or a switch) n
_r = unknown("r_n", above=0)  # the nearest gap at that turn
_diff = unknown("R_n minus r_n", above=0)  # the same difference, positive at a section turn
_u = unknown("u_n")  # the margin u = E_pair - E at that turn
_ustar = unknown("u_star", above=0)  # one common margin
_g = unknown("g", above=0)  # the nearest gap at a general time
_dfar = unknown("d_far", above=0)  # a far-body distance d_ik or d_jk at a general time
_E_pair = unknown("E_pair")  # the energy of the nearest pair
_E = unknown("E")  # the total energy
_Dstar = unknown("D_star", above=0)  # one uniform diameter bound
_D0 = unknown("D_0", above=0)  # the diameter at the start (finite, from A)


# =====================================================================================
# 1. One normalisation: one positive constant pair, one positive section.
# =====================================================================================


@theorem
def the_sandwich_constants_are_one_positive_pair():
    """The two leaves' lower constants for the SAME far-turn sandwich (R >= 8r): K3 has
    104/441 = 8/9 - 32/49, c2-m1-a1 has 275/686 = 1/2 - 34/343. Both are positive and
    104/441 <= 275/686, so the composition may use the one safe constant c = 104/441: whenever the
    larger c2-m1-a1 bound u R/B_k >= 275/686 holds it implies u R/B_k >= 104/441. First half of the
    normalisation discharge; no mismatched constant is used."""
    return (
        _c == 8 / 9 - 32 / 49
        and _c2 == 1 / 2 - 34 / 343
        and _c > 0
        and _c2 > 0
        and _C2 > 0
        and _c <= _c2
        and 104 * 686 <= 275 * 441
    )


@theorem
def the_section_is_one_number():
    """S1 = 8 P/e is ONE positive number: the turn threshold of R and M and the launch section of
    S2 all use it. With P, e > 0, S1 = 8 P/e > 0 and, read backwards, P/e = S1/8. So the section
    and the gap bound r <= P/e (K3 F3, from m0-confinement-bound) are one constant."""
    with given(8 * _P / _e == _S1, _P > 0, _e > 0):
        a1 = show(_S1 > 0)
        a2 = show(_P / _e == _S1 / 8)
    return a1 and a2


# =====================================================================================
# 2. Direction A (the converse, bounded => margin): one radius bound gives ONE margin.
# =====================================================================================


@theorem
def direction_A_gives_the_one_margin():
    """K3 direction A on numbers. R is the far-body distance at an ARBITRARY far turn, so the
    unknowns stand for every turn n at once. Given u_n >= c B_k/R_n (the sandwich lower side), the
    uniform bound R_n <= D_max and B_k >= B_min,

        u_n >= c B_k/R_n >= c B_min/R_n >= c B_min/D_max =: u_*      for every n,

    one inequality, one constant u_*, no term that depends on n, nothing summed. This is the
    CONVERSE of the composition (boundedness gives the margin). It is needed only to state the
    equivalence MG <=> BR of direction 5; the forward implication R & M => B uses direction B."""
    with given(
        _u >= _c * _Bk / _R,
        _Dmax >= _R,
        _R > 0,
        _Bk >= _Bmin,
        _Bmin > 0,
        _c > 0,
        _Dmax > 0,
        example=[_Bmin == 1, _Bk == 1, _R == 1, _Dmax == 1, _u == 104 / 441],
    ):
        a1 = show(_c * _Bk / _R >= _c * _Bmin / _R)
        a2 = show(_c * _Bmin / _R >= _c * _Bmin / _Dmax)
        a3 = show(_u >= _c * _Bmin / _Dmax)
    return a1 and a2 and a3


# =====================================================================================
# 3. Direction B (the forward direction, margin => turn bound): ONE margin gives ONE radius bound.
# =====================================================================================


@theorem
def direction_B_gives_the_radius_bound():
    """K3 direction B on numbers. At a far turn u_n <= B_k/(R_n - r_n) (K3 F5), u_n >= u_* > 0,
    B_k <= B_max and r_n <= P/e (K3 F3). Then R_n - r_n <= B_max/u_* and

        R_n <= P/e + B_max/u_* =: S_*      for every far turn n,

    one turn radius bound, uniform in the turn index. This is the FORWARD direction: R & M give the
    turn bound, hence (with 6 and 7) the diameter bound."""
    with given(
        _diff == _R - _r,
        _diff > 0,
        _u >= _ustar,
        _ustar > 0,
        _u <= _Bk / _diff,
        _Bk <= _Bmax,
        _Bmax > 0,
        _r <= _P / _e,
        _e > 0,
        _P >= 0,
        example=[
            _R == 2,
            _r == 1,
            _diff == 1,
            _ustar == 1,
            _u == 1,
            _Bk == 1,
            _Bmax == 1,
            _P == 1,
            _e == 1,
        ],
    ):
        a1 = show(_diff <= _Bk / _ustar)
        a2 = show(_Bk / _ustar <= _Bmax / _ustar)
        a3 = show(_diff <= _Bmax / _ustar)
        a4 = show(_P / _e + _Bmax / _ustar >= _R)
    return a1 and a2 and a3 and a4


# =====================================================================================
# 4. The two directions are one statement on ONE margin: the normalisation discharge.
# =====================================================================================


@theorem
def the_one_margin_and_the_one_section_are_shared_by_R_and_M():
    """THE DISCHARGE. R reads the margin at a turn (R's RETURN branch lands on a turn) and M bounds
    it; both read the SAME u = E_pair - E, the SAME section S1 = 8 P/e, the SAME constants B_min,
    B_max, P, e, c. Given M's u_n >= u_* at the turn, R's turn hypothesis (u_n <= B_k/(R_n - r_n),
    r_n <= P/e) and S1 = 8 P/e, the one chain

        R_n <= P/e + B_max/u_* = S1/8 + B_max/u_*

    uses only these shared numbers. Nothing in it is a second margin or a second section."""
    with given(
        _u == _E_pair - _E,  # ONE definition of the margin
        _E_pair > _E,
        _u >= _ustar,
        _ustar > 0,
        _u <= _Bk / _diff,
        _diff == _R - _r,
        _diff > 0,
        _Bk <= _Bmax,
        _Bmax > 0,
        _r <= _P / _e,
        _e > 0,
        _P >= 0,
        8 * _P / _e == _S1,
        example=[
            _E == -1,
            _E_pair == 0,
            _u == 1,
            _ustar == 1,
            _Bk == 1,
            _Bmax == 1,
            _diff == 1 / 2,
            _R == 1,
            _r == 1 / 2,
            _P == 1,
            _e == 1,
            _S1 == 8,
        ],
    ):
        a1 = show(_P / _e + _Bmax / _ustar >= _R)
        a2 = show(_P / _e == _S1 / 8)
        a3 = show(_u >= _ustar)
    return a1 and a2 and a3


@theorem
def the_two_directions_are_one_statement():
    """A and B at the SAME far turn with u_* = c B_min/D_max. Direction A turns the bound D_max into
    u >= u_*; direction B turns u >= u_* into R <= P/e + B_max/u_*. So the ONE pair (u_*, D_max)
    delivers both M's conclusion (one margin) and R's conclusion (one turn bound); they are
    converses of one inequality chain, not two independent quantities."""
    with given(
        _u >= _c * _Bmin / _Dmax,
        _u <= _Bk / _diff,
        _diff == _R - _r,
        _diff > 0,
        _Bk <= _Bmax,
        _Bmax > 0,
        _r <= _P / _e,
        _e > 0,
        _P >= 0,
        _Bmin > 0,
        _c > 0,
        _Dmax > 0,
        _ustar == _c * _Bmin / _Dmax,
        example=[
            _Bmin == 441,
            _Bk == 441,
            _Bmax == 441,
            _Dmax == 1,
            _u == 200,
            _ustar == 104,
            _R == 2,
            _r == 1,
            _diff == 1,
            _P == 1,
            _e == 1,
        ],
    ):
        a1 = show(_u >= _ustar)
        a2 = show(_P / _e + _Bmax / _ustar >= _R)
    return a1 and a2


# =====================================================================================
# 5. The radius bound is the diameter bound (K3 section 4 end).
# =====================================================================================


@theorem
def the_radius_bound_gives_the_diameter_bound():
    """K3 section 4 end. With the far radius R <= a bound, the nearest gap g <= P/e, the far
    distances d_ik, d_jk <= R + g (triangle inequality, K3 F2), every pair distance is at most
    the bound + P/e.
    Here it is run with the turn bound of direction B: every far distance is at most S_* + P/e, with
    the SAME P, e and no second constant."""
    with given(
        _dfar <= _R + _g,
        _Dstar >= _R,
        _g <= _P / _e,
        _P >= 0,
        _e > 0,
        _Dstar > 0,
        example=[_dfar == 2, _R == 1, _g == 1, _Dstar == 1, _P == 1, _e == 1],
    ):
        a1 = show(_dfar <= _Dstar + _P / _e)
    return a1


# =====================================================================================
# 6. The bounded-tail regime (M0): R <= S1 gives every distance <= S1 + 2 P/e.
# =====================================================================================


@theorem
def the_bounded_tail_has_the_one_diameter_bound():
    """m0-confinement-bound (b), the M0 case. This regime the first pass left out. On the tail the
    chosen nearest pair has R <= S1. With the gap g <= P/e (m0 (a): the nearest gap is below P/e, so
    below a = 2 P/e), the far distances obey d_ik, d_jk <= R + g <= S1 + 2 P/e, and the pair gap
    g <= 2 P/e <= S1 + 2 P/e. So every distance is at most S1 + 2 P/e, with the SAME P, e, S1."""
    with given(
        _dfar <= _R + _g,
        _R <= _S1,
        _g <= 2 * _P / _e,
        _P > 0,
        _e > 0,
        _S1 > 0,
        example=[_dfar == 3, _R == 2, _g == 1, _S1 == 5, _P == 1, _e == 1],
    ):
        a1 = show(_dfar <= _S1 + 2 * _P / _e)
        a2 = show(2 * _P / _e <= _S1 + 2 * _P / _e)
    return a1 and a2


# =====================================================================================
# 6b. The switch time is harmless (closes K3's kink caveat for the composition).
# =====================================================================================


@theorem
def the_switch_time_is_at_the_off_excursion_bound():
    """A nearest-pair switch is harmless, so the composition does not inherit K3's kink caveat
    ("a maximum of R at a switch is not covered; that is M2, left out"). At a switch time two gaps
    tie for the minimum: if the nearest pair is {i,j} just before and {i,k} just after, continuity
    of the gap functions gives r_ij = r_ik = rho, the nearest gap at the switch. Then the third gap
    r_jk <= r_ij + r_ik = 2 rho (triangle inequality through x_i), so the diameter
    max(rho, rho, r_jk) = r_jk <= 2 rho. The nearest gap obeys rho <= P/e (K3 F3, from
    m0-confinement-bound (a)), so every distance at a switch, and the far radius R for either pair,
    is at most 2 P/e <= S1 + 2 P/e. So switch times sit inside the off-excursion bound. The first
    pass's J5 assumed no switch occurred; this theorem removes that assumption and needs no new
    obligation."""
    with given(
        _dfar <= 2 * _g,
        _g <= _P / _e,
        _P > 0,
        _e > 0,
        _S1 > 0,
        _Dstar >= _S1 + 2 * _P / _e,
        example=[_dfar == 2, _g == 1, _P == 1, _e == 1, _S1 == 1, _Dstar == 3],
    ):
        a1 = show(_dfar <= 2 * _P / _e)
        a2 = show(2 * _P / _e <= _S1 + 2 * _P / _e)
        a3 = show(_dfar <= _Dstar)
    return a1 and a2 and a3


# =====================================================================================
# 7. The four regimes fit in ONE number: a machine-checked case split.
# =====================================================================================


@theorem
def the_four_regimes_fit_in_one_number():
    """B's STAY needs ONE diameter bound valid at every time. The four time regimes are: (0) the
    start / before the first launch, diameter D_0; (1) off an excursion, R <= S1, bound S1 + 2 P/e;
    (2) an excursion that turns, bound (P/e + B_max/u_*) + P/e; (3) a final outward leg with a
    radius bound already in hand, bound R_in + P/e. The unknown `regime` stands for whichever regime
    a time is in, and the `if`s are the case split: on EVERY regime, any distance is at most D_star
    once D_star dominates that regime's bound. So the four separate case bounds are one number,
    nothing summed."""
    regime = unknown("regime")
    if regime == 0:
        with given(_dfar <= _D0, _Dstar >= _D0):
            return show(_dfar <= _Dstar)
    if regime == 1:
        with given(_dfar <= _S1 + 2 * _P / _e, _Dstar >= _S1 + 2 * _P / _e):
            return show(_dfar <= _Dstar)
    if regime == 2:
        with given(
            _dfar <= (_P / _e + _Bmax / _ustar) + _P / _e,
            _Dstar >= (_P / _e + _Bmax / _ustar) + _P / _e,
        ):
            return show(_dfar <= _Dstar)
    with given(
        _dfar <= _R + _P / _e,
        _Dstar >= _R + _P / _e,
    ):
        return show(_dfar <= _Dstar)


# =====================================================================================
# 8. Time bookkeeping: with a least trip time the trips cover every t (t1 induction).
# =====================================================================================


@theorem
def the_trips_cover_every_time():
    """t1-invariant-set-induction, the arithmetic of section 3.3: with a least trip time tau0
    (delivered by S or R), T_n >= n tau0 -> infinity, so the intervals [t_k, t_{k+1}] cover all of
    [0, infinity). `each` is exactly what S and R must deliver for one trip; that they do is a named
    input. The Zeno defect is excluded by tau0 > 0 (the `repeats` needs each >= tau0)."""
    T, n = unknown("T"), unknown("n")
    tau, tau0 = unknown("tau"), unknown("tau0", above=0)
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[n * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


# =====================================================================================
# 9. The launch margin J enters R and M only through the floor d (J-peri).
# =====================================================================================


@theorem
def the_launch_margin_enters_only_through_the_floor():
    """The S1 leaves carry a LAUNCH margin J = |s|^2 - 2 kappa d + kappa d^2/a, a different object
    from the TURN margin u = E_pair - E that R and M share. Its only role in the composition is to
    pin the floor d: by the factorisation J a = kappa (qp - d)(qapo - d) with d <= a, kappa > 0 and
    qapo - d <= 2a, a positive launch margin gives qp - d >= J/(2 kappa) (J-peri of
    b4-x-integration-fix-s1-s2-drift section 3.1). So the S1 launch margin gives the gap floor d,
    and R and M never mention J. Sample a = 4, ecc = 1/2, d = 1, kappa = 1: qp = 2, qapo = 6,
    J = 5/4, qp - d = 1 >= J/2 = 5/8."""
    kappa, a, ecc, d = (
        unknown("kappa", above=0),
        unknown("a", above=0),
        unknown("ecc", above=0),
        unknown("d", above=0),
    )
    qp, qapo, J = unknown("q_peri", above=0), unknown("q_apo", above=0), unknown("J")
    with given(
        qp == a * (1 - ecc),
        qapo == a * (1 + ecc),
        d <= a,
        kappa * (qp - d) * (qapo - d) / a == J,
        qapo - d <= 2 * a,
        J >= 0,
        kappa > 0,
        example=[
            kappa == 1,
            a == 4,
            ecc == 1 / 2,
            d == 1,
            qp == 2,
            qapo == 6,
            J == 5 / 4,
        ],
    ):
        a1 = show(qp - d >= J / (2 * kappa))
    return a1


# =====================================================================================
# 10. The precise obstruction: the round trip bound -> margin -> bound is strictly expansive.
# =====================================================================================


@theorem
def the_round_trip_is_expansive():
    """The obstruction. Reading the pinch both ways, the margin from a bound is
    u_* = c B_min/D and the bound from the margin is S_* = P/e + B_max/u_*. Substituting gives the
    fixed-point equation D = P/e + (B_max/(c B_min)) D, whose slope is B_max/(c B_min) >= 1/c =
    441/104 > 1, with P/e > 0. So the round trip is strictly EXPANSIVE and has no positive solution:
    A and B are an equivalence of STATEMENTS (MG <=> BR), but not inverse maps of constants. The
    bound cannot be read off the margin; it must come from outside the sandwich (M0's case, or
    M1/M2's hard core, or H). Hence A & S & R & M => B is not a reduction of B to anything easier,
    and this leaf cannot be closed by reworking it."""
    with given(
        _Bmax >= _Bmin,
        _Bmin > 0,
        _c > 0,
        _P > 0,
        _e > 0,
        _Dmax > 0,
        example=[_Bmin == 1, _Bmax == 1, _P == 1, _e == 1, _Dmax == 1],
    ):
        a1 = show(_Bmax / (_c * _Bmin) >= 441 / 104)
        a2 = show(_P / _e + (_Bmax / (_c * _Bmin)) * _Dmax > _Dmax)
    return a1 and a2


# =====================================================================================
# 11. The named open inputs: the four node obligations.
# =====================================================================================


@theorem
def A_the_decidable_start():
    """A: the exact input is admitted. chi_K halts on the rational start x0 and is correct for the
    real launch set K, so y_0 = x0 is in K, and the diameter at the start is the finite D_0. Source
    leaves a1-a7, t1-sign-and-equality, t1-invariant-set-induction (D1: chi_K is run ONCE, at the
    rational start). OPEN: that a single admission predicate exists for every start is T3; the
    family tests diverge."""
    return sorry(
        "A: chi_K(x0) true for the rational start, K the real launch set, D_0 finite. Open as a "
        "single admission predicate (T3); D1 of t1-invariant-set-induction: chi_K runs at x0 only."
    )


@theorem
def S_the_all_time_floor():
    """S = S1 & S2: an all-time distance floor, ONE d. S1 keeps every pair gap >= d on an exterior
    excursion or the final leg; S2 keeps it on a compact segment up to the next launch, or for ever
    (the infinite tail). The two use the same S1 = 8 P/e and the same d. In this composition S IS
    B's SAFE clause: NOHIT(d) at every time is S by definition, so no join is charged here. OPEN:
    the grazing band (node P2/P3), the S2 compact-tail spin floor / NB(d, S1)."""
    return sorry(
        "S = S1 & S2: every pair gap >= d at every time, ONE d and one section S1 = 8 P/e. This IS "
        "B's SAFE clause. Open: s1 true-flow clock and grazing band; s2 compact-tail spin floor / "
        "NB(d, S1)."
    )


@theorem
def R_no_last_outward_leg():
    """R: for every launch reached by the orbit, at any trip index, the trip ends in a turn (a
    return), or a global radius bound is already in hand. No last outward leg with no return. This
    supplies, in the RETURN branch, the turn at which M is read; in the other branch it hands over
    the regime-3 radius bound directly. OPEN: R.TRIP (later crossings, notes 132/178/182) and the
    equal-mass space case."""
    return sorry(
        "R: every launch returns (a turn) or a global radius bound is already in hand; no last "
        "outward leg with no return. Open: R.TRIP (later crossings) and the equal-mass space case."
    )


@theorem
def M_one_margin_for_every_trip():
    """M = M0 & M1 & M2: one common positive margin u_* at every far turn, no sum of per-trip
    bounds. M0 gives the uniform turn-radius bound (BR) in its case; M1 the turn sequence and the
    same-pair constant; M2 the pair-agnostic constants B_min, B_max across changes. By
    b4-x-integration-assemble-m, M is EQUIVALENT to BR: u_* = 104 B_min/(441 Sigma) and
    Sigma = P/e + B_max/u_*, an equivalence of statements (the round trip is expansive, theorem 10).
    So M is the magnitude in the infinite case, not well-posedness. OPEN: M0 (node R/M0) and M1
    outside the polar band (c1/c2). H is one route, owned elsewhere; H is not used here."""
    return sorry(
        "M = M0 & M1 & M2: one u_* > 0 at every far turn, no sum, equivalent (assemble-m) to BR. "
        "Open: M0 and M1 outside the polar band (c1/c2). H left to the H fleet."
    )


# =====================================================================================
# 12. The assembly.
# =====================================================================================


@theorem
def the_assembly_A_S_R_M_give_B():
    """A & S & R & M => B, on ONE normalisation.

    B is "safe and bounded", split into three clauses:
      * SAFE = NOHIT(d) at every time. This is S by definition, so it needs no join.
      * STAY = one uniform diameter bound. From R and M: in the RETURN regime M's u_* and direction
        B give the ONE turn bound P/e + B_max/u_*, and 5 and 6 give the diameter bound; in the other
        regimes R's radius bound (or S1 by M0) gives it; 7 combines the regimes into one number
        D_star.
      * EXIST = the orbit for all t >= 0. From SAFE (no collision, gaps >= d) and STAY (no blow-up),
        once the trips cover the line (join J6, t1 Theorem A, a hand proof).

    The one normalisation: one section S1 = 8 P/e (2), one floor d, one margin u = E_pair - E shared
    by R and M (4), one positive constant c = 104/441 (1), one pair of pair-agnostic constants
    B_min/B_max. The four node inputs A, S, R, M are the named sorries; the two real-analysis joins
    J5, J6 are the hand proofs of the .md, not sorries. So this is a composition, not closure, and
    by theorem 10 it is not a reduction: nothing here is cheaper than the four children."""
    return (
        the_sandwich_constants_are_one_positive_pair()
        and the_section_is_one_number()
        and direction_A_gives_the_one_margin()
        and direction_B_gives_the_radius_bound()
        and the_one_margin_and_the_one_section_are_shared_by_R_and_M()
        and the_two_directions_are_one_statement()
        and the_radius_bound_gives_the_diameter_bound()
        and the_bounded_tail_has_the_one_diameter_bound()
        and the_switch_time_is_at_the_off_excursion_bound()
        and the_four_regimes_fit_in_one_number()
        and the_trips_cover_every_time()
        and the_launch_margin_enters_only_through_the_floor()
        and the_round_trip_is_expansive()
        and A_the_decidable_start()
        and S_the_all_time_floor()
        and R_no_last_outward_leg()
        and M_one_margin_for_every_trip()
    )


@theorem
def what_the_assembly_leaves_open():
    """The honest status, a named sorry. B holds once A, S, R, M hold (and the two hand joins J5, J6
    of the .md hold). By the_round_trip_is_expansive the composition is not a reduction: M in its
    infinite-turn case IS the boundedness, so the four children are as hard as B. None is proved
    here, no node is closed, and no rational start is decided. The assembly line is

        (A) + (S) + (R) + (M0 & M1 & M2)   =>   B,

    with the arithmetic checked and the two joins listed."""
    return sorry(
        "B holds once A, S, R, M hold and the two hand joins J5 (at a turn) and J6 (trips cover the"
        " line) hold. The composition is an equivalence, not a reduction (the round trip is"
        " expansive). None of the four children is proved here; no rational start decided; H is"
        " left to the H fleet."
    )
