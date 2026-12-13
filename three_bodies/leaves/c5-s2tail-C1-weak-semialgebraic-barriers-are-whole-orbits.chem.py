"""Leaf c5-s2tail-C1: weak semialgebraic barriers with interior are whole orbits.

Status: proved conditionally. The task statement (A with non-empty interior is invariant both ways)
is FALSE for polynomial Hamiltonian flows in general (Duffing toy, part 1, exact). For the planar
three-body flow it follows from the open classification C3* of leaf c5-s2tail-C3, through the
no-trap statement N (parts 2 and 3). See the .md for the hand proofs.

What this program checks exactly (rational numbers, no float):
  1. Duffing toy: X H = 0 as a polynomial identity; a rational point on the separatrix where the
     flow enters the trap S; the well A' is compact, invariant, with interior, and misses S.
  2. The collinear and the mirror-isosceles families have spin L = 0; a mirror flips L.
  3. In the collinear family the outer gap r13 has r13'' = -(m1+m3)/r13^2 - m2/r12^2 - m2/r23^2;
     in the mirror-isosceles family the half gap a has a'' = -m/(4 a^2) - m3 a / r13^3.
     Checked against Newton's forces at exact states, masses 2, 3, 5 (and 2, 2, 5).
  4. The point-mirror family (x1 = -x2, x3 = 0, m1 = m2) is a Kepler problem (Euler homographic).

Joins by reading (no program checks them; named sorries below):
  J1. Liouville: the flow keeps a volume on a regular level, positive on open sets. Textbook.
  J2. Semialgebraic facts (frontier, closure of interior, dimension, codim 2 does not separate,
      dim of Zariski closure). Bochnak-Coste-Roy, NOT read.
  J3. Theorem 2 step 6 of s2-tail-sufficient-invariant.md: no compact component. Read there.
  J5. C3* of leaf c5-s2tail-C3: every proper irreducible invariant algebraic subvariety of the
      fibre lies in collinear U isosceles U homographic. OPEN.
  J6. Solutions of a polynomial ODE are real-analytic in t. Textbook.
  J7. Homographic orbits with E < 0, L != 0 are Kepler ellipses, hence periodic. Classical.
Hand steps of the toy (sign of p on the lower branch, uniqueness at the saddle) are in the .md.
"""

from fractions import Fraction as Q

from chemlean import *

# ------------------------------------------------------------------ tiny polynomials in (q, p)
# A polynomial is a dict {(i, j): coefficient} for q^i p^j.


def padd(a, b):
    out = dict(a)
    for k, c in b.items():
        out[k] = out.get(k, Q(0)) + c
    return {k: c for k, c in out.items() if c != 0}


def pmul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, Q(0)) + c * d
    return {k: c for k, c in out.items() if c != 0}


def dq(a):
    return {(i - 1, j): c * i for (i, j), c in a.items() if i > 0}


def dp(a):
    return {(i, j - 1): c * j for (i, j), c in a.items() if j > 0}


def ev(a, q, p):
    return sum((c * q**i * p**j for (i, j), c in a.items()), Q(0))


# Duffing double well: H = p^2/2 - q^2/2 + q^4/4, field X = (q', p') = (p, q - q^3).
H = {(0, 2): Q(1, 2), (2, 0): Q(-1, 2), (4, 0): Q(1, 4)}
XQ = {(0, 1): Q(1)}
XP = {(1, 0): Q(1), (3, 0): Q(-1)}


def lie(f):
    return padd(pmul(XQ, dq(f)), pmul(XP, dp(f)))


@theorem
def duffing_energy_is_kept():
    """X H = 0 as a polynomial identity: the toy flow is Hamiltonian, so it keeps area."""
    return lie(H) == {}


@theorem
def duffing_trap_enters_at_a_rational_point():
    """S = {H = 0, 0 <= q <= 4/3, p <= 0}. Its end point (4/3, -4/9) is on the separatrix, and
    there q' = p < 0: the flow enters S forward and leaves it backward. On the lower branch,
    p^2 = q^2 (1 - q^2/2) and 1 - q^2/2 >= 1 - (4/3)^2/2 = 1/9 > 0 for 0 < q <= 4/3, so p never
    reaches 0 there (the sign argument is a hand step)."""
    q0, p0 = Q(4, 3), Q(-4, 9)
    on_separatrix = ev(H, q0, p0) == 0
    enters = ev(XQ, q0, p0) < 0
    branch_floor = 1 - q0 * q0 / 2 == Q(1, 9)
    saddle_is_fixed = ev(XQ, Q(0), Q(0)) == 0 and ev(XP, Q(0), Q(0)) == 0
    return on_separatrix and enters and branch_floor > 0 and saddle_is_fixed


@theorem
def duffing_well_is_a_full_dimensional_invariant_set_missing_the_trap():
    """A' = {H <= -1/8, q >= 0}. On q = 0, H = p^2/2 >= 0 > -1/8, so A' never meets q = 0 and is
    a whole component of {H <= -1/8}: compact (H is coercive), invariant both ways. The centre
    (1, 0) has H = -1/4 < -1/8, so A' has interior. S lies on H = 0 > -1/8, so A' and S are apart."""
    on_axis = {k: c for k, c in H.items() if k[0] == 0}
    return (
        on_axis == {(0, 2): Q(1, 2)}
        and ev(H, Q(1), Q(0)) == Q(-1, 4)
        and Q(-1, 4) < Q(-1, 8) < 0
        and ev(XQ, Q(1), Q(0)) == 0
        and ev(XP, Q(1), Q(0)) == 0
    )


@theorem
def the_task_statement_fails_for_a_polynomial_hamiltonian_flow():
    """A = A' U S is compact, semialgebraic, forward invariant, has interior, and is not
    invariant backward. So 'interior + Liouville + semialgebraic' cannot prove the task statement;
    the proof must use a fact about the three-body flow (here: C3*)."""
    return (
        duffing_energy_is_kept()
        and duffing_trap_enters_at_a_rational_point()
        and duffing_well_is_a_full_dimensional_invariant_set_missing_the_trap()
    )


# ------------------------------------------------------------------ three-body exact checks
M3 = (Q(2), Q(3), Q(5))


def accel_1d(xs, ms):
    """Newton accelerations, G = 1, bodies on a line."""
    out = []
    for a in range(3):
        s = Q(0)
        for b in range(3):
            if a != b:
                d = xs[b] - xs[a]
                s += ms[b] * d / abs(d) ** 3
        out.append(s)
    return out


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def spin(qs, vs, ms):
    return sum((ms[a] * cross(qs[a], vs[a]) for a in range(3)), Q(0))


@theorem
def collinear_outer_gap_is_strictly_concave():
    """Bodies in order x1 < x2 < x3 on a line. Then r13'' = -(m1+m3)/r13^2 - m2/r12^2 - m2/r23^2,
    so r13'' <= -(m1+m3)/D^2 < 0 while r13 <= D: no forward orbit of the collinear family stays
    in a compact part of {gmin >= d}. Checked at exact states."""
    ok = True
    for xs in [(Q(-3), Q(1), Q(4)), (Q(-1, 2), Q(1, 3), Q(7, 5)), (Q(0), Q(1, 7), Q(2))]:
        a = accel_1d(xs, M3)
        r12, r13, r23 = xs[1] - xs[0], xs[2] - xs[0], xs[2] - xs[1]
        m1, m2, m3 = M3
        ok &= a[2] - a[0] == -(m1 + m3) / r13**2 - m2 / r12**2 - m2 / r23**2
    return ok


def accel_2d(qs, ms):
    out = []
    for a in range(3):
        sx, sy = Q(0), Q(0)
        for b in range(3):
            if a != b:
                dx, dy = qs[b][0] - qs[a][0], qs[b][1] - qs[a][1]
                r2 = dx * dx + dy * dy
                r = {Q(25): Q(5), Q(36): Q(6), Q(100): Q(10), Q(169): Q(13), Q(9): Q(3), Q(16): Q(4)}
                rr = r[r2]
                sx += ms[b] * dx / rr**3
                sy += ms[b] * dy / rr**3
        out.append((sx, sy))
    return out


@theorem
def mirror_isosceles_half_gap_is_strictly_concave():
    """m1 = m2 = m, axis l = the y-axis, body 1 at (a, b), body 2 at (-a, b), body 3 at (0, c).
    Then a'' = -m/(4 a^2) - m3 a / r13^3 < -m/(4 a^2): a is pulled to the axis by both bodies,
    so no forward orbit of this family stays in a compact part of {gmin >= d}.
    Exact state: a = 3, b - c = 4, so r12 = 6, r13 = r23 = 5."""
    m, m3 = Q(2), Q(5)
    ms = (m, m, m3)
    qs = ((Q(3), Q(4)), (Q(-3), Q(4)), (Q(0), Q(0)))
    acc = accel_2d(qs, ms)
    a = Q(3)
    return acc[0][0] == -m / (4 * a * a) - m3 * a / Q(125) and acc[1][0] == -acc[0][0]


@theorem
def collinear_and_mirror_families_have_no_spin():
    """Collinear with velocities along the line: L = 0. A mirror in a line flips the sign of L,
    so the fixed set of (mirror, swap of the equal masses) has L = 0. Exact states."""
    ms = M3
    e = (Q(3, 5), Q(4, 5))
    xs, ys = (Q(-2), Q(1), Q(3)), (Q(1, 2), Q(-1), Q(2, 7))
    qs = tuple((x * e[0], x * e[1]) for x in xs)
    vs = tuple((y * e[0], y * e[1]) for y in ys)
    collinear = spin(qs, vs, ms) == 0
    mirror = lambda w: (-w[0], w[1])
    qs2 = ((Q(1), Q(2)), (Q(-3), Q(1, 2)), (Q(2, 3), Q(-5)))
    vs2 = ((Q(4), Q(-1)), (Q(1, 3), Q(2)), (Q(-1), Q(7)))
    flips = spin(tuple(map(mirror, qs2)), tuple(map(mirror, vs2)), ms) == -spin(qs2, vs2, ms)
    mm = (Q(2), Q(2), Q(5))
    sym_q = ((Q(3), Q(4)), (Q(-3), Q(4)), (Q(0), Q(-16, 5)))
    sym_v = ((Q(1), Q(2)), (Q(-1), Q(2)), (Q(0), Q(-8, 5)))
    mirror_fixed = spin(sym_q, sym_v, mm) == 0
    return collinear and flips and mirror_fixed


@theorem
def point_mirror_family_is_a_kepler_problem():
    """m1 = m2 = m, x1 = -x2, x3 = 0. Body 3 feels no force; body 1 feels
    -(m/4 + m3) x1 / |x1|^3, a central inverse-square force; body 2 the opposite. So this family is
    invariant and is the symmetric Euler homographic motion. Exact state |x1| = 5."""
    m, m3 = Q(2), Q(5)
    qs = ((Q(3), Q(4)), (Q(-3), Q(-4)), (Q(0), Q(0)))
    r = {Q(25): Q(5), Q(100): Q(10)}

    def acc(a):
        sx, sy = Q(0), Q(0)
        for b in range(3):
            if a != b:
                dx, dy = qs[b][0] - qs[a][0], qs[b][1] - qs[a][1]
                rr = r[dx * dx + dy * dy]
                mb = (m, m, m3)[b]
                sx += mb * dx / rr**3
                sy += mb * dy / rr**3
        return (sx, sy)

    k = -(m / 4 + m3) / Q(125)
    a1, a2, a3 = acc(0), acc(1), acc(2)
    return a3 == (0, 0) and a1 == (k * 3, k * 4) and a2 == (-a1[0], -a1[1])


@theorem
def toy_forward_invariant_set_of_a_bijection_is_invariant_both_ways():
    """Finite form of Lemma T (an injective map keeping a measure that charges every point):
    on Z_8 with x -> x + 3, every J with phi(J) in J has phi(J) = J. Exhaustive."""
    n = 8
    for mask in range(1 << n):
        J = {i for i in range(n) if mask >> i & 1}
        image = {(i + 3) % n for i in J}
        if image <= J and image != J:
            return False
    return True


# ------------------------------------------------------------------ the joins, not shown


@theorem
def liouville_volume_on_the_level():
    return sorry("J1: the flow keeps a volume mu on the regular level M, finite on compacts, > 0 on open sets")


@theorem
def semialgebraic_dimension_facts():
    return sorry(
        "J2: cl int A and frontiers are semialgebraic; a semialgebraic set with empty interior has dim < dim M; "
        "codim 2 does not separate a ball; dim of the Zariski closure = dim"
    )


@theorem
def no_compact_component_of_the_level():
    return sorry("J3: Theorem 2 step 6 of s2-tail-sufficient-invariant (no compact component of M off collisions)")


@theorem
def solutions_are_analytic_in_time():
    return sorry("J6: solutions of a polynomial ODE are real-analytic in t (textbook)")


@theorem
def homographic_orbits_are_periodic_on_the_level():
    return sorry("J7: with E0 < 0 and L0 != 0 a homographic orbit is a Kepler ellipse, so periodic; with L0 = 0 it is homothetic and hits total collision")


@theorem
def c3_star_classification():
    return sorry(
        "J5 = C3* (OPEN): every proper irreducible invariant algebraic subvariety of the fibre M lies in "
        "collinear U isosceles U homographic"
    )


# ------------------------------------------------------------------ the results


@theorem
def part_a_regular_closed_part_is_invariant_both_ways():
    """Lemma T with mu = Liouville: A' = cl int A is invariant both ways. Hand proof in the .md."""
    return toy_forward_invariant_set_of_a_bijection_is_invariant_both_ways() and liouville_volume_on_the_level()


@theorem
def part_b_frontier_is_a_nonempty_invariant_hypersurface():
    return (
        part_a_regular_closed_part_is_invariant_both_ways()
        and semialgebraic_dimension_facts()
        and no_compact_component_of_the_level()
    )


@theorem
def part_d_zariski_closure_of_an_invariant_set_is_invariant():
    """Hilbert basis + linear ODE (hand proof in the .md); components by analyticity in t."""
    return semialgebraic_dimension_facts() and solutions_are_analytic_in_time()


@theorem
def families_carry_no_traps():
    """Every compact forward-invariant subset of M cap {gmin >= d} cap (families) is a union of
    whole periodic homographic orbits (empty when L0 = 0). Proved by hand from the exact checks."""
    return (
        collinear_outer_gap_is_strictly_concave()
        and mirror_isosceles_half_gap_is_strictly_concave()
        and collinear_and_mirror_families_have_no_spin()
        and point_mirror_family_is_a_kepler_problem()
        and homographic_orbits_are_periodic_on_the_level()
    )


@theorem
def no_trap_N_follows_from_c3_star():
    """N: every compact forward-invariant semialgebraic T in M cap {gmin >= d} with empty
    interior is invariant both ways. From C3*, part d and families_carry_no_traps."""
    return c3_star_classification() and part_d_zariski_closure_of_an_invariant_set_is_invariant() and families_carry_no_traps()


@theorem
def task_statement_holds_given_c3_star():
    """A is invariant both ways, its frontier is a union of whole orbits of dimension dim M - 1."""
    return part_b_frontier_is_a_nonempty_invariant_hypersurface() and no_trap_N_follows_from_c3_star()


# Prints: the status line of the leaf.
@main
def report():
    print("C1: false for general polynomial Hamiltonian flows (Duffing toy); true for three bodies given C3*.")
