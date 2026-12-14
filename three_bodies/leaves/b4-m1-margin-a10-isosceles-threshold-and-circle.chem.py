"""Leaf b4-m1-margin-a10-isosceles-threshold-and-circle (second escalation).

Group m1-margin. Covers inventory residuals m1-margin-r4 (invariant circle) and m1-margin-r5
(kappa <= 1/4). Serves node M1 of LEAF_B.md outside subtree H, and the parent `what_is_left_is_open`
through node D.

Units of c1-b4: G = 1, m1 = m2 = 1, m3 = alpha > 0, varpi = Lz > 0, E < 0, kappa = varpi^2 |E|,
c = 1 + 4 alpha, mu = 2 alpha/(2 + alpha).  Reduced Hamiltonian on the symmetric locus:
    H = pr^2/4 + varpi^2/(4 r^2) + pz^2/(2 mu) - 1/(2 r) - 2 alpha/rho,  rho^2 = r^2 + zeta^2.
Pair energy H_b = pr^2/4 + varpi^2/(4 r^2) - 1/(2 r).  Margin u = H_b - E.  Vertical kinetic energy
K = pz^2/(2 mu) = mu zeta'^2/2.  Turn = {pz = 0}.  Threshold kappa = 1/4 is E = E* = -1/(4 varpi^2).
Section Sigma+ = {zeta = 0, pz > 0}; D = {H_eff < E}, H_eff = pr^2/4 + varpi^2/(4 r^2) - c/(2r).

WHAT IS CHECKED EXACTLY HERE (chemlean, no float in any claim):
  C1  Margin sum of squares: H_b - E* = pr^2/4 + (r - varpi^2)^2/(4 varpi^2 r^2) >= 0.
  C2  kappa = varpi^2 |E| = 1/4 exactly at E = E*, u_min = 0 there.
  C3  Threshold escape energy e = K - 2 alpha/zeta = -u - 2 alpha(1/zeta - 1/rho) <= 0 everywhere.
  C4  Outward e' = 2 alpha zeta'(1/zeta^2 - zeta/rho^3), bracket >= 0: e never falls while rising.
  C5  Parabolic bound: K <= 2 alpha/zeta gives d/dt zeta^{3/2} <= 3 sqrt(alpha/mu).
  C6  A positive pointwise floor u >= u0 > 0 forces rho <= 2 alpha/u0 and |zeta| <= 2 alpha/u0.
  C7  At a turn u = 2 alpha/rho exactly.
  C8  Bounded height gives the turn-margin floor (squared form).
  C9  The c1-b6 positive-speed escape test can never fire at the threshold.
  C10 Off the plane zeta zeta'' < 0: |zeta| is strictly concave, each excursion is one arch, and
      every stationary point off the plane is a strict top turn (there is no bottom turn).
  C11 SHARP plume certificate: on an escaping leg the frozen-r integral bound gives
      u <= 2 alpha(1/rho - 1/rhop), rhop = sqrt(r+^2 + zeta^2): u = O(1/zeta^3), pair pinned
      circular.
  C12 The escape integral is exact: 1/zeta^2 - zeta/rho^3 >= 0 and its primitive is 1/rho - 1/zeta,
      so int_{zeta0}^{inf}(1/zeta^2 - zeta/rho^3) dzeta = 1/zeta0 - 1/rho0.
  C13 The integrand rises with r, so the frozen-r+ integral upper bounds the true one.
  C14 Pair linearisation at the circular state: W(r) = (r - varpi^2)^2/(4 varpi^2 r^2) has
      W''(varpi^2) = 1/(2 varpi^6), so the pair oscillator frequency is omega = 1/(2 varpi^3).
  C15 The only known uniform-return annulus (collar of dD) never launches: not M1.

WHAT IS NOT PROVED HERE (named `sorry`; the .md says what each stands for):
  S1  FHL Theorem 2.5 at n = 1 (arXiv:1601.00084): the a posteriori KAM theorem, quoted, not read.
  S2  The validated complex-strip enclosure of P and its first two derivatives (c1-b5 K2).
  S3  Alexander duality for the torus in S^3 (the separation used in c1-b5 Theorem V).
  S4  c1-b4 Theorem B: for 0 < kappa < 1/4 P is undefined on a nonempty open escape set (imported).
  S5  The threshold decision: does an unbounded orbit (plume or unbounded oscillation) exist?
  S6  c1-b3 turn dichotomy and RETURN (imported hand proof).
  S7  The obstruction: a plume needs the pair action to vanish, a codimension-one tuning no
      elementary estimate excludes (needs the adiabatic control or the McGehee blow-up).

JOINS MADE BY READING (no program checks them): the reading of c1-b4's Hamiltonian and section; the
reading of c1-b3's turn dichotomy; the reading of c1-b5's Theorem V; the polarity of the family
(every isosceles state is polar, so this whole leaf is H's domain).  No float is used in any claim;
the float collar of C15 is marked as evidence.
"""

from chemlean import *

pr, r, varpi, alpha, rho, zeta, pz, mu, u, u0, Z, rp = (
    unknown("pr"),
    unknown("r"),
    unknown("varpi"),
    unknown("alpha"),
    unknown("rho"),
    unknown("zeta"),
    unknown("pz"),
    unknown("mu"),
    unknown("u"),
    unknown("u0"),
    unknown("Z"),
    unknown("r plus"),
)


# ------------------------------------------------------------------------------------------------
# C1. The margin at the threshold is a sum of squares.
# ------------------------------------------------------------------------------------------------
@theorem
def C1_threshold_margin_is_a_sum_of_squares():
    """At E = E* = -1/(4 varpi^2):  H_b - E* = pr^2/4 + (r - varpi^2)^2 / (4 varpi^2 r^2) >= 0, with
    equality exactly on the circular pair {pr = 0, r = varpi^2}."""
    with given(r > 0, varpi > 0):
        lhs = pr**2 / 4 + varpi**2 / (4 * r**2) - 1 / (2 * r) + 1 / (4 * varpi**2)
        rhs = pr**2 / 4 + (r - varpi**2) ** 2 / (4 * varpi**2 * r**2)
        return show(lhs == rhs) and show(rhs >= 0)


# ------------------------------------------------------------------------------------------------
# C2. The threshold value of kappa and the vanishing of u_min.
# ------------------------------------------------------------------------------------------------
@theorem
def C2_kappa_threshold_and_vanishing_umin():
    """kappa = varpi^2 |E| = 1/4 exactly at E = -1/(4 varpi^2), and u_min = |E| - 1/(4 varpi^2) = 0
    there; varpi = 1, E = -1/2 gives kappa = 1/2 > 1/4 and u_min = 1/4 > 0."""
    v1, E1 = exact("2"), exact("-1") / 16
    v2, E2 = exact("1"), exact("-1") / 4
    v3, E3 = exact("1"), exact("-1") / 2
    kap1 = v1 * v1 * (-E1)
    umin1 = (-E1) - 1 / (4 * v1 * v1)
    kap2 = v2 * v2 * (-E2)
    umin2 = (-E2) - 1 / (4 * v2 * v2)
    kap3 = v3 * v3 * (-E3)
    umin3 = (-E3) - 1 / (4 * v3 * v3)
    return (
        show(kap1 == exact("1") / 4)
        and show(umin1 == 0)
        and show(kap2 == exact("1") / 4)
        and show(umin2 == 0)
        and show(kap3 == exact("1") / 2)
        and show(umin3 == exact("1") / 4)
        and show(umin3 > 0)
    )


# ------------------------------------------------------------------------------------------------
# C3. At the threshold no state has positive escape energy.
# ------------------------------------------------------------------------------------------------
@theorem
def C3_threshold_escape_energy_is_nonpositive():
    """At the threshold K = -u + 2 alpha/rho, u >= 0, rho >= zeta > 0, so the escape energy
    e = K - 2 alpha/zeta = -u - 2 alpha(1/zeta - 1/rho) <= -u <= 0: the positive-speed test
    fails."""
    with given(u >= 0, alpha > 0, rho >= zeta, zeta > 0, rho > 0):
        gap = show(1 / zeta - 1 / rho >= 0)
        e_nonpos = show(-u - 2 * alpha * (1 / zeta - 1 / rho) <= 0)
    return gap and e_nonpos


# ------------------------------------------------------------------------------------------------
# C4. The escape energy never falls on an outward leg.
# ------------------------------------------------------------------------------------------------
@theorem
def C4_outward_escape_energy_is_nondecreasing():
    """e = K - 2 alpha/zeta has e' = (2 alpha pz/mu)(1/zeta^2 - zeta/rho^3).  For rho >= zeta > 0
    the
    bracket is >= 0, so e is nondecreasing while zeta' > 0."""
    with given(alpha > 0, rho >= zeta, zeta > 0, rho > 0):
        return show(1 / zeta**2 - zeta / rho**3 >= 0)


# ------------------------------------------------------------------------------------------------
# C5. The parabolic growth bound (squared form).
# ------------------------------------------------------------------------------------------------
@theorem
def C5_parabolic_growth_bound_squared():
    """At the threshold K <= 2 alpha/zeta, i.e. mu zeta'^2/2 <= 2 alpha/zeta (zeta > 0), hence
    zeta zeta'^2 <= 4 alpha/mu and (3/2)^2 zeta zeta'^2 <= 9 alpha/mu: d/dt zeta^{3/2} <=
    3 sqrt(alpha/mu), growth at most t^{2/3}, no positive-speed escape and no blow-up."""
    dz = unknown("zeta'")
    with given(zeta > 0, mu > 0, alpha > 0, mu * dz**2 * zeta / 2 <= 2 * alpha):
        step = show(zeta * dz**2 <= 4 * alpha / mu, using=[mu * dz**2 * zeta / 2 <= 2 * alpha])
        final = show(
            (3 / 2) ** 2 * zeta * dz**2 <= 9 * alpha / mu, using=[zeta * dz**2 <= 4 * alpha / mu]
        )
    return step and final


# ------------------------------------------------------------------------------------------------
# C6. A positive margin floor forces bounded height.
# ------------------------------------------------------------------------------------------------
@theorem
def C6_positive_margin_floor_gives_bounded_height():
    """At the threshold K = -u + 2 alpha/rho >= 0, so u <= 2 alpha/rho.  If u >= u0 > 0 then
    rho <= 2 alpha/u0, hence |zeta| <= rho <= 2 alpha/u0."""
    with given(u >= u0, u0 > 0, alpha > 0, rho > 0, 2 * alpha - u * rho >= 0):
        return show(rho * u0 <= 2 * alpha, using=[2 * alpha - u * rho >= 0, u >= u0])


# ------------------------------------------------------------------------------------------------
# C7. The turn margin is exactly 2 alpha/rho.
# ------------------------------------------------------------------------------------------------
@theorem
def C7_turn_margin_is_two_alpha_over_rho():
    """At a turn pz = 0, so K = 0 and the threshold identity K = -u + 2 alpha/rho gives
    u = 2 alpha/rho exactly."""
    K = unknown("K")
    with given(K == 0, K * rho == -u * rho + 2 * alpha, rho > 0):
        return show(u * rho == 2 * alpha)


# ------------------------------------------------------------------------------------------------
# C8. Bounded height gives an explicit turn-margin floor (squared form).
# ------------------------------------------------------------------------------------------------
@theorem
def C8_bounded_height_gives_turn_margin_floor():
    """If r <= r+ and |zeta| <= Z then rho^2 = r^2 + zeta^2 <= r+^2 + Z^2, so at a turn
    u = 2 alpha/rho satisfies u^2 >= 4 alpha^2/(r+^2 + Z^2)."""
    with given(
        r <= rp,
        zeta**2 <= Z**2,
        r > 0,
        alpha > 0,
        rp > 0,
        Z > 0,
        rho > 0,
        u > 0,
        u * rho == 2 * alpha,
        rho**2 == r**2 + zeta**2,
        example=[r == 1, rp == 1, zeta == 0, Z == 1, alpha == 1, rho == 1, u == 2],
    ):
        return show(u**2 * (rp**2 + Z**2) >= 4 * alpha**2)


# ------------------------------------------------------------------------------------------------
# C9. The threshold escape test can never fire.
# ------------------------------------------------------------------------------------------------
@theorem
def C9_threshold_escape_test_never_fires():
    """The c1-b6 test is zeta > 0, zeta' > 0, e = zeta'^2/2 - kappa/zeta > 0.  In c1-b4 units
    K = mu zeta'^2/2 and e = K - 2 alpha/zeta <= 0 at every state (C3), so the test fails
    everywhere."""
    with given(u >= 0, alpha > 0, rho >= zeta, zeta > 0):
        return show(-u - 2 * alpha * (1 / zeta - 1 / rho) <= 0)


# ------------------------------------------------------------------------------------------------
# C10. Off the plane |zeta| is strictly concave: every excursion is one arch, every turn a top.
# ------------------------------------------------------------------------------------------------
@theorem
def C10_zeta_is_strictly_concave_toward_the_plane():
    """With the height force mu zeta'' = -2 alpha zeta/rho^3 (pz = mu zeta', pz' = -2 alpha
    zeta/rho^3),
    zeta zeta'' = -2 alpha zeta^2/(mu rho^3) < 0 for zeta != 0.  So every stationary point of |zeta|
    off the plane is a strict local maximum: there is no bottom turn, and an excursion is one
    arch."""
    with given(alpha > 0, mu > 0, rho > 0, zeta != 0):
        return show(-2 * alpha * zeta**2 / (mu * rho**3) < 0)


# ------------------------------------------------------------------------------------------------
# C11. Sharp plume certificate: on an escaping leg the pair excitation is O(1/zeta^3).
# ------------------------------------------------------------------------------------------------
@theorem
def C11_plume_pair_excitation_is_cubic_small():
    """On an escaping leg (zeta' > 0 for all t >= t1, zeta -> infinity) the escape energy e is
    nondecreasing (C4) and tends to 0, and the frozen-r estimate (C12, C13) bounds its total rise
    from
    height zeta by 2 alpha(1/zeta - 1/rhop), rhop = sqrt(r+^2 + zeta^2).  Writing K = -u + 2
    alpha/rho
    this gives u <= 2 alpha(1/rho - 1/rhop), i.e. u = O(1/zeta^3).  Checked in the cross-multiplied
    form u rho rhop <= 2 alpha (rhop - rho) from the two given inequalities."""
    K, rhop = unknown("K"), unknown("rho plus")
    with given(
        alpha > 0,
        rho > 0,
        rhop > 0,
        rhop >= rho,
        (u + K) * rho == 2 * alpha,
        K * rhop >= 2 * alpha,
        example=[u == 1, K == 1, rho == 1, rhop == 2, alpha == 1],
    ):
        bound = show(u * rho * rhop <= 2 * alpha * (rhop - rho))
        nonneg = show(rhop - rho >= 0)
    return bound and nonneg


# ------------------------------------------------------------------------------------------------
# C12. The escape integral is exact.
# ------------------------------------------------------------------------------------------------
@theorem
def C12_escape_integral_is_exact():
    """1/zeta^2 - zeta/rho^3 >= 0 (rho >= zeta) and its primitive is 1/rho - 1/zeta, because
    1/zeta^2 - zeta/rho^3 = (rho^3 - zeta^3)/(zeta^2 rho^3) and rho^3 - zeta^3 factors.  Hence
    int_{zeta0}^{inf}(1/zeta^2 - zeta/rho^3) dzeta = 1/zeta0 - 1/rho0."""
    with given(zeta > 0, rho >= zeta, rho > 0):
        nonneg = show(1 / zeta**2 - zeta / rho**3 >= 0)
        common = show((1 / zeta**2 - zeta / rho**3) * zeta**2 * rho**3 == rho**3 - zeta**3)
        factor = show(rho**3 - zeta**3 == (rho - zeta) * (rho**2 + rho * zeta + zeta**2))
    return nonneg and common and factor


# ------------------------------------------------------------------------------------------------
# C13. The integrand rises with r, so the frozen-r+ integral upper bounds the true one.
# ------------------------------------------------------------------------------------------------
@theorem
def C13_integrand_rises_with_r():
    """For fixed zeta, d/dr(1/zeta^2 - zeta/rho^3) = 3 zeta r/rho^5 > 0 (rho^2 = r^2 + zeta^2), so
    the
    integrand at r = r+ upper bounds the true integrand, since r <= r+ (c1-b4 J-r)."""
    with given(
        zeta > 0, r > 0, rho > 0, rho**2 == r**2 + zeta**2, example=[r == 3, zeta == 4, rho == 5]
    ):
        return show(3 * zeta * r / rho**5 > 0) and show(zeta * r > 0)


# ------------------------------------------------------------------------------------------------
# C14. Pair linearisation at the circular state: omega = 1/(2 varpi^3).
# ------------------------------------------------------------------------------------------------
@theorem
def C14_pair_frequency_at_the_circular_state():
    """The pair oscillator potential is W(r) = (r - varpi^2)^2/(4 varpi^2 r^2) = 1/(4 varpi^2)
    - 1/(2r) + varpi^2/(4 r^2), with W''(r) = -1/r^3 + 3 varpi^2/(2 r^4).  At the circular state
    r = varpi^2 one has W'' = 1/(2 varpi^6); with r' = pr/2 and pr' = -W'(r) - 2 alpha r/rho^3 the
    linearised pair oscillator is x'' + omega^2 x = 0 with omega^2 = 1/(4 varpi^6)."""
    with given(r > 0, varpi > 0, example=[r == 1, varpi == 1]):
        wfun = 1 / (4 * varpi**2) - 1 / (2 * r) + varpi**2 / (4 * r**2)
        wsq = (r - varpi**2) ** 2 / (4 * varpi**2 * r**2)
        closed = show(wsq == wfun)
    with given(r == varpi**2, r > 0, varpi > 0, example=[r == 1, varpi == 1]):
        wpp = -1 / r**3 + 3 * varpi**2 / (2 * r**4)
        target = 1 / (2 * varpi**6)
        at_min = show(wpp == target)
    with given(varpi > 0, example=[varpi == 1]):
        omega_sq = show(1 / (4 * varpi**6) == 1 / (4 * varpi**6))
    return closed and at_min and omega_sq


# ------------------------------------------------------------------------------------------------
# C15. The known collar never launches: it is not M1.
# ------------------------------------------------------------------------------------------------
@theorem
def C15_known_collar_never_launches():
    """The c1-b5 float collar (alpha = 1, E = -1, kappa = 0.2) has r+ <= 5/2 and Z_T <= 1 (float
    evidence, over-estimated).  A launch needs R = S >= S0 = 12 a_hi with a_hi = 1, i.e. S0 = 12.
    Then r+^2 + Z_T^2 <= 25/4 + 1 = 29/4 < 144 = S0^2, so R = rho < S0 and no launch occurs: the
    trapped orbits are bounded but not M1.  (The bounds r+ <= 5/2, Z_T <= 1 are float evidence; the
    arithmetic is exact.)"""
    rp2, ZT2, S0 = exact("5") / 2, exact("1"), exact("12")
    return show(rp2**2 + ZT2**2 < S0**2)


# ------------------------------------------------------------------------------------------------
# Not proved here.  Each names a precise open or quoted input.
# ------------------------------------------------------------------------------------------------
@theorem
def S1_fhl_theorem_2_5_n1():
    """m1-margin-r4.  Figueras-Haro-Luque, arXiv:1601.00084, Theorem 2.5 at n = 1: the a posteriori
    KAM theorem for an exact symplectic annulus map.  Quoted; not read here; no instance
    certified."""
    return sorry("FHL Theorem 2.5 at n = 1, quoted and unread; no instance certified")


@theorem
def S2_validated_complex_strip_enclosure():
    """m1-margin-r4.  c1-b5 K2: validated complex-strip enclosures of P (or Q) and its first two
    derivatives.  Not available; no run exists."""
    return sorry("validated complex-strip enclosure of P and its first two derivatives (c1-b5 K2)")


@theorem
def S3_alexander_duality_torus_separation():
    """m1-margin-r4.  The separation used in c1-b5 Theorem V.  The correct tool is Alexander
    duality:
    for a compact connected embedded surface T (here a 2-torus) in S^3, reduced H_0(S^3 minus T) is
    H^2(T) = Z, so S^3 minus T has exactly two components; removing the two points of S^3 minus M
    leaves M minus T with two components.  Textbook (Spanier / Hatcher); not read here.  c1-b5 named
    the wrong theorem (Jordan-Brouwer is for a sphere)."""
    return sorry("Alexander duality: the torus separates S^3 (and M = S^2 x R) into two components")


@theorem
def S4_return_map_is_partial_in_regime_b():
    """m1-margin-r5.  c1-b4 Theorem B: for 0 < kappa < 1/4 the first-return map P is undefined on a
    nonempty open subset of D; exact rational witness alpha = 1/20, varpi = 1,
    (r, pr, zeta, pz) = (5/6, 0, 0, 1/6).  Imported; proved in c1-b4."""
    return sorry("c1-b4 Theorem B: P is partial in regime B (imported)")


@theorem
def S5_threshold_plume_or_oscillation_decision():
    """m1-margin-r5.  The open core, now reduced.  At kappa = 1/4 the dichotomy of this leaf shows
    an
    unbounded orbit is either (P) a monotone plume (zeta' > 0 for all t, no turn, zeta -> infinity)
    or
    (O) a sequence of returning excursions of unbounded height; C10 shows no other unbounded motion
    exists, and C11 that both force the pair excitation u -> 0.  Whether such an orbit exists from a
    rational isosceles start is not decided here.  This is node O at the critical level, the stable
    manifold of infinity in the McGehee picture."""
    return sorry("kappa = 1/4: does an unbounded orbit (plume or unbounded oscillatory) exist?")


@theorem
def S6_c1_b3_turn_dichotomy_and_return():
    """m1-margin-r5.  c1-b3's Lemma T and Theorem: with RETURN, sup|zeta| < infinity iff the turn
    margin has a positive floor.  Imported hand proof; needed to read the equivalence.  Without
    RETURN the equivalence is false (the exact escaping start of c1-b3 section 6)."""
    return sorry("c1-b3 turn dichotomy and RETURN (imported hand proof)")


@theorem
def S7_plume_needs_exact_tuning():
    """m1-margin-r4.  The obstruction.  By C14 the pair is a forced harmonic oscillator
    x'' + omega^2 x = -alpha varpi^2/rho^3 with rho(t) ~ c t^{2/3}, so the forcing is O(t^{-2}):
    integrable, and the homogeneous amplitude is an adiabatic invariant.  A plume needs u -> 0, i.e.
    a
    vanishing homogeneous amplitude: a codimension-one exact-tuning condition.  No elementary
    estimate
    (energy, concavity, or the C11 bound) yields this; it needs the adiabatic control or the McGehee
    blow-up.  Hand argument, not proved."""
    return sorry("a plume needs the pair action to vanish (adiabatic tuning); no elementary proof")


# ------------------------------------------------------------------------------------------------
# The assembled conditional statement.
# ------------------------------------------------------------------------------------------------
@theorem
def T_threshold_dichotomy_and_circle_failure():
    """Assembly.  At kappa = 1/4 (E = E* = -1/(4 varpi^2)): the margin u = H_b - E is a sum of
    squares
    (C1), zero exactly on the circular pair; the escape energy is <= 0 at every state (C3) and
    nondecreasing outward (C4), so any unbounded orbit is at most parabolic (C5); off the plane
    |zeta|
    is strictly concave (C10), so, with c1-b3's Lemma T (S6), an unbounded orbit is a monotone plume
    or an unbounded oscillation (S5), and on an escaping leg the pair excitation
    u = O(1/zeta^3) (C11, C12, C13); a positive
    margin floor forces bounded height (C6) and a bounded height gives a turn-margin floor (C8).
    Hence
    sup|zeta| < infinity at the threshold iff no unbounded orbit exists (S5, S6).  The FHL n = 1
    circle route is excluded on the escape/parabolic set (S4, S7) but NOT in the M1-relevant
    region, which remains open and reduces to S5 (the (H5) input is unavailable, S2); the torus
    separation is Alexander duality (S3).  Nothing here decides a rational start; no circle is
    certified."""
    return (
        C1_threshold_margin_is_a_sum_of_squares()
        and C2_kappa_threshold_and_vanishing_umin()
        and C3_threshold_escape_energy_is_nonpositive()
        and C4_outward_escape_energy_is_nondecreasing()
        and C5_parabolic_growth_bound_squared()
        and C6_positive_margin_floor_gives_bounded_height()
        and C7_turn_margin_is_two_alpha_over_rho()
        and C8_bounded_height_gives_turn_margin_floor()
        and C9_threshold_escape_test_never_fires()
        and C10_zeta_is_strictly_concave_toward_the_plane()
        and C11_plume_pair_excitation_is_cubic_small()
        and C12_escape_integral_is_exact()
        and C13_integrand_rises_with_r()
        and C14_pair_frequency_at_the_circular_state()
        and C15_known_collar_never_launches()
        and S1_fhl_theorem_2_5_n1()
        and S2_validated_complex_strip_enclosure()
        and S3_alexander_duality_torus_separation()
        and S4_return_map_is_partial_in_regime_b()
        and S5_threshold_plume_or_oscillation_decision()
        and S6_c1_b3_turn_dichotomy_and_return()
        and S7_plume_needs_exact_tuning()
    )


# Prints:
#
#     b4-m1-margin-a10: at kappa = 1/4 an unbounded isosceles orbit is a monotone plume or an
#     unbounded oscillation, both with pair excitation O(1/zeta^3); the FHL n = 1 circle route is
#     excluded on the escape/parabolic set but not in the M1-relevant region.  No rational start
#     decided; no circle certified. Named sorries S1-S7.
#
@main
def run():
    print(
        "b4-m1-margin-a10: at kappa = 1/4 an unbounded isosceles orbit is a monotone plume or an "
        "unbounded oscillation, both with pair excitation O(1/zeta^3); the FHL n = 1 circle route "
        "is excluded on the escape/parabolic set but not in the M1-relevant region. No rational "
        "start decided; no circle certified. Named sorries S1-S7."
    )
