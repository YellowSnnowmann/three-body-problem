"""b4-s2-tail-p-reduction (second attack): the reduction is one-way, and P implies slice-Herman.

Node b4-s2-tail (S2 compact encounters and infinite tails); residual s2-tail-r57.
Program for the leaf `b4-s2-tail-p-reduction.md`. Run `uv run chemlean FILE`, then
`uv run chemlean --sorries FILE`.

This supersedes the first version of this program. The first version claimed, under C3* and the
C4 joins J1-J7,

    S2's outputs are EQUIVALENT to (a') the finite-segment floor joined to admission at the next
    launch, and (b') Statement P (R(d,S1) cap Q^8 in H),

and that this "replaces the three open sorries by the single sorry P". Two things are wrong.

  ATTACK 1 (the equivalence is one-way).  C3* gives Cert_K = R cap H (C4 Theorem 1, Theorem 2).
  So "every rational floored start has a CLASS-K certificate" is exactly P.  But S2's obligation
  (T2/T3) is class-AGNOSTIC: it asks for SOME effective certificate class, not for class K.  A
  sound class CAll with CK in CAll in R may cover R cap Q^8 while P fails.  Hence P implies
  "S2(b) certifiable", but "S2(b) certifiable" does NOT imply P.  The equivalence (b) <=> (b') is
  only the implication (b') => (b), and the genuine S2(b) obligation is P OR "a class beyond K
  covers R cap Q^8 off H" (statement NK, open).

  ATTACK 2 (P is at least as hard as the core).  If R has non-empty interior (the negation of the
  slice-Herman conjecture), then int R \\ Fam is open and non-empty, so by the rational density of
  the fibre (Meyer) it contains a rational floored point off Fam, hence off H: NOT P.  Taking the
  contrapositive, P implies slice-Herman.  Since the slice-Herman conjecture does not imply P (the
  thin case, C5-a section 7), P is STRICTLY STRONGER than slice-Herman.  So the reduction does not
  lower the difficulty: it inherits, and exceeds, the core's hardest open statement.

A NEW exact lemma (Part 3).  On a fibre with E = E0 in Q and a rational start, all three mutual
distances are rational.  K = (1/2) sum m |v|^2 is rational and U = K - E0 is rational;
U = sum m_a m_b sqrt(s_ab)/s_ab is a positive Q-combination of the radicals sqrt(squarefree(s_ab)),
so by a1 (square roots of distinct squarefree parts are Q-independent) U in Q forces every s_ab to
be a perfect square.  This shrinks P's domain to rational-distance starts and corrects the sibling
leaf `b4-s2-tail-rational-o-points`, whose non-fibre start has irrational energy.

What is machine-checked here, exactly, with rational arithmetic and no float:

  Part 0 (soundness).  a sound certificate class lands in R (unconditional; reused).
  Part 1 (class-K vs class-agnostic).  CK = R cap H gives (R cap Q in CK) <=> (R cap Q in H) over
      every model; and there is a sound model in which a class beyond K covers R cap Q while P
      fails.  So the equivalence holds only for class K.
  Part 2 (P => slice-Herman).  Set logic: over every topology on 3 points, Q dense, H closed and
      of empty interior, if a non-empty open set lies in R then a rational point of R lies off H.
  Part 3 (rational distances).  The C5-a start has three rational mutual distances and lies on a
      rational fibre; the off-fibre (0,0),(1,0),(3,1) start has irrational energy.  The general
      lemma rests on a1.
  Part 4 (exact arithmetic).  Euler quintic identity; (1,2,3) has no rational Euler state; a
      rational collinear state off the quintic is not homographic; the (19,38,230) homographic
      state keeps its floor; the C5-a start is off the families.

Named steps (no program checks them; listed as `sorry`s below): C3*, the C4 joins J1-J7, B3
Theorem F (J-B3), B5's retirement of Sw (J-B5), the EXT reading of Q_II, the L0 = 0 join, Meyer's
density (T0), a1 (sqrt independence), C5-a Lemma 3 (Fam closed, empty interior), C5-a Theorem 4 /
herman-wall Theorem 4.1 (the rational point off Fam), and the two open statements P and NK.  No
float is used; every number is an exact fraction.
"""

from fractions import Fraction as Q

from chemlean import *

# ============================================================ shared exact helpers


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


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


def subsets(n):
    return [[i for i in range(n) if (mask >> i) & 1] for mask in range(1 << n)]


def integer_sqrt(n):
    if n < 0:
        return None
    r = 0
    while r * r < n:
        r += 1
    return r if r * r == n else None


def rational_sqrt(s):
    """p/q with (p/q)^2 == s for a positive Fraction s, else None (is s a rational square?)."""
    if s < 0:
        return None
    a = integer_sqrt(s.numerator)
    b = integer_sqrt(s.denominator)
    if a is None or b is None:
        return None
    return Q(a, b)


def squarefree_part(n):
    n = abs(n)
    sf = 1
    k = 2
    while k * k <= n:
        e = 0
        while n % k == 0:
            n //= k
            e += 1
        if e % 2 == 1:
            sf *= k
        k += 1
    sf *= n
    return sf


def potential_radical_coefficients(masses, squared_distances):
    """U = sum_{a<b} m_a m_b / r_ab, with r_ab = sqrt(s_ab), as {squarefree part: coefficient}."""
    coeffs = {}
    for (a, b), s in zip(((0, 1), (0, 2), (1, 2)), squared_distances, strict=False):
        sf = squarefree_part(s)
        coeffs[sf] = coeffs.get(sf, Q(0)) + masses[a] * masses[b] / s
    return coeffs


def all_topologies(n):
    """All topologies on {0,..,n-1}: families of subsets closed under union and intersection."""
    u = list(range(n))
    proper = [s for s in subsets(n) if s != [] and s != u]
    out = []
    for mask in range(1 << len(proper)):
        fam = [[], u] + [proper[i] for i in range(len(proper)) if (mask >> i) & 1]
        keys = set(tuple(sorted(o)) for o in fam)
        union_ok = all(tuple(sorted(set(a) | set(b))) in keys for a in fam for b in fam)
        inter_ok = all(tuple(sorted(set(a) & set(b))) in keys for a in fam for b in fam)
        if union_ok and inter_ok:
            out.append(fam)
    return out


# ============================================================ named joins and open statements
# Defined first so every later theorem can call them (chemlean checks each claim where it appears).


@theorem
def C3_star_invariant_subvarieties_lie_in_the_classical_families():
    """C3* (leaf c5-s2tail-C3): every irreducible real algebraic subset Z of the regular fibre M
    with dim Z <= 5 that is flow invariant both ways lies in collinear U mirror U homographic."""
    return sorry(
        "C3* (c5-s2tail-C3, open): an irreducible invariant real algebraic subvariety of M of "
        "dim <= 5 lies in the classical families."
    )


@theorem
def J1_regular_part_of_a_certificate_is_invariant_both_ways():
    return sorry("J1 (s2-tail-sufficient-invariant Theorem 2, steps 1-3; read).")


@theorem
def J2_semialgebraic_dimension_facts():
    return sorry("J2 (semialgebraic dimension facts; Bochnak-Coste-Roy, not read).")


@theorem
def J3_no_component_of_the_fibre_is_compact_off_collisions():
    return sorry("J3 (s2-tail-sufficient-invariant Theorem 2 step 6; read).")


@theorem
def J4_zariskis_closure_step():
    return sorry("J4 (Step Z, c5-s2tail-C3 section 2; hand).")


@theorem
def J5_kepler_ellipse():
    return sorry("J5 (homographic E0<0, L0!=0 is a Kepler ellipse; classical, not read).")


@theorem
def J6_an_equilateral_triangle_has_no_rational_vertices():
    return sorry("J6 (a rational equilateral triangle does not exist; elementary, hand).")


@theorem
def J7_uniqueness_of_the_classical_families():
    return sorry("J7 (uniqueness; c5-s2tail-C5-a Lemma 2, read).")


@theorem
def J_B3_the_launch_certificate_is_finite():
    return sorry("J-B3 (B3 Theorem F: the launch side is one bounded-window floor; read).")


@theorem
def J_B5_retires_the_switch_margin_interface():
    return sorry("J-B5 (B5: the 183-level margin is off S2's output path; read).")


@theorem
def Q_II_is_the_EXT_branch_not_a_S2b_start():
    return sorry("Q_II (Case-II kind O has sup R = infinity, so it is never an S2(b) start).")


@theorem
def L0_zero_join_no_classical_family_carries_a_floor():
    return sorry("L0 = 0: the homographic motion is homothetic and collides, H cap R = empty.")


@theorem
def meyer_the_rational_points_of_the_fibre_are_dense():
    return sorry(
        "Meyer / Hasse-Minkowski (c5-s2tail-C5-a Theorem A, T0): M(Q) is dense in M. "
        "Textbook (Serre), not re-read."
    )


@theorem
def a1_sqrt_independence():
    return sorry(
        "a1 (a1-sqrt-independence, read): square roots of positive rationals with distinct "
        "squarefree parts are Q-linearly independent."
    )


@theorem
def the_classical_families_are_closed_with_empty_interior():
    return sorry(
        "C5-a Lemma 3 (read): for L0 != 0, Fam cap M is closed in M with empty interior "
        "(dimension <= 2 in the 6-manifold)."
    )


@theorem
def herman_wall_negation_gives_a_rational_floored_start_off_the_families():
    return sorry(
        "C5-a Theorem 4(a) / herman-wall Theorem 4.1 (read): if int_M R is non-empty then "
        "R(Q) minus Fam is non-empty. Rests on Meyer (T0) and C5-a Lemma 3."
    )


@theorem
def statement_P():
    return sorry(
        "Statement P (CORE-c5-s2tail section 5, open): R(d,S1) cap Q^8 is contained in H. "
        "This is the class-K obligation of S2(b)."
    )


@theorem
def no_certificate_class_beyond_K_covers_the_nonhomographic_floored_rational_starts():
    return sorry(
        "NK (open): there is an effective certificate class beyond class K that covers every "
        "rational floored non-homographic start. The disjunct that makes S2(b) strictly weaker "
        "than P. C4 section 6 notes no mechanism is known."
    )


# ============================================================ Part 0: soundness


def next_orbit(f, x0):
    """The forward orbit x0, f(x0), ... until it repeats."""
    seen = []
    x = x0
    while x not in seen:
        seen.append(x)
        x = f[x]
    return seen


def floored_set(f, fl, n):
    """R = {x : f^t(x) in fl for all t >= 0} on the finite space {0,...,n-1}."""
    return [x for x in range(n) if all(y in fl for y in next_orbit(f, x))]


@theorem
def a_certificate_forces_the_fate():
    """Soundness (unconditional), finite model. A sound certificate class lands in R: if A in Fl,
    f(A) in A, and the prefix reaches A, then x0 is in R. This makes CAll in R a legitimate
    hypothesis of Part 1."""
    n = 3
    fl_sets = [[i for i in range(n) if m >> i & 1] for m in range(1 << n)]
    maps = [[a, b, c] for a in range(n) for b in range(n) for c in range(n)]
    for f in maps:
        for fl in fl_sets:
            r_set = floored_set(f, fl, n)
            for a_mask in range(1 << n):
                a_set = [i for i in range(n) if a_mask >> i & 1]
                if any(x not in fl for x in a_set):
                    continue
                fwd_inside = all(f[x] in a_set for x in a_set)
                for x0 in range(n):
                    orb = next_orbit(f, x0)
                    reach = [orb[t % len(orb)] for t in range(n + 1)]
                    for t in range(n + 1):
                        prefix_ok = all(reach[s] in fl for s in range(t))
                        if fwd_inside and prefix_ok and (reach[t] in a_set) and x0 not in r_set:
                            return False
    return True


# ============================================================ Part 1: class K vs the obligation


@theorem
def the_class_K_equivalence_is_exact():
    """Under C3* the class-K certificate set is CK = R cap H (C4 Theorem 1 and Theorem 2). Over
    every model, (R cap Q in CK) <=> (R cap Q in H): so 'every rational floored start has a
    class-K certificate' is exactly Statement P. This half of the first version stands."""
    n = 4
    for r_set in subsets(n):
        for h_set in subsets(n):
            ck = [x for x in r_set if x in h_set]
            for q_set in subsets(n):
                rq = [x for x in r_set if x in q_set]
                if all(x in ck for x in rq) != all(x in h_set for x in rq):
                    return False
    return True


@theorem
def class_agnostic_coverage_does_not_give_P():
    """The obligation S2(b) is class-agnostic: it asks for some effective certificate class, not
    for class K. Here is a model consistent with CK = R cap H and soundness (CK in CAll in R) in
    which a class CAll covers every rational floored start while P fails. So 'S2(b) certifiable'
    does NOT imply P; the first version's equivalence (b) <=> (b') is only (b') => (b)."""
    r_set = [0, 1, 2]
    h_set = [0]
    q_set = [1, 2]
    ck = [x for x in r_set if x in h_set]  # class K = R cap H  (C3*)
    c_all = list(r_set)  # a sound class beyond K, covering all of R
    rq = [x for x in r_set if x in q_set]
    return (
        ck == [0]
        and all(x in c_all for x in ck)  # CK in CAll
        and all(x in r_set for x in c_all)  # CAll in R  (soundness)
        and all(x in c_all for x in rq)  # class-agnostic coverage of R cap Q
        and not all(x in h_set for x in rq)  # but P fails
    )


@theorem
def class_K_coverage_implies_class_agnostic_coverage():
    """The direction that does hold, over every model: CK in CAll gives (R cap Q in CK) =>
    (R cap Q in CAll). With the witness above the converse fails, so the reduction is one-way."""
    n = 4
    for r_set in subsets(n):
        for q_set in subsets(n):
            rq = [x for x in r_set if x in q_set]
            for ck in subsets(n):
                for c_all in subsets(n):
                    cond = all(x in c_all for x in ck) and all(x in ck for x in rq)
                    if cond and not all(x in c_all for x in rq):
                        return False
    return True


# ============================================================ Part 2: P implies slice-Herman


@theorem
def P_forces_slice_Herman():
    """Set logic of the obstruction 'P => slice-Herman'. Model a topology on 3 points, an open
    family Opens; Q dense (every non-empty open meets Q); H closed (Opens is closed under \\ H);
    H of empty interior (no non-empty open lies in H). Claim: if some non-empty open set lies in
    R then some rational point of R lies off H. In the geometry: not-Herman => int R != empty
    => int R \\ H != empty (H closed, empty interior) => a rational floored point off Fam
    => not P; contrapositive P => slice-Herman."""
    n = 3
    u = list(range(n))
    for opens in all_topologies(n):
        keys = set(tuple(sorted(o)) for o in opens)
        for r_set in subsets(n):
            for h_set in subsets(n):
                for q_set in subsets(n):
                    dense = all(any(x in q_set for x in o) for o in opens if o)
                    closed_under_minus_h = all(
                        tuple(sorted([x for x in o if x not in h_set])) in keys for o in opens if o
                    )
                    h_empty_interior = all(not set(o) <= set(h_set) for o in opens if o)
                    int_r_nonempty = any(o and set(o) <= set(r_set) for o in opens)
                    rational_off_h = any(x in r_set and x in q_set and x not in h_set for x in u)
                    if (
                        dense
                        and closed_under_minus_h
                        and h_empty_interior
                        and int_r_nonempty
                        and not rational_off_h
                    ):
                        return False
    return True


# ============================================================ Part 3: rational distances (new)


@theorem
def a_rational_start_on_a_rational_fibre_has_rational_distances():
    """New exact lemma. On a fibre with E = E0 in Q, a rational start (rational q, v) has three
    rational mutual distances. K = (1/2) sum m|v|^2 in Q and U = K - E0 in Q; U is a positive
    Q-combination of the radicals sqrt(squarefree(s_ab)), so by a1 (sqrt independence) U in Q
    forces every s_ab to be a perfect square. Checked exactly on the C5-a start (three rational
    distances, rational negative energy) and, in the failure direction, on the off-fibre
    (0,0),(1,0),(3,1) start (unit masses, v = 0), whose potential is 1 + sqrt5/5 + sqrt10/10 and
    whose energy is therefore irrational. This corrects `b4-s2-tail-rational-o-points`."""
    masses = (Q(1), Q(1, 2), Q(1, 10))
    q = ((Q(-55, 84), Q(-5, 16)), (Q(-55, 84), Q(11, 16)), (Q(275, 28), Q(-5, 16)))
    v = (
        (Q(14053, 34560), Q(-39, 1600)),
        (Q(-28187, 34560), Q(-39, 1600)),
        (Q(3, 256), Q(117, 320)),
    )

    def dsq(a, b):
        dx = q[a][0] - q[b][0]
        dy = q[a][1] - q[b][1]
        return dx * dx + dy * dy

    s01, s02, s12 = dsq(0, 1), dsq(0, 2), dsq(1, 2)
    r01, r02, r12 = rational_sqrt(s01), rational_sqrt(s02), rational_sqrt(s12)
    distances_rational = r01 is not None and r02 is not None and r12 is not None
    if not distances_rational:
        return False
    kinetic = sum(masses[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    potential = (
        masses[0] * masses[1] / r01 + masses[0] * masses[2] / r02 + masses[1] * masses[2] / r12
    )
    energy = kinetic - potential
    off = potential_radical_coefficients((Q(1), Q(1), Q(1)), (Q(1), Q(5), Q(10)))
    off_radical = {sf: c for sf, c in off.items() if sf != 1}
    off_energy_irrational = bool(off_radical) and all(c != 0 for c in off_radical.values())
    return (
        r01 == Q(1)
        and r02 == Q(220, 21)
        and r12 == Q(221, 21)
        and energy < 0
        and off_energy_irrational
        and set(off_radical) == {5, 10}
    )


# ============================================================ Part 4: exact arithmetic


@theorem
def the_euler_quintic_is_the_collinear_central_configuration_condition():
    """Bodies at 0, 1, 1 + x. A collinear configuration is central iff the Euler quintic vanishes:
    checked at 7 values for the three unit mass vectors, which fixes the degree <= 5, mass-linear
    polynomial. Read from c5-s2tail-C4 section 4."""
    for ms in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))):
        m1, m2, m3 = ms
        for x in (Q(1, 2), Q(1), Q(2), Q(3), Q(5, 3), Q(7), Q(11, 4)):
            a1 = m2 + m3 / (1 + x) ** 2
            a2 = -m1 + m3 / x**2
            a3 = -m1 / (1 + x) ** 2 - m2 / x**2
            d = ((a2 - a1) * (1 + x) - (a3 - a1)) * x**2 * (1 + x) ** 2
            if d != -peval(euler_quintic(m1, m2, m3), x):
                return False
    return True


@theorem
def masses_1_2_3_have_no_rational_euler_configuration():
    """For masses (1, 2, 3) none of the three Euler quintics has a positive rational root
    (rational root theorem over the divisors of a0 and a5: 16 exact tests). So no rational Euler
    state exists for these masses."""
    m = (1, 2, 3)
    tested = 0
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in euler_quintic(*(Q(m[i]) for i in order))]
        for p in divisors(co[-1]):
            for qq in divisors(co[0]):
                tested += 1
                if peval(co, Q(p, qq)) == 0:
                    return False
    return tested == 16


@theorem
def a_rational_collinear_configuration_off_the_quintic_is_not_homographic():
    """Masses (1, 2, 3), positions 0, 1, 3 (ratio x = 2): the quintic takes the nonzero values
    (173, 255, 214) for the three orders, so this rational collinear configuration is not a
    central configuration, hence not homographic."""
    m = (1, 2, 3)
    vals = []
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = euler_quintic(*(Q(m[i]) for i in order))
        vals.append(peval(co, Q(2)))
    return vals == [Q(173), Q(255), Q(214)] and all(v != 0 for v in vals)


MASSES = (Q(19), Q(38), Q(230))
LINE = (Q(0), Q(1), Q(3))


@theorem
def the_homographic_start_keeps_the_floor_on_every_finite_segment():
    """The (19, 38, 230) Euler homographic state (z = 1, w = 5i). Its apsis quadratic
    e r^2 + lambda r - l^2/2 with e = 25/2 - 451/18 < 0, lambda = 451/18, l = 5 has roots 1 and
    225/226, so the radius stays in [225/226, 1] for all time; the least CC separation is 1, so
    every gap stays >= 225/226. Hence the exact class-K certificate has T = 0. Read from
    c5-s2tail-C4 section 4."""
    lam = Q(451, 18)
    e = Q(25, 2) - lam
    l_spin = Q(5)
    roots_ok = all(e * r * r + lam * r - l_spin * l_spin / 2 == 0 for r in (Q(1), Q(225, 226)))
    least_separation = min(abs(LINE[a] - LINE[b]) for a, b in ((0, 1), (0, 2), (1, 2)))
    floor = least_separation * Q(225, 226)
    return (
        e < 0
        and roots_ok
        and Q(225, 226) < Q(1)
        and least_separation == 1
        and floor == Q(225, 226)
        and peval(euler_quintic(*MASSES), Q(2)) == 0
    )


@theorem
def the_explicit_start_is_off_the_families():
    """C5-a section 4, exact. Masses (1, 1/2, 1/10). The start is non-collinear (area 220/21), its
    three gaps are 1, 220/21, 221/21 and its diameter is 221/21. With d = 1/2, S1 = 30 the
    single-point segment [0,0] satisfies S2.FLOOR_FINITE(1/2); the start is off the families, so
    its all-time floor is the Pi_1 statement P(x0), open."""
    q = ((Q(-55, 84), Q(-5, 16)), (Q(-55, 84), Q(11, 16)), (Q(275, 28), Q(-5, 16)))
    area2 = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0])
    gaps = (Q(1), Q(220, 21), Q(221, 21))
    d = Q(1, 2)
    s1 = Q(30)
    return (
        area2 == Q(-220, 21)
        and all(g >= d for g in gaps)
        and max(gaps) <= s1
        and max(gaps) == Q(221, 21)
        and min(gaps) == Q(1)
    )


# ============================================================ the corrected reduction


@theorem
def the_tail_side_is_one_way():
    """The corrected tail side. Under C3* and J1-J7: class-K certifiability of every rational
    floored start is exactly P (Part 1, exact equivalence). S2(b)'s class-agnostic obligation is
    P OR NK, so P implies it but not conversely (Part 1 witness). So the first version's
    equivalence (b) <=> (b') is only the implication (b') => (b)."""
    return (
        a_certificate_forces_the_fate()
        and the_class_K_equivalence_is_exact()
        and class_agnostic_coverage_does_not_give_P()
        and class_K_coverage_implies_class_agnostic_coverage()
        and C3_star_invariant_subvarieties_lie_in_the_classical_families()
        and J1_regular_part_of_a_certificate_is_invariant_both_ways()
        and J2_semialgebraic_dimension_facts()
        and J3_no_component_of_the_fibre_is_compact_off_collisions()
        and J4_zariskis_closure_step()
        and J7_uniqueness_of_the_classical_families()
        and statement_P()
        and no_certificate_class_beyond_K_covers_the_nonhomographic_floored_rational_starts()
    )


@theorem
def the_launch_side_is_finite():
    """The launch side (unchanged from the first version): (a) <=> (a') by definition, and (a')
    is finite by B3 Theorem F (the launch is one bounded-window floor)."""
    return J_B3_the_launch_certificate_is_finite() and Q_II_is_the_EXT_branch_not_a_S2b_start()


@theorem
def P_is_at_least_as_hard_as_slice_Herman():
    """The precise obstruction. P => slice-Herman (Part 2, exact set logic): not-Herman gives
    int R != empty, hence a rational floored point off Fam, hence not P. The converse fails
    (C5-a section 7, the thin case: a closed nowhere-dense R can meet Q^8 off H), so P is
    strictly stronger than slice-Herman. The reduction therefore inherits, and exceeds, the
    core's hardest open statement."""
    return (
        P_forces_slice_Herman()
        and herman_wall_negation_gives_a_rational_floored_start_off_the_families()
        and the_classical_families_are_closed_with_empty_interior()
        and meyer_the_rational_points_of_the_fibre_are_dense()
    )


@theorem
def a_rational_start_in_R_has_rational_distances():
    """Assembly of Part 3: the new exact lemma, resting on a1."""
    return a_rational_start_on_a_rational_fibre_has_rational_distances() and a1_sqrt_independence()


@theorem
def the_three_to_one_collapse_is_only_the_class_K_collapse():
    """The first version's 'three open sorries collapse to one (P)'. Granting B5 (Sw off the
    output path) and the EXT reading of Q_II, the two remaining pieces (the spin floor T = NB and
    Case-II) do land on the class-K question, whose statement is P. But the collapse is inside
    class K only: it does not remove the class-agnostic obligation (Part 1) and does not make P
    easier than slice-Herman (Part 2). So the collapse is real but does not reduce the core."""
    return (
        J_B5_retires_the_switch_margin_interface()
        and Q_II_is_the_EXT_branch_not_a_S2b_start()
        and the_tail_side_is_one_way()
    )


@theorem
def the_corrected_reduction_of_S2_outputs():
    """The corrected lemma. Under C3* and J1-J7, taking S2.FLOOR_FINITE as the finite-segment
    certificate: (a) the launch side is finite (B3 Theorem F); (b) class-K certifiability of the
    tail is exactly P, and S2(b)'s class-agnostic obligation is P OR NK (open). The first
    version's equivalence (b) <=> (b') is not valid; only (b') => (b) holds. And P is at least as
    hard as slice-Herman (strictly stronger), so the reduction does not lower the difficulty."""
    return (
        the_launch_side_is_finite()
        and the_tail_side_is_one_way()
        and the_three_to_one_collapse_is_only_the_class_K_collapse()
        and P_is_at_least_as_hard_as_slice_Herman()
        and a_rational_start_in_R_has_rational_distances()
        and the_euler_quintic_is_the_collinear_central_configuration_condition()
        and masses_1_2_3_have_no_rational_euler_configuration()
        and a_rational_collinear_configuration_off_the_quintic_is_not_homographic()
        and the_homographic_start_keeps_the_floor_on_every_finite_segment()
        and the_explicit_start_is_off_the_families()
        and L0_zero_join_no_classical_family_carries_a_floor()
        and J5_kepler_ellipse()
        and J6_an_equilateral_triangle_has_no_rational_vertices()
    )


# Prints:
#
#     The reduction is one-way. Within class K it is exact: class-K certifiability of the tail is
#     Statement P (R(d,S1) cap Q^8 in H). But S2's obligation is class-agnostic, so P only implies
#     it; the converse is the open statement NK. And P implies slice-Herman, strictly, so P is not
#     easier than the core. The launch side is finite (B3 Theorem F).
@main
def report():
    print(
        "The reduction is one-way. Within class K it is exact: class-K certifiability of the "
        "tail is Statement P (R(d,S1) cap Q^8 in H). But S2's obligation is class-agnostic, so P "
        "only implies it; the converse is the open statement NK. And P implies slice-Herman, "
        "strictly, so P is not easier than the core. The launch side is finite (B3 Theorem F)."
    )
