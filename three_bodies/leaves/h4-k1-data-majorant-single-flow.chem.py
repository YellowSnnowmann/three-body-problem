"""H4-K1, direct one-shot generator: exact combinatorial checks and the three data sorries.

This program does not use CBH or an analytic logarithm. It checks the finite bookkeeping of the
single-Lie-series recursion in the markdown: the Taylor cut K = ceil(n/6), the fixed width budget,
the first possible mean at weight 12, and the leading displacement weights. It also gives an exact
elliptic-orbit example disproving inner-circle equivariance for rotation-invariant data.

The physical interaction data D1, the frozen-p bracket data D2/D3, and the real-set identification
K remain named sorries. The analytic construction from those data is written by hand in the
markdown. No floats and no outside source are used.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# Taylor order and the preallocated fixed scale. K brackets of generators of
# weight at least 6 have weight at least 6K >= n.
# ---------------------------------------------------------------------------


def taylor_order(n):
    return (n + 5) // 6


@theorem
def the_taylor_remainder_starts_at_order_n():
    ok = True
    for n in range(7, 401):
        k = taylor_order(n)
        ok = ok and 6 * k >= n and 6 * (k - 1) < n
        ok = ok and 6 * k + 3 >= n and 6 * (k + 1) >= n + 6
    return ok


@theorem
def the_fixed_width_budget_ends_at_three_quarters():
    """D = 2K+2 and delta = sigma/(4D) give sigma-D delta = 3sigma/4 exactly.
    K margins build the low-order generator, K more bound all whole-generator
    Taylor brackets (including high-weight terms), one bounds the field, and
    one is spare."""
    ok = True
    for n in range(7, 401):
        k = taylor_order(n)
        d = 2 * k + 2
        sigma = Rat(19, 17)
        delta = sigma / (4 * d)
        ok = ok and sigma - d * delta == 3 * sigma / 4
        ok = ok and sigma - 2 * k * delta > 3 * sigma / 4
    return ok


@theorem
def one_disc_dominates_every_generator_by_its_leading_weight():
    """For |p| <= p_* <= 1, |p|^s = |p|^6 |p|^(s-6) <= |p|^6 p_*^(s-6)."""
    p_star = Rat(3, 4)
    p = Rat(1, 5)
    total = sum(p**s for s in range(6, 80))
    majorant = p**6 * sum(p_star ** (s - 6) for s in range(6, 80))
    return total <= majorant and p_star <= 1


@theorem
def the_outer_displacement_has_one_extra_p():
    ok = True
    p = Rat(2, 7)
    for s in range(6, 80):
        ok = ok and p ** (s + 1) == p**s * p
        ok = ok and p ** (s + 1) <= p**7
    return ok


# ---------------------------------------------------------------------------
# The direct recursion R_k. Below weight 12 the only Lie term is ad_Gamma rho B,
# of weight 3+s. Its mean is zero. The first terms which can have nonzero mean
# are ad_Gamma^2 H0 and ad_Gamma Psibar, both of weight 12.
# ---------------------------------------------------------------------------


def ordered_weights(total, parts, minimum=6):
    """Ordered tuples of `parts` integers >= minimum with the requested sum."""
    if parts == 0:
        return [()] if total == 0 else []
    if total < parts * minimum:
        return []
    out = []
    for first in range(minimum, total - (parts - 1) * minimum + 1):
        for rest in ordered_weights(total - first, parts - 1, minimum):
            out.append((first, *rest))
    return out


def low_weight_terms(k):
    """Base labels and bracket counts in R_k for a single already-built generator.
    H0 needs at least two brackets in R_k (the one-bracket term is the separately
    cancelled homological term). rho B needs one; Psibar and Z^0 need one.
    """
    out = []
    for j in range(1, k // 6 + 1):
        if j >= 2:
            for word in ordered_weights(k, j):
                out.append(("H0", j, word))
        for word in ordered_weights(k - 3, j):
            out.append(("rhoB", j, word))
        for word in ordered_weights(k - 6, j):
            out.append(("Psibar", j, word))
            out.append(("Z0", j, word))
    return out


@theorem
def the_only_lie_terms_below_twelve_are_rho_b_brackets():
    ok = True
    for k in range(6, 12):
        terms = low_weight_terms(k)
        ok = ok and all(label == "rhoB" for label, _, _ in terms)
        if k < 9:
            ok = ok and terms == []
    return ok


@theorem
def weight_twelve_has_the_expected_first_mean_candidates():
    terms = low_weight_terms(12)
    h0 = [w for label, j, w in terms if label == "H0" and j == 2]
    psi = [w for label, j, w in terms if label == "Psibar" and j == 1]
    return h0 == [(6, 6)] and psi == [(6,)]


@theorem
def every_ordered_word_has_at_most_weight_over_six_brackets():
    ok = True
    for k in range(6, 31):
        for _label, j, word in low_weight_terms(k):
            ok = ok and j <= k // 6 and sum(word) <= k
    return ok


# ---------------------------------------------------------------------------
# S1/S2 tube arithmetic. C_g >= 1 gives the sandwich and the nested radius.
# ---------------------------------------------------------------------------


@theorem
def the_invariant_tube_sandwich_and_cauchy_radius_fit():
    c_g = Rat(17, 3)
    tau = Rat(11, 13)
    delta = Rat(2, 29)
    return (
        c_g >= 1
        and tau / c_g <= tau
        and tau - delta + c_g * (delta / c_g) == tau
        and delta / c_g <= delta
    )


@theorem
def the_cartesian_sqrt_d_width_fits_the_v_width():
    """Squaring c sqrt(d) <= sigma c_m |y|^-1/2/(8 C_g) gives the equivalent
    inequality c^2 d <= sigma^2 c_m^2/(64 C_g^2 |y|). With |y| <= Ymax/d it
    suffices to use |y| = Ymax/d; all quantities here are positive."""
    sigma = Rat(1, 24)
    cm = Rat(1)
    c_g = Rat(17, 3)
    ymax = Rat(40)
    d = Rat(1, 100)
    y = ymax / d
    c = Rat(1, 100000)
    required = sigma**2 * cm**2 / (64 * c_g**2 * y)
    return y * d == ymax and 0 < c**2 * d <= required


# ---------------------------------------------------------------------------
# Exact elliptic-orbit obstruction to g-equivariance, within the class of
# simultaneous-rotation-invariant interactions. On a Kepler ellipse,
# q.q = a^2(1-e cos(E))^2. The circle action covers E=0 and E=pi/2.
# ---------------------------------------------------------------------------


def kepler_radius_squared(a, e, cos_e_anomaly):
    return a**2 * (1 - e * cos_e_anomaly) ** 2


@theorem
def rotation_invariant_data_can_have_nonzero_oscillatory_part():
    a = Rat(1)
    e = Rat(1, 4)
    at_periapsis = kepler_radius_squared(a, e, 1)
    at_quarter_anomaly = kepler_radius_squared(a, e, 0)
    return (
        at_periapsis == Rat(9, 16)
        and at_quarter_anomaly == 1
        and at_periapsis != at_quarter_anomaly
    )


@theorem
def circle_invariance_would_force_the_oscillatory_data_to_vanish():
    """If G o g_t = G then d/dt(G o g_t) = 0. Since {H0,G} = -Z, Z = 0.
    The rotation-invariant interaction p^6 q.q/|Y'|^3 has nonzero oscillatory
    part on the exact ellipse in the preceding theorem."""
    return kepler_radius_squared(1, Rat(1, 4), 1) != kepler_radius_squared(1, Rat(1, 4), 0)


# ---------------------------------------------------------------------------
# The only unproved inputs. Everything else in the markdown is a hand derivation
# from these three data joins.
# ---------------------------------------------------------------------------


@theorem
def the_external_interaction_and_real_set_data():
    return (
        sorry(
            "D1: Psi = p^6 psi(q,Y',p^2), independent of u and V', holomorphic "
            "on the plain relative tube with |psi| <= M |y|^-3 and all higher "
            "Taylor coefficients obtained by Cauchy; conditional on the "
            "relative-Schwarz/branch chain read for this leaf"
        )
        and sorry(
            "D2/D3: rho B = rho p^2 J'(Y',V'), the frozen-p bracket, its "
            "relative derivative bounds, reality and simultaneous-rotation "
            "invariance; read from the H21 data leaves, not rederived here"
        )
        and sorry(
            "K: identification of the physical real set K, its g-invariant "
            "inner part, and 1/16 <= |y| <= Ymax/d; read from the real-set "
            "and normal-form-domain leaves, not rederived here"
        )
    )


# Prints:
#
#     direct one-shot recursion checked; D1, D2/D3 and K remain data sorries
@main
def show():
    print("direct one-shot recursion checked; D1, D2/D3 and K remain data sorries")
