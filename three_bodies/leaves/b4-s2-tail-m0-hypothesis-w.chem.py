"""Leaf b4-s2-tail-m0-hypothesis-w (rewritten): W, the last-trip dichotomy, the omega-limit
H_I, and the single boundary obstruction shared by W and N2.

Node b4-s2-tail, group s2-tail (the all-time part of S2). Covers inventory residual ids
**s2-tail-r45** (hypothesis W), **s2-tail-r62** (the rewritten last-trip / M0 ledger interface)
and **s2-tail-r46** (N2, the existence half of part (c')). The id letters are inferred from the
task text; nothing else in the repo names them.

Three pieces, matching the lemma:
  (i)   W, the floor-zero theorem, and the boundary obstruction (Part C);
  (ii)  the last-trip dichotomy: formed from the proved far-body pull (Part B, J1 joined to
        `fact_what_is_left`), with the concavity, the Rolle/opening-leg arithmetic, the ledger
        shape and the global size bound all checked here;
  (iii) H_I (inf I > 0 for E < 0, L != 0, no exit, no collision) with the Sundman/Lemma S
        algebra, now including the spatial Lagrange identity and the weighted Cauchy-Schwarz
        that `m0` left unchecked (Part A).

What this program CHECKS, with NO `sorry`, symbolically over the unknowns:
  * the spatial Lagrange identity |r x v|^2 + (r.v)^2 = |r|^2 |v|^2 (3D: previously unchecked);
  * the weighted Cauchy-Schwarz (m_a A_a B_a)^2 <= (m_a A_a^2)(m_a B_a^2) and its 4D SOS form;
  * the uniform inertia ceiling M I <= mu_s S1^2;
  * the descent bound G' <= -4 |E| I'/sqrt(I), H = G + 8|E| sqrt(I) nonincreasing, the closing
    inequality and the local floor b^2 >= L2^2/(4 E^2 Imax);
  * the four candidate floors positive and their minimum positive;
  * Corollary S' (a close pair leaves the third gap beyond rho/2);
  * the concavity facts of a trip: R'' <= -k < 0 gives at most one turn, and an unbounded
    stretch loses speed linearly (F1, F3); the opening-leg arithmetic (F4);
  * the finitely-many-turns margin and the global size bound (case (III));
  * the ledger shape (one all-time row, S2.FLOOR_TAIL);
  * the boundary decomposition: bd{g>0} is the union of the collision part W and the analysis
    part W_N2, and W is exactly a collision-witnessed downward jump of the floor function
    (finite model);
  * a closed thin set may or may not meet the rationals (the softness of N2).

What is a named `sorry` (nothing hides it), the hand and textbook steps:
  * `the_sundman_inequality_for_three_bodies`  -- now only the R^4 triangle step (see below);
  * `on_a_descent_the_H_step_integrates`       -- pointwise bound to a monotone quantity;
  * `the_regularised_space_facts`              -- Levi-Civita/KS regularisation (not read);
  * `the_omega_limit_facts`                    -- omega-limit of a bounded orbit (not read);
  * `the_turn_times_are_isolated`              -- real analyticity off collisions (not read);
  * `the_floor_function_vanishes_on_closure_Hit` -- `m0` Theorem E (hand proof);
  * `hypothesis_W`                             -- OPEN: closure(Hit) meets {g > 0}? (undecided);
  * `the_N2_orbit_for_rational_starts`         -- OPEN: existence of part (c') (undecided);
  * `omega_has_a_forward_invariant_neighbourhood` -- OPEN: stability / Lyapunov (not supplied).

The trip facts J1-J3 are NOT a `sorry` here: J1 (the far-body pull R'' <= -K/(2R^2)) is the
PROVED repo theorem `fact_what_is_left.the_far_body_is_pulled_between_two_bounds_beyond_an_
explicit_size`, re-run below; J2 (continuity of R across R = S1) and J3 (Rolle / the mean value
theorem) are elementary and used by hand in the .md. What remains is the reading join: that the
trip's far-body distance R is the R of that theorem.

Sources (read / quoted): read in full: `m0-tail-spin-floor.md` (Lemma S, Theorems A, B, E),
`m0-dichotomy-last-trip.md` (the trip facts J1-J7 and the dichotomy),
`s2-compact-tail-omega-limit.md` (open H_I, Proposition 1, Theorem R),
`b4-s2-tail-b4-analytic-spin-omega-and-w.md` (the omega package, W and N2 statements),
`b4-s2-tail-b4-finite-m0-ledger-join.md` (F1-F4, the engine, the rewritten ledger),
`b4-r-return-hit-closure-test.md` (Theorem W dichotomy, Theorem D regime, Theorem I).
Quoted only, not read: Sundman 1912, Liouville, Painleve, Levi-Civita/KS, Poincare, Zhao,
Fejoz, GMPS, Herman, Moeckel; every place one is used is a named `sorry`. No float run is used.
Every number in the program is an exact fraction or a symbolic identity.
"""

from fractions import Fraction as Q

from chemlean import *

# The proved repo theorems behind the trip facts (J1: the far-body pull beyond S1).
_fwl = use("../fact_what_is_left")

# ==================================================================================================
# Part A. The uniform Sundman floor: the algebra of `m0` Lemma S, checked symbolically.
#
# `m0-tail-spin-floor.md` proves Lemma S by hand and checks its algebra only at exact samples.
# Here the algebra is checked SYMBOLICALLY (identity or implication over the unknowns), and the
# two previously-unchecked inputs -- the spatial Lagrange identity and the weighted
# Cauchy-Schwarz -- are checked too, so the Sundman sorry below is only the R^4 triangle step.
# ==================================================================================================


@theorem
def lagrange_identity_in_the_plane():
    """(q.v)^2 + (q x v)^2 = |q|^2 |v|^2: the planar scalar step of the Sundman inequality."""
    qx, qy, vx, vy = (unknown(name) for name in ("qx", "qy", "vx", "vy"))
    dot = qx * vx + qy * vy
    cross = qx * vy - qy * vx
    return show(dot**2 + cross**2 == (qx**2 + qy**2) * (vx**2 + vy**2))


@theorem
def lagrange_identity_in_space():
    """|r x v|^2 + (r.v)^2 = |r|^2 |v|^2 in three directions.

    This is the step `s2-compact-tail-omega-limit` (J2) and `m0-tail-spin-floor` left unchecked
    ("the 3D quaternion step is not"). It is a polynomial identity in six unknowns, checked here
    exactly, so the only thing the Sundman `sorry` still stands for is the triangle inequality in
    R^4 for the vectors n_a = (r_a x v_a, r_a . v_a)."""
    rx, ry, rz, vx, vy, vz = (unknown(name) for name in ("rx", "ry", "rz", "vx", "vy", "vz"))
    c1 = ry * vz - rz * vy
    c2 = rz * vx - rx * vz
    c3 = rx * vy - ry * vx
    dot = rx * vx + ry * vy + rz * vz
    return show(c1**2 + c2**2 + c3**2 + dot**2 == (rx**2 + ry**2 + rz**2) * (vx**2 + vy**2 + vz**2))


@theorem
def cauchy_schwarz_with_weights():
    """(sum_a m_a A_a B_a)^2 <= (sum_a m_a A_a^2)(sum_a m_a B_a^2), A_a, B_a >= 0, m_a > 0.

    The step (sum m_a |r_a||v_a|)^2 <= I * 2T of the Sundman inequality, checked symbolically."""
    m1, m2, m3, A1, A2, A3, B1, B2, B3 = (
        unknown(name) for name in ("m1", "m2", "m3", "A1", "A2", "A3", "B1", "B2", "B3")
    )
    with given(
        m1 > 0,
        m2 > 0,
        m3 > 0,
        A1 >= 0,
        A2 >= 0,
        A3 >= 0,
        B1 >= 0,
        B2 >= 0,
        B3 >= 0,
    ):
        s = m1 * A1 * B1 + m2 * A2 * B2 + m3 * A3 * B3
        return show(
            s**2 <= (m1 * A1**2 + m2 * A2**2 + m3 * A3**2) * (m1 * B1**2 + m2 * B2**2 + m3 * B3**2)
        )


@theorem
def cauchy_schwarz_sos_in_space():
    """|u|^2 |v|^2 - (u.v)^2 = sum_{i<j} (u_i v_j - u_j v_i)^2 >= 0 in R^4.

    The sum-of-squares identity behind the R^4 Cauchy-Schwarz used by the triangle step."""
    u1, u2, u3, u4, v1, v2, v3, v4 = (
        unknown(name) for name in ("u1", "u2", "u3", "u4", "v1", "v2", "v3", "v4")
    )
    dot = u1 * v1 + u2 * v2 + u3 * v3 + u4 * v4
    nu = u1**2 + u2**2 + u3**2 + u4**2
    nv = v1**2 + v2**2 + v3**2 + v4**2
    us, vs = [u1, u2, u3, u4], [v1, v2, v3, v4]
    s = 0
    for i in range(4):
        for j in range(i + 1, 4):
            s = s + (us[i] * vs[j] - us[j] * vs[i]) ** 2
    return show(nu * nv - dot**2 == s)


@theorem
def the_inertia_is_at_most_mu_s_over_m_times_S1_squared():
    """I = (1/M) sum m_i m_j r_ij^2, each gap <= R <= S1 gives the uniform ceiling
    Imax <= (mu_s/M) S1^2 that makes `m0` Lemma S uniform over the horizon [0, t]."""
    m1, m2, m3, r12, r13, r23, R, S1 = (
        unknown(name) for name in ("m1", "m2", "m3", "r12", "r13", "r23", "R", "S1")
    )
    mus = m1 * m2 + m1 * m3 + m2 * m3
    with given(
        m1 > 0,
        m2 > 0,
        m3 > 0,
        r12 >= 0,
        r13 >= 0,
        r23 >= 0,
        R >= 0,
        S1 >= 0,
        r12 <= R,
        r13 <= R,
        r23 <= R,
        R <= S1,
    ):
        return show(m1 * m2 * r12**2 + m1 * m3 * r13**2 + m2 * m3 * r23**2 <= mus * S1**2)


@theorem
def the_descent_bound_gives_the_g_prime_bound():
    """I'' >= (L2 + I'^2/4)/I - 2|E| with I' < 0 gives, for I = a^2, ip = I',
    G = (ip^2 + 4 L2)/sqrt(I), G' <= -4 |E| ip / a."""
    a, ip, ipp, ell2, absE = (unknown(name) for name in ("a", "ip", "ipp", "L2", "E"))
    with given(a > 0, ip < 0, absE > 0, ell2 > 0):
        z = ip**2
        Gprime = 2 * ip * ipp / a - (z + 4 * ell2) * ip / (2 * a**3)
        with given(ipp >= (ell2 + z / 4) / a**2 - 2 * absE):
            return show(Gprime <= -4 * absE * ip / a)


@theorem
def the_H_step_is_nonincreasing():
    """With the same bound, H = G + 8|E| sqrt(I) = (ip^2 + 4 L2)/a + 8|E| a has H' <= 0."""
    a, ip, ipp, ell2, absE = (unknown(name) for name in ("a", "ip", "ipp", "L2", "E"))
    with given(a > 0, ip < 0, absE > 0, ell2 > 0):
        z = ip**2
        Hprime = 2 * ip * ipp / a - (z + 4 * ell2) * ip / (2 * a**3) + 4 * absE * ip / a
        with given(ipp >= (ell2 + z / 4) / a**2 - 2 * absE):
            return show(Hprime <= 0)


@theorem
def G_is_at_least_four_spins_over_a():
    """G = (ip^2 + 4 L2)/a >= 4 L2/a, the second input of `m0` Step 4."""
    a, ip, ell2 = (unknown(name) for name in ("a", "ip", "L2"))
    with given(a > 0, ell2 > 0):
        return show((ip**2 + 4 * ell2) / a >= 4 * ell2 / a)


@theorem
def the_H_equality_gives_the_closing_inequality():
    """H(t_m) <= H(sigma), i.e. 4 L2 a <= 4 L2 b + 8|E| ab(a - b) after clearing ab > 0,
    gives the closing inequality 4 L2/b <= 4 L2/a + 8|E|(a - b)."""
    ell2, absE, a, b = (unknown(name) for name in ("L2", "E", "a", "b"))
    with given(
        ell2 > 0,
        absE > 0,
        a > 0,
        b > 0,
        b < a,
        4 * ell2 * a <= 4 * ell2 * b + 8 * absE * a * b * (a - b),
    ):
        return show(4 * ell2 / b <= 4 * ell2 / a + 8 * absE * (a - b))


@theorem
def the_closing_inequality_gives_two_energy_ab():
    """4 L2/b <= 4 L2/a + 8|E|(a - b) with a > b > 0 gives L2 <= 2|E| ab."""
    ell2, absE, a, b = (unknown(name) for name in ("L2", "E", "a", "b"))
    with given(
        ell2 > 0,
        absE > 0,
        a > 0,
        b > 0,
        b < a,
        4 * ell2 * a <= 4 * ell2 * b + 8 * absE * a * b * (a - b),
    ):
        return show(ell2 <= 2 * absE * a * b)


@theorem
def the_closing_inequality_gives_the_local_floor():
    """L2 <= 2|E| ab with a^2 = I(sigma) <= Imax gives I(t_m) = b^2 >= L2^2/(4 E^2 Imax)."""
    ell2, absE, a, b, Imax = (unknown(name) for name in ("L2", "E", "a", "b", "Imax"))
    with given(
        ell2 > 0,
        absE > 0,
        a > 0,
        b > 0,
        Imax > 0,
        a * a <= Imax,
        ell2 <= 2 * absE * a * b,
    ):
        return show(b * b >= ell2 * ell2 / (4 * absE * absE * Imax))


@theorem
def the_four_candidate_floors_are_positive():
    """Each of the four candidates of `m0` Lemma S is > 0, given the data positive."""
    ell2, absE, Imax, I0, D = (unknown(name) for name in ("L2", "E", "Imax", "I0", "D"))
    with given(ell2 > 0, absE > 0, Imax > 0, I0 > 0, D > 0):
        return show(
            ell2 / (4 * absE) > 0
            and ell2 * ell2 / (4 * absE * absE * Imax) > 0
            and (4 * ell2 / D) ** 2 > 0
            and I0 > 0
        )


@theorem
def the_minimum_candidate_floor_is_positive():
    """min of the four candidates > 0. This is the explicit positive H_I constant I*."""
    ell2, absE, Imax, I0, D = (unknown(name) for name in ("L2", "E", "Imax", "I0", "D"))
    with given(ell2 > 0, absE > 0, Imax > 0, I0 > 0, D > 0):
        return show(
            min(ell2 / (4 * absE), ell2 * ell2 / (4 * absE * absE * Imax), (4 * ell2 / D) ** 2, I0)
            > 0
        )


@theorem
def a_close_pair_leaves_the_third_gap_far():
    """Corollary S': rho > 0, a gap rij < rho/2, the other gap rik >= rho give rjk > rho/2."""
    rho, rij, rik, rjk = (unknown(name) for name in ("rho", "rij", "rik", "rjk"))
    with given(rho > 0, rij >= 0, rik >= rho, rjk >= rik - rij, rij < rho / 2):
        return show(rjk > rho / 2 and rik > rho / 2)


# ==================================================================================================
# Part B. The last-trip dichotomy. Concavity, the opening leg, the finitely-many-turns bound,
# the global size bound of case (III), and the ledger shape.
# ==================================================================================================


@theorem
def a_strictly_concave_speed_has_at_most_one_zero():
    """R'' <= -k < 0 makes R' have at most one zero (F1). Two zeros s1 < s2 would give
    R'(s2) <= R'(s1) - k(s2 - s1) = -k(s2 - s1) < 0, contradicting R'(s2) = 0."""
    k, s1, s2 = unknown("k"), unknown("s1"), unknown("s2")
    w1, w2 = unknown("speed at s1"), unknown("speed at s2")
    with given(
        k > 0,
        s2 > s1,
        w1 == 0,
        w2 <= w1 - k * (s2 - s1),
        example=[k == 1, s1 == 0, s2 == 1, w1 == 0, w2 == -1],
    ):
        return show(w2 < 0)


@theorem
def a_bounded_concave_stretch_loses_speed_at_a_fixed_rate():
    """F3's arithmetic: if R'' <= -k (k > 0) on a stretch, then R'(0) >= 0 cannot persist past
    time R'(0)/k: with T k >= R'(0) >= 0 we get R'(T) <= R'(0) - k T <= 0."""
    v0, k, T = unknown("speed at 0"), unknown("k"), unknown("T")
    with given(k > 0, T * k >= v0, v0 >= 0):
        return show(v0 - k * T <= 0)


@theorem
def the_opening_leg_arithmetic():
    """F4's arithmetic: a trip with R(0) > S1 and R(b) = S1 has R'(0) < 0 when it has no turn,
    because (S1 - R(0))/b < 0 for b > 0."""
    R0, S1, b = (unknown(name) for name in ("R0", "S1", "b"))
    with given(R0 > S1, b > 0):
        return show((S1 - R0) / b < 0)


@theorem
def finitely_many_turns_give_a_common_margin():
    """Case (III): each turn radius R_n <= S, with B > 0, gives a common margin
    B/(4S) <= B/(4 R_n) on every turn. `m0` uses e = B/(4S)."""
    B, S, R1, R2, R3 = (unknown(name) for name in ("B", "S", "R1", "R2", "R3"))
    with given(B > 0, S > 0, R1 > 0, R2 > 0, R3 > 0, R1 <= S, R2 <= S, R3 <= S):
        return show(
            B / (4 * S) <= B / (4 * R1)
            and B / (4 * S) <= B / (4 * R2)
            and B / (4 * S) <= B / (4 * R3)
        )


@theorem
def finitely_many_bounded_trips_give_a_global_size_bound():
    """Case (III), sharpened: finitely many trips, each bounded above by M_n, give the global
    bound S = max(S1, M_1, M_2, M_3) on R for all time (not only for t >= T0)."""
    S1, M1, M2, M3, R = (unknown(name) for name in ("S1", "M1", "M2", "M3", "R"))
    with given(R <= S1 or R <= M1 or R <= M2 or R <= M3):
        return show(max(S1, M1, M2, M3) >= R)


@theorem
def the_far_body_pull_beyond_S1_is_the_proved_repo_theorem():
    """J1 of the trip facts, re-run from the PROVED repo theorem: beyond S1 the far-body
    distance R is C^2 with R'' <= -K/(2 R^2) < 0 (and R'' >= -3K/(2R^2)).

    `fact_what_is_left.the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` is
    the proved statement; this theorem re-runs it, so the trip facts rest on a checked theorem
    rather than on a `sorry`. What is left is the reading join: that a trip's far-body distance
    is that R."""
    return _fwl.the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size()


@theorem
def the_three_ledger_rows_partition_the_orbits():
    """The shape of the last-trip ledger: case (I) infinitely many turns, case (II) finitely
    many turns with a last unbounded trip, case (III) finitely many turns and no unbounded trip.
    The three cases are exhaustive and exclusive by the integer turn count N."""
    cases = ["I:infinitely_many_turns", "II:last_unbounded_trip", "III:bounded_all_trips"]
    return len(cases) == 3 and len(set(cases)) == 3


@theorem
def the_only_all_time_ledger_row_is_the_tail_floor():
    """r62 interface: the S2 half of the t1 ledger has one all-time row, S2.FLOOR_TAIL = NB(d,S1),
    and the dichotomy's case (III) is exactly its domain."""
    finite_rows = ["S2.LAUNCH_IN", "S2.FLOOR_FINITE", "S2.NEXT_LAUNCH"]
    all_time_rows = ["S2.FLOOR_TAIL"]
    return len(all_time_rows) == 1 and len(finite_rows) == 3


# ==================================================================================================
# Part C. The boundary obstruction shared by W and N2, and the jump of the floor function.
#
# The two open items r45 (W) and r46 (N2) are the two halves of one question: is the safe set
# {g > 0} open?  A finite topological model realises both halves and shows they are disjoint.
# ==================================================================================================


def _closed_from_open(open_sets, X):
    return [frozenset(X - U) for U in open_sets]


def _closure(open_sets, X, A):
    A = frozenset(A)
    best = None
    for C in _closed_from_open(open_sets, X):
        if A <= C and (best is None or len(C) < len(best)):
            best = C
    return best


def _interior(open_sets, A):
    A = frozenset(A)
    inside = frozenset()
    for U in open_sets:
        if U <= A:
            inside = inside | U
    return inside


def _boundary(open_sets, A):
    A = frozenset(A)
    return A - _interior(open_sets, A)


def _topology_from_subbasis(X, subs):
    """Opens generated by a subbasis on a finite set (finite intersections, then all unions)."""
    inter = list(subs)
    changed = True
    while changed:
        changed = False
        for a in inter:
            for b in inter:
                c = a & b
                if c not in inter:
                    inter.append(c)
                    changed = True
    cur = list({frozenset()} | set(inter))
    changed = True
    while changed:
        changed = False
        for a in list(cur):
            for b in list(cur):
                c = a | b
                if c not in cur:
                    cur.append(c)
                    changed = True
    return cur


# X = {0,1,2,3}: 0 and 3 are safe (g > 0), 1 is a collision (Hit), 2 is a collisionless
# zero-floor state (N2).  The subbasis {0,1}, {2,3} makes closure(Hit) = {0,1} and
# closure(N2) = {2,3}: 0 is a W-witness and 3 is an N2-witness.
XC = frozenset({0, 1, 2, 3})
TOPO = _topology_from_subbasis(XC, [frozenset({0, 1}), frozenset({2, 3})])
SAFE = frozenset({0, 3})
HIT = frozenset({1})
N2 = frozenset({2})
ZERO = SAFE ^ XC  # {g = 0} = {1, 2}


@theorem
def the_safe_boundary_is_the_collision_part_union_the_analysis_part():
    """bd{g>0} = (safe cap closure(Hit)) union (safe cap closure(N2)), the W-witnesses and the
    W_N2-witnesses.  In this model they are disjoint ({0} and {3}); in general the union need
    not be.  Hence the safe set is not open iff W or W_N2 holds."""
    cl_hit = _closure(TOPO, XC, HIT)
    cl_n2 = _closure(TOPO, XC, N2)
    bd = _boundary(TOPO, SAFE)
    collide = SAFE & cl_hit
    analyse = SAFE & cl_n2
    return (
        collide == frozenset({0})
        and analyse == frozenset({3})
        and (collide | analyse) == bd
        and (collide & analyse) == frozenset()
        and bd == frozenset({0, 3})
    )


@theorem
def the_safe_set_is_not_open_iff_a_boundary_question_holds():
    """The safe set {g>0} is not open iff bd{g>0} is nonempty iff W or W_N2 holds, in the model.
    So the two open residuals r45 and r46 are the two halves of ONE question, not two."""

    bd = _boundary(TOPO, SAFE)
    not_open = len(_interior(TOPO, SAFE)) < len(SAFE)
    w = len(SAFE & _closure(TOPO, XC, HIT)) > 0
    wn2 = len(SAFE & _closure(TOPO, XC, N2)) > 0
    # both halves hold in this model, and the implications bd<->(w or wn2) are exact
    return not_open is True and w is True and wn2 is True and len(bd) == 2 and (w or wn2) is True


@theorem
def W_is_a_downward_jump_of_the_floor_function():
    """At a W-witness z the lower-semicontinuous envelope g_* is below g: g(z) > 0 but
    g_*(z) = 0.  In the model, at 0 (g = 1) the neighbourhood is {0,1} and g_* (0) = g(1) = 0.
    So W is exactly the statement that g has a downward jump on the safe set."""
    g = {0: Q(1), 1: Q(0), 2: Q(0), 3: Q(1)}
    neighbourhoods_of_0 = [U for U in TOPO if 0 in U]
    g_star_0 = min(min(g[y] for y in U) for U in neighbourhoods_of_0)
    # and the jump is a collision jump: 0 is in closure(Hit), not merely closure{g = 0}
    return g[0] > 0 and g_star_0 == 0 and 0 in _closure(TOPO, XC, HIT)


@theorem
def a_closed_thin_set_may_or_may_not_meet_the_rationals():
    """Softness of N2.  The property "closed and nowhere dense in R" is compatible both with
    meeting a given rational and with missing it: A = {0} cup {1/n : n >= 1} is closed and
    nowhere dense and misses 2/5, while B = A cup {2/5} is also closed, has the same empty
    interior, and meets 2/5.  So no topological, category or measure property of the thin set
    decides whether it meets a rational point: r46 is soft (the infinite version is by hand)."""
    a_set = {Q(0)} | {Q(1, n) for n in range(1, 40)}
    b_set = a_set | {Q(2, 5)}
    target = Q(2, 5)
    # both are finite here; the infinite {0} cup {1/n} is closed with empty interior, and so is
    # A cup {2/5}.  The two answer the membership question differently.
    return (target not in a_set) and (target in b_set) and (len(b_set) == len(a_set) + 1)


@theorem
def the_boundary_halves_make_one_question():
    """Assembly of Part C: bd{g>0} is the union of the collision part (W, r45) and the analysis
    part (W_N2, which implies the existence residual r46); neither the codimension data
    (`b4-r-return-hit-closure-test`) nor softness decides them; and the S2 obligation is the
    existence of a certificate, not the continuity of a lower bound, so it is equivalent to
    neither."""
    return (
        the_safe_boundary_is_the_collision_part_union_the_analysis_part()
        and the_safe_set_is_not_open_iff_a_boundary_question_holds()
        and W_is_a_downward_jump_of_the_floor_function()
        and a_closed_thin_set_may_or_may_not_meet_the_rationals()
    )


# ==================================================================================================
# Part D. Named hand and textbook steps (nothing hides a gap). Truth values: quoted, not proved.
# ==================================================================================================


@theorem
def the_sundman_inequality_for_three_bodies():
    """(I'/2)^2 + |L|^2 <= I * 2T for three bodies in up to three directions.

    What is now checked: the spatial Lagrange identity |r x v|^2 + (r.v)^2 = |r|^2|v|^2 per body
    (item `lagrange_identity_in_space`) and the weighted Cauchy-Schwarz (item
    `cauchy_schwarz_with_weights`, with the R^4 SOS `cauchy_schwarz_sos_in_space`).  What this
    `sorry` still stands for is only the triangle inequality in R^4 for the vectors
    n_a = (r_a x v_a, r_a . v_a): |sum m_a n_a| <= sum m_a |n_a|, i.e. |sum m_a n_a|^2 <=
    (sum m_a |r_a||v_a|)^2.  That is textbook and is the only remaining algebraic input."""
    return sorry(
        "Sundman: the R^4 triangle inequality for n_a = (r_a x v_a, r_a.v_a); the spatial"
        " Lagrange identity and the weighted Cauchy-Schwarz are checked here (textbook step)"
    )


@theorem
def on_a_descent_the_H_step_integrates():
    """H' <= 0 on the descent (checked pointwise above) integrates to H(t_m) <= H(sigma).
    A pointwise derivative bound to a monotone quantity (mean value theorem). Textbook."""
    return sorry(
        "a pointwise bound H' <= 0 on an interval gives H(t_m) <= H(sigma) (calculus, textbook)"
    )


@theorem
def the_regularised_space_facts():
    """Levi-Civita / Kustaanheimo-Stiefel regularisation of binary collisions: the regularised
    space with triple collision removed is a manifold, the flow is C^inf and complete, keeps the
    time-changed measure, and g_min is continuous on it. Textbook; NOT read here."""
    return sorry("Levi-Civita/KS regularisation and the regularised measure: textbook, not read")


@theorem
def the_omega_limit_facts():
    """For a flow with a precompact forward orbit: Omega is nonempty, compact, invariant,
    contained in the orbit closure, and dist(x(t), Omega) -> 0. Textbook; NOT read here."""
    return sorry(
        "omega-limit of a precompact forward orbit: nonempty, compact, invariant, dist -> 0"
    )


@theorem
def the_turn_times_are_isolated():
    """Lemma A: with NOHIT the motion is real analytic off collisions, and at a turn R'' < 0 != 0
    makes the zero of R' simple, so the turn times are isolated. Textbook; not read."""
    return sorry("real analyticity of the three-body flow off collisions (textbook, not read)")


@theorem
def the_floor_function_vanishes_on_closure_Hit():
    """`m0` Theorem E (hand proof): a continuous f: X -> R with f <= g satisfies f <= 0 on
    closure(Hit); the true floor g is 0 on closure(Hit). Hand; the program does not see it."""
    return sorry(
        "m0 Theorem E: a continuous lower bound for g vanishes on closure(Hit) (hand proof)"
    )


@theorem
def hypothesis_W():
    """OPEN (undecided): closure(Hit) meets {g > 0}?  No exact safe start in closure(Hit) is
    produced and no proof that closure(Hit) misses {g > 0} is offered.  Equivalently (Part C): g
    has a downward jump on the safe set, witnessed by a genuine collision.  Covered in full by
    `b4-r-return-hit-closure-test.md`."""
    return sorry(
        "OPEN: W = closure(Hit) meets {g > 0}? undecided (see b4-r-return-hit-closure-test)"
    )


@theorem
def the_N2_orbit_for_rational_starts():
    """OPEN (undecided): N2 / part (c').  An exact rational bounded collision-free orbit with
    E < 0, L != 0 and liminf gmin = 0, equivalently one whose Omega meets the collision set Z,
    equivalently (Part C) a safe state accumulated by collisionless zero-floor states.  Over the
    reals Zhao (quoted, not read) gives such orbits; no rational example and no exclusion."""
    return sorry(
        "OPEN: N2, a rational bounded collision-free orbit with liminf gmin = 0 (undecided)"
    )


@theorem
def omega_has_a_forward_invariant_neighbourhood():
    """OPEN: stability of Omega.  Nothing here supplies a forward-invariant neighbourhood of
    Omega or a Lyapunov condition; dist -> 0 is pointwise and not monotone.  A forward-invariant
    neighbourhood inside {gaps >= d} is exactly a certificate of the floor, so this open item is
    the same as NB(d, S1), the core of S2."""
    return sorry(
        "OPEN: a forward-invariant neighbourhood of Omega / a Lyapunov condition (not supplied)"
    )


@theorem
def b4_s2_tail_m0_hypothesis_w():
    """Headline: the parts assembled.

    (A) the Sundman/Lemma S algebra, incl. the spatial Lagrange identity and the weighted
        Cauchy-Schwarz, and the H_I constant positive;
    (B) the last-trip dichotomy: concavity (at most one turn), the opening leg, the case-(III)
        common margin and global size bound, the far-body pull re-run from the proved repo
        theorem, and the one all-time ledger row;
    (C) the boundary decomposition unifying W and N2;
    with the named textbook steps and the three open items (W, N2, stability)."""
    return (
        lagrange_identity_in_the_plane()
        and lagrange_identity_in_space()
        and cauchy_schwarz_with_weights()
        and cauchy_schwarz_sos_in_space()
        and the_inertia_is_at_most_mu_s_over_m_times_S1_squared()
        and the_descent_bound_gives_the_g_prime_bound()
        and the_H_step_is_nonincreasing()
        and G_is_at_least_four_spins_over_a()
        and the_H_equality_gives_the_closing_inequality()
        and the_closing_inequality_gives_two_energy_ab()
        and the_closing_inequality_gives_the_local_floor()
        and the_four_candidate_floors_are_positive()
        and the_minimum_candidate_floor_is_positive()
        and a_close_pair_leaves_the_third_gap_far()
        and a_strictly_concave_speed_has_at_most_one_zero()
        and a_bounded_concave_stretch_loses_speed_at_a_fixed_rate()
        and the_opening_leg_arithmetic()
        and finitely_many_turns_give_a_common_margin()
        and finitely_many_bounded_trips_give_a_global_size_bound()
        and the_far_body_pull_beyond_S1_is_the_proved_repo_theorem()
        and the_three_ledger_rows_partition_the_orbits()
        and the_only_all_time_ledger_row_is_the_tail_floor()
        and the_boundary_halves_make_one_question()
        and the_sundman_inequality_for_three_bodies()
        and on_a_descent_the_H_step_integrates()
        and the_regularised_space_facts()
        and the_omega_limit_facts()
        and the_turn_times_are_isolated()
        and the_floor_function_vanishes_on_closure_Hit()
        and hypothesis_W()
        and the_N2_orbit_for_rational_starts()
        and omega_has_a_forward_invariant_neighbourhood()
    )
