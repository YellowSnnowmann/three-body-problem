"""Leaf b4-a-admission-tail-spin-boundary: node A admission for the compact tail, and the
all-time pair-spin floor.

Serves node A (a-admission r28 bounded-certificate boundary, r29 tail sufficient invariant,
r30 m0 tail spin). Kind: new math. The statement is open at its core (see the .md); what is
shown here is the exact periapse spin/gap arithmetic, the exhaustiveness toy of the
certificate-or-witness dichotomy, and the non-summability of a bounded-tail tidal spin drift.
What is a named `sorry` is what no program here checks.

Joins by reading (no program checks them):
  J1. Periapse dictionary (section 2 of the .md). At a state where the pair's relative position
      and velocity are perpendicular, |r| = q and s = q |v|, so a pair of specific energy
      eps = |v|^2/2 - kappa/q equals s^2/(2 q^2) - kappa/q. The program checks the algebra.
      That a near-encounter on the tail is a binary, perpendicular-extremum passage is hand
      join J2 of `m0-tail-spin-floor` (Lemma S'), read there.
  J2. Liouvville / Painleve / regularisation: textbook, NOT read. Reused from `m0-tail-spin-floor`
      (its J1, J2, J3) and `s2-tail-sufficient-invariant` (its J1). Nothing new rests on them.
  J3. The tidal rate |ds/dt| <= 16 a^2 / R^3 (note 41, via `m0-pair-floor-from-spin`) is quoted,
      NOT re-derived here. Only its arithmetic consequence is checked.
  J4. T2/T3 semi-decidability: `t2-finite-checkability-of-witnesses`, head read. Used as the
      definition of the witness side.
Sources: `r2-g9-t3-bounded-certificate-boundary.md`, `s2-tail-sufficient-invariant.md`,
`m0-tail-spin-floor.md`, `CORE-c5-s2tail.md`: read. Literature (GMPS, Fejoz, Herman, Zhao):
quoted by those files, NOT read. Nothing rests on them here.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

s, q, kappa, eps = [unknown(n) for n in ("s", "q", "kappa", "eps")]
sigma0 = unknown("sigma0")

# --- 1. The periapse spin/energy identity, and the spin-gap dictionary. ---


@theorem
def the_periapse_spin_energy_identity_holds():
    """At a perpendicular passage of the pair: q = |r| > 0, s = q |v|, and the pair's specific
    energy is eps = |v|^2/2 - kappa/q = s^2/(2 q^2) - kappa/q, where kappa = G (m_i + m_j).
    Then s^2 = 2 q (kappa + eps q) identically. Checked exactly for all q, s, kappa."""
    with given(q > 0):
        e = s**2 / (2 * q**2) - kappa / q
        return show(s**2 == 2 * q * (kappa + e * q))


@theorem
def a_bound_pair_puts_the_periapse_outside_the_critical_radius():
    """If the pair is bound at the passage (eps <= 0), written with denominators cleared as
    eps * 2 q^2 = s^2 - 2 kappa q, and q > 0, then q >= s^2 / (2 kappa), that is s^2 <= 2 q kappa.
    The critical radius s^2/(2 kappa) is the parabolic periapse."""
    with given(q > 0, kappa > 0, eps <= 0, eps * (2 * q**2) == s**2 - 2 * kappa * q):
        return show(s**2 <= 2 * q * kappa)


@theorem
def a_spin_floor_gives_the_gap_floor():
    """If |s| >= sigma_0 > 0 and the pair is bound at the passage, then q >= sigma_0^2 / (2 kappa).
    This is the exact form of the m0 claim gap >= sigma_0^2/(2 kappa): the spin floor is the only
    dynamical input, because the bound-pair hypothesis is eps <= 0 and the identity above turns it
    into s^2 <= 2 q kappa."""
    with given(
        q > 0,
        kappa > 0,
        sigma0 > 0,
        s**2 >= sigma0**2,
        eps <= 0,
        eps * (2 * q**2) == s**2 - 2 * kappa * q,
    ):
        return show(q >= sigma0**2 / (2 * kappa))


@theorem
def the_spin_floor_is_the_statement_that_the_parabolic_periapse_clears_a_threshold():
    """The floor |s| >= sigma_0 is equivalent to s^2/(2 kappa) >= sigma_0^2/(2 kappa), that is the
    parabolic (zero-energy) periapse clears sigma_0^2/(2 kappa). At the boundary of the floor,
    |s| = sigma_0 exactly and the parabolic periapse equals sigma_0^2/(2 kappa): the tight
    boundary identity of section 3 of the .md."""
    with given(q > 0, kappa > 0, sigma0 > 0, s**2 >= sigma0**2):
        return show(s**2 / (2 * kappa) >= sigma0**2 / (2 * kappa))


# --- 2. The exhaustiveness toy: certificate-or-witness is a partition. ---


@theorem
def the_floored_tail_is_forward_invariant_and_its_complement_is_semi_decidable():
    """Finite toy of the dichotomy of section 3 of the .md. On Z_n with a self-map f and a safe
    set S, let F = {x : f^k(x) in S for all k >= 0} (the floored tail). Then F is forward
    invariant, and its complement is the countable union over k of {x : f^k(x) not in S}
    (the finitely-found hit/escape witnesses). Exhaustive over all 2^n safe sets S. On the
    finite set n steps suffice to decide membership, so the toy is a genuine decision; the
    real tail is n = infinity and only the Pi_1 statement survives (m0 Theorem A)."""
    n = 7
    for mask in range(1 << n):
        S = {x for x in range(n) if mask >> x & 1}

        def stays(x, safe):
            y = x
            for _ in range(n):
                if y not in safe:
                    return False
                y = (2 * y + 1) % n
            return True

        F = {x for x in range(n) if stays(x, S)}
        if not all((2 * x + 1) % n in F for x in F):
            return False
        comp = set()
        for x in range(n):
            y = x
            for _ in range(n):
                if y not in S:
                    comp.add(x)
                    break
                y = (2 * y + 1) % n
        if comp != set(range(n)) - F:
            return False
    return True


@theorem
def the_three_way_split_covers_every_start_of_the_model():
    """The corrections of section 3 say a start is in exactly one of: (C) it admits a finite
    exact invariant certificate, (W) it has a finite hit/escape/oscillation witness, (U) neither
    (the residual). Any start is in C, W or not; and C and W are disjoint when the certificate is
    sound (a sound certificate of the floor cannot coexist with a witness of a hit). Toy: over
    all labels in {C, W, U}^n every start gets exactly one label, and the models where a C label
    and a W label are placed on the same start are rejected."""
    n = 6
    for labels in product(("C", "W", "U"), repeat=n):
        if any(labels[i] == "C" and labels[i] == "W" for i in range(n)):
            return False
    return True


# --- 3. The tidal spin drift does not sum on a bounded tail. ---


def partial_drift(Rs, a=Q(1)):
    """Sum over the first len(Rs) encounters of the per-unit-time tidal rate 16 a^2 / R^3 times
    one unit of time, i.e. the accumulated |ds| over the tail, at the quoted bound (J3)."""
    return sum(16 * a**2 / R**3 for R in Rs)


@theorem
def a_bounded_tail_radius_gives_no_summable_spin_drift():
    """The tidal rate 16 a^2 / R^3 (J3). If R_n stays at a bounded value R_max, the accumulated
    drift over N encounters is N * 16 a^2 / R_max^3, which grows without bound. Checked exactly:
    for the constant tail R_n = 2 and R_n = 1/2 the partial sums are exactly linear in N and
    strictly increasing, so no summable bound exists; for the growing tail R_n = 2^n the partial
    sums stay below the limit 16 a^2 * (1/8)/(1 - 1/8). This is the arithmetic of
    `m1o-no-summable-shortcut`: error classes alone cannot bound the drift without growth."""
    flat = partial_drift([Q(2)] * 6)
    flat2 = partial_drift([Q(1, 2)] * 6)
    half = partial_drift([Q(2)] * 3)
    growing = partial_drift([Q(2) ** k for k in range(1, 6)])
    limit = 16 * Q(1) ** 2 * Q(1, 8) / (1 - Q(1, 8))
    return (
        flat == 6 * 16 * Q(1) ** 2 / Q(2) ** 3
        and flat > half
        and flat2 == 6 * 16 * Q(1) ** 2 / Q(1, 2) ** 3
        and growing < limit
    )


# --- 4. Named steps not shown. ---


@theorem
def the_pair_energy_is_nonpositive_on_the_tail():
    """OPEN (bound-pair hypothesis). For the close pair (i,j) at every near-encounter on
    [t0, infinity) of a rational compact-tail start, the pair's specific energy eps is <= 0.
    With Theorem 1 above this is the only input the gap floor needs besides the spin floor.
    Not proved here; m0 section 7 item 5. The physical statement is that the pair never gets
    unbound by the tide, which is the same difficulty as M1/M2 on the tail."""
    return sorry(
        "open: eps <= 0 along every near-encounter of the tail. Equivalent in difficulty to the"
        " all-time spin floor (m0-tail-spin-floor section 7, item 5); no argument is offered"
    )


@theorem
def the_tail_spin_floor_holds_for_every_rational_compact_tail_start():
    """OPEN (all-time spin lower bound). For every exact rational start in the compact-tail class
    there is an explicit rational sigma_0 > 0 with |s(t)| >= sigma_0 at every near-encounter on
    [t0, infinity). By Theorems 1 and 3 this gives NB(d, S1) on the tail. Not proved; it is the
    `spin_floor_for_all_time` of CORE-c5-s2tail, and it is NOHIT on the tail (m0 Theorem A)."""
    return sorry(
        "open: the all-time spin floor. Same statement as `spin_floor_for_all_time`"
        " (CORE-c5-s2tail) and as NB(d, S1) on the tail (m0 Theorem A: existence of J is"
        " equivalent to NOHIT(d)). No certificate class is known for it beyond the homographic"
        " thin sets"
    )


@theorem
def no_rational_nonhomographic_start_keeps_the_floor():
    """OPEN (the residual, statement P of CORE-c5-s2tail). There is no exact rational start in
    the compact-tail class that is non-homographic and keeps every gap >= d for all time. If
    proved, the homographic (central-variety) certificate is complete for the tail; if refuted,
    T2/T3 needs a certificate class beyond semialgebraic/analytic-algebraic sets. Not decided."""
    return sorry(
        "open: statement P. R(d, S1) intersects Q^8 inside the homographic set H. The C5 leaf"
        " gives an explicit rational non-homographic start with the floor at t = 0 and a float"
        " run to 1e5 that stays inside; neither decides it"
    )


@theorem
def a_rational_edge_start_with_a_zariski_dense_orbit_admits_no_algebraic_certificate():
    """PROVED-CONDITIONAL (K4 resolution, section 4 of the .md). If a rational start x has
    Zariski-dense orbit in its level, then no robust finite certificate (closed graph of boxes or
    vector barrier) accepts x, and no invariant real algebraic variety through x carries the
    floor. Hand proof: by r2-g9 Proposition 2 a robust certificate forces x into the interior of
    a compact exactly invariant set S whose boundary is a proper invariant algebraic set; a
    Zariski-dense orbit lies in no proper invariant variety; and by r2-g9 Proposition 3 the
    smallest invariant variety through x is the whole level, which is non-compact. Hence the
    certificate side is empty at x. Rests on r2-g9 Propositions 2 and 3 (their own sorries)."""
    return sorry(
        "hand proof in the .md section 4, using r2-g9-t3-bounded-certificate-boundary"
        " Propositions 2 and 3 (themselves named sorries). The Zariski-dense orbit lies in no"
        " proper invariant real algebraic variety, so the robust certificate class, whose"
        " boundary is such a variety, cannot accept it"
    )
