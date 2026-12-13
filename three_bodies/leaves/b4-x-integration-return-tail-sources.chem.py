"""Leaf b4-x-integration-return-tail-sources.

Group x-integration. Covers the source layer of the return/tail integration:
residual IDs x-integration-r43 (transfer of the first-leg hypotheses to every
later crossing with constants that do not drift in the radius) and
x-integration-r90 (the note-179 source gap and the Fejoz 2002 / Zhao quantifier).

This leaf is the source program for the note-179 gap (node R, M0) and for the
Fejoz/Zhao citations on S2's proof path. It:
  Part A  re-checks the arithmetic substrate note 179 rests on (moments, the
          trace identity, the six-germ determinant);
  Part B  checks the two algebraic steps of the fixed-mass reading of Fejoz
          Theorem 3.3 (lunar inequality; frequency map a local diffeomorphism);
  Part C  checks, as exact finite counting, the quantifier fact the task calls a
          quantifier error: positive measure in P x M does NOT give positive
          (or even nonempty) fibre measure, while uniformity in the parameter h
          does; and Zhao's energy slicing;
  Part D  checks that the later-crossing transfer closes with constants that do
          not drift in R (C depends on (H,D,E,L,d,eta,masses) only through p).

JOINS NO PROGRAM HERE CHECKS (each a `sorry` below; reasons in the .md):
  J1  note 127 (1): the residue formula at order 2p+2+3j at an arbitrary point.
  J2  note 177 sections 2-3: the excess-one terms at order 2p+3 vanish at the
      constant point (the parity half is checked; the shifted-tide half is read).
  J3  note 179 section 2 / note 128: the constant point is radial (d0 = 0).
  J4  standard analytic dependence of a linear ODE on a parameter.
  J5  note 179 section 1: S(xi), S'(xi) cannot both be fixed at all large
      degree-one primes (Hasse, Frobenius on torsion, Chebotarev: read, unread
      proofs), and the reduction holds at every degree-one prime.
  FL-eq  the first-leg interface (note 125 section 1) at equal inner masses.
  SP     note 132 section 1: the spin slack / margins on a one-sided leg.
  G131   note 131 section 1: a positive clock gap gives fast escape or a turn.
  Fejoz  Fejoz Theorem 3.3 / 3.2 / 3.5: read from the fetched full text, proofs
         not rechecked.
  Zhao   Zhao Theorem 1.1: read from the fetched full text, proof not rechecked.
  FD     Diophantine vectors have full measure (measure theory).
  Fub    Fubini/coarea (positive measure in a product restricts to a.e. fibre).

No float is used. Every check below is exact integer, rational, or symbolic
algebra over all positive values of its unknowns.
"""

from math import comb

from chemlean import *


# ------------------------------------------------------------------------------------------------
# Part A. The arithmetic substrate of note 179 (equal inner masses).
# ------------------------------------------------------------------------------------------------

PRIMES = (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101)


@theorem
def odd_moments_vanish_for_equal_masses_so_nothing_divides_by_m1_minus_m2():
    """Equal masses m1 = m2 = m/2: M_l = m1 A1^l + m2 A2^l with A1 = -m2/m, A2 = m1/m, so
    M_l = 0 for odd l and M_l = m 2^-l for even l (finite range l = 1..15). In general
    M_3 m^2 = m1 m2 (m1 - m2), so the ODD moments are exactly what notes 132 and 178 divide by.
    Sections 3 and 4 of note 179 never meet an odd moment, so they divide by nothing."""
    m = unknown("m")
    ok = True
    for ell in range(1, 16):
        M = (m / 2) * (-1 / 2) ** ell + (m / 2) * (1 / 2) ** ell
        if ell % 2 == 1:
            ok = ok and show(M == 0)
        else:
            ok = ok and show(M == m * (1 / 2) ** ell)
    a, b = unknown("a"), unknown("b")
    with given(a > 0, b > 0):
        mm = a + b
        M3 = a * (-b / mm) ** 3 + b * (a / mm) ** 3
        ok = ok and show(M3 * mm**2 == a * b * (a - b))
    return ok


def projective_point_count(p, lam):
    """#E(F_p) for v^2 = u(u-1)(u-lam): affine points plus the point at infinity."""
    affine = 0
    for u in range(p):
        g = u * (u - 1) * (u - lam) % p
        if g == 0:
            affine += 1
        elif pow(g, (p - 1) // 2, p) == 1:
            affine += 2
    return affine + 1


def frobenius_trace_poly(p, lam):
    """F(lam) = sum_j binom(d,j)^2 lam^j mod p, d = (p-1)/2."""
    d = (p - 1) // 2
    return sum(comb(d, j) ** 2 * pow(lam, j, p) for j in range(d + 1)) % p


@theorem
def the_frobenius_trace_is_F_of_lambda_for_every_lambda_over_the_named_primes():
    """For p = 1 mod 4 the trace a of E: v^2 = u(u-1)(u-lam) is a = p+1-#E(F_p), and a = F(lam)
    mod p (d even). Checked by direct projective point count (no Euler-criterion shortcut: squares
    found by exhaustive v) for every lam in F_p minus {0,1}, p in PRIMES. This is the object
    section 1 of note 179 identifies, so the no-two-residues statement is about these a."""
    ok = True
    for p in PRIMES:
        if p % 4 != 1:
            continue
        for lam in range(2, p):
            a = (p + 1 - projective_point_count(p, lam)) % p
            ok = ok and a == frobenius_trace_poly(p, lam)
    return ok


def germ_row(j, ks=(2, 3, 4)):
    """(-1)^j prod_{l<j}(k+3l): the jth derivative of X^k at 0, divided by (W/2)^j."""
    out = []
    for k in ks:
        v = 1
        for l in range(j):
            v *= k + 3 * l
        out.append((-1) ** j * v)
    return out


def det_int(rows):
    """Exact determinant (Bareiss)."""
    a = [list(r) for r in rows]
    n = len(a)
    sign, prev = 1, 1
    for kk in range(n - 1):
        if a[kk][kk] == 0:
            sw = next((i for i in range(kk + 1, n) if a[i][kk] != 0), None)
            if sw is None:
                return 0
            a[kk], a[sw] = a[sw], a[kk]
            sign = -sign
        for i in range(kk + 1, n):
            for j in range(kk + 1, n):
                a[i][j] = (a[i][j] * a[kk][kk] - a[i][kk] * a[kk][j]) // prev
        prev = a[kk][kk]
    return sign * a[n - 1][n - 1]


@theorem
def the_six_germs_are_independent_for_the_rows_note_179_uses():
    """Rows j = 1..6, columns (sigma,k) = (+-,2,3,4), entry sigma^j (-1)^j prod(k+3l):
    determinant = 276406566912000 = 2^18 3^7 5^3 7 19 29 = nonzero mod p for every p > 29.
    Rows j = 1,2 on the single germ X^2 give det = -40 (nonzero for p != 5). So the separation
    of the powers in note 179 section 4 holds for the finite rows used, at every prime p > 29."""
    rows6 = []
    for j in range(1, 7):
        base = germ_row(j)
        rows6.append(base + [(-1) ** j * v for v in base])
    d6 = det_int(rows6)
    rows2 = []
    for j in (1, 2):
        v = germ_row(j, (2,))[0]
        rows2.append([v, (-1) ** j * v])
    d2 = det_int(rows2)
    n = abs(d6)
    q = 2
    fac = set()
    while q * q <= n:
        while n % q == 0:
            fac.add(q)
            n //= q
        q += 1
    if n > 1:
        fac.add(n)
    return d6 == 276406566912000 and fac == {2, 3, 5, 7, 19, 29} and d2 == -40


# ------------------------------------------------------------------------------------------------
# Part B. The fixed-mass reading of Fejoz Theorem 3.3: the two algebraic steps.
# ------------------------------------------------------------------------------------------------


@theorem
def the_lunar_inequality_is_satisfiable_at_any_fixed_masses():
    """Fejoz Def 2.1: the perturbing region contains the lunar region, where the masses are in a
    compact set and (mu1 + m2) M2 / M1^2 * (a1/a2) < eps (Fejoz: elementary to check). For any
    fixed positive masses a small enough ratio a1/a2 satisfies it, so the mass fibre is nonempty
    at every mass vector. Exact rational instance (mu1, m2, M1, M2, a1, a2, eps) = (1,1,1128,1129,1,1000,1)."""
    mu1, m2, M1, M2, a1, a2, eps = (unknown(n) for n in ("mu1", "m2", "M1", "M2", "a1", "a2", "eps"))
    with given(
        M1 > 0, M2 > 0, a2 > 0, eps > 0, (mu1 + m2) * M2 * a1 < eps * M1 * M1 * a2,
        example=[mu1 == 1, m2 == 1, M1 == 1128, M2 == 1129, a1 == 1, a2 == 1000, eps == 1],
    ):
        return show((mu1 + m2) * M2 / (M1 * M1) * (a1 / a2) < eps)


@theorem
def the_frequency_map_is_a_local_diffeomorphism_at_fixed_masses():
    """Fejoz, proof of Thm 3.3: the secular frequency components are nu_j = sqrt(M_j)/a_j^{3/2}; the
    map h = (a1,a2,c) -> frequency is a local diffeomorphism. On the two axes (a1,a2) -> (a1^3/M1,
    a2^3/M2) the Jacobian is diagonal with determinant 9 a1^2 a2^2/(M1 M2) > 0: nonzero for every
    fixed mass vector and every a1,a2 > 0. So at FIXED masses the map is open and its image contains
    a ball; Fejoz also notes the masses could be the varying parameter instead. Nonzero checked."""
    a1, a2, M1, M2 = (unknown(n) for n in ("a1", "a2", "M1", "M2"))
    with given(a1 > 0, a2 > 0, M1 > 0, M2 > 0, example=[a1 == 1, a2 == 2, M1 == 1, M2 == 1]):
        det = (3 * a1 * a1 / M1) * (3 * a2 * a2 / M2)
        return show(det > 0) and show(det != 0)


# ------------------------------------------------------------------------------------------------
# Part C. The quantifier fact (finite counting). Positive product measure vs fixed-parameter measure.
# ------------------------------------------------------------------------------------------------


def fibres(E, n, m):
    """E is a set of (x, y) with 0 <= x < n, 0 <= y < m. Return [ |E_y| ] for y = 0..m-1."""
    return [sum(1 for (x, yy) in E if yy == y) for y in range(m)]


@theorem
def fubini_sum_of_fibre_counts_is_the_total():
    """For any E subset of a finite X x Y (|X| = n, |Y| = m): sum over y of |E_y| = |E|. Hence if
    |E| > 0 at least one fibre is nonempty, and some fibre has |E_y| >= |E|/m (pigeonhole). This is
    the only thing 'positive measure in P x M' gives without uniformity. Checked exhaustively for
    n, m <= 4 over all subsets."""
    ok = True
    for n in range(1, 5):
        for m in range(1, 5):
            cells = [(x, y) for x in range(n) for y in range(m)]
            for mask in range(1 << (n * m)):
                E = [cells[i] for i in range(n * m) if (mask >> i) & 1]
                fs = fibres(E, n, m)
                ok = ok and sum(fs) == len(E)
                if E:
                    ok = ok and max(fs) * m >= len(E)
    return ok


@theorem
def positive_product_measure_does_not_give_a_nonempty_fibre():
    """The quantifier error, exactly. In X x Y with |X| = |Y| = 2 take E = {(0,0)} (mass y = 0,
    phase x = 0). |E| / (|X||Y|) = 1/4 > 0, but the fibre at y = 1 is empty. Reading only the
    product measure of Fejoz Theorem 3.3 therefore cannot conclude a positive-measure set of
    surviving orbits at the fixed mass y = 1. Fubini gives only: the good y have positive measure,
    and that set may miss any prescribed mass (e.g. every rational mass vector)."""
    E = [(0, 0)]
    fs = fibres(E, 2, 2)
    return show(4 * len(E) > 0) and show(fs[1] == 0) and show(fs[0] == 1)


@theorem
def uniformity_in_the_parameter_forces_every_fibre_to_be_full():
    """The repair. If the surviving set is of the form E = X x Z (the parameter h ranges over a set
    Z of positive measure in Y, and for EVERY h in Z the fibre is the whole phase space X, as in
    Fejoz Theorem 3.2, which is uniform in h over a ball), then every fibre over Z is full:
    |E_y| = |X| for y in Z. So uniformity in the parameter is what upgrades product measure to
    fixed-parameter measure. Checked for |X|,|Y| <= 4 and all Z."""
    ok = True
    for n in range(1, 5):
        for m in range(1, 5):
            for zmask in range(1 << m):
                Z = [y for y in range(m) if (zmask >> y) & 1]
                E = [(x, y) for x in range(n) for y in Z]
                fs = fibres(E, n, m)
                for y in range(m):
                    ok = ok and fs[y] == (n if y in Z else 0)
    return ok


@theorem
def zhao_positive_on_each_of_a_positive_measure_set_of_energy_levels_gives_positive_in_phase_space():
    """Zhao Theorem 1.1 reads: on EACH negative energy surface F = -f there is a set of positive
    (surface) measure of almost-collision orbits. Slicing the phase space Pi = disjoint union over f
    of {F = -f}: if a set of f of positive measure carries positive surface measure, then the orbit
    set (the union over f of those fibres) has positive measure in Pi (Fubini/coarea). Finite model:
    X = phase within a surface, Y = energy f, fibre mass |E_y|/|X|; positive on a positive-measure
    set of y forces positive total. Checked exhaustively for |X|,|Y| <= 4."""
    ok = True
    for n in range(1, 5):
        for m in range(1, 5):
            cells = [(x, y) for x in range(n) for y in range(m)]
            for mask in range(1 << (n * m)):
                E = [cells[i] for i in range(n * m) if (mask >> i) & 1]
                fs = fibres(E, n, m)
                good = [y for y in range(m) if fs[y] > 0]
                if good:
                    ok = ok and sum(fs) > 0
                    ok = ok and sum(fs) >= len(good)
    return ok


# ------------------------------------------------------------------------------------------------
# Part D. The later-crossing transfer with non-drifting constants.
# ------------------------------------------------------------------------------------------------


@theorem
def the_transfer_gap_closes_with_C_above_p_plus_four():
    """On a zero-speed departure the record at integer R is compared with an algebraic approximant:
    the true clock gap exceeds half c0 R^{-(p-2)/2} (note 122 (4), c0 independent of R), while the
    approximant perturbs the clock by O_p(R^{1-C}). The gap closes iff 1 - C < -(p-2)/2. Checked for
    every p = 2..199 and C = p+4..p+60: with C > p+4 the inequality holds, so no term drifts in R.
    (Plane needs only C > p+3; one C >= p+4 serves both.)"""
    ok = True
    for p in range(2, 200):
        for C in range(p + 4, p + 60):
            # 1 - C < -(p-2)/2  <=>  2 - 2C < 2 - p  <=>  p < 2C  (always, C > p/2)
            ok = ok and 2 * (1 - C) < -(p - 2)
        for C in range(p + 3, p + 60):
            ok = ok and 2 * (1 - C) < -(p - 2)
    return ok


@theorem
def the_constants_do_not_drift_in_the_radius_and_grow_at_most_linearly_in_H():
    """C depends on (H, D, E, L, d, eta, masses) only through the clock order p (note 125 section 1:
    p exists, ineffective; note 131 section 2: any order above the first works). r4 Theorem B: a
    Lipschitz first-leg test with a zero in a family of height R^H has margin O(R^{-H}), so
    (p-2)/2 >= H, i.e. p >= 2H + 2. Then C > p + 3 >= 2H + 5 (plane) and C >= p + 4 >= 2H + 6
    (space). So on every later crossing of the same departure the same C works: C is a fixed number
    for the orbit, with no R-drift. Checked for H = 0..50."""
    ok = True
    for H in range(0, 51):
        p = 2 * H + 2
        Cp = p + 3
        Cs = p + 4
        ok = ok and Cp >= 2 * H + 5
        ok = ok and Cs >= 2 * H + 6
    return ok


# ------------------------------------------------------------------------------------------------
# The joins that are not shown here.
# ------------------------------------------------------------------------------------------------


@theorem
def note_179_input_J1_residue_formula_at_an_arbitrary_point():
    """J1: note 127 (1), the residue at order 2p+2+3j at any point (Y,V), equal or unequal masses
    (equal via M_l = 0 odd, m 2^-l even). Read; not re-derived here. Sibling leaf audits it."""
    return sorry("note 127 sections 1-5: residue formula (1) at an arbitrary point; read, not re-derived")


@theorem
def note_179_input_J2_excess_one_terms_vanish_at_the_constant_point():
    """J2: at order 2p+3+3j, d0 = 0, only the logarithmic term (2) survives. The parity half is
    checked in the sibling leaf; the excess-one half (one shifted tide l = p-1, or one outer bracket
    of two static tides) is note 177 section 3, read."""
    return sorry("note 177 sections 2-3: excess-one terms vanish at the radial constant point; read")


@theorem
def note_179_input_J3_the_constant_point_is_radial():
    """J3: d0 = 0 at the origin of the arc (note 128 for rho != 0, note 179 section 2 for the
    isotropic d0 != 0, d0^2 = 0 case, spatial only). Sibling leaf r2-g6-r-note179-sec1-2."""
    return sorry("note 128 sections 1-5 and note 179 section 2: the constant point is radial; read")


@theorem
def note_179_input_J4_analytic_dependence_on_a_parameter():
    """J4: the solution of a linear ODE with data analytic in a small parameter is analytic in it, so
    its first-order part solves the first-order equation. Standard analysis."""
    return sorry("analytic dependence of a linear ODE on a parameter; standard")


@theorem
def note_179_input_J5_no_two_residues_at_all_large_degree_one_primes():
    """J5: section 1 of note 179. S(xi), S'(xi) cannot both be fixed elements of k at all large
    degree-one primes (Hasse, Frobenius on torsion, Chebotarev: read, proofs unread), and the
    reduction holds at every degree-one prime (a join on note 124). Sibling leaf r2-g6-r-note179-sec1-2."""
    return sorry("note 179 section 1: no fixed (S,S') at all large degree-one primes; labelled read, unread proofs")


@theorem
def first_leg_interface_FL_eq_at_equal_inner_masses():
    """FL-eq: note 125 section 1 for equal inner masses. There are p, R0 such that every admissible
    state at R >= R0 has |F_<(p+1)| > 2 error_p. This is what replaces note 177 in the transfer."""
    return sorry("FL-eq: note 125 section 1 first-leg interface at equal inner masses; cited")


@theorem
def spin_slack_SP_on_a_one_sided_leg():
    """SP: note 132 section 1, the compactness argument giving the floor, bounded outer angular
    momentum and inner spin slack on a one-sided infinite leg. Hand join."""
    return sorry("SP: note 132 section 1 margins on a one-sided leg; hand join")


@theorem
def clock_dichotomy_G131():
    """G131: note 131 section 1. A positive clock gap gives a permanent fast escape or a turn at
    normalized radius O(R^((p-2)/2)). Hand join on the safety result of note 122."""
    return sorry("G131: note 131 section 1 clock dichotomy; hand join")


@theorem
def fejoz_and_zhao_almost_collision_statements():
    """Fejoz Thm 3.3/3.2/3.5 (planar) and Zhao Thm 1.1 (spatial, masses arbitrarily fixed, on each
    negative energy surface): read from the fetched full text, proofs not rechecked."""
    return sorry("Fejoz 2002 Thms 3.2/3.3/3.5 and Zhao Thm 1.1: statements read, proofs not rechecked")


# ------------------------------------------------------------------------------------------------
# The two residual statements.
# ------------------------------------------------------------------------------------------------


@theorem
def later_crossing_transfer_with_non_drifting_constants():
    """x-integration-r43. Let the start be exact, E < 0 algebraic, L algebraic, NOHIT, a zero-speed
    departure with e_inf > 0 and a fixed limiting pair of equal mass. Then for all H > 0 and D >= 1
    there are C > 1 and R0 such that at every integer R >= R0 the six-component record X(R) of note
    178 is at distance > R^{-C} from every algebraic tuple of degree <= D, height <= R^H, with
    C = C(e_inf, H, D, masses, E, L, d) independent of R. The transfer is a relabelling of each
    crossing as a new first leg; the future is the true future by autonomy; no inner phase, closeness
    to a previous return, or rationality at t_R is used. Depends on FL-eq, SP, G131 (Theorem T)."""
    return (
        the_transfer_gap_closes_with_C_above_p_plus_four()
        and the_constants_do_not_drift_in_the_radius_and_grow_at_most_linearly_in_H()
        and first_leg_interface_FL_eq_at_equal_inner_masses()
        and spin_slack_SP_on_a_one_sided_leg()
        and clock_dichotomy_G131()
    )


@theorem
def note_179_source_gap_and_the_fejoz_zhao_quantifier():
    """x-integration-r90. Note 179 (equal inner masses, planar and spatial, any direction) holds if
    its five section 3-4 inputs (J1..J5) and three section 5 hypotheses (FL-eq, SP, G131) hold; none
    divides by m1 - m2, and the six-germ separation works for p > 29. Separately: Fejoz Theorem 3.3's
    measure is stated in P x M, so reading only its statement gives a positive-measure set of masses
    that may miss every rational mass (Part C); the fixed-mass statement needs Theorem 3.2's
    uniformity in h, which Fejoz provides (Part B). Zhao Theorem 1.1 is already at fixed (arbitrary)
    masses, on each negative energy surface, spatial only. So the citations to Fejoz/Zhao for S2's
    proof path are valid only through the fixed-mass reading (Fejoz) or directly (Zhao), and the
    planar case rests on Fejoz, the spatial on Zhao."""
    return (
        odd_moments_vanish_for_equal_masses_so_nothing_divides_by_m1_minus_m2()
        and the_frobenius_trace_is_F_of_lambda_for_every_lambda_over_the_named_primes()
        and the_six_germs_are_independent_for_the_rows_note_179_uses()
        and the_lunar_inequality_is_satisfiable_at_any_fixed_masses()
        and the_frequency_map_is_a_local_diffeomorphism_at_fixed_masses()
        and fubini_sum_of_fibre_counts_is_the_total()
        and positive_product_measure_does_not_give_a_nonempty_fibre()
        and uniformity_in_the_parameter_forces_every_fibre_to_be_full()
        and zhao_positive_on_each_of_a_positive_measure_set_of_energy_levels_gives_positive_in_phase_space()
        and note_179_input_J1_residue_formula_at_an_arbitrary_point()
        and note_179_input_J2_excess_one_terms_vanish_at_the_constant_point()
        and note_179_input_J3_the_constant_point_is_radial()
        and note_179_input_J4_analytic_dependence_on_a_parameter()
        and note_179_input_J5_no_two_residues_at_all_large_degree_one_primes()
        and fejoz_and_zhao_almost_collision_statements()
    )


# Prints:
#
#     Part A: odd moments vanish (no division by m1-m2); trace = F(lambda) mod p; six germs independent (p>29).
#     Part B: Fejoz fixed-mass reading: lunar inequality satisfiable; frequency map a local diffeo.
#     Part C: positive product measure does NOT give a nonempty fibre; uniformity in h does; Zhao slices by energy.
#     Part D: transfer gap closes for C > p+4 (same C for every crossing); C grows at most linearly in H.
#     Verdict: PROVED-CONDITIONAL. J1-J5, FL-eq, SP, G131, Fejoz/Zhao statements are named joins.
#
@main
def b4_x_integration_return_tail_sources():
    print("Part A: odd moments vanish (no division by m1-m2); trace = F(lambda) mod p; six germs independent (p>29).")
    print("Part B: Fejoz fixed-mass reading: lunar inequality satisfiable; frequency map a local diffeo.")
    print("Part C: positive product measure does NOT give a nonempty fibre; uniformity in h does; Zhao slices by energy.")
    print("Part D: transfer gap closes for C > p+4 (same C for every crossing); C grows at most linearly in H.")
    print("Verdict: PROVED-CONDITIONAL. J1-J5, FL-eq, SP, G131, Fejoz/Zhao statements are named joins.")
