"""Leaf b4-p-parabolic-b10-relativization-and-witness-dimension: exact scalar checks.

The hand proof is in the .md file. This program checks the arithmetic that can be checked
exactly, and names every input that cannot be checked here.

This is the second pass. The change from the first pass: the relativization half no longer
uses the first-pass axiom A1 (H16 on a window). The construction, the equivalence and the
complexity classification use only A2 (eps -> v* computable), A3 (v* strictly increasing) and
A4 (computable analytic fields). A1 is dead weight; it is dropped in the .md (class C' = A2 +
A3 + A4). What that does not do: A2 presupposes that v*(eps) exists and is unique, i.e. H16's
existence/uniqueness half, and A2/A3 for the real Newtonian family still come from notes 15 and
16 (sibling s2-l3). So H16's uniform constants are dropped everywhere, while its
existence/uniqueness half remains an input of A2. Only A1 is removed.

What is checked here (all exact Fraction arithmetic or the prover):
  1. The window bound t_M = kappa * 2^-(n+1) (n >= 0) satisfies 0 < t_M <= kappa/2. This now
     only places U_M in the window; A1 is no longer needed (Lemma 2).
  2. The linear model of A3: a halt moves v* strictly above v0 (off Sigma); no halt leaves it
     at v0 (Lemma 3).
  3. A concrete strictly increasing speed on [0,1] has its rational root 1/2 found by
     trisection, the bracket contracting by at least a factor 2/3 each step (the computable
     eps0 from A2 + A3).
  4. **Uniqueness of the member with membership.** For a strictly increasing v*, the equation
     v*(e) = v0 has exactly one solution. So among the fields {eps U} in the family exactly one
     has the rational start on Sigma. This is the scalar core of the fixed-field obstruction of
     the .md section 3 (the barrier's index hardness carries no field-level information).
  5. A halting shift leaves the special member: t > 0 gives eps0 + t != eps0.
  6. The witness dimension window: 2 <= d <= n-3 forces n >= 5, and is non-empty once n >= 5.
  7. A hypersurface of M (dimension n-2) cannot satisfy dim <= n-3 (t2 Theorem 7).
  8. The witness variety has codimension at least 2 in M.
  9. The candidate null set of starts with a witness has codimension at least 1 in the
     (n-2)-dimensional stable manifold (Theorem 6; the arithmetic part only).
 10. The scalar content of "no positive equality threshold": for every rational eps > 0 the
     open test |v| >= eps fails at an admissible rational v with 0 < |v| < eps (v = eps/2).

Named sorries (every step that is a mathematical input, none checkable in chemlean):
  recursion theory (recursion theory textbook; no H16 needed), Godel 2, the real bridge,
  Hilbert basis / Noetherianity, the limit binary of kind P (leaf r1/p3, index read), Bezout,
  Q_P, Q_T, W^s inside P, Q1, Q2.

Joins by reading, checked by no program here (the .md lists them in full):
  the class C' definition and the fixed-field obstruction; that notes 15 and 16 give A2 and A3
  for the pushed Newtonian family with the start on the section (sibling s2-l3); the orbit
  ideal facts; Q_P (McGehee, Robinson, Baldoma-Fontich-Martin) and Q_T (Moeckel, GMPS):
  quoted, **not read**.
Sources: the leaves named in the .md (all read); no outside source was read.
No float run is used. Every number here is an exact Fraction or the chemlean prover.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------------------
# Part 1. The relativization construction over the class C' (A2, A3, A4). Residuals r65-r68.
# ---------------------------------------------------------------------------------------


@theorem
def the_halting_shift_stays_in_the_window():
    """t_M = kappa * m with 0 < m <= 1/2 (m = 2^-(n+1), n >= 0, so a halt at step 0 is covered).
    Then 0 < t_M <= kappa/2, so eps0 + t_M stays in the window. This only bounds the parameter; no
    H16/A1 is used."""
    kappa, m = unknown("kappa", above=0), unknown("m", above=0)
    with given(m <= 1 / 2, m > 0):
        return show(kappa * m <= kappa / 2) and show(kappa * m > 0)


@theorem
def a_halting_machine_leaves_sigma_in_the_linear_model():
    """Model of A3: v*(eps) = v0 + s (eps - eps0) with s > 0 (strict increase, least slope s).
    A halt adds t_M = t > 0, so v*(eps0 + t) > v0 and the rational start is off Sigma."""
    s, t, v0, e0 = unknown("s", above=0), unknown("t", above=0), unknown("v0"), unknown("e0")
    return show((v0 + s * ((e0 + t) - e0)) - v0 > 0)


@theorem
def a_nonhalting_machine_stays_on_sigma():
    """If M never halts then t_M = 0, eps = eps0, and v*(eps0) = v0 exactly, so the start is on
    Sigma(U_M). This is the defining property of eps0 (A2, A3)."""
    s, v0, e0 = unknown("s", above=0), unknown("v0"), unknown("e0")
    return show((v0 + s * (e0 - e0)) - v0 == 0)


@theorem
def trisection_contracts_by_at_least_two_thirds():
    """A trisection step keeps a subinterval of length at most two thirds of the old bracket, so
    the bracket length tends to 0 while every sign test at a trisection point is decidable. Plain
    bisection is not used: it would have to decide v*(mid) = v0 at each step. Each of the three
    subintervals a trisection step can keep has length at most two thirds of the old one."""
    lo = unknown("lo")
    gap = unknown("gap", above=0)
    hi = lo + gap
    a = lo + gap / 3
    c = lo + 2 * gap / 3
    return (
        show(c - lo <= (2 / 3) * gap)
        and show(hi - a <= (2 / 3) * gap)
        and show(c - a <= (2 / 3) * gap)
        and show(2 / 3 < 1)
    )


@theorem
def a_concrete_strict_increasing_speed_has_its_rational_root_found_by_trisection():
    """v*(eps) = 3 eps - 1 is strictly increasing on [0,1], v0 = 1/2, eps0 = 1/2 rational. The exact
    trisection loop below keeps lo <= eps0 <= hi and makes hi - lo <= 1/1000, with the two strict
    sign tests holding. This is the pattern of A2 + A3, run in exact Fractions."""
    lo, hi = Rat(0), Rat(1)
    for _ in range(40):
        a = lo + (hi - lo) / 3
        c = lo + 2 * (hi - lo) / 3
        if 3 * a - 1 < Rat(1, 2):
            lo = a
        if 3 * c - 1 > Rat(1, 2):
            hi = c
    return hi - lo <= Rat(1, 1000) and 3 * lo - 1 <= Rat(1, 2) and 3 * hi - 1 >= Rat(1, 2)


@theorem
def a_strictly_increasing_family_has_a_unique_member_with_membership():
    """Model of A3: v*(eps) = v0 + s (eps - eps0), s > 0. The equation v*(e) = v0 has the unique
    solution e = eps0. So among the fields eps U of the family, exactly one has the fixed rational
    start (d0, v0) on its Sigma: the member at eps0. This is the scalar core of section 3: the
    membership predicate, read on the family's parameter, is a singleton, and the barrier's
    Pi^0_1-completeness is a property of the encoding M -> U_M, not of the fields."""
    s, e, e0, v0 = unknown("s", above=0), unknown("e"), unknown("e0"), unknown("v0")
    with given(v0 + s * (e - e0) == v0, s > 0):
        return show(s * (e - e0) == 0) and show(e == e0)


@theorem
def a_halting_shift_moves_off_the_special_member():
    """Model: if the halting shift t is > 0 then eps0 + t != eps0, so the field U_M is not the
    member at eps0 and the membership predicate is false for the halting M. The halting set is
    mapped into the complement of the single member with membership."""
    t, e0 = unknown("t", above=0), unknown("e0")
    with given(t > 0):
        return show(e0 + t != e0)


@theorem
def membership_is_equality_of_a_computable_real_to_a_rational():
    """The equivalence of Lemma 3 reads: membership(U_M) iff v*(eps0 + t_M) = v0. The left side is
    the equality of a computable real (of M) to the rational v0. That predicate is Pi^0_1 (for
    all k, |p_M(k) - v0| <= 2^-k + 2^-k), and its complement is Sigma^0_1. No H16 is used; only
    A2 (v* computable) and A4. Textbook, not formalised here. Residual r66, co-r.e. half."""
    return sorry(
        "computable reals: {M : p_M equals the rational v0} is Pi^0_1; textbook, no H16 needed"
    )


@theorem
def membership_is_pi_one_complete_over_c_prime():
    """Hardness: M halts iff membership(U_M) is false (A3), so the map M -> U_M reduces the
    complement of halting (Pi^0_1-complete) to membership. With the co-r.e. half this makes
    membership Pi^0_1-complete over C' = A2 + A3 + A4. A1 is not used. Residual r66."""
    return sorry(
        "halting is Pi^0_1-complete (Post); the reduction is Lemma 1 and Lemma 3; textbook"
    )


@theorem
def a_consistent_r_e_theory_misses_a_nonhalting_member():
    """For every consistent, r.e. theory T proving the reduction (join J3), M_T (which searches for
    a T-proof of 0 = 1) never halts, and T proves 'on Sigma(U_{M_T})' only if T proves Con(T):
    second incompleteness. Residual r67."""
    return sorry("second incompleteness theorem, textbook; assumes T formalises Lemma 3 (join J3)")


@theorem
def the_real_three_body_field_lies_in_c():
    """NOT claimed, and not needed as stated. What the real problem would need to be a barrier
    instance with rational data is a rational parameter eps, which is not shown; the barrier's own
    member has a computable-real eps0, generally irrational. Residual r68, the wrong bridge."""
    return sorry("open / mis-stated: a rational parameter for the real family; same content as Z_Q")


# ---------------------------------------------------------------------------------------
# Part 2. The witness dimension window (r2-g9-t3-parabolic-witness-L5prime, residuals r97-r98).
# ---------------------------------------------------------------------------------------


@theorem
def the_witness_window_forces_n_at_least_five():
    """If some integer d satisfies 2 <= d and d + 3 <= n, then n >= 5. So a P witness (which needs
    dim V_x >= 2 and dim V_x <= n-3) forces n >= 5; for n <= 4 the window is empty (Cor. 5.1)."""
    n, d = unknown("n", above=0), unknown("d", above=0)
    with given(d >= 2, d + 3 <= n):
        return show(n >= 5)


@theorem
def the_window_is_nonempty_once_n_is_at_least_five():
    """If n >= 5 then d = 2 satisfies 2 <= d <= n-3, so the window is not empty (Cor. 5.1)."""
    n = unknown("n", above=0)
    with given(n >= 5):
        return show(n - 3 >= 2)


@theorem
def a_hypersurface_of_the_level_cannot_carry_a_witness():
    """A real algebraic hypersurface of M has dimension n-2. A P witness needs dim V0 <= n-3
    (t2 Theorem 7). The inequality n-2 <= n-3 is impossible, so no hypersurface can be the
    witness variety."""
    n = unknown("n")
    return show(n - 2 > n - 3)


@theorem
def the_witness_variety_has_codimension_at_least_two_in_the_level():
    """dim M = n-1. If dim V_x <= n-3 then codim = (n-1) - dim V_x >= (n-1) - (n-3) = 2. A
    hypersurface has codim 1, which is exactly what Theorem 7 forbids."""
    n = unknown("n")
    return show((n - 1) - (n - 3) == 2) and show((n - 1) - (n - 2) == 1)


@theorem
def the_witness_variety_is_not_a_curve():
    """The orbit of kind P is never an algebraic curve, so dim V_x >= 2 (Theorem 5). The
    arithmetic of 2 <= dim V_x entering the window: a curve has dim 1 < 2 and is excluded."""
    d = unknown("d")
    with given(d == 1):
        return show(d < 2)


@theorem
def the_candidate_null_set_has_codimension_at_least_one():
    """Theorem 6: starts of kind P with a witness lie in a countable union of algebraic sets of
    dimension at most n-3 inside the stable manifold, whose pieces have dimension n-2. The
    codimension is (n-2) - (n-3) = 1 > 0, so the set is null (the measure step itself is hand)."""
    n = unknown("n")
    return show((n - 2) - (n - 3) == 1) and show(n - 3 < n - 2)


@theorem
def the_orbit_ideal_has_a_finite_rational_basis_and_algebraic_rank_loci():
    """I(x) is generated by finitely many rational polynomials, and the sets of starts whose ideal
    has dimension at least j in degree <= D are real algebraic, invariant, defined over Q
    (Theorems 1-2). Hilbert basis theorem and Noetherianity of the Zariski topology, textbook.
    One of the seven named sorries of L5' (r97)."""
    return sorry(
        "Hilbert basis and Noetherian property of the Zariski topology; textbook, not read"
    )


@theorem
def a_kind_p_orbit_has_a_limit_binary():
    """A start of kind P has a limit binary whose relative position converges, up to o(1), to a
    Kepler ellipse of eccentricity below 1 (leaf r1, p3: index read, proof not re-audited). Used
    in Theorem 5. One of the seven named sorries of L5' (r97)."""
    return sorry("limit binary with o(1) error for kind P; leaf r1, p3, quoted; not re-audited")


@theorem
def a_curve_not_in_a_hyperplane_meets_it_in_finitely_many_points():
    """Bezout for an irreducible real algebraic curve and a hyperplane not containing it: at most
    deg points. Textbook, named. One of the seven named sorries of L5' (r97)."""
    return sorry("Bezout; textbook, not read")


@theorem
def parabolic_infinity_has_a_codimension_one_stable_set_in_the_level():
    """Q_P: every orbit of kind P eventually enters W_loc, a connected real analytic embedded
    hypersurface of M, and its forward image stays there. Quoted, not read (McGehee 1973;
    Robinson 1984; Baldoma-Fontich-Martin). One of the seven named sorries of L5' (r97)."""
    return sorry("Q_P: quoted, not read")


@theorem
def the_stable_manifold_of_parabolic_infinity_accumulates_on_itself():
    """Q_T: the stable and unstable manifolds of parabolic infinity meet transversally, and W^s has
    infinitely many pairwise disjoint sheets converging in C^1 to a disk in W_loc. Quoted, not read
    (Moeckel 2007; Guardia-Martin-Paradela-Seara 2022); known only in some regimes. One of the
    seven named sorries of L5' (r97)."""
    return sorry("Q_T: quoted, not read; known only in some mass/angular-momentum regimes")


@theorem
def the_stable_set_is_inside_kind_p():
    """The converse of Q_P: every orbit tending to parabolic infinity is of kind P. Not shown;
    used only in the Zariski-density remark (Proposition 7). One of the seven named sorries of
    L5' (r97)."""
    return sorry("W^s is contained in kind P; needs a pair floor on the tail; leaf p3 hypotheses")


@theorem
def a_rational_start_of_kind_p_exists():
    """Q1: whether kind P has any rational start in the level of all integrals. Open. The seventh
    named sorry of L5' (r97), and the same question as Z_Q non-emptiness."""
    return sorry("open: existence of a rational start of kind P (Q1)")


@theorem
def every_rational_p_start_has_dim_at_most_n_minus_three():
    """Q2: for every rational x of kind P, dim V_x <= n-3 with V_x near x inside kind P. This is
    the open half that decides 'a witness for all'. Not shown."""
    return sorry(
        "open: dim V_x <= n-3 and a relative P-neighbourhood for every rational P start (Q2)"
    )


# ---------------------------------------------------------------------------------------
# Part 3. The scalar content of the P2 equality threshold (r2-g9-t3-effective-thresholds, r99).
# The rest of r99 is a reading (the .md section 6); no vacuous theorem is claimed for it here.
# ---------------------------------------------------------------------------------------


@theorem
def the_open_equality_test_has_no_positive_threshold():
    """Scalar content of 'no finite certificate of Delta = 0 off invariant varieties' (t2 Theorem
    7, L5'): an open test |v| >= eps with eps > 0 fails inside every neighbourhood of 0. For every
    rational eps > 0 the rational v = eps/2 satisfies 0 < v < eps, so it passes the left strict
    test and fails the open equality test at the level of a positive threshold."""
    eps = unknown("eps", above=0)
    v = eps / 2
    with given(eps > 0):
        return show(v > 0) and show(v < eps)


@main
def report():
    print(
        "b4-p-parabolic-b10: window, trisection, unique-member and dimension arithmetic checked; "
        "the barrier uses no A1 (H16 constants dropped; existence stays in A2); "
        "C'-bridge and Q1/Q2 open"
    )
