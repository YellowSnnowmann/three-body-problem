"""b4-m1-margin-negative-01-rational-gmps: the program for the .md of the same stem.

Node M1 outside H. Inventory residual **m1-margin-r42** ("rational GMPS membership"),
group m1-margin (B-NONH-AUDIT.md section 6, r40-r49). Serves hard cores c1
(CORE-c1-drift.md) and c2 (CORE-c2-m1.md).

The question. Does X, cl(X) or W^s(X) -- the GMPS hyperbolic invariant set of
Guardia-Martin-Paradela-Seara (arXiv:2207.14351), its closure, and its stable set --
contain an exact rational point of the repository's start space? Give a terminating
exact verdict for each of the 195 repository starts, and settle the general question.

What this program checks, by exact rational arithmetic over the 195 starts drawn by
`any_start_map.draw("litmas", n)`:

  * the rank of the six centred place-and-velocity vectors (2 = planar, 3 = spatial);
  * the squared total angular momentum of each start (a rational number);
  * the counts: 195 words, 30 planar, 165 spatial, and no start with zero angular
    momentum.

What this program checks symbolically (real arithmetic, for every value of the
unknowns): the two directions of the turn-margin radius dichotomy, the monotonicity of
the GMPS regime test, the reduction of the GMPS size test to the single number 2*TE,
and the shape of the regime boundary.

What this program does NOT check. Every step that reads GMPS is a named `sorry` below.
The GMPS paper is Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1 (arXiv text,
via pdftotext); read status is in the `.md`. The four joins U (uniform pair control),
LS (symbol size), J5 (computable conjugacy) and the non-effective Theta* are not
discharged. The general rational-membership question is open in both directions and is
carried as two named `sorry`s. No float decides anything; the start facts are exact
rational arithmetic and the symbolic lemmas hold for every case.
"""

import csv
import sys
from fractions import Fraction as Q
from pathlib import Path

from chemlean import *

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402

# ==================================================================================================
# 0. Exact facts about the 195 repository starts. These rest on nothing but the drawn fractions.
# ==================================================================================================


def _numbers():
    with (HERE / "data" / "any_start_longer.csv").open(newline="") as file:
        return sorted(int(r["number"]) for r in csv.DictReader(file))


def start(n):
    """Masses, centred places, centred velocities, padded to three directions, exact."""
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
    """Exact rank over Q of a list of 3-vectors (Gaussian elimination)."""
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


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def theta_squared(n):
    """|sum_i m_i x_i x v_i|^2, a rational number (positions and velocities are rational)."""
    m, x, v = start(n)
    L = [sum(m[i] * cross(x[i], v[i])[k] for i in range(3)) for k in range(3)]
    return sum(c * c for c in L)


NUMBERS = _numbers()
RANKS = {n: rank(start(n)[1] + start(n)[2]) for n in NUMBERS}
THETA2 = {n: theta_squared(n) for n in NUMBERS}

PLANAR = [n for n in NUMBERS if RANKS[n] == 2]
SPATIAL = [n for n in NUMBERS if RANKS[n] == 3]
ZERO_ANGULAR_MOMENTUM = [n for n in NUMBERS if THETA2[n] == 0]

assert len(NUMBERS) == 195
assert len(PLANAR) == 30
assert len(SPATIAL) == 165
assert all(RANKS[n] in (2, 3) for n in NUMBERS)
# A start with zero total angular momentum cannot lie on an X built at angular momentum
# Theta >= Theta* > 0, for any Theta* > 0. There is no such start among the 195.
assert ZERO_ANGULAR_MOMENTUM == []
assert all(THETA2[n] > 0 for n in NUMBERS)


# ==================================================================================================
# 1. Real-arithmetic lemmas: the per-point dichotomy, and the shape of the GMPS regime test.
# ==================================================================================================


@theorem
def bounded_turn_radii_give_a_common_margin():
    """At a turn R*u is between two positive constants (R-sandwich: c*B <= R*u <= C*B, c = 275/686,
    C = 345/343, B = G m_k M_p). If every turn radius is at most Rmax, then u >= c*B/Rmax > 0: a
    bounded turn-radius orbit has one margin common to every turn."""
    R, u, B, c, Rmax = (unknown(name) for name in ("R", "u", "B", "c", "Rmax"))
    with given(c > 0, B > 0, R > 0, Rmax > 0, Rmax >= R, c * B <= u * R):
        return show(u >= c * B / Rmax) and show(c * B / Rmax > 0)


@theorem
def unbounded_turn_radii_defeat_every_margin():
    """If R*u <= C*B at a turn and R >= N, then u <= C*B/N. For any proposed margin m > 0, a turn
    with N > C*B/m has u < m. So an orbit with sup_n R_n = infinity has no common positive margin:
    the negative branch of M1 is exactly the unbounded-return branch."""
    R, u, B, C, N, m = (unknown(name) for name in ("R", "u", "B", "C", "N", "m"))
    with given(N > 0, m > 0, B > 0, C > 0, R >= N, u * R <= C * B, N * m > C * B):
        return show(u <= C * B / R) and show(C * B / R <= C * B / N) and show(m > C * B / N)


@theorem
def gmps_regime_test_is_monotone_in_theta_star():
    """The necessary condition for a start of conserved size T = L0*TE to lie on an X built at
    (L0, Theta) is T >= Theta*(L0). A larger Theta* can only remove starts: the set of thresholds a
    start of size T survives is (-inf, T]. So no start is decided until Theta* is a known number."""
    T, a, b = (unknown(name) for name in ("T", "a", "b"))
    with given(a <= b, b <= T):
        return show(a <= T)


@theorem
def the_largest_gmps_size_over_L0_is_twice_TE():
    """GMPS fix L0 in [1/2, 2] and the start's conserved size is L0*TE, with TE conserved. Over
    L0 in [1/2, 2] the largest value is 2*TE, at L0 = 2. So the regime test
    'exists L0 in [1/2,2]: L0*TE >= Theta*(L0)' is decided by the single number 2*TE only when
    Theta* is bounded above by it. Without Theta* nothing is excluded."""
    L0, TE = (unknown(name) for name in ("L0", "TE"))
    with given(L0 <= 2, TE >= 0):
        return show(L0 * TE <= 2 * TE)


@theorem
def gmps_size_squared_is_a_rational_multiple_of_the_energy():
    """TE^2 = 2 |E| Theta^2 / (mu^3 M^2) (a5). For a rational start Theta^2 is rational (exact
    cross products of rational data), |E| is generally a sum of square roots, and TE^2 is
    generally irrational. So the regime boundary 2*TE is an algebraic, generally irrational,
    number: the comparison with Theta* is a comparison against an unknown real, of a size that is
    itself not rational. Stated: TE^2 equals 2*|E|*Theta^2/(mu^3*M^2) identically."""
    TE, g, T2, mu, M = (unknown(name) for name in ("TE", "g", "T2", "mu", "M"))
    with given(mu > 0, M > 0, TE**2 * mu**3 * M**2 == 2 * g * T2):
        return show(2 * g * T2 / (mu**3 * M**2) == TE**2)


@theorem
def a_rational_start_with_zero_angular_momentum_is_outside_X():
    """GMPS build X at a fixed total angular momentum Theta >= Theta* > 0. A start with Theta = 0
    has 0 < Theta*, so it lies on no such X, for every Theta* > 0. Stated in arithmetic form: if
    the start's angular momentum is 0 and the threshold is positive, the start is below it."""
    theta, star = (unknown(name) for name in ("theta", "star"))
    with given(theta == 0, star > 0):
        return show(theta < star)


# ==================================================================================================
# 2. What is not shown: each GMPS read-step and each open rational statement is a named sorry.
# ==================================================================================================


@theorem
def gmps_theorem_1_4_statement():
    """GMPS Thm 1.4 (statement read in a2/a5/b4-a; proof of sections 6.2, 12.2-12.4 not read): for
    planar masses m0 != m1, L0 in [1/2,2], Theta >= Theta*, the Poincare map P^M has an invariant
    set X homeomorphic to N^Z x T, on which P^M is conjugate to (w, th) -> (sigma w, th + f(w))."""
    return sorry("gmps-theorem-1-4: arXiv:2207.14351 v1, statement read; full proof not read")


@theorem
def gmps_no_effective_theta_star():
    """No numeric Theta* is extracted: the first non-effective constant on the chain is the family
    C(i, j) of Prop 4.2 (the remainder bounds R0, R1). So the regime test involving Theta*(L0)
    decides no exact start. This is the precise reason the 30 planar starts are undecided."""
    return sorry("no-effective-Theta-star: Prop 4.2 remainder constants C(i,j) unnamed")


@theorem
def gmps_uniform_control_U():
    """Join U / J-G. On every orbit of X, for all t: c1 L0^2 <= |q0-q1| <= c2 L0^2 and
    |Q| >= 2 |q0-q1|. Local in section 5.2 with constants depending on the compact set; not
    assembled into a uniform statement. Same join as a2, a3, a4, c4, c5-s2tail-A1."""
    return sorry("U: GMPS uniformity on X in time and symbol; sections 5.2/11 read, not assembled")


@theorem
def gmps_symbol_size_LS():
    """Join LS / J-sym. Bounded symbols give bounded turn radii; symbols to infinity give turn radii
    to infinity. No increasing r_-, r_+ : N -> (0, inf) is printed."""
    return sorry("LS: GMPS symbol-to-radius functions r_-, r_+; not printed")


@theorem
def computable_conjugacy_J5():
    """J5, a new hypothesis, not in GMPS (c3). The forward map h(w, th) = x must be computable on
    computable arguments via nested rational boxes with diam B_u <= g(|u|, max symbol in u),
    g(n, n+1) -> 0. Without it the symbol sequence of a rational start is not shown computable, so
    neither X nor W^s(X) membership is testable from the start."""
    return sorry("J5: computable forward conjugacy; new hypothesis, needs effective GMPS")


@theorem
def planarity_is_flow_invariant():
    """The planar problem is invariant under the flow: for a single body i with position x_i, the
    acceleration sum_j G m_j (x_j - x_i)/|x_j - x_i|^3 lies in the plane of the positions whenever
    all positions do. Hence X, cl(X) and W^s(X), built for the planar problem, lie in the planar
    subset of the start space. The set-theoretic part (a stable set and a closure of a set inside a
    flow-invariant linear subspace stay inside it) is one line; the flow-invariance is the ODE step.
    Held as a sorry: it is a hand step here (the program cannot integrate)."""
    return sorry("planarity-invariance: planar subset is flow-invariant; hand step")


@theorem
def rational_point_of_X_exists_or_not():
    """OPEN. X ∩ Q^18 = empty or not. Neither is proved. This is the general half of the lemma:
    a terminating test needs either a rational point of X with an exact certificate, or a proof
    that none exists. Nothing in the repo decides it."""
    return sorry("(R-exists): X ∩ Q^18 = empty or not; open both ways")


@theorem
def rational_point_of_X_has_bounded_symbols():
    """OPEN. For a rational x in X: is its symbol sequence bounded? Bounded gives M1 (one margin);
    unbounded gives the c1 negative branch. Reduced to S1 (J5, computable coding) and S2 (the
    arithmetic of the coding map). Not shown."""
    return sorry("(R-symbols): bounded or unbounded symbols at a rational point of X; open")


@theorem
def b4_m1_margin_negative_01_rational_gmps():
    """The lemma, assembled. Proved here: the start facts (rank 30/165, no zero angular momentum)
    and the five real-arithmetic lemmas. The GMPS read-steps and the general rational-membership
    statements are the named sorries above. The lemma is reduced, not closed: the 165 spatial starts
    are separated, the 30 planar starts are undecided, and the general question is open."""
    return (
        bounded_turn_radii_give_a_common_margin()
        and unbounded_turn_radii_defeat_every_margin()
        and gmps_regime_test_is_monotone_in_theta_star()
        and the_largest_gmps_size_over_L0_is_twice_TE()
        and gmps_size_squared_is_a_rational_multiple_of_the_energy()
        and a_rational_start_with_zero_angular_momentum_is_outside_X()
        and gmps_theorem_1_4_statement()
        and gmps_no_effective_theta_star()
        and gmps_uniform_control_U()
        and gmps_symbol_size_LS()
        and computable_conjugacy_J5()
        and planarity_is_flow_invariant()
        and rational_point_of_X_exists_or_not()
        and rational_point_of_X_has_bounded_symbols()
    )


# Prints:
#
#     195 starts: 30 planar (undecided), 165 spatial (outside X, cl(X), W^s(X) by rank).
#     not finished (6 assertions, 15 theorems; resting 9 on sorry, 7 on assumptions)
#
@main
def run():
    print(
        f"{len(NUMBERS)} starts: {len(PLANAR)} planar (undecided), "
        f"{len(SPATIAL)} spatial (outside X, cl(X), W^s(X) by rank)."
    )
