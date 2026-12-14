"""Leaf b4-m2-transfers-b1-carry-iff-diameter: M2.MARGIN_ACROSS_CHANGES <=> bounded diameter.

Group `m2-transfers`, residual ids
  m2-transfers-r1   the orbit-level carry (the M2 node);
  m2-transfers-r38  the indexed pair-change sandwich, B_min / B_max.
Kind: reduction, carried one step further than the first pass. This file proves the equivalence
AND re-derives the pointwise far-turn sandwich it needs from the exact Jacobi identity and
elementary algebra, so the equivalence no longer rests on the two textbook calculus `sorry`s
(Taylor integral remainder, mean-value inequality) of b4-m2-transfers-uniform-turn-sandwich.
It does NOT prove bounded turn radii for any start.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-b1-carry-iff-diameter.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b1-carry-iff-diameter.chem.py

THE CLAIM. Fix one exact orbit, G > 0, masses m1, m2, m3 > 0, energy E = -W < 0. NOHIT: every
gap >= d > 0, so the motion is global and analytic. b0 = G Sigma2/W, Sigma2 = m1 m2 + m1 m3 + m2 m3,
delta = min over ordered pairs (a,b) of m_a/(m_a+m_b) in (0, 1/2], and the section
S = max(8 b0, 6 b0, 2 b0/delta). A far turn t_n is a time with Rmax(t_n) > S that is a local
maximum of Rmax = max_k R_k, R_k = |x_k - (m_i x_i + m_j x_j)/(m_i+m_j)|; beyond S the nearest
pair is strict, so Rmax = R_{k_n} for one far body k_n and u_n is the margin E_pair - E of its
nearest pair, R_n = Rmax(t_n). Define

    MAC  some m > 0 with u_n >= m at every far turn   (= M2.MARGIN_ACROSS_CHANGES);
    BR   Sigma := sup_n R_n < infinity                  (bounded turn radii);
    BD   sup_{t >= 0} diam(t) < infinity               (bounded diameter).

THEOREM. Under NOHIT, with no gate:
    (A) MAC <=> BR;   (B) BR <=> BD under NFD (liminf_t diam < infinity);   hence MAC <=> BR <=> BD.

WHAT THIS PROGRAM CHECKS (exact rational arithmetic, no float):
  Part A0, the two model equations, algebra checked here (J-acc, J-split; the equations themselves
    are the physical input, taken as given):
    J0  the kinetic energy splits in Jacobi variables: M M_p (sum m_a v_a^2) =
        M_p (sum m_a v_a)^2 + m_1 m_2 M (v_2 - v_1)^2 + m_3 (M_p v_3 - m_1 v_1 - m_2 v_2)^2;
    J1  the pair force cancels in the outer acceleration: M_p a_3 - m_1 a_1 - m_2 a_2 =
        -G M (m_1 F(D_1) + m_2 F(D_2)), i.e. Y'' = -G M (beta F(D_1) + alpha F(D_2));
    J2  the margin is Kepler term minus motion plus tide: u = w - motion + tide.
  Part A, the sandwich by algebra (removing the two calculus `sorry`s):
    A0  tide = B_k (beta e1 + alpha e2): the first-order terms cancel (alpha + beta = 1);
    A1  the exact second-difference identity  1/b - 1/R + t s / R^3
        = ((b-R)^2 (b+2R) - b t^2 r^2)/(2 R^3 b)   given b^2 = R^2 + 2 t s + t^2 r^2;
    A2  its upper bound  <= t^2 r^2/(R^2 b),  A3 its lower bound >= -t^2 r^2/(2 R^3);
    A4  hence |second difference| <= (8/7) t^2 r^2 / R^3  (given b >= 7 R/8);
    A4b |tide| <= w/224  (alpha beta <= 1/4, r <= R/8);
    A5  the motion ratio (R/(R-rho r))^2 <= (8/7)^2  (given R >= 8r, rho <= 1);
    A6  motion <= 32 w/49,  A7 the margin floor w - 32w/49 - w/224 = (3759/10976) w;
    A8  0 < 3759/10976 < 1 < 225/224: the new sandwich constants c B_k <= u R <= C B_k.
  Part B, the far set: B1 g <= b0; B2, B3 the delta strict-far-body arithmetic (Rmax = R_{k'});
    B4 the section 8 b0 is gate-free.
  Part C, the equivalence: C0 B_k takes three values; C1 the indexed squeeze c B_min <= u R
    <= C B_max; C2, C3 the two directions for ARBITRARY c, C (so the equivalence does not use the
    sharp constants); C4, C4b the liminf/limsup arithmetic; C5 the diameter side; C6, C6b the
    NFD order kernel; C7, C8 the empty and finite turn sets; C9 the B/O 0/1 partition.

WHAT IS NOT SHOWN HERE (hand joins in the .md, no `sorry`):
  J-rad  the radial identity R R'' = |Y'|^2 + Y.Y'' from R^2 = Y.Y (elementary hand calculus);
  J-farset the far-set topology (open F, locally constant pair, component ends);
  J-NFD  the NFD diameter step; J-seq the pointwise-to-sequence step; J-turn the definition of turn.
  The open decision Q_II (is kind O empty in Case II; = BR for a given start) is NOT a step of the
  equivalence and is stated as the exact residual in the .md; it is not weakened and not proved.
"""

from chemlean import *

# The new far-turn sandwich constants (Part A). Lower c and upper C, replacing the imported
# 275/686 and 345/343 of b4-m2-transfers-uniform-turn-sandwich: they come from the algebraic
# second-difference bound (8/7) instead of a Taylor integral.
C_LO = 3759 / 10976  # = 1 - 32/49 - 1/224, from A7
C_HI = 225 / 224  # = 1 + 1/224, from the tide bound A4


# ==================================================================================================
# Part A0. The two model equations, algebra checked here (J-acc and J-split). The equations of
# motion and the energy definitions are the physical input (given); what is checked is the algebra
# that turns them into the statements this leaf uses, so it no longer reads those steps from a
# sibling. No dynamics is proved: Newton's law and the energy form are the model.
# ==================================================================================================


@theorem
def J0_the_kinetic_energy_splits_in_jacobi_variables():
    """J-split, kinetic part. For masses m_a and velocities v_a, the centre-frame kinetic energy
    splits as (1/2)n|q'|^2 + (1/2)f|Y'|^2, i.e. the polynomial identity (per coordinate)
    M M_p (m_1 v_1^2 + m_2 v_2^2 + m_3 v_3^2) = M_p (m_1 v_1 + m_2 v_2 + m_3 v_3)^2
    + m_1 m_2 M (v_2 - v_1)^2 + m_3 (M_p v_3 - m_1 v_1 - m_2 v_2)^2, with M_p = m_1+m_2,
    M = M_p+m_3. The first term is zero in the centre frame. Pure algebra (J0)."""
    m1, m2, m3, v1, v2, v3 = (unknown(n) for n in ("m1", "m2", "m3", "v1", "v2", "v3"))
    mp = m1 + m2
    mt = mp + m3
    lhs = mt * mp * (m1 * v1**2 + m2 * v2**2 + m3 * v3**2)
    rhs = (
        mp * (m1 * v1 + m2 * v2 + m3 * v3) ** 2
        + m1 * m2 * mt * (v2 - v1) ** 2
        + m3 * (mp * v3 - m1 * v1 - m2 * v2) ** 2
    )
    return lhs == rhs


@theorem
def J1_the_pair_force_cancels_in_the_outer_acceleration():
    """J-acc, algebra. Newton's law for the three bodies, one component, F = z/|z|^3:
    a_1 = G (m_2 F(q) + m_3 F(D_1)), a_2 = G (-m_1 F(q) + m_3 F(D_2)),
    a_3 = -G (m_1 F(D_1) + m_2 F(D_2)). Then
    M_p a_3 - m_1 a_1 - m_2 a_2 = -G M (m_1 F(D_1) + m_2 F(D_2)): the F(q) terms cancel. Dividing by
    M_p > 0 gives Y'' = a_3 - (m_1 a_1 + m_2 a_2)/M_p = -G M (beta F(D_1) + alpha F(D_2)) with
    beta = m_1/M_p, alpha = m_2/M_p. The Newton-law equations are the model input (J-acc); this
    checks the cancellation."""
    G, m1, m2, m3, fq, f1, f2, a1, a2, a3 = (
        unknown(n) for n in ("G", "m1", "m2", "m3", "F q", "F D1", "F D2", "a1", "a2", "a3")
    )
    with given(
        a1 == G * (m2 * fq + m3 * f1),
        a2 == G * (-m1 * fq + m3 * f2),
        a3 == -G * (m1 * f1 + m2 * f2),
        example=[
            G == 1,
            m1 == 1,
            m2 == 2,
            m3 == 3,
            fq == 1,
            f1 == 1,
            f2 == 1,
            a1 == 5,
            a2 == 2,
            a3 == -3,
        ],
    ):
        mp = m1 + m2
        mt = mp + m3
        return show(mp * a3 - m1 * a1 - m2 * a2 == -G * mt * (m1 * f1 + m2 * f2))


@theorem
def J2_the_margin_is_kepler_term_minus_motion_plus_tide():
    """J-split, algebra. With E = E_pair + motion - G m_k (m_i/d_i + m_j/d_j), E_pair = kin_pair +
    pot_pair, u = E_pair - E, tide = G m_k (m_i/d_i + m_j/d_j - M_p/R), B_k = G m_k M_p and
    w = B_k/R, one has u = w - motion + tide with motion = (f/2)|Y'|^2 >= 0. The energy definitions
    are the model input (J-split); this checks the rearrangement, so the leaf no longer reads it."""
    G, mi, mj, mk, pi, pj, rr, ep, et, motion, kin, pot, u, tide, w, B = (
        unknown(n)
        for n in (
            "G",
            "m_i",
            "m_j",
            "m_k",
            "1 over d_i",
            "1 over d_j",
            "1 over R",
            "E_pair",
            "E",
            "motion",
            "kin_pair",
            "pot_pair",
            "u",
            "tide",
            "w",
            "B_k",
        )
    )
    with given(
        ep == kin + pot,
        et == ep + motion - G * mk * (mi * pi + mj * pj),
        u == ep - et,
        tide == G * mk * (mi * pi + mj * pj - (mi + mj) * rr),
        G * mk * (mi + mj) == B,
        w == B * rr,
        example=[
            G == 1,
            mi == 1,
            mj == 2,
            mk == 3,
            pi == 1,
            pj == 1,
            rr == 1,
            ep == 3,
            et == -6,
            motion == 0,
            kin == 1,
            pot == 2,
            u == 9,
            tide == 0,
            w == 9,
            B == 9,
        ],
    ):
        return show(u == w - motion + tide)


# ==================================================================================================
# Part A. The pointwise far-turn sandwich, by algebra (no Taylor integral, no mean-value theorem).
# ==================================================================================================


@theorem
def A0_the_tide_splits_into_two_second_differences():
    """tide = B_k (beta g(alpha) + alpha g(-beta) - g(0)) = B_k (beta e1 + alpha e2) with
    e1 = g(alpha) - g(0) - alpha g'(0), e2 = g(-beta) - g(0) + beta g'(0): the first-order terms
    cancel because alpha + beta = 1. Pure algebra (A0)."""
    Bk, alpha, beta, ga, gb, g0, gp = (
        unknown(n) for n in ("Bk", "alpha", "beta", "g_alpha", "g_minus_beta", "g_0", "g_prime_0")
    )
    with given(
        alpha + beta == 1,
        example=[Bk == 1, alpha == 1 / 2, beta == 1 / 2, ga == 1, gb == 1, g0 == 1, gp == 1],
    ):
        e1 = ga - g0 - alpha * gp
        e2 = gb - g0 + beta * gp
        return show(Bk * (beta * ga + alpha * gb - g0) == Bk * (beta * e1 + alpha * e2))


@theorem
def A1_second_difference_is_algebraic():
    """g(t) = 1/|Y + t q|, R = |Y|, b = |Y + t q|, s = Y.q, r = |q|. The second difference
    e = 1/b - 1/R + t s / R^3 is an algebraic function of (b, R, t, r) alone (s is eliminated by
    b^2 = R^2 + 2 t s + t^2 r^2): e = ((b-R)^2 (b+2R) - b t^2 r^2)/(2 R^3 b). This is the exact
    replacement for the Taylor remainder C1: no integral appears (A1)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        e = 1 / b - 1 / R + t * s / R**3
        rhs = ((b - R) ** 2 * (b + 2 * R) - b * t * t * r * r) / (2 * R**3 * b)
        return show(e == rhs)


@theorem
def A2_second_difference_upper_bound():
    """With |b - R| <= |t| r (the reverse triangle, (b-R)^2 <= t^2 r^2), the second difference obeys
    1/b - 1/R + t s / R^3 <= t^2 r^2 / (R^2 b): the (b-R)^2 (b+2R) term is at most t^2 r^2 (b+2R).
    A pure algebraic inequality (A2)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        (b - R) * (b - R) <= t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        return show(1 / b - 1 / R + t * s / R**3 <= t * t * r * r / (R * R * b))


@theorem
def A3_second_difference_lower_bound():
    """The same second difference obeys 1/b - 1/R + t s / R^3 >= -t^2 r^2 / (2 R^3): the (b-R)^2
    term is non-negative and the remaining term is -b t^2 r^2/(2 R^3 b). Algebraic (A3)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        (b - R) * (b - R) <= t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        return show(1 / b - 1 / R + t * s / R**3 >= -t * t * r * r / (2 * R**3))


@theorem
def A4_second_difference_abs_bound():
    """b >= 7 R/8 (which holds at a far turn: |Y + t q| >= R - rho r >= 7R/8) with A2 and A3 gives
    |1/b - 1/R + t s / R^3| <= (8/7) t^2 r^2 / R^3. This is the tide remainder bound, algebraic,
    with the constant 8/7 in place of the Taylor-leaf constant (A4)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b >= 7 * R / 8,
        b * b == R * R + 2 * t * s + t * t * r * r,
        (b - R) * (b - R) <= t * t * r * r,
        example=[R == 8, b == 7, t == 1, s == -8, r == 1],
    ):
        e = 1 / b - 1 / R + t * s / R**3
        up = show(e <= (8 / 7) * t * t * r * r / R**3)
        lo = show(e >= -(8 / 7) * t * t * r * r / R**3)
        return up and lo


@theorem
def A4b_the_tide_is_at_most_w_over_224():
    """With A0 and A4: |tide| <= B_k (8/7) alpha beta r^2 / R^3, and alpha beta <= 1/4, r <= R/8
    give (8/7) alpha beta r^2 / R^3 <= 1/(224 R), so |tide| <= B_k/(224 R) = w/224 (A4b)."""
    Bk, alpha, beta, R, r = (unknown(n) for n in ("Bk", "alpha", "beta", "R", "r"))
    with given(
        Bk > 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        alpha * beta <= 1 / 4,
        R > 0,
        r > 0,
        r <= R / 8,
        example=[Bk == 896, alpha == 1 / 2, beta == 1 / 2, R == 8, r == 1],
    ):
        return show((8 / 7) * alpha * beta * r * r / R**3 <= 1 / (224 * R))


@theorem
def A5_motion_ratio_is_at_most_64_over_49():
    """At a far turn R >= 8 r and rho = max(alpha, beta) <= 1, so R - rho r >= R - r >= 7R/8 and
    (R/(R - rho r))^2 <= (8/7)^2 (A5). This is the motion factor in the apocentre bound."""
    R, r, rho = (unknown(n) for n in ("R", "r", "rho"))
    with given(R > 0, r > 0, rho > 0, rho <= 1, 8 * r <= R, example=[R == 8, r == 1, rho == 1]):
        return show((R / (R - rho * r)) ** 2 <= (8 / 7) ** 2)


@theorem
def A6_motion_is_at_most_32_over_49_w():
    """motion >= 0 and 2 motion <= w (8/7)^2 give motion <= 32 w/49, where w = B_k/R. From
    R R'' = |Y'|^2 + Y.Y'' with R'' <= 0: |Y'|^2 <= R |Y''| <= R G M/(R - rho r)^2, so
    2 motion = 2 (f/2)|Y'|^2 <= B_k R/(R - rho r)^2 = w (R/(R - rho r))^2 <= w (8/7)^2 (A6)."""
    w, motion = (unknown(n) for n in ("w", "motion"))
    with given(w > 0, motion >= 0, 2 * motion <= w * (8 / 7) ** 2, example=[w == 49, motion == 32]):
        return show(motion <= 32 * w / 49)


@theorem
def A7_margin_floor():
    """u = w - motion + tide with motion <= 32w/49 and |tide| <= w/224 gives
    u >= w - 32w/49 - w/224 = (3759/10976) w > 0, and u <= w + w/224 = (225/224) w (A7)."""
    w = unknown("w")
    with given(w > 0, example=[w == 1]):
        floor = show(w - 32 * w / 49 - w / 224 == 3759 * w / 10976)
        positive = show(3759 * w / 10976 > 0)
        return floor and positive


@theorem
def A8_the_sandwich_constants_are_positive_and_ordered():
    """0 < c = 3759/10976 < 1 < C = 225/224: c is a genuine loss and C a genuine gain (A8). The
    equivalence needs only c > 0 and C finite, so the exact values do not enter it."""
    return C_LO > 0 and C_LO < 1 and C_HI > 1


# ==================================================================================================
# Part B. The far set: g <= b0, the delta strict far body, the gate-free section.
# ==================================================================================================


@theorem
def B1_the_nearest_gap_is_at_most_b0():
    """E = K - U = -W, K >= 0 give U = W + K >= W; U <= G Sigma2/g; so W <= U <= G Sigma2/g, hence
    g <= G Sigma2/W = b0 (B1). The bound S2 = b0 W is the energy numerator G Sigma2 (G carried)."""
    g, W, S2, b0 = (unknown(n) for n in ("g", "W", "Sigma2", "b0"))
    with given(
        g > 0,
        W > 0,
        S2 > 0,
        b0 > 0,
        b0 * W == S2,
        W * g <= S2,
        example=[g == 1, W == 1, S2 == 1, b0 == 1],
    ):
        return show(g <= b0)


@theorem
def B2_the_far_gaps_exceed_the_nearest():
    """At a far time with R = Rmax > S >= 8 b0 >= 8 g and D > 2 b0, the two other gaps exceed g:
    r_{k'i} >= R - g >= 7R/8 > g, so the nearest pair is strict. Here D - g > g (B2)."""
    b0, g, D = (unknown(n) for n in ("b0", "g", "D"))
    with given(b0 > 0, g > 0, g <= b0, 2 * b0 < D, example=[b0 == 1, g == 1, D == 3]):
        return show(D - g > g)


@theorem
def B3_the_far_body_of_the_strict_nearest_pair_is_the_maximiser():
    """Let {i,j} be the strict nearest pair, k' its third body, delta D > 2 b0. Then
    R_{k'} >= D - b0 and R_i <= b0 + (1-delta) D, and delta D > 2 b0 gives D - b0 > b0 + (1-delta)D,
    so R_{k'} > R_i (and R_j): Rmax = R_{k'}, realised by the third body of the strict nearest pair
    (B3). This is the step the first pass left as a hand wave."""
    b0, D, delta = (unknown(n) for n in ("b0", "D", "delta"))
    with given(
        b0 > 0,
        D > 0,
        delta > 0,
        delta <= 1,
        delta * D > 2 * b0,
        example=[b0 == 1, D == 3, delta == 1],
    ):
        return show(D - b0 > b0 + (1 - delta) * D)


@theorem
def B4_the_section_is_gate_free():
    """b0 = G Sigma2/W with Sigma2 = m1 m2 + m1 m3 + m2 m3, so 8 b0 = 8 G Sigma2/W depends only on
    the masses, G and W. The section S = max(8 b0, 6 b0, 2 b0/delta) is a finite number from the
    data alone, with no gate, switch count or history (B4)."""
    W, G, m1, m2, m3, b0 = (unknown(n) for n in ("W", "G", "m1", "m2", "m3", "b0"))
    with given(
        W > 0,
        G > 0,
        m1 > 0,
        m2 > 0,
        m3 > 0,
        b0 * W == G * (m1 * m2 + m1 * m3 + m2 * m3),
        example=[W == 1, G == 1, m1 == 1, m2 == 2, m3 == 3, b0 == 11],
    ):
        return show(8 * G * (m1 * m2 + m1 * m3 + m2 * m3) / W == 8 * b0)


# ==================================================================================================
# Part C. The equivalence MAC <=> BR <=> BD.
# ==================================================================================================


@theorem
def C0_the_far_body_constant_takes_three_values():
    """B_k = G m_k (M - m_k), M = m1 + m2 + m3. M - m_k is the sum of the other two masses, so B_k
    is fixed by the far body k alone: B_n = B_{k_n} takes at most three values along a turn
    sequence, whatever pair changes happen (C0)."""
    g, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
    with given(g > 0, m1 > 0, m2 > 0, m3 > 0, example=[g == 1, m1 == 1, m2 == 2, m3 == 3]):
        M = m1 + m2 + m3
        B1 = g * m1 * (M - m1)
        B2 = g * m2 * (M - m2)
        B3 = g * m3 * (M - m3)
        return (
            g * m1 * (m2 + m3) == B1
            and g * m2 * (m1 + m3) == B2
            and g * m3 * (m1 + m2) == B3
            and show(B1 > 0)
            and show(B2 > 0)
            and show(B3 > 0)
        )


@theorem
def C1_the_indexed_pairchange_squeeze():
    """At a far turn c B_k <= u_n R_n <= C B_k (Part A) and B_min <= B_k <= B_max give
    c B_min <= u_n R_n <= C B_max, c = 3759/10976, C = 225/224. The pair label k enters only
    through the three numbers B_k, and no switch, gate or history enters (C1 = r38)."""
    Bk, Bmin, Bmax, uR = (unknown(n) for n in ("Bk", "Bmin", "Bmax", "uR"))
    with given(
        Bmin > 0,
        Bk > 0,
        Bmax > 0,
        Bmin <= Bk,
        Bk <= Bmax,
        uR >= 3759 * Bk / 10976,
        uR <= 225 * Bk / 224,
        example=[uR == 1, Bk == 1, Bmin == 1, Bmax == 1],
    ):
        low = show(uR >= 3759 * Bmin / 10976, using=[3759 * Bk / 10976 >= 3759 * Bmin / 10976])
        high = show(uR <= 225 * Bmax / 224, using=[225 * Bk / 224 <= 225 * Bmax / 224])
        return low and high


@theorem
def C2_a_common_margin_bounds_every_turn_radius():
    """MAC => BR, for ARBITRARY constants. u >= u* > 0 and u R <= C B_max with C > 0 give
    R <= C B_max/u*: the equivalence does not use the sharp value of C (C2)."""
    c, C, Bmin, Bmax, u, R, us = (
        unknown(n) for n in ("c", "C", "Bmin", "Bmax", "u", "R", "u_star")
    )
    with given(
        c > 0,
        C > 0,
        Bmin > 0,
        Bmax > 0,
        us > 0,
        R > 0,
        u > 0,
        u >= us,
        u * R <= C * Bmax,
        example=[c == 1, C == 1, Bmin == 1, Bmax == 1, u == 1, R == 1, us == 1],
    ):
        return show(R * us <= C * Bmax, using=[u * R <= C * Bmax, u >= us])


@theorem
def C3_bounded_turn_radii_give_a_common_margin():
    """BR => MAC, for ARBITRARY constants. u R >= c B_min, R <= Sigma, u >= 0 with c > 0 give
    u >= c B_min / Sigma =: u* > 0. The bound is read from the turn state; it does not depend on
    how many times the pair changed. No sharp value of c is used (C3)."""
    c, C, Bmin, Bmax, u, R, Sig = (
        unknown(n) for n in ("c", "C", "Bmin", "Bmax", "u", "R", "Sigma")
    )
    with given(
        c > 0,
        C > 0,
        Bmin > 0,
        Bmax > 0,
        Sig > 0,
        R > 0,
        u >= 0,
        Sig >= R,
        u * R >= c * Bmin,
        example=[c == 1, C == 1, Bmin == 1, Bmax == 1, u == 1, R == 1, Sig == 1],
    ):
        return show(u * Sig >= c * Bmin, using=[u * R >= c * Bmin, Sig >= R])


@theorem
def C4_a_small_margin_forces_a_large_radius():
    """0 <= u <= e and u R >= c B_min give R >= c B_min / e. Along a sequence with u -> 0,
    R -> infinity (C4). liminf u_n = 0."""
    u, e, R, c, Bmin = (unknown(n) for n in ("u", "e", "R", "c", "Bmin"))
    with given(
        e > 0,
        c > 0,
        Bmin > 0,
        R > 0,
        u >= 0,
        u <= e,
        u * R >= c * Bmin,
        example=[u == 1, e == 1, c == 1, Bmin == 1, R == 1],
    ):
        return show(R * e >= c * Bmin, using=[R * u <= R * e])


@theorem
def C4b_a_large_radius_forces_a_small_margin():
    """R >= N and u R <= C B_max give u <= C B_max / N. Along a sequence with R -> infinity,
    u -> 0 (C4b). With C4 this is liminf u_n = 0 <=> limsup R_n = infinity."""
    u, R, N, C, Bmax = (unknown(n) for n in ("u", "R", "N", "C", "Bmax"))
    with given(
        N > 0,
        C > 0,
        Bmax > 0,
        R > 0,
        u >= 0,
        R >= N,
        u * R <= C * Bmax,
        example=[u == 1, R == 1, N == 1, C == 1, Bmax == 1],
    ):
        return show(u * N <= C * Bmax, using=[u * N <= u * R])


@theorem
def C5_a_diameter_bound_bounds_every_turn_radius():
    """BD => BR. R_n = Rmax(t_n) <= diam(t_n) <= D for a diameter bound D (C5)."""
    R, D = (unknown(n) for n in ("R", "D"))
    with given(D > 0, R > 0, R <= D, example=[R == 1, D == 1]):
        return show(R <= D)


@theorem
def C6_an_interior_maximum_above_the_turn_ceiling_contradicts_BR():
    """The order kernel of BR => BD (NFD). If an interior maximum has rho_T <= R_n and BR gives
    R_n <= Sigma, then rho_T <= Sigma; contrapositive: no rho_T above Sigma. The far-set topology
    that turns this local bound into a global one is the hand join J-farset (C6)."""
    rhoT, Rn, Sig = (unknown(n) for n in ("rho_T", "R_n", "Sigma"))
    with given(Rn <= Sig, rhoT <= Rn, example=[rhoT == 1, Rn == 1, Sig == 1]):
        return show(rhoT <= Sig)


@theorem
def C6b_the_NFD_constant_is_retained():
    """BR => BD under NFD, with the NFD constant L retained: diam(t) <= M + b0 with
    M = max(S, R(0), Sigma, L). The order comparison (an interior maximum strictly above both ends
    is a far turn) is checked: if rho_T > M and M >= Sigma then rho_T > Sigma = sup R_n, a
    contradiction (C6b)."""
    rhoT, M, Sig, b0, diam = (unknown(n) for n in ("rho_T", "M", "Sigma", "b0", "diam"))
    with given(
        rhoT > M,
        Sig <= M,
        diam <= M + b0,
        example=[rhoT == 3, M == 2, Sig == 2, b0 == 1, diam == 3],
    ):
        return show(rhoT > Sig)


@theorem
def C7_the_empty_turn_set_is_bounded_with_a_vacuous_margin():
    """No far turns: the squeeze holds vacuously, sup over the empty set is 0 < infinity, and every
    m > 0 is a common margin. MAC and BR both hold (C7)."""
    Bmin, Bmax = (unknown(n, above=0) for n in ("Bmin", "Bmax"))
    with given(Bmin > 0, Bmax > 0):
        turns = ()
        vacuum = all(3759 * Bmin / 10976 <= x <= 225 * Bmax / 224 for x in turns)
        return vacuum and Bmax >= 0


@theorem
def C8_a_finite_turn_set_is_bounded():
    """A finite nonempty set of far turns has sup R_n = max R_n, a finite number, so the margin
    c B_min / max R_n > 0. Two turns suffice; induction adds the rest (C8)."""
    r1, r2, M = (unknown(n, above=0) for n in ("R_1", "R_2", "M"))
    with given(r1 <= M, r2 <= M, example=[r1 == 1, r2 == 2, M == 2]):
        return show(max(r1, r2) <= M)


@theorem
def C9_the_B_O_partition_is_exhaustive_and_exclusive():
    """bdd in {0, 1} (bdd = 1 iff BR). isB = bdd, isO = 1 - bdd give isB + isO = 1 and
    isB * isO = 0: every orbit is exactly one of kind B (bounded radii, MAC holds) and kind O
    (unbounded radii, inf u_n = 0). M2 is the B side of this trichotomy (C9)."""
    bdd = unknown("bdd")
    with given(bdd * (bdd - 1) == 0, example=[bdd == 1]):
        isB = bdd
        isO = 1 - bdd
        return show(isB + isO == 1) and show(isB * isO == 0)


@main
def run():
    print(
        "b4-m2-transfers-b1-carry-iff-diameter: MAC <=> BR <=> BD, and the far-turn sandwich is "
        "re-derived by algebra (second-difference identity + crude bounds, no Taylor integral) so "
        "the equivalence carries no sorry; constants c = 3759/10976, C = 225/224, "
        "gate-free section 8 b0. The pair-force cancellation and the Jacobi split are checked here "
        "(J0-J2, on the given Newton-law and energy equations). The hand joins (radial identity, "
        "far-set topology, NFD, sequence) and the open "
        "Q_II = BR-for-a-start are stated, not proved."
    )
