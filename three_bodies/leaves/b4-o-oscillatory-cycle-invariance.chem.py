"""Lemma b4-o-oscillatory-cycle-invariance: existence, closure and growth of a finite
first-return rule set (the O route). The full statement and Theorem A, B, C are in the .md.

This program checks the ARITHMETIC of the growth step only, in exact rational form:
  1. the binding rearrangement        2 b M^2 = 2 M - j   <->   b = 1/M - j/(2 M^2);
  2. the peak sandwich                b M <= 1   and   b M >= 3/4;
  3. the contraction-to-growth step   bp Mp >= 3/4, b M <= 1, bp <= b/mu  =>  Mp >= (3 mu/4) M;
  4. the threshold                    mu > 4/3  =>  3 mu/4 > 1;
  5. Bernoulli peak growth            M_{k+1} >= lam M_k  =>  M_k >= M_0 (1 + k (lam - 1));
  6. geometric binding decay          b_{k+1} <= b_k/mu  =>  b_k <= b_0/mu^k.

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-trans, J-cont. The first return to the outward section is transversal on the compact
    sets used, and the peak M is continuous at a transversal turn (implicit function
    theorem). Proposition 3 of r2-g8-o-finite-cycle-rule (there a join).
  * J-force. The visit estimate -2/R^2 <= R'' <= -1/(2R^2) from |W| <= C/R^4, as read in
    b4-o-oscillatory-cycle-calculus.
  * J-meas, J-fub, J-flow. Read from r2-g8-o-rational-start-in-N.
  * J-semi. Standard, quoted (Bochnak-Coste-Roy): a semialgebraic set has finitely many
    connected components. Used once, in Theorem B of the .md.

The two named sorries are the open remainders: the semialgebraic Markov partition (COV)
and the existence of a rational point on the invariant set (the escape boundary is
reached). They are hypotheses, not gaps in the arithmetic here.

Sources, read status (see the .md): LEAF_B.md, CONTINUE.md, ROUND2.md (read); the sibling
leaves b4-a-admission-oscillatory-rational-certificate, r2-g8-o-finite-cycle-rule,
r2-g8-o-close-encounter-transitions, r2-g8-o-rational-start-in-N, o1, o6, o7, and
b4-o-oscillatory-cycle-calculus (read); CORE-c2-m1, CORE-c4-t3 (read); GMPS statements
read through c2-m1-a3. Nothing rests on a source that was not opened.
"""

from chemlean import *

M, b, j, H2 = (unknown(n, above=0) for n in ("M", "b", "j", "H2"))
Mp, bp, mu = (unknown(n, above=0) for n in ("Mp", "bp", "mu"))
m, m2, m0, lam, k = (
    unknown("m"),
    unknown("m2"),
    unknown("m0", above=0),
    unknown("lam", above=1),
    unknown("k", above=-1),
)
bk, c, b0 = unknown("bk"), unknown("c"), unknown("b0", above=0)


# --- 1. The binding rearrangement -------------------------------------------------------------


@theorem
def the_binding_is_the_flipped_energy():
    """b = 1/M - j/(2 M^2) is the same as 2 b M^2 = 2 M - j (M > 0)."""
    with given(M > 0, b == 1 / M - j / (2 * M * M), example=[M == 4, j == 1, b == 7 / 32]):
        return show(2 * b * M * M == 2 * M - j)


# --- 2. The peak sandwich ---------------------------------------------------------------------


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """b M <= 1, from 2 b M^2 = 2 M - j and j >= 0: b M^2 <= M, divide by M > 0."""
    with given(2 * b * M * M == 2 * M - j, j >= 0, M > 0, example=[M == 4, j == 1, b == 7 / 32]):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """b M >= 3/4 when j <= H2, M >= S, S > 2 H2: 2 b M^2 = 2 M - j >= 2 M - M/2."""
    S = unknown("S", above=0)
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M >= S,
        S > 2 * H2,
        example=[M == 4, S == 4, H2 == 1, j == 1, b == 7 / 32],
    ):
        return (
            show(2 * j <= M)
            and show(4 * b * M * M >= 3 * M)
            and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])
        )


# --- 3. The contraction-to-growth step --------------------------------------------------------


@theorem
def binding_contraction_gives_peak_growth():
    """bp Mp >= 3/4, b M <= 1, mu bp <= b, all positive, give Mp >= (3 mu / 4) M.

    Chain: Mp >= 3/(4 bp) >= 3 mu/(4 b) >= (3 mu/4) M, clearing bp > 0 and b > 0.
    """
    with given(
        bp * Mp >= 3 / 4,
        b * M <= 1,
        mu * bp <= b,
        bp > 0,
        b > 0,
        mu > 0,
        example=[b == 1 / 4, M == 4, bp == 1 / 40, Mp == 30, mu == 9 / 2],
    ):
        return (
            show(4 * bp * Mp >= 3)
            and show(Mp >= 3 / (4 * bp))
            and show(3 / (4 * bp) >= 3 * mu / (4 * b), using=[mu * bp <= b])
            and show(3 * mu / (4 * b) >= 3 * mu * M / 4, using=[b * M <= 1])
            and show(Mp >= 3 * mu * M / 4)
        )


@theorem
def lambda_exceeds_one():
    """mu > 4/3 gives lambda = 3 mu/4 > 1 (the threshold of the finite cycle rule)."""
    with given(mu > 4 / 3, example=[mu == 2]):
        return show(3 * mu / 4 > 1)


# --- 4. Bernoulli peak growth -----------------------------------------------------------------


@theorem
def one_step_of_the_bernoulli_bound():
    """m >= m0 (1 + k (lam - 1)) and m2 >= lam m give m2 >= m0 (1 + (k + 1)(lam - 1))."""
    with given(
        m >= m0 * (1 + k * (lam - 1)),
        m2 >= lam * m,
        k >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 2, m0 == 2, k == 0, lam == 2, m2 == 5],
    ):
        return show(m2 >= m0 * (1 + (k + 1) * (lam - 1)))


@theorem
def the_peak_grows_at_least_linearly():
    """M_{k+1} >= lam M_k, lam > 1, gives M_k >= M_0 (1 + k (lam - 1)) for every k >= 0."""
    return repeats(
        [(m, m2), (m2, lam * m2), (k, k + 1)],
        start=[(m, m0), (m2, lam * m0), (k, 0)],
        keeps=[m >= m0 * (1 + k * (lam - 1)), m2 >= lam * m, k >= 0],
    )


# --- 5. Geometric binding decay ---------------------------------------------------------------


@theorem
def the_binding_decays_geometrically():
    """b_{k+1} = b_k / mu and c := mu c keep b_k c <= b_0, so b_k <= b_0 / mu^k (c = mu^k)."""
    return repeats(
        [(bk, bk / mu), (c, mu * c)],
        start=[(bk, b0), (c, 1)],
        keeps=[bk * c <= b0],
    )


# --- 6. The two open remainders (named sorries, returned as hypotheses) -----------------------


@theorem
def the_semialgebraic_markov_partition_exists():
    """OPEN. A finite rational-box cover {B_1..B_m} of a semialgebraic N in Sigma with
    F(B_i cap N) subset B_{sigma(i)} cap N and per-box pericentre margins q_i > d, reaching
    the parabolic boundary dE. This is (HN2)+(HN3) saturated (Theorem C of the .md); no
    program decides it."""
    return sorry("the finite phase-saturated box cover (COV) is not constructed")


@theorem
def the_escape_boundary_is_reached():
    """OPEN. The prescribed rational x0 lies in N, so entry is free (t* = 0); equivalently
    closure(N) meets the parabolic boundary dE (Theorem A), and the invariant set carries a
    rational point. No program decides it."""
    return sorry("no rational point on the invariant set is exhibited")


@theorem
def the_oscillatory_cycle_invariance():
    """The lemma, assembled from the growth arithmetic (1-5) and the two named open
    remainders (6). It rests on two sorries, so it is not closed."""
    return (
        the_binding_is_the_flipped_energy()
        and the_binding_is_at_most_one_over_the_peak()
        and the_binding_is_at_least_three_quarters_over_the_peak()
        and binding_contraction_gives_peak_growth()
        and lambda_exceeds_one()
        and one_step_of_the_bernoulli_bound()
        and the_peak_grows_at_least_linearly()
        and the_binding_decays_geometrically()
        and the_semialgebraic_markov_partition_exists()
        and the_escape_boundary_is_reached()
    )


# Prints:
#
#     binding sandwich 3/4 <= b M <= 1; contraction bp <= b/mu with mu > 4/3 gives
#     M' >= (3 mu/4) M, lambda > 1; Bernoulli peak growth and geometric binding decay: ok
#
@main
def show_cycle_invariance():
    print("b M in [3/4, 1]; bp <= b/mu, mu > 4/3 => M' >= (3 mu/4) M, lambda > 1;")
    print("M_k >= M_0 (1 + k (lambda - 1)); b_k <= b_0 / mu^k: ok")
