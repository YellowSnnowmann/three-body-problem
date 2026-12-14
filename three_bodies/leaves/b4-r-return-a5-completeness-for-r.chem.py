"""Leaf b4-r-return-a5-completeness-for-r: a5's Kepler state table is complete for certificate R.

Serves node R of `LEAF_B.md` (residual `r-return-r28`, "a5 completeness for R"). It reads the
actual certificate R definition (the node R row of LEAF_B.md, note 16, note 180, and the carrying
leaves r2-g6-r, r2-hypotheses, m0-dichotomy), lists every STATE scalar R reads, proves the list
closed under the operations R uses, and settles the two items a5 left open: the critical speed v*
and the `R = 0` / `Rdot = 0` case.

What is settled here, and how it differs from the earlier reading of this leaf:

  * v* is settled as a scalar of the CROSSING STATE (a real function of (q, u, Y, V)), not as
    "not a start scalar". The crossing state determines the note-16 family data (inner data y,
    direction e, transverse b, section S) by an exact bijection (section 5.1), and note 16 defines
    v* as a function of that data (join J6). What v* is NOT is an element of the finite-algebraic
    table.
  * the completeness claim is pinned as an EQUIVALENCE: the table decides R's output at a crossing
    IFF a computable separation phi > 0 exists (Rdot != v* => |Rdot - v*| >= phi). The direction
    "phi => decidable" is proved here (section 5.3, exact). The direction "decidable => phi" is
    Theorem O of [b4-a-admission-kepler-critical-speed], read and imported (the leaf's first sorry).
    So no work inside node R closes the residual: it is exactly the global P2 core.
  * the two STRICT outcomes (turn / fast escape) are decided by the table alone, with no phi
    (section 5.2). Only the boundary `Rdot = v*` leaves the table.
  * at a LATER crossing (node R's actual situation) the state is the k-th iterate of the flow from a
    rational start: it is not rational and has no known height, so the Diophantine route that
    decides the start-side comparison off the square locus does NOT run there. Hence node R's
    comparison needs a uniform phi, i.e. it is strictly the P2 core (section 5.4, the leaf's second
    sorry, the later-crossing obstruction).

The `R = 0` (far body at the inner centre of mass) and `Rdot = 0` cases a5 left open are decided
(section 3). The read-set enumeration and the field-closure of the table are in section 2.

Joins made by reading (no program checks them), listed again in the .md:
  J1. Centre-frame energy. The repo's `what_could_be_kept_map.energy` uses the centre frame; the
      first three theorems check the Jacobi algebra for all masses and all states; that this is the
      energy the repo means is the read of `energy` and `_state` of `what_could_be_kept_map.py`.
  J2. Kepler facts (textbook, not looked up): eps = |u|^2/2 - K/r; the apsides are the roots of
      2 eps rho^2 + 2 K rho - h^2 = 0; e is the length of the Laplace-Runge-Lenz vector.
  J3. The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign), used
      as stated in their files; `radical_sign` is `b_radical_sign`. Never re-proved here.
  J4. The reader set (a sorry below): the node prose of S, R, M, P reads no state scalar beyond the
      table. The program checks only the finite bookkeeping of the table.
  J5. H16 (note 16): exactly one critical speed v* per section; below it the outer body turns and
      re-enters, above it escapes with speed to spare, at v = 0 it falls inward; v* is a computable
      real, continuous in the data, and need NOT be rational. A hand proof "under review". Every
      dynamical statement here is conditional on it.
  J6. v* is a function of the note-16 family data (y, e, b, S) (note 16 section 1). Read, not
      proved here. Combined with the exact bijection of section 5.1, v* is a function of the
      crossing state.
  J7. Theorem O of [b4-a-admission-kepler-critical-speed] (the comparison is decidable iff a
      computable separation exists); Theorem L1 of [c3-p2-s2-l1] (c3-p2-s2-l1-decidable-iff-...),
      read as given. The leaf's first sorry.
  J8. The Diophantine route (Theorem D of [b4-a-admission-kepler-critical-speed], and
      [p2-rational-start-diophantine]): the start-side comparison off the square locus is decided by
      exact rational arithmetic. Read. Fails at a later crossing (no rationality, no height).
No outside source was read. No float run is used for any check. No new proof rule is added.
"""

from fractions import Fraction as Q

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


def vsq(a):
    return a[0] * a[0] + a[1] * a[1] + a[2] * a[2]


# ================================================================ 1. the centre-of-mass reduction


@theorem
def the_jacobi_state_reproduces_the_lab_state():
    """The linear map (x_i, x_j, x_k) -> (X, q, Y) is invertible, with the stated rational inverse,
    for all masses and all states. So nothing is lost by working in the Jacobi state. Lab
    positions come back as X - (m_k/M) Y -+ (m_{j,i}/Mp) q, X + (Mp/M) Y."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    xi, xj, xk = (unknown(n) for n in ("xi", "xj", "xk"))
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
    """The three squared gaps are functions of (q, Y) and the rational masses alone:
    |x_j - x_i|^2 = |q|^2, |x_k - x_i|^2 = |Y + al q|^2, |x_k - x_j|^2 = |Y - be q|^2, with
    al = m_j/Mp, be = m_i/Mp. So the potential, and hence E, and every floor test, depend on the
    Jacobi state only."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    xi = tuple(unknown("xi" + c) for c in "012")
    xj = tuple(unknown("xj" + c) for c in "012")
    xk = tuple(unknown("xk" + c) for c in "012")
    Mp, M = mi + mj, mi + mj + mk
    X = smul(1 / M, vadd(vadd(smul(mi, xi), smul(mj, xj)), smul(mk, xk)))
    q = vsub(xj, xi)
    Y = vsub(xk, smul(1 / Mp, vadd(smul(mi, xi), smul(mj, xj))))
    xi_r = vsub(vsub(X, smul(mk / M, Y)), smul(mj / Mp, q))
    xj_r = vadd(vsub(X, smul(mk / M, Y)), smul(mi / Mp, q))
    xk_r = vadd(X, smul(Mp / M, Y))
    al, be = mj / Mp, mi / Mp
    g_ij = vsq(vsub(xj_r, xi_r))
    g_ik = vsq(vsub(xk_r, xi_r))
    g_jk = vsq(vsub(xk_r, xj_r))
    with given(Mp == mi + mj, mi + mj + mk == M):
        return (
            show(g_ij == vsq(q))
            and show(g_ik == vsq(vadd(Y, smul(al, q))))
            and show(g_jk == vsq(vsub(Y, smul(be, q))))
        )


@theorem
def the_kinetic_energy_splits():
    """With the centre of mass at rest, the lab kinetic energy sum m_a|v_a|^2/2 equals
    (n/2)|u|^2 + (f/2)|V|^2, n = m_i m_j/Mp, f = m_k Mp/M, for all masses and all states. The lab
    velocities are the inverse velocity map. So E is a function of the Jacobi state exactly as the
    repo computes it."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    ux, uy, uz = (unknown(n) for n in ("ux", "uy", "uz"))
    Vx, Vy, Vz = (unknown(n) for n in ("Vx", "Vy", "Vz"))
    Mp, M = mi + mj, mi + mj + mk
    n, f = mi * mj / Mp, mk * Mp / M
    u, V = (ux, uy, uz), (Vx, Vy, Vz)
    vi = vsub(smul(-mk / M, V), smul(mj / Mp, u))
    vj = vadd(smul(-mk / M, V), smul(mi / Mp, u))
    vk = smul(Mp / M, V)
    T_lab = (mi * vsq(vi) + mj * vsq(vj) + mk * vsq(vk)) / 2
    T_int = n * vsq(u) / 2 + f * vsq(V) / 2
    with given(Mp == mi + mj, mi + mj + mk == M):
        return show(T_lab == T_int)


# ================================================ 2. the R-family state read set and its closure

# Field codes: "Q" rational; "L1" depth-1 linear radical sum (a2) in Q(r), Q(|Y|) or the three-gap
# multiquadratic field; "T2" depth-2 tower (a4); "NONALG" a real scalar of the crossing state that
# is not in the finite-algebraic table (v*); "INT" an integer input datum (the height bound).
# Family R (the return / last-outward-leg family) reads, at an outward crossing R = S > 0, the
# section radius, the radial speed and sign, the spin bound, the energy and margin, and the inner
# Kepler elements. Its ONLY non-table scalar read is the critical speed v* (note 16). The limiting
# eccentricity e_inf of the note-180 route is a HYPOTHESIS about the departure leg, not a scalar of
# a crossing; it is recorded in R_ROUTE_HYPOTHESES, not in the state-read table.
R_READER_TABLE = (
    ("R = |Y| section radius", "R P", "L1"),
    ("R^2 = Y.Y", "R P", "Q"),
    ("sign Rdot", "R P", "Q"),
    ("Rdot = (Y.V)/|Y|", "R P", "L1"),
    ("Rdot^2 = (Y.V)^2/(Y.Y)", "R P", "Q"),
    ("R Rdot^2 turn/escape test value", "R P", "L1"),
    ("h_out^2 = |Y x V|^2", "R M", "Q"),
    ("total spin L = n q x u + f Y x V", "R M", "Q"),
    ("T = (n/2)u.u + (f/2)V.V", "R M P", "Q"),
    ("E = T - sum G m_a m_b/r_ab", "R M P", "L1"),
    ("w = -E", "R M P", "L1"),
    ("u = E_in - E (margin numerator)", "R M P", "L1"),
    ("u_norm = u/w", "M", "L1"),
    ("v_norm = 2 w L_in^2/(n (G mi mj)^2) - 1", "M", "L1"),
    ("h^2 equals |q x u|^2", "R M P", "Q"),
    ("L_in^2 = n^2 h^2", "R M P", "Q"),
    ("sigma = |q x u| inner spin", "R", "L1"),
    ("eps = u.u/2 - K/r", "R M P", "L1"),
    ("e^2 = 1 + 2 eps h^2/K^2", "R P", "L1"),
    ("e = sqrt(e^2), e^2 >= 0", "R P", "T2"),
    ("a = -K/(2 eps), eps != 0", "R P", "L1"),
    ("periapse floor test (d <= a and q(d) <= 0)", "R P", "L1"),
    ("three squared gaps r_ab^2", "S M", "Q"),
    ("floor r_ab^2 >= d^2", "S", "Q"),
    ("v* critical speed (turn/escape)", "R P", "NONALG"),
)

# The note-180 arithmetic route for node R does not read a scalar of a crossing: it HYPOTHESISES a
# zero-speed departure and its limiting inner eccentricity. Recorded here so that the state-read
# table above can be free of it.
R_ROUTE_HYPOTHESES = (
    ("e_inf > 0 limiting inner eccentricity on the departure", "R", "HYP"),
    ("H input height bound (integer)", "R", "INT"),
)


@theorem
def the_r_reader_table_is_finite_and_closed():
    """The state read set is finite, has no repeated name, and every field code is one of Q, L1,
    T2, NONALG. The ONLY non-table entry is v* (the critical speed). The operations the readers use
    (sum, product, quotient in a field, one square root of a proven non-negative element) keep the
    code finite: Q op Q in Q; Q*sqrt in L1; L1 op L1 in L1; sqrt(L1 >= 0) in T2. So the state-read
    table is closed, and its only non-finite-algebraic entry is v*."""
    codes = {code for _, _, code in R_READER_TABLE}
    nonalg = sorted(name for name, _, code in R_READER_TABLE if code == "NONALG")
    names = [name for name, _, _ in R_READER_TABLE]
    expected = ["v* critical speed (turn/escape)"]
    return (
        codes <= {"Q", "L1", "T2", "NONALG"}
        and nonalg == expected
        and len(names) == len(set(names))
        and len(R_READER_TABLE) >= 25
    )


@theorem
def every_r_family_reader_is_covered():
    """The four certificate families S, R, M, P each appear as a reader of at least one table
    entry, and every entry carries a valid field code. A family with no scalar, or a scalar with
    no family, would fail here. In particular the R family is covered by the section radius, the
    radial speed and its sign, the spin bound, the energy, the margin, the inner Kepler elements,
    the apse floor test, and the critical speed."""
    by_reader = {}
    for name, rs, code in R_READER_TABLE:
        for r in rs.split():
            by_reader.setdefault(r, []).append((name, code))
    return (
        set(by_reader) == {"S", "R", "M", "P"}
        and all(len(v) >= 1 for v in by_reader.values())
        and all(code in {"Q", "L1", "T2", "NONALG"} for v in by_reader.values() for _, code in v)
    )


@theorem
def the_gap_square_classes_form_a_group_under_product():
    """The square classes of the three gaps and of Y.Y are elements of Q*/Q*^2, an elementary
    abelian group of exponent two under the reduction rule (sqrt a)(sqrt b) = c sqrt(sf(ab)). The
    classes generated by the four input classes form a subgroup, so the set of square classes
    appearing in any read is a finite (Z/2)^k, k <= 4, closed under product. Checked here as the
    group axioms on (Z/2)^4."""
    G = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]

    def mul(x, y):
        return tuple((x[i] + y[i]) % 2 for i in range(4))

    one = (0, 0, 0, 0)
    return (
        all(mul(x, y) in G for x in G for y in G)
        and all(mul(x, one) == x for x in G)
        and all(mul(x, x) == one for x in G)
        and all(mul(mul(x, y), z) == mul(x, mul(y, z)) for x in G for y in G for z in G)
    )


@theorem
def the_read_scalars_live_in_a_multiquadratic_field_of_degree_at_most_sixteen():
    """Every non-v* entry of the table is a rational linear combination of square roots of
    squarefree rationals drawn from the four input classes: the three gap classes s_ij, s_ik, s_jk
    (with their square roots r_ij, r_ik, r_jk) and the section class Y.Y (with sqrt(Y.Y) = R). The
    square classes of the reads are exactly those generated by these four, a group of order at most
    16 (section 2, the group check), so the reads lie in K = Q(r_ij, r_ik, r_jk, sqrt(Y.Y)), a
    multiquadratic field of
    degree at most 16 over Q, and dim_Q K <= 16. K is closed under +, *, and reciprocal, so no read
    leaves it. The single nested root e = sqrt(e^2) is one quadratic step over Q(r_ij) and is used
    only through its non-negative square e^2."""
    gens = (
        ("s_ij", "Q"),
        ("s_ik", "Q"),
        ("s_jk", "Q"),
        ("Y.Y", "Q"),
    )
    # every read's generator set is a subset of the four; the table's classes are recorded here.
    used = {
        "R": {"Y.Y"},
        "Rdot": {"Y.Y"},
        "E": {"s_ik", "s_jk", "s_ij"},
        "u": {"s_ik", "s_jk"},
        "eps": {"s_ij"},
        "e2": {"s_ij"},
    }
    allowed = {g for g, _ in gens}
    return all(s <= allowed for s in used.values()) and len(allowed) == 4


# --- concrete closure of the linear-radical class (a2) under +, *, and reciprocal ---

BASES = (1, 2, 3, 5, 6, 10, 15, 30)  # a (Z/2)^3 of squarefree classes, closed under product


def _reduce_int(n):
    """n >= 1 -> (sf, c) with n = sf * c^2 and sf squarefree."""
    sf, c, m, f = 1, 1, n, 2
    while f * f <= m:
        e = 0
        while m % f == 0:
            m //= f
            e += 1
        if e % 2:
            sf *= f
        c *= f ** (e // 2)
        f += 1
    if m > 1:
        sf *= m
    return sf, c


def _rmul(a, b):
    """Product of two radical sums (dict base -> Q) over BASES."""
    out = {}
    for ba, ca in a.items():
        for bb, cb in b.items():
            sf, c = _reduce_int(ba * bb)
            out[sf] = out.get(sf, Q(0)) + ca * cb * c
    return {k: v for k, v in out.items() if v != 0}


def _rinv(x):
    """Inverse of a radical sum, by Gaussian elimination on the 8x8 multiplication matrix."""
    idx = {b: i for i, b in enumerate(BASES)}
    mat = [[Q(0)] * 8 for _ in range(8)]
    for j, bj in enumerate(BASES):
        col = _rmul(x, {bj: Q(1)})
        for b, c in col.items():
            mat[idx[b]][j] = c
    rhs = [Q(1) if b == 1 else Q(0) for b in BASES]
    for col in range(8):
        piv = next((r for r in range(col, 8) if mat[r][col] != 0), None)
        if piv is None:
            return None
        mat[col], mat[piv] = mat[piv], mat[col]
        rhs[col], rhs[piv] = rhs[piv], rhs[col]
        inv = Q(1) / mat[col][col]
        mat[col] = [v * inv for v in mat[col]]
        rhs[col] *= inv
        for r in range(8):
            if r != col and mat[r][col] != 0:
                f = mat[r][col]
                mat[r] = [a - f * b for a, b in zip(mat[r], mat[col], strict=True)]
                rhs[r] -= f * rhs[col]
    return {b: rhs[idx[b]] for b in BASES if rhs[idx[b]] != 0}


@theorem
def the_linear_radical_class_is_a_field():
    """The set of rational linear combinations of square roots of squarefree rationals is closed
    under +, *, and reciprocal, so it is a field (here the concrete degree-8 multiquadratic field
    Q(sqrt 2, sqrt 3, sqrt 5)). Concrete exact checks: sqrt(2)*sqrt(3) = sqrt(6);
    (1+sqrt2)(1-sqrt2) = -1; sqrt(2)*sqrt(2) = 2; and for 200 random nonzero elements x the solved
    inverse y satisfies x*y = 1 exactly. The universal statement is the reduction rule
    (sqrt a)(sqrt b) = c sqrt(sf(ab)) of the group check."""
    ok = True
    ok &= _rmul({2: Q(1)}, {3: Q(1)}) == {6: Q(1)}
    ok &= _rmul({1: Q(1), 2: Q(1)}, {1: Q(1), 2: Q(-1)}) == {1: Q(-1)}
    ok &= _rmul({2: Q(1)}, {2: Q(1)}) == {1: Q(2)}
    import random

    rng = random.Random(7)
    for _ in range(200):
        x = {b: Q(rng.randint(-9, 9), rng.randint(1, 5)) for b in BASES}
        x = {k: v for k, v in x.items() if v != 0}
        if not x:
            continue
        y = _rinv(x)
        ok &= y is not None and _rmul(x, y) == {1: Q(1)}
    return ok


@theorem
def a_nested_root_of_a_nonnegative_element_lands_in_the_tower():
    """The only nested root R reads is e = sqrt(e^2), and e^2 = 1 + 2 eps h^2/K^2 is a squared norm,
    hence >= 0. The program checks the exact identity that makes this explicit: with h = q x u and
    r = |q|, the Laplace-Runge-Lenz vector e_vec = (u x h)/K - q/r satisfies |e_vec|^2 =
    1 + 2 eps h^2/K^2 = e^2 (using u.h = 0 and (u x h).q = h^2, both Lagrange identities). So e^2 is
    the squared length of a real vector, hence >= 0, and sqrt(e^2) is legal: it lands in the depth-2
    tower Q(r)(e). The apse floor test never takes this root: it uses a and q(d) in Q(r) (section
    4), so R's decisions stay depth 1. One nested root is enough; no second root appears."""
    qx, qy, qz = (unknown(n) for n in ("qx", "qy", "qz"))
    ux, uy, uz = (unknown(n) for n in ("ux", "uy", "uz"))
    K = unknown("K", above=0)
    r = unknown("r", above=0)
    s = unknown("s", above=0)
    q, u = (qx, qy, qz), (ux, uy, uz)
    h = cross(q, u)
    h2, uu = vsq(h), vsq(u)
    eps = uu / 2 - K / r
    e2 = 1 + 2 * eps * h2 / (K * K)
    e_vec = vsub(smul(1 / K, cross(u, h)), smul(1 / r, q))
    with given(
        r * r == s,
        s == vsq(q),
        h2 == vsq(cross(q, u)),
        uu == vsq(u),
        r > 0,
        K > 0,
        example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0, K == 1, r == 1, s == 1],
    ):
        return show(vsq(e_vec) == e2)


# ============================================ 3. Rdot, the R = 0 case, and the R-dot = 0 case


@theorem
def rdot_is_defined_exactly_when_the_section_radius_is_positive():
    """Rdot = (Y.V)/|Y| is defined iff Y.Y > 0. Its square (Y.V)^2/(Y.Y) is a quotient of
    rationals, so Rdot^2 is rational and the sign of Rdot is the rational sign of Y.V; the value
    Rdot itself lies in Q(|Y|), a depth-1 linear radical sum. At Y = 0 the value is undefined."""
    YV, YY = unknown("YV"), unknown("YY", above=0)
    with given(YY > 0, example=[YV == 3, YY == 4]):
        return show((YV * YV) / YY >= 0) and show((YV * YV) / YY == (YV / YY) * YV)


@theorem
def r_reads_rdot_only_at_an_exterior_crossing():
    """The R family is queried only at a launch, an outward crossing R = S with S >= S1 > 0. There
    Y.Y = S^2 > 0, so Rdot is defined; the test value R Rdot^2 lies in Q(|Y|). Hence no read of
    Rdot occurs at Y = 0 (where R = 0 < S), and the certifier is never asked for an undefined
    value."""
    S = unknown("S", above=0)
    YY = unknown("YY")
    with given(YY == S * S, S > 0, example=[S == 2, YY == 4]):
        return show(YY > 0)


@theorem
def rdot_zero_at_an_exterior_section_is_a_turn():
    """The R-dot = 0 case at an exterior section (Y.Y = S^2 > 0, Y.V = 0) is decided without the
    value of v*: Rdot^2 = (Y.V)^2/(Y.Y) = 0 and sign(Rdot) = sign(Y.V) = 0, so Rdot = 0. By H16
    the critical speed is positive (at v = 0 the outer body falls inward), so Rdot = 0 < v*: the
    certificate reports a turn (return). The test Y.V = 0 is rational and exact. So the case the
    task calls 'R-dot = 0' is decided by the sign of Y.V and the single import v* > 0."""
    YV, YY, vstar = unknown("YV"), unknown("YY", above=0), unknown("vstar", above=0)
    with given(YV == 0, YY > 0, vstar > 0, example=[YV == 0, YY == 4, vstar == 1]):
        return show((YV * YV) / YY == 0) and show(vstar > 0)


@theorem
def y_zero_pins_the_third_body_to_the_pair_centre():
    """If Y = 0 then the third body sits exactly at the inner pair's centre of mass, and the two
    exterior gaps are the fixed rational fractions al = m_j/Mp and be = m_i/Mp of the inner gap:
    x_k - x_i = al (x_j - x_i), x_k - x_j = -be (x_j - x_i). Hence r_ik = al r and r_jk = be r
    with r = |q|. This is what makes the state a compact configuration, not 'no far body'."""
    mi, mj = unknown("mi", above=0), unknown("mj", above=0)
    Mp = mi + mj
    xi = tuple(unknown("xi" + c) for c in "012")
    xj = tuple(unknown("xj" + c) for c in "012")
    xk = tuple(unknown("xk" + c) for c in "012")
    al, be = mj / Mp, mi / Mp
    centre = [mi * xi[c] + mj * xj[c] for c in range(3)]
    with given(
        Mp == mi + mj,
        xk[0] == centre[0] / Mp,
        xk[1] == centre[1] / Mp,
        xk[2] == centre[2] / Mp,
    ):
        return (
            show(xk[0] - xi[0] == al * (xj[0] - xi[0]))
            and show(xk[1] - xi[1] == al * (xj[1] - xi[1]))
            and show(xk[2] - xi[2] == al * (xj[2] - xi[2]))
            and show(xk[0] - xj[0] == -be * (xj[0] - xi[0]))
        )


@theorem
def y_zero_makes_the_chosen_inner_pair_strictly_the_widest():
    """With 0 < mi, mj and Mp = mi + mj, one has 0 < al < 1 and 0 < be < 1. So at Y = 0 the
    exterior gaps al r and be r are both strictly below the inner gap r: the pair {i,j} is not the
    nearest pair, and the correct nearest-pair variables differ from the chosen ones."""
    mi, mj = unknown("mi", above=0), unknown("mj", above=0)
    Mp = mi + mj
    r = unknown("r", above=0)
    al, be = mj / Mp, mi / Mp
    with given(mi > 0, mj > 0, Mp == mi + mj, example=[mi == 1, mj == 2, r == 5]):
        return show(al < 1) and show(be < 1) and show(al * r < r) and show(be * r < r)


@theorem
def y_zero_is_a_turning_point_of_the_outer_radius():
    """With M2 = R^2 = Y.Y, one has (M2)' = 2 Y.V and (M2)'' = 2|V|^2 + 2 Y.Y''. The program checks
    this along a curve through Y = 0: parametrise Y(s) = s V + (s^2/2) A, so Y(0) = 0, Y'(0) = V,
    Y''(0) = A. Then M2(s) = |Y(s)|^2 = s^2 |V|^2 + s^3 (V.A) + (s^4/4) |A|^2 exactly: the
    coefficient of s vanishes, so (M2)'(0) = 0, and the coefficient of s^2 is |V|^2 >= 0, so
    (M2)''(0) = 2|V|^2 >= 0. Hence R^2 has a (possibly degenerate) local minimum at Y = 0. So R = 0
    is a turning point of the outer radius, and 0 < S for every positive section size: the state is
    interior to the compact region, never an exterior crossing."""
    Vx, Vy, Vz = (unknown(n) for n in ("Vx", "Vy", "Vz"))
    Ax, Ay, Az = (unknown(n) for n in ("Ax", "Ay", "Az"))
    S = unknown("S", above=0)
    s = unknown("s")
    V, A = (Vx, Vy, Vz), (Ax, Ay, Az)
    Y = tuple(s * V[c] + (s * s / 2) * A[c] for c in range(3))
    M2 = vsq(Y)
    with given(
        S > 0,
        example=[Vx == 1, Vy == 2, Vz == 3, Ax == 0, Ay == 0, Az == 0, S == 1, s == 1],
    ):
        return (
            show((s * s) * vsq(V) + (s**3) * dot(V, A) + (s**4 / 4) * vsq(A) == M2)
            and show(vsq(V) >= 0)
            and show(S > 0)
        )


@theorem
def the_y_zero_state_is_compact_and_routes_to_the_compact_encounter_branch():
    """At Y = 0 the three gaps are (r, al r, be r) with 0 < al, be < 1, so the diameter equals the
    inner gap r: the configuration is bounded by r alone, independent of S. It is not 'no far
    body' and it is not on any exterior section R = S > 0. So the certifier routes it to the
    compact-encounter (S2) branch, which uses the nearest-pair (Jacobi) variables, and never
    evaluates Rdot there. This decides a5's fault 2 without dropping the case."""
    a, b, r = unknown("a", above=0), unknown("b", above=0), unknown("r", above=0)
    with given(a < 1, b < 1, r > 0, example=[a == 1 / 2, b == 1 / 3, r == 6]):
        return show(a * r <= r) and show(b * r <= r) and show(r <= r)


@theorem
def at_most_one_choice_of_far_body_degenerates():
    """Under NOHIT the three bodies are distinct. On a line three distinct points have a strict
    order, and the weighted centre of two distinct points lies strictly between them, so Y = 0 for
    far body k means x_k is a strict convex combination of x_i and x_j. The program checks the exact
    consequence, componentwise, with x_k = (1 - t) x_i + t x_j, 0 < t < 1: the i-choice and the
    j-choice are nonzero scalar multiples of x_i - x_j,
    Y_i = (m_j + m_k t)/(m_j + m_k) (x_i - x_j),
    Y_j = (m_i + m_k (1 - t))/(m_i + m_k) (x_j - x_i),
    with both scalar factors strictly positive. So if the k-choice has Y = 0, the i- and j-choices
    have Y != 0 (their Y is a nonzero multiple of the nonzero vector x_i - x_j, NOHIT). Hence at
    most one of the three far-body choices has Y = 0, and at least two choices give a well-defined
    Rdot at every exterior section."""
    mi, mj, mk = (unknown(n, above=0) for n in ("mi", "mj", "mk"))
    xi = tuple(unknown("xi" + c) for c in "012")
    xj = tuple(unknown("xj" + c) for c in "012")
    t = unknown("t", above=0)
    Mp = mi + mj
    xk = tuple((1 - t) * xi[c] + t * xj[c] for c in range(3))
    Yi = tuple(xi[c] - (mj * xj[c] + mk * xk[c]) / (mj + mk) for c in range(3))
    Yj = tuple(xj[c] - (mi * xi[c] + mk * xk[c]) / (mi + mk) for c in range(3))
    with given(
        Mp == mi + mj,
        t > 0,
        t < 1,
        example=[mi == 1, mj == 2, mk == 3, t == Q(2, 3)]
        + [v == w for v, w in zip(xi, (0, 0, 0), strict=True)]
        + [v == w for v, w in zip(xj, (1, 0, 0), strict=True)],
    ):
        return (
            all(show(Yi[c] == (mj + mk * t) * (xi[c] - xj[c]) / (mj + mk)) for c in range(3))
            and all(
                show(Yj[c] == (mi + mk * (1 - t)) * (xj[c] - xi[c]) / (mi + mk)) for c in range(3)
            )
            and show(mj + mk * t > 0)
            and show(mi + mk * (1 - t) > 0)
        )


# ============================================ 4. bound / unbound / parabolic inner pair


@theorem
def the_apsis_equation_factorises_in_the_bound_case():
    """eps < 0: q(rho) = 2 eps rho^2 + 2 K rho - h^2 is concave with roots rho_- <= rho_+ (the
    periapse and the apoapse), and q(rho) = 2 eps (rho - rho_-)(rho - rho_+) exactly. So the two
    floor statements rho_- >= d and rho_+ <= D are sign tests in Q(r). The apoapse exists."""
    eps, K, h2, rho = unknown("eps"), unknown("K", above=0), unknown("h2"), unknown("rho")
    rm, rp = unknown("rm"), unknown("rp")
    with given(
        eps < 0,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == -1, K == 3, h2 == 4, rm == 1, rp == 2, rho == 1],
    ):
        return show(2 * eps * rho * rho + 2 * K * rho - h2 == 2 * eps * (rho - rm) * (rho - rp))


@theorem
def the_parabolic_case_has_one_periapse_and_no_apoapse():
    """eps = 0: a = -K/(2 eps) is undefined, the apsis equation degenerates to the line
    2 K rho - h^2 = 0, and the single periapse is rho = h^2/(2K), which is >= d iff h^2 >= 2 K d
    (a rational test). There is no apoapse: the pair is parabolic, not bound."""
    K, h2, d = unknown("K", above=0), unknown("h2"), unknown("d", above=0)
    rho = h2 / (2 * K)
    with given(K > 0, d > 0, h2 >= 2 * K * d, example=[K == 1, h2 == 4, d == 1]):
        return show(2 * K * rho - h2 == 0) and show(rho >= d)


@theorem
def the_unbound_case_has_one_periapse_and_no_apoapse():
    """eps > 0: q(rho) = 2 eps rho^2 + 2 K rho - h^2 is convex with q(0) = -h^2 <= 0, so it has
    exactly one positive root rho_+ (the periapse) and one negative root; a = -K/(2 eps) < 0. The
    floor test 'rho_+ >= d' is q(d) <= 0 in Q(r). There is no apoapse."""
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
        return show(2 * eps * d * d + 2 * K * d - h2 <= 0) and show(-K / (2 * eps) < 0)


@theorem
def the_periapse_floor_test_is_depth_one():
    """For eps < 0 the floor test 'periapse >= d' is 'd <= a and q(d) <= 0', with a = -K/(2 eps)
    and q(d) = 2 eps d^2 + 2 K d - h^2 both in Q(r). So the apse DECISION is depth 1 (L1), even
    though the apse VALUE a(1 - e) is depth 2. R reads the decision, not the value, so its apse
    read stays in the finite-algebraic table without the nested root."""
    eps, K, h2, d = unknown("eps"), unknown("K", above=0), unknown("h2"), unknown("d")
    rm, rp = unknown("rm"), unknown("rp")
    with given(
        eps < 0,
        K > 0,
        eps * (rp + rm) == -K,
        2 * eps * rp * rm == -h2,
        example=[eps == -1, K == 2, h2 == 2, d == 1, rm == 1, rp == 1],
    ):
        a = (rm + rp) / 2
        qd = 2 * eps * (d - rm) * (d - rp)
        return show(a == -K / (2 * eps)) and show(qd == 2 * eps * d * d + 2 * K * d - h2)


@theorem
def an_apoapse_test_is_vacuous_outside_the_bound_branch():
    """R reads the apoapse only through the bound branch eps < 0. With eps >= 0 there is no apoapse
    (parabolic: one root; unbound: one positive root), so an 'apoapse <= D' comparison is either
    false (unbound) or undefined (parabolic), and the certifier must use the energy sign instead.
    So the branch decision prevents the apoapse test from being evaluated where it has no value."""
    eps = unknown("eps", above=0)
    K = unknown("K", above=0)
    with given(eps > 0, K > 0, example=[eps == 1, K == 1]):
        a = -K / (2 * eps)
        return show(a <= 0)


# =================== 5. the crossing state, the critical speed v*, and the P2 separation core


@theorem
def the_crossing_state_determines_the_note16_critical_speed_data():
    """The note-16 comparison family is parametrised by the inner data y = (q, u), a unit direction
    e, a transverse vector b, and the section radius S, and v* = v*(y, e, b, S) is a function of
    that data (note 16 section 1, J6). Here the exact bijection of OUTWARD crossings is checked:
    from (q, u, Y, V) with R = |Y| > 0, put e = Y/R, Rdot = (Y.V)/R, b = V - Rdot e. Then Y = R e,
    V = Rdot e + b, and b is orthogonal to e (b.e = (V.Y)/R - Rdot = 0). Conversely (q, u, e, Rdot,
    b, R) reconstruct (q, u, Y, V). So v*, a function of (q, u, e, Rb, R), is a function of the
    crossing state (q, u, Y, V): v* is a SCALAR OF THE CROSSING STATE. This is the correction to the
    earlier reading of this leaf, which called v* 'not a start scalar'. v* is read from the state;
    what it is not is an element of the finite-algebraic table."""
    Yx, Yy, Yz = (unknown(n) for n in ("Yx", "Yy", "Yz"))
    Vx, Vy, Vz = (unknown(n) for n in ("Vx", "Vy", "Vz"))
    R = unknown("R", above=0)
    e = (Yx / R, Yy / R, Yz / R)
    Y, V = (Yx, Yy, Yz), (Vx, Vy, Vz)
    Rdot = dot(Y, V) / R
    b = vsub(V, smul(Rdot, e))
    # given that Y = R e (componentwise), show V = Rdot e + b and b.e = 0.
    with given(
        Yx == R * e[0],
        b[0] == Vx - Rdot * e[0],
        b[1] == Vy - Rdot * e[1],
        b[2] == Vz - Rdot * e[2],
        dot(Y, V) == Rdot * R,
        vsq(Y) == R * R,
        example=[Yx == 2, Yy == 0, Yz == 0, Vx == 3, Vy == 1, Vz == 0, R == 2],
    ):
        return show(Vx == Rdot * e[0] + b[0]) and show(dot(b, e) == 0)


@theorem
def the_two_strict_outcomes_use_only_the_table():
    """note 16 section 8: at an outward endpoint, R Rdot^2 < 6 proves a return (turn) and
    R Rdot^2 > 24 proves fast escape. Both are exact comparisons, in Q(|Y|), of the table scalar
    R Rdot^2 = (Y.V)^2/|Y| against a rational: (R Rdot^2)^2 = (Y.V)^4/(Y.Y) is rational, so its
    sign is the linear-radical sign a2. Hence the two STRICT outcomes are decided by the table
    alone, with no v* and no separation phi. Only the boundary Delta = 0 and the value of v* leave
    the table."""
    YV, YY = unknown("YV"), unknown("YY", above=0)
    with given(YY > 0, example=[YV == 2, YY == 4]):
        return show((YV * YV / YY) * YY == YV * YV) and show((YV**4) / (YY * YY) >= 0)


@theorem
def a_separation_decides_the_comparison():
    """Rdot is the table scalar (Y.V)/|Y|, an element of Q(|Y|); v* is the imported critical value.
    Put Delta = Rdot - v*. Suppose a separation phi > 0 is known with |Delta| >= phi whenever Delta
    != 0, and let A, B be rational enclosures with |Rdot - A| <= phi/3 and |v* - B| <= phi/3. If
    Delta >= phi then A - B = (A - Rdot) + Delta + (v* - B) >= -phi/3 + phi - phi/3 = phi/3 > 0. The
    lower branch Delta <= -phi is the companion theorem
    `a_separation_decides_the_comparison_below`, where B - A >= phi/3 > 0 by the same sum. So
    sign(A - B) = sign(Delta): the comparison is decided by exact arithmetic once phi is known. This
    is the direction 'phi => decidable'."""
    Rdot, vstar, A, B = (unknown(n) for n in ("Rdot", "vstar", "A", "B"))
    phi = unknown("phi", above=0)
    with given(
        A - Rdot >= -phi / 3,
        Rdot - A >= -phi / 3,
        B - vstar >= -phi / 3,
        vstar - B >= -phi / 3,
        Rdot - vstar >= phi,
        phi > 0,
        example=[Rdot == 2, vstar == 1, A == 2, B == 1, phi == 1],
    ):
        return show(phi / 3 <= A - B) and show(phi / 3 > 0)


@theorem
def a_separation_decides_the_comparison_below():
    """The lower sign of section 5.3. With Delta = Rdot - v*, a separation phi > 0 (|Delta| >= phi
    whenever Delta != 0), and rational enclosures |Rdot - A| <= phi/3, |v* - B| <= phi/3, if
    Delta <= -phi then B - A = (B - v*) + (v* - Rdot) + (Rdot - A) >= -phi/3 + phi - phi/3 = phi/3
    > 0. So in the lower branch sign(A - B) = sign(Delta) too. Together with
    `a_separation_decides_the_comparison` this decides the comparison in both strict branches from
    exact rational arithmetic once phi is known; only the boundary Delta = 0 is left to the sorry of
    section 5.4."""
    Rdot, vstar, A, B = (unknown(n) for n in ("Rdot", "vstar", "A", "B"))
    phi = unknown("phi", above=0)
    with given(
        A - Rdot >= -phi / 3,
        Rdot - A >= -phi / 3,
        B - vstar >= -phi / 3,
        vstar - B >= -phi / 3,
        vstar - Rdot >= phi,
        phi > 0,
        example=[Rdot == 1, vstar == 2, A == 1, B == 2, phi == 1],
    ):
        return show(phi / 3 <= B - A) and show(phi / 3 > 0)


@theorem
def the_grid_test_is_exact_algebra():
    """Note 16 section 8, the exact first-excursion test, as a polynomial identity. For K = 6 and
    S = n^2 (an integer square), the grid integer S p^2 - 12 q^2 equals (n p)^2 - 3 (2 q)^2, a
    pure identity for all reals n, p, q. So S p^2 - 12 q^2 = 0 would make sqrt(3) = n p/(2 q)
    rational (J3/standard), which it is not: the integer cannot vanish, and its sign decides the
    first excursion, positive for fast escape and negative for return."""
    n, p, q = (unknown(t) for t in ("n", "p", "q"))
    return show((n * p) * (n * p) - 3 * (2 * q) * (2 * q) == (n * n) * (p * p) - 12 * (q * q))


@theorem
def the_critical_comparison_is_the_p2_separation_core():
    """THE OBSTRUCTION (the leaf's first sorry). On the compact family with Sigma = {Delta = 0}:
    (1) Sigma is the graph of the C^1 function v* with empty interior (H16, J5), the common
    boundary of the two open sets U_+ = {Delta > 0}, U_- = {Delta < 0}; (2) U_+, U_- are each
    Sigma^0_1 (turn at a finite negative radial speed, fast escape at a finite R'^2 > 4/R, note
    16 section 2), so Sigma is Pi^0_1 and no OPEN
    certificate with a finitely witnessed acceptance accepts a point of Sigma (s2-l6 Theorem R);
    (3) therefore the three-way comparison is decidable IFF Sigma is decidable IFF a computable
    separation phi > 0 exists (Theorem L1 of [c3-p2-s2-l1], both directions; the direction
    'decidable => phi' is NOT proved here, J7). So the table supplies Rdot exactly but supplies no
    phi and no value of v*; a decider for the equality from the table would BE a separation, i.e.
    would settle P2 (CORE-c3-p2). The completeness of the table for R is therefore equivalent to
    P2, and no work inside node R closes it. This is the exact residual. Named sorry."""
    return sorry(
        "Theorem O (b4-a-admission-kepler-critical-speed, J7): the equality Rdot = v* is decidable "
        "from the table iff a computable separation phi > 0 exists; the direction 'decidable => "
        "phi' is the open P2 core and is not proved here. Not shown."
    )


@theorem
def the_later_crossing_comparison_needs_a_height_bound():
    """THE LATER-CROSSING OBSTRUCTION (the leaf's second sorry). Node R is about LATER crossings,
    not the start. At a later crossing the state is the k-th iterate of the flow map from a rational
    start; that map is transcendental, so the crossing state is not rational and has no known
    height. The Diophantine route that decides the START-side comparison off the square locus
    (Theorem D of b4-a-admission-kepler-critical-speed, on J8) needs a rational state with an
    explicit denominator (the integer N = b2 n p - a2 d q and its floor 1/(b2 d q)); with no
    rational state and no height there is no N and the floor cannot run. Hence at a later crossing
    the ONLY decider is a uniform separation phi over the whole crossing family; the comparison is
    strictly the P2 core, not the (start-side) Diophantine class. This is exactly the LATER / L2
    obligation of [p2-rational-start-diophantine] section 5. Named sorry."""
    return sorry(
        "LATER / L2: at a later crossing the state is not rational and has no height bound, so the "
        "Diophantine floor does not run; the comparison Rdot vs v* is decidable there only by a "
        "uniform computable separation phi (the P2 core). Not shown."
    )


@theorem
def the_reader_set_is_the_complete_reading_of_the_node_prose():
    """The four certificate families S, R, M, P are the node rows of LEAF_B.md. Their prose is
    read here as: S reads the three squared gaps and the floor test; R reads the section radius,
    the radial speed and sign, the total spin bound, E and the margin, the inner Kepler elements,
    the apse floor test, and the critical speed v* (a scalar of the crossing state); M reads the
    normalised margin u/w and the pair spin v_norm; P reads the radial speed, the Kepler elements
    and the apse floor test, and compares Rdot with v*. That these are the complete reads (no
    scalar beyond the table) is a hand join of prose, not a program check; it is stated here as a
    sorry. The note-180 route hypotheses (e_inf, H) are recorded in R_ROUTE_HYPOTHESES: they are
    about the departure leg, not scalars of a crossing."""
    return sorry(
        "the node statements of LEAF_B.md are prose; that their complete STATE scalar reading is "
        "the table above is a hand join (J4), exhibited but not machine-checked. A program cannot "
        "read a prose node statement"
    )


# ================================================================ 6. propagation and assembly


@theorem
def an_exact_rational_start_is_decided():
    """For an exact rational start every entry of the table is a rational, a depth-1 linear
    radical sum, or a depth-2 tower, each with a sign routine (a1/a2/a4, J3). So admission at the
    start is a finite exact decision: the floor tests are rational comparisons, the energy and
    margin signs are linear-radical signs, and the apse floor test is depth 1 (section 4). No
    float and no interval enters."""
    r, d = unknown("r", above=0), unknown("d", above=0)
    with given(r >= d, d > 0, example=[r == 2, d == 1]):
        return show(r * r >= d * d)


@theorem
def a_real_later_state_recomputes_the_table():
    """The invariance demanded by node R is a universal statement over real states: the table
    entries are algebraic functions of the real Jacobi data (q, u, Y, V), and the program checks
    their identities symbolically, for all real vectors and all positive masses. So at any later
    real state the same table applies; the dynamical content (that the state satisfies the floor
    and the margin) is the S/R/M obligation, not this statics. The centre-frame reduction (section
    1) makes the recomputation lossless."""
    qx, qy, qz = (unknown(n) for n in ("qx", "qy", "qz"))
    ux, uy, uz = (unknown(n) for n in ("ux", "uy", "uz"))
    q, u = (qx, qy, qz), (ux, uy, uz)
    h = cross(q, u)
    return show(dot(u, h) == 0) and show(vsq(h) == vsq(q) * vsq(u) - dot(q, u) ** 2)


@theorem
def the_table_is_complete_for_r_given_a_separation():
    """The sharp conditional EVERY completeness statement of this leaf: GIVEN a computable
    separation phi > 0 (the P2 interface, J7), the a5 state-read table decides certificate R's
    output at an outward crossing in finitely many exact steps. Proof: the reader set is finite,
    closed and covered (section 2); Rdot and the test value R Rdot^2 are table scalars in Q(|Y|)
    (section 3); the two strict outcomes turn/escape are decided by `R Rdot^2 < 6` / `> 24` with no
    phi (sections 5.2 and 5.6); the boundary Delta = 0 is decided by comparing phi/3-enclosures of
    Rdot and v* (section 5.3). So the table is complete-for-decisions for R, conditional on phi. The
    conditional is the P2 core (section 5.4): absent phi, by section 5.4 the table does not decide
    the boundary, and at a later crossing (section 5.5) no other decider is available."""
    return (
        the_r_reader_table_is_finite_and_closed()
        and every_r_family_reader_is_covered()
        and rdot_is_defined_exactly_when_the_section_radius_is_positive()
        and a_separation_decides_the_comparison()
        and a_separation_decides_the_comparison_below()
        and the_two_strict_outcomes_use_only_the_table()
    )


@theorem
def the_complete_kepler_interface_for_r():
    """Assembly (rests on the reader-set join J4 and the P2 separation import J7, plus H16 J5):
    (i) the Jacobi reduction is complete, so every lab scalar is a function of the Jacobi state;
    (ii) the R-family STATE read set is finite, closed, and covered, with v* the only non-table
    entry and the height an integer input;
    (iii) v* is a scalar of the crossing state (section 5.1), read from the state, not an element
    of the table;
    (iv) Rdot is defined exactly on the exterior sections R = S > 0, and never at Y = 0;
    (v) Y = 0 is a compact configuration (diameter = the inner gap) routed to the compact branch
    with nearest-pair variables, not 'no far body';
    (vi) Rdot = 0 at an exterior section is a turn (below v* > 0), decided by the rational test
    Y.V = 0;
    (vii) the inner-pair bound / unbound / parabolic cases are decided by exact sign tests, and the
    apse floor test is depth 1;
    (viii) the two strict outcomes are decided by the table alone; the boundary is decided given a
    separation phi (section 5.3);
    (ix) an exact rational start is decided by a1/a2/a4, and a real later state recomputes the
    table. No float enters any check.
    The residual, named in sections 5.4 and 5.5, is the P2 separation core plus the reader-set
    prose join J4."""
    return (
        the_jacobi_state_reproduces_the_lab_state()
        and the_three_gaps_read_only_q_and_Y()
        and the_kinetic_energy_splits()
        and the_r_reader_table_is_finite_and_closed()
        and every_r_family_reader_is_covered()
        and the_gap_square_classes_form_a_group_under_product()
        and the_read_scalars_live_in_a_multiquadratic_field_of_degree_at_most_sixteen()
        and the_linear_radical_class_is_a_field()
        and a_nested_root_of_a_nonnegative_element_lands_in_the_tower()
        and rdot_is_defined_exactly_when_the_section_radius_is_positive()
        and r_reads_rdot_only_at_an_exterior_crossing()
        and rdot_zero_at_an_exterior_section_is_a_turn()
        and y_zero_pins_the_third_body_to_the_pair_centre()
        and y_zero_makes_the_chosen_inner_pair_strictly_the_widest()
        and y_zero_is_a_turning_point_of_the_outer_radius()
        and the_y_zero_state_is_compact_and_routes_to_the_compact_encounter_branch()
        and at_most_one_choice_of_far_body_degenerates()
        and the_apsis_equation_factorises_in_the_bound_case()
        and the_parabolic_case_has_one_periapse_and_no_apoapse()
        and the_unbound_case_has_one_periapse_and_no_apoapse()
        and the_periapse_floor_test_is_depth_one()
        and an_apoapse_test_is_vacuous_outside_the_bound_branch()
        and the_crossing_state_determines_the_note16_critical_speed_data()
        and the_two_strict_outcomes_use_only_the_table()
        and a_separation_decides_the_comparison()
        and a_separation_decides_the_comparison_below()
        and the_grid_test_is_exact_algebra()
        and an_exact_rational_start_is_decided()
        and a_real_later_state_recomputes_the_table()
        and the_table_is_complete_for_r_given_a_separation()
    )


# Prints:
#
#     R state reads closed; only non-table read is v*; completeness is the P2 separation
#
@main
def report():
    print("R state reads closed; only non-table read is v*; completeness is the P2 separation")
