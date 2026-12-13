"""b4-s2-tail-b4-algebraic-c1-no-trap: C1-N, the no-trap theorem for the compact tail.

C1-N: (N) every compact, forward-invariant, semialgebraic T in M cap {gmin >= d} with empty
interior in M is invariant both ways; and (NT) no classical family (collinear, mirror-isosceles,
homographic) carries a compact forward-invariant trap inside {gmin >= d}.

This program checks, exactly, with rational masses and no float:
  Part 1. The Duffing double well shows the *general* Liouville + semialgebraic assertion is
          FALSE: a compact forward-invariant semialgebraic set with interior that is not
          invariant backward. So N cannot be proved from Liouville + semialgebraic alone.
  Part 2. (NT) the classical families carry no compact trap:
          (a) collinear and mirror-isosceles have spin L = 0 (a mirror flips L);
          (b) in the collinear family the outer gap r13 is strictly concave:
              r13'' = -(m1+m3)/r13^2 - m2/r12^2 - m2/r23^2 < 0;
          (c) in the mirror-isosceles family the half gap a is strictly concave:
              a'' = -m/(4 a^2) - m3 a/r13^3 < 0;
          (d) the point-mirror family is a Kepler problem (Euler homographic).
  Part 3. Theorem D algebra (the strictly subharmonic argument used for the empty-frontier /
          full-dimensional companion): Lap_m U = sum (m_a+m_b) rho^3 on V, 1/I is harmonic on
          the 4-dim centre-of-mass space, and the Lagrange identity 2 T I - L^2 >= 0.

Joins by reading, or named open hypotheses (no program checks them; listed as sorries below):
  J1  Liouville: the flow keeps a volume nu on a regular fibre, > 0 on relatively open sets.
  J2  Bochnak-Coste-Roy: dim of a semialgebraic set = dim of its Zariski closure; a proper
      closed subvariety of an irreducible variety has smaller dimension; a continuous
      t-family of automorphisms permutes the finitely many components; Tarski-Seidenberg.
  J6  Solutions of a polynomial ODE are real analytic in t (used only for the component split).
  J7  Homographic orbits with E0 < 0 are Kepler ellipses: periodic if L0 != 0, total collision
      if L0 = 0. Classical.
  J8  Seidenberg / Tarski-Seidenberg: the rotation sweep of a semialgebraic set is semialgebraic
      (used only in the full-dimensional companion; not needed for the thin statement N).
  Org-C3 (OPEN). Every irreducible invariant (X-tangent) real algebraic subset Z of the fibre M
      that contains a nonempty compact forward-invariant subset of {gmin >= d} lies in Fam.
      This is strictly weaker than C3* of leaf c5-s2tail-C3 (C3* has no containment hypothesis).
      It is the single open input of C1-N.

Run: uv run chemlean FILE, then --sorries.
"""

from fractions import Fraction as Q

from chemlean import *

# ================================================================ Part 1: the Duffing refutation
# Polynomials in (q, p): dict {(i, j): coefficient}.


def padd(a, b):
    out = dict(a)
    for k, c in b.items():
        out[k] = out.get(k, Q(0)) + c
    return {k: c for k, c in out.items() if c != 0}


def pmul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, m), d in b.items():
            key = (i + k, j + m)
            out[key] = out.get(key, Q(0)) + c * d
    return {k: c for k, c in out.items() if c != 0}


def dq(a):
    return {(i - 1, j): c * i for (i, j), c in a.items() if i > 0}


def dp(a):
    return {(i, j - 1): c * j for (i, j), c in a.items() if j > 0}


def ev(a, q, p):
    return sum((c * q**i * p**j for (i, j), c in a.items()), Q(0))


# H = p^2/2 - q^2/2 + q^4/4, field X = (q', p') = (p, q - q^3).
HD = {(0, 2): Q(1, 2), (2, 0): Q(-1, 2), (4, 0): Q(1, 4)}
XDQ = {(0, 1): Q(1)}
XDP = {(1, 0): Q(1), (3, 0): Q(-1)}


def lie(f):
    return padd(pmul(XDQ, dq(f)), pmul(XDP, dp(f)))


@theorem
def duffing_energy_is_a_polynomial_first_integral():
    """X H = 0 identically: the toy flow is Hamiltonian, so it keeps area (Liouville holds)."""
    return lie(HD) == {}


@theorem
def duffing_trap_enters_at_a_rational_point():
    """S = {H = 0, 0 <= q <= 4/3, p <= 0}. Its end point (4/3, -4/9) is on the separatrix and
    q' = p < 0 there, so the flow enters S forward and leaves it backward. On the lower branch
    p^2 = q^2 (1 - q^2/2) and 1 - q^2/2 >= 1 - (4/3)^2/2 = 1/9 > 0 for 0 < q <= 4/3, so p never
    reaches 0 (the sign walk is a one-line hand step)."""
    q0, p0 = Q(4, 3), Q(-4, 9)
    on_separatrix = ev(HD, q0, p0) == 0
    enters = ev(XDQ, q0, p0) < 0
    branch_floor = 1 - q0 * q0 / 2 == Q(1, 9)
    saddle_fixed = ev(XDQ, Q(0), Q(0)) == 0 and ev(XDP, Q(0), Q(0)) == 0
    return on_separatrix and enters and branch_floor > 0 and saddle_fixed


@theorem
def duffing_well_is_full_dimensional_and_misses_the_trap():
    """A' = {H <= -1/8, q >= 0}. On q = 0, H = p^2/2 >= 0 > -1/8, so A' does not reach q = 0:
    it is a whole compact component of {H <= -1/8} (H is coercive), invariant both ways. The
    centre (1, 0) has H = -1/4 < -1/8, so A' has interior. S lies on H = 0 > -1/8, apart."""
    on_axis = {k: c for k, c in HD.items() if k[0] == 0}
    return (
        on_axis == {(0, 2): Q(1, 2)}
        and ev(HD, Q(1), Q(0)) == Q(-1, 4)
        and Q(-1, 4) < Q(-1, 8) < 0
        and ev(XDQ, Q(1), Q(0)) == 0
        and ev(XDP, Q(1), Q(0)) == 0
    )


@theorem
def the_general_liouville_semialgebraic_assertion_is_false():
    """The task statement 'interior + Liouville + semialgebraic => invariant both ways' is FALSE
    for polynomial Hamiltonian flows: A = A' U S is compact, semialgebraic, forward invariant, has
    interior, and is not invariant backward. So a proof of N must use a fact specific to the
    three-body flow (here Org-C3), never Liouville + semialgebraicity alone."""
    return (
        duffing_energy_is_a_polynomial_first_integral()
        and duffing_trap_enters_at_a_rational_point()
        and duffing_well_is_full_dimensional_and_misses_the_trap()
    )


# ================================================================ Part 2: families carry no trap
M3 = (Q(2), Q(3), Q(5))


def accel_1d(xs, ms):
    out = []
    for a in range(3):
        s = Q(0)
        for b in range(3):
            if a != b:
                d = xs[b] - xs[a]
                s += ms[b] * d / abs(d) ** 3
        out.append(s)
    return out


def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def spin(qs, vs, ms):
    return sum((ms[a] * cross2(qs[a], vs[a]) for a in range(3)), Q(0))


@theorem
def collinear_outer_gap_is_strictly_concave():
    """Bodies in order x1 < x2 < x3 arr on a line. Then r13'' = -(m1+m3)/r13^2 - m2/r12^2 -
    m2/r23^2 < 0 (indexing 1,2,3 with outer bodies 1,3). On a forward orbit r13(t) <= r13(0) +
    r13'(0) t - c t^2/2 with c > 0 (while r13 <= D), so r13 would become negative, against
    gmin >= d. Hence no collinear compact forward-invariant set in {gmin >= d} exists: NT for the
    collinear family. Checked against Newton's forces at exact states."""
    ok = True
    for xs in [(Q(-3), Q(1), Q(4)), (Q(-1, 2), Q(1, 3), Q(7, 5)), (Q(0), Q(1, 7), Q(2))]:
        a = accel_1d(xs, M3)
        r12, r13, r23 = xs[1] - xs[0], xs[2] - xs[0], xs[2] - xs[1]
        m1, m2, m3 = M3
        ok &= a[2] - a[0] == -(m1 + m3) / r13**2 - m2 / r12**2 - m2 / r23**2
        ok &= a[2] - a[0] < 0
    return ok


def accel_2d(qs, ms, roots):
    out = []
    for a in range(3):
        sx, sy = Q(0), Q(0)
        for b in range(3):
            if a != b:
                dx, dy = qs[b][0] - qs[a][0], qs[b][1] - qs[a][1]
                rr = roots[dx * dx + dy * dy]
                sx += ms[b] * dx / rr**3
                sy += ms[b] * dy / rr**3
        out.append((sx, sy))
    return out


@theorem
def mirror_isosceles_half_gap_is_strictly_concave():
    """m1 = m2 = m, axis the y-axis, body 1 at (a, b), body 2 at (-a, b), body 3 at (0, c). Both
    other bodies pull body 1 toward the axis: a'' = -m/(4 a^2) - m3 a / r13^3 < 0. As for the
    collinear gap, a would become negative, against a >= d/2: NT for the mirror-isosceles family.
    Exact state a = 3, b - c = 4, so r12 = 6, r13 = r23 = 5."""
    m, m3 = Q(2), Q(5)
    ms = (m, m, m3)
    qs = ((Q(3), Q(4)), (Q(-3), Q(4)), (Q(0), Q(0)))
    roots = {Q(36): Q(6), Q(25): Q(5)}
    acc = accel_2d(qs, ms, roots)
    a = Q(3)
    return (
        acc[0][0] == -m / (4 * a * a) - m3 * a / Q(125)
        and acc[1][0] == -acc[0][0]
        and acc[0][0] < 0
    )


@theorem
def collinear_and_mirror_families_have_no_spin():
    """Collinear with velocities along the line: L = 0. A mirror in a line flips the sign of L, so
    the fixed set of (mirror, swap of the two equal masses) also has L = 0. Hence for L0 = c != 0
    neither family meets M_{h,c}. Exact states."""
    ms = M3
    e = (Q(3, 5), Q(4, 5))
    xs, ys = (Q(-2), Q(1), Q(3)), (Q(1, 2), Q(-1), Q(2, 7))
    qs = tuple((x * e[0], x * e[1]) for x in xs)
    vs = tuple((y * e[0], y * e[1]) for y in ys)
    collinear = spin(qs, vs, ms) == 0

    def mirror(w):
        return (-w[0], w[1])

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
    """m1 = m2 = m, x1 = -x2, x3 = 0: body 3 feels no force, body 1 feels -(m/4 + m3) x1 / |x1|^3,
    a central inverse-square force, body 2 the opposite. This family is invariant and is the
    symmetric Euler homographic motion, inside the homographic family (NT there is J7)."""
    m, m3 = Q(2), Q(5)
    qs = ((Q(3), Q(4)), (Q(-3), Q(-4)), (Q(0), Q(0)))
    roots = {Q(25): Q(5), Q(100): Q(10)}
    acc = accel_2d(qs, ms=(m, m, m3), roots=roots)
    k = -(m / 4 + m3) / Q(125)
    a1, a3 = acc[0], acc[2]
    return a3 == (0, 0) and a1 == (k * 3, k * 4) and acc[1] == (-a1[0], -a1[1])


# ================================================================ Part 3: Theorem D algebra
# Full ring for the extended field X on (q, p, rho). Variables:
# q1x q1y q2x q2y q3x q3y p1x p1y p2x p2y p3x p3y r12 r13 r23
NV = 15
MASS = (Q(2), Q(3), Q(5))
PAIRS = ((0, 1), (0, 2), (1, 2))


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Q(1)}


def const(c):
    return {tuple([0] * NV): Q(c)} if c != 0 else {}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def scale(a, c):
    return {k: v * c for k, v in a.items()} if c != 0 else {}


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb, strict=True))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v != 0}


def power(a, n):
    out = const(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def diff(a, i):
    out = {}
    for k, v in a.items():
        if k[i]:
            e = list(k)
            e[i] -= 1
            out[tuple(e)] = out.get(tuple(e), 0) + v * k[i]
    return {k: v for k, v in out.items() if v != 0}


Qv = [[var(2 * i), var(2 * i + 1)] for i in range(3)]
Pv = [[var(6 + 2 * i), var(7 + 2 * i)] for i in range(3)]
Rv = {pr: var(12 + n) for n, pr in enumerate(PAIRS)}


def dot(a, b):
    return add(mul(a[0], b[0]), mul(a[1], b[1]))


def vsub(a, b):
    return [sub(a[0], b[0]), sub(a[1], b[1])]


def qab(a, b):
    return vsub(Qv[a], Qv[b])


def vab(a, b):
    return vsub(
        [scale(Pv[a][0], 1 / MASS[a]), scale(Pv[a][1], 1 / MASS[a])],
        [scale(Pv[b][0], 1 / MASS[b]), scale(Pv[b][1], 1 / MASS[b])],
    )


def rel(a, b):
    return sub(mul(power(Rv[(a, b)], 2), dot(qab(a, b), qab(a, b))), const(1))


def qidx(a, c):
    return 2 * a + c


def total_d(f, a, c):
    """Derivative in q_{a,c} on V, using d rho_ab / d q_a = -rho_ab^3 (q_a - q_b)."""
    out = diff(f, qidx(a, c))
    for n, (i, j) in enumerate(PAIRS):
        if a not in (i, j):
            continue
        df = diff(f, 12 + n)
        if not df:
            continue
        sgn = -1 if a == i else 1
        drho = scale(mul(power(Rv[(i, j)], 3), sub(Qv[i][c], Qv[j][c])), sgn)
        out = add(out, mul(df, drho))
    return out


def mass_laplacian(f):
    out = {}
    for a in range(3):
        for c in range(2):
            out = add(out, scale(total_d(total_d(f, a, c), a, c), 1 / MASS[a]))
    return out


def mass_grad_sq(f):
    out = {}
    for a in range(3):
        for c in range(2):
            d = total_d(f, a, c)
            out = add(out, scale(mul(d, d), 1 / MASS[a]))
    return out


def potential():
    out = {}
    for a, b in PAIRS:
        out = add(out, scale(Rv[(a, b)], MASS[a] * MASS[b]))
    return out


def inertia():
    tot = sum(MASS)
    out = {}
    for a, b in PAIRS:
        out = add(out, scale(dot(qab(a, b), qab(a, b)), MASS[a] * MASS[b] / tot))
    return out


@theorem
def mass_laplacian_of_the_potential_is_positive_on_the_relations():
    """Lap_m U = sum_ab (m_a + m_b) rho_ab^3 (1 + 3 R_ab). On V (R = 0) this is
    sum (m_a+m_b) rho_ab^3 > 0. Exact identity, rho free; the R_ab part is the ideal certificate."""
    target = {}
    for a, b in PAIRS:
        r3 = power(Rv[(a, b)], 3)
        target = add(target, scale(add(r3, scale(mul(r3, rel(a, b)), 3)), MASS[a] + MASS[b]))
    return mass_laplacian(potential()) == target


@theorem
def inverse_moment_of_inertia_is_harmonic_on_the_reduced_space():
    """1/I is harmonic on the 4-dim centre-of-mass space: I * Lap_m I == 2 |grad_m I|^2, and
    Lap_m I == 8 == 2 * 4. (In R^n, Lap |x|^{-2} = 2(4-n)|x|^{-4}, zero exactly at n = 4.)"""
    i = inertia()
    lap = mass_laplacian(i)
    return mul(i, lap) == scale(mass_grad_sq(i), 2) and lap == const(8)


def angmom():
    out = {}
    for i in range(3):
        out = add(out, sub(mul(Qv[i][0], Pv[i][1]), mul(Qv[i][1], Pv[i][0])))
    return out


def cmul(z, w):
    return [sub(mul(z[0], w[0]), mul(z[1], w[1])), add(mul(z[0], w[1]), mul(z[1], w[0]))]


@theorem
def lagrange_identity_gives_the_hill_region():
    """(sum m|q|^2)(sum |p|^2/m) - L^2 = (sum q.p)^2 + sum_{a<b} |m_a q_a p_b - m_b q_b p_a|^2 /
    (m_a m_b), exact. In the cm frame this is 2 T I - L^2, so T >= L^2/(2I): over a configuration
    q the fibre is nonempty iff h + U(q) >= c^2/(2 I(q)). This is Step 1 of Theorem D."""
    i0, t2, dd = {}, {}, {}
    for a in range(3):
        i0 = add(i0, scale(dot(Qv[a], Qv[a]), MASS[a]))
        t2 = add(t2, scale(dot(Pv[a], Pv[a]), 1 / MASS[a]))
        dd = add(dd, dot(Qv[a], Pv[a]))
    lhs = sub(mul(i0, t2), power(angmom(), 2))
    rhs = power(dd, 2)
    for a, b in PAIRS:
        u = cmul([scale(x, MASS[a]) for x in Qv[a]], Pv[b])
        w = cmul([scale(x, MASS[b]) for x in Qv[b]], Pv[a])
        dv = vsub(u, w)
        rhs = add(rhs, scale(dot(dv, dv), 1 / (MASS[a] * MASS[b])))
    return lhs == rhs


@theorem
def theorem_d_algebra_is_exact():
    """The algebra of Theorem D: U is strictly subharmonic on V, 1/I is harmonic on the 4-dim
    centre-of-mass space, and the fibre over q is a sphere of radius 2 f(q), f = h + U - c^2/(2I).
    The topology (pi closed, saturation, local maximum of a subharmonic function) is the hand proof
    that M_{h,c} has no nonempty compact open-and-closed subset."""
    return (
        mass_laplacian_of_the_potential_is_positive_on_the_relations()
        and inverse_moment_of_inertia_is_harmonic_on_the_reduced_space()
        and lagrange_identity_gives_the_hill_region()
    )


# ================================================================ named joins and the open input


@theorem
def liouville_volume_on_the_fibre():
    """J1: the flow keeps a volume nu on the regular fibre, finite on compacts and positive on
    relatively open sets. Textbook (a two-integral Liouville measure)."""
    return sorry("J1: Liouville measure on a regular fibre is X-invariant, > 0 on open sets")


@theorem
def bcr_semialgebraic_dimension_and_components():
    """J2: dim of a semialgebraic set = dim of its Zariski closure; a proper closed subvariety of
    an irreducible variety has smaller dimension; a continuous t-family of automorphisms permutes
    the finitely many irreducible components. Bochnak-Coste-Roy, not read."""
    return sorry(
        "J2: real algebraic geometry facts (dim = dim of Zariski closure; proper subvariety is "
        "smaller; component permutation; Tarski-Seidenberg). Bochnak-Coste-Roy, not read"
    )


@theorem
def solutions_are_real_analytic_in_time():
    """J6: solutions of a polynomial ODE are real analytic in t. Textbook; used only for the
    irreducible-component split of the Zariski closure."""
    return sorry("J6: solutions of a polynomial ODE are real analytic in t (textbook)")


@theorem
def homographic_orbits_are_kepler_conics():
    """J7: a homographic orbit moves each body on a Kepler conic. With E0 < 0 it is an ellipse,
    periodic when L0 != 0; with L0 = 0 it is homothetic and ends in total collision. Classical."""
    return sorry(
        "J7: homographic orbits are Kepler conics (E0<0 => ellipse; L0=0 => homothetic, total "
        "collision). Classical, not read"
    )


@theorem
def rotation_sweep_is_semialgebraic():
    """J8: the rotation sweep of a semialgebraic set is semialgebraic (Tarski-Seidenberg). Used
    only in the full-dimensional companion C1-N-fat, not in the thin statement N."""
    return sorry("J8: Tarski-Seidenberg / Seidenberg, the rotation sweep is semialgebraic")


@theorem
def org_c3_classification():
    """Org-C3 (OPEN): every irreducible invariant (X-tangent) real algebraic subset Z of the fibre
    M that contains a nonempty compact forward-invariant subset of {gmin >= d} lies in Fam =
    collinear U mirror-isosceles U homographic. Weaker than C3* (leaf c5-s2tail-C3): C3* drops the
    containment hypothesis. This is the single open input of C1-N."""
    return sorry(
        "Org-C3 (OPEN): every proper invariant algebraic subvariety of M carrying a compact "
        "forward-invariant set in {gmin >= d} lies in the classical families"
    )


# ================================================================ the results


@theorem
def families_carry_no_trap():
    """(NT) every compact forward-invariant subset of M cap {gmin >= d} cap Fam is a union of
    whole periodic homographic orbits; empty when L0 = 0. From the exact checks, unconditional up
    to the classical J7."""
    return (
        collinear_outer_gap_is_strictly_concave()
        and mirror_isosceles_half_gap_is_strictly_concave()
        and collinear_and_mirror_families_have_no_spin()
        and point_mirror_family_is_a_kepler_problem()
        and homographic_orbits_are_kepler_conics()
    )


@theorem
def no_trap_statement_N():
    """(N) every compact forward-invariant semialgebraic T in M cap {gmin >= d} with empty interior
    is invariant both ways. Proof: Zariski closure (J2, J6) is a proper invariant algebraic set;
    Org-C3 puts its components in Fam; families_carry_no_trap finishes."""
    return (
        bcr_semialgebraic_dimension_and_components()
        and solutions_are_real_analytic_in_time()
        and org_c3_classification()
        and families_carry_no_trap()
    )


@theorem
def full_dimensional_companion_C1_N_fat():
    """C1-N-fat (the empty-frontier case). Every compact forward-invariant semialgebraic T in
    M cap {gmin >= d} with NONEMPTY interior is invariant both ways: A' = cl int T is invariant
    both ways (J1 + Lemma T); its frontier is nonempty by Theorem D (else A' is compact
    open-and-closed) and is an invariant algebraic hypersurface, which Org-C3 (dim >= 5 > dim Fam)
    forbids. So this case is vacuous under Org-C3, and Theorem D is load-bearing here."""
    return (
        liouville_volume_on_the_fibre()
        and bcr_semialgebraic_dimension_and_components()
        and rotation_sweep_is_semialgebraic()
        and theorem_d_algebra_is_exact()
        and org_c3_classification()
    )


@theorem
def c1_N_holds_given_org_c3():
    """C1-N: (N) and (NT). Conditional on the single open input Org-C3; unconditional for the
    no-trap part and for the full-dimensional companion's Theorem D step."""
    return (
        no_trap_statement_N() and families_carry_no_trap() and full_dimensional_companion_C1_N_fat()
    )


# Prints:
#
#     C1-N: the general Liouville-semialgebraic form is false (Duffing); for three bodies it
#     follows from Org-C3. No classical family carries a compact trap (unconditional mod J7).
@main
def report():
    print(
        "C1-N: the general Liouville-semialgebraic form is false (Duffing); for three bodies it "
        "follows from Org-C3. No classical family carries a compact trap (unconditional mod J7)."
    )
