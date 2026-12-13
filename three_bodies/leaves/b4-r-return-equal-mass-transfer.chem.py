from chemlean import *

# Leaf b4-r-return-equal-mass-transfer  (node R, residual r6: note-179 FL-eq).
#
# This program checks only SCALAR / ARITHMETIC identities used in the leaf of the same name.
# The analytic layers (FL-eq from note 179 sections 3-4, SP from note 132 section 1, G131 from
# note 131 section 1) and the quoted number-theory theorems are hand arguments in the .md and are
# named sorries below.
#
# JOINS BY READING (no program here checks them; the .md lists them in full):
#   J1. Note 127 formula (1) at a point (the residue source). Read, not re-derived. Sibling leaf
#       r2-g6-r-note179-sec3-4-constant-point-powers J1.
#   J2. The excess-one terms at the constant point (note 177 section 3 parity/bookkeeping). Read.
#   J3. Hasse, Frobenius on torsion, Chebotarev (Sutherland 18.783/18.786/18.785). Statements
#       read, proofs unread. Sibling leaf r2-g6-r-note179-sec1-2-two-residues J2.
#   J4. The reduction "works at every degree-one prime outside a finite set" (note 124 gives only
#       infinitely many). Sibling leaf r2-g6-r-note179-sec1-2-two-residues J6.
#   J5. FL-eq (the equal-mass first-leg interface): note 179 sections 3-4 + notes 125, 126, 128,
#       177. Audited proved-conditional in the sibling sec3-4 leaf (J1-J5 there).
#   J6. SP: spin slack and margins on a one-sided infinite leg (note 132 section 1 / note 41).
#   J7. G131: a strict clock gap bounds the turn radius (note 131 section 1), resting on the
#       safety result of note 122 sections 3-4.
# Sources read for this leaf: notes 122, 123, 125, 128, 131, 132, 177, 178, 179 (this worktree).
# Float runs: none. Every identity below is exact integer / rational arithmetic.


# ---------------------------------------------------------------------------
# 1. Equal inner masses: the odd moments vanish, the even ones are m 2^-l.
#    (This is why note 179 needs no division by m1 - m2; equation (1) of 177 survives.)
# ---------------------------------------------------------------------------


@theorem
def odd_moments_vanish_for_equal_masses():
    """M_l = m1 b1^l + m2 b2^l with b1 = m2/m, b2 = -m1/m and m1 = m2 = mu equals
    mu (1/2)^l + mu (-1/2)^l, which is 0 for odd l and mu 2^(1-l) for even l. Checked l = 1..59."""
    mu = 3  # the identity is homogeneous of degree one in mu; a rational test value suffices.
    return all(
        mu * exact("1/2") ** ell + mu * exact("-1/2") ** ell
        == (0 if ell % 2 else mu * 2 ** (1 - ell))
        for ell in range(1, 60)
    )


@theorem
def even_moment_generic_mass_factor():
    """With A1 = -m2/m, A2 = m1/m (the convention of note 179 section 3), M_l = m1 A1^l + m2 A2^l
    satisfies M_3 m^2 = m1 m2 (m1 - m2) and M_5 m^4 = m1 m2 (m1 - m2)(m1^2 + m2^2): every odd
    moment carries the factor m1 - m2 that notes 132 and 178 divide by. Exact rational identity."""
    m1, m2, m = [unknown(n) for n in ("m1", "m2", "m")]
    with given(m1 > 0, m2 > 0, m == m1 + m2, m > 0):
        M3 = m1 * (-m2 / m) ** 3 + m2 * (m1 / m) ** 3
        M5 = m1 * (-m2 / m) ** 5 + m2 * (m1 / m) ** 5
        return show(M3 * m**2 == m1 * m2 * (m1 - m2)) and show(
            M5 * m**4 == m1 * m2 * (m1 - m2) * (m1**2 + m2**2)
        )


# ---------------------------------------------------------------------------
# 2. The reduction and the ODE of note 127 / 179 section 1-2.
# ---------------------------------------------------------------------------


@theorem
def binomial_reduction_matches_note127():
    """For d = (p-1)/2 and 0 <= j <= d < p: binom(d,j) = (-1)^j binom(2j,j) / 4^j mod p.
    Checked for primes p = 1 mod 4 up to 149."""
    from math import comb

    primes = [p for p in range(5, 150) if p % 4 == 1 and all(p % q for q in range(2, p))]

    def binom_red(p, j):
        return ((-1) ** j * comb(2 * j, j) * pow(4, -j, p)) % p

    return all(
        comb((p - 1) // 2, j) % p == binom_red(p, j)
        for p in primes
        for j in range(0, (p - 1) // 2 + 1)
    )


@theorem
def F_satisfies_the_ODE_recurrence_mod_p():
    """f_k = binom(d,k)^2, d = (p-1)/2. The y^k coefficient of y(1-y)F'' + (1-2y)F' - F/4 is
    4(k+1)^2 f_{k+1} - (2k+1)^2 f_k up to the invertible factor 1/4, and it is 0 mod p because
    f_{k+1}/f_k = ((d-k)/(k+1))^2 and d - k = -(k+1/2) mod p. Checked for primes p = 1 mod 4
    up to 149 and all k = 0..d."""
    from math import comb

    primes = [p for p in range(5, 150) if p % 4 == 1 and all(p % q for q in range(2, p))]

    def coeff(p, k):
        d = (p - 1) // 2
        fk = comb(d, k) ** 2
        fk1 = comb(d, k + 1) ** 2 if k + 1 <= d else 0
        return 4 * (k + 1) ** 2 * fk1 - (2 * k + 1) ** 2 * fk

    return all(coeff(p, k) % p == 0 for p in primes for k in range(0, (p - 3) // 2 + 1))


@theorem
def moment_at_p_minus_one_is_m():
    """Fermat: for equal masses b_i = +-1/2, so M_(p-1) = mu(2^-(p-1) + 2^-(p-1)) = m 2^-(p-1)
    = m mod p since 2^-(p-1) = 1 mod p. Checked for every prime p = 1 mod 4 up to 149."""
    primes = [p for p in range(5, 150) if p % 4 == 1 and all(p % q for q in range(2, p))]
    return all(2 * pow(2, p - 1, p) % p == 2 % p and pow(2, p - 1, p) == 1 for p in primes)


@theorem
def M_p_minus_2_is_odd_hence_zero():
    """M_(p-2) with p odd is odd (p-2 is odd), hence zero for equal masses. Checked p = 5..101."""
    mu = 3
    return all(
        mu * exact("1/2") ** (p - 2) + mu * exact("-1/2") ** (p - 2) == 0 for p in range(5, 102, 2)
    )


# ---------------------------------------------------------------------------
# 3. Separation of the powers: the six germs X(sigma T)^k are independent.
# ---------------------------------------------------------------------------


@theorem
def six_germ_determinant_is_nonzero_mod_p_above_29():
    """Rows j = 1..6, columns (sigma,k) for sigma = +-1, k = 2,3,4; entry
    sigma^j (-1)^j prod_{l<j} (k+3l). The determinant is 276406566912000 = 2^18 3^7 5^3 7 19 29,
    nonzero modulo every prime p > 29. So the six germs used by note 179 section 4 are independent
    for all sufficiently large primes, with no appeal to the singularity argument."""
    from fractions import Fraction
    from math import prod

    cols = [(s, k) for s in (1, -1) for k in (2, 3, 4)]

    def entry(j, s, k):
        return (s**j) * ((-1) ** j) * prod(k + 3 * ell for ell in range(j))

    A = [[entry(j, s, k) for (s, k) in cols] for j in range(1, 7)]
    n = len(A)
    d = Fraction(1)
    M = [[Fraction(x) for x in row] for row in A]
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None:
            return show(1 == 0)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n):
                M[r][c] -= f * M[i][c]
    val = int(d)
    return show(val == 276406566912000)


# ---------------------------------------------------------------------------
# 4. The descent from rational to bounded-degree algebraic input (leaf section 5).
#    Only the exponent bookkeeping is arithmetic; the norm argument is hand.
# ---------------------------------------------------------------------------


@theorem
def descent_height_exponent_is_linear_in_degree():
    """Sub-lemma A. Admissible algebraic coordinates lie in one field F, [F:Q] <= D', with all
    conjugates and one clearing denominator a <= R^B. For a fixed nonzero polynomial P of degree l
    the cleared norm argument gives |P(alpha)| >= R^(-C0 l) with C0 = 2 B D'. Here we check that
    the exponent (D'-1)(B+B) + B never exceeds 2 B D' for B > 0, D' >= 1: the poor form is
    2B(D'-1)+B = 2BD' - B <= 2BD'."""
    B, Dp = [unknown(n) for n in ("B", "Dp")]
    with given(B > 0, Dp >= 1):
        return show((Dp - 1) * (B + B) + B <= 2 * B * Dp)


@theorem
def conjugate_factor_at_most_two_powers_of_R():
    """With X = R^B >= 1 (B > 0, R >= 1) the clearing factor 1 + R^B = 1 + X is at most 2X = 2 R^B,
    so a^l |P|_1 prod |sigma alpha|^l <= (R^B (1+R^B))^l |P|_1 <= (2 R^(2B))^l |P|_1."""
    X = unknown("X", above=0)
    with given(X >= 1):
        return show(1 + X <= 2 * X)


# ---------------------------------------------------------------------------
# 5. Eccentricity / launch identities carried in the transfer (notes 132, 178).
# ---------------------------------------------------------------------------


@theorem
def inner_eccentricity_vector_in_launch_variables():
    """m (u x (q x u)/m - q/r) = (A - m) q/r - C0 with A = r(u.u + 1)/2, C0 = (1-u.u) q/2 + D u,
    D = q.u (note 132 section 1). Componentwise identity, lambda = 1."""
    r, uu, D, m, qi, ui = [unknown(n) for n in ("r", "uu", "D", "m", "qi", "ui")]
    A = r * (uu + 1) / 2
    C0 = (1 - uu) * qi / 2 + D * ui
    with given(r > 0):
        lhs = uu * qi - D * ui - m * qi / r
        rhs = (A - m) * qi / r - C0
        return show(lhs == rhs)


@theorem
def norm_squared_of_C0_is_r_minus_A_squared_plus_D_squared():
    """|C0|^2 = (r-A)^2 + D^2 when q.q = r^2, D = q.u, A = r(u.u+1)/2 (note 132 section 1)."""
    r, uu, D = [unknown(n) for n in ("r", "uu", "D")]
    A = r * (uu + 1) / 2
    c0sq = ((1 - uu) / 2) ** 2 * r**2 + 2 * ((1 - uu) / 2) * D * D + D**2 * uu
    return show(c0sq == (r - A) ** 2 + D**2)


@theorem
def h_plus_h_minus_is_a_quarter_of_the_eccentricity_square():
    """h_s = (r - A - s i D)/2 for s = +-1: h_+ h_- = ((r-A)^2 + D^2)/4 (the eccentricity floor)."""
    x, D, i2 = [unknown(n) for n in ("x", "D", "i2")]
    with given(i2 == -1):
        return show((x**2 - i2 * D**2) / 4 == (x**2 + D**2) / 4)


@theorem
def cauchy_schwarz_for_the_unit_axis_e():
    """e.e = 1 gives z.z - (e.z)^2 = |e x z|^2 >= 0, i.e. w^2 <= z^2 (note 179 section 5, R2)."""
    e1, e2, e3, z1, z2, z3 = [unknown(n) for n in ("e1", "e2", "e3", "z1", "z2", "z3")]
    with given(e1**2 + e2**2 + e3**2 == 1):
        w = e1 * z1 + e2 * z2 + e3 * z3
        zz = z1**2 + z2**2 + z3**2
        cross = (e2 * z3 - e3 * z2) ** 2 + (e3 * z1 - e1 * z3) ** 2 + (e1 * z2 - e2 * z1) ** 2
        return show(zz - w**2 == cross)


@theorem
def four_K_minus_m_is_a_positive_constant():
    """K = m + c is the total mass (note 122 section 1), so 4K - m = 3m + 4c > 0: no reciprocal of
    4K - m is adjoined, and S(+-1) = 3/4 cannot meet m S = 3K xi^2."""
    m, c = [unknown(n) for n in ("m", "c")]
    with given(m > 0, c > 0):
        K = m + c
        return show(4 * K - m == 3 * m + 4 * c) and show(4 * K - m > 0)


@theorem
def S_at_plus_minus_one_cannot_meet_the_radial_equation():
    """Equation (3) of note 179 at xi^2 = 1 reads (3/4) m = 3K, i.e. m = 4K > m + c: impossible."""
    m, c = [unknown(n) for n in ("m", "c")]
    with given(m > 0, c > 0):
        return show(m * (3 / 4) - 3 * (m + c) < 0)


@theorem
def three_K_minus_w_squared_is_at_least_K_over_two():
    """On the real failure sequence z^2 -> 2K, so z^2 <= 5K/2 eventually; with w^2 <= z^2 this
    gives 3K - w^2 >= K/2 (note 179 section 5, repaired)."""
    K, w2, z2 = [unknown(n) for n in ("K", "w2", "z2")]
    with given(K > 0, w2 <= z2, z2 <= 5 * K / 2):
        return show(3 * K - w2 >= K / 2)


# ---------------------------------------------------------------------------
# 6. Comparison exponents (note 132 section 3; note 178 six components).
# ---------------------------------------------------------------------------


@theorem
def comparison_exponents_planar_and_spatial():
    """The clock changes by O_p(R^(1-C)) and the drift allowance is at least c0 R^(-(p-2)/2).
    Planar (four components, note 132 section 3) needs C > p+3; spatial (six, note 178) needs
    C > p+4. Checked p = 5..400 with C = p+3 and C = p+4 respectively: 1 - C < -(p-2)/2 for
    C = p+3 already, and the scaled-velocity error O(R^(1-C/2)) < R^(-(p-2)/2) needs C > p."""
    planar = all(1 - (p + 3) < -(p - 2) / 2 for p in range(5, 401))
    spatial = all(1 - (p + 4) < -(p - 2) / 2 for p in range(5, 401))
    scaled = all(1 - (p + 4) / 2 < -(p - 2) / 2 for p in range(5, 401))
    return show(planar) and show(spatial) and show(scaled)


# ---------------------------------------------------------------------------
# 7. What is NOT shown here: the analytic layers and the quoted theorems (named sorries).
# ---------------------------------------------------------------------------


@theorem
def residue_127_at_a_point():
    """J1. Formula (1) of note 127 at a point with xi != 0 (the residue source), and the reduction
    at every degree-one prime (sibling J6). Read, not re-derived."""
    return sorry(
        "Note 127 formula (1) at a point; notes 124/179 reduction at every degree-one prime "
        "(sibling leaf r2-g6-r-note179-sec1-2-two-residues J4, J6)."
    )


@theorem
def excess_one_terms_vanish_at_the_constant_point():
    """J2. At order 2p+3 the excess-one terms vanish for every direction: a single shifted tide
    l = p-1, the outer bracket of two static tides, and Z_2 with a tide are all excluded by the
    177 section 3 parity/bookkeeping argument. Read, not re-derived."""
    return sorry(
        "Note 177 section 3 parity argument; note 179 section 2 (equal masses, any direction)."
    )


@theorem
def hasse_torsion_and_chebotarev():
    """J3. Hasse bound |a| <= 2 sqrt p; Frobenius on E[l] has trace a and determinant N(p) mod l;
    Chebotarev density. Statements read (Sutherland 18.783 thm 8.3, 18.786 cor 22.2, 18.785
    thm 28.9), proofs unread."""
    return sorry("Sutherland lecture-note theorems; statements read, proofs unread.")


@theorem
def first_leg_interface_for_equal_inner_masses():
    """J5 = FL-eq. Fix positive rationals m1 = m2 and c, B > 0, D' >= 1, eta > 0, a comparison
    floor d and spin slack. There are p and R0 such that every admissible state at normalized
    radius R >= R0 (coordinates in one real field of degree <= D', conjugates and denominators
    <= R^B, spin slack, velocity box, (r-A)^2 + D^2 >= eta, exact normalized energy) has
    |F_<(p+1)| > 2 error_p (note 122 (4)). From note 179 sections 3-4 (equal masses, any
    direction), notes 125/126/128/177, plus J1-J4 above."""
    return sorry(
        "Note 179 sections 1-4 (audited proved-conditional in the sibling "
        "r2-g6-r-note179-sec3-4-constant-point-powers leaf) joined to notes 125, 126 (section 4 "
        "with fixed eta), 128 and 177."
    )


@theorem
def spin_slack_and_margins_persist_on_a_one_sided_infinite_leg():
    """J6 = SP. Note 132 section 1 (compactness): on a zero-speed departure the inner spin stays
    bounded away from zero, the floor and margins persist, and a smaller fixed rational comparison
    floor works. Hand argument; r2 sub-lemma S1."""
    return sorry(
        "Note 132 section 1 compactness argument for a one-sided infinite leg (note 41 tail); "
        "r2-hypotheses-at-later-crossings S1."
    )


@theorem
def clock_gap_bounds_the_turn_radius():
    """J7 = G131. Note 131 section 1: a strictly positive clock gap g gives a permanent fast escape
    or a turn at normalized radius at most 6K/g, via |J_p| <= 6K/R on the ascent, using the safety
    result of note 122 sections 3-4. Hand argument."""
    return sorry("Note 131 section 1, read; rests on the safety result of note 122 sections 3-4.")


@theorem
def descent_from_rational_to_bounded_degree_algebraic_input():
    """Sub-lemma A (leaf section 6): FL-eq for admissible states with bounded-degree algebraic
    coordinates follows from the same descent as for rational states, because note 125 uses the
    input arithmetic only through the lower bound (4) (proved here, exponent C0 = 2 B D')."""
    return show(descent_height_exponent_is_linear_in_degree()) and show(
        conjugate_factor_at_most_two_powers_of_R()
    )


@theorem
def theorem_T_transfer_for_equal_inner_masses_on_a_zero_speed_departure():
    """Theorem T of the leaf. Given FL-eq, SP and G131, for every H, D there are C, R0 with the
    six-component record X(R) of note 178 at distance > R^(-C) from every real algebraic six-tuple
    of degree <= D and height <= R^H, at every integer R >= R0 of a zero-speed departure with
    equal tail masses and e_inf > 0. Planar records use the four-component form with C > p+3;
    spatial records use C > p+4 (checked above). Proof: leaf section 7."""
    return (
        first_leg_interface_for_equal_inner_masses()
        and spin_slack_and_margins_persist_on_a_one_sided_infinite_leg()
        and clock_gap_bounds_the_turn_radius()
    )
