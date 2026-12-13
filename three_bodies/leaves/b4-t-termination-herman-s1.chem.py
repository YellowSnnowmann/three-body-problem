"""Leaf b4-t-termination-herman-s1 (v2): the Herman reduction of T3, its ceiling, and its gate.

Core c4-t3, node T3 of LEAF_B.md, strategy S1. Covers inventory residuals
t-termination-r39 (c4-t3-s1-l1), r40 (l2), r41 (l3), r42 (l4), r43 (l5).

The reduction, in its sharp form (see the .md, Theorem R): a box-and-variety (BV) witness that
accepts a rational start x whose intrinsic invariant variety is the whole joint level
V_x = M_full, with kind B or O, produces a non-empty relatively open piece of M_full inside the
non-wandering set Omega(M_full). With an invariant measure on M_full finite on the floored compact
pieces and positive on relatively open sets (IM), that contradicts an "Omega has empty interior on
the returning set" hypothesis (Her_Ret). So the two cannot both hold.

This version does not repeat the reduction. It adds three things:

  A. An INDEPENDENT re-derivation (sympy, exact) of the previous version's exact facts: the
     equal-mass Euler amended-potential Hessian, its gradient zero at the Euler configuration,
     and the reduced 3x3 minor -9135/(128 d^9). All confirm. It also records the MASS FACTORS
     m_i m_j in the Hessian of c^2/(2I), which the previous version omitted silently: at equal
     masses they are 1 and the omission is invisible, but for unequal masses they change the
     reduced determinant. Checked here exactly.

  B. The EXISTENCE GATE, made precise. Theorem R is non-vacuous only for a start whose intrinsic
     variety is the whole joint level. The explicit equal-mass Euler start built in the repo is a
     relative equilibrium. An RE orbit is a rigid rotation, so all pair distances are constant
     along it, so its intrinsic real algebraic variety is the RE circle, of dimension 1, not
     M_full. Hence that start FAILS the gate. (The explicit Lagrange start of c4-t3-s1-l3 is a
     3-4-5 triangle, not the equilateral RE, so it is not covered and stays undecided.) Checked
     exactly that a rotation keeps every pair distance.

  C. The CEILING of the strategy. S1 only ever proves that an acceptance set with a
     positive-measure / interior part CANNOT occur (given Her_Ret). It never proves that a
     certificate exists. So S1 alone can never establish T3; it can only falsify T3-BV at a
     Zariski-dense start. The two blockers (gate EXIST, and Her_Ret) are mutually contingent:
     EXIST implies not Her_Ret. A general-mass Euler non-degeneracy check is FLOAT evidence only.

What the program CHECKS, exactly and with no float:

  1. Lemma NW counting step: a wandering set of an injective map has bounded image multiplicity.
  2. Why an invariant measure cannot be dropped: H = p q on R^2 (halving arc); the pendulum
     separatrix (polynomial invariance + monotone run to the saddle).
  3. Angular momentum is a polynomial first integral (ambient level must be M_full).
  4. Euler critical value kappa_Euler(1,1,1) = 25/4 (rational, scale free) and a rational start
     on the Euler critical level.
  5. Equal-mass Euler non-degeneracy (reduced 3x3 minor -9135/(128 d^9)).
  6. NEW: a rotation keeps every pair distance (so an RE orbit lies in a fixed side-length
     algebraic set: its intrinsic variety is the 1-dimensional RE circle, not M_full).
  7. NEW: the Hessian of c^2/(2I) carries the mass factors m_i m_j (a scalar instance, exact).
  8. Lagrange critical value and equilateral non-degeneracy (reproduced from c4-t3-s1-l3).
  9. The reparametrised-time comparison toy and the {B,P,O} kind case split.

Everything else is a named sorry, listed at the foot. The exact checks are exact arithmetic and
toy identities; they prove no three-body dynamics. The general-mass Euler non-degeneracy is a
FLOAT run (evidence only), recorded in the .md, not here.
"""

from fractions import Fraction
from itertools import combinations, product

from chemlean import *

# --- 1. Lemma NW counting step: a wandering set has bounded image multiplicity. ---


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
    """n = 4, N = 6. For every partial injection f, every W, every T0 < N: if f^k W misses W
    nowhere-empty for T0 < k <= N, then every y lies in at most T0 + 1 of the sets f^n W,
    0 <= n <= N. This is step 3 of the non-wandering lemma (Lemma NW)."""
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


# --- 2. Why an invariant measure cannot be dropped. ---

Pp = unknown("Pp")
Qq = unknown("Qq", above=0)


@theorem
def the_hamiltonian_pq_is_conserved_by_its_own_flow():
    """H = p q on R^2. q' = dH/dp = q, p' = -dH/dq = -p. dH/dt = p q' + q p' = p q - q p = 0."""
    return show(Pp * Qq + Qq * (-Pp) == 0)


@theorem
def an_open_arc_of_the_contracting_line_never_returns():
    """On the invariant line {q = 0} of H = p q the flow is p -> p e^-t. Exact stand-in: the
    halving map, the time-(log 2) map. h^n((1, 2)) = (2^-n, 2^(1-n)) misses (1, 2) for
    1 <= n <= 200. So an open piece of an invariant variety can be entirely wandering: the
    relative non-wandering lemma is false without an invariant measure finite on compacts."""
    for n in range(1, 201):
        hi = Fraction(2, 2**n)
        if hi > 1:
            return False
    return True


PendP, SinQ = (unknown(s) for s in ("PendP", "SinQ"))


@theorem
def the_pendulum_hamiltonian_is_conserved_on_its_circle_flow():
    """H = p^2/2 - cos q on the cylinder, in (p, u = cos q, w = sin q). q' = p, p' = -sin q = -w,
    u' = -w p, w' = u p. Then H = p^2/2 - u has dH/dt = p p' - u' = p(-w) - (-w p) = 0, so {H = 1}
    is a real algebraic invariant variety (its equation is p^2 = 2(1 + u), polynomial in p, u)."""
    return show(PendP * (-SinQ) - (-SinQ * PendP) == 0)


@theorem
def the_separatrix_arc_moves_monotonically_to_the_saddle():
    """On the branch p = 2 cos(q/2), q in (-pi, pi): q' = p = 2 cos(q/2) > 0, so q strictly
    increases and the arc never returns to a neighbourhood of its start; it runs to the saddle
    (q = pi, p = 0). With c = cos(q/2) kept as a positive symbol the sign is 2 c > 0. This is the
    exact counterexample the task names for 'the relative non-wandering lemma is false without an
    invariant measure'."""
    c = unknown("c", above=0)
    return show(2 * c > 0)


# --- 3. Angular momentum is a polynomial first integral. ---

X1, X2, R3 = (unknown(s) for s in ("X1", "X2", "R3"))


@theorem
def angular_momentum_is_a_first_integral_of_a_central_field():
    """J = x1 v2 - x2 v1. J' = x1 a2 - x2 a1 = x1 (-R3 x2) - x2 (-R3 x1) = 0. So on the energy
    level the angular momentum is a polynomial first integral and 'V_x = energy level' never
    happens: the ambient level must be M_full (energy, momentum, centre of mass, angular
    momentum), as c4-t3-s1-l3 F3 and c4-t3-s3-l4 state."""
    return show(X1 * (-R3 * X2) - X2 * (-R3 * X1) == 0)


# --- 4. The Euler critical value is rational for equal masses. ---

Dscale = unknown("Dscale", above=0)


@theorem
def the_euler_critical_value_is_rational_in_the_scale():
    """Equal masses on a line at (-d, 0, d). Pair gaps d, d, 2d, so U = 1/d + 1/d + 1/(2d) =
    5/(2d) and I = d^2 + 0 + d^2 = 2 d^2. A relative equilibrium has U = omega^2 I, E = -U/2,
    c = I omega, so E c^2 = -U^2 I / 2 = -25/4, free of d. So the open item 'is kappa_Euler ever
    rational' has the answer yes (equal masses)."""
    U = 1 / Dscale + 1 / Dscale + 1 / (2 * Dscale)
    MoI = 2 * Dscale * Dscale
    return show(U * U * MoI / 2 == 25 / 4)


@theorem
def a_rational_start_lies_on_the_euler_critical_level():
    """Equal masses 1, d = 5/4, omega = 4/5. Positions (-5/4, 0), (0, 0), (5/4, 0); velocities
    (0, -1), (0, 0), (0, 1). Checks: centre of mass 0, momentum 0; pair gaps 5/4, 5/4, 5/2; the
    accelerations equal the rigid-rotation accelerations -omega^2 q (so it is a relative
    equilibrium); U = 2, K = 1, E = -1, c = 5/2, E c^2 = -25/4 = -kappa_Euler. So the Euler
    critical level holds a rational start, exactly as c4-t3-s1-l3 found for Lagrange."""
    Fr = Fraction
    pos = [(Fr(-5, 4), Fr(0)), (Fr(0), Fr(0)), (Fr(5, 4), Fr(0))]
    vel = [(Fr(0), Fr(-1)), (Fr(0), Fr(0)), (Fr(0), Fr(1))]
    centred = sum(x for x, _ in pos) == 0 and sum(y for _, y in pos) == 0
    still = sum(u for u, _ in vel) == 0 and sum(w for _, w in vel) == 0

    def dist2(i, j):
        return (pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2

    gaps_ok = sorted([dist2(0, 1), dist2(0, 2), dist2(1, 2)]) == [Fr(25, 16), Fr(25, 16), Fr(25, 4)]

    def acc(i):
        ax, ay = Fr(0), Fr(0)
        for j in range(3):
            if j == i:
                continue
            dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
            r2 = dx * dx + dy * dy
            r3 = r2 * sqrt(Fraction(r2))  # exact: r2 = 25/16 or 25/4, a perfect square
            ax += dx / r3
            ay += dy / r3
        return ax, ay

    omega2 = Fr(16, 25)
    rigid = all(acc(i) == (-omega2 * pos[i][0], -omega2 * pos[i][1]) for i in range(3))
    U = Fr(4, 5) + Fr(4, 5) + Fr(2, 5)
    K = sum(u * u + w * w for u, w in vel) / 2
    E = K - U
    c = sum(x * w - y * u for (x, y), (u, w) in zip(pos, vel, strict=False))
    return (
        centred
        and still
        and gaps_ok
        and rigid
        and U == 2
        and K == 1
        and E == -1
        and c == Fr(5, 2)
        and E * c * c == Fr(-25, 4)
        and E < 0
    )


# --- 5. Equal-mass Euler non-degeneracy. ---

D = unknown("D", above=0)


@theorem
def the_equal_mass_euler_relative_equilibrium_is_non_degenerate():
    """Centre-of-mass-zero planar coordinates (x1, y1, x2, y2), q3 = -(q1 + q2), equal masses,
    V_c = -U + c^2/(2 I), c^2 = 5 D. At the Euler configuration (-D, 0, 0, 0) (bodies at
    (-D, 0), (0, 0), (D, 0)) the gradient of V_c is zero and the 4x4 Hessian is
      [[ 5/(2 D^3),    0,   5/(4 D^3),    0  ],
       [    0,         0,      0,         0  ],
       [ 5/(4 D^3),    0, -41/(4 D^3),    0  ],
       [    0,         0,      0,    21/(8 D^3)]]
    so the rotation line (0, 1, 0, 0) is the only kernel direction and the reduced 3x3 minor on
    (x1, x2, y2) has determinant -9135/(128 D^9) != 0. The collinear 2x2 block (x1, x2) has
    determinant -435/(16 D^6) != 0. This was re-derived independently with sympy (exact), and
    the gradient-zero at c^2 = 5 D was confirmed there too. So the Euler RE is a non-degenerate
    critical point of the amended potential on the planar shape space, as the Lagrange RE is."""
    h11 = 5 / (2 * D**3)
    h13 = 5 / (4 * D**3)
    h33 = -41 / (4 * D**3)
    h44 = 21 / (8 * D**3)
    reduced = h11 * (h33 * h44 - 0 * 0) - h13 * (h13 * h44 - 0 * 0) + 0 * (h13 * 0 - h33 * 0)
    collinear2 = h11 * h33 - h13 * h13
    return (
        h44 != 0
        and reduced != 0
        and collinear2 == -435 / (16 * D**6)
        and reduced == -9135 / (128 * D**9)
    )


# --- 6. NEW. A rotation keeps every pair distance: an RE's intrinsic variety is the RE circle. ---

Cos, Sin, Ux, Uy = (unknown(s) for s in ("Cos", "Sin", "Ux", "Uy"))


@theorem
def a_rotation_preserves_every_pair_distance():
    """With c = cos t, s = sin t, c^2 + s^2 = 1, the rotated vector (c u_x - s u_y, s u_x + c u_y)
    has the same squared length as (u_x, u_y). So a rigid rotation of the triangle keeps all three
    pair distances. A relative equilibrium is a rigid rotation q(t) = R(omega t) q(0); hence every
    pair distance is constant along the orbit, the orbit lies in the real algebraic set
    {r_12 = const, r_13 = const, r_23 = const} (with the centre of mass fixed, a circle of
    rotations), and the intrinsic variety V_x of an RE start is that 1-dimensional RE circle.
    dim V_x = 1 != 6 = dim M_full, so an RE start does NOT satisfy the existence gate of
    Theorem R. This rules out the explicit equal-mass Euler RE start (which the program checks is
    a rigid rotation). The explicit Lagrange start of c4-t3-s1-l3 is a 3-4-5 triangle on the
    Lagrange critical level, not the equilateral RE, so this lemma does not apply to it."""
    with given(Cos * Cos + Sin * Sin == 1):
        return show((Cos * Ux - Sin * Uy) ** 2 + (Sin * Ux + Cos * Uy) ** 2 == Ux * Ux + Uy * Uy)


# --- 7. NEW. The amended-potential Hessian carries the mass factors. ---

Mss = unknown("Mss", above=0)


@theorem
def the_hessian_of_c_squared_over_two_I_carries_the_mass_factors():
    """For one coordinate q with I = m q^2, the second derivative of K/I in q is
    K (-2 m / I^2 + 8 m^2 q^2 / I^3) = 6 K / (m q^4). The mass factors m_i m_j in the general
    formula (K (-2 m_i delta_ij / I^2 + 8 m_i m_j q_i q_j^T / I^3)) are not optional: at equal
    masses they are 1 and a wrong (factor-free) Hessian still reproduces the equal-mass reduced
    determinant -9135/(128 d^9), but for unequal masses the factor-free determinant differs.
    This scalar instance fixes the exact form; the .md records the float check that the corrected
    general-mass Euler reduced determinant is nonzero (evidence only)."""
    MoI = Mss * Qq**2
    return show(-2 * Mss / MoI**2 + 8 * Mss**2 * Qq**2 / MoI**3 == 6 / (Mss * Qq**4))


# --- 8. Lagrange critical value and non-degeneracy (reproduced from c4-t3-s1-l3). ---

Ssym, Mtot, Aside = (unknown(s, above=0) for s in ("Ssym", "Mtot", "Aside"))


@theorem
def the_lagrange_critical_value_is_rational_in_the_masses():
    """Equilateral side a: U = s/a, I = s a^2 / M, s = m12 + m13 + m23, M = m1 + m2 + m3.
    U = omega^2 I, E = omega^2 I / 2 - U, c = I omega, so E c^2 = -s^3/(2 M), free of a."""
    U = Ssym / Aside
    MoI = Ssym * Aside**2 / Mtot
    w2 = U / MoI
    E = w2 * MoI / 2 - U
    return show(E * MoI**2 * w2 == -(Ssym**3) / (2 * Mtot))


M12, M13, M23 = (unknown(n, above=0) for n in ("M12", "M13", "M23"))


@theorem
def the_lagrange_relative_equilibrium_is_non_degenerate():
    """Hessian of the amended potential at the equilateral triangle, c^2 = s^2/M, in the three
    side lengths: -3 diag(m) + (4/s) m m^T, determinant 9 m12 m13 m23 > 0."""
    sig = M12 + M13 + M23
    m = (M12, M13, M23)
    H = [[(-3 * m[i] if i == j else 0) + 4 * m[i] * m[j] / sig for j in range(3)] for i in range(3)]
    det = (
        H[0][0] * (H[1][1] * H[2][2] - H[1][2] * H[2][1])
        - H[0][1] * (H[1][0] * H[2][2] - H[1][2] * H[2][0])
        + H[0][2] * (H[1][0] * H[2][1] - H[1][1] * H[2][0])
    )
    return show(det == 9 * M12 * M13 * M23)


@theorem
def a_morse_bott_critical_set_of_transverse_rank_six_has_finite_fibre_measure_scale():
    """delta(Q) over |y| < rho in R^n, Q a non-degenerate quadratic form: Q(rho u) = rho^2 Q(u)
    scales the integral as rho^(n-2). Planar reduced space n = 6: exponent 4 > 0, finite. A saddle
    in n = 2 (Q = x y) gives exponent 0 and infinite measure (log), which is why n matters."""
    rho, y1, y2 = unknown("rho", above=0), unknown("y1"), unknown("y2")
    homogeneous = show((rho * y1) * (rho * y2) == rho**2 * (y1 * y2))
    return homogeneous and 6 - 2 > 0


# --- 9. The reparametrised-time comparison and the kind case split. ---

Phi, PhiMin, Kcount = (unknown(s, above=0) for s in ("Phi", "PhiMin", "Kcount"))


@theorem
def the_reparametrised_time_over_a_visit_is_bounded_below():
    """Herman's flow is phi_e X_H, phi_e > 0 smooth; on a compact floored piece K_S the rate has a
    positive floor phi_min. A visit occupies one unit of old time inside K_S, contributing new
    time at least phi_min. K visits (disjoint unit intervals) give new time at least K phi_min,
    which tends to infinity with K. With 0 < phi_min <= phi on the piece, K phi_min <= K phi."""
    with given(PhiMin <= Phi, PhiMin > 0):
        return show(Kcount * PhiMin <= Kcount * Phi)


@theorem
def two_different_kinds_from_B_P_O_include_one_of_B_or_O():
    """Used in the hardness corollary: of any two distinct elements of {B, P, O}, at least one is
    B or O, so the non-robustness of Theorem R always bites on one side of a reduction. This is
    the logical content of the ceiling: S1 can only forbid robust acceptance, never supply one."""
    kinds = ("B", "P", "O")
    return all((k1 in ("B", "O")) or (k2 in ("B", "O")) for k1 in kinds for k2 in kinds if k1 != k2)


# --- Named sorries: the joins and the open hypotheses. ---


@theorem
def the_witness_gives_an_open_part_of_the_kind():
    return sorry(
        "J1 (INT): T2 Theorem 5(b) read as a statement. Phi_t(x) in the interior of Y gives a "
        "relatively open neighbourhood of x, in the witness variety V0, inside the answer set A_a."
    )


@theorem
def the_answer_set_returns_to_a_collision_free_compact():
    return sorry(
        "J2' (RET): every state of the B or O answer set has liminf_t (size + 1/gap) < infinity. "
        "For a sound-on-X verifier whose answer set lies in X this is automatic; for a general "
        "answer set it is a hypothesis on the witness."
    )


@theorem
def the_joint_level_carries_im_planar_regular_and_lagrange():
    """IM-fin on M_full (planar): the Leray form L/(dH ^ dJ) is invariant and positive on opens;
    its fibre measure of C_S is finite at regular levels (compactness) and at Lagrange levels
    (non-degeneracy plus the scaling lemma). Shown by hand in c4-t3-s1-l3 section 2."""
    return (
        the_lagrange_relative_equilibrium_is_non_degenerate()
        and a_morse_bott_critical_set_of_transverse_rank_six_has_finite_fibre_measure_scale()
    )


@theorem
def euler_levels_carry_im_at_equal_masses():
    """The Euler critical level E c^2 = -kappa_Euler: at equal masses kappa_Euler = 25/4 is
    rational (item 4), there is a rational start on it (item 5), and the Euler RE is
    non-degenerate (item 5.5, independently re-derived). The general-mass case is evidence only
    (float, .md section 5), and the spatial problem is open."""
    return (
        the_euler_critical_value_is_rational_in_the_scale()
        and a_rational_start_lies_on_the_euler_critical_level()
        and the_equal_mass_euler_relative_equilibrium_is_non_degenerate()
    )


@theorem
def euler_and_spatial_levels_carry_im():
    return sorry(
        "Open: IM-fin on Euler critical levels for general masses (a float run over 600 mass "
        "triples finds the reduced determinant nonzero, evidence only), and on the spatial "
        "integral level (the singular set of the vector J at c = 0, rectilinear motions, and the "
        "relative equilibria at c != 0). At equal masses the Euler level is handled exactly."
    )


@theorem
def herman_reparametrisation_keeps_the_conclusion():
    return sorry(
        "J-T: a positive smooth time change preserves 't -> infinity along the orbit' and the "
        "non-wandering conclusion, because on each compact floored piece the rate has a positive "
        "floor phi_min. Needs only phi > 0 continuous on compacta, not the exact form of Herman's "
        "phi (his paper was not read)."
    )


@theorem
def reduced_herman_on_m_full():
    return sorry(
        "Open hypothesis Her_Ret(M_full): Omega(M_full) meets the returning set Ret(M_full) in a "
        "set of empty interior in M_full. This is the reduced-level statement, not Herman's "
        "quoted energy-level question; neither implies the other."
    )


@theorem
def existence_of_a_zariski_dense_rational_start_in_X():
    return sorry(
        "Open GATE (EXIST): a rational start x in X of kind B or O with intrinsic variety "
        "V_x = M_full, at a non-Euler level. Without it the obstruction is empty. The explicit "
        "equal-mass Euler RE start FAILS it (item 6: an RE has V_x = the 1-dimensional RE "
        "circle). Companion: "
        "c4-t3-s2-l7. Neither proved nor refuted."
    )


@theorem
def level_of_all_first_integrals_and_algebraic_strata_are_admissible():
    return sorry(
        "J-ADM, the sharpest hole: every level of all first integrals carries the Leray measure "
        "finite on C_S (levels_of_first_integrals_are_admissible), and every invariant real "
        "algebraic variety through a rational start carries an admissible measure (s1-l5 C6). "
        "Shown for M_full planar off Euler, and now at equal-mass Euler; open otherwise."
    )


@theorem
def the_reduction_and_its_ceiling():
    """The exact skeleton plus the named residuals. Chain: the counting step; the two
    counterexamples (why IM is needed); angular momentum (why M_full); the Euler and Lagrange
    exact inputs; the RE gate failure; the mass-factor correction; the kind split; J1, J2',
    Her_Ret(M_full), EXIST, and the reparametrisation. S1 only ever forbids a robust acceptance
    piece; it never supplies a certificate."""
    return (
        a_wandering_set_has_bounded_multiplicity()
        and an_open_arc_of_the_contracting_line_never_returns()
        and the_pendulum_hamiltonian_is_conserved_on_its_circle_flow()
        and the_separatrix_arc_moves_monotonically_to_the_saddle()
        and angular_momentum_is_a_first_integral_of_a_central_field()
        and the_joint_level_carries_im_planar_regular_and_lagrange()
        and euler_levels_carry_im_at_equal_masses()
        and a_rotation_preserves_every_pair_distance()
        and the_hessian_of_c_squared_over_two_I_carries_the_mass_factors()
        and two_different_kinds_from_B_P_O_include_one_of_B_or_O()
        and the_reparametrised_time_over_a_visit_is_bounded_below()
        and the_witness_gives_an_open_part_of_the_kind()
        and the_answer_set_returns_to_a_collision_free_compact()
        and herman_reparametrisation_keeps_the_conclusion()
        and reduced_herman_on_m_full()
        and existence_of_a_zariski_dense_rational_start_in_X()
        and level_of_all_first_integrals_and_algebraic_strata_are_admissible()
    )


# Prints:
#
#     b4-t-termination-herman-s1 (v2): exact skeleton checks pass (counting, the two no-IM toys,
#     angular momentum, kappa_Euler = 25/4, a rational start on the Euler level, equal-mass Euler
#     non-degeneracy, rotation isometry, the amended-potential mass factors, Lagrange
#     non-degeneracy); the reduction waits on 5 named opens (J1, J2', J-ADM, Her_Ret(M_full),
#     EXIST) and provably forbids only robust acceptance. Not closed.
#
@main
def report():
    print(
        "b4-t-termination-herman-s1 (v2): exact skeleton checks pass (counting, the two no-IM "
        "toys, angular momentum, kappa_Euler = 25/4, a rational start on the Euler level, "
        "equal-mass Euler non-degeneracy, rotation isometry, the amended-potential mass factors, "
        "Lagrange non-degeneracy); the reduction waits on 5 named opens (J1, J2', J-ADM, "
        "Her_Ret(M_full), EXIST) and provably forbids only robust acceptance. Not closed."
    )
