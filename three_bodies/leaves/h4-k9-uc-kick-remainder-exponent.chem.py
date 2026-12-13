"""Scalar steps of h4-k9-uc-kick-remainder-exponent (see the markdown beside it).

The lemma under test, clause by clause. The real planar orbit's outer-energy change between
apocentres is

    delta(B)(phi) = -(1/rho) A_1 sin(phi) + R(phi),      phi = l0 + 2 varpi,
    A_1 = gamma a^2 |Y_1(e)| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K)),

with the remainder R:

* clause (a) TRACKING:  sup_phi |R(phi)| = o(A_1) as P -> infinity, at fixed coupling gamma.
* clause (b) LOWER BOUND:  |delta(B)(phi)| >= c A_1 on a set of phases of positive measure,
  with c independent of P.

What this program checks, honestly:

 (Part 1) the exact exponent and the two constants of the first-order integral J_+ -- kept from
          the earlier pass, unchanged and correct.
 (Part 2) THE NEW CONTENT: clause (b) is NOT clause (a). It needs only a *finite ratio*
          eta = limsup sup|R| / A_1 < 1/(2 rho), not eta = 0. Proved here: the sign-set lower
          bound from a ratio bound, the two-phase form that needs the ratio only at two phases,
          and the separation of the two clauses (a fixed ratio gives clause (b) but not (a)).
 (Part 3) the algebraic apocentre tide is o(A_1) in the kick regime, and the coupling order
          count -- kept from the earlier pass.
 (Part 4) the named `sorry`, none hidden.

This leaf still does NOT prove or refute the lemma. It corrects the earlier pass's reading of
clause (b), pins the obstruction to one explicitly defined quantity, and gives a second route
(the pinch/steepest-descent residue) to the same quantity.

Joins made by reading (no program here checks them; each is named below):
 (J1) Units and symbols of note 95 sec 1, as read in r2-g6b-low-spin-plunge-Uc and
      r3-k9-uc-uc-kick-formula-and-sign: G(m1+m2) = 1, K = 1 + gamma, E = eps + rho B - Psi
      conserved, P = H^2/K, outer pericentre r_p = P/2 on a near-parabola,
      rho = gamma/(K nu). gamma = 1 at the repository masses, so the coupling is NOT small
      here; with nu = 3/16 this gives rho = 8/3 and 1/(2 rho) = 3/16.
 (J2) The first-order energy-change integral for the quadrupole tide, and the parabola
      parametrisation R = r_p (1 + eta^2), t = tau (eta + eta^3/3), tau^2 = 2 r_p^3 / K.
      Hand derivation, re-given in the markdown.
 (J3) The coalescing saddle-pole lemma: the steepest-descent contour for
      J_+(x) = int e^{i x (eta + eta^3/3)} (1 + i eta)^(-4) d eta passes through the pole
      eta = i, which is also the saddle. Standard complex analysis; the half residue is used.
      NOT re-proved here (the leading constant IS checked, Part 1).
 (J4) The Duhamel representation of the orbit correction and the locality of the complex
      singularities of the second-order integrand (outer at Im t = (2/3) tau, inner Kepler
      collision at Im t = O(1)). Hand derivation in the markdown.
 (J5) Continuity of phi -> delta(B)(phi) in the collision-free regime, and that phi sweeps a
      full turn over the launch family (so phi = pi/2 and 3 pi/2 are admissible phases).
      Read from r2-g6b-low-spin-plunge-Uc; used only in Theorem 4 (md).
 (J6) r3-k9-uc-uc-fall-tracks-kepler supplies the real orbit reaching pericentre near P/2
      with relative O(P^-2) for P >= 3e4, S >= P^3; used as the input curve for G(n), not
      re-derived. The lemma states S >= P^2; the mismatch (S >= P^3 needed) is carried.

Sources (quoted only, NOT read; nothing here rests on them): Heggie 1975, Roy and Haddow
2003, Petrosky and Broucke, Neishtadt, Lazutkin, Gelfreich, Treschev.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The exponent and the prefactor, with the exact constants. (Kept.)
# ---------------------------------------------------------------------------


@theorem
def exponent_is_n_P_three_halves_over_three_root_K():
    """((2 tau/3) n)^2 * 9 K = n^2 P^3 when tau^2 K = 2 r^3 and r = P/2, i.e.
    (2 tau/3) n = n P^(3/2)/(3 sqrt K). This is the exact exponent of the kick."""
    tau, n, P, K, r = (unknown(s) for s in ("tau", "n", "P", "K", "r"))
    with given(
        K > 0,
        P > 0,
        r == P / 2,
        tau * tau * K == 2 * r**3,
        example=[tau == 1, n == 1, P == 2, K == 2, r == 1],
    ):
        return show(((2 * tau / 3) * n) ** 2 * 9 * K == n * n * P**3, using=[tau * tau * K, r])


@theorem
def gamma_recurrence_gives_the_leading_constant():
    """The finite part of int v^-4 e^-v^2 dv is Gamma(-3/2) = (4/3) Gamma(1/2) = 4 sqrt(pi)/3:
    from Gamma(-1/2) = Gamma(1/2)/(-1/2), i.e. Gamma(-1/2) * (-1/2) = Gamma(1/2), and
    Gamma(-3/2) = Gamma(-1/2)/(-3/2), i.e. Gamma(-3/2) * (-3/2) = Gamma(-1/2).
    (The signs matter: Gamma(-1/2) < 0 and Gamma(-3/2) > 0.)"""
    g1, gm1, gm3 = (unknown(s) for s in ("g1", "gm1", "gm3"))
    with given(
        gm1 * (-1 / 2) == g1,
        gm3 * (-3 / 2) == gm1,
        example=[g1 == 3, gm1 == -6, gm3 == 4],
    ):
        return show(gm3 == 4 * g1 / 3)


@theorem
def half_residue_ratio_is_root_pi_over_four():
    """(pi/3)/(4 sqrt(pi)/3) = sqrt(pi)/4 when r^2 = pi and r = sqrt(pi) > 0. This is the relative
    size of the half-residue term -(pi/3) x e^(-2x/3) against the leading
    (4 sqrt(pi)/3) x^(3/2) e^(-2x/3): the first-order integral has relative error O(x^(-1/2)),
    not O(x^(-1))."""
    p, r = (unknown(s) for s in ("p", "r"))
    with given(r * r == p, r > 0, example=[p == 4, r == 2]):
        return show((p / 3) / (4 * r / 3) == r / 4)


# ---------------------------------------------------------------------------
# Part 2. THE NEW CONTENT. Clause (b) decoupled from clause (a): it needs only a
# finite ratio eta = limsup sup|R| / A_1 < 1/(2 rho), not eta = 0.
# ---------------------------------------------------------------------------


@theorem
def ratio_criterion_positive_sign():
    """With delta = -(A/rho) s + R, A > 0, rho > 0, a ratio bound R <= eta A with 2 rho eta < 1,
    and s >= 1/2, the kick obeys delta <= -A(1/(2 rho) - eta) < 0, so |delta| >=
    (1/(2 rho) - eta) A on the positive-sign set {s >= 1/2}, which has positive measure. This is
    clause (b) from a RATIO bound (eta > 0 allowed), not from the o(A) of clause (a)."""
    A, rho, eta, R, s = (unknown(x) for x in ("A", "rho", "eta", "R", "s"))
    with given(
        A > 0,
        rho > 0,
        2 * rho * eta < 1,
        eta * A >= R,
        s >= 1 / 2,
        example=[A == 4, rho == 2, eta == 0, R == 0, s == 1],
    ):
        return all(
            [
                show(-A * s / rho + R <= -(A / (2 * rho)) + eta * A, using=[R, s]),
                show(-(A / (2 * rho)) + eta * A == -A * (1 / (2 * rho) - eta)),
                show(1 / (2 * rho) - eta > 0),
            ]
        )


@theorem
def ratio_criterion_negative_sign():
    """The mirror of the positive-sign theorem: with -R <= eta A, 2 rho eta < 1 and s <= -1/2,
    delta >= (1/(2 rho) - eta) A > 0, so |delta| >= (1/(2 rho) - eta) A there."""
    A, rho, eta, R, s = (unknown(x) for x in ("A", "rho", "eta", "R", "s"))
    with given(
        A > 0,
        rho > 0,
        2 * rho * eta < 1,
        eta * A >= -R,
        s <= -1 / 2,
        example=[A == 4, rho == 2, eta == 0, R == 0, s == -1],
    ):
        return all(
            [
                show(-A * s / rho + R >= A / (2 * rho) - eta * A, using=[R, s]),
                show(A / (2 * rho) - eta * A == A * (1 / (2 * rho) - eta)),
                show(1 / (2 * rho) - eta > 0),
            ]
        )


@theorem
def two_phase_criterion():
    """Clause (b) needs the remainder only at the two extremal phases, not its sup. At phi = 3pi/2
    the kick is Dp = A/rho + Ra, at phi = pi/2 it is Dm = -A/rho + Rb. Then
    max(|Dp|, |Dm|) >= A/rho - |Ra - Rb|/2, so the two-sided bound with constant c holds as soon
    as |Ra - Rb| <= 2(1/rho - c) A. This is strictly weaker than a sup bound on |R|."""
    A, rho, Ra, Rb = (unknown(x) for x in ("A", "rho", "Ra", "Rb"))
    with given(A > 0, rho > 0, example=[A == 2, rho == 1, Ra == 0, Rb == 0]):
        Dp = A / rho + Ra
        Dm = -A / rho + Rb
        return all(
            [
                show(Dp - Dm == 2 * A / rho + (Ra - Rb), using=[Dp, Dm]),
                show(abs(Dp - Dm) <= 2 * max(abs(Dp), abs(Dm)), using=[Dp, Dm]),
                show(abs(2 * A / rho + (Ra - Rb)) >= 2 * A / rho - abs(Ra - Rb), using=[A, rho]),
                show(2 * (A / rho - abs(Ra - Rb) / 2) == 2 * A / rho - abs(Ra - Rb)),
            ]
        )


@theorem
def clause_b_holds_but_clause_a_fails_at_a_fixed_ratio():
    """SEPARATION of the two clauses. A fixed ratio eta = 1/(4 rho) satisfies 0 < eta < 1/(2 rho),
    so by Part 2 clause (b) holds with c = 1/(4 rho) > 0, while eta is bounded away from 0, so
    sup|R| = eta A_1 is NOT o(A_1) and clause (a) fails. Hence clause (b) is strictly weaker than
    clause (a); the earlier pass's 'both clauses reduce to the same remainder' is corrected."""
    rho = unknown("rho")
    with given(rho > 0, example=[rho == 2]):
        return all(
            [
                show(1 / (4 * rho) > 0),
                show(2 * rho * (1 / (4 * rho)) < 1),
                show(1 / (2 * rho) - 1 / (4 * rho) > 0),
            ]
        )


# ---------------------------------------------------------------------------
# Part 3. The apocentre tide and the coupling order count. (Kept.)
# ---------------------------------------------------------------------------


@theorem
def tidal_at_apocentre_is_below_the_kick_in_the_kick_regime():
    """In the regime A >= c/S (kick beats the binding rho|B| ~ c/S) and with the apocentre tide
    O(C/S^3), the relative size C/(A S^3) <= C/(c S^2) -> 0, so the algebraic tide measured at
    apocentres is o(A_1) exactly where the kick is used."""
    A, S, c, C = (unknown(x) for x in ("A", "S", "c", "C"))
    with given(A > 0, S > 0, c > 0, C > 0, c <= A * S, example=[A == 2, S == 2, c == 1, C == 1]):
        return all(
            [
                show(C / (c * S**2) >= C / (A * S**3), using=[c]),
                show(C / (c * S**2) > 0),
            ]
        )


@theorem
def second_order_relative_size_is_the_coupling():
    """Model the energy exchange as X = a1 g + a2 g^2, coupling 0 < g <= 1, comparable algebraic
    coefficients 1 <= a1, a2 <= 4. The relative remainder (a2 g^2)/(a1 g) = (a2/a1) g lies in
    [g/4, 4 g], bounded away from 0 at fixed g. So a second-order term at the SAME exponent gives
    a remainder Theta(g A_1), which breaks clause (a) but (Part 2) need not break clause (b).
    ASSUMPTION, not proved: that 1 <= a1, a2 <= 4 on the whole eccentricity range [e0, 1-e0],
    i.e. that the algebraic coefficient ratio a2/a1 is Theta(1) there. Together with the
    inner-singularity cancellation (sorry 1) this is one of the two unproven steps behind the
    reading 'kappa > 0 at fixed gamma'; the implication checked below is scalar and conditional
    on that assumption."""
    a1, a2, g = (unknown(s) for s in ("a1", "a2", "g"))
    with given(
        a1 >= 1,
        a1 <= 4,
        a2 >= 1,
        a2 <= 4,
        g > 0,
        g <= 1,
        example=[a1 == 1, a2 == 1, g == 1],
    ):
        return all(
            [
                show((a2 * g * g) / (a1 * g) == (a2 / a1) * g),
                show((a2 / a1) * g >= g / 4),
                show((a2 / a1) * g <= 4 * g),
            ]
        )


# ---------------------------------------------------------------------------
# Part 4. The open core and the named steps. Nothing is hidden under another step.
# ---------------------------------------------------------------------------


@theorem
def real_orbit_kick_remainder_with_exact_exponent():
    """NOT shown. The true change of the osculating outer energy between apocentres equals
    -(1/rho) A_1 sin(l0 + 2 varpi) plus a remainder R with sup_phi |R| = o(A_1), at fixed
    coupling. This is clause (a). It is exactly the exponentially-small-splitting-with-exact-
    constant problem for the planar Kepler-pair: whether the second-order (and higher) coupling
    terms carry a strictly larger exponent than the first. Open; no proof known. Clause (b) does
    NOT need it (Part 2); clause (b) needs only sup|R| <= eta A_1 with eta < 1/(2 rho)."""
    return sorry(
        "exact-exponent o(A_1) uniform remainder of the real three-body outer energy change"
    )


@theorem
def second_order_outer_exponent_pinch_rate():
    """NOT shown. The second route to the same quantity: the exponential rate of the second-order
    term T_2 = int d{E,h}(z_0(t)) . z_1(t) dt is set by the pinch of the outer saddle
    (Im t = (2/3) tau) in the two integration variables. If the pinch sum is 2*(2/3), the rate is
    (4/3) n tau and T_2 = o(T_1) (clause (a) TRUE); if it is (2/3), the rate equals the first
    order and T_2 = Theta(gamma T_1) (clause (a) FALSE at fixed gamma). The exponent is decided by
    the residue of the outer kernel R^-3 e^{-2i Theta} in the double integral; this is a concrete
    steepest-descent computation, not run here. Open."""
    return sorry("pinch exponent of the double integral T_2 at the outer saddle")


@theorem
def first_hansen_coefficient_is_negative():
    """NOT shown. Y_1(e) = <(r/a)^2 e^(2 i theta) e^(-i l)> is negative for every e in (0,1), so
    |Y_1| is bounded below on [e0, 1-e0]. Exact small-e series: Y_1 = -3 e + (13/8) e^3 +
    (5/192) e^5 + ... (leading coefficient -3, correcting the -3/2 of
    r3-k9-uc-uc-kick-formula-and-sign sec 5). Float quadrature supports it (Y_1 = -0.150 at
    e = 0.05), but a float run is evidence, not proof."""
    return sorry("Y_1(e) < 0 on (0,1): Bessel / residue series sign")


@theorem
def second_order_circular_amplitude_rate():
    """NOT shown. For a circular inner orbit (e = 0) the first-order k = 1 coefficient Y_1(0) = 0,
    so A_1 = 0 and clause (a)'s formula is empty; the leading kick is second order in the tide,
    amplitude proportional to the induced eccentricity times the outer kernel. Whether the
    induced-eccentricity rate is algebraic (the reading) or exponentially small is open, and the
    phase has not been derived. Float evidence (r3 leaf sec 8) gives the same outer rate; a float
    run is evidence, not proof."""
    return sorry("circular-inner-pair (e -> 0) second-order kick rate: algebraic vs exponential")
