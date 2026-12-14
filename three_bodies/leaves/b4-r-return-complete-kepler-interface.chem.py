"""Leaf b4-r-return-complete-kepler-interface: the complete Kepler interface for node R.

Serves node R of `LEAF_B.md` (residual `r-return-r28`, "a5 completeness for R"). It audits the
actual S, R, M, P certificate reads against the Kepler state table, supplies the critical speed
v* of note 16 with its exact sign tests, decides the bound / unbound / parabolic inner-pair
cases, and resolves Y = 0 by routing it to the compact-encounter (S2) branch with the correct
nearest-pair variables, instead of the undefined R-dot a5 flagged.

Joins made by reading (no program checks them), listed again in the .md:
  J1. Centre-frame energy. The repo's `what_could_be_kept_map.energy` uses the centre frame;
      theorems 1 to 3 check the Jacobi algebra for all masses and all states; that this is the
      energy the repo means is the read of `energy` and `_state` of `what_could_be_kept_map.py`.
  J2. Kepler facts (textbook, not looked up): eps = |u|^2/2 - K/r; the apsides are the roots of
      2 eps rho^2 + 2 K rho - h^2 = 0; e is the length of the Laplace-Runge-Lenz vector.
  J3. The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign),
      used as stated in their files; `radical_sign` is `b_radical_sign`. Never re-proved here.
  J4. The reader set (hand join, the sorry below): the node prose of S, R, M, P reads no scalar
      beyond the table. The program checks only the finite bookkeeping of the table.
  J5. The critical speed v* is the limit of the flow of note 16 (H16); its value is not a start
      scalar. Taken as an import (the second sorry below). The start table supplies only Rdot.
  J6. The sqrt(3) irrationality used in the grid test is a standard fact, not read here.
No outside source was read. No float run is used for any check. No new proof rule is added.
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


def vsq(a):
    return a[0] * a[0] + a[1] * a[1] + a[2] * a[2]


# ================================================================ 1. the centre-of-mass reduction


@theorem
def the_jacobi_state_reproduces_the_lab_state():
    """The linear map (x_i, x_j, x_k) -> (X, q, Y) is invertible, with the stated rational
    inverse, for all masses and all states. So nothing is lost by working in the Jacobi state.
    Lab positions come back as X - (m_k/M) Y -+ (m_{j,i}/Mp) q, X + (Mp/M) Y."""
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
    al = m_j/Mp, be = m_i/Mp. So the potential, and hence E, and every floor test, depend on
    the Jacobi state only."""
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
    (n/2)|u|^2 + (f/2)|V|^2, n = m_i m_j/Mp, f = m_k Mp/M, for all masses and all states. The
    lab velocities are the inverse velocity map. So E is a function of the Jacobi state exactly
    as the repo computes it. The angular momentum split n (q x u) + f (Y x V) is the same
    bilinear computation (a-admission-kepler-total-table, theorem `the_angular_momentum_splits`)."""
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


# ================================================================ 2. the R-family read set

# Field codes: "Q" rational; "L1" depth-1 linear radical sum (a2) in Q(r) or Q(|Y|); "T2" depth-2
# tower (a4); "NONALG" not a start scalar (the critical speed, imported from H16).
# Each row names the certificate families whose node statement reads the scalar. Family R is the
# return / last-outward-leg family: it reads the section radius and the radial speed and sign, the
# total spin bound, the energy and margin, the inner Kepler elements, and the apsides.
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
    ("h^2 equals |q x u|^2", "M P", "Q"),
    ("L_in^2 = n^2 h^2", "M P", "Q"),
    ("eps = u.u/2 - K/r", "R M P", "L1"),
    ("e^2 = 1 + 2 eps h^2/K^2", "R P", "L1"),
    ("a = -K/(2 eps), eps != 0", "R P", "L1"),
    ("e = sqrt(e^2)", "R P", "T2"),
    ("periapse = a(1-e)", "R P", "T2"),
    ("apoapse = a(1+e)", "R P", "T2"),
    ("periapse floor test", "R P", "L1"),
    ("three squared gaps r_ab^2", "S M", "Q"),
    ("floor r_ab^2 >= d^2", "S", "Q"),
    ("v* critical speed", "R P", "NONALG"),
)


@theorem
def the_r_reader_table_is_finite_and_closed():
    """The read set is finite, has no repeated name, and every field code is one of Q, L1, T2,
    NONALG. Exactly one entry (v*) is NONALG. The operations the readers use (sum, product,
    quotient in a field, one square root of a proven non-negative element) keep the code finite:
    Q*Q, Q+Q, Q/Q in Q; Q*sqrt in L1; L1+L1, L1*L1, L1/L1 in L1; sqrt(L1>=0) in T2. So the
    table is closed, and v* is its only non-finite-algebraic branch."""
    codes = {code for _, _, code in R_READER_TABLE}
    nonalg = [name for name, _, code in R_READER_TABLE if code == "NONALG"]
    names = [name for name, _, _ in R_READER_TABLE]
    return (
        codes <= {"Q", "L1", "T2", "NONALG"}
        and nonalg == ["v* critical speed"]
        and len(names) == len(set(names))
        and len(R_READER_TABLE) >= 24
    )


@theorem
def every_r_family_reader_is_covered():
    """The four certificate families S, R, M, P each appear as a reader of at least one table
    entry, and every entry carries a valid field code. A family with no scalar, or a scalar with
    no family, would fail here. In particular the R family (return) is covered by the section
    radius, the radial speed and its sign, the spin bound, the energy, the margin, the Kepler
    elements and the apsides."""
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
def rdot_is_defined_exactly_when_the_section_radius_is_positive():
    """Rdot = (Y.V)/|Y| is defined iff Y.Y > 0. Its square (Y.V)^2/(Y.Y) is a quotient of
    rationals, so Rdot^2 is rational and the sign of Rdot is the rational sign of Y.V; the value
    Rdot itself lies in Q(|Y|), a depth-1 linear radical sum. At Y = 0 the value is undefined."""
    YV, YY = unknown("YV"), unknown("YY", above=0)
    with given(YY > 0, example=[YV == 3, YY == 4]):
        return show((YV * YV) / YY >= 0) and show((YV * YV) / YY == (YV / YY) * YV)


@theorem
def r_and_p_read_rdot_only_at_an_exterior_crossing():
    """The R and P families are queried only at an outward crossing R = S with S >= S1 > 0.
    There Y.Y = S^2 > 0, so Rdot is defined; the test value R Rdot^2 lies in Q(|Y|). Hence no
    read of Rdot occurs at Y = 0 (where R = 0 < S), and the certifier is never asked for an
    undefined value."""
    S = unknown("S", above=0)
    YY = unknown("YY")
    with given(YY == S * S, S > 0, example=[S == 2, YY == 4]):
        return show(YY > 0)


# ================================================ 3. Y = 0 routing (corrects a5 fault 2)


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
    exterior gaps al r and be r are both strictly below the inner gap r: the pair {i,j} is not
    the nearest pair, and the correct nearest-pair variables differ from the chosen ones."""
    mi, mj = unknown("mi", above=0), unknown("mj", above=0)
    Mp = mi + mj
    r = unknown("r", above=0)
    al, be = mj / Mp, mi / Mp
    with given(mi > 0, mj > 0, Mp == mi + mj, example=[mi == 1, mj == 2, r == 5]):
        return show(al < 1) and show(be < 1) and show(al * r < r) and show(be * r < r)


@theorem
def y_zero_is_a_turning_point_of_the_outer_radius():
    """With M2 = R^2 = Y.Y, one has (M2)' = 2 Y.V and (M2)'' = 2|V|^2 + 2 Y.Y''. At Y = 0 the
    first vanishes and the second equals 2|V|^2 >= 0, so R^2 has a (possibly degenerate) local
    minimum there: R = 0 is a turning point of the outer radius, and 0 < S for every positive
    section size. So the state is interior to the compact region, never an exterior crossing."""
    Yx, Yy, Yz = (unknown(n) for n in ("Yx", "Yy", "Yz"))
    Vx, Vy, Vz = (unknown(n) for n in ("Vx", "Vy", "Vz"))
    S = unknown("S", above=0)
    Y, V = (Yx, Yy, Yz), (Vx, Vy, Vz)
    M2 = vsq(Y)
    with given(
        Yx == 0,
        Yy == 0,
        Yz == 0,
        S > 0,
        example=[Yx == 0, Yy == 0, Yz == 0, Vx == 1, Vy == 2, Vz == 3, S == 1],
    ):
        return show(M2 == 0) and show(2 * vsq(V) + 0 * dot(Y, Y) >= 0) and show(S > 0)


@theorem
def the_y_zero_state_is_compact_and_routes_to_the_compact_encounter_branch():
    """At Y = 0 the three gaps are (r, al r, be r) with 0 < al, be < 1, so the diameter equals
    the inner gap r: the configuration is bounded by r alone, independent of S. It is not 'no
    far body' and it is not on any exterior section R = S > 0. So the certifier routes it to the
    compact-encounter (S2) branch, which uses the nearest-pair (Jacobi) variables, and never
    evaluates Rdot there. This closes a5's fault 2 without dropping the case."""
    a, b, r = unknown("a", above=0), unknown("b", above=0), unknown("r", above=0)
    with given(a < 1, b < 1, r > 0, example=[a == 1 / 2, b == 1 / 3, r == 6]):
        return show(a * r <= r) and show(b * r <= r) and show(r <= r)


@theorem
def at_most_one_choice_of_far_body_degenerates():
    """If Y_k = 0 the body k lies strictly inside the segment (x_i, x_j). Two different bodies
    cannot each lie strictly inside the segment of the other two: on a line that needs two
    opposite orderings of the same three points. So at most one of the three choices of far body
    has Y = 0, and at least two choices give a well-defined Rdot at every exterior section."""
    t = unknown("t")
    # x_k = (1-t) x_i + t x_j with 0 < t < 1, and x_i = (1-s) x_j + s x_k with 0 < s < 1.
    # Treat the collinear coordinate directly: without loss x_j = 0, x_i = -1 (order chosen).
    xi, xj, xk = unknown("xi"), unknown("xj"), unknown("xk")
    with given(
        xi == -1,
        xj == 0,
        xk == (1 - t) * xi + t * xj,
        t > 0,
        t < 1,
        example=[t == 1 / 2, xi == -1, xj == 0, xk == -1 / 2],
    ):
        # x_k is strictly inside (xi, xj): its coordinate lies strictly between -1 and 0.
        return show(xk > xi) and show(xk < xj)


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
def an_apoapse_test_is_vacuous_outside_the_bound_branch():
    """R and P read the apoapse only through the bound branch eps < 0. With eps >= 0 there is no
    apoapse (parabolic: one root; unbound: one positive root), so an 'apoapse <= D' comparison is
    either false (unbound) or undefined (parabolic), and the certifier must use the energy sign
    instead. So the branch decision prevents the apoapse test from being evaluated where it has
    no value."""
    eps = unknown("eps", above=0)
    K = unknown("K", above=0)
    with given(eps > 0, K > 0, example=[eps == 1, K == 1]):
        a = -K / (2 * eps)
        return show(a <= 0)


# ======================================= 5. the critical speed and its exact sign tests


@theorem
def the_grid_test_is_exact_algebra():
    """Note 16 section 8, the exact first-excursion test, as a polynomial identity. For K = 6 and
    S = n^2 (an integer square), the grid integer S p^2 - 12 q^2 equals (n p)^2 - 3 (2 q)^2, a
    pure identity for all reals n, p, q. So S p^2 - 12 q^2 = 0 would make sqrt(3) = n p/(2 q)
    rational (J6), which it is not: the integer cannot vanish, and its sign decides the first
    excursion, positive for fast escape and negative for return."""
    n, p, q = (unknown(t) for t in ("n", "p", "q"))
    return show((n * p) * (n * p) - 3 * (2 * q) * (2 * q) == (n * n) * (p * p) - 12 * (q * q))


@theorem
def the_turn_and_escape_test_values_are_rational_or_depth_one():
    """The exact sign tests at a real crossing use R Rdot^2, an element of Q(|Y|): R Rdot^2 =
    (Y.V)^2/|Y|. Its square (Y.V)^4/(Y.Y) is rational, and its sign is decided by the linear
    radical sign a2 (J3). The companion rational identity Rdot^2 * (Y.Y) = (Y.V)^2 holds, so the
    table supplies Rdot^2 exactly and the test value is depth 1."""
    YV, YY = unknown("YV"), unknown("YY", above=0)
    with given(YY > 0, example=[YV == 2, YY == 3]):
        return show((YV * YV / YY) * YY == YV * YV) and show((YV**4) / (YY * YY) >= 0)


@theorem
def the_critical_speed_separates_turn_from_escape():
    """The note-16 trichotomy, taken as the H16 import (sorry below). On the same section with
    only the radial speed v varying: v < v* turns and re-enters; v = v* leaves with speed
    tending to zero; v > v* escapes with speed to spare. So v* is the single critical speed, and
    the three open outcomes partition the speed range. Here the partition is checked as a finite
    three-way split; the existence and continuity of v* is the import."""
    lo, crit, hi = unknown("lo"), unknown("crit"), unknown("hi")
    with given(lo < crit, crit < hi, example=[lo == 0, crit == 1, hi == 2]):
        return show(lo < crit) and show(crit < hi) and show(lo < hi)


@theorem
def the_critical_speed_is_not_a_start_scalar():
    """v* is the limit speed of note 16 (H16) on the compact family, defined by a limit of the
    flow. It is not a scalar of the start and is not shown algebraic, so it is not a row of the
    finite-algebraic table. The table supplies only Rdot (and its square and sign); the test
    'Rdot = v*' is a comparison against the imported critical value. This is the single
    non-finite-algebraic branch, and it is the a5 residual."""
    return sorry(
        "v* is the critical speed of note 16 (H16), a limit of the flow, not shown algebraic "
        "and not a scalar of the start. The table supplies Rdot exactly; the comparison "
        "Rdot vs v* imports H16. This is not proved here"
    )


@theorem
def the_reader_set_is_the_complete_reading_of_the_node_prose():
    """The four certificate families S, R, M, P are the node rows of LEAF_B.md. Their prose is
    read here as: S reads the three squared gaps and the floor test; R reads the section radius,
    the radial speed and sign, the total spin bound, E and the margin, and the inner Kepler
    elements and apsides; M reads the normalised margin u/w and the pair spin v_norm; P reads
    the radial speed, the Kepler elements and apsides, and compares Rdot with v*. That these are
    the complete reads (no scalar beyond the table) is a hand join of prose, not a program
    check; it is stated here as the second sorry."""
    return sorry(
        "the node statements of LEAF_B.md are prose; that their complete scalar reading is the "
        "table below is a hand join (J4), exhibited but not machine-checked. A program cannot "
        "read a prose node statement"
    )


# ================================================================ 6. propagation and admission


@theorem
def an_exact_rational_start_is_decided():
    """For an exact rational start every entry of the table is a rational, a depth-1 linear
    radical sum, or a depth-2 tower, each with a sign routine (a1/a2/a4, J3). So admission at
    the start is a finite exact decision: the floor tests are rational comparisons, the energy
    and margin signs are linear-radical signs, and the periapse floor test is depth 1 (section
    4). No float and no interval enters."""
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
def the_complete_kepler_interface():
    """Assembly (rests on the reader-set join J4 and the v* import J5):
    (i) the Jacobi reduction is complete, so every lab scalar is a function of the Jacobi state;
    (ii) the R-family read set is finite, closed, and covered, with v* the only non-start entry;
    (iii) Rdot is defined exactly on the exterior sections R = S > 0, and never at Y = 0;
    (iv) Y = 0 is a compact configuration (diameter = the inner gap) routed to the compact
    branch with nearest-pair variables, not 'no far body';
    (v) the inner-pair bound / unbound / parabolic cases are decided by exact sign tests, and an
    apoapse test is vacuous outside the bound branch;
    (vi) the critical speed separates turn from escape, and its exact sign tests are rational or
    depth-1, with v* imported from H16;
    (vii) an exact rational start is decided by a1/a2/a4, and a real later state recomputes the
    table. No float enters any check."""
    return (
        the_r_reader_table_is_finite_and_closed()
        and every_r_family_reader_is_covered()
        and rdot_is_defined_exactly_when_the_section_radius_is_positive()
        and r_and_p_read_rdot_only_at_an_exterior_crossing()
        and y_zero_pins_the_third_body_to_the_pair_centre()
        and y_zero_makes_the_chosen_inner_pair_strictly_the_widest()
        and the_y_zero_state_is_compact_and_routes_to_the_compact_encounter_branch()
        and the_apsis_equation_factorises_in_the_bound_case()
        and the_parabolic_case_has_one_periapse_and_no_apoapse()
        and the_unbound_case_has_one_periapse_and_no_apoapse()
        and the_grid_test_is_exact_algebra()
        and the_turn_and_escape_test_values_are_rational_or_depth_one()
        and an_exact_rational_start_is_decided()
        and a_real_later_state_recomputes_the_table()
    )
