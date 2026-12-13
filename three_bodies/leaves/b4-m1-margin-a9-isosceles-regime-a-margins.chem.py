"""Leaf b4-m1-margin-a9-isosceles-regime-a-margins (second pass): the regime-A margins of the
spatial isosceles family are exact; the M1-membership half is a single, precise H interface. The
only imports of the margin half are the c1-b4 setting and the textbook Kepler relations (joins
J2-J4).

Group m1-margin. Covers the inventory residuals m1-margin-r3 (a rational isosceles start in
regime A) and m1-margin-r6 (J_n >= j_*). Serves node M1 of LEAF_B.md outside subtree H, and the
parent what_is_left_is_open through node D. Kind: new-math.

Run:
    L=three_bodies/leaves/b4-m1-margin-a9-isosceles-regime-a-margins.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

Units of c1-b4 (read): G = 1, m1 = m2 = 1, m3 = alpha > 0, varpi = Lz > 0, E < 0,
kappa = varpi^2 |E|, c = 1 + 4 alpha, mu = 2 alpha/(2 + alpha). Bodies 1, 2 at (+-x, +-y, h),
body 3 at (0, 0, z3), zeta = z3 - h, rho^2 = r^2 + zeta^2, r = |(x, y)|. The pair energy is
H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r); the margin is u = H_b - E. Regime A is kappa > 1/4,
i.e. E < E* = -1/(4 varpi^2).

WHAT IS PROVED HERE (every algebra step checked for all cases or at exact rational points; the .md
carries the hand proof of the inequalities, and lists the joins):

  A1  the pair's relative specific angular momentum is h = 2 Lz = 2 varpi (conserved), so the
      osculating semi-latus rectum of the pair is p = h^2/2 = 2 varpi^2.
  A2  H_b + 1/(4 varpi^2) = p_r^2/4 + (varpi/(2 r) - 1/(2 varpi))^2 >= 0, so H_b >= E* everywhere.
  A3  at every state, hence at every turn, u = H_b - E >= u_* = E* - E = (4 kappa - 1)/(4 varpi^2).
  B1  the Hill quadratic E r^2 + (c/2) r - varpi^2/4 >= 0 and its root r_floor.
  B2  the pair-separation floor r_min = 2 r_floor and every gap >= r_min/2 (exact instance).
  B3  the dictionary to c1-b1 Proposition 6.1 and c1-b2's Theorem (same floor, three
      normalisations), making the j_* reconciliation of c1-b2's section 6 exact.
  C1  the Kepler J factorisation J = (kappa_pair/a)(q - d)(Q - d) = h^2 - 2 kappa_pair d +
      kappa_pair d^2/a.
  C2  at a launch through R = S the energy bound H_b <= E + 2 alpha/S, hence a <= a_hi.
  C3  q >= varpi^2 for every bound pair, so with varpi^2 > d the floor
      J_n >= j_* = (kappa_pair/a_hi)(varpi^2 - d)^2 > 0, with no eccentricity floor.
  D1  the regime-A compactness bound rho <= 2 alpha/delta_E.
  D2  at a turn reaching height >= S, delta_E <= 2 alpha/S: a launch needs delta_E small.
  D3  the level set contains a far-body turn (at the circular pair, rho = 2 alpha/delta_E) whose
      height is |zeta| = sqrt((2 alpha/delta_E)^2 - varpi^4), strictly below 2 alpha/delta_E, and
      which exists only when 2 alpha/delta_E >= varpi^2 (delta_E <= 2 alpha/varpi^2): the deep
      region is nonempty, but its turn height is below 2 alpha/delta_E, not equal to it.
  D4  at every turn |zeta| <= rho <= 2 alpha/delta_E, so delta_E <= 2 alpha/S is necessary (D2)
      but NOT sufficient for a launch: a launch through R = S needs (2 alpha/delta_E)^2 - r^2 >=
      S^2 for the pair radius r at the turn.
  D5  the family lies in the polar band Z_delta = {Theta <= delta^2} for every delta > 0
      (Theta = (1 - e^2)(jhat.N)^2), from the polar reading N_z = 0; the algebra is checked here.
  D6  the cone inequality |jhat.N| <= sin(angle(R, jhat)) is c2-m1-c2 section 6; its algebra is
      checked here.

WHAT IS NOT PROVED HERE (named `sorry`; the .md says what each stands for and why it is H's):
  S1  m1-margin-r3: EXISTENCE of a rational regime-A start that is provably in M1 with these
      margins (c1-b7). OPEN; this is H's obligation.
  S2  the negative half of part (d): no invariant circle makes the positive side nonvacuous. Not
      proved, and not implied by the integrals (compactness D1 only bounds the diameter).

JOINS MADE BY READING (no program checks them): the invariance of the symmetric locus and the
conservation of Lz (c1-b1 section 2); "turn" = far-body apocentre and "launch" = outward crossing
R = S (c1-b4 section 0); at a turn p_z = 0 so u = 2 alpha/rho (the turn relation); the polar
reading N_z = 0 (the outer motion is radial on the z axis); the dictionary of units to
c1-b1/c1-b2 (hand, .md section 4); the textbook Kepler relations E_b = -1/(2a),
p = h^2/kappa_pair, q = p/(1 + e); continuity of zeta; the contrapositive of the negative half (an
invariant circle reaching |zeta| >= S with 3 r^2 < S^2 at a crossing gives M1 orbits, .md section
5.1). No float is used in any claim.
"""

from chemlean import *

# ================================================================================================
# A. The pair spin and the energy floor.
# ================================================================================================


@theorem
def A1_pair_spin_and_relative_angular_momentum():
    """Bodies 1, 2 at (+-x, +-y, h) with velocities (+-vx, +-vy, vz); body 3 on the axis, so its z
    angular momentum is zero. The z angular momentum is Lz = (x vy - y vx) + ((-x)(-vy) - (-y)(-vx))
    = 2 (x vy - y vx), and the pair's relative specific angular momentum is
    h = (2x)(2vy) - (2y)(2vx) = 4 (x vy - y vx) = 2 Lz. So h = 2 varpi, conserved because Lz is.
    In c1-b2's convention the pair spin is (m/2)|r12 x v12| = h/2 = varpi = Lz."""
    x, y, vx, vy = (unknown(n) for n in ("x", "y", "vx", "vy"))
    body1 = x * vy - y * vx
    body2 = (-x) * (-vy) - (-y) * (-vx)
    Lz = body1 + body2
    h = (2 * x) * (2 * vy) - (2 * y) * (2 * vx)
    return show(body2 == body1) and show(Lz == 2 * (x * vy - y * vx)) and show(h == 2 * Lz)


@theorem
def A2_pair_energy_completing_the_square():
    """H_b + 1/(4 varpi^2) = p_r^2/4 + (varpi/(2 r) - 1/(2 varpi))^2. Exact identity."""
    varpi, r, p = unknown("varpi", above=0), unknown("r", above=0), unknown("p_r")
    H_b = p**2 / 4 + varpi**2 / (4 * r**2) - 1 / (2 * r)
    return show(H_b + 1 / (4 * varpi**2) == p**2 / 4 + (varpi / (2 * r) - 1 / (2 * varpi)) ** 2)


@theorem
def A3_pair_energy_floor():
    """A sum of a square and p_r^2/4 is >= 0, so H_b >= -1/(4 varpi^2) = E* at every state."""
    varpi, r, p = unknown("varpi", above=0), unknown("r", above=0), unknown("p_r")
    H_b = p**2 / 4 + varpi**2 / (4 * r**2) - 1 / (2 * r)
    return show(H_b >= -1 / (4 * varpi**2))


@theorem
def A4_turn_margin_floor():
    """With H_b >= E* and u = H_b - E, at every state u >= u_* = E* - E. In regime A, E < E*, so
    u_* > 0. The floor holds pointwise, hence at every turn; no KAM and no sum over trips."""
    E, varpi = unknown("E"), unknown("varpi", above=0)
    Estar = -1 / (4 * varpi**2)
    H_b, u = unknown("H_b"), unknown("u")
    with given(H_b >= Estar, u == H_b - E, Estar > E):
        return show(u >= Estar - E)


@theorem
def A4b_turn_margin_is_the_kappa_form():
    """u_* = E* - E = (4 kappa - 1)/(4 varpi^2) with kappa = varpi^2 (-E). So u_* > 0 iff
    kappa > 1/4, and u_* = 0 exactly at kappa = 1/4. Exact identity."""
    varpi2, e_abs = unknown("varpi2", above=0), unknown("e_abs", above=0)
    kappa = varpi2 * e_abs
    return show(-1 / (4 * varpi2) + e_abs == (4 * kappa - 1) / (4 * varpi2))


# ================================================================================================
# B. The Hill floor and the gaps.
# ================================================================================================


@theorem
def B1_hill_quadratic_from_energy():
    """rho >= r gives -2 alpha/rho >= -2 alpha/r, so E = H_b + p_z^2/(2 mu) - 2 alpha/rho >=
    varpi^2/(4 r^2) - c/(2 r) with c = 1 + 4 alpha. Multiplying by r^2 > 0, the Hill quadratic
    q(r) = E r^2 + (c/2) r - varpi^2/4 is >= 0."""
    E, c, varpi2, r = unknown("E"), unknown("c"), unknown("varpi2"), unknown("r", above=0)
    with given(varpi2 / (4 * r**2) - c / (2 * r) <= E):
        return show(E * r**2 + (c / 2) * r - varpi2 / 4 >= 0)


@theorem
def B2_hill_root_formula():
    """r_floor = 2B/(A + s) with s^2 = A^2 + 4 E B solves E r^2 + A r - B = 0 (A = c/2,
    B = varpi^2/4): times (A + s)^2 the identity is b (4 E b + A^2 - s^2) = 0."""
    E, A, b, s = (unknown(n) for n in ("E", "A", "b", "s"))
    identity = show(
        4 * E * b**2 + 2 * A * b * (A + s) - b * (A + s) ** 2 == b * (4 * E * b + A**2 - s**2)
    )
    with given(s**2 == A**2 + 4 * E * b):
        vanishes = show(b * (4 * E * b + A**2 - s**2) == 0)
    return identity and vanishes


@theorem
def B3_instance_floor_and_gaps():
    """Exact instance alpha = 1, varpi^2 = 4, E = -1, S = 21/10. Then c = 5, kappa = 4 in
    (1/4, c^2/4), delta_E = 15/16, and 2 alpha/delta_E = 32/15 (the compactness upper bound on rho,
    D1; it is NOT a turn height), and the Hill quadratic has discriminant 9/4, so r_floor = 1/2,
    the pair-separation floor is r_min = 2 r_floor = 1, and every gap (2r, rho, rho) >= r_min/2 =
    1/2. (The turn height here is below 2 alpha/delta_E and in fact below S, so this point has no
    launch; the margins below are what it exhibits.)"""
    alpha, varpi2, E, S = exact("1"), exact("4"), exact("-1"), exact("21") / 10
    c = 1 + 4 * alpha
    kappa = varpi2 * (-E)
    delta_E = -1 / (4 * varpi2) - E
    rho_ub = 2 * alpha / delta_E
    A = c / 2
    b = varpi2 / 4
    disc = A * A + 4 * E * b
    r_floor = 2 * b / (A + sqrt(disc))
    r_min = 2 * r_floor
    return (
        show(c == 5)
        and show(kappa == 4)
        and show(kappa > 1 / 4)
        and show(kappa < c * c / 4)
        and show(delta_E == 15 / 16)
        and show(rho_ub == 32 / 15)
        and show(rho_ub > S)
        and show(disc == 9 / 4)
        and show(r_floor == 1 / 2)
        and show(r_min == 1)
        and show(r_min / 2 == 1 / 2)
    )


@theorem
def B4_dictionary_three_normalisations():
    """The same floor in three normalisations, at alpha = 1, varpi^2 = 4, E = -1.
    c1-b4 (here): r_floor = 2B/(A + sqrt(A^2 + 4 E B)) with A = c/2, B = varpi^2/4.
    c1-b1 Proposition 6.1: r_- = varpi^2/(A1 + sqrt(A1^2 + 2 h~ varpi^2)) with A1 = 1 + 4/alpha_b1
    = c and h~ = 2E (its H~ is twice c1-b4's H), giving r_floor.
    c1-b2's Theorem: r_min = 2 varpi^2/(c + sqrt(c^2 + 4 E varpi^2)) = 2 r_floor.
    All three agree: 1/2, 1/2, 1, and r_min = 2 r_floor."""
    alpha, varpi2, E = exact("1"), exact("4"), exact("-1")
    c = 1 + 4 * alpha
    r_floor_b4 = varpi2 / (c + sqrt(c * c + 4 * E * varpi2))
    r_min_b2 = 2 * varpi2 / (c + sqrt(c * c + 4 * E * varpi2))
    h_tilde = 2 * E
    r_floor_b1 = varpi2 / (c + sqrt(c * c + 2 * h_tilde * varpi2))
    return (
        show(r_floor_b4 == 1 / 2)
        and show(r_floor_b1 == 1 / 2)
        and show(r_min_b2 == 1)
        and show(r_min_b2 == 2 * r_floor_b4)
    )


# ================================================================================================
# C. The launch margin J.
# ================================================================================================


@theorem
def C1_kepler_J_factorisation():
    """With q = a(1 - e), Q = a(1 + e), h^2 = kappa_pair a (1 - e^2), the osculating launch
    function J := (kappa_pair/a)(q - d)(Q - d) = h^2 - 2 kappa_pair d + kappa_pair d^2/a. Exact
    identity; J >= 0 iff the pericentre q >= d."""
    kappa, a, e, d = exact("2"), unknown("a", above=0), unknown("e"), unknown("d")
    q = a * (1 - e)
    Q = a * (1 + e)
    h2 = kappa * a * (1 - e * e)
    return show((kappa / a) * (q - d) * (Q - d) == h2 - 2 * kappa * d + kappa * d * d / a)


@theorem
def C2_launch_energy_bound():
    """At a launch through R = S the far-body height is |zeta| = S, so rho = sqrt(r^2 + S^2) >= S
    and H_b = E - p_z^2/(2 mu) + 2 alpha/rho <= E + 2 alpha/S. Exact from the launch energy."""
    e_abs, alpha, S, H_b, K, rho = (
        unknown("e_abs"),
        unknown("alpha", above=0),
        unknown("S", above=0),
        unknown("H_b"),
        unknown("K", above=0),
        unknown("rho", above=0),
    )
    with given(H_b == -e_abs - K + 2 * alpha / rho, rho >= S):
        return show(H_b <= -e_abs + 2 * alpha / S)


@theorem
def C3_a_hi_from_launch_energy():
    """The pair semi-major axis is a = -1/(2 H_b) (vis-viva). With H_b <= -e_abs + 2 alpha/S < 0,
    a <= 1/(2 (e_abs - 2 alpha/S)) = a_hi. The pair is bound exactly when S > 2 alpha/|E|."""
    e_abs, alpha, S, H_b, a = (
        unknown("e_abs"),
        unknown("alpha", above=0),
        unknown("S", above=0),
        unknown("H_b"),
        unknown("a", above=0),
    )
    with given(
        H_b <= -e_abs + 2 * alpha / S,
        H_b < 0,
        2 * H_b * a == -1,
        e_abs - 2 * alpha / S > 0,
    ):
        return show(a <= 1 / (2 * (e_abs - 2 * alpha / S)))


@theorem
def C4_q_floor_from_pair_elements():
    """q = p/(1 + e) with p = h^2/kappa_pair = 2 varpi^2 and 0 <= e <= 1 (a bound pair) gives
    q >= varpi^2. Cleared of the denominator: q (1 + e) = p."""
    varpi2, p, e, q = unknown("varpi2", above=0), unknown("p"), unknown("e"), unknown("q")
    with given(p == 2 * varpi2, q * (1 + e) == p, e >= 0, e <= 1):
        return show(q >= varpi2)


@theorem
def C5_J_floor_from_q_and_a_hi():
    """With q >= varpi^2, Q >= q, varpi^2 > d and a <= a_hi, both factors of J = (2/a)(q - d)(Q - d)
    exceed (varpi^2 - d) > 0, so J >= j_* = (2/a_hi)(varpi^2 - d)^2 > 0. No eccentricity floor is
    used: only e <= 1, which a bound pair satisfies."""
    varpi2, d, a, a_hi, q, Q = (
        unknown("varpi2"),
        unknown("d"),
        unknown("a", above=0),
        unknown("a_hi"),
        unknown("q"),
        unknown("Q"),
    )
    with given(q >= varpi2, q <= Q, varpi2 > d, a_hi >= a, a_hi > 0):
        return show((2 / a) * (q - d) * (Q - d) >= (2 / a_hi) * (varpi2 - d) ** 2)


@theorem
def C6_instance_j_star():
    """At the exact instance (alpha = 1, varpi^2 = 4, E = -1, S = 21/10, d = 1): a_hi = 21/2,
    p = 2 varpi^2 = 8 <= a_hi, and j_* = (2/a_hi)(varpi^2 - d)^2 = 12/7 > 0."""
    alpha, varpi2, E, S, d = exact("1"), exact("4"), exact("-1"), exact("21") / 10, exact("1")
    a_hi = 1 / (2 * ((-E) - 2 * alpha / S))
    p = 2 * varpi2
    j_star = (2 / a_hi) * (varpi2 - d) ** 2
    return (
        show(a_hi == 21 / 2)
        and show(p == 8)
        and show(p <= a_hi)
        and show(j_star == 12 / 7)
        and show(j_star > 0)
    )


# ================================================================================================
# D. Compactness, the launch necessity, the deep turn, and the polar band.
# ================================================================================================


@theorem
def D1_regime_A_compactness_bound():
    """Regime A: u = H_b - E >= delta_E > 0. From E = H_b + K - 2 alpha/rho with K >= 0 we get
    2 alpha/rho = H_b - E + K >= delta_E, so rho <= 2 alpha/delta_E. The level set is compact and
    every orbit is bounded for all time; in particular |zeta| <= 2 alpha/delta_E."""
    H_b, E, K, rho, alpha, delta_E = (
        unknown("H_b"),
        unknown("E"),
        unknown("K", above=0),
        unknown("rho", above=0),
        unknown("alpha", above=0),
        unknown("delta_E", above=0),
    )
    with given(H_b + K - 2 * alpha / rho == E, K >= 0, H_b - E >= delta_E, delta_E > 0):
        return show(rho <= 2 * alpha / delta_E)


@theorem
def D2_turn_height_necessity():
    """At a turn p_z = 0, so u = 2 alpha/rho. If the turn height reaches |zeta| >= S then
    rho >= |zeta| >= S, so u = 2 alpha/rho <= 2 alpha/S, and with u >= delta_E this forces
    delta_E <= 2 alpha/S. So a family orbit can launch through R = S only if E* - E is at most
    2 alpha/S: M1 lives in a thin shell near E*."""
    alpha, u, rho, S, delta_E = (
        unknown("alpha", above=0),
        unknown("u"),
        unknown("rho", above=0),
        unknown("S", above=0),
        unknown("delta_E", above=0),
    )
    with given(u == 2 * alpha / rho, rho >= S, u >= delta_E):
        return show(delta_E <= 2 * alpha / S)


@theorem
def D3_deep_turn_is_a_level_state():
    """At the circular pair (p_r = 0, r = varpi^2) a far-body turn (p_z = 0) has
    H_b = -1/(4 varpi^2) = E*, so H = E* - 2 alpha/rho; the level H = E forces rho =
    2 alpha/delta_E. With rho^2 = r^2 + zeta^2 the turn HEIGHT is |zeta| =
    sqrt((2 alpha/delta_E)^2 - varpi^4), strictly below 2 alpha/delta_E, and the turn
    exists only when 2 alpha/delta_E >= varpi^2 (delta_E <= 2 alpha/varpi^2). So the level set
    does contain a deep turn, but its height is sqrt((2 alpha/delta_E)^2 - varpi^4), NOT
    2 alpha/delta_E: the first pass dropped the r^2 = varpi^4 term of rho^2."""
    varpi2, alpha, delta_E = (
        unknown("varpi2", above=0),
        unknown("alpha", above=0),
        unknown("delta_E", above=0),
    )
    r = varpi2
    H_b = varpi2 / (4 * r**2) - 1 / (2 * r)
    rho = 2 * alpha / delta_E
    zeta2 = rho**2 - r**2
    E = H_b - 2 * alpha / rho
    return (
        show(H_b == -1 / (4 * varpi2))
        and show(-1 / (4 * varpi2) - delta_E == E)
        and show(zeta2 == rho**2 - r**2)
        and show(zeta2 < rho**2)
    )


@theorem
def D4_turn_height_bound():
    """At every turn u = 2 alpha/rho and rho = sqrt(r^2 + zeta^2) >= |zeta|, so |zeta| <= rho =
    2 alpha/u <= 2 alpha/delta_E: the turn height is at most 2 alpha/delta_E, with equality only in
    the collision limit r = 0 (excluded). A launch through R = S (|zeta| = S) therefore needs
    (2 alpha/delta_E)^2 - r^2 >= S^2 for the pair radius r at the turn, NOT merely delta_E <=
    2 alpha/S. So delta_E <= 2 alpha/S is necessary (D2) but not sufficient."""
    alpha, delta_E, rho, r, zeta = (
        unknown("alpha", above=0),
        unknown("delta_E", above=0),
        unknown("rho", above=0),
        unknown("r", above=0),
        unknown("zeta"),
    )
    with given(2 * alpha / rho >= delta_E, rho * rho == r * r + zeta * zeta):
        return show(zeta * zeta <= (2 * alpha / delta_E) ** 2)


@theorem
def D5_family_lies_in_the_polar_band():
    """In the family the pair spin axis is the z axis and the third body moves on it, so the outer
    relative motion is radial along z and its osculating angular momentum vanishes; in the polar
    limit N_z = 0. Hence Theta = (1 - e^2)(jhat.N)^2 = (1 - e^2) N_z^2 = 0 <= delta^2 for every
    delta > 0: the family lies in the polar band Z_delta. The reduction N_z = 0 is a reading; the
    algebra is checked here."""
    e2, nz, delta2 = unknown("e2"), unknown("nz"), unknown("delta2")
    with given(nz == 0, delta2 >= 0):
        return show((1 - e2) * nz**2 <= delta2)


@theorem
def D6_cone_inequality():
    """Cone inequality (c2-m1-c2 section 6): if Rhat is the unit outer position and N the unit
    outer orbit normal (N.Rhat = 0), write Rhat = (0, 0, 1), N = (nx, ny, 0), jhat = (jx, jy, jz)
    with |jhat| = 1. Then (jhat.N)^2 = (jx nx + jy ny)^2 <= jx^2 + jy^2 = 1 - jz^2, which is
    1 - (jhat.Rhat)^2, i.e. |jhat.N| <= sin(angle(R, jhat))."""
    jx, jy, jz, nx, ny = (unknown(n) for n in ("jx", "jy", "jz", "nx", "ny"))
    with given(jx * jx + jy * jy + jz * jz == 1, nx * nx + ny * ny == 1):
        return show((jx * nx + jy * ny) ** 2 <= 1 - jz * jz)


@theorem
def D7_confined_orbit_never_launches():
    """An orbit confined to |zeta| <= Z_T with Z_T < S never crosses |zeta| = S, so it has no
    launch through R = S. This is the only circle route ruled out here; the b4/b5 collar near the
    Euler orbit dD has a float Z_T = 4/5 < 12 = S_0 (evidence only)."""
    zeta, Z_T, S = unknown("zeta"), unknown("Z_T"), unknown("S")
    with given(zeta <= Z_T, Z_T < S):
        no_launch = show(zeta < S)
    return no_launch and show(exact("4") / 5 < 12)


# ================================================================================================
# Not proved here. Each names a precise open or quoted input; both are H's obligation.
# ================================================================================================


@theorem
def S1_exists_a_rational_regime_A_M1_start():
    """m1-margin-r3. OPEN. Existence of a rational start of the spatial isosceles family, regime A
    (kappa > 1/4), that is provably in M1 (infinitely many outward crossings of R = S >= S_0 with
    the pair {1,2}) and carries the margins u_* = E* - E and j_* = (kappa_pair/a_hi)(varpi^2 - d)^2.
    No rational start is exhibited and none is excluded. This is c1-b7; H owns it."""
    return sorry("existence of a rational regime-A M1 start (c1-b7), open; H owns it")


@theorem
def S2_no_invariant_circle_makes_the_positive_side_nonvacuous():
    """The negative half of part (d). NOT proved, and not implied by the integrals: in regime A the
    level set is compact (D1), so an invariant circle is not needed for boundedness, and a circle
    whose saturation reaches |zeta| >= S with r < S/sqrt 3 at the crossing would give M1 orbits
    (its orbits are quasi-periodic, so they return to the deep set infinitely often). Nothing in
    E, varpi, alpha, d forbids such a circle; only the near-Euler collar (D7) is excluded, because
    it stays below S. So neither disjunct of part (d) is decided here."""
    return sorry(
        "no invariant circle makes the positive side nonvacuous; open, not implied by D1/D7"
    )


# Prints:
#
#     b4-m1-margin-a9 (second pass): the regime-A margins are exact (24
#     theorems); the M1-membership half is the H interface (S1) and the negative half is open (S2);
#     --sorries lists exactly those two.
@main
def run():
    print(
        "b4-m1-margin-a9 (second pass): the regime-A margins are exact (24 "
        "theorems); the M1-membership half is the H interface (S1) and the negative half is open "
        "(S2); --sorries lists exactly those two."
    )
