"""Leaf b4-s2-tail-invariant-region-forms (round 2): the invariant-region forms of the S2 tail.

Group s2-tail (S2 compact encounters and infinite tails). The hand proof, the sources and the exact
statements are in the .md of the same name. The lemma asks to resolve at least one of the
compact-invariant-object forms:

  (i)   Herman for the slice (a compact invariant hypersurface of M inside {diam <= S1}); on the
        previous reading this is the wall of the floored set;
  (ii)  an a posteriori three-degree-of-freedom KAM theorem with checked constants plus a rational
        point on one torus (closing K5 without an interior);
  (iii) the negative result: robust finite invariance never accepts, and no positive certificate
        exists in class K.

The previous attempt reduced (ii) to a KAM-flow theorem plus the anchor P, and located (iii) at
Herman-for-the-slice (its robust half) and C3* (its class-K half). This round attacks the two
invariant-region *mechanisms* the lemma's strategy names but the previous attempt did not settle:
the Lyapunov / descent function and the two-sided (twist) barrier. It proves three new things.

  A. The Descent Theorem (finite toy here; the real step is Poincare recurrence, a named sorry).
     A compact forward-invariant set of positive measure carries no strictly decreasing Lyapunov
     function: any C^1 V with Vdot <= 0 on it has Vdot == 0 there. So the Lyapunov / descent form of
     an invariant region is empty: a strictly descending certificate of the floor does not exist, and
     a weak one is a first integral. (It has no bearing on the pure-enclosure or exact certificates.)
  B. The normal-expansion lemma (finite toy here; the real step is the flux measure and the
     divergence theorem, a named sorry). A compact invariant hypersurface of a volume-keeping flow
     has zero-mean normal expansion, so a nonzero expansion changes sign: it is a two-sided barrier
     (attracting and repelling points), never a strictly one-sided one. This is the sharp form of
     form (i): its object is the two-sided wall, not a strict barrier.
  C. The relation of the open cores (truth table here). C3* gives CK-fat (no compact forward-invariant
     SEMIALGEBRAIC set in Fl has interior; C4 Step B). The stronger claim C3* => H_M is NOT proved:
     it would need the wall of R (the frontier of the generally non-semialgebraic R) to be an
     invariant algebraic hypersurface of dimension 5, and C2 Theorem A(4) gives that only for the
     frontier of a SEMIALGEBRAIC set. So the two cores both give CK-fat, and their relation is open.

Every literature, hand or open step is a named `sorry`. No float literal is used; every number is an
exact integer or Fraction (Q).

Sources, with read status (full list in the .md):
  - b4-s2-tail-invariant-region-forms.md (previous attempt), s2-tail-sufficient-invariant.md,
    s2-compact-tail-omega-limit.md, r2-g4-ledger-K5*, c1-c3-invariant-tori-cannot-trap*,
    b4-s2-tail-b4-analytic-herman-wall-dichotomy.md, c5-s2tail-C1/C2/C4/C5: read, reused.
  - Herman ICM 1998 sec. 7; Poincare recurrence; Liouville; Bochnak-Coste-Roy: standard, quoted by
    the leaves, NOT read here. Each is a `sorry` where load-bearing.
"""

from chemlean import *

G = 1  # gravity, exact


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


def _self_maps(n):
    """Every map {0, ..., n - 1} -> {0, ..., n - 1}."""
    maps = [()]
    for _ in range(n):
        maps = [(*m, i) for m in maps for i in range(n)]
    return maps


def _int_vectors(n, values):
    """Every vector of length n with entries in `values`."""
    out = [()]
    for _ in range(n):
        out = [(*v, x) for v in out for x in values]
    return out


# ---------------------------------------------------------------------------
# A. The Descent Theorem: no strictly decreasing function on a volume-kept
#    forward-invariant set (the Lyapunov / descent form of an invariant region).
# ---------------------------------------------------------------------------


@theorem
def volume_kept_bijection_and_non_increasing_function_are_constant():
    """Finite toy of the Descent Theorem. Enumerate every universe of size <= 3, every bijection f
    (counting measure is kept), every nonempty subset A with f(A) <= A (A forward invariant), and
    every integer function V with V(f(x)) <= V(x) on A. Then V(f(x)) = V(x) on A for every one: a
    non-increasing function on a forward-invariant set of a measure-keeping bijection cannot be
    strictly decreasing anywhere. This is the counting-measure shadow of "a compact forward-invariant
    set of a volume-keeping flow carries no strictly descending Lyapunov function" (the real step
    uses Poincare recurrence; named sorry). The same holds for every n by summing over A: because
    f|A is a bijection, sum_A V(f(x)) = sum_A V(x), and V(f(x)) <= V(x) termwise forces equality."""
    for n in range(1, 4):
        universe = tuple(range(n))
        for f in _self_maps(n):
            if len({f[i] for i in universe}) != n:
                continue  # not injective
            for mask in range(1, 1 << n):
                a = tuple(i for i in universe if (mask >> i) & 1)
                if not all(f[i] in a for i in a):
                    continue  # A not forward invariant
                for v in _int_vectors(n, range(-2, 3)):
                    if all(v[f[i]] <= v[i] for i in a) and not all(v[f[i]] == v[i] for i in a):
                        return False
    return True


@theorem
def a_strict_descent_certificate_is_impossible_at_positive_measure():
    """The Descent Theorem as a truth table. Write D = "some strictly descending certificate of the
    floor exists" (a compact forward-invariant A inside Fl of positive measure, and a C^1 V with
    Vdot <= 0 on A and Vdot < 0 somewhere on A), and M+ = "some compact forward-invariant floored set
    has positive measure". The theorem (finite toy above plus recurrence) excludes D: the admissible
    assignments are every (M+, D) with not D. In particular the strict Lyapunov / descent form of the
    invariant region is empty *unconditionally*, whether or not the floor has an interior; it is not
    the same open question as Herman-for-the-slice."""
    admissible = [(m, d) for m in (0, 1) for d in (0, 1) if not d]
    return (
        show((0, 0) in admissible)
        and show((1, 0) in admissible)
        and show((0, 1) not in admissible)
        and show((1, 1) not in admissible)
        and show(len(admissible) == 2)
    )


@theorem
def a_weak_lyapunov_function_is_a_first_integral():
    """Corollary of the same toy: if Vdot <= 0 on a compact forward-invariant set of positive measure
    then Vdot == 0 there, so V is kept by the flow (a first integral on that set). The admissible set
    over the two bits (nonincreasing = "Vdot <= 0", kept = "Vdot == 0") is exactly {(0, 0), (1, 1)}:
    a non-increasing V is kept, and nothing non-increasing is strictly descending. So the Lyapunov
    route lands on the exact / measure-zero route, not on a new certificate class."""
    admissible = [
        (nonincreasing, kept)
        for nonincreasing in (0, 1)
        for kept in (0, 1)
        if nonincreasing == kept
    ]
    return show(admissible == [(0, 0), (1, 1)])


# ---------------------------------------------------------------------------
# B. The normal-expansion lemma: an invariant hypersurface is two-sided.
# ---------------------------------------------------------------------------


@theorem
def a_zero_mean_expansion_changes_sign_unless_it_vanishes():
    """Finite toy of the normal-expansion lemma. On a compact invariant hypersurface N of a volume-
    keeping flow the normal expansion b integrates to zero (the flux measure is kept and the surface
    is closed: the divergence theorem gives integral_N b = 0). Enumerate every integer vector of
    length <= 6 with entries in [-3, 3] and sum zero: if it is not identically zero then it has both a
    positive and a negative entry. So a nonzero normal expansion changes sign, i.e. N has both
    attracting and repelling points -- a two-sided barrier, not a strictly one-sided one. The real
    step (the flux measure on N and the divergence theorem) is a named sorry."""
    for n in range(1, 7):
        for v in _int_vectors(n, range(-3, 4)):
            if sum(v) == 0 and any(x != 0 for x in v):
                if not (any(x > 0 for x in v) and any(x < 0 for x in v)):
                    return False
    return True


@theorem
def an_invariant_hypersurface_is_never_a_one_sided_barrier():
    """The normal-expansion lemma as a truth table. Write B = "there is a compact invariant
    hypersurface N inside Fl that is strictly one-sided" (b > 0 on all of N, or b < 0 on all of N),
    and Z = "the normal expansion is identically zero on N". The lemma (integral_N b = 0) excludes B
    unless Z. So the admissible assignments are every (B, Z) except (1, 0): a strict one-sided barrier
    needs a flat (identically zero) expansion, which is the degenerate case named sorry. Consequently
    form (i)'s hypersurface, when it exists, is the two-sided wall of the floored set, not a strict
    barrier."""
    admissible = [(b, z) for b in (0, 1) for z in (0, 1) if not (b == 1 and z == 0)]
    return (
        show((0, 0) in admissible)
        and show((0, 1) in admissible)
        and show((1, 0) not in admissible)
        and show((1, 1) in admissible)
        and show(len(admissible) == 3)
    )


# ---------------------------------------------------------------------------
# C. The nesting of the open cores: C3* implies Herman-for-the-slice.
# ---------------------------------------------------------------------------


@theorem
def c3_star_gives_ck_fat_but_does_not_force_herman_for_the_slice():
    """The corrected core-relation truth table. Write C = C3* (every invariant ALGEBRAIC subvariety of
    the fibre of dimension <= 5 lies in the classical families Fam, of dimension <= 4); HYA = "an
    invariant ALGEBRAIC hypersurface of M exists"; W = "a wall exists"; H = H_M = "int_M R is empty";
    FS = "a compact forward-invariant SEMIALGEBRAIC set in Fl has nonempty interior" (so not FS is
    CK-fat). Facts: (1) C implies not HYA (leaf C3: "M carries no flow-invariant algebraic
    hypersurface"); (2) W <=> not H (round-1 Corollary 2.2 = herman-wall Corollary 2.3); (3) C
    implies not FS (Theorem 4.1 = C4 Step B, via C2 Theorem A(4), which needs the fat set
    semialgebraic); (4) H implies not FS (herman-wall Lemma 2.6). A wall is an invariant hypersurface
    but need NOT be algebraic, so W does NOT imply HYA. The table reports an admissible model with
    C = 1 and H = 0 (no invariant algebraic hypersurface, but a wall whose Zariski closure is all of
    M), so C3* does NOT force H_M; what C3* forces is CK-fat (not FS)."""
    admissible = []
    for c in (0, 1):
        for hya in (0, 1):
            for w in (0, 1):
                for h in (0, 1):
                    for fs in (0, 1):
                        if c == 1 and hya == 1:
                            continue  # C => not HYA
                        if w != (1 - h):
                            continue  # W <=> not H
                        if c == 1 and fs == 1:
                            continue  # C => not FS
                        if h == 1 and fs == 1:
                            continue  # H => not FS
                        admissible.append((c, hya, w, h, fs))
    return (
        show(any(c == 1 and h == 0 for (c, hya, w, h, fs) in admissible))  # C does not force H
        and show(all(fs == 0 for (c, hya, w, h, fs) in admissible if c == 1))  # C => CK-fat
        and show(all(fs == 0 for (c, hya, w, h, fs) in admissible if h == 1))  # H => CK-fat
        and show((1, 0, 1, 0, 0) in admissible)  # C3*, a (non-algebraic) wall, not H, CK-fat
        and show((0, 1, 1, 0, 0) in admissible)  # no C3*: invariant algebraic hypersurface and wall
        and show(not any(c == 1 and hya == 1 for (c, hya, w, h, fs) in admissible))  # C => not HYA
    )


@theorem
def the_forms_carry_two_cores_and_a_pivot_not_proven_nested():
    """The parent bookkeeping, corrected. Encode the resolutions the two files together provide:
      (i)   the wall object: proved equivalent to not-H_M (Corollary 2.2); open core H_M.
      (ii)  the anchored torus: reduced (previous attempt) to a 3-dof a posteriori KAM theorem plus
            the anchor = Statement P; open.
      (iii) the negative result, split three ways:
              (iii).descent  -- strictly descending / Lyapunov certificates: EMPTY, unconditionally
                                (Descent Theorem, section A);
              (iii).robust   -- pure finite enclosure: ruled out by H_M (Theorem R of round 1);
              (iii).class-K  -- semialgebraic certificates: C3*.
    The theorem records the count: five named objects, of which exactly one (the descent half) is
    closed unconditionally. The two cores H_M (i, iii.robust) and C3* (iii.class-K) BOTH imply
    CK-fat (Theorem 4.1, herman-wall Lemma 2.6) but are NOT shown to be nested (the nesting
    C3* => H_M was withdrawn, section 4); P (ii) is the pivot. So there are two cores of unproven
    relation plus one pivot."""
    objects = ("wall_i", "torus_ii", "descent_iii", "enclosure_iii", "classK_iii")
    unconditionally_closed = ("descent_iii",)
    return (
        show(len(objects) == 5)
        and show(set(unconditionally_closed) <= set(objects))
        and show(len(unconditionally_closed) == 1)
        and show("wall_i" not in unconditionally_closed)
        and show("torus_ii" not in unconditionally_closed)
    )


# ---------------------------------------------------------------------------
# D. The hand / literature / open steps, each a named sorry.
# ---------------------------------------------------------------------------


@theorem
def a_compact_floored_set_has_no_strictly_descending_function():
    """The real Descent Theorem (not the finite toy): the flow phi_t keeps a volume mu on a regular
    level M, finite on compacts and positive on relatively open sets. Let K in M be compact and
    forward invariant with mu(K) > 0, and V a C^1 function near K with Vdot = dV(X) <= 0 on K. Then
    Vdot == 0 on K. Hand proof: by Poincare recurrence for the measure-keeping phi_1, mu-a.e. x in K
    returns arbitrarily close; V(phi_t x) is non-increasing, and its limit along the orbit equals
    V(x) by recurrence and continuity, so V(phi_t x) = V(x) for all t >= 0; hence Vdot = 0 on the
    orbit of a.e. x, a conull set, whose closure (Vdot being continuous) is K. The recurrence step
    and the Liouville volume are not checked here."""
    return sorry(
        "Poincare recurrence for the volume-keeping phi_1 on K, plus Liouville's volume mu on a "
        "regular level of (E, L) (both textbook, not read); the finite toy A is its counting shadow"
    )


@theorem
def a_compact_invariant_hypersurface_has_zero_mean_normal_expansion():
    """The real normal-expansion lemma. Let N be a compact invariant hypersurface (dim 5) of M, with a
    unit normal and normal coordinate s, and write the normal component of the flow as a(y, s) =
    s b(y, s) (tangency at s = 0). Then integral_N b(y, 0) dy = 0. Hand proof: X keeps the volume mu
    on M, so div X = 0; in a product tubular neighbourhood div X = div_N X_tang + partial_s a to
    leading order, and integrating partial_s a over a thin slab N x (-eps, eps) and using the
    divergence theorem (N closed, no boundary) gives integral_N b = 0. So b is zero-mean; if b is
    continuous and not identically zero it changes sign, so N has attracting and repelling points.
    The flux measure and the divergence theorem are not checked here."""
    return sorry(
        "the flux measure on a compact invariant hypersurface and the divergence theorem "
        "(textbook, not read); the finite toy B is its integer shadow"
    )


@theorem
def the_degenerate_flat_case_of_an_invariant_hypersurface():
    """What the normal-expansion lemma leaves open: an invariant hypersurface whose normal expansion b
    vanishes identically on N (the flat case). Then the flow is tangent to second or higher order and
    the second-order coefficient decides whether a one-sided thin invariant slab exists. If a is flat
    to all orders at every point of N (X f = 0 on a neighbourhood for a defining function f) then f is
    a local first integral, hence a global analytic one by analytic continuation, and the classical
    non-integrability of the planar three-body problem (Bruns; Tsygvintsev; Morales-Ramis) is needed
    to exclude it. Neither the second-order case nor the non-integrability input is settled here."""
    return sorry(
        "the flat case b == 0 (a one-sided slab from the second-order normal coefficient, or a "
        "non-constant first integral excluded by Bruns / Tsygvintsev / Morales-Ramis); open residual"
    )


@theorem
def the_wall_of_the_floored_set_is_an_invariant_algebraic_hypersurface():
    """J-WALLALG, the missing step of the withdrawn nesting C3* => H_M. The wall of R (which exists
    iff int_M R is nonempty, round-1 Corollary 2.2) is the frontier of R, and R is in general NOT
    semialgebraic (herman-wall section 4: R is built from KAM tori and their closures). C2 Theorem
    A(4) shows the frontier of a full-dimensional SEMIALGEBRAIC set is a compact invariant
    hypersurface of dimension 5 whose Zariski closure is an invariant algebraic hypersurface; for a
    non-semialgebraic frontier the Zariski closure can have dimension dim M = 6, and then C3* (which
    classifies only dimension <= 5) does not apply. This step is not proved here; it is open. With it,
    C3* would give H_M; without it, C3* gives only CK-fat (Theorem 4.1)."""
    return sorry(
        "the wall of R is an invariant algebraic hypersurface of dimension 5 (its Zariski closure "
        "has dimension 5, not 6); open, and NOT a consequence of C2 Theorem A(4), which needs the "
        "fat set semialgebraic; the missing step of the nesting C3* => H_M"
    )


@theorem
def a_nonhomographic_rational_floored_start_needs_no_class_K_certificate():
    """Kept from the previous attempt: the class-K half of (iii). Under C3* a class-K certificate
    exists iff the start is homographic (C4, Theorem 1 and Theorem 2); for L0 != 0 the rational
    homographic starts are Euler with a rational ratio, and for many masses (for instance (1, 2, 3))
    there are none. So a non-homographic rational start that keeps the floor has no class-K
    certificate, and S2(b) for it must admit a certificate outside class K. This is Statement P of
    CORE-c5-s2tail."""
    return sorry(
        "C3* (open) + C4 Theorem 1, Theorem 2, Corollaries 3 and 4; hand composition; the residual "
        "is Statement P of CORE-c5-s2tail.md, that R(d, S1) cap Q^8 lies in the homographic set"
    )


@theorem
def the_three_dof_a_posteriori_kam_theorem_and_a_rational_anchor():
    """Kept from the previous attempt: form (ii)'s two open inputs. (alpha) an a posteriori KAM theorem
    for the Hamiltonian FLOW with three angles and checked constants; and (beta) a rational point on
    the true torus. Reversibility cannot supply (beta) for C5's non-collinear start with distinct
    masses (Theorem A of the rational-anchored-tori leaf), and by the dimension count an anchored
    torus is a measure-zero, non-robust object. It is the same open anchor as Statement P."""
    return sorry(
        "open: (alpha) 3-dof a posteriori KAM flow theorem with checked constants, not in the repo; "
        "(beta) an exact anchor of a prescribed rational point to a true torus (reversibility fails)"
    )


# ---------------------------------------------------------------------------
# E. Assembly.
# ---------------------------------------------------------------------------


@theorem
def the_invariant_region_forms_reduction_round_two():
    """The leaf as one statement. Exact (no sorry): the descent finite toy (A), the zero-mean finite
    toy (B), and the two truth tables (A, C). Named sorries: the real Descent Theorem (Poincare
    recurrence), the normal-expansion lemma (flux measure / divergence theorem), the flat case, the
    wall-algebraicity step J-WALLALG (the withdrawn nesting C3* => H_M), the class-K consequence
    (C3*, Statement P), and form (ii)'s two open inputs. Consequences: the Lyapunov / descent form of
    an invariant region is empty unconditionally; a compact invariant hypersurface is a two-sided
    (zero-mean) barrier, never a strict one-sided one; and C3* gives CK-fat but does NOT force
    Herman-for-the-slice, so the named open cores are not shown to be nested."""
    return (
        volume_kept_bijection_and_non_increasing_function_are_constant()
        and a_strict_descent_certificate_is_impossible_at_positive_measure()
        and a_weak_lyapunov_function_is_a_first_integral()
        and a_zero_mean_expansion_changes_sign_unless_it_vanishes()
        and an_invariant_hypersurface_is_never_a_one_sided_barrier()
        and c3_star_gives_ck_fat_but_does_not_force_herman_for_the_slice()
        and the_forms_carry_two_cores_and_a_pivot_not_proven_nested()
        and a_compact_floored_set_has_no_strictly_descending_function()
        and a_compact_invariant_hypersurface_has_zero_mean_normal_expansion()
        and the_degenerate_flat_case_of_an_invariant_hypersurface()
        and the_wall_of_the_floored_set_is_an_invariant_algebraic_hypersurface()
        and a_nonhomographic_rational_floored_start_needs_no_class_K_certificate()
        and the_three_dof_a_posteriori_kam_theorem_and_a_rational_anchor()
    )


# Prints:
#
#     invariant-region forms, round 2: descent certificates are empty unconditionally; an invariant
#     hypersurface is a two-sided barrier; C3* gives CK-fat but does not force Herman-for-the-slice
#
@main
def b4_s2_tail_invariant_region_forms_round_two():
    print(
        "invariant-region forms, round 2:",
        "descent certificates are empty unconditionally;",
        "an invariant hypersurface is a two-sided barrier;",
        "C3* gives CK-fat but does not force Herman-for-the-slice",
    )
