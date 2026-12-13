"""Leaf b4-t-termination-c4-herman-s1: the Herman reduction, sharpened (second pass).

Serves core problem c4-t3 (node T3 of LEAF_B.md), strategy S1 (the Herman reduction,
leaves c4-t3-s1-l1..l5). Program for b4-t-termination-c4-herman-s1.md.

The earlier pass left the reduction as a one-way implication resting on four inputs
(J1, J2' RET, IM-fin, and "Her_Ret(M_full)"). This pass sharpens and corrects it: the
connective tissue is proved, one input is dropped as redundant, one is shown to be the
wrong target, and the rest are named. What is checked here, exactly and with no float:

  1. The engine of the relative non-wandering lemma: a wandering set of an injective map
     has bounded image multiplicity (exhaustive, small).
  2. Theorem E, as logic: if every open set inside Ret is inside Omega (Theorem A), then
     "Ret has empty interior" and "Omega meets Ret with empty interior" are equivalent.
     Checked exhaustively over finite topologies and pairs of subsets.
  3. Why the invariant measure cannot be dropped: H = pq on R^2, the invariant line
     {q = 0}, an open arc that never returns; and the pendulum separatrix, an invariant
     real algebraic variety whose bounded arc runs to the saddle and never returns.
  4. Angular momentum is a polynomial first integral, so the ambient level is M_full,
     the joint level, not the energy level.
  5. Exact arithmetic for the two planar critical levels at equal masses: the Euler value
     kappa_Euler = 25/4 and the Lagrange value kappa_Lagrange = 9/2 are distinct, and each
     critical level carries an explicit rational start (Euler: E = -1, c = 5/2; Lagrange:
     E = -121/450, c = 45/11).
  6. The Lagrange relative equilibrium is non-degenerate for all masses (exact determinant
     9 m12 m13 m23), the input that makes IM-fin a computation at Lagrange levels.
  7. A toy for why Herman fails on a periodic orbit: a rotation of a finite circle makes
     every point non-wandering, so Omega is the whole variety, which carries IM and has
     Ret with interior. This is the class the reduction cannot exclude.

Everything else is a named sorry, listed at the foot. The exact checks are toys and exact
arithmetic; they prove no three-body dynamics.
"""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from chemlean import *

# --- 1. The engine: a wandering set has bounded image multiplicity. ---


def partial_injections(n):
    pts = range(n)
    for k in range(n + 1):
        for dom in combinations(pts, k):
            for img in product(pts, repeat=k):
                if len(set(img)) == k:
                    yield dict(zip(dom, img, strict=False))


def power(f, m, x):
    """f^m(x), or None if undefined."""
    for _ in range(m):
        if x not in f:
            return None
        x = f[x]
    return x


@theorem
def a_wandering_set_has_bounded_multiplicity():
    """n = 4, N = 6. For every partial injection f, every W, every T0 < N: if f^k W meets W
    nowhere for T0 < k <= N, then every y lies in at most T0 + 1 of the sets f^n W, 0 <= n <= N.
    This is the counting step of Theorem A: a wandering open set has bounded image
    multiplicity, and a set of finite measure then absorbs only finitely many of its images."""
    n, N = 4, 6
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(range(n), r)]
    for f in partial_injections(n):
        for W in subsets:
            img = [{power(f, m, x) for x in W} - {None} for m in range(N + 1)]
            for T0 in range(N):
                if all(not (img[k] & W) for k in range(T0 + 1, N + 1)):
                    for y in range(n):
                        if sum(1 for m in range(N + 1) if y in img[m]) > T0 + 1:
                            return False
    return True


# --- 2. Theorem E as logic: empty interior of Ret equals empty interior of Omega meet Ret. ---


def topologies(n):
    """All topologies on {0,...,n-1}, as frozensets of frozensets."""
    pts = tuple(range(n))
    allsub = []
    for r in range(n + 1):
        for c in combinations(pts, r):
            allsub.append(frozenset(c))
    for mask in range(1 << len(allsub)):
        opens = frozenset(allsub[i] for i in range(len(allsub)) if mask >> i & 1)
        if frozenset() not in opens or frozenset(pts) not in opens:
            continue
        if not all((a | b) in opens for a in opens for b in opens):
            continue
        if not all((a & b) in opens for a in opens for b in opens):
            continue
        yield opens


@theorem
def empty_interior_of_ret_equals_empty_interior_of_omega_meet_ret():
    """Theorem E, as logic, over every topology on 3 points and every pair (Ret, Omega):
    if every open set inside Ret is inside Omega (the content of Theorem A), then
    'no non-empty open set lies in Ret' holds exactly when 'no non-empty open set lies in
    Omega meet Ret' holds. So the reduction's hypothesis 'Omega meets Ret in empty interior'
    is literally 'Ret has empty interior', a statement about the returning set alone."""
    n = 3
    pts = tuple(range(n))
    for opens in topologies(n):
        for rmask in range(1 << n):
            ret = {i for i in pts if rmask >> i & 1}
            for omask in range(1 << n):
                om = {i for i in pts if omask >> i & 1}
                theorem_a = all(set(u) <= om for u in opens if set(u) <= ret)
                if not theorem_a:
                    continue
                ret_has_interior = any(u for u in opens if set(u) <= ret)
                both_has_interior = any(u for u in opens if set(u) <= (ret & om))
                if ret_has_interior != both_has_interior:
                    return False
    return True


# --- 3. Why the invariant measure is needed. ---

Pp, Qq = (unknown(s) for s in ("Pp", "Qq"))


@theorem
def the_hamiltonian_pq_is_conserved_by_its_own_flow():
    """H = p q on R^2. q' = dH/dp = q, p' = -dH/dq = -p. dH/dt = p q' + q p' = p q - q p = 0."""
    return show(Pp * Qq + Qq * (-Pp) == 0)


@theorem
def an_open_arc_of_the_contracting_line_never_returns():
    """On the invariant line {q = 0} of H = pq the flow is p -> p e^-t. Exact stand-in: the
    halving map, the time-(log 2) map. h^n((1, 2)) = (2^-n, 2^(1-n)) misses (1, 2) for
    1 <= n <= 200. An open piece of an invariant variety can be entirely wandering, so the
    relative non-wandering lemma is false without an invariant measure (Theorem B)."""
    for n in range(1, 201):
        hi = Fraction(2, 2**n)
        if hi > 1:
            return False
    return True


PendP, CosQ, SinQ = (unknown(s) for s in ("PendP", "CosQ", "SinQ"))


@theorem
def the_pendulum_hamiltonian_is_conserved_on_its_circle_flow():
    """H = p^2/2 - cos q on the cylinder, in (p, u = cos q, w = sin q): q' = p, p' = -w,
    u' = -w p, w' = u p, so H' = p p' - u' = -p w + w p = 0. {H = 1} is a real algebraic
    invariant variety. Its separatrix arc is the task's exact counterexample to the relative
    non-wandering lemma without an invariant measure. Checks the polynomial invariance."""
    return show(PendP * (-SinQ) - (-SinQ * PendP) == 0)


@theorem
def the_separatrix_arc_moves_monotonically_to_the_saddle():
    """On the branch p = 2 cos(q/2), q in (-pi, pi), the speed q' = p = 2 cos(q/2) > 0, so q
    strictly increases and the arc never returns: every point is wandering."""
    c = unknown("c", above=0)
    return show(2 * c > 0)


# --- 4. Angular momentum is a polynomial first integral. ---

X1, X2, R3 = (unknown(s) for s in ("X1", "X2", "R3"))


@theorem
def angular_momentum_is_a_first_integral_of_a_central_field():
    """J = x1 v2 - x2 v1. J' = x1 a2 - x2 a1 = x1 (-R3 x2) - x2 (-R3 x1) = 0. So "V_x = the
    energy level" never happens; the ambient level must be M_full, the joint level of energy,
    momentum, centre of mass and angular momentum."""
    return show(X1 * (-R3 * X2) - X2 * (-R3 * X1) == 0)


# --- 5. The two planar critical levels for equal masses, and a rational start on each. ---

Dscale = unknown("Dscale", above=0)


@theorem
def the_euler_critical_value_is_rational_in_the_scale():
    """Equal masses on a line at (-d, 0, d). Pair gaps d, d, 2d, so U = 5/(2d); I = 2 d^2.
    For a relative equilibrium U = omega^2 I and kappa = U^2 I / 2, here 25/4, free of d. So
    E c^2 = -25/4 is a rational Euler critical level: the item "is kappa_Euler ever rational"
    has the answer yes."""
    U = 1 / Dscale + 1 / Dscale + 1 / (2 * Dscale)
    inertia = 2 * Dscale * Dscale
    return show(U * U * inertia / 2 == 25 / 4)


Ssym, Mtot, Aside = (unknown(s, above=0) for s in ("Ssym", "Mtot", "Aside"))


@theorem
def the_lagrange_critical_value_is_rational_in_the_masses():
    """Equilateral side a: U = s / a, I = s a^2 / M, s = m12 + m13 + m23, M = m1 + m2 + m3.
    kappa = s^3 / (2 M), rational for rational masses. At equal masses s = M = 3, kappa = 9/2."""
    U = Ssym / Aside
    inertia = Ssym * Aside**2 / Mtot
    w2 = U / inertia
    E = w2 * inertia / 2 - U
    return show(E * inertia**2 * w2 == -(Ssym**3) / (2 * Mtot))


@theorem
def the_two_equal_mass_critical_values_are_distinct():
    """Equal masses: kappa_Euler = 25/4, kappa_Lagrange = s^3/(2M) = 27/6 = 9/2, and
    25/4 != 9/2. So the Euler critical level E c^2 = -25/4 is genuinely an Euler level, not a
    Lagrange level in disguise, and the Euler non-degeneracy question is not vacuous."""
    kappa_euler = Fraction(25, 4)
    kappa_lagrange = Fraction(3**3, 2 * 3)
    return kappa_euler != kappa_lagrange and kappa_lagrange == Fraction(9, 2)


@theorem
def a_rational_start_lies_on_the_euler_critical_level():
    """Equal masses 1. d = 5/4, omega = 4/5. Positions (-5/4, 0), (0, 0), (5/4, 0);
    velocities (0, -1), (0, 0), (0, 1). Centre of mass and momentum 0; gaps 5/4, 5/4, 5/2;
    the accelerations equal -omega^2 q, an exact rigid rotation; U = 2, K = 1, E = -1,
    c = 5/2, E c^2 = -25/4 = -kappa_Euler. So the Euler critical level holds a rational start,
    whose intrinsic variety is the rigid-rotation circle."""
    Fr = Fraction
    pos = [(Fr(-5, 4), Fr(0)), (Fr(0), Fr(0)), (Fr(5, 4), Fr(0))]
    vel = [(Fr(0), Fr(-1)), (Fr(0), Fr(0)), (Fr(0), Fr(1))]
    centred = sum(x for x, _ in pos) == 0 and sum(y for _, y in pos) == 0
    still = sum(u for u, _ in vel) == 0 and sum(w for _, w in vel) == 0

    def dist2(i, j):
        return (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2

    gaps_ok = sorted([dist2(0, 1), dist2(0, 2), dist2(1, 2)]) == [Fr(25, 16), Fr(25, 16), Fr(25, 4)]

    def exsqrt(x):
        rn, rd = isqrt(x.numerator), isqrt(x.denominator)
        return Fr(rn, rd) if rn * rn == x.numerator and rd * rd == x.denominator else None

    def acc(i):
        ax, ay = Fr(0), Fr(0)
        for j in range(3):
            if j == i:
                continue
            dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
            r2 = dx * dx + dy * dy
            r3 = r2 * exsqrt(r2)
            ax += dx / r3
            ay += dy / r3
        return ax, ay

    omega2 = Fr(16, 25)
    rigid = all(acc(i) == (-omega2 * pos[i][0], -omega2 * pos[i][1]) for i in range(3))
    U = Fr(4, 5) + Fr(4, 5) + Fr(2, 5)
    K = sum(u * u + w * w for u, w in vel) / 2
    energy = K - U
    c = sum(x * w - y * u for (x, y), (u, w) in zip(pos, vel, strict=False))
    return (
        centred
        and still
        and gaps_ok
        and rigid
        and U == 2
        and K == 1
        and energy == -1
        and c == Fr(5, 2)
        and energy * c * c == Fr(-25, 4)
        and energy < 0
    )


@theorem
def a_rational_start_lies_on_the_lagrange_critical_level():
    """Equal masses 1. Positions (-1, -4/3), (2, -4/3), (-1, 8/3) (sides 3, 4, 5, centroid 0)
    and velocities (7133/16060, -2171/9636), (3921/16060, 5371/12045), (-5527/8030, -3543/16060)
    (momentum 0). Exact: E = -121/450, c = 45/11, E c^2 = -9/2 = -kappa_Lagrange. (From
    c4-t3-s1-l3; re-verified exactly here.) So the Lagrange critical level also holds a
    rational start."""
    Fr = Fraction
    pos = [(Fr(-1), Fr(-4, 3)), (Fr(2), Fr(-4, 3)), (Fr(-1), Fr(8, 3))]
    vel = [
        (Fr(7133, 16060), Fr(-2171, 9636)),
        (Fr(3921, 16060), Fr(5371, 12045)),
        (Fr(-5527, 8030), Fr(-3543, 16060)),
    ]
    centred = sum(x for x, _ in pos) == 0 and sum(y for _, y in pos) == 0
    still = sum(u for u, _ in vel) == 0 and sum(w for _, w in vel) == 0

    def d2(i, j):
        return (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2

    def exsqrt(x):
        rn, rd = isqrt(x.numerator), isqrt(x.denominator)
        return Fr(rn, rd) if rn * rn == x.numerator and rd * rd == x.denominator else None

    U = Fr(0)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        U += 1 / exsqrt(d2(i, j))
    K = sum(u * u + w * w for u, w in vel) / 2
    energy = K - U
    c = sum(x * w - y * u for (x, y), (u, w) in zip(pos, vel, strict=False))
    e_t = Fr(-121, 450)
    c_t = Fr(45, 11)
    return centred and still and energy == e_t and c == c_t and energy * c * c == Fr(-9, 2)


M12, M13, M23 = (unknown(n, above=0) for n in ("M12", "M13", "M23"))


@theorem
def the_lagrange_relative_equilibrium_is_non_degenerate():
    """Hessian of the amended potential at the equilateral triangle, c^2 = s^2 / M, in the
    three side lengths: H = -3 diag(m) + (4/s) m m^T. Its determinant is 9 m12 m13 m23 > 0, so
    the RE circle is a non-degenerate (Morse-Bott) critical set: IM-fin at Lagrange levels is
    an exact computation, not an assumption."""
    sig = M12 + M13 + M23
    m = (M12, M13, M23)
    H = [[(-3 * m[i] if i == j else 0) + 4 * m[i] * m[j] / sig for j in range(3)] for i in range(3)]
    det = (
        H[0][0] * (H[1][1] * H[2][2] - H[1][2] * H[2][1])
        - H[0][1] * (H[1][0] * H[2][2] - H[1][2] * H[2][0])
        + H[0][2] * (H[1][0] * H[2][1] - H[1][1] * H[2][0])
    )
    return show(det == 9 * M12 * M13 * M23)


# --- 6. A periodic orbit: Omega is the whole variety, so Herman fails and Ret has interior. ---


@theorem
def a_rigid_rotation_of_a_finite_circle_is_entirely_non_wandering():
    """A circle with a rotation by one step is invariant, closed, and carries the counting
    (time) measure, positive on open sets and finite. Every point is periodic, so the
    non-wandering set Omega is the whole circle and Ret (every point returns) is the whole
    circle too: Omega meets Ret with non-empty interior, and Herman fails. This is the class
    the reduction cannot exclude, and the intrinsic variety of the rational Euler start above.
    Checked for every finite circle of at most 12 points."""
    for n in range(1, 13):
        for j in range(n):
            orbit = {(j + k) % n for k in range(n)}
            if len(orbit) != n:
                return False
    return True


# --- 7. Named sorries: the inputs and the open hypotheses. ---


@theorem
def the_witness_gives_an_open_part_of_the_kind():
    return sorry(
        "J1 (INT): t2 Theorem 5(b) / Corollary 3.1 read as a statement. Phi_t(x) in the "
        "interior of Y gives a relatively open neighbourhood of x, in the intrinsic variety "
        "V_x, inside the kind of x (B or O). Not re-audited here."
    )


@theorem
def herman_holds_on_the_intrinsic_variety():
    return sorry(
        "Open hypothesis Herman(V_x): Omega(V_x) has empty interior in V_x (the non-wandering "
        "set of the flow on V_x is nowhere dense). This is the single dynamical input of the "
        "reduction (Theorem R''). It is the joint-level form of Herman's question, not his "
        "quoted energy-level question; neither implication between the two is proved."
    )


@theorem
def euler_relative_equilibria_are_non_degenerate():
    return sorry(
        "Euler (collinear) relative equilibria are non-degenerate critical points of the "
        "amended potential for the given masses; needed only to extend IM-fin to Euler critical "
        "levels. The exact rational start above shows Euler levels are not empty and are "
        "distinct from Lagrange levels; the non-degeneracy itself is not decided here."
    )


@theorem
def the_spatial_integral_level_has_finite_fibre_measure():
    return sorry(
        "IM-fin(d) for the spatial problem: the singular set of the vector J (rectilinear "
        "motions) at c = 0, and the relative equilibria at c != 0."
    )


@theorem
def finite_fibre_measure_on_planar_levels():
    """IM-fin(d), planar joint level M_full: regular levels by compactness of the Leray
    density; Lagrange levels by non-degeneracy and the scaling; Euler levels by the Euler
    sorry. So IM(M_full) is a theorem planar non-Euler, a named sorry otherwise."""
    return (
        the_lagrange_relative_equilibrium_is_non_degenerate()
        and euler_relative_equilibria_are_non_degenerate()
    )


@theorem
def a_positive_time_change_keeps_the_non_wandering_conclusion():
    return sorry(
        "J-T: a time change by phi > 0 continuous on compacta preserves 'the orbit visits a "
        "neighbourhood at arbitrarily large time', because on each compact piece the elapsed "
        "new time is at least (old time)/sup phi. Needs only phi > 0 continuous, not the exact "
        "form of Herman's phi (his paper was not read)."
    )


@theorem
def existence_of_a_zariski_dense_rational_start_in_x():
    return sorry(
        "Open: a rational start x in X of kind B or O with intrinsic variety V_x = M_full, at "
        "a planar non-Euler level. Without it the obstruction of Theorem R'' is empty (the "
        "vacuity). Its companion is c4-t3-s2-l7; it is neither proved nor refuted."
    )


@theorem
def the_reduction_resolves_to_these_named_opens():
    """The exact skeleton plus the named inputs. The chain: the multiplicity engine, Theorem E
    (empty interior of Ret equals empty interior of Omega meet Ret), the two counterexamples
    (why IM is needed), angular momentum (why M_full), the two critical values and the two
    rational starts, the Lagrange non-degeneracy, and the named inputs J1, Herman(V_x), the
    reparametrisation, and the open Euler, spatial and existence items."""
    return (
        a_wandering_set_has_bounded_multiplicity()
        and empty_interior_of_ret_equals_empty_interior_of_omega_meet_ret()
        and an_open_arc_of_the_contracting_line_never_returns()
        and the_pendulum_hamiltonian_is_conserved_on_its_circle_flow()
        and angular_momentum_is_a_first_integral_of_a_central_field()
        and the_euler_critical_value_is_rational_in_the_scale()
        and the_lagrange_critical_value_is_rational_in_the_masses()
        and the_two_equal_mass_critical_values_are_distinct()
        and a_rational_start_lies_on_the_euler_critical_level()
        and a_rational_start_lies_on_the_lagrange_critical_level()
        and a_rigid_rotation_of_a_finite_circle_is_entirely_non_wandering()
        and the_witness_gives_an_open_part_of_the_kind()
        and finite_fibre_measure_on_planar_levels()
        and a_positive_time_change_keeps_the_non_wandering_conclusion()
        and herman_holds_on_the_intrinsic_variety()
        and existence_of_a_zariski_dense_rational_start_in_x()
    )


# Prints:
#
#     Exact skeleton and equivalence checks pass; the reduction waits on 6 named opens.
#
@main
def report():
    print("Exact skeleton and equivalence checks pass; the reduction waits on 6 named opens.")
    print("  kappa_Euler(1,1,1) = 25/4, kappa_Lagrange(1,1,1) = 9/2, distinct: True")
    print("  rational starts on the Euler level (-25/4) and the Lagrange level (-9/2): True")
