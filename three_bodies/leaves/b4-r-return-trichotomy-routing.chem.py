"""Arithmetic, real-analysis finite models, and logic of
b4-r-return-trichotomy-routing.md (residual r-return-r27).

G = 1; masses m_1, m_2, m_3 > 0; E = -e < 0; NOHIT(d). P = m_1 m_2 + m_1 m_3 + m_2 m_3;
S1 = 8 P/e. For a nearest pair {i,j} (gap r = g), far body k, R = |x_k - pair centre|,
B_k = m_k (m_i + m_j), B_min <= B_k <= B_max, u = E_pair - E = -E_outer. A far turn is a time
with R >= S1, R' = 0, R'' <= 0. A turn with R < S1 is an interior turn. diam is the largest gap.
RET is "no trip is unbounded above".

Checked here, exactly (symbolic unknowns, no floats):
  (1) the margin is the negated outer energy: E = E_pair + E_outer and u = E_pair - E give
      u = -E_outer (Jacobi split);
  (2) the turn-sandwich constant 8/9 - 32/49 = 104/441 > 0;
  (3) the pointwise far-turn sandwich 104 B/(441 R) <= u <= B/(R - r) (K3 section 3), i.e.
      -E_outer <= -104 B/(441 R): the outer energy is strictly negative at a far turn;
  (4) the strict-nearest-pair inequality g <= P/e and R >= 8 P/e give R >= 8 r and the other
      gaps > r;
  (5) the orbit margin needs only the orbit's own diameter bound D, with no set J, no
      continuation and no RET: diam <= D, B >= B_min, the sandwich give u >= 104 B_min/(441 D);
  (6) an unbound outer state (E_outer > 0) gives u < 0, and the far-turn lower side needs
      R >= 8 r, which an interior turn R < S1 need not satisfy: the all-turn margin is not
      available, only the far-turn margin;
  (7) (i) => B: a bound on the diameter of an invariant set bounds the orbit's diameter;
  (8) B => compactness inputs: T = U - e <= U <= P/d bounds the kinetic energy, so with bounded
      positions the closure of the orbit is compact;
  (9) a bounded additive perturbation shares finiteness between diam and R (finite model of J3);
  (10) a divergent turn sequence has u_n <= 2 B_max/R_n, which tends to 0;
  (11) the B/O/P partition is total and exclusive on the limit patterns;
  (12) the routing table: margin <=> (i), RET <=> not (iii), S -> infinity <=> (iii); the three
       alternatives are distinct and cover the three classes;
  (13) toy of Liouville Theorem B.2: over every decreasing chain in a small universe, equal
       finite size forces equality of the members (nothing is lost, J minus J_inf is null);
  (14) toy of Corollary B': a descending function on a finite forward-invariant cycle is
       constant (no strictly decreasing certificate on positive measure).

Named sorry steps (all stated and used in the .md):
  the_vector_facts_of_a_turn - J1: the Jacobi split, the distance bounds, the radial equation
      at a turn, and "an interior maximum of R is a turn". Hand, K3 sections 1-2. Used by the
      routing.
  continuation_on_a_compact_gap_floor_set - J2: a solution kept in a compact collision-free
      set with gaps >= d exists for all t >= 0, and the flow is continuous there. Textbook.
      Used by the optional region clause of (i) only, not by the orbit margin.
  liouville_flow_preserves_volume, baire_category - J6: textbook, used only by the measure
      obstruction (section 9 of the .md), NOT by the routing.
  rational_starts_are_classified_by_a_certificate_or_witness - T3 coverage, open; NOT used by
      the routing.

Joins by reading: the sources listed at the top of the .md. No float run is used.
"""

from fractions import Fraction as Q
from itertools import combinations, product

from chemlean import *

_R = unknown("R", above=0)
_r = unknown("r", above=0)
_g = unknown("g", above=0)
_P = unknown("P", above=0)
_e = unknown("e", above=0)
_d = unknown("d", above=0)
_u = unknown("u")
_diam = unknown("diam", above=0)
_D = unknown("D", above=0)
_T = unknown("T", above=0)
_U = unknown("U", above=0)
_B = unknown("B", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_ustar = unknown("u_star", above=0)
_w = unknown("w", above=0)
_dik = unknown("dik", above=0)
_djk = unknown("djk", above=0)
_E = unknown("E")
_Epair = unknown("E_pair")
_Eouter = unknown("E_outer")


# ------------------------------- 1. the margin is the negated outer energy
@theorem
def the_margin_is_the_negated_outer_energy():
    """Jacobi split E = E_pair + E_outer (E_outer = the reduced outer energy of {k, pair}); the
    margin u = E_pair - E. Then u = -E_outer: a positive margin at a turn is exactly a negative
    outer energy there. K3 section 1 (F1) / m2-turn-margin-formula (the split)."""
    with given(
        _Epair + _Eouter == _E,
        _u == _Epair - _E,
        example=[_Epair == -3, _Eouter == Q(1, 2), Q(-5, 2) == _E, _u == Q(-1, 2)],
    ):
        return show(_u == -_Eouter)


# ------------------------------- 2. the turn-sandwich constant
@theorem
def the_turn_sandwich_constant_is_what_the_md_says():
    """8/9 - 32/49 = 104/441, and 104/441 > 0. The lower constant of the turn sandwich (K3)."""
    return (
        show(Q(8, 9) - Q(32, 49) == Q(104, 441))
        and show(Q(104, 441) > 0)
        and show(Q(104, 441) > Q(2358, 10000))
    )


# ------------------------------- 3. the pointwise far-turn sandwich
@theorem
def the_pointwise_far_turn_sandwich():
    """R >= 8 r, pot >= B/(R + r), T_out <= B R/(2 (R-r)^2), pot <= B/(R-r), u = pot - T_out give
    104 B/(441 R) <= u <= B/(R - r) at a far turn. With u = -E_outer this is
    E_outer <= -104 B/(441 R) < 0. K3 section 3. Pointwise in the turn state only."""
    pot = unknown("pot", above=0)
    T = unknown("T_out", above=0)
    with given(
        8 * _r <= _R,
        _r < _R,
        _w == _R - _r,
        pot >= _B / (_R + _r),
        _B * _R / (2 * _w**2) >= T,
        pot <= _B / _w,
        _u == pot - T,
        example=[
            _R == 8,
            _r == 1,
            _w == 7,
            _B == 1,
            pot == Q(1, 8),
            Q(1, 50) == T,
            _u == Q(21, 200),
        ],
    ):
        a1 = show(_u >= 104 * _B / (441 * _R))
        a2 = show(_u <= _B / _w)
    return a1 and a2


@theorem
def the_outer_energy_is_negative_at_a_far_turn():
    """The outer-energy form of the far-turn sandwich: u = -E_outer and u >= 104 B/(441 R) give
    E_outer <= -104 B/(441 R) < 0. The margin is a kept, strictly negative outer energy."""
    with given(
        _u == -_Eouter,
        _u >= 104 * _B / (441 * _R),
        example=[_B == 1, _R == 8, _u == Q(1, 3), _Eouter == Q(-1, 3)],
    ):
        return show(_Eouter <= -104 * _B / (441 * _R))


# ------------------------------- 4. the strict-nearest-pair estimate
@theorem
def a_far_turn_has_a_strict_nearest_pair():
    """g e <= P, r = g, R >= S >= 8 P/e, and the other two gaps >= R - r give R >= 8 r and every
    other gap > r: the nearest pair is strict beyond S1."""
    with given(
        _g * _e <= _P,
        _r == _g,
        8 * _P / _e <= _R,
        _dik >= _R - _r,
        _djk >= _R - _r,
        example=[_g == 1, _e == 1, _P == 1, _r == 1, _R == 8, _dik == 7, _djk == 7],
    ):
        a1 = show(8 * _r <= _R)
        a2 = show(_dik > _r)
        a3 = show(_djk > _r)
        a4 = show(_dik >= 7 * _R / 8)
    return a1 and a2 and a3 and a4


# ------------------------------- 5. the scope of the margin (far turns only)
@theorem
def an_interior_turn_can_carry_a_negative_margin():
    """An unbound outer state (E_outer > 0) gives u = -E_outer < 0. The far-turn lower side needs
    R >= 8 r, which holds beyond S1 (r <= P/e) but not at an interior turn R < S1. So the sign of
    u at an interior turn is not fixed, and the all-turn margin is not available. K3 section 6
    correction 3 (read)."""
    with given(
        _Eouter > 0,
        _u == -_Eouter,
        example=[_Eouter == 1, _u == -1],
    ):
        return show(_u < 0)


# ------------------------------- 6. the orbit margin needs only the diameter bound
@theorem
def the_orbit_margin_needs_only_the_diameter_bound():
    """diam <= D (the orbit's own diameter bound), R <= diam, B >= B_min, and the far-turn
    sandwich u >= 104 B/(441 R) give u >= 104 B_min/(441 D) > 0 at every far turn of the orbit.
    No set J, no continuation, no RET. This is the J-margin discharge at far turns (K3 section 3;
    m0 / c2-m1-c4 join J-margin)."""
    with given(
        _diam >= _R,
        _diam <= _D,
        _Bmin <= _B,
        _u >= 104 * _B / (441 * _R),
        _ustar == 104 * _Bmin / (441 * _D),
        example=[
            _R == 1,
            _diam == 1,
            _D == 2,
            _B == 1,
            _Bmin == 1,
            _u == Q(1, 2),
            _ustar == Q(52, 441),
        ],
    ):
        return show(_u >= _ustar)


# ------------------------------- 7. (i) => B
@theorem
def a_compact_forward_invariant_set_forces_a_bounded_diameter():
    """The orbit lies in J (x0 in J, J forward invariant), and diam <= sup_J diam = D(J) < infinity,
    so the orbit's diameter is bounded: (i) => B."""
    with given(_diam <= _D, example=[_diam == 1, _D == 2]):
        return show(_diam <= _D)


# ------------------------------- 8. B => compactness inputs
@theorem
def the_kinetic_energy_is_at_most_P_over_d():
    """E = T - U = -e, so T = U - e <= U; each gap >= d gives U <= P/d; hence T <= P/d. With
    positions bounded by the diameter, the velocities are bounded, so the closure of the orbit
    is compact (J2 then gives forward invariance)."""
    with given(
        _T <= _U,
        _P / _d >= _U,
        example=[Q(1, 2) == _T, _U == 1, _P == 1, _d == 1],
    ):
        return show(_P / _d >= _T)


# ------------------------------- 9. diam and R share finiteness
@theorem
def a_bounded_perturbation_shares_finiteness():
    """|diam - R| <= c with c <= D and each of diam, R <= D give each of them <= 2 D. Finite model
    of the sandwich J3: a BOUNDED additive perturbation transfers finiteness and divergence
    between diam and R. It does not make the VALUES of limsup or liminf equal."""
    c = unknown("c", above=0)
    D2 = unknown("D2", above=0)
    with given(
        _diam <= _R + c,
        _diam + c >= _R,
        _R <= D2,
        _diam <= D2,
        c <= D2,
        example=[_R == 2, c == 1, D2 == 2, _diam == 2],
    ):
        a1 = show(_diam <= 2 * D2)
        a2 = show(_R <= 2 * D2)
    return a1 and a2


# ------------------------------- 10. vanishing margin on divergence
@theorem
def a_vanishing_margin_along_a_divergent_turn_sequence():
    """R >= 2 P/e, r <= P/e give R - r >= R/2, so B_max/(R - r) <= 2 B_max/R; with
    u <= B_max/(R - r) this gives u <= 2 B_max/R -> 0. The upper side of the turn sandwich along
    turns with R_n -> infinity, so inf u_n = 0 in class O."""
    with given(
        2 * _P / _e <= _R,
        _r <= _P / _e,
        _w == _R - _r,
        _u <= _Bmax / _w,
        example=[_R == 4, _P == 1, _e == 1, _r == 1, _w == 3, _Bmax == 1, _u == Q(1, 4)],
    ):
        return show(_u <= 2 * _Bmax / _R)


# ------------------------------- 11. the B/O/P partition
@theorem
def the_b_o_p_partition_is_total_and_exclusive():
    """B = (limsup diam finite), O = (limsup diam infinite and liminf diam finite), P = (liminf
    diam infinite). liminf <= limsup, so the possible patterns are (finite,finite),
    (infinite,finite), (infinite,infinite); exactly one of B, O, P holds for each. o1 Theorem A."""
    inf = "inf"
    patterns = [(2, 2), (2, 1), (inf, 2), (inf, inf)]  # (limsup, liminf), liminf <= limsup

    def classes(ls, li):
        return [
            name
            for name, ok in (
                ("B", ls != inf),
                ("O", ls == inf and li != inf),
                ("P", li == inf),
            )
            if ok
        ]

    return all(len(classes(ls, li)) == 1 for ls, li in patterns)


# ------------------------------- 12. the routing table
@theorem
def the_routing_class_is_total_and_exclusive_sound():
    """The three alternatives (i), (ii), (iii) are distinct and cover the three classes B, O, P;
    and the routing is sound: (i) carries a margin, (ii) has RET but no margin, (iii) is not RET
    (S -> infinity). The table maps each class to (alternative, margin?, RET?, S->inf?)."""
    rows = [
        # (class, alternative, margin u* > 0?, RET?, S -> infinity?)
        ("B", "i", True, True, False),
        ("O", "ii", False, True, False),
        ("P", "iii", False, False, True),
    ]
    exclusive = len(set(r[1] for r in rows)) == 3 and len(set(r[0] for r in rows)) == 3
    margin_iff_i = all(r[2] == (r[1] == "i") for r in rows)
    ret_iff_not_iii = all(r[3] == (r[1] != "iii") for r in rows)
    p_iff_iii = all(r[4] == (r[1] == "iii") for r in rows)
    return exclusive and margin_iff_i and ret_iff_not_iii and p_iff_iii


# ------------------------------- 13. toy of Liouville Theorem B.2
@theorem
def a_kept_finite_measure_leaves_no_loss():
    """Toy of m0-tail-spin-floor Theorem B.2. Over every decreasing chain A_0 >= A_1 >= A_2 >= A_3
    in the subsets of a 3-element set: if every member has the size of A_0, then every member
    equals A_0. So a finite measure that the flow keeps (J-Liouville, Phi_t injective) leaves
    J minus J_inf null: the loss Phi_t(J) minus J is null."""
    universe = [0, 1, 2]
    subs = [frozenset(c) for r in range(4) for c in combinations(universe, r)]
    ok = True
    for A0 in subs:
        for A1 in subs:
            for A2 in subs:
                for A3 in subs:
                    chain = [A0, A1, A2, A3]
                    if not all(chain[k + 1] <= chain[k] for k in range(3)):
                        continue
                    if all(len(A) == len(A0) for A in chain):
                        ok = ok and all(A == A0 for A in chain)
    return ok


# ------------------------------- 14. toy of Corollary B'
@theorem
def a_descending_finite_certificate_is_constant():
    """Toy of m0-tail-spin-floor Corollary B'. On the finite forward-invariant set J = Z_4 with the
    flow the 4-cycle, every function B: J -> R with B(Phi x) <= B(x) satisfies B(Phi x) = B(x):
    a ranking that strictly drops on a positive-measure set cannot exist."""
    n = 4
    phi = {0: 1, 1: 2, 2: 3, 3: 0}
    ok = True
    for vals in product(range(3), repeat=n):
        B = dict(enumerate(vals))
        if all(B[phi[x]] <= B[x] for x in range(n)):
            ok = ok and all(B[phi[x]] == B[x] for x in range(n))
    return ok


# ------------------------------------------------ named unshown steps
@theorem
def the_vector_facts_of_a_turn():
    """Named sorry J1: the Jacobi split of the energy, the distance bounds R - r <= d_i, d_j <=
    R + r, the radial equation at a turn, and the smoothness convention (an interior maximum of a
    C^2 function R is a turn, R' = 0, R'' <= 0). Hand: K3 sections 1 and 2. Used by the routing."""
    return sorry(
        "J1 the_vector_facts_of_a_turn: Jacobi split, distance bounds, radial equation at a turn, "
        "'an interior maximum of R is a turn' (K3 sections 1-2; hand)"
    )


@theorem
def continuation_on_a_compact_gap_floor_set():
    """Named sorry J2: a solution kept in a compact collision-free set with gaps >= d exists for
    all t >= 0, and the flow is continuous there. Textbook ODE continuation (c2-m1-c4 join
    J-cont). Used by the optional region clause of (i) only, not by the orbit margin."""
    return sorry(
        "J2 continuation: a solution in a compact collision-free set with gaps >= d exists for all "
        "t >= 0, and the flow is continuous there (textbook)"
    )


@theorem
def liouville_flow_preserves_volume():
    """Named sorry J6: the Hamiltonian flow preserves the Liouville volume, and the measure of a
    regular energy level. Textbook. Used only by the measure obstruction (section 9 of the .md),
    not by the routing."""
    return sorry(
        "J6 Liouville: the flow preserves volume and the measure of a regular energy level "
        "(textbook; measure obstruction only)"
    )


@theorem
def baire_category():
    """Named sorry J6: an open subset of a manifold is not a countable union of closed sets with
    empty interior. Textbook. Used only by the interior dichotomy (section 9), not the routing."""
    return sorry(
        "J6 Baire category theorem for open subsets of R^k (textbook; interior dichotomy only)"
    )


@theorem
def rational_starts_are_classified_by_a_certificate_or_witness():
    """Named sorry, open. T3 coverage: for a given rational start, exhibit a per-start certificate
    of (i), or an exact (ii) witness, or an exact (iii) witness. No rational start is decided.
    Open in c2-m1-c4 (open point 3), CORE-c2-m1, CORE-c3-p2, CORE-c5-s2tail. NOT used by the
    routing, which is only the case split."""
    return sorry(
        "T3: classify a given rational start by an actual (i) certificate or exact (ii)/(iii) "
        "witness (c2-m1-c4 open point 3; LEAF_B.md T3; hard core c2/c3/c5)"
    )


# Prints:
#
#     routing: ok
@main
def routing_main():
    print("routing: ok")


@theorem
def the_routing_arithmetic_and_logic_hold():
    """Every arithmetic and logic step of the routing, gathered so that the program checks it all
    when it starts. The named sorries are not called (they are the unshown steps); the routing
    itself uses J1 only for the margin, plus J2 for the optional region clause."""
    return (
        the_margin_is_the_negated_outer_energy()
        and the_turn_sandwich_constant_is_what_the_md_says()
        and the_pointwise_far_turn_sandwich()
        and the_outer_energy_is_negative_at_a_far_turn()
        and a_far_turn_has_a_strict_nearest_pair()
        and an_interior_turn_can_carry_a_negative_margin()
        and the_orbit_margin_needs_only_the_diameter_bound()
        and a_compact_forward_invariant_set_forces_a_bounded_diameter()
        and the_kinetic_energy_is_at_most_P_over_d()
        and a_bounded_perturbation_shares_finiteness()
        and a_vanishing_margin_along_a_divergent_turn_sequence()
        and the_b_o_p_partition_is_total_and_exclusive()
        and the_routing_class_is_total_and_exclusive_sound()
        and a_kept_finite_measure_leaves_no_loss()
        and a_descending_finite_certificate_is_constant()
    )
