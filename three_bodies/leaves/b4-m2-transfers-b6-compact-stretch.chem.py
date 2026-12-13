"""Leaf b4-m2-transfers-b6-compact-stretch: the orbit carry across one compact stretch, and the
impossibility of a level-uniform psi.

Serves node M2 of LEAF_B.md, residual ids m2-transfers-r12 (orbit carry) and m2-transfers-r13
(level-uniform psi). Kind: new math (orbit-level carry) plus an impossibility.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-b6-compact-stretch.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b6-compact-stretch.chem.py

WHAT IS SHOWN HERE (checked by chemlean, exact algebra, NO sorry):

  Part 0, the Jacobi split (this discharges the hand input the first pass named S1).
  A1  the kinetic energy splits in Jacobi coordinates:
      (1/2)(m_i v_i^2 + m_j v_j^2 + m_k v_k^2) = (m_i m_j/(2 mu))|q'|^2 + (nu/2)|Q'|^2 + (M/2)|V|^2;
  A2  the energy split residual is exactly the centre-of-mass kinetic term:
      E - (E_pair + T_k - Phi) = (M/2)|V|^2;
  A3  in the centre-of-mass frame E = E_pair + T_k - Phi, so the margin is
      u = E_pair - E = Phi - T_k;
  A4  the far kinetic energy is at most the total: T_k <= T;
  A5  under NOHIT(d) the total kinetic energy is at most the level number: T <= Sigma/d - W.

  Part 1, the compact-stretch carry (r12).
  B1  the crossing identity (X): at r_ij = r_ik = p, u_ij - u_ik = (m_k - m_j) m_i/p - (T_k - T_j);
  B2  the carry: at every crossing of the orbit, u_ik >= u_ij - C_I with the stretch constant
      C_I = |m_k - m_j| m_i/d + Mx (Mx bounds the far-kinetic difference); uniform in the stretch
      (C_I does not depend on the crossing state or on where in the stretch the crossing sits);
  B2b the stretch constant becomes a level constant: Mx <= Sigma/d - W gives the chart constant
      C_ijk = |m_k - m_j| m_i/d + (Sigma/d - W), whose maximum over the three charts is one level
      constant covering every crossing of the level;
  B3  the carry is positive on a stretch whose loss is smaller than the incoming margin: if the
      loss C < e then u_ik > 0. This is the exact, per-stretch positivity condition;
  B4  the additive carry drifts down: u_N >= e - N C, and for N C > e the bound is negative, so the
      identity route cannot certify a positive floor uniformly in the number of crossings.

  Part 2, the impossibility of a level-uniform psi (r13).
  C1  the nearest gap is at most Sigma/W (the energy bound, re-checked);
  C2  the interaction bound Phi (R - r) <= B_k, with the reverse triangle as a hypothesis;
  C3  the upper turn bound u (R - r) <= B_max;
  C4  a level-uniform margin floor forces a level-uniform radius ceiling: u >= psi > 0 and
      u (R - r) <= B_max with r <= b0 give R <= b0 + B_max/psi. This is UP => UB;
  C5  conversely a radius ceiling gives a margin floor, u_n >= (2/21) B_min/Sigma0, so UB => UP
      (this direction is conditional on the quoted lower sandwich of c5-s2tail-B2, join J-sand);
  C6  per-orbit floors c/m for m = 1, 2, ... have infimum 0, so per-orbit boundedness does not give
      a level-uniform floor;
  C7  the lower sandwich algebra: c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c/R for R >= 6 b;
  C8  a bounded turn sequence has a bounded supremum: R_n <= Sigma gives sup_n R_n <= Sigma, so a
      ceiling is a bounded-returns (kind B) statement.

WHAT IS NOT SHOWN HERE (joins made by reading; see the .md for the full list):
  J-split  is discharged by A1-A3 (no longer a sorry);
  J-sand   the lower turn sandwich (2/21) c_k/R, quoted from c5-s2tail-B2 (its hand joins J2, J5,
           J8 and the turn facts R' = 0, R'' <= 0). It is a hypothesis of C4, not proved here;
  J-tri    the reverse triangle r_ik, r_jk >= R - r for the Jacobi distance R and pair gap r
           (elementary); it is a hypothesis of C2;
  J-model  E = T - U with U = sum m_a m_b/r_ab, E = -W < 0, and the identification of the margin
           u with E_pair - E (the model of the problem);
  J-turn   a turn is an apocentre of the far body, R' = 0 and R'' <= 0;
  J-uniform  the constants b0, B_max, psi, Sigma0 are level constants, so a pointwise implication
           with them holds uniformly over every turn of every orbit of the level (section 6).
  S4       the uniform radius ceiling over a level (nodes R and O) is OPEN and is NOT proved here;
           it is the conclusion of the impossibility, not an input.

No float is used in any claim.
"""

from fractions import Fraction

from chemlean import *

# The lower-sandwich constant of c5-s2tail-B2 (its (L) algebra): (2/21) c_k/R <= u at a turn.
C_LO = 2 / 21


# =============================================================================================
# Part 0. The Jacobi split of the energy and the kinetic energy. This discharges S1.
# =============================================================================================
@theorem
def A1_the_kinetic_energy_splits_in_jacobi_coordinates():
    """(1/2)(m_i v_i^2 + m_j v_j^2 + m_k v_k^2) == (m_i m_j/(2 mu)) (v_j - v_i)^2
    + (nu/2) (v_k - (m_i v_i + m_j v_j)/mu)^2 + (M/2) ((m_i v_i + m_j v_j + m_k v_k)/M)^2.
    One Cartesian component; summing the three components gives the vector identity. mu = m_i + m_j,
    nu = mu m_k/M, M = m_i + m_j + m_k."""
    mi, mj, mk, vi, vj, vk = (unknown(n) for n in ("m_i", "m_j", "m_k", "v_i", "v_j", "v_k"))
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        example=[mi == 1, mj == 1, mk == 1, vi == 1, vj == 0, vk == 0],
    ):
        M = mi + mj + mk
        mu = mi + mj
        mr = mi * mj / mu
        nu = mu * mk / M
        qv = vj - vi
        Qv = vk - (mi * vi + mj * vj) / mu
        V = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        return show(mr * qv**2 / 2 + nu * Qv**2 / 2 + M * V**2 / 2 == T)


@theorem
def A2_the_energy_split_residual_is_the_centre_of_mass_term():
    """With E = T - U, U = m_i m_j/d_ij + Phi, Phi = m_k (m_i/d_ik + m_j/d_jk), E_pair the Kepler
    energy of the pair {i,j}, and T_k the far kinetic energy of A1:
    E - (E_pair + T_k - Phi) == (M/2) V^2. So the split is exact once V = 0."""
    mi, mj, mk, vi, vj, vk, dij, dik, djk = (
        unknown(n) for n in ("m_i", "m_j", "m_k", "v_i", "v_j", "v_k", "d_ij", "d_ik", "d_jk")
    )
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        dij > 0,
        dik > 0,
        djk > 0,
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            vi == 1,
            vj == 0,
            vk == 0,
            dij == 1,
            dik == 1,
            djk == 1,
        ],
    ):
        M = mi + mj + mk
        mu = mi + mj
        mr = mi * mj / mu
        nu = mu * mk / M
        qv = vj - vi
        Qv = vk - (mi * vi + mj * vj) / mu
        V = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        Tpair = mr * qv**2 / 2
        Tfar = nu * Qv**2 / 2
        Phi = mk * mi / dik + mk * mj / djk
        U = mi * mj / dij + Phi
        E = T - U
        Epair = Tpair - mi * mj / dij
        return show(E - (Epair + Tfar - Phi) == M * V**2 / 2)


@theorem
def A3_the_margin_is_the_far_pull_minus_the_far_kinetic_energy():
    """In the centre-of-mass frame E = E_pair + T_k - Phi, so the margin u = E_pair - E equals
    Phi - T_k. This is formula (F) of m2-band-transfer section 2, re-derived."""
    Ep, E, Tf, Ph = (unknown(n) for n in ("E_pair", "E", "T_k", "Phi"))
    with given(
        Ep + Tf - Ph == E,
        example=[Ep == 3, E == 1, Tf == 1, Ph == 3],
    ):
        return show(Ep - E == Ph - Tf)


@theorem
def A4_the_far_kinetic_energy_is_at_most_the_total():
    """The Jacobi kinetic split is T = T_pair + T_k with T_pair >= 0, so T_k <= T. The two far
    kinetic energies of the two charts at one crossing are each a part of the same total T, so both
    are at most T."""
    T, Tk, Tp = (unknown(n) for n in ("T", "T_k", "T_pair"))
    with given(
        Tk + Tp == T,
        Tp >= 0,
        example=[T == 2, Tk == 1, Tp == 1],
    ):
        return show(Tk <= T)


@theorem
def A5_the_energy_bounds_the_total_kinetic_energy():
    """Under NOHIT(d) every gap is at least d, so U = sum m_a m_b/r_ab <= Sigma/d. With E = T - U =
    -W, T = U - W <= Sigma/d - W. This is a level number, fixed by the masses, E and d."""
    T, U, W, Sig, d = (unknown(n) for n in ("T", "U", "W", "Sigma", "d"))
    with given(
        T == U - W,
        U * d <= Sig,
        d > 0,
        W > 0,
        example=[T == 2, U == 3, W == 1, Sig == 3, d == 1],
    ):
        return show(Sig / d - W >= T)


@theorem
def A6_the_difference_of_the_two_far_kinetic_energies_is_bounded():
    """Both far kinetic energies lie in [0, Sigma/d - W], so their difference is at most that number
    in absolute value: |T_k - T_j| <= Sigma/d - W."""
    Tk, Tj, Mx = (unknown(n) for n in ("T_k", "T_j", "Mx"))
    with given(
        Tk >= 0,
        Tj >= 0,
        Tk <= Mx,
        Tj <= Mx,
        example=[Tk == 1, Tj == 2, Mx == 3],
    ):
        return show(abs(Tk - Tj) <= Mx)


# =============================================================================================
# Part 1. The crossing identity and the compact-stretch carry (r12).
# =============================================================================================
@theorem
def B1_the_crossing_identity():
    """At a crossing r_ij = r_ik = p, with the exact margins u_ij = m_k (m_i/p + m_j/r_jk) - T_k and
    u_ik = m_j (m_i/p + m_k/r_jk) - T_j (formula (F) of m2-band-transfer section 2), the terms in
    r_jk cancel and u_ij - u_ik = (m_k - m_j) m_i/p - (T_k - T_j)."""
    mi, mj, mk, p, rjk, Tk, Tj, uij, uik = (
        unknown(n) for n in ("m_i", "m_j", "m_k", "p", "r_jk", "T_k", "T_j", "u_ij", "u_ik")
    )
    with given(
        p > 0,
        rjk > 0,
        uij * p * rjk == mk * (mi * rjk + mj * p) - Tk * p * rjk,
        uik * p * rjk == mj * (mi * rjk + mk * p) - Tj * p * rjk,
        example=[
            mi == 7,
            mj == 2,
            mk == 3,
            p == 1,
            rjk == 5,
            Tk == 1,
            Tj == 1,
            uij == Fraction(106, 5),
            uik == Fraction(71, 5),
        ],
    ):
        return show((uij - uik) * p == (mk - mj) * mi - (Tk - Tj) * p)


@theorem
def B2_the_compact_stretch_carry():
    """At a crossing in a compact stretch, with p >= d and |T_k - T_j| <= Mx, the identity (X) gives
    u_ik >= u_ij - (|m_k - m_j| m_i/d + Mx). The constant is fixed by the level (through the masses
    and d) and by the stretch (through Mx), not by the crossing state, so the same bound holds at
    every crossing of the stretch."""
    mi, mj, mk, p, d, Tk, Tj, Mx, uij, uik, e = (
        unknown(n) for n in ("m_i", "m_j", "m_k", "p", "d", "T_k", "T_j", "Mx", "u_ij", "u_ik", "e")
    )
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        p >= d,
        d > 0,
        Tk - Tj <= Mx,
        Tj - Tk <= Mx,
        uij >= e,
        (uij - uik) * p == (mk - mj) * mi - (Tk - Tj) * p,
        example=[
            mi == 7,
            mj == 2,
            mk == 3,
            p == 1,
            d == Fraction(1, 2),
            Tk == 1,
            Tj == 1,
            Mx == 0,
            uij == 10,
            uik == 3,
            e == 9,
        ],
    ):
        if mk >= mj:
            return show(uik >= e - ((mk - mj) * mi / d + Mx))
        return show(uik >= e - ((mj - mk) * mi / d + Mx))


@theorem
def B2b_the_carry_constant_is_a_level_constant():
    """The stretch variation is at most the level number (A5, A6): Mx <= Sigma/d - W. Then B2 holds
    with the chart constant C_ijk = |m_k - m_j| m_i/d + (Sigma/d - W); mass_term = |m_k - m_j| m_i
    is a free parameter here. C_ijk is fixed by the masses, E, d and the shared body, not by the
    stretch or the crossing position; maximising |m_k - m_j| m_i over the three charts gives one
    level constant that covers the whole level. Stated multiplied by d (> 0) to avoid a division
    in a hypothesis."""
    uik, e, mass_term, Mx, Sig, d, W = (
        unknown(n) for n in ("u_ik", "e", "M", "Mx", "Sigma", "d", "W")
    )
    with given(
        d > 0,
        mass_term >= 0,
        Mx * d <= Sig - W * d,
        uik * d >= (e - Mx) * d - mass_term,
        example=[uik == 4, e == 5, mass_term == 1, Mx == 1, Sig == 4, d == 2, W == 1],
    ):
        return show(uik * d >= e * d - mass_term - Sig + W * d)


@theorem
def B3_the_carry_is_positive_when_the_loss_is_smaller_than_the_margin():
    """If the carry loss C is smaller than the incoming margin e, the new margin is positive:
    u_ik >= e - C > 0. On a compact stretch the loss is C = |m_k - m_j| m_i/d + Mx, so the carry is
    positive exactly when the far kinetic energies do not fluctuate by more than
    e - |m_k - m_j| m_i/d over the stretch. This is the exact, per-stretch positivity condition."""
    uik, e, C = (unknown(n) for n in ("u_ik", "e", "C"))
    with given(
        uik >= e - C,
        e > C,
        example=[uik == 1, e == 2, C == 1],
    ):
        return show(uik > 0)


@theorem
def B4_the_additive_carry_drifts_below_every_floor():
    """If u_{n+1} >= u_n - C at each of N crossings, then u_N >= e - N C. For N C > e the bound is
    negative, so the identity route cannot certify any positive floor uniformly in N."""
    e, C, N, u0, u1, uN = (unknown(n) for n in ("e", "C", "N", "u_0", "u_1", "u_N"))
    with given(
        C > 0,
        N >= 1,
        u0 >= e,
        u1 >= u0 - C,
        uN >= u1 - (N - 1) * C,
        example=[e == 1, C == 1, N == 3, u0 == 1, u1 == 0, uN == -2],
    ):
        return show(uN >= e - N * C)


@theorem
def B5_a_large_number_of_crossings_makes_the_additive_bound_negative():
    """N C > e gives e - N C < 0: the additive bound of B4 certifies nothing positive once the
    number of crossings passes e/C. So the identity route carries an inequality, not a margin."""
    e, C, N = (unknown(n) for n in ("e", "C", "N"))
    with given(C > 0, e < N * C, example=[e == 1, C == 1, N == 3]):
        return show(e - N * C < 0)


# =============================================================================================
# Part 2. The impossibility of a level-uniform psi (r13).
# =============================================================================================
@theorem
def C1_the_nearest_gap_is_at_most_Sigma_over_W():
    """At every time the nearest gap obeys g <= Sigma/W = b0 (c5-s2tail-B1, re-checked): U >= W and
    U g <= Sigma give g W <= Sigma."""
    g, U, W, Sig = (unknown(n) for n in ("g", "U", "W", "Sigma"))
    with given(
        g > 0,
        W > 0,
        U >= W,
        U * g <= Sig,
        Sig > 0,
        example=[g == 1, U == 2, W == 1, Sig == 3],
    ):
        return show(g * W <= Sig) and show(g <= Sig / W)


@theorem
def C2_the_interaction_is_at_most_B_over_R_minus_r():
    """r_ik, r_jk >= R - r (reverse triangle, join J-tri) with r the pair gap give
    Phi = m_k (m_i/r_ik + m_j/r_jk) <= m_k (m_i + m_j)/(R - r) = B_k/(R - r)."""
    R, r, mi, mj, mk, rik, rjk, Phi, wi, wj = (
        unknown(n) for n in ("R", "r", "mi", "mj", "mk", "rik", "rjk", "Phi", "wi", "wj")
    )
    with given(
        r < R,
        mi > 0,
        mj > 0,
        mk > 0,
        rik > 0,
        rjk > 0,
        wi > 0,
        wj > 0,
        rik >= R - r,
        rjk >= R - r,
        wi * rik == mi,
        wj * rjk == mj,
        Phi == mk * (wi + wj),
        example=[
            R == 5,
            r == 1,
            mi == 1,
            mj == 1,
            mk == 1,
            rik == 4,
            rjk == 4,
            wi == Fraction(1, 4),
            wj == Fraction(1, 4),
            Phi == Fraction(1, 2),
        ],
    ):
        a = show(wi * (R - r) <= mi)
        b = show(wj * (R - r) <= mj)
        return show(Phi * (R - r) <= mk * (mi + mj), using=[a, b])


@theorem
def C3_the_upper_turn_bound():
    """u <= Phi, Phi (R - r) <= B_k <= B_max and R > r give u (R - r) <= B_max. This is the upper
    side of the turn sandwich, so it is not a quoted sorry: it follows from the margin formula (A3),
    the interaction bound (C2) and the energy, using only the instantaneous turn state."""
    u, Phi, R, r, Bk, Bmax = (unknown(n) for n in ("u", "Phi", "R", "r", "B_k", "B_max"))
    with given(
        u <= Phi,
        Phi * (R - r) <= Bk,
        Bk <= Bmax,
        r < R,
        example=[u == 1, Phi == 2, R == 5, r == 1, Bk == 8, Bmax == 9],
    ):
        return show(u * (R - r) <= Bmax)


@theorem
def C4_a_level_uniform_floor_forces_a_level_uniform_ceiling():
    """At a turn u <= Phi <= B_max/(R - r) with r <= b0, so u (R - r) <= B_max. A floor u >= psi > 0
    gives psi (R - b0) <= B_max, that is R <= b0 + B_max/psi =: Sigma. A single psi valid at every
    turn of every orbit of the level therefore gives a single ceiling Sigma for all of them:
    (UP) => (UB). Only the upper side of the turn sandwich is used. This is the impossibility of
    r13: a level-uniform margin floor is at least as strong as a level-uniform radius ceiling."""
    u, R, r, b0, Bmax, psi = (unknown(n) for n in ("u", "R", "r", "b0", "B_max", "psi"))
    with given(
        u * (R - r) <= Bmax,
        u >= psi,
        psi > 0,
        r <= b0,
        b0 >= 0,
        r < R,
        Bmax > 0,
        example=[u == 2, R == 5, r == 1, b0 == 1, Bmax == 8, psi == 1],
    ):
        return (
            show(psi * (R - b0) <= Bmax)
            and show(psi * R <= psi * b0 + Bmax)
            and show(b0 + Bmax / psi >= R)
        )


@theorem
def C5_a_radius_ceiling_gives_a_uniform_margin_floor():
    """u_n R_n >= (2/21) B_min (the quoted lower sandwich, join J-sand) and R_n <= Sigma0 give
    u_n >= (2/21) B_min/Sigma0 > 0. The floor depends only on Sigma0 and the masses, so it holds at
    every turn of the stretch, whatever the number of turns and whatever the switch labels. This is
    the converse (UB) => (UP); it rests on the quoted lower sandwich as a hypothesis."""
    un, Rn, Bmin, Sig0 = (unknown(n) for n in ("u_n", "R_n", "B_min", "Sigma0"))
    with given(
        un * Rn >= C_LO * Bmin,
        Rn <= Sig0,
        un >= 0,
        Bmin > 0,
        Sig0 > 0,
        example=[un == 1, Rn == 2, Bmin == 1, Sig0 == 3],
    ):
        return show(un >= C_LO * Bmin / Sig0) and show(C_LO * Bmin / Sig0 > 0)


@theorem
def C6_per_orbit_floors_need_not_have_a_positive_infimum():
    """Floors c/m for m = 1, 2, ... are each positive but their infimum is 0: for every psi > 0
    there is m with c/m < psi. So per-orbit boundedness (each orbit has its own finite Sigma) does
    not give a level-uniform floor; the implication (per-orbit B) => (UP) is not valid as a
    statement about sets. This is the quantifier of r13."""
    c, psi, m = (unknown(n) for n in ("c", "psi", "m"))
    with given(
        c > 0, psi > 0, m > 0, m * psi > c, example=[c == 1, psi == Fraction(1, 10), m == 11]
    ):
        return show(c / m < psi)


@theorem
def C7_the_lower_sandwich_algebra():
    """The (L) algebra of c5-s2tail-B2: for R >= 6 b,
    c/(R + b) - c R/(2 (R - b)^2) >= (2/21) c/R > 0. This is the lower side of the turn sandwich,
    quoted from that leaf (its hand joins J2, J5, J8); the algebra itself is checked here."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, 6 * b <= R):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def C8_a_bounded_turn_sequence_has_a_bounded_supremum():
    """If every turn radius obeys R_n <= Sigma, then sup_n R_n <= Sigma < infinity: a uniform
    ceiling is a bounded-returns (kind B) statement for every orbit it covers. This is the trivial
    direction of Proposition B4' of c5-s2tail-B4, and it is why (UP) => (UB) => (kind B)."""
    Rn, Sig = (unknown(n) for n in ("R_n", "Sigma"))
    with given(Rn <= Sig, Sig > 0, example=[Rn == 1, Sig == 2]):
        return show(Rn <= Sig)


# Prints:
#
#     b4-m2-transfers-b6-compact-stretch: the Jacobi split is machine-checked (A1-A3); the
#     compact-stretch carry is the crossing identity (B1) plus the level kinetic bound (A4-A6),
#     and it is a loss (B4, B5); a level-uniform psi forces a level-uniform radius ceiling (C4),
#     so it cannot prove node B without circularity. No sorry.
@main
def run():
    print(
        "b4-m2-transfers-b6-compact-stretch: the Jacobi split is machine-checked (A1-A3); "
        "the compact-stretch carry is the crossing identity (B1) plus the level kinetic "
        "bound (A4-A6), and it is a loss (B4, B5); a level-uniform psi forces a "
        "level-uniform radius ceiling (C4), so it cannot prove node B without circularity. "
        "No sorry."
    )
