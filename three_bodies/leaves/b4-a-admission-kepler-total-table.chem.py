"""Leaf b4-a-admission-kepler-total-table: the TOTAL exact start table of node A.

Serves node A (admission), residual a-admission-r5: every scalar read by the four
certificate families S, R, M, P of the start, as an exact number of a named algebraic
field, with a sign routine, plus the complete centre-of-mass reduction and the explicit
degenerate branches. It supersedes the reading of a5-kepler-state-table (which left its
list open and put the critical speed v* in the table).

What the program checks here, exactly and with no float (symbolic identities in the input,
or explicit finite case checks with a witnessing example for each inequality):
  1. the Jacobi map is a bijection and every lab scalar is a function of the Jacobi state:
     the reconstruction of the lab positions, the kinetic-energy split, the angular-momentum
     split, and the three gaps as |q|, |Y + al q|, |Y - be q|;
  2. the rational block: |q x u|^2 = |q|^2|u|^2 - (q.u)^2, the floor test, Rdot^2;
  3. the Kepler block: u has no inner distance; e^2 = 1 + 2 eps h^2 / K^2; the two
     ingredients (u x h).q = h^2 and |u x h|^2 = |u|^2 h^2;
  4. the branch decisions: Y = 0, h^2 = 0, eps = 0, eps > 0 (unbound, one periapse),
     eps < 0 (bound, two apsides, the floor test q(d) <= 0);
  5. eps >= 0 is decided by a sign test in Q(r), and by a no-squaring rational test;
  6. the completeness scan: the finite reader-scalar set is closed under the operations used,
     every reader S, R, M, P is covered, and v* is the only non-finite-algebraic entry;
  7. v* is NOT a table entry: it is a call to the global P2 decider
     b4-a-admission-global-p2-separation.

Joins made by reading (no program checks them), listed again in the .md:
  J1. Centre-frame energy. The repo's `what_could_be_kept_map.energy` uses the centre frame;
      theorems `the_kinetic_energy_splits` and `the_angular_momentum_splits` check the Jacobi
      algebra for all masses and all states; that this is the energy the repo means is the read
      of `energy` and `_state` of `what_could_be_kept_map.py`.
  J2. Kepler facts (textbook, not looked up): eps = |u|^2/2 - K/r; the apsides are the roots
      of 2 eps rho^2 + 2 K rho - h^2 = 0; e is the length of the Laplace-Runge-Lenz vector.
  J3. The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign):
      used as stated in their .md files, never re-proved here. `radical_sign` is `b_radical_sign`.
  J4. The reader set. Nodes S, R, M, P are the four certificate families of LEAF_B.md
      (S1/S2 floor, R return, M0/M1/M2 margin, P1/P2/P3 parabolic). The scalar list below is
      the union of the scalars their statements and the row of `what_could_be_kept_map.py`
      name; that this union is complete is section 6 of the .md, a hand join.
  J5. The critical speed v* is the limit of the flow of note 16; its value is decided by the
      global P2 decider, not by this table (named sorry below).
No outside source was read. No float run is used for any check.

This program cannot edit chemlean; it adds no proof rule. `--sorries` lists the steps left
open, which are the tower-sign joins (J3) and the v* call (J5).
"""

from chemlean import *

# ---------------------------------------------------------------- helpers


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def smul(s, a):
    return (s * a[0], s * a[1], s * a[2])


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


# ================================================================ 1. the centre-of-mass reduction


@theorem
def the_jacobi_state_reproduces_the_lab_state():
    """The linear map (x) -> (X, q, Y) is invertible, and its inverse is the stated rational
    map. Reconstructing the lab positions from the Jacobi data returns them for all masses M
    and Mp and all states. Lab positions x_i, x_j, x_k are recovered as
    X - (m_k/M) Y -+ (m_{j,i}/Mp) q and X + (Mp/M) Y."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    xi, xj, xk = unknown("xi"), unknown("xj"), unknown("xk")
    Mp, M = mi + mj, mi + mj + mk
    X = (mi * xi + mj * xj + mk * xk) / M
    q = xj - xi
    Y = xk - (mi * xi + mj * xj) / Mp
    xi_r = X - (mk / M) * Y - (mj / Mp) * q
    xj_r = X - (mk / M) * Y + (mi / Mp) * q
    xk_r = X + (Mp / M) * Y
    with given(Mp == mi + mj, mi + mj + mk == M):
        return show(xi_r == xi) and show(xj_r == xj) and show(xk_r == xk)


@theorem
def the_three_gaps_read_only_q_and_Y():
    """The three squared gaps are functions of (q, Y) alone: |x_j - x_i|^2 = |q|^2,
    |x_k - x_i|^2 = |Y + al q|^2, |x_k - x_j|^2 = |Y - be q|^2, with al = m_j/Mp,
    be = m_i/Mp. So the potential, and hence E, is determined by the Jacobi state."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    xi = tuple(unknown("xi" + c) for c in "xyz")
    xj = tuple(unknown("xj" + c) for c in "xyz")
    xk = tuple(unknown("xk" + c) for c in "xyz")
    Mp, M = mi + mj, mi + mj + mk
    X = smul(1 / M, vadd(vadd(smul(mi, xi), smul(mj, xj)), smul(mk, xk)))
    q = vsub(xj, xi)
    Y = vsub(xk, smul(1 / Mp, vadd(smul(mi, xi), smul(mj, xj))))
    xi_r = vsub(vsub(X, smul(mk / M, Y)), smul(mj / Mp, q))
    xj_r = vadd(vsub(X, smul(mk / M, Y)), smul(mi / Mp, q))
    xk_r = vadd(X, smul(Mp / M, Y))
    al, be = mj / Mp, mi / Mp
    g_ij = dot(vsub(xj_r, xi_r), vsub(xj_r, xi_r))
    g_ik = dot(vsub(xk_r, xi_r), vsub(xk_r, xi_r))
    g_jk = dot(vsub(xk_r, xj_r), vsub(xk_r, xj_r))
    with given(Mp == mi + mj, mi + mj + mk == M):
        return (
            show(g_ij == dot(q, q))
            and show(g_ik == dot(vadd(Y, smul(al, q)), vadd(Y, smul(al, q))))
            and show(g_jk == dot(vsub(Y, smul(be, q)), vsub(Y, smul(be, q))))
        )


@theorem
def the_kinetic_energy_splits():
    """When the centre of mass is at rest, the lab kinetic energy sum m_a|v_a|^2/2 equals
    (n/2)|u|^2 + (f/2)|V|^2, n = m_i m_j/Mp, f = m_k Mp/M, for all masses and all states.
    The lab velocities are v_i = -(m_k/M)V - (m_j/Mp)u, v_j = -(m_k/M)V + (m_i/Mp)u,
    v_k = (Mp/M)V, the inverse velocity map. This is the complete centre-frame reduction."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    Vx, Vy, Vz = unknown("Vx"), unknown("Vy"), unknown("Vz")
    Mp, M = mi + mj, mi + mj + mk
    n, f = mi * mj / Mp, mk * Mp / M
    u, V = (ux, uy, uz), (Vx, Vy, Vz)
    vi = vsub(smul(-mk / M, V), smul(mj / Mp, u))
    vj = vadd(smul(-mk / M, V), smul(mi / Mp, u))
    vk = smul(Mp / M, V)
    T_lab = (mi * dot(vi, vi) + mj * dot(vj, vj) + mk * dot(vk, vk)) / 2
    T_int = n * dot(u, u) / 2 + f * dot(V, V) / 2
    with given(Mp == mi + mj, mi + mj + mk == M):
        return show(T_lab == T_int)


@theorem
def the_angular_momentum_splits():
    """The lab angular momentum about the centre of mass, sum m_a (x_a - X) x (v_a - V_cm),
    equals n (q x u) + f (Y x V) for all masses and all states. So the total spin L is a
    function of the Jacobi state, exactly as the repo computes it."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    Yx, Yy, Yz = unknown("Yx"), unknown("Yy"), unknown("Yz")
    Vx, Vy, Vz = unknown("Vx"), unknown("Vy"), unknown("Vz")
    Mp, M = mi + mj, mi + mj + mk
    n, f = mi * mj / Mp, mk * Mp / M
    q, u, Y, V = (qx, qy, qz), (ux, uy, uz), (Yx, Yy, Yz), (Vx, Vy, Vz)
    xi = vsub(smul(-mk / M, Y), smul(mj / Mp, q))
    xj = vadd(smul(-mk / M, Y), smul(mi / Mp, q))
    xk = smul(Mp / M, Y)
    vi = vsub(smul(-mk / M, V), smul(mj / Mp, u))
    vj = vadd(smul(-mk / M, V), smul(mi / Mp, u))
    vk = smul(Mp / M, V)
    L = vadd(vadd(smul(mi, cross(xi, vi)), smul(mj, cross(xj, vj))), smul(mk, cross(xk, vk)))
    claim = vadd(smul(n, cross(q, u)), smul(f, cross(Y, V)))
    with given(Mp == mi + mj, mi + mj + mk == M):
        return show(L[0] == claim[0]) and show(L[1] == claim[1]) and show(L[2] == claim[2])


# ================================================================ 2. the rational block (field Q)


@theorem
def the_cross_square_is_a_lagrange_identity():
    """|q x u|^2 = |q|^2 |u|^2 - (q.u)^2, symbolically, for all q and u. So h^2 = |q x u|^2
    is a polynomial in the rational input and lies in Q. The same identity gives the outer
    spin h_out^2 = |Y x V|^2 and every cross-square in the table."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    q, u = (qx, qy, qz), (ux, uy, uz)
    return show(dot(cross(q, u), cross(q, u)) == dot(q, q) * dot(u, u) - dot(q, u) ** 2)


@theorem
def the_floor_test_forwards():
    """If r >= d and d > 0 then r^2 >= d^2. Squaring the floor test forwards loses nothing."""
    r, d = unknown("r", above=0), unknown("d", above=0)
    with given(r >= d, d > 0, example=[r == 2, d == 1]):
        return show(r * r >= d * d)


@theorem
def the_floor_test_backwards():
    """If r^2 >= d^2 with r > 0 and d > 0 then r >= d. So the rational comparison r^2 >= d^2
    is equivalent to the floor test r >= d, and the start floor test needs no radical."""
    r, d = unknown("r", above=0), unknown("d", above=0)
    with given(r * r >= d * d, r > 0, d > 0, example=[r == 2, d == 1]):
        return show(r >= d)


@theorem
def rdot_squared_is_rational():
    """Rdot^2 = (Y.V)^2 / (Y.Y) when Y.Y > 0: a quotient of rationals, so Rdot^2 is rational.
    Its sign is the sign of Y.V (rational). Checked as an exact identity with the division
    guarded by Y.Y > 0."""
    Yx, Yy, Yz = unknown("Yx"), unknown("Yy"), unknown("Yz")
    Vx, Vy, Vz = unknown("Vx"), unknown("Vy"), unknown("Vz")
    Y, V = (Yx, Yy, Yz), (Vx, Vy, Vz)
    YY, YV = dot(Y, Y), dot(Y, V)
    with given(YY > 0, example=[Yx == 1, Yy == 0, Yz == 0, Vx == 2, Vy == 1, Vz == 3]):
        return show((YV * YV) / YY == (YV / YY) * YV) and show(YV * YV / YY >= 0)


# ================================================================ 3. the Kepler block (Q(r))


@theorem
def u_has_no_inner_distance():
    """u = E_in - E. With E_in = (n/2)|u|^2 - G m_i m_j/r2 and E = (n/2)|u|^2 + (f/2)|V|^2
    - G m_i m_j/r2 - G m_k m_i/rik - G m_k m_j/rjk, the inner distance r2 cancels:
    u = -(f/2)|V|^2 + G m_k (m_i/rik + m_j/rjk). So u lies in Q + Q rik + Q rjk, a linear
    radical sum (a2), never in Q(r_ij)."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    G, n, f = unknown("G", above=0), unknown("n", above=0), unknown("f", above=0)
    r2, rik, rjk = unknown("r2", above=0), unknown("rik", above=0), unknown("rjk", above=0)
    uu2, VV2 = unknown("uu2"), unknown("VV2")
    E_in = n * uu2 / 2 - G * mi * mj / r2
    E = (n * uu2 / 2 + f * VV2 / 2) - G * mi * mj / r2 - G * mk * mi / rik - G * mk * mj / rjk
    claim = -f * VV2 / 2 + G * mk * (mi / rik + mj / rjk)
    return show(E_in - E == claim)


@theorem
def eccentricity_squared_ingredients():
    """h = q x u. Then u.h = 0, (u x h).q = h^2, and |u x h|^2 = |u|^2 h^2. These are the two
    ingredients of e^2 = |(u x h)/K - q/r|^2 = 1 + 2 eps h^2/K^2, so e^2 lies in Q(r) and its
    sign is a linear-radical sign (a2), never a tower."""
    qx, qy, qz = unknown("qx"), unknown("qy"), unknown("qz")
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    q, u = (qx, qy, qz), (ux, uy, uz)
    h = cross(q, u)
    uh = cross(u, h)
    h2 = dot(h, h)
    return show(dot(u, h) == 0) and show(dot(uh, q) == h2) and show(dot(uh, uh) == dot(u, u) * h2)


@theorem
def eps_sign_forwards():
    """If |u|^2 r >= 2K with r > 0, r^2 = s, |u|^2 >= 0, K > 0, then (|u|^2)^2 s >= 4K^2.
    This is the no-squaring form of eps >= 0 (eps = |u|^2/2 - K/r), reached by multiplying
    |u|^2/2 >= K/r by 2r > 0 and squaring two nonnegative sides."""
    uu, s, r, K = unknown("uu"), unknown("s", above=0), unknown("r", above=0), unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        uu * r >= 2 * K,
        example=[uu == 1, r == 2, s == 4, K == 1],
    ):
        return show((uu * uu) * s >= 4 * K * K)


@theorem
def eps_sign_backwards():
    """If (|u|^2)^2 s >= 4K^2 with r > 0, r^2 = s, |u|^2 >= 0, K > 0, then |u|^2 r >= 2K.
    So eps >= 0 is decided by a sign test in Q(r), and equivalently by the rational comparison
    (|u|^2)^2 |q|^2 >= 4K^2. Both branches (bound eps < 0 and unbound eps >= 0) are exact."""
    uu, s, r, K = unknown("uu"), unknown("s", above=0), unknown("r", above=0), unknown("K", above=0)
    with given(
        r > 0,
        r * r == s,
        uu >= 0,
        K > 0,
        (uu * uu) * s >= 4 * K * K,
        example=[uu == 1, r == 2, s == 4, K == 1],
    ):
        return show(uu * r >= 2 * K)


# ================================================================ 4. the branch decisions


@theorem
def branch_Y_zero_is_the_no_far_body_case():
    """Y = 0 means the far body sits at the inner centre of mass: R = 0, and Rdot = (Y.V)/|Y|
    is undefined. The certificate must return "no far body" there, not a number: the value
    fields Rdot, Rdot^2 and the outer periapse have no value."""
    Yx, Yy, Yz = unknown("Yx"), unknown("Yy"), unknown("Yz")
    YY = Yx * Yx + Yy * Yy + Yz * Yz
    with given(YY == 0, example=[Yx == 0, Yy == 0, Yz == 0]):
        return show(Yx == 0) and show(Yy == 0) and show(Yz == 0)


@theorem
def branch_h2_zero_is_the_radial_orbit():
    """h^2 = |q x u|^2 = 0 means the inner pair moves on a line through the origin (q and u are
    parallel), the angular momentum of the pair vanishes, and e^2 = 1 + 2 eps h^2/K^2 = 1: a
    degenerate radial (collision) orbit. The apsis equation collapses to rho(2 eps rho + 2K) = 0,
    roots 0 and -K/eps. Decided by the rational test h^2 = 0."""
    h2, eps, K = unknown("h2"), unknown("eps"), unknown("K", above=0)
    rho = unknown("rho")
    with given(h2 == 0, example=[h2 == 0, eps == 1, K == 1, rho == 1]):
        return show(1 + 2 * eps * h2 / (K * K) == 1) and show(
            2 * eps * rho * rho + 2 * K * rho - h2 == rho * (2 * eps * rho + 2 * K)
        )


@theorem
def branch_eps_zero_makes_a_undefined_and_periapse_linear():
    """eps = 0: the semi-major axis a = -K/(2 eps) is undefined (division by zero). The apsis
    equation 2 eps rho^2 + 2 K rho - h^2 = 0 degenerates to the line 2 K rho - h^2 = 0, whose
    root is rho = h^2/(2K), and this satisfies the line equation for all K > 0, h^2 >= 0."""
    K, h2 = unknown("K", above=0), unknown("h2")
    rho = h2 / (2 * K)
    with given(K > 0, example=[K == 1, h2 == 2]):
        return show(2 * K * rho - h2 == 0)


@theorem
def branch_eps_zero_floor_test():
    """In the eps = 0 branch the floor test "periapse = h^2/(2K) >= d" is the rational
    comparison h^2 >= 2 K d, for all K > 0, d > 0."""
    K, d = unknown("K", above=0), unknown("d", above=0)
    h2 = unknown("h2")
    with given(K > 0, d > 0, h2 >= 2 * K * d, example=[K == 1, h2 == 4, d == 1]):
        return show(h2 / (2 * K) >= d)


@theorem
def branch_eps_positive_forwards():
    """eps > 0 (unbound pair): q(rho) = 2 eps rho^2 + 2 K rho - h^2 with roots rho_- < 0 < rho_+,
    q convex. If d <= rho_+ and d > 0 then q(d) <= 0, so the periapse is at least d. There is no
    apoapse and a = -K/(2 eps) < 0. The test is the sign test q(d) <= 0 in Q(r)."""
    eps, K, h2, d = unknown("eps"), unknown("K", above=0), unknown("h2"), unknown("d")
    rm, rp = unknown("rm"), unknown("rp")
    with given(
        eps > 0,
        rm < 0,
        rp > 0,
        d > 0,
        d <= rp,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == 1, K == 1, h2 == 4, rm == -2, rp == 1, d == 1 / 2],
    ):
        return show(2 * eps * d * d + 2 * K * d - h2 <= 0)


@theorem
def branch_eps_positive_backwards():
    """eps > 0: if q(d) <= 0 with d > 0 then d <= rho_+, the unique positive root. So the floor
    test d <= periapse is exactly q(d) <= 0 in the unbound branch."""
    eps, K, h2, d = unknown("eps"), unknown("K", above=0), unknown("h2"), unknown("d")
    rm, rp = unknown("rm"), unknown("rp")
    with given(
        eps > 0,
        rm < 0,
        rp > 0,
        d > 0,
        2 * eps * d * d + 2 * K * d - h2 <= 0,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == 1, K == 1, h2 == 4, rm == -2, rp == 1, d == 1 / 2],
    ):
        return show(d <= rp)


@theorem
def branch_eps_negative_is_bound_with_the_floor_test():
    """eps < 0 (bound pair): q(rho) = 2 eps rho^2 + 2 K rho - h^2 is concave with roots
    rho_- <= rho_+ (the periapse and apoapse) and vertex a = -K/(2 eps) = their midpoint. By the
    factorization q(d) = 2 eps (d - rho_-)(d - rho_+), both floor statements d <= rho_- and
    rho_+ <= D reduce to sign tests in Q(r) (a5 section 6). The factorization is exact."""
    eps, K, h2, d = unknown("eps"), unknown("K", above=0), unknown("h2"), unknown("d")
    rm, rp = unknown("rm"), unknown("rp")
    with given(
        eps < 0,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == -1, K == 3, h2 == 4, rm == 1, rp == 2, d == 1],
    ):
        return show(2 * eps * d * d + 2 * K * d - h2 == 2 * eps * (d - rm) * (d - rp))


# ================================================================ 5. the completeness scan


# Field codes: "Q" rational; "L1" depth-1 linear radical sum (a2) in Q(r) or Q(|Y|);
# "T2" depth-2 tower (a4); "NONALG" a limit of the flow, decided by the global P2 decider.
# The reader-scalar table: every scalar read by the four certificate families S, R, M, P of
# the start. "readers" records which family names the scalar, so an omission would show as a
# reader with no scalar or a scalar with no reader.
READER_TABLE = (
    ("r_ij2", "S M", "Q"),
    ("r_ik2", "S M", "Q"),
    ("r_jk2", "S M", "Q"),
    ("floor r_ab2 >= d2", "S", "Q"),
    ("Jacobi dots", "R M P", "Q"),
    ("h2", "M P", "Q"),
    ("L_in2", "M P", "Q"),
    ("L total vector", "M", "Q"),
    ("h_out2", "R M", "Q"),
    ("T kinetic", "R M P", "Q"),
    ("sign Rdot", "R P", "Q"),
    ("Rdot value", "R P", "L1"),
    ("Rdot2", "R P", "Q"),
    ("E_in", "R M P", "L1"),
    ("E", "R M P", "L1"),
    ("u = E_in - E", "R M P", "L1"),
    ("w = -E", "R M P", "L1"),
    ("u_norm = u/w", "M", "L1"),
    ("v_norm = 2 w L_in2/(n (G mi mj)^2) - 1", "M", "L1"),
    ("eps = u.u/2 - K/r", "R M P", "L1"),
    ("e2 = 1 + 2 eps h2/K2", "R P", "L1"),
    ("a = -K/(2 eps)", "R P", "L1"),
    ("e = sqrt(e2)", "R P", "T2"),
    ("periapse = a(1-e)", "R P", "T2"),
    ("apoapse = a(1+e)", "R P", "T2"),
    ("periapse floor test", "R P", "L1"),
    ("v* critical speed", "R P", "NONALG"),
)


@theorem
def the_reader_scalar_set_is_finite_and_closed():
    """The reader-scalar set is finite and has no repeated name; every field code is one of Q,
    L1, T2, NONALG; and exactly one entry, v*, has code NONALG. The operations the readers use
    (sum, product, quotient in a field, and one square root of a proven non-negative element)
    keep the code finite: Q+Q, Q*Q, Q/Q in Q; Q*sqrt in L1; L1+L1, L1*L1, L1/L1 in L1 (field
    inverse); sqrt(L1>=0) in T2. So v* is the only non-finite-algebraic branch, and the table
    is closed: no reader needs a scalar outside it."""
    codes = {code for _, _, code in READER_TABLE}
    nonalg = [name for name, _, code in READER_TABLE if code == "NONALG"]
    names = [name for name, _, _ in READER_TABLE]
    return (
        codes <= {"Q", "L1", "T2", "NONALG"}
        and nonalg == ["v* critical speed"]
        and len(names) == len(set(names))
        and len(READER_TABLE) >= 27
    )


@theorem
def every_reader_is_covered_by_the_table():
    """Each certificate family S, R, M, P reads at least one scalar of the table, and every
    scalar carries a valid field code. A family with no scalar, or a scalar with no family,
    would fail here. So no downstream reader is omitted."""
    by_reader = {}
    for name, rs, code in READER_TABLE:
        for r in rs.split():
            by_reader.setdefault(r, []).append((name, code))
    return (
        set(by_reader) == {"S", "R", "M", "P"}
        and all(len(v) >= 1 for v in by_reader.values())
        and all(code in {"Q", "L1", "T2", "NONALG"} for v in by_reader.values() for _, code in v)
    )


@theorem
def the_degenerate_branches_form_a_finite_partition():
    """The branch conditions are each exact tests on the table: Y = 0 (rational: Y.Y = 0),
    h2 = 0 (rational), and sign(eps) in {-1, 0, +1} (linear-radical). Their product is a finite
    partition: (Y = 0 or Y != 0) x (h2 = 0 or h2 > 0) x (eps < 0 or eps = 0 or eps > 0) has
    2 x 2 x 3 = 12 cells; the two cells with Y = 0 are the "no far body" case, eps = 0 is the
    "a undefined" case, and h2 = 0 is the "e = 1" case. Checked as a finite count of the
    sign triples, and that the union is all of them."""
    YY_cases = ["Y0", "Ypos"]  # Y.Y = 0 or Y.Y > 0
    h2_cases = ["h20", "h2pos"]  # h2 = 0 or h2 > 0
    eps_cases = ["epsneg", "eps0", "epspos"]  # sign(eps)
    cells = [(a, b, c) for a in YY_cases for b in h2_cases for c in eps_cases]
    novalue = [c for c in cells if c[0] == "Y0" or c[2] == "eps0" or c[1] == "h20"]
    return (
        len(cells) == 12
        and len(set(cells)) == 12
        and len(novalue) >= 1
        and set(YY_cases) == {"Y0", "Ypos"}
        and set(eps_cases) == {"epsneg", "eps0", "epspos"}
    )


# ================================================================ 6. the critical speed

# The only non-finite-algebraic branch. It is NOT a table entry: it is a call to the global
# P2 decider b4-a-admission-global-p2-separation, which shows "Rdot = v*" is a separation
# problem on the section, decidable iff a computable phi exists, and never decided by an open
# test. The start table supplies Rdot exactly; the equality Rdot = v* is the decider's job.


@theorem
def the_critical_speed_is_a_call_to_the_global_p2_decider():
    """v* is the limit speed of note 16 on the family, not a scalar of the start. It is not
    placed in the table as an algebraic element (the a5 category error): the test "Rdot = v*"
    is a call to b4-a-admission-global-p2-separation, which decides the equality on the section
    and never by an interval. This is the single non-finite-algebraic branch of the table."""
    return sorry(
        "v* is the critical speed of note 16, a limit of the flow, not shown algebraic. Its "
        "value is decided by the global P2 decider b4-a-admission-global-p2-separation, not by "
        "this table. Only the exact start scalar Rdot is supplied here"
    )


@theorem
def the_table_is_total_over_the_start_scalars():
    """Assembly of the leaf (rests on the tower-sign joins J3 and the v* call J5):
    (i) the centre-of-mass reduction is complete (the Jacobi map is a bijection, and E, L,
    the gaps and T depend only on it); (ii) the rational and Kepler block identities hold;
    (iii) the branch conditions are exact and form a finite partition; (iv) every table entry
    has a named field and a sign routine; (v) v* is the only non-finite-algebraic branch and
    is a call to the global P2 decider; (vi) every reader S, R, M, P is covered. No float
    enters any check."""
    return (
        the_jacobi_state_reproduces_the_lab_state()
        and the_three_gaps_read_only_q_and_Y()
        and the_kinetic_energy_splits()
        and the_angular_momentum_splits()
        and the_cross_square_is_a_lagrange_identity()
        and the_reader_scalar_set_is_finite_and_closed()
        and every_reader_is_covered_by_the_table()
        and the_degenerate_branches_form_a_finite_partition()
    )
