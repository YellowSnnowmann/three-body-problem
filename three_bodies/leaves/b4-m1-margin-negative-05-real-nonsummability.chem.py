"""Exact checks for the lemma b4-m1-margin-negative-05-real-nonsummability (node M1 outside H;
residual m1-margin-r23, "divergent class realisability", of B-NONH-AUDIT.md section 6).

The lemma decides the negative branch of c1/CORE-c1-drift through the actual work integral.

Joins by reading (no program checks them; they are in the .md):

  1. J-work. The exact tidal-work identity eps' = u.F for the nearest pair {i,j}, where
     eps = |u|^2/2 - kappa/r is the pair's specific Kepler energy, F is the tidal acceleration
     (the part of q'' beyond -kappa q/r^3), q = relative position, u = q'. This is the same
     identity as I' = d/dt W2 - grad_Y W2 . Y' of r2-g4-ledger-K1 section 2. The program
     checks the algebraic cancellation at rational points; the derivation is in .md section 2.
  2. Note 108 section 4 (per-ascent oscillation witness) is the named sorry
     `per_ascent_oscillation_witness`. Its proof is the compactness argument of note 108
     sections 1 to 4 for "no constant pair energy on a departure"; re-derived in outline in
     .md section 4. It is the only deep analytic input.
  3. K6 Theorem S / Corollary E (the far-apocentre sandwich and margin iff bounded radii),
     whose own three textbook sorries are named in r2-g4-ledger-K6; held as the named sorry
     `far_apocentre_sandwich`.
  4. GMPS statements U and LS for the concrete real divergent member of .md section 6;
     quoted from CORE-c2-m1, the paper (arXiv:2207.14351) was NOT read. Held as the named
     sorry `gmps_large_symbol_orbit_yields_unbounded_returns`.

No float is used anywhere. Every sum and bound is an exact Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

# ------------------------------------------------------------------ J-work: the exact identity


def pair_energy_rate(kappa, q, r, u, F):
    """eps' = u.u' + kappa (q.u)/r^3, with u' = -kappa q/r^3 + F and r = |q| (r^2 = q.q given)."""
    r3 = r**3
    ud = [-kappa * q[i] / r3 + F[i] for i in range(2)]
    return (u[0] * ud[0] + u[1] * ud[1]) + kappa * (q[0] * u[0] + q[1] * u[1]) / r3


@theorem
def the_pair_energy_rate_is_the_tidal_work():
    """For q'' = -kappa q/r^3 + F the rate of eps = |u|^2/2 - kappa/r equals u.F exactly, because the
    Kepler terms cancel: u.(-kappa q/r^3) + kappa (q.u)/r^3 = 0. Checked on exact rational data
    (the .md calls this J-work; it is K1 section 2's identity in the pair energy form)."""
    kappa = Q(3, 2)
    q = [Q(3, 2), Q(2)]
    r = Q(5, 2)  # q.q = 9/4 + 4 = 25/4
    u = [Q(1, 3), Q(-2, 5)]
    F = [Q(7, 11), Q(-4, 9)]
    work = u[0] * F[0] + u[1] * F[1]
    # the Kepler part cancels on its own
    kepler = kappa * (-(q[0] * u[0] + q[1] * u[1]) / r**3) + kappa * (q[0] * u[0] + q[1] * u[1]) / r**3
    return q[0] ** 2 + q[1] ** 2 == r**2 and kepler == 0 and pair_energy_rate(kappa, q, r, u, F) == work


# ------------------------------------------------------------------ FToC and summation


@theorem
def absolute_work_bounds_the_net_drift():
    """|sum d_n| <= sum |d_n| (triangle inequality), the step that makes W(S) an upper bound for the
    net turn-to-turn drift. Exact on rationals; this is a one-line proof, checked here on data."""
    ds = [Q(1, 3), Q(-2, 5), Q(7, 11), Q(-1, 2), Q(4, 9)]
    net = sum(ds)
    abs_sum = sum(abs(d) for d in ds)
    return abs(net) <= abs_sum and abs_sum == Q(1, 3) + Q(2, 5) + Q(7, 11) + Q(1, 2) + Q(4, 9)


@theorem
def a_uniform_per_excursion_loss_makes_the_work_diverge():
    """If every excursion contributes at least eta > 0 to the absolute work (the witness of note 108
    section 4), then the first N excursions contribute at least N*eta. With eta = 1/8 this exceeds
    1000 at N = 8001. Linear divergence, uniform in the trip: eta does not depend on n."""
    eta = Q(1, 8)
    N = 1
    while N * eta <= 1000:
        N += 1
    return N * eta > 1000 and (N - 1) * eta <= 1000


@theorem
def the_excursion_upper_bound_is_constant_in_the_trip():
    """The true per-excursion upper bound of K1 is C S^-3 (a constant, uniform in the turn radius
    R_n), not C R_n^-3. Its sum over N trips is N C S^-3, which exceeds u_0 = 1 once N > 27000.
    So the bound available to a summation argument has no decay. Checked exactly (S = 30, C = 1)."""
    C, S, u0 = Q(1), Q(30), Q(1)
    N = 1
    while N * C / S**3 <= u0:
        N += 1
    return N == 27001


@theorem
def zero_net_drift_with_positive_work_is_possible():
    """K1-zero: an excursion can have exactly zero net energy change while its absolute work is
    positive. So the divergence of W(S) does not by itself force the net drift to diverge. Toy
    exact sequence: net 0, sum of absolute steps 13/7 > 0."""
    ds = [Q(1, 2), Q(-1, 2), Q(3, 7), Q(-3, 7)]
    return sum(ds) == 0 and sum(abs(d) for d in ds) == Q(13, 7) and Q(13, 7) > 0


# ------------------------------------------------------------------ the c1 dichotomy


@theorem
def the_far_apocentre_sandwich_forces_a_margin_from_a_radius_bound():
    """K6 Theorem S constants. Lower constant 2325/4802 (K6) and 275/686 (a1, planarity-free) are
    both positive: a bound R_n <= S on the far-apocentre radii forces u_n >= c_low B/S > 0.
    Only positivity is used, so the two constants agree in force. Checked exactly."""
    low_k6 = Q(2325, 4802)
    low_a1 = Q(275, 686)
    high = Q(345, 343)
    return 0 < low_k6 < high and 0 < low_a1 < high and low_k6 * Q(1, 100) > 0


@theorem
def a_finite_total_absolute_drift_leaves_the_margin_positive():
    """The summable branch: if sum |d_n| <= W and W < u_0, the partial sums of d_n never reach zero
    from above. Exact example: u_0 = 1, W = 7/10, sum |d| = 3/5, margin stays >= u_0 - W = 3/10 > 0."""
    u0, W = Q(1), Q(7, 10)
    ds = [Q(1, 5), Q(-1, 10), Q(1, 4), Q(-1, 20)]
    tot = sum(abs(d) for d in ds)
    u = u0
    ok = True
    for d in ds:
        u += d
        if u <= 0:
            ok = False
    return tot <= W and ok and u0 - W > 0 and u == Q(13, 10)


# ------------------------------------------------------------------ not shown (named sorries)


@theorem
def per_ascent_oscillation_witness():
    """Note 108 section 4. For every S >= S_0(B) there are B(S) > S and eta(S) > 0 such that every
    safe ascent (all gaps >= d, the pair {i,j} nearest, R nondecreasing from R = S to R = B) has
    two times t_1 < t_2 in the first unit of time after the outward crossing with
    |eps(t_2) - eps(t_1)| > eta(S). The proof is the compactness argument of note 108 sections 1
    to 4 (no constant pair energy on a departure); re-derived in outline in .md section 4."""
    return sorry("compactness of note 108 sections 1-4: uniform positive pair-energy oscillation on every safe ascent")


@theorem
def far_apocentre_sandwich():
    """K6 Theorem S: at a far apocentre (R' = 0, R'' <= 0, R >= 8r) the margin u = I - E satisfies
    (2325/4802) B/R <= u <= (345/343) B/R. Rests on the three textbook sorries named in
    r2-g4-ledger-K6 (Jacobi split, tide bound T1, third-derivative bound)."""
    return sorry("K6 Theorem S; the three textbook sorries of r2-g4-ledger-K6 section 2")


@theorem
def gmps_large_symbol_orbit_yields_unbounded_returns():
    """GMPS LS (arXiv:2207.14351), quoted from CORE-c2-m1 (paper NOT read): an orbit of the set X with
    symbol sequence omega -> infinity has far-body apocentres R_k >= r_-(omega_k) -> infinity. With
    c2-m1-a3 this is a real planar, E < 0, NOHIT, fixed-pair M1 orbit with unbounded returns."""
    return sorry("GMPS large-symbol statement and U/LS extraction, quoted (sections 5,7,9-12 unread)")
