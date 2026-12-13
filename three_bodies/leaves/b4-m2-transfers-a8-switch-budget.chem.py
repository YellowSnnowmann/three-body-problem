"""Leaf b4-m2-transfers-a8-switch-budget.

Group m2-transfers, residual ids m2-transfers-r17 (the per-switch margin loss on a
finite segment) and m2-transfers-r16 (the switch count versus turns/density). Serves
node M2 of LEAF_B.md, in the mechanical-sandwich strategy.

G = 1 unless written. Masses mi, mj, mk > 0. Sigma = mi mj + mi mk + mj mk. E = -W < 0.
On a safe prefix with gap floor d > 0 all three gaps are >= d.

WHAT THIS PROGRAM CHECKS (exact rational algebra):

  A. the switch state, and the SHARP per-switch loss in terms of the switch's OWN
     nearest gap p (not the global floor d):
     A0a/A0b  the pair product <= Sigma, and U_pair = m_a m_b/r_ab <= Sigma/d;
     A1/A2/A3 the pair energy lies in [-Sigma/d, Sigma/d] (state bound), so two pair
              energies at one state differ by at most 2 Sigma/d, giving the crude
              per-switch loss c_crude = 2 Sigma/d, uniform and gate-free;
     A4a      at a switch, all three gaps are >= p, so the total potential U <= Sigma/p;
     A4b/A4c  T_total = U - W <= U <= Sigma/p, so every far-body kinetic energy <= Sigma/p;
     A5       the SHARP per-switch loss: u_P - u_Q <= (B_k + Sigma)/p and
              u_Q - u_P <= (B_j + Sigma)/p, with B_j = m_j(M-m_j), B_k = m_k(M-m_k);
              hence |u_P - u_Q| <= (B_j + B_k + Sigma)/p =: c(p);
     A6       the nearest gap at a switch obeys p <= b0 = Sigma/W (the energy bound);
     A7       the polynomial mass inequality 7 (B_j + B_k + Sigma) >= c_{k_0} for
              every choice k_0 of the launch far body (nonnegative coefficients);
     A8       the FENCE: the natural uniform loss c_seg >= (B_j+B_k+Sigma)/b0 and the
              far-turn launch margin e <= c_{k_0}/(7 b0); by A7, c_seg >= e, so the
              additive budget with the natural loss is VACUOUS (tau* <= 0);
     A9       the diameter at a switch is at most (h+1) b0: switches are compact events.
  B. the exact hysteresis jump identity
        u_P - u_Q = mi (mk - mj/h)/p + (Tj - Tk)
     on the switch set r_ij = h p, r_ik = p (B1); its cancellation of the third gap and
     its loose constant (B2).
  C. an induction (repeats) that the cumulative ABSOLUTE per-switch loss over N switches
     is at most N * c (C1), and the cleared finite-segment budget: with
     N (h-1) d <= (h-1) d + 2 V tau and 2 V tau c < (e - c)(h-1) d, one has N c < e and
     the margin e - N c > 0 (C2); tau* > 0 iff e > c (C3, C3b); the crude fence C2c.
  D. the switch count is linear in time, N c <= T (D1), and the count hypotheses (gaps
     >= c, count <= T/c) admit a ZERO-density itinerary (D2, D3).
  E. a bounded inter-switch gap M gives positive density N(T)/T >= 1/M - (s0+M)/(MT)
     (E1): R-TIME => DENS. Infinitely many switches give |B| = infinity, not density (E2).

WHAT IS NOT SHOWN HERE (hand or read joins in the .md, and the named sorries):

  J-measure  N disjoint intervals of length >= c inside [0,T] give N c <= T.
  J-jacobi   the far-body form of the energy split u = E_P - E = U_far - T_far.
  J-turn     the far-turn margin bound u <= c_k/(R - b0) of the gate-free leaf
             b4-m2-transfers-a6-b2-gatefree-margin (the a6 sandwich, proved there with no
             sorry, resting on its hand joins J1-J6); its upper side holds at every time with
             the pair innermost and R > 3 b0, so at R >= S1 = 8 b0 it gives u <= c_k/(7 b0).
  J-launch   the launch margin e is read at the launch, an outward crossing of the section
             S1 = 8 b0 (R = S1) with the current pair innermost; J-turn's upper side holds
             there, giving e <= c_{k_0}/(7 b0).
  J-sec      S1 = 8 b0 and "no change of the nearest pair above S1"
             (b4-m2-transfers-a2-pairchange-sandwich, Lemma 5.1), the triangle step.
  J-attain   that a safe segment realises a switch whose ACTUAL loss is close to the
             state bound c(p) (the J-orbit step; see the named sorry).
  J-sparse   that a real safe rational orbit realises the sparse itinerary (the named
             sorry `a_real_orbit_realises_the_sparse_itinerary`; node B).
  J-dens     that DENS does not imply R-TIME (only R-TIME => DENS is shown).

No float decides anything. The only real closed-form constants are Sigma, d, h, V, c.
"""

from chemlean import *

# ============================================================ SYMBOLS

mi, mj, mk = [unknown("m_" + s, above=0) for s in ("i", "j", "k")]
M = mi + mj + mk
Sig = mi * mj + mi * mk + mj * mk  # Sigma, the sum of the three mass products
d = unknown("d", above=0)  # gap floor on the safe prefix
W = unknown("W", above=0)  # E = -W
h = unknown("h", above=1)  # hysteresis factor
p = unknown("p", above=0)  # the nearest gap at a switch (= r_ik)
gR = unknown("r_jk", above=0)  # the third gap r_jk at a switch
V = unknown("V", above=0)  # speed constant
Tj = unknown("T_j")  # far kinetic energy of j
Tk = unknown("T_k")  # far kinetic energy of k
b0 = Sig / W  # Sigma / W, the energy gap scale (m2-turn-margin-formula)

# ============================================================ A. THE PER-SWITCH LOSS


@theorem
def A0a_the_pair_mass_product_is_at_most_sigma():
    """For positive masses, m_a m_b <= Sigma = mi mj + mi mk + mj mk for every pair
    {a,b}: the other product terms are nonnegative. Checked as a polynomial inequality."""
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 2, mk == 3]):
        return show(mi * mj <= Sig)


@theorem
def A0b_the_pair_potential_is_at_most_sigma_over_d():
    """U_pair = m_a m_b / r_ab with r_ab >= d > 0 and m_a m_b <= Sigma, so
    U_pair <= Sigma/d. This is the potential half of A1, with the mass product bounded
    by A0a rather than assumed."""
    r = unknown("r_ab", above=0)
    Upair = unknown("U_pair")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        d > 0,
        r >= d,
        mi * mj <= Sig,
        Upair == mi * mj / r,
        example=[mi == 1, mj == 1, mk == 1, d == 1, r == 1, Upair == 1],
    ):
        return show(Upair <= Sig / d)


@theorem
def A1_the_pair_energy_lies_within_sigma_over_d():
    """On a safe prefix (all three gaps >= d, energy E = -W < 0) the instantaneous
    two-body energy E_P = T_pair - U_pair of any pair obeys -Sigma/d <= E_P <= Sigma/d.

    Proof. (i) T_pair = (1/2) mu_ab |v_ab|^2 <= T_total (Jacobi split, a nonnegative far
    term), and T_total = E + U <= U <= Sigma/d because E < 0 and each potential term
    m_a m_b / r_ab <= m_a m_b / d <= Sigma/d. So 0 <= T_pair <= Sigma/d.
    (ii) U_pair = m_a m_b / r_ab <= m_a m_b / d <= Sigma/d, and U_pair >= 0.
    (iii) E_P = T_pair - U_pair, so E_P <= T_pair <= Sigma/d and E_P >= -U_pair >= -Sigma/d.
    Hence |E_P| <= Sigma/d. Checked for arbitrary positive masses and arbitrary d > 0."""
    Tpair = unknown("T_pair")
    Ttot = unknown("T_total")
    Upair = unknown("U_pair")
    Ep = unknown("E_pair")
    S = unknown("Sigma", above=0)
    dd = unknown("d", above=0)
    with given(
        Tpair >= 0,
        Ttot >= Tpair,
        Ttot <= S / dd,
        Upair >= 0,
        Upair <= S / dd,
        Ep == Tpair - Upair,
        example=[Tpair == 0, Ttot == 0, Upair == 1, Ep == -1, S == 3, dd == 1],
    ):
        a1 = show(Ep <= S / dd)
        a2 = show(-Ep <= S / dd)
        a3 = show(Ep >= -S / dd)
        a4 = show(abs(Ep) <= S / dd)
    return a1 and a2 and a3 and a4


@theorem
def A2_two_pair_energies_at_one_state_differ_by_at_most_two_sigma_over_d():
    """At one physical state two pair energies E_P, E_Q each lie in [-Sigma/d, Sigma/d]
    (A1), so E_Q - E_P lies in [-2 Sigma/d, 2 Sigma/d]. Written without |.| in the
    hypotheses: from E_P <= Sigma/d, -E_P <= Sigma/d, E_Q <= Sigma/d, -E_Q <= Sigma/d,
    the difference E_Q - E_P and its negative are both at most 2 Sigma/d. This is the
    exact bound on the size of the margin jump across a switch; it uses only the state
    bounds, no gate and no A(x)."""
    Ep = unknown("E_pair_old")
    Eq = unknown("E_pair_new")
    S = unknown("Sigma", above=0)
    dd = unknown("d", above=0)
    with given(
        Ep <= S / dd,
        -Ep <= S / dd,
        Eq <= S / dd,
        -Eq <= S / dd,
        example=[Ep == 1, Eq == -1, S == 3, dd == 1],
    ):
        a1 = show(Eq - Ep <= 2 * S / dd)
        a2 = show(Ep - Eq <= 2 * S / dd)
        a3 = show(abs(Eq - Ep) <= 2 * S / dd)
    return a1 and a2 and a3


@theorem
def A3_the_crude_per_switch_loss_is_uniform_and_explicit():
    """The turn margin of the current pair is u = E_P - E. Because E is conserved, the
    margin jump across a switch from pair P to pair Q is exactly u_P - u_Q = E_P - E_Q,
    bounded in absolute value by c_crude = 2 Sigma/d (A2). The SAME c_crude works at
    every switch on the safe segment: it depends only on the masses and d. This resolves
    the EXISTENCE half of the sorry per_switch_loss_c of r2-g3-s2 with no A(x) and no
    gate; the sharper loss is A5, and A8 shows the natural loss is vacuous."""
    S = unknown("Sigma", above=0)
    dd = unknown("d", above=0)
    c = 2 * S / dd
    with given(S > 0, dd > 0, example=[S == 3, dd == 1]):
        a1 = show(c > 0)
        a2 = show(c * dd == 2 * S)
        a3 = show(c == 2 * S / dd)
    return a1 and a2 and a3


@theorem
def A4a_the_total_potential_at_a_switch_is_at_most_sigma_over_p():
    """At a hysteresis switch the nearest gap is p = r_ik and r_ij = h p >= p, r_jk >= p
    (rule of s2-hysteresis-dwell-time: the new pair is a global minimum). So every gap is
    >= p and U = mi mj/r_ij + mi mk/r_ik + mj mk/r_jk <= Sigma/p. Checked, term by term
    and then summed."""
    ri = unknown("r_ij", above=0)
    rk = unknown("r_ik", above=0)
    rjk = unknown("r_jk", above=0)
    U = unknown("U")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        p > 0,
        ri >= p,
        rk >= p,
        rjk >= p,
        mi * mj / ri + mi * mk / rk + mj * mk / rjk == U,
        example=[mi == 1, mj == 1, mk == 1, p == 1, ri == 2, rk == 2, rjk == 2, U == 3 / 2],
    ):
        a1 = show(mi * mj / ri <= mi * mj / p)
        a2 = show(mi * mk / rk <= mi * mk / p)
        a3 = show(mj * mk / rjk <= mj * mk / p)
        a4 = show(Sig / p >= U)
    return a1 and a2 and a3 and a4


@theorem
def A4b_the_total_kinetic_at_a_switch_is_at_most_sigma_over_p():
    """T_total = U + E = U - W <= U <= Sigma/p at a switch (E = -W < 0 and A4a). The
    symbol S below is Sigma = mi mj + mi mk + mj mk, carried in from A4a. Checked."""
    S = unknown("Sigma", above=0)
    U = unknown("U")
    Ttot = unknown("T_total")
    with given(
        W > 0,
        S / p >= U,
        Ttot == U - W,
        example=[W == 1, U == 3, S == 3, p == 1, Ttot == 2],
    ):
        return show(Ttot <= S / p)


@theorem
def A4c_each_far_kinetic_at_a_switch_is_at_most_sigma_over_p():
    """Each far-body kinetic energy T_f is a part of T_total (nonnegative rest), so
    T_f <= T_total <= Sigma/p (A4b). S below is Sigma. Checked. This is the SHARP kinetic
    bound: it uses the switch's own gap p, not the global floor d."""
    S = unknown("Sigma", above=0)
    Tf = unknown("T_far")
    Ttot = unknown("T_total")
    with given(
        Tf >= 0,
        Ttot >= Tf,
        Ttot <= S / p,
        example=[Tf == 1, Ttot == 2, S == 3, p == 1],
    ):
        return show(Tf <= S / p)


@theorem
def A5_the_sharp_per_switch_loss_is_bounded_by_the_switch_gap():
    """The SHARP per-switch loss, in the switch's own nearest gap p. With
    B_j = m_j(M - m_j) and B_k = m_k(M - m_k), and the EXACT switch identity
    u_P - u_Q = mi (mk - mj/h)/p + (T_j - T_k) (B1 below, proved), the terms with the third
    gap cancel and, since h > 1, T_j, T_k >= 0 and T_j, T_k <= Sigma/p (A4c):

      u_P - u_Q <= mi mk/p + T_j <= (B_k + Sigma)/p,
      u_Q - u_P <= mi mj/(h p) + T_k <= (B_j + Sigma)/p.

    So |u_P - u_Q| <= (B_j + B_k + Sigma)/p =: c(p). This is the sharp uniform loss for a
    finite segment: it depends on the segment's own switch gap, and no A(x) and no gate are
    used. The identity is taken as a `given` here and proved as B1."""
    uP = unknown("u_P")
    uQ = unknown("u_Q")
    Bj = mj * (M - mj)
    Bk = mk * (M - mk)
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        h > 1,
        p > 0,
        Tj >= 0,
        Tj <= Sig / p,
        Tk >= 0,
        Tk <= Sig / p,
        uP - uQ == mi * (mk - mj / h) / p + (Tj - Tk),
    ):
        a1 = show(uP - uQ <= (Bk + Sig) / p)
        a2 = show(uQ - uP <= (Bj + Sig) / p)
        a3 = show(uP - uQ <= (Bj + Bk + Sig) / p)
        a4 = show(uQ - uP <= (Bj + Bk + Sig) / p)
    return a1 and a2 and a3 and a4


@theorem
def A6_the_switch_gap_is_at_most_b0():
    """The nearest gap p at a switch is the global minimum gap, and the energy bound
    gives it at most b0 = Sigma/W. Proof. At a switch every gap is >= p, so U <= Sigma/p
    (A4a); and U >= W (since T = U + E = U - W >= 0). Hence W <= Sigma/p, that is
    p <= Sigma/W = b0. Checked."""
    ri = unknown("r_ij", above=0)
    rk = unknown("r_ik", above=0)
    rjk = unknown("r_jk", above=0)
    U = unknown("U")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        W > 0,
        p > 0,
        ri >= p,
        rk >= p,
        rjk >= p,
        mi * mj / ri + mi * mk / rk + mj * mk / rjk == U,
        W <= U,
        example=[mi == 1, mj == 1, mk == 1, W == 1, p == 1, ri == 2, rk == 2, rjk == 2, U == 3 / 2],
    ):
        a1 = show(Sig / p >= U)
        a2 = show(p <= Sig / W)
    return a1 and a2


@theorem
def A7_the_mass_inequality_for_every_launch_far_body():
    """The polynomial mass inequality 7 (B_j + B_k + Sigma) >= c_{k_0} for every choice
    of the launch far body k_0 in {i, j, k}, with B_f = m_f(M - m_f), c_f = m_f(M - m_f),
    Sigma = mi mj + mi mk + mj mk. Proof. B_j + B_k + Sigma expands to
    2 mi mj + 2 mi mk + 3 mj mk, so 7(.) = 14 mi mj + 14 mi mk + 21 mj mk, and each
    c_{k_0} is mi mj + mi mk (k_0 = i), mi mj + mj mk (k_0 = j), or mi mk + mj mk
    (k_0 = k); the differences are 13 mi mj + 13 mi mk + 21 mj mk, 13 mi mj + 14 mi mk +
    20 mj mk, and 14 mi mj + 13 mi mk + 20 mj mk, all with nonnegative coefficients.
    Checked for all three."""
    ci = mi * (M - mi)
    cj = mj * (M - mj)
    ck = mk * (M - mk)
    Bj = mj * (M - mj)
    Bk = mk * (M - mk)
    with given(mi > 0, mj > 0, mk > 0):
        a1 = show(7 * (Bj + Bk + Sig) >= ci)
        a2 = show(7 * (Bj + Bk + Sig) >= cj)
        a3 = show(7 * (Bj + Bk + Sig) >= ck)
    return a1 and a2 and a3


@theorem
def A8_the_natural_uniform_loss_is_at_least_the_launch_margin():
    """THE FENCE. On a finite segment, the natural uniform per-switch loss is
    c_seg = (B_j + B_k + Sigma)/p_min, with p_min the least switch gap; c_seg >=
    (B_j + B_k + Sigma)/b0 by A6. The launch margin e is read at the launch (an outward
    crossing of S1 = 8 b0, J-launch): the upper side of J-turn (the sandwich of
    b4-m2-transfers-a6-b2-gatefree-margin) holds at R > 3 b0, so at R >= S1 = 8 b0 it gives
    e <= c_{k_0}/(R - b0) <= c_{k_0}/(7 b0). By A7, 7(B_j + B_k + Sigma) >= c_{k_0}, so
    (B_j + B_k + Sigma)/b0 >= c_{k_0}/(7 b0) and therefore

        c_seg >= (B_j + B_k + Sigma)/b0 >= c_{k_0}/(7 b0) >= e.

    So the additive finite-segment budget r2-g3-s2 (tau* > 0 iff e > c) certifies no
    positive time for the natural loss: it is VACUOUS. Checked as the two linear steps.
    (Whether a SMALLER valid loss, below the state bound, would be non-vacuous is the
    J-attain step, not decided here.)"""
    cseg = unknown("c_seg")
    e = unknown("e")
    ck0 = unknown("c_k0")
    bb = unknown("b0", above=0)
    Bj = mj * (M - mj)
    Bk = mk * (M - mk)
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        W > 0,
        bb == Sig / W,
        cseg >= (Bj + Bk + Sig) / bb,
        e <= ck0 / (7 * bb),
        7 * (Bj + Bk + Sig) >= ck0,
        example=[mi == 1, mj == 1, mk == 1, W == 1, bb == 3, cseg == 3, e == 1 / 21, ck0 == 2],
    ):
        a1 = show((Bj + Bk + Sig) / bb >= ck0 / (7 * bb))
        a2 = show(cseg >= e)
    return a1 and a2


@theorem
def A9_the_diameter_at_a_switch_is_at_most_h_plus_one_b0():
    """A switch is a COMPACT event: with r_ik = p <= b0 (A6) and r_ij = h p, the largest
    gap obeys D <= r_ij + r_ik = (h+1) p <= (h+1) b0 (triangle inequality). So all three
    bodies are within a ball of diameter (h+1) b0 at every switch, and (with J-sec) no
    switch of the nearest pair happens above the section S1 = 8 b0. Checked."""
    ri = unknown("r_ij", above=0)
    rk = unknown("r_ik", above=0)
    D = unknown("D", above=0)
    with given(h > 1, p > 0, p <= b0, ri == h * p, rk == p, ri + rk >= D):
        return show((h + 1) * b0 >= D)


# ============================================================ B. THE EXACT SWITCH IDENTITY


@theorem
def B1_the_exact_hysteresis_jump_identity():
    """At a hysteresis switch from pair (i,j) (far body k) to pair (i,k) (far body j) the
    gaps obey r_ij = h p, r_ik = p, r_jk = gR (gR >= p at a global-minimum switch). In the
    far-body form of the margin (J-jacobi)
        u_P = mk (mi/r_ik + mj/r_jk) - T_k,     u_Q = mj (mi/r_ij + mk/r_jk) - T_j,
    so the r_jk terms cancel exactly and
        u_P - u_Q = mi (mk - mj/h)/p + (T_j - T_k).                        (B1)
    Checked as an exact rational identity for all positive masses, h > 1, p > 0, gR > 0."""
    q = unknown("r_ij")
    r = unknown("r_ik")
    t = unknown("r_jk")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        h > 1,
        p > 0,
        gR > 0,
        r > 0,
        q > 0,
        t > 0,
        r == p,
        q == h * p,
        t == gR,
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            h == 2,
            p == 1,
            gR == 1,
            Tj == 0,
            Tk == 0,
            q == 2,
            r == 1,
            t == 1,
        ],
    ):
        uP = mk * (mi / r + mj / t) - Tk
        uQ = mj * (mi / q + mk / t) - Tj
        return show(uP - uQ == mi * (mk - mj / h) / p + (Tj - Tk))


@theorem
def B2_the_identity_constant_is_bounded_by_the_state_bound():
    """The identity (B1) gives a second, looser bound c_id = mi (mk + mj)/p + (T_j + T_k)
    (since h > 1 and mk - mj/h <= mk). With p >= d and T_j, T_k <= Sigma/d it is at most
    mi (mk + mj)/d + 2 Sigma/d, a valid but LOOSER constant than the crude c_crude =
    2 Sigma/d of A3 only when its mass term is added to it; the sharp constant is the
    state-difference bound A5. Checked."""
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        d > 0,
        p >= d,
        h > 1,
        Tj <= Sig / d,
        Tk <= Sig / d,
        example=[mi == 1, mj == 2, mk == 3, d == 1, p == 1, h == 2, Tj == 0, Tk == 0],
    ):
        c_id = mi * (mk + mj) / p + (Tj + Tk)
        c_state = mi * (mk + mj) / d + 2 * Sig / d
        a1 = show(c_id <= c_state)
        a2 = show(2 * Sig / d <= c_state)
    return a1 and a2


# ============================================================ C. THE FINITE-SEGMENT BUDGET


@theorem
def C1_the_cumulative_switch_loss_is_at_most_the_count_times_c():
    """Induction (repeats) over the switches: let `total` be the cumulative ABSOLUTE
    per-switch loss and `bound` = N c, starting both at 0. Each switch adds a term of
    size at most c (assumed for each step in `each`), and c >= 0. Then after any number of
    steps total <= bound and -total <= bound, so the absolute cumulative loss over N
    switches is at most N c. This is 'a segment with N switches loses at most N c' for the
    per-switch part, proved by induction."""
    total = unknown("total")
    bound = unknown("bound")
    term = unknown("term")
    c = unknown("c_switch", above=0)
    with given(c >= 0, example=[total == 0, bound == 0, term == 0, c == 1]):
        return repeats(
            [(total, total + term), (bound, bound + c)],
            start=[(total, 0), (bound, 0)],
            keeps=[total <= bound, -total <= bound],
            new=[term],
            each=[term <= c, -term <= c],
        )


@theorem
def C2_below_tau_star_the_budget_is_not_used_up():
    """The cleared finite-segment budget of r2-g3-s2. Put k = (h-1)d > 0. The dwell count
    gives N k <= k + 2 V tau. If moreover 2 V tau c < (e - c) k (the cleared form of
    tau < tau* = ((e/c - 1)(h-1)d)/(2V)), then N c < e, so the margin e - N c after N
    switches is positive. Checked for arbitrary c > 0."""
    e = unknown("e")
    c = unknown("c")
    k = unknown("k", above=0)
    tau = unknown("tau", above=0)
    N = unknown("N")
    with given(
        c > 0,
        k > 0,
        tau >= 0,
        N * k <= k + 2 * V * tau,
        2 * V * tau * c < (e - c) * k,
        example=[e == 10, c == 1, k == 1, tau == 1, N == 1, V == 1],
    ):
        return show(N * c < e)


@theorem
def C2b_the_margin_after_the_switches_stays_positive():
    """If every switch loses at most c in absolute value over N switches (C1) and there is
    NO loss between switches (hypothesis H3 of r2-g3-s2, not shown here), the margin after
    the switches is at least e - N c. With N c < e (C2) it is positive. The two components
    are: the per-switch loss bound (proved, A5) and the inter-switch carry (H3, a
    hypothesis; the exact carry is the SIGNED telescoping sum, not a sum of absolute
    losses)."""
    e = unknown("e")
    c = unknown("c")
    N = unknown("N")
    loss = unknown("cumulative_absolute_loss")
    with given(
        c >= 0,
        N >= 0,
        loss <= N * c,
        N * c < e,
        example=[e == 10, c == 1, N == 1, loss == 1],
    ):
        a1 = show(loss < e)
        a2 = show(e - loss > 0)
    return a1 and a2


@theorem
def C2c_the_crude_budget_is_vacuous():
    """The crude per-switch loss c_crude = 2 Sigma/d is at least as large as ANY margin on
    the safe segment, so the condition e > c_crude of C3 can never hold and the additive
    finite-segment budget certifies no positive time at all. Proof. The margin is
    u = E_P - E = E_P + W. By A1, E_P <= Sigma/d; and W = -E = U - T <= U <= Sigma/d.
    Hence u <= 2 Sigma/d = c_crude, and every turn margin e is such a value, so
    e <= c_crude and tau* <= 0. Checked. This fences the crude c; A8 fences the sharp one."""
    Ep = unknown("E_pair")
    Wm = unknown("W")
    S = unknown("Sigma", above=0)
    dd = unknown("d", above=0)
    with given(
        S > 0,
        dd > 0,
        Ep <= S / dd,
        Wm <= S / dd,
        example=[Ep == 1, Wm == 1, S == 3, dd == 1],
    ):
        c_crude = 2 * S / dd
        u = Ep + Wm
        a1 = show(u <= c_crude)
        a2 = show(u - c_crude <= 0)
    return a1 and a2


@theorem
def C3_tau_star_is_positive_when_the_margin_exceeds_the_loss():
    """tau* = ((e/c - 1)(h-1)d)/(2V): with c > 0, h > 1, d > 0, V > 0 and e > c, tau* has
    the sign of e/c - 1 > 0. Checked, with the exact identity
    tau* (2 V c) = (e - c)(h - 1) d."""
    e = unknown("e")
    c = unknown("c")
    with given(
        c > 0, h > 1, d > 0, V > 0, e > c, example=[e == 10, c == 1, h == 2, d == 1, V == 1]
    ):
        taustar = (e / c - 1) * (h - 1) * d / (2 * V)
        a1 = show(taustar > 0)
        a2 = show(taustar * (2 * V * c) == (e - c) * (h - 1) * d)
    return a1 and a2


@theorem
def C3b_tau_star_is_not_positive_when_the_loss_reaches_the_margin():
    """With e <= c (and c > 0, h > 1, d > 0, V > 0), e/c - 1 <= 0, so tau* <= 0 and the
    budget certifies no time at all. Checked. Combined with A8 this is the fence on the
    additive route."""
    e = unknown("e")
    c = unknown("c")
    with given(
        c > 0, h > 1, d > 0, V > 0, e <= c, example=[e == 1, c == 1, h == 2, d == 1, V == 1]
    ):
        taustar = (e / c - 1) * (h - 1) * d / (2 * V)
        a1 = show(taustar <= 0)
        a2 = show(e - c <= 0)
    return a1 and a2


# ============================================================ D. THE COUNT AND ZERO DENSITY


@theorem
def D1_the_switch_count_is_linear_in_time():
    """The transit count: N pairwise disjoint switch intervals each of length at least c
    inside [0,T] have total length at least N c, so N c <= T (J-measure), hence
    N <= T/c. Checked: the arithmetic from N c <= T and c > 0."""
    c = unknown("c", above=0)
    T = unknown("T", above=0)
    N = unknown("N")
    with given(c > 0, N * c <= T, example=[c == 1, T == 10, N == 3]):
        return show(T / c >= N)


@theorem
def D2_the_sparse_itinerary_has_zero_density():
    """The count hypotheses (dwell gaps >= c, and the linear count N <= T/c) do NOT decide
    density. The sparse itinerary s_k = (2^k - 1) c has gaps 2^k c >= c, and at T = 2^m c
    the number of switches is m + 1, with density (m + 1)/2^m. Checked exactly for m = 21:
    21 * 1000 = 21000 < 2^21 = 2097152, so the density (m+1)/2^m is below 1/1000, although
    every dwell and count hypothesis holds. For m = 100 the same inequality holds. So a
    zero-density itinerary meets the same bounds as a positive-density one; DENS is not
    implied by them."""
    lhs21 = 21 * 1000
    rhs21 = 2**21
    lhs100 = 100 * 1000
    rhs100 = 2**100
    with given(example=[lhs21 == 21000, rhs21 == 2097152]):
        a1 = show(lhs21 < rhs21)
        a2 = show(21 / 2**21 < 1 / 1000)
        a3 = show(lhs100 < rhs100)
        a4 = show(100 / 2**100 < 1 / 1000)
        a5 = show(2**0 >= 1)
        a6 = show(2**21 - 1 <= 2**21)
        a7 = show(2**22 - 1 > 2**21)
    return a1 and a2 and a3 and a4 and a5 and a6 and a7


@theorem
def D3_the_count_hypotheses_admit_both_densities():
    """The uniform itinerary s_k = k c meets the same hypotheses and has density 1/c,
    positive. The sparse itinerary (D2) meets them and has density 0. A set of hypotheses
    satisfied by two itineraries with different densities does not decide the density.
    Checked: the uniform gap equals c >= c, and the two densities differ."""
    c = unknown("c", above=0)
    with given(c > 0, example=[c == 2]):
        a1 = show(c >= c)
        a2 = show(21 / (2**21 * c) < 1 / c)
        a3 = show(21 * c < 2**21 * c)
    return a1 and a2 and a3


# ============================================================ E. R-TIME IMPLIES DENS


@theorem
def E1_a_bounded_inter_switch_gap_gives_positive_density():
    """Let the switch times s_0 < s_1 < ... obey s_{k+1} - s_k <= M. Then s_k <= s_0 + k M,
    so at least floor((T - s_0)/M) switches lie in [0,T]: N(T) >= (T - s_0)/M - 1. Hence
    N(T)/T >= 1/M - (s_0 + M)/(M T) -> 1/M > 0. Checked as exact algebra. This is the
    sufficiency direction R-TIME => DENS; the converse is false (J-dens)."""
    M = unknown("M", above=0)
    s0 = unknown("s_0", above=0)
    T = unknown("T", above=0)
    N = unknown("N")
    with given(
        M > 0,
        s0 >= 0,
        s0 + M < T,
        (T - s0) / M - 1 <= N,
        example=[M == 7, s0 == 1, T == 1000, N == 150],
    ):
        a1 = show(1 / M - (s0 + M) / (M * T) <= N / T)
        a2 = show(1 / M - (s0 + M) / (M * T) > 0)
        a3 = show(N / T > 0)
    return a1 and a2 and a3


@theorem
def E2_infinitely_many_switches_give_infinite_in_band_measure_not_density():
    """Under GATE (note 107) each switch interval J_k lies in the band, where
    E_jk < -eta W, and has length at least c; the J_k are pairwise disjoint. For every N
    the first N intervals have total length at least N c, so |B(T_N)| >= N c at the time
    T_N of the N-th switch: |B| = infinity. No lower bound on the DENSITY follows: the
    gaps T_{k+1} - T_k need not be bounded, and D2 shows the count bounds admit zero
    density. So infinitely many switches give |B| = infinity and NOT a positive-density or
    bounded-gap |B|; that upgrade is exactly R-TIME (E1). Checked."""
    c = unknown("c", above=0)
    N = unknown("N", above=0)
    Bn = unknown("B_N", above=0)
    with given(c > 0, N >= 1, Bn >= N * c, example=[c == 1, N == 5, Bn == 5]):
        a1 = show(Bn >= N * c)
        a2 = show(Bn >= c)
    return a1 and a2


# ============================================================ NAMED SORRIES AND SUMMARY


@theorem
def a_safe_segment_realises_a_switch_loss_near_the_state_bound():
    """r17 residual. A8 fences the NATURAL uniform loss c_seg (>= (B_j+B_k+Sigma)/b0 >= e):
    it is vacuous. A smaller valid loss c < c_seg, if it existed, would need the ACTUAL
    loss at every switch to be below the state bound c(p) of A5; whether a safe segment
    realises switches whose actual losses are close to c(p) (so that no c < e works) is
    NOT shown. This is the J-orbit / attainment step: the state example of
    m2-band-transfer has a crossing jump of about 1.10, but is not shown to lie on a safe
    orbit with a far-turn launch margin below it. Nothing else in this leaf assumes it."""
    return sorry(
        "a safe segment realises a switch whose ACTUAL loss is close to the state bound "
        "c(p), so no uniform loss below the launch margin exists (J-orbit attainment)"
    )


@theorem
def a_real_orbit_realises_the_sparse_itinerary():
    """r16 residual. The sparse itinerary of D2 is a pattern of switch times, not an orbit.
    Whether a safe rational three-body orbit at negative energy realises it (infinitely
    many switches with gaps 2^k c and zero density) is NOT shown. This is the realisation
    step, node B / S2; nothing in this leaf assumes it."""
    return sorry(
        "a safe rational orbit at E<0 whose switches have gaps growing like 2^k c "
        "(zero density); realisation of the sparse itinerary, node B / S2"
    )


@theorem
def the_switch_budget_lemma():
    """Collected result. Part r17: the per-switch loss is uniform and explicit. The CRUDE
    loss is c_crude = 2 Sigma/d (A1-A3); the SHARP loss is c(p) = (B_j+B_k+Sigma)/p, in the
    switch's own gap (A4a-A5), and it is uniform on a segment via p_min. The cumulative
    absolute loss over N switches is at most N c (C1) and the finite-segment budget holds
    for tau < tau* (C2, C3), conditional on the no-loss-between-switches hypothesis H3.
    FENCE: the natural loss c_seg >= (B_j+B_k+Sigma)/b0 >= c_{k_0}/(7 b0) >= e (A6-A8), so
    the additive route is VACUOUS for it; whether a smaller valid loss exists is the
    J-attain sorry. Part r16: the switch count is linear, N c <= T (D1); the count
    hypotheses admit zero density (D2, D3), so DENS is NOT implied; R-TIME gives DENS with
    density >= 1/M (E1); infinitely many switches give |B| = infinity, not density (E2);
    switches are compact events (A9). The realisation of the sparse itinerary is the named
    sorry. This never calls bounded diameter proved and never calls H proved."""
    return (
        A0a_the_pair_mass_product_is_at_most_sigma()
        and A0b_the_pair_potential_is_at_most_sigma_over_d()
        and A1_the_pair_energy_lies_within_sigma_over_d()
        and A2_two_pair_energies_at_one_state_differ_by_at_most_two_sigma_over_d()
        and A3_the_crude_per_switch_loss_is_uniform_and_explicit()
        and A4a_the_total_potential_at_a_switch_is_at_most_sigma_over_p()
        and A4b_the_total_kinetic_at_a_switch_is_at_most_sigma_over_p()
        and A4c_each_far_kinetic_at_a_switch_is_at_most_sigma_over_p()
        and A5_the_sharp_per_switch_loss_is_bounded_by_the_switch_gap()
        and A6_the_switch_gap_is_at_most_b0()
        and A7_the_mass_inequality_for_every_launch_far_body()
        and A8_the_natural_uniform_loss_is_at_least_the_launch_margin()
        and A9_the_diameter_at_a_switch_is_at_most_h_plus_one_b0()
        and B1_the_exact_hysteresis_jump_identity()
        and B2_the_identity_constant_is_bounded_by_the_state_bound()
        and C1_the_cumulative_switch_loss_is_at_most_the_count_times_c()
        and C2_below_tau_star_the_budget_is_not_used_up()
        and C2b_the_margin_after_the_switches_stays_positive()
        and C2c_the_crude_budget_is_vacuous()
        and C3_tau_star_is_positive_when_the_margin_exceeds_the_loss()
        and C3b_tau_star_is_not_positive_when_the_loss_reaches_the_margin()
        and D1_the_switch_count_is_linear_in_time()
        and D2_the_sparse_itinerary_has_zero_density()
        and D3_the_count_hypotheses_admit_both_densities()
        and E1_a_bounded_inter_switch_gap_gives_positive_density()
        and E2_infinitely_many_switches_give_infinite_in_band_measure_not_density()
    )
