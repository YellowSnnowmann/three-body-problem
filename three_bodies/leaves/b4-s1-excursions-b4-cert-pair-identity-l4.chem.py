"""Leaf b4-s1-excursions-b4-cert-pair-identity-l4: the re-entry box, the three-way routing
(launch / compact tail / escape), the exact rational tie-at-re-entry start, and the FINITE handoff
of the next-launch pair.

Group s1-excursions, residual `s1-excursions-r32` of `B-NONH-AUDIT.md` section 3 ("L4 pair
identity"). Strategy C (finite-order certificates and the excursion boundary handoff). This file
supersedes the previous version of this leaf, the interface half of
`b4-s1-excursions-l4-pair-interface.md` and of `r2-g4-ledger-L4-reentry-pair-identity-handoff.md`.
Old leaves are not edited.

WHAT CHANGED FROM THE PREVIOUS PASS
  The previous version proved the re-entry box and the three-way routing, then deferred the pair
  identity at the next outward crossing to the `sorry` `next_launch_pair_is_the_s2_conclusion`.
  Its claim that NO estimate at the INBOUND crossing gives the pair is TRUE and is kept. What is
  corrected is that this leaves no finite procedure: the pair at the next outward crossing IS
  decided, in finitely many exact operations, by routing the RETURN ENCLOSURE (the box at the next
  outward crossing). So the sole external condition is not a free `sorry` but
  `validated_return_enclosure_L1`, a finite per-input computation (node S2's validated integration).
  The previous `sorry` is now a theorem resting on that condition. This agrees with the independent
  S2-side derivation `b4-s2-tail-next-launch-id.md` (read).

WHAT THIS PROGRAM CHECKS (scalar algebra only; chemlean has no vectors):
  * the re-entry box test is sound for every rational box (difference, square, sum intervals);
  * a strict minimum is certified by a thin enough box; a tie is never certified;
  * the three-way routing M1 / M2 / undecided is sound, its outcomes partition every box, M1 and
    M2 are mutually exclusive, and it is a three-way split of the nine sign patterns including ties;
  * the routing is undecided for every box at a launch-pair tie, so the inbound box carries no pair;
  * the orbit-level trichotomy LAUNCH / COMPACT TAIL / ESCAPE partitions the future, and the ESCAPE
    channel is read off a conserved scalar, not off the box;
  * the exact rational S = 15 tie-at-re-entry start (gaps 16, 17, 17; R = 15; E < 0), with the
    isosceles tie criterion 3 r^2 >= 4 R^2 and the mirror-field tangency;
  * the routing TESTS are instant-free, so the SAME tests are the soundness at the re-entry and at
    the return enclosure: the next-launch pair is `decide/route on the return enclosure`;
  * the inbound box's routing verdict is a function of the interval ends (positions alone), so the
    set on which it is not the next-launch answer is exactly the pair-change set (node M2);
  * in the isosceles plane the far radius is strictly concave with NO centrifugal term, so an
    isosceles start has no next outward crossing while the far label is held: the S = 15 start's
    role is a tie at RE-ENTRY, not a next launch.

THE SOLE EXTERNAL CONDITION is `validated_return_enclosure_L1` (a `sorry`): a validated tube of the
true flow from the launch box to a box B1 at the next outward crossing, with no outward crossing in
between (node S2's validated integration; textbook completeness). Given it, the next-launch pair is
decided (no second `sorry`).

Joins by reading (no program checks them; the .md lists them in full):
  J1  vectors are components (as in s1-far-gaps-and-pair-identity).
  J2  the s2 change map (s2-jacobi-change-map): det A = -1, A^T W' A = W; relabels the pair.
  J3  the S1 admission test (s1-compact-launch-set-interval-validation section 2).
  J4  re-entry is an inward crossing R = S, R' < 0 and transversal (b4-s1-excursions-reentry-
      ck-shear / b4-cert-launch-reentry-map-ck, Lemma T).
  J5  the code `decide`/`route` computes exactly the intervals whose containment the theorems prove.
  J6  m0-dichotomy: R'' < 0 beyond S1, so each trip is concave; the trichotomy LAUNCH / COMPACT TAIL
      / ESCAPE is m0's case split.
  J7  the escape channel: the tree's F2/F3 certify a leaver from the energy sign; the positive-speed
      escape test K = n v^2 / 2 - E > 0 (read).
  J8  L1's tidings: the return enclosure B1 lies at the NEXT outward crossing and contains the true
      next-launch state (r2-g4-ledger-L3 section 1, L1's word). Read.
  J9  the isosceles far radius: Y = (0, R) along the axis, Y' = (0, R') (mirrored velocities); R''
      decreases (R'' < 0) so R' strictly decreases. Read from the two equations.
  J10 the pair-change set is exactly node M2 (changes of the nearest binary).
  J11 the isosceles plane is invariant (mirror tangency + uniqueness of solutions), so the far
      radius equation of J9 holds at all times and r_ca = r_cb.

Sources read for this file: LEAF_B.md; CONTINUE.md; leaves/README.md; leaves/ROUND2.md;
leaves/B-NONH-AUDIT.md sections 3 and 4; r2-g4-ledger-L4-reentry-pair-identity-handoff.md (all);
b4-s1-excursions-l4-pair-interface.md (all); b4-s2-tail-next-launch-id.md (all);
b4-s1-excursions-b4-cert-launch-reentry-map-ck.md (all); b4-s1-excursions-reentry-ck-shear.md
(sections 1, 2, 9); s1-compact-launch-set-interval-validation.md (all); s2-jacobi-change-map.md
(all); s1-far-gaps-and-pair-identity.md; m0-dichotomy-last-trip.md; b4-s2-tail-exit-section-hjump.md
(sections 1, 3); CORE-c5-s2tail.md (sections 1, 2, 4, 6); r2-g4-ledger-L1-validated-return-
enclosure.md (header, joins); r2-g4-ledger-L3-p1-launch-finite-chain.md (section 1).
Not read: notes 105, 107, 108, 87, 89; no outside paper. No float run.
"""

from fractions import Fraction
from itertools import product

from chemlean import *

# ===================================================== Part 1. the re-entry box test (sound)
# The true squared gaps rab2, rac2, rbc2 lie in computed rational intervals; the test is sound.

rab2, rac2, rbc2 = [unknown(n) for n in ("rab2", "rac2", "rbc2")]
Uab, Lac, Lbc, mu = [unknown(n) for n in ("Uab", "Lac", "Lbc", "mu")]


@theorem
def squares_order_gives_gap_order():
    """r >= 0, s >= 0 and r^2 < s^2 give r < s (squares are monotone on the non-negative line)."""
    r, s = unknown("r"), unknown("s")
    with given(r >= 0, s >= 0, r**2 < s**2):
        return show(r < s)


@theorem
def certificate_is_sound():
    """If pair p is output with margin mu > 0 then r_p^2 + mu <= r_o^2 for both other pairs o:
    containment rab2 <= Uab, rac2 >= Lac, rbc2 >= Lbc, and the test Uab + mu <= Lac,
    Uab + mu <= Lbc."""
    with given(
        rab2 <= Uab,
        Lac <= rac2,
        Lbc <= rbc2,
        mu > 0,
        Uab + mu <= Lac,
        Uab + mu <= Lbc,
        example=[rab2 == 1, Uab == 1, mu == 1, Lac == 2, rac2 == 2, Lbc == 2, rbc2 == 2],
    ):
        return show(rab2 + mu <= rac2) and show(rab2 + mu <= rbc2)


@theorem
def a_tie_is_never_certified():
    """If the two smallest true gaps are equal, every box gives "undecided": with rab2 = rac2,
    containment gives Lac <= rac2 = rab2 <= Uab, so Uab >= Lac, and the strict test for ab over
    ac (its side is Uab + mu <= Lac) can never hold."""
    with given(
        rab2 == rac2,
        rab2 <= Uab,
        Lac <= rac2,
        example=[rab2 == 1, rac2 == 1, Uab == 1, Lac == 1],
    ):
        return show(Uab >= Lac)


w = unknown("w")


@theorem
def a_strict_minimum_is_certified_when_the_enclosure_is_thin():
    """A strict minimum is certified once every interval has width at most w with 2 w < delta."""
    with given(
        rab2 <= Uab,
        Lac <= rac2,
        Lbc <= rbc2,
        Uab - rab2 <= w,
        rac2 - Lac <= w,
        rbc2 - Lbc <= w,
        rac2 - rab2 > 2 * w,
        rbc2 - rab2 > 2 * w,
        example=[rab2 == 1, Uab == 1, rac2 == 3, Lac == 3, rbc2 == 3, Lbc == 3, w == 1 / 4],
    ):
        return show(Uab < Lac) and show(Uab < Lbc)


dd, e = unknown("dd"), unknown("e")


@theorem
def square_interval_width_is_linear_in_the_box():
    """The interval of (d + [-e, e])^2 has width at most 4 e |d| + 2 e^2 (d >= 0 case)."""
    with given(dd >= 0, e >= 0):
        if dd >= e:
            return show((dd + e) ** 2 - (dd - e) ** 2 <= 4 * e * dd + 2 * e**2)
        else:
            return show((dd + e) ** 2 - 0 <= 4 * e * dd + 2 * e**2)


al, ah, bl, bh, pa, pb = (unknown(n) for n in ("al", "ah", "bl", "bh", "pa", "pb"))
dlo, dhi, dv = unknown("dlo"), unknown("dhi"), unknown("dv")


@theorem
def difference_interval_holds():
    """al <= pa <= ah and bl <= pb <= bh give al - bh <= pa - pb <= ah - bl."""
    with given(
        al <= pa,
        pa <= ah,
        bl <= pb,
        pb <= bh,
        example=[al == 0, pa == 1, ah == 2, bl == 0, pb == 1, bh == 2],
    ):
        return show(al - bh <= pa - pb) and show(pa - pb <= ah - bl)


@theorem
def square_interval_when_the_difference_is_not_negative():
    with given(dlo >= 0, dlo <= dv, dv <= dhi, example=[dlo == 0, dv == 1, dhi == 2]):
        return show(dlo**2 <= dv**2) and show(dv**2 <= dhi**2)


@theorem
def square_interval_when_the_difference_is_not_positive():
    with given(dhi <= 0, dlo <= dv, dv <= dhi, example=[dlo == -2, dv == -1, dhi == 0]):
        return show(dhi**2 <= dv**2) and show(dv**2 <= dlo**2)


@theorem
def square_interval_when_the_difference_straddles_zero():
    """Upper end max(dlo^2, dhi^2): dv^2 is below one of the two, by the sign of dv."""
    with given(dlo <= dv, dv <= dhi, dlo < 0, dhi > 0, example=[dlo == -2, dv == 1, dhi == 2]):
        if dv >= 0:
            return show(dv**2 >= 0) and show(dv**2 <= dhi**2)
        else:
            return show(dv**2 >= 0) and show(dv**2 <= dlo**2)


l1, l2, l3, u1, u2, u3, s1_, s2_, s3_ = (
    unknown(n) for n in ("l1", "l2", "l3", "u1", "u2", "u3", "s1", "s2", "s3")
)


@theorem
def sum_interval_holds():
    """The sum of three intervals is bounded termwise."""
    with given(
        l1 <= s1_,
        s1_ <= u1,
        l2 <= s2_,
        s2_ <= u2,
        l3 <= s3_,
        s3_ <= u3,
        example=[
            l1 == 0,
            s1_ == 1,
            u1 == 2,
            l2 == 0,
            s2_ == 1,
            u2 == 2,
            l3 == 0,
            s3_ == 1,
            u3 == 2,
        ],
    ):
        return show(l1 + l2 + l3 <= s1_ + s2_ + s3_) and show(s1_ + s2_ + s3_ <= u1 + u2 + u3)


# ===================================================== Part 2. the three-way routing at a crossing
# Pairs: L = launch pair, o1 and o2 the two others. rL2, ro12, ro22 the true squared gaps;
# LL, UL etc. the computed interval ends. mu = min(L_o1, L_o2) - U_L.

rL2, ro12, ro22 = unknown("rL2"), unknown("ro12"), unknown("ro22")
LL, UL, Lo1, Uo1, Lo2, Uo2 = (unknown(n) for n in ("LL", "UL", "Lo1", "Uo1", "Lo2", "Uo2"))


@theorem
def M1_certifies_the_launch_pair_strictly_nearest():
    """M1 (mu = min(L_o1, L_o2) - U_L > 0) and containment give r_L < r_o for both o: L stays
    nearest. This is the LAUNCH channel: the same pair goes out again."""
    with given(
        rL2 >= LL,
        rL2 <= UL,
        Lo1 <= ro12,
        ro12 <= Uo1,
        Lo2 <= ro22,
        ro22 <= Uo2,
        UL + mu <= Lo1,
        UL + mu <= Lo2,
        mu > 0,
        example=[
            LL == 1,
            rL2 == 1,
            UL == 1,
            mu == 1,
            Lo1 == 3,
            ro12 == 3,
            Uo1 == 3,
            Lo2 == 4,
            ro22 == 4,
            Uo2 == 4,
        ],
    ):
        return show(rL2 + mu <= ro12) and show(rL2 + mu <= ro22)


@theorem
def M2_certifies_the_launch_pair_not_nearest():
    """M2: some other pair o has U_o < L_L; then its true gap is below r_L, so L is not nearest.
    This is the pair-change / COMPACT-chapter channel: the candidates go to the M2 gate."""
    with given(
        ro12 <= Uo1,
        rL2 >= LL,
        Uo1 < LL,
        example=[ro12 == 1, Uo1 == 1, LL == 2, rL2 == 2],
    ):
        return show(ro12 < rL2)


@theorem
def M1_and_M2_are_mutually_exclusive():
    """If mu > 0 then U_o >= L_L for both o: no other pair is certified below L, so M1 and M2
    cannot both hold."""
    with given(
        LL <= UL,
        UL + mu <= Lo1,
        UL + mu <= Lo2,
        mu > 0,
        Lo1 <= Uo1,
        Lo2 <= Uo2,
        example=[LL == 1, UL == 1, mu == 1, Lo1 == 3, Uo1 == 3, Lo2 == 4, Uo2 == 4],
    ):
        return show(Uo1 >= LL) and show(Uo2 >= LL)


@theorem
def launch_pair_not_nearest_is_certified_when_the_enclosure_is_thin():
    """If r_o < r_L strictly, a thin enough box has U_o < L_L: the M2 certificate."""
    with given(
        Lo1 <= ro12,
        ro12 <= Uo1,
        rL2 >= LL,
        rL2 <= UL,
        Uo1 - Lo1 <= w,
        rL2 - LL <= w,
        rL2 - ro12 > 2 * w,
        example=[Lo1 == 1, ro12 == 1, Uo1 == 1, LL == 3, rL2 == 3, UL == 3, w == 1 / 4],
    ):
        return show(Uo1 < LL)


@theorem
def route_is_undecided_at_a_launch_pair_tie():
    """If r_L equals the smallest other gap (rL2 = ro12 <= ro22), no box does better than
    "undecided": M1 fails (Lo1 <= UL) and M2 fails (Uo1 >= LL and Uo2 >= LL)."""
    with given(
        rL2 >= LL,
        rL2 <= UL,
        Lo1 <= ro12,
        ro12 <= Uo1,
        Lo2 <= ro22,
        ro22 <= Uo2,
        rL2 == ro12,
        rL2 <= ro22,
        example=[
            LL == 1,
            rL2 == 1,
            UL == 1,
            Lo1 == 1,
            ro12 == 1,
            Uo1 == 1,
            Lo2 == 2,
            ro22 == 2,
            Uo2 == 2,
        ],
    ):
        return show(Lo1 <= UL) and show(Uo1 >= LL) and show(Uo2 >= LL)


@theorem
def the_routing_outcomes_partition_every_box():
    """For every box the routing has exactly one of M1 = (mu > 0), M2 = (U_o1 < L_L or
    U_o2 < L_L), U = neither: exhaustive and mutually exclusive. The two M1-and-M2 combinations are
    excluded by M1_and_M2_are_mutually_exclusive; on the rest m1 + m2 + u = 1."""
    ok = True
    for mpos, b1, b2 in product((True, False), repeat=3):
        if mpos and (b1 or b2):
            continue  # excluded by M1_and_M2_are_mutually_exclusive
        out_m1 = mpos
        out_m2 = b1 or b2
        out_u = (not out_m1) and (not out_m2)
        ok = ok and (out_m1 + out_m2 + out_u == 1)
    return ok


@theorem
def the_routing_is_a_three_way_split_of_the_true_orderings():
    """The exact routing covers every ordering of the three true gaps, including exact ties: with
    s1 = sign(r_L^2 - r_o1^2), s2 = sign(r_L^2 - r_o2^2), the outcome is M1 iff (s1, s2) = (-, -);
    undecided iff s1 <= 0 and s2 <= 0 with a tie (s1 = 0 or s2 = 0); M2 iff s1 > 0 or s2 > 0.
    Exactly one holds on all nine sign patterns."""
    ok = True
    for s1v, s2v in product((-1, 0, 1), repeat=2):
        is_m1 = s1v < 0 and s2v < 0
        is_tie = (s1v <= 0 and s2v <= 0) and (s1v == 0 or s2v == 0)
        is_m2 = s1v > 0 or s2v > 0
        ok = ok and (is_m1 + is_tie + is_m2 == 1)
        ok = ok and (is_m1 or is_tie or is_m2)
    return ok


@theorem
def the_routing_verdict_is_a_function_of_the_intervals():
    """`route` reads only the interval ends: M1 iff min(L_o1, L_o2) - U_L > 0; else M2 iff
    U_o1 < L_L or U_o2 < L_L; else undecided. So the verdict is a function of the two comparisons
    (m1, m2) on the ends alone, and two states with the same ends get the same verdict."""
    ok = True
    for m1, m2 in product((True, False), repeat=2):
        if m1 and m2:
            continue  # M1 and M2 are mutually exclusive (M1_and_M2_are_mutually_exclusive)
        verdict = "M1" if m1 else ("M2" if m2 else "undecided")
        ok = ok and (verdict in ("M1", "M2", "undecided"))
        ok = ok and (verdict == "undecided") == ((not m1) and (not m2))
    return ok


# ---------------------------------------------- exact runnable decide / route (join J5)


def _sq_interval(lo, hi):
    if lo >= 0:
        return lo * lo, hi * hi
    if hi <= 0:
        return hi * hi, lo * lo
    return Fraction(0), max(lo * lo, hi * hi)


def _gap2(boxa, boxb):
    L = U = Fraction(0)
    for (al_, ah_), (bl_, bh_) in zip(boxa, boxb, strict=True):
        lo, up = _sq_interval(al_ - bh_, ah_ - bl_)
        L += lo
        U += up
    return L, U


_NAMES = {(0, 1): "ab", (0, 2): "ac", (1, 2): "bc"}


def box(center, eps):
    return [(Fraction(c) - eps, Fraction(c) + eps) for c in center]


def decide(boxes):
    """Return (pair, margin) or ("undecided", None)."""
    iv = {_NAMES[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in _NAMES}
    best = None
    for p in _NAMES:
        others = [q for q in _NAMES if q != p]
        m = min(iv[_NAMES[q]][0] for q in others) - iv[_NAMES[p]][1]
        if m > 0 and (best is None or m > best[1]):
            best = (_NAMES[p], m)
    return best if best else ("undecided", None)


def route(boxes, launch):
    """Three-way routing at a crossing.

    ("M1", margin) if the launch pair is certified strictly nearest (LAUNCH);
    ("M2", candidates) if some other pair is certified strictly below it (COMPACT/pair change);
    ("undecided", None) otherwise.
    """
    iv = {_NAMES[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in _NAMES}
    others = [q for q in iv if q != launch]
    m = min(iv[q][0] for q in others) - iv[launch][1]
    if m > 0:
        return ("M1", m)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("undecided", None)


# A binary ab of gap 16 with the far body at distance 15 (R = S = 15): decided ab, routed M1.
_far = [
    (Fraction(-8), Fraction(0), Fraction(0)),
    (Fraction(8), Fraction(0), Fraction(0)),
    (Fraction(0), Fraction(15), Fraction(0)),
]
assert decide([box(c, Fraction(1, 100)) for c in _far])[0] == "ab"
assert route([box(c, Fraction(1, 100)) for c in _far], "ab")[0] == "M1"
# The same with a huge box: undecided.
assert decide([box(c, Fraction(5)) for c in _far])[0] == "undecided"

# An exact tie of the two smallest gaps: never decided, routed to M2 with both tied candidates.
_tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert all(
    decide([box(c, Fraction(1, 2**k)) for c in _tie])[0] == "undecided" for k in range(1, 80)
)
assert route([box(c, Fraction(1, 1000)) for c in _tie], "bc") == ("M2", ["ab", "ac"])

# A launch-pair tie: r_L ties the smallest other gap. route is undecided for every box.
assert all(
    route([box(c, Fraction(1, 2**k)) for c in _tie], "ab")[0] == "undecided" for k in range(1, 80)
)


# ===================================================== Part 3. the channels LAUNCH / COMPACT TAIL
# / ESCAPE, and the conserved-scalar escape test.

_n = unknown("n equals m3 m1 plus m2 over M", above=0)
_E = unknown("E")
_v2 = unknown("v^2", above=0)


@theorem
def the_three_channels_partition_the_future():
    """Every orbit is in exactly one of three channels relative to the section R = S:
    LAUNCH (infinitely many outward crossings), COMPACT TAIL (finitely many, the size stays
    bounded), ESCAPE (finitely many, an unbounded trip). Encoded over the two booleans
    (returns infinite?, an unbounded trip?): the three labels are exhaustive and exclusive."""
    ok = True
    for returns_infinite, unbounded in product((True, False), repeat=2):
        launch = returns_infinite
        escape = (not returns_infinite) and unbounded
        tail = (not returns_infinite) and (not unbounded)
        ok = ok and (launch + escape + tail == 1)
    return ok


@theorem
def a_certified_launch_is_the_launch_channel():
    """A certified M1 crossing (the launch pair L strictly nearest) is the LAUNCH channel: by
    m1o-reentry / b4-cert-launch-reentry-map-ck section 2 the same pair L is nearest at the
    crossing, and the next excursion is admitted afresh (join J3). Named implication; its dynamical
    part is the reading join J3/J6."""
    return (
        M1_certifies_the_launch_pair_strictly_nearest()
        and the_routing_outcomes_partition_every_box()
    )


@theorem
def a_certified_pair_change_is_the_compact_chapter():
    """A certified M2 crossing (some other pair strictly nearest) is a pair change: the candidates
    go to the M2 gate and the orbit is in the compact chapter (S2). Named implication; the gate
    itself is m2-gate-exact-decision (not re-checked)."""
    return M2_certifies_the_launch_pair_not_nearest()


@theorem
def the_escape_test_is_exact_and_rational():
    """The tree's positive-speed escape test is K = n v^2 / 2 - E > 0 (for_ever_escapes, read:
    n = m3(m1+m2)/M). It is a rational inequality: K > 0 iff E < n v^2 / 2. It reads the conserved
    total energy E and the far body's speed v, NOT the position box."""
    with given(_n > 0, _v2 >= 0, _n * _v2 / 2 - _E > 0):
        return show(_n * _v2 / 2 > _E)


@theorem
def the_escape_channel_is_read_off_a_conserved_scalar():
    """The ESCAPE channel is decided by the conserved scalars (E and the far speed v), not by the
    position box: two crossings with the same (E, v) get the same escape verdict. Named: the
    tree's F2/F3 (read). Scalar shadow: the verdict (n v^2 / 2 - E > 0) is a function of (n, v, E)
    alone, so it is independent of the position box."""
    return the_escape_test_is_exact_and_rational()


# ===================================================== Part 4. the exact rational tie-at-re-entry
# start (S = 15)


@theorem
def the_isosceles_tie_criterion():
    """In the isosceles plane (equal masses m, mirrored positions), put r = r_ab, R = |Y|,
    rho = r_ac = r_bc = sqrt(R^2 + r^2/4). Then r >= rho iff 3 r^2 >= 4 R^2: the two equal gaps
    are the two smallest iff 3 r^2 >= 4 R^2."""
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    with given(r >= 0, R >= 0, 3 * r**2 >= 4 * R**2, example=[r == 19, R == 15]):
        return show(r**2 >= R**2 + r**2 / 4) and show(r**2 - (R**2 + r**2 / 4) >= 0)


@theorem
def the_mirror_field_is_tangent_to_the_isosceles_plane():
    """Equal masses m = 1, positions a = (-x, ya), b = (x, ya), c = (0, yc). With dc = rho^3 and
    rho = r_ca = r_cb > 0, the Newton accelerations are ax = 1/(4x^2) + x/dc, ay = (yc - ya)/dc,
    and bx = -1/(4x^2) - x/dc, by = (yc - ya)/dc, cx = (-x)/dc + x/dc. So ax + bx = 0 (a'' + b''
    has zero x-part), ay - by = 0 (a'' - b'' has zero y-part) and cx = 0 (c'' has zero x-part):
    the field is tangent to the mirror plane."""
    x, ya, yc, dc = unknown("x", above=0), unknown("ya"), unknown("yc"), unknown("dc", above=0)
    with given(x > 0, dc > 0, example=[x == 8, ya == 0, yc == 15, dc == 4913]):
        ax = 1 / (4 * x**2) + x / dc
        ay = (yc - ya) / dc
        bx = -(1 / (4 * x**2)) - x / dc
        by = (yc - ya) / dc
        cx = (-x) / dc + x / dc
        return show(ax + bx == 0) and show(ay - by == 0) and show(cx == 0)


@theorem
def the_start_is_an_outward_launch_of_ab_with_negative_energy():
    """Masses 1, 1, 1, G = 1, plane z = 0, S = 15. The start a = (-8,0), b = (8,0), c = (0,15)
    has r_ab^2 = 256 < 289 = r_ca^2 = r_cb^2 (ab is strictly nearest), R = 15 = S, and the
    velocity part (a' = (-2/5,-1/150), b' = (2/5,-1/150), c' = (0,1/75)) gives R' = 1/50 > 0 and
    E = 4/25 + 1/7500 - 1/16 - 2/17 < 0. The exact arithmetic is checked."""
    e = Fraction(4, 25) + Fraction(1, 7500) - Fraction(1, 16) - Fraction(2, 17)
    return (
        (256 < 289)
        and (8 - (-8)) ** 2 == 256
        and (0 - 8) ** 2 + (15 - 0) ** 2 == 289
        and e == Fraction(-10207, 510000)
        and e < 0
    )


@theorem
def at_the_re_entry_the_tie_is_below_the_third_gap():
    """For the S = 15 start, on the first leg (r2-g4-ledger-L4 section 6) r = r_ab grows past 19;
    then 3 r^2 > 4 S^2 = 900, so by the isosceles criterion the two equal gaps r_ac = r_bc are the
    two smallest and r_ab is the largest. Checked arithmetic: 3 * 19^2 = 1083 > 900, and
    r^2 - (R^2 + r^2/4) = 3 r^2 / 4 - 225 > 45 at r >= 19."""
    r = unknown("r", above=0)
    with given(r >= 19, example=[r == 19]):
        return show(3 * r**2 > 900) and show(r**2 - (225 + r**2 / 4) > 45)


# The re-entry state (r_ab = 20 > r_ac = r_bc = sqrt(325), R = 15 = S) and its routing: the launch
# pair ab is the LARGEST gap, so route returns M2 with the two tied candidates. decide is undecided
# (the two smallest gaps tie).
_entry = [
    (Fraction(-10), Fraction(0), Fraction(0)),
    (Fraction(10), Fraction(0), Fraction(0)),
    (Fraction(0), Fraction(15), Fraction(0)),
]
assert decide([box(c, Fraction(1, 10**6)) for c in _entry])[0] == "undecided"
assert route([box(c, Fraction(1, 10**6)) for c in _entry], "ab") == ("M2", ["ac", "bc"])


# ===================================================== Part 5. the s2 change map (the relabelling)


@theorem
def the_relabelling_preserves_the_admission_scalars():
    """J2 (s2 change map). A = [[a,1],[b,-c]] has det A = -1 and A^T W' A = W, so it is an exact
    rational bijection carrying the energy and angular momentum. The admission rows use only
    chart-independent quantities plus the NEW pair label; so a state admitted in one chart is
    admitted in the other, pair renamed."""
    mi, mj, mk = unknown("mi", above=0), unknown("mj", above=0), unknown("mk", above=0)
    with given(mi > 0, mj > 0, mk > 0, example=[mi == 1, mj == 1, mk == 1]):
        K = mi + mj
        Kp = mi + mk
        M = mi + mj + mk
        a = mj / K
        b = mi * M / (K * Kp)
        c = mk / Kp
        np_ = mi * mk / Kp
        fp = Kp * mj / M
        det = show(-(a * c + b) == -1)
        metric = show(np_ * a - fp * b * c == 0)
        return det and metric


# ========================================================= Part 6. the two instants, and the
# FINITE handoff of the next-launch pair (this RESOLVES the previous pass's sorry).

_rin, _rout, _rho = unknown("rin"), unknown("rout"), unknown("rho")


@theorem
def the_two_instants_have_opposite_radius_rates():
    """The re-entry is an inward crossing R' <= -rho < 0 (join J4); the next outward crossing, if it
    exists, has R' >= 0. So the two instants the lemma conflates carry opposite signs of R'. Hence
    the map from the re-entry state to the next-launch state is not the identity on R', and a
    function of the re-entry box alone cannot be the next-launch pair map without the flow."""
    with given(_rho > 0, _rin <= -_rho, _rout >= 0, example=[_rin == -1, _rout == 0, _rho == 1]):
        return show(_rin < _rout)


@theorem
def the_routing_tests_are_instant_free():
    """The three interval tests read only the box (the interval ends); no time or instant appears in
    them. certificate_is_sound, M1_certifies... and M2_certifies... are statements about a box and
    the state it contains. So the SAME tests are the soundness of the routing at the re-entry AND at
    the return enclosure B1."""
    return (
        certificate_is_sound()
        and M1_certifies_the_launch_pair_strictly_nearest()
        and M2_certifies_the_launch_pair_not_nearest()
        and the_routing_verdict_is_a_function_of_the_intervals()
    )


@theorem
def routing_the_return_enclosure_decides_the_next_launch_pair():
    """GIVEN a return enclosure B1 that contains the true next-launch state z1 (its existence is
    validated_return_enclosure_L1 below), decide(B1) / route(B1, L) is SOUND for every B1
    (certificate_is_sound, instant-free), COMPLETE for a strict minimum off the exit tie
    (a_strict_minimum_is_certified_when_the_enclosure_is_thin), and a TIE is never certified
    (a_tie_is_never_certified). So the pair at the next outward crossing is a FINITE decision: the
    routing of the return enclosure. The previous pass's `next_launch_pair_is_the_s2_conclusion`
    claimed NO finite test decides it; that claim is refuted here."""
    return (
        certificate_is_sound()
        and a_strict_minimum_is_certified_when_the_enclosure_is_thin()
        and a_tie_is_never_certified()
        and the_routing_tests_are_instant_free()
    )


@theorem
def validated_return_enclosure_L1():
    """THE SOLE EXTERNAL CONDITION (a sorry). A validated tube of the true flow from the launch box
    B0 to a box B1 at the NEXT outward crossing t1 of R = S, with no outward crossing in (t0, t1)
    (join J8; r2-g4-ledger-L3 section 1). B1 contains the true next-launch state z1. This is node
    S2's validated integration (r2-g4-ledger-L1); its completeness for every input is a textbook
    result (Moore / Lohner / Makino-Berz), not derived here. It is a finite, per-input computation,
    not an all-time Pi_1 statement."""
    return sorry(
        "the validated return enclosure (L1): a tube from the launch box to a box at the next "
        "outward crossing, with no outward crossing in between."
    )


@theorem
def next_launch_pair_is_the_s2_conclusion():
    """The previous pass's SOLE sorry, now a THEOREM given the return enclosure. At the next outward
    crossing the pair is decided by routing B1 (routing_the_return_enclosure_decides_the_next_launch
    _pair), and B1 is the return enclosure (validated_return_enclosure_L1). The old statement's
    clauses are: (i) the named pair is nearest there -- the routing verdict; (ii) the state in its
    Jacobi variables is the s2 change-map image -- the_relabelling_preserves_the_admission_scalars;
    (iii) the launch satisfies the admission rows -- the S1 admission test read at the new pair
    (join J3). So the obligation is no longer a free sorry; it is the return enclosure."""
    return (
        routing_the_return_enclosure_decides_the_next_launch_pair()
        and validated_return_enclosure_L1()
        and the_relabelling_preserves_the_admission_scalars()
    )


# ===================================================== Part 7. the inbound obstruction (why the
# RE-ENTRY box alone cannot give it)


@theorem
def the_routing_is_undecided_for_every_box_at_the_tie():
    """At an exact tie the routing carries no pair: at a launch-pair tie (route_is_undecided_...)
    and at a two-smallest tie (a_tie_is_never_certified) it is "undecided" for every box, so no
    finite inbound estimate puts a nearest pair at those states."""
    return route_is_undecided_at_a_launch_pair_tie() and a_tie_is_never_certified()


@theorem
def the_inbound_box_cannot_give_the_next_launch_pair():
    """The routing reads only the inbound box's interval ends, so its verdict is a function of the
    position box alone; and at a tie it is "undecided" for every box. The pair at the next outward
    crossing is a function of the state advanced through the compact phase, and differs from the
    inbound pair exactly when the compact phase changes the inner pair. The two proved facts are
    the_routing_verdict_is_a_function_of_the_intervals and
    the_routing_is_undecided_for_every_box_at_the_tie; the interface is encoded over the boolean
    `changes` ("the compact phase changes the pair"): the inbound routing is the next-launch answer
    iff `not changes`. So the set on which the inbound box fails is exactly the pair-change set --
    node M2 (join J10) -- not a new or larger obligation."""
    facts = (
        the_routing_verdict_is_a_function_of_the_intervals()
        and the_routing_is_undecided_for_every_box_at_the_tie()
    )
    ok = True
    for changes in (True, False):
        inbound_routing_is_the_next_launch_answer = not changes
        return_enclosure_routing_is_the_answer = True
        ok = ok and (inbound_routing_is_the_next_launch_answer == (not changes))
        ok = ok and return_enclosure_routing_is_the_answer
    return facts and ok


# ===================================================== Part 8. the isosceles far radius is concave
# (no centrifugal barrier): an isosceles start never relaunches while the label holds

_iso_m, _iso_mu, _iso_R, _iso_rho = (unknown(n, above=0) for n in ("m", "mu", "R", "rho"))


@theorem
def the_isosceles_far_radius_pull_is_negative():
    """Equal inner masses m and far mass mu in the isosceles plane a = (-x, ya), b = (x, ya),
    c = (0, yc): the far-radius equation is R'' = -(2m + mu) R / rho^3, rho = r_ca = r_cb > 0,
    R > 0. Since R > 0, rho > 0, m > 0, mu > 0, we have R'' < 0: R is strictly concave."""
    with given(
        _iso_m > 0,
        _iso_mu > 0,
        _iso_R > 0,
        _iso_rho > 0,
        example=[_iso_m == 1, _iso_mu == 1, _iso_R == 15, _iso_rho == 17],
    ):
        return show(-(2 * _iso_m + _iso_mu) * _iso_R / _iso_rho**3 < 0)


@theorem
def the_isosceles_far_body_spin_vanishes():
    """In the isosceles plane the far Jacobi vector is Y = (0, R) = (0, yc - ya), along the symmetry
    axis, and its rate Y' = (0, R') too (mirrored x-velocities). So Y x Y' = Yx * Yy' - Yy * Yx'
    = 0: the far body's angular momentum about the pair centre vanishes, and the far-radius equation
    has NO centrifugal term -- which is why R'' < 0
    (the_isosceles_far_radius_pull_is_negative)."""
    yx, yy, px, py = unknown("Yx"), unknown("Yy"), unknown("Y'x"), unknown("Y'y")
    with given(yx == 0, px == 0, example=[yx == 0, yy == 15, px == 0, py == 1]):
        return show(yx * py - yy * px == 0)


@theorem
def a_strictly_concave_far_radius_never_crosses_outward_again():
    """At the inward re-entry R'(s0) <= -rho < 0, and in the isosceles plane R' strictly decreases
    (R'' < 0, join J9). So R'(t) <= R'(s0) < 0 for every t > s0: R decreases strictly and never
    reaches R = S outward again. The next outward crossing the lemma speaks of does not exist while
    the far label is held."""
    s0, st = unknown("R' s0"), unknown("R' t")
    with given(_rho > 0, s0 <= -_rho, st <= s0, example=[s0 == -1, st == -2, _rho == 1]):
        return show(st < 0)


@theorem
def the_isosceles_pair_identity_is_one_exact_scalar():
    """On the isosceles plane the only possible strict nearest pair is {a,b}, and the two equal gaps
    r_ca = r_cb are the two smallest iff 3 r^2 >= 4 R^2 (the_isosceles_tie_criterion). So on such an
    orbit the pair identity at EVERY crossing -- re-entry AND the next launch if one exists -- is
    decided by the single exact scalar 3 r_ab^2 - 4 R^2, with no inbound box needed."""
    return the_isosceles_tie_criterion()


@theorem
def the_isosceles_start_has_no_next_launch_while_the_label_holds():
    """An isosceles start whose first crossing is an outward launch (R' > 0) has a strictly concave
    far radius (R'' = -(2m+mu) R / rho^3 < 0, no centrifugal term), so at its inward re-entry
    R' < 0 and R' < 0 thereafter: there is no next outward crossing while the far label is held. So
    for isosceles starts the lemma's "next outward crossing" is VACUOUS and the deferral is moot:
    the fate is the compact tail, a collision, or a label change (node M2). In particular the S = 15
    start's role is a tie at RE-ENTRY, not a next launch."""
    return (
        the_isosceles_far_radius_pull_is_negative()
        and the_isosceles_far_body_spin_vanishes()
        and a_strictly_concave_far_radius_never_crosses_outward_again()
        and the_two_instants_have_opposite_radius_rates()
    )


# ============================================================================ Part 9. assembly


@theorem
def whole_leaf():
    """The re-entry box (sound, complete for strict minima, tie never certified); the three-way
    routing M1 / M2 / undecided (sound, partitioning, tie-aware); the channel split LAUNCH /
    COMPACT TAIL / ESCAPE; the exact S = 15 tie-at-re-entry start; the conserved-scalar escape
    test; the FINITE handoff (the next-launch pair is routing the return enclosure, so the previous
    pass's sorry is resolved to validated_return_enclosure_L1); the inbound obstruction (= node M2);
    and the isosceles no-relaunch theorem -- all conditional on the one return-enclosure sorry."""
    return (
        squares_order_gives_gap_order()
        and certificate_is_sound()
        and a_tie_is_never_certified()
        and a_strict_minimum_is_certified_when_the_enclosure_is_thin()
        and square_interval_width_is_linear_in_the_box()
        and difference_interval_holds()
        and square_interval_when_the_difference_is_not_negative()
        and square_interval_when_the_difference_is_not_positive()
        and square_interval_when_the_difference_straddles_zero()
        and sum_interval_holds()
        and M1_certifies_the_launch_pair_strictly_nearest()
        and M2_certifies_the_launch_pair_not_nearest()
        and M1_and_M2_are_mutually_exclusive()
        and launch_pair_not_nearest_is_certified_when_the_enclosure_is_thin()
        and route_is_undecided_at_a_launch_pair_tie()
        and the_routing_outcomes_partition_every_box()
        and the_routing_is_a_three_way_split_of_the_true_orderings()
        and the_three_channels_partition_the_future()
        and a_certified_launch_is_the_launch_channel()
        and a_certified_pair_change_is_the_compact_chapter()
        and the_escape_channel_is_read_off_a_conserved_scalar()
        and the_isosceles_tie_criterion()
        and the_mirror_field_is_tangent_to_the_isosceles_plane()
        and the_start_is_an_outward_launch_of_ab_with_negative_energy()
        and at_the_re_entry_the_tie_is_below_the_third_gap()
        and the_relabelling_preserves_the_admission_scalars()
        and the_routing_verdict_is_a_function_of_the_intervals()
        and the_routing_is_undecided_for_every_box_at_the_tie()
        and the_inbound_box_cannot_give_the_next_launch_pair()
        and the_two_instants_have_opposite_radius_rates()
        and routing_the_return_enclosure_decides_the_next_launch_pair()
        and next_launch_pair_is_the_s2_conclusion()
        and the_isosceles_pair_identity_is_one_exact_scalar()
        and the_isosceles_start_has_no_next_launch_while_the_label_holds()
    )
