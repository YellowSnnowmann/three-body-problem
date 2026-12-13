"""Leaf b4-a-admission: a decidable exact admission format with invariant boundaries.

What the program checks (arithmetic only):
  1. the finite exact membership test halts (a countdown over the atoms);
  2. sample exact rational membership tests for an integral atom (|L|^2 - c);
  3. the flux bookkeeping: non-strict inclusion is compatible with the flux measure
     being kept, while the strict inclusion of the old box certificate is not;
  4. a least return time tau0 > 0 makes the launch times grow like k tau0 (no Zeno);
  5. the invariance of an integral boundary {p = 0} from a cofactor identity.

Joins made by reading (no program checks them; named sorries below):
  J1. The flow, the section Sigma', the trip map F and the real sets K, B_i are not
      modelled. Only the arithmetic of the bookkeeping is shown.
  J2. The dynamical content is by hand in the .md and is a named sorry here.
  J3. a1 to a4 (sign of an algebraic number) and a6 (Tarski-Seidenberg) are used as
      stated in their .md files. They are not re-proved here.
No outside source was read. No float run is used.
"""

from chemlean import *

# --- 1. the finite exact membership test halts ----------------------------------------
# A certificate lists N atoms a_1, ..., a_N, each an exact relation of the start's
# rational coordinates. The test decides one atom per step. The countdown shows it
# halts after finitely many steps; the value is a Boolean function of the atom values.

i = unknown("i")
N = unknown("N", above=0)


@theorem
def the_finite_membership_test_halts():
    """Count the atoms down from N >= 0 to 0: the test has finitely many steps, and no
    atom is left undecided. Each atom is decided exactly (a1 to a4, a6)."""
    with given(N >= 0):
        return repeats([(i, i - 1)], start=[(i, N)], keeps=[i >= 0], each=[i >= 1])


# --- 2. a sample exact rational membership test for an integral atom ------------------
# Collinear sample, masses 1, 1, 1: r1 = (1, 0), r2 = (-1, 0), r3 = (0, 0),
# v1 = (0, 1), v2 = (0, -1), v3 = (0, 0). L = sum m (r x v) is exact.


@theorem
def an_integral_atom_is_decided_exactly_at_a_rational_start():
    """For the sample L = 2 exactly (each of bodies 1, 2 contributes 1), so the atom
    |L|^2 == c with c = 4 is decided by integer arithmetic."""
    L = 1 + 1
    c = 4
    return show(L * L == c)


@theorem
def a_rejected_atom_is_decided_the_same_way():
    """The same finite test decides the negation, so a rejected start is routed by it,
    with no second procedure."""
    L = 1 + 2
    c = 4
    return show(L * L != c)


# --- 3. flux bookkeeping: tight inclusion is compatible, strict inclusion is not ------
# vI = flux volume of K, vFI = flux volume of F(K). F keeps the flux measure, so
# vFI = vI. Non-strict inclusion F(K) in K is vFI <= vI: consistent. Strict inclusion
# F(K) in the interior of K is vFI < vI: forbidden by vFI = vI (the K5 no-go).

vI, vFI, vgap = unknown("vI"), unknown("vFI"), unknown("vgap")


@theorem
def tight_inclusion_leaves_a_nonnegative_deficit():
    """F(K) in K gives vFI <= vI, i.e. the deficit vgap = vI - vFI is at least 0."""
    with given(vFI <= vI, vgap == vI - vFI):
        return show(vgap >= 0)


@theorem
def flux_preservation_forbids_a_positive_deficit():
    """vFI = vI (the flux is kept) and vgap = vI - vFI give vgap = 0: no strict image."""
    with given(vFI == vI, vgap == vI - vFI):
        return show(vgap == 0)


# --- 4. a least return time makes the launch times cover all of time ------------------
# tau0 > 0 is the least return time (a finite cover of the compact returning part).
# Then t_k >= k tau0, so t_k -> infinity: no Zeno accumulation.

T, k = unknown("T"), unknown("k")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def a_least_return_time_rules_out_zeno_accumulation():
    """T_k >= k tau0 with tau >= tau0 > 0. So the launch times reach every time: the
    partial map F and its domain cause no Zeno gap."""
    return repeats(
        [(T, T + tau), (k, k + 1)],
        start=[(T, 0), (k, 0)],
        keeps=[T >= k * tau0],
        new=[tau],
        each=[tau >= tau0],
    )


# --- 5. an integral boundary is invariant from a cofactor identity --------------------
# Boundary of the form {p = 0}, p a polynomial, with dp/dt = K p along the flow
# (Darboux, or K = 0 for a first integral). Model: p_{n+1} = p_n + h K p_n.

p, h, K = unknown("p"), unknown("h"), unknown("K")


@theorem
def a_cofactor_identity_keeps_the_zero_face_invariant():
    """p_{n+1} = p_n + h K p_n keeps p == 0: the face {p = 0} is invariant, so an
    integral boundary neither grows nor shrinks under the flow."""
    return repeats([(p, p + h * K * p)], start=[(p, 0)], keeps=[p == 0], new=[h, K])


p0, pv, hh = unknown("p0"), unknown("pv"), unknown("hh")


@theorem
def an_integral_is_the_cofactor_identity_with_zero_cofactor():
    """K = 0 (a first integral): p keeps its start value pv exactly, so {p = pv} is an
    invariant hypersurface (Energy, |L|^2)."""
    return repeats([(p0, p0 + hh * 0)], start=[(p0, pv)], keeps=[p0 == pv], new=[hh])


# --- 6. what the format supplies, and what stays open ---------------------------------


@theorem
def the_tight_format_supplies_the_t1_hypotheses():
    """Accepted start: x0 in K, F(K) in K, floor d on K, one margin u0, least return
    time tau0, and the all-time tail. These are (a), (b), (b2), (c), (d) of
    t1-invariant-set-induction.md Theorem A."""
    return sorry(
        "hand join: section 3 of the .md. Invariance F(K) in K from the invariant"
        " boundary glued to a robust interior enclosure; one d, u0, tau0 from the finite"
        " cover; the tail clause from M0. Then Theorem A of t1-invariant-set-induction"
        " gives the orbit in K for all t >= 0 with NOHIT(d) and a diameter bound"
    )


@theorem
def the_kam_torus_the_invariant_graph_and_the_stable_manifold_are_invariant():
    """The three non-algebraic boundary kinds are invariant by a theorem, not by an
    enclosure. Their existence at a rational start still needs a finite certificate."""
    return sorry(
        "OPEN (H-bd, S-exact): the a-posteriori KAM step (as held in c1-b5), the"
        " analytic invariant-graph invariance equation, and the stable-manifold"
        " theorem. Not shown here and not shown in the repo"
    )


@theorem
def a_compact_returning_set_has_a_least_return_time():
    """The return time tau is C^1 near a transversal crossing, so it attains a positive
    minimum tau0 > 0 on the compact returning part K_ret (implicit function theorem)."""
    return sorry(
        "hand join: section 4 of the .md. tau(y) = first positive zero of rho(phi_t y);"
        " rho' != 0 at a transversal crossing, so tau is C^1 by the implicit function"
        " theorem, and a positive continuous function on a nonempty compact set has a"
        " positive minimum"
    )


@theorem
def the_compact_tail_keeps_the_floor_for_all_time():
    """The tau = infinity case: a last compact leg with no further launch keeps all
    gaps >= d and a diameter bound for all t >= 0."""
    return sorry(
        "OPEN (M0, S2 tail): m0-tail-spin-floor.md shows existence is equivalent to"
        " NOHIT(d); the finite description of the floor on the infinite tail is the open"
        " core (the pair spin floor). Not shown here"
    )


@theorem
def every_rejected_rational_start_lies_in_another_decidable_family():
    """Rejection from K by the finite test is a sign pattern of the same atoms, hence a
    decidably described other family. That the other families exhaust the promise X is
    T3."""
    return sorry(
        "OPEN (T3, CORE-c4-t3.md): the routing out of K is decidable (a sign pattern),"
        " but exhaustiveness of the meaningful branches B, P, O on the promise X is the"
        " open coverage problem. Not shown here"
    )
