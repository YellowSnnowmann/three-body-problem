"""Leaf b4-s1-excursions-l4-pair-interface: the re-entry box, the exhaustive three-way
routing, and the sole S2 interface.

Group s1-excursions, residual s1-excursions-r32 of B-NONH-AUDIT.md section 3
("L4 pair identity"). This file supersedes the interface half of
r2-g4-ledger-L4-reentry-pair-identity-handoff.md, and it states the one external
obligation (S2) that the next S1 excursion and the L4 handoff both wait on.

WHAT THIS PROGRAM CHECKS (scalar algebra only; chemlean has no vectors):
  * the re-entry box test is sound for every rational box (difference, square, sum intervals);
  * a strict minimum is certified by a thin enough box; a tie is never certified;
  * the three-way routing M1 / M2 / undecided is sound, its three outcomes partition every
    box (exhaustive), M1 and M2 are mutually exclusive, and it handles exact ties;
  * the routing is undecided exactly at a launch-pair tie (r_L equal to the smallest other gap);
  * the S2 launch rows are the S1 admission test, read in the Jacobi variables of p*.

THE SOLE EXTERNAL OBLIGATION is the S2 conclusion `s2_next_launch_conclusion`, a `sorry`:
  at the next OUTWARD crossing of R = S (after the compact phase), the named pair p* is
  nearest, the Jacobi variables are correctly relabelled (s2 change map), and the launch
  satisfies the admission rows. It is node S2 plus the H-jump hypothesis of
  s2-transversal-exit-section. It is NOT proved here. No estimate at the inbound crossing
  gives it: the compact phase intervenes. The program proves only that, once supplied, it
  instantiates the next S1 excursion and the L4 handoff.

Joins by reading (no program checks them; the .md lists them in full):
  J1  vectors are components: each scalar theorem below is about one component, and the
      identification with the Jacobi gaps and vectors is read (as in s1-far-gaps-and-pair-identity).
  J2  the s2 change map (s2-jacobi-change-map): the map (q,Y) -> (q',Y') is the exact rational
      matrix A = [[a,1],[b,-c]], det = -1, A^T W' A = W. It relabels the pair. The energy,
      angular momentum and masses are the same in both charts; the inner gap is renamed.
  J3  the S1 admission test (s1-compact-launch-set-interval-validation section 2): an admitted
      launch keeps every gap >= d_adm for the whole excursion. Used, not re-checked.
  J4  re-entry is an inward crossing R = S, R' < 0 (b4-s1-excursions-reentry-ck-shear, Lemma T).
  J5  the code `decide`/`route` computes exactly the intervals whose containment the theorems
      prove; read the code against the cases.

Sources read for this file: LEAF_B.md; CONTINUE.md; leaves/README.md; leaves/ROUND2.md;
leaves/B-NONH-AUDIT.md sections 3 and 4; r2-g4-ledger-L4-reentry-pair-identity-handoff.md (all);
c5-s2tail-B3-admission-uses-only-the-turn-state.md (sections 2-4); s1-compact-launch-set-
interval-validation.md (all); s2-jacobi-change-map.md (all); s1-far-gaps-and-pair-identity.md;
b4-s1-excursions-reentry-ck-shear.md (sections 1, 2, 9); b4-s1-excursions-window-admission.md.
Not read: notes 105, 107, 108; no outside paper. No float run.
"""

from fractions import Fraction
from itertools import product

from chemlean import *

# ============================================================================ Part 0. the gap test
# True squared gaps rab2, rac2, rbc2 lie in computed rational intervals; the test is sound.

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
    """If pair p is output with margin mu > 0 then r_p^2 + mu <= r_o^2 for both other pairs o.

    Containment rab2 <= Uab, rac2 >= Lac, rbc2 >= Lbc; test Uab + mu <= Lac and Uab + mu <= Lbc.
    """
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
    """If the two smallest true gaps are equal, every box gives "undecided".

    With rab2 = rac2, containment gives Lac <= rac2 = rab2 <= Uab, so Uab >= Lac: the test for
    ab over ac can never hold (its strict side is Uab + mu <= Lac).
    """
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
    """A strict minimum delta = min_o (r_o^2 - r_L^2) > 0 is certified once every interval has
    width at most w with 2 w < delta."""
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


# ----------------------------------------------------- Part 0b. the box test is sound for all boxes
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
    with given(
        dlo >= 0,
        dlo <= dv,
        dv <= dhi,
        example=[dlo == 0, dv == 1, dhi == 2],
    ):
        return show(dlo**2 <= dv**2) and show(dv**2 <= dhi**2)


@theorem
def square_interval_when_the_difference_is_not_positive():
    with given(
        dhi <= 0,
        dlo <= dv,
        dv <= dhi,
        example=[dlo == -2, dv == -1, dhi == 0],
    ):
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


# ===================================================== Part 1. the three-way routing
# Pairs: L = launch pair, o1 and o2 the two others. rL2, ro12, ro22 are the true squared gaps;
# LL, UL etc. the computed interval ends. m = min(L_o1, L_o2) - U_L.

rL2, ro12, ro22 = unknown("rL2"), unknown("ro12"), unknown("ro22")
LL, UL, Lo1, Uo1, Lo2, Uo2 = (unknown(n) for n in ("LL", "UL", "Lo1", "Uo1", "Lo2", "Uo2"))


@theorem
def M1_certifies_the_launch_pair_strictly_nearest():
    """M1 (m = min(L_o1, L_o2) - U_L > 0) and containment give r_L < r_o for both o."""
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
    """M2: some other pair o has U_o < L_L; then its true gap is below r_L, so L is not nearest."""
    with given(
        ro12 <= Uo1,
        rL2 >= LL,
        Uo1 < LL,
        example=[ro12 == 1, Uo1 == 1, LL == 2, rL2 == 2],
    ):
        return show(ro12 < rL2)


@theorem
def M1_and_M2_are_mutually_exclusive():
    """If m > 0 then U_o >= L_L for both o: no other pair is certified below L."""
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
    """If r_L equals the smallest other gap (r_L^2 = r_o1^2 <= r_o2^2), no box does better than
    "undecided": M1 fails (L_o1 <= U_L) and M2 fails (U_o1 >= L_L and U_o2 >= L_L)."""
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
    """For every box the routing has exactly one of M1 = (m > 0), M2 = (U_o1 < L_L or U_o2 < L_L),
    U = neither: exhaustive and mutually exclusive. The combinations with both M1 and M2 are
    excluded by M1_and_M2_are_mutually_exclusive; on the rest out_m1 + out_m2 + out_u = 1."""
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


# ---------------------------------------------------- Part 1b. exact runnable decide / route (J5)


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


def box(center, eps):
    return [(Fraction(c) - eps, Fraction(c) + eps) for c in center]


def decide(boxes):
    """Return (pair, margin) or ("undecided", None)."""
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {p: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    best = None
    for p in names:
        others = [q for q in names if q != p]
        m = min(iv[q][0] for q in others) - iv[p][1]
        if m > 0 and (best is None or m > best[1]):
            best = (names[p], m)
    return best if best else ("undecided", None)


def route(boxes, launch):
    """Three-way routing at re-entry.

    ("M1", margin) if the launch pair is certified strictly nearest;
    ("M2", candidates) if some other pair is certified strictly below it (candidates are the
    pairs the boxes cannot exclude from the minimum);
    ("undecided", None) otherwise.
    """
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {names[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    others = [q for q in iv if q != launch]
    m = min(iv[q][0] for q in others) - iv[launch][1]
    if m > 0:
        return ("M1", m)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("undecided", None)


# a binary 01 of gap 1 with a far body at distance 10: decided 01
far = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
assert decide([box(c, Fraction(1, 100)) for c in far])[0] == "01"
assert route([box(c, Fraction(1, 100)) for c in far], "01")[0] == "M1"
# the same with a huge box: undecided
assert decide([box(c, Fraction(5)) for c in far])[0] == "undecided"

# a strict near tie r01^2 = 1, r02^2 = 1 + 1e-6: decided only once the box is small enough
near = [(0, 0, 0), (1, 0, 0), (Fraction(0), Fraction(1), Fraction(1, 1000))]
assert decide([box(c, Fraction(1, 10**4)) for c in near])[0] == "undecided"
assert decide([box(c, Fraction(1, 10**9)) for c in near])[0] == "01"

# an exact tie of the two smallest gaps: never decided, but routed to M2 with both tied candidates
tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert all(decide([box(c, Fraction(1, 2**k)) for c in tie])[0] == "undecided" for k in range(1, 80))
assert route([box(c, Fraction(1, 1000)) for c in tie], "12") == ("M2", ["01", "02"])

# a launch-pair tie: r_L^2 = r_o1^2 = 1 < r_o2^2 = 2. The launch pair 01 ties the pair 12 at the
# smallest gap; route is undecided for every box.
tieL = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert all(
    route([box(c, Fraction(1, 2**k)) for c in tieL], "01")[0] == "undecided" for k in range(1, 80)
)


# =================================================== Part 2. the S2 interface
# The S2 conclusion is the single external obligation. Everything below is a conditional: GIVEN
# the conclusion, the next S1 excursion and the L4 handoff are instantiated. The conclusion itself
# is NOT proved here.

_kappa = unknown("kappa equals m1 plus m2", above=0)
_d = unknown("d", above=0)
_rho0 = unknown("rho0", above=0)
_S = unknown("S", above=0)
_S1 = unknown("S1", above=0)
_R = unknown("R", above=0)
_Rp = unknown("R' equals dR over dt")
_E = unknown("E")
_r12 = unknown("r12 equals |q|", above=0)
_Ab = unknown("A_bar equals |eps_bar|", above=0)
_eps = unknown("eps_t")
_epsbar = unknown("eps_bar")
_s2 = unknown("|s|^2")
_s0 = unknown("s0 equals |s t_L |")
_Ds = unknown("Delta_s", above=0)


@theorem
def test_two_puts_d_below_the_turning_point():
    """Test 2 (2 |eps_bar| d <= kappa, eps_bar < 0) says d <= kappa/(2 |eps_bar|): d lies in the
    rising part of g."""
    with given(
        _Ab > 0,
        _kappa > 0,
        _d >= 0,
        2 * _Ab * _d <= _kappa,
        example=[_Ab == 1, _kappa == 4, _d == 1],
    ):
        return show(_d <= _kappa / (2 * _Ab))


@theorem
def the_test_curve_is_monotone_up_to_d():
    """S1 Step 6 (scalar core): g(x) = 2 kappa x - 2 A x^2 is increasing on [0, kappa/(2A)]; with
    0 <= r <= d and 2 A d <= kappa, g(r) <= g(d)."""
    r = unknown("r", above=0)
    with given(
        _Ab > 0,
        _kappa > 0,
        _d >= 0,
        r >= 0,
        r <= _d,
        2 * _Ab * _d <= _kappa,
        example=[_Ab == 1, _kappa == 4, _d == 1, r == 1],
    ):
        return show(2 * _kappa * r - 2 * _Ab * r**2 <= 2 * _kappa * _d - 2 * _Ab * _d**2)


@theorem
def the_spin_bound_uses_the_drifted_energy():
    """|s|^2 = 2 eps_t r^2 + 2 kappa r and eps_t <= eps_bar < 0 give |s|^2 <= g(r)."""
    r = unknown("r", above=0)
    with given(
        _eps <= _epsbar,
        r >= 0,
        _s2 == 2 * _eps * r**2 + 2 * _kappa * r,
        example=[_eps == -1, _epsbar == -1, r == 1, _kappa == 1, _s2 == 0],
    ):
        return show(_s2 <= 2 * _epsbar * r**2 + 2 * _kappa * r)


@theorem
def the_pair_is_pressed_above_d():
    """S1 Step 6 conclusion. With r <= d, eps_t <= eps_bar < 0, 2 |eps_bar| d <= kappa and
    |s|^2 = 2 eps_t r^2 + 2 kappa r one gets |s|^2 <= g(d) = 2 kappa d + 2 eps_bar d^2.
    Test 3 gives |s|^2 >= (|s0| - Delta_s)^2 > g(d): a contradiction, so r > d."""
    r = unknown("r", above=0)
    with given(
        _Ab > 0,
        _kappa > 0,
        _d >= 0,
        r >= 0,
        r <= _d,
        2 * _Ab * _d <= _kappa,
        _eps <= _epsbar,
        _epsbar == -_Ab,
        _s2 == 2 * _eps * r**2 + 2 * _kappa * r,
        example=[_Ab == 1, _kappa == 4, _d == 1, r == 1, _eps == -1, _epsbar == -1, _s2 == 6],
    ):
        return show(_s2 <= 2 * _kappa * _d + 2 * _epsbar * _d**2)


@theorem
def the_s2_launch_rows_are_the_s1_admission_test():
    """The S2 conclusion's launch rows (clause iii) ARE the S1 admission test, read in the Jacobi
    variables of p*: test 1 is R = S, R' >= 0, gaps >= d, r12 <= 2 rho0, E < 0; test 2 is
    eps_bar < 0, 2 |eps_bar| d <= kappa; test 3 is |s0| > Delta_s, (|s0| - Delta_s)^2 > g(d).
    Reading them in p*'s variables is the s2 change map (J2). This is the definitional identity
    the S1 excursion and the L4 handoff both consume."""
    return (
        test_two_puts_d_below_the_turning_point()
        and the_test_curve_is_monotone_up_to_d()
        and the_spin_bound_uses_the_drifted_energy()
        and the_pair_is_pressed_above_d()
    )


@theorem
def the_relabelling_preserves_the_admission_scalars():
    """J2 (s2 change map). The map A = [[a,1],[b,-c]] has det A = -1 and A^T W' A = W, so it is an
    exact rational bijection of the state space carrying the energy and angular momentum. The
    admission rows use only chart-independent quantities (E, |R|, gaps, eps, h) together with the
    NEW pair label; so a state admitted in one chart is admitted in the other, pair renamed. The
    two facts below are the determinant and the (1,2) metric identity."""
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


@theorem
def s2_conclusion_instantiates_the_next_s1_excursion():
    """GIVEN the S2 conclusion (its clause iii, in the relabelled variables of p*), the S1
    admission test holds; by s1-compact-launch-set-interval-validation (J3) the whole next
    excursion keeps every gap >= d_adm. So the S2 conclusion instantiates the next S1 excursion.
    The implication is proven; the antecedent is the sorry."""
    return (
        the_s2_launch_rows_are_the_s1_admission_test()
        and the_relabelling_preserves_the_admission_scalars()
    )


@theorem
def s2_conclusion_instantiates_the_l4_handoff():
    """GIVEN the S2 conclusion (its clauses i, ii: the named pair p* is nearest at the next outward
    crossing, and the variables are relabelled), the L4 handoff is re-entered: the next re-entry is
    an inward crossing R = S (J4), so route(., p*) applies with launch pair p* and returns M1 or
    M2. Scalar content: (i) a strictly nearest launch pair yields M1; (ii) a changed pair yields M2
    with the true minimiser among the candidates; (iii) a launch-pair tie is undecided but still
    routed. The conclusion itself is NOT proved here."""
    return (
        M1_certifies_the_launch_pair_strictly_nearest()
        and M2_certifies_the_launch_pair_not_nearest()
        and route_is_undecided_at_a_launch_pair_tie()
        and the_routing_outcomes_partition_every_box()
    )


@theorem
def s2_next_launch_conclusion():
    """S2 CONCL (the SOLE external obligation). At the next OUTWARD crossing of R = S, after the
    compact phase:
      (i)  the named pair p* is the nearest pair at that crossing;
      (ii) the state in the Jacobi variables of p* is the s2 change-map image of the re-entry
           variables (correct relabelling);
      (iii) the launch satisfies the admission rows (R = S, R' >= 0, every gap >= d,
           r(p*) <= 2 rho0, E < 0, eps_bar < 0, 2 |eps_bar| d <= kappa, |s0| > Delta_s,
           (|s0| - Delta_s)^2 > g(d)) and the bounded-window floor of Theorem F.
    NOT proved here. It is node S2 plus the H-jump hypothesis of s2-transversal-exit-section.
    No estimate at the inbound crossing gives it: the compact phase intervenes."""
    return sorry(
        "the nearest pair at the next OUTWARD crossing, its relabelled Jacobi variables, and its "
        "admitted launch: node S2 (with the H-jump hypothesis). Not a function of the inbound "
        "enclosure."
    )


@theorem
def the_inbound_routing_leaves_an_open_undecided_set():
    """The routing at the INBOUND crossing answers a question about that instant (which pair is
    nearest there), and is "undecided" for every box at a launch-pair tie
    (route_is_undecided_at_a_launch_pair_tie) or a two-smallest-gap tie (a_tie_is_never_certified).
    So its answer is not a decision function of the inbound state on those sets, and in any case
    its subject is the inbound instant, not the next launch. The next launch is a later instant
    (after the compact phase) whose pair can differ: that dynamical separation is the reading join
    J2/J4, NOT proved here. This theorem records the two structural facts only."""
    return route_is_undecided_at_a_launch_pair_tie() and a_tie_is_never_certified()


# ============================================================================ Part 3. assembly


@theorem
def whole_leaf():
    """The re-entry box (sound, complete for strict minima, tie never certified), the exhaustive
    three-way routing (sound, partitioning, tie-aware), the S1 and L4 instantiations, and the
    routing-does-not-decide-the-next-launch structural facts -- all conditional on the one S2
    sorry."""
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
        and s2_conclusion_instantiates_the_next_s1_excursion()
        and s2_conclusion_instantiates_the_l4_handoff()
        and the_inbound_routing_leaves_an_open_undecided_set()
        and s2_next_launch_conclusion()
    )
