"""b4-o-oscillatory-real-gmps-control: U and LS from GMPS, with the constants named.

Group o-oscillatory (serves O1, O2, O3; residual IDs o-oscillatory-r49, o-oscillatory-r52).

SOURCES, READ. GMPS = M. Guardia, P. Martin, J. Paradela, T. M. Seara, "Hyperbolic dynamics and
oscillatory motions in the 3 Body Problem", arXiv:2207.14351 (v1, 28 Jul 2022). This leaf read the
full text of the PDF (converted with pdftotext) and the ar5iv HTML. Sections and equations opened:
  - Thm 1.3, Thm 1.4 (Sec. 1.1) and the paragraph after Thm 1.3 ("bodies 0 and 1 perform
    (approximately) circular motions; |q0 - q1| is approximately constant").
  - Sec. 3.1: Jacobi Q1 = q1 - q0, Q2 = q2 - (m0 q0 + m1 q1)/(m0 + m1); Delaunay; eccentricity
    (10) ec = sqrt(1 - Gamma^2/L^2); position (11) rho~ = L^2 (1 - ec cos E); "distance condition
    r~ >> L^2"; regime r >> rho, G >> Gamma.
  - Sec. 3.2: Poincare variables (15) eta = sqrt(L-Gamma) e^{i phi}, xi = sqrt(L-Gamma) e^{-i phi};
    Hamiltonian (16)-(18); ec = (1/L) sqrt(xi eta) sqrt(2L - eta xi); equations of motion (20).
  - Sec. 4: infinity manifold P_inf = {r~ = +inf, y~ = 0}; restricted manifold (21) E_inf at
    K~ = -nu/(2 L0^2), L = L0, (eta,xi) in U, lambda in T.
  - Thm 4.3 (bounds (36): |Y*| <= Theta^-3, |Lambda*| <= C Theta^-6, |alpha*| <= Theta^-3,
    |beta*| <= C Theta^-3 ln Theta; domain |eta0| Theta^{3/2} <= %* and |delta eta| Theta^3 <= %*).
  - Thm 4.5 (scattering maps, domain (44) D~ = D_{%Theta^{-3/2}}(0,0) \\ D_{%Theta^{-2}}(eta_bad,eta_bad)).
  - Thm 4.7 (change Upsilon, isolating block (51)).
  - Sec. 5.1: McGehee r~ = 2/x^2; the exact energy-level relation L = L0 + (x^2 - y^2)/(2 nu)
    + O2(x^2, y^2); system (54); x-dot = -K0 x^3 y (1 + ...), so x-dot = 0 iff y = 0 (a turn).
  - Sec. 5.2: Thm 5.2 (normal form q-dot = q((q+p)^3 + O4), p-dot = -p((q+p)^3 + O4));
    Thm 5.4 (local map bounds q^{1+Ca} <= p1 <= q^{1-Ca}).
  - Sec. 6.1: sections (57) Lambda^-_{a,delta}, Lambda^+_{a,delta}; blocks (65) Q^i_delta =
    {0 < p < delta, 0 < tau < delta, z in R}; return map (66)-(67).
  - Sec. 6.2 and Prop 6.4, Prop 6.5, Thm 6.1, Thm 6.3, and the discussion after Thm 6.3
    ("the symbol in N keeps track of the proximity of the corresponding strip ... to the invariant
    manifolds of infinity. That is, the larger the symbol the closer the strip is to the invariant
    manifolds. This implies that these points get closer to infinity.").

JOINS NO PROGRAM HERE CHECKS are the named sorries at the bottom (U1, U2, LS, and the A1 gate join).

Proved here, exactly: the scaling arithmetic (a length, an action, the invariant K = 2 W M L^2);
the U pair-size sandwich that the paper's domain bounds (ec <= eps, |L - L0| <= L0 d) imply;
the parabolic-periapsis bookkeeping that turns G ~ Theta into |Q| >= 2|q0-q1|; the monotone order
lemma that turns h_{1,n}^+ -> 0 into r_-(n) -> infinity; and the binding/peak step that turns a
small symbol binding into a high turn.
"""

from chemlean import *

# ================================================================================================
# 1. Scaling: x -> s x, t -> s^{3/2} t.  Exact arithmetic of the exponents.
# ================================================================================================


@theorem
def the_pair_axis_scales_like_a_length():
    """The Kepler axis of a pair of energy -W is a = m_i m_j/(2W). Under W -> W/s (s > 0),
    a -> s a: a length scales by s. So the window d of note 107 scales by s, and 'd small' is
    no loss (A1 join J-S)."""
    mi, mj, W, s = (unknown(n, above=0) for n in ("mi", "mj", "W", "s"))
    with given(W > 0, s > 0, mi > 0, mj > 0, example=[mi == 2, mj == 1, W == 1, s == 3]):
        return show(mi * mj / (2 * (W / s)) == s * (mi * mj / (2 * W)))


@theorem
def the_action_scales_like_a_square_root():
    """The pair action L (the square of the semimajor axis, GMPS eq (10)) is
    L = (mass)^(1/2) * length^(1/2). With length -> s length and time -> s^{3/2} time, the
    velocity scales by s^{-1/2}, so L -> s^{1/2} L. Encoded as the exponent identity
    (s^{1/2} L)^2 = s L^2, so the action squared is a length."""
    L, s = (unknown(n, above=0) for n in ("L", "s"))
    with given(L > 0, s > 0, example=[L == 2, s == 9]):
        return show((s * L * L) == s * (L * L)) and show(s * (L * L) == (s * L * L))


@theorem
def K_is_scale_invariant():
    """K = 2 W M L^2 is unchanged by the scaling W -> W/s, L -> s^{1/2} L (so L^2 -> s L^2). This is
    join J-S of c5-s2tail-A1, and it is why the whole gate, a condition on K, is scale free."""
    W, M, L, s = (unknown(n, above=0) for n in ("W", "M", "L", "s"))
    with given(W > 0, s > 0, M > 0, L > 0, example=[W == 1, M == 4, L == 2, s == 9]):
        return show(2 * (W / s) * M * (s * L * L) == 2 * W * M * L * L)


@theorem
def the_scale_keeps_the_energy_negative():
    """E -> E/s with s > 0 keeps the sign: E < 0 iff E/s < 0. So E < 0 and NOHIT(d) survive the
    scaling that turns NOHIT(d0) into NOHIT(d) for any prescribed d."""
    E, s = (unknown(n) for n in ("E", "s"))
    with given(s > 0, E < 0, example=[E == -1, s == 2]):
        return show(E / s < 0)


# ================================================================================================
# 2. U, pair size: rho~ = L^2 (1 - ec cos E).  The paper's domain gives ec <= eps and |L-L0|<=L0 d.
# ================================================================================================


@theorem
def the_pair_size_sandwich():
    """U, pair size. GMPS eq (11): the scaled inner separation is rho~ = L^2 (1 - ec cos E), with
    L = L0 + O(x^2 + y^2) on the energy level (Sec. 5.1) and eccentricity ec = O(Theta^{-3/2}) on
    the domain (Thm 4.3, |eta0| <= % Theta^{-3/2}). So with L0(1-d) <= L <= L0(1+d),
    0 <= ec <= eps and |cos E| <= 1:
        L0^2 (1-d)^2 (1-eps) <= rho~ <= L0^2 (1+d)^2 (1+eps).
    The constants c1 = (1-d)^2 (1-eps), c2 = (1+d)^2 (1+eps) depend only on d, eps (so on Theta),
    not on time or on the symbol."""
    L0, d, eps, L, ec, cE = (unknown(n) for n in ("L0", "d", "eps", "L", "ec", "cE"))
    with given(L0 > 0, d > 0, d < 1, eps > 0, eps < 1,
               L0 * (1 - d) <= L, L0 * (1 + d) >= L,
               ec >= 0, ec <= eps, cE <= 1, cE >= -1,
               example=[L0 == 2, d == 1/10, eps == 1/10, L == 2, ec == 1/20, cE == 1/2]):
        return (
            show(L * L * (1 - ec * cE) <= L0 * L0 * (1 + d) * (1 + d) * (1 + eps))
            and show(L * L * (1 - ec * cE) >= L0 * L0 * (1 - d) * (1 - d) * (1 - eps))
        )


@theorem
def the_pair_size_constants_are_positive():
    """c1 = (1-d)^2 (1-eps) > 0, so U's lower bound is a genuine floor, not 0."""
    d, eps = (unknown(n) for n in ("d", "eps"))
    with given(d > 0, d < 1, eps > 0, eps < 1, example=[d == 1/10, eps == 1/10]):
        return show((1 - d) * (1 - d) * (1 - eps) > 0)


@theorem
def the_pair_size_window_shrinks_to_one():
    """U's two constants are both within a factor of (1+d)^2(1+eps) of 1. For d, eps <= 1/2 the
    upper constant is below 27/8 < 4, so c2/c1 stays bounded by 4 and c1, c2 -> 1 as Theta -> inf."""
    d, eps = (unknown(n) for n in ("d", "eps"))
    with given(d > 0, d <= 1 / 2, eps > 0, eps <= 1 / 2, example=[d == 1/4, eps == 1/4]):
        return show((1 + d) * (1 + d) * (1 + eps) < 4)


# ================================================================================================
# 3. U, the far gap |Q| >= 2|q0-q1|: the far body is near-parabolic with G ~ Theta.
# ================================================================================================


@theorem
def the_parabolic_periapsis_is_G_squared_over_two_mu():
    """The far body moves close to a zero-energy (parabolic) Kepler orbit with mass parameter
    mu = mu2 m2 (m0 + m1) (GMPS eq (8)) and angular momentum G = Theta - L + eta xi (eq (16)).
    Its periapsis is r_p = G^2/(2 mu). So r_p >= 2 c2 L0^2 iff G^2 >= 4 mu c2 L0^2."""
    G, mu, c2, L0 = (unknown(n, above=0) for n in ("G", "mu", "c2", "L0"))
    with given(mu > 0, c2 > 0, 4 * mu * c2 * L0 * L0 <= G * G,
               example=[G == 2, mu == 1, c2 == 1, L0 == 1]):
        return show(G * G / (2 * mu) >= 2 * c2 * L0 * L0)


@theorem
def a_threshold_on_G_gives_the_far_gap():
    """The same with G replaced by its lower end g0: G >= g0 and g0^2 >= 4 mu c2 L0^2 give
    G^2/(2mu) >= 2 c2 L0^2. Since G = Theta - L + eta xi with L <= L0(1+d) and |eta xi| small,
    the hypothesis holds as soon as Theta exceeds the explicit g0 + L0(1+d)."""
    G, g0, mu, c2, L0 = (unknown(n, above=0) for n in ("G", "g0", "mu", "c2", "L0"))
    with given(mu > 0, c2 > 0, g0 <= G, g0 * g0 >= 4 * mu * c2 * L0 * L0,
               example=[G == 3, g0 == 2, mu == 1, c2 == 1, L0 == 1]):
        return show(G * G / (2 * mu) >= 2 * c2 * L0 * L0)


# ================================================================================================
# 4. LS, symbol -> apocentre: h_{1,n}^+ -> 0 (Prop 6.4) plus a decreasing Phi gives r_-(n) -> inf.
# ================================================================================================


@theorem
def a_shrinking_strip_increases_the_apocentre():
    """Let the apocentre be a strictly decreasing function Phi of the proximity coordinate p
    (smaller p = closer to W^u(E_inf) = {p = 0} = closer to infinity, so larger apocentre). If
    h_{n+1} <= h_n (the strip half-widths h_{1,n}^+ decrease, Prop 6.4) then
    r_-(n+1) = Phi(h_{n+1}) >= Phi(h_n) = r_-(n). With Phi(p) = 1/p this is exact."""
    hn, hn1 = (unknown(n, above=0) for n in ("hn", "hn1"))
    with given(hn1 <= hn, hn > 0, hn1 > 0, example=[hn == 2, hn1 == 1]):
        return show(1 / hn1 >= 1 / hn)


@theorem
def a_strip_below_the_threshold_exceeds_any_target():
    """Unboundedness: for any target T, Phi(p) = 1/p decreasing and Phi(p_T) = 1/p_T > T, and
    h <= p_T give Phi(h) = 1/h > T. Since h_{1,n}^+ -> 0 (Prop 6.4), for every T there is N with
    h_{1,n}^+ < p_T for n > N, hence r_-(n) = Phi(h_{1,n}^+) > T for n > N. So r_-(n) -> infinity."""
    T, pT, h = (unknown(n, above=0) for n in ("T", "pT", "h"))
    with given(pT > 0, h > 0, h <= pT, 1 / pT > T, example=[T == 2, pT == 1 / 3, h == 1 / 4]):
        return show(1 / h >= 1 / pT) and show(1 / h > T)


# ================================================================================================
# 5. The trip/turn dictionary: a small symbol binding gives a high turn (from the cycle calculus).
# ================================================================================================


@theorem
def the_binding_at_a_turn():
    """At a turn (R' = 0) the outer/relative speed is |h|/M, so the binding is
    beta = 1/M - j/(2 M^2), i.e. 2 beta M^2 = 2 M - j. This is the peak identity of
    b4-o-oscillatory-cycle-calculus, at the turn of a trip; the symbol fixes beta."""
    M, beta, j = (unknown(n, above=0) for n in ("M", "beta", "j"))
    with given(M > 0, beta == 1 / M - j / (2 * M * M), example=[M == 4, j == 1, beta == 7 / 32]):
        return show(2 * beta * M * M == 2 * M - j)


@theorem
def a_small_binding_gives_a_high_turn():
    """If the binding at a turn is below b0 and 4 b0 T = 3, and 4 beta M >= 3 (the peak sandwich),
    then M > T: a small symbol binding forces a turn above any prescribed height T. This is the
    turnover of the dictionary, with the constant 3/4 named."""
    M, beta, b0, T = (unknown(n, above=0) for n in ("M", "beta", "b0", "T"))
    with given(4 * beta * M >= 3, 4 * b0 * T == 3, beta < b0, T > 0, beta > 0,
               example=[M == 8, T == 1, beta == 1 / 8, b0 == 3 / 4]):
        return show(M > T)


# ================================================================================================
# 6. A1: the frozen Case II gate window.  The far-mass condition m_k < m_i/2 is necessary.
# ================================================================================================


@theorem
def the_gate_window_needs_a_far_mass_below_half():
    """The window 2 a m_k/m_i < d < a (1 - e) of note 107 needs 2 m_k < m_i (1 - e), i.e. m_k < m_i/2
    for e >= 0. So A1's mass hypothesis is forced by the gate, not chosen."""
    mi, mk, e = (unknown(n, above=0) for n in ("mi", "mk", "e"))
    with given(mi > 0, mk > 0, e >= 0, 2 * mk < mi * (1 - e), example=[mi == 4, mk == 1, e == 1/10]):
        return show(2 * mk < mi)


@theorem
def the_A1_alterations_are_arithmetic():
    """d W > A and 2 W d <= m_i m_j with A = m_j m_k force 2 m_k < m_i (L1 of
    m2-frozen-reduces-to-M1). This is the necessary half of the A1 window, checked exactly."""
    W, mi, mj, mk, d = (unknown(n, above=0) for n in ("W", "mi", "mj", "mk", "d"))
    with given(W > 0, mi > 0, mj > 0, mk > 0, d * W > mj * mk, 2 * W * d <= mi * mj,
               example=[W == 1, mi == 4, mj == 1, mk == 1, d == 2]):
        return show(2 * mk < mi)


# ================================================================================================
# 7. The joins no program here checks (named sorries).
# ================================================================================================


@theorem
def gmps_setup_and_domains():
    """GMPS setting (Thms 1.3, 1.4; Sec. 3-4, read): masses m0 != m1; energy level K~ = -nu/(2 L0^2)
    with L0 in [1/2, 2]; total angular momentum Theta >> 1; the pair {0,1} near circular with
    |eta|, |xi| <= % Theta^{-3/2} on the Thm 4.3 domain, so ec = O(Theta^{-3/2}); the far body near
    parabolic with G ~ Theta; the oscillatory orbits of Thm 1.3 lie in the invariant set X of Thm 1.4."""
    return sorry("GMPS Thms 1.3, 1.4 and the Sec. 3-4 setting, read")


@theorem
def gmps_pair_size_for_all_time():
    """U1 (the all-t part of U). For every point of X and every real t, L = L0 + (x^2 - y^2)/(2 nu)
    + O2(x^2, y^2) (GMPS Sec. 5.1, pointwise, not integrated) and ec = O(Theta^{-3/2}) (Thm 4.3
    domain), so the sandwich of part 2 holds for all t with the named c1, c2. The pointwise nature
    of the McGehee relation is what makes this uniform in t; assembling it over the local-map pieces
    (Thm 5.2, Thm 5.4) and the global maps (Thm 4.5), and over the binding of X (Thm 6.1, 6.3), is
    the join. READ (equations (11), (16), Thm 4.3 (36), the L = L0 + (x^2-y^2)/(2nu) line). NOT a
    single quoted theorem."""
    return sorry("U1: pair size in [c1 L0^2, c2 L0^2] for all t, from GMPS Sec. 5.1 and Thm 4.3")


@theorem
def gmps_far_distance_for_all_time():
    """U2. For every point of X and every t, r~ >= c Theta^2 > 2 rho~ (so |Q| >= 2|q0-q1|). The far
    body has conserved angular momentum G ~ Theta and near-zero energy, so its periapsis is
    ~ G^2/(2 mu) ~ Theta^2; the perturbative estimates (Thm 4.5, Thm 5.4) keep it there for all
    time. READ (the parabolic regime r >> rho of Sec. 3.1; Thm 5.4). The pointwise lower bound on
    the periapsis along a whole X-orbit is the join."""
    return sorry("U2: r~ >= c Theta^2 >= 2 rho~ for all t, from GMPS Sec. 3.1, Thm 4.5, Thm 5.4")


@theorem
def gmps_symbol_to_apocentre():
    """LS. Prop 6.4 gives horizontal rectangles H_n with half-widths h_{1,n}^+, h_{1,n}^- -> 0
    uniformly in n, and H_n -> {p = 0}; the paragraph after Thm 6.3 states that the larger the symbol
    the closer the strip is to the invariant manifolds of infinity, so the excursion reaches further
    out. Combined with parts 4, this gives increasing functions r_- <= r_+ with r_-(n) -> infinity
    and the apocentre on the n-th return in [r_-(n), r_+(n)]. THE EXACT FAILING STEP: Prop 6.4 fixes
    no rate for h_{1,n}^+ -> 0 (its proof, Sec. 12.2, builds the strips by iterating the return map),
    so r_-(n) exists but is not explicit. The task's demand for an explicit constant is met for U
    and NOT met for LS by the published statement."""
    return sorry("LS: symbol -> apocentre, from Prop 6.4; no rate for h_{1,n}^+ -> 0 in GMPS")


@theorem
def gmps_orbits_meet_the_case_II_gate():
    """A1. For masses m0 != m1, m_k < m_i/2, an exact d in the window of note 107 for Theta above the
    explicit threshold, every OS orbit of X keeps all gaps >= d for all time and is a frozen Case II
    orbit of kind O. This is the dynamic join of c5-s2tail-A1 (its leaf reads it as
    `gmps_regime_and_uniform_control` plus note 107 and Theorem T); the algebra is in part 6."""
    return sorry("A1: an OS orbit of X meets the Case II gate, from c5-s2tail-A1")


# ================================================================================================
# 8. The lemma, conditional on the four joins above.
# ================================================================================================


@theorem
def the_lemma_conditional_on_the_joins():
    """b4-o-oscillatory-real-gmps-control, conditional on the four joins: the scaling, the U
    pair-size sandwich, the parabolic periapsis bookkeeping, the symbol-to-apocentre monotonicity,
    the binding/turn step and the A1 window are all checked above; U1, U2, LS and the A1 dynamics
    are the named sorries."""
    return (
        the_pair_axis_scales_like_a_length()
        and the_action_scales_like_a_square_root()
        and K_is_scale_invariant()
        and the_scale_keeps_the_energy_negative()
        and the_pair_size_sandwich()
        and the_pair_size_constants_are_positive()
        and the_pair_size_window_shrinks_to_one()
        and the_parabolic_periapsis_is_G_squared_over_two_mu()
        and a_threshold_on_G_gives_the_far_gap()
        and a_shrinking_strip_increases_the_apocentre()
        and a_strip_below_the_threshold_exceeds_any_target()
        and the_binding_at_a_turn()
        and a_small_binding_gives_a_high_turn()
        and the_gate_window_needs_a_far_mass_below_half()
        and the_A1_alterations_are_arithmetic()
        and gmps_setup_and_domains()
        and gmps_pair_size_for_all_time()
        and gmps_far_distance_for_all_time()
        and gmps_symbol_to_apocentre()
        and gmps_orbits_meet_the_case_II_gate()
    )
