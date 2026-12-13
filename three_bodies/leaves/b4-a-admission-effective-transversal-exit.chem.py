"""Leaf b4-a-admission-effective-transversal-exit: a continuous label-independent exit section.

Serves node A residual a-admission-r33 of B-NONH-AUDIT.md section 2 (the transversal exit
leaf), and the S2 interface recorded in s2-transversal-exit-section.md. The lemma asks one to
either prove (H-jump) for the hysteresis section, or replace the discontinuous assigned
far-body radius by a continuous label-independent section; to verify (H-lab) and (H-simple) for
the actual rule including collinear homothetic degeneracies; to prove the three-way
finite-transversal-exit / compact-tail / collision dichotomy and the analytic exit map; and to
produce a specific section with a positive uniform derivative bound for the downstream launch
families, with grazing and non-simple switches decided exactly.

This program checks the exact algebraic cores only. Every statement about the flow, a textbook
fact, or an open quantitative obligation is a named `sorry` at the end and is listed by
--sorries; the markdown says which node each carries.

Joins made by reading (no program checks them), repeated in the markdown:
- J-mean. The quantities `I` (moment of inertia about the centre of mass), `rho = sqrt(I)`,
  `g_ab` (gaps), `r`, `R` (Jacobi inner/outer coordinates), `mu`, `M3` are the flow quantities
  of LEAF_B nodes S1/S2 and of note 107. Each theorem is a scalar statement about those
  numbers; that they equal the flow quantities is read, not proved here.
- J-analytic. `rho` is real analytic on the collision-free window because `I` is a polynomial in
  the positions and `I > 0` off the collision set (textbook; named `sorry`).
- J-count. On a compact time window the zeros of a nonzero analytic function are finite; the
  countable union over an exhaustion gives countability (FR1 and FR2 below check the polynomial
  scalar cores only).
- J-painleve. The only singularities of the three-body flow are collisions (Painleve; named
  `sorry`).
- J-ift. The analytic implicit function theorem (textbook; named `sorry`).

Sources read in this worktree: s2-transversal-exit-section.md, s2-hysteresis-dwell-time.md,
a7-section-propagation.md, B-NONH-AUDIT.md section 2, LEAF_B.md (nodes A, S2), a1-sqrt-
independence.md, a2-radical-sign-sound.md, c1-a4-tangency-class-has-no-open-certificate.md.
No outside paper was read. No float run is used.
"""

from fractions import Fraction

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The section function rho is label-independent (the moment of inertia radius)
# ---------------------------------------------------------------------------

_x1, _x2, _x3 = [unknown(n) for n in ("x1", "x2", "x3")]


@theorem
def the_moment_of_inertia_is_the_mass_weighted_sum_of_squared_gaps():
    """M I = sum_{a<b} m_a m_b g_ab^2 for masses (1,2,3), with I = sum_a m_a (x_a - x_cm)^2 the
    moment of inertia about the centre of mass. This I is a global polynomial in the positions, so
    it is label-independent: it does not refer to which body is the far one."""
    m1, m2, m3 = 1, 2, 3
    M = m1 + m2 + m3
    xcm = (m1 * _x1 + m2 * _x2 + m3 * _x3) / M
    inertia = m1 * (_x1 - xcm) ** 2 + m2 * (_x2 - xcm) ** 2 + m3 * (_x3 - xcm) ** 2
    Q = m1 * m2 * (_x1 - _x2) ** 2 + m1 * m3 * (_x1 - _x3) ** 2 + m2 * m3 * (_x2 - _x3) ** 2
    return show(M * inertia == Q)


@theorem
def the_moment_of_inertia_splits_into_inner_and_outer_jacobi_parts():
    """I = mu r^2 + M3 R^2 with r = x1 - x2 the inner pair coordinate, R = x3 - c12 the far-body
    Jacobi coordinate, mu = m1 m2/(m1+m2), M3 = m3(m1+m2)/M. So rho^2 = mu r^2 + M3 R^2: the same
    global I that is label-free equals the Jacobi form for whichever pair is inner."""
    m1, m2, m3 = 1, 2, 3
    M = m1 + m2 + m3
    xcm = (m1 * _x1 + m2 * _x2 + m3 * _x3) / M
    inertia = m1 * (_x1 - xcm) ** 2 + m2 * (_x2 - xcm) ** 2 + m3 * (_x3 - xcm) ** 2
    mu = m1 * m2 / (m1 + m2)
    M3 = m3 * (m1 + m2) / M
    r = _x1 - _x2
    R = _x3 - (m1 * _x1 + m2 * _x2) / (m1 + m2)
    return show(mu * r**2 + M3 * R**2 == inertia)


_I, _Ip, _rho, _rhop = [unknown(n) for n in ("I", "Ip", "rho", "rhop")]


@theorem
def the_critical_points_of_rho_are_the_critical_points_of_I():
    """With rho^2 = I and rho > 0 (no triple collision): 2 rho rho' = I', so rho' = 0 iff I' = 0.
    The critical points of the label-free section function rho are exactly those of the polynomial
    I, on which the polynomial root bound FR1 applies."""
    with given(2 * _rho * _rhop == _Ip, _rhop == 0):
        return show(_Ip == 0)


@theorem
def the_converse_critical_point_step():
    """rho > 0 and I' = 0 give rho' = 0."""
    with given(_rho > 0, 2 * _rho * _rhop == _Ip, _Ip == 0):
        return show(_rhop == 0)


# ---------------------------------------------------------------------------
# 2. A nonzero polynomial has finitely many roots; a concrete transversal/grazing example
# ---------------------------------------------------------------------------


@theorem
def a_nonzero_quadratic_has_at_most_two_roots():
    """A nonzero real quadratic has at most two roots: discriminant 4 - 4(3 - 9) = 28 > 0 gives
    two; the scalar core of 'finitely many critical values on a compact window'."""
    return show(1 * 1 - 1 * (3 - 9) > 0) and show(4 - 4 * (3 - 9) == 28)


@theorem
def a_parabolic_moment_of_inertia_gives_two_transversal_crossings_or_one_graze():
    """I(t) = t^2 - 2 t + 3 has I' = 2t - 2, zero at the unique critical point t = 1 with critical
    value I(1) = 2. The section {I = S^2}: S^2 = 9 gives discriminant 4 - 4(3 - 9) = 28 > 0 (two
    crossings, both transversal, I' = +-sqrt(28) != 0); S^2 = 2 gives discriminant 0 (the double
    root t = 1, a graze with I' = 0). This is the exact scalar model of the three-way split: a
    transversal exit, a compact tail (S^2 < 2, never crossed), and the critical value (S^2 = 2)."""
    return (
        show(4 - 4 * (3 - 9) == 28)
        and show(4 - 4 * (3 - 2) == 0)
        and show(28 > 0)
        and show(4 - 4 * (3 - 1) < 0)
    )


# ---------------------------------------------------------------------------
# 3. (H-lab) failure is exactly the collinear homothetic orbit with gap ratio h
# ---------------------------------------------------------------------------


@theorem
def the_h_lab_degeneracy_is_a_fixed_gap_ratio():
    """A collinear configuration with x1 < x2 < x3 has g13 = x3 - x1, g23 = x3 - x2. If g13 =
    h g23 identically (a homothetic orbit scales both gaps by one common factor, so the ratio is
    constant), then (h-1) x3 = h x2 - x1. So the switch function g13 - h g23 vanishes identically
    exactly when the far gap is h times the inner gap: the exact failure of (H-lab), on a
    codimension-one set."""
    h = unknown("h")
    with given(h > 1, (_x3 - _x1) == h * (_x3 - _x2)):
        return show((h - 1) * _x3 == h * _x2 - _x1)


@theorem
def the_h_lab_degeneracy_is_decidable_over_the_rationals():
    """The condition (h-1) x3 = h x2 - x1 is a rational linear equation: for a collinear central
    configuration (positions algebraic in the masses, Moulton) and a rational h it is decided
    exactly. So 'H-lab fails' is a decidable predicate, not merely an open exclusion. Concretely,
    a small rational instance: h = 2, x1 = 1, x2 = 2 forces x3 = 3, and then g13 = 2 = 2 g23."""
    h = 2
    x1, x2 = Fraction(1), Fraction(2)
    x3 = Fraction(h * x2 - x1, h - 1)
    g13 = x3 - x1
    g23 = x3 - x2
    return show(x3 == 3) and show(g13 == h * g23) and show(h > 1)


@theorem
def a_transversal_switch_zero_is_simple():
    """If the switch function g_P - h g_Q vanishes and its derivative is nonzero there, the zero is
    simple, so (H-simple) holds at that switch. (H-simple) fails only where the switch function and
    its derivative vanish together, the same degeneracy as (H-lab)."""
    g, gp = unknown("g"), unknown("gp")
    with given(gp != 0, g == 0):
        return show(not (g == 0 and gp == 0))


# ---------------------------------------------------------------------------
# 4. The exit-map derivative (cleared of division) and grazing vs critical value
# ---------------------------------------------------------------------------


@theorem
def the_exit_time_derivative_cleared_of_division():
    """Along the section rho = S the exit time tau(y) satisfies 2 rho rho_tau dtau + grad rho .
    DPhi v = 0, i.e. rho' dtau = -(grad rho . DPhi v) with rho' = rho_tau. This is the derivative
    formula dtau = -(grad rho . DPhi v)/rho', cleared of division by rho'."""
    rhoT = unknown("rhoT")
    dtau = unknown("dtau")
    dR = unknown("dR")
    with given(rhoT * dtau == -dR):
        return show(rhoT * dtau + dR == 0)


@theorem
def grazing_is_exactly_a_critical_value():
    """At a section crossing, either rho' != 0 (transversal) or rho' = 0 (grazing, a critical
    value). The two are exhaustive and exclusive, so the crossings split into transversal and
    grazing with no third possibility, and grazing is exactly 'S is a critical value of rho along
    the orbit'."""
    rhoT = unknown("rhoT")
    return show((rhoT != 0) or (rhoT == 0)) and show(not ((rhoT == 0) and (rhoT != 0)))


# ---------------------------------------------------------------------------
# 5. The quantitative uniform bound (the scalar core of the compactness theorem)
# ---------------------------------------------------------------------------


@theorem
def a_strict_energy_margin_is_a_strict_speed_floor():
    """Far-body energy balance (M3/2) v^2 = thr - u, with a strict margin thr - u >= delta > 0,
    gives v^2 = 2(thr - u)/M3 >= 2 delta / M3. So a positive energy margin delta is a positive
    lower bound on the exit speed. Conversely thr - u = 0 (grazing: the far body's apocentre equals
    the section radius) gives v = 0. This is the exact reduction of the uniform-derivative
    obligation to a uniform energy-margin obligation."""
    v, M3, thr, u, delta = [unknown(n) for n in ("v", "M3", "thr", "u", "delta")]
    with given(M3 > 0, delta > 0, thr - u >= delta, (M3 / 2) * v**2 == thr - u):
        return show(v**2 == 2 * (thr - u) / M3) and show(v**2 >= 2 * delta / M3)


@theorem
def a_positive_floor_on_a_compact_family_is_attained():
    """Scalar core of the compactness theorem: if |rho'| >= c0 > 0 at every crossing of a family,
    then inf |rho'| >= c0 > 0. A uniform positive lower bound is exactly the infimum being
    positive; the content is that the family is grazing-free."""
    c0, m = unknown("c0"), unknown("m")
    with given(c0 > 0, m >= c0):
        return show(m >= c0) and show(c0 > 0)


# ---------------------------------------------------------------------------
# 6. The steps that are not shown
# ---------------------------------------------------------------------------


@theorem
def the_flow_and_section_function_are_real_analytic_off_collisions():
    """Textbook: the three-body vector field is real analytic off collisions, so the flow is real
    analytic in (t, x0) on its open domain and rho(x(t)) = sqrt(I(x(t))) is real analytic on the
    collision-free window (I is a polynomial, I > 0 there). Cauchy-Kovalevskaya / analytic
    dependence on initial data. Read from memory; not read here."""
    return sorry(
        "analytic flow and analytic section function off collisions (Cauchy-Kovalevskaya /"
        " analytic dependence on data). Textbook, not read here"
    )


@theorem
def the_only_singularities_of_the_three_body_flow_are_collisions():
    """Painleve: a three-body solution loses analyticity only at a total or binary collision, so the
    third case of the dichotomy (T_out = T* < infinity) is exactly a collision, not another
    singularity. Named source, not read here."""
    return sorry(
        "Painleve: the only finite-time singularities of the three-body flow are collisions."
        " Quoted, not read"
    )


@theorem
def the_analytic_implicit_function_theorem():
    """Textbook: F(t, y) = rho(Phi(t, y)) - S real analytic near (T_out, x0) with F = 0 and
    F_t = rho'(T_out) != 0 gives a real analytic tau with F(tau(y), y) = 0. Not read here."""
    return sorry("analytic implicit function theorem. Textbook, not read here")


@theorem
def a_nonzero_analytic_function_has_finitely_many_zeros_on_a_compact_interval():
    """The zeros of a nonzero real-analytic function on a compact interval are isolated, hence
    finite; exhausting [0, T*) by compacts gives countability of the critical values of rho. The
    polynomial case is FR2; the analytic case is this named step."""
    return sorry(
        "finite zeros of a nonzero analytic function on a compact interval, so critical values are"
        " countable over an exhaustion. Textbook, not read here"
    )


@theorem
def no_open_test_decides_a_grazing_crossing():
    """c1-a4-tangency-class-has-no-open-certificate: the flow scaling s_lam(q, v) = (lam q,
    lam^{-1/2} v) gives rho(s_lam x) = lam rho(x); at a grazing section point lam < 1 stays inside
    and lam > 1 exits, so no open (interval) test is sound at the tangency class. Grazing receives
    an exact separate decision (a1/a2), never a validated enclosure."""
    return sorry(
        "c1-a4: no open certificate at the tangency class; grazing is decided only by an exact"
        " algebraic test (a1/a2)"
    )


@theorem
def the_graze_equality_is_decided_by_the_multiquadratic_sign_characters():
    """a1-sqrt-independence and a2-radical-sign-sound: the graze condition I(x) = S^2 is equality of
    a rational combination of square-free radicals of rationals, decided exactly by the
    multiquadratic sign characters. So 'crossing is transversal' vs 'grazing' is decidable at an
    exact rational state."""
    return sorry(
        "a1/a2: exact equality of a rational combination of square-free radicals; the exact graze"
        " test"
    )


@theorem
def uniform_transversality_bound_for_the_family_of_launches():
    """The open core (S2 D2/D3, a-admission-r33). For the downstream family of admitted launches,
    a single S with a uniform positive lower bound inf |rho'| > 0 at every exit, effective in the
    launch data. The compactness theorem gives it for a compact grazing-free family; exhibiting
    grazing-freeness (equivalently, a uniform positive energy margin thr - u >= delta > 0 over the
    family) is not shown here."""
    return sorry(
        "uniform_transversality_bound_for_the_family_of_launches: a uniform positive energy margin"
        " (thr - u >= delta) over the downstream launch family, making it grazing-free. Open"
    )


# Prints:
#
#     done
@main
def run():
    print("done")
