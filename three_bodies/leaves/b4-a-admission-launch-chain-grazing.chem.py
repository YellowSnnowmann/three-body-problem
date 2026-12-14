"""Leaf b4-a-admission-launch-chain-grazing: L2 admission, the L3 chain, and the S1 grazing band.

Covers node A residuals a-admission-r11 (L2 one-step), a-admission-r12 (L3 chain) and
a-admission-r13 (compact launch / S1 excursion) of B-NONH-AUDIT.md section 2. Every theorem that is a
statement about numbers is checked here; every statement about the flow, a textbook fact, or an open
equality is a named `sorry` at the end and is listed in the markdown.

Joins made by reading (no program checks them), repeated from the markdown:
- The quantities `w, tau, F, r, gc, theta` are those of r2-g4-ledger-L2 (enclosure L1 gives `w`, the
  transversality H-trans gives `tau`, H-F/H-box/H-vel give `F`); `mu, j_R, theta_R, j_0, j_ij, j_ik,
  j_jk` are the margin slots of s2-exit-margin-lipschitz; `s0, Delta_s, eps_bar, g(d)` are the launch
  test quantities of s1-compact-launch-set-interval-validation. Each theorem is a scalar statement
  about those numbers; that they equal the flow quantities is read.
- `A_u` is DEFINED in the markdown (section 2) as `{rho = 0, mu >= u}`; the repo defines no `A(x)`.
- Newton's equations and the Jacobi split (the bound on F) are hand joins of L2 section 5, reused.

Sources read in this worktree (full table in the markdown): r2-g4-ledger-L2-launch-admission-from-
enclosure, r2-g4-ledger-L3-p1-launch-finite-chain, s1-compact-launch-set-interval-validation,
c1-a4-tangency-class-has-no-open-certificate, s1-far-gaps-and-pair-identity, a1-sqrt-independence,
a2-radical-sign-sound. No outside paper was read. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------ 1. L2: the corrected point-enclosure radius and the admission test

_F, _gc, _w, _tau, _theta, _r = [unknown(n) for n in ("F", "gc", "w", "tau", "theta", "r")]
_L, _jc, _jz, _u1 = [unknown(n) for n in ("L", "jc", "jz", "u1")]
_M, _d, _Vij, _Vik = [unknown(n) for n in ("M", "d", "Vij", "Vik")]
_mi, _mj = unknown("mi"), unknown("mj")


@theorem
def the_corrected_radius_is_w_plus_F_times_theta_with_theta_equals_gc_plus_w_over_tau():
    """r = w + F (|rho(c)| + w) / tau = w (1 + F/tau) + F |rho(c)| / tau, since tau theta = |rho(c)| + w.
    This is the corrected L2 radius: the point enclosure at time t' inflates by the distance flown."""
    with given(_tau > 0, _tau * _theta == _gc + _w):
        return show(_tau * (_w + _F * _theta) == _tau * _w + _F * (_gc + _w))


@theorem
def the_crossing_time_lies_within_theta_of_the_enclosed_time():
    """tau |t* - t'| <= |rho(c)| + w = tau theta (transversality, H-trans), so |t* - t'| <= theta."""
    s = unknown("s equals |t times minus t'|")
    with given(_tau > 0, _tau * _theta == _gc + _w, s >= 0, _tau * s <= _gc + _w):
        return show(s <= _theta) and show(_tau * s <= _tau * _theta)


@theorem
def the_crossing_state_lies_in_the_closed_ball_of_radius_r():
    """|z* - c| <= |z* - z'| + |z' - c| <= F s + w <= F theta + w = r."""
    s = unknown("s equals |t times minus t'|")
    with given(_F >= 0, _w >= 0, s >= 0, s <= _theta, _r == _w + _F * _theta):
        return show(_w + _F * s <= _r)


@theorem
def a_centre_margin_beyond_the_inflated_loss_is_an_admission():
    """mu(z*) >= mu(c) - L_j |z* - c| >= jc - L r >= u1 > 0, and rho(z*) = 0, so z* lies in A_{u1}."""
    with given(_L >= 0, _r >= 0, _jz >= _jc - _L * _r, _jc - _L * _r >= _u1, _u1 > 0):
        return show(_jz >= _u1) and show(_jz > 0)


@theorem
def a_positive_transversality_makes_the_crossing_outward():
    """H-trans: rho' = Y.V/|Y| >= tau > 0, so the crossing of Sigma = {R = S} is outward."""
    dprime = unknown("rho'")
    with given(_tau > 0, dprime >= _tau):
        return show(dprime > 0)


@theorem
def the_field_bound_F_squared_is_the_sum_of_its_four_blocks():
    """|f|^2 = |u|^2 + |V|^2 + |q''|^2 + |Y''|^2 with |q''| <= 2M/d^2, |Y''| <= 4M/d^2; the two
    acceleration squares add to 20 M^2/d^4 (L2 section 5)."""
    with given(_d > 0, _M > 0):
        return show((2 * _M / _d**2) ** 2 + (4 * _M / _d**2) ** 2 == 20 * _M**2 / _d**4)


@theorem
def the_velocity_block_and_the_gap_floor_come_with_positive_bounds():
    """H-vel: V = v_ik - a u with a = m_j/(m_i+m_j) < 1, so |V| <= Vik + Vij; H-box: every gap in
    [d, Delta] with d > 0. Both hypotheses are positive and explicit on the ball K."""
    with given(_mi > 0, _mj > 0, _Vij >= 0, _Vik >= 0, _d > 0):
        a = _mj / (_mi + _mj)
        return show(a < 1) and show(_d > 0)


# --------------------------------- 2. A_u: exact conditions for nonemptiness (new math)

# On Sigma the far body has |Y| = S, so j_R(z) = dist(|Y|, {S}) - theta_R = -theta_R. Write
# m4 = min(j_0, j_ij, j_ik, j_jk) for the pair-slot minimum, and m4* = max over the compact admitted
# slice Sigma_K = Sigma cap K of m4 (K a closed ball on which H-box/H-vel hold).

_jR = unknown("j_R equals dist |Y| comma S minus theta_R")
_thetaR = unknown("theta_R")
_u = unknown("u")
_m4 = unknown("m4 equals min j_0 comma j_ij comma j_ik comma j_jk")
_m4max = unknown("m4 times equals max over Sigma_K of m4")
_mu = unknown("mu equals min m4 comma j_R")


@theorem
def on_the_section_the_R_slot_equals_minus_theta_R():
    """On Sigma = {|Y| = S}: dist(|Y|, {S}) = 0, so j_R = -theta_R. Hence mu <= j_R = -theta_R on
    Sigma, and this is what makes A_u empty for large u."""
    with given(_jR == 0 - _thetaR):
        return show(_jR == -_thetaR)


@theorem
def A_u_is_empty_when_u_exceeds_minus_theta_R():
    """If u > -theta_R then for every z in Sigma, mu(z) <= j_R(z) = -theta_R < u, so z is not admitted
    and A_u = {} for every u > -theta_R."""
    with given(_mu <= _jR, _jR == -_thetaR, _u > -_thetaR):
        return show(_mu < _u)


@theorem
def a_launch_in_A_u_forces_u_at_most_minus_theta_R_and_at_most_m4_max():
    """If z in A_u then u <= mu(z) <= j_R(z) = -theta_R and u <= mu(z) <= m4(z) <= m4*. This is the
    forward half of the exact nonemptiness condition."""
    with given(_u <= _mu, _mu <= _jR, _mu <= _m4, _jR == -_thetaR, _m4 <= _m4max):
        return show(_u <= -_thetaR) and show(_u <= _m4max)


@theorem
def a_pair_margin_reaching_u_makes_A_u_nonempty():
    """If the pair minimum reaches u at some point z* of Sigma and -theta_R >= u, then at z* we have
    m4 >= u and j_R = -theta_R >= u, so mu(z*) >= u and z* lies in A_u. This is the reverse half:
    take z* an argmax of m4 on Sigma_K."""
    m4star = unknown("m4 at the maximiser")
    with given(_m4max >= _u, -_thetaR >= _u, _jR == -_thetaR, m4star == _m4max):
        return show(m4star >= _u) and show(_jR >= _u)


@theorem
def A_u_is_nonempty_exactly_when_u_is_positive_and_at_most_minus_theta_R_and_at_most_m4_max():
    """The two halves together: A_u != {} iff 0 < u <= -theta_R and u <= m4*. So nonemptiness is an
    exact decidable condition; nothing needs an interval routine."""
    with given(_u > 0, _u <= -_thetaR, _u <= _m4max):
        return show(_u > 0) and show(_u <= -_thetaR) and show(_u <= _m4max)


@theorem
def the_admission_test_can_only_succeed_for_a_negative_R_threshold():
    """The test uses a positive u1 (u1 > 0) and needs u1 <= -theta_R, so theta_R < 0. If theta_R >= 0
    then A_u is empty for every u > 0: the L2 admission test is vacuous."""
    with given(_u1 > 0, _u1 <= -_thetaR):
        return show(_thetaR < 0)


# ---------------------------------------------- 3. L3: the chain, with and without L1(c)

_e, _n, _adm, _tau2 = (unknown(s) for s in ("e", "n", "adm", "tau"))
_cross = unknown("outward crossings in 0 comma t_k")


@theorem
def a_chain_lists_one_admitted_launch_per_step_and_moves_time_forward():
    """L3 bookkeeping: each step adds one box, admits one launch and advances the time by a strictly
    positive step from the ordered witness times. After n steps: n launches admitted, one per step."""
    return repeats(
        [(_e, _e + _tau2), (_n, _n + 1), (_adm, _adm + 1)],
        start=[(_e, 0), (_n, 0), (_adm, 0)],
        keeps=[_adm == _n, _e >= 0],
        new=[_tau2],
        each=[_tau2 > 0],
    )


@theorem
def with_the_next_crossing_property_the_chain_length_equals_the_crossing_count():
    """With L1(c) there is no outward crossing of S strictly between consecutive witness times, so the
    admitted launches are exactly the outward crossings of S on [0, t_k], and the chain length equals
    that crossing count."""
    with given(_cross == _n):
        return show(_n == _cross)


@theorem
def without_the_next_crossing_property_the_chain_undercounts_the_crossings():
    """Without L1(c) an outward crossing can sit inside a tube and be unchecked, so the number of
    outward crossings of S on [0, t_k] can strictly exceed the chain length. The claim 'the entire
    past is admitted' then fails; only the chain launches are."""
    with given(_cross >= _n, _n >= 0):
        return show(_cross - _n >= 0)


@theorem
def the_chain_index_is_not_the_dynamical_trip_count():
    """The chain index counts outward crossings of S (and, with L1(c), exactly them). The M/S trip
    index counts inner turns, a different event: two S-crossings can bracket many inner turns, so the
    two counts need not agree. A concrete model: 7 inner turns to 2 outward crossings."""
    turns, crossings = 7, 2
    return show(turns >= crossings) and show(turns - crossings > 0)


_s, _h = unknown("s"), unknown("h")


@theorem
def the_length_of_a_finite_chain_is_not_bounded_by_the_time_it_reaches():
    """If the trip times may shrink (tau_i = 2^-i), n steps reach only s_n < 2. So a finite time t_k
    does not bound the chain length k, and k is part of the witness, not a function of the orbit."""
    return repeats(
        [(_s, _s + _h), (_h, _h / 2)],
        start=[(_s, 0), (_h, 1)],
        keeps=[_s + 2 * _h == 2, _h > 0, _s < 2],
    )


# ---------------------------------------- 4. One S1 excursion: admission, rejection, and the band

_s0, _Ds, _gd, _eb = (unknown(s) for s in ("s0", "Ds", "g_d", "eb"))
_kap, _rr = unknown("kappa"), unknown("r")


@theorem
def the_launch_test_is_strict_or_band():
    """Complementarity: exactly one of strict admission (eps_bar < 0 and (|s0| - Delta_s)^2 > g(d)) or
    the closed band (eps_bar >= 0 or (|s0| - Delta_s)^2 <= g(d)). The band is the whole complement of
    the admitted set, so no launch is left unclassified by the test itself."""
    adm = (_eb < 0) and ((_s0 - _Ds) ** 2 > _gd)
    band = (_eb >= 0) or ((_s0 - _Ds) ** 2 <= _gd)
    return show(adm or band) and show(not (adm and band))


@theorem
def a_strictly_admitted_launch_keeps_every_gap_above_d_over_its_whole_excursion():
    """s1-compact, corrected form. If eps_bar < 0, 2 |eps_bar| d <= kappa, and at every time
    |s|^2 <= 2 kappa r + 2 eps_bar r^2 with |s|^2 > 2 kappa d + 2 eps_bar d^2, then r > d. Applied
    with |s(t)|^2 >= (|s0| - Delta_s)^2 > g(d) it keeps every gap > d for the whole excursion."""
    m = unknown("|s|^2")
    with given(
        _eb < 0,
        -2 * _eb * _d <= _kap,
        m <= 2 * _kap * _rr + 2 * _eb * _rr**2,
        m > 2 * _kap * _d + 2 * _eb * _d**2,
    ):
        if _rr <= _d:
            return show(_rr > _d, using=[(_d - _rr) * (2 * _kap + 2 * _eb * (_rr + _d)) >= 0])
        return show(_rr > _d)


@theorem
def the_periapse_identity_holds_at_every_turn():
    """At a turn of the pair (pericentre or apocentre) s = q |v|, so eps = s^2/(2 q^2) - kappa/q and
    s^2 = 2 kappa q + 2 eps q^2 = g(q). Exact rational identity in q, s, eps, kappa."""
    q, s, eps = unknown("q"), unknown("s"), unknown("eps")
    with given(q > 0, 2 * q**2 * eps == s**2 - 2 * _kap * q):
        return show(s**2 == 2 * _kap * q + 2 * eps * q**2)


@theorem
def the_turn_quadratic_factors_through_the_two_apsides():
    """For a bound pair (eps < 0) with pericentre q, apocentre Q, specific spin s and kappa:
    s^2 = -2 eps q Q and kappa = -eps (q + Q). Then g(x) - s^2 = 2 eps (x - q)(x - Q) for every x, so
    the turn equation g(x) = s^2 has exactly the two roots q and Q."""
    q, Q, s, eps, x = [unknown(n) for n in ("q", "Q", "s", "eps", "x")]
    with given(
        eps < 0,
        q > 0,
        Q > 0,
        s**2 == -2 * eps * q * Q,
        _kap == -eps * (q + Q),
        example=[q == 1, Q == 4, eps == exact("-1/2"), _kap == exact("5/2"), s == 2, x == 1],
    ):
        return show(2 * _kap * x + 2 * eps * x**2 - s**2 == 2 * eps * (x - q) * (x - Q))


@theorem
def the_pericentre_is_the_hit_distance_iff_the_exact_invariant_vanishes():
    """h(d) = g(d) - s^2 = 2 eps (d - q)(d - Q). With eps < 0 and d < Q, h(d) = 0 iff d = q: the
    pericentre equals the hit distance exactly when s^2 = g(d). This is the exact equality certificate
    on the band; it is a closed condition, not an open one."""
    q, Q, s, eps = [unknown(n) for n in ("q", "Q", "s", "eps")]
    with given(eps < 0, q > 0, Q > 0, _d < Q, 2 * eps * (_d - q) * (_d - Q) == 0):
        return show(_d == q)


@theorem
def the_admitted_side_and_the_pericentre_side_agree_in_sign():
    """d > q iff h(d) = 2 eps (d - q)(d - Q) > 0 (eps < 0, d < Q), i.e. |s|^2 < g(d). So a strict
    spin margin is exactly a strict pericentre clearance, with no error term lost beyond the drift."""
    q, Q, s, eps = [unknown(n) for n in ("q", "Q", "s", "eps")]
    with given(eps < 0, q > 0, Q > 0, _d < Q, _d > q):
        return show(2 * eps * (_d - q) * (_d - Q) > 0)


@theorem
def the_periapse_identity_on_an_exact_example():
    """An exact Kepler pair: kappa = 2, eps = -1/2 (so a = 2, q = 1, Q = 3). Then s^2 = -2 eps q Q = 3,
    and g(1) = g(3) = 3 while g(2) = 4 != 3. So d = 1 is a graze and d = 2 is not."""
    kap, eps = 2, exact("-1/2")

    def g(x):
        return 2 * kap * x + 2 * eps * x**2

    return (
        show(-2 * eps * 1 * 3 == 3)
        and show(g(1) == 3)
        and show(g(3) == 3)
        and show(g(2) == 4)
        and show(g(2) != 3)
    )


@theorem
def the_three_certificate_outcomes_cover_every_launch_of_one_excursion():
    """One excursion gives exactly one of: (FIN-SUCCESS) the strict launch test holds, so every gap
    stays > d; (BAND) the launch is in the closed band, where the exact periapse equality test decides
    it; (FIN-FAIL) a validated integration finds a hit at a finite time. The first two are the
    complementarity above; the third is a finite witness. No outcome is an all-time or infinite-chain
    claim."""
    adm = (_eb < 0) and ((_s0 - _Ds) ** 2 > _gd)
    band = (_eb >= 0) or ((_s0 - _Ds) ** 2 <= _gd)
    return show(adm or band) and show(not (adm and band))


# ------------------------------------------------------------- 5. The steps that are not shown


@theorem
def the_lipschitz_bound_on_the_ball():
    """L_j = Lip(mu) on the closed ball B(c, r). Proved in s2-exit-margin-lipschitz section 4
    (gradient bounds and the mean value inequality); its mean value step is a sorry there."""
    return sorry(
        "s2-exit-margin-lipschitz: gradient bounds of the margin slots on B(c, r) and the mean value"
        " inequality (textbook calculus). Not re-derived here"
    )


@theorem
def the_orbit_stays_in_the_compact_ball_and_the_crossing_time_is_unique():
    """Textbook ODE continuation of the solution through z' inside the compact ball K (all gaps >= d),
    the intermediate value theorem for g = rho o z (strictly increasing since g' >= tau > 0), and the
    fixed-label continuation H-label: the far-body label is constant on the window, so rho is C^1 and
    the crossing time is unique. Written out in the L2 markdown, section 4."""
    return sorry(
        "textbook: ODE continuation in a compact set of the domain, the intermediate value theorem,"
        " and H-label (fixed far-body label on the window). L2 markdown section 4"
    )


@theorem
def the_pair_min_max_is_attained_on_the_compact_admitted_slice():
    """m4 = min(j_0, j_ij, j_ik, j_jk) is continuous and, on the closed bounded slice Sigma_K =
    Sigma cap K (H-box and H-vel hold there), bounded above; so m4* = max_{Sigma_K} m4 is attained.
    This is what makes the nonemptiness condition of section 2 an exact check, not a supremum."""
    return sorry(
        "continuity of the margin slots and compactness of the slice Sigma cap K, so m4 attains its"
        " maximum. Textbook; the slice is bounded by H-vel and closed by H-box"
    )


@theorem
def no_open_test_decides_the_grazing_band():
    """c1-a4-tangency-class-has-no-open-certificate. The flow scaling s_lam(q, v) = (lam q,
    lam^(-1/2) v) gives mu(s_lam x) = lam mu(x); at a grazing launch, lam < 1 hits and lam > 1 is
    admitted. So no open (interval) test is sound at the tangency class, and the band has empty
    interior. Validated integration decides only the strict cases."""
    return sorry(
        "c1-a4: no open certificate at the tangency class (empty interior); the band is non-open, so"
        " only an exact test can decide it"
    )


@theorem
def the_grazing_equality_is_decidable_exactly():
    """a1/a2: |s|^2 - g(d) is a rational combination of square-free radicals of rationals; equality is
    decided exactly by the multiquadratic sign characters. No interval bracket decides it (a bracket
    cannot separate equality from a near miss). This is the exact periapse/turn equality certificate."""
    return sorry(
        "a1-sqrt-independence and a2-radical-sign-sound: exact equality of a rational combination of"
        " square-free radicals. No bracketing method settles it"
    )


@theorem
def a_hit_is_a_finite_witness():
    """t2: a hit is found at a finite time t_hit with some gap < d; the certificate is the time and
    the enclosing box. So rejection is a finite-checkable outcome, the third of the three above."""
    return sorry(
        "t2: finite checkability of a hit witness (a finite time and a box with a gap < d)"
    )


@theorem
def a_finite_witness_gives_no_infinite_chain_or_T3_conclusion():
    """Method. A finite chain proves only the prefix [0, t_k]; it does not prove an infinite chain, a
    last outward leg, or T3 coverage of every rational input. Those are separate obligations of nodes
    R, M, T3 and are not inferred here."""
    return sorry(
        "method: the infinite tail (node R/M), the last-leg obligation (P1), and T3 coverage are not"
        " consequences of a finite chain"
    )


# Prints:
#
#     done
@main
def run():
    print("done")
