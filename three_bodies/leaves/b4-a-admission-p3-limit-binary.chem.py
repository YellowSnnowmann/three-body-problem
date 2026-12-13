"""b4-a-admission-p3-limit-binary (v2): the P3 decision, reduced to H_alg and two obligations.

This file revises the earlier version. That version left the P3 decision as
"decided iff a_inf and e_inf are algebraic" with the general algebraicity H_alg as the one open
premise. This file keeps the sufficiency direction and reduces the rest (see the .md, sections 0, 5,
7). It does NOT refute the equivalence:

  * a_inf is ALWAYS algebraic under H1 to H5 (Part A). Proved-conditional on J-A, J-B.
  * Under the equality rho_inf = d, e_inf (and |s_inf|) are fixed algebraic (Part B). Proved.
  * The P3 verdict is a comparison of the computable real rho_inf with the rational d. The decision
    criterion imported from S2-l1 (J-F) is a COMPUTABLE SEPARATION, not algebraicity; algebraicity
    is a sufficient route and one route to a separation, not the criterion. The criterion is itself
    proved-conditional (three sorries), is not re-proved here, and does not produce a separation.
    A route's not using algebraicity does NOT refute "decided <=> algebraic": it exhibits no decided
    limit whose e_inf is non-algebraic. The converse is H_alg, open (Part D).
  * Off the equality, e_inf is not fixed by the conserved quantities E and L, so no structural
    argument gives its algebraicity (Part E). This is the obstruction; it is not a decision input.

Joins made by reading (no program checks them). Numbered as in the .md file.
  J-A  The P3a limits (p3-limit-binary-exists.md, proved-conditional): under H1 to H5 the inner
       elements converge, eps -> eps_inf, s -> s_inf, A -> A_inf, with the explicit R^(-3/2) rate,
       and R' -> 0. The convergence is a separate obligation (O1), not re-proved here.
  J-B  The Jacobi split of the total energy is exact (textbook; checked at rational samples in
       p3-limit-binary-rational-condition.chem.py). It gives eps_inf = E/M_in.
  J-C  A rational start has algebraic total energy E in Q(sqrt q12, sqrt q13, sqrt q23), degree at
       most 2^3 = 8 (a1/a3/a4; the square-root independence INDEP is the sibling leaf
       b4-a-admission-radical-independence-sign, not re-proved here).
  J-D  p3-strict-limit-clearance.md: the tail arithmetic from a rational gap delta <= rho_inf - d
       (a separation, not an algebraicity) to a distance floor. A separate obligation (O2). It
       CONSUMES the separation as input; it does not produce one.
  J-E  The periapse-equality identity (p3-limit-periapse-equality.md (4.2)): rho_inf = d iff
       eps_inf d^2 + m d - |s_inf|^2/2 = 0 with d < a_inf.
  J-F  c3-p2-s2-l1-decidable-iff-computable-separation.md, Theorem (S2-l1): a three-way sign
       decision on a computable real against a fixed value is decided (robustly) iff a computable
       separation phi > 0 exists. Used here for the criterion; not re-proved. It is itself
       proved-conditional (three named sorries) and is an existence statement, not a construction.
  J-L  Elementary disjunctive syllogism: "gap = 0 or gap >= phi" with "gap < phi" gives "gap = 0".
       Used to read the straddle-branch theorem (Part D) as the equality branch.
Nothing here is a float run. All arithmetic below is exact rational/symbolic.
"""

from chemlean import *

# ---------------------------------------------------------------- Part A: a_inf fixed by the energy


@theorem
def the_limit_semi_major_axis_is_fixed_by_the_total_energy():
    """Under H1 to H5 the limit inner energy is eps_inf = E/M_in (J-A, J-B), M_in = m1 m2/(m1+m2),
    E < 0. With a_inf = m/(2|eps_inf|) and m = m1+m2 this gives a_inf = m1 m2/(2|E|). So a_inf is
    fixed by the energy alone, whatever the departure, and is algebraic whenever E is (J-C)."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    nE = unknown("nE", above=0)  # nE = |E|, and E < 0
    eps, a, m = unknown("eps"), unknown("a", above=0), unknown("m", above=0)
    with (
        given(m1 > 0, m2 > 0, nE > 0, eps < 0),
        given(m == m1 + m2, eps * m1 * m2 == -nE * m, a == m / (2 * -eps)),
    ):
        return show(a == m1 * m2 / (2 * nE))


@theorem
def a_rational_start_has_energy_in_a_field_of_degree_at_most_eight():
    """E = (1/2) sum m_i |v_i|^2 - sum m_i m_j / r_ij with r_ij = sqrt(q_ij), q_ij rational.
    The kinetic part is rational and the potential lies in the span of at most three square roots,
    so E lies in a multiquadratic field of degree at most 2^3 = 8 over Q (J-C). Count only: the
    independence of the square classes is INDEP, held in
    b4-a-admission-radical-independence-sign."""
    return show(2**3 == 8)


# ------------------------------------------------- Part B: the equality fixes e_inf and |s_inf|


@theorem
def equality_fixes_the_limit_eccentricity():
    """Under rho_inf = d, with rho_inf = a_inf(1 - e_inf) and a_inf = m1 m2/(2|E|),
    e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2). So e_inf is a fixed algebraic number of degree at
    most that of E: the equality removes the only flow dependence (the limit spin)."""
    a, e = unknown("a", above=0), unknown("e")
    d, m1m2, nE = unknown("d", above=0), unknown("m1m2", above=0), unknown("nE", above=0)
    with given(a > 0, d > 0, m1m2 > 0, nE > 0), given(a == m1m2 / (2 * nE), a * (1 - e) == d):
        return show(e == 1 - 2 * d * nE / m1m2)


@theorem
def equality_fixes_the_limit_spin_square():
    """Under the equality the limit spin is fixed too: e_inf^2 = 1 - |s_inf|^2/(m a_inf) gives
    |s_inf|^2 = m a_inf (1 - e_inf^2) = m d (2 - d/a_inf) with a_inf = m1 m2/(2|E|). The whole
    limit binary is algebraic under the equality, with no flow limit left in it."""
    m, a, e = unknown("m", above=0), unknown("a", above=0), unknown("e")
    d, s2 = unknown("d", above=0), unknown("s2")
    m1m2, nE = unknown("m1m2", above=0), unknown("nE", above=0)
    with (
        given(a > 0, d > 0, m1m2 > 0, nE > 0),
        given(a == m1m2 / (2 * nE), a * (1 - e) == d, s2 == m * a * (1 - e**2)),
    ):
        return show(s2 == m * d * (2 - d / a))


@theorem
def the_limit_spin_threshold_is_fixed_by_the_rational_data():
    """The equality threshold |s_inf|^2 = m d (2 - d/a_inf), with a_inf = m1 m2/(2|E|), is
    2 m d - 2 m d^2 |E|/(m1 m2): an explicit expression in the masses, d and the fixed algebraic
    energy, with no flow limit. This is the residual r36 'rational condition', made exact: an
    algebraic equation fixed by the start, not a rational one."""
    m, d = unknown("m", above=0), unknown("d", above=0)
    a, m1m2, nE = unknown("a", above=0), unknown("m1m2", above=0), unknown("nE", above=0)
    with given(a > 0, d > 0, m1m2 > 0, nE > 0), given(a == m1m2 / (2 * nE)):
        return show(m * d * (2 - d / a) == 2 * m * d - 2 * m * d**2 * nE / m1m2)


@theorem
def noncircular_limit_is_decided_by_the_data_alone():
    """e_inf = 1 - 2 d |E|/(m1 m2). So e_inf > 0 iff 2 d |E| < m1 m2, and e_inf >= 0 iff
    2 d |E| <= m1 m2. The circular case e_inf = 0 is the exact equality 2 d |E| = m1 m2, decided by
    the data, not by a flow limit."""
    d, nE = unknown("d", above=0), unknown("nE", above=0)
    m1m2, e = unknown("m1m2", above=0), unknown("e")
    with given(m1m2 > 0, nE > 0), given(e == 1 - 2 * d * nE / m1m2):
        with given(2 * d * nE < m1m2):
            forward = show(e > 0)
        with given(e > 0):
            backward = show(2 * d * nE < m1m2)
        return forward and backward


# ------------------------------------------------- Part C: the verdict is a comparison on the limit


@theorem
def the_periapse_gap_is_the_eccentricity_gap():
    """rho - d = a (e* - e) when rho = a(1 - e) and d = a(1 - e*). So the P3 comparison rho vs d
    is the comparison of the limit eccentricity e with the fixed algebraic threshold
    e* = 1 - d/a_inf."""
    a, e, estar = unknown("a", above=0), unknown("e"), unknown("estar")
    rho, d = unknown("rho"), unknown("d")
    with given(rho == a * (1 - e), d == a * (1 - estar)):
        return show(rho - d == a * (estar - e))


@theorem
def the_spin_square_gap_factors_through_the_eccentricity_gap():
    """|s|^2 - |s*|^2 = m a (e* - e)(e* + e) when |s|^2 = m a (1 - e^2) and
    |s*|^2 = m a (1 - e*^2). With e, e* >= 0 the factor e* + e is nonnegative, so the sign of the
    spin-square gap is the sign of e* - e: the same test as rho vs d. The exact reduction of the
    'decidable test on the limit elements' to one algebraic comparison."""
    m, a = unknown("m", above=0), unknown("a", above=0)
    e, estar, s2, sstar2 = unknown("e"), unknown("estar"), unknown("s2"), unknown("sstar2")
    with given(s2 == m * a * (1 - e**2), sstar2 == m * a * (1 - estar**2)):
        return show(s2 - sstar2 == m * a * (estar - e) * (estar + e))


@theorem
def a_smaller_limit_eccentricity_raises_the_limit_periapse():
    """e < e* with a > 0 gives a(1 - e) > a(1 - e*). The direction of the rho vs d test."""
    a, e, estar = unknown("a", above=0), unknown("e"), unknown("estar")
    with given(a > 0, e < estar):
        return show(a * (1 - e) > a * (1 - estar))


@theorem
def a_smaller_nonnegative_eccentricity_squares_smaller():
    """0 <= e < e* gives e^2 < e*^2. The monotonicity that lets the spin-square test read the
    same direction as the periapse test."""
    e, estar = unknown("e"), unknown("estar")
    with given(e >= 0, e < estar):
        return show(e**2 < estar**2)


@theorem
def a_smaller_limit_eccentricity_raises_the_limit_spin_square():
    """0 <= e < e* with m, a > 0 gives m a (1 - e^2) > m a (1 - e*^2). The same direction of the
    spin-square test, so the two tests agree on the open range."""
    m, a, e = unknown("m", above=0), unknown("a", above=0), unknown("e")
    estar = unknown("estar")
    with given(m > 0, a > 0, e >= 0, e < estar):
        return show(m * a * (1 - e**2) > m * a * (1 - estar**2))


# ---- Part D: the imported criterion is a separation; algebraicity is one route, not a refutation


@theorem
def a_lower_bound_above_the_floor_is_a_verdict():
    """A one-sided enclosure suffices for a strict verdict: lo > d with rho_inf >= lo gives
    rho_inf > d. No algebraicity of e_inf, no two-sided enclosure. This is the strict-clearance
    route (p3-strict-limit-clearance, join J-D): a rational delta = lo - d > 0 is a separation."""
    lo, rho, d = unknown("lo"), unknown("rho"), unknown("d")
    with given(d < lo, lo <= rho):
        return show(d < rho)


@theorem
def an_upper_bound_below_the_floor_is_a_verdict():
    """Symmetric one-sided verdict: rho_inf <= hi < d gives rho_inf < d. A hit is decided from
    one side, again with no algebraicity."""
    hi, rho, d = unknown("hi"), unknown("rho"), unknown("d")
    with given(rho <= hi, hi < d):
        return show(rho < d)


@theorem
def a_straddling_enclosure_puts_the_gap_below_its_own_length():
    """rho_inf and d both in [lo, hi] give |rho_inf - d| <= hi - lo; with hi - lo < phi the gap is
    below phi. The gap the enclosure can witness is bounded by the enclosure's length."""
    lo, hi, rho, d, phi = (
        unknown("lo"),
        unknown("hi"),
        unknown("rho"),
        unknown("d"),
        unknown("phi"),
    )
    with given(lo <= rho, rho <= hi, lo <= d, d <= hi, hi - lo < phi):
        return show(abs(rho - d) < phi)


@theorem
def a_separated_pair_is_not_straddled_by_a_short_enclosure():
    """The contrapositive that carries the force of the separation: if the gap is at least phi
    (the separated, non-equality case) then an enclosure that straddles d has length at least phi.
    So an enclosure shorter than phi either does not straddle d (a strict verdict) or straddles it
    only in the equality case gap = 0. With J-L this is the equality branch of the decision."""
    lo, hi, rho, d, phi = (
        unknown("lo"),
        unknown("hi"),
        unknown("rho"),
        unknown("d"),
        unknown("phi"),
    )
    with given(lo <= rho, rho <= hi, lo <= d, d <= hi, abs(rho - d) >= phi):
        return show(hi - lo >= phi)


@theorem
def the_floor_at_or_above_the_limit_axis_needs_no_limit_eccentricity():
    """When d >= a_inf the verdict is '<' for every departure: rho_inf = a_inf(1 - e_inf) <= a_inf
    <= d, decided by a_inf alone. This does NOT refute 'decided => e_inf algebraic': a_inf is
    algebraic (Part A), and e_inf is simply not needed for this decision, so the case says nothing
    about whether e_inf is algebraic. It only shows a verdict that does not consult e_inf."""
    a, e, rho, d = unknown("a"), unknown("e"), unknown("rho"), unknown("d")
    with given(a > 0, e >= 0, e <= 1, rho == a * (1 - e), d >= a):
        return show(rho <= d)


# ---- Part E: the obstruction - E and L do not fix the limit eccentricity


@theorem
def the_angular_momentum_does_not_fix_the_spin_shift():
    """The only conserved vectors are E (one scalar) and L = M_in s_inf + M_out h_inf. In the
    plane these are two scalars for the two unknown limit scalars s_inf, h_inf. A shift
    s_inf -> s_inf + M_out t, h_inf -> h_inf - M_in t leaves L unchanged; so L does not determine
    s_inf, and e_inf = |A_inf| is not determined by the conserved quantities. This is why no
    structural argument forces general algebraicity (H_alg)."""
    m_in, m_out = unknown("m_in"), unknown("m_out")
    s, h, t = unknown("s"), unknown("h"), unknown("t")
    return show(m_in * (s + m_out * t) + m_out * (h - m_in * t) == m_in * s + m_out * h)


@theorem
def a_nonzero_spin_shift_changes_the_spin():
    """The shift above is non-trivial: with M_out > 0 and t != 0 the shifted spin differs from
    s_inf. So the conserved-quantity count leaves a genuine free direction in s_inf, and e_inf
    with it."""
    m_out, s, t = unknown("m_out"), unknown("s"), unknown("t")
    with given(m_out > 0, t != 0):
        return show(abs((s + m_out * t) - s) > 0)


# ------------------------------------------------------- why the note-132 route does not close


@theorem
def the_note_132_distance_is_below_the_known_element_error():
    """Note 132 uses a distance R^(-C) with C >= 3 (its section 2), while the elements are known
    only to R^(-3/2). With x = R^(-1/2) in (0,1), R^(-C) = x^(2C) <= x^6 < x^3 = R^(-3/2). So the
    algebraic limit is not within note 132's distance of the state, and the invalid route has no
    premise."""
    x = unknown("x", above=0)
    with given(x < 1):
        return show(x**6 < x**3)


# --------------------------------------------- the two separate obligations and the named premise


@theorem
def p3_limit_binary_exists_is_a_separate_obligation():
    """O1. Not re-proved here. The existence of the limit binary with explicit constants
    (p3-limit-binary-exists.md): under H1 to H5, eps, s, A converge with
    |X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2) and R' -> 0. It is itself proved-conditional on H1
    to H5 with one named sorry. This leaf uses its conclusions only through join J-A, and supplies
    the exact algebraic content of the limit in return."""
    return sorry(
        "p3-limit-binary-exists: the convergence of the inner elements with the explicit R^(-3/2) "
        "rate under H1 to H5. A separate obligation "
        "(p3-limit-binary-exists.md, proved-conditional); "
        "taken here as hypothesis J-A, not re-proved."
    )


@theorem
def p3_strict_limit_clearance_is_a_separate_obligation():
    """O2. Not re-proved here. The tail arithmetic (p3-strict-limit-clearance.md): given a rational
    gap delta <= rho_inf - d (a separation), a_hi, R(t) >= S0 and a finite-prefix floor, every gap
    stays above d for t >= T_tail. It is itself proved-conditional with four named sorries. This
    leaf supplies the limit input; the leaf already decides rho_inf > d from the separation delta,
    not from any algebraicity."""
    return sorry(
        "p3-strict-limit-clearance: the tail time arithmetic joining the limit periapse rate and "
        "the finite prefix to a distance floor. A separate obligation "
        "(p3-strict-limit-clearance.md, proved-conditional); not re-proved here."
    )


@theorem
def the_general_limit_spin_algebraicity_is_open():
    """H_alg: for a general zero-speed departure (H1 to H5, no equality assumed), |s_inf| is
    algebraic of computable degree and height. This is the open premise, not a step shown here.
    Under the equality it is fixed (Part B); E and L do not force it in general (Part E). It is one
    sufficient route to deciding the equality face rho_inf = d (via the exact test of Part C); a
    supplied computable separation phi would be another, so algebraicity is not uniquely necessary
    there. The strict faces need neither: given a separation they are decided by one-sided
    enclosures, but the separation is an input (O2 consumes one) and is not produced here."""
    return sorry(
        "H_alg: for a general zero-speed departure (H1 to H5, no equality assumed), the limit spin "
        "|s_inf| is algebraic of computable degree and height. Open. Under the equality it is "
        "fixed (Part B); E and L do not fix it in general (Part E). One sufficient route to the "
        "equality verdict, not the only one (a supplied separation also decides it)."
    )
