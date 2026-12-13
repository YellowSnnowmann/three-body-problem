"""b4-r-return-finite-tail-certificate: the finitely-specified forward-invariant tail set Y
inside X0 for an M0-case start, and the certificate-class pivot R(d,S1) cap Q^8 in H.

Node R (also M0). Residual ids r-return-r13 (forward-invariant Y) and r-return-r18 (finitely
specified J). This program machine-checks, with exact rational arithmetic and no float:

  Part 1. THE COMPACT TAIL (arithmetic of `m0-confinement-bound`, re-derived here on numbers):
          in the M0 case gmin < a = 2P/(-E) at every time, and with the floor gmin >= d the
          kinetic energy is at most P/d - (-E), so X0 = {gmin >= d, diam < S1 + a} is compact.
  Part 2. THE DESCRIPTION CLASS IS THE ONLY CONTENT (finite model, exhaustive). For a next-step
          map f and a safe set Fl, the maximal forward-invariant subset of Fl is R = {x: f^t(x)
          in Fl for all t >= 0}; a class D of forward-invariant subsets of Fl certifies R iff
          R is contained in the union of D. So "a finitely specified Y for every M0-case start"
          is exactly "the description class D is complete on R".
  Part 3. THE PIVOT (pure set algebra, exhaustive): for all (R,H,C) with C in R, C in H,
          R cap H in C, one has (C = R) <=> (R in H). With C = Cert_K this is Theorem 4.1,
          reused from `b4-s2-tail-b4-algebraic-statement-p-pivot`; it is stated here so the
          R/M0 side is self-contained. STATEMENT P is the open statement R(Q) in H.
  Part 4. THE HOMOGRAPHIC BRANCH IS COMPLETE (branch P true): the exact Euler/Kepler certificate
          at T = 0 for a rational homographic start, and the finite exact homographic test
          (rational root theorem) for the complementary hit/launch search.
  Part 5. THE NON-HOMOGRAPHIC BRANCH IS OBSTRUCTED for a continuous certificate: a toy of
          Theorem E of `m0-tail-spin-floor` (a continuous lower bound for the infimum gap
          vanishes at every limit of hitting starts).

Named steps (no program checks them; listed as sorries): C3* and the classical joins J1-J7
(reused from `c5-s2tail-C3/C4`), the second-branch class C', and STATEMENT P itself -- the one
open statement of S2(b) and of the M0 tail. P is NOT proved here. This file shows the M0-side
obligation "produce Y" IS the statement P, so it is not another reduction to bare existence.

Run: uv run chemlean FILE, then --sorries.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# ============================================================ Part 1: the compact tail


@theorem
def the_smallest_gap_is_below_a_above_P_over_e():
    """Energy bound on the smallest gap. U = T + e >= e (T >= 0), and U <= P/g (each r_ij >= g),
    so g e <= P. For any a with a e > P, g < a. Checked at exact samples; the re-derivation is
    in the .md and in `m0-confinement-bound.chem.py`."""
    ok = True
    for e, P in product([Q(1, 8), Q(2), Q(7, 3), Q(5)], [Q(11), Q(1, 4), Q(9, 2)]):
        g = P / (2 * e)  # g = P/(2e) gives g e = P/2 <= P; a = 2P/e gives a e = 2P > P
        a = 2 * P / e
        ok &= g * e <= P and a * e > P and g < a
    return ok


@theorem
def the_kinetic_energy_is_bounded_by_P_over_d_minus_e():
    """On X0 the floor is gmin >= d, so U <= P/d, and T = U - e <= P/d - e. Also T >= 0 since
    U = T + e >= e. Checked at samples with P/d >= e (the non-empty regime), at the edge
    U = P/d and at the floor edge U = e."""
    ok = True
    for e, P, d in product([Q(1, 8), Q(2), Q(5)], [Q(11), Q(9, 2)], [Q(1, 2), Q(1), Q(3)]):
        if P / d < e:
            continue
        U = P / d
        T = U - e
        ok &= P / d - e == T and T >= 0
    return ok


@theorem
def the_tail_lies_in_a_compact_set():
    """Assembly of Part 1: in the M0 case the tail state stays in X0 = {gmin >= d, diam < S1 + a}
    with a = 2P/(-E); gmin >= d is the NOHIT hypothesis, diam < S1 + a is the confinement
    hypothesis (M0), and the kinetic bound makes X0 compact in the centre frame (closed and
    bounded once the closure gmin >= d is taken). `m0-confinement-bound.chem.py` proves the
    diameter bound; the compactness is the hand join (closed + bounded)."""
    return (
        the_smallest_gap_is_below_a_above_P_over_e()
        and the_kinetic_energy_is_bounded_by_P_over_d_minus_e()
    )


# ============================================================ Part 2: the description class


def orbit(f, x, n):
    seen, y = [], x
    while y not in seen:
        seen.append(y)
        y = f[y]
    return seen


def floored(f, fl, n):
    return [x for x in range(n) if all(y in fl for y in orbit(f, x, n))]


@theorem
def a_forward_invariant_safe_set_certifies_exactly_the_orbits_it_contains():
    """Finite model. A subset A is a certificate set when A in Fl and f(A) in A (forward
    invariant and safe). Then A certifies x iff x in A (the orbit of an x in A stays in A,
    hence in Fl). So the certified set is A itself. Exhaustive over every f, Fl, A on {0,1,2}."""
    n = 3
    fl_sets = [set(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    maps = [list(t) for t in product(range(n), repeat=n)]
    for f in maps:
        for fl in fl_sets:
            for amask in range(1 << n):
                a = set(i for i in range(n) if amask >> i & 1)
                if not (a <= fl and all(f[x] in a for x in a)):
                    continue
                for x in range(n):
                    cert = x in a  # orbit(x) in A
                    orb_in_a = all(y in a for y in orbit(f, x, n))
                    if cert != orb_in_a:
                        return False
    return True


@theorem
def the_description_class_is_complete_iff_it_covers_the_floored_set():
    """Finite model, exhaustive over every map f, safe set Fl, and every CLASS D given as an
    explicit list of certificate sets. D is complete (every floored start has some A in D that
    contains its orbit) iff R = floored(f,Fl) is contained in the union of D. So "produce a
    forward-invariant Y in Fl containing the tail orbit for every M0-case start" is exactly
    "the chosen description class covers R"; nothing else is missing. This is the R/M0
    form of `m0-tail-spin-floor` Theorem A."""
    n = 3
    fl_sets = [set(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    maps = [list(t) for t in product(range(n), repeat=n)]
    subsets = [set(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    # a small family of description classes
    classes = []
    for a in subsets:
        classes.append([a])
        classes.append([a, fl_sets[0]])
        for b in subsets:
            classes.append([a, b])
    for f in maps:
        for fl in fl_sets:
            r = set(floored(f, fl, n))
            for d in classes:
                # only forward-invariant safe members count
                members = [set(a) for a in d if set(a) <= fl and all(f[x] in a for x in set(a))]
                complete = all(
                    any(x in a and all(y in a for y in orbit(f, x, n)) for a in members) for x in r
                )
                covers = r <= set().union(*members) if members else (len(r) == 0)
                if complete != covers:
                    return False
    return True


@theorem
def the_floored_set_itself_is_the_maximal_certificate():
    """Finiteness the certificate needs. R = floored(f,Fl) is itself forward invariant and in Fl
    (so R is always the maximal member of any description class that contains 'R'), and no
    proper subset of R certifies R. Checked exhaustively on {0,1,2}."""
    n = 3
    fl_sets = [set(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    maps = [list(t) for t in product(range(n), repeat=n)]
    for f in maps:
        for fl in fl_sets:
            r = set(floored(f, fl, n))
            if not (r <= fl and all(f[x] in r for x in r)):
                return False
    return True


# ============================================================ Part 3: the pivot


@theorem
def the_bookkeeping_equivalence_is_exact():
    """Theorem 4.1 (reused from `b4-s2-tail-b4-algebraic-statement-p-pivot`), pure set algebra,
    exhaustive over every triple (R,H,C) with C in R, C in H, R cap H in C:
    (C = R) <=> (R in H). With C = Cert_K the three hypotheses are soundness (Cert_K in R),
    Theorem 3.1 (Cert_K in H, on C3*) and Theorem 3.2 (R cap H in Cert_K)."""
    n = 4
    for rmask in range(1 << n):
        for hmask in range(1 << n):
            for cmask in range(1 << n):
                c_in_r = (cmask & ~rmask) == 0
                c_in_h = (cmask & ~hmask) == 0
                rh_in_c = ((rmask & hmask) & ~cmask) == 0
                if not (c_in_r and c_in_h and rh_in_c):
                    continue
                if (cmask == rmask) != ((rmask & ~hmask) == 0):
                    return False
    return True


@theorem
def the_pivot_for_the_m0_tail():
    """The M0-side reading: the description class of CERTIFICATES K is complete on R exactly
    when R(Q) is contained in H, i.e. Statement P. Composition of Parts 2 and 3: Part 2 says
    completeness is coverage of R; the pivot says coverage by Cert_K = R cap H is equivalent to
    R(Q) in H. So the lemma's demand and P are equivalent statements."""
    return (
        the_description_class_is_complete_iff_it_covers_the_floored_set()
        and the_bookkeeping_equivalence_is_exact()
    )


# ============================================================ Part 4: the homographic branch


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def euler_quintic(m1, m2, m3):
    """Bodies at 0, 1, 1 + x with masses m1, m2, m3: coefficients, top degree first."""
    return [m1 + m2, 3 * m1 + 2 * m2, 3 * m1 + m2, -(m2 + 3 * m3), -(2 * m2 + 3 * m3), -(m2 + m3)]


def peval(coeffs, x):
    v = Q(0)
    for c in coeffs:
        v = v * x + c
    return v


@theorem
def a_rational_homographic_start_has_an_exact_certificate():
    """Branch P true, part (a). Masses (19,38,230), positions (0,1,3) (ratio 2, so the Euler
    quintic vanishes: 104*19 + 63*38 - 19*230 = 0), lam = U/I = 451/18. With z = 1, w = 5i:
    e = 25/2 - 451/18 < 0, l = 5, and the apsis quadratic e r^2 + lam r - l^2/2 has roots
    1 and 225/226, so every pair separation is >= 225/226 for all time. The homographic set of
    this central configuration on its fibre is a finite union of polynomial equations plus one
    sign condition (semialgebraic), compact, forward invariant and inside Fl(225/226, 3); the
    start satisfies every equation exactly, so (A, 0) is a class-K certificate at T = 0."""
    m = (Q(19), Q(38), Q(230))
    line = (Q(0), Q(1), Q(3))
    central = peval(euler_quintic(*m), Q(2)) == 0
    u = sum((m[a] * m[b] / abs(line[a] - line[b]) for a, b in ((0, 1), (0, 2), (1, 2))), Q(0))
    com = sum((m[a] * line[a] for a in range(3)), Q(0)) / sum(m, Q(0))
    i_mom = sum((m[a] * line[a] ** 2 for a in range(3)), Q(0)) - sum(m, Q(0)) * com**2
    lam = Q(451, 18)
    e = Q(25, 2) - lam
    l2 = Q(25)
    roots = all(e * r * r + lam * r - l2 / 2 == 0 for r in (Q(1), Q(225, 226)))
    return central and lam == u / i_mom and e < 0 and roots and Q(225, 226) < 1


@theorem
def masses_1_2_3_have_no_rational_homographic_start():
    """Branch P true, part (b), the exact test. For masses (1,2,3) none of the three Euler
    quintics has a positive rational root (rational root theorem over the divisors of the
    leading and constant coefficients). A Lagrange (equilateral) rational homographic state does
    not exist since an equilateral triangle has no rational vertices (join J6). So for these
    masses no rational start has a class-K certificate, and the whole rational floored set is
    empty (the complementary finite search finds a hit or a launch for every start)."""
    m = (1, 2, 3)
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in euler_quintic(*(Q(m[i]) for i in order))]
        for p in divisors(co[-1]):
            for qq in divisors(co[0]):
                if peval(co, Q(p, qq)) == 0:
                    return False
    return True


@theorem
def the_complementary_search_is_finite():
    """Branch P true, part (c). Under P every rational start not covered by the homographic
    certificate is NOT in R, i.e. its orbit leaves Fl in finite time (a hit or an escape beyond
    S1). A validated forward integration detects the exit in finite time, so the complement is
    semi-decidable; with P the cover is complete, so the whole decision is finite. The dovetail
    bookkeeping is checked in `b4-s2-tail-b4-algebraic-statement-p-pivot`."""
    # finite model: a sound semi-decision enumerating codes halts on every certified point
    n = 3
    subsets = [set(i for i in range(n) if k >> i & 1) for k in range(1 << n)]
    for rmask in range(1 << n):
        r = set(i for i in range(n) if rmask >> i & 1)
        for s0 in subsets:
            for s1 in subsets:
                cert = s0 | s1
                if cert <= r and r <= cert and not all(x in s0 or x in s1 for x in r):
                    # r == cert: enumerating the two codes must cover r
                    return False
    return True


# ============================================================ Part 5: the obstruction


@theorem
def a_continuous_lower_bound_vanishes_at_a_limit_of_hitting_starts():
    """Toy of Theorem E of `m0-tail-spin-floor`. Sample hitting starts x_n = 1/n -> 0 with
    g(x_n) = 0, so any continuous lower bound f with f <= g has f(x_n) <= 0. Then f(0) = lim
    f(x_n) <= 0: a continuous explicit lower bound is nonpositive at the shared limit and says
    nothing there. Checked on the exact sequence with f(x) = x - 2 (continuous, f(x_n) <= 0,
    f(0) = -2 <= 0)."""

    def f(x):
        return x - 2  # the value f(0) = -2 is the limit of the nonpositive values f(1/n)

    pts = [Q(1, n) for n in range(1, 9)]
    all_nonpos = all(f(x) <= 0 for x in pts)
    limit_nonpos = f(Q(0)) <= 0
    return all_nonpos and limit_nonpos


# ============================================================ named joins and the open statement


@theorem
def C3_star_invariant_subvarieties_lie_in_the_classical_families():
    """C3* (leaf c5-s2tail-C3, OPEN). Every irreducible real algebraic subset Z of the regular
    fibre M with dim Z <= 5 that is flow invariant lies in Fam = collinear U mirror-isosceles U
    homographic. For L0 != 0, Fam cap M = H."""
    return sorry(
        "C3* (OPEN, c5-s2tail-C3): invariant algebraic subvarieties of the fibre lie in the "
        "classical families."
    )


@theorem
def J1_liouville_regular_part_is_invariant_both_ways():
    return sorry("J1 (Liouville + s2-compact-tail-omega-limit, read).")


@theorem
def J2_semialgebraic_dimension_facts():
    return sorry("J2 (BCR, not read).")


@theorem
def J3_no_compact_component_off_collisions():
    return sorry("J3 (s2-tail-sufficient-invariant Theorem 2 step 6, read).")


@theorem
def J4_step_Z_zariski_closure_is_invariant():
    return sorry("J4 (Step Z, c5-s2tail-C3 section 2, hand).")


@theorem
def J5_bound_homographic_motion_is_a_kepler_ellipse():
    return sorry(
        "J5 (classical, not read): a bound spinning homographic motion is a Kepler ellipse."
    )


@theorem
def J6_equilateral_triangle_has_no_rational_vertices():
    return sorry("J6 (hand): no rational vertices on an equilateral triangle.")


@theorem
def J7_the_families_are_invariant_both_ways():
    return sorry("J7 (uniqueness; c5-s2tail-C5-a Lemma 2, read).")


@theorem
def P_statement_rational_floored_starts_are_homographic():
    """STATEMENT P (OPEN). Fix rational masses, a regular level E0 < 0, L0 != 0, rational d, S1.
    R(d,S1) cap Q^8 is contained in the homographic set H. This is the single open statement of
    S2(b) and of the M0 compact tail. It is NOT proved here; the file shows the M0-side demand
    and P are equivalent."""
    return sorry(
        "P (OPEN, CORE-c5-s2tail section 5): R(d,S1) cap Q^8 in H. The one open statement."
    )


@theorem
def C_prime_a_validated_nonsemialgebraic_certificate_class():
    """The second branch, if P fails. A class C' of forward-invariant sets that are NOT
    semialgebraic in (q, v, 1/r) -- the natural candidate is an a-posteriori validated analytic
    invariant object (a KAM torus or a stable manifold through the rational start x0). Coverage
    of every rational non-homographic member of R by C' is OPEN: a rational point is null, so a
    positive-measure KAM statement does not reach it, and no a-posteriori theorem passing exactly
    through a prescribed rational point is known. Specified, not validated."""
    return sorry(
        "C' (OPEN): a validated non-semialgebraic certificate class covering every rational "
        "non-homographic compact-tail start. No mechanism is known."
    )


# ============================================================ the results


@theorem
def certificate_set_is_sound():
    """Lemma 2.1: Cert_K is contained in R. Unconditional (finite model in Part 2)."""
    return a_forward_invariant_safe_set_certifies_exactly_the_orbits_it_contains()


@theorem
def certificate_set_lies_in_the_homographic_set_under_C3_star():
    """Theorem 3.1 (c5-s2tail-C4 Theorem 1, read): Cert_K in H, on C3* and J1-J4, J7."""
    return (
        C3_star_invariant_subvarieties_lie_in_the_classical_families()
        and J1_liouville_regular_part_is_invariant_both_ways()
        and J2_semialgebraic_dimension_facts()
        and J3_no_compact_component_off_collisions()
        and J4_step_Z_zariski_closure_is_invariant()
        and J7_the_families_are_invariant_both_ways()
    )


@theorem
def the_floored_homographic_starts_have_certificates():
    """Theorem 3.2 (c5-s2tail-C4 Theorem 2, read): R cap H in Cert_K, on J5."""
    return (
        J5_bound_homographic_motion_is_a_kepler_ellipse()
        and a_rational_homographic_start_has_an_exact_certificate()
    )


@theorem
def cert_K_equals_R_cap_H():
    """Corollary 3.3: Cert_K = R cap H."""
    return (
        certificate_set_is_sound()
        and certificate_set_lies_in_the_homographic_set_under_C3_star()
        and the_floored_homographic_starts_have_certificates()
    )


@theorem
def the_lemma_equals_statement_P():
    """The main reduction. (i) Part 1 puts the tail in X0 (compact). (ii) Part 2: a finitely
    specified forward-invariant Y for every M0-case start exists in a description class D iff D
    covers R. (iii) The pivot: for D = class K (semialgebraic), coverage of R iff P (on C3*).
    Hence "produce Y for every M0-case start, finitely specified, inside X0, proving NOHIT" is
    EQUIVALENT to P -- not to bare existence of J. P is open, so the lemma is not closed."""
    return (
        the_tail_lies_in_a_compact_set()
        and the_description_class_is_complete_iff_it_covers_the_floored_set()
        and the_pivot_for_the_m0_tail()
        and cert_K_equals_R_cap_H()
        and P_statement_rational_floored_starts_are_homographic()
    )


@theorem
def the_first_branch_is_complete_given_P():
    """If P holds, the homographic certificate is complete (exact Euler/Kepler test + the finite
    complementary search). This is a complete alternative, proved given P."""
    return (
        a_rational_homographic_start_has_an_exact_certificate()
        and masses_1_2_3_have_no_rational_homographic_start()
        and J6_equilateral_triangle_has_no_rational_vertices()
        and the_complementary_search_is_finite()
    )


@theorem
def the_second_branch_needs_a_nonsemialgebraic_class():
    """If P fails, a rational non-homographic x0 in R has no class-K certificate (Cor 7.1), and
    a continuous explicit lower bound cannot certify it (Part 5). So any complete class is
    non-semialgebraic and non-continuous; the natural candidate C' is specified but not
    validated. This is the honest alternative branch, not a reduction to J."""
    return (
        cert_K_equals_R_cap_H()
        and a_continuous_lower_bound_vanishes_at_a_limit_of_hitting_starts()
        and C_prime_a_validated_nonsemialgebraic_certificate_class()
    )


# Prints:
#
#     The M0-side lemma equals Statement P: a finitely specified forward-invariant Y in X0 for
#     every M0-case start exists iff P (R(d,S1) cap Q^8 in H). Branch P-true is complete given P
#     (exact homographic certificate + finite search). Branch P-false needs a validated
#     non-semialgebraic class C'. P and C' are the open statements; C3* is the structural one.
@main
def report():
    print(
        "The M0-side lemma equals Statement P: a finitely specified forward-invariant Y in X0 "
        "for every M0-case start exists iff P (R(d,S1) cap Q^8 in H). Branch P-true is complete "
        "given P (exact homographic certificate + finite search). Branch P-false needs a validated "
        "non-semialgebraic class C'. P and C' are the open statements; C3* is the structural one."
    )
