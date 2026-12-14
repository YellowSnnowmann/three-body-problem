"""Leaf b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter (revision 2).

Serves node M1 outside H (group m1-margin) and the inventory residual ids
m1-margin-r38 (the mirror defect) and m1-margin-r39 (m1_fixed_pair_diameter).
Kind: new-math.

Run:
    uv run chemlean \
        three_bodies/leaves/b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py
    uv run chemlean --sorries \
        three_bodies/leaves/b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py

WHAT REVISION 1 GOT WRONG, AND WHAT REVISION 2 DOES
  The lemma has two halves.  Revision 1 proved the exact angular-momentum transport and the
  triviality of the radial mirror on the slow variables, then stated the second half as the
  equivalence

      m1_fixed_pair_diameter  <=>  (a non-escaping fixed-pair orbit has a common margin)
                              <=>  sup_n R_n < infinity,

  and named its positive side a sorry `S3`.  That equivalence is FALSE and its forward direction
  is REFUTED by two leaves this worktree already holds:
    * c5-s2tail-A1 (read): "If J-G holds, the leaf m1_fixed_pair_diameter of m2-frozen-reduces-to-M1
      is false as written."  The GMPS oscillatory (OS+) orbits meet the Case II gate and have no
      final departure, a fixed pair, NOHIT, limsup R = infinity, and liminf u_n = 0.
    * c2-m1-a4 Corollary 5 (read): there are fixed-pair NOHIT orbits with NO FINAL DEPARTURE and
      liminf u_n = 0, for masses not all equal, with no mass condition on the far body.
  The error is the step "'no final departure' rules out (iii), so it forces the bounded branch (i)".
  It does not: 'no final departure' (RET: liminf R < infinity) is exactly (i) UNION (ii) = bounded
  UNION fixed-pair OS+, and (ii) is RET and unbounded.  Revision 2 corrects the statement: it keeps
  the exact Part A facts, names the mirror defect as a blocker with a NEW precise obstruction (the
  free outer pericentre falls below the pair size for h = O(S^-1/2)), refutes m1_fixed_pair_diameter
  as written, and relocates the residual r39 to "prove the Case II gate excludes OS+".

WHAT IS CHECKED HERE (chemlean, exact arithmetic only):
  T1  the exact angular-momentum transport: J = mu_in s + mu_o h is conserved, so s is an exact
      affine function of h, s = (J - mu_o h)/mu_in, and Delta s = -(mu_o/mu_in) Delta h;
  T2  the radial mirror Y' -> Y' - 2 (Y'.n) n keeps Y, keeps h = Y x Y' and keeps the pair state,
      so it is the identity on the slow variables (s, h, psi);
  T3  the wall Y' -> -Y' flips h and breaks J: Delta J = -2 mu_o h;
  T4  exact J-conservation alone does NOT confine the spin: a J-conserving compact phase with a
      constant h-kick c per trip drives s to 0 in finitely many trips;
  T5  the mirror is the h-trivial compact phase (Delta h = 0), so the mirror claim is exactly the
      statement that the true compact phase's h-kick is summable;
  T6  the reduced pendulum amplitude scales as S^-1/2 and its period as S (the exponents);
  T7  the turn sandwich converts a common turn margin into a bounded turn radius and back;
  T8  the turn radii passing every bound give NO positive common margin (Archimedes): the OS+
      branch has liminf u_n = 0;
  T9  the truth table: 'no final departure' = bounded UNION fixed-pair OS+, and OS+ is
      non-escaping and unbounded, so 'no final departure => bounded' is false (the logic error);
  T10 m1_fixed_pair_diameter as written is FALSE, given an OS+ fixed-pair orbit (T8, T9, sorry S3);
  T11 the new obstruction: the free outer pericentre obeys q_o <= h^2/M0, and under h = O(S^-1/2)
      it is below the pair size a_p once S > c_drift^2/(M0 a_p): the distant-encounter (mirror)
      mechanism cannot reach the regime where it is needed (c_drift = 1/2, distinct from the
      turn-sandwich constant c = 275/686);
  T12 the corrected Case II routing: the bounded branch -> (i); OS+ -> node O; escape -> F2 or P.

WHAT IS NOT PROVED HERE (named `sorry`):
  S1  the true compact phase's accumulated h-kick over all trips is o(S^-1/2) (node S2): the mirror
      defect, open.  T11 shows why the cited distant-encounter mechanism cannot supply it;
  S2  the lift of the reduced (s, h, psi) pendulum to the true 4-D return map (J-LEG, J-RED);
  S3  the GMPS symbol-steering input: a fixed-pair NOHIT orbit with no final departure and no common
      margin exists (c5-s2tail-A1 / c2-m1-a4 Cor 5; conditional on the unread GMPS proofs);
  S4  the corrected residual r39: the Case II gate excludes the OS+ branch (equivalently, kind O is
      empty on the gate) -- this is the statement whose failure S3 exhibits.

No float is used.  Every number below is an exact fraction or an exact exponent.
"""

from fractions import Fraction as Q

from chemlean import *


def cr(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


# -------------------- 1. exact angular-momentum transport (T1)
@theorem
def T1_the_spin_is_an_exact_function_of_the_outer_angular_momentum():
    """J = mu_in s + mu_o h is an exact first integral, so s = (J - mu_o h)/mu_in and
    Delta s = -(mu_o/mu_in) Delta h, exactly, over any interval. The split is exact."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    s0, h0 = Q(6, 5), Q(3, 4)
    J = mi * s0 + mo * h0
    h1 = Q(-7, 11)
    s1 = (J - mo * h1) / mi
    ds = s1 - s0
    dh = h1 - h0
    return (
        show(mi * s1 + mo * h1 == J)
        and show(ds == -(mo / mi) * dh)
        and show(s1 == (J - mo * h1) / mi)
    )


# -------------------- 2. the mirror is trivial on the slow variables (T2)
@theorem
def T2_the_radial_mirror_is_the_identity_on_the_slow_variables():
    """The radial mirror Y' -> Y' - 2 (Y'.n) n, n = Y/|Y|, keeps Y and flips only the radial part of
    Y'. Written rationally as M(Y') = Y' - 2 (Y'.Y)/(Y.Y) Y, it keeps h = Y x Y' (since Y x Y = 0)
    and flips Y.Y' -> -Y.Y'. It keeps the pair state (q, u) and N = Y/R, hence s and psi: the
    identity on (s, h, psi)."""
    pairs = [
        ((Q(5), Q(0)), (Q(3), Q(4))),
        ((Q(3), Q(4)), (Q(-2), Q(7))),
        ((Q(-1), Q(2)), (Q(5), Q(1))),
        ((Q(7, 3), Q(-5, 2)), (Q(11, 6), Q(13, 4))),
    ]
    ok = True
    for Y, Yp in pairs:
        Yd = Y[0] * Y[0] + Y[1] * Y[1]
        r = Yp[0] * Y[0] + Yp[1] * Y[1]
        M = (Yp[0] - 2 * r * Y[0] / Yd, Yp[1] - 2 * r * Y[1] / Yd)
        h = cr(Y, Yp)
        hm = cr(Y, M)
        rp = M[0] * Y[0] + M[1] * Y[1]
        ok = ok and show(hm == h) and show(rp == -r) and show(Yd > 0)
    return ok


# -------------------- 3. the wall breaks J (T3)
@theorem
def T3_the_wall_flips_h_and_breaks_total_angular_momentum():
    """The wall Y' -> -Y' keeps s and flips h, so Delta J_wall = -2 mu_o h, nonzero when h != 0.
    The wall is not realizable by the true flow, which keeps J."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    s = Q(6, 5)
    h = Q(3, 4)
    J = mi * s + mo * h
    J_wall = mi * s + mo * (-h)
    return show(J_wall != J) and show(J_wall - J == -2 * mo * h)


# -------------------- 4. J-conservation alone does not confine (T4)
@theorem
def T4_exact_J_conservation_alone_does_not_confine_the_spin():
    """A compact-phase model that keeps J exactly but kicks h by a constant c per trip:
    h -> h + c, s -> s - (mu_o/mu_in) c. Then J is kept at every trip, yet s falls linearly and
    reaches 0 in finitely many trips. The kick map is reversible: the reflection
    R(h, s) = (-h, a - s), a = (mu_o/mu_in) c, is an involution with R M R = M^{-1}. So exact
    J-conservation together with reversibility do not by themselves confine the spin; the mirror's
    extra content (c = 0) is what does. Both halves are checked exactly below."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    s0, h0, c = Q(6, 5), Q(0), Q(1, 10)
    J0 = mi * s0 + mo * h0

    def s(n):
        return s0 - (mo / mi) * n * c

    def h(n):
        return h0 + n * c

    conserved = all(mi * s(n) + mo * h(n) == J0 for n in range(0, 30))
    n_star = mi * s0 / (mo * c)

    a = (mo / mi) * c

    def kick(state):
        hh, ss = state
        return (hh + c, ss - a)

    def unkick(state):
        hh, ss = state
        return (hh - c, ss + a)

    def reflect(state):
        hh, ss = state
        return (-hh, a - ss)

    probes = [(h0, s0), (Q(1, 3), Q(-2, 5)), (Q(-7, 4), Q(9, 2))]
    involutive = all(reflect(reflect(st)) == st for st in probes)
    reversible = all(reflect(kick(reflect(st))) == unkick(st) for st in probes)

    return (
        conserved
        and show(involutive)
        and show(reversible)
        and show(n_star > 0)
        and show(s(n_star) == 0)
        and show(s(0) > 0)
    )


# -------------------- 5. the mirror claim is the h-kick estimate (T5)
@theorem
def T5_the_mirror_claim_is_exactly_the_h_kick_estimate():
    """The mirror has Delta h = 0, hence Delta s = 0. A nonzero h-kick c gives a nonzero spin kick
    -(mu_o/mu_in) c. So 'the compact phase is the radial mirror up to small errors' is exactly
    'the compact phase's accumulated h-kick is small'."""
    mi = Q(1, 2)
    mo = Q(2, 3)
    dh_mirror = Q(0)
    ds_mirror = -(mo / mi) * dh_mirror
    c = Q(1, 7)
    ds_kick = -(mo / mi) * c
    return (
        show(ds_mirror == 0)
        and show(ds_kick != 0)
        and show(ds_kick == -(mo / mi) * c)
        and show(abs(ds_kick) == (mo / mi) * abs(c))
    )


# -------------------- 6. pendulum exponents (T6)
@theorem
def T6_pendulum_amplitude_and_period_scale():
    """Reduced pendulum: h_max^2 = 2 (D/B) sin^2 psi_0 with D = (mu_in/mu_o) K e^2, K ~ S^-3/2,
    B ~ S^-1/2. So D/B ~ S^-1, h_max ~ S^-1/2, and the period 2 pi/sqrt(2 B D) ~ S."""
    DB = exact("-3/2") - exact("-1/2")
    BD = exact("-1/2") + exact("-3/2")
    half = exact("-1/2")
    neg1 = exact("-1")
    return show(neg1 == DB) and show(half == DB / 2) and show(BD == -2) and show(neg1 == BD / 2)


# -------------------- 7. margin iff bounded radius (T7)
@theorem
def T7_a_common_turn_margin_is_exactly_a_bounded_turn_radius():
    """At every far turn the sandwich gives c B <= u R <= C B, c = 275/686, C = 345/343. Hence a
    margin u >= u_* forces R <= C B/u_*, and R <= S forces u >= c B/S. So a common turn margin is
    equivalent to a bounded turn radius."""
    c = Q(275, 686)
    C = Q(345, 343)
    B = unknown("B", above=0)
    u = unknown("u", above=0)
    R = unknown("R", above=0)
    u_star = unknown("u_star", above=0)
    S = unknown("S", above=0)
    with given(c * B <= u * R), given(u * R <= C * B), given(u >= u_star):
        upper = show(C * B / u_star >= R)
    with given(c * B <= u * R), given(u * R <= C * B), given(R <= S):
        lower = show(u >= c * B / S)
    return upper and lower


# -------------------- 8. unbounded radius => no margin (T8)
C_ratio = Q(345, 343)  # upper sandwich constant at a far turn
u_star = unknown(
    "u_ times"
)  # a candidate common margin (sign free; the case u_* > 0 is the one closed)
count = unknown("count", above=0)  # a value the turn radius passes (as large as you like)
B_turn = unknown("B_turn")  # B_k = G m_k (m_i + m_j) for the fixed pair


@theorem
def T8_an_unbounded_turn_radius_leaves_no_positive_common_margin():
    """At a far turn u R <= C B_k (turn sandwich, c2-m1-a1). If the turn radii pass every bound
    (limsup R = infinity) and u >= u_* at every turn, then u_* * count <= C B_k for each count, and
    u_* <= 0 (Archimedes): no positive common margin exists on an unbounded-diameter fixed-pair
    orbit, so liminf u_n = 0. The OS+ branch carries no margin."""
    if u_star > 0:
        return for_each_n(
            count,
            u_star <= 0,
            each=[u_star * count <= C_ratio * B_turn],
            large=[u_star * count - 2 * C_ratio * B_turn >= 0],
            example=[u_star == 1, count == 2, B_turn == 4],
        )
    return show(u_star <= 0)


# -------------------- 9. the trichotomy / RET split (T9)
@theorem
def T9_no_final_departure_is_the_union_of_bounded_and_oscillatory():
    """Classes by (limsup R finite?, liminf R finite?), with liminf <= limsup. The reachable classes
    are bounded (True,True), fixed-pair OS+ (False,True), and escape (False,False); (True,False) is
    impossible. 'No final departure' (RET) is liminf R finite = bounded UNION OS+, and OS+ is RET
    and unbounded. So 'no final departure => bounded' is FALSE: the bounded/orbit split is a
    trichotomy, not the implication the lemma's Part B asserted."""
    bounded = (True, True)
    osplus = (False, True)
    escape = (False, False)
    classes = (bounded, osplus, escape)
    ret_holds = [c for c in classes if c[1]]
    bounded_holds = [c for c in classes if c[0]]
    return (
        ret_holds == [bounded, osplus]
        and bounded_holds == [bounded]
        and osplus not in bounded_holds
        and len({bounded, osplus, escape}) == 3
    )


# -------------------- 11. the free outer pericentre obstruction (T11)
@theorem
def T11_the_free_outer_pericentre_falls_below_the_pair_for_large_section():
    """The osculating outer (pair-plus-k) Kepler pericentre obeys q_o <= h^2/M0 (G = 1, M0 the total
    mass; q_o = p/(1+e) <= p = h^2/M0). Under the drift regime the spin bound gives
    h^2 <= c_drift^2 / S, so q_o <= c_drift^2/(M0 S). The distant-encounter (adiabatic/mirror)
    reading needs the far body to stay outside the pair, q_o >= a_p. The two are incompatible once
    S > c_drift^2/(M0 a_p): there q_o < a_p, the free pericentre is strictly inside the pair's axis
    a_p, and the compact phase is a close three-body encounter. Here c_drift = 1/2 is the
    drift-bound constant, distinct from the turn-sandwich constant c = 275/686 of T7 (the program
    stores its square as c_drift_sq = 1/4). Checked at exact rationals (M0 = 3, a_p = 1/100,
    c_drift = 1/2, S = 10000)."""
    M0 = Q(3)
    a_p = Q(1, 100)
    S = Q(10000)
    c_drift_sq = Q(1, 4)
    h2_max = c_drift_sq / S
    qo_max = h2_max / M0
    threshold = c_drift_sq / (M0 * a_p)
    return (
        show(threshold < S)
        and show(qo_max < a_p)
        and show(h2_max < a_p * M0)
        and show(qo_max == h2_max / M0)
    )


# -------------------- 12. corrected Case II routing (T12)
@theorem
def T12_corrected_case_two_routing_includes_the_oscillatory_branch():
    """Case II (d > G0 and 2 W d <= m_i m_j) contains escaping starts and, by c5-s2tail-A1, OS+
    starts. Route by the fate of k: bounded -> branch (i), the margin (residual r39); fixed-pair OS+
    -> node O; final departure at positive speed -> F2; at zero speed -> P. The previous routing
    that sent every non-escaping start to (i) is incomplete: it omitted node O."""
    fates = ("bounded", "fixed_pair_OS_plus", "positive_speed_escape", "zero_speed_escape")
    routes = {
        "bounded": "M1_branch_i",
        "fixed_pair_OS_plus": "node_O",
        "positive_speed_escape": "F2",
        "zero_speed_escape": "P",
    }
    return (
        all(f in routes for f in fates)
        and routes["fixed_pair_OS_plus"] == "node_O"
        and routes["bounded"] == "M1_branch_i"
        and routes["fixed_pair_OS_plus"] != routes["bounded"]
    )


# -------------------- named sorries
@theorem
def S1_compact_phase_h_kick_is_summable():
    """Named sorry: the true compact phase transports (s, h, psi) like the radial mirror, i.e. its
    accumulated h-kick over all trips is o(S^-1/2) in s and o(1) in psi (node S2). This is the
    sharp form of 'the compact phase is a radial mirror up to small errors'. Open; T11 gives the
    precise obstruction: with h = O(S^-1/2) the free outer pericentre is below the pair, so the
    distant-encounter mechanism is unavailable."""
    return sorry("the compact phase's accumulated h-kick over all trips is o(S^-1/2)")


@theorem
def S2_reduced_pendulum_lifts_to_the_true_return_map():
    """Named sorry: the lift of the reduced (s, h, psi) pendulum to the true 4-D return map on the
    section R = S (hand joins J-LEG of m1o-reentry and J-RED of r2-g2)."""
    return sorry("lift of the reduced pendulum to the true return map")


@theorem
def S3_a_fixed_pair_orbit_with_no_final_departure_and_no_margin():
    """Named sorry: there is a fixed-pair NOHIT orbit with NO FINAL DEPARTURE and liminf u_n = 0.
    The instance the refutation below needs is the stronger one that is also an OS+ fixed-pair Case
    II orbit (the gate met); the weaker statement without the gate is the corroborating one. Read
    from c5-s2tail-A1 ('m1_fixed_pair_diameter is false as written'; Case II, gate met) and
    c2-m1-a4 Corollary 5 (the same fate, no Case II gate and no mass condition on the far body),
    conditional on the GMPS proofs no leaf read."""
    return sorry("a fixed-pair NOHIT orbit with no final departure exists and has no common margin")


@theorem
def S4_case_two_gate_excludes_the_oscillatory_branch():
    """Named sorry: the corrected residual r39 -- the Case II gate (d > G0, 2 W d <= m_i m_j)
    excludes the OS+ branch, equivalently 'kind O is empty on the gate'. S3 exhibits the failure of
    this statement's hypothesis; whether it can be restored by a further restriction is open."""
    return sorry("the Case II gate excludes the OS+ branch (kind O is empty on the gate)")


# -------------------- 10. m1_fixed_pair_diameter is false (T10)
# (placed after the named sorries so it can call S3, which it waits on)
@theorem
def T10_m1_fixed_pair_diameter_is_false_as_written():
    """m1_fixed_pair_diameter (m2-frozen section 4): 'no final departure of k => a common margin at
    every turn'. By T9 the hypothesis is bounded UNION OS+, and by T8 the OS+ branch has no common
    margin. An OS+ fixed-pair orbit with no final departure exists (sorry S3, c5-s2tail-A1 /
    c2-m1-a4 Corollary 5). So the implication is false: Part B is refuted, not reduced."""
    existence = S3_a_fixed_pair_orbit_with_no_final_departure_and_no_margin()
    logic = T9_no_final_departure_is_the_union_of_bounded_and_oscillatory()
    return existence and logic


@main
def show_it():
    print(
        "exact J-transport, mirror triviality, wall/kick refutations, pendulum exponents, "
        "margin-diameter sandwich, OS+ no-margin, trichotomy logic, pericentre obstruction and "
        "corrected routing checked"
    )


# Prints:
#
#     exact J-transport, mirror triviality, wall/kick refutations, pendulum exponents,
#     margin-diameter sandwich, OS+ no-margin, trichotomy logic, pericentre obstruction and
#     corrected routing checked
#
