"""Leaf r2-g4-ledger-L4: pair identity at re-entry, and the handoff to M1 or M2.

Joins made by reading (no program checks them):
- Vectors are three components. Each scalar theorem is about those components. That they are the
  gaps of the lemma is read.
- Soundness of rational interval arithmetic for r_ab^2 (the box test in `decide` below) is read.
  The program runs the test on examples. It does not prove the test sound in general. The
  scalar step after the test is proved (`certificate_is_sound`).
- The set where two gaps tie is a smooth hypersurface where no gap is zero, and its preimage under
  the analytic Poincare map is nowhere dense: hand argument in the .md.
- The reflection argument for the persistent tie is by hand (uniqueness of solutions).
- Next-launch pair identity is the sorry `next_launch_pair_is_the_s2_conclusion`.
No source was read for this file. Notes 105, 107, 108 were not read.
"""

from fractions import Fraction

from chemlean import *

# --------------------------------------------------------------- 1. the scalar test

rab2, rac2, rbc2 = [unknown(n) for n in ("rab2", "rac2", "rbc2")]
Uab, Lac, Lbc, mu, w = [unknown(n) for n in ("Uab", "Lac", "Lbc", "mu", "w")]


@theorem
def certificate_is_sound():
    # True squared gaps lie in the computed intervals. The test passes with rational margin mu.
    with given(rab2 <= Uab, Lac <= rac2, Lbc <= rbc2, mu > 0):
        with given(Uab + mu <= Lac, Uab + mu <= Lbc):
            return show(rab2 + mu <= rac2) and show(rab2 + mu <= rbc2)


@theorem
def squares_order_gives_gap_order():
    r, s = unknown("r"), unknown("s")
    with given(r >= 0, s >= 0, r**2 < s**2):
        return show(r < s)


@theorem
def a_tie_is_never_certified():
    # If the true state has r_ab = r_ac, then no enclosure of it passes the test for ab over ac.
    with given(rab2 == rac2, rab2 <= Uab, Lac <= rac2):
        return show(Lac <= Uab)


@theorem
def a_strict_minimum_is_certified_when_the_enclosure_is_thin():
    # Every interval has width at most w, and the true squared gaps differ by more than 2 w.
    with given(rab2 <= Uab, Lac <= rac2, Lbc <= rbc2):
        with given(Uab - rab2 <= w, rac2 - Lac <= w, rbc2 - Lbc <= w):
            with given(rac2 - rab2 > 2 * w, rbc2 - rab2 > 2 * w):
                return show(Uab < Lac) and show(Uab < Lbc)


dd, e = unknown("dd"), unknown("e")


@theorem
def square_interval_width_is_linear_in_the_box():
    # Interval of (d + [-e, e])^2: width (|d|+e)^2 - max(0,|d|-e)^2 <= 4 e |d| + 2 e^2, for d >= 0
    # (the case d < 0 is the mirror). Here dd = |d|.
    with given(dd >= 0, e >= 0):
        if dd >= e:
            return show((dd + e) ** 2 - (dd - e) ** 2 <= 4 * e * dd + 2 * e**2)
        else:
            return show((dd + e) ** 2 - 0 <= 4 * e * dd + 2 * e**2)


# --------------------------------------------------------------- 2. exact box test (runs)


def _sq_interval(lo, hi):
    if lo >= 0:
        return lo * lo, hi * hi
    if hi <= 0:
        return hi * hi, lo * lo
    return Fraction(0), max(lo * lo, hi * hi)


def _gap2(boxa, boxb):
    L = U = Fraction(0)
    for (al, ah), (bl, bh) in zip(boxa, boxb):
        l, u = _sq_interval(al - bh, ah - bl)
        L += l
        U += u
    return L, U


def box(center, eps):
    return [(Fraction(c) - eps, Fraction(c) + eps) for c in center]


def decide(boxes):
    """boxes: three coordinate boxes. Return (pair, margin) or ('undecided', None)."""
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {p: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    best = None
    for p in names:
        others = [q for q in names if q != p]
        m = min(iv[q][0] for q in others) - iv[p][1]
        if m > 0 and (best is None or m > best[1]):
            best = (names[p], m)
    return best if best else ("undecided", None)


# example: a binary (0,1) of gap 1 and a far body at distance 10
far = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
assert decide([box(c, Fraction(1, 100)) for c in far])[0] == "01"
# the same orbit with a huge box cannot be decided
assert decide([box(c, Fraction(5)) for c in far])[0] == "undecided"

# a strict near tie: r01^2 = 1, r02^2 = 1 + 1/10^6. Decided once the box is small enough.
near = [(0, 0, 0), (1, 0, 0), (Fraction(0), Fraction(1), Fraction(1, 1000))]  # r02^2 = 1 + 1e-6, r12^2 = 2 + 1e-6
assert decide([box(c, Fraction(1, 10**4)) for c in near])[0] == "undecided"
assert decide([box(c, Fraction(1, 10**9)) for c in near])[0] == "01"

# an exact tie: r01 = r02 = 1 < r12 = sqrt 2. No width decides it.
tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert all(
    decide([box(c, Fraction(1, 2**k)) for c in tie])[0] == "undecided" for k in range(1, 80)
)


# --------------------------------------------------------------- 3. exterior regime
# At a re-entry crossing in the regime of m1o-reentry-same-pair-gap-floor Theorem A.

r, g, c, R, S, a0 = [unknown(n) for n in ("r", "g", "c", "R", "S", "a0")]


cr = unknown("cr")


@theorem
def a_fraction_of_r_is_at_most_r():
    with given(r >= 0, c >= 0, c < 1):
        return show(c * r <= r)


@theorem
def exterior_re_entry_pair_is_the_launch_pair():
    # Theorem A item 2: r < 4 a0. Condition (a): S >= 8 a0. Crossing: R >= S.
    # s1 far gaps: the other two gaps satisfy g >= R - c r with 0 <= c < 1; cr stands for c r,
    # and c r <= r is the theorem above (a_fraction_of_r_is_at_most_r).
    with given(a0 > 0, r >= 0, r < 4 * a0, S >= 8 * a0, R >= S, cr >= 0, cr <= r, g >= R - cr):
        return show(r < g)


@theorem
def exterior_condition_is_met_by_the_launch_box():
    # (1 + c) r < R is what is needed; with c < 1 the condition 2 r < S is enough.
    with given(r >= 0, cr >= 0, cr <= r, 2 * r < S, R >= S, g >= R - cr):
        return show(r < g)


# --------------------------------------------------------------- 4. the tie sets are hypersurfaces
mi, mj = unknown("mi"), unknown("mj")
Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
_dot = Y1 * q1 + Y2 * q2 + Y3 * q3
_qq = q1**2 + q2**2 + q3**2


@theorem
def tie_of_the_two_far_gaps_is_one_quadric():
    # |Y + al q|^2 - |Y - be q|^2 = 2 Y.q + (al - be) |q|^2, al = mj/k, be = mi/k, al + be = 1.
    with given(mi > 0, mj > 0):
        k = mi + mj
        al, be = mj / k, mi / k
        t = (
            (Y1 + al * q1) ** 2
            + (Y2 + al * q2) ** 2
            + (Y3 + al * q3) ** 2
            - (Y1 - be * q1) ** 2
            - (Y2 - be * q2) ** 2
            - (Y3 - be * q3) ** 2
        )
        return show(t == 2 * _dot + (al - be) * _qq)


@theorem
def that_quadric_is_not_identically_zero():
    # Witness q = Y = (1,0,0): value 2 + al - be > 0, because |al - be| < 1.
    with given(mi > 0, mj > 0):
        k = mi + mj
        al, be = mj / k, mi / k
        return show(2 + (al - be) > 0)


@theorem
def tie_of_inner_gap_and_a_far_gap_is_not_identically_zero():
    # |q|^2 - |Y + al q|^2 at Y = 0, |q| > 0 is (1 - al^2)|q|^2 > 0.
    with given(mi > 0, mj > 0):
        k = mi + mj
        al = mj / k
        return show(1 - al**2 > 0)


# --------------------------------------------------------------- 5. a persistent tie
# Equal masses a, b; a = (1,0,0), b = (-1,0,0), c = (0,1,0). The reflection x -> -x swaps a, b.
_a, _b, _c = (1, 0, 0), (-1, 0, 0), (0, 1, 0)


def _d2(p, q):
    return sum((x - y) ** 2 for x, y in zip(p, q))


@theorem
def the_symmetric_rational_state_has_a_tie_below_the_third_gap():
    return show(_d2(_c, _a) == _d2(_c, _b)) and show(_d2(_c, _a) < _d2(_a, _b))


# --------------------------------------------------------------- 6. what is not shown


@theorem
def next_launch_pair_is_the_s2_conclusion():
    return sorry(
        "nearest pair at the next OUTWARD crossing, after the compact phase: this is S2 (and "
        "s2-transversal-exit-section H-jump); no estimate at the inbound crossing gives it"
    )


@theorem
def box_test_is_sound_for_every_box():
    return sorry(
        "rational interval arithmetic on r_ab^2 contains the true value (Moore); hand join, "
        "textbook"
    )
