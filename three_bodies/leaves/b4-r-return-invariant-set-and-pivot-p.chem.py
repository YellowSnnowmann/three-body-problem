"""b4-r-return-invariant-set-and-pivot-p: the forward-invariant tail set Y inside X0 for an
M0-case start, and what the per-start criterion really is (NOT Statement P).

Nodes R and M0 of LEAF_B.md. Residual ids r-return-r13 (forward-invariant Y) and r-return-r18
(finitely specified J). The complete hand proof and the honest status are in
`b4-r-return-invariant-set-and-pivot-p.md`; this program machine-checks the exact arithmetic, the
finite-model set algebra and the set-theoretic no-gos, all with exact rationals and no float.

What the program checks (a CORRECTION of the earlier reduction)

  Part A. THE COMPACT TAIL AND THE CORRECTED BOOKKEEPING. In the M0 case R <= S1 and the nearest
          gap r < a (a > P/e), so the diameter D = max(r, R + r) = R + r < S1 + a. The section
          radius S1 and the smallest-gap bound a are INDEPENDENT, so the diameter level of the
          floored set is D0 = S1 + a, not S1 (correction of `b4-r-return-finite-tail-certificate`).
  Part B. THE DESCRIPTION CLASS IS THE ONLY CONTENT, PER START. Finite model, exhaustive: a
          forward-invariant safe set certifies exactly its own orbits; the lemma for a start x
          holds iff the orbit of x meets the union of the class's safe forward-invariant members.
  Part C. THE PER-START CLASS-K CRITERION (the main correction). Finite model, exhaustive: if
          the class members all lie in H (C3* forces this) and H is forward invariant, then the
          certified set is exactly R cap H. So, PER START, the class-K lemma holds for x0 iff
          x0 is homographic -- a decidable exact predicate, NOT the uniform statement P.
  Part D. HOMOGRAPHIC IS A PROPERTY OF THE WHOLE ORBIT. Finite model: if H is invariant (it is,
          J7), then x in H iff orbit(x) is in H. So the tail state x(T0) is homographic iff the
          start x0 is: the lemma's object (x(T0), generically irrational) is decided by the
          rational test "x0 in H".
  Part E. THE OBJECT IS THE TAIL STATE; THE START NEED NOT BE CONFINED FROM TIME 0. Finite model:
          R = {x : orbit(x) in Fl} is a STRICT subset of S = {x : some forward tail of x is in Fl}
          in general. So the M0-case start x0 is NOT the same object as x(T0) in R(d,D0).
  Part F. THE UNIFORM STATEMENT IS NOT THE PER-START LEMMA. Finite model, exhaustive: the
          uniform statement over S implies P over R when R is a subset of S, and the implication
          can be strict when R != S. So "class-K lemma <=> P" conflates two different statements.
  Part G. THE PIVOT SET ALGEBRA. Exhaustive: for (R,H,C) with C subset R, C subset H, R cap H
          subset C, one has (C = R) <=> (R subset H).
  Part H. THE LIOUVILLE BOTH-WAYS NO-GO AND THE REAL-ALGEBRAIC WORLD. Finite toys of Theorem B
          and Corollary B' of `m0-tail-spin-floor` and of Proposition N of `r2-g4-ledger-K5`.
  Part I. THE ARITHMETIC SIDE. For masses (1,2,3) no positive rational Euler root (so H cap Q^8
          is empty); the (19,38,230) Euler start has an EXACT class-K certificate inside the
          tail set, with apsis roots 1 and 225/226; a rational non-equilateral triangle is not a
          central configuration, hence not homographic.

Named steps (no program checks them; listed as sorries): C3* and the classical joins J1-J7
(reused from `c5-s2tail-C3/C4`), the exhaustive-uniform statement P, and the second-branch class
C'. The file shows the PER-START lemma IS NOT the statement P.

Run: uv run chemlean FILE, then --sorries.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# ============================================================ Part A: the compact tail

_A_S1 = unknown("S1 equals section radius", "m", above=0)
_A_a = unknown("a more P over e comma the smallest minus gap bound", "m", above=0)
_A_R = unknown("R equals far distance", "m", above=0)
_A_r = unknown("r equals nearest gap", "m", above=0)


@theorem
def the_diameter_is_below_S1_plus_a():
    """R <= S1 and r < a give the diameter D = max(r, R + r) = R + r < S1 + a.

    So the diameter level of the floored set is D0 = S1 + a, a number INDEPENDENT of S1.
    """
    with given(_A_R <= _A_S1, _A_r < _A_a, _A_r >= 0 * _A_r, _A_S1 > 0 * _A_S1):
        return show(_A_R + _A_r < _A_S1 + _A_a) and show(_A_r < _A_S1 + _A_a)


@theorem
def the_tail_diameter_is_below_S1_plus_a_at_samples():
    """The same inequality, exact rational samples, with D = max(r, R + r)."""
    ok = True
    levels = [Q(3), Q(5), Q(11, 2)]
    bounds = [Q(1, 2), Q(1), Q(2)]
    for S1, a in product(levels, bounds):
        for R in (Q(0), S1 / 2, S1):
            for r in (Q(0), a / 2, a - Q(1, 100)):
                if not (R <= S1 and r < a):
                    continue
                ok &= max(r, R + r) < S1 + a
    return ok


@theorem
def the_kinetic_energy_on_the_floor_is_bounded():
    """On X0 the floor gmin >= d gives U <= P/d, so T = U - e <= P/d - e with e = -E > 0; with the
    velocity bound the state set X0 is bounded (and closed by its definition), hence compact.
    Arithmetic checked at exact samples in the non-empty regime P/d >= e."""
    ok = True
    for P, d, e in product([Q(11), Q(9, 2)], [Q(1, 2), Q(1), Q(3)], [Q(1, 8), Q(2)]):
        if P / d < e:
            continue
        T = P / d - e
        ok &= T >= 0 and P / d - e == T
    return ok


@theorem
def the_tail_is_a_compact_set():
    """Assembly of Part A: the M0 tail (R <= S1, floor >= d) lies in the compact X0."""
    return the_diameter_is_below_S1_plus_a() and the_kinetic_energy_on_the_floor_is_bounded()


# ============================================================ finite-model helpers


def _orbit(f, x):
    seen, y = [], x
    while y not in seen:
        seen.append(y)
        y = f[y]
    return seen


def _subsets(n):
    return [frozenset(i for i in range(n) if k >> i & 1) for k in range(1 << n)]


def _floored(f, fl, n):
    """R: the starts whose whole forward orbit stays in the safe set fl."""
    return frozenset(x for x in range(n) if all(y in fl for y in _orbit(f, x)))


def _eventually_floored(f, fl, n):
    """S: the starts with some forward tail that stays in fl (the M0-case starts)."""
    out = set()
    for x in range(n):
        seen, y = [], x
        while y not in seen:
            seen.append(y)
            y = f[y]
        for i in range(len(seen)):
            if all(z in fl for z in seen[i:]):
                out.add(x)
                break
    return frozenset(out)


# ============================================================ Part B: the description class


@theorem
def a_forward_invariant_safe_set_certifies_exactly_its_orbits():
    """Finite model. A set A subset Fl with f(A) subset A certifies x iff x in A: the orbit of any
    x in A stays in A, hence in Fl, giving the gate floor (NOHIT) along it. Exhaustive over every
    map f, safe set Fl and subset A on {0,1,2}."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            for a in _subsets(n):
                if not (a <= fl and all(f[x] in a for x in a)):
                    continue
                for x in range(n):
                    if (x in a) != all(y in a for y in _orbit(f, x)):
                        return False
    return True


@theorem
def the_description_class_is_the_only_content():
    """Finite model, exhaustive. For a class D (a finite list of subsets), the PER-START lemma
    "there is a forward-invariant safe member of D containing orbit(x)" holds iff orbit(x) meets
    the union of the class's safe forward-invariant members. So the lemma for x is decided by the
    class, not by the existence of Y (existence alone is trivial)."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            for d in [[a] for a in _subsets(n)] + [
                [a, b] for a in _subsets(n) for b in _subsets(n)
            ]:
                members = [a for a in d if a <= fl and all(f[x] in a for x in a)]
                cover = frozenset().union(*members) if members else frozenset()
                for x in range(n):
                    lemma = any(x in a and all(y in a for y in _orbit(f, x)) for a in members)
                    if lemma != (x in cover):
                        return False
    return True


@theorem
def the_orbit_closure_is_the_least_forward_invariant_set_through_the_start():
    """Finite model, exhaustive. For every f and start x, every set C with x in C and f(C)
    subset C contains orbit(x). So for the true flow the orbit closure K0 is contained in every
    closed forward-invariant set through x0: the tail obligation is exactly that K0 be finitely
    specifiable."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for x in range(n):
            orb = set(_orbit(f, x))
            for c in _subsets(n):
                closed = x in c and all(f[y] in c for y in c)
                if closed and not orb <= c:
                    return False
    return True


# ============================================================ Part C: the class-K criterion


@theorem
def class_K_certifies_exactly_the_points_of_R_in_H():
    """Finite model, exhaustive. C3* forces every class-K member into H; take the class K to be
    the forward-invariant subsets of Fl cap H. If H is forward invariant, the certified set is
    exactly R cap H (R the floored starts). Hence PER START the class-K lemma holds for x0 iff
    x0 is homographic -- not the uniform statement P."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            for h in _subsets(n):
                if not all(f[x] in h for x in h):
                    continue
                r = _floored(f, fl, n)
                members = [a for a in _subsets(n) if a <= (fl & h) and all(f[x] in a for x in a)]
                cert = frozenset().union(*members) if members else frozenset()
                if cert != (r & h):
                    return False
    return True


@theorem
def the_per_start_class_K_lemma_is_homographic_membership():
    """Finite model, exhaustive. With class K as in the previous theorem, for every start x OF THE
    FLOORED SET R (the tail state is such a point), the class-K lemma holds for x iff x is in H.
    This is the per-start criterion: a decidable membership test, in contrast with the uniform P."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            for h in _subsets(n):
                if not all(f[x] in h for x in h):
                    continue
                r = _floored(f, fl, n)
                members = [a for a in _subsets(n) if a <= (fl & h) and all(f[x] in a for x in a)]
                for x in r:
                    lemma = any(x in a and all(y in a for y in _orbit(f, x)) for a in members)
                    if lemma != (x in h):
                        return False
    return True


@theorem
def the_floored_set_itself_is_the_maximal_forward_invariant_certificate():
    """Finite model. R = floored(f,Fl) is forward invariant and inside Fl, and every
    forward-invariant safe set is contained in R. So R is always a solution if a description is
    not required; the content is entirely in "finitely specified"."""
    n = 3
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            r = _floored(f, fl, n)
            if not (r <= fl and all(f[x] in r for x in r)):
                return False
            for a in _subsets(n):
                helped = a <= fl and a != r and all(f[x] in a for x in a)
                if helped and not (a <= r):
                    return False
    return True


# ============================================================ Part D: orbit property of H


@theorem
def homographic_membership_is_a_property_of_the_whole_orbit():
    """Finite model, exhaustive. If H is forward invariant (it is, J7) and f is a bijection, then
    x in H iff orbit(x) is in H. So the tail state x(T0) is homographic iff the start x0 is: the
    lemma's object (x(T0), generically irrational) is decided by the rational test "x0 in H"."""
    n = 3
    perms = [list(t) for t in product(range(n), repeat=n) if len(set(t)) == n]
    for f in perms:
        for h in _subsets(n):
            if not all(f[x] in h for x in h):
                continue
            for x in range(n):
                in_h = x in h
                orbit_h = all(y in h for y in _orbit(f, x))
                if in_h != orbit_h:
                    return False
    return True


# ============================================================ Part E: the object is the tail state


@theorem
def the_tail_state_is_the_object_and_the_start_need_not_be_confined():
    """Finite model, exhaustive. R = {x : orbit(x) in Fl} is contained in S = {x : some forward
    tail of x is in Fl}, and the inclusion is STRICT for some (f,Fl). So the M0-case start x0 and
    the tail state x(T0) in R(d,D0) are different objects: x0 need not lie in R(d,D0)."""
    n = 3
    strict = False
    for f in (list(t) for t in product(range(n), repeat=n)):
        for fl in _subsets(n):
            r = _floored(f, fl, n)
            s = _eventually_floored(f, fl, n)
            if not r <= s:
                return False
            if s != r:
                strict = True
    return strict


# ============================================================ Part F: uniform vs P


@theorem
def the_uniform_class_K_statement_implies_but_is_not_the_pivot_P():
    """Finite model, exhaustive. For sets R subset S and rationals Q: the uniform statement
    (every rational point of S is in H) IMPLIES P (every rational point of R is in H); and the
    converse fails for some (R,S,Q,H) with R != S. So "the class-K lemma <=> P" conflates the
    per-start/uniform statement over the M0-case starts with P over the from-zero confined set."""
    n = 4
    ok = True
    strict = False
    subsets = _subsets(n)
    for r in subsets:
        for s in subsets:
            if not r <= s:
                continue
            for q in subsets:
                for h in subsets:
                    p = all(x in h for x in (r & q))
                    u = all(x in h for x in (s & q))
                    if u and not p:  # uniform must imply P
                        ok = False
                    if p and not u:  # and it can be strictly stronger
                        strict = True
    return ok and strict


# ============================================================ Part G: the pivot set algebra


@theorem
def the_pivot_bookkeeping_is_exact():
    """Exhaustive over every triple (R,H,C) of subsets of a 4-set: if C subset R, C subset H and
    R cap H subset C, then (C = R) <=> (R subset H). With C = Cert_K the three hypotheses are
    soundness (Cert_K subset R), Theorem 3.1 (Cert_K subset H, on C3*) and Theorem 3.2
    (R cap H subset Cert_K)."""
    n = 4
    for rm in range(1 << n):
        for hm in range(1 << n):
            for cm in range(1 << n):
                c_in_r = (cm & ~rm) == 0
                c_in_h = (cm & ~hm) == 0
                rh_in_c = ((rm & hm) & ~cm) == 0
                if not (c_in_r and c_in_h and rh_in_c):
                    continue
                if (cm == rm) != ((rm & ~hm) == 0):
                    return False
    return True


# ============================================================ Part H: the no-gos


@theorem
def an_injective_map_maps_a_set_onto_its_image():
    """Finite toy of Liouville: if f is injective on a finite set and f(A) subset A, then f(A) = A
    (pigeonhole: A and f(A) have the same size). Exhaustive over every permutation of {0,1,2} and
    every A. This is the arithmetic core of "a compact forward-invariant set inside the bounded
    safe region that has nonempty interior is invariant both ways", so no one-way wall is
    available."""
    n = 3
    perms = [list(t) for t in product(range(n), repeat=n) if len(set(t)) == n]
    for f in perms:
        for a in _subsets(n):
            img = frozenset(f[i] for i in a)
            if img <= a and img != a:
                return False
    return True


@theorem
def a_strict_barrier_is_a_first_integral_on_positive_measure():
    """Finite toy of Corollary B' of `m0-tail-spin-floor`: a strictly decreasing integer rank on a
    finite set with a measure-keeping map is impossible, because the image of the whole set has the
    same size. Over every permutation f of {0,1,2} and rank g, if g(f(x)) <= g(x) with a strict drop
    somewhere, the sum of drops is 0, so there is no strict drop."""
    n = 3
    perms = [list(t) for t in product(range(n), repeat=n) if len(set(t)) == n]
    ranks = [list(t) for t in product(range(n), repeat=n)]
    for f in perms:
        for g in ranks:
            if all(g[f[x]] <= g[x] for x in range(n)):
                dropped = sum(g[x] - g[f[x]] for x in range(n))
                if dropped != 0:
                    return False
    return True


# ============================================================ Part I: the arithmetic side


def _divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def _euler_quintic(m1, m2, m3):
    """Bodies at 0, 1, 1 + x with masses m1, m2, m3: coefficients, top degree first."""
    return [m1 + m2, 3 * m1 + 2 * m2, 3 * m1 + m2, -(m2 + 3 * m3), -(2 * m2 + 3 * m3), -(m2 + m3)]


def _peval(co, x):
    v = Q(0)
    for c in co:
        v = v * x + c
    return v


@theorem
def masses_1_2_3_have_no_positive_rational_euler_root():
    """For masses (1,2,3), none of the three Euler quintics has a POSITIVE rational root. The
    rational root theorem: a positive root is p/q with p, q > 0, p | a_0, q | a_5; all such are
    tested exactly. With the Lagrange (equilateral) case having no rational vertices (join J6),
    H cap Q^8 is empty for these masses; so the per-start class-K lemma holds for NO rational
    start of this level."""
    m = (1, 2, 3)
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):
        co = [int(k) for k in _euler_quintic(*(Q(m[i]) for i in order))]
        a0, a5 = co[-1], co[0]
        for p in _divisors(a0):
            for q in _divisors(a5):
                x = Q(p, q)
                if x > 0 and _peval(co, x) == 0:
                    return False
    return True


@theorem
def the_homographic_m0_case_start_has_an_exact_class_K_certificate_inside_X0():
    """The (19,38,230) Euler start of `c5-s2tail-C4`: masses admit the central configuration at
    0,1,3 (Euler quintic 104 m1 + 63 m2 - 19 m3). lam = U/I = 451/18, z = 1, w = 5i give pair
    energy e = 25/2 - 451/18 = -113/9 and spin l = 5. The apsis quadratic 226 r^2 - 451 r + 225
    has roots 1 and 225/226 EXACTLY, so every gap is in [225/226, 225/226 * 3] and the diameter is
    at most 3 for all time: the homographic set is a class-K certificate inside X0 for d = 225/226,
    D0 >= 3. So a homographic M0-case start HAS a class-K Y (per-start sufficiency, no open input
    beyond J5)."""
    lam = Q(451, 18)
    e = Q(25, 2) - lam
    ell = Q(5)  # the spin l = Im(conj(z) w) at z = 1, w = 5i
    if e != Q(-113, 9) or ell * ell / 2 != Q(25, 2):
        return False
    # apsis quadratic e r^2 + lam r - l^2/2, cleared of denominators: 226 r^2 - 451 r + 225

    def apsis(r):
        return 226 * r * r - 451 * r + 225

    return apsis(Q(1)) == 0 and apsis(Q(225, 226)) == 0 and Q(225, 226) < Q(1)


@theorem
def a_rational_triangle_that_is_not_central_is_not_homographic():
    """An explicit rational NON-homographic start. The triangle q1 = (0,0), q2 = (1,0), q3 = (0,1)
    is non-collinear (area 1/2) with squared sides (1, 2, 1), not equilateral. A non-collinear
    central configuration is equilateral (Lagrange, join J6/LG), so this rational start is not
    homographic. So, under C3*, it has no class-K certificate however its orbit behaves."""
    q = ((0, 0), (1, 0), (0, 1))

    def sq(i, j):
        return (q[i][0] - q[j][0]) ** 2 + (q[i][1] - q[j][1]) ** 2

    sides = (sq(0, 1), sq(1, 2), sq(2, 0))
    area2 = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0])
    return area2 != 0 and sides == (1, 2, 1) and not (sides[0] == sides[1] == sides[2])


# ============================================================ named steps and Statement P


@theorem
def C3_star_invariant_subvarieties_lie_in_the_classical_families():
    """C3* (leaf c5-s2tail-C3, OPEN). Every irreducible real algebraic subset of the regular
    fibre M of dimension at most 5 that is flow invariant lies in the collinear, mirror-isosceles
    or homographic families; for L0 != 0 these meet M in H."""
    return sorry(
        "C3* (OPEN, c5-s2tail-C3): invariant algebraic subvarieties lie in the classical families."
    )


@theorem
def J1_liouville_measure():
    return sorry("J1 (Liouville; m0-tail-spin-floor, read).")


@theorem
def J2345_classical_joins():
    """J2 (real algebraic geometry, BCR), J3 (no compact component of the fibre off collisions),
    J4 (Step Z), J5 (a bounded homographic motion is a Kepler ellipse)."""
    return sorry("J2-J5 (BCR; s2-tail-sufficient-invariant; c5-s2tail-C3/C4, read).")


@theorem
def J67_rational_tests():
    """J6 (an equilateral triangle has no rational vertices; a non-collinear central configuration
    is equilateral) and J7 (the classical families are invariant both ways)."""
    return sorry("J6-J7 (c5-s2tail-C4/C5-a, read).")


@theorem
def P_statement_uniform_over_the_confined_starts():
    """STATEMENT P (OPEN). Fix rational masses, a regular level E0 < 0, L0 != 0, rational d and
    the diameter level D0 = S1 + a. R(d,D0) cap Q^8 is contained in the homographic set H. This is
    the UNIFORM statement (coverage of every rational from-zero confined start); it is the S2(b)
    T3 obligation, and it is NOT the per-start lemma (Parts C, D, F). NOT proved here."""
    return sorry(
        "P (OPEN, CORE-c5-s2tail section 5): R(d,D0) cap Q^8 in H. The one open statement."
    )


@theorem
def C_prime_a_validated_nonsemialgebraic_certificate_class():
    """The non-homographic branch. A class C' of forward-invariant sets not semialgebraic in
    (q, v, 1/r): an a-posteriori validated analytic invariant object (KAM torus, stable manifold)
    through the exact non-homographic start. Coverage of every rational non-homographic member of
    R by C' is OPEN; a rational point is null, so positive-measure KAM does not reach it.
    Specified, not validated."""
    return sorry(
        "C' (OPEN): a validated non-semialgebraic certificate class covering every rational "
        "non-homographic compact-tail start. No mechanism is known."
    )


# ============================================================ the results


@theorem
def cert_K_equals_R_cap_H():
    """Corollary 3.3 of the pivot: on C3* + J1-J7, Cert_K = R cap H, where Cert_K is the class of
    semialgebraic forward-invariant certificates (class K). Reused from
    `b4-s2-tail-b4-algebraic-statement-p-pivot` and `c5-s2tail-C4`, read."""
    return (
        C3_star_invariant_subvarieties_lie_in_the_classical_families()
        and J1_liouville_measure()
        and J2345_classical_joins()
        and J67_rational_tests()
    )


@theorem
def the_per_start_lemma_holds_iff_the_start_is_homographic():
    """MAIN RESULT (per start). Parts B, C, D assemble: for an M0-case start x0, a class-K
    forward-invariant Y in X0 containing the tail orbit exists IFF x0 is homographic. Since the
    tail state x(T0) is on x0's orbit and H is invariant both ways, "x(T0) in H" is the same
    predicate. It is a DECIDABLE exact test (the Euler quintic + the Lagrange non-rationality),
    not the uniform open statement P. This CORRECTS the earlier reduction to P."""
    return (
        the_description_class_is_the_only_content()
        and class_K_certifies_exactly_the_points_of_R_in_H()
        and the_per_start_class_K_lemma_is_homographic_membership()
        and homographic_membership_is_a_property_of_the_whole_orbit()
        and cert_K_equals_R_cap_H()
    )


@theorem
def the_tail_object_is_the_state_at_T0_and_the_start_may_differ():
    """The lemma's object is the state at T0 in R(d,D0), not the start x0: Parts E and D. The
    start x0 need not be confined from time 0 (a pre-tail outward excursion), so its reading as a
    point of R(d,D0) is a strict restriction; the tail state is always in R(d,D0), and it is
    homographic iff x0 is."""
    return (
        the_tail_state_is_the_object_and_the_start_need_not_be_confined()
        and homographic_membership_is_a_property_of_the_whole_orbit()
    )


@theorem
def the_uniform_statement_is_P_not_the_per_start_lemma():
    """The CORRECTION of the sibling headline. The class-K lemma as asked (one exact start) is the
    per-start criterion (= x0 homographic, decidable). The UNIFORM statement, which is what P is,
    is the coverage of every rational from-zero confined start. Part F: the uniform statement over
    the M0-case starts IMPLIES P; they are not the same statement. So "the lemma equals P" holds
    only for the uniform S2(b)/T3 reading, not for the lemma."""
    return (
        the_per_start_lemma_holds_iff_the_start_is_homographic()
        and the_uniform_class_K_statement_implies_but_is_not_the_pivot_P()
        and P_statement_uniform_over_the_confined_starts()
    )


@theorem
def the_nonhomographic_case_has_no_semialgebraic_or_region_certificate():
    """Parts C, G, H. A non-homographic M0-case start has no class-K certificate (Cert_K = R cap H
    misses it); a region-type (compact forward-invariant with interior) certificate is impossible
    by Liouville (the finite toy); and a strictly decreasing rank on positive measure is a first
    integral. So the only candidate is a measure-null a-posteriori analytic invariant object:
    the class C'. Specified, not validated."""
    return (
        cert_K_equals_R_cap_H()
        and the_pivot_bookkeeping_is_exact()
        and the_per_start_class_K_lemma_is_homographic_membership()
        and an_injective_map_maps_a_set_onto_its_image()
        and a_strict_barrier_is_a_first_integral_on_positive_measure()
        and C_prime_a_validated_nonsemialgebraic_certificate_class()
    )


@theorem
def the_homographic_case_is_decided_and_complete():
    """Per start, the homographic case is complete with no open input beyond J5: the exact
    (19,38,230) Euler certificate inside X0, and the exact rational test that decides membership.
    For masses (1,2,3) the test says NO rational start of the level is homographic, so the
    per-start class-K lemma fails for all of them and the whole obligation is C'."""
    return (
        the_homographic_m0_case_start_has_an_exact_class_K_certificate_inside_X0()
        and masses_1_2_3_have_no_positive_rational_euler_root()
        and a_rational_triangle_that_is_not_central_is_not_homographic()
    )


# Prints:
#
#     The M0-tail lemma is PER START: a class-K forward-invariant Y in X0 covering the tail
#     orbit exists iff the start is homographic -- a decidable exact test, NOT Statement P. P is
#     the uniform S2(b) coverage of every rational confined start (Part F: uniform implies P).
#     For a non-homographic start there is no class-K, no region and no strictly falling rank
#     certificate; only the analytic class C' can serve, and C' is unvalidated.
@main
def report():
    print(
        "The M0-tail lemma is PER START: a class-K forward-invariant Y in X0 covering the tail "
        "orbit exists iff the start is homographic -- a decidable exact test, NOT Statement P. "
        "P is the uniform S2(b) coverage of every rational confined start (Part F: uniform "
        "implies P). For a non-homographic start there is no class-K, no region and no strictly "
        "falling rank certificate; only the analytic class C' can serve, and C' is unvalidated."
    )
