"""Leaf b4-m2-transfers-b3-trichotomy: the B/O trichotomy for all pair histories.

Group `m2-transfers`, residual ids m2-transfers-r30 (Theorem T/A/V) and m2-transfers-r31 (the
pair-change trichotomy B4).  Serves node M2 of LEAF_B.md and the S2/M2 interface.
Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-b3-trichotomy.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b3-trichotomy.chem.py

Setting.  G = 1, masses m_1, m_2, m_3 > 0, centre of mass at rest, E = -W < 0.  NOHIT(d): the
forward solution is defined for all t >= 0 and every pair gap is >= d > 0.  NFD: no final
departure, liminf_t Rmax(t) < infinity, with Rmax = max over the three pairs {a,b} of R_ab.

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a / (m_a + m_b)   in (0, 1/2],
    S1  >= 8 b0 (the section of `the_end_state`, raised once; raising a section is allowed),
    S   = max(S1, 6 b0, 2 b0/delta),   so S >= 8 b0.

For the pair {i,j} with third body k: mu = m_i + m_j, q = x_j - x_i, r = |q|,
Q = x_k - (m_i x_i + m_j x_j)/mu, R = |Q|, c_k = m_k mu, u = E_pair(i,j) - E.

A *turn* is a time t_n with Rmax(t_n) > S that is a local maximum of Rmax.  R_n = Rmax(t_n).
The *far body* of a turn is the third body of the strictly nearest pair (section of the .md).

WHAT THE PROGRAM CHECKS (exact rational / symbolic, for all masses):

  -- the Jacobi energy split E = E_pair + K - Phi, and hence u = Phi - K, as algebraic identities
     (this discharges the former hand join J2: it is kinematics, not calculus);
  -- the space angular-momentum split L = mr (q x q') + nu (Q x Q') in the centre-of-mass frame
     (the algebraic half of the former hand join J5);
  Part A  the nearest-gap bound g <= b0 with no gate; the strict far body beyond S; (U) and (L)
          with b0 and c_min / c_max; the margin/radius equivalences; the B/O partition.
  Part B  Lagrange's identity, the angular form of the outer kinetic energy at a turn, the
          outer-angular-momentum and pair-speed bounds, |u_n R_n - c_k| -> 0 on a fixed-far-body
          subsequence (Theorem A).
  Part C  the window bootstrap inequality: a current pair energy <= -(6/7) W/mr and a drift
          <= (5/14) W/mr keep e <= -W/(2 mr); the pair radius bound r <= mu/|e| from the exact
          radial identity; the pair virial over the window (Theorem V).
  Part D  the sharp pinch 104/441; the Case I exclusion u >= delta/2 => R bounded; the Case II
          limit axis d <= m_i m_j/(2W) <= b0.

WHAT IS NOT SHOWN BY THE PROGRAM (the named hand joins: six analytic/reading steps and one open
question; complete hand proofs in the .md):

  J1  the Jacobi equations of motion and the turn radius identity R R'' + R'^2 = |Q'|^2 + Q.Q''
      (section "The far body" of the .md) -- hand calculus;
  J3  a local maximum of Rmax is a turn of one R_k; interior maximum => R' = 0, R'' <= 0 -- hand
      real analysis;
  J4  NFD = liminf_t Rmax < infinity, and a final departure is Rmax -> infinity -- definitions /
      reading;
  J5  conservation of the total energy E and the total angular momentum L along the flow -- hand;
  J6  the pair equation q'' = -mu q/|q|^3 + tau, the tide and far-force bounds, e' = q'.tau and
      (q.q')' = 2 e + mu/|q| + q.tau -- hand calculus;
  J7  the window bootstrap (Taylor remainder, continuity, integrating the pointwise bounds).

The open question Q_II (is kind O empty in Case II?) is named at the end and the trichotomy does
not depend on it.  No float run is used.  Every number is an exact rational or a symbolic bound.
"""

from fractions import Fraction

from chemlean import *

mi, mj, mk = [unknown(s) for s in ("mi", "mj", "mk")]


# ==================================================================================================
# Part 0.  The Jacobi energy split and the angular-momentum split, as CHECKED algebra.
#
# These replace the former hand join J2 (the energy split) and the algebraic half of J5 (the split
# of L).  Each is a polynomial identity in the position and velocity variables, for all masses; the
# only reading join left is the assembly of the space vector from its coordinates (done in the .md).
# ==================================================================================================


@theorem
def the_kinetic_energy_splits_in_jacobi_variables():
    """One Cartesian component: with q' = v_j - v_i, Q' = v_k - (m_i v_i + m_j v_j)/mu,
    Vcm = (m_i v_i + m_j v_j + m_k v_k)/M, mu = m_i + m_j, M = mu + m_k, mr = m_i m_j/mu,
    nu = mu m_k/M,
        mr q'^2/2 + nu Q'^2/2 + M Vcm^2/2 == (m_i v_i^2 + m_j v_j^2 + m_k v_k^2)/2.
    Summing the three Cartesian components gives the vector identity (three bodies, all masses)."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    with given(mi > 0, mj > 0, mk > 0):
        mu = mi + mj
        M = mu + mk
        mr = mi * mj / mu
        nu = mu * mk / M
        qv = vj - vi
        Qv = vk - (mi * vi + mj * vj) / mu
        Vc = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        return show(mr * qv**2 / 2 + nu * Qv**2 / 2 + M * Vc**2 / 2 == T)


@theorem
def the_energy_split_residual_is_the_centre_of_mass_term():
    """With T the total kinetic energy, U = m_i m_j/r + Phi the potential, Phi = m_k(m_i/r_ik +
    m_j/r_jk), E = T - U, E_pair = mr|q'|^2/2 - m_i m_j/r, K = nu|Q'|^2/2, the split residual is the
    centre-of-mass kinetic term: E - (E_pair + K - Phi) == M Vcm^2/2.  Kinematics, no dynamics."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    r, rik, rjk = [unknown(s) for s in ("r", "rik", "rjk")]
    with given(mi > 0, mj > 0, mk > 0, r > 0, rik > 0, rjk > 0):
        mu = mi + mj
        M = mu + mk
        mr = mi * mj / mu
        nu = mu * mk / M
        qv = vj - vi
        Qv = vk - (mi * vi + mj * vj) / mu
        Vc = (mi * vi + mj * vj + mk * vk) / M
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        U = mi * mj / r + mk * (mi / rik + mj / rjk)
        E = T - U
        Ep = mr * qv**2 / 2 - mi * mj / r
        K = nu * Qv**2 / 2
        Phi = mk * (mi / rik + mj / rjk)
        return show(E - (Ep + K - Phi) == M * Vc**2 / 2)


@theorem
def the_energy_split_in_the_centre_of_mass_frame():
    """With the centre of mass at rest (m_i v_i + m_j v_j + m_k v_k == 0):
    E == E_pair + K - Phi exactly.  This is the split J2 of the frozen leaves, as algebra."""
    vi, vj, vk = [unknown(s) for s in ("vi", "vj", "vk")]
    r, rik, rjk = [unknown(s) for s in ("r", "rik", "rjk")]
    with given(mi > 0, mj > 0, mk > 0, r > 0, rik > 0, rjk > 0, mi * vi + mj * vj + mk * vk == 0):
        mu = mi + mj
        M = mu + mk
        mr = mi * mj / mu
        nu = mu * mk / M
        qv = vj - vi
        Qv = vk - (mi * vi + mj * vj) / mu
        T = (mi * vi**2 + mj * vj**2 + mk * vk**2) / 2
        U = mi * mj / r + mk * (mi / rik + mj / rjk)
        E = T - U
        Ep = mr * qv**2 / 2 - mi * mj / r
        K = nu * Qv**2 / 2
        Phi = mk * (mi / rik + mj / rjk)
        return show(E == Ep + K - Phi)


@theorem
def the_margin_is_the_far_pull_minus_the_outer_kinetic():
    """E == E_pair + K - Phi and u == E_pair - E give u == Phi - K.  One line of algebra: the turn
    margin is the far pull minus the outer kinetic energy."""
    Ep, K, Phi, E, u = [unknown(n) for n in ("Ep", "K", "Phi", "E", "u")]
    with given(E == Ep + K - Phi, u == Ep - E):
        return show(u == Phi - K)


@theorem
def the_angular_momentum_splits_in_space():
    """Space: with the centre of mass at the origin, x_k = mu Q/M, x_i = -m_k Q/M - (m_j/mu) q,
    x_j = -m_k Q/M + (m_i/mu) q (and the same linear map on the velocities), all three components of
    the total angular momentum L = sum_l m_l (x_l x v_l) equal those of mr (q x q') + nu (Q x Q').
    Checked coordinate by coordinate; the assembly of the vector from its coordinates is R4."""
    q = {a: unknown("q" + a) for a in "xyz"}
    Q = {a: unknown("Q" + a) for a in "xyz"}
    qp = {a: unknown("qp" + a) for a in "xyz"}
    Qp = {a: unknown("Qp" + a) for a in "xyz"}
    with given(mi > 0, mj > 0, mk > 0):
        mu = mi + mj
        M = mu + mk
        mr = mi * mj / mu
        nu = mu * mk / M
        xi = {a: -mk * Q[a] / M - (mj / mu) * q[a] for a in "xyz"}
        xj = {a: -mk * Q[a] / M + (mi / mu) * q[a] for a in "xyz"}
        xk = {a: mu * Q[a] / M for a in "xyz"}
        vi = {a: -mk * Qp[a] / M - (mj / mu) * qp[a] for a in "xyz"}
        vj = {a: -mk * Qp[a] / M + (mi / mu) * qp[a] for a in "xyz"}
        vk = {a: mu * Qp[a] / M for a in "xyz"}

        def Lcomp(a, b):
            return (
                mi * (xi[a] * vi[b] - xi[b] * vi[a])
                + mj * (xj[a] * vj[b] - xj[b] * vj[a])
                + mk * (xk[a] * vk[b] - xk[b] * vk[a])
            )

        def Scomp(a, b):
            return mr * (q[a] * qp[b] - q[b] * qp[a]) + nu * (Q[a] * Qp[b] - Q[b] * Qp[a])

        return (
            show(Lcomp("y", "z") == Scomp("y", "z"))
            and show(Lcomp("z", "x") == Scomp("z", "x"))
            and show(Lcomp("x", "y") == Scomp("x", "y"))
        )


# ==================================================================================================
# The named hand joins.  Each is hand calculus / hand real analysis / a reading; each has a complete
# hand proof in the section of the .md named in its docstring.  chemlean cannot check calculus,
# compactness, conservation along a flow, or interchanging limits.  J2 and the split half of J5 are
# NOT in this list: they are checked in Part 0 above.
# ==================================================================================================


@theorem
def J1_the_jacobi_equations_and_the_turn_radius_identity():
    """Section "The far body, (U), (L), and the trichotomy" of the .md.  The Jacobi equations
    q'' = -mu q/r^3 + tau, Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], F(x) = x/|x|^3, and
    the second derivative of R = |Q|: R R'' + R'^2 = |Q'|^2 + Q.Q''; at R' = 0, R R'' = |Q'|^2 +
    Q.Q''.  Hand calculus (differentiating the change of variables and R^2 = Q.Q)."""
    return sorry("J1 hand calculus: the Jacobi equations and the second derivative of |Q|")


@theorem
def J3_a_local_maximum_of_Rmax_is_a_turn():
    """Section "The far body, ..." of the .md.  Rmax = max_k R_k is continuous, so on a compact
    interval its maximum is attained; at an interior maximum of one R_k, R_k is smooth with R' = 0
    and R'' <= 0.  Hand real analysis."""
    return sorry("J3 hand real analysis: compact maximum and the first and second derivative tests")


@theorem
def J4_no_final_departure_is_liminf_Rmax_finite():
    """Section "Turns and the diameter" of the .md.  NFD is defined as liminf_t Rmax(t) < infinity;
    a final departure (some R_k -> infinity, with a positive or zero limit speed) is Rmax ->
    infinity, so no final departure is liminf Rmax < infinity.  Reading / definitions."""
    return sorry("J4 reading/definitions: final departure, NFD, and Rmax -> infinity")


@theorem
def J5_conservation_of_energy_and_angular_momentum():
    """Section "Theorem A" of the .md.  The total energy E = T - U and the total angular momentum
    L are constant along the flow (central forces, centre of mass at rest).  The *splits* of T and L
    are checked in Part 0; only the conservation is hand."""
    return sorry("J5 hand: conservation of the total energy E and the total angular momentum L")


@theorem
def J6_the_pair_equation_and_its_two_identities():
    """Section "Theorem V" of the .md.  q'' = -mu q/|q|^3 + tau, |tau| <= 2 m_k/(R - r)^2,
    |Q''| <= M/(R - r)^2, e' = q'.tau, (q.q')' = 2 e + mu/|q| + q.tau.  Hand calculus."""
    return sorry(
        "J6 hand calculus: the pair equation, the tide and far-force bounds, two identities"
    )


@theorem
def J7_the_window_bootstrap_after_a_far_turn():
    """Section "Theorem V" of the .md.  On [t_n, t_n + R_n], with R_n above an explicit threshold
    depending only on the data, the pair stays at r <= 2 b0 and the outer radius at R >= 3 R_n/4:
    the Taylor remainder of Q with integral form and a continuity argument close the bootstrap, and
    integrating the pointwise bounds over the window closes the virial.  Hand analysis."""
    return sorry("J7 hand: the window bootstrap (Taylor remainder, continuity, integration)")


# ==================================================================================================
# Part A. The turn sandbox with no gate: gap bound, strict far body, (U), (L), the trichotomy.
# ==================================================================================================


@theorem
def the_nearest_gap_is_at_most_b0():
    """K >= 0 and E = -W give U = W + K >= W; each term m_a m_b/r_ab <= m_a m_b/g for the smallest
    gap g, so U <= Sigma/g; hence g <= b0 = Sigma/W at every time. No gate, no hit, no history."""
    g, U, Sigma, W = (unknown(n) for n in ("g", "U", "Sigma", "W"))
    with given(g > 0, W > 0, Sigma > 0, U >= W, U * g <= Sigma):
        return show(g <= Sigma / W)


@theorem
def a_far_gap_exceeds_the_nearest_gap():
    """With R > S >= 8 b0, r <= b0 and r_ik >= R - r: r_ik >= R - b0 > b0 >= r. So the two gaps to
    the third body exceed the nearest gap, and the nearest pair is strict."""
    R, b0, r, rik = (unknown(n) for n in ("R", "b0", "r", "rik"))
    with given(R >= 8 * b0, b0 > 0, r >= 0, r <= b0, rik >= R - r):
        return show(rik > r)


@theorem
def the_far_body_is_strict_beyond_the_section():
    """D delta > 2 b0 (0 < delta <= 1) gives D - b0 > b0 + (1 - delta) D, so the far body's Jacobi
    distance strictly exceeds the two pair members'."""
    D, b0, delta = (unknown(n) for n in ("D", "b0", "delta"))
    with given(D > 0, b0 > 0, delta > 0, delta <= 1, delta * D > 2 * b0):
        return show(D - b0 > b0 + (1 - delta) * D)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk lie in [R - r, R + r]. With Phi = m_k(m_i/r_ik + m_j/r_jk) and c = m_k(m_i+m_j):
    c/(R + r) <= Phi <= c/(R - r)."""
    R, r, rik, rjk = (unknown(n) for n in ("R", "r", "rik", "rjk"))
    with given(
        r > 0,
        R > r,
        mi > 0,
        mj > 0,
        rik > 0,
        rjk > 0,
        rik >= R - r,
        rjk >= R - r,
        rik <= R + r,
        rjk <= R + r,
        example=[R == 10, r == 1, mi == 1, mj == 1, rik == 10, rjk == 10],
    ):
        return (
            show(mi / rik <= mi / (R - r))
            and show(mj / rjk <= mj / (R - r))
            and show(mi / rik >= mi / (R + r))
            and show(mj / rjk >= mj / (R + r))
        )


@theorem
def the_upper_bound_u_le_c_over_R_minus_r():
    """u = Phi - K <= Phi <= c/(R - r) since K >= 0."""
    u, Phi, K, c, R, r = (unknown(n) for n in ("u", "Phi", "K", "c", "R", "r"))
    with given(c > 0, R > r, K >= 0, u == Phi - K, Phi * (R - r) <= c):
        return show(u <= c / (R - r))


@theorem
def the_margin_at_a_turn_is_positive_from_six_r():
    """At a turn (R' = 0, R'' <= 0) the radial equation gives K <= c R / (2 (R - r)^2); with
    Phi >= c/(R + r): for R >= 6r, r, c > 0, u >= c/(R+r) - c R/(2(R-r)^2) >= (2/21) c/R > 0."""
    R, r, c = (unknown(n) for n in ("R", "r", "c"))
    with given(r > 0, c > 0, R >= 6 * r):
        exact_form = c / (R + r) - c * R / (2 * (R - r) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_numerator_is_positive_from_five_r():
    """R^2 - 5 r R + 2 r^2 > 0 for R >= 5r (the positive root is r(5 + sqrt 17)/2, about 4.56 r)."""
    R, r = unknown("R"), unknown("r")
    with given(r > 0, R >= 5 * r):
        return show(R**2 - 5 * r * R + 2 * r**2 > 0)


@theorem
def a_margin_bounds_the_turn_radius():
    """u >= e > 0 with u (R - b0) <= c bounds R <= b0 + c/e."""
    u, e, c, R, b0 = (unknown(n) for n in ("u", "e", "c", "R", "b0"))
    with given(
        e > 0,
        c > 0,
        R > b0,
        b0 > 0,
        u >= e,
        u * (R - b0) <= c,
        example=[e == 1, c == 10, R == 6, b0 == 1, u == 2],
    ):
        return show(R <= b0 + c / e)


@theorem
def a_small_margin_means_a_large_radius():
    """If u R >= (2/21) c and u <= e then R >= (2/21) c/e: inf u = 0 forces sup R = inf."""
    u, e, c, R = (unknown(n) for n in ("u", "e", "c", "R"))
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


@theorem
def the_margin_with_b0_and_c_min_c_max():
    """At a turn with width b0 and far body k, c_min <= c_k <= c_max:
    (2/21) c_min / R <= u <= c_max / (R - b0)."""
    u, c, cmin, cmax, R, b0 = (unknown(n) for n in ("u", "c", "cmin", "cmax", "R", "b0"))
    with given(
        c > 0,
        cmin > 0,
        cmax > 0,
        R > 0,
        b0 > 0,
        R >= 6 * b0,
        cmin <= c,
        c <= cmax,
        R > b0,
        u * R >= (2 / 21) * c,
        u * (R - b0) <= c,
        example=[R == 6, b0 == 1, c == 7, cmin == 7, cmax == 7, u == 1],
    ):
        return show(u >= (2 / 21) * cmin / R) and show(u <= cmax / (R - b0))


@theorem
def lemma_B4_trichotomy_with_pair_changes():
    """E = -W < 0, NOHIT(d), pair changes allowed, S as in the header. Exactly one of
      B: sup_n R_n < infinity (empty turn set counts), every turn has
         u_n >= (2/21) c_min / sup_n R_n > 0;
      O: the R_n are unbounded (infinitely many turns), every u_n > 0, inf_n u_n = 0, and
         u_n -> 0 along every subsequence with R_n -> infinity.
    A common turn margin holds iff B."""
    return (
        the_nearest_gap_is_at_most_b0()
        and a_far_gap_exceeds_the_nearest_gap()
        and the_far_body_is_strict_beyond_the_section()
        and the_interaction_is_between_two_bounds()
        and the_upper_bound_u_le_c_over_R_minus_r()
        and the_margin_at_a_turn_is_positive_from_six_r()
        and the_margin_with_b0_and_c_min_c_max()
        and a_margin_bounds_the_turn_radius()
        and a_small_margin_means_a_large_radius()
        and the_energy_split_in_the_centre_of_mass_frame()
        and the_margin_is_the_far_pull_minus_the_outer_kinetic()
        and J1_the_jacobi_equations_and_the_turn_radius_identity()
        and J3_a_local_maximum_of_Rmax_is_a_turn()
    )


@theorem
def prop_B4_turn_sup_and_diameter_sup_are_bounded_together():
    """Under NOHIT(d) and NFD, sup_n R_n < infinity iff sup_t Rmax(t) < infinity (bounded
    diameter)."""
    return (
        lemma_B4_trichotomy_with_pair_changes()
        and J3_a_local_maximum_of_Rmax_is_a_turn()
        and J4_no_final_departure_is_liminf_Rmax_finite()
    )


@theorem
def the_B_O_split_is_total_and_exclusive():
    """On the patterns of (sup_n R_n, liminf_n R_n) with liminf <= sup, exactly one of B
    (sup finite), O (sup infinite, liminf finite), P (liminf infinite) holds."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]

    def classes(sup, low):
        return [
            name
            for name, ok in (
                ("B", sup != inf),
                ("O", sup == inf and low != inf),
                ("P", low == inf),
            )
            if ok
        ]

    return all(len(classes(sup, low)) == 1 for sup, low in patterns)


# ==================================================================================================
# Part B. Theorem A: the outer identity and u_n R_n -> c_k on a fixed-far-body subsequence.
# ==================================================================================================


@theorem
def lagrange_identity_in_space():
    """|Q|^2 |P|^2 = (Q.P)^2 + |Q x P|^2 for vectors in space (a polynomial identity)."""
    x, y, z, a, b, c = (unknown(n) for n in ("x", "y", "z", "a", "b", "c"))
    dot = x * a + y * b + z * c
    cr = (y * c - z * b) ** 2 + (z * a - x * c) ** 2 + (x * b - y * a) ** 2
    return show((x**2 + y**2 + z**2) * (a**2 + b**2 + c**2) == dot**2 + cr)


@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At R' = 0: K = nu |Q'|^2/2 = Lo^2/(2 nu R^2), with Lo^2 = nu^2 |Q x Q'|^2; Lo^2 <= Lam^2
    gives K <= Lam^2/(2 nu R^2). Only R' = 0 is used, not R'' <= 0."""
    R, nu, p2, Lo2, Lam, K = (unknown(n) for n in ("R", "nu", "p2", "Lo2", "Lam", "K"))
    with given(R > 0, nu > 0, p2 >= 0, Lo2 == nu**2 * R**2 * p2, K == nu * p2 / 2, Lo2 <= Lam**2):
        return show(K == Lo2 / (2 * nu * R**2)) and show(K <= Lam**2 / (2 * nu * R**2))


@theorem
def the_outer_angular_momentum_is_bounded():
    """By the checked split L = Lp + Lo, Lp = mr q x q', |Lp| = mr |q x q'| <= mr r V <= mr b0 V,
    so |Lo| <= Lam = |L| + mr b0 V."""
    lo, lt, lp, mr, b0, V = (unknown(n) for n in ("lo", "lt", "lp", "mr", "b0", "V"))
    with given(lo >= 0, lt >= 0, lp >= 0, mr > 0, b0 > 0, V > 0, lo <= lt + lp, lp <= mr * b0 * V):
        bound = show(lo <= lt + mr * b0 * V)
        return bound and show(lo**2 <= (lt + mr * b0 * V) ** 2, using=[bound])


@theorem
def the_pair_speed_is_bounded():
    """T = mr |q'|^2/2 + nu |Q'|^2/2 = U - W with U <= Um under NOHIT: |q'|^2 <= V^2 =
    2 (Um - W)/mr. The split of T is checked in Part 0; the conservation E = -W is J5."""
    s2, S2, mr, nu, U, Um, W = (unknown(n) for n in ("s2", "S2", "mr", "nu", "U", "Um", "W"))
    with given(s2 >= 0, S2 >= 0, mr > 0, nu > 0, U <= Um, mr * s2 / 2 + nu * S2 / 2 == U - W):
        return show(s2 <= 2 * (Um - W) / mr)


@theorem
def u_times_R_tends_to_c_k_on_a_fixed_far_body():
    """At a turn of the fixed far body k with R >= 2 b0:
    c - (c b0 + Lam^2/(2 nu))/R <= u R <= c + 2 (c b0 + Lam^2/(2 nu))/R.
    So along turns with R_n -> infinity and far body k fixed, u_n R_n -> c_k."""
    u, R, b0, c, cap = (unknown(n) for n in ("u", "R", "b0", "c", "cap"))
    with given(
        R > 0,
        b0 > 0,
        c > 0,
        cap >= 0,
        R >= 2 * b0,
        u * R * R >= c * R - (c * b0 + cap),
        u * R * R <= c * R + 2 * (c * b0 + cap),
    ):
        return show(u * R - c <= 2 * (c * b0 + cap) / R) and show(c - u * R <= (c * b0 + cap) / R)


@theorem
def theorem_A_u_times_R_tends_to_c_k():
    """Along turns with R_n -> infinity whose far body k is fixed, u_n R_n -> c_k. Along the whole
    sequence liminf u_n R_n >= (2/21) c_min and limsup u_n R_n <= c_max."""
    return (
        lagrange_identity_in_space()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and the_outer_angular_momentum_is_bounded()
        and the_angular_momentum_splits_in_space()
        and the_pair_speed_is_bounded()
        and the_interaction_is_between_two_bounds()
        and the_upper_bound_u_le_c_over_R_minus_r()
        and u_times_R_tends_to_c_k_on_a_fixed_far_body()
        and the_margin_with_b0_and_c_min_c_max()
        and J5_conservation_of_energy_and_angular_momentum()
    )


# ==================================================================================================
# Part C. Theorem V: the pair virial at a far turn, with pair changes.
# ==================================================================================================


@theorem
def a_negative_pair_energy_bounds_the_pair_radius():
    """Exact radial identity r^2 rdot^2 = 2 e r^2 + 2 mu r - h^2 with h^2 >= 0. If e < 0 this gives
    |e| r^2 - mu r <= 0, hence r <= mu/|e|. No nearest-pair hypothesis and no angular bound."""
    E, mu, r, h2 = (unknown(n) for n in ("E", "mu", "r", "h2"))
    with given(E > 0, mu > 0, r > 0, h2 >= 0, E * r**2 - mu * r + h2 / 2 <= 0):
        return show(r <= mu / E)


@theorem
def the_turn_pair_energy_is_negative():
    """u <= c/(R - r), r <= b0, R >= 8 b0 and c < Sigma = W b0 give u <= W/7. With
    e_n = (-W + u_n)/mr this is e_n <= -(6/7) W/mr."""
    u, R, b0, c, W = (unknown(n) for n in ("u", "R", "b0", "c", "W"))
    with given(u >= 0, R > b0, b0 > 0, W > 0, c < W * b0, R >= 8 * b0, u * (R - b0) <= c):
        return show(u <= W / 7)


@theorem
def a_small_energy_drift_keeps_the_pair_negative():
    """e_n <= -(6/7) W/mr and |e - e_n| <= (5/14) W/mr give e <= -W/(2 mr) < 0."""
    e, en, W, mr = (unknown(n) for n in ("e", "en", "W", "mr"))
    with given(W > 0, mr > 0, en * mr <= -(6 / 7) * W, (e - en) * mr <= (5 / 14) * W):
        return show(e * (2 * mr) <= -W)


@theorem
def the_pair_virial_over_a_window():
    """On a window of length T, with d <= |q| <= b, |P0|, |P1| <= b V, |Iq| <= b G,
    T(e0 - V G) <= Ie <= T(e0 + V G) and P1 - P0 = 2 Ie + I1 + Iq:
    mu/(2b) - err <= -e0 <= mu/(2d) + err, err = b V/T + b G/(2T) + V G."""
    T, I1, Ie, P0, P1, Iq, e0, G, V, b, d, mu = (
        unknown(n) for n in ("T", "I1", "Ie", "P0", "P1", "Iq", "e0", "G", "V", "b", "d", "mu")
    )
    with given(
        T > 0,
        G >= 0,
        V > 0,
        b > 0,
        d > 0,
        mu > 0,
        P1 - P0 == 2 * Ie + I1 + Iq,
        I1 * b >= mu * T,
        I1 * d <= mu * T,
        P0 <= b * V,
        -P0 <= b * V,
        P1 <= b * V,
        -P1 <= b * V,
        Iq <= b * G,
        -Iq <= b * G,
        Ie <= T * (e0 + V * G),
        Ie >= T * (e0 - V * G),
        example=[
            T == 1,
            mu == 1,
            b == 1,
            d == 1,
            I1 == 1,
            P0 == 0,
            P1 == 0,
            Iq == 0,
            Ie == Fraction(-1, 2),
            e0 == Fraction(-1, 2),
            G == 0,
            V == 1,
        ],
    ):
        err = b * V / T + b * G / (2 * T) + V * G
        return show(-e0 >= mu / (2 * b) - err) and show(-e0 <= mu / (2 * d) + err)


@theorem
def theorem_V_pair_virial_at_a_far_turn():
    """At a far turn with R_n >= R_* (threshold of the .md), with the window [t_n, t_n + R_n]
    keeping R >= 3 R_n/4 and r <= 2 b0, and with b := 2 b0:
    W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(4 b0) + mr err_n,
    err_n = 2 b0 V/R_n + b0 G_n/R_n + V G_n,  G_n <= 8 m_k/R_n."""
    return (
        a_negative_pair_energy_bounds_the_pair_radius()
        and the_turn_pair_energy_is_negative()
        and a_small_energy_drift_keeps_the_pair_negative()
        and the_pair_virial_over_a_window()
        and the_pair_speed_is_bounded()
        and the_margin_is_the_far_pull_minus_the_outer_kinetic()
        and J5_conservation_of_energy_and_angular_momentum()
        and J6_the_pair_equation_and_its_two_identities()
        and J7_the_window_bootstrap_after_a_far_turn()
    )


# ==================================================================================================
# Part D. The pinch, Case I and Case II, and the parent reduction.
# ==================================================================================================


@theorem
def the_sharp_pinch_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441 > 0."""
    return Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441) and Fraction(104, 441) > 0


@theorem
def the_pointwise_sharp_sandwich():
    """R >= 8r gives Phi >= 8 c/(9R) (R + r <= 9R/8) and K <= 32 c/(49R) (R - r >= 7R/8), so
    104 c/(441R) <= u <= c/(R - r)."""
    u, Phi, K, c, R, r = (unknown(n) for n in ("u", "Phi", "K", "c", "R", "r"))
    with given(
        c > 0,
        r > 0,
        R >= 8 * r,
        K >= 0,
        u == Phi - K,
        Phi * (R + r) >= c,
        K * (2 * (R - r) ** 2) <= c * R,
        example=[R == 8, r == 1, c == 7, Phi == 1, K == 0, u == 1],
    ):
        return show(u >= (104 * c) / (441 * R))


@theorem
def the_pinch_lower_bound_is_positive():
    """At a turn R >= 8 b0, the sharp sandwich gives u R >= 104 c/(441) >= 104 c_min/441 > 0."""
    u, R, c, cmin = (unknown(n) for n in ("u", "R", "c", "cmin"))
    with given(R > 0, c > 0, cmin > 0, cmin <= c, u * R >= (104 * c) / 441):
        return show(u * R >= (104 * cmin) / 441)


@theorem
def the_pinch_upper_tends_to_c_max():
    """u (R - b0) <= c_max and R > b0 give u R - c_max <= b0 c_max/(R - b0) -> 0, so
    limsup_n u_n R_n <= c_max along turns with R_n -> infinity."""
    u, R, b0, cmax = (unknown(n) for n in ("u", "R", "b0", "cmax"))
    with given(
        u >= 0,
        R > b0,
        b0 > 0,
        cmax > 0,
        u * (R - b0) <= cmax,
        example=[R == 9, b0 == 1, cmax == 8, u == 1],
    ):
        return show(u * R - cmax <= b0 * cmax / (R - b0))


@theorem
def a_margin_of_the_pair_bounds_the_turn_radius_in_case_one():
    """Case I for a pair: delta := W - m_i m_j/(2d) > 0. u >= delta/2 and u (R - b0) <= c_max
    give R <= b0 + 2 c_max/delta. So kind O is empty in Case I."""
    u, R, b0, cmax, delta = (unknown(n) for n in ("u", "R", "b0", "cmax", "delta"))
    with given(u >= delta / 2, delta > 0, b0 > 0, cmax > 0, R > b0, u * (R - b0) <= cmax):
        return show(R <= b0 + 2 * cmax / delta)


@theorem
def case_one_pair_margin_is_positive():
    """If 2 W d > m_i m_j then delta = W - m_i m_j/(2d) > 0."""
    W, d = (unknown(n) for n in ("W", "d"))
    with given(W > 0, d > 0, mi > 0, mj > 0, 2 * W * d > mi * mj):
        return show(W - mi * mj / (2 * d) > 0)


@theorem
def the_case_two_limit_axis_lies_in_the_window():
    """Case II (2 W d <= m_i m_j): the limit pair Kepler axis a_W = m_i m_j/(2W) satisfies
    d <= a_W, and a_W < b0 = Sigma/W (the second half holds for every datum).  This is the axis a
    kind-O far pair must lock onto (Theorem A and Theorem V together)."""
    W, d = (unknown(n) for n in ("W", "d"))
    with given(W > 0, d > 0, mi > 0, mj > 0, mk > 0, 2 * W * d <= mi * mj):
        Sigma = mi * mj + mi * mk + mj * mk
        aW = mi * mj / (2 * W)
        return show(aW >= d) and show(aW * W < Sigma)


@theorem
def corollary_O_is_empty_in_case_I():
    """2 W d > max over pairs m_a m_b gives a positive pair margin for every far body; Theorem V
    then gives u_n >= delta/2 at every sufficiently far turn, and (U) bounds its radius. So no
    turn radii are unbounded: kind O is empty in Case I, with pair changes."""
    return (
        theorem_V_pair_virial_at_a_far_turn()
        and case_one_pair_margin_is_positive()
        and a_margin_of_the_pair_bounds_the_turn_radius_in_case_one()
        and the_margin_with_b0_and_c_min_c_max()
        and lemma_B4_trichotomy_with_pair_changes()
    )


@theorem
def the_kind_O_axis_at_a_finite_margin_is_above_its_limit():
    """In kind O, u_n > 0 with u_n -> 0 along far turns, so the far pair's Kepler axis
    a_n = mu mr/(2|E_pair,n|) = m_i m_j/(2(W - u_n)) is above the limit a_W = m_i m_j/(2W) and
    decreases to it.  The locked axis is a_W, which lies in [d, b0] iff 2 W d <= m_i m_j (Case II;
    the upper half always holds, checked in the_case_two_limit_axis_lies_in_the_window)."""
    u, W = (unknown(n) for n in ("u", "W"))
    with given(u > 0, u < W, W > 0, mi > 0, mj > 0):
        aW = mi * mj / (2 * W)
        a = mi * mj / (2 * (W - u))
        return show(a > aW)


@theorem
def the_parent_reduction():
    """M2.MARGIN_ACROSS_CHANGES (a common positive margin at every turn beyond S, across every
    nearest-pair change) holds iff sup_n R_n < infinity iff sup_t Rmax(t) < infinity (bounded
    diameter). The part left open is Q_II: is kind O empty in Case II (2 W d <= m_i m_j)?"""
    return (
        lemma_B4_trichotomy_with_pair_changes()
        and prop_B4_turn_sup_and_diameter_sup_are_bounded_together()
        and theorem_A_u_times_R_tends_to_c_k()
        and theorem_V_pair_virial_at_a_far_turn()
        and the_sharp_pinch_constant_is_104_over_441()
        and the_pointwise_sharp_sandwich()
        and the_pinch_lower_bound_is_positive()
        and the_pinch_upper_tends_to_c_max()
        and the_case_two_limit_axis_lies_in_the_window()
        and the_kind_O_axis_at_a_finite_margin_is_above_its_limit()
        and corollary_O_is_empty_in_case_I()
    )


@theorem
def is_kind_O_empty_in_case_II():
    """Open, Q_II. For an exact rational start in Case II (2 W d <= m_i m_j), no hit, NFD, is
    sup_n R_n < infinity always? The trichotomy of this file reduces M2 to exactly this question.
    It is not used by, and does not weaken, that trichotomy. No rational start is decided."""
    return sorry(
        "open Q_II: is kind O (unbounded turn radii, no final departure) empty in Case II for"
        " exact rational starts? Named, not asserted; the trichotomy does not depend on it."
    )


# Prints:
#
#     b4-m2-transfers-b3-trichotomy: trichotomy, A, V, pinch, Case I and Case II axis checked; 7
#     named steps (joins J1, J3-J7 and the open Q_II).
#
@main
def run():
    print(
        "b4-m2-transfers-b3-trichotomy: trichotomy, A, V, pinch, Case I and Case II axis checked; 7"
        " named steps (joins J1, J3-J7 and the open Q_II)."
    )
