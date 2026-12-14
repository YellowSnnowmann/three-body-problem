"""Checks for the lemma b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.

The lemma. Conditional on the uniform control U (supplied by b4-m1-margin-b1) and the
symbol-size law LS (supplied by b4-m1-margin-b2), prove the GMPS dictionary
  (a) the nearest pair is {0, 1} for all time,
  (b) the pair size lies in [(27/64) L0^2, (125/64) L0^2], hence NOHIT(d) for d <= c1 L0^2,
  (d) E < 0, planar, outside every inclination band below a right angle (and the secular band
      under the checked inequality),
and the corrected (c') (the version M1 needs; the strong (c) needs the extra hypothesis SEC):
an orbit of X with a forward-unbounded symbol has infinitely many trips beyond S1, all on the
same pair, with liminf u_n = 0.  Conclude a real planar start with m0 != m1, E < 0, NOHIT(d),
the same nearest pair at every turn, limsup R_n = infinity and liminf R_n finite.

Source read for this leaf: A. Guardia, P. Martin, A. Paradela, T. M. Seara, "Hyperbolic dynamics
and oscillatory motions in the 3 Body Problem", arXiv:2207.14351v1, read through the local
pdftotext copy /home/ubuntu/gmps-src/gmps.txt. Read directly here: section 2.2-2.6 (the outline);
section 3.1-3.2 (Jacobi, Poincare, the Hamiltonian (16)); section 4.1 (Lemma 4.1, the homoclinic
parameterization (23), r~ = G0^2 rhat_h(u) with rhat_h(u) >= 1/2, the radial equation (22));
section 5.1-5.2 (the McGehee change r~ = 2/x^2, L = L0 + (x^2-y^2)/(2 nu) + O2, Theorem 5.2,
Theorem 5.4(1)); section 6.1-6.2 (the return map, Theorem 6.1, Theorem 6.3, Propositions 6.4 and
6.5, and the paragraph after 6.5 on bounded and unbounded symbols). NOT read here: the proofs of
sections 7 to 12 and Appendices A to C. Nothing below rests on an unread proof.

The two analytic inputs U and LS were bare `sorry`s in the previous version of this leaf. They are
now supplied by the sibling leaves b4-m1-margin-b1 (U, residual m1-margin-r10) and
b4-m1-margin-b2 (LS, residual m1-margin-r11), and are named here as the two reads
`U_from_b1_uniform_control` and `LS_from_b2_symbol_size`. Each rests in turn on GMPS reads with
named residuals (b1's open floor residual (J-CA)
`the_far_body_stays_beyond_theta_squared_over_sixteen`, which b1 records as an open estimate at the
closest approach `u = 0`; b2's Lemma 11.1 / Theorem 5.4(1) / Proposition 6.4 reads). The status of
U's outer half (b1 versus b4-s2-tail) is discussed in section 5 of the .md: b1 calls the floor open
at `u = 0`, and this leaf reads the same step as a GMPS section 4.1/6.2 join; either way it is not
closed.

What the program checks, for every case (unknowns, not samples), by exact rational arithmetic:
  * (a) the triangle inequality: if |Q| >= 2 |q| then each of the two outer gaps exceeds |q|;
  * (b) the Kepler formula rho~ = L^2 (1 - e cos E) with L in [3/4 L0, 5/4 L0] and e <= 1/4 gives
        (27/64) L0^2 <= rho~ <= (125/64) L0^2;
  * (d) e^2 <= 4 N from e^2 L^2 = 2 L N - N^2, and the secular band test N Theta^3 <= rho^2 with
        4 rho^2 < (1 - delta^2) Theta^3 gives e^2 < 1 - delta^2 (rho the fixed GMPS Thm 5.4 small
        constant, not the pair radius); the inclination cos^2 i = 1;
  * the far-body ratio |Q| >= 2 |q| from the pericentre threshold Theta^2/16 >= 2 kappa rho~_max/mu;
  * the scaling x -> s x, t -> s^{3/2} t keeps E < 0 and lifts every gap by s;
  * the turn sandwich (275/686) B <= u R <= (345/343) B sends u below any e along R -> infinity.

Joins no program checks (each a named `sorry` where used):
  * U_from_b1_uniform_control (b1): pair size, nearest pair and gap bounds for all t, all symbols;
  * LS_from_b2_symbol_size (b2): r_-(n) -> infinity;
  * GMPS Theorems 1.3 and 1.4 (statements read);
  * the repo trip/turn structure beyond S1 (R'' < 0, one apocentre per trip);
  * the a1 turn sandwich;
  * planarity is flow-invariant;
  * the symbol-sequence choice that realises limsup = infinity and liminf finite at once.

Run `uv run chemlean --sorries` on this file to list the sorries.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================

# (a) The nearest pair.  Jacobi: Q = q2 - (m0 q0 + m1 q1)/(m0+m1), q = q1 - q0.
# q2 - q0 = Q + sigma0 q, q2 - q1 = Q - sigma1 q, sigma0 + sigma1 = 1, sigma0, sigma1 > 0.
# If |Q| >= 2 |q| then |q2 - q0| >= |Q| - sigma0 |q| > |q| and likewise for q2 - q1.
# ==================================================================================================


_R, _r, _s0, _s1 = (
    unknown("R"),
    unknown("r", above=0),
    unknown("sigma0", above=0),
    unknown("sigma1", above=0),
)


@theorem
def the_other_gap_exceeds_the_pair_when_the_far_body_is_twice_as_far():
    """R = |Q| >= 2 r, r = |q| > 0, sigma0 + sigma1 = 1, sigma0, sigma1 > 0.

    Then R - sigma0 r > r, so |q2 - q0| >= R - sigma0 r > r = |q1 - q0|; symmetrically for
    |q2 - q1|. Hence the nearest pair is {0, 1} whenever the far body is twice as far.
    """
    with given(
        2 * _r <= _R,
        _s0 + _s1 == 1,
        _s1 > 0,
        example=[_R == 3, _r == 1, _s0 == 1 / 2, _s1 == 1 / 2],
    ):
        # Both outer gaps: |q2-q0| >= R - sigma0 r and |q2-q1| >= R - sigma1 r.  sigma0, sigma1 > 0
        # and sigma0 + sigma1 = 1 put both below 1, so each exceeds r.
        return show(_R - _s0 * _r > _r) and show(_R - _s1 * _r > _r)


# ==================================================================================================

# (b) The pair size.  Kepler (GMPS eq (11)): rho~ = L^2 (1 - e cos E), rho~ the scaled pair radius
# mu1 m0 m1 |q|.  On X, L in [L0(1-eps), L0(1+eps)] with eps = 1/4 and e <= 1/4 (both from U, b1).
# ==================================================================================================


_rho, _L, _L0, _e, _cE, _eps, _emax = (
    unknown(n) for n in ("rho_t", "L", "L0", "e", "cE", "eps", "emax")
)


@theorem
def the_pair_distance_lies_between_the_two_ends():
    """rho~ = L^2 (1 - e cos E), L0 > 0, 0 < eps < 1, 0 <= e_max < 1, L in [L0(1-eps), L0(1+eps)],
    0 <= e <= e_max, cos E in [-1, 1] give
    (1-eps)^2 (1-e_max) L0^2 <= rho~ <= (1+eps)^2 (1+e_max) L0^2.
    These are c1 L0^2 and c2 L0^2 of the dictionary; they depend only on L0, eps, e_max, i.e. on
    the masses and the section data -- not on t and not on the symbol.
    """
    with given(
        _L0 > 0,
        _eps > 0,
        _eps < 1,
        _emax >= 0,
        _emax < 1,
        _L0 * (1 - _eps) <= _L,
        _L0 * (1 + _eps) >= _L,
        _e >= 0,
        _e <= _emax,
        _cE >= -1,
        _cE <= 1,
        _rho == _L * _L * (1 - _e * _cE),
        example=[
            _L0 == 1,
            _eps == 1 / 2,
            _emax == 1 / 2,
            _L == 1,
            _e == 1 / 2,
            _cE == 0,
            _rho == 1,
        ],
    ):
        a = show(_L0 * _L0 * (1 + _eps) * (1 + _eps) >= _L * _L)
        b0 = show(_e * _cE <= _e)
        b = show(_e * _cE <= _emax)
        bc = show(-(_e * _cE) <= _emax)
        c = show(1 - _e * _cE >= 1 - _emax)
        cu = show(1 - _e * _cE <= 1 + _emax)
        d = show(_rho <= _L * _L * (1 + _emax))
        d2 = show(_rho <= (1 + _eps) ** 2 * (1 + _emax) * _L0**2)
        e1 = show(_L0 * _L0 * (1 - _eps) * (1 - _eps) <= _L * _L)
        e3 = show(_rho >= _L * _L * (1 - _emax))
        em = show(
            _L * _L * (1 - _emax) >= _L0 * _L0 * (1 - _eps) * (1 - _eps) * (1 - _emax),
            using=[_L0 * _L0 * (1 - _eps) * (1 - _eps) <= _L * _L, 1 - _emax >= 0],
        )
        e4 = show(
            _rho >= (1 - _eps) ** 2 * (1 - _emax) * _L0**2,
            using=[
                _rho >= _L * _L * (1 - _emax),
                _L * _L * (1 - _emax) >= _L0 * _L0 * (1 - _eps) * (1 - _eps) * (1 - _emax),
            ],
        )
        return a and b0 and b and bc and c and cu and d and d2 and e1 and e3 and em and e4


@theorem
def the_pair_size_constants_are_27_and_125_over_64():
    """With eps = 1/4 and e_max = 1/4 the two constants are exact fractions:
    (1 - 1/4)^2 (1 - 1/4) = 27/64 and (1 + 1/4)^2 (1 + 1/4) = 125/64.  These are b1's c1, c2."""
    return (1 - Q(1, 4)) ** 2 * (1 - Q(1, 4)) == Q(27, 64) and (1 + Q(1, 4)) ** 2 * (
        1 + Q(1, 4)
    ) == Q(125, 64)


# ==================================================================================================

# (d) The eccentricity and the polar band.  e^2 L^2 = 2 L N - N^2 with N = |eta|^2 (GMPS (10),
# (15)).  The secular band constant is h = sqrt(1 - e^2) cos i; in the plane cos i = 1, so
# h^2 = 1 - e^2 and Z_delta = {h^2 <= delta^2}.
# ==================================================================================================


_e2, _N, _Th3, _rho2, _d2 = (unknown(n) for n in ("e2", "N", "Theta3", "rho2", "delta2"))


@theorem
def the_eccentricity_is_at_most_twice_the_poincare_modulus():
    """e^2 L^2 = 2 L N - N^2, L >= 1/2, 0 <= N <= 2 L give e^2 <= 4 N.  So e <= 2 |eta|.
    On X, |eta| <= rho_* Theta^{-3/2} + C Theta^{-3} ln Theta (U), so e -> 0 uniformly.
    """
    with given(
        _L > 0,
        _L >= 1 / 2,
        _N >= 0,
        _N <= 2 * _L,
        _e2 * _L * _L == 2 * _L * _N - _N * _N,
        example=[_L == 1, _N == 1 / 2, _e2 == 3 / 4],
    ):
        a = show(2 * _L * _N - _N * _N <= 2 * _L * _N)
        b = show(_e2 * _L * _L <= 2 * _L * _N)
        c = show(_e2 <= 2 * _N / _L)
        d = show(2 * _N / _L <= 4 * _N)
        return a and b and c and d and show(_e2 <= 4 * _N)


@theorem
def outside_the_polar_band_when_the_poincare_modulus_is_small():
    """e^2 <= 4 N, N Theta^3 <= rho2, Theta^3 > 0 and 4 rho2 < (1 - delta^2) Theta^3 give
    e^2 < 1 - delta^2, i.e. h^2 = 1 - e^2 > delta^2: the orbit is outside the secular band
    Z_delta = {h^2 <= delta^2}.  Here rho2 is the fixed small constant rho^2 of GMPS Theorem 5.4
    (depending only on the masses and L0), NOT the pair radius rho~; N Theta^3 <= rho2 is U's
    bound N = |eta|^2 <= rho^2 Theta^{-3}.  The theorem is abstract in rho2, so this is a naming
    clarification, not a hypothesis.
    """
    with given(
        _e2 <= 4 * _N,
        _N * _Th3 <= _rho2,
        _Th3 > 0,
        4 * _rho2 < (1 - _d2) * _Th3,
        example=[_N == 1 / 100, _Th3 == 100, _rho2 == 1, _d2 == 0, _e2 == 1 / 100],
    ):
        a = show(_rho2 / _Th3 >= _N)
        b = show(4 * _rho2 / _Th3 >= 4 * _N)
        c = show(4 * _rho2 / _Th3 < 1 - _d2)
        return a and b and c and show(_e2 < 1 - _d2)


_ci2, _sd2 = unknown("cos2_i"), unknown("sin2_delta")


@theorem
def a_planar_orbit_is_outside_every_inclination_band_below_a_right_angle():
    """The inclination reading of Z_delta is {cos^2 i <= sin^2 delta}.  A planar orbit has
    cos^2 i = 1, so it is outside for every delta with sin^2 delta < 1 (every delta < pi/2).
    """
    with given(_ci2 == 1, _sd2 < 1, example=[_ci2 == 1, _sd2 == 0]):
        return show(_ci2 > _sd2)


# ==================================================================================================

# (a) again, quantitatively: the far-body ratio |Q| >= 2 |q| from the pericentre (b1).
# GMPS units: |Q| = r~ / kappa, |q| = rho~ / (mu1 m0 m1), r~ >= Theta^2/16 (b1's pericentre),
# rho~ <= (125/64) L0^2.  The threshold is uniform in t and in the symbol.
# ==================================================================================================


_Q, _qd, _rr, _rhot, _kappa, _mu, _L0b, _th16 = (
    unknown(n, above=0)
    for n in ("Q", "qd", "r_t", "rho_t", "kappa", "mu1 m0 m1", "L0", "Theta^2 over 16")
)


@theorem
def the_pericentre_threshold_gives_the_ratio():
    """R = r~ / kappa, |q| = rho~ / mu with mu = mu1 m0 m1, r~ >= Theta^2/16,
    Theta^2/16 >= 2 kappa (125/64) L0^2 / mu, and rho~ <= (125/64) L0^2 give R >= 2 |q|.  This is
    b1's step 4: the far-body pericentre (GMPS Lemma 4.1, eq (20), Thm 4.3) passes to the nearest
    pair.
    """
    with given(
        _th16 >= 2 * _kappa * Q(125, 64) * _L0b * _L0b / _mu,
        _rr >= _th16,
        _rhot <= Q(125, 64) * _L0b * _L0b,
        _kappa * _Q == _rr,
        _mu * _qd == _rhot,
        example=[
            _Q == 4,
            _qd == 1,
            _kappa == 1,
            _mu == 1,
            _rr == 4,
            _rhot == 1,
            _L0b == 1,
            _th16 == 4,
        ],
    ):
        return show(2 * _qd <= _Q)


# ==================================================================================================

# The scaling x -> s x, t -> s^{3/2} t (masses and G fixed) keeps E < 0 and lifts every gap by s.
# It turns NOHIT(c1 L0^2) into NOHIT(d) for any prescribed d > 0.
# ==================================================================================================


_E, _s, _Es = unknown("E"), unknown("s", above=0), unknown("E_scaled")


@theorem
def the_scaled_energy_keeps_its_sign():
    """E < 0 and E_scaled = E / s with s > 0 give E_scaled < 0.  Kinetic scales as s^{-1},
    potential as s^{-1}, so the sign is kept.
    """
    with given(_E < 0, _Es == _E / _s, example=[_E == -1, _s == 2, _Es == -1 / 2]):
        return show(_Es < 0)


_g0, _d, _s2 = unknown("g0", above=0), unknown("d", above=0), unknown("s2", above=0)


@theorem
def the_floor_scales_to_the_hit_distance():
    """Every gap is at least g0 > 0 at scale 1.  With s = d / g0 > 0 the scaled gaps are at
    least s g0 = d, so NOHIT(d) holds.  The same s keeps E < 0 (previous theorem).
    """
    with given(_s2 * _g0 == _d, _g0 > 0, _d > 0, example=[_g0 == 2, _d == 1, _s2 == 1 / 2]):
        return show(_s2 > 0) and show(_s2 * _g0 >= _d)


# ==================================================================================================

# The margin along unbounded turns.  The a1 turn sandwich at a far turn beyond S1 is
# (275/686) B <= u R <= (345/343) B.  A subsequence with R -> infinity sends u below any e > 0.
# ==================================================================================================


_u, _B, _R, _m = unknown("u"), unknown("B", above=0), unknown("R", above=0), unknown("m", above=0)


@theorem
def a_far_turn_margin_below_e_for_a_large_turn_radius():
    """u <= (345/343) B / R and R >= (345/343) B / m with B, R, m > 0 give u <= m.  So along a
    subsequence of turns with R_n -> infinity, for every m > 0 some turn has u_n <= m: no common
    positive margin exists.
    """
    with given(
        _u <= 345 * _B / (343 * _R),
        345 * _B / (343 * _m) <= _R,
        example=[_B == 1, _R == 2, _m == 1, _u == 1 / 2],
    ):
        a = show(_m >= 345 * _B / (343 * _R))
        return a and show(_u <= _m)


# ==================================================================================================

# The named joins.  Each is a step no program checks.  U and LS are the two analytic inputs,
# supplied by the sibling leaves b4-m1-margin-b1 and b4-m1-margin-b2 (each conditional on GMPS
# reads with named residuals); they are carried here as `sorry`s, not as theorems.
# ==================================================================================================


@theorem
def U_from_b1_uniform_control():
    """U (uniform control).  There are 0 < c1 <= c2 and Theta_U with: for every orbit of the
    invariant set X of GMPS Theorem 1.4 and every real t,
        c1 L0^2 <= |q(t)| <= c2 L0^2   and   |Q(t)| >= 2 |q(t)|,
    with c1, c2 and the ratio 2 independent of t and of the symbol.

    Supplied by b4-m1-margin-b1 (residual m1-margin-r10), not re-derived here.  b1 reads the pair
    annulus from GMPS: Theorem 4.5 (44) and Theorem 4.7 (51) (X projects into the isolating block R,
    so |eta|, |xi| <= rho Theta^{-3/2}); section 5.1 (L = L0 + (x^2-y^2)/(2 nu) + O2, so
    3/4 L0 <= L <= 5/4 L0).  The far-ratio half needs the far-body floor r~ >= Theta^2/16, which b1
    records as its open residual (J-CA) `the_far_body_stays_beyond_theta_squared_over_sixteen`: GMPS
    Lemma 4.1 and eq (20), (23) give the unperturbed channel r~ = G0^2 rhat_h(u) >= G0^2/2, but
    Theorem 4.3's graph parameterization fails at u = 0, the far body's closest approach, so the
    floor for the orbit at every real t is not a printed GMPS theorem.  This leaf reads the same
    step as a GMPS section 4.1/6.2 join; either way it is not closed.  This leaf uses U as b1
    supplies it; U is b1's black box over its three steps (A) the scattering-domain bound
    `the_pair_variables_stay_in_the_scattering_domain` (read from GMPS), (B) the action reset
    `the_pair_action_is_reset_at_every_return` (read from GMPS), and the open (J-CA).
    """
    return sorry(
        "U from b4-m1-margin-b1 (GMPS Thm 4.5 (44), 4.7 (51), sec 5.1, Lemma 4.1, (20), (23), "
        "Thm 4.3); b1's far-body floor (J-CA) the_far_body_stays_beyond_theta_squared_over_sixteen "
        "is open at u = 0"
    )


@theorem
def LS_from_b2_symbol_size():
    """LS (large symbol => far excursion).  There are increasing r_-, r_+ : N -> (0, infinity)
    with r_-(n) -> infinity, such that the apocentre on the n-th return of an orbit of X with
    symbol sequence omega lies in [r_-(omega_n), r_+(omega_n)].

    Supplied by b4-m1-margin-b2 (residual m1-margin-r11), not re-derived here.  b2 reads the
    apocentre on the k-th return as a two-sided power of the strip coordinate p_k, from GMPS
    Lemma 11.1 (eqs (203), (204), (209): the local passage) and Theorem 5.4(1)
    (q^{1+Ca} <= p1 <= q^{1-Ca}); the strips H_n have p in [h^-_{1,n}, h^+_{1,n}] with
    h^+_{1,n} -> 0 (GMPS Proposition 6.4 / Lemma 12.2).  The explicit rate in n is not needed;
    the rate in the strip coordinate suffices.
    """
    return sorry(
        "LS from b4-m1-margin-b2 (GMPS Lemma 11.1, Thm 5.4(1), Prop 6.4); the apocentre "
        "is a two-sided power of the strip coordinate and r_-(omega_k) -> infinity"
    )


@theorem
def gmps_theorems_one_three_and_one_four():
    """GMPS Theorems 1.3 and 1.4 as stated (read).  Theorem 1.3: for m0 != m1, X^- cap Y^+ is
    nonempty for X, Y in {OS, B, PE3, HE3}, the bodies 0, 1 move approximately circularly, and the
    motions have negative energy.  Theorem 1.4: a section Pi and an M exist so that P^M on the
    invariant set X is topologically conjugate to the shift on N^Z times a rotation, X homeomorphic
    to N^Z x T.  The statements are read; the proof is not re-derived here.
    """
    return sorry(
        "GMPS Theorems 1.3 and 1.4 (arXiv:2207.14351, statements read); the symbolic dynamics "
        "and the negative energy of the motions of X"
    )


@theorem
def the_trip_and_turn_structure_of_the_repo():
    """The repo trip/turn structure beyond S1 (fact_what_is_left, the_end_state).  Beyond
    S1 = max(8 rho~, 2 C / K) the far-body radius R obeys R'' <= -K/(2 R^2) < 0, so each maximal
    interval with R > S1 is one trip with exactly one apocentre (a turn, R' = 0, R'' < 0), and
    R >= 8 r there.  Joined by reading from the repo files; no program here re-proves it.
    """
    return sorry(
        "trip/turn structure: R'' < 0 beyond S1, one apocentre per trip, R >= 8r beyond S1 "
        "(fact_what_is_left, the_end_state; read)"
    )


@theorem
def the_turn_sandwich_of_a1():
    """The a1 turn sandwich at every far turn beyond S1: (275/686) B <= u_n R_n <= (345/343) B,
    B = G m_k (m_i + m_j) > 0, u_n = I(t_n) - E the margin.  Proved-conditional in
    b4-m1-margin-a1-turn-sandwich-jacobi-split; its arithmetic half is re-checked here.
    """
    return sorry(
        "turn sandwich: b4-m1-margin-a1-turn-sandwich-jacobi-split (275/686) B <= u R <= "
        "(345/343) B at every far turn beyond S1"
    )


@theorem
def planarity_is_flow_invariant():
    """The planar subset (the zero set of the 3 x 3 minors of the centred data) is flow-invariant:
    if all positions and velocities lie in a plane P, every acceleration sum_j G m_j (q_j - q_i) /
    |q_j - q_i|^3 lies in P.  Hence X, cl(X) and W^s(X) are planar.  The ODE half is the join.
    """
    return sorry(
        "planarity is flow-invariant: the accelerations of coplanar data stay coplanar (hand step)"
    )


@theorem
def the_symbol_sequence_choice_realises_both_limits():
    """There is a symbol sequence omega in N^Z whose forward part is unbounded and also repeats a
    fixed symbol c infinitely often, with c chosen so that r_-(c) > S1.  The corresponding orbit
    of X then has limsup R_n = infinity (unbounded symbols, LS) and liminf R_n <= r_+(c) < infinity
    (the repeated symbol, LS).  The shift has every sequence, so this is the join that turns LS
    into the two limits at once.
    """
    return sorry(
        "symbol choice: omega_n = c on a subsequence and omega_n -> infinity on another; the shift "
        "N^Z contains it, and LS gives limsup = infinity and liminf <= r_+(c) < infinity"
    )


# ==================================================================================================

# The assembly: the dictionary and the real planar start.
# ==================================================================================================


@theorem
def the_gmps_dictionary_and_a_real_planar_start():
    """Conditional on U (b1), LS (b2), GMPS Theorems 1.3 and 1.4, the repo trip/turn structure,
    the a1 sandwich, planarity, and the symbol choice:

      (a) the nearest pair is {0, 1} for all time (U and the triangle inequality);
      (b) the pair size is in [(27/64) L0^2, (125/64) L0^2] (U and the Kepler formula), so every
          gap is at least c1 L0^2 > 0 and NOHIT(d) holds for d <= c1 L0^2; scaling gives any d > 0;
      (d) E < 0, planar, outside every inclination band below a right angle and outside the
          secular band under the checked inequality (the statements, the eccentricity bound and
          the band arithmetic);
      (c') an orbit of X with a forward-unbounded symbol has infinitely many trips beyond S1, all
          on the pair {0, 1}, and liminf u_n = 0 (LS, the trip structure, the sandwich);

    and there is a real planar start with m0 != m1, E < 0, NOHIT(d), the same nearest pair at
    every turn, limsup R_n = infinity and liminf R_n finite.  Every step is shown or is one of
    the named joins above; strict closure is not claimed.
    """
    return (
        U_from_b1_uniform_control()
        and LS_from_b2_symbol_size()
        and gmps_theorems_one_three_and_one_four()
        and the_trip_and_turn_structure_of_the_repo()
        and the_turn_sandwich_of_a1()
        and planarity_is_flow_invariant()
        and the_symbol_sequence_choice_realises_both_limits()
        and the_other_gap_exceeds_the_pair_when_the_far_body_is_twice_as_far()
        and the_pair_distance_lies_between_the_two_ends()
        and the_pair_size_constants_are_27_and_125_over_64()
        and the_eccentricity_is_at_most_twice_the_poincare_modulus()
        and outside_the_polar_band_when_the_poincare_modulus_is_small()
        and a_planar_orbit_is_outside_every_inclination_band_below_a_right_angle()
        and the_pericentre_threshold_gives_the_ratio()
        and the_scaled_energy_keeps_its_sign()
        and the_floor_scales_to_the_hit_distance()
        and a_far_turn_margin_below_e_for_a_large_turn_radius()
    )


# Prints:
#
#     done
@main
def run():
    print("done")
