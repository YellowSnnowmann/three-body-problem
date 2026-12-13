"""Lemma b4-o-oscillatory-c9-m1-interface, second pass: the exact M1/H interface, the two cross-node
objects U and LS re-pinned to GMPS (now with the exact composition and an exact obstruction to the
missing LS rate), and a PRECISE OBSTRUCTION for the equal-inner-mass rotation-breaking step.

Group o-oscillatory (serves O1, O2, O3 and the cross-node M1/H assembly). Residual IDs:
o-oscillatory-r49 (GMPS U/LS) and o-oscillatory-r50 (equal-inner-mass T1-T4). Both are
REAL-existence
statements; no rational start is decided here.

This pass does not repeat the previous reduction. It (i) replaces the single U "read-only join" by
the
exact composition of three named GMPS read statements plus one named FLOW premise (U-esc), (ii)
turns
the LS "rate is open" remark into a checked non-extractability obstruction, and (iii) turns the
equal-mass "T2 is open" remark into three checked structural facts (the equal-mass fixed point lies
outside the annulus D0; the leading scattering map is rotation-equivariant; the only non-equivariant
term in (45) carries the factor N3 = 0), which together say the rotation-breaking content of the
channel difference is below GMPS's stated precision. The residuals are NOT closed.

WHAT THIS PROGRAM CHECKS (exact rational algebra, no `sorry`):

A. The M1/H interface dichotomy, extended to a change of the inner pair (parts T1a-d).

B. U, the pair-size sandwich: GMPS eq (11) rho~ = L^2 (1 - ec cos E), the domain bounds ec <= eps
and
   |L - L0| <= L0 d give c1 L0^2 <= rho~ <= c2 L0^2. The deviation |L - L0| is now DERIVED from the
   pointwise McGehee relation L - L0 = (x^2 - y^2)/(2 nu) + O2 (GMPS 5.1, read) and the excursion
   bound x^2 + y^2 <= rho^2 (the named flow premise U-esc). The far gap is the near-parabolic
   periapsis r_p = G^2/(2 mu) >= 2 rho~ (parts T2a-e).

C. LS, symbol -> apocentre, existence only, and the CHECKED obstruction that no rate follows from
the
   stated shrinking widths (parts T3a-c): two positive decreasing width profiles, both consistent
   with
   GMPS Prop 6.4's stated content, give apocentres that differ by an unbounded factor.

D. The scaling that turns NOHIT(d0) into NOHIT(d) for any prescribed d (parts T4a-c).

E. The trip/turn dictionary (parts T5a-b).

F. The equal-inner-mass exact input (parts T6a-h), and the three NEW structural facts (parts T6i-k):
   the N3 = 0 elliptic center is the origin, which lies outside the annulus D0 = {rho Th^-2 <= |z|
   <=
   rho Th^(-3/2)}; the leading scattering map (45) at A3 = 0 is z -> f(|z|^2) z, a pure radial map,
   hence commutes with every rotation; and the sole non-equivariant term of (45) carries A3, which
   is
   proportional to N3 = 0.

G. Two obstruction arithmetic facts: the J-G interface sandwich constants are positive and ordered
   (part T7a), and the channel-splitting exponent gap between GMPS's stated polynomial error
   Theta^-5
   and the exponential channel offset (48) (part T7b).

JOINS NO PROGRAM HERE CHECKS (named sorries at the bottom; the .md lists them with read/quoted
status):
the GMPS setting and Theorem 1.4; the scattering-map expansion structure (45)/(47)/(49)/(50); the
channel-difference precision (Prop 4.6, R^j = O(Theta^-5, Theta^-4 |z|)); U-esc (excursion stays
far);
U1; U2; LS (existence; rate); the H-side bounded-diameter input; and T1, T2 (OPEN), T3, T4.

SOURCES READ for this file: GMPS = M. Guardia, P. Martin, J. Paradela, T. M. Seara,
arXiv:2207.14351v1,
read directly this pass (`/tmp/gmps-read-u/gmps.txt`): Thms 1.3, 1.4 (Sec. 1.1); Sec. 3 (eqs
(8)-(21));
Thms 4.3, 4.5, 4.7, Prop 4.6, eqs (44)-(51); Sec. 5.1 (the pointwise relation after (53)-(54), the
McGehee Hamiltonian J, eq (54)); Prop 6.4, Thm 6.3 and the paragraph after (Section 6). ALSO read
through the sibling leaves `b4-o-oscillatory-real-gmps-control`, `b4-o-oscillatory-real-equal-mass`,
`c2-m1-b5`, `c2-m1-a1`, `c2-m1-a3`, `c5-s2tail-A1`, `CORE-c2-m1`. NOT read: GMPS proofs of Sec. 5,
7,
9-12, App. A, B. No float run is used.
"""

from chemlean import *

mat = use("matrices")

# ================================================================================================
# 1. The M1/H interface: M1 for one orbit is exactly boundedness of the turn radii, and the constant
#    at a turn is the one of the current pair, so one universal constant serves every pair.
# ================================================================================================


@theorem
def a_margin_bounds_the_turn_radius():
    """At a far turn the margin u_n = I(t_n) - E and the turn radius R_n obey R_n u_n <= B for a
    fixed
    B > 0 (the converse of `at_a_turn_the_pair_keeps_back`, c2-m1-a1, whose sandwich is
    (275/686) B <= u_n R_n <= (345/343) B). A common margin u_n >= m > 0 bounds every turn radius:
    R_n <= B / m. Checked: R m <= R u <= B.
    """
    R, u, m, B = (unknown(n, above=0) for n in ("R", "u", "m", "B"))
    with given(R * u <= B, u >= m, m > 0, R >= 0, example=[R == 3, u == 1, m == 1 / 2, B == 4]):
        return show(R * m <= B)


@theorem
def unbounded_radii_kill_the_margin():
    """Conversely: if the turn radii are unbounded above, R_n >= N at some turn with R_n u_n <= B,
    then u_n N <= B; letting N grow makes the margin arbitrarily small. Checked: N u <= R u <= B.
    """
    R, u, N, B = (unknown(n, above=0) for n in ("R", "u", "N", "B"))
    with given(R * u <= B, R >= N, N > 0, u >= 0, example=[R == 4, u == 1 / 4, N == 2, B == 1]):
        return show(N * u <= B)


@theorem
def one_turn_constant_serves_every_pair():
    """The inner pair may change. Write B_j > 0 for the turn constant of pair j (j = 0, 1, 2) and
    B* = max_j B_j. At a turn of any pair, R u <= B_j <= B*, so the single constant B* serves every
    pair, and a margin m gives R <= B*/m for every pair. Checked: R u <= B* directly.
    """
    R, u, Bj, Bstar = (unknown(n, above=0) for n in ("R", "u", "Bj", "Bstar"))
    with given(R * u <= Bj, Bj <= Bstar, example=[R == 2, u == 1, Bj == 3, Bstar == 5]):
        return show(R * u <= Bstar)


@theorem
def the_interface_dichotomy():
    """M1 (structural form) and the H route are one statement about the turn radii: with the turn
    identity R_n u_n <= B* fixed (one_turn_constant_serves_every_pair), M1 holds for an orbit iff
    sup_n R_n < infinity. So the M1 node splits into
      (P) bounded diameter  -- owned by H (its norm gives the bound and the floor), and
      (N) fixed-pair OS+ (limsup R_n = infinity, liminf R_n < infinity) -- owned here.
    Nothing in the split adds an assumption to D. The split is exhaustive because R_n is either
    bounded above or not.
    """
    return (
        a_margin_bounds_the_turn_radius()
        and unbounded_radii_kill_the_margin()
        and one_turn_constant_serves_every_pair()
    )


# ================================================================================================
# 2. U: the pair-size sandwich (with the McGehee deviation derived) and the far gap.
# ================================================================================================


@theorem
def the_pair_size_sandwich():
    """U, pair size. GMPS eq (11): rho~ = L^2 (1 - ec cos E). On the Thm 4.3 domain ec <= eps =
    O(Th^-3/2)
    and |L - L0| <= L0 d (derived in the_mcgehee_deviation_is_quadratic). With L0(1-d) <= L <=
    L0(1+d),
    0 <= ec <= eps, |cos E| <= 1:

        L0^2 (1-d)^2 (1-eps) <= rho~ <= L0^2 (1+d)^2 (1+eps).

    c1 = (1-d)^2 (1-eps), c2 = (1+d)^2 (1+eps) depend only on d, eps (so on Theta), not on time or
    on
    the symbol. This is the pair-size bound the symbolic dynamics uses.
    """
    L0, d, eps, L, ec, cE = (unknown(n) for n in ("L0", "d", "eps", "L", "ec", "cE"))
    with given(
        L0 > 0,
        d > 0,
        d < 1,
        eps > 0,
        eps < 1,
        L0 * (1 - d) <= L,
        L0 * (1 + d) >= L,
        ec >= 0,
        ec <= eps,
        cE <= 1,
        cE >= -1,
        example=[L0 == 2, d == 1 / 10, eps == 1 / 10, L == 2, ec == 1 / 20, cE == 1 / 2],
    ):
        return show(L * L * (1 - ec * cE) <= L0 * L0 * (1 + d) * (1 + d) * (1 + eps)) and show(
            L * L * (1 - ec * cE) >= L0 * L0 * (1 - d) * (1 - d) * (1 - eps)
        )


@theorem
def the_mcgehee_deviation_is_quadratic():
    """The exact input to U1 (GMPS 5.1, read): on the energy level J = -nu/(2 L0^2), in a
    neighborhood
    of x = y = 0, the pointwise identity L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2) holds. Dropping
    the higher order and putting rho^2 = x^2 + y^2 + (higher order), so |x|, |y| <= rho:

        |L - L0| <= rho^2 / (2 nu).

    This is the pointwise step: it is NOT accumulated drift. The only extra input is the FLOW
    premise
    U-esc that the far body's McGehee coordinates stay bounded, x^2 + y^2 <= rho^2, on every
    excursion
    of X -- the exact named step, which is not among GMPS's stated theorems about the map on the
    section.
    """
    L0, nu, x, y, rho = (unknown(n) for n in ("L0", "nu", "x", "y", "rho"))
    with given(
        2 * nu > 0,
        rho > 0,
        x * x <= rho * rho,
        y * y <= rho * rho,
        example=[L0 == 1, nu == 1, x == 1 / 2, y == 1 / 3, rho == 1],
    ):
        dev = (x * x - y * y) / (2 * nu)
        return show(dev <= rho * rho / (2 * nu)) and show(dev >= -(rho * rho) / (2 * nu))


@theorem
def the_pair_size_floor_is_positive():
    """c1 = (1-d)^2 (1-eps) > 0 for 0 < d, eps < 1: U's lower bound is a genuine floor, so the pair
    {0,1} never collides. This is the gap floor of the pair itself.
    """
    d, eps = (unknown(n) for n in ("d", "eps"))
    with given(d > 0, d < 1, eps > 0, eps < 1, example=[d == 1 / 10, eps == 1 / 10]):
        return show((1 - d) * (1 - d) * (1 - eps) > 0)


@theorem
def the_parabolic_periapsis_is_G_squared_over_two_mu():
    """The far body is near-parabolic with mass parameter mu (GMPS eq (8)) and angular momentum
    G ~ Theta (eq (16)). Its periapsis is r_p = G^2/(2 mu). So r_p >= 2 c2 L0^2 iff
    G^2 >= 4 mu c2 L0^2.
    """
    G, mu, c2, L0 = (unknown(n, above=0) for n in ("G", "mu", "c2", "L0"))
    with given(
        mu > 0, c2 > 0, 4 * mu * c2 * L0 * L0 <= G * G, example=[G == 2, mu == 1, c2 == 1, L0 == 1]
    ):
        return show(G * G / (2 * mu) >= 2 * c2 * L0 * L0)


@theorem
def the_far_gap_follows_from_a_threshold_on_G():
    """With G >= g0 and g0^2 >= 4 mu c2 L0^2, the far periapsis is r_p = G^2/(2 mu) >= 2 c2 L0^2
    >= 2 rho~. Since G = Theta - L + eta xi and L <= L0(1+d), this holds once Theta exceeds the
    explicit g0 + L0(1+d). That is U's far gap |Q| >= 2|q0-q1|, the second half of U. The all-t
    periapsis floor along a whole X-orbit is the join U2.
    """
    G, g0, mu, c2, L0 = (unknown(n, above=0) for n in ("G", "g0", "mu", "c2", "L0"))
    with given(
        mu > 0,
        c2 > 0,
        g0 <= G,
        g0 * g0 >= 4 * mu * c2 * L0 * L0,
        example=[G == 3, g0 == 2, mu == 1, c2 == 1, L0 == 1],
    ):
        return show(G * G / (2 * mu) >= 2 * c2 * L0 * L0)


# ================================================================================================
# 3. LS: symbol -> apocentre, existence only, and the CHECKED obstruction that no rate follows.
# ================================================================================================


@theorem
def a_shrinking_strip_increases_the_apocentre():
    """LS monotonicity. Let Phi be the apocentre as a strictly decreasing function of the proximity
    p
    to W^u(E_inf) = {p = 0}. If h_{n+1} <= h_n (GMPS Prop 6.4: the strip half-widths h_{1,n}^+
    decrease) then r_-(n+1) = Phi(h_{n+1}) >= Phi(h_n) = r_-(n). With Phi(p) = 1/p this is exact.
    """
    hn, hn1 = (unknown(n, above=0) for n in ("hn", "hn1"))
    with given(hn1 <= hn, hn > 0, hn1 > 0, example=[hn == 2, hn1 == 1]):
        return show(1 / hn1 >= 1 / hn)


@theorem
def a_strip_below_the_threshold_exceeds_any_target():
    """LS unboundedness. For any target T, Phi(p) = 1/p is decreasing and Phi(p_T) = 1/p_T > T, so
    h <= p_T gives Phi(h) = 1/h > T. Since h_{1,n}^+ -> 0 (Prop 6.4), for every target T there is N
    with h_{1,n}^+ < p_T for n > N, hence r_-(n) > T for n > N: r_-(n) -> infinity. Existence only.
    """
    T, pT, h = (unknown(n, above=0) for n in ("T", "pT", "h"))
    with given(pT > 0, h > 0, h <= pT, 1 / pT > T, example=[T == 2, pT == 1 / 3, h == 1 / 4]):
        return show(1 / h >= 1 / pT) and show(1 / h > T)


@theorem
def two_shrinking_widths_give_different_rates():
    """THE LS RATE OBSTRUCTION, checked exactly. GMPS Prop 6.4 states only that the strip
    half-widths
    h_{1,n}^+ -> 0 uniformly. Consider two width profiles, both positive, both decreasing, both
    tending to 0, so both satisfy the stated content:

        h^A_n = 2^-n      (fast),        h^B_n = 1/(n+1)   (slow).

    With the exact apocentre Phi(p) = 1/p the 10th-return apocentres are 2^10 = 1024 and 11. So the
    effective return count n(B) for a prescribed bound B is log2 B for h^A and B for h^B: no single
    rate is a consequence of the statement. The theorem names no rate; the task's demand for a named
    constant is therefore not met for LS by the published statement.
    """
    return (
        show(1 / (2**10) <= 1 / (2**9))
        and show(1 / (10 + 1) <= 1 / (9 + 1))
        and show(2**10 == 1024)
        and show(2**10 >= 11)
        and show((10 + 1) * 2**10 >= 11 * 2**10)
    )


# ================================================================================================
# 4. Scaling: NOHIT(d0) -> NOHIT(d) for any prescribed d.
# ================================================================================================


@theorem
def the_pair_axis_scales_like_a_length():
    """A pair of energy -W has Kepler axis a = m_i m_j/(2W). Under W -> W/s (s > 0), a -> s a: a
    length scales by s. So the window d scales by s and 'd small' is no loss.
    """
    mi, mj, W, s = (unknown(n, above=0) for n in ("mi", "mj", "W", "s"))
    with given(W > 0, s > 0, mi > 0, mj > 0, example=[mi == 2, mj == 1, W == 1, s == 3]):
        return show(mi * mj / (2 * (W / s)) == s * (mi * mj / (2 * W)))


@theorem
def K_is_scale_invariant():
    """K = 2 W M L^2 is unchanged by W -> W/s, L -> s^{1/2} L (L^2 -> s L^2). The whole gate, a
    condition on K, is therefore scale free.
    """
    W, M, L, s = (unknown(n, above=0) for n in ("W", "M", "L", "s"))
    with given(W > 0, s > 0, M > 0, L > 0, example=[W == 1, M == 4, L == 2, s == 9]):
        return show(2 * (W / s) * M * (s * L * L) == 2 * W * M * L * L)


@theorem
def the_scale_keeps_the_energy_negative():
    """E -> E/s with s > 0 keeps the energy sign: E < 0 iff E/s < 0. So E < 0 and NOHIT survive
    the scaling that turns NOHIT(d0) into NOHIT(d) for any prescribed d.
    """
    E, s = (unknown(n) for n in ("E", "s"))
    with given(s > 0, E < 0, example=[E == -1, s == 2]):
        return show(E / s < 0)


# ================================================================================================
# 5. The trip/turn dictionary.
# ================================================================================================


@theorem
def the_binding_at_a_turn():
    """At a turn (R' = 0) the binding is beta = 1/M - j/(2 M^2), i.e. 2 beta M^2 = 2 M - j (the peak
    identity of b4-o-oscillatory-cycle-calculus). The symbol of the return fixes beta.
    """
    M, beta, j = (unknown(n, above=0) for n in ("M", "beta", "j"))
    with given(M > 0, beta == 1 / M - j / (2 * M * M), example=[M == 4, j == 1, beta == 7 / 32]):
        return show(2 * beta * M * M == 2 * M - j)


@theorem
def a_small_binding_gives_a_high_turn():
    """If the binding is below b0, 4 b0 T = 3 and 4 beta M >= 3 (the peak sandwich), then M > T: a
    small symbol binding forces a turn above any prescribed height T. This is how LS feeds O2, and
    it
    is why the LS rate matters: without n(B) one cannot say how many returns to wait.
    """
    M, beta, b0, T = (unknown(n, above=0) for n in ("M", "beta", "b0", "T"))
    with given(
        4 * beta * M >= 3,
        4 * b0 * T == 3,
        beta < b0,
        T > 0,
        beta > 0,
        example=[M == 8, T == 1, beta == 1 / 8, b0 == 3 / 4],
    ):
        return show(M > T)


# ================================================================================================
# 6. The equal-inner-mass exact input, and the three NEW structural facts.
# ================================================================================================


@theorem
def equal_masses_give_half_fractions():
    """With s0 = m1/(m0+m1), s1 = m0/(m0+m1), m0 = m1 gives s0 = s1 = 1/2. This is the swap symmetry
    at the level of the far potential m0 m2/|Q + s0 q| + m1 m2/|Q - s1 q|.
    """
    m0, m1 = (unknown(n, above=0) for n in ("m0", "m1"))
    with given(m0 == m1, m0 > 0, example=[m0 == 3, m1 == 3]):
        return show(m1 / (m0 + m1) == 1 / 2) and show(m0 / (m0 + m1) == 1 / 2)


@theorem
def octupole_weight_vanishes_for_equal_masses():
    """If the octupole weight is N3 = c (m1 - m0) with c != 0, then m0 = m1 gives N3 = 0 (GMPS eq
    (46): A3 = -N3 (15/(64 sqrt2)) L0^{3/2}, so A3 = 0 too).
    """
    m0, m1, c = (unknown(n) for n in ("m0", "m1", "c"))
    with given(m0 == m1, c != 0, example=[m0 == 1, m1 == 1, c == 2]):
        return show(c * (m1 - m0) == 0)


@theorem
def octupole_weight_forces_equal_masses():
    """Conversely c (m1 - m0) = 0 with c != 0 gives m0 = m1: only equal masses kill N3."""
    m0, m1, c = (unknown(n) for n in ("m0", "m1", "c"))
    with given(c * (m1 - m0) == 0, c != 0, example=[m0 == 2, m1 == 2, c == 5]):
        return show(m0 == m1)


@theorem
def an_odd_function_vanishes_at_the_origin():
    """f(-z) = -f(z) at z = 0 gives f(0) = 0. Applied to L^[1] (odd by the swap): L^[1](0) = 0, so
    the equal-mass channel is a pure linear-in-z slope.
    """
    v = unknown("v")
    with given(v == -v, example=[v == 0]):
        return show(v == 0)


@theorem
def fixed_point_is_fifteen_times_the_bad_point():
    """GMPS: eta_bad = (1/24) X and the elliptic fixed point of S^j is (5/8) X share X, and
    (5/8) = 15 (1/24). So the fixed point is fifteen times the bad point, and both move to the
    origin
    when N3 = 0 (equal masses).
    """
    X = unknown("X")
    return show(15 * (X / 24) == (5 / 8) * X) and show((5 / 8) == 15 * (1 / 24))


@theorem
def exponent_count_matches_gmps():
    """The exponent (3m - l - 1)/2 of the 2^l-pole with first mean-anomaly harmonic m: octupole
    circular (l, m) = (3, 1) -> -1/2; quadrupole eta0 (2, 2) -> 3/2; quadrupole xi0 (2, 0) -> -3/2.
    These are the three leading powers b5 reads off GMPS.
    """
    return (
        show((3 * 1 - 3 - 1) / 2 == -1 / 2)
        and show((3 * 2 - 2 - 1) / 2 == 3 / 2)
        and show((3 * 0 - 2 - 1) / 2 == -3 / 2)
    )


@theorem
def annulus_margin_beats_the_error():
    """With u = sqrt(Th) > 0, if a u >= 4 C (a, C > 0) then a u^3 - 2 C u^2 >= (a/2) u^3. On the
    annulus D0 the first harmonic is of order a Th^(3/2) and the stated error is 2 C Th, so the
    margin is at least half, hence positive.
    """
    a, C, u = (unknown(n, above=0) for n in ("a", "C", "u"))
    with given(a * u >= 4 * C, example=[a == 1, C == 1, u == 4]):
        return show(a * u**3 - 2 * C * u**2 >= (a / 2) * u**3)


@theorem
def odd_remainder_controlled_by_its_derivative():
    """The Lipschitz bound |R1(z)| <= K |z| gives -K |z| <= R1(z) <= K |z|. This controls the odd
    remainder R1 of GMPS Prop 4.2 from its derivative bound |D R1| <= C Th: R1(0) = 0 by parity, and
    the mean value theorem gives K = 2 C Th.
    """
    R, K, z = unknown("R"), unknown("K", above=0), unknown("z")
    with given(abs(R) <= K * abs(z), example=[R == 1, K == 2, z == 1]):
        return show(-(K * abs(z)) <= R) and show(K * abs(z) >= R)


@theorem
def the_equal_mass_fixed_point_lies_outside_the_annulus():
    """NEW structural fact 1. For N3 = 0 the elliptic fixed point is at the origin (GMPS (47) with
    N3 = 0, or fixed_point_is_fifteen_times_the_bad_point with eta_bad = 0). The scattering domain
    (GMPS (44)) is D~ = D_{% Th^-3/2}(0,0) \\ D_{% Th^-2}(eta_bad), i.e. for equal masses the
    annulus
    D0 = { % Th^-2 <= |z| <= % Th^-3/2 } with % > 0. So 0 is NOT in D0: S^1 has no fixed point in
    the
    domain GMPS's Theorem 4.5/4.7 use. Checked: lo <= |z| and lo > 0 give |z| > 0.
    """
    lo, z = unknown("lo", above=0), unknown("z")
    with given(lo <= abs(z), lo > 0, example=[lo == 1, z == 2]):
        return show(abs(z) > 0)


@theorem
def the_leading_equal_mass_map_commutes_with_rotations():
    """NEW structural fact 2. On the domain xi0 = conj(eta0) (GMPS (47)) one has eta0 xi0 = |z|^2,
    so at A3 = 0 (equal masses) the leading scattering map GMPS (45) is
    z -> z - i c (Th~ + |z|^2)^-3 (A1 + 2 A2 |z|^2) z = z - i F(|z|^2) z, and the scalar F(|z|^2) is
    real. So the map is z -> (1 - i F(|z|^2)) z: to leading order a radial map composed with one
    fixed rotation, hence it commutes with every rotation z -> e^{i theta} z and sends each circle
    |z| = const to a concentric circle (the O(Th^-6) scaling is dropped). The program checks the
    scalar commutator R_theta (F z) = F (R_theta z) for R_theta = [[c,-s],[s,c]]; the radial form
    of (45) on the domain is the hand reading.
    """
    c, s, F, a, b = (unknown(n) for n in ("c", "s", "F", "a", "b"))
    lhs1, lhs2 = c * (F * a) - s * (F * b), s * (F * a) + c * (F * b)
    rhs1, rhs2 = F * (c * a - s * b), F * (s * a + c * b)
    return show(lhs1 == rhs1) and show(lhs2 == rhs2)


@theorem
def the_rotation_breaking_term_carries_N3():
    """NEW structural fact 3. The ONLY term of GMPS (45) that is not of the radial form f(|z|^2) z
    is
    the A3 term: a CONSTANT shift -i nu~ pi L0^4 (Th~ + |z|^2)^-3 A3 Th~^-2, which is not
    equivariant
    under z -> e^{i theta} z. GMPS (46) gives A3 = -N3 (15/(64 sqrt2)) L0^{3/2}, so A3 is
    proportional to N3, and for equal masses N3 = 0 forces A3 = 0. Hence the leading (45) map has no
    rotation-breaking term at all for equal masses; the break, if any, lives in R^1 - R^2.
    """
    A3, c, N3 = (unknown(n) for n in ("A3", "c", "N3"))
    with given(c * N3 == A3, N3 == 0, example=[A3 == 0, c == 3, N3 == 0]):
        return show(A3 == 0)


# ================================================================================================
# 7. Obstruction arithmetic.
# ================================================================================================


@theorem
def the_sandwich_constants_are_positive_and_ordered():
    """The J-G interface constant from c2-m1-a1: (275/686) B <= u_n R_n <= (345/343) B with
    275/686 > 0 and 345/343 > 0, and the two are ordered. Checked exactly.
    """
    return (
        show(275 * 686 > 0)
        and show(345 * 343 > 0)
        and show(275 * 343 <= 686 * 345)
        and show(275 * 343 == 94325)
    )


@theorem
def the_channel_splitting_exponent_gap():
    """THE T2 PRECISION OBSTRUCTION, the algebraic part. GMPS Prop 4.6 bounds the channel-specific
    remainder by R^j = O(Theta^-5, Theta^-4 |z|): a POLYNOMIAL error, with no lower bound and no
    computed difference R^1 - R^2. The only stated quantity that distinguishes the two channels is
    the elliptic-center offset GMPS (48),
    eta0^2 - eta0^1 = -(4/sqrt pi) L0^{1/2} Th~^{9/2} e^{-nu~ Th~^3/(3 L0^3)} (1 + O(Th^-1 ln^2
    Th)):
    the algebraic prefactor is Th~^{9/2}, i.e. the ratio to the error prefactor Th^-5 is Th~^{19/2},
    which GROWS, yet the offset is multiplied by an EXPONENTIAL factor. Exponential beats any
    polynomial (a standard fact, hand join J-exp below), so the offset lies far below the stated
    error. Moreover (48) vanishes at N3 = 0 (equal masses), where the two elliptic centers coincide
    at the origin, so the rotation-breaking content of the channel difference is not determined by
    the stated bounds. Checked: 9/2 + 5 = 19/2 > 0.
    """
    return show(9 / 2 + 5 == 19 / 2) and show(19 / 2 > 0)


# ================================================================================================
# 8. The joins no program here checks (named sorries).
# ================================================================================================


@theorem
def gmps_setting_and_theorem_1_4():
    """GMPS setting (Thms 1.3, 1.4; Sec. 1.1, 3, 4; read). Masses m0 != m1; energy level
    K~ = -nu/(2 L0^2), L0 in [1/2, 2]; total angular momentum Theta >> 1; the pair {0,1} near
    circular with ec = O(Theta^{-3/2}); the far body near parabolic with G ~ Theta. Theorem 1.4: a
    section Pi, a number M and a set X exist so that P^M on X is topologically conjugate to the
    shift
    on N^Z times a circle rotation, and the oscillatory orbits of Thm 1.3 lie in X. Read
    (statements);
    proofs of Sec. 5, 7, 9-12, App. A, B not read.
    """
    return sorry("GMPS Thms 1.3, 1.4 and the Sec. 1.1-4 setting, read; proofs not read")


@theorem
def gmps_scattering_map_expansion_structure():
    """GMPS Thm 4.5 (45), (46), (47); Prop 4.6 (49), (50); Thm 4.7 (51). Read as statements this
    pass:
    S^j(eta0, xi0) = (eta0, xi0) - i nu~ pi L0^4 (Th~ + eta0 xi0)^-3
    [(A1 eta0 + 2 A2 eta0^2 xi0 + A3 Th~^-2), (A1 xi0 + 2 A2 eta0 xi0^2 + A3 Th~^-2)] + R^j,
    A1 = 3N2/(8L0), A2 = -3N2/(16 L0^2), A3 = -N3 (15/(64 sqrt2)) L0^{3/2}, and around the
    elliptic centers
    z0^j (with mu_j = e^{i omega_j}, omega_j = nu~ pi L0^4 A1 Th~^-3 + O(Th^-4)) the expansion
    carries
    the third-order twist T Th~^-3 |z|^2 z with T = -4 i nu~ pi L0^4 A2 + O(Th^-1) != 0. The twist
    T |z|^2 z is itself rotation-equivariant, so the only center offset is (48). Read (statements).
    """
    return sorry("GMPS (45)-(51), read; proofs of Sec. 9-10 not read")


@theorem
def gmps_channel_difference_precision():
    """GMPS Prop 4.6 (read): R^j(eta0,xi0) = O(Theta^-5, Theta^-4 |eta0|) and |D^k R^j| <= C(k)
    Theta^-5.
    So the two channels share the explicit (45) form and their difference S^1 - S^2 = R^1 - R^2 is
    bounded only by a POLYNOMIAL Theta^-5. Read (statement)."""
    return sorry("GMPS Prop 4.6: the polynomial precision floor on the channel difference")


@theorem
def U_esc_excursion_stays_far():
    """U-esc, the exact named FLOW premise of U1: on every orbit of X and for all real t, the far
    body's McGehee coordinates stay bounded, x^2 + y^2 <= rho^2, equivalently the far-body periapsis
    along an excursion is at least 2/rho^2. This is a property of the FLOW between sections, not of
    the map P^M on the section that GMPS state in Thm 1.4; it would follow from X subset Q^2_delta
    compact (Thm 6.3) together with the identification of the block coordinate p with the McGehee x
    (Thm 5.2's change of variables Phi), which is the composition NOT carried out in GMPS's stated
    theorems. Read (Thms 5.2, 6.3); the composition is the join."""
    return sorry("U-esc: the far body stays McGehee-bounded on every excursion (flow premise)")


@theorem
def U1_pair_size_for_all_time():
    """U1 (all-t half of U). For every point of X and every real t, L = L0 + (x^2-y^2)/(2 nu) + O2
    (GMPS 5.1, pointwise) and ec = O(Theta^{-3/2}) give the sandwich of part 2 with the named c1,
    c2,
    once U-esc bounds x^2+y^2. Composing U-esc with the_mcgehee_deviation_is_quadratic and
    the_pair_size_sandwich is the arithmetic; the flow premise is the join. READ (eq (11), Sec. 5.1,
    Thm 4.3)."""
    return sorry("U1: c1 L0^2 <= rho~ <= c2 L0^2 for all t on X, from GMPS 5.1, Thm 4.3 + U-esc")


@theorem
def U2_far_gap_for_all_time():
    """U2. For every point of X and every t, r~ >= c Theta^2 > 2 rho~, i.e. |Q| >= 2 |q0 - q1|. The
    far angular momentum G ~ Theta is conserved and the energy near zero, so the periapsis is
    ~ G^2/(2 mu) ~ Theta^2; the perturbative estimates (Thms 4.5, 5.4) keep it there for all time.
    READ (Sec. 3.1 regime; Thm 5.4). The all-t periapsis floor along a whole X-orbit is the join."""
    return sorry("U2: |Q| >= 2|q0-q1| for all t on X, from GMPS Sec. 3.1, Thm 4.5, Thm 5.4")


@theorem
def LS_symbol_to_apocentre():
    """LS. Prop 6.4 gives rectangles H_n with half-widths h_{1,n}^+ -> 0 uniformly in n and H_n ->
    {p=0};
    the paragraph after Thm 6.3 says the larger the symbol the closer the strip to the invariant
    manifolds of infinity. With part 3 this gives increasing r_- <= r_+ with r_-(n) -> infinity and
    the apocentre on the n-th return in [r_-(n), r_+(n)]. READ (Prop 6.4, Thm 5.2, the text after
    Thm 6.3). The rate of h_{1,n}^+ -> 0 is not fixed: see
    two_shrinking_widths_give_different_rates."""
    return sorry("LS: symbol -> apocentre, from Prop 6.4; no rate for h_{1,n}^+ -> 0 in GMPS")


@theorem
def H_bounded_diameter_input():
    """The H-side input to the M1/H interface. H (the active subproblem under M1 of LEAF_B.md)
    supplies, for the stated family, a bound on the diameter of every safe prefix, equivalently a
    positive margin m at every turn (part 1). This leaf does not prove H, and edits no H file; it
    states the interface only: H's output is the (P) branch of the dichotomy, of the exact form
    sup_n R_n <= B/m. OPEN, and owned by the separate H fleet."""
    return sorry("H: diameter bound / common turn margin (P) -- the separate H fleet's obligation")


@theorem
def T1_two_channels_on_D0():
    """For m0 = m1 and every m2 > 0, GMPS Thm 4.5 holds on the annulus D0 without its fixed-point
    clause: two homoclinic channels and symplectic scattering maps of the form (45) with A3 = 0,
    each
    odd. Statement read; proof (GMPS Sec. 9.1) not read. Fine (45) is available for equal masses;
    the
    fixed-point clause is not, because the center is at the origin, outside D0
    (the_equal_mass_fixed_point_lies_outside_the_annulus)."""
    return sorry("T1: GMPS Thm 4.5 on D0, no fixed-point clause")


@theorem
def T2_rotation_breaking_simple_zero():
    """In action-angle coordinates (phi, J) of S^1 on D0, Delta_J(phi, J) = J(S^2 o (S^1)^-1) - J
    has
    a SIMPLE zero in phi at some J, with |d_phi Delta_J| larger than the error in d_phi Delta_J,
    i.e.
    the rotation-breaking part survives to relative accuracy o(Theta^-3). OPEN BIFURCATION STEP, new
    mathematics. Two obstructions are checked here: (i) the leading (45) map is rotation-equivariant
    for equal masses (the_leading_equal_mass_map_commutes_with_rotations) and its only
    non-equivariant term carries N3 = 0 (the_rotation_breaking_term_carries_N3), so the break is
    confined to R^1 - R^2; (ii) the explicit (45) part is common to both channels, and GMPS bound
    the difference R^1 - R^2 only by a polynomial Theta^-5 with no lower bound (Prop 4.6), while the
    only channel-distinguishing quantity they compute (the center offset (48)) vanishes at N3 = 0
    (the_channel_splitting_exponent_gap)."""
    return sorry("T2: rotation-breaking simple zero of Delta_J (open step, new mathematics)")


@theorem
def T3_isolating_block_at_a_zero():
    """The isolating block and return map of GMPS Thm 4.7 (2)-(3) placed at a simple zero of Delta_J
    (instead of at an elliptic fixed point of S^1). It is NOT simply GMPS Thm 4.7 read off:
    (47),(48)
    give the two elliptic centers z0^1 != z0^2, and the hyperbolicity of the block is created by the
    center OFFSET together with the rotation-equivariant twist T |z|^2 z (Prop 4.6). At N3 = 0 the
    centers coincide at the origin (outside D0), so this offset is gone and the block needs the
    rotation-breaking zero of T2. Statement read (b5); GMPS Sec. 9.2, 5-10 not read."""
    return sorry("T3: block at a Delta_J zero -- needs the T2 offset; GMPS Sec. 9.2, 5-10 not read")


@theorem
def T4_uniform_gap_floor():
    """On the invariant set of the block, |Q| >= 2 |q| and |q| >= d > 0 for all time (U, = J-G of
    c5-s2tail-A1). OPEN; shared with the unequal-mass route. Parts 2 and 4 give the arithmetic and
    the scaling; the all-t control is the join."""
    return sorry("T4: uniform pair-size and gap floor U (= J-G)")


# ================================================================================================
# 9. The interface lemma, conditional on the named joins, and the precise obstruction.
# ================================================================================================


@theorem
def the_m1_h_interface_reduction():
    """b4-o-oscillatory-c9-m1-interface, as a reduction. The M1/H interface splits M1 into (P)
    bounded diameter (the H fleet) and (N) fixed-pair OS+ (this node), meeting on the turn-radius
    identity (part 1). (N) is supplied by the GMPS symbolic dynamics with U (pair size + far gap,
    parts 2, 4) and LS (symbol -> apocentre, part 3) and the dictionary (part 5); for equal inner
    masses it additionally needs T1 to T4 (part 6, T2 the open step). Nothing here proves U, LS, the
    H input or T1-T4: they are the named sorries above. The exact algebra of the interface is
    checked.
    """
    return (
        the_interface_dichotomy()
        and the_pair_size_sandwich()
        and the_mcgehee_deviation_is_quadratic()
        and the_pair_size_floor_is_positive()
        and the_parabolic_periapsis_is_G_squared_over_two_mu()
        and the_far_gap_follows_from_a_threshold_on_G()
        and a_shrinking_strip_increases_the_apocentre()
        and a_strip_below_the_threshold_exceeds_any_target()
        and the_pair_axis_scales_like_a_length()
        and K_is_scale_invariant()
        and the_scale_keeps_the_energy_negative()
        and the_binding_at_a_turn()
        and a_small_binding_gives_a_high_turn()
        and equal_masses_give_half_fractions()
        and octupole_weight_vanishes_for_equal_masses()
        and octupole_weight_forces_equal_masses()
        and an_odd_function_vanishes_at_the_origin()
        and fixed_point_is_fifteen_times_the_bad_point()
        and exponent_count_matches_gmps()
        and annulus_margin_beats_the_error()
        and odd_remainder_controlled_by_its_derivative()
        and the_equal_mass_fixed_point_lies_outside_the_annulus()
        and the_leading_equal_mass_map_commutes_with_rotations()
        and the_rotation_breaking_term_carries_N3()
        and the_sandwich_constants_are_positive_and_ordered()
        and the_channel_splitting_exponent_gap()
        and gmps_setting_and_theorem_1_4()
        and gmps_scattering_map_expansion_structure()
        and gmps_channel_difference_precision()
        and U_esc_excursion_stays_far()
        and U1_pair_size_for_all_time()
        and U2_far_gap_for_all_time()
        and LS_symbol_to_apocentre()
        and H_bounded_diameter_input()
        and T1_two_channels_on_D0()
        and T2_rotation_breaking_simple_zero()
        and T3_isolating_block_at_a_zero()
        and T4_uniform_gap_floor()
    )


@theorem
def the_precise_obstruction_for_both_residuals():
    """THE PRECISE OBSTRUCTION this pass establishes, checked where it is arithmetic.

    r49 (U/LS).
      U is NOT one read-only join: it is the composition of three named GMPS read statements
      (the pointwise McGehee relation of 5.1, ec = O(Theta^{-3/2}) of Thm 4.3, eq (11)) with the one
      FLOW premise U-esc: the far body's McGehee coordinates stay bounded on every excursion. U-esc
      is not in Thm 1.4 (a statement about the map P^M on the section); it would need X compact in
      the
      block (Thm 6.3) composed with Thm 5.2's coordinate change. So the blocking step is named
      exactly,
      not hidden in "U is a join".
      LS exists but carries NO rate (two_shrinking_widths_give_different_rates): the stated content
      "h_{1,n}^+ -> 0 uniformly" is satisfied by width profiles with arbitrarily different rates, so
      no n(B) follows, and O2's demand for a named constant is not met by GMPS.

    r50 (equal-mass T1-T4).
      T1's fine print of (45) is available (A3 = 0), but the FIXED-POINT clause is not, because the
      elliptic center is at the origin, outside D0 (structural fact 1). In the unequal-mass case the
      GMPS block hyperbolicity is created by the center offset z0^1 - z0^2 (48) together with the
      rotation-equivariant twist T|z|^2 z; at N3 = 0 the offset (48) vanishes (z0^1 = z0^2 = 0, the
      origin, outside D0), so the block needs a rotation-breaking zero (T2). T2 is not determined by
      GMPS's stated results: the explicit (45) part is common to both channels and rotation-
      equivariant (structural facts 2, 3, since A3 = 0), so S^1 - S^2 = R^1 - R^2, and GMPS bound
      R^j only by a polynomial Theta^-5 with no lower bound and compute no difference (Prop 4.6). So
      T2 is not a reading of GMPS; it is new mathematics. Nothing here closes T2.

    The alternative (mass-agnostic) route resolves r50 WITHOUT T2 but needs H-loop and H-N, which
    c1-note143 shows are open and are NOT the theorem's hypotheses. So the equal-mass case is not
    cheaper than the unequal case; it needs T4 = U as well. No node O1, O2 or O3 closes.
    """
    return (
        the_interface_dichotomy()
        and the_pair_size_sandwich()
        and the_mcgehee_deviation_is_quadratic()
        and the_pair_size_floor_is_positive()
        and the_parabolic_periapsis_is_G_squared_over_two_mu()
        and the_far_gap_follows_from_a_threshold_on_G()
        and a_shrinking_strip_increases_the_apocentre()
        and a_strip_below_the_threshold_exceeds_any_target()
        and two_shrinking_widths_give_different_rates()
        and the_pair_axis_scales_like_a_length()
        and K_is_scale_invariant()
        and the_scale_keeps_the_energy_negative()
        and the_binding_at_a_turn()
        and a_small_binding_gives_a_high_turn()
        and equal_masses_give_half_fractions()
        and octupole_weight_vanishes_for_equal_masses()
        and octupole_weight_forces_equal_masses()
        and an_odd_function_vanishes_at_the_origin()
        and fixed_point_is_fifteen_times_the_bad_point()
        and exponent_count_matches_gmps()
        and annulus_margin_beats_the_error()
        and odd_remainder_controlled_by_its_derivative()
        and the_equal_mass_fixed_point_lies_outside_the_annulus()
        and the_leading_equal_mass_map_commutes_with_rotations()
        and the_rotation_breaking_term_carries_N3()
        and the_sandwich_constants_are_positive_and_ordered()
        and the_channel_splitting_exponent_gap()
        and gmps_setting_and_theorem_1_4()
        and gmps_scattering_map_expansion_structure()
        and gmps_channel_difference_precision()
        and U_esc_excursion_stays_far()
        and U1_pair_size_for_all_time()
        and U2_far_gap_for_all_time()
        and LS_symbol_to_apocentre()
        and H_bounded_diameter_input()
        and T1_two_channels_on_D0()
        and T2_rotation_breaking_simple_zero()
        and T3_isolating_block_at_a_zero()
        and T4_uniform_gap_floor()
    )


# Prints:
#
#     M1/H interface: R u <= B*; margin m -> R <= B*/m; unbounded radii -> u_n -> 0;
#     U sandwich and far gap (deviation derived, flow premise named);
#     LS existence only: two shrinking widths, different rates;
#     scaling E<0; small binding -> high turn; equal-mass input; three rotation-equivariance facts;
#     obstruction arithmetic: ok
#
@main
def show_the_interface():
    print("M1/H interface: R u <= B*; margin m -> R <= B*/m; unbounded radii -> u_n -> 0;")
    print("U sandwich and far gap (deviation derived, flow premise named);")
    print("LS existence only: two shrinking widths, different rates;")
    print(
        "scaling E<0; small binding -> high turn; equal-mass input; three "
        "rotation-equivariance facts;"
    )
    print("obstruction arithmetic: ok")
