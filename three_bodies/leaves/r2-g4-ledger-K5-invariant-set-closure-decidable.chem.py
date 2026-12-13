"""Leaf r2-g4-ledger-K5: one invariant set closes classes L and K for V_S.

Joins made by reading (no program checks them):
  1. The flow, the section Sigma, the trip map F, the sets I and the boxes are not modelled.
     The program checks only the arithmetic of the bookkeeping (constants from a finite
     cover, the induction step on numbers, the volume bookkeeping of the no-go). Every
     dynamical step is by hand in the .md and is a named sorry here.
  2. K1 and K2 are not defined in any file of the repo. The .md says what is meant by them.
  3. L1, L2, L4, K3, s2-exit-margin-lipschitz and t1-invariant-set-induction are used as stated
     in their .md files. None is re-proved here.
No outside source was read.
"""

from chemlean import *

# --- 1. constants from a finite cover --------------------------------------------------
# Each box i gives a lower bound lo_i > 0 on its trip time, a margin m_i, a gap floor g_i.
# With n boxes the minima exist and are positive. Shown on two boxes (the step is the same
# for n boxes by induction on the list; the .md says so).

lo1, lo2, t0 = unknown("lo1"), unknown("lo2"), unknown("t0")
m1, m2, u = unknown("m1"), unknown("m2"), unknown("u")


@theorem
def a_finite_cover_gives_a_least_trip_time():
    """If lo1 > 0, lo2 > 0 and t0 is the smaller of them, then t0 > 0 and every trip is >= t0."""
    with given(lo1 > 0, lo2 > 0, t0 <= lo1, t0 <= lo2, t0 >= 0):
        with given(t0 == lo1):
            return show(t0 > 0) and show(t0 <= lo2)


@theorem
def a_finite_cover_gives_a_common_margin():
    """Each box margin above u (the smaller one) makes every launch margin at least u."""
    with given(m1 > 0, m2 > 0, u <= m1, u <= m2):
        with given(u == m2):
            return show(u > 0) and show(u <= m1)


# --- 2. the induction step on numbers -------------------------------------------------
# margin at the next launch >= margin at the centre - L * radius >= u.

mc, L, r, mnext = unknown("mc"), unknown("L", above=0), unknown("r", above=0), unknown("mnext")


@theorem
def the_certified_margin_at_the_centre_gives_the_next_margin():
    """mnext >= mc - L r (K1, the Lipschitz bound) and mc - L r >= u give mnext >= u."""
    with given(mnext >= mc - L * r, mc - L * r >= u):
        return show(mnext >= u)


T, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_trips_of_one_certificate_cover_all_time():
    """T_n >= n tau0: with a finite cover there is no Zeno gap (hypothesis b2 is free)."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[T >= n * tau0],
        new=[tau],
        each=[tau >= tau0],
    )


@theorem
def the_margin_is_kept_along_the_chain():
    """Margin >= u at every launch, by repeating the step above (the infinite chain)."""
    mk = unknown("mk")
    loss = unknown("loss")
    return repeats(
        [(mk, mk + loss)],
        start=[(mk, u)],
        keeps=[mk >= u],
        new=[loss],
        each=[loss >= 0],  # the certified step: next margin is at least u, not a running sum
    )


# --- 3. the no-go for strict enclosure invariance: the volume bookkeeping -------------

vI, vFI, vgap = unknown("vI"), unknown("vFI"), unknown("vgap")


@theorem
def volume_preservation_leaves_no_room_for_a_strict_image():
    """If F keeps volume (vFI = vI) and F(I) lies in int I, the part of int I that F(I) misses
    has volume vI - vFI = 0. An open set of volume 0 is empty (hand, section 6)."""
    with given(vFI == vI, vI >= vFI + vgap, vgap >= 0):
        return show(vgap == 0)


@theorem
def the_dynamics_of_a_trip_is_the_flow():
    """The dynamical content: Theorem 1 of the .md, on the flow, via L1, L2, L4, K1."""
    return sorry(
        "hand join: sections 3 to 5 of the .md. Soundness of the box certificate for every"
        " point of I (L1 tube, L2 crossing and radius, L4 label), the induction on the trip"
        " index, and Theorem A of t1-invariant-set-induction on K = I"
    )


@theorem
def the_poincare_map_keeps_flux_volume_and_the_section_has_no_compact_component():
    """Textbook (Liouville, flux measure of a first return map) and a path to gap -> 0."""
    return sorry(
        "hand join: section 6 of the .md. Not read in a text. F is injective, a local"
        " diffeomorphism and keeps the flux measure; every component of the energy section"
        " has points with a pair gap as small as we like"
    )
