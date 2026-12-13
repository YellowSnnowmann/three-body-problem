"""Exact checks for r2-g5-p2-first-return-defect-all-orders.md (lemma of g5-p2, kind new-math).

Checked here, in exact algebra:
  1. The energy identity c (F(P) - F*(d2) - F(x) + F*(d)) = J(d) - J(d2), where J(d) is the
     inner energy at infinity of the critical continuation of d.
  2. F - F* = (v - v*)(v + v*) at a section state, so sign(Delta) = sign(F - F*) exactly.
  3. F(x) - F*(d) = v^2 - v*^2 = -2 v* eps + eps^2 for the shot v = v* - eps, so it tends to 0.
  4. The telescoping c Theta = [Ibar(x) - Ibar(P)] + D(d) - D(d2) with J = Ibar + D.
  5. The sign-set bookkeeping: both signs recur iff |centre| < amplitude (finite model).
  6. Scales: parabolic periapse R_min = p/2, and the complex-time singularity of the parabolic
     Kepler time law at tan(nu/2) = i is at t = i p^(3/2) / (3 sqrt K) (exact Gaussian rationals).
Joins by reading (no program checks them): see the markdown file, section 0.
Not checked: that total energy has the form A (I - W2) + B F, the leg bound D = O(S^-9/2),
the convergence of the return state to the inbound family, the passage, the exponential estimate.
No float is used.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def energy_identity_for_the_first_return_defect():
    """Etot = I - W + c F is the same at x and at P.  J(d) := I(x) - W(x) + c F*(d) and likewise J(d2).
    Then c ((F_P - Fs2) - (F_x - Fs1)) = J(d) - J(d2)."""
    ix, wx, fx, fs1 = unknown("Ix"), unknown("Wx"), unknown("Fx"), unknown("Fs1")
    wp, fp, fs2, c = unknown("Wp"), unknown("Fp"), unknown("Fs2"), unknown("c")
    # Solve Etot(P) = Etot(x) for I(P).
    ip = ix - wx + c * fx + wp - c * fp
    j1 = ix - wx + c * fs1
    j2 = ip - wp + c * fs2
    lhs = c * ((fp - fs2) - (fx - fs1))
    return show((lhs - (j1 - j2)) == 0)


@theorem
def the_energy_defect_at_a_section_state_factors():
    """F = v^2 + h^2/S^2 - 2K/S, F* = v*^2 + h^2/S^2 - 2K/S, so F - F* = (v - v*)(v + v*)."""
    v, vs, h, s, k = unknown("v"), unknown("vs"), unknown("h"), unknown("S"), unknown("K")
    with given(s > 0):
        f = v**2 + h**2 / s**2 - 2 * k / s
        fs = vs**2 + h**2 / s**2 - 2 * k / s
        return show(((f - fs) - (v - vs) * (v + vs)) == 0)


@theorem
def sign_of_delta_is_the_sign_of_the_energy_defect():
    """v, v* > 0 give v + v* > 0, so F - F* and v - v* have the same sign."""
    v, vs = unknown("v"), unknown("vs")
    with given(v > 0, vs > 0):
        return show(v + vs > 0)


@theorem
def the_start_defect_of_the_shot_is_minus_two_vstar_eps_plus_eps_squared():
    """v = v* - eps: v^2 - v*^2 = -2 v* eps + eps^2.  It tends to 0 with eps."""
    vs, e = unknown("vs"), unknown("eps")
    return show(((vs - e) ** 2 - vs**2 - (-2 * vs * e + e**2)) == 0)


@theorem
def theta_telescopes_into_the_passage_defect_and_two_leg_defects():
    """J = Ibar + D at x and at P.  c Theta = J(d) - J(d2) = [Ibar(x) - Ibar(P)] + D(d) - D(d2).
    With Ibar(x) - Ibar(P) = [Ibar(x) - Ibar(E)] + [Ibar(E) - Ibar(P)] this splits into a leg term, a passage
    term and the outgoing-ray terms."""
    ibx, ibe, ibp, dd1, dd2 = (unknown(n) for n in ("Ibx", "Ibe", "Ibp", "D1", "D2"))
    j1, j2 = ibx + dd1, ibp + dd2
    split = (ibx - ibe) + (ibe - ibp) + dd1 - dd2
    return show(((j1 - j2) - split) == 0)


@theorem
def one_sided_energy_floor_at_the_section():
    """F >= -2K/S + h^2/S^2 >= -2K/S at R = S (v^2 >= 0, h^2 >= 0).  So the outer binding at R = S is at most
    2K/S, and a passage that loosens the inner pair by more than c * 2K/S leaves no second outward crossing."""
    v2, h2, s, k = unknown("v2"), unknown("h2"), unknown("S"), unknown("K")
    with given(v2 >= 0, h2 >= 0, s > 0, k > 0):
        return show(v2 + h2 / s**2 - 2 * k / s >= -2 * k / s)


def both_signs_recur(values, eps_shift):
    """Finite model of section 5: mu takes the listed values on the circle, the offset eps_shift is the
    vanishing term.  Both signs occur iff min < -shift and max > -shift."""
    lo, hi = min(values), max(values)
    return lo + eps_shift < 0 < hi + eps_shift


@theorem
def both_signs_recur_iff_the_oscillating_part_dominates_the_centre():
    """mu = centre + a(theta), |a| <= A with the bound attained.  Zero of mu + 0 on the range iff |centre| < A
    (strict case).  Checked on a grid of exact rationals."""
    amp = Q(3, 10)
    for centre in (Q(-1, 2), Q(-3, 10), Q(-1, 5), Q(0), Q(1, 7), Q(3, 10), Q(2, 5)):
        values = [centre - amp, centre, centre + amp]
        if both_signs_recur(values, Q(0)) != (abs(centre) < amp):
            return False
    return True


@theorem
def a_vanishing_shift_does_not_change_the_strict_case():
    """If |centre| < A then there is a gap g > 0 with min + s < 0 < max + s for every |s| < g."""
    amp = Q(3, 10)
    centre = Q(1, 10)
    gap = amp - abs(centre)
    for sh in (-gap / 2, Q(0), gap / 2):
        if not both_signs_recur([centre - amp, centre + amp], sh):
            return False
    return True


@theorem
def parabolic_periapse_and_the_time_to_the_complex_singularity():
    """Parabola R = p (1 + D^2) / 2, D = tan(nu/2); time t = (1/2) sqrt(p^3/K) (D + D^3/3).
    Periapse at D = 0 gives R = p/2.  At D = i the radius vanishes (R = 0) and t = (1/2)(i - i/3) sqrt(p^3/K)
    = (i/3) sqrt(p^3/K).  Gaussian rationals as pairs (re, im)."""
    # D = i: 1 + D^2 = 0.
    d2 = (Q(-1), Q(0))  # i^2
    r_zero = (1 + d2[0], d2[1])
    # D + D^3/3 with D = i, D^3 = -i.
    inner = (Q(0), Q(1) + Q(-1, 3))
    t_coeff = (inner[0] / 2, inner[1] / 2)
    return r_zero == (Q(0), Q(0)) and t_coeff == (Q(0), Q(1, 3))


@theorem
def the_time_scale_of_the_complex_singularity_is_set_by_periapse_not_by_S():
    """sqrt(p^3/K)/3 with p = 2 R_min: depends on R_min only, there is no S in it.  The inner period is O(1).
    So the ratio (singularity distance)/(inner period) is (R_min)^(3/2) up to constants."""
    rmin, k = unknown("Rmin"), unknown("K")
    with given(rmin > 0, k > 0):
        p = 2 * rmin
        return show(p > 0) and show(p**3 / k > 0)


@theorem
def total_energy_has_the_form_A_times_I_minus_W_plus_c_F():
    """Hand join J-E: with W := W2 = W - W(0, Y) and F the outer Kepler energy (monopole absorbed in K)."""
    return sorry("hand join J-E: the energy has the stated form with a constant c > 0 (checked by reading m1o-reentry-same-pair-gap-floor and p2 6.1)")


@theorem
def the_outgoing_critical_ray_defect_is_small():
    """D(d) = Ibar(infinity) - Ibar(x) on the critical shot is O(S^-9/2): Theorem 1 of r2-g2-m1-energy-adiabatic-defect,
    for a parabolic leg (hand join J-PAR: the theorem is stated for a bound leg, the limit M to infinity is not written there)."""
    return sorry("hand join J-PAR: the leg theorem for the parabolic leg, and J-LEG, J-AV of the cited leaf")


@theorem
def the_return_state_converges_to_the_inbound_parabolic_family():
    """H-conv: dist(d_E(eps), {gamma(theta)}) -> 0 as eps -> 0, with theta_E(eps) - theta -> 0 mod 2 pi,
    gamma(theta) the inbound state of the time-reversed critical ray with asymptotic data of d."""
    return sorry("H-conv: convergence of the return state to a circle of inbound parabolic states (hand sketch in md section 5)")


@theorem
def the_passage_defect_as_a_function_of_the_inbound_phase():
    """The passage defect Ibar(E) - Ibar(P) is a function of theta.  Whether it is constant (zero) in theta is not known: the
    open core.  The claim of the lemma needs it to vanish to all orders in 1/S."""
    return sorry("PASS: the compact passage E -> P is not treated anywhere in the repo (node S2); nothing says it conserves Ibar")


@theorem
def the_leg_defect_beyond_all_orders():
    """L-exp: Ibar_N(E) - Ibar_N(x) = O(exp(-c S^(3/2))) for the optimal-order dressing.  Melnikov-type estimate."""
    return sorry("L-exp: exponentially small non-secular exchange on a leg with R >= S; analytic adiabatic theory (Neishtadt), not read")
