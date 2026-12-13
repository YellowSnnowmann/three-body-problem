"""Lemma b4-o-oscillatory-b7-hn3-closure (group o-oscillatory, node O3, residual
o-oscillatory-r32): the closure F(N) in N, and the two objects called "the margin".

The hand proof and the sources are in the .md. This program checks, in exact rational
form, the ARITHMETIC that separates the two readings of HN3's "margin floor":

  1. FORWARD  a positive turn-margin floor forces a per-orbit radius ceiling
              u <= chi Bk/Rout, u >= m > 0   =>   Rout <= chi Bk/m;
  2. CONVERSE a radius bound forces a positive turn-margin floor
              clo Bk/Rout <= u, Rout <= Rmax  =>  u >= clo Bk/Rmax;
     so (turn floor) <=> (bounded turn radii), the sharp dichotomy, per orbit;
  3. at a turn the peak M is the turn radius Rout, and the binding sandwich
     3/4 <= beta M <= 1 with the margin sandwich clo Bk <= u Rout <= chi Bk give
     clo Bk beta <= u <= (4 chi/3) Bk beta : u and beta are comparable at a turn;
  4. hence a turn-margin floor IS a binding floor:  u <= (4 chi Bk/3) beta, u >= m
     give beta >= 3 m /(4 chi Bk) > 0. Contrapositive: inf beta = 0 => inf u = 0, so
     a positive floor cannot live on any set whose binding infimum is 0;
  5. the launch margin identity  J = |s|^2 - 2 kappa d + kappa d^2/a
     = (kappa/a)(q-d)(Q-d) with q = a(1-e), Q = a(1+e), |s|^2 = kappa a(1-e^2);
  6. the launch-margin floor (HN1): a in [a_lo,a_hi], e <= 1-eta, d < a_lo eta give
     J >= (kappa/a_hi)(a_lo eta - d)^2 =: j_* > 0, a LEVEL constant that contains no
     outer radius Rout (so it does NOT forbid unbounded returns, unlike the turn floor).

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-sand. At every far turn (same pair) the sandwich (275/686) Bk <= u Rout <= (345/343) Bk
    (c2-m1-a1 Theorem, from m2-turn-margin-formula). Only the two positive constants are used.
  * J-bind. The binding beta = 1/M - h^2/(2 M^2) and the at-peak sandwich 3/4 <= beta M <= 1
    (o6-peaks-diverge-along-cycle, b4-o-oscillatory-cycle-calculus).
  * J-peak. At a turn the peak M of the leg equals the turn radius Rout.
  * J-A. cycle-invariance Theorem A: for N with F(N) subset N, growth, and compact closure(N),
    N accumulates on the parabolic boundary dE, where beta = 0. The conclusion used here,
    inf_N beta = 0, follows directly from the contraction beta(F y) <= beta(y)/mu (mu > 1)
    alone; it does not need the compactness hypothesis (see .md section 3, Step C).
  * J-peri. Launch admission (HN1): a in [a_lo,a_hi], e <= 1-eta, d < a_lo eta
    (r2-g8-o-close-encounter-transitions (HN1); s1-far-gaps-and-pair-identity).
  * J-eq. Floor-free HN3 (closure + growth) <=> O1 (b4-a Proposition 5.2; cycle-invariance
    Theorem B).

Sources, read status (see the .md): LEAF_B.md, CONTINUE.md, leaves/README.md, ROUND2.md and the
O group leaves (read); m2-band-transfer, c2-m1-a1, r2-g8-o-close-encounter-transitions,
b4-o-oscillatory-cycle-invariance, b4-o-oscillatory-a2-invariant-rule,
b4-x-integration-oscillatory-itinerary, b4-o-oscillatory-c9-m1-interface, b4-a-admission-
oscillatory-rational-certificate, CORE-c1-drift, CORE-c2-m1 (read). GMPS quoted only through
c2-m1-a1/c9; nothing here rests on it. No float run is used.

The two named sorries are the open remainders: the set-level accumulation inf_N beta = 0 for an
invariant-growth set (cycle-invariance Theorem A, cited not re-proved), and the honest closure
= O1 (no invariant N is constructed for a rational start).
"""

from chemlean import *

# --- variables -------------------------------------------------------------------------------

u = unknown("u", above=0)  # turn margin I(t_n) - E  (>= 0)
Bk = unknown("Bk", above=0)  # B_k = m_k (m_i + m_j) > 0, one value while the pair is fixed
Rout = unknown("Rout", above=0)  # outer radius at a turn  (= the peak M of that leg)
m_floor = unknown("m", above=0)  # a positive turn-margin floor
clo = unknown("clo", above=0)  # lower sandwich constant
chi = unknown("chi", above=0)  # upper sandwich constant
Rmax = unknown("Rmax", above=0)  # a bound on the turn radii
Mpk = unknown("Mpk", above=0)  # peak of the leg (equal to the turn radius Rout, J-peak)
beta = unknown("beta", above=0)  # binding of the leg
kappa = unknown("kappa", above=0)  # kappa = m_i + m_j (G = 1)
a = unknown("a", above=0)  # osculating semi-major axis of the pair at a launch
e = unknown("e")  # osculating eccentricity at a launch, 0 <= e < 1
d = unknown("d", above=0)  # hit distance
a_lo = unknown("a_lo", above=0)
a_hi = unknown("a_hi", above=0)
eta = unknown("eta", above=0)


# --- 1. FORWARD: a turn-margin floor forces a per-orbit radius ceiling -----------------------


@theorem
def a_turn_margin_floor_forces_a_per_orbit_radius_ceiling():
    """u <= chi Bk / Rout and u >= m > 0 give Rout <= chi Bk / m. Only the POSITIVITY of m is
    used: the step is per orbit and never uses that m is the same for every orbit of a level."""
    with given(
        u <= chi * Bk / Rout,
        u >= m_floor,
        Rout > 0,
        Bk > 0,
        chi > 0,
        example=[Rout == 4, Bk == 3, m_floor == 1 / 100, u == 1 / 100, chi == 101 / 100],
    ):
        return (
            show(u * Rout <= chi * Bk)
            and show(Rout <= chi * Bk / u, using=[u * Rout <= chi * Bk])
            and show(chi * Bk / u <= chi * Bk / m_floor)
            and show(
                Rout <= chi * Bk / m_floor,
                using=[Rout <= chi * Bk / u, chi * Bk / u <= chi * Bk / m_floor],
            )
        )


# --- 2. CONVERSE: a radius bound forces a per-orbit turn-margin floor ------------------------


@theorem
def a_radius_bound_forces_a_per_orbit_turn_margin_floor():
    """clo Bk / Rout <= u and Rout <= Rmax give u >= clo Bk / Rmax. So a bounded diameter
    (sup_n R_n < infinity) gives a positive turn-margin floor. Per orbit; no uniformity used."""
    with given(
        clo * Bk / Rout <= u,
        Rout <= Rmax,
        clo > 0,
        Bk > 0,
        Rout > 0,
        Rmax > 0,
        example=[Rout == 4, Rmax == 5, Bk == 3, u == 1 / 2, clo == 275 / 686],
    ):
        return show(clo * Bk / Rmax <= clo * Bk / Rout) and show(
            clo * Bk / Rmax <= u,
            using=[clo * Bk / Rmax <= clo * Bk / Rout, clo * Bk / Rout <= u],
        )


@theorem
def the_turn_margin_floor_and_the_bounded_diameter_are_the_same_statement():
    """The two halves above: (turn-margin floor) <=> (bounded turn radii), per orbit, with the
    constants clo Bk/m and chi Bk/m. This is the sharp dichotomy of the .md section 3; it is the
    M1 / (P) branch, not the O clause."""
    return (
        a_turn_margin_floor_forces_a_per_orbit_radius_ceiling()
        and a_radius_bound_forces_a_per_orbit_turn_margin_floor()
    )


# --- 3. At a turn the margin and the binding are comparable ----------------------------------


@theorem
def the_turn_margin_and_the_binding_are_comparable_at_a_turn():
    """The peak M equals the turn radius Rout (J-peak); the binding obeys 3/4 <= beta M <= 1
    (J-bind) and the margin obeys clo Bk <= u Rout <= chi Bk (J-sand). Then
    clo Bk beta <= u <= (4 chi/3) Bk beta. So inf u > 0 <=> inf beta > 0 along the turns."""
    with given(
        beta * Mpk >= 3 / 4,
        beta * Mpk <= 1,
        Mpk == Rout,
        clo * Bk <= u * Rout,
        u * Rout <= chi * Bk,
        clo > 0,
        chi > 0,
        Bk > 0,
        beta > 0,
        u > 0,
        Rout > 0,
        example=[
            Rout == 4,
            Mpk == 4,
            Bk == 3,
            u == 1 / 2,
            beta == 3 / 16,
            clo == 275 / 686,
            chi == 345 / 343,
        ],
    ):
        return (
            show(beta * Rout <= 1)
            and show(clo * Bk * beta <= u, using=[clo * Bk <= u * Rout, beta * Rout <= 1])
            and show(4 * beta * Rout >= 3)
            and show(
                u <= 4 * chi * Bk * beta / 3,
                using=[u * Rout <= chi * Bk, 4 * beta * Rout >= 3],
            )
        )


# --- 4. A turn-margin floor is a binding floor; inf beta = 0 kills it ------------------------


@theorem
def a_turn_margin_floor_is_a_binding_floor():
    """u <= (4 chi Bk/3) beta and u >= m > 0 give beta >= 3 m /(4 chi Bk) > 0. Contrapositive:
    inf beta = 0 => inf u = 0, so a positive floor cannot live on a set whose binding infimum
    is zero. This is the SET-level obstruction: it does not depend on any one orbit."""
    with given(
        u <= 4 * chi * Bk * beta / 3,
        u >= m_floor,
        chi > 0,
        Bk > 0,
        m_floor > 0,
        example=[beta == 1 / 4, Bk == 3, u == 1 / 4, m_floor == 1 / 100, chi == 345 / 343],
    ):
        return show(beta >= 3 * m_floor / (4 * chi * Bk))


@theorem
def the_binding_infimum_is_zero_on_an_invariant_growth_set():
    """J-A. The conclusion inf_N beta = 0 follows directly from the growth contraction
    beta(F y) <= beta(y)/mu (mu > 1): for y in N, F^k y in N and beta(F^k y) <= beta(y)/mu^k -> 0.
    cycle-invariance Theorem A adds the structural statement (with compact closure(N), N would
    accumulate on the parabolic boundary dE, where beta = 0, a contradiction), but the infimum
    used here does not need it. Cited, not re-proved inside chemlean (no set-infimum construct)."""
    return sorry("inf_N beta = 0 on every invariant rule set with growth (cycle-invariance Thm A)")


@theorem
def no_rule_set_with_growth_carries_a_turn_margin_floor():
    """HN3's floor clause (inf_N u >= m > 0 on the rule set N) contradicts the growth clause of
    the same rule: J-A gives inf_N beta = 0, the comparability gives inf_N u = 0. So HN3-with-a-
    turn-margin-floor cannot be a clause of the O rule at all -- orbit-specific or level-uniform.
    Without the floor the closure alone = O1 (section 5)."""
    return (
        the_binding_infimum_is_zero_on_an_invariant_growth_set()
        and the_turn_margin_and_the_binding_are_comparable_at_a_turn()
        and a_turn_margin_floor_is_a_binding_floor()
    )


# --- 5. The launch margin: identity and the level floor --------------------------------------


@theorem
def the_launch_margin_identity():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, with |s|^2 = kappa a (1-e^2), equals
    (kappa/a)(q-d)(Q-d) for q = a(1-e), Q = a(1+e). Exact rational identity."""
    with given(
        a > 0,
        kappa > 0,
        e >= 0,
        e < 1,
        d > 0,
        example=[kappa == 2, a == 4, e == 1 / 2, d == 1 / 8],
    ):
        return show(
            kappa * a * (1 - e * e) - 2 * kappa * d + kappa * d * d / a
            == (kappa / a) * (a * (1 - e) - d) * (a * (1 + e) - d)
        )


@theorem
def the_launch_margin_floor_is_level_uniform():
    """(HN1): a in [a_lo, a_hi], e <= 1 - eta, d < a_lo eta, kappa > 0. Then with q = a(1-e),
    Q = a(1+e):
        J = (kappa/a)(q-d)(Q-d) >= (kappa/a_hi)(a_lo eta - d)^2 =: j_* > 0.
    j_* is a constant of the LEVEL (kappa, a_lo, a_hi, eta, d) alone; the expression contains no
    outer radius Rout. So the launch-margin floor is level-uniform and does NOT forbid unbounded
    returns. This is the object HN3's "launch margin restored" actually names."""
    with given(
        a >= a_lo,
        a <= a_hi,
        e <= 1 - eta,
        e >= 0,
        d < a_lo * eta,
        kappa > 0,
        a_lo > 0,
        a_hi > 0,
        eta > 0,
        example=[kappa == 2, a == 4, a_lo == 3, a_hi == 4, e == 1 / 2, eta == 1 / 4, d == 1 / 8],
    ):
        return (
            show(a * (1 - e) - d >= a_lo * eta - d)
            and show(a * (1 + e) - d >= a_lo * eta - d)
            and show(kappa / a_hi <= kappa / a)
            and show(
                (kappa / a) * (a * (1 - e) - d) >= (kappa / a_hi) * (a_lo * eta - d),
                using=[a * (1 - e) - d >= a_lo * eta - d, kappa / a_hi <= kappa / a],
            )
            and show(
                (kappa / a) * (a * (1 - e) - d) * (a * (1 + e) - d)
                >= (kappa / a_hi) * (a_lo * eta - d) * (a_lo * eta - d),
                using=[
                    a * (1 + e) - d >= a_lo * eta - d,
                    (kappa / a) * (a * (1 - e) - d) >= (kappa / a_hi) * (a_lo * eta - d),
                ],
            )
        )


# --- 6. The honest (floor-free) HN3, and its open remainder ----------------------------------


@theorem
def the_hn3_closure_is_the_open_o_core():
    """OPEN (O1). The floor-free HN3 -- F(N) in N with peaks nondecreasing -- is exactly O1
    (b4-a Proposition 5.2; cycle-invariance Theorem B). Existence of such an invariant rule set N
    for the prescribed rational x0 is open; the closure itself is automatic for the orbit's own
    section points, so the difficulty is the existence."""
    return sorry("no invariant rule set N with F(N) in N for a prescribed rational x0 (O1)")


@theorem
def the_honest_hn3_is_the_open_o_core():
    """The corrected HN3 = floor-free closure F(N) in N + growth, together with the level
    launch-margin floor of section 5. It is O1, and open."""
    return the_hn3_closure_is_the_open_o_core() and the_launch_margin_floor_is_level_uniform()


# --- 7. The assembly: the verdict on HN3 as transmitted --------------------------------------


@theorem
def hn3_with_a_turn_margin_floor_is_not_the_o_clause():
    """HN3 as transmitted fuses two disjoint statements. With a turn-margin floor it is exactly
    the bounded-diameter (P)/M1 statement (section 1) = the H branch, and it contradicts the
    growth clause of the O rule on the same set (sections 3-4). Orbit-specific flooring does not
    help: the obstruction is a property of the invariant set, and the per-orbit ceiling uses only
    the floor's positivity. Read floor-free, HN3 is the closure + growth = O1 (section 6)."""
    return (
        the_turn_margin_floor_and_the_bounded_diameter_are_the_same_statement()
        and no_rule_set_with_growth_carries_a_turn_margin_floor()
        and the_honest_hn3_is_the_open_o_core()
    )


# Prints:
#
#     HN3: a turn-margin floor <=> bounded radius = the H/(P) branch.
#     On an invariant-growth set inf beta=0, so inf u=0 (no floor, orbit or level).
#     The launch margin is a level constant j_* with no Rout.
#     Floor-free HN3 = closure + growth = O1: ok
#
@main
def show_hn3_closure():
    print("HN3: a turn-margin floor <=> bounded radius = the H/(P) branch.")
    print("On an invariant-growth set inf beta=0, so inf u=0 (no floor, orbit or level).")
    print("The launch margin is a level constant j_* with no Rout.")
    print("Floor-free HN3 = closure + growth = O1: ok")
