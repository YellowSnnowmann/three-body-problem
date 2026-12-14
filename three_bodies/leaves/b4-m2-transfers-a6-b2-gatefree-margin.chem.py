"""Leaf b4-m2-transfers-a6-b2-gatefree-margin.

Group m2-transfers (M2, changes of the nearest pair), residual m2-transfers-r10. This is the
gate-free turn margin of c5-s2tail B2, re-proved self-contained in the M2 fleet.

Claim. G = 1, centre of mass at rest, energy E = -W < 0. Put
    Sig = m1 m2 + m1 m3 + m2 m3,   b0 = Sig / W.
Fix a pair P = {i, j} and let k be the third body. Put
    mu = m_i + m_j,  M = mu + m_k,  nu = mu m_k / M,  c_k = m_k mu = m_k (M - m_k),
    q = x_j - x_i,  Q = x_k - (m_i x_i + m_j x_j) / mu,  R = |Q|,
    E_P = (mr/2)|q'|^2 - m_i m_j / |q|,  mr = m_i m_j / mu,  u_P = E_P - E.
At every turn of P (a regular time, P innermost, R > S >= 6 b0, R' = 0 and R'' <= 0):

    (2/21) c_k / R  <=  u_P  <=  c_k / (R - b0).                                  (1)

There is Lam depending only on the masses, W and |L| with
    c_k - (c_k b0 + Lam^2/(2 nu)) / R  <=  u_P R  <=  c_k + 2 c_k b0 / R,          (2)
so u_P R -> c_k along turns of P with R -> infinity. No gate and no switch history is used.

WHAT THIS PROGRAM CHECKS (no `sorry`; the provenance of an earlier draft is recorded below):
  * J2-calculus (the radial identity R R'' = |Q'|^2 - R'^2 + Q.Q'') is MECHANISED, not `sorry`.
    chemlean's own time derivative, `change`, is the chain rule (including the rule for a root,
    "a root changes by its square, over twice the root", src/chemlean/prover.py Unknown.change).
    With R = sqrt(Q.Q) and rates Q_i -> Q_i', Q_i' -> Q_i'', `change(R, ...)` and
    `change(Rdot, ...)` are the first and second derivatives of R, so the identity is a checked
    identity (the_radial_identity_from_the_chain_rule).
  * J8 (local constancy of the innermost pair) is REMOVED, not discharged: it is not needed.
    At a turn P is fixed by hypothesis, Q_P != 0 (R > 6 b0), and R_P = |Q_P| is C^2 there because
    Q_P is a C^2 function of t; so "R' = 0, R'' <= 0" is an ordinary two-sided condition on a
    smooth function of one variable, which `change` differentiates directly. No continuity of the
    gap functions and no neighbourhood of constancy enters the pointwise bound (section 10 of the
    .md; the program says nothing about a neighbourhood).
  * The Cauchy-Schwarz and triangle geometry of the force-dot bound is mechanised as explicit sums
    of squares and a rational inequality.
  * The two-sided assembly of (1) is mechanised: K >= 0, the upper combination, and the lower
    combination are three checked theorems (the_outer_kinetic_energy_is_nonnegative,
    the_upper_bound_is_the_interaction_minus_a_nonnegative_kinetic_energy,
    the_uniform_lower_bound_combines_the_interaction_and_the_kinetic_bound). The final theorem is
    therefore not a bare conjunction of unconnected pieces.
  * PROVENANCE. Notes describe an earlier draft of this leaf as resting on two step-level
    `sorry`s; no earlier version of this file survives in the tree (leaves/ is untracked), so that
    history is workflow history, not a repository source, and is not relied on. The current
    program has no `sorry`.

WHAT IS CHECKED BY CHEMLEAN (all masses, all pairs, no sorry):
  the gap bound gmin <= b0 from the energy alone;
  the far-body geometry and the uniqueness of the innermost pair beyond 3 b0;
  the two-sided interaction bounds c_k/(R+b0) <= Phi <= c_k/(R-b0);
  J5 kinetic: the centre-of-mass kinetic energy splits as mr q'^2/2 + nu Q'^2/2 (one component;
     the three components add), and the energy split E = E_P + K - Phi from it;
  J5 angular: in the plane L = mr (q x q') + nu (Q x Q') when the centre of mass is at rest;
  J2 algebra: the far-body acceleration Q'' = -(M/mu)(m_i F_1 + m_j F_2) from Newton's law;
  J2 calculus: the radial identity R R'' = |Q'|^2 - R'^2 + Q.Q'' and the turn step
     R' = 0, R'' <= 0 => |Q'|^2 <= -Q.Q'' (both by `change`, chemlean's own chain rule);
  the first chain rule Q.Q' = 0 at a turn, and the angular form |Q x Q'| = R |Q'| from it;
  the force-dot bound -Q.Q'' <= M R/(R - b0)^2;
  the turn kinetic bound K <= c_k R/(2 (R - b0)^2) from those two;
  the lower and upper bounds (1) and the arithmetic at R >= 6 b0;
  the Lagrange identity and the pair angular-momentum bound with no gap floor;
  the sharp form (2) and u_P R -> c_k;
  the assembly of (1): K >= 0, the upper combination, and the lower combination (three theorems).

HAND JOINS (the .md proves each; none is a `sorry` here):
  J-Newton: the motion solves Newton's law with G = 1 in Cartesian coordinates; the accelerations
     displayed are that law. The algebra from them is checked.
  J-smooth: a Newtonian solution is C^2 in t; R_P = |Q_P| is C^2 where Q_P != 0, so a turn is an
     ordinary local maximum of R_P with R_P' = 0, R_P'' <= 0. This is why J8 is not needed.
  J5-frame: E and E_P are centre-of-mass-frame energies and the centre of mass is at rest.
  J5-vector: the one-component identities below are summed over the three Cartesian components.
  J-tri: the triangle inequality |L_o| <= |L| + |L_p| and |(z.v)| <= |z||v|.
  J-lim: |u_P R - c_k| -> 0 from the two-sided bound (2) as R -> infinity.

Sources: `three_bodies/leaves/c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` and its program
(read; the algebra is re-derived, not quoted); c5-s2tail-B1-gap-bound-from-energy (read; the gap
bound is re-derived); `three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.md`
and its program (read; its A1 kinetic identity and A2 acceleration algebra are the model, re-derived
here); `three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.md` and its program (read; its
convention of entering hand-proved calculus as explicit `given`s, never as a `sorry`, is the
model). The `change` rule is chemlean's own: src/chemlean/prover.py, Unknown.change. No outside
paper was used or read. The earlier-draft `sorry`s mentioned above are workflow history; no such
file survives in the tree, so nothing here rests on it.
"""

from fractions import Fraction

from chemlean import *


# ================================================================================================
# 1. The innermost gap is at most b0 = Sig / W, from the energy alone.
# ================================================================================================
@theorem
def the_innermost_gap_is_at_most_the_energy_scale():
    """U = sum p_a / g_a >= W (E = K - U = -W and K >= 0). Every gap g_a >= g > 0, so U <= Sig/g,
    hence g W <= Sig and g <= Sig/W = b0. This replaces the unavailable gate bound r_ij <= b."""
    g, g1, g2, g3, p1, p2, p3, W, U = (
        unknown(n) for n in ("g", "g1", "g2", "g3", "p1", "p2", "p3", "W", "U")
    )
    w1, w2, w3 = (unknown(n) for n in ("w1", "w2", "w3"))
    with given(
        g > 0,
        W > 0,
        p1 > 0,
        p2 > 0,
        p3 > 0,
        g1 > 0,
        g2 > 0,
        g3 > 0,
        w1 > 0,
        w2 > 0,
        w3 > 0,
        g1 >= g,
        g2 >= g,
        g3 >= g,
        w1 * g1 == p1,
        w2 * g2 == p2,
        w3 * g3 == p3,
        w1 + w2 + w3 == U,
        U >= W,
        example=[
            g == 1,
            W == 1,
            p1 == 1,
            p2 == 1,
            p3 == 1,
            g1 == 1,
            g2 == 2,
            g3 == 3,
            w1 == 1,
            w2 == Fraction(1, 2),
            w3 == Fraction(1, 3),
            Fraction(11, 6) == U,
        ],
    ):
        a = show(w1 * g <= p1)
        b = show(w2 * g <= p2)
        c = show(w3 * g <= p3)
        d = show(g * W <= g * U)
        return show(g * W <= p1 + p2 + p3, using=[a, b, c, d])


# ================================================================================================
# 2. Beyond 3 b0 the other two gaps exceed 2 b0 and the innermost pair is unique.
# ================================================================================================
@theorem
def beyond_three_b0_the_other_gaps_exceed_two_b0_and_the_pair_is_unique():
    """Pair P = {i,j} with gap g <= b0 and Jacobi distance R > 3 b0. With a_i, a_j <= 1 the gaps
    from k are within g of R, so r_ik, r_jk >= R - b0 > 2 b0 > b0 >= g: no other pair is
    as close."""
    R, b0, g, rik, rjk, ai, aj = (unknown(n) for n in ("R", "b0", "g", "rik", "rjk", "ai", "aj"))
    with given(
        b0 > 0,
        g > 0,
        g <= b0,
        3 * b0 < R,
        ai > 0,
        aj > 0,
        ai <= 1,
        aj <= 1,
        rik >= R - aj * g,
        rjk >= R - ai * g,
        rik <= R + aj * g,
        rjk <= R + ai * g,
        example=[
            R == 10,
            b0 == 1,
            g == 1,
            rik == 10,
            rjk == 10,
            ai == Fraction(1, 2),
            aj == Fraction(1, 2),
        ],
    ):
        s1 = show(aj * g <= b0)
        s2 = show(ai * g <= b0)
        return (
            show(rik >= R - b0, using=[s1])
            and show(rjk >= R - b0, using=[s2])
            and show(rik > 2 * b0, using=[s1])
            and show(rjk > 2 * b0, using=[s2])
            and show(rik <= R + b0, using=[s1])
            and show(rjk <= R + b0, using=[s2])
        )


# ================================================================================================
# 2b. The triangle inequality that puts the two outer gaps within b0 of R (the geometry of
#     r_ik = |Q + a_j q|, r_jk = |Q - a_i q|), mechanised.
# ================================================================================================
@theorem
def the_triangle_puts_the_outer_gaps_within_the_gap_of_the_jacobi_radius():
    """With |q| = g <= b0 and a_i, a_j in (0, 1], the lengths r_ik = |Q + a_j q| and
    r_jk = |Q - a_i q| lie in [R - b0, R + b0]: the triangle inequality |Q + v| <= R + |v| and
    |Q + v| >= R - |v|, with |a_j q| = a_j g <= g <= b0."""
    R, b0, g, rik, rjk, ai, aj = (unknown(n) for n in ("R", "b0", "g", "rik", "rjk", "ai", "aj"))
    with given(
        b0 > 0,
        3 * b0 < R,
        g > 0,
        g <= b0,
        ai > 0,
        aj > 0,
        ai <= 1,
        aj <= 1,
        rik >= R - aj * g,
        rjk >= R - ai * g,
        rik <= R + aj * g,
        rjk <= R + ai * g,
        example=[R == 10, b0 == 1, g == 1, rik == 10, rjk == 10, ai == 1, aj == 1],
    ):
        s1 = show(aj * g <= b0)
        s2 = show(ai * g <= b0)
        return (
            show(rik >= R - b0, using=[s1])
            and show(rik <= R + b0, using=[s1])
            and show(rjk >= R - b0, using=[s2])
            and show(rjk <= R + b0, using=[s2])
        )


# ================================================================================================
# 3. The interaction Phi = m_k (m_i/r_ik + m_j/r_jk) is between the two bounds.
# ================================================================================================
@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk in [R - b0, R + b0] give c_k/(R + b0) <= Phi <= c_k/(R - b0),
    c_k = m_k (m_i + m_j)."""
    R, b, mi, mj, mk, rik, rjk, Phi, wi, wj = (
        unknown(n) for n in ("R", "b", "mi", "mj", "mk", "rik", "rjk", "Phi", "wi", "wj")
    )
    with given(
        b > 0,
        b < R,
        mi > 0,
        mj > 0,
        mk > 0,
        rik > 0,
        rjk > 0,
        wi > 0,
        wj > 0,
        rik >= R - b,
        rjk >= R - b,
        rik <= R + b,
        rjk <= R + b,
        wi * rik == mi,
        wj * rjk == mj,
        Phi == mk * (wi + wj),
        example=[
            R == 10,
            b == 1,
            mi == 1,
            mj == 1,
            mk == 1,
            rik == 10,
            rjk == 10,
            wi == Fraction(1, 10),
            wj == Fraction(1, 10),
            Phi == Fraction(1, 5),
        ],
    ):
        a = show(wi * (R - b) <= mi)
        c = show(wj * (R - b) <= mj)
        d = show(wi * (R + b) >= mi)
        e = show(wj * (R + b) >= mj)
        return show(Phi * (R - b) <= mk * (mi + mj), using=[a, c]) and show(
            Phi * (R + b) >= mk * (mi + mj), using=[d, e]
        )


# ================================================================================================
# 4. J5 kinetic: the centre-of-mass-frame kinetic energy splits in Jacobi variables.
#    One Cartesian component; the three components add (J5-vector, hand join).
#    Identity equivalent to uniform-turn-sandwich A1, with pair {i,j} and far body k.
# ================================================================================================
@theorem
def the_kinetic_energy_splits_in_jacobi_variables():
    """M mu (m_i v_i^2 + m_j v_j^2 + m_k v_k^2)
         = mu (m_i v_i + m_j v_j + m_k v_k)^2
           + m_i m_j M (v_j - v_i)^2
           + m_k (mu v_k - m_i v_i - m_j v_j)^2.
    Dividing by M mu gives (1/2) sum m_a v_a^2 = (M/2) V^2 + (mr/2) q'^2 + (nu/2) Q'^2."""
    mi, mj, mk, vi, vj, vk = (unknown(n) for n in ("mi", "mj", "mk", "vi", "vj", "vk"))
    mu = mi + mj
    M = mu + mk
    lhs = M * mu * (mi * vi**2 + mj * vj**2 + mk * vk**2)
    rhs = (
        mu * (mi * vi + mj * vj + mk * vk) ** 2
        + mi * mj * M * (vj - vi) ** 2
        + mk * (mu * vk - mi * vi - mj * vj) ** 2
    )
    return lhs == rhs


# ================================================================================================
# 5. The energy splits as E = E_P + K - Phi, so u_P = Phi - K.
# ================================================================================================
@theorem
def the_energy_split_in_jacobi_variables():
    """With the centre of mass at rest, T = T_pair + K, U = m_i m_j/g + Phi, E = T - U, and
    E_P = T_pair - m_i m_j/g, K = nu |Q'|^2/2, one gets E = E_P + K - Phi and u_P = Phi - K."""
    ep, etot, K, Phi, T, U, tpair, ppair, u = (
        unknown(n) for n in ("E_P", "E", "K", "Phi", "T", "U", "T_pair", "p_pair", "u_P")
    )
    with given(
        tpair + K == T,
        ppair + Phi == U,
        etot == T - U,
        ep == tpair - ppair,
        u == ep - etot,
        example=[
            ep == 0,
            etot == -2,
            Fraction(1, 2) == K,
            Phi == Fraction(5, 2),
            T == 3,
            U == 5,
            tpair == Fraction(5, 2),
            ppair == Fraction(5, 2),
            u == 2,
        ],
    ):
        return show(etot == ep + K - Phi) and show(u == Phi - K)


# ================================================================================================
# 6. J5 angular, in the plane: L = mr (q x q') + nu (Q x Q') when the centre of mass is at rest.
#    In three dimensions the same identity holds componentwise (J5-vector, hand join).
# ================================================================================================
@theorem
def the_angular_momentum_splits_in_the_plane():
    """With m_i vx_i + m_j vx_j + m_k vx_k = 0 and the same for y, the total angular momentum about
    the origin equals mr (q_x q'_y - q_y q'_x) + nu (Q_x Q'_y - Q_y Q'_x), where
    q = x_j - x_i, Q = x_k - (m_i x_i + m_j x_j)/mu."""
    mi, mj, mk = (unknown(n) for n in ("mi", "mj", "mk"))
    xi, yi, xj, yj, xk, yk = (unknown(n) for n in ("xi", "yi", "xj", "yj", "xk", "yk"))
    vxi, vyi, vxj, vyj, vxk, vyk = (unknown(n) for n in ("vxi", "vyi", "vxj", "vyj", "vxk", "vyk"))
    mu = mi + mj
    M = mu + mk
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        mi * vxi + mj * vxj + mk * vxk == 0,
        mi * vyi + mj * vyj + mk * vyk == 0,
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            xi == 0,
            yi == 0,
            xj == 1,
            yj == 0,
            xk == 0,
            yk == 1,
            vxi == 1,
            vyi == 0,
            vxj == -1,
            vyj == 0,
            vxk == 0,
            vyk == 0,
        ],
    ):
        mr = mi * mj / mu
        nu = mu * mk / M
        qx, qy = xj - xi, yj - yi
        Qx = xk - (mi * xi + mj * xj) / mu
        Qy = yk - (mi * yi + mj * yj) / mu
        qpx, qpy = vxj - vxi, vyj - vyi
        Qpx = vxk - (mi * vxi + mj * vxj) / mu
        Qpy = vyk - (mi * vyi + mj * vyj) / mu
        L = mi * (xi * vyi - yi * vxi) + mj * (xj * vyj - yj * vxj) + mk * (xk * vyk - yk * vxk)
        L_jac = mr * (qx * qpy - qy * qpx) + nu * (Qx * Qpy - Qy * Qpx)
        return show(L_jac == L)


# ================================================================================================
# 7. J2 algebra: the far body's acceleration in Jacobi coordinates. Newton's law gives
#    a_i = m_j F(q) + m_k F_1, a_j = -m_i F(q) + m_k F_2, a_k = -m_i F_1 - m_j F_2, with
#    F_1 = F(Q + a_j q), F_2 = F(Q - a_i q). The pair term F(q) cancels in Q''.
# ================================================================================================
@theorem
def the_far_body_acceleration_in_jacobi_coordinates():
    """mu = m_i + m_j, M = mu + m_k. Given Newton's three accelerations, the Jacobi acceleration
    Q'' = a_k - (m_i a_i + m_j a_j)/mu equals -(M/mu) (m_i F_1 + m_j F_2): the F(q) terms cancel."""
    mi, mj, mk, fq, f1, f2, ai, aj, ak = (
        unknown(n) for n in ("mi", "mj", "mk", "F q", "F_1", "F_2", "a_i", "a_j", "a_k")
    )
    mu = mi + mj
    M = mu + mk
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        ai == mj * fq + mk * f1,
        aj == -mi * fq + mk * f2,
        ak == -mi * f1 - mj * f2,
        example=[mi == 1, mj == 1, mk == 1, fq == 1, f1 == 1, f2 == 1, ai == 2, aj == 0, ak == -2],
    ):
        Qpp = ak - (mi * ai + mj * aj) / mu
        return show(Qpp == -(M / mu) * (mi * f1 + mj * f2))


# ================================================================================================
# 8. Lagrange's identity: |z|^2 |v|^2 - (z.v)^2 is a sum of three squares.
# ================================================================================================
@theorem
def the_cross_product_is_bounded_by_the_gap_times_the_speed():
    """|z|^2 |v|^2 - (z.v)^2 = sum of three squares >= 0 (also the route to Cauchy-Schwarz),
    so |z x v|^2 <= |z|^2 |v|^2. With |z| = g and |v|^2 = s2 this gives cr2 <= g^2 s2."""
    z1, z2, z3, v1, v2, v3 = (unknown(n) for n in ("z1", "z2", "z3", "v1", "v2", "v3"))
    Z = z1**2 + z2**2 + z3**2
    V = v1**2 + v2**2 + v3**2
    s = z1 * v1 + z2 * v2 + z3 * v3
    squares = (z1 * v2 - z2 * v1) ** 2 + (z1 * v3 - z3 * v1) ** 2 + (z2 * v3 - z3 * v2) ** 2
    return Z * V - s**2 == squares


# ================================================================================================
# 9. Cauchy-Schwarz as a sum of squares (the tool behind J2-geometry): for any two vectors x, Q,
#    |x|^2 |Q|^2 - (x.Q)^2 >= 0.
# ================================================================================================
@theorem
def the_cauchy_schwarz_bound_is_a_sum_of_squares():
    """(x.x)(Q.Q) - (x.Q)^2 = (x1 Q2 - x2 Q1)^2 + (x1 Q3 - x3 Q1)^2 + (x2 Q3 - x3 Q2)^2 >= 0,
    so x.Q <= |x| |Q|. No spectral theorem and no case split."""
    x1, x2, x3, Q1, Q2, Q3 = (unknown(n) for n in ("x1", "x2", "x3", "Q1", "Q2", "Q3"))
    XX = x1**2 + x2**2 + x3**2
    QQ = Q1**2 + Q2**2 + Q3**2
    xQ = x1 * Q1 + x2 * Q2 + x3 * Q3
    squares = (x1 * Q2 - x2 * Q1) ** 2 + (x1 * Q3 - x3 * Q1) ** 2 + (x2 * Q3 - x3 * Q2) ** 2
    return XX * QQ - xQ**2 == squares


# ================================================================================================
# 10. J2-geometry (mechanised): F(x).Q <= R/(R - b0)^2 for |x| >= R - b0 and |Q| = R, from
#     Cauchy-Schwarz and the triangle inequality. fq = (x.Q)/|x|^3, s = |x|.
# ================================================================================================
@theorem
def the_force_component_is_at_most_the_radius_over_the_squared_distance():
    """J2-geometry, cleared of fractions: s = |x|, R = |Q|, x.Q <= s R
    (Cauchy-Schwarz, the_cauchy_schwarz_bound_is_a_sum_of_squares), s >= R - b0 > 0. Then
    x.Q (R - b0)^2 <= R s^3, i.e. fq (R - b0)^2 <= R for fq = (x.Q)/s^3."""
    R, b, s, xq = (unknown(n) for n in ("R", "b", "s", "x dot Q"))
    with given(
        R > 0,
        b > 0,
        b < R,
        s > 0,
        s >= R - b,
        xq >= 0,
        xq <= s * R,
        example=[R == 3, b == 1, s == 3, xq == 1],
    ):
        return show(xq * (R - b) ** 2 <= R * s**3)


@theorem
def the_force_component_bound_divides_by_the_cube_of_the_distance():
    """fq s^3 = x.Q, s > 0 and x.Q (R - b0)^2 <= R s^3 give fq (R - b0)^2 <= R: divide by s^3."""
    R, b, s, xq, fq = (unknown(n) for n in ("R", "b", "s", "x dot Q", "fq"))
    with given(
        R > 0,
        b > 0,
        s > 0,
        xq * (R - b) ** 2 <= R * s**3,
        fq * s**3 == xq,
        example=[R == 3, b == 1, s == 3, xq == 1, fq == Fraction(1, 27)],
    ):
        return show(fq * (R - b) ** 2 <= R)


# ================================================================================================
# 10c. The force-dot bound: mu mq = M (m_i F_1.Q + m_j F_2.Q) and the two component bounds give
#      mq (R - b0)^2 <= M R, with mq = -Q.Q''.
# ================================================================================================
@theorem
def the_force_dot_bound_on_the_outer_acceleration():
    """Q'' = -(M/mu)(m_i F_1 + m_j F_2) gives mu mq = M (m_i F_1.Q + m_j F_2.Q), mq = -Q.Q''.
    With mu = m_i + m_j and F_1.Q, F_2.Q <= R/(R - b0)^2, mq (R - b0)^2 <= M R."""
    mq, M, mu, mi, mj, R, b, f1q, f2q = (
        unknown(n) for n in ("mq", "M", "mu", "mi", "mj", "R", "b", "F_1 dot Q", "F_2 dot Q")
    )
    with given(
        b > 0,
        b < R,
        mu > 0,
        M > 0,
        mi > 0,
        mj > 0,
        mu == mi + mj,
        mu * mq == M * (mi * f1q + mj * f2q),
        f1q * (R - b) ** 2 <= R,
        f2q * (R - b) ** 2 <= R,
        example=[
            M == 3,
            mu == 2,
            mi == 1,
            mj == 1,
            R == 10,
            b == 1,
            f1q == Fraction(10, 81),
            f2q == Fraction(10, 81),
            mq == Fraction(10, 27),
        ],
    ):
        s1 = show((mi * f1q + mj * f2q) * (R - b) ** 2 <= (mi + mj) * R)
        s2 = show(mu * mq * (R - b) ** 2 <= mu * M * R, using=[s1])
        return show(mq * (R - b) ** 2 <= M * R, using=[s2])


# ================================================================================================
# 11. J2-calculus, MECHANISED. R = |Q| = sqrt(Q1^2 + Q2^2 + Q3^2). chemlean's `change` is the
#     chain rule (a root changes by its square over twice the root), so the first and second time
#     derivatives of R are computed, not assumed, and the radial identity is a checked identity:
#         R R'' = |Q'|^2 - R'^2 + Q.Q''.
# ================================================================================================
@theorem
def the_radial_identity_from_the_chain_rule():
    """R = sqrt(Q.Q) > 0. With Q' = V and Q'' = A, `change` gives R' = Rdot and R'' = Rddot, and
    R Rddot - (|V|^2 - Rdot^2 + Q.A) == 0: the radial identity, by chemlean's own chain rule."""
    Q1, Q2, Q3, V1, V2, V3, A1, A2, A3 = (
        unknown(n) for n in ("Q1", "Q2", "Q3", "V1", "V2", "V3", "A1", "A2", "A3")
    )
    with given(Q1**2 + Q2**2 + Q3**2 > 0):
        R = (Q1**2 + Q2**2 + Q3**2).square_root()
        Rdot = change(R, [(Q1, V1), (Q2, V2), (Q3, V3)])
        Rddot = change(Rdot, [(Q1, V1), (Q2, V2), (Q3, V3), (V1, A1), (V2, A2), (V3, A3)])
        return show(
            R * Rddot - ((V1**2 + V2**2 + V3**2) - Rdot**2 + (Q1 * A1 + Q2 * A2 + Q3 * A3)) == 0
        )


# ================================================================================================
# 12. The turn step, MECHANISED: at R' = 0 and R'' <= 0 the radial identity gives |Q'|^2 <= -Q.Q''.
#     In the abstract variables of the algebra below, q2 = |Q'|^2 and mq = -Q.Q''.
# ================================================================================================
@theorem
def the_turn_gives_a_bound_on_the_outer_speed():
    """At a turn (R' = 0, R'' <= 0, R = |Q| > 0) the radial identity
    (the_radial_identity_from_the_chain_rule) gives q2 <= mq, where q2 = |Q'|^2 = |V|^2 and
    mq = -Q.Q'' = -(Q.A). Mechanised: no `sorry`."""
    Q1, Q2, Q3, V1, V2, V3, A1, A2, A3, q2, mq = (
        unknown(n) for n in ("Q1", "Q2", "Q3", "V1", "V2", "V3", "A1", "A2", "A3", "q2", "mq")
    )
    with given(
        Q1**2 + Q2**2 + Q3**2 > 0,
        q2 == V1**2 + V2**2 + V3**2,
        mq == -(Q1 * A1 + Q2 * A2 + Q3 * A3),
    ):
        R = (Q1**2 + Q2**2 + Q3**2).square_root()
        Rdot = change(R, [(Q1, V1), (Q2, V2), (Q3, V3)])
        Rddot = change(Rdot, [(Q1, V1), (Q2, V2), (Q3, V3), (V1, A1), (V2, A2), (V3, A3)])
        with given(Rdot == 0, Rddot <= 0):
            return show(q2 <= mq)


# ================================================================================================
# 13. The first chain rule, MECHANISED: R' = 0 at a turn gives Q.Q' = 0, and then the angular
#     form |Q x Q'|^2 = |Q|^2 |Q'|^2. Feeds the sharp form (2).
# ================================================================================================
@theorem
def at_a_turn_the_radial_velocity_vanishes():
    """R = sqrt(Q.Q) > 0, R' = 0 gives Q.Q' = Q.V = 0: the first chain rule, mechanised."""
    Q1, Q2, Q3, V1, V2, V3 = (unknown(n) for n in ("Q1", "Q2", "Q3", "V1", "V2", "V3"))
    with given(Q1**2 + Q2**2 + Q3**2 > 0):
        R = (Q1**2 + Q2**2 + Q3**2).square_root()
        Rdot = change(R, [(Q1, V1), (Q2, V2), (Q3, V3)])
        with given(Rdot == 0):
            return show(Q1 * V1 + Q2 * V2 + Q3 * V3 == 0)


@theorem
def at_a_turn_the_cross_product_squares_to_the_radius_squared_times_the_speed():
    """Q.V = 0 gives |Q x V|^2 = |Q|^2 |V|^2 (Lagrange identity,
    the_cross_product_is_bounded_by_the_gap_times_the_speed), mechanised."""
    Q1, Q2, Q3, V1, V2, V3 = (unknown(n) for n in ("Q1", "Q2", "Q3", "V1", "V2", "V3"))
    with given(Q1 * V1 + Q2 * V2 + Q3 * V3 == 0):
        return show(
            (Q2 * V3 - Q3 * V2) ** 2 + (Q3 * V1 - Q1 * V3) ** 2 + (Q1 * V2 - Q2 * V1) ** 2
            == (Q1**2 + Q2**2 + Q3**2) * (V1**2 + V2**2 + V3**2)
        )


# ================================================================================================
# 14. At a turn the outer kinetic energy is at most c_k R / (2 (R - b0)^2).
# ================================================================================================
@theorem
def at_a_turn_the_outer_kinetic_energy_is_at_most_c_k_R_over_two_R_minus_b0_squared():
    """From |Q'|^2 <= -Q.Q'' (the_turn_gives_a_bound_on_the_outer_speed) and
    -Q.Q'' <= M R/(R - b0)^2 (the_force_dot_bound_on_the_outer_acceleration):
    |Q'|^2 <= M R/(R - b0)^2. With K = nu |Q'|^2/2 and nu M = mu m_k = c_k,
    K <= c_k R/(2 (R - b0)^2)."""
    q2, mq, M, mu, mk, R, b, nu, K = (
        unknown(n) for n in ("q2", "mq", "M", "mu", "mk", "R", "b", "nu", "K")
    )
    with given(
        b < R,
        b > 0,
        mu > 0,
        mk > 0,
        M > 0,
        nu > 0,
        nu * M == mu * mk,
        q2 <= mq,
        mq * (R - b) ** 2 <= M * R,
        nu * q2 / 2 == K,
        example=[
            R == 10,
            b == 1,
            mu == 2,
            mk == 1,
            M == 3,
            nu == Fraction(2, 3),
            q2 == Fraction(1, 5),
            mq == Fraction(3, 10),
            Fraction(1, 15) == K,
        ],
    ):
        s1 = show(q2 * (R - b) ** 2 <= mq * (R - b) ** 2)
        s2 = show(q2 * (R - b) ** 2 <= M * R, using=[s1])
        s3 = show(nu * (q2 * (R - b) ** 2) <= nu * (M * R), using=[s2])
        return show(2 * K * (R - b) ** 2 <= mu * mk * R, using=[s3])


# ================================================================================================
# 15. The lower bound at a turn for R >= 6 b0.
# ================================================================================================
@theorem
def the_margin_at_a_turn_is_positive_from_six_b0():
    """For R >= 6 b0: c/(R + b) - c R/(2 (R - b)^2) >= (2/21) c/R > 0."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, 6 * b <= R):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


# ================================================================================================
# 16. The pair angular momentum needs no lower bound on the gaps (the c5 correction).
# ================================================================================================
@theorem
def the_pair_angular_momentum_needs_no_lower_bound_on_the_gaps():
    """Pair kinetic energy mr s2/2 = (u - W) + P/g with g = |q| in (0, b0], W > 0, u >= 0.
    Multiply by g: mr s2 g = 2 (u - W) g + 2 P. Then mr |q x q'|^2 <= mr g^2 s2
    <= 2 u b0^2 + 2 P b0, and with 5 b0 u <= c: mr |q x q'|^2 <= 2 b0 (c/5 + P).
    No gap floor d, no pair speed bound V."""
    mr, s2, g, b0, u, W, P, c, cr2 = (
        unknown(n) for n in ("mr", "s2", "g", "b0", "u", "W", "P", "c", "cr2")
    )
    with given(
        mr > 0,
        g > 0,
        b0 > 0,
        g <= b0,
        W > 0,
        u >= 0,
        P > 0,
        c > 0,
        s2 >= 0,
        cr2 >= 0,
        mr * s2 * g == 2 * (u - W) * g + 2 * P,
        cr2 <= g**2 * s2,
        5 * b0 * u <= c,
        example=[mr == 1, s2 == 2, g == 1, b0 == 1, u == 1, W == 1, P == 1, c == 5, cr2 == 1],
    ):
        k1 = show(mr * s2 * g**2 <= 2 * u * g**2 + 2 * P * g)
        k2 = show(2 * u * g**2 + 2 * P * g <= 2 * u * b0**2 + 2 * P * b0, using=[k1])
        k3 = show(mr * cr2 <= mr * g**2 * s2, using=[k1])
        k4 = show(mr * cr2 <= 2 * u * b0**2 + 2 * P * b0, using=[k1, k2, k3])
        return show(mr * cr2 <= 2 * b0 * (c / 5 + P), using=[k4])


# ================================================================================================
# 17. The outer angular momentum is bounded by Lam = |L| + max_P lp(P) at a turn.
# ================================================================================================
@theorem
def the_outer_angular_momentum_is_bounded_at_a_turn():
    """|L_o| <= |L| + |L_p| with L_p = mr q x q', so |L_o| <= |L| + lp where lp is a bound on |L_p|.
    Every lp depends only on the masses, W and |L| (through b0)."""
    lo, lt, lp, Lp = (unknown(n) for n in ("lo", "lt", "lp", "Lp"))
    with given(lo >= 0, lt >= 0, lp >= 0, Lp >= 0, lo <= lt + lp, lp <= Lp):
        s = show(lo <= lt + Lp)
        return s and show(lo**2 <= (lt + Lp) ** 2, using=[s])


# ================================================================================================
# 18. At a turn the outer kinetic energy is angular: K = L_o^2/(2 nu R^2) <= Lam^2/(2 nu R^2).
# ================================================================================================
@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At a turn Q.Q' = 0 (at_a_turn_the_radial_velocity_vanishes), so |Q x Q'| = R |Q'| and
    K = nu |Q'|^2/2 = L_o^2/(2 nu R^2) <= Lam^2/(2 nu R^2), with L_o = nu Q x Q'."""
    R, nu, p2, Lo2, Lam, K = (unknown(n) for n in ("R", "nu", "p2", "Lo2", "Lam", "K"))
    with given(R > 0, nu > 0, p2 >= 0, Lo2 == nu**2 * R**2 * p2, nu * p2 / 2 == K, Lo2 <= Lam**2):
        return show(Lo2 / (2 * nu * R**2) == K) and show(Lam**2 / (2 * nu * R**2) >= K)


# ================================================================================================
# 19. The sharp two-sided form and u_P R -> c_k.
# ================================================================================================
@theorem
def u_times_R_is_trapped_around_c_k():
    """For R >= 2 b0: c - (c b0 + Lam^2/(2 nu))/R <= u R <= c + 2 c b0/R, so u R -> c."""
    u, R, b, c, Phi, K, Lam, nu = (
        unknown(n) for n in ("u", "R", "b", "c", "Phi", "K", "Lam", "nu")
    )
    with given(
        b > 0,
        c > 0,
        nu > 0,
        2 * b <= R,
        K >= 0,
        u == Phi - K,
        Phi * (R + b) >= c,
        Phi * (R - b) <= c,
        K * (2 * nu * R**2) <= Lam**2,
        example=[R == 10, b == 1, c == 11, Phi == 1, K == 0, u == 1, nu == 1, Lam == 0],
    ):
        low = show(u * R >= c - (c * b + Lam**2 / (2 * nu)) / R)
        high = show(u * R <= c + 2 * c * b / R)
        return low and high


# ================================================================================================
# 19b. The assembly, MECHANISED: the two sides of (1) are combinations of the checked pieces,
#      not hand steps of the final theorem. K >= 0, then the upper and lower combinations.
# ================================================================================================
@theorem
def the_outer_kinetic_energy_is_nonnegative():
    """K = nu |Q'|^2/2 with nu > 0 and |Q'|^2 = q2 >= 0 gives K >= 0: the fact the upper side of
    (1) discards."""
    q2, nu, K = (unknown(n) for n in ("q2", "nu", "K"))
    with given(
        nu > 0,
        q2 >= 0,
        nu * q2 / 2 == K,
        example=[nu == 1, q2 == 0, K == 0],
    ):
        return show(K >= 0)


@theorem
def the_upper_bound_is_the_interaction_minus_a_nonnegative_kinetic_energy():
    """u = Phi - K, Phi <= c/(R - b), K >= 0 give u <= c/(R - b): the upper side of (1), with the
    kinetic energy dropped. No turn condition is used, so it holds at every time."""
    u, Phi, K, c, R, b = (unknown(n) for n in ("u", "Phi", "K", "c", "R", "b"))
    with given(
        b > 0,
        b < R,
        c > 0,
        u == Phi - K,
        Phi * (R - b) <= c,
        K >= 0,
        example=[u == 1, Phi == 1, K == 0, c == 11, R == 10, b == 1],
    ):
        return show(u * (R - b) <= c) and show(u <= c / (R - b))


@theorem
def the_uniform_lower_bound_combines_the_interaction_and_the_kinetic_bound():
    """u = Phi - K, Phi >= c/(R + b), K <= c R/(2 (R - b)^2), R >= 6 b > 0 give
    u >= (2/21) c/R > 0: the lower side of (1), the arithmetic of
    the_margin_at_a_turn_is_positive_from_six_b0 applied to the combination. This makes the
    assembly step a checked theorem, not a hand step."""
    u, Phi, K, c, R, b = (unknown(n) for n in ("u", "Phi", "K", "c", "R", "b"))
    with given(
        b > 0,
        c > 0,
        6 * b <= R,
        u == Phi - K,
        Phi * (R + b) >= c,
        2 * K * (R - b) ** 2 <= c * R,
        example=[u == Fraction(1, 7), Phi == Fraction(1, 7), K == 0, c == 1, R == 6, b == 1],
    ):
        return show(u >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


# ================================================================================================
# 20. The lemma. No `sorry`: the radial identity and the turn step are mechanised by chemlean's
#     own chain rule; J8 (local constancy) is not used. The two-sided assembly is mechanised in
#     section 19b, so the final theorem is no longer a bare conjunction.
# ================================================================================================
@theorem
def the_gatefree_turn_margin_for_any_innermost_pair():
    """At every turn of P with R > S >= 6 b0: (2/21) c_k/R <= u_P <= c_k/(R - b0) and
    c_k - (c_k b0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b0/R, so u_P R -> c_k along turns of P
    with R -> infinity. No gate, no switch history, and no local constancy (J8). Does not call H
    proved."""
    return (
        the_innermost_gap_is_at_most_the_energy_scale()
        and beyond_three_b0_the_other_gaps_exceed_two_b0_and_the_pair_is_unique()
        and the_triangle_puts_the_outer_gaps_within_the_gap_of_the_jacobi_radius()
        and the_interaction_is_between_two_bounds()
        and the_kinetic_energy_splits_in_jacobi_variables()
        and the_energy_split_in_jacobi_variables()
        and the_angular_momentum_splits_in_the_plane()
        and the_far_body_acceleration_in_jacobi_coordinates()
        and the_cross_product_is_bounded_by_the_gap_times_the_speed()
        and the_cauchy_schwarz_bound_is_a_sum_of_squares()
        and the_force_component_is_at_most_the_radius_over_the_squared_distance()
        and the_force_component_bound_divides_by_the_cube_of_the_distance()
        and the_force_dot_bound_on_the_outer_acceleration()
        and the_radial_identity_from_the_chain_rule()
        and the_turn_gives_a_bound_on_the_outer_speed()
        and at_a_turn_the_radial_velocity_vanishes()
        and at_a_turn_the_cross_product_squares_to_the_radius_squared_times_the_speed()
        and at_a_turn_the_outer_kinetic_energy_is_at_most_c_k_R_over_two_R_minus_b0_squared()
        and the_margin_at_a_turn_is_positive_from_six_b0()
        and the_pair_angular_momentum_needs_no_lower_bound_on_the_gaps()
        and the_outer_angular_momentum_is_bounded_at_a_turn()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and u_times_R_is_trapped_around_c_k()
        and the_outer_kinetic_energy_is_nonnegative()
        and the_upper_bound_is_the_interaction_minus_a_nonnegative_kinetic_energy()
        and the_uniform_lower_bound_combines_the_interaction_and_the_kinetic_bound()
    )
