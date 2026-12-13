"""The exit margin is defined and Lipschitz on a convex fixed-label enclosure.

Leaf: b4-m2-transfers-exit-margin-defined-and-lipschitz (group m2-transfers, residual r24).
This program checks the exact algebra of the two things the lemma asks for:

  (1) a clear definition of the admission function A(x) as the minimum of the certificate slots,
      with the section slot carrying a FIXED, state-independent set Sigma_A (closes H-A of
      s2-exit-margin-lipschitz.md, where A was left undefined); and
  (2) the Lipschitz assembly on a convex fixed-label enclosure K: the per-slot gradient bounds,
      the minimum-of-Lipschitz-functions step, and the exact one-launch implication
      mu >= mu_low - Lip_j w.

What is NOT checked here (hand, in the .md; each is a named `sorry`): the gradient formulas of
E_pair, of |r x v|^2 and of R, and the mean value inequality along the chord of the convex K.
Those are standard calculus and rest on no source read for this leaf. The vector identities are
shown in two Cartesian components and read for space.

No source outside the repo was read. No float enters any claim.
"""

from chemlean import *

ma, mb = [unknown(z, above=0) for z in ("ma", "mb")]
mi, mj, mk = [unknown(z, above=0) for z in ("mi", "mj", "mk")]
r1, r2, v1, v2 = unknown("r1"), unknown("r2"), unknown("v1"), unknown("v2")
x, y, s, t = unknown("x"), unknown("y"), unknown("s"), unknown("t")

kap = mi + mj
kapp = mi + mk
M = mi + mj + mk

# =====================================================================================
# Part 1. The admission function A and its slots: the definition, and what A > 0 means.
# =====================================================================================


@theorem
def a_positive_margin_is_every_slot_positive():
    """A(x) = min_a j_a(x) > 0 exactly when every slot j_a(x) > 0. Two slots f, g stand for the
    five of the definition (three pair slots and the section slot carry the same statement)."""
    f, g = unknown("f"), unknown("g")
    with given(min(f, g) > 0):
        return show(f > 0) and show(g > 0)


@theorem
def a_nonpositive_slot_makes_the_margin_nonpositive():
    """If one slot is <= 0 then A(x) <= 0: the admission predicate fails."""
    f, g = unknown("f"), unknown("g")
    with given(f <= 0):
        return show(min(f, g) <= 0)


# =====================================================================================
# Part 2. Mass and row facts of the Jacobi change (the same change, for every pair).
# =====================================================================================


@theorem
def the_pair_floor_has_the_inverse_total_mass():
    # n_ab / k_ab = 1/(m_a + m_b) with n = ma mb/(ma+mb), k = ma mb (G = 1).
    with given(ma > 0, mb > 0):
        return show((ma * mb / (ma + mb)) / (ma * mb) == 1 / (ma + mb))


@theorem
def the_inverse_reduced_mass_is_a_sum_of_inverse_masses():
    with given(ma > 0, mb > 0):
        return show((ma + mb) / (ma * mb) == 1 / ma + 1 / mb)


@theorem
def the_jacobi_entries_lie_in_the_unit_interval():
    # a = mj/kap, a2 = mi/kap, c = mk/kapp, b = mi M/(kap kapp); all in (0, 1).
    with given(mi > 0, mj > 0, mk > 0):
        a, a2 = mj / kap, mi / kap
        b, cc = mi * M / (kap * kapp), mk / kapp
        return (
            show(a > 0)
            and show(a < 1)
            and show(a2 > 0)
            and show(a2 < 1)
            and show(cc < 1)
            and show(b < 1)
        )


@theorem
def b_is_at_most_one_because_the_product_has_a_spare_term():
    with given(mi > 0, mj > 0, mk > 0):
        return show(kap * kapp - mi * M == mj * mk) and show(mj * mk > 0)


@theorem
def every_row_of_the_change_has_norm_squared_at_most_two():
    # rows (1,0), (a,1), (-a2,1) for the three gaps; (b,-c) for R' = |Y'|.
    with given(mi > 0, mj > 0, mk > 0):
        a, a2 = mj / kap, mi / kap
        b, cc = mi * M / (kap * kapp), mk / kapp
        return show(1 + a * a <= 2) and show(1 + a2 * a2 <= 2) and show(b * b + cc * cc <= 2)


@theorem
def the_row_norm_is_positive_for_every_pair():
    # c_ij = 1 > 0; c_ik = sqrt(1+a^2) >= 1; c_jk = sqrt(1+a2^2) >= 1. Squared.
    with given(mi > 0, mj > 0):
        a, a2 = mj / kap, mi / kap
        return show(1 + a * a >= 1) and show(1 + a2 * a2 >= 1)


# =====================================================================================
# Part 3. The velocity ceiling (H-vel) from the energy sign.
# =====================================================================================


@theorem
def the_velocity_ceiling_from_the_energy_sign():
    # H <= 0 and gaps >= d give n_ab |v_ab|^2 <= 2 T <= 2 P/d.
    n, P, d, V, v = (
        unknown("n", above=0),
        unknown("P", above=0),
        unknown("d", above=0),
        unknown("V", above=0),
        unknown("v", above=0),
    )
    with given(n > 0, P > 0, d > 0, V > 0, v * v <= V * V, 2 * P / (n * d) >= V * V):
        return show(n * v * v <= 2 * P / d)


@theorem
def the_speed_ceiling_squares_to_the_data_bound():
    # V^2 <= 2P/(n d) and n >= m_min/2  =>  V^2 <= 4P/(m_min d).
    V, P, d, n, mmin = (
        unknown("V", above=0),
        unknown("P", above=0),
        unknown("d", above=0),
        unknown("n", above=0),
        unknown("mmin", above=0),
    )
    with given(2 * P / (n * d) >= V * V, n >= mmin / 2, n > 0, mmin > 0, d > 0, P > 0):
        return show(4 * P / (mmin * d) >= V * V)


# =====================================================================================
# Part 4. The per-slot gradient bounds (algebraic content of the calculus).
# =====================================================================================


@theorem
def the_energy_slot_gradient_bound():
    # |grad E_pair|^2 = c^2 (n^2 |v|^2 + k^2 |r|^-4) <= c^2 (n^2 V^2 + k^2 d^-4),
    # given |v| <= V and |r| >= d > 0. This is L_E^2.
    c, n, k, d, V, v, rr = (
        unknown("c", above=0),
        unknown("n", above=0),
        unknown("k", above=0),
        unknown("d", above=0),
        unknown("V", above=0),
        unknown("v", above=0),
        unknown("rr", above=0),
    )
    with given(c >= 0, n > 0, k > 0, d > 0, V >= 0, v >= 0, rr >= d, v <= V):
        return show(
            c * c * (n * n * v * v + k * k / (rr**4)) <= c * c * (n * n * V * V + k * k / (d**4))
        )


@theorem
def lagrange_identity_in_the_plane():
    # |r x v|^2 + (r.v)^2 = |r|^2 |v|^2, shown in two components; read for space.
    return show(
        (r1 * v2 - r2 * v1) ** 2 + (r1 * v1 + r2 * v2) ** 2 == (r1**2 + r2**2) * (v1**2 + v2**2)
    )


@theorem
def the_spin_slot_two_term_cauchy_schwarz():
    # (x s + y t)^2 + (x t - y s)^2 = (x^2 + y^2)(s^2 + t^2): the step |dr||v| + |r||dv|.
    return show((x * s + y * t) ** 2 + (x * t - y * s) ** 2 == (x**2 + y**2) * (s**2 + t**2))


@theorem
def the_spin_slot_gradient_bound():
    # 2 |r x v| sqrt(|r|^2+|v|^2) <= 2 Delta V sqrt(Delta^2+V^2) given |r x v| <= Delta V and
    # |r|^2 + |v|^2 <= Delta^2 + V^2. Squared to avoid the root; this is L_f.
    rho, D, V, S = (
        unknown("rho", above=0),
        unknown("D", above=0),
        unknown("V", above=0),
        unknown("S", above=0),
    )
    with given(rho <= D * V, S <= D * D + V * V):
        return show((2 * rho) ** 2 * S <= (2 * D * V) ** 2 * (D * D + V * V))


@theorem
def the_section_slot_is_one_lipschitz():
    """The section slot is dist(R, Sigma_A) with Sigma_A a FIXED interval [slo, shi]. Written as
    max(0, slo - R, R - shi), it is 1-Lipschitz in R: |R - Rp| <= rw gives |dist - dist| <= rw.

    This is the machine-checked replacement for the undefined H-A: the required section set is the
    fixed admission band, not a state-dependent object, so the constant is exactly 1.
    """
    R, Rp, slo, shi, rw = (
        unknown("R"),
        unknown("Rp"),
        unknown("slo"),
        unknown("shi"),
        unknown("rw"),
    )
    with given(slo <= shi, R - Rp <= rw, Rp - R <= rw, rw >= 0):
        return show(abs(max(0, slo - R, R - shi) - max(0, slo - Rp, Rp - shi)) <= rw)


@theorem
def the_section_slot_composes_to_one():
    """|R - R'| <= |Y - Y'| (R = |Y| is 1-Lipschitz in z) and |dist - dist'| <= |R - R'|
    (previous theorem) give |section(z) - section(z')| <= |z - z'|. The composition is a chain.
    """
    Rdiff, Ydiff, zdiff = (
        unknown("Rdiff", above=0),
        unknown("Ydiff", above=0),
        unknown("zdiff", above=0),
    )
    with given(Rdiff <= Ydiff, Ydiff <= zdiff, zdiff >= 0):
        return show(Rdiff <= zdiff)


# =====================================================================================
# Part 5. The Lipschitz assembly: a minimum of Lipschitz slots, and the one-launch bound.
# =====================================================================================


@theorem
def a_slot_bound_uses_the_maximum_constant():
    # |slot - slot(c)| <= L_a w with L_a <= Lip gives |slot - slot(c)| <= Lip w.
    d, La, Lip, w = (
        unknown("d"),
        unknown("La", above=0),
        unknown("Lip", above=0),
        unknown("w", above=0),
    )
    with given(-(La * w) <= d, d <= La * w, La <= Lip, w >= 0):
        return show(-(Lip * w) <= d) and show(d <= Lip * w)


@theorem
def a_minimum_of_two_lipschitz_slots_is_lipschitz():
    """If two slots are Lip-Lipschitz on K, so is their minimum: the base case of the
    minimum-of-Lipschitz-functions step."""
    a1, a2, b1, b2 = unknown("a1"), unknown("a2"), unknown("b1"), unknown("b2")
    Lip, w = unknown("Lip", above=0), unknown("w", above=0)
    with given(
        -(Lip * w) <= a1 - a2,
        a1 - a2 <= Lip * w,
        -(Lip * w) <= b1 - b2,
        b1 - b2 <= Lip * w,
        Lip >= 0,
        w >= 0,
    ):
        return show(abs(min(a1, b1) - min(a2, b2)) <= Lip * w)


@theorem
def a_minimum_of_three_lipschitz_slots_is_lipschitz():
    """The same for three slots. The five-slot minimum of the definition is two nestings of this
    theorem (group the three spin floors, then the three groups: E_pair, spin group, R)."""
    a1, a2, b1, b2, c1, c2 = [unknown(z) for z in ("a1", "a2", "b1", "b2", "c1", "c2")]
    Lip, w = unknown("Lip", above=0), unknown("w", above=0)
    with given(
        -(Lip * w) <= a1 - a2,
        a1 - a2 <= Lip * w,
        -(Lip * w) <= b1 - b2,
        b1 - b2 <= Lip * w,
        -(Lip * w) <= c1 - c2,
        c1 - c2 <= Lip * w,
        Lip >= 0,
        w >= 0,
    ):
        return show(abs(min(a1, b1, c1) - min(a2, b2, c2)) <= Lip * w)


@theorem
def the_one_launch_implication():
    """A(c) >= mu_low, |A(z) - A(c)| <= Lip_j w, mu_low > Lip_j w  =>  A(z) > 0 on K and
    A(z) >= mu_low - Lip_j w. This is the box lemma; the loss is exactly Lip_j w."""
    Ac, Az, mulow, Lip, w = (
        unknown("Ac"),
        unknown("Az"),
        unknown("mulow"),
        unknown("Lip"),
        unknown("w"),
    )
    with given(
        Ac >= mulow, -(Lip * w) <= Az - Ac, Az - Ac <= Lip * w, mulow > Lip * w, Lip >= 0, w >= 0
    ):
        return show(Az > 0) and show(Az >= mulow - Lip * w)


# =====================================================================================
# Part 6. H-label: the label chamber keeps one label on the enclosure.
# =====================================================================================


@theorem
def the_label_chamber_keeps_the_chosen_label():
    """H-label: if for the chosen far body j the margin g_j = R_j - lam R_i is at least eps > 0
    against every other body i, with lam >= 1, then R_j > R_i on the whole enclosure, so the far
    label is unique and constant there. The state-dependent check is that min_K g_j >= eps > 0.
    """
    Rj, Ri, lam, eps = unknown("Rj"), unknown("Ri"), unknown("lam"), unknown("eps")
    with given(Rj - lam * Ri >= eps, eps > 0, lam >= 1, Ri > 0):
        return show(Rj > Ri)


@theorem
def a_positive_gap_margin_is_a_positive_distance_to_the_chamber_wall():
    """On a box the check min_K g_j >= eps reduces to eps <= each vertex value when g_j is its own
    minimum over the box; the arithmetic content consumed here is only g_j >= eps => g_j > 0."""
    g, eps = unknown("g"), unknown("eps")
    with given(g >= eps, eps > 0):
        return show(g > 0)


# =====================================================================================
# Part 7. The named sorries: the calculus (hand in the .md), and the abstract-set distance.
# =====================================================================================


@theorem
def the_distance_to_a_fixed_set_is_one_lipschitz():
    """dist(., Sigma_A) is 1-Lipschitz for any fixed nonempty Sigma_A: the triangle inequality for
    an infimum over a set that does not move with the state. The interval case is checked above
    (the_section_slot_is_one_lipschitz); this is the general statement."""
    return sorry(
        "triangle inequality for an infimum over a fixed set: dist(u,Sigma) <= |u-u'| + "
        "dist(u',Sigma) and the symmetric line give |dist(u,Sigma)-dist(u',Sigma)| <= |u-u'|. "
        "Hand, textbook"
    )


@theorem
def the_gradient_formulas_and_the_mean_value_inequality():
    """The three gradient formulas and the mean value inequality on the convex K, so that each slot
    is Lipschitz with its constant. The algebraic content of the bounds is checked above; the steps
    from the formulas to the bounds are the calculus done by hand in the .md."""
    return sorry(
        "calculus by hand in the .md: chain rule for grad E_pair = (n v, 0, -k r/|r|^3, 0) "
        "times the row (blocks orthogonal, square = the_energy_slot_gradient_bound); "
        "grad |r x v|^2 = 2 (v x (r x v), r x (r x v)) with norm 2 |r x v| sqrt(|r|^2+|v|^2) "
        "(square = the_spin_slot_gradient_bound); |grad R| = 1; then |F(z)-F(c)| <= "
        "sup_K |grad F| |z - c| along the chord of the convex K"
    )


@theorem
def the_label_and_box_checks_are_finite():
    """H-box (every gap in [d, Delta]), H-vel and H-label reduce to finitely many exact inequalities
    on the rational box describing K. The reduction is by hand in the .md; the arithmetic content
    consumed is only the positive-margin implications checked in Part 6."""
    return sorry(
        "by hand in the .md: the gap bounds are the min/max of |linear| over a rational box; "
        "H-vel follows from H <= 0 on K and the gap floor (Part 3); H-label is "
        "min_K (R_j - lam R_i) >= eps > 0. Each is a finite exact check, but the passage "
        "from a continuous function on a box to those inequalities is the interval-arithmetic "
        "step written out by hand"
    )
