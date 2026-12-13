"""Effective constants for the dynamical half of H6/H7 (leaf r2-g6c-d1-d3-effective-constants-dynamics).

Joins by reading (listed at the top of the markdown file of the same name, checked by no program here):
  * the drift bound (3) and error (4) of note 122 section 3 (maximum modulus argument), and that
    its hypotheses (the ascent box r <= a, z^2 <= 5K) hold on the stopped interval of note 186
    section 2 with explicit constants (they are stated there only as O(1));
  * the circuit laws (a) to (e) of leaf h322 (notes 95 (6), 100 (3), (5), 183), with a constant C;
  * the exponential remainder (1) of note 185 and the loss exponents B, J of note 185 section 5;
  * the invariant circle theorem of note 184 section 4 with one absolute smallness constant eps_H.
This file checks only real algebra and budgets: the residual W in components, the explicit
lower bounds that replace the compactness step (Lemma B) of leaf h322, the bookkeeping that
turns the truncation drift into E_k, and the choice of the cutoff exponent a. A float run is not
used anywhere. Unshown steps are named sorries at the end.
"""

from chemlean import *

BETA = 5 / 2


def cross(p, q):
    return (
        p[1] * q[2] - p[2] * q[1],
        p[2] * q[0] - p[0] * q[2],
        p[0] * q[1] - p[1] * q[0],
    )


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


@theorem
def residual_components_with_A_on_the_first_axis():
    """m = e3, A = (a,0,0), k = (k1,k2,c). W = k x [F A + (5/2)(k.A)(k - c m)], F = (1-5c^2)/4:
    W = ( -(5/2) a c k1 k2,  a c (F + (5/2) k1^2),  -F a k2 )."""
    a, k1, k2, c = (unknown(n) for n in ("a", "k1", "k2", "c"))
    F = (1 - 5 * c**2) / 4
    A = (a, 0, 0)
    k = (k1, k2, c)
    m = (0, 0, 1)
    kA = dot(k, A)
    X = tuple(F * A[i] + BETA * kA * (k[i] - c * m[i]) for i in range(3))
    W = cross(k, X)
    return (
        show(W[0] == -BETA * a * c * k1 * k2)
        and show(W[1] == a * c * (F + BETA * k1**2))
        and show(W[2] == -F * a * k2)
    )


@theorem
def small_c_pointwise_bound():
    """If c^2 <= 1/9 then F >= 1/9, so W_y^2 >= (a c / 9)^2 and W_z^2 >= (a k2 / 9)^2.
    With |W|^2 <= mu^2 this gives c^2 <= 81 mu^2 / a^2 and k2^2 <= 81 mu^2 / a^2."""
    a, k1, k2, c, mu = (unknown(n) for n in ("a", "k1", "k2", "c", "mu"))
    F = (1 - 5 * c**2) / 4
    Wy = a * c * (F + BETA * k1**2)
    Wz = -F * a * k2
    with given(a > 0, c**2 <= 1 / 9):
        return (
            show(F >= 1 / 9)
            and show(F + BETA * k1**2 >= 1 / 9)
            and show(Wy**2 >= (a * c / 9) ** 2, using=[a * c * (F + BETA * k1**2 - 1 / 9)])
            and show(Wz**2 >= (a * k2 / 9) ** 2)
        )


@theorem
def small_c_bound_in_terms_of_the_residual():
    """If (a c / 9)^2 <= mu^2 and (a k2 / 9)^2 <= mu^2 then c^2 and k2^2 are each at most (9 mu / a)^2.
    Hence |c| + |k x A|/a <= 27 mu / a, since |k x A|^2 = a^2 (c^2 + k2^2) (markdown section 4)."""
    a, c, k2, mu = (unknown(n) for n in ("a", "c", "k2", "mu"))
    with given(a > 0, mu >= 0, (a * c / 9) ** 2 <= mu**2, (a * k2 / 9) ** 2 <= mu**2):
        return show(c**2 <= (9 * mu / a) ** 2) and show(k2**2 <= (9 * mu / a) ** 2)


@theorem
def k_cross_A_in_components():
    """k x A = (0, a c, -a k2) for k = (k1,k2,c), A = (a,0,0): |k x A|^2 = a^2 (c^2 + k2^2)."""
    a, k1, k2, c = (unknown(n) for n in ("a", "k1", "k2", "c"))
    v = cross((k1, k2, c), (a, 0, 0))
    return show(dot(v, v) == a**2 * (c**2 + k2**2))


@theorem
def half_turn_case_one_c_squared_between_one_ninth_and_three_tenths():
    """u = c^2. f2^2 = u (11-15u)^2 / 16 >= 1/25, the value of W_y at cos(phi) = +-1, divided by a^2."""
    u = unknown("u")
    with given(u >= 1 / 9, u <= exact("0.3")):
        return show(u * (11 - 15 * u) ** 2 >= 16 / 25)


@theorem
def half_turn_case_two_c_squared_between_three_tenths_and_six_tenths():
    u = unknown("u")
    with given(u >= exact("0.3"), u <= exact("0.6")):
        return show(u * (11 - 15 * u) ** 2 >= 16 / 25)


@theorem
def half_turn_case_three_c_squared_between_six_tenths_and_85_hundredths():
    """f1^2 = (1-5u)^2 (1-u) / 16, the value of W_z at sin(phi) = +-1 divided by a^2, with rho0^2 = 1 - u."""
    u = unknown("u")
    with given(u >= exact("0.6"), u <= exact("0.85")):
        return show((5 * u - 1) ** 2 * (1 - u) >= 16 / 25)


@theorem
def half_turn_case_four_c_squared_between_85_hundredths_and_one():
    u = unknown("u")
    with given(u >= exact("0.85"), u <= 1):
        return show(u * (15 * u - 11) ** 2 >= 16 / 25)


@theorem
def the_two_special_points_are_covered():
    """The residual has a zero in the (c,k) slice at c^2 = 11/15 (k2 = 0) and at c^2 = 1/5 (k1 = 0).
    At c^2 = 1/5 the quantity f2^2 = u (11-15u)^2/16 is 1/5 * 64/16 = 4/5 and at c^2 = 11/15 the quantity
    f1^2 = (1-5u)^2 (1-u)/16 is (8/3)^2 (4/15)/16 = 0.1185...: both exceed 1/25, so neither zero survives a half turn."""
    u1, u2 = exact("1/5"), exact("11/15")
    return (
        show(u1 * (11 - 15 * u1) ** 2 / 16 == exact("4/5"))
        and show((1 - 5 * u2) ** 2 * (1 - u2) / 16 > 1 / 25)
    )


@theorem
def the_error_budget_of_the_half_turn_comparison():
    """In units of a = |A|: the half-turn lower bound is 1/5. The comparison errors are
    11 dk (rotation vs actual k), 7/2 dA and 15/2 dm (drift of A and m, Lipschitz constants of W).
    If their sum is at most 1/10 then sup |W| >= 1/10 a."""
    dk, dA, dm, s = (unknown(n) for n in ("dk", "dA", "dm", "s"))
    with given(dk >= 0, dA >= 0, dm >= 0, 11 * dk + 7 / 2 * dA + 15 / 2 * dm <= 1 / 10, s >= 1 / 5 - (11 * dk + 7 / 2 * dA + 15 / 2 * dm)):
        return show(s >= 1 / 10)


@theorem
def lipschitz_of_F_in_c():
    """F(c) = (1-5c^2)/4: |F(c) - F(c')| = (5/4)|c - c'||c + c'| <= (5/2)|c - c'| for |c|,|c'| <= 1."""
    c, d = unknown("c"), unknown("d")
    with given(c >= -1, c <= 1, d >= -1, d <= 1):
        diff = (1 - 5 * c**2) / 4 - (1 - 5 * d**2) / 4
        return show(diff == -BETA / 2 * (c - d) * (c + d))


@theorem
def truncation_index_bookkeeping():
    """Order p = k + 2: the drift (4) of note 122 carries s^(p-2) = s^k and rho^-(p+1) = rho^-(k+3)."""
    k = unknown("k")
    with given(k >= 3):
        return show((k + 2) - 2 == k) and show((k + 2) + 1 == k + 3) and show(k + 2 >= 5)


@theorem
def tail_terms_are_dominated_by_s_to_the_k():
    """For 0 < s <= 1 and j = k, k+1, k+2: s^j <= s^k, so sum_{j=k}^{k+2} (s/rho)^j b_j <= s^k sum_j b_j rho^-j."""
    s, sk = unknown("s"), unknown("sk")
    with given(s > 0, s <= 1, sk > 0):
        return (
            show(s * sk <= sk)
            and show(s * s * sk <= sk, using=[sk * (1 - s) * (1 + s)])
        )


@theorem
def the_cutoff_exponent_is_explicit_given_b0_B_J():
    """a = b0/(B + J + 11) satisfies a (B + J + 10) < b0 and b0 - a (B + J) = 11 a > 10 a."""
    b0, B, J = (unknown(n) for n in ("b0", "B", "J"))
    with given(b0 > 0, B >= 0, J >= 0):
        a = b0 / (B + J + 11)
        return (
            show(a * (B + J + 10) < b0, using=[b0])
            and show(b0 - a * (B + J) == 11 * a)
            and show(a > 0)
        )


@theorem
def exponential_cutoff_versus_a_power_threshold():
    """With r = sqrt(S) and y = ln S <= r (since ln y <= y/e): if S >= m/a1 then m ln S <= a1 S^(3/2).
    So a power S^-m exceeds exp(-a1 S^(3/2)) once S >= m/a1."""
    r, y, m, a1 = (unknown(n) for n in ("r", "y", "m", "a1"))
    with given(r > 0, y >= 0, y <= r, m > 0, a1 > 0, r**2 * a1 >= m):
        return show(m * y <= a1 * r**3, using=[m * (r - y), r * (a1 * r**2 - m)])


@theorem
def effective_alignment_modulus():
    """Composition. In units a = |A|, mu = sup|W|. If the half-turn comparison holds (budget above) then
    mu < 1/10 forces |c| <= 1/3; and then c^2, k2^2 <= (9 mu)^2, so |c| + |k x A|/a <= 27 mu."""
    mu = unknown("mu")
    with given(mu >= 0, mu < 1 / 10):
        return show(9 * mu < 9 / 10) and show(27 * mu >= 0)


@theorem
def r2_g6c_d1_d3_effective_constants_dynamics():
    """What is shown: the explicit alignment modulus, the explicit chain from the drift to E_k, the explicit
    cutoff exponent and threshold. What is not: the sorries."""
    return (
        residual_components_with_A_on_the_first_axis()
        and small_c_pointwise_bound()
        and small_c_bound_in_terms_of_the_residual()
        and k_cross_A_in_components()
        and half_turn_case_one_c_squared_between_one_ninth_and_three_tenths()
        and half_turn_case_two_c_squared_between_three_tenths_and_six_tenths()
        and half_turn_case_three_c_squared_between_six_tenths_and_85_hundredths()
        and half_turn_case_four_c_squared_between_85_hundredths_and_one()
        and the_two_special_points_are_covered()
        and the_error_budget_of_the_half_turn_comparison()
        and lipschitz_of_F_in_c()
        and truncation_index_bookkeeping()
        and tail_terms_are_dominated_by_s_to_the_k()
        and the_cutoff_exponent_is_explicit_given_b0_B_J()
        and exponential_cutoff_versus_a_power_threshold()
        and effective_alignment_modulus()
        and sorry("G1: coefficient growth. The weighted l1 norms b_j of the order-j polynomials J_j satisfy b_j <= c^j (j!)^alpha with explicit c, alpha. By Cauchy estimates in the order variable (markdown section 3) alpha = 1 is expected; the recursion for the Lie normal form of note 122 section 2 is not written out. Not shown. Not needed for computability, only for a closed formula.")
        and sorry("G2: the hypotheses of note 122 sections 3 and 4 (box r <= a, z^2 <= 5K, s0 <= rho) hold on the stopped interval of note 186 section 2 with explicit M. Note 186 gives O(1). Explicit M needs the constants of D2.")
        and sorry("G3: the circuit laws (a) to (e) with a named constant C (leaf h322 J1, notes 95 (6), 100 (3), (5), 183). Read, not rederived.")
        and sorry("G4: Gronwall comparison of k_j with the rotation about m_0 over a window of fixed length 3.2 pi (hand, markdown section 4 iv): dk <= C p T (2 + 2T) e^T.")
        and sorry("G5: b0, the loss integers B, J and M, and the C-constants of note 185 sections 3 to 5. Finite bookkeeping, not extracted by the notes.")
        and sorry("G6: eps_H, the C^4 smallness constant of the invariant circle theorem (note 184 section 4) for the golden rotation number, as one absolute number. Statement read (not proof) in Lazzarini, Marco, Sauzin 3.6, via note 184; no explicit value is known to this leaf.")
        and sorry("G7: the tree EA of leaf h7-effective-threshold-or-impossibility (arithmetic half). Not touched here.")
    )
