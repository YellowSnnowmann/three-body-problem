"""R2 G2: the normal-form domain contains the exact return arc (scalar steps only).

Checks, in exact rational arithmetic (no floats), the numeric steps of the .md:
  * A: a real perturbation of size delta <= 1/200 moves (a, |b|) from the arc set
       (a in [4/5, 6/5], |b| <= 1/5, r in [1/2, 3/2], |u| <= 2) into (a in [7/10, 13/10], |b| <= 3/10);
  * A: the same estimates for a complex perturbation, so 1 - |b| >= 1/2 on the tube (e_in < 1);
  * A: r >= 0.49 and R p^2 >= 1/16 - sigma give R >= 2 r when p^2 <= 1/60 (no r = 0, R = 0);
  * A: the c and tau margins, as inequalities in (rho, K, d), on a grid of sample masses;
  * C: the contraction step for the inverse of Phi: eps <= sigma/16 gives Lipschitz <= 1/8, and
       4 sqrt(12) <= 14 (the polydisc to ball factor of the Cauchy estimate);
  * E: the continuity argument closes when both Gronwall bounds are below the margins.

What it does not check, and names by sorry: the domain N0 of the normal form, the C^0 and C^9
bounds N1, N2 of the remainder, the triangular bound N3 on the normal-form field, the chart bound
Ch, and the H1 facts of h41-section-chart-uniform (read, not repeated here).
"""

from fractions import Fraction as Rat

from chemlean import *

D = Rat(1, 200)  # delta_0, the real margin for the a, b steps


def inv_a_shift(delta):
    """Bound on |Delta(1/a)| for |Delta q|, |Delta u| <= delta, r >= 1/2, |u| <= 2."""
    return 2 * delta / (Rat(1, 2) * (Rat(1, 2) - delta)) + delta * (4 + delta)


def b_shift(delta):
    """Bound on |Delta b| (b = u x s - q/r), with |s| <= 11/10, |q| <= 3/2, |u| <= 2."""
    ds = delta * (2 + delta) + Rat(3, 2) * delta
    return delta * (Rat(11, 10) + ds) + 2 * ds + 2 * delta / Rat(1, 2)


@theorem
def the_a_range_is_kept_under_a_small_real_move():
    """1/a in [5/6, 5/4] and |Delta(1/a)| <= x give a' in [7/10, 13/10] for delta <= 1/200."""
    x = inv_a_shift(D)
    return (Rat(5, 6) - x > 0) and 1 / (Rat(5, 6) - x) <= Rat(13, 10) and 1 / (Rat(5, 4) + x) >= Rat(7, 10)


@theorem
def the_b_range_is_kept_under_a_small_real_move():
    """|b| <= 1/5 and |Delta b| <= b_shift give |b'| <= 3/10 for delta <= 1/200."""
    return Rat(1, 5) + b_shift(D) <= Rat(3, 10)


@theorem
def one_minus_the_inner_eccentricity_is_at_least_a_half_on_the_tube():
    """The same shift holds for complex moves of size sigma <= 1/200, so |b.b|^(1/2) <= 3/10 + shift."""
    return 1 - (Rat(3, 10) + b_shift(D)) >= Rat(1, 2)


@theorem
def the_inner_distance_stays_away_from_zero_on_the_tube():
    """r >= 1/2 - 1/200 on the real nbhd, |q.q - r^2| <= 2 r sigma + sigma^2 << r^2: no collision r = 0."""
    r = Rat(1, 2) - D
    shift = 2 * Rat(3, 2) * D + D * D
    return r >= Rat(49, 100) and shift < r * r / 4


@theorem
def the_outer_distance_is_at_least_twice_the_inner_one():
    """|Y'| >= 1/8 on the arc, 1/16 on the domain; R = |Y'|/p^2 >= 1/(16 p^2) >= 2 * (13/10)^2 for p^2 <= 1/60."""
    p2 = Rat(1, 60)
    return (Rat(1, 16) - D - Rat(0)) / p2 >= 2 * (Rat(13, 10) ** 2) and (Rat(1, 16) - D) > 0


@theorem
def the_c_and_tau_margins_hold_on_a_grid_of_masses():
    """With N = delta (2 rho K/d + 4 sqrt(K) + 2) and sqrt(K) taken as the rational s,
    delta = s d / (64 (2 rho s^2 + 4 s + 2)) gives N <= s/64 (so |Delta c| <= 1/4 with 9.3 delta <= 1/8),
    and delta <= d / (4 rho (70 K + 4 s + 1)) keeps tau inside [d/4, 8d]."""
    for rho in (Rat(1, 4), Rat(1, 2), Rat(1), Rat(2)):
        for s in (Rat(1), Rat(3, 2), Rat(2), Rat(5, 2)):
            for d in (Rat(1, 100), Rat(1, 10), Rat(1, 4)):
                k = s * s
                delta_c = s * d / (64 * (2 * rho * k + 4 * s + 2))
                n = delta_c * (2 * rho * k / d + 4 * s + 2)
                if not (n <= s / 64 and Rat(93, 10) * delta_c <= Rat(1, 8)):
                    return False
                delta_t = d / (4 * rho * (70 * k + 4 * s + 1))
                shift = rho * delta_t * (70 * k + 4 * s + 1)
                if not (shift <= d / 4):
                    return False
    return True


@theorem
def the_inverse_of_phi_is_a_contraction_fixed_point():
    """eps <= sigma/16: on the ball around y in U_{sigma/2} the Cauchy radius is 7 sigma/16, so Lipschitz
    16 eps/(7 sigma) <= 1/7 < 1; and 4 sqrt(12) < 14, 14^2 = 196 > 192 = 16 * 12."""
    sigma = Rat(1, 7)
    eps = sigma / 16
    return 16 * eps / (7 * sigma) <= Rat(1, 7) and 14**2 > 16 * 12


@theorem
def the_continuity_argument_closes_when_gronwall_bounds_beat_the_margins():
    """With 4 pi <= 16 and E >= e^{4 pi Mb}: Eb = 16 z E, El = 16 (Mo p^-3 Eb + z).
    Take z = min(db/(32 E), dl/(32 (Mo p^-3 16 E + 1))). Then Eb <= db/2 and El <= dl/2, on a grid."""
    for mo_pinv3 in (Rat(1), Rat(10**3), Rat(10**9)):
        for e in (Rat(1), Rat(10**3), Rat(10**12)):
            for db, dl in ((Rat(1, 100), Rat(1, 100)), (Rat(1, 10**4), Rat(1, 10))):
                z = min(db / (32 * e), dl / (32 * (mo_pinv3 * 16 * e + 1)))
                eb = 16 * z * e
                el = 16 * (mo_pinv3 * eb + z)
                if not (eb <= db / 2 and el <= dl / 2):
                    return False
    return True


@theorem
def the_normal_form_domain_contains_the_arc_given_the_named_inputs():
    """Assembly: Lemma A (arc margin), B (tube excludes collisions), C (inverse), D (Cauchy), E (bootstrap)."""
    return (
        the_a_range_is_kept_under_a_small_real_move()
        and the_b_range_is_kept_under_a_small_real_move()
        and one_minus_the_inner_eccentricity_is_at_least_a_half_on_the_tube()
        and the_inner_distance_stays_away_from_zero_on_the_tube()
        and the_outer_distance_is_at_least_twice_the_inner_one()
        and the_c_and_tau_margins_hold_on_a_grid_of_masses()
        and the_inverse_of_phi_is_a_contraction_fixed_point()
        and the_continuity_argument_closes_when_gronwall_bounds_beat_the_margins()
        and sorry(
            "N0: the domain of the averaging change Phi_n of H21 contains the complex sigma-tube around "
            "the real set K = {|a-1|... a in [7/10,13/10], |b|<=3/10, |c|<=3/4, |Y'|>=1/16, "
            "tau in [d/4, 8d]}, with sigma >= sigma_0 d^s. h21 J1 does not list its domain."
        )
        and sorry(
            "N1/N2: sup|Phi_n - id| <= C p^6 d^-a on the tube (h21 section 1 gives O(p^6), O(p^7) with "
            "d-dependence unstated) and sup of the remainder field Z in C^9 is <= C_n(d) p^n, in the clock "
            "chi_N of the normal form"
        )
        and sorry(
            "N3: in the chart zeta = (lambda, theta, t, z) the normal-form field is "
            "(omega(b), X_b(b)) with |X_b|_{C^1} <= M_b(d) free of p and |d omega| <= M_o(d) p^-3 "
            "(h41 section 6 states the shape; not rederived)"
        )
        and sorry(
            "Ch: chart and inverse are C^10 on the real tube neighbourhood with constants free of p "
            "(h41 (A) states C^8 only, section 2)"
        )
        and sorry(
            "H1: the arc facts of h41-section-chart-uniform section 3 (H1 set, R >= 1/(8p^2), "
            "H >= sqrt(K)/(2p), -rho B in [d p^2/2, 13 d p^2/2], chi_1 <= 4 pi): read, not re-derived"
        )
    )
