"""b4-a-admission-effective-gmps-rational-membership: the program for the .md of the same stem.

Node A (admission), inventory residual IDs a-admission-r16 (GMPS membership) and
a-admission-r20 (Sigma_2 hardness). Strategy: exact non-open invariants, and explicit
rational starts decided by arithmetic rather than robust open boxes.

What this program checks, and what it does not.

Checked here, by exact rational arithmetic over the 195 repository starts drawn by
`any_start_map.draw("litmas", n)`: planarity (rank 2 or 3 of the six place-and-velocity
vectors), the equal-mass pairs, and (only through the count of a5, cited) the energy
sign. Also checked: the symbolic lemmas of real arithmetic (the margin dichotomy, the
N3 = 0 locus, the monotonicity of the GMPS regime test, its non-decidability for an
unknown Theta*, the ring modulation having at most one root in L0, and the rank
exclusion).

NOT checked here. Every step that reads GMPS is a named sorry below. The GMPS paper is
Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. Read status is in the .md; the
proofs of sections 5, 7 and 9 to 12 were read in part (5.1, 5.2, Thm 5.2, Thm 5.4,
Lemma 11.1, 7.1, 9.2, 12.1) and the rest only through their statements. The four joins
U (uniform pair control), LS (symbol size), J5 (computable conjugacy), and the
second-order equal-mass splitting are NOT discharged. No float is used.
"""

import csv
import sys
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402

# --------------------------------------------------------------------------------------------------
# 0. Exact facts about the 195 repository starts (rest on nothing beyond the drawn fractions).
# --------------------------------------------------------------------------------------------------


def _numbers():
    with (HERE / "data" / "any_start_longer.csv").open(newline="") as file:
        return sorted(int(r["number"]) for r in csv.DictReader(file))


def start(n):
    """Masses, places, velocities in the centre-of-mass frame, padded to three directions."""
    drawn = any_start_map.draw("litmas", n)
    m = [row[0] for row in drawn]
    x = [list(row[1]) + [Q(0)] * (3 - len(row[1])) for row in drawn]
    v = [list(row[2]) + [Q(0)] * (3 - len(row[2])) for row in drawn]
    M = sum(m)
    xc = [sum(m[b] * x[b][c] for b in range(3)) / M for c in range(3)]
    vc = [sum(m[b] * v[b][c] for b in range(3)) / M for c in range(3)]
    x = [[a - b for a, b in zip(p, xc, strict=True)] for p in x]
    v = [[a - b for a, b in zip(p, vc, strict=True)] for p in v]
    return m, x, v


def rank(vectors):
    rows, r = [list(t) for t in vectors], 0
    for c in range(3):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def equal_pairs(m):
    """The pairs {i, j} whose two masses are equal, as a tuple of sorted index pairs."""
    return tuple((i, j) for i in range(3) for j in range(i + 1, 3) if m[i] == m[j])


NUMBERS = _numbers()
RANKS = {n: rank(start(n)[1] + start(n)[2]) for n in NUMBERS}
PAIRS = {n: equal_pairs(start(n)[0]) for n in NUMBERS}

PLANAR = [n for n in NUMBERS if RANKS[n] == 2]
SPATIAL = [n for n in NUMBERS if RANKS[n] == 3]
EQUAL_ONE = [n for n in NUMBERS if len(PAIRS[n]) == 1]
EQUAL_MORE = [n for n in NUMBERS if len(PAIRS[n]) >= 2]

# 30 planar starts, 165 spatial; the rest are outside the planar GMPS theorem by rank.
assert len(NUMBERS) == 195
assert len(PLANAR) == 30
assert len(SPATIAL) == 165
assert all(RANKS[n] in (2, 3) for n in NUMBERS)

# Exactly 15 starts carry one equal pair; none carries two or three. So every start has at
# least two unequal pairs; only the single equal pair is outside GMPS for m0 != m1.
assert len(EQUAL_ONE) == 15
assert EQUAL_MORE == []
assert EQUAL_ONE == [
    317,
    341,
    431,
    497,
    626,
    805,
    829,
    906,
    1146,
    1211,
    1558,
    1664,
    1749,
    1783,
    1917,
]

# The fifteen planar starts whose float far body keeps an unequal pair, and the three of the
# fifteen that hold an equal pair (a5, J-tab). Data from a5, restated here, not re-derived.
PLANAR_UNEQUAL_KEPT = [
    98,
    192,
    262,
    317,
    726,
    979,
    1098,
    1101,
    1185,
    1394,
    1743,
    1772,
    1777,
    1783,
    1916,
]
assert all(n in PLANAR for n in PLANAR_UNEQUAL_KEPT)


# --------------------------------------------------------------------------------------------------
# 1. Symbolic lemmas of real arithmetic.
# --------------------------------------------------------------------------------------------------


@theorem
def margin_floor_iff_radius_bound():
    """At a turn, R*u <= B (a1: 275/686 B <= u R <= 345/343 B). A common floor u >= m > 0 forces
    R <= B/m at every turn, so a floor on all turns is the same as a bound on all turn radii."""
    R, u, B, m = (unknown(name) for name in ("R", "u", "B", "m"))
    with given(R > 0, B > 0, m > 0, u >= m, R * u <= B):
        return show(R * m <= R * u) and show(R * m <= B)


@theorem
def no_uniform_margin_when_radii_are_unbounded():
    """If the turn radii are unbounded and R_n u_n <= B, then liminf u_n = 0: no common floor m > 0
    exists. So a bounded-radius certificate is exactly a margin (positive direction of M1)."""
    R, u, B, m, N = (unknown(name) for name in ("R", "u", "B", "m", "N"))
    with given(R > 0, m > 0, N > 0, R >= N, R * u <= B, N * m > B):
        return show(R * m >= N * m) and show(N * m > R * u) and show(R * u < R * m) and show(u < m)


@theorem
def n3_is_zero_at_equal_masses():
    """N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5) (GMPS (35)). It is zero at m0 = m1."""
    m0, m1, m2 = (unknown(name) for name in ("m0", "m1", "m2"))
    with given(m0 > 0, m1 > 0, m2 > 0, m0 == m1):
        return show(m2**6 * (m0 + m1) ** 7 * (m1 - m0) == 0)


@theorem
def n3_is_positive_when_m1_exceeds_m0():
    """N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5) > 0 when m1 > m0 > 0 (the denominator is
    positive), so N3 != 0. The other order is the next theorem; together they cover m0 != m1."""
    m0, m1, m2 = (unknown(name) for name in ("m0", "m1", "m2"))
    with given(m0 > 0, m1 > 0, m2 > 0, m1 > m0):
        return (
            show(m2**6 > 0)
            and show(m0 + m1 > 0)
            and show((m0 + m1) ** 7 > 0)
            and show(m1 - m0 > 0)
            and show(m2**6 * (m0 + m1) ** 7 * (m1 - m0) > 0)
        )


@theorem
def n3_is_negative_when_m0_exceeds_m1():
    """N3 < 0 when m0 > m1 > 0, so again N3 != 0."""
    m0, m1, m2 = (unknown(name) for name in ("m0", "m1", "m2"))
    with given(m0 > 0, m1 > 0, m2 > 0, m0 > m1):
        return (
            show(m2**6 > 0)
            and show(m0 + m1 > 0)
            and show((m0 + m1) ** 7 > 0)
            and show(m1 - m0 < 0)
            and show(m2**6 * (m0 + m1) ** 7 * (m1 - m0) < 0)
        )


@theorem
def gmps_regime_test_is_monotone_in_theta_star():
    """The necessary condition for a start of conserved size T = L0*TE to lie on an X built at
    (L0, Theta) is T >= Theta*(L0). A larger Theta* can only remove starts."""
    T, a, b = (unknown(name) for name in ("T", "a", "b"))
    with given(a <= b, b <= T):
        return show(a <= T)


@theorem
def gmps_regime_test_decides_no_start_without_theta_star():
    """For a start of size T the set of thresholds it survives is (-inf, T]. If Theta* is any
    real, a start is excluded by the test only when Theta* > T, and no start is excluded for
    Theta* = 1. So the test decides a start only once Theta* is a known number. T is the running
    value L0*TE; the statement holds for every start."""
    T, star, small = (unknown(name) for name in ("T", "star", "small"))
    with given(T > 0, small <= T, star > T):
        return show(small <= T) and show(star > T)


@theorem
def equal_mass_ring_modulation_has_at_most_one_root():
    """b4 section 7.5: the Theta^-3 ring modulation is eps = Theta^-3 L0^3 (p/nu + q nu L0)(1+o(1))
    with p != 0. Written as a real function of x = nu^2 L0, its leading part is c*(p + q x), which
    is zero at most once. So for a fixed mass triple the ring modulation is nonzero for all but at
    most one L0 in [1/2, 2]."""
    p, q, x, y = (unknown(name) for name in ("p", "q", "x", "y"))
    with given(p != 0, p + q * x == 0, p + q * y == 0):
        return show(q * x == -p) and show(q * y == -p) and show(q * (x - y) == 0)


@theorem
def spatial_start_is_outside_the_planar_theorem():
    """GMPS Thm 1.4 is a theorem of the planar problem. A start whose six vectors span three
    dimensions is not planar, so no orbit through it lies on an X of the planar theorem."""
    r = unknown(name="r")
    with given(r == 3):
        return show(r != 2)


# --------------------------------------------------------------------------------------------------
# 2. What is not shown: each GMPS read-step is a named sorry.
# --------------------------------------------------------------------------------------------------


@theorem
def gmps_theorem_1_4_statement():
    """GMPS Thm 1.4 (statement read; proofs of sections 5,7,9-12 read in part): for m0 != m1,
    L0 in [1/2,2], Theta >= Theta*, the Poincare map P^M has an invariant set X, homeomorphic to
    N^Z x T, on which P^M is conjugate to (w, th) -> (sigma w, th + f(w))."""
    return sorry("gmps-theorem-1-4: arXiv:2207.14351 v1, statement read; proof not read in full")


@theorem
def gmps_uniform_control_U():
    """Join U / J-G / c5-s2tail-A1. On every orbit of X, for all t: c1 L0^2 <= |q0-q1| <= c2 L0^2
    and |Q| >= 2 |q0-q1| (the pair is nearest and its size is pinned). Section 5.2 (Thm 5.4,
    Lemma 11.1) gives the local V_rho x W x T control with constants C, Ctilde_i; the passage to
    all of X and uniformity in the symbol is not shown. Not read as a uniform statement."""
    return sorry("U: GMPS uniformity on X in time and symbol; sections 5.2/11 read, not assembled")


@theorem
def gmps_symbol_size_LS():
    """Join LS / J-sym / gmps_symbol_size. Bounded symbols give bounded turn radii; symbols tending
    to infinity give turn radii tending to infinity. The lambda-lemma time t1 - t0 ~ q^{-3/2}
    (Thm 5.4(1)) is the source, but no increasing r_-, r_+ : N -> (0, inf) is printed."""
    return sorry("LS: GMPS symbol-to-radius functions r_-, r_+; not printed, not derived here")


@theorem
def computable_conjugacy_J5():
    """J5, a new hypothesis, not in GMPS. The forward map h(w, th) = x must be computable on
    computable arguments: nested rational boxes B_u with diam B_u <= g(|u|, max symbol) and
    g(n, n+1) -> 0. The strong form (diam <= C 2^-|u|, C symbol-free) is false for unbounded
    symbols. Needs explicit constants from the GMPS proof. Not discharged."""
    return sorry("J5: computable forward conjugacy; new hypothesis, needs effective GMPS")


@theorem
def gmps_no_effective_theta_star():
    """No numeric Theta* is extracted. The first non-effective constant on the chain is the family
    C(i, j) of Prop 4.2 ('for some constants C(i, j) independent of Theta'), which bounds the
    remainders R0, R1. After it, Ctilde_i of Thm 5.4 depend on the compact set K and on a. An
    effective version must make R0, R1, R_ge and these Ctilde_i explicit. Not done here."""
    return sorry("no-effective-Theta-star: Remainder constants C(i,j) unnamed; sections 5,7,10-12")


@theorem
def equal_mass_second_order_splitting():
    """For m0 = m1 the isolating block needs a second-order splitting estimate: the linear-in-z
    first harmonic to o(Theta^{-3/2}) e^{-a} and the power-law linear part to o(Theta^{-6})
    (b4 H6b), plus H6c (the Theta^{-3} ring modulation is not identically zero in L0; proved
    symbolically above for its leading part). GMPS do not give H6b. Not shown."""
    return sorry("H6b: second-order splitting at m0 = m1; not in GMPS, not derived here")


@theorem
def rational_start_membership_is_not_decided():
    """No procedure decides 'x in X', 'x in W^s(X)', or the complement, for an exact rational
    start, from the published GMPS theorems: X is given by existence only, Theta* is unknown, and
    the conjugacy is not shown computable. Nothing here puts a rational start in X or in W^s(X),
    and nothing puts one outside cl(X) with a non-open certificate. The relevant rational class
    proved empty is the class of repo starts shown in X, which is empty."""
    return sorry("rational-membership: no decision procedure from published GMPS; open both ways")


@theorem
def sigma2_hardness_does_not_reach_rational_starts():
    """The c3 reduction builds starts x_e = h(w^e, 0) that are computable, in X, and not rational
    (non-periodic symbol sequence). Hardness on computable starts is therefore silent about
    rational starts: it is not an impossibility proof for a rational decision procedure."""
    return sorry("sigma2-vs-rational: c3 reduction produces non-rational points; carries over")


@theorem
def b4_a_admission_effective_gmps_rational_membership():
    """The lemma, assembled. Proved here: the start facts and the five symbolic lemmas. The six
    GMPS read-steps are the named sorries above; the lemma is reduced, not closed."""
    return (
        margin_floor_iff_radius_bound()
        and no_uniform_margin_when_radii_are_unbounded()
        and n3_is_zero_at_equal_masses()
        and n3_is_positive_when_m1_exceeds_m0()
        and n3_is_negative_when_m0_exceeds_m1()
        and gmps_regime_test_is_monotone_in_theta_star()
        and gmps_regime_test_decides_no_start_without_theta_star()
        and equal_mass_ring_modulation_has_at_most_one_root()
        and gmps_theorem_1_4_statement()
        and gmps_uniform_control_U()
        and gmps_symbol_size_LS()
        and computable_conjugacy_J5()
        and gmps_no_effective_theta_star()
        and equal_mass_second_order_splitting()
        and rational_start_membership_is_not_decided()
        and sigma2_hardness_does_not_reach_rational_starts()
    )


# Prints:
#
#     195 starts: 30 planar, 165 spatial; 15 with one equal pair, 0 with more.
#     not finished (8 assertions, 18 theorems; resting 9 on sorry, 10 on assumptions)
#
@main
def run():
    print(
        f"{len(NUMBERS)} starts: {len(PLANAR)} planar, {len(SPATIAL)} spatial; "
        f"{len(EQUAL_ONE)} with one equal pair, {len(EQUAL_MORE)} with more."
    )
