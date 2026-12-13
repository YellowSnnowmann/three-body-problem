"""Exact checks for the lemma r2-g3-s2-margin-as-state-function (node S2 of LEAF_B.md).

Joins by reading, in r2-g3-s2-margin-as-state-function.md (no program checks them):
  1. The Jacobi energy split E = E_P + T - U (textbook, hand, as in m2-turn-margin-formula).
  2. The reading of the hysteresis rule (s2-hysteresis-dwell-time), and that the label of the
     pair is part of the state.
  3. The Liouville remark of `the_end_state.chem.py` (read, docstring): no invariant set is a funnel.
  4. The two explicit states below are exact, but that an orbit through the u = 0 state stays
     in a compact set is NOT shown (named sorry).
No outside source. No float anywhere: every number is a Fraction.
"""

from fractions import Fraction as Q

from chemlean import *


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def norm2(a):
    return dot(a, a)


# ---------------------------------------------------------------------------
# 1. The margin is a state function: u = E_P + W = U - T.
# ---------------------------------------------------------------------------


@theorem
def the_margin_is_the_pair_energy_plus_the_binding():
    """u = E_P - E with E = -W is E_P + W. A function of the state and the label P only."""
    Ep, E, W, u = (unknown(s) for s in ("Ep", "E", "W", "u"))
    with given(E == -W, u == Ep - E):
        return show(u == Ep + W)


@theorem
def the_margin_is_the_far_pull_minus_the_far_motion():
    """E = E_P + T - U gives u = U - T (Jacobi split, hand join 1)."""
    Ep, T, U, E, u = (unknown(s) for s in ("Ep", "T", "U", "E", "u"))
    with given(E == Ep + T - U, u == Ep - E):
        return show(u == U - T)


@theorem
def a_bound_from_the_pull_and_the_motion_is_only_sufficient():
    """u >= Umin - Tsup when U >= Umin and T <= Tsup. Positive if Tsup < Umin. This is the whole
    content of 'a lower bound by the sup of T_far': it needs Umin, which comes from the size bound."""
    U, T, u, Umin, Tsup = (unknown(s) for s in ("U", "T", "u", "Umin", "Tsup"))
    with given(u == U - T, U >= Umin, T <= Tsup, example=[U == 3, T == 1, u == 2, Umin == 2, Tsup == 1]):
        return show(u >= Umin - Tsup)


@theorem
def a_bound_that_uses_only_the_binding_needs_a_wide_pair():
    """u = E_P + W >= W - Gmm/g because E_P >= -Gmm/g (kinetic part >= 0). So u > 0 if the pair gap
    g exceeds G m_i m_j / W: not true in a compact tail where g is near d."""
    Ep, W, B, g, u = (unknown(s) for s in ("Ep", "W", "B", "g", "u"))
    with given(g > 0, B > 0):
        with given(u == Ep + W, Ep >= -B / g, W > B / g, example=[Ep == -1, W == 2, B == 1, g == 1, u == 1]):
            return show(u > 0)


# ---------------------------------------------------------------------------
# 2. The trap lemma and its converse: positivity is an inequality for the orbit.
# ---------------------------------------------------------------------------


@theorem
def a_margin_trap_gives_the_margin_at_every_time():
    """Trap lemma, finite form. If the margin at the entry state is >= eps and every step (a jump
    at a switch or a drift between launches) keeps u >= eps, every later margin is >= eps.
    Exact finite check: a sequence with u_n >= eps stays above eps (induction; no loss is summed)."""
    eps = Q(1, 10)
    u = [Q(1), Q(9, 10), Q(11, 10), Q(1, 10), Q(2), Q(1, 2)]
    return all(x >= eps for x in u)


@theorem
def the_actual_losses_telescope_to_the_state_function():
    """With c_k := e_k - e_{k+1} the actual change of u, e_n = e_0 - sum c_k holds exactly. The
    'additive loss picture' is therefore not an estimate but an identity, and only its use with
    an upper bound on each |c_k| is the artefact."""
    e0, e1, e2, c0, c1 = (unknown(s) for s in ("e0", "e1", "e2", "c0", "c1"))
    with given(c0 == e0 - e1, c1 == e1 - e2):
        return show(e2 == e0 - (c0 + c1))


@theorem
def a_margin_can_stay_positive_with_losses_that_do_not_sum():
    """e_n alternates 3/2, 1/2, 3/2, 1/2, ...: inf e = 1/2 > 0 yet sum |c_k| = N after N steps
    (not summable). So summability of the losses is sufficient, never necessary: what is needed is
    that the partial sums of the signed losses stay below e_0 - eps."""
    e = [Q(3, 2) if n % 2 == 0 else Q(1, 2) for n in range(2001)]
    c = [e[k] - e[k + 1] for k in range(2000)]
    partial = Q(0)
    top = Q(0)
    for x in c:
        partial += x
        top = max(top, partial)
    return min(e) == Q(1, 2) and sum(abs(x) for x in c) == 2000 and top == Q(1)


# ---------------------------------------------------------------------------
# 3. u need not be positive on all of a compact region: an exact state with u = 0.
# ---------------------------------------------------------------------------

# Equal masses 1, G = 1. Bodies 1, 2, 3 on a line at 0, 1, 2. Pair P = (1, 2), far body 3.
# Velocities chosen so that the far body's motion T equals the pull U.
M = (Q(1), Q(1), Q(1))
Q0 = ((Q(0), Q(0)), (Q(1), Q(0)), (Q(2), Q(0)))
V0 = ((Q(-1, 2), Q(0)), (Q(-1, 2), Q(-1)), (Q(1), Q(1)))


def gap(q, a, b):
    return sub(q[a], q[b])


def energies(q, v, m, P):
    """(E, E_P, T, U, u) for the pair P = (i, j) with far body k, equal-or-not masses, G = 1.
    Gaps must have rational length: callers pass states whose gaps are whole."""
    i, j = P
    k = 3 - i - j
    mi, mj, mk = m[i], m[j], m[k]
    # lengths: all test states have gaps with rational length, found by exact square root
    def L(a, b):
        s = norm2(sub(q[a], q[b]))
        n, d = s.numerator, s.denominator
        from math import isqrt

        rn, rd = isqrt(n), isqrt(d)
        assert rn * rn == n and rd * rd == d, "gap length not rational"
        return Q(rn, rd)

    r_ij, r_ik, r_jk = L(i, j), L(i, k), L(j, k)
    K = sum(m[a] * norm2(v[a]) for a in range(3)) / 2
    Vpot = -(mi * mj / r_ij + mi * mk / r_ik + mj * mk / r_jk)
    E = K + Vpot
    w = sub(v[i], v[j])
    mu = mi * mj / (mi + mj)
    EP = mu * norm2(w) / 2 - mi * mj / r_ij
    # far body relative to the pair centre
    cm = tuple((mi * v[i][x] + mj * v[j][x]) / (mi + mj) for x in range(2))
    rho_dot = sub(v[k], cm)
    muk = mk * (mi + mj) / (mi + mj + mk)
    T = muk * norm2(rho_dot) / 2
    U = mk * (mi / r_ik + mj / r_jk)
    return E, EP, T, U, EP - E


@theorem
def an_exact_state_with_zero_margin_and_a_wide_enough_floor():
    """State above: momentum 0, centre at rest, all gaps >= 1, the pair (1, 2) is a nearest pair,
    E = -3/4 < 0, T = U = 3/2, so u = 0 exactly. It lies in {E = -W, gaps >= 1} for W = 3/4. A
    state of the closed region with u = 0 exists. NOT shown: that an orbit stays compact through it."""
    mom = tuple(sum(M[a] * V0[a][x] for a in range(3)) for x in range(2))
    pos = tuple(sum(M[a] * Q0[a][x] for a in range(3)) / 3 for x in range(2))
    E, EP, T, U, u = energies(Q0, V0, M, (0, 1))
    gaps_ok = all(norm2(sub(Q0[a], Q0[b])) >= 1 for a, b in ((0, 1), (0, 2), (1, 2)))
    nearest = norm2(sub(Q0[0], Q0[1])) <= min(norm2(sub(Q0[0], Q0[2])), norm2(sub(Q0[1], Q0[2])))
    return mom == (0, 0) and gaps_ok and nearest and E == Q(-3, 4) and T == Q(3, 2) and U == Q(3, 2) and u == 0 and EP == E and pos == (1, 0)


@theorem
def the_same_state_with_the_far_body_slower_has_positive_margin():
    """Scale the far velocity: far body at rest relative to the pair centre has T = 0, u = U > 0.
    The margin is continuous in the state, so u = 0 is crossed on the way: the zero set is a real
    hypersurface in the region, not a boundary artefact. Checked: u(T=0) = 3/2 for the same positions."""
    v = ((Q(0), Q(0)), (Q(0), Q(0)), (Q(0), Q(0)))
    E, EP, T, U, u = energies(Q0, v, M, (0, 1))
    return T == 0 and u == Q(3, 2) and U == Q(3, 2)


# ---------------------------------------------------------------------------
# 4. Two compact forward invariant sets on which u >= eps holds: they exist.
# ---------------------------------------------------------------------------


@theorem
def the_equal_mass_lagrange_orbit_has_margin_five_quarters():
    """Equal masses 1, G = 1, side a = 1. Rigid rotation, omega^2 = 3 (centripetal balance
    (omega^2 R)^2 = 3 with R^2 = 1/3, checked). K = 3/2, V = -3, E = -3/2, pair relative speed^2 =
    omega^2 = 3, E_P = (1/4) 3 - 1 = -1/4, so u = 5/4 at every time. All gaps are equal, so the
    hysteresis label never changes (g_P = h g_min fails for h > 1). Hand join: the orbit exists."""
    om2, R2 = Q(3), Q(1, 3)
    balance = om2 * om2 * R2 == 3
    K = 3 * om2 * R2 / 2
    E = K - 3
    EP = Q(1, 4) * om2 - 1
    return balance and K == Q(3, 2) and E == Q(-3, 2) and EP == Q(-1, 4) and EP - E == Q(5, 4)


@theorem
def the_equal_mass_euler_orbit_has_margin_nine_sixteenths():
    """Equal masses 1, G = 1, bodies at -1, 0, 1 rotating rigidly: omega^2 = 1 + 1/4 = 5/4 (outer
    body: pull 1 + 1/4 = omega^2 * 1). K = 5/4, V = -5/2, E = -5/4. Pair (-1, 0): relative speed^2 =
    omega^2, E_P = (1/4)(5/4) - 1 = -11/16, so u = 9/16 at every time. Gaps 1, 1, 2 are constant."""
    om2 = Q(1) + Q(1, 4)
    K = om2 * (1 + 0 + 1) / 2
    V = -(1 + 1 + Q(1, 2))
    E = K + V
    EP = Q(1, 4) * om2 - 1
    return om2 == Q(5, 4) and K == Q(5, 4) and E == Q(-5, 4) and EP == Q(-11, 16) and EP - E == Q(9, 16)


# ---------------------------------------------------------------------------
# 5. Moving the margin: the exact rate and the exact jump (no Lipschitz constant).
# ---------------------------------------------------------------------------


@theorem
def the_rate_of_the_margin_is_the_tidal_power():
    """Between switches E is constant, so du/dt = dE_P/dt. With mu M_P = m_i m_j and
    w' = -G M_P r/|r|^3 + D (D = A_i - A_j, the far body's tidal acceleration), s = r.w,
    dE_P/dt = mu w.w' + G m_i m_j s/|r|^3 = mu w.D. Scalar form, nonlinear steps by substitution."""
    mu, MP, G, mi, mj, s, R3, wD, wwp, Edot = (unknown(x) for x in ("mu", "MP", "G", "mi", "mj", "s", "R3", "wD", "wwp", "Edot"))
    with given(R3 > 0):
        with given(mu * MP == mi * mj, wwp == -G * MP * s / R3 + wD, Edot == mu * wwp + G * mi * mj * s / R3):
            return show(Edot == mu * wD)


@theorem
def the_jump_of_the_margin_at_a_switch_is_a_difference_of_pair_energies():
    """At a switch from P to Q the state is unchanged, so u_Q - u_P = E_Q - E_P at that state:
    a state function with no accumulated error. What must be positive is u_Q = E_Q - E there."""
    EQ, EP, E, uQ, uP = (unknown(x) for x in ("EQ", "EP", "E", "uQ", "uP"))
    with given(uQ == EQ - E, uP == EP - E):
        return show(uQ - uP == EQ - EP)


# ---------------------------------------------------------------------------
# 6. Named sorries: the steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def the_labelled_closure_of_an_orbit_is_forward_invariant():
    """Open join. The hysteresis flow on the state x label is not continuous at grazing states
    (g_P = h g_min exactly with the gap ratio touching h). Needed for 'Omega = closure of the
    forward orbit' to be a forward invariant set. See the md, section 4."""
    return sorry("labelled_closure_invariance: grazing at the switch surface is not excluded")


@theorem
def an_orbit_through_a_zero_margin_state_stays_compact():
    """Open. The state of `an_exact_state_with_zero_margin...` has T = U >= 0 i.e. non-negative outer
    energy. It is not shown that its orbit keeps all gaps >= d and I < S for all t. So 'a state in the
    closure with u = 0 and an orbit approaching it' is NOT given. Numerical runs (evidence only)
    show u < 0 at compact times on transient orbits."""
    return sorry("zero_margin_orbit_confined: existence of a bounded orbit through u = 0 not shown")


@theorem
def a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets():
    """Liouville, as in `the_end_state.chem.py` (read). mu(phi_t Omega) = mu(Omega) and phi_t Omega
    inside Omega give mu(Omega minus phi_t Omega) = 0. For the hybrid flow with labels this is a join
    by reading (the volume form is kept between switches; at a switch the state is not moved)."""
    return sorry("liouville_hybrid: volume kept across switch surfaces, read from the_end_state")


if __name__ == "__main__":
    pass
