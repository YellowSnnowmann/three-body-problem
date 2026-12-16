"""Checks for the lemma b4-m1-margin-b1-gmps-uniform-control-u  (corrected revision).

The lemma asks for the uniform control (U) that node M1 outside H needs. On every orbit of the
GMPS invariant set X, and for all real t,

    c1 L0^2 <= |q0(t) - q1(t)| <= c2 L0^2      and      |Q(t)| >= 2 |q0(t) - q1(t)|,

with Q the far body from the centre of the pair {0,1}, and c1, c2 depending only on the masses and
L0.  Source: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (GMPS).

What this program does, and what it does NOT

  * CHECKED here, in exact arithmetic and for every case (unknowns, not samples):
        - the eccentricity identity and the Kepler radius interval (GMPS (10), (11));
        - the pair-size sandwich with the explicit constants 27/64 and 125/64;
        - the far-body pericentre relation and the periapsis formula r_p = G^2/(1+e_o);
        - the chain "bounded far-body energy => e_o <= 3 => r_p >= Theta^2/16";
        - the explicit threshold Theta_U and the nearest-pair implication.
        No line of the program decides a claim by a float.

  * NAMED GAPS. The program does not prove the three steps that connect GMPS to (U):

        the_pair_variables_stay_in_the_scattering_domain     READ from GMPS
        the_pair_action_is_reset_at_every_return             READ from GMPS, and it needs the third
        the_far_body_stays_beyond_theta_squared_over_sixteen OPEN  (the close-approach floor)

    The third gap is the point of the correction recorded in the .md. GMPS's only tool for a
    far-body pericentre bound is the invariant-manifold graph parameterisation of Theorem 4.3.
    That parameterisation is stated for u in (u1,u2), u1 > u2 > 0, and, by the paper's own remark
    (lines just after (30) and in section 7.5), it fails at u = 0, which is exactly the far body's
    closest approach (Lemma 4.1: r~ = G0^2 r_hat_h(u), r_hat_h minimal at u = 0).  So the
    far-body floor is a genuine open estimate, not a reading of a published theorem.  This
    corrects the earlier revision of this leaf.

Run `uv run totum --sorries` on this file to list the three gaps.
"""

from fractions import Fraction as Q

from totum import *

# ================================================================================================
# The three named gaps.
# ================================================================================================


@theorem
def the_pair_variables_stay_in_the_scattering_domain():
    """READ. The scattering maps of GMPS Theorem 4.5 are defined on D~ = D_{rho Theta^{-3/2}}(0,0)
    \\ D_{rho Theta^{-2}}(eta_bad, eta_bad) (eq (44)), and Theorem 4.7 puts the horseshoe inside the
    isolating block R = {0 <= phi <= 2 nu^{-1} kappa~, 0 <= J <= kappa~} (eq (51)), whose image
    Upsilon(R) lies in D~.  On the local passage the pair variables move by O(a^{N} q^{N}), tiny
    (Theorem 5.4(1)); on the global leg they move by the scattering map, a rotation about z0j
    of angle O(Theta^{-3}) (Prop 4.6 (49)), which fixes the ball |z - z0j| <= rho Theta^{-3/2}.  So
    for every orbit of X and every real t, |eta(t)|, |xi(t)| <= (1+o(1)) rho Theta^{-3/2}.  With
    N = |eta|^2 and e^2 = N(2L-N)/L^2 (GMPS (10), (15)) this gives e <= 1/4 for Theta >= Theta_e."""
    return sorry("GMPS Thm 4.5 (44), 4.7 (51), 5.4(1), Prop 4.6 (49): |eta|,|xi| small, e <= 1/4")


@theorem
def the_pair_action_is_reset_at_every_return():
    """READ, and it uses the third gap.  GMPS section 5.1 gives, on the energy level, exactly
    L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2), with (x, y) the McGehee variables.  By Theorem 5.2,
    x = q + p + O2(q, p); at the return section Sigma_2 = {q = a} one has p in (0, delta), so
    x, y = O(a + delta) and L = L0 + O((a+delta)^2) at every return.  Between returns L changes by
    the tidal coupling: dL/dlambda = O(x^6) on the near-infinity (local) leg (section 5.1), and on
    the close-approach (global) leg the tidal coupling W~ = O(rho~^2/r~^3), integrated over one leg
    (duration O(Theta^3) at a near-parabolic pericentre), gives a work O(rho~^2/(c^3 Theta^3))
    PROVIDED the far body stays at r~ >= c Theta^2 (the third gap).  A
    return is a fixed number of legs (2(M+1), eqs (66)-(67)); M is fixed by kappa~.  So on X and
    for all t, L in [L0 - (a+delta)^2/(2 nu) - 2(M+1) rho~^2/(c^3 Theta^3), L0 + ...], and choosing
    the free section parameter a and delta small gives 3/4 L0 <= L <= 5/4 L0."""
    return sorry("GMPS sec 5.1, Thm 5.2, the finite leg sum: L in [3/4 L0, 5/4 L0] on X, all t")


@theorem
def the_far_body_stays_beyond_theta_squared_over_sixteen():
    """OPEN (this leaf's residual; the same estimate named J-PAR in b4-s2-tail-b4).  On every orbit
    of X and for all real t, the far body's scaled distance obeys r~(t) >= Theta^2/16.  At the
    return sections r~ = r_Sigma = 2 K0^{2/3}/a^2 (1+O(a)) >= Theta^2/16 once a <= 4K0^{1/3}/Theta;
    on the local leg r~ only grows to the apocentre; on the global leg r~ dips to the far-body
    pericentre.  GMPS do not bound this pericentre: the graph parameterisation of Theorem 4.3 holds
    only for u in (u1,u2), u1 > u2 > 0, and the paper says it fails at u = 0, the closest approach.
    Lemma 4.1 gives the UNPERTURBED pericentre G0^2/2; the perturbation shift at u = 0 is not a
    published estimate."""
    return sorry("open: r~(t) >= Theta^2/16 on X, all t, at the closest approach (the u = 0 gap)")


# ================================================================================================
# The algebra, checked for every case.
# ================================================================================================


@theorem
def eccentricity_squared_identity():
    """With N = |eta|^2 = L - Gamma, e^2 = 1 - Gamma^2/L^2 = N(2L - N)/L^2 = 2N/L - N^2/L^2.
    (GMPS eq (10), (15).)"""
    L = unknown("L", above=0)
    N = unknown("N", above=0)
    e2 = unknown("e^2")
    with given(e2 == N * (2 * L - N) / (L * L)):
        return show(e2 == 2 * N / L - N * N / (L * L))


@theorem
def kepler_radius_interval():
    """rho~ = L^2 (1 - e cos E), cos E in [-1, 1], lies in [L^2(1-e), L^2(1+e)]. (GMPS eq (11).)"""
    L = unknown("L", above=0)
    e = unknown("e", above=0)
    cE = unknown("cos E")
    rho = unknown("rho tilde", above=0)
    with given(cE >= -1, cE <= 1, rho == L * L * (1 - e * cE)):
        return show(rho <= L * L * (1 + e)) and show(rho >= L * L * (1 - e))


@theorem
def pair_size_sandwich():
    """rho~ = L^2 (1 - e cos E), with 3/4 L0 <= L <= 5/4 L0 and e <= 1/4, lies in
    [27/64 L0^2, 125/64 L0^2]. This is the pair-size half of (U), in GMPS units. The bracket shows
    the exact constants: this is what fixes the denominators of c1, c2."""
    L0 = unknown("L0", above=0)
    L = unknown("L", above=0)
    e = unknown("e", above=0)
    cE = unknown("cos E")
    rho = unknown("rho tilde", above=0)
    with given(
        L0 * Q(3, 4) <= L,
        L0 * Q(5, 4) >= L,
        e <= Q(1, 4),
        cE >= -1,
        cE <= 1,
        rho == L * L * (1 - e * cE),
    ):
        return show(rho <= L0 * L0 * Q(125, 64)) and show(rho >= L0 * L0 * Q(27, 64))


@theorem
def explicit_constants():
    """The two constants of the sandwich, as exact fractions:
    (1 - 1/4)^2 (1 - 1/4) = 27/64,  (1 + 1/4)^2 (1 + 1/4) = 125/64."""
    return (1 - Q(1, 4)) ** 2 * (1 - Q(1, 4)) == Q(27, 64) and (1 + Q(1, 4)) ** 2 * (
        1 + Q(1, 4)
    ) == Q(125, 64)


@theorem
def far_body_pericentre_relation():
    """At the far body's pericentre the radial speed is zero, so its radial energy is
    h = G^2/(2 r^2) - 1/r (GMPS (20), (28)). Eliminating r gives the standard eccentricity
    relation (G^2/r - 1)^2 = 1 + 2 h G^2."""
    G = unknown("G", above=0)
    r = unknown("r", above=0)
    h = unknown("h")
    with given(h == G * G / (2 * r * r) - 1 / r):
        return show((G * G / r - 1) ** 2 == 1 + 2 * h * G * G)


@theorem
def far_body_pericentre_is_G_squared_over_one_plus_e():
    """With the outer eccentricity e_o := G^2/r - 1, the pericentre is r = G^2/(1 + e_o). Checked as
    the identity r (1 + e_o) = G^2."""
    G = unknown("G", above=0)
    r = unknown("r", above=0)
    e = unknown("e")
    with given(e == G * G / r - 1):
        return show(r * (1 + e) == G * G)


@theorem
def bounded_far_energy_bounds_the_outer_eccentricity():
    """e_o^2 = 1 + 2 h G^2. If |2 h G^2| <= 8 then e_o^2 <= 9, and as e_o >= 0, e_o <= 3. So a
    bounded far-body energy (in units of G^-2) gives a bounded outer eccentricity."""
    G = unknown("G", above=0)
    h = unknown("h")
    e = unknown("e", above=0)
    with given(e * e == 1 + 2 * h * G * G, 2 * h * G * G <= 8, 2 * h * G * G >= -8):
        return show(e <= 3)


@theorem
def far_body_floor_from_bounded_eccentricity():
    """e_o <= 3 and r (1 + e_o) = G^2 give r >= G^2/4; and G >= Theta/2 with Theta >= 4 gives
    G^2/4 >= Theta^2/16. So a bounded outer eccentricity and G >= Theta/2 imply the far-body floor
    r~ >= Theta^2/16. The bound is generous: it holds for every e_o <= 3, not only the
    near-parabolic e_o = O(1)."""
    G = unknown("G", above=0)
    r = unknown("r", above=0)
    e = unknown("e", above=0)
    Theta = unknown("Theta", above=0)
    with given(e >= 0, e <= 3, r * (1 + e) == G * G, Theta / 2 <= G, Theta >= 4):
        return show(r >= G * G / 4) and show(Theta * Theta / 16 <= G * G / 4)


@theorem
def threshold_is_explicit():
    """The floor Theta^2/16 dominates 2 kappa (125/64) L0^2 / mu as soon as
    Theta^2 >= (125/2) kappa L0^2 / mu, i.e. Theta >= Theta_U = sqrt(125 kappa L0^2/(2 mu))."""
    kap = unknown("kappa", above=0)
    mu = unknown("mu", above=0)
    L0 = unknown("L0", above=0)
    Theta = unknown("Theta", above=0)
    with given(Theta * Theta >= Q(125, 2) * kap * L0 * L0 / mu):
        return show(Theta * Theta / 16 >= 2 * kap * Q(125, 64) * L0 * L0 / mu)


@theorem
def pericentre_gives_the_nearest_pair():
    """If the far-body pericentre is r~ >= s with s >= 2 kappa (125/64) L0^2 / mu, and
    rho~ <= (125/64) L0^2, then R = r~/kappa >= 2 rho~/mu, i.e. |Q| >= 2 |q0 - q1| because
    rho~ = mu |q0 - q1| and r~ = kappa |Q|, with mu = mu1 m0 m1, kappa = mu2 m2 (m0+m1)."""
    kap = unknown("kappa", above=0)
    mu = unknown("mu", above=0)
    L0 = unknown("L0", above=0)
    s = unknown("s", above=0)
    R = unknown("R", above=0)
    rho = unknown("rho tilde", above=0)
    rtilde = unknown("r tilde", above=0)
    with given(
        rtilde >= s,
        s >= 2 * kap * Q(125, 64) * L0 * L0 / mu,
        rho <= Q(125, 64) * L0 * L0,
        rtilde / kap == R,
    ):
        return show(2 * rho / mu <= R)


@theorem
def L_deviation_is_the_block_size():
    """The one place L leaves L0 at a return is the McGehee relation L - L0 = (x^2 - y^2)/(2 nu);
    since |x^2 - y^2| <= x^2 + y^2 <= (a + delta)^2, |L - L0| <= (a + delta)^2/(2 nu) there."""
    L = unknown("L")
    L0 = unknown("L0")
    x = unknown("x")
    y = unknown("y")
    nu = unknown("nu", above=0)
    M2 = unknown("M2", above=0)
    with given((x * x - y * y) / (2 * nu) == L - L0, x * x + y * y <= M2):
        return show(M2 / (2 * nu) >= L - L0) and show(-(M2 / (2 * nu)) <= L - L0)


@theorem
def drift_over_the_returns_does_not_accumulate():
    """Between two returns the orbit is at most K legs (K = 2M, fixed by kappa~). Each leg changes L
    by at most w in absolute value. By induction on the number of legs, if L starts within e0 of L0
    then after any number of legs it stays within e0 + w * (legs) of L0. This is the machine-checked
    form of the old leaf's "each return resets L, so nothing accumulates"."""
    Lv = unknown("Lv")
    L0 = unknown("L0")
    k = unknown("k")  # the number of legs, from 0
    e0 = unknown("e0", above=0)
    w = unknown("w", above=0)
    inc = unknown("inc")
    return repeats(
        [(Lv, Lv + inc), (k, k + 1)],
        start=[(Lv, L0), (k, 0)],
        keeps=[Lv - L0 <= e0 + w * k, Lv - L0 >= -(e0 + w * k)],
        new=[inc],
        each=[inc <= w, inc >= -w],
    )


# ================================================================================================
# The two halves of (U), and the assembly.  Each half is conditional on the named gaps.
# ================================================================================================


@theorem
def pair_size_is_U():
    """The pair-size half of (U), in GMPS units. The section bounds 3/4 L0 <= L <= 5/4 L0 and
    e <= 1/4 are what the first two named gaps supply; the sandwich is checked here."""
    L0 = unknown("L0", above=0)
    L = unknown("L", above=0)
    e = unknown("e", above=0)
    cE = unknown("cos E")
    rho = unknown("rho tilde", above=0)
    inputs = (
        the_pair_variables_stay_in_the_scattering_domain()
        and the_pair_action_is_reset_at_every_return()
    )
    with given(
        L0 * Q(3, 4) <= L,
        L0 * Q(5, 4) >= L,
        e <= Q(1, 4),
        cE >= -1,
        cE <= 1,
        rho == L * L * (1 - e * cE),
    ):
        return inputs and show(rho <= L0 * L0 * Q(125, 64)) and show(rho >= L0 * L0 * Q(27, 64))


@theorem
def far_distance_is_U():
    """The far-distance half of (U), in GMPS units. The open close-approach floor supplies
    r~ >= Theta^2/16; the exact chain here turns it into R = r~/kappa >= 2 rho~/mu."""
    kap = unknown("kappa", above=0)
    mu = unknown("mu", above=0)
    L0 = unknown("L0", above=0)
    s = unknown("s", above=0)
    R = unknown("R", above=0)
    rho = unknown("rho tilde", above=0)
    rtilde = unknown("r tilde", above=0)
    Theta = unknown("Theta", above=0)
    inputs = the_far_body_stays_beyond_theta_squared_over_sixteen()
    with given(
        rtilde >= s,
        s >= Theta * Theta / 16,
        Theta * Theta >= Q(125, 2) * kap * L0 * L0 / mu,
        rho <= Q(125, 64) * L0 * L0,
        rtilde / kap == R,
    ):
        return inputs and show(2 * rho / mu <= R)


@theorem
def U_uniform_control():
    """The lemma, as the two halves together. There are c1, c2 > 0 and Theta_U, depending only on
    the masses and L0, such that for every orbit of X and all real t: c1 L0^2 <= rho~ <= c2 L0^2
    and r~ >= 2 kappa rho~/mu, where rho~ = mu1 m0 m1 |q0 - q1| and r~ = kappa |Q|. In physical
    units: c1 L0^2 <= |q0 - q1| <= c2 L0^2 and |Q| >= 2 |q0 - q1| with c1 = (27/64)/(mu1 m0 m1),
    c2 = (125/64)/(mu1 m0 m1). The pair-size half is pair_size_is_U; the far-distance half is
    far_distance_is_U; both rest on the named gaps above."""
    return pair_size_is_U() and far_distance_is_U() and explicit_constants()


# Prints:
#
#     U: 27/64 L0^2 <= rho~ <= 125/64 L0^2,  R >= 2 rho~ / mu,  for Theta >= Theta_U
#     [conditional on the open close-approach floor; see the three named gaps]
#
@main
def report():
    print("U: 27/64 L0^2 <= rho~ <= 125/64 L0^2,  R >= 2 rho~ / mu,  for Theta >= Theta_U")
    print("[conditional on the open close-approach floor; see the three named gaps]")
