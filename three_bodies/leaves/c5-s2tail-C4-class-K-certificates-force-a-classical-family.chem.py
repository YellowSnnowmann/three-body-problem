"""Leaf c5-s2tail-C4: what a class-K certificate of the infinite compact tail forces.

Second attempt. What the program shows exactly (rational arithmetic, no float):
  * an explicit rational start that has a class-K certificate, has three different masses and no
    symmetry, and lies in a floored, bounded set for all time: an Euler homographic motion with
    masses (19, 38, 230) at positions (0, 1, 3). It refutes the literal wording "no asymmetric
    rational start has a class-K certificate"; the right word is "non-homographic";
  * the Euler quintic is the collinear central-configuration condition (identity checked at enough
    points for its degree), and for masses (1, 2, 3) none of the three quintics has a rational root;
  * the spin facts that reduce the classical families to the homographic ones when L0 != 0.
The conditional theorem (C4 corrected) rests on named sorries: C3* of leaf c5-s2tail-C3 (open, the
task's hypothesis "C3"), and the joins below.

Joins made by reading (no program checks them):
  J1. Liouville + the argument of Theorem R (s2-compact-tail-omega-limit.md, read) and Lemma T of
      leaf C1 (read): cl int A of a compact forward-invariant set is invariant both ways.
  J2. Semialgebraic facts (Bochnak-Coste-Roy, NOT read): dimension of a set = dimension of its
      Zariski closure; empty interior in a 6-manifold gives dimension <= 5; a set of dimension <= 4
      does not disconnect a ball; closure, interior, frontier are semialgebraic.
  J3. No component of the fibre is compact off collisions (Theorem 2 step 6 of
      s2-tail-sufficient-invariant.md, read; it rests on that leaf's own joins).
  J4. Step Z (leaf C3 section 2, read; hand proof repeated in the .md): the Zariski closure of a
      forward-invariant set is invariant both ways, and so is each irreducible component.
  J5. Kepler: a homographic motion with E0 < 0, L0 != 0 is z(t) c with z on a Kepler ellipse
      (classical, not read); with e < 0 the radius stays between the two roots of the apsis
      quadratic (hand, two lines in the .md; the identity under it is checked here).
  J6. An equilateral triangle has no rational vertices (hand, two lines in the .md).
  J7. Homographic, collinear and mirror families are invariant both ways (uniqueness; leaf C5
      Lemma 2, read).
Sources: Moeckel 2025, Bruns, Herman: only as quoted in leaves C2, C3, C5. Nothing rests on them.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------- exact helpers (complex numbers as pairs of fractions) ----------


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a):
    return (a[0], -a[1])


def cabs2(a):
    return a[0] * a[0] + a[1] * a[1]


def cscale(k, a):
    return (k * a[0], k * a[1])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def exact_sqrt(r):
    """Square root of a non-negative fraction if it is a fraction, else None."""
    from math import isqrt

    n, d = r.numerator, r.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


MASSES = (Q(19), Q(38), Q(230))
LINE = (Q(0), Q(1), Q(3))
LAMBDA = Q(451, 18)
PAIRS = ((0, 1), (0, 2), (1, 2))


def centred(c, m):
    cm = sum((mi * ci for mi, ci in zip(m, c)), Q(0)) / sum(m, Q(0))
    return [ci - cm for ci in c]


def accelerations(q, m):
    """Newton, G = 1, with exact distances (q in the plane, distances must be rational)."""
    out = []
    for a in range(3):
        ax = ay = Q(0)
        for b in range(3):
            if a == b:
                continue
            dx, dy = q[b][0] - q[a][0], q[b][1] - q[a][1]
            r = exact_sqrt(dx * dx + dy * dy)
            ax += m[b] * dx / r**3
            ay += m[b] * dy / r**3
        out.append((ax, ay))
    return out


def euler_quintic(m1, m2, m3):
    """Coefficients, top degree first: bodies at 0, 1, 1 + x with masses m1, m2, m3."""
    return [
        m1 + m2,
        3 * m1 + 2 * m2,
        3 * m1 + m2,
        -(m2 + 3 * m3),
        -(2 * m2 + 3 * m3),
        -(m2 + m3),
    ]


def peval(coeffs, x):
    v = Q(0)
    for c in coeffs:
        v = v * x + c
    return v


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def start_state():
    """z = 1, w = 5 i: q_a = z c_a, v_a = w c_a, rho_ab = 1 / |c_a - c_b|."""
    c = centred(LINE, MASSES)
    z, w = (Q(1), Q(0)), (Q(0), Q(5))
    q = [cscale(ci, z) for ci in c]
    v = [cscale(ci, w) for ci in c]
    return c, z, w, q, v


def energy_spin_I_U(q, v, m):
    T = sum((m[a] * cabs2(v[a]) / 2 for a in range(3)), Q(0))
    U = Q(0)
    for a, b in PAIRS:
        U += m[a] * m[b] / exact_sqrt(cabs2((q[a][0] - q[b][0], q[a][1] - q[b][1])))
    L = sum((m[a] * cross(q[a], v[a]) for a in range(3)), Q(0))
    return T - U, L, U


# ---------- exact checks ----------


@theorem
def the_euler_quintic_is_the_collinear_central_configuration_condition():
    """Bodies at 0, 1, 1 + x. CC holds iff the points (c_i, a_i) are collinear (then the slope is
    -U/I < 0 by Newton's third law and Euler's relation, hand). D(x) = (a2 - a1)(1 + x) - (a3 - a1),
    times x^2 (1 + x)^2, is a polynomial of degree <= 5 in x and linear in the masses (hand). Check
    it equals minus the quintic for the three unit mass vectors at 7 values of x: that proves the
    identity."""
    for ms in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
        m1, m2, m3 = ms
        for x in (Q(1, 2), Q(1), Q(2), Q(3), Q(5, 3), Q(7), Q(11, 4)):
            a1 = m2 + m3 / (1 + x) ** 2
            a2 = -m1 + m3 / x**2
            a3 = -m1 / (1 + x) ** 2 - m2 / x**2
            D = ((a2 - a1) * (1 + x) - (a3 - a1)) * x**2 * (1 + x) ** 2
            if D != -peval(euler_quintic(m1, m2, m3), x):
                return False
    return True


@theorem
def masses_19_38_230_make_0_1_3_a_central_configuration():
    """Accelerations a_i = -lambda (c_i - cm) with lambda = 451/18, and lambda = U/I. Also the
    quintic vanishes at x = 2."""
    c = centred(LINE, MASSES)
    q = [(ci, Q(0)) for ci in c]
    acc = accelerations(q, MASSES)
    I = sum((mi * ci * ci for mi, ci in zip(MASSES, c)), Q(0))
    U = sum((MASSES[a] * MASSES[b] / abs(LINE[a] - LINE[b]) for a, b in PAIRS), Q(0))
    ok = all(acc[i] == (-LAMBDA * c[i], Q(0)) for i in range(3))
    return ok and LAMBDA == U / I and peval(euler_quintic(*MASSES), Q(2)) == 0


@theorem
def a_scaled_and_turned_central_configuration_feels_the_kepler_force():
    """q_a = z c_a gives Newton accelerations -lambda z / |z|^3 c_a, at z = 1, 3 + 4i, (5 - 12i)/13.
    So q = z(t) c solves Newton iff z'' = -lambda z / |z|^3 (homographic reduction)."""
    c = centred(LINE, MASSES)
    for z in ((Q(1), Q(0)), (Q(3), Q(4)), (Q(5, 13), Q(-12, 13))):
        q = [cscale(ci, z) for ci in c]
        acc = accelerations(q, MASSES)
        r = exact_sqrt(cabs2(z))
        for i in range(3):
            if acc[i] != cscale(-LAMBDA * c[i] / r**3, z):
                return False
    return True


@theorem
def kepler_energy_and_spin_are_kept_whatever_the_value_of_s():
    """Extended Kepler field z' = w, w' = -lambda s^3 z, s' = -s^3 Re(conj(z) w).
    e = |w|^2/2 - lambda s, l = Im(conj(z) w). By hand: de/dt = -lambda s^3 Re(conj(w) z) +
    lambda s^3 Re(conj(z) w) = 0 and dl/dt = Im(conj(w) w) + Im(-lambda s^3 |z|^2) = 0. Here the
    two derivatives are evaluated exactly at sample points (a check of the algebra, not a proof)."""
    for z, w, s in (
        ((Q(1), Q(2)), (Q(-3), Q(1, 2)), Q(7, 5)),
        ((Q(2, 3), Q(-1)), (Q(5), Q(4)), Q(-2)),
        ((Q(0), Q(1)), (Q(1), Q(0)), Q(1, 9)),
    ):
        wdot = cscale(-LAMBDA * s**3, z)
        sdot = -(s**3) * cmul(cconj(z), w)[0]
        de = cmul(cconj(w), wdot)[0] - LAMBDA * sdot
        dl = cmul(cconj(w), w)[1] + cmul(cconj(z), wdot)[1]
        if de != 0 or dl != 0:
            return False
    return True


@theorem
def the_example_start_is_bound_spinning_floored_and_bounded():
    """Start z = 1, w = 5i. Kepler e = 25/2 - 451/18 < 0, l = 5. E0 = I e < 0, L0 = I l != 0.
    Apsis quadratic e r^2 + lambda r - l^2/2 has roots 1 and 225/226. Lagrange's identity
    |z|^2 |w|^2 = Re(conj z w)^2 + Im(conj z w)^2 gives e r^2 + lambda r - l^2/2 = (r r')^2/2 >= 0
    along the orbit, so 225/226 <= r <= 1 for all time (hand, J5). Distances are r |c_a - c_b|
    with |c_a - c_b| in {1, 2, 3}: every gap >= 225/226 and the diameter <= 3, for all time."""
    c, z, w, q, v = start_state()
    E0, L0, U = energy_spin_I_U(q, v, MASSES)
    I = sum((mi * ci * ci for mi, ci in zip(MASSES, c)), Q(0))
    e = cabs2(w) / 2 - LAMBDA / exact_sqrt(cabs2(z))
    l = cmul(cconj(z), w)[1]
    roots_ok = all(e * r * r + LAMBDA * r - l * l / 2 == 0 for r in (Q(1), Q(225, 226)))
    lag = all(
        cabs2(zz) * cabs2(ww) == cmul(cconj(zz), ww)[0] ** 2 + cmul(cconj(zz), ww)[1] ** 2
        for zz, ww in (((Q(2), Q(-3)), (Q(1, 2), Q(5))), ((Q(7), Q(1)), (Q(-4), Q(9, 2))))
    )
    seps = sorted(abs(LINE[a] - LINE[b]) for a, b in PAIRS)
    return (
        e < 0
        and E0 == I * e
        and E0 < 0
        and L0 == I * l
        and L0 != 0
        and roots_ok
        and lag
        and seps == [1, 2, 3]
        and Q(225, 226) * seps[0] == Q(225, 226)
        and 1 * seps[-1] == 3
    )


@theorem
def the_example_start_has_no_symmetry_and_is_off_the_mirror_families():
    """Masses pairwise different: no permutation of bodies is a symmetry, so only an isometry fixing
    the three collinear points could fix the state: the identity or the reflection in the line. The
    reflection flips L and L0 != 0. Velocities are not along the line, so the state is not in the
    collinear family; masses differ, so it is in no mirror-isosceles family. It is homographic."""
    c, z, w, q, v = start_state()
    E0, L0, U = energy_spin_I_U(q, v, MASSES)
    distinct = len(set(MASSES)) == 3
    not_along_line = any(cross(q[a], v[a]) != 0 for a in range(3))
    reflect = lambda p: (p[0], -p[1])
    Lr = sum((MASSES[a] * cross(reflect(q[a]), reflect(v[a])) for a in range(3)), Q(0))
    return distinct and not_along_line and Lr == -L0 and L0 != 0


@theorem
def the_certificate_equations_hold_exactly_at_the_start():
    """A = {q_a = z c_a, v_a = w c_a, rho_ab = s / |c_a - c_b|, s^2 |z|^2 = 1, s > 0,
    |w|^2/2 - lambda s = e0, Im(conj z w) = l0}: polynomial equations and one sign, rational
    coefficients. At the start every equation holds exactly (exact-mode membership, T = 0)."""
    c, z, w, q, v = start_state()
    s = Q(1)
    rho = {(a, b): 1 / exact_sqrt(cabs2((q[a][0] - q[b][0], q[a][1] - q[b][1]))) for a, b in PAIRS}
    e0 = Q(25, 2) - LAMBDA
    ok = all(q[a] == cscale(c[a], z) and v[a] == cscale(c[a], w) for a in range(3))
    ok &= all(rho[(a, b)] == s / abs(c[a] - c[b]) for a, b in PAIRS)
    ok &= s * s * cabs2(z) == 1 and s > 0
    ok &= cabs2(w) / 2 - LAMBDA * s == e0 and cmul(cconj(z), w)[1] == 5
    ok &= all(x == Q(x.numerator, x.denominator) for p in q + v for x in p)
    return ok


@theorem
def masses_1_2_3_have_no_rational_euler_configuration():
    """For each of the three orders (which body is in the middle), the Euler quintic with integer
    coefficients has no positive rational root (rational root test, all candidates p/q with p | a0,
    q | a5). So for masses (1, 2, 3) no rational collinear central configuration exists."""
    m = (1, 2, 3)
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in euler_quintic(*(Q(m[i]) for i in order))]
        for p in divisors(co[-1]):
            for qq in divisors(co[0]):
                if peval(co, Q(p, qq)) == 0:
                    return False
    return True


@theorem
def a_reflection_flips_spin_so_mirror_and_collinear_sets_carry_none():
    """L(sigma z) = -L(z) for the reflection sigma(x, y) = (x, -y) on positions and velocities."""
    m = (Q(2), Q(3), Q(5, 2))
    q = [(Q(1), Q(2)), (Q(-3), Q(1, 2)), (Q(5, 3), Q(-7))]
    v = [(Q(2), Q(-1)), (Q(1, 2), Q(4)), (Q(-3), Q(3, 5))]
    refl = lambda p: (p[0], -p[1])
    L = sum((m[a] * cross(q[a], v[a]) for a in range(3)), Q(0))
    Ls = sum((m[a] * cross(refl(q[a]), refl(v[a])) for a in range(3)), Q(0))
    return L == -Ls and L != 0


@theorem
def the_half_turn_with_swap_fixed_set_is_euler_homographic():
    """Masses (m, m, m3), fixed set q3 = 0, q2 = -q1. Body 3 feels no force and body 1 feels
    -(m/4 + m3) q1 / |q1|^3: a Kepler problem, i.e. the symmetric Euler homographic motion. So this
    symmetric family is not a new family (corrects the first attempt)."""
    m, m3 = Q(3), Q(7)
    for q1 in ((Q(3), Q(4)), (Q(-5), Q(12)), (Q(1), Q(0))):
        q = [q1, (-q1[0], -q1[1]), (Q(0), Q(0))]
        acc = accelerations(q, (m, m, m3))
        r = exact_sqrt(cabs2(q1))
        if acc[2] != (Q(0), Q(0)) or acc[0] != cscale(-(m / 4 + m3) / r**3, q1):
            return False
    return True


# ---------- joins and the open hypothesis ----------


@theorem
def J1_the_regular_part_of_a_certificate_is_invariant_both_ways():
    return sorry(
        "Liouville + Theorem R argument (s2-compact-tail-omega-limit, read) / Lemma T of leaf C1 "
        "(read): A' = cl int A of a compact forward-invariant A is invariant both ways."
    )


@theorem
def J2_semialgebraic_dimension_facts():
    return sorry(
        "Bochnak-Coste-Roy, not read: dim = dim of Zariski closure; empty interior gives dim <= 5; "
        "dim <= 4 does not disconnect a ball; frontier, closure, interior semialgebraic."
    )


@theorem
def J3_no_component_of_the_fibre_is_compact_off_collisions():
    return sorry("Theorem 2 step 6 of s2-tail-sufficient-invariant (read there, its joins J2-J5).")


@theorem
def J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant():
    return sorry(
        "hand proof in .md section 3 (one-sided derivative, Hilbert basis, linear ODE; leaf C3 "
        "section 2); each irreducible component is invariant."
    )


@theorem
def J5_bound_homographic_motion_with_spin_is_a_kepler_ellipse():
    return sorry(
        "classical (not read): with E0 < 0, L0 != 0 the scale z(t) runs on a Kepler ellipse and the "
        "radius stays between the apsis roots; the homographic set of one CC on the fibre is compact."
    )


@theorem
def J6_an_equilateral_triangle_has_no_rational_vertices():
    return sorry("hand proof in .md section 5: shoelace area rational, area^2 = 3 s^4 / 16, s^2 rational.")


@theorem
def J7_the_families_are_invariant_both_ways():
    return sorry("uniqueness of solutions (leaf C5 Lemma 2, read).")


@theorem
def C3_star_invariant_subvarieties_of_the_fibre_lie_in_the_classical_families():
    return sorry(
        "OPEN. Statement C3* of leaf c5-s2tail-C3 (the task's hypothesis 'C3'). It contains the "
        "unequal-mass partially rigid problem (Moeckel 2025, abstract only)."
    )


# ---------- the corrected lemma ----------


@theorem
def no_fat_certificate_under_C3_star():
    """CK-fat: a class-K set A has empty interior. A' = cl int A invariant both ways (J1). If A' is
    nonempty: empty frontier contradicts J3; nonempty frontier has dim 5 (J2), its Zariski closure
    has an invariant component (J4) of dim 5 meeting it in dim 5, not inside the families (dim <= 4,
    for L0 != 0 dim 2), contradicting C3*."""
    return (
        J1_the_regular_part_of_a_certificate_is_invariant_both_ways()
        and J2_semialgebraic_dimension_facts()
        and J3_no_component_of_the_fibre_is_compact_off_collisions()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and C3_star_invariant_subvarieties_of_the_fibre_lie_in_the_classical_families()
    )


@theorem
def thin_certificates_lie_in_the_homographic_set_under_C3_star():
    """CK-thin: A of dim <= 5 (J2), forward invariant; its Zariski closure is invariant (J4) of
    dim <= 5; C3* puts each component in the families; for L0 != 0 only the homographic one meets
    the fibre (reflections flip spin; the half turn with swap is Euler homographic)."""
    return (
        J2_semialgebraic_dimension_facts()
        and J4_step_Z_zariski_closure_of_a_forward_invariant_set_is_invariant()
        and C3_star_invariant_subvarieties_of_the_fibre_lie_in_the_classical_families()
        and a_reflection_flips_spin_so_mirror_and_collinear_sets_carry_none()
        and the_half_turn_with_swap_fixed_set_is_euler_homographic()
    )


@theorem
def C4_corrected_a_class_K_certificate_forces_a_homographic_start():
    """L0 != 0, E0 < 0, regular fibre. If (A, T) is a class-K certificate for x0, then A lies in the
    homographic set, so phi_T(x0) is homographic and so is x0 itself (J7). Conditional on C3*."""
    return (
        no_fat_certificate_under_C3_star()
        and thin_certificates_lie_in_the_homographic_set_under_C3_star()
        and J7_the_families_are_invariant_both_ways()
    )


@theorem
def every_bound_spinning_homographic_start_has_a_class_K_certificate():
    """Converse, no open input: the homographic set of the CC of x0 on its fibre is compact,
    invariant, semialgebraic, inside a floor (J5); the example shows the exact membership test."""
    return (
        J5_bound_homographic_motion_with_spin_is_a_kepler_ellipse()
        and a_scaled_and_turned_central_configuration_feels_the_kepler_force()
        and kepler_energy_and_spin_are_kept_whatever_the_value_of_s()
    )


@theorem
def the_literal_wording_fails_an_asymmetric_rational_start_has_a_certificate():
    """Masses (19, 38, 230), positions (0, 1, 3), z = 1, w = 5i: rational, no symmetry, floored by
    225/226 with diameter <= 3 for all time, and certified in exact mode with T = 0."""
    return (
        the_euler_quintic_is_the_collinear_central_configuration_condition()
        and masses_19_38_230_make_0_1_3_a_central_configuration()
        and a_scaled_and_turned_central_configuration_feels_the_kepler_force()
        and kepler_energy_and_spin_are_kept_whatever_the_value_of_s()
        and the_example_start_is_bound_spinning_floored_and_bounded()
        and the_example_start_has_no_symmetry_and_is_off_the_mirror_families()
        and the_certificate_equations_hold_exactly_at_the_start()
        and J5_bound_homographic_motion_with_spin_is_a_kepler_ellipse()
    )


@theorem
def under_C3_star_masses_1_2_3_admit_no_certified_rational_start_with_spin():
    """Rational homographic states are Euler with a rational ratio (Lagrange needs an equilateral
    triangle, J6). For masses (1, 2, 3) there is none, so by C4 corrected no rational start with
    L0 != 0 has a class-K certificate at all."""
    return (
        C4_corrected_a_class_K_certificate_forces_a_homographic_start()
        and J6_an_equilateral_triangle_has_no_rational_vertices()
        and the_euler_quintic_is_the_collinear_central_configuration_condition()
        and masses_1_2_3_have_no_rational_euler_configuration()
    )
