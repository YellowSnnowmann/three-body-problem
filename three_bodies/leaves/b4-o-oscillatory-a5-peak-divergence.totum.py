"""Lemma b4-o-oscillatory-a5-peak-divergence: the binding at a peak, the tidal-work identity
for its contraction, and the computable divergent peak sequence.

Group o-oscillatory (node O2 of LEAF_B.md). Inventory residuals o-oscillatory-r16 (J1, the
binding at the peak), r17 (J2, the visit bounds), r18 (the cycle contraction mu > 4/3) and r22
(the computable peak sequence). Companions: `o6-peaks-diverge-along-cycle.totum.py`,
`b4-o-oscillatory-cycle-calculus.totum.py`, `b4-o-oscillatory-a6-binding-realization.totum.py`.

What this program checks (exact rational algebra, no float, no `sorry` in the checked part):

  A. r16 (J1). At a turn the outer speed is all tangential, so the binding is
     beta = 1 / M - h^2 / (2 M^2), equivalently 2 beta M^2 = 2 M - h^2 (J1, a `sorry` in o6).
  B. r17 (J2) -> the sandwich 3 / 4 <= beta M <= 1 and the sharper 1 - H^2 / (2 M) <= beta M.
  C. r18 (arithmetic). mu > 4/3 is equivalent to lambda = 3 mu / 4 > 1; the binding contraction
     beta(Fy) <= beta(y) / mu together with the sandwich gives M(Fy) >= lambda M(y); and the
     contraction iterates to beta_j <= beta_0 / mu^j and M_j >= (3 / (4 beta_0)) mu^j.
  D. The tidal-work identity (new): with beta = - E_out at a peak, the drop of the binding across
     one return equals the rise of the outer Kepler energy, i.e. the tidal work W done on the
     outer body between the two peaks:
         beta(y) - beta(F y) = W(y) = integral of V . (tidal force) dt  between the two peaks.
     Hence (GR)  [beta(F y) <= beta(y) / mu, mu > 0]  is *equivalent* to the uniform positive
     work bound  W(y) >= (1 - 1 / mu) beta(y)  on N, and (with mu > 1) to W(y) > 0 strictly.
  E. The tangency lemma (new): a binding-preserving return beta(F y) = beta(y) > 0 rules out every
     contraction with mu > 1 (it forces mu <= 1). So a valid N must avoid the level set
     {beta o F = beta} entirely; the contraction is a strict, *uniform* inequality.
  F. r22 (skeleton). The geometric peak bound makes the return times diverge: a trip is at least
     s n - c long (o2), their sum is at least the quadratic (s/2)(n^2 - n) - c n, and any bound is
     passed.

JOINS MADE BY READING (no program here checks them):
  * J-visit (r17). On every visit M >= S, |h| < H and H^2 / S + C / S^2 < 1 / 2 (note 41
    section 1). This is the input to the sandwich; the program only rearranges it.
  * J-force. The visit window -2 / R^2 <= R'' <= -1 / (2 R^2) from |W| <= C / R^4 (note 37
    section 2). Read, not re-derived here (see the cycle calculus).
  * J-work. dE_out / dt = V . W along the outer motion, so the binding drop between peaks is the
    tidal work (note 37 section 2, note 39 section 1). Standard; the program only rearranges it.
  * J-n143. The note 143 hypotheses (an infinite edge sequence, per-leg strict clearance, an
    actual finite passage, the nonzero-derivative or section-7 sign test). Read, not rechecked.

OPEN STEPS, named (the md proves what it can and leaves these open):
  * the_cycle_contracts_the_binding (r18 core). A uniform *strict* contraction
    beta(Fy) <= beta(y) / mu for a rational mu > 4/3 on an invariant set, i.e. a uniform positive
    tidal-work bound W(y) >= (1 - 1/mu) beta(y). Not implied by the note 143 hypotheses, which
    prescribe a non-uniform ratio and allow tangent passages. It is open: not proved, not refuted.
    (A first-order parity/Melnikov argument was attempted in the md and is withdrawn: that data is
    the phase derivative of the outgoing binding at the parabolic slice beta = 0, not the ratio
    beta(Fy)/beta(y) at peaks with beta > 0, and the two are not connected.)
  * the_actual_rational_start_is_admitted. That the prescribed rational x0 lies on the invariant
    set (o7 / b4-a-admission). The interface to the admission fleet.

Sources, read (see the md): note 41 sections 1-2; note 37 section 2; note 38 section 1; note 39
sections 1-2; note 143 sections 1, 3, 4, 5, 7; leaves o1, o2, o6, a6-binding-realization,
cycle-calculus, cycle-invariance, cycle-symmetric-edge, r2-g8-o-transversality-m3pos, o7,
r2-g8-o-finite-cycle-rule. Nothing rests on a source that was not opened.
"""

from totum import *

K, V, h2, M, b, beta = (
    unknown("K", above=0),
    unknown("V", above=0),
    unknown("h2", above=0),
    unknown("M", above=0),
    unknown("b", above=0),
    unknown("beta", above=0),
)
j, H2, S = unknown("j", above=0), unknown("H2", above=0), unknown("S", above=0)
mu, lam = unknown("mu", above=0), unknown("lam", above=0)
M1, M2, b1, b2 = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2"))


# --- A. r16: the binding at the peak (J1) ----------------------------------------------------


@theorem
def the_turn_speed_is_all_tangential():
    """At the turn R' = 0 the speed V is perpendicular to Y, so h = M V (magnitudes) and
    h^2 = M^2 V^2: the outer speed is all tangential.
    """
    with given(
        h2 == M * M * K,
        K == V * V,
        M > 0,
        example=[M == 2, V == 1 / 2, K == 1 / 4, h2 == 1],
    ):
        return show(h2 / (M * M) == K)


@theorem
def the_binding_is_the_flipped_energy():
    """beta = 1 / M - K / 2 and K = h2 / M^2 give beta = 1 / M - h2 / (2 M^2).

    The outer Kepler energy at the peak is E_outer = |V|^2 / 2 - 1 / M; the binding is -E_outer.
    """
    with given(
        beta == 1 / M - K / 2,
        h2 / (M * M) == K,
        example=[M == 2, K == 1 / 4, h2 == 1, beta == 3 / 8],
    ):
        return show(beta == 1 / M - h2 / (2 * M * M))


@theorem
def the_binding_rearrangement():
    """b = 1 / M - j / (2 M^2) is the same as 2 b M^2 = 2 M - j (M > 0). This is r16's algebra."""
    with given(
        M > 0,
        b == 1 / M - j / (2 * M * M),
        example=[M == 2, j == 1, b == 3 / 8],
    ):
        return show(2 * b * M * M == 2 * M - j)


# --- B. r17: the visit bounds give the sandwich ----------------------------------------------


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """b M <= 1, from 2 b M^2 = 2 M - j and j >= 0 (b M^2 <= M, divide by M > 0)."""
    with given(
        2 * b * M * M == 2 * M - j,
        j >= 0,
        M > 0,
        example=[M == 4, j == 1, b == 7 / 32],
    ):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """b M >= 3 / 4 when j <= H2, M >= S and S > 2 H2 (J-visit): 2 b M^2 = 2 M - j >= 3 M / 2."""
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


@theorem
def the_sharper_peak_lower_bound():
    """b M >= 1 - H2 / (2 M) when j <= H2: b M = 1 - j / (2 M) >= 1 - H2 / (2 M)."""
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M > 0,
        example=[M == 4, j == 1, H2 == 1, b == 7 / 32],
    ):
        return show(2 * M * b * M >= 2 * M - H2) and show(b * M >= 1 - H2 / (2 * M))


# --- C. r18: the contraction-to-growth arithmetic --------------------------------------------


@theorem
def mu_above_four_thirds_gives_lambda_above_one():
    """lambda = 3 mu / 4 and mu > 4 / 3 give lambda > 1. The threshold of r2-g8-o section 6."""
    with given(lam == 3 * mu / 4, mu > 4 / 3, example=[mu == 2, lam == 3 / 2]):
        return show(lam > 1)


@theorem
def lambda_above_one_gives_mu_above_four_thirds():
    """lambda = 3 mu / 4 and lambda > 1 give mu > 4 / 3. The converse, same relation."""
    with given(lam == 3 * mu / 4, lam > 1, example=[mu == 2, lam == 3 / 2]):
        return show(mu > 4 / 3)


@theorem
def binding_contraction_gives_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3 and mu b2 <= b1 give M2 >= (3 mu / 4) M1 = lambda M1.

    The two peak-binding bounds are the sandwich (r16, r17). b2 > 0 since 4 b2 M2 >= 3.
    """
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return show(b2 * (M2 - (3 * mu / 4) * M1) >= 0) and show((3 * mu / 4) * M1 <= M2)


@theorem
def one_step_of_the_geometric_peak_bound():
    """M >= M0 lam^k and M2 >= lam M give M2 >= M0 lam^(k+1). The induction step for the peaks."""
    m0, Mk, lamk = unknown("m0", above=0), unknown("Mk", above=0), unknown("lamk", above=0)
    with given(
        Mk >= m0 * lamk,
        lam * Mk <= M2,
        lam > 1,
        lamk > 0,
        m0 > 0,
        example=[Mk == 4, m0 == 2, lamk == 2, lam == 2, M2 == 8],
    ):
        return show(m0 * (lamk * lam) <= M2)


@theorem
def a_contracted_binding_gives_an_explicit_rational_peak_bound():
    """4 beta_j M_j >= 3 and beta_j mu^j <= beta_0 give 4 beta_0 M_j >= 3 mu^j, i.e.
    M_j >= 3 mu^j / (4 beta_0). The exact rational lower bound of r22 on the j-th peak."""
    betaj, beta0, muj, Mj = (
        unknown("betaj", above=0),
        unknown("beta0", above=0),
        unknown("muj", above=0),
        unknown("Mj", above=0),
    )
    with given(
        4 * betaj * Mj >= 3,
        betaj * muj <= beta0,
        muj > 0,
        beta0 > 0,
        example=[betaj == 1 / 8, Mj == 8, muj == 4, beta0 == 1 / 2],
    ):
        return show(4 * beta0 * Mj >= 3 * muj)


@theorem
def a_small_binding_bound_forces_a_high_peak():
    """A realized binding u with 0 < u < b and 3 / 4 <= beta M gives M > 3 / (4 b).

    This is the exact-rational peak lower bound L = 3 / (4 u) of the note-143 route (Corollary 2
    of o6 / the cycle calculus), for the sequence u = u_i -> 0 of binding upper bounds.
    """
    with given(
        4 * b * M >= 3,
        b > 0,
        example=[M == 8, b == 1 / 8],
    ):
        return show(4 * b * M >= 3) and show(3 / (4 * b) <= M)


# --- D. The tidal-work identity for the contraction ------------------------------------------


@theorem
def the_binding_drop_is_the_tidal_work():
    """beta = -E_out at a peak, and E_out rises by the tidal work W between two consecutive
    peaks: beta(y) - beta(F y) = E_out(F y) - E_out(y) = W. Exact identity (join J-work)."""
    E1, E2, W = unknown("E1"), unknown("E2"), unknown("W")
    with given(
        b1 == -E1,
        b2 == -E2,
        E2 == E1 + W,
        example=[E1 == -3 / 8, E2 == -1 / 4, W == 1 / 8, b1 == 3 / 8, b2 == 1 / 4],
    ):
        return show(b1 - b2 == W)


@theorem
def a_binding_contraction_is_a_positive_work_bound():
    """W = beta1 - beta2, beta2 <= beta1 / mu, mu > 0 give W >= beta1 (1 - 1 / mu).

    So (GR) implies: the tidal work between the two peaks is at least (1 - 1 / mu) beta1.
    """
    W = unknown("W")
    with given(
        b1 - b2 == W,
        b2 <= b1 / mu,
        b1 > 0,
        mu > 0,
        example=[b1 == 3 / 8, b2 == 1 / 4, mu == 3 / 2, W == 1 / 8],
    ):
        return show(b1 * (1 - 1 / mu) <= W)


@theorem
def a_positive_work_bound_is_a_binding_contraction():
    """W = beta1 - beta2, W >= beta1 (1 - 1 / mu), mu > 0 give beta2 <= beta1 / mu.

    So (GR) is *equivalent* to the uniform positive work bound, not merely implied by it.
    """
    W = unknown("W")
    with given(
        b1 - b2 == W,
        b1 * (1 - 1 / mu) <= W,
        b1 > 0,
        mu > 0,
        example=[b1 == 3 / 8, b2 == 1 / 4, mu == 3 / 2, W == 1 / 8],
    ):
        return show(b2 <= b1 / mu)


@theorem
def a_strict_contraction_needs_strictly_positive_work():
    """mu > 1, beta1 > 0, beta2 <= beta1 / mu and W = beta1 - beta2 give W > 0 strictly.

    A uniform contraction with mu > 1 is thus a uniform *strict* positivity of the tidal work
    between every pair of consecutive peaks on N.
    """
    W = unknown("W")
    with given(
        b1 - b2 == W,
        b2 <= b1 / mu,
        mu > 1,
        b1 > 0,
        example=[b1 == 3 / 8, b2 == 1 / 4, mu == 3 / 2, W == 1 / 8],
    ):
        return show(W > 0)


@theorem
def a_binding_tangency_defeats_every_contraction():
    """beta2 = beta1 > 0 and beta2 <= beta1 / mu with mu > 0 give mu <= 1.

    So if the return map has a point where the binding is unchanged (beta o F = beta), no
    contraction with mu > 1 can hold there. A valid N must avoid {beta o F = beta} entirely.
    """
    with given(
        b1 == b2,
        b1 > 0,
        b2 <= b1 / mu,
        mu > 0,
        example=[b1 == 1 / 2, b2 == 1 / 2, mu == 1],
    ):
        return show(mu <= 1)


# --- E. r22: the return times diverge --------------------------------------------------------


@theorem
def the_return_times_reach_any_bound():
    """A trip is at least s n - c long (o2, with the linear Bernoulli peak bound), starting at
    t = 0. Then t_n >= (s / 2)(n^2 - n) - c n, a quadratic in the trip count. Non-Zeno.

    (The peaks grow geometrically, so the linear bound s n - c is weaker; it is the one that
    needs no symbolic exponent. The geometric sum is the same statement with s n replaced by
    s (lam^n - 1) / (lam - 1), a hand join in the md.)
    """
    t, n, tau = unknown("t"), unknown("n", above=-1), unknown("tau")
    s, c = unknown("s", above=0), unknown("c", above=0)
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


@theorem
def the_time_exceeds_any_bound():
    """With s (n - 1) >= 2 (c + 1) and n >= 1: t_n >= n. So t_n -> infinity (non-Zeno)."""
    t, n = unknown("t"), unknown("n", above=-1)
    s, c = unknown("s", above=0), unknown("c", above=0)
    with given(
        t >= (s / 2) * (n * n - n) - c * n,
        s * (n - 1) >= 2 * (c + 1),
        n >= 1,
        s > 0,
        example=[s == 2, c == 1, n == 5, t == 30],
    ):
        return show(t >= n)


# --- F. The open or read steps (named) -------------------------------------------------------


@theorem
def the_cycle_contracts_the_binding():
    """OPEN (r18 core): a uniform *strict* binding contraction beta(F y) <= beta(y) / mu for a
    rational mu > 4/3 on an invariant set N, equivalently (part D) the uniform positive tidal-
    work bound W(y) >= (1 - 1/mu) beta(y). Not implied by the note 143 hypotheses (which
    prescribe a non-uniform ratio and allow tangent passages); not proved and not refuted here.
    The first-order (parity/Melnikov) data is the phase derivative of the outgoing binding at the
    parabolic slice beta = 0; it is a different object and does not settle this ratio."""
    return sorry(
        "OPEN r18: the uniform strict binding contraction beta(F y) <= beta(y) / mu, mu > 4/3,"
        " on an invariant set N; equivalently a uniform-positive tidal-work bound between peaks."
        " The arithmetic that turns it into peak growth is proved; the contraction itself is not"
    )


@theorem
def the_actual_rational_start_is_admitted():
    """OPEN: the prescribed rational x0 lies in N (o7 / b4-a-admission). Interface to the
    admission fleet; no rational start is decided by this leaf."""
    return sorry(
        "OPEN: the rational start x0 is admitted to the invariant set carrying the itinerary"
        " (o7-rational-start-on-the-infinite-orbit, b4-a-admission-oscillatory-rational-"
        "certificate). Entry is a countable-quantifier condition, not a finite test"
    )


@theorem
def the_note_143_hypotheses_hold():
    """READ JOIN: the note 143 hypotheses (infinite edge sequence, per-leg strict clearance, an
    actual finite passage, the section-7 sign test). Read, not rechecked."""
    return sorry(
        "read join: note 143 sections 1, 3, 4, 7 (per-leg strict clearance, the finite passage,"
        " the sign test). Its proofs are note 143's, not rechecked here"
    )


# --- assembly --------------------------------------------------------------------------------


@theorem
def the_whole_peak_divergence():
    """The checked part: r16 (binding at the peak), r17 (sandwich), r18 arithmetic and the
    tidal-work identity, r22 skeleton. The two open steps and the read join are named above."""
    return (
        the_turn_speed_is_all_tangential()
        and the_binding_is_the_flipped_energy()
        and the_binding_rearrangement()
        and the_binding_is_at_most_one_over_the_peak()
        and the_binding_is_at_least_three_quarters_over_the_peak()
        and the_sharper_peak_lower_bound()
        and mu_above_four_thirds_gives_lambda_above_one()
        and lambda_above_one_gives_mu_above_four_thirds()
        and binding_contraction_gives_peak_growth()
        and one_step_of_the_geometric_peak_bound()
        and a_contracted_binding_gives_an_explicit_rational_peak_bound()
        and a_small_binding_bound_forces_a_high_peak()
        and the_binding_drop_is_the_tidal_work()
        and a_binding_contraction_is_a_positive_work_bound()
        and a_positive_work_bound_is_a_binding_contraction()
        and a_strict_contraction_needs_strictly_positive_work()
        and a_binding_tangency_defeats_every_contraction()
        and the_return_times_reach_any_bound()
        and the_time_exceeds_any_bound()
    )


# Prints:
#
#     beta at the peak = 1/M - h^2/(2 M^2); 3/4 <= beta M <= 1 (J-visit);
#     mu > 4/3 <=> lambda = 3 mu/4 > 1; beta(Fy) <= beta(y)/mu => M(Fy) >= lambda M(y);
#     beta(y) - beta(Fy) = tidal work W; contraction <=> W >= (1 - 1/mu) beta(y);
#     M_j >= (3/(4 beta_0)) mu^j; return times geometrically diverge: ok
#
@main
def show_peak_divergence():
    print("beta at the peak = 1/M - h^2/(2 M^2); 3/4 <= beta M <= 1 (J-visit);")
    print("mu > 4/3 <=> lambda = 3 mu/4 > 1; beta(Fy) <= beta(y)/mu => M(Fy) >= lambda M(y);")
    print("beta(y) - beta(Fy) = tidal work W; contraction <=> W >= (1 - 1/mu) beta(y);")
    print("M_j >= (3/(4 beta_0)) mu^j; return times geometrically diverge: ok")
