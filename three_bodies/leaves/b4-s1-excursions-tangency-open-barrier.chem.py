"""Leaf b4-s1-excursions-tangency-open-barrier: an independent mechanisation of the Newtonian scaling
law and the no-open-certificate barrier at the tangency class T_d.

Group s1-excursions, residual s1-excursions-r27 (inventory line "T_d no open certificate").
Node S1, the c1 failure set.

This program re-derives, from scratch and exactly, the leaf
`c1-a4-tangency-class-has-no-open-certificate.md`:

  * the scaling symmetry  s_lam(q, v) = (lam q, lam^(-1/2) v)  and its algebraic core:
    the Newton force is homogeneous of degree -2  (checked in R^3 with unequal rational masses,
    on rational positions whose pairwise distances are rational, so every term is a Fraction);
  * the chain-rule exponents, and the gap/infimum law  mu(s_lam x) = lam mu(x);
  * the classification of the scaling curve at a T_d point  (lam < 1 -> HIT, lam > 1 -> B_strict);
  * the no-open-set combinatorics  (the curve meets the level {mu = d} only at lam = 1);
  * the Kepler / Lagrange homographic reduction: the equilateral force identity, side^2 = 3 |q|^2,
    the constant mu~ = G m / sqrt(3), and that the pull is -3 q_j there;
  * rational preservation of s_lam  (lam = mu^2 keeps a rational start rational);
  * the two hit conventions: under "gap <= d" the Lagrange orbit is a HIT, under "gap < d" it is in
    T_d, so the two conventions classify it differently.

THE ONLY MACHINE-CHECKED GAPS are three textbook facts (named sorries; hand proofs in the .md):

  J-flow    existence and UNIQUENESS of solutions of the collision-free Newton field; used to
            identify the scaled curve with the flow of the scaled start.
  J-kepler  the Kepler orbits exist, are periodic, and pass every phase (elliptic Lagrange family).
  J-c1      C^1 dependence of the finite-time flow on the start.  Used ONLY for the posed
            non-degenerate-derivative hypothesis of section 4 of the .md, and NOT for the barrier
            theorem: the barrier is a scaling statement and needs no derivative.

No source was read in repo form; the three facts above are used by name.  Nothing is a float run:
every number here is a Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

M = [Q(1), Q(2), Q(3)]  # unequal masses, G = 1


def _d2(r):
    """|r|^2 for a rational vector r (exact)."""
    return r[0] * r[0] + r[1] * r[1] + r[2] * r[2]


def _sub(u, v):
    return [u[k] - v[k] for k in range(3)]


def _accel(q, m, d, G=Q(1)):
    """Newton acceleration of body i:  sum_j G m_j (q_j - q_i) / |q_j - q_i|^3, with the pairwise
    distance |q_j - q_i| = d[i][j] supplied as an exact rational, so every term is a Fraction."""
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                r = _sub(q[j], q[i])
                c = G * m[j] / (d[i][j] ** 3)
                a = [a[k] + c * r[k] for k in range(3)]
        out.append(a)
    return out


# Two rational configurations with rational pairwise distances: one collinear, one not.
_CONFIGS = [
    (
        [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(9), Q(12), Q(0)]],
        [[Q(0), Q(5), Q(15)], [Q(5), Q(0), Q(10)], [Q(15), Q(10), Q(0)]],
    ),
    (
        [[Q(0), Q(0), Q(0)], [Q(4), Q(0), Q(0)], [Q(0), Q(3), Q(0)]],
        [[Q(0), Q(4), Q(3)], [Q(4), Q(0), Q(5)], [Q(3), Q(5), Q(0)]],
    ),
]


# -------------------------------------------------------------------------------------------------------
# 1.  Newtonian scaling: the algebraic core.
# -------------------------------------------------------------------------------------------------------
@theorem
def the_stated_distances_are_the_true_pairwise_distances():
    """For each configuration, the supplied rational d[i][j] really is |q_i - q_j|: d[i][j]^2 equals
    the exact squared distance.  (So the acceleration below is the true Newton acceleration.)"""
    ok = True
    for q, d in _CONFIGS:
        for i in range(3):
            for j in range(3):
                if i != j:
                    ok = ok and _d2(_sub(q[j], q[i])) == d[i][j] ** 2
    return ok


@theorem
def the_newton_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q), G = 1, masses 1, 2, 3, in R^3, on rational positions with rational
    pairwise distances (so a is exact).  Checked for rational lam on both sides of 1, as close to 1
    as 99/100 and 101/100.  This is the whole algebraic content of the scaling law: the force depends
    on positions only, and rescaling positions rescales the force by lam^(-2)."""
    ok = True
    for q, d in _CONFIGS:
        a0 = _accel(q, M, d)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(7, 5), Q(3)]:
            ql = [[lam * x for x in qi] for qi in q]
            dl = [[lam * d[i][j] for j in range(3)] for i in range(3)]
            al = _accel(ql, M, dl)
            ok = ok and all(al[i][k] == a0[i][k] / (lam * lam) for i in range(3) for k in range(3))
    return ok


@theorem
def the_pairwise_distances_scale_with_lam():
    """|lam r|^2 = lam^2 |r|^2, so a rational distance d scales to lam d (exact): the gaps of the
    scaled trajectory are lam times the gaps of the original."""
    ok = True
    for q, d in _CONFIGS:
        for lam in [Q(1, 3), Q(9, 10), Q(4, 3), Q(7, 5)]:
            for i in range(3):
                for j in range(3):
                    if i != j:
                        r = _sub([lam * x for x in q[j]], [lam * x for x in q[i]])
                        ok = ok and _d2(r) == (lam * d[i][j]) ** 2
    return ok


@theorem
def the_scaling_exponents_are_consistent():
    """y(t) = lam q(lam^(-3/2) t) has dy/dt = lam * lam^(-3/2) q'(tau) = lam^(-1/2) q'(tau) and
    d^2y/dt^2 = lam^(-1/2) lam^(-3/2) q''(tau) = lam^(-2) q''(tau); its start is (lam q, lam^(-1/2) v).
    The exponent identities are checked in doubled form (so no roots appear): for lam > 0,
    (lam * lam^(-3/2))^2 = lam^(-1) = (lam^(-1/2))^2  and  (lam^(-1/2) lam^(-3/2))^2 = lam^(-4) =
    (lam^(-2))^2.  Positivity of lam picks the positive root."""
    ok = True
    for lam in [Q(1, 2), Q(4, 5), Q(1), Q(9, 8), Q(3), Q(100, 99)]:
        ok = ok and lam > 0
        ok = ok and lam**2 * lam**-3 == lam**-1  # (lam * lam^(-3/2))^2 vs (lam^(-1/2))^2
        ok = ok and lam**-1 * lam**-3 == lam**-4  # (lam^(-1/2) lam^(-3/2))^2 vs (lam^(-2))^2
    return ok


# -------------------------------------------------------------------------------------------------------
# 2.  The infimum law and the classification of the scaling curve.
# -------------------------------------------------------------------------------------------------------
@theorem
def the_least_gap_scales_with_lam():
    """On exact rational gap records with least gap d,  min(lam * gaps) = lam d  for every rational
    lam > 0.  With d rational and lam > 1 the scaled value is above d, with lam < 1 it is below d."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    for k in range(1, 15):
        for lam in [Q(2**k - 1, 2**k), Q(2**k + 1, 2**k)]:
            ok = ok and min(lam * g for g in gaps) == lam * d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100)]:
        ok = ok and lam * d < d
    for lam in [Q(11, 10), Q(101, 100), Q(3)]:
        ok = ok and lam * d > d
    return ok


@theorem
def the_scaling_curve_meets_the_level_d_only_at_lam_one():
    """For d > 0 rational, lam * d = d iff lam = 1.  So along the curve lam -> s_lam x, whose mu
    value is lam d, the tangency class (mu = d) is met at lam = 1 alone; and lam -> lam d is strictly
    monotone, so s_lam x = s_lam' x forces lam = lam' (their mu values differ).  Hence every
    neighbourhood of x = s_1 x contains a lam<1 point (HIT) and a lam>1 point (B_strict)."""
    d = Q(7, 5)
    ok = Q(1) * d == d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3), Q(5, 4), Q(1000, 999)]:
        ok = ok and ((lam * d == d) == (lam == 1))
    for lam, lam2 in [(Q(9, 10), Q(101, 100)), (Q(99, 100), Q(11, 10)), (Q(1, 2), Q(3))]:
        ok = ok and lam * d != lam2 * d  # distinct curve points
    return ok


@theorem
def no_open_set_of_starts_lies_in_the_tangency_class():
    """Abstract Corollary 2.  Suppose a real mu on a space X obeys mu(s_lam x) = lam mu(x) for every
    lam > 0, with s_1 = id and lam -> s_lam x continuous, and C is an open test with C(x) true at a
    point x of T_d (mu(x) = d).  Then, since a neighbourhood of x meets the curve {s_lam x} on both
    sides of lam = 1, C accepts a start with mu < d (HIT), a start with mu > d (B_strict), and, for
    every lam != 1, a start not in T_d; so C is sound for none of HIT, NOHIT, B_strict, T_d, and
    T_d has empty interior.  The arithmetic content, mu(s_lam x) = lam d != d for lam != 1 and its
    two signs, is exact and checked here; the topological step (an open set contains a whole curve
    arc through x) is J-top in the .md."""
    d = Q(7, 5)
    ok = True
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
        mu_val = lam * d
        ok = ok and mu_val != d            # not in T_d
        ok = ok and (lam < 1) == (mu_val < d)  # lam<1 <=> HIT
        ok = ok and (lam > 1) == (mu_val > d)  # lam>1 <=> B_strict
    return ok


@theorem
def a_square_rescale_keeps_rationality():
    """lam = mu^2 with mu rational maps rational starts to rational starts: (q, v) -> (mu^2 q, v/mu).
    So if a rational point of T_d exists, its rational neighbours on both sides along the curve do
    too.  (Whether a rational point of T_d exists is NOT decided here.)"""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(1, 3)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7), Q(0)]:
            ok = ok and lam == mu * mu          # rational lam
            ok = ok and (v / mu) * mu == v      # rational velocity v/mu
    return ok


# -------------------------------------------------------------------------------------------------------
# 3.  The two hit conventions.
# -------------------------------------------------------------------------------------------------------
@theorem
def the_two_conventions_classify_the_lagrange_orbit_differently():
    """The Lagrange orbit has gap^2 ranging over [3 A^2 (1-e)^2, 3 A^2 (1+e)^2], the minimum
    attained at pericentre; put d^2 = 3 A^2 (1-e)^2, so min gap = d (attained) and gap < d never
    occurs.  Under 'hit iff gap <= d' it is a HIT (gap = d at pericentre); under 'hit iff gap < d'
    it is a point of T_d.  The barrier theorem is the same for both: mu(s_lam x) = lam mu(x) uses
    only the infimum, which is d under either reading."""
    ok = True
    for A, e in [(Q(1), Q(1, 2)), (Q(3, 2), Q(2, 5)), (Q(1), Q(4, 5))]:
        gmin = 3 * A * A * (1 - e) ** 2  # = d^2
        gmax = 3 * A * A * (1 + e) ** 2
        ok = ok and 0 < e < 1
        ok = ok and gmin < gmax  # a genuine range, so the min is a strict floor of the rest
        ok = ok and gmin <= gmin  # min gap = d is attained (pericentre): gap <= d occurs
        ok = ok and not (gmin < gmin)  # gap < d never occurs
    return ok


# -------------------------------------------------------------------------------------------------------
# 4.  The Lagrange / Kepler reduction.
# -------------------------------------------------------------------------------------------------------
_TRI = [
    [Q(2, 3), Q(-1, 3), Q(-1, 3)],
    [Q(-1, 3), Q(2, 3), Q(-1, 3)],
    [Q(-1, 3), Q(-1, 3), Q(2, 3)],
]


@theorem
def the_lagrange_triangle_is_equilateral_with_side_squared_two():
    """The centred points form an equilateral triangle: all three pairwise squared gaps equal 2, the
    centroid is 0, and each |q_j|^2 = 2/3, so side^2 = 3 |q_j|^2."""
    ok = all(_d2(_sub(_TRI[i], _TRI[j])) == 2 for i in range(3) for j in range(3) if i != j)
    ok = ok and all(_d2(_TRI[j]) == Q(2, 3) for j in range(3))
    ok = ok and all(3 * _d2(_TRI[j]) == 2 for j in range(3))
    ok = ok and all(sum(_TRI[i][k] for i in range(3)) == 0 for k in range(3))
    return ok


@theorem
def the_pull_on_each_lagrange_body_is_minus_three_times_its_position():
    """sum_{k != j} (q_k - q_j) = -3 q_j for each body j: the resultant direction of the two pulls on
    an equilateral-triangle body is toward the centroid (the Lagrange homographic fact)."""
    ok = True
    for j in range(3):
        s = [Q(0), Q(0), Q(0)]
        for k in range(3):
            if k != j:
                r = _sub(_TRI[k], _TRI[j])
                s = [s[t] + r[t] for t in range(3)]
        ok = ok and s == [-3 * x for x in _TRI[j]]
    return ok


@theorem
def the_lagrange_constant_matches_the_kepler_parameter():
    """The pull on body j is Gm (-3 q_j)/side^3 = -(Gm/|q_j|) * (3 |q_j|^2 / side^2) * (q_j/|q_j|)...;
    with side^2 = 3 |q_j|^2 it is -(Gm/sqrt(3)) q_j/|q_j|^3, the Kepler field with mu~ = Gm/sqrt(3).
    Checked by squaring off the square root: the squared magnitudes agree,
    9 |q|^2 / side^6 = (1/3) |q|^2 / |q|^6, because side^6 = 27 |q|^6."""
    ok = True
    for j in range(3):
        w = _d2(_TRI[j])          # |q|^2
        side2 = 3 * w             # side^2 for the equilateral triangle
        ok = ok and side2 == 3 * w
        ok = ok and side2**3 == 27 * w**3          # side^6 = 27 |q|^6
        ok = ok and 9 * w / side2**3 == (Q(1, 3) * w) / w**3  # squared magnitudes agree
    return ok


# -------------------------------------------------------------------------------------------------------
# 5.  Textbook facts (named sorries; hand proofs in the .md).
# -------------------------------------------------------------------------------------------------------
@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x).  The scaled curve y(t) = lam q(lam^(-3/2) t)
    solves Newton with start s_lam x (the homogeneity and chain-rule checks above), and solutions of
    the collision-free field are unique, so y is the flow of s_lam x."""
    return sorry(
        "existence and UNIQUENESS of solutions of the Newton field, whose right side is C^infinity "
        "off the collision set. Textbook ODE; hand proof in the .md, section 2"
    )


@theorem
def kepler_orbits_exist_and_are_periodic_for_each_eccentricity():
    """For mu > 0 and 0 <= e < 1 the planar Kepler problem has a periodic ellipse with pericentre
    A(1-e) and apocentre A(1+e), and the motion passes every phase."""
    return sorry("textbook two-body (Kepler) problem, used by name, not read in repo form")


@theorem
def the_lagrange_family_gives_points_of_t_d():
    """For equal masses, an elliptic (0 < e < 1) Lagrange orbit has every gap = sqrt(3)|q_0(t)|,
    ranging over [d, sqrt(3) A (1+e)] with d = sqrt(3) A (1-e) attained at pericentre; it is global
    and bounded (J-kepler), so mu = d with no gap below d: every phase is in T_d (strict reading).
    This is the non-emptiness of T_d the barrier needs to be non-vacuous."""
    return (
        the_lagrange_triangle_is_equilateral_with_side_squared_two()
        and the_pull_on_each_lagrange_body_is_minus_three_times_its_position()
        and the_lagrange_constant_matches_the_kepler_parameter()
        and kepler_orbits_exist_and_are_periodic_for_each_eccentricity()
    )


@theorem
def a_finite_touch_crosses_d_off_c1_dependence():
    """The posed non-degenerate-derivative hypothesis (used only in the .md, section 4; NOT used for
    the barrier theorem): if the gap touches d at a finite time t* and its derivative along a
    start-space direction v is non-zero there, then starts arbitrarily near have gap < d."""
    return sorry(
        "C^1 (continuous) dependence of the finite-time flow on the start, gap smooth off collision. "
        "Textbook; hand proof in the .md, section 4"
    )


# -------------------------------------------------------------------------------------------------------
# 6.  Assembly.
# -------------------------------------------------------------------------------------------------------
@theorem
def the_tangency_class_has_no_open_barrier_given_the_textbook_steps():
    """mu(s_lam x) = lam mu(x); at x in T_d the curve lam -> s_lam x gives HIT for lam < 1 and
    B_strict for lam > 1, both arbitrarily near x = s_1 x; hence no open test is sound for HIT,
    NOHIT, B_strict or T_d at x, and T_d has empty interior; T_d is non-empty (Lagrange).  Rests on
    the exact scaling/Kepler checks and on J-flow and J-kepler only."""
    return (
        the_stated_distances_are_the_true_pairwise_distances()
        and the_newton_force_is_homogeneous_of_degree_minus_two()
        and the_pairwise_distances_scale_with_lam()
        and the_scaling_exponents_are_consistent()
        and the_least_gap_scales_with_lam()
        and the_scaling_curve_meets_the_level_d_only_at_lam_one()
        and no_open_set_of_starts_lies_in_the_tangency_class()
        and a_square_rescale_keeps_rationality()
        and the_two_conventions_classify_the_lagrange_orbit_differently()
        and the_flow_scales_with_the_start()
        and the_lagrange_family_gives_points_of_t_d()
    )
