"""Checks for b6-focus-p-p1: child P1 of node P, after judging the three attempts.

The markdown selects and synthesises the strongest sound route from attempts a1, a2, a3:

  * the scope correction (a1): an exact rational relative equilibrium is class B, so the
    unconditional reading of the child is false, while the parent's kind-P scope is not;
  * the far-body stabilisation (a3, Lemma S) and the adaptive transversal crossing
    (a3, Lemma X), both hand-proved in the markdown;
  * the admissibility of the crossing state (a3 section 4, a1 Lemma A, a5 HE/HR/HU);
  * the closed-floor obstruction (a2, Theorem B) and the zero-test obstruction (a2),
    both hand-proved in the markdown;
  * the validated prefix from the sibling b4-p-parabolic-a2/a3, with the corrected
    wrapping-term width recursion -- NOT a1's plain recurrence, which r2-g10 refutes.

This program checks only exact scalar arithmetic.  It proves no dynamical statement and
carries no `sorry`: the `given(...)` hypotheses are the hypotheses of a conditional
implication.  Every number is exact (Fractions or the prover on unknowns).  No float.

JOINS MADE BY READING (no program checks them):
  J1. The rigid rotation of the counterexample is the global solution (rotational symmetry
      and uniqueness of the ODE solution).
  J2. A scalar bound on a box is a vector bound applied one pair at a time, componentwise.
  J3. NOHIT(x0, d) is r_ij >= d for all t >= 0 (the_end_state.totum.py line 11,
      negative_energy_tree.totum.py line 9); the CERT floor is r_ij > d
      (p1-certified-prefix.md result 1).  The >= / > gap is real.  Attempt a3's J3,
      which reads NOHIT as > d, is wrong.
  J4. Class P is size S = max r_ij -> infinity (r2-g9-t3-chazy-partition, fix-poq-assembly).
  J5. The flow is real analytic on the floor region; R_k is not locally constant and its
      critical values on a compact past are finite.  Textbook; used by Lemma X.
  J6. Acceptance by a validated enclosure is open in the start: the per-step inequalities
      are strict and the flow is continuous in the start.
  J7. H16 is note 16, a hand proof under review.  HS, HT, HU are note 15 and note 16
      sections 3 and 6, also hand proofs under review; they enter through the siblings.
  J8. Outward rounding, or exact rationals, is an implementation assumption.
  J9. Picard-Lindelof, the intermediate value theorem, the mean value theorem and
      Gronwall are textbook; the sibling b4-p-parabolic-a2 derives the first three from
      the completeness of the reals.

Sources read for this file: p1-certified-prefix.md, p1-effective-section.md,
p1-zero-speed-iff-gap-zero.md, b4-p-parabolic-a1 to a6, b4-x-integration-p-node.md,
b4-a-admission-p3-limit-clearance-total.md, r2-g10-textbook-validated-enclosure-width.md,
the three attempt files b6-focus-p-p1-a1/a2/a3 (.md and .totum.py), the_end_state.totum.py
header, negative_energy_tree.totum.py header.  Notes 15 and 16 were not read here; they are
quoted through the sibling leaves.
"""

from fractions import Fraction as Frac

from totum import *

# ===========================================================================
# 1. The scope correction: the unconditional child is false, the kind-P child is not.
#    Exact collinear Euler relative equilibrium; class B, not class P.
# ===========================================================================


@theorem
def the_counterexample_has_a_zero_centre_of_mass():
    """m = (1, 3/4, 1) at x = (-1, 0, 0), (0, 0, 0), (1, 0, 0): the x-centre of mass is 0."""
    return show((1 * (-1) + Frac(3, 4) * 0 + 1 * 1) / (1 + Frac(3, 4) + 1) == 0)


@theorem
def the_counterexample_accelerations_are_centripetal():
    """With G = 1 and omega = 1, each body's acceleration is -x_i; the gaps are 1, 2, 1."""
    return (
        show(Frac(3, 4) * (0 - (-1)) / 1**3 + 1 * (1 - (-1)) / 2**3 == 1)
        and show(1 * (-1 - 0) / 1**3 + 1 * (1 - 0) / 1**3 == 0)
        and show(1 * (-1 - 1) / 2**3 + Frac(3, 4) * (0 - 1) / 1**3 == -1)
    )


@theorem
def the_counterexample_energy_is_minus_one():
    """T = 1, U = 2, E = -1 < 0: the start has negative energy."""
    return (
        show(Frac(1, 2) * (1 * 1 + Frac(3, 4) * 0 + 1 * 1) == 1)
        and show(1 * Frac(3, 4) / 1 + 1 * 1 / 2 + Frac(3, 4) * 1 / 1 == 2)
        and show(1 - 2 == -1)
        and show(-1 < 0)
    )


@theorem
def the_counterexample_has_no_gap_below_one():
    """r12^2 = 1, r13^2 = 4, r23^2 = 1: the smallest gap is 1, so NOHIT holds at d = 1/2."""
    return (
        show((0 - (-1)) ** 2 == 1)
        and show((1 - (-1)) ** 2 == 4)
        and show((1 - 0) ** 2 == 1)
        and show(Frac(1, 2) < 1)
    )


@theorem
def the_counterexample_far_body_radii_are_bounded():
    """R_1 = R_3 = 11/7 and R_2 = 0, all below 2: no level S >= 2 is crossed."""
    return (
        show(0 - (Frac(3, 4) * 0 + 1 * 1) / (Frac(3, 4) + 1) == Frac(-4, 7))
        and show(-1 - Frac(4, 7) == Frac(-11, 7))
        and show((1 * (-1) + 1 * 1) / (1 + 1) == 0)
        and show((1 * (-1) + Frac(3, 4) * 0) / (1 + Frac(3, 4)) == Frac(-4, 7))
        and show(1 - Frac(-4, 7) == Frac(11, 7))
        and show(Frac(11, 7) < 2)
        and show(0 < 2)
    )


@theorem
def a_radius_kept_below_the_section_never_crosses():
    """R = 11/7 and S0 = 2 give R != S0: the crossing premise cannot be met on this start."""
    R, S0 = unknown("R"), unknown("S0")
    with given(Frac(11, 7) == R, S0 == 2, example=[Frac(11, 7) == R, S0 == 2]):
        return show(R != S0) and show(R < S0)


@theorem
def the_counterexample_stays_below_the_effective_section():
    """The far radii 11/7 and 0 are below 100; the effective section has S0 >= 100, so no
    outward crossing of R_k = S exists on this start."""
    return show(Frac(11, 7) < 100) and show(0 < 100)


# ===========================================================================
# 2. Lemma S: on a class-P start the far body stabilises.  Energy gives one
#    bounded pair at every time; S > 2C makes it unique and locally constant.
# ===========================================================================


@theorem
def the_energy_leaves_a_pair_inside_the_bound():
    """U >= W with U = a1/r1 + a2/r2 + a3/r3 gives some r_i <= C = (a1+a2+a3)/W."""
    a1, a2, a3 = (unknown(name, above=0) for name in ("a1", "a2", "a3"))
    r1, r2, r3, C, W = (unknown(name, above=0) for name in ("r1", "r2", "r3", "C", "W"))
    EX = [a1 == 1, a2 == 1, a3 == 1, r1 == 2, r2 == 2, r3 == 2, C == 1, W == 1]
    with given(
        a1 / r1 + a2 / r2 + a3 / r3 >= W,
        r1 > C,
        r2 > C,
        r3 > C,
        a1 > 0,
        a2 > 0,
        a3 > 0,
        C > 0,
        W > 0,
        example=EX,
    ):
        return show((a1 + a2 + a3) / W > C)


@theorem
def two_small_pairs_leave_the_third_below_twice_the_bound():
    """r12 <= C and r13 <= C with r23 <= r12 + r13 give r23 <= 2C."""
    r12, r13, r23, C = (unknown(name, above=0) for name in ("r12", "r13", "r23", "C"))
    EX = [r12 == 1, r13 == 1, r23 == 2, C == 1]
    with given(r12 <= C, r13 <= C, r23 <= r12 + r13, example=EX):
        return show(r23 <= 2 * C)


@theorem
def a_size_above_twice_the_bound_has_at_most_one_small_pair():
    """S > 2C and r23 <= 2C give r23 < S: the bounded pair is unique."""
    S, C, r23 = (unknown(name, above=0) for name in ("S", "C", "r23"))
    EX = [S == 3, C == 1, r23 == 2]
    with given(S > 2 * C, r23 <= 2 * C, example=EX):
        return show(r23 < S)


@theorem
def the_receding_distances_stay_within_the_bound_pair():
    """|r13 - r23| <= r12 <= C and r13 >= S >= L + C give r23 >= L."""
    r13, r23, r12, C, S, L = (
        unknown(name, above=0) for name in ("r13", "r23", "r12", "C", "S", "L")
    )
    EX = [r13 == 5, r23 == 5, r12 == 1, C == 1, S == 5, L == 4]
    with given(r23 >= r13 - C, r13 >= S, S >= L + C, example=EX):
        return show(r23 >= L)


@theorem
def the_far_radius_reaches_any_section_level():
    """R >= r_ki - C and r_ki >= S >= L + C give R >= L."""
    R, rki, C, S, L = (unknown(name, above=0) for name in ("R", "rki", "C", "S", "L"))
    EX = [R == 5, rki == 5, C == 1, S == 5, L == 4]
    with given(rki - C <= R, rki >= S, S >= L + C, example=EX):
        return show(R >= L)


@theorem
def the_level_can_be_chosen_above_the_launch_and_the_section():
    """L >= max(S0, 2C, R0 + 1) gives L >= S0, L >= 2C and L > R0."""
    L, S0, C, R0 = (unknown(name, above=0) for name in ("L", "S0", "C", "R0"))
    EX = [L == 5, S0 == 4, C == 2, R0 == 4]
    with given(L >= S0, L >= 2 * C, L >= R0 + 1, example=EX):
        return show(L >= S0) and show(L >= 2 * C) and show(L > R0)


@theorem
def the_two_far_distances_both_pass_the_level():
    """r13 >= S >= L + C and |r13 - r23| <= C give both far distances >= L."""
    r13, r23, r12, C, S, L = (
        unknown(name, above=0) for name in ("r13", "r23", "r12", "C", "S", "L")
    )
    EX = [r13 == 5, r23 == 5, r12 == 1, C == 1, S == 5, L == 4]
    with given(r23 >= r13 - C, r13 >= S, S >= L + C, example=EX):
        return show(r23 >= L) and show(r13 >= L)


# ===========================================================================
# 3. Lemma X: a level chosen inside a certified increasing step is a
#    transversal outward crossing.  Section tangency is thus removed.
# ===========================================================================


@theorem
def a_transversal_outward_crossing_is_certified_by_a_positive_derivative():
    """R >= L > 0 and R' >= m > 0 give g' = 2 R R' >= 2 L m > 0: g = R^2 - L^2 is
    strictly increasing, so the level crossing is unique and transversal."""
    R, Rp, m, L = (unknown(name, above=0) for name in ("R", "Rp", "m", "L"))
    gp = unknown("gp")
    EX = [R == 5, Rp == 1, m == 1, L == 4, gp == 10]
    with given(R >= L, Rp >= m, gp == 2 * R * Rp, example=EX):
        return show(gp > 0)


@theorem
def the_level_crossing_is_an_outward_crossing():
    """On the certified strictly increasing step R' >= m > 0, the first upward
    crossing of the level has R' > 0."""
    Rp, m = unknown("Rp", above=0), unknown("m", above=0)
    EX = [Rp == 1, m == 1]
    with given(Rp >= m, m > 0, example=EX):
        return show(Rp > 0)


# ===========================================================================
# 4. The crossing state is admissible: energy radius, spin floor, compact band.
# ===========================================================================


@theorem
def the_far_potential_is_at_most_the_constant_over_the_gap():
    """r1, r2 >= L - C > 0 give a1/r1 + a2/r2 <= (a1+a2)/(L-C): the two far
    distances exceed the level and their reciprocal sum is bounded."""
    a1, a2, r1, r2, C, L = (unknown(name, above=0) for name in ("a1", "a2", "r1", "r2", "C", "L"))
    EX = [a1 == 1, a2 == 1, r1 == 3, r2 == 3, C == 1, L == 3]
    with given(r1 >= L - C, r2 >= L - C, L > C, example=EX):
        return show(a1 / r1 + a2 / r2 <= (a1 + a2) / (L - C))


@theorem
def the_far_potential_drops_below_half_the_floor():
    """r >= L - C and L >= C + 2 Bf/W with W > 0 give Bf/r <= W/2: the far
    potential is at most half the binding energy, so n eps <= E + W/2 = -W/2."""
    Bf, W, C, L, r = (unknown(name, above=0) for name in ("Bf", "W", "C", "L", "r"))
    EX = [Bf == 2, W == 2, C == 1, L == 3, r == 2]
    with given(r >= L - C, C + 2 * Bf / W <= L, W > 0, Bf > 0, example=EX):
        return show(Bf / r <= W / 2)


@theorem
def the_energy_bound_puts_the_pair_inside_the_radius():
    """eps = T - A/r with T >= 0 and n eps <= -W/2 gives r <= 2A/W = a (a1 Lemma A)."""
    A, r, T, neps, W, n = (unknown(name) for name in ("A", "r", "T", "n eps", "W", "n"))
    EX = [A == 2, r == 1, T == 0, neps == -2, W == 2, n == 1]
    with (
        given(A > 0, r > 0, T >= 0, neps < 0, W > 0, n > 0, example=EX),
        given(neps == T - A / r, example=EX),
        given(neps <= -W / 2, example=EX),
    ):
        return show(r <= 2 * A / W)


@theorem
def the_compact_energy_band_has_a_data_lower_bound():
    """h >= sigma/n and eps >= -kappa^2/(2h^2) give eps >= -kappa^2 n^2/(2 sigma^2):
    the crossing energy lies in a fixed compact band."""
    kappa, sigma, n, h = (unknown(name, above=0) for name in ("kappa", "sigma", "n", "h"))
    eps = unknown("eps")
    EX = [kappa == 1, sigma == 1, n == 1, h == 2, eps == Frac(-1, 10)]
    with given(
        h >= sigma / n,
        eps >= -(kappa**2) / (2 * h**2),
        kappa > 0,
        sigma > 0,
        n > 0,
        example=EX,
    ):
        return show(eps >= -(kappa**2 * n**2) / (2 * sigma**2))


@theorem
def the_crossing_major_axis_is_bounded_on_the_compact_band():
    """e0 = -eps0 >= emin > 0 gives a = 2A/(n e0) <= 2A/(n emin): the effective
    threshold, though depending on eps0, is bounded on the compact band."""
    A, n, e0, emin = (unknown(name, above=0) for name in ("A", "n", "e0", "emin"))
    EX = [A == 1, n == 1, e0 == 2, emin == 1]
    with given(e0 >= emin, emin > 0, A > 0, n > 0, example=EX):
        return show(2 * A / (n * e0) <= 2 * A / (n * emin))


@theorem
def the_crossing_is_admissible_when_the_three_bounds_hold():
    """d <= r <= a, s >= sigma and eps <= -w0 are exactly the compact-family
    conditions at the crossing (note 16 section 1)."""
    r = unknown("r", above=0)
    d, a, s, sigma, w0 = (unknown(name, above=0) for name in ("d", "a", "s", "sigma", "w0"))
    eps = unknown("eps")
    EX = [r == 2, d == 1, a == 3, s == 2, sigma == 1, eps == -1, w0 == 1]
    with given(r >= d, r <= a, s >= sigma, eps <= -w0, example=EX):
        return show(r >= d) and show(r <= a) and show(s >= sigma) and show(eps <= -w0)


@theorem
def the_crossing_speed_is_at_most_two_over_root_S():
    """An unresolved ascent has R'^2 <= 4/S, so R' <= 2/sqrt S < 3/sqrt S."""
    S, Rp = unknown("S", above=0), unknown("Rp", above=0)
    with given(Rp**2 <= 4 / S, example=[S == 4, Rp == 1]):
        return show(Rp**2 * S <= 4)


@theorem
def the_spin_floor_chain_gives_the_inward_acceleration():
    """4 sigma^2/n^2 <= k d/4 and r >= d give 4 sigma^2/(n^2 r^3) <= k/(4 r^2);
    with r <= a the radial acceleration is at most -k/(2 a^2) (note 16 section 6)."""
    k, r, d, a, s2 = (unknown(name, above=0) for name in ("k", "r", "d", "a", "s2"))
    EX = [k == 1, r == 1, d == 1, a == 2, s2 == Frac(1, 4)]
    with given(r >= d, r <= a, s2 <= k * d / 4, example=EX):
        return show(s2 / r**3 <= k / (4 * r**2)) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2)
        )


# ===========================================================================
# 5. The closed-floor obstruction (a2, Theorem B).  NOHIT is g >= d; CERT is
#    g > d.  No sound open certificate accepts a start with minimum gap d.
# ===========================================================================


@theorem
def the_closed_floor_does_not_give_the_strict_floor():
    """g = d satisfies NOHIT (g >= d) but not g > d."""
    d = unknown("d")
    g = d
    return show(g >= d) and show(not (g > d))


@theorem
def a_positive_margin_is_not_a_consequence_of_no_hit():
    """NOHIT (g >= d) does not imply g >= d + delta for any delta > 0: g = d refutes it."""
    d, delta = unknown("d"), unknown("delta")
    with given(delta > 0):
        return show(not (d >= d + delta))


@theorem
def a_margin_floor_is_above_the_hit_floor():
    """g >= d + delta with delta > 0 gives g > d, the CERT floor."""
    d, delta, g = unknown("d"), unknown("delta"), unknown("g")
    with given(delta > 0, g >= d + delta):
        return show(g > d)


@theorem
def a_smaller_floor_does_not_prove_the_hit_floor():
    """g = d - eta/2 satisfies g > d - eta and g < d: shrinking the floor proves
    only g > d - eta, compatible with a hit at d."""
    d, eta = unknown("d"), unknown("eta")
    with given(eta > 0):
        g = d - eta / 2
        return show(g > d - eta) and show(g < d)


@theorem
def an_open_acceptance_that_meets_the_boundary_holds_a_violation():
    """An acceptance set open with radius eta > 0 around d contains g = d - eta/2 < d."""
    d, eta = unknown("d"), unknown("eta")
    with given(eta > 0):
        g = d - eta / 2
        return show(g < d) and show(g > d - eta)


@theorem
def no_open_acceptance_is_sound_and_meets_the_boundary():
    """An acceptance interval (lo, hi) with lo < d < hi contains (lo+d)/2 < d; so a
    sound acceptance cannot meet the closed floor at its boundary."""
    d, lo, hi = unknown("d"), unknown("lo"), unknown("hi")
    with given(lo < d, d < hi):
        g = (lo + d) / 2
        return show(lo < g) and show(g < d) and show(g < hi)


# ===========================================================================
# 6. The validated prefix: Picard, finite step count, floor soundness, and the
#    corrected width recursion with the wrapping term (r2-g10 / b4-p-parabolic-a3).
# ===========================================================================


@theorem
def the_start_radius_plus_the_step_stays_in_the_box():
    """eps + h F <= rho puts the Picard image in the box.  h F <= rho alone fails."""
    eps, F, rho, h = (unknown(x, above=0) for x in ("eps", "F", "rho", "h"))
    with given(
        F > 0,
        rho > 0,
        h > 0,
        h <= (rho - eps) / F,
        example=[eps == 1, F == 1, rho == 2, h == 1],
    ):
        return show(eps + h * F <= rho)


@theorem
def picard_inclusion_needs_the_start_radius_too():
    """Exact witness: eps = F = rho = h = 1 gives hF = 1 <= rho but eps + hF = 2 > rho."""
    eps, F, rho, h = Frac(1), Frac(1), Frac(1), Frac(1)
    return show(h * F <= rho) and show(not (eps + h * F <= rho))


@theorem
def a_fixed_step_covers_a_finite_interval_in_finitely_many_steps():
    """steps*h >= Time and (steps-1)*h < Time give steps < Time/h + 1."""
    h, Time, steps = unknown("h"), unknown("Time"), unknown("steps")
    with given(h > 0, Time > 0, steps * h >= Time, (steps - 1) * h < Time):
        return show(steps < Time / h + 1)


@theorem
def an_enclosure_above_the_floor_is_a_true_floor():
    """g >= lo and lo > d give g > d: soundness of one floor test."""
    lo, g, d = unknown("lo"), unknown("g"), unknown("d")
    with given(g >= lo, lo > d):
        return show(g > d)


@theorem
def the_wrapping_term_cannot_be_dropped():
    """For an interval Jacobian the one-step width carries K h w; (G + K h) w > G w
    strictly, so a plain recursion w' <= G w + b is false (r2-g10)."""
    G, K, h, w = (unknown(name, above=0) for name in ("G", "K", "h", "w"))
    EX = [G == 2, K == 1, h == 1, w == 1]
    with given(G >= 1, K > 0, h > 0, w > 0, example=EX):
        return show((G + K * h) * w > G * w)


@theorem
def the_guarded_recursion_keeps_the_bound():
    """w' <= G w + b with G >= 1, b >= 0 gives w' <= G (w + b): the wrapping/Taylor
    remainder is paid with the same factor."""
    w = unknown("w", above=0)
    G = unknown("G", above=0)
    b = unknown("b", above=0)
    with given(G >= 1, b >= 0, example=[w == 1, G == 2, b == 1]):
        return show(G * w + b <= G * (w + b))


@theorem
def the_final_width_target():
    """e0 <= delta/(64G) and rem <= delta/(64G) give G(e0 + rem) <= delta/32."""
    e0 = unknown("e0", above=0)
    rem = unknown("rem", above=0)
    G = unknown("G", above=0)
    delta = unknown("delta", above=0)
    with given(
        e0 <= delta / (64 * G),
        rem <= delta / (64 * G),
        G > 0,
        delta > 0,
        example=[e0 == Frac(1, 64), rem == Frac(1, 64), G == 1, delta == 1],
    ):
        return show(G * (e0 + rem) <= delta / 32)


# ===========================================================================
# 7. P2/P3 are well posed, not decided: a positive-width bracket holds both
#    signs, and a tangency defeats the transversal root test.
# ===========================================================================


@theorem
def an_enclosure_through_zero_holds_both_signs():
    """lo < 0 < hi holds lo/2 < 0 and hi/2 > 0: no positive-width enclosure decides
    Delta = 0 (the P2 separation core)."""
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo < 0, hi > 0):
        return show(lo / 2 < 0) and show(hi / 2 > 0)


@theorem
def a_tangency_has_no_positive_derivative_margin():
    """g(t) = (t-t*)^2 has g(t*) = g'(t*) = 0 and g >= 0; for every c > 0 a time
    within c/3 of t* has derivative 2(t-t*) < c.  No shrinking box makes the
    derivative enclosure strictly positive, so the transversal test fails."""
    c = unknown("c")
    with given(c > 0):
        return show(2 * (c / 3) < c) and show((c / 3) ** 2 >= 0)


# Prints:
#
#     b6-focus-p-p1: child P1 reduced; Lemmas S and X kept; closed-floor and
#     transversality blockers named; no sorry.
#
@main
def report():
    print(
        "b6-focus-p-p1: child P1 reduced; Lemmas S and X kept; closed-floor and "
        "transversality blockers named; no sorry."
    )
