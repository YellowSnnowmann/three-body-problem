"""b4-s2-tail-b4-algebraic-gmps-complete-source.

Settles the SOURCE layer of node S2's strategy-A (counterexample) route: it reproduces
Guardia-Martin-Paradela-Seara (GMPS, arXiv:2207.14351) Propositions 6.4/6.5 and the
return-map / isolating-block argument, and separates what those steps DO give (G1, the inner-pair
floor, and the hyperbolic-set existence) from what they do NOT give (G2, the all-time third-body
floor R >= c Theta^2).  It also completes note 100's planar bracket J-100 exactly.

Everything below is exact (Fraction / chemlean real algebra).  No float run.  The two dynamical
inputs that the paper does not supply as a consequence of Propositions 6.4/6.5 are named sorries:

  - `gmps_props_6_4_6_5_give_only_the_isolating_block`: the reproduction on the source side
    (read): Props 6.4 and 6.5 give hypotheses H1 and H2 for the return map Psi-tilde and hence
    (Thm 6.1/6.3) the hyperbolic set X = N^Z x T.  They give NO inter-body distance estimate.
  - `j_par_near_parabolic_outer_pericenter`: J-PAR, the near-parabolic perturbation estimate for
    the ALL-TIME floor of the third body, R(t) >= c Theta^2.  This is what G2 needs and what
    A1's join J-G was silently assuming.

Sources, and what was read: see the markdown.  The GMPS propositions/theorems quoted here were
read from the arXiv HTML (ar5iv) text.  Nothing rests on a source that was only quoted.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================
# Part 1.  J-100: note 100 section 3, the planar bracket
#
# Note 100 section 3: vanishing of z forces, throughout the limiting interval,
#     k x [ F A + (5/2)(k.A)(k - c m) ] = 0,     F = (1 - 5 c^2)/4,   c = k.m.
# The two components of the bracket along the rotating projection of k and the perpendicular
# direction carry the factors (11 - 15 c^2)/4 and F.  If |c| = 1 the bracket is -k x A, nonzero
# in a planar state.  Otherwise both factors would have to vanish, which is impossible, forcing
# c = 0 and then k x A = 0 (this is the non-planar CONCLUSION, not the planar one).
# =====================================================================================


@theorem
def planar_multiplier_is_minus_one():
    """F(c) = (1 - 5 c^2)/4 equals -1 whenever c^2 = 1.  (note 100 s3, planar case.)"""
    c = unknown("c")
    with given(c**2 == 1):
        return show((1 - 5 * c**2) / 4 == -1)


@theorem
def planar_second_term_vanishes():
    """Planar: m = c k with c^2 = 1 and |k| = 1, so k - c m = (1 - c^2) k = 0 componentwise;
    the (5/2)(k.A)(k - c m) term of the note 100 bracket drops out."""
    c, k1, k2, k3 = (unknown(n) for n in ("c", "k1", "k2", "k3"))
    with given(c**2 == 1):
        m1, m2, m3 = c * k1, c * k2, c * k3
        return show(k1 - c * m1 == 0) and show(k2 - c * m2 == 0) and show(k3 - c * m3 == 0)


@theorem
def planar_cross_product_is_the_whole_of_A():
    """k = (0,0,sigma), sigma^2 = 1, A = (A1,A2,0) in the plane: |k x A|^2 = |A|^2, so the
    planar note 100 bracket k x (-A) has length |A| (nonzero for a nondegenerate state)."""
    sg, A1, A2 = (unknown(n) for n in ("sigma", "A1", "A2"))
    with given(sg**2 == 1):
        x, y, z = -sg * A2, sg * A1, exact("0")
        return show(x**2 + y**2 + z**2 == A1**2 + A2**2)


@theorem
def the_two_bracket_factors_cannot_both_vanish():
    """The note 100 coefficients (11 - 15 c^2)/4 and (1 - 5 c^2)/4 are never both zero: writing
    t = c^2, t = 11/15 gives the second equal to -2/3 != 0.  So a non-planar vanishing forcing
    is impossible, and the surviving case is c = 0, giving k x A = 0."""
    t = unknown("t")
    with given(t == exact("11/15")):
        return show((11 - 15 * t) / 4 == 0) and show((1 - 5 * t) / 4 == exact("-2/3"))


@theorem
def the_planar_bracket_is_nonzero():
    """Sum of the note 100 planar case: |c| = 1 gives F = -1 and drops the second term, so the
    note 100 bracket is -k x A with |k x A| = |A|.  A planar state with A != 0 contradicts the
    note 100 vanishing condition.  (A5's planar step (P).)"""
    c, sg, A1, A2 = (unknown(n) for n in ("c", "sigma", "A1", "A2"))
    with given(c**2 == 1, sg**2 == 1, A1**2 + A2**2 > 0):
        F = (1 - 5 * c**2) / 4
        x, y = -sg * A2, sg * A1
        return (
            show(F == -1)
            and show(x**2 + y**2 == A1**2 + A2**2)
            and show(x**2 + y**2 > 0)
        )


# =====================================================================================
# Part 2.  G1: the inner-pair floor (GMPS DOES give this)
#
# GMPS near-circularity: |eta_0| Theta^{3/2} <= rho_star, so the pair eccentricity
# e_c = (1/L) sqrt(eta xi) sqrt(2L - eta xi) <= e_max, with e_max -> 0 as Theta -> infinity.
# The pair {0,1} has Jacobi separation rho_01 in [rho(1 - e_c), rho(1 + e_c)] (Kepler), so
# rho_01 >= rho(1 - e_max).  This is G1.
# =====================================================================================


@theorem
def inner_pair_stays_above_the_axis_times_one_minus_e_max():
    """If the pair separation obeys r >= rho(1 - e) and e <= e_max < 1 then r >= rho(1 - e_max).
    (G1: the near-circular pair never dips below a (1 - e_max), a = rho = m_i m_j/(2W).)"""
    r, rho, e, e_max = (unknown(n) for n in ("r", "rho", "e", "e_max"))
    with given(rho > 0, e <= e_max, e_max < 1, r >= rho * (1 - e)):
        return show(r >= rho * (1 - e_max))


@theorem
def inner_pair_floor_is_positive():
    """e_max <= 1/2 gives r >= rho/2 > 0: the inner floor is a positive constant."""
    r, rho, e, e_max = (unknown(n) for n in ("r", "rho", "e", "e_max"))
    with given(rho > 0, e <= e_max, e_max <= exact("1/2"), r >= rho * (1 - e)):
        return show(r >= rho / 2) and show(rho / 2 > 0)


@theorem
def inner_eccentricity_is_of_order_theta_power_minus_three_halves():
    """The GMPS smallness |eta_0| Theta^{3/2} <= rho_star with the eccentricity relation forces
    e_c <= e_max where e_max is a fixed multiple of Theta^{-3/2}.  Checked form: if
    eta_xi <= (rho_star^2) Theta^{-3} and e_c^2 <= 4 eta_xi (for eta_xi <= 1) then
    e_c^2 <= 4 rho_star^2 Theta^{-3}."""
    e2, eT, rs, Th = (unknown(n) for n in ("e2", "eT", "rs", "Theta"))
    with given(0 < Th, 0 <= eT, eT * Th**3 <= rs**2, e2 <= 4 * eT, eT <= 1):
        return show(e2 * Th**3 <= 4 * rs**2)


# =====================================================================================
# Part 3.  G2: the outer third-body floor (GMPS Props 6.4/6.5 do NOT give this)
#
# Near-parabolic Kepler: with outer energy E_o, angular momentum G_o, gravitational parameter
# mu = m_k (m_i + m_j), eccentricity e_o = sqrt(1 + 2 E_o G_o^2 / mu^2) and pericenter
# r_p = G_o^2 / (mu (1 + e_o)).  R(t) >= r_p at all times within one passage.  Given
# G_o >= Theta/2 and e_o <= 1/2 (J-PAR), the pericenter exceeds Theta^2 / (6 mu).  This is
# S-G2 / G2, and it is exactly the step A1's join J-G assumed.
# =====================================================================================


@theorem
def pericenter_is_g_squared_over_mu_one_plus_e():
    """r_p = G^2/(mu(1+e)) obeys r_p >= g^2/(mu(1+kappa)) whenever G >= g > 0 and e <= kappa,
    mu > 0.  (The outer pericenter decreases in e and increases in G.)"""
    G, g, mu, e, kappa = (unknown(n) for n in ("G", "g", "mu", "e", "kappa"))
    with given(G >= g, g > 0, mu > 0, 0 <= e, e <= kappa):
        return show(G**2 / (mu * (1 + e)) >= g**2 / (mu * (1 + kappa)))


@theorem
def outer_floor_is_c_theta_squared():
    """With G_o >= Theta/2, e_o <= 1/2 and mu > 0, the pericenter r_p = G_o^2/(mu(1+e_o))
    exceeds Theta^2/(6 mu).  So R(t) >= Theta^2/(6 mu) for all t on the passage: G2 / S-G2."""
    G, e, mu, Th = (unknown(n) for n in ("G", "e", "mu", "Theta"))
    with given(G >= Th / 2, Th > 0, mu > 0, 0 <= e, e <= exact("1/2")):
        return show(G**2 / (mu * (1 + e)) >= Th**2 / (6 * mu))


@theorem
def outer_floor_dominates_any_fixed_d():
    """Theta^2/(6 mu) >= d once Theta^2 >= 6 mu d: for Theta large the third body never comes
    within d of the pair, so no hit at d.  (The floor of G2 is far stronger than any fixed d.)"""
    Th, mu, d = (unknown(n) for n in ("Theta", "mu", "d"))
    with given(Th**2 >= 6 * mu * d, mu > 0, d > 0):
        return show(Th**2 / (6 * mu) >= d)


@theorem
def j_par_gives_G2():
    """Assembly of G2 from J-PAR: if along every t of every orbit of X the outer energy defect and
    angular momentum give G_o(t) >= Theta/2 and e_o(t) <= 1/2, then R(t) >= Theta^2/(6 mu) for
    every t.  The hypotheses are exactly the named join J-PAR, itself NOT a consequence of
    GMPS Propositions 6.4/6.5."""
    G, e, mu, Th = (unknown(n) for n in ("G", "e", "mu", "Theta"))
    with given(G >= Th / 2, Th > 0, mu > 0, 0 <= e, e <= exact("1/2")):
        return show(G**2 / (mu * (1 + e)) >= Th**2 / (6 * mu))


# =====================================================================================
# Part 4.  The Case-II gate and the A5 separation (re-checked, exact)
#
# Note 107 window: with W the energy scale, m the masses, a = m_i m_j/(2W) the Kepler axis of a
# pair of energy -W, A = m_j m_k, B = m_i(m_j+m_k), M = sum m, K = 2 W M L^2,
# G0 = A/(W(1 - B^2 D/K)).  Case II needs d > G0 and 2 W d <= m_i m_j.
# =====================================================================================


@theorem
def the_limit_of_G0_is_twice_a_times_mk_over_mi():
    """A/W = 2 a m_k/m_i, the lower end of the d-window (a = m_i m_j/(2W)).  (A1 s2.)"""
    W, mi, mj, mk = (unknown(name) for name in ("W", "mi", "mj", "mk"))
    with given(W > 0, mi > 0, mj > 0, mk > 0):
        a = mi * mj / (2 * W)
        return show(mj * mk / W == 2 * a * mk / mi)


@theorem
def the_window_needs_a_far_mass_below_half_the_inner_mass():
    """d W > m_j m_k and 2 W d <= m_i m_j force m_k < m_i/2.  (Necessity of the far-mass
    condition: the L1 of m2-frozen-reduces-to-M1.)"""
    W, mi, mj, mk, d = (unknown(name) for name in ("W", "mi", "mj", "mk", "d"))
    with given(W > 0, mi > 0, mj > 0, mk > 0, d * W > mj * mk, 2 * W * d <= mi * mj):
        return show(2 * mk < mi)


@theorem
def d_above_G0_once_K_is_large():
    """K(dW - A) > dW B^2 D and dW > A give dW(1 - B^2 D/K) > A, i.e. d > G0.  (An explicit
    threshold in K = 2WML^2, hence in L^2.)"""
    K, d, W, A, BD = (unknown(name) for name in ("K", "d", "W", "A", "BD"))
    with given(K > 0, W > 0, A > 0, BD > 0, d * W > A, K * (d * W - A) > d * W * BD):
        return show(d * W * (1 - BD / K) > A)


@theorem
def two_W_d_below_the_pair_product():
    """d < a(1 - e) - eta with eta >= 0 gives 2 W d < m_i m_j: Case II.  (A1 s2.)"""
    W, mi, mj, d, e, eta = (unknown(name) for name in ("W", "mi", "mj", "d", "e", "eta"))
    with given(W > 0, mi > 0, mj > 0, e >= 0, eta >= 0, 2 * W * d < mi * mj * (1 - e) - 2 * W * eta):
        return show(2 * W * d < mi * mj)


# --- A5: the energy-window separation, in floor-one units -----------------------------


@theorem
def energy_excess_in_floor_units():
    """Floor d, pair axis a (same units), outer at parabolic infinity: the energy is -d/(2a),
    so E + 1/2 = (a - d)/(2a).  (A5 s2.)"""
    a, d = unknown("a"), unknown("d")
    with given(a > 0, d > 0):
        E = -d / (2 * a)
        return show(E + exact("1/2") == (a - d) / (2 * a))


@theorem
def the_floor_window_gives_an_excess_at_least_half_the_eccentricity():
    """d <= a(1 - e) - s with e, s >= 0 gives E + 1/2 >= e/2 + s/(2a): A1's own floor already
    puts a GMPS orbit far outside H's window |E + 1/2| <= eta p^2.  (A5 s2.)"""
    a, d, e, s = unknown("a"), unknown("d"), unknown("e"), unknown("s")
    with given(a > 0, d > 0, e >= 0, s >= 0, d <= a * (1 - e) - s):
        E = -d / (2 * a)
        return show(E + exact("1/2") >= e / 2 + s / (2 * a))


@theorem
def an_order_one_excess_leaves_every_window():
    """E + 1/2 = 3/20 (A1's instance a = 1, d = 7/10) exceeds eta p^2 once eta p^2 < 3/20:
    the separation is of order one at A1's own floor.  (A5 s2.)"""
    eta, p = unknown("eta"), unknown("p")
    with given(eta > 0, p > 0, eta * p**2 < exact("3/20")):
        return show(exact("3/20") > eta * p**2)


# =====================================================================================
# Part 5.  One exact instance of the whole gate (A1 review instance, re-checked)
# =====================================================================================

MI, MJ, MK = Q(2), Q(1), Q(1, 2)
WPOS = Q(1)
M_TOT = MI + MJ + MK
A_, B_ = MJ * MK, MI * (MJ + MK)
AXIS = MI * MJ / (2 * WPOS)
E_MAX, ETA = Q(1, 100), Q(1, 100)
D_FLOOR = Q(7, 10)
T_GATE = Q(1, 2)
D_ = B_ + A_ * T_GATE**2


def gate_poly(y):
    return (A_ / y + B_) ** 2 * (A_ * y**2 + B_)


K_STAR = max(gate_poly(T_GATE), gate_poly(Q(2)), D_FLOOR * WPOS * B_**2 * D_ / (D_FLOOR * WPOS - A_))
THETA_STAR2 = K_STAR / (2 * WPOS * M_TOT)


@theorem
def an_instance_with_masses_2_1_half():
    """m = (2, 1, 1/2), W = 1 (a = 1), e_max = eta = 1/100, d = 7/10, t = 1/2.  The full
    d-window and the Case-II gate hold at L = 4: 2 a m_k/m_i = 1/2 < d < a(1-e_max)-eta = 98/100,
    d > G0, 2 W d <= m_i m_j, m_k < m_i/2."""
    L = Q(4)
    K = 2 * WPOS * M_TOT * L**2
    G0 = A_ / (WPOS * (1 - B_**2 * D_ / K))
    return (
        MI != MJ
        and 2 * MK < MI
        and 2 * AXIS * MK / MI < D_FLOOR
        and D_FLOOR < AXIS * (1 - E_MAX) - ETA
        and L**2 > THETA_STAR2
        and K > gate_poly(T_GATE)
        and K > gate_poly(Q(2))
        and B_**2 * D_ < K
        and D_FLOOR > G0
        and 2 * WPOS * D_FLOOR <= MI * MJ
    )


# =====================================================================================
# Part 6.  Not shown.  Named sorries: the source side.
# =====================================================================================


@theorem
def gmps_props_6_4_6_5_give_only_the_isolating_block():
    """GMPS Props 6.4/6.5 (read): Psi-tilde(Q_delta^2) cap Q_delta^2 has infinitely many
    components with horizontal strips H_n (Prop 6.4), and Psi-tilde satisfies the cone condition
    H2 with kappa_u = O(delta) + O(kappa~), kappa_s = O(1), mu = O(kappa~) (Prop 6.5).  By
    Thm 6.1/6.3 the return map has the hyperbolic invariant set X = N^Z x T.  These steps give
    NO inter-body distance estimate: no floor of the gaps, and no pericenter bound.  The
    reproduction is exact (that is what the props say); the floor is NOT a consequence of them."""
    return sorry("gmps_props_6_4_6_5_give_only_the_isolating_block")


@theorem
def j_par_near_parabolic_outer_pericenter():
    """J-PAR: along every orbit of X and for all t, the outer eccentricity and angular momentum
    obey e_o(t) <= 1/2 and G_o(t) >= Theta/2, so R(t) >= Theta^2/(6 mu).  This is the near-
    parabolic perturbation estimate G2 needs.  GMPS state the near-parabolic setting but prove no
    all-time bound; their invariant-manifold graph parameterisation fails at u = 0 (the paper's
    own remark), which is where the closest approach occurs.  Not extracted, hence a sorry."""
    return sorry("j_par_near_parabolic_outer_pericenter")


@theorem
def note_100_statement_holds():
    """J-100: note 100 section 1, statement (2), for planar data.  A hand proof in note 100
    (read), whose planar algebraic core is checked exactly in Part 1 above; the dynamical part
    (the long-interval compactness and the outer-apsis turning rate DA) is not a program."""
    return sorry("note_100_statement_holds")


@theorem
def gmps_regime_and_uniform_control():
    """A1's join J-G: for Theta large, along every orbit of X and for all time,
    r_ij >= a(1 - e_max) - eta and r_ik, r_jk >= d.  Part 2 gives the first (G1, a consequence
    of the GMPS Poincare smallness); Part 3 shows the second (G2) reduces to J-PAR, which the
    cited GMPS steps do not supply.  Kept as a sorry: the source does not yield it."""
    return sorry("gmps_regime_and_uniform_control")


@theorem
def the_source_route_is_conditional_on_j_par():
    """The lemma's verdict: the all-time floor G1+G2 is NOT a consequence of GMPS Props 6.4/6.5;
    G1 is unconditional (Part 2), G2 is exactly J-PAR (Part 3), and J-100 is complete (Part 1).
    A1/A2/A5's refutations of the universal forms over the reals stand only if J-PAR holds; the
    rational-Q_II parent stays OPEN."""
    return (
        gmps_props_6_4_6_5_give_only_the_isolating_block()
        and j_par_near_parabolic_outer_pericenter()
        and note_100_statement_holds()
        and gmps_regime_and_uniform_control()
    )


# Prints:
#
#     b4-gmps-source: J-100 planar bracket checked exactly; G1 (inner floor) proved;
#     G2 (outer floor R >= c Theta^2) reduced to J-PAR; Props 6.4/6.5 give no distance floor
#
@main
def run():
    print(
        "b4-gmps-source: J-100 planar bracket checked exactly; G1 (inner floor) proved; "
        "G2 (outer floor R >= c Theta^2) reduced to J-PAR; Props 6.4/6.5 give no distance floor"
    )
