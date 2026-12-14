"""b4-x-integration-m0-m2: node M0 and node M2 assembled (outside subtree H).

Cross-node work.  It reduces LEAF_B node M (one positive margin common to all
turns) to its three children M0 (no more distant excursions), M1 (same inner pair
on consecutive trips) and M2 (changes of the inner pair), and it settles the M0
and M2 leaves that the x-integration inventory lists as residuals r48 (confinement),
r49 (pair floor), r50 (last-trip dichotomy), r51 (recurrence), r58 (frozen reduces
to M1), r59 (turn margin), r60 (gate decision).

What is shown here is the arithmetic of each step, after the joins named in the
docstrings.  A join made by reading is named `J...` and listed at the foot of the
markdown.  Nothing here closes a node: every route still rests on a named sorry or
a read-only join (the tally is in the .md).  This program states what M0 and M2
prove, not that the node is closed.

Correction in this revision (Part 6): the previous version claimed "M0 and finitely
many far-body identities give M", and used the step "every later turn has R_n <= S1".
That step is false, because a turn is a time with R' = 0 and R > S1: a turn has
R_n > S1.  The correct statement is that in case (iii) of the last-trip dichotomy the
turn set is FINITE, so a common margin exists with no extra premise, and the radii are
bounded by the finite max of R_n over that set.  The two exact counterexamples of Part
4 make the "no iff at a fixed turn" of r59 concrete.

G = 1 throughout, as in the tree.  Report of the run is in the .md.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 1. M0: the tail lies in an explicit compact set.  (residual r48)
# ---------------------------------------------------------------------------------------------
# the energy bound on the smallest gap, and the diameter bound, after the joins
#   J1  U = T + e >= e, as the energy is E = T - U = -e and T >= 0 (centre frame),
#   J2  the pair bodies lie within the gap g of the pair centre, so the other two
#       distances are at most R + g (triangle inequality): hand joins,
#   J3  the diameter is the largest of the three distances: hand join.

_P = unknown("P equals m1 m2 plus m1 m3 plus m2 m3", "kg^2", above=0)
_e = unknown("e equals minus E", "kg^2 m^-1", above=0)
_U = unknown("U", "kg^2 m^-1", above=0)
_g = unknown("g comma the smallest gap", "m", above=0)
_a = unknown("a", "m", above=0)
_S1 = unknown("S1", "m", above=0)
_R = unknown("R", "m", above=0)
_ci = unknown("ci", "m", above=0)
_cj = unknown("cj", "m", above=0)
_dij = unknown("dij", "m", above=0)
_dik = unknown("dik", "m", above=0)
_djk = unknown("djk", "m", above=0)


@theorem
def the_smallest_gap_is_below_two_P_over_e():
    """Take a = 2P/e (so a > P/e, the a of note 41).  Then g < a.

    U <= P/g and e <= U <= P/g give g e <= P (g > 0).  a e = 2P > P, so g e < a e,
    and e > 0 gives g < a.
    """
    with given(_P / _g >= _U, _e <= _U, _a * _e == 2 * _P, _g > 0):
        ge = show(_g * _e <= _P)
        small = show(_g < _a, using=[ge])
    return ge and small


@theorem
def the_whole_is_within_S1_plus_a():
    """Pair {i,j} with gap g < a, third body k at distance R <= S1 from the pair centre:
    each of dij, dik, djk is below S1 + a.  (J2, J3.)
    """
    with given(
        _g < _a,
        _R <= _S1,
        _ci <= _g,
        _cj <= _g,
        _dij == _g,
        _dik <= _R + _ci,
        _djk <= _R + _cj,
    ):
        return show(_dij < _S1 + _a) and show(_dik < _S1 + _a) and show(_djk < _S1 + _a)


@theorem
def the_tail_diameter_is_below_S1_plus_two_P_over_e():
    """M0 confinement, with the explicit constant: in case (iii) (R <= S1 for all t >= T0)
    the diameter is below S1 + 2 P / (-E).  a = 2 P / e is the a above, so this is the task's
    bound.  The two lemmas above.
    """
    return the_smallest_gap_is_below_two_P_over_e() and the_whole_is_within_S1_plus_a()


# ---------------------------------------------------------------------------------------------
# 2. S1 is fixed by the start, not by the orbit's later history.  (residual r48, the flagged gap)
# ---------------------------------------------------------------------------------------------
# fact_what_is_left.chem.py gives S1 = max(8 rho, 2 C / K) with
#     rho0 = P / W          (the nearest-pair bound; W = -E, kept),
#     rho  = 2 rho0         (the near-pair width; `far_body_cannot_change`),
#     Tbar = P / d          (T <= U <= P/d, from every gap >= d; NOHIT),
#     jm2  = (2 L^2 + 4 mu12 rho^2 Tbar) / mu_f^2    (L kept; the spin bound),
#     C    = 6 K rho + jm2,   K = G M.
# Every ingredient is a function of (masses, G, E, L, d) only, all fixed by the input.  The algebra
# below only shows that max(8 rho, 2C/K) is 2C/K, so S1 is the one closed form.

_W = unknown("W equals minus E", "kg^2 m^-1", above=0)
_rho0 = unknown("rho0 equals P over W", "m", above=0)
_rho = unknown("rho equals 2 rho0", "m", above=0)
_K = unknown("K equals G M", "m^3 s^-2", above=0)
_jm2 = unknown("jm2", "m^4 s^-2", above=0)
_C = unknown("C equals 6 K rho plus jm2", "m^4 s^-2", above=0)
_L2 = unknown("L^2", "kg^2 m^4 s^-2", above=0)
_mu12 = unknown("mu12", "kg", above=0)
_muf = unknown("mu_f", "kg", above=0)
_Tbar = unknown("Tbar equals P over d", "kg m^2 s^-2", above=0)


@theorem
def eight_times_rho_is_below_two_C_over_K():
    """C = 6 K rho + jm2 with K > 0, rho > 0, jm2 >= 0 gives 2 C / K >= 8 rho.

    So the max(8 rho, 2C/K) of fact_what_is_left is the second argument: S1 = 2 C / K, and the
    R >= 8 rho condition the pull bound needs is a consequence of R K >= 2 C, since 2C/K >= 8 rho.
    """
    with given(6 * _K * _rho + _jm2 == _C, _K > 0, _rho > 0, _jm2 >= 0 * _jm2):
        return show(8 * _rho <= 2 * _C / _K)


@theorem
def s1_is_the_closed_form_24_rho0_plus_two_jm2_over_K():
    """rho = 2 rho0 and rho0 W = P, so S1 = 2 C / K = 12 rho + 2 jm2 / K = 24 rho0 + 2 jm2 / K.

    This is the whole dependence of S1: on rho0 = P/W (masses, energy), on jm2 (L, masses, rho, d)
    and on K = G M (masses).  No number read off the later orbit enters.
    """
    with given(6 * _K * _rho + _jm2 == _C, _rho == 2 * _rho0, _K > 0):
        return show(24 * _rho0 + 2 * _jm2 / _K == 2 * _C / _K)


@theorem
def jm2_is_fixed_by_the_start():
    """jm2 = (2 L^2 + 4 mu12 rho^2 Tbar) / mu_f^2, with rho = 2 rho0 and rho0 W = P.

    The ingredients: L (kept), mu12, mu_f, K (masses), rho0 = P/W (masses, energy), Tbar = P/d
    (masses, hit distance).  So jm2, and with it S1, is a function of the exact input alone.
    """
    with given(
        _jm2 == (2 * _L2 + 4 * _mu12 * _rho**2 * _Tbar) / _muf**2,
        _rho == 2 * _rho0,
        _muf > 0,
    ):
        return show(_jm2 == (2 * _L2 + 16 * _mu12 * _rho0**2 * _Tbar) / _muf**2)


# ---------------------------------------------------------------------------------------------
# 3. M0: the strict pair floor from the spin.  (residual r49)
# ---------------------------------------------------------------------------------------------
# full leaf in m0-pair-floor-from-spin.chem.py.  Restated here so the M0 block is self-contained:
# (a) eps <= 0 gives r >= s^2/(2 kappa); (b) eps < 0 gives it strictly; (c) equality iff eps = 0
# and q.u = 0.  J4: |q x u|^2 <= |q|^2 |u|^2 (Lagrange identity).

_r = unknown("r", "m", above=0)
_kappa = unknown("kappa", "m^3 s^-2", above=0)
_s2 = unknown("s2 equals |s|^2", "m^4 s^-2", above=0)
_u2 = unknown("u2 equals |u|^2", "m^2 s^-2", above=0)


@theorem
def pair_floor_non_strict():
    """eps <= 0 and s2 <= r^2 u2 give 2 kappa r >= s2, that is r >= s2 / (2 kappa).  (J4.)"""
    with given(_u2 * _r <= 2 * _kappa, _s2 <= _r**2 * _u2):
        step = _r * (2 * _kappa - _u2 * _r) >= 0
        return show(2 * _kappa * _r >= _s2, using=[step])


@theorem
def pair_floor_strict_when_eps_below_zero():
    """eps < 0 gives the strict floor 2 kappa r > s2."""
    with given(_u2 * _r < 2 * _kappa, _s2 <= _r**2 * _u2):
        step = _r * (2 * _kappa - _u2 * _r) > 0
        return show(2 * _kappa * _r > _s2, using=[step])


@theorem
def equality_at_parabolic_pericentre():
    """At eps = 0 and q.u = 0 (parabolic pericentre) 2 kappa r = s2 exactly: the strict
    claim as written is false at the boundary, and the corrected (a) is sharp."""
    u2_par = 2 * _kappa / _r
    s2_par = _r**2 * u2_par
    return show(u2_par / 2 - _kappa / _r == 0 * _u2) and show(s2_par == 2 * _kappa * _r)


# ---------------------------------------------------------------------------------------------
# 4. M0/M2: the margin at a turn, the iff for a uniform margin, and the two exact counterexamples.
#    (residual r59)
# ---------------------------------------------------------------------------------------------
# The turn formula (m2-turn-margin-formula) gives, at every turn beyond S1 with a far body k, the
# sandwich (J4, the tide remainder; J5, `at_a_turn_the_pair_keeps_back`):
#     0.74 B_k / R <= u_k <= 1.01 B_k / R,   u_k = E_pair - E,   B_k = G m_k (m_i + m_j).
# B_k runs over the three bodies, so B_min = min_k B_k > 0 and B_max = max_k B_k.

_J = "kg m^2 s^-2"
_ut = unknown("u at the turn", _J, above=0)
_Bt = unknown("B_k at the turn", "kg m^3 s^-2", above=0)
_Rt = unknown("R at the turn", "m", above=0)
_S = unknown("S comma a size bound", "m", above=0)
_ee = unknown("e comma a margin", _J, above=0)
_Bmin = unknown("B_min", "kg m^3 s^-2", above=0)
_Bmax = unknown("B_max", "kg m^3 s^-2", above=0)


@theorem
def a_size_bound_gives_the_turn_margin():
    """Sandwich and R <= S give u >= 0.74 B_k / S.  (One turn.)"""
    with given(_ut >= 74 * _Bt / (100 * _Rt), _Rt <= _S, _S > 0):
        return show(_ut >= 74 * _Bt / (100 * _S))


@theorem
def the_turn_margin_gives_a_size_bound():
    """Sandwich and u >= e > 0 give R <= 1.01 B_k / e.  (One turn.)"""
    with given(_ut >= 74 * _Bt / (100 * _Rt), _ut <= 101 * _Bt / (100 * _Rt), _ut >= _ee, _ee > 0):
        return show(_Rt <= 101 * _Bt / (100 * _ee))


@theorem
def a_uniform_margin_is_the_same_as_bounded_turn_radii():
    """Over all turns, with B_k in [B_min, B_max]:

        (there is e > 0 with u >= e at every turn)  <=>  (there is S with R <= S at every turn).

    => : from u >= e and u <= 1.01 B_k / R, and B_k <= B_max, every turn has
         R <= 1.01 B_max / e =: S.  <= : from R <= S and u >= 0.74 B_k / R, and B_k >= B_min,
         every turn has u >= 0.74 B_min / S =: e > 0.

    Both bounds are uniform in the turn, so each implication at a single turn gives the
    quantifier over all turns.  The two one-turn steps are checked separately below.
    """
    # direction >= (size -> margin)
    with given(_ut >= 74 * _Bt / (100 * _Rt), _Rt <= _S, _Bt >= _Bmin, _S > 0):
        marg = show(_ut >= 74 * _Bmin / (100 * _S))
    # direction <= (margin -> size)
    with given(_ut <= 101 * _Bt / (100 * _Rt), _ut >= _ee, _Bt <= _Bmax, _ee > 0):
        size = show(_Rt <= 101 * _Bmax / (100 * _ee))
    return marg and size


@theorem
def no_iff_at_a_fixed_turn_high_side():
    """r59, made concrete: the false claim "u >= e <=> R <= 0.74 B_k / e" fails in the direction
    u >= e => R <= 0.74 B_k / e, at a state at the TOP of the sandwich.

    Take a turn with h = 0, so u = 1.01 B_k / R exactly (the top of (S)), and let e = B_k / R.
    Then u = 1.01 (B_k/R) >= e, and R > 0.74 B_k / e = 0.74 R.  So u >= e but R > C_k(e) =
    0.74 B_k / e.  Exact: no inequality at one turn turns a margin into a size with the constant
    of the size-to-margin direction.
    """
    R = unknown("R", "m", above=0)
    B = unknown("B_k", "kg m^3 s^-2", above=0)
    u = 101 * B / (100 * R)
    e = B / R
    c = 74 * B / (100 * e)
    return show(u >= e) and show(c < R)


@theorem
def no_iff_at_a_fixed_turn_low_side():
    """r59, the other direction: "R <= 1.01 B_k / e => u >= e" also fails, at a state at the
    BOTTOM of the sandwich.

    Take a turn with h at its maximum, so u = 0.74 B_k / R exactly, and let e = 1.01 B_k / R.
    Then R = 1.01 B_k / e, so R <= 1.01 B_k / e holds, but u = 0.74 (B_k/R) < e.  So a size bound
    does not give a margin with the constant of the margin-to-size direction.  Exact.
    """
    R = unknown("R", "m", above=0)
    B = unknown("B_k", "kg m^3 s^-2", above=0)
    u = 74 * B / (100 * R)
    e = 101 * B / (100 * R)
    c = 101 * B / (100 * e)
    return show(c >= R) and show(u < e)


# ---------------------------------------------------------------------------------------------
# 5. M2: the note-107 gate is a single closed test.  (residual r60)
# ---------------------------------------------------------------------------------------------
# The reduction (m2-gate-exact-decision, s2-switch-gate-all-levels): with f(y) = (A/y + B)^2 (A y^2
# + B h^2), K = 2 W M L^2, the gate holds at some t in (0,1) iff K > f(1) and K > f(1+h), because
# f is strictly decreasing on (0, h^(2/3)] and h >= 1.  The derivative identity is re-checked here;
# the table on the 195 starts is the one already computed in the two leaves.

_AA = unknown("A equals m_j m_k")
_BB = unknown("B equals m_i m_j plus m_k")
_yy = unknown("y")
_hh = unknown("h")


@theorem
def the_gate_ratio_polynomial_decreases_below_one():
    """y f'(y) - 2 f(y) = 2 A B (A + B y)(y^3 - h^2), so f' < 0 for 0 < y < h^(2/3).

    The identity is `the_ratio_polynomial_has_the_derivative_of_note_107` of
    m2-gate-exact-decision; re-stated here so the M2 block is self-contained.
    """
    f = (_AA + _BB * _yy) ** 2 * (_AA * _yy**2 + _BB * _hh**2)
    lhs = _yy * change(f, [(_yy, 1)]) - 2 * f
    rhs = 2 * _AA * _BB * (_AA + _BB * _yy) * (_yy**3 - _hh**2)
    return show(lhs == rhs)


@theorem
def the_gate_at_h_one_is_a_max_of_two_closed_forms():
    """At h = 1: f(1) = (A+B)^3 and f(2) = (A/2+B)^2 (4A+B).  The gate is K above both."""
    f1 = (_AA / 1 + _BB) ** 2 * (_AA * 1**2 + _BB * 1**2)
    f2 = (_AA / 2 + _BB) ** 2 * (_AA * 2**2 + _BB * 1**2)
    return show(f1 == (_AA + _BB) ** 3) and show(f2 == (_AA / 2 + _BB) ** 2 * (4 * _AA + _BB))


# ---------------------------------------------------------------------------------------------
# 6. Node M from M0, CORRECTED.  (was: "M0 and finitely many far-body identities give M")
# ---------------------------------------------------------------------------------------------
# The previous leaf claimed the assembly "M0 and finitely many identities => M", and used the step
# "every later turn has R_n <= S1".  A turn has R' = 0 AND R > S1, so R_n > S1: that step is false.
# In case (iii) of the dichotomy there are NO turns after T0; the turns are the finitely many ones
# before T0 (at most N+1 trips, N turns, N finite).  Each has a positive margin, and a finite set of
# positive numbers has a positive least.  So M0 gives M with no extra premise.
_held = unknown("minus E_pair n", _J)
_lost = unknown("W equals minus E", _J, above=0)
_Bn = unknown("B at turn n", "kg m^3 s^-2", above=0)
_Rn0 = unknown("R at turn n", "m", above=0)


@theorem
def at_a_turn_the_margin_is_positive():
    """At every turn `at_a_turn_the_pair_keeps_back` gives -E_pair(n) <= W - B_n / (4 R_n), and
    the right side is below W because B_n > 0 and R_n > 0.  So the margin u_n = -E_pair(n) - W
    is above B_n / (4 R_n) > 0.  (J6.)
    """
    with given(_held <= _lost - _Bn / (4 * _Rn0), _Bn > 0, _Rn0 > 0):
        return show(_lost - _held > 0)


@theorem
def a_finite_set_of_positive_margins_has_a_positive_least():
    """The arithmetic of "finitely many turns share one margin": if u_1 > 0 and u_2 > 0 then the
    least of the two is above 0.  Induction gives the finite case, and case (iii) has finitely
    many turns (the hand join).  So no bound R_n <= S1 is needed and no finite-identities premise
    is needed: the finiteness alone supplies one e.

    Both orderings are checked, so the least is covered whichever it is.
    """
    m1 = unknown("u at turn 1", _J, above=0)
    m2 = unknown("u at turn 2", _J, above=0)
    with given(m1 > 0, m2 > 0, m1 <= m2):
        first = show(m1 > 0)
    with given(m1 > 0, m2 > 0, m2 <= m1):
        second = show(m2 > 0)
    return first and second


@theorem
def finitely_many_turns_give_a_common_margin():
    """Each turn has -E_pair(n) <= W - B_n / (4 R_n).  With R_n <= S (S the finite maximum of the
    turn radii, which exists as there are finitely many turns, each at a finite R) and B_n >= B > 0
    for all n, e = B / (4 S) is one margin at every turn.  (J6: at_a_turn_the_pair_keeps_back.)
    """
    B = unknown("B comma the least far minus body constant", "kg m^3 s^-2", above=0)
    with given(
        _held <= _lost - _Bn / (4 * _Rn0),
        _Rn0 <= _S,
        _Bn >= B,
    ):
        return show(_held <= _lost - B / (4 * _S))


@theorem
def the_m_node_from_m0():
    """Node M, in the case M0 covers (case (iii) of the last-trip dichotomy).

    Case (iii) has finitely many turns, each with a positive margin
    (at_a_turn_the_margin_is_positive), and a finite set of positive numbers has a positive least
    (a_finite_set_of_positive_margins_has_a_positive_least).  So one e > 0 works at every turn:
    the margin at every turn (= STAY, by `staying_is_the_margin_at_every_turn`) holds.  This is the
    cross-node implication M0 => M, with NO finite-identities premise.

    The turn radii are bounded by the finite maximum of the finitely many R_n, so no S1 bound on
    R_n is used (finitely_many_turns_give_a_common_margin states the arithmetic with that maximum).

    M1 and M2 are needed only for case (i) (infinitely many turns), where M0 fails; both are open
    outside H (see the .md).  So this implication is proved but it does not close node M.
    """
    return (
        at_a_turn_the_margin_is_positive()
        and a_finite_set_of_positive_margins_has_a_positive_least()
        and finitely_many_turns_give_a_common_margin()
    )


# ---------------------------------------------------------------------------------------------
# 7. M2: the frozen reduction, Case II.  (residual r58)
# ---------------------------------------------------------------------------------------------
# m2-frozen-reduces-to-M1 shows (with an exact escaping start) that the Case-II diameter bound is
# false, and that what is left of Case II is M1 for the fixed pair {i,j}.  The arithmetic that is
# checkable is the mass inequality L1 (m_i > 2 m_k) and the frozen/vacuous identities.


@theorem
def case_two_forces_a_heavy_middle_body():
    """d > G0 and 2 W d <= m_i m_j give m_i > 2 m_k.  (L1 of m2-frozen-reduces-to-M1.)

    1 - B^2 D / K lies in (0,1), so G0 = A / (W (1 - ...)) > A / W = m_j m_k / W, so d W > m_j m_k.
    With 2 W d <= m_i m_j this gives 2 m_j m_k < m_i m_j, and m_j > 0 gives m_i > 2 m_k.
    """
    _mi = unknown("m_i", "kg", above=0)
    _mj = unknown("m_j", "kg", above=0)
    _mk = unknown("m_k", "kg", above=0)
    _Wd = unknown("W d", "kg^2", above=0)
    with given(_Wd > _mj * _mk, 2 * _Wd <= _mi * _mj, _mj > 0):
        return show(_mi > 2 * _mk)


@main
def show_it():
    print("M0 confinement, S1 start-formula, pair floor, turn iff, gate, M0=>M: all checked")


# Prints:
#
#     M0 confinement, S1 start-formula, pair floor, turn iff, gate, M0=>M: all checked
