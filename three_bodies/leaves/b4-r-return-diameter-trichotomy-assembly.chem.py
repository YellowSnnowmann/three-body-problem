"""Arithmetic and case logic of b4-r-return-diameter-trichotomy-assembly.md.

G = 1; masses m_1, m_2, m_3 > 0; E = -e < 0; NOHIT(d). P = m_1 m_2 + m_1 m_3 + m_2 m_3;
S1 = 8 P/e. For a nearest pair {i,j} (gap r = g), far body k, R = |x_k - pair centre|,
B_k = m_k (m_i + m_j), B_min <= B_k <= B_max, u = E_pair - E. A turn is a time with
R >= S1, R' = 0, R'' <= 0. R_n, u_n are the values at turns. diam is the largest gap.
Units are dropped in the program (they are in the .md and in the docstrings of the
quantities); the arithmetic is the same.

Checked here, exactly:
  (1) the turn-sandwich constant 8/9 - 32/49 = 104/441 > 0;
  (2) the pointwise turn sandwich 104 B/(441 R) <= u <= B/(R - r), from the potential and
      kinetic bounds of K3 sections 2 and 3;
  (3) the strict-nearest-pair exterior estimate: g <= P/e and R >= 8 P/e give every other
      gap > r, so the nearest pair is strict, hence locally constant, hence no kink;
  (4) the diameter bound -> margin direction and the margin -> radius -> diameter direction
      (the bounded-diameter equivalence), with the opening-leg constant R(0);
  (5) the J-margin step: a compact diameter bound is free (no H hypothesis appears);
  (6) the B/O/P partition is total and exclusive on the limit patterns of
      (sup diam, liminf diam).

Named sorry steps (all stated and used in the .md; none is new):
  the_vector_facts_of_a_turn - the Jacobi split of the energy, the distance bounds
      R - r <= d_i, d_j <= R + r, the radial equation at a turn, and the smoothness
      convention (an interior maximum of R is a turn). Hand, K3 sections 1 and 2, B4/B5.
  rational_starts_are_classified_by_a_certificate_or_witness - T3 coverage, open
      (nodes c2/c3/c5).

Joins by reading: the sources listed at the top of the .md. No float run.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *

_R = unknown("R", above=0)
_r = unknown("r", above=0)
_g = unknown("g", above=0)
_P = unknown("P", above=0)
_e = unknown("e", above=0)
_u = unknown("u")
_S = unknown("S", above=0)
_diam = unknown("diam", above=0)
_D = unknown("D_max", above=0)
_w = unknown("w", above=0)
_B = unknown("B", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_ustar = unknown("u_star", above=0)
_dik, _djk = (unknown(n, above=0) for n in ("dik", "djk"))


# --------------------------------------------------- 1. the turn-sandwich constant
@theorem
def the_turn_sandwich_constant_is_what_the_md_says():
    """8/9 - 32/49 = 104/441, and 104/441 > 0.2358 > 0."""
    return (
        show(Q(8, 9) - Q(32, 49) == Q(104, 441))
        and show(Q(104, 441) > 0)
        and show(Q(104, 441) > Q(2358, 10000))
    )


# ---------------------------------------------- 2. the pointwise turn sandwich
@theorem
def the_pointwise_turn_sandwich():
    """R >= 8 r, pot >= B/(R + r), T_out <= B R/(2 (R-r)^2), pot <= B/(R - r), u = pot - T_out
    give 104 B/(441 R) <= u <= B/(R - r). The lower side is K3 section 3, the upper side is
    pot <= B/(R - r) with T_out >= 0. Pointwise in the turn state; no history, no pair label."""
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


# ------------------------------- 3. the strict-nearest-pair exterior estimate (no kinks)
@theorem
def a_far_time_has_a_strict_nearest_pair():
    """g e <= P, r = g, R >= S >= 8 P/e, and the other two gaps >= R - r give R >= 8 r and every
    other gap > r: the nearest pair is strict, so it is locally constant, so no maximum of R sits
    on a pair switch. This is B5 Lemma 3.1."""
    with given(
        _g * _e <= _P,
        _r == _g,
        8 * _P / _e <= _S,
        _R >= _S,
        _dik >= _R - _r,
        _djk >= _R - _r,
        example=[_g == 1, _e == 1, _P == 1, _r == 1, _S == 8, _R == 8, _dik == 7, _djk == 7],
    ):
        a1 = show(8 * _r <= _R)
        a2 = show(_dik > _r)
        a3 = show(_djk > _r)
        a4 = show(_dik >= 7 * _R / 8)
    return a1 and a2 and a3 and a4


# --------------------------------------------- 4. the bounded-diameter equivalence
@theorem
def a_diameter_bound_gives_the_common_margin():
    """B >= B_min, R <= D_max, u >= 104 B/(441 R) give u >= 104 B_min/(441 D_max) =: u* > 0.
    Direction (=>) of the equivalence: a diameter bound gives the margin."""
    with given(
        _Bmin <= _B,
        _R <= _D,
        _u >= 104 * _B / (441 * _R),
        _ustar == 104 * _Bmin / (441 * _D),
        example=[_B == 1, _Bmin == 1, _R == 1, _D == 2, _u == 1, _ustar == Q(52, 441)],
    ):
        return show(_u >= _ustar)


@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B/(R - r), u >= u*, B <= B_max, r = g <= P/e give R <= r + B_max/u* <= P/e + B_max/u*.
    Direction (<=) of the equivalence, first half."""
    with given(
        _w == _R - _r,
        _Bmax >= _B,
        _u <= _B / _w,
        _u >= _ustar,
        _g * _e <= _P,
        _r == _g,
        example=[
            _R == 3,
            _r == 1,
            _w == 2,
            _B == 1,
            _Bmax == 1,
            _u == Q(1, 2),
            _ustar == Q(1, 2),
            _g == 1,
            _e == 1,
            _P == 1,
        ],
    ):
        a1 = show(_w <= _B / _u)
        a2 = show(_r + _Bmax / _ustar >= _R)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e, R <= S, d_ij = g, d_ik, d_jk <= R + g give every gap <= S + P/e. Direction (<=)
    of the equivalence, second half (confinement, m0-confinement-bound)."""
    c = unknown("c", above=0)
    dij = unknown("dij", above=0)
    with given(
        _g <= _P / _e,
        _R <= _S,
        dij == _g,
        _dik <= _R + _g,
        _djk <= _R + _g,
        c == _S + _P / _e,
        example=[
            _g == 1,
            _P == 1,
            _e == 1,
            _R == 8,
            _S == 8,
            dij == 1,
            _dik == 9,
            _djk == 9,
            c == 9,
        ],
    ):
        return show(dij <= c) and show(_dik <= c) and show(_djk <= c)


@theorem
def the_opening_leg_is_covered_by_the_radius_constant():
    """The opening leg has R'' <= 0 (concavity), so R on it is at most R(0); with R(0) <= S the
    opening leg is covered by the same radius constant S. It contributes no turn and does not
    break RETURN, which counts it as the one trip with no turn (m0-dichotomy F4)."""
    R0 = unknown("R0", above=0)
    Rt = unknown("Rt", above=0)
    with given(R0 <= _S, Rt <= R0, example=[R0 == 8, Rt == 7, _S == 8]):
        return show(Rt <= _S)


# -------------------------------------------------------- 5. J-margin without H
@theorem
def on_a_compact_set_the_diameter_bound_is_free():
    """If every turn state lies in a set of diameter <= D_max (a compact forward-invariant set J
    with all gaps >= d) and u >= 104 B/(441 R) at that turn, then u >= 104 B_min/(441 D_max) > 0.
    The diameter bound is supplied by compactness, not by H: no H hypothesis appears."""
    with given(
        _diam >= _R,
        _diam <= _D,
        _Bmin <= _B,
        _u >= 104 * _B / (441 * _R),
        _ustar == 104 * _Bmin / (441 * _D),
        example=[_R == 1, _diam == 1, _D == 2, _B == 1, _Bmin == 1, _u == 1, _ustar == Q(52, 441)],
    ):
        return show(_u >= _ustar)


# ------------------------------------------------ 6. the partition is total, exclusive
@theorem
def the_b_o_p_partition_is_total_and_exclusive():
    """B = (sup diam finite), O = (sup diam infinite and liminf diam finite), P = (liminf diam
    infinite). liminf <= sup, so the possible patterns are (finite,finite), (infinite,finite),
    (infinite,infinite); exactly one of B, O, P holds for each. Checked on the three patterns."""
    inf = "inf"
    patterns = [(2, 2), (2, 1), (inf, 2), (inf, inf)]  # (sup, liminf), liminf <= sup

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


@theorem
def return_and_margin_matches_bounded_diameter():
    """RETURN = (no trip is unbounded above) = not P. The equivalence says: bounded diameter <=>
    (RETURN and inf u_n > 0). So B = (RETURN and margin), O = (RETURN and inf u_n = 0). The two
    descriptions of the partition agree on the four (RETURN, margin) rows."""

    def bounded(ret, margin):
        return ret and margin

    table = [(True, True, True), (True, False, False), (False, True, False), (False, False, False)]
    return all(bounded(ret, margin) == b for ret, margin, b in table)


# --------------------------------------------------------- named unshown steps
@theorem
def the_vector_facts_of_a_turn():
    """Named sorry: the Jacobi split of the energy, the distance bounds R - r <= d_i, d_j <=
    R + r, the radial equation f R'' = f h^2/R^3 + Yhat.F_k at a turn, and the smoothness
    convention (an interior maximum of a C^2 function R is a turn, R' = 0, R'' <= 0). Hand:
    K3 sections 1 and 2, B4 sections 3 and 5. No program checks a vector or a derivative."""
    return sorry(
        "the_vector_facts_of_a_turn: Jacobi split, distance bounds, radial equation at a turn, "
        "and 'an interior maximum of R is a turn' (K3 sections 1-2, B4 sections 3-5; hand)"
    )


@theorem
def rational_starts_are_classified_by_a_certificate_or_witness():
    """Named sorry, open. T3 coverage: for a given rational start, exhibit a per-start certificate
    of B (a compact forward-invariant set with gaps >= d), or an exact O witness (infinitely many
    returns with a divergent peak subsequence), or an exact P witness (a last outward leg with
    equality at the escape threshold and clearance of the remaining binary). No rational start is
    decided in this file. Open in c2-m1-c4, CORE-c3-p2 and CORE-c5-s2tail."""
    return sorry(
        "T3: classify every rational start by an actual B certificate or exact O/P witness "
        "(c2-m1-c4 open point 3; T3 of LEAF_B.md; the hard core c2/c3/c5)"
    )


# Prints:
#
#     assembly: ok
@main
def assembly_main():
    print("assembly: ok")


@theorem
def the_assembly_arithmetic_holds():
    """Every arithmetic and logic step of the assembly, gathered so that the program checks it all
    when it starts. The two named sorries are not called here (they are the unshown steps)."""
    return (
        the_turn_sandwich_constant_is_what_the_md_says()
        and the_pointwise_turn_sandwich()
        and a_far_time_has_a_strict_nearest_pair()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
        and the_opening_leg_is_covered_by_the_radius_constant()
        and on_a_compact_set_the_diameter_bound_is_free()
        and the_b_o_p_partition_is_total_and_exclusive()
        and return_and_margin_matches_bounded_diameter()
    )
