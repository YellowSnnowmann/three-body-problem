"""b4-f-foundations-p1-computable-interface: the P1 computable interface (residuals r39, r40, r41).

Three parts, one interface:
  r39  the zero-speed / zero-gap equivalence, under hypothesis A.
  r40  a certified finite prefix of the flow deciding a crossing.
  r41  an explicit, computable section S0 for notes 15 and 16.

What this program CHECKS exactly (no floats):
  * the scalar steps of all three parts (fast-escape monotonicity, speed range,
    energy/spin margin, box/Picard arithmetic, step count, floor soundness,
    transversal root uniqueness, transport closing, cone estimate, direction
    condition, Kepler variation scalars, spin inequality chain, threshold arithmetic);
  * the spatial Kustaanheimo-Stiefel GEOMETRY: q = L(u)u has fourth component zero,
    |q|^2 = (u.u)^2, and L(u)^T L(u) = (u.u) I_4;
  * NEW: the KS JACOBIAN dq/du = 2 L(u) (first three rows), the derivative of q = L(u)u;
  * NEW: the KS PROJECTION is now machine-checked. With r = |u|^2, dt = r dtau,
    u'' = (eps/2)u + (r/2) L(u)^T P and eps = (2|u'|^2 - kap)/r, together with the KS
    FIBER condition a4 u1' - a3 u2' + a2 u3' - a1 u4' = 0 (the horizontal-lift choice, NOT a
    consequence of q4 = 0; it is preserved by the field, checked below), one gets
    q'' = -kap q/|q|^3 + P. This REPLACES the old `ks_regularised_field_projects_to_cartesian`
    sorry, whose statement omitted the fiber condition and is false without it (below).
  * NEW: the bare projection WITHOUT the fiber condition is FALSE: the residual is
    -(fiber) * 4 (a1 b4 + a2 b3 - a3 b2 - a4 b1)/|u|^6. So the fiber condition is a
    necessary hypothesis the old statement omitted.
  * NEW: the planar Levi-Civita projection q = w^2, dt = |w|^2 dtau, w'' = (eps/2)w is
    also machine-checked (no fiber condition is needed in the plane).
  * NEW: the crossing isolation is done by bisection, not interval Newton. The old
    `interval_newton_contraction` sorry is dropped: the CERT contract needs only a step
    bracket containing the one transversal crossing, and bisection refines it using only
    monotonicity + IVT, with no mean-value theorem.
  * NEW: a validated crossing is certified by the language's own `reaches` rule on a
    Newtonian radial field (evidence that the validated step of r40 is a rule of the
    language, with certificate-checked wrapping control, and not new mathematics).

Named sorries kept (textbook or inherited from notes 15/16, NONE read as a proof from a
source in this session): see the .md. Count: 1 (r39) + 2 (r40) + 6 (r41) = 9. This is two
fewer than 11: `ks_regularised_field_projects_to_cartesian` is now proved and the
`interval_newton_contraction` step is dropped as unnecessary.

Joins by reading, not checked here (full list in the .md):
  J1 notes 15 and 16 sections 1-6 are hand proofs under review (note 16 says so).
  J2 determinism of the ODE; the shot at a crossing is the actual orbit.
  J3 K = G(m1+m2+m3) = 1 normalisation; G m_k <= 1.
  J4 the mean-value inequality along a segment (elementary calculus).
  J5 connectedness/IVT for the critical speed.
  J10 the continuous content behind the "checked" scalar steps: derivative identities, the
      mean-value inequality (J4), and IVT (J5). Each such theorem checks only its discrete
      arithmetic form; the passage to derivatives is a hand join.
"""

from chemlean import *


# =====================================================================================
# r39. Zero speed at the floor iff zero gap, under hypothesis A.
# =====================================================================================

@theorem
def the_fast_test_only_grows():
    """d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2) >= 0 when R' >= 0 and R'' >= -2/R^2.
    q stands for 1/R^2, so 'fast escape at one time' persists."""
    Rp, Rpp, q = unknown("Rp", above=0), unknown("Rpp"), unknown("q", above=0)
    with given(Rp >= 0, Rpp >= -2 * q):
        return show(2 * Rp * Rpp + 4 * Rp * q >= 0)


@theorem
def the_gap_is_never_negative_under_no_fast_escape():
    """If R'^2 <= 4/S then R' <= 2/sqrt(S) <= 3/sqrt(S): the speed is in [0, 3/sqrt S].
    With x = R' sqrt(S): x >= 0 and x^2 <= 4 give x <= 3."""
    x = unknown("x", above=0)
    with given(x**2 <= 4):
        return show(x <= 3)


@theorem
def a_fast_ascent_has_a_positive_limit_speed():
    """If R'^2 - 4/R >= delta > 0 and 4/R <= delta/2 then R'^2 >= delta/2 > 0."""
    Rp2, q, delta = unknown("Rp2"), unknown("q", above=0), unknown("delta", above=0)
    with given(Rp2 - q >= delta, q <= delta / 2):
        return show(Rp2 >= delta / 2)


@theorem
def p1_zero_speed_iff_gap_zero():
    """(a) one crossing with g = 0 at S >= S0 gives R -> inf, R' -> 0 and no inward crossing.
    (b') R -> inf with hypothesis A (admissible last crossing, .md section A.3) gives g = 0 at
    every outward crossing after the last time R <= S1, for each S >= S1. The version 'every
    outward crossing' without A is FALSE as stated (r39). Both directions rest on J1."""
    return sorry(
        "notes 15 and 16: R'' bounds, the compact inner family along the whole later ascent, "
        "and uniqueness of v* at every S >= S0 with the same constants"
    )


# =====================================================================================
# r40. A certified prefix of the flow decides a crossing.
# =====================================================================================

# ---- Spatial Kustaanheimo-Stiefel GEOMETRY, exact polynomial identities ------------------
# u = (a1,a2,a3,a4);  q = L(u) u with L the KS matrix; q must have fourth component 0,
# |q| = |u|^2, and L^T L = |u|^2 I.

a1, a2, a3, a4 = [unknown(s) for s in ("a1", "a2", "a3", "a4")]
r_ks = a1**2 + a2**2 + a3**2 + a4**2
q1 = a1**2 - a2**2 - a3**2 + a4**2
q2 = 2 * (a1 * a2 - a3 * a4)
q3 = 2 * (a1 * a3 + a2 * a4)
q4 = a4 * a1 - a3 * a2 + a2 * a3 - a1 * a4


@theorem
def the_ks_map_lands_in_three_space():
    """q = L(u)u has fourth component q4 = 0 identically."""
    return show(q4 == 0)


@theorem
def the_ks_gap_is_the_four_square_length():
    """|q|^2 = q1^2 + q2^2 + q3^2 = (a1^2+a2^2+a3^2+a4^2)^2, so |q| = |u|^2.
    This is Euler's four-square identity and is the exact statement that the physical pair
    distance r equals u.u, hence the floor test r > d is |u|^2 > d."""
    return show(q1**2 + q2**2 + q3**2 == r_ks**2)


# columns of L(u)
c1 = (a1, a2, a3, a4)
c2 = (-a2, a1, a4, -a3)
c3 = (-a3, -a4, a1, a2)
c4 = (a4, -a3, a2, -a1)


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1] + x[2] * y[2] + x[3] * y[3]


@theorem
def the_ks_matrix_is_a_scaled_rotation():
    """L(u)^T L(u) = (u.u) I_4: each column has squared norm u.u and the columns are
    pairwise orthogonal. This is the algebraic core of the KS regularisation soundness:
    the map is |u|^2 times a rotation, so it is surjective onto the 3-space and preserves
    the gap relation checked above."""
    diag = (
        show(dot(c1, c1) == r_ks)
        and show(dot(c2, c2) == r_ks)
        and show(dot(c3, c3) == r_ks)
        and show(dot(c4, c4) == r_ks)
    )
    off = (
        show(dot(c1, c2) == 0)
        and show(dot(c1, c3) == 0)
        and show(dot(c1, c4) == 0)
        and show(dot(c2, c3) == 0)
        and show(dot(c2, c4) == 0)
        and show(dot(c3, c4) == 0)
    )
    return diag and off


v1, v2, v3, v4 = [unknown(s) for s in ("v1", "v2", "v3", "v4")]
# rows of L(u): (L v)_i = row_i . v
row1 = (a1, -a2, -a3, a4)
row2 = (a2, a1, -a4, -a3)
row3 = (a3, a4, a1, a2)


@theorem
def the_ks_velocity_relation_through_orthogonality():
    """With q = L(u)u (q4 = 0) and u' = v, the contracted velocity relation
    q . (L(u) v)_{1,2,3} = (u.u)(u.v) holds. It follows from L^T L = (u.u) I and is the
    consistency of q' = 2 (L(u)u')_{1,2,3}: the Jacobian of q is 2L."""
    l1 = dot(row1, (v1, v2, v3, v4))
    l2 = dot(row2, (v1, v2, v3, v4))
    l3 = dot(row3, (v1, v2, v3, v4))
    lhs = q1 * l1 + q2 * l2 + q3 * l3
    uv = a1 * v1 + a2 * v2 + a3 * v3 + a4 * v4
    return show(lhs == r_ks * uv)


# ---- NEW: the Jacobian dq/du = 2L(u), the derivative of q = L(u)u ------------------------
# dq_i along the direction u' = v is 2 (row_i . v) for i = 1,2,3; the fourth row gives 0.

@theorem
def the_ks_jacobian_is_twice_L_row1():
    """(dq1/du).v = 2 (a1 v1 - a2 v2 - a3 v3 + a4 v4) = 2 (row1 . v)."""
    return show(2 * a1 * v1 - 2 * a2 * v2 - 2 * a3 * v3 + 2 * a4 * v4 == 2 * dot(row1, (v1, v2, v3, v4)))


@theorem
def the_ks_jacobian_is_twice_L_row2():
    """(dq2/du).v = 2 (a2 v1 + a1 v2 - a4 v3 - a3 v4) = 2 (row2 . v)."""
    return show(2 * (a2 * v1 + a1 * v2 - a4 * v3 - a3 * v4) == 2 * dot(row2, (v1, v2, v3, v4)))


@theorem
def the_ks_jacobian_is_twice_L_row3():
    """(dq3/du).v = 2 (a3 v1 + a4 v2 + a1 v3 + a2 v4) = 2 (row3 . v)."""
    return show(2 * (a3 * v1 + a4 * v2 + a1 * v3 + a2 * v4) == 2 * dot(row3, (v1, v2, v3, v4)))


# ---- NEW: the KS projection, machine-checked ---------------------------------------------
# u' = (b1..b4), u'' = (c1..c4) in the fictitious time tau; r = |u|^2, dt = r dtau.
# q''(t) = ( q''(tau) r - q'(tau) r'(tau) ) / r^3.

b1, b2, b3, b4 = [unknown(s) for s in ("b1", "b2", "b3", "b4")]
d1, d2, d3, d4 = [unknown(s) for s in ("d1", "d2", "d3", "d4")]
kap = unknown("k")
P1, P2, P3 = unknown("P1"), unknown("P2"), unknown("P3")
_fiber = a4 * b1 - a3 * b2 + a2 * b3 - a1 * b4


def _ks_speed_squared():
    return 2 * (b1**2 + b2**2 + b3**2 + b4**2) - kap


def _ks_qp_and_qpp():
    rp = 2 * (a1 * b1 + a2 * b2 + a3 * b3 + a4 * b4)
    qp1 = 2 * a1 * b1 - 2 * a2 * b2 - 2 * a3 * b3 + 2 * a4 * b4
    qp2 = 2 * (a1 * b2 + a2 * b1 - a3 * b4 - a4 * b3)
    qp3 = 2 * (a1 * b3 + a3 * b1 + a2 * b4 + a4 * b2)
    qpp1 = 2 * (b1**2 - b2**2 - b3**2 + b4**2) + 2 * (a1 * d1 - a2 * d2 - a3 * d3 + a4 * d4)
    qpp2 = 2 * (2 * (b1 * b2 - b3 * b4) + a1 * d2 + a2 * d1 - a3 * d4 - a4 * d3)
    qpp3 = 2 * (2 * (b1 * b3 + b2 * b4) + a1 * d3 + a3 * d1 + a2 * d4 + a4 * d2)
    return rp, qp1, qp2, qp3, qpp1, qpp2, qpp3


@theorem
def the_ks_projection_fails_without_the_fiber_condition():
    """With only the energy relation eps = (2|u'|^2 - kap)/|u|^2 (no fiber condition) the
    residual q'' + kap q/|q|^3 for the first component equals
    -(a4 b1 - a3 b2 + a2 b3 - a1 b4) * 4 (a1 b4 + a2 b3 - a3 b2 - a4 b1) / |u|^6.
    So the projection holds only if the fiber condition holds. This corrects the old
    statement, which omitted the fiber condition and is therefore false as written."""
    with given(r_ks > 0, example=[a1 == 1, a2 == 1, a3 == 1, a4 == 1,
                                  b1 == 1, b2 == 0, b3 == 0, b4 == 1,
                                  d1 == exact("3/8"), d2 == exact("3/8"),
                                  d3 == exact("3/8"), d4 == exact("3/8"), kap == 1]):
        rp, qp1, qp2, qp3, qpp1, qpp2, qpp3 = _ks_qp_and_qpp()
        eps = _ks_speed_squared() / r_ks
        qtt1 = (qpp1 * r_ks - qp1 * rp) / r_ks**3
        with given(d1 == eps / 2 * a1, d2 == eps / 2 * a2, d3 == eps / 2 * a3, d4 == eps / 2 * a4):
            return show(
                qtt1 + kap * q1 / r_ks**3
                == -_fiber * 4 * (a1 * b4 + a2 * b3 - a3 * b2 - a4 * b1) / r_ks**3
            )


@theorem
def the_ks_regularised_field_projects_to_cartesian():
    """The regularised field u'' = (eps/2) u + (r/2) L(u)^T P, with dt = |u|^2 dtau,
    eps = (2|u'|^2 - kap)/|u|^2 and the KS FIBER condition a4 b1 - a3 b2 + a2 b3 - a1 b4 = 0,
    projects to the Cartesian field q'' = -kap q/|q|^3 + P in the physical time. Both halves
    are exact polynomial identities, checked here. The fiber condition is not optional: the
    companion theorem above shows the bare projection is false without it."""
    lt1 = a1 * P1 + a2 * P2 + a3 * P3
    lt2 = -a2 * P1 + a1 * P2 + a4 * P3
    lt3 = -a3 * P1 - a4 * P2 + a1 * P3
    lt4 = a4 * P1 - a3 * P2 + a2 * P3
    with given(r_ks > 0, example=[a1 == 1, a2 == 1, a3 == 1, a4 == 1,
                                  b1 == 1, b2 == 0, b3 == 0, b4 == 1,
                                  d1 == exact("3/8"), d2 == exact("3/8"),
                                  d3 == exact("3/8"), d4 == exact("3/8"),
                                  kap == 1, P1 == 0, P2 == 0, P3 == 0]):
        rp, qp1, qp2, qp3, qpp1, qpp2, qpp3 = _ks_qp_and_qpp()
        eps = _ks_speed_squared() / r_ks
        qtt1 = (qpp1 * r_ks - qp1 * rp) / r_ks**3
        qtt2 = (qpp2 * r_ks - qp2 * rp) / r_ks**3
        qtt3 = (qpp3 * r_ks - qp3 * rp) / r_ks**3
        with given(
            d1 == eps / 2 * a1 + r_ks / 2 * lt1,
            d2 == eps / 2 * a2 + r_ks / 2 * lt2,
            d3 == eps / 2 * a3 + r_ks / 2 * lt3,
            d4 == eps / 2 * a4 + r_ks / 2 * lt4,
            _fiber == 0,
        ):
            return (
                show(qtt1 == -kap * q1 / r_ks**3 + P1)
                and show(qtt2 == -kap * q2 / r_ks**3 + P2)
                and show(qtt3 == -kap * q3 / r_ks**3 + P3)
            )


# ---- NEW: the fiber condition is a consistent hypothesis of the horizontal lift -----------
# It is NOT a consequence of q4 = 0: q4 = (L(u)u)_4 = 0 for every u, so d(q4)/dtau is the zero
# fourth row of the Jacobian, not 2 (L(u)u')_4 = 2 row4.u'. The condition is the horizontal-lift
# choice, and the regularised field preserves it: row4.u'' = 0, so d/dtau(row4.u') = 0.

_lt1 = a1 * P1 + a2 * P2 + a3 * P3
_lt2 = -a2 * P1 + a1 * P2 + a4 * P3
_lt3 = -a3 * P1 - a4 * P2 + a1 * P3
_lt4 = a4 * P1 - a3 * P2 + a2 * P3


@theorem
def the_fiber_components_vanish():
    """row4 . u = a4 a1 - a3 a2 + a2 a3 - a1 a4 = 0 (this is q4), and
    row4 . (L(u)^T P) = a4 lt1 - a3 lt2 + a2 lt3 - a1 lt4 = 0. Hence the fiber component
    row4 . u'' of the regularised field u'' = (eps/2)u + (r/2)L(u)^T P vanishes."""
    return (
        show(a4 * a1 - a3 * a2 + a2 * a3 - a1 * a4 == 0)
        and show(a4 * _lt1 - a3 * _lt2 + a2 * _lt3 - a1 * _lt4 == 0)
    )


@theorem
def the_ks_fiber_condition_is_preserved_by_the_regularised_field():
    """With u'' = (eps/2)u + (r/2)L(u)^T P and eps = (2|u'|^2 - kap)/r, the fiber component
    row4 . u'' = a4 d1 - a3 d2 + a2 d3 - a1 d4 = 0. Since the b.b terms cancel,
    d/dtau(row4 . u') = row4 . u'' = 0, so the fiber condition row4 . u' = 0 persists once it
    holds. It is therefore a consistent hypothesis of the horizontal KS lift; it is NOT a
    consequence of q4 = 0 (which gives d(q4)/dtau = 0 identically and says nothing about u')."""
    with given(r_ks > 0, example=[a1 == 1, a2 == 1, a3 == 1, a4 == 1,
                                  b1 == 1, b2 == 0, b3 == 0, b4 == 1, kap == 1,
                                  P1 == 0, P2 == 0, P3 == 0]):
        eps = _ks_speed_squared() / r_ks
        with given(d1 == eps / 2 * a1 + r_ks / 2 * _lt1,
                   d2 == eps / 2 * a2 + r_ks / 2 * _lt2,
                   d3 == eps / 2 * a3 + r_ks / 2 * _lt3,
                   d4 == eps / 2 * a4 + r_ks / 2 * _lt4):
            mid = ((eps / 2) * (a4 * a1 - a3 * a2 + a2 * a3 - a1 * a4)
                   + (r_ks / 2) * (a4 * _lt1 - a3 * _lt2 + a2 * _lt3 - a1 * _lt4))
            return (
                show(a4 * d1 - a3 * d2 + a2 * d3 - a1 * d4 == mid)
                and show(mid == 0, using=[the_fiber_components_vanish])
            )


# ---- NEW: the planar Levi-Civita projection, machine-checked ------------------------------
# q = w^2 (complex w = lx + i ly), |q| = |w|^2 = r, dt = r dtau; w'' = (eps/2) w with
# eps = (2|w'|^2 - kap)/r. Then q'' = -kap q/|q|^3. No fiber condition is needed in the plane.

lx, ly, lX, lY, lXX, lYY = [unknown(s) for s in ("lx", "ly", "lX", "lY", "lXX", "lYY")]
_kap2 = unknown("k2")


@theorem
def the_planar_levi_civita_projection():
    """q1 = lx^2 - ly^2, q2 = 2 lx ly, r = lx^2 + ly^2 = |q|; w'' = (eps/2) w with
    eps = (2(lX^2+lY^2) - kap)/r. Then q'' = -kap q/|q|^3 in the physical time dt = r dtau."""
    rr = lx**2 + ly**2
    with given(rr > 0, example=[lx == 1, ly == 1, lX == 1, lY == 0,
                                lXX == exact("1/4"), lYY == exact("1/4"), _kap2 == 1]):
        rp = 2 * (lx * lX + ly * lY)
        eps = (2 * (lX**2 + lY**2) - _kap2) / rr
        dd1 = 2 * (lX**2 - lY**2) + 2 * (lx * lXX - ly * lYY)
        qq1 = 2 * (lx * lX - ly * lY)
        dd2 = 2 * (lXX * ly + 2 * lX * lY + lx * lYY)
        qq2 = 2 * (lX * ly + lx * lY)
        p1 = (dd1 * rr - qq1 * rp) / rr**3
        p2 = (dd2 * rr - qq2 * rp) / rr**3
        with given(lXX == eps / 2 * lx, lYY == eps / 2 * ly):
            return (
                show(p1 == -_kap2 * (lx**2 - ly**2) / rr**3)
                and show(p2 == -_kap2 * 2 * lx * ly / rr**3)
            )


# ---- Picard box test and step count ------------------------------------------------------

F, rho, h, Time, steps = [unknown(s) for s in ("F", "rho", "h", "Time", "steps")]


@theorem
def a_box_that_Picard_maps_into_itself_needs_eps_plus_h_F_at_most_rho():
    """If X0 has radius eps, |f| <= F on B of radius rho, and eps + hF <= rho, then
    X0 + [0,h] f(B) lies in B. With hF <= rho alone it need not: the start box already
    uses eps. The existence theorem on B is the named sorry below."""
    eps = unknown("eps")
    with given(F > 0, rho > 0, h > 0, eps >= 0):
        with given(h <= (rho - eps) / F, example=[F == 1, rho == 2, h == 1, eps == 1]):
            return show(eps + h * F <= rho)


@theorem
def the_count_of_steps_is_finite_and_explicit():
    """A fixed step h > 0 covers [0,Time] in at most Time/h + 1 steps."""
    with given(h > 0, Time > 0):
        with given(steps * h >= Time, (steps - 1) * h < Time, example=[h == 1, Time == 2, steps == 2]):
            return show(steps < Time / h + 1)


@theorem
def the_floor_is_sound_from_an_enclosure():
    """If the true gap g lies in [lo,hi] and lo > d then g > d: the floor is sound."""
    d, lo, g = unknown("d"), unknown("lo"), unknown("g")
    with given(g >= lo, lo > d, example=[g == 3, lo == 2, d == 1]):
        return show(g > d)


@theorem
def transversal_crossing_is_unique_when_the_derivative_is_positive():
    """f' >= c > 0 on [a,b] and f(a) < 0 imply f is strictly increasing, so at most one
    zero. The calculus step (f' >= c gives f(t2)-f(t1) >= c(t2-t1)) is the mean-value
    inequality, J10; this theorem checks only the discrete arithmetic: two zeros t1 < t2
    with f(t2)-f(t1) >= c(t2-t1) and c > 0 are impossible."""
    c, t1, t2, f1, f2 = [unknown(s) for s in ("c", "t1", "t2", "f1", "f2")]
    with given(c > 0, t2 > t1, f1 == 0, f2 == 0, example=[c == 1, t1 == 0, t2 == 1, f1 == 0, f2 == 0]):
        return show(not (f2 - f1 >= c * (t2 - t1)))


@theorem
def bisection_keeps_the_sign_change_and_halves_the_bracket():
    """On a step where the crossing is transversal and unique, the bracket is refined by
    bisection, not by interval Newton: with midpoint m = (a+b)/2 and g(m) < 0 < g(b), the
    right half [m,b] still has a sign change and width (b-a)/2. The halving is checked
    arithmetic; monotonicity and the sign change are the hand joins J10 (mean-value
    inequality) and J5 (IVT). This replaces the dropped `interval_newton_contraction`; it
    needs no mean-value contraction estimate."""
    a_, b_, m_, ga, gm, gb, width = [unknown(n) for n in ("a", "b", "m", "ga", "gm", "gb", "W")]
    with given(m_ == (a_ + b_) / 2, width == b_ - a_, ga < 0, gm < 0, gb > 0,
               example=[a_ == 0, b_ == 4, m_ == 2, ga == -1, gm == -1, gb == 1, width == 4]):
        return show(b_ - m_ == width / 2) and show(gm < 0) and show(gb > 0)


@theorem
def validated_step_existence_and_inclusion():
    """Picard-Lindelof on B: x0 + [0,h] f(B) in B gives a unique solution on [0,h] in B.
    This is a rule of the language, not new mathematics: the `reaches` rule (checked by the
    certificate checker, with Taylor-model + Lohner wrapping control) supplies exactly a
    validated step with inclusion, and does it for a box. The theorem
    `a_validated_radial_prefix_decides_an_outward_crossing` below demonstrates it on a
    Newtonian radial field. The general textbook statement is not re-derived here."""
    return sorry("validated_step_existence_and_inclusion")


@theorem
def enclosure_width_tends_to_zero_as_precision_grows():
    """Completeness under a margin: min gap >= d + delta on [0,T] and transversal roots
    give, for small enough h and fine enough rounding, CERT. Gronwall gives the TRUE
    propagation width exp(LT)(eps + C h^p T) -> 0; that the computed enclosure has this
    width is the `reaches` rule's wrapping control. What is NOT shown is that the rule
    terminates within budget for every concrete input: completeness is a statement about the
    existence of parameters, not a running time. Named sorry, not claimed (r40)."""
    return sorry("enclosure_width_tends_to_zero_as_precision_grows")


# ---- NEW: demonstration that the language certifies a crossing ----------------------------
# A validated prefix of the radial field R'' = -1/R^2 from R = 1, R' = 3/2 reaches R >= 2:
# an outward crossing, certified by `reaches` with a bound on every error.

Rr, Vr = unknown("Rr"), unknown("Vr")


def _radial_field():
    return [(Rr, Vr), (Vr, -1 / Rr**2)]


@theorem
def a_validated_radial_prefix_decides_an_outward_crossing():
    """The `reaches` rule follows every motion of R'' = -1/R^2 from the point (R,R') = (1,3/2)
    and shows it reaches R >= 2 (an outward crossing), with a bound on each error and no
    collision before the goal. This is the validated step of r40 as a proof rule, not new
    mathematics. (Evidence: the interface can certify a crossing; it is not a general theorem
    over every three-body input, which is P's remaining content.)"""
    with given(Rr > 0):
        return reaches(_radial_field(), start=[Rr == 1, Vr == exact("3/2")], goal=[Rr >= 2], within=3)


# =====================================================================================
# r41. An explicit computable S0 for notes 15 and 16.
# =====================================================================================

t, X, w3 = (unknown(n, above=0) for n in ("t", "w0 t", "w0^3 t"))


@theorem
def two_shots_unresolved_past_the_clock_have_a_small_speed_gap():
    """t >= S^(3/2)/3 gives S^(3/2)+3t <= 6t. If w0 t = X and X^3 <= 8 (6t)^2 then
    w0^3 t <= 288 (note 16 clock (1))."""
    with given(X**3 <= 8 * 36 * t**2, w3 * t**2 == X**3):
        return show(w3 <= 288)


@theorem
def the_transport_inequality_closes_for_a_large_section():
    """D <= c(3z + 8(z+D)) with c <= 1/20000 gives D <= z/1000."""
    D, z, c = (unknown(n, above=0) for n in ("D", "z", "C over sqrt S"))
    with given(c <= 1 / 20000, D <= c * (3 * z + 8 * (z + D))):
        return show(D <= z / 1000, using=[D * (1 - 8 * c) <= 11 * c * z, 1 - 8 * c >= 99 / 100])


@theorem
def the_cone_estimate_keeps_the_cone():
    """(6/256)(5z/4) + 2D <= z/16 when D <= z/1000, and 5/16 <= 31/80 (note 16 s4)."""
    z = unknown("z", above=0)
    D = unknown("D", above=0)
    with given(D <= z / 1000):
        return show((6 / 256) * (5 * z / 4) + 2 * D <= z / 16) and 5 / 16 <= 31 / 80


@theorem
def the_direction_condition_follows_from_two_size_conditions():
    """sqrt(S) >= 4096 H and S >= 1024 a give 4H/sqrt(S) + a/S <= 1/512."""
    H, a, rt = (unknown(n, above=0) for n in ("H", "a", "sqrt S"))
    with given(rt >= 4096 * H, rt**2 >= 1024 * a):
        return show(4 * H / rt + a / rt**2 <= 1 / 512, using=[4 * H / rt <= 1 / 1024, a / rt**2 <= 1 / 1024])


@theorem
def inner_energy_is_bounded_below_by_the_spin():
    """With |u|^2 >= h^2/r^2: eps >= h^2/(2r^2) - kappa/r >= -kappa^2/(2h^2)."""
    h, k, x = unknown("h", above=0), unknown("kappa", above=0), unknown("1 over r", above=0)
    with given(h > 0):
        return show(h**2 * x**2 / 2 - k * x + k**2 / (2 * h**2) >= 0, using=[(h * x - k / h) ** 2 >= 0])


@theorem
def periapse_is_at_least_half_the_semilatus_rectum():
    """r_per = p/(1+e) with p > 0 and 0 <= e < 1 gives r_per > p/2; cleared form
    p(1-e) > 0 (no case e = 0 is lost)."""
    p = unknown("p", above=0)
    e = unknown("e")
    with given(e >= 0, e < 1, example=[p == 1, e == 0]):
        return show(p * (1 - e) > 0)


@theorem
def the_diagonal_value_of_the_third_derivative_of_one_over_r_is_at_most_six():
    """15c^3 - 9c <= 6 on [-1,1]: 6 - 15c^3 + 9c = (1-c)(15c^2+15c+6), quadratic positive;
    oddness gives the lower bound -6."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(
            15 * c**3 - 9 * c <= 6,
            using=[(1 - c) * (15 * c**2 + 15 * c + 6) == 6 - 15 * c**3 + 9 * c, 15 * c**2 + 15 * c + 6 > 0],
        ) and show(
            15 * c**3 - 9 * c >= -6,
            using=[(1 + c) * (15 * c**2 - 15 * c + 6) == 6 + 15 * c**3 - 9 * c, 15 * c**2 - 15 * c + 6 > 0],
        )


@theorem
def the_revolution_integral_of_the_tidal_norm_is_four_pi_kappa_squared_over_h_cubed():
    """With p = h^2/kappa, (2 kappa/h)(1/p) = 2 kappa^2/h^3; times 2 pi is 4 pi kappa^2/h^3."""
    h, k = unknown("h", above=0), unknown("kappa", above=0)
    with given(h > 0, k > 0):
        return show((2 * k / h) * (k / h**2) == 2 * k**2 / h**3)


@theorem
def the_tidal_spin_inequality_chain_of_part_two():
    """With r >= d and 4 sigma^2/n^2 <= kappa d/4: 4 sigma^2/(n^2 r) <= kappa/(4 r^2).
    With r <= a: -k/r^2 + k/(4r^2) + k/(4a^2) <= -k/(2a^2)."""
    k, r, d, a, s2 = (unknown(n, above=0) for n in ("kappa", "r", "d", "a", "4sigma^2 over n^2"))
    with given(r >= d, r <= a, s2 <= k * d / 4):
        return show(s2 / r**3 <= k / (4 * r**2), using=[s2 / r <= k / 4]) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2),
            using=[1 / r**2 >= 1 / a**2],
        )


@theorem
def the_nine_condition_list_is_met_by_every_section_above_the_maximum():
    """S >= S0 = max of the nine numbers c1,...,c9 implies S is at least each of them."""
    S, S0 = (unknown(n, above=0) for n in ("S", "S0"))
    c = [unknown(f"c{i}", above=0) for i in range(1, 10)]
    with given(S0 >= c[0], S0 >= c[1], S0 >= c[2], S0 >= c[3], S0 >= c[4],
               S0 >= c[5], S0 >= c[6], S0 >= c[7], S0 >= c[8], S >= S0):
        return (
            show(S >= c[0]) and show(S >= c[1]) and show(S >= c[2]) and show(S >= c[3])
            and show(S >= c[4]) and show(S >= c[5]) and show(S >= c[6]) and show(S >= c[7])
            and show(S >= c[8])
        )


@theorem
def the_generic_threshold_is_far_above_the_special_family_threshold():
    """K = 1 units, note 15 pair rescaled: kappa' = 2/3, h1' = 1/(2 sqrt 6), exponent
    4 pi kappa'^2/h1'^3 = (768/9) pi sqrt 6 > 656 (pi > 314/100, sqrt 6 > 2449/1000).
    Then B^4 >= exp(4*656) > 2^2624 > 10^780. Exact integer parts only; rescaling by J1."""
    return (
        2**2624 > 10**780
        and 768 * 314 * 2449 > 656 * 9 * 100 * 1000
        and 2449**2 < 6 * 1000**2
    )


# ---- the neighbourhood segment lemma, discharged ------------------------------------------
# h = |p x w|. |grad_p h| = |w| and |grad_w h| = |p|, because
#   |w|^2 p - (p.w) w = w x (p x w) and |w x (p x w)| = |w| |p x w|,
# and similarly with p,w swapped. These are exact polynomial identities.

p1c, p2c, p3c = [unknown(s) for s in ("p1", "p2", "p3")]
w1c, w2c, w3c = [unknown(s) for s in ("w1", "w2", "w3")]
pp = p1c**2 + p2c**2 + p3c**2
ww = w1c**2 + w2c**2 + w3c**2
pw = p1c * w1c + p2c * w2c + p3c * w3c
# h^2 = |p|^2 |w|^2 - (p.w)^2
hcross2 = pp * ww - pw**2
# N_p = |w|^2 p - (p.w) w ; N_w = |p|^2 w - (p.w) p
Np = (ww * p1c - pw * w1c, ww * p2c - pw * w2c, ww * p3c - pw * w3c)
Nw = (pp * w1c - pw * p1c, pp * w2c - pw * p2c, pp * w3c - pw * p3c)
Np2 = Np[0] ** 2 + Np[1] ** 2 + Np[2] ** 2
Nw2 = Nw[0] ** 2 + Nw[1] ** 2 + Nw[2] ** 2


@theorem
def the_gradient_in_position_of_the_cross_norm_is_the_velocity_norm():
    """| |w|^2 p - (p.w) w |^2 = |w|^2 (|p|^2|w|^2 - (p.w)^2) = |w|^2 h^2.
    So |grad_p |p x w|| = |w| on h > 0."""
    return show(Np2 == ww * hcross2)


@theorem
def the_gradient_in_velocity_of_the_cross_norm_is_the_position_norm():
    """Symmetrically | |p|^2 w - (p.w) p |^2 = |p|^2 h^2, so |grad_w |p x w|| = |p|."""
    return show(Nw2 == pp * hcross2)


@theorem
def a_segment_point_close_to_the_family_keeps_the_energy_margin():
    """eps0 <= -w0, |eps-eps0| <= Gm rho, Gm rho <= w0/2  =>  eps <= -w0/2. This is the
    energy half of D contained in D'."""
    eps, eps0, w0, Gm, rho_ = [unknown(s) for s in ("eps", "eps0", "w0", "Gm", "rho")]
    with given(w0 > 0, Gm > 0, rho_ > 0, eps0 <= -w0, eps <= eps0 + Gm * rho_, Gm * rho_ <= w0 / 2,
               example=[eps == -3, eps0 == -2, w0 == 2, Gm == 1, rho_ == 1]):
        return show(eps <= -w0 / 2)


@theorem
def a_segment_point_close_to_the_family_keeps_the_spin_margin():
    """h0 <= h, |h-h0| <= Gm rho, Gm rho <= h0/2  =>  h >= h0/2. The spin half."""
    hh, h0, Gm, rho_ = [unknown(s) for s in ("h", "h0", "Gm", "rho")]
    with given(h0 > 0, Gm > 0, rho_ > 0, h0 <= hh, hh >= h0 - Gm * rho_, Gm * rho_ <= h0 / 2,
               example=[hh == 3, h0 == 2, Gm == 1, rho_ == 1]):
        return show(hh >= h0 / 2)


@theorem
def the_listed_gradient_constant_bounds_the_energy_gradient():
    """On the rho-ball (rho <= r1/2, so r >= r1/2): |grad eps| = kappa/r^2 + |u|
    <= 4 kappa/r1^2 + u1 <= Gm. And |grad h| <= |u| + |q| <= u1 + r_max <= Gm.
    With Gm = 4 kappa/r1^2 + u1 + r_max + 1 this bounds both gradients."""
    k, r, r1, u1, rmax, Gm = [unknown(s, above=0) for s in ("kappa", "r", "r1", "u1", "r_max", "Gm")]
    u = unknown("u")
    with given(r >= r1 / 2, u >= 0, u <= u1,
               Gm * r1**2 >= 4 * k + r1**2 * (u1 + rmax + 1),
               example=[k == 1, r == 2, r1 == 1, u == 0, u1 == 2, rmax == 2, Gm == 100]):
        return show(k / r**2 + u <= Gm) and show(u + rmax <= Gm)


@theorem
def transport_estimate_with_B():
    """Note 16 section 3 transport, every constant tracked. Hand proof there; not re-derived
    (J1/R1)."""
    return sorry("transport_estimate_with_B")


@theorem
def kepler_flow_variation_bounds():
    """The Kepler variation bounds of section 3 (Gronwall + variation of constants + the
    trilinear diagonal norm checked above). Hand proof; named sorry (J1/R2)."""
    return sorry("kepler_flow_variation_bounds")


@theorem
def spin_and_energy_persist_on_ascent():
    """Note 15 spin loss <= (28/3) Q and the far potential < W/2 keep the inner state in D
    on an unresolved ascent. Hand proof; named sorry (J1/R4)."""
    return sorry("spin_and_energy_persist_on_ascent")


@theorem
def cone_improvement():
    """Note 16 section 4: D <= z/1000 gives z'' >= 31 beta z/16 and |p''| <= z''/5. Hand
    proof; named sorry (J1/R5)."""
    return sorry("cone_improvement")


@theorem
def critical_shot_exists():
    """Note 16 section 2: a speed with R -> inf, R' -> 0 exists in [0,3/sqrt S] by
    connectedness (J5, IVT). Named sorry."""
    return sorry("critical_shot_exists")


@theorem
def spin_floor_from_hit_floor():
    """Note 16 section 6 part 2: explicit V, T, sigma discharge inner spin >= sigma from
    the hit floor d. Hand proof; named sorry (J1/R7)."""
    return sorry("spin_floor_from_hit_floor")
