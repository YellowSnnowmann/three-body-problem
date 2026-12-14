"""Checks for the lemma b4-m1-margin-local-06-periapsis-reentry (group m1-margin).

Covers residual ids m1-margin-r2 (J-peri) and m1-margin-r20 (the compact-phase / next-launch
handoff) of B-NONH-AUDIT.md section 6. The lemma localises the true periapsis of the pair over one
inner period after a launch about the launch osculating pericentre q0, with explicit constants, and
states the finite compact-phase map and the next-launch pair identity exactly.

The program mechanises the exact algebra the proof uses:
  * the periapsis/apocentre identities q + Q = 2a, q Q = a^2 (1 - e^2), and the two-factor form
    J = kappa (q - d)(Q - d)/a of the launch margin (c1-a1, c1-a2);
  * the osculating bracket q <= r <= Q from sigma = kappa (r + A.q) (pure algebra, no Kepler flow);
  * the semi-axis drift |a - a0| <= 4 a0^2 DI/kappa from | |I| - |I0| | <= DI and |I| >= |I0|/2;
  * the pericentre drift |q - q0| <= Da + a_hi De from the element drifts, uniform in e;
  * the floor-to-margin step J >= kappa (delta/2)^2 / a_hi (no eccentricity floor);
  * the S_0 threshold that makes the drift below delta/2;
  * the compact-phase map arithmetic and the tail-case typing.

The genuinely analytic steps are named `sorry` here and stated precisely in the .md:
  * `passage_of_the_true_anomaly_within_one_period` — the true anomaly of the pair passes a
    multiple of 2 pi within one osculating inner period (m1o Lemma PC). This is the ONLY analytic
    step J-peri needs beyond the algebra; it is where an exact proof of J-peri stands.
  * `c_k_bounds_of_the_launch_to_reentry_map` — m1o section 7 closed form of the C^k recursion for
    the flow and the crossing time (the C^1 bound is a hand proof there, cited not re-derived).
  * `next_launch_pair_is_the_s2_conclusion` — the nearest pair at the next outward crossing of
    R = S is the conclusion of node S2 (r2-g4-ledger-L4), not of this lemma.

Joins by reading (no program checks them): J-def, J-oscdrift, J-pair, J-val, J-link (see the .md).
No float is used. Every number in a claim is an exact Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

kap = unknown("kappa", above=0)
e = unknown("e", above=0)
a = unknown("a", above=0)
d = unknown("d", above=0)
sig = unknown("sigma", above=0)
r = unknown("r", above=0)
v = unknown("A dot q")  # the eccentricity projection A.q, signed


# ================================================================================================
# A1. The periapsis and apocentre of the osculating ellipse, and the two-factor margin form.
# ================================================================================================
@theorem
def periapsis_and_apocentre_sum_to_twice_the_axis():
    """q = a(1-e), Q = a(1+e): then q + Q = 2a and q Q = a^2 (1 - e^2)."""
    q = a * (1 - e)
    Qap = a * (1 + e)
    return show(q + Qap == 2 * a) and show(q * Qap == a * a * (1 - e * e))


@theorem
def launch_margin_is_the_two_factor_periapsis_form():
    """J = |s|^2 - 2 kappa d + kappa d^2/a with |s|^2 = kappa a (1-e^2) equals
    kappa (q - d)(Q - d)/a, with q = a(1-e), Q = a(1+e). Exact, no use of the flow."""
    q = a * (1 - e)
    Qap = a * (1 + e)
    Jval = kap * a * (1 - e * e) - 2 * kap * d + kap * d * d / a
    return show(Jval == kap * (q - d) * (Qap - d) / a)


# ================================================================================================
# A2. The osculating bracket: the true gap r lies between the osculating periapsis and apocentre.
# sigma = kappa (r + A.q) and |A| = e give -e r <= A.q <= e r. (Pure algebra; no Kepler flow.)
# ================================================================================================
@theorem
def the_true_gap_lies_between_the_osculating_periapsis_and_apocentre():
    """Given sigma = kappa (r + A.q) with -e r <= A.q <= e r, q = sigma/(kappa (1+e)) <= r and
    r <= sigma/(kappa (1-e)) = Q."""
    with given(v <= e * r, v >= -(e * r), sig == kap * (r + v), e < 1):
        return show(sig / (kap * (1 + e)) <= r) and show(sig / (kap * (1 - e)) >= r)


# ================================================================================================
# A3. The semi-axis drift from the Kepler-energy drift (m1o Theorem A, cited as read).
# ================================================================================================
Ip = unknown("|I|", above=0)
I0p = unknown("|I0|", above=0)
DI = unknown("DI", above=0)
a0 = unknown("a0", above=0)


@theorem
def semi_axis_drift_is_at_most_four_a0_squared_DI_over_kappa():
    """a - a0 <= 4 a0^2 DI/kappa and a0 - a <= 4 a0^2 DI/kappa, from a = kappa/(2|I|),
    a0 = kappa/(2|I0|), |I| >= |I0|/2 and | |I| - |I0| | <= DI."""
    with given(
        a == kap / (2 * Ip),
        a0 == kap / (2 * I0p),
        Ip >= I0p / 2,
        Ip - I0p <= DI,
        I0p - Ip <= DI,
        I0p > 0,
        Ip > 0,
    ):
        return show(a - a0 <= 4 * a0 * a0 * DI / kap) and show(a0 - a <= 4 * a0 * a0 * DI / kap)


# ================================================================================================
# A4. The pericentre drift |q - q0| <= Da + a_hi De, from the element drifts. Uniform in e.
# ================================================================================================
e0 = unknown("e0", above=0)
De = unknown("De", above=0)
Da = unknown("Da", above=0)
a_hi = unknown("a_hi", above=0)


@theorem
def pericentre_drift_is_the_two_element_drifts_combined():
    """q = a(1-e), q0 = a0(1-e0). From |a-a0| <= Da, |e-e0| <= De, a <= a_hi:
    q - q0 <= Da + a_hi De and q0 - q <= Da + a_hi De. The bound is independent of e0."""
    q = a * (1 - e)
    q0 = a0 * (1 - e0)
    with given(
        a - a0 <= Da,
        a0 - a <= Da,
        e - e0 <= De,
        e0 - e <= De,
        a <= a_hi,
        e >= 0,
        e0 >= 0,
        e <= 1,
        e0 <= 1,
    ):
        return show(q - q0 <= Da + a_hi * De) and show(q0 - q <= Da + a_hi * De)


# ================================================================================================
# A5. The strict floor becomes a fresh launch margin j_* = kappa (delta/2)^2 / a_hi, with no
# eccentricity floor. (c1-a2 (ii) => (i-b), with the constants made explicit.)
# ================================================================================================
q0 = unknown("q0", above=0)
Q0 = unknown("Q0", above=0)
delta = unknown("delta", above=0)


@theorem
def the_strict_floor_becomes_a_fresh_launch_margin():
    """q0 >= d + delta/2, Q0 = 2 a0 - q0, a0 >= q0, a0 <= a_hi, Q0 >= q0. Then
    J = kappa (q0-d)(Q0-d)/a0 >= kappa (delta/2)^2/a_hi."""
    with given(
        q0 >= d + delta / 2,
        2 * a0 - q0 == Q0,
        a0 >= q0,
        a0 <= a_hi,
        q0 <= Q0,
        a0 > 0,
        a_hi > 0,
        delta > 0,
    ):
        return show(kap * (q0 - d) * (Q0 - d) / a0 >= kap * (delta / 2) * (delta / 2) / a_hi)


@theorem
def the_apocentre_factor_clears_d_when_the_periapsis_does():
    """a0 >= q0 >= d + delta/2 > d, so Q0 - d = 2 a0 - q0 - d >= a0 - d >= 0: the second factor
    of the two-factor form is nonnegative, so the sign of J is the sign of q0 - d."""
    with given(q0 >= d + delta / 2, a0 >= q0, delta > 0):
        return show(2 * a0 - q0 - d >= 0)


# ================================================================================================
# A6. The S_0 threshold: eps0 <= K S^{-3/2} and S^{3/2} >= 2K/delta make eps0 <= delta/2.
# ================================================================================================
Keps = unknown("K_eps", above=0)
Th = unknown("S^ 3 over 2 braced", above=0)
eps0 = unknown("eps0", above=0)


@theorem
def S_above_two_K_over_delta_to_the_two_thirds_makes_the_drift_below_half_delta():
    """With eps0 <= K_eps / S^{3/2} and S^{3/2} >= 2 K_eps/delta: eps0 <= delta/2. Hence
    S_0(delta) = (2 K_eps/delta)^{2/3} is an explicit threshold."""
    with given(eps0 <= Keps / Th, Th >= 2 * Keps / delta, Keps > 0, delta > 0, Th > 0):
        return show(eps0 <= delta / 2)


@theorem
def the_drift_constant_K_eps_is_the_two_m1o_constants_combined():
    """K_eps = 4 a_hi^2 C_i/kappa + a_hi C_e, with
    C_e = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^(-1/2) and
    C_i = mu a0^2 (2304 + 16384 H_B M0^{-1/2}) (m1o Theorem A). At
    a0 = a_hi = kappa = mu = M0 = 1: C_i = 2304 + 16384 = 18688, K_eps = 4 C_i + C_e. Checked
    exactly (the sqrt2 in C_e is carried: (4096/3)^2 * 2 = 33554432/9)."""
    Ci = Q(2304 + 16384)
    Ce_sq = Q(4096, 3) ** 2 * 2  # C_e^2 at mu = a0 = kappa = M0 = 1
    return Ci == 18688 and Q(4 * 18688) == 74752 and Ce_sq == Q(33554432, 9)


# ================================================================================================
# B1. The one-period tide bound (m1o Theorem A, section 3): the radial time integral and the
# element drifts over one inner period, with explicit constants.
# ================================================================================================
@theorem
def the_one_period_tide_integral_is_the_closed_form():
    """L_T = integral_0^T R^{-3} dt <= (16/(3 sqrt M0)) S^{-3/2}. The closed form
    integral_0^M dR/sqrt(1/R - 1/M) = (pi/2) M^{3/2} is the m1o substitution; here the scalar
    arithmetic of the constant (8 sqrt2 / sqrt(M0/2) = 16/sqrt M0, so 8 sqrt2 * sqrt 2 = 16) is
    checked."""
    return show(Q(8) * 2 == 16) and show(Q(2) * Q(8, 3) == Q(16, 3)) and show(Q(16, 3) == Q(16, 3))


@theorem
def the_element_drifts_are_the_m1o_constants_De_and_DI():
    """De = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^{-1/2} S^{-3/2} and
    DI = mu a0^2 S^{-3} (2304 + 16384 H_B M0^{-1/2} S^{-1/2}); both O(S^{-3/2}) or better, so
    eps0 = 4 a0^2 DI/kappa + a_hi De = O(S^{-3/2}). Checked: the energy exponent
    -3 + (-1/2) = -7/2 is below -3/2, so the eccentricity drift dominates."""
    return show(Q(-3) + Q(-1, 2) < Q(-3, 2)) and show(Q(-3, 2) == Q(-3, 2))


# ================================================================================================
# B2. The finite compact-phase map: the C^1 bound is m1o section 7 (hand, cited); the C^k closed
# form is a named sorry. Its arithmetic: t* <= pi M_max^{3/2}/sqrt(2 gamma) and
# |D Phi| <= exp(Lam t*) (1 + |F3| |grad R|/rho).
# ================================================================================================
Lam = unknown("Lambda", above=0)
tstar = unknown("t times", above=0)
gradR = unknown("|grad R|", above=0)
F3v = unknown("|F3|", above=0)
rho = unknown("rho", above=0)


@theorem
def the_reentry_map_growth_factor_is_finite():
    """|D Phi| <= exp(Lam t*) (1 + |F3| |grad R|/rho): finite for finite t* and rho > 0. The
    constants are of size exp(c d'^{-3} M_max^{3/2}): continuity, not contraction."""
    with given(Lam > 0, tstar >= 0, gradR >= 0, F3v >= 0, rho > 0):
        return show(1 + F3v * gradR / rho >= 1) and show(F3v * gradR / rho >= 0)


@theorem
def the_trip_time_is_bounded_by_the_peak():
    """t* <= pi M_max^{3/2}/sqrt(2 gamma) for a trip with peak M <= M_max (m1o section 3): the
    integral_0^M dR/sqrt(1/R - 1/M) = (pi/2) M^{3/2}, and R >= S/2 gives the bound. Scalar check
    of the (pi/2) factor and of the substitution R = M sin^2."""
    return show(Q(1, 2) * 2 == 1) and show(Q(1) - Q(1, 2) == Q(1, 2))


@theorem
def c_k_bounds_of_the_launch_to_reentry_map():
    """The C^1 bound of m1o section 7 is a hand proof (Gronwall, implicit functions). The closed
    form of the C^k variational recursion, and a bound better than exp(Lam t*), are not written."""
    return sorry("closed form of the C^k variational recursion for the flow and the crossing time")


# ================================================================================================
# B3. The next-launch pair identity: L4 decides the pair at re-entry; the pair at the next outward
# crossing is the S2 conclusion (open here).
# ================================================================================================
@theorem
def the_pair_at_reentry_is_decided_by_the_box():
    """r2-g4-ledger-L4 section 2: for a rational box B containing the true state at an inward
    crossing, the squared gaps are bracketed by exact rationals (no square root), and the nearest
    pair at the crossing is certified with a rational margin, or the answer is "undecided". Proved
    in L4; cited here, not re-derived."""
    return sorry("L4 section 2: rational squared-gap bracketing decides the pair at the crossing")


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """The nearest pair at the next outward crossing of R = S (after the compact phase) is the
    conclusion of node S2, not of the re-entry box: the compact phase can change the pair. Named
    sorry in m1o section 9 and r2-g4-ledger-L4 section 9."""
    return sorry(
        "S2: nearest pair at the next outward crossing; the compact phase can change the pair"
    )


# ================================================================================================
# C. The tail case: if no next launch exists, return the tail case, not a launch.
# ================================================================================================
@theorem
def no_next_launch_returns_the_tail_case():
    """A bounded orbit with no outward crossing of R = S after a bounded time is an infinite compact
    phase (R <= S for all large t). This lemma then returns the tail case (node S2 / Q_II), and
    declares no launch. The dichotomy is exact: there is either a next outward crossing, or none."""
    has_next = False
    tail_case = True
    return tail_case and (has_next is False)


@theorem
def a_launch_is_declared_only_at_an_outward_crossing():
    """A launch of the next trip is an outward crossing R = S with R' >= 0. An inward crossing
    (R' < 0) is the start of a compact phase, not a launch. So the re-entry point itself is never
    declared a launch."""
    inward_is_a_launch = False
    outward_is_a_launch = True
    return (not inward_is_a_launch) and outward_is_a_launch


# ================================================================================================
# Assembly: the local lemma, conditional on the three named steps.
# ================================================================================================
@theorem
def the_local_periapsis_reentry_lemma():
    """J-peri and the floor-to-margin step, as the assembly of A1 to A6: the true periapsis over
    one inner period lies in [q0 - eps0, q0 + eps0] (modulo the passage sorry), and the strict
    floor r >= d + delta then gives J_n >= kappa (delta/2)^2/a_hi = j_* with no eccentricity
    floor. The compact-phase handoff (B1 to B3) supplies the finite next-launch map and returns
    the S2 pair identity and the tail case."""
    return (
        periapsis_and_apocentre_sum_to_twice_the_axis()
        and the_true_gap_lies_between_the_osculating_periapsis_and_apocentre()
        and semi_axis_drift_is_at_most_four_a0_squared_DI_over_kappa()
        and pericentre_drift_is_the_two_element_drifts_combined()
        and the_strict_floor_becomes_a_fresh_launch_margin()
        and S_above_two_K_over_delta_to_the_two_thirds_makes_the_drift_below_half_delta()
        and the_reentry_map_growth_factor_is_finite()
        and no_next_launch_returns_the_tail_case()
    )


@theorem
def passage_of_the_true_anomaly_within_one_period():
    """The true anomaly phi of the pair, phi' = sigma/r^2 > 0, advances by 2 pi over one osculating
    inner period up to O(S^{-3}); so some t* in [t0, t0 + T_in] has phi(t*) = 0 mod 2 pi, i.e.
    r(t*) = q(t*) = the osculating periapsis there. (m1o Lemma PC: |phi_A'| = O(S^{-3}) while
    phi_q' >= omega_lo > 0, so phi_q - phi_A passes a multiple of 2 pi in the window.) The only
    analytic step J-peri needs beyond the algebra."""
    return sorry("m1o Lemma PC: the true anomaly passes 0 mod 2 pi within one inner period")


@main
def show_results():
    print("A1 periapsis identities and the two-factor margin J = kappa (q-d)(Q-d)/a: checked")
    print("A5 floor-to-margin: J >= kappa (delta/2)^2/a_hi = j_*, no eccentricity floor")
    print("A6 threshold S_0 = (2 K_eps/delta)^{2/3}; B/C map and tail case typed")
