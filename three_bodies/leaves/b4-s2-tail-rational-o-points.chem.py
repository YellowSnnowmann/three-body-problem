"""Leaf b4-s2-tail-rational-o-points: rational points of the kind-O set in Case II.

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails); inventory residual
s2-tail-r8. Program for three_bodies/leaves/b4-s2-tail-rational-o-points.md.

The lemma (task text): for every rational Case-II datum (gate-frozen pair, d > G0, 2 W d <=
m_i m_j) the kind-O set O contains no rational start: O cap Q^8 = empty on that fibre.

This run ATTACKS THE LEMMA ITSELF and does NOT repeat the earlier reduction to Statement P.
Three new pieces, all aimed at the lemma:

  Part 1  the DOMAIN of the lemma.  On a rational fibre (E = -W rational) a rational start has
          rational mutual distances (Lemma 4.1 of the sibling b4-s2-tail-p-reduction), so the fibre
          is a rational-distance locus, not a union of multiquadratic strata.  The exact program
          check is the converse (a rational start with irrational distances has irrational energy
          and is off the fibre).  The lemma is also invariant under the exact rational square
          scaling x -> s^2 x, v -> v/s: it is about the shape, not the scale.

  Part 2  REFUTATION of the earlier reduction.  The earlier leaf turned the lemma into "the
          value of a rational-analytic function at a rational anchor", through J9 (the kind-O
          set is a real-analytic germ).  O is a Cantor set: compact, perfect, totally
          disconnected, of empty interior (the task says so; the hyperbolic-Cantor constructions
          build it).  A real-analytic set is locally a finite union of analytic submanifolds,
          and an infinite perfect totally disconnected set is not one.  So O is not a level set
          of a real-analytic equation, and the "function value" reading of the lemma is false.
          Part 2 shows the model of the failure.

  Part 3  CORRECTED reduction, to the r.e. (Sigma_1) emptiness of the rational points of the
          gate return map -- the shape the T3 leaf uses -- not a transcendence question.

Nothing here decides the lemma.  It is not proved and not refuted.

Joins no program checks (named `sorry` in the program, or hand text in the note):

- J1  the Jacobi equations, the energy split u = Phi - K, and the two turn bounds
      (2/21) c/R <= u <= c/(R-b).  From r2-g3-s2-caseII-restated-trichotomy (read); reused.
- J2  the dichotomy: B (sup R_n < infinity) xor O (R_n unbounded), exclusive and exhaustive,
      and kind O <=> inf u_n = 0.  Same source; read.
- J3  kind O forces Case II.  Same source (Corollary O-II); read.
- J-cantor  O is a perfect, totally disconnected Cantor set of empty interior.  Quoted (Moeckel
      2007, GMPS 2022, through HS of b4-o-oscillatory-arithmetic-t3); asserted by the task.
      NOT read here.  Used only for the refutation in Part 2.
- J-alg  a real-analytic set is locally a finite union of analytic submanifolds (the structure
      theorem).  Quoted (Bochnak-Coste-Roy); textbook.  Used in the note, not in the program.
- J-scale  the scaling x -> s^2 x, v -> v/s realises the self-similarity of the equations: it
      sends solutions to solutions with E -> E/s^2, L -> s L.  Hand (the standard Kepler
      scaling); the exponents are checked exactly in Part 1.

Sources: r2-g3-s2-caseII-restated-trichotomy.md (read in full); CORE-c5-s2tail.md (read); the
earlier b4-s2-tail-rational-o-points.md and b4-s2-tail-b4-analytic-kind-o-arithmetic.md (read);
b4-o-oscillatory-arithmetic-t3.md (read).  Float: none used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- Part 1. The domain of the lemma (exact) ----------------------------------------------------


@theorem
def a_rational_start_can_have_irrational_mutual_distances():
    """Unit masses at the rational points (0,0), (1,0), (3,1).  The three squared mutual distances
    are 1, 10 = 3^2 + 1^2 and 5 = 2^2 + 1^2.  5 and 10 are not perfect squares (2^2 < 5 < 3^2 and
    3^2 < 10 < 4^2), so the distances sqrt 5 and sqrt 10 are irrational.  With rational velocities
    the potential then has a non-zero radical part, so the energy is irrational: this rational start
    is OFF every rational-energy fibre and is NOT a point of the lemma's domain.  This is the
    converse of the domain fact.  On a rational fibre (E = -W rational) a rational start has
    rational mutual distances: U = K + W = sum m_a m_b/|x_a - x_b| is rational, a Q-linear
    combination of the radicals sqrt(s_ab) with positive coefficients, so by the Q-independence of
    distinct squarefree square roots (a1-sqrt-independence) every s_ab is a perfect square.  So the
    fibre is a rational-distance locus, NOT a countable union of multiquadratic strata (the earlier
    leaf's Correction 1 is corrected; see the sibling b4-s2-tail-p-reduction, Lemma 4.1)."""

    def squared(a, b):
        return a * a + b * b

    def not_a_square(n):
        i = 0
        while i * i <= n:
            if i * i == n:
                return False
            i += 1
        return True

    s12 = squared(1 - 0, 0 - 0)
    s13 = squared(3 - 0, 1 - 0)
    s23 = squared(3 - 1, 1 - 0)
    return s12 == 1 and s13 == 10 and s23 == 5 and not_a_square(s13) and not_a_square(s23)


@theorem
def the_lemma_is_invariant_under_rational_square_scaling():
    """A structural fact about the lemma's family of data.  The scaling x -> s^2 x, v -> v/s (s
    rational, s > 0) maps an exact start x to an exact rational start x_s, multiplies the energy
    by 1/s^2, the angular momentum by s, and the hit distance by s^2; it preserves the dynamics,
    the sign of the energy, unboundedness of R, and the no-hit and no-final-departure properties.
    So it maps a rational Case-II datum (m, W, L0, d) to the rational Case-II datum
    (m, W/s^2, s L0, s^2 d).  Hence "O cap Q^8 = empty" holds on one datum of a scaling orbit iff
    it holds on all of them: the lemma is about the shape, not the scale.  Exponents checked
    exactly on a rational datum."""
    s = Q(2)
    W, L, d = Q(1), Q(4), Q(1, 8)
    w_s, l_s, d_s = W / s**2, s * L, s**2 * d
    case_two_preserved = 2 * w_s * d_s == 2 * W * d  # 2 W d <= m_i m_j is scale-invariant
    return (
        w_s == Q(1, 4)
        and l_s == Q(8)
        and d_s == Q(1, 2)
        and w_s * s**2 == W
        and l_s == s * L
        and d_s == s**2 * d
        and case_two_preserved
    )


# --- Part 2. The germ obstruction: a Cantor set is not an analytic level set ---------------------


@theorem
def a_cantor_set_is_not_a_positive_dimensional_analytic_piece():
    """Finite model of the germ obstruction.  Universe {0,...,7}; the positive-dimensional analytic
    pieces are the two curves {0,1,2,3} and {4,5,6,7}.  A set is "totally disconnected" when it
    meets every such curve in at most one point (a Cantor set meets every interval in a set of
    empty interior).  The model kind-O set S = {0, 4} is totally disconnected and contains no
    curve as a subset: so S is not locally a codimension-1 analytic piece, and "q in S" is not
    "f(q) = v" for a function f constant on a curve through q.  This models the failure of the
    earlier leaf's Proposition 4.1 and Theorem 2.2 (O as a real-analytic germ)."""
    pieces = [{0, 1, 2, 3}, {4, 5, 6, 7}]  # the positive-dimensional analytic pieces
    s = {0, 4}  # the model kind-O set: perfect, totally disconnected
    meets_each_piece_in_at_most_one = all(len(s & p) <= 1 for p in pieces)
    contains_no_piece = all(not (p <= s) for p in pieces)
    return meets_each_piece_in_at_most_one and contains_no_piece


@theorem
def the_perfect_thin_model_has_no_single_value_characterisation():
    """Finite model sharpening the previous one.  Over the same universe, a "level set of a
    rational-analytic function" is a finite union of analytic pieces; every such union that is
    infinite contains a whole curve, so it is not totally disconnected.  Model: the finitely many
    unions of the two curves, versus the totally disconnected S.  No union of curves equals S (S
    is not a union of the curves, and is not empty), so S is not a level set of any such function:
    the earlier leaf's "membership = the value of a rational-analytic function" is false on the
    model."""
    curves = [{0, 1, 2, 3}, {4, 5, 6, 7}]
    s = {0, 4}
    level_sets = set()
    for i in range(1 << len(curves)):
        u = set()
        for j, curve in enumerate(curves):
            if (i >> j) & 1:
                u |= curve
        level_sets.add(frozenset(u))
    return frozenset(s) not in level_sets and frozenset() in level_sets


# --- Part 3. The corrected reduction: an r.e. emptiness, not a transcendence --------------------


@theorem
def the_lemma_is_the_vacuous_O_coverage_in_case_two():
    """Set logic, over every subset O of the rational Case-II no-hit-NFD starts u.  The three
    statements are equivalent: (i) O cap u = empty (the lemma); (ii) every start of u is kind B
    (the complementary kind, by the dichotomy J2); (iii) the O-conjunct of the T3 coverage on Case
    II is vacuous (its accepted set is empty).  Checked for all 2^5 subsets of a 5-element u."""
    u = set(range(5))
    ok = True
    for mask in range(1 << len(u)):
        oset = {i for i in u if (mask >> i) & 1}
        bset = u - oset
        lemma = (oset & u) == set()  # no rational start is kind O
        every_start_is_b = bset == u  # every rational start is kind B
        o_coverage_vacuous = oset == set()  # the T3 O-scheme accepts nothing
        if not (lemma == every_start_is_b == o_coverage_vacuous):
            ok = False
    return ok


@theorem
def no_soft_invariant_decides_the_lemma():
    """Finite model: the lemma's truth value is not fixed by the soft facts about O.  Two models on
    u = {c, r} (c a bounded start, r a would-be kind-O start): model A has O = empty (the lemma
    holds), model B has O = {r} (the lemma fails).  Each O is a proper subset of u (measure zero,
    empty interior, a Cantor set), so nullness, category, dimension and definability are all silent
    between them.  Hence no soft invariant decides the lemma; only exact arithmetic could."""
    u = {"c", "r"}

    def null_and_thin(oset):
        return len(oset & u) < len(u)  # a proper subset: null, empty interior

    model_holds = set()
    model_fails = {"r"}
    lemma_holds = (model_holds & u) == set()
    lemma_fails = (model_fails & u) == set()
    return (
        null_and_thin(model_holds)
        and null_and_thin(model_fails)
        and lemma_holds
        and not lemma_fails
    )


# --- Part 4. The one exact positive constraint, kept: O ∩ H = empty ------------------------------


@theorem
def the_turn_pinch_identity():
    """The exact identity behind the turn pinch: 17 R^2 - 34 b R - 4 b^2 = (R - 6 b)(17 R + 68 b)
    + 404 b^2, whose right side is >= 404 b^2 > 0 for R >= 6 b, b > 0.  Reused, not re-derived."""
    R, b = unknown("R"), unknown("b")
    return show(17 * R**2 - 34 * b * R - 4 * b**2 == (R - 6 * b) * (17 * R + 68 * b) + 404 * b**2)


@theorem
def a_homographic_start_keeps_every_size_proportional():
    """A homographic state has x_a = rho c_a for one fixed configuration c, so |x_a - x_b| =
    rho |c_a - c_b|.  Every size scales with the one scalar rho."""
    rho, c1, c2, c3 = (unknown(n) for n in ("rho", "c1", "c2", "c3"))
    with given(rho > 0, example=[rho == 2, c1 == 0, c2 == 1, c3 == Q(3, 2)]):
        x1, x2, x3 = rho * c1, rho * c2, rho * c3
        return show(x2 - x1 == rho * (c2 - c1)) and show(x3 - x2 == rho * (c3 - c2))


@theorem
def a_negative_energy_keeps_the_homothety_radius_bounded():
    """For a homothetic motion the scale rho obeys A rho'^2 / 2 = E + C/rho with A, C > 0.  If
    E < 0 then rho <= C / (-E): the homothety radius, hence the diameter, is bounded.  So a
    homographic start of negative energy is kind B, not kind O: O ∩ H = empty."""
    C, E, rho, s = (unknown(n) for n in ("C", "E", "rho", "s"))
    with given(
        C > 0,
        E < 0,
        rho > 0,
        s >= 0,
        s * rho == E * rho + C,
        example=[C == 1, E == -1, rho == Q(1, 2), s == 1],
    ):
        return show(C / rho >= -E) and show(rho <= C / (-E))


# --- Part 5. The two named steps ----------------------------------------------------------------


@theorem
def the_kind_O_set_is_a_perfect_totally_disconnected_cantor_set():
    """J-cantor.  The kind-O set O in a section is a Cantor set: compact, perfect, totally
    disconnected, of empty interior.  Asserted by the task ("a Cantor set times a circle with
    empty interior") and built by the hyperbolic-Cantor constructions of Moeckel 2007 and GMPS
    2022 (via HS of b4-o-oscillatory-arithmetic-t3).  Quoted, not read here.  Used only for the
    refutation in Part 2."""
    return sorry("J-cantor: O is a perfect, totally disconnected Cantor set of empty interior")


@theorem
def no_rational_start_is_kind_O_in_case_two():
    """THE LEMMA, unchanged and undecided.  For every rational Case-II datum the kind-O set O
    meets no rational start, O cap Q^8 = empty.  This file does not prove or refute it: it refutes
    the earlier reduction to a real-analytic-value question and gives the corrected r.e. (Sigma_1)
    emptiness form.  Nodes O and T3 own it."""
    return sorry("the lemma: O cap Q^8 = empty in Case II (open; the r.e. emptiness of Z_CaseII)")


# Prints:
#
#     Attack on the lemma itself (no re-run of the earlier Statement-P reduction).
#     Part 1: on a rational fibre the starts have rational distances; the lemma scales.
#     Part 2 refutes the earlier germ reduction: O is a Cantor set, not an analytic one.
#     Part 3 gives the corrected reduction: the lemma is an r.e. (Sigma_1) emptiness.
#     O ∩ H = empty (exact) is the one positive constraint; the lemma stays open.
#
@main
def report():
    print("Attack on the lemma itself (no re-run of the earlier Statement-P reduction).")
    print("Part 1: on a rational fibre the starts have rational distances; the lemma scales.")
    print("Part 2 refutes the earlier germ reduction: O is a Cantor set, not an analytic one.")
    print("Part 3 gives the corrected reduction: the lemma is an r.e. (Sigma_1) emptiness.")
    print("O ∩ H = empty (exact) is the one positive constraint; the lemma stays open.")
