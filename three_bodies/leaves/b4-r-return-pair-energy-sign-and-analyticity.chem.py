"""Leaf b4-r-return-pair-energy-sign-and-analyticity (escalation).

Serves nodes R and M0 of LEAF_B.md (residuals r-return-r15 pair-energy sign, and
r-return-r14 turn accumulation).  See the .md beside this file.

Only the exact arithmetic and the symbolic algebra are checked here.  Every analytic or
dynamical step is a join named in the .md (the Jacobi splits of the energy, the Lagrange
identity, the tide bounds of note 41, the C^2 regularity and Taylor's theorem, Rolle's
theorem, Bolzano-Weierstrass).  This program verifies:

  Part A0 (new).  The exact pair-energy sum rule
    sum_{i<j} m_i m_j eps_ij = M E + m_1 m_2 m_3 sum_{i<j} 1/r_ij,
  with the two standard component joins it rests on.
  Part A1 (new).  An open one-parameter family of starts, every pointwise M0 hypothesis met,
    nearest pair at the floor with eps > 0: the pointwise route to
    the first clause is refuted robustly, not by a single state.
  Part A2 (new).  Consequences of the sum rule: the sign is a joint (nonlocal) condition and
    no pointwise M0 hypothesis forces it; plus the conditional sign theorem and the
    conservation cap kept from the first pass.
  Part B.  The spin floor from the tide: a finite stretch, and the dyadic non-summability.
  Part C.  Turn times do not accumulate (r-return-r14), by C^2 and Taylor alone.
  Part D.  The one unshown step: the all-time spin floor (the open core).

Result, recorded exactly in the .md:
    uv run chemlean FILE  -> ok (N theorems; resting ... on assumptions/sorry)
"""

from chemlean import *

# ===========================================================================
# Part A0.  The exact pair-energy sum rule (new here).
#
# Setting (G = 1): masses m_1, m_2, m_3 > 0, positions x_a, velocities v_a, centre of
# mass at rest.  For the pair {a,b} write
#     r_ab = |x_a - x_b|,  u_ab = |v_a - v_b|^2,  kappa_ab = m_a + m_b,
#     eps_ab = u_ab/2 - kappa_ab/r_ab      (the specific two-body energy of the pair).
# The total energy is E = T - U with
#     T = (1/(2M)) sum_{a<b} m_a m_b u_ab     (Jacobi/Gibbs kinetic split, join J-A0a),
#     U = sum_{a<b} m_a m_b / r_ab,
#     M = m_1 + m_2 + m_3.
# ---------------------------------------------------------------------------

m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)
Mtot = m1 + m2 + m3

r12 = unknown("r12", above=0)
r13 = unknown("r13", above=0)
r23 = unknown("r23", above=0)
u12 = unknown("u12 equals |v1 minus v2|^2", above=0)
u13 = unknown("u13 equals |v1 minus v3|^2", above=0)
u23 = unknown("u23 equals |v2 minus v3|^2", above=0)

eps12 = u12 / 2 - (m1 + m2) / r12
eps13 = u13 / 2 - (m1 + m3) / r13
eps23 = u23 / 2 - (m2 + m3) / r23

Tkin = (m1 * m2 * u12 + m1 * m3 * u13 + m2 * m3 * u23) / (2 * Mtot)
Upot = m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23
Etot = Tkin - Upot

Ssum = 1 / r12 + 1 / r13 + 1 / r23
P3 = m1 * m2 * m3


@theorem
def the_pair_energy_sum_rule():
    """sum_{a<b} m_a m_b eps_ab = M E + m_1 m_2 m_3 sum_{a<b} 1/r_ab.

    This is the exact identity the sign of the nearest pair's energy is coupled through.
    It is a polynomial identity in (m_a, r_ab, u_ab) once the definitions above are used;
    chemlean checks it symbolically.

    Reading joins it rests on (both standard, stated in the .md):
      J-A0a  T = (1/(2M)) sum_{a<b} m_a m_b |v_a - v_b|^2,
      J-A0b  U = sum_{a<b} m_a m_b / r_ab,
      J-A0c  M - (m_a + m_b) = m_c for the third body c.
    """
    lhs = m1 * m2 * eps12 + m1 * m3 * eps13 + m2 * m3 * eps23
    rhs = Mtot * Etot + P3 * Ssum
    return show(lhs == rhs)


@theorem
def the_sum_rule_component_is_the_kinetic_split():
    """The kinetic part: sum_{a<b} m_a m_b (u_ab/2) = M * (1/(2M)) sum m_a m_b u_ab.

    This is join J-A0a restated as an identity chemlean can close; it shows the T term of
    the sum rule is the total kinetic energy T, as the .md claims.
    """
    lhs = m1 * m2 * (u12 / 2) + m1 * m3 * (u13 / 2) + m2 * m3 * (u23 / 2)
    return show(lhs == Mtot * Tkin)


@theorem
def the_potential_difference_uses_the_third_mass():
    """M - (m1+m2) = m3, M - (m1+m3) = m2, M - (m2+m3) = m1.

    This is join J-A0c: the weight that turns the potential part of the sum rule into the
    third-body factors m_1 m_2 m_3 sum 1/r_ab.
    """
    return (
        show(Mtot - (m1 + m2) == m3)
        and show(Mtot - (m1 + m3) == m2)
        and show(Mtot - (m2 + m3) == m1)
    )


# ===========================================================================
# Part A1.  The sign is not forced: an open family of pointwise M0 witnesses.
#
# Equal masses (1,1,1), collinear: x = (-1/4, 1/4, s), v = (2, -2, 0) (total momentum
# zero for every s).  Then r12 = 1/2, r13 = s + 1/4, r23 = s - 1/4,
# T = 4, U = 2 + 1/(s+1/4) + 1/(s-1/4), E = 2 - 1/(s+1/4) - 1/(s-1/4),
# and the nearest pair {1,2} has u12 = 16, so eps12 = 8 - 4 = 4 > 0.
# ---------------------------------------------------------------------------

ss = unknown("s comma the third body's x", above=0)


@theorem
def the_family_kinetic_energy_is_four():
    """Masses (1,1,1), v = (2,-2,0): T = (1x16 + 1x4 + 1x4)/6 = 4, independent of s."""
    return show(
        (
            exact("1") * exact("1") * exact("16")
            + exact("1") * exact("1") * exact("4")
            + exact("1") * exact("1") * exact("4")
        )
        / (2 * 3)
        == exact("4")
    )


@theorem
def the_family_expands_its_energy():
    """E(s) = 2 - 1/(s+1/4) - 1/(s-1/4) equals (2(s^2-1/16) - 2s)/(s^2 - 1/16).

    The division is legitimate on s > 1/4 (then s + 1/4 > 0 and s - 1/4 > 0).
    """
    with given(4 * ss - 1 > 0, 4 * ss + 1 > 0):
        lhs = 2 - 1 / (ss + exact("1/4")) - 1 / (ss - exact("1/4"))
        rhs = (2 * (ss**2 - exact("1/16")) - 2 * ss) / (ss**2 - exact("1/16"))
        return show(lhs == rhs)


@theorem
def the_family_quadratic_factorises():
    """s^2 - s - 1/16 = (s - 3/4)(s - 21/20) + (4s/5 - 17/20)."""
    lhs = ss**2 - ss - exact("1/16")
    rhs = (ss - exact("3/4")) * (ss - exact("21/20")) + (4 * ss / 5 - exact("17/20"))
    return show(lhs == rhs)


@theorem
def the_family_quadratic_is_negative_on_the_interval():
    """3/4 <= s <= 21/20 gives s^2 - s - 1/16 < 0.

    (s-3/4)(s-21/20) <= 0 (opposite signs of the factors), and 4s/5 - 17/20 <= -1/100 < 0
    (s <= 21/20 = 84/80 < 85/80 = 17/16).
    """
    with given(ss >= exact("3/4"), ss <= exact("21/20")):
        step1 = (ss - exact("3/4")) * (ss - exact("21/20")) <= 0
        step2 = 4 * ss / 5 - exact("17/20") <= exact("-1/100")
        return show(ss**2 - ss - exact("1/16") < 0, using=[step1, step2])


@theorem
def the_family_has_negative_energy():
    """On 3/4 <= s <= 21/20 the energy E(s) is negative (denominator s^2 - 1/16 > 0)."""
    with given(ss > exact("1/4"), ss >= exact("3/4"), ss <= exact("21/20")):
        step_pos = ss**2 - exact("1/16") > 0
        step_num = ss**2 - ss - exact("1/16") < 0
        E = 2 - 1 / (ss + exact("1/4")) - 1 / (ss - exact("1/4"))
        return show(E < 0, using=[step_pos, step_num])


@theorem
def the_family_meets_every_pointwise_hypothesis_with_a_positive_pair_energy():
    """3/4 <= s <= 21/20: r12 = 1/2 = d is the least gap, r13,r23 >= 1/2, R = s <= 11/10,
    and the nearest pair {1,2} has eps12 = 4 > 0 and zero spin.

    So every pointwise M0 hypothesis (E < 0, all gaps >= d, R <= S1) holds on a whole
    interval of starts, at each of which the nearest pair's two-body energy is positive.
    """
    d, S1 = exact("1/2"), exact("11/10")
    r12 = exact("1/2")
    r13 = ss + exact("1/4")
    r23 = ss - exact("1/4")
    u12 = exact("16")
    kap12 = exact("2")
    eps12 = u12 / 2 - kap12 / r12
    with given(ss >= exact("3/4"), ss <= exact("21/20")):
        return (
            show(r12 <= r23)
            and show(r12 <= r13)
            and show(r23 >= d)
            and show(ss <= S1)
            and show(eps12 == exact("4"))
            and show(eps12 > 0)
        )


@theorem
def the_family_contains_the_first_pass_witness():
    """At s = 21/20 the family is the first pass's witness: x = (-1/4,1/4,21/20),
    v = (2,-2,0), E = -1/52, r12 = 1/2, R = 21/20, eps12 = 4."""
    U = exact("2") + 1 / exact("13/10") + 1 / exact("4/5")
    E = exact("4") - U
    r23 = exact("21/20") - exact("1/4")
    eps12 = exact("16") / 2 - exact("2") / exact("1/2")
    return (
        show(exact("-1/52") == E)
        and show(E < 0)
        and show(r23 == exact("4/5"))
        and show(r23 >= exact("1/2"))
        and show(eps12 == exact("4"))
    )


# ===========================================================================
# Part A2.  Consequences of the sum rule: the sign is a joint condition.
# ---------------------------------------------------------------------------


@theorem
def a_deep_encounter_with_two_bound_far_pairs_unbinds_the_near_pair():
    """If eps13 <= 0 and eps23 <= 0 and M E + m1 m2 m3 Ssum >= 0, then eps12 >= 0.

    From the sum rule, m1 m2 eps12 = (M E + m1 m2 m3 Ssum) - m1 m3 eps13 - m2 m3 eps23.
    The two subtracted terms are >= 0, so m1 m2 eps12 >= M E + m1 m2 m3 Ssum >= 0, and
    m1 m2 > 0 gives eps12 >= 0.  So a bound nearest pair at a deep enough encounter
    (one with M E + m1 m2 m3 Ssum >= 0) forces at least one far pair to be unbound.
    """
    with given(
        m1 * m2 * eps12 + m1 * m3 * eps13 + m2 * m3 * eps23 == Mtot * Etot + P3 * Ssum,
        m1 * m3 >= 0,
        m2 * m3 >= 0,
        m1 * m2 > 0,
        eps13 <= 0,
        eps23 <= 0,
        Mtot * Etot + P3 * Ssum >= 0,
    ):
        return show(eps12 >= 0)


@theorem
def all_pairs_bound_floors_every_gap():
    """If eps_ab <= 0 for all three pairs, then Ssum <= M(-E)/P3, so every gap is large.

    From the sum rule, sum m_a m_b eps_ab = M E + P3 Ssum <= 0 (all eps_ab <= 0, all
    weights > 0), so P3 Ssum <= -M E = M W.  Since 1/r_min is one summand, Ssum >= 1/r_min,
    giving r_min >= P3/(M W).  This is a data-only floor from a (strong) joint hypothesis.
    """
    with given(
        m1 * m2 * eps12 + m1 * m3 * eps13 + m2 * m3 * eps23 == Mtot * Etot + P3 * Ssum,
        m1 * m2 > 0,
        m1 * m3 > 0,
        m2 * m3 > 0,
        eps12 <= 0,
        eps13 <= 0,
        eps23 <= 0,
        P3 > 0,
        Mtot > 0,
        Etot < 0,
    ):
        return show(P3 * Ssum <= Mtot * (-Etot))


# --- A2b.  The conditional sign theorem kept from the first pass (Theorem 1). ---

mu = unknown("mu equals m_i m_j over m_i plus m_j", above=0)
eps = unknown("eps comma the specific pair energy")
E = unknown("E comma the total energy")
W = unknown("W equals minus E", above=0)
Kout = unknown("K_out equals 1 over 2 mu3 |Y'|^2", above=0)
Patt = unknown("P_att equals m_k m_i over r_ik plus m_k m_j over r_jk", above=0)
B = unknown("B_k equals m_k m_i plus m_j", above=0)
rho = unknown("rho' equals min r_ik comma r_jk", above=0)


@theorem
def a_far_third_body_forces_a_negative_pair_energy():
    """P_att <= B/rho, rho > B/W, E = -W (W > 0): then E + B/rho < 0, so mu eps < 0.

    Theorem 1 of the .md: if the third body is beyond S_eps = B_k/W the nearest pair is a
    bound two-body system.  This is where the sign really lives; kept from the first pass.
    """
    with given(Patt <= B / rho, rho > B / W, E == -W, W > 0 * W):
        return show(E + B / rho < 0 * E)


# --- A2c.  The conservation cap never gives the sign (first-pass Theorem 3). ---------

mi = unknown("m_i", above=0)
mj = unknown("m_j", above=0)
mk = unknown("m_k", above=0)
mu_m = mi * mj / (mi + mj)
kappa_m = mi + mj


@theorem
def the_conservation_cap_never_gives_the_pair_energy_sign():
    """E < 0 gives |u|^2 <= C/r with C = (2/mu)(m_i m_j + 2 m_k(m_i+m_j)), and C > 2 kappa
    strictly for every positive mass vector.  So the energy bound |u|^2 <= C/r never gives
    |u|^2 <= 2 kappa/r, i.e. never eps <= 0: the sign is not forced by the energy cap.

    C - 2 kappa = (2/mu)[m_i m_j + 2 m_k(m_i+m_j) - m_i m_j] = (2/mu) 2 m_k(m_i+m_j) > 0.
    """
    Cap = (2 / mu_m) * (mi * mj + 2 * mk * (mi + mj))
    with given(mi > 0 * mi, mj > 0 * mj, mk > 0 * mk):
        return show(Cap - 2 * kappa_m > 0)


# ===========================================================================
# Part B.  The spin floor from the tide: a finite stretch, and no summable all-time form.
# ---------------------------------------------------------------------------

s0 = unknown("|s0| comma the pair spin at the start of the stretch", above=0)
Mtide = unknown("M equals sup 16 a^2 over R^3 on the stretch", above=0)
Tt = unknown("T comma the length of the stretch", above=0)
sn = unknown("|s| at the end of the stretch", above=0)


@theorem
def a_larger_initial_spin_than_the_tide_budget_stays_positive():
    """|s'| <= M on a stretch of length T gives |s| >= |s0| - M T.  If |s0| > M T the end
    spin is still positive.  This is the finite-stretch half of clause (2)."""
    with given(sn >= s0 - Mtide * Tt, s0 > Mtide * Tt):
        return show(sn > 0 * sn) and show(s0 - Mtide * Tt > 0 * s0)


@theorem
def the_local_tide_budget_need_not_be_summable():
    """Each trip contributes at most 128 a^2 S_n^{-3/2}, and S_n can grow so slowly that
    the series diverges: the block k = 5..10 of sum 1/k already exceeds 1/2."""
    block = sum(exact("1") / k for k in range(5, 11))
    return show(block >= exact("1/2"))


# ===========================================================================
# Part C.  Exterior turns do not accumulate at a finite time (r-return-r14).
#
# Setting: beyond S1 = max(8 rho, 2 C / K) one has R'' <= -K/(2 R^2) < 0 (proved in
# fact_what_is_left.chem.py).  A turn is a time with R > S1 and R' = 0.  The proof uses
# only C^2 and this negative curvature, not analyticity (join J4/J5/J7 of the .md).
# ---------------------------------------------------------------------------

K = unknown("K equals m1 plus m2 plus m3", above=0)
S1 = unknown("S1", above=0)
Rr = unknown("R", above=0)
Mbig = unknown("M comma a bound on R over a bounded stretch", above=0)
acc = unknown("R''")
phi = unknown("phi equals R'' plus K over 2 R^2")
rhop = unknown("R'' tau")
kk = unknown("k equals minus R'' tau", above=0)
Cc = unknown("C comma a bound on R'''", above=0)
dt = unknown("d equals |t minus tau|", above=0)
rp = unknown("R' t")
rem = unknown("Taylor remainder e")


@theorem
def beyond_S1_the_curvature_is_strictly_downward():
    """R >= S1 > 0, K > 0, R'' <= -K/(2 R^2) give R'' < 0."""
    with given(Rr >= S1, S1 > 0 * S1, K > 0 * K, acc <= -K / (2 * Rr**2)):
        return show(0 * acc > acc)


@theorem
def on_a_bounded_stretch_one_constant_serves():
    """S1 < R <= Mbig gives R'' <= -K/(2 Mbig^2) < 0: one strict-concavity constant."""
    with given(Mbig >= Rr, Rr > 0 * Rr, acc <= -K / (2 * Rr**2)):
        return show(acc <= -K / (2 * Mbig**2)) and show(0 * acc > -K / (2 * Mbig**2))


@theorem
def the_limit_condition_is_still_downward():
    """At an accumulation point tau with R(tau) = S1: phi <= 0 and phi continuous give
    phi(tau) <= 0, so R''(tau) = phi(tau) - K/(2 S1^2) <= -K/(2 S1^2) < 0."""
    with given(phi <= 0 * phi, rhop == phi - K / (2 * S1**2), S1 > 0 * S1, K > 0 * K):
        return show(rhop <= -K / (2 * S1**2)) and show(rhop < 0 * rhop)


@theorem
def just_after_tau_the_radial_speed_is_negative():
    """R'(t) = -k d + e, e <= C d^2, C d < k, d > 0 give R'(t) < 0."""
    with given(rp == -kk * dt + rem, rem <= Cc * dt**2, Cc * dt < kk, dt > 0 * dt):
        return show(rp < 0 * rp)


@theorem
def just_before_tau_the_radial_speed_is_positive():
    """R'(t) = k d + e, e >= -C d^2, C d < k, d > 0 give R'(t) > 0."""
    with given(rp == kk * dt + rem, rem >= -Cc * dt**2, Cc * dt < kk, dt > 0 * dt):
        return show(rp > 0 * rp)


@theorem
def turn_times_have_no_finite_accumulation_point():
    """C1 to C3 together: strictly negative curvature beyond S1, strictly negative
    R''(tau) at any accumulation point, and a strictly negative R''(tau) with R'(tau) = 0
    leaves R' of one sign on each side.  Hence each turn time is isolated."""
    return (
        beyond_S1_the_curvature_is_strictly_downward()
        and on_a_bounded_stretch_one_constant_serves()
        and the_limit_condition_is_still_downward()
        and just_after_tau_the_radial_speed_is_negative()
        and just_before_tau_the_radial_speed_is_positive()
    )


nturns = unknown("N comma the number of turns")
ntrips = unknown("the number of trips")
nopen = unknown("opening legs 0 or 1")
nunb = unknown("unbounded trips 0 or 1")


@theorem
def the_trip_count_against_the_last_outward_leg():
    """Every bounded trip has exactly one turn except the opening leg (at most one), and an
    unbounded trip has no turn and is the last: #trips = #turns + #opening + #unbounded,
    with #opening <= 1 and #unbounded <= 1.  So an unbounded trip sits after the last turn."""
    with given(ntrips == nturns + nopen + nunb, nopen <= 1, nunb <= 1):
        return show(ntrips <= nturns + 2) and show(ntrips - nturns - nunb <= 1)


@theorem
def unbounded_turn_times_exclude_a_last_outward_leg():
    """No finite accumulation point + infinitely many turns force the turn times to be
    unbounded above (Bolzano-Weierstrass), and a turn after every time rules out a last
    unbounded trip.  Only the two structural facts are the givens here."""
    return (
        turn_times_have_no_finite_accumulation_point()
        and the_trip_count_against_the_last_outward_leg()
    )


# ===========================================================================
# Part D.  The one unshown step: the all-time spin floor itself (the open core).
# ===========================================================================


@theorem
def the_all_time_spin_floor_is_the_open_core():
    """For an exact start of the M0 compact tail, the nearest pair keeps a spin floor
    |s(t)| >= sigma_0 > 0 for all t >= t_0.  By the sum rule (Part A0) the pair-energy sign
    is a joint, nonlocal condition and is not forced by the pointwise hypotheses (Part A1);
    by Part B the local tide budget need not be summable.  So this is not proved here: it is
    the c5/M1 hard core (NB(d,S1), a forward-invariant set J, or a KAM/Herman surface)."""
    return sorry(
        "the all-time spin floor on the M0 compact tail (= NB(d,S1), the c5/M1 hard core); "
        "the sum rule shows the sign route is nonlocal, and the local tide route is not summable"
    )


@main
def show_it():
    print("b4-r-return-pair-energy-sign-and-analyticity checked")
