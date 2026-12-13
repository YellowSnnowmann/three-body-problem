"""Leaf r2-g4-ledger-L4: pair identity at re-entry, and the handoff to M1 or M2.

Joins made by reading (no program checks them):
- Vectors are components. Each scalar theorem is about components. That they are the gaps and
  Jacobi vectors of the lemma is read.
- `decide` and `route` below are read to compute exactly the intervals of the proved cases
  (`difference_interval_holds`, `square_interval_*`, `sum_interval_holds`).
- Analytic pull-back of the tie set to starts (implicit function theorem): hand, in the .md.
- Mirror symmetry and uniqueness: a start in the isosceles plane stays there. The program checks
  that the field is tangent to that plane; that tangency gives invariance is read.
- Comparison of differential inequalities (integrating R'' <= -A twice, and the like) in
  section 6 is by hand. The numbers it feeds are checked.
- `reaches` shows some moment in (4, 6) with the goal. That it is the FIRST return is the
  concavity argument of the .md, section 6.
- Next-launch pair identity is the sorry `next_launch_pair_is_the_s2_conclusion`.
No outside source. Notes 105, 107, 108 were not read.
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


UL, LL, ro2, rL2 = (unknown(n) for n in ("UL", "LL", "ro2", "rL2"))


@theorem
def launch_pair_certified_not_nearest_is_sound():
    # Some other pair o has its upper end below the lower end of the launch pair L.
    with given(ro2 <= UL, LL <= rL2, UL < LL):
        return show(ro2 < rL2)


# --------------------------------------------------------------- 1b. the box test is sound
al, ah, bl, bh, pa, pb = (unknown(n) for n in ("al", "ah", "bl", "bh", "pa", "pb"))
dlo, dhi, dv = unknown("dlo"), unknown("dhi"), unknown("dv")


@theorem
def difference_interval_holds():
    with given(al <= pa, pa <= ah, bl <= pb, pb <= bh):
        return show(al - bh <= pa - pb) and show(pa - pb <= ah - bl)


@theorem
def square_interval_when_the_difference_is_not_negative():
    with given(dlo >= 0, dlo <= dv, dv <= dhi):
        return show(dlo**2 <= dv**2) and show(dv**2 <= dhi**2)


@theorem
def square_interval_when_the_difference_is_not_positive():
    with given(dhi <= 0, dlo <= dv, dv <= dhi):
        return show(dhi**2 <= dv**2) and show(dv**2 <= dlo**2)


@theorem
def square_interval_when_the_difference_straddles_zero():
    # Upper end max(dlo^2, dhi^2): dv^2 is below one of the two, by the sign of dv.
    with given(dlo <= dv, dv <= dhi, dlo < 0, dhi > 0):
        if dv >= 0:
            return show(0 <= dv**2) and show(dv**2 <= dhi**2)
        else:
            return show(0 <= dv**2) and show(dv**2 <= dlo**2)


l1, l2, l3, u1, u2, u3, s1, s2, s3 = (
    unknown(n) for n in ("l1", "l2", "l3", "u1", "u2", "u3", "s1", "s2", "s3")
)


@theorem
def sum_interval_holds():
    with given(l1 <= s1, s1 <= u1, l2 <= s2, s2 <= u2, l3 <= s3, s3 <= u3):
        return show(l1 + l2 + l3 <= s1 + s2 + s3) and show(s1 + s2 + s3 <= u1 + u2 + u3)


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
near = [
    (0, 0, 0),
    (1, 0, 0),
    (Fraction(0), Fraction(1), Fraction(1, 1000)),
]  # r02^2 = 1 + 1e-6, r12^2 = 2 + 1e-6
assert decide([box(c, Fraction(1, 10**4)) for c in near])[0] == "undecided"
assert decide([box(c, Fraction(1, 10**9)) for c in near])[0] == "01"

# an exact tie: r01 = r02 = 1 < r12 = sqrt 2. No width decides it.
tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert all(decide([box(c, Fraction(1, 2**k)) for c in tie])[0] == "undecided" for k in range(1, 80))


def route(boxes, launch):
    """Three-way routing at re-entry. launch is "01", "02" or "12".

    Returns ("M1", margin) if the launch pair is certified strictly nearest,
    ("M2", candidates) if some other pair is certified strictly below it; candidates are the
    pairs that the boxes cannot exclude from the minimum. Otherwise ("undecided", None).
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


# The exact tie of the two smallest gaps is never decided, but it is routed: launch pair 12
# (gap sqrt 2) is certified not nearest, and both tied pairs are passed on as candidates.
assert decide([box(c, Fraction(1, 1000)) for c in tie])[0] == "undecided"
assert route([box(c, Fraction(1, 1000)) for c in tie], "12") == ("M2", ["01", "02"])
assert route([box(c, Fraction(1, 100)) for c in far], "01")[0] == "M1"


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


# --------------------------------------------------------------- 3b. explicit width, Theorem A regime
dl = unknown("dl")


@theorem
def theorem_a_regime_gives_an_explicit_squared_slack():
    # r < 4 a0, S >= 8 a0, R >= S, far gap g >= R - c r, 0 <= c < 1. Then g^2 - r^2 > 4 (1-c) a0 S.
    with given(
        a0 > 0,
        r >= 0,
        r < 4 * a0,
        S >= 8 * a0,
        R >= S,
        c >= 0,
        c < 1,
        g >= R - c * r,
        example=[a0 == 1, r == 1, S == 8, R == 8, c == 0, g == 8],
    ):
        return show(g**2 - r**2 > 4 * (1 - c) * a0 * S)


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


# --------------------------------------------------------------- 5. a persistent tie at a state
# Equal masses a, b; a = (1,0,0), b = (-1,0,0), c = (0,1,0). The reflection x -> -x swaps a, b.
_a, _b, _c = (1, 0, 0), (-1, 0, 0), (0, 1, 0)


def _d2(p, q):
    return sum((x - y) ** 2 for x, y in zip(p, q))


@theorem
def the_symmetric_rational_state_has_a_tie_below_the_third_gap():
    return show(_d2(_c, _a) == _d2(_c, _b)) and show(_d2(_c, _a) < _d2(_a, _b))


# --------------------------------------------------------------- 5b. isosceles plane
x, ya, yc, rab, rho, mm, mu = (unknown(n) for n in ("x", "ya", "yc", "rab", "rho", "mm", "mu"))


@theorem
def the_mirror_field_is_tangent_to_the_isosceles_plane():
    # a = (-x, ya), b = (x, ya), c = (0, yc); masses mm, mm, mu; rab = 2x, rho = |c-a| = |c-b|.
    with given(x > 0, rab == 2 * x, rho > 0):
        ax = mm * (2 * x) / rab**3 + mu * x / rho**3
        bx = mm * (-2 * x) / rab**3 + mu * (-x) / rho**3
        ay = mu * (yc - ya) / rho**3
        by = mu * (yc - ya) / rho**3
        cx = mm * (-x) / rho**3 + mm * x / rho**3
        return show(ax + bx == 0) and show(ay == by) and show(cx == 0)


@theorem
def the_isosceles_motion_has_two_equations():
    # r = 2x, R = yc - ya. r'' = bx'' - ax'', R'' = yc'' - ya''. kappa = 2 mm, M0 = 2 mm + mu.
    with given(x > 0, rab == 2 * x, rho > 0):
        ax = mm * (2 * x) / rab**3 + mu * x / rho**3
        bx = -ax
        Rr = yc - ya
        ay = mu * Rr / rho**3
        cy = mm * (-Rr) / rho**3 + mm * (-Rr) / rho**3
        return show(bx - ax == -(2 * mm) / rab**2 - mu * rab / rho**3) and show(
            cy - ay == -(2 * mm + mu) * Rr / rho**3
        )


rr, RR = unknown("rr"), unknown("RR")


@theorem
def isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2():
    # r_ca^2 = r_cb^2 = R^2 + r^2/4, r_ab = r. The two equal gaps are the two smallest iff 4R^2 <= 3r^2.
    with given(rr > 0, RR > 0):
        rca2 = RR**2 + rr**2 / 4
        if 4 * RR**2 <= 3 * rr**2:
            return show(rca2 <= rr**2)
        else:
            return show(rca2 > rr**2)


# --------------------------------------------------------------- 6. an exact re-entry with a tie
# Masses 1, 1, 1, G = 1. a = (-8, 0), b = (8, 0), c = (0, 15).
# a' = (-2/5, -1/150), b' = (2/5, -1/150), c' = (0, 1/75). Total momentum 0.
# r = 16, r' = 4/5, R = 15, R' = 1/75 + 1/150 = 1/50, S = 15.


@theorem
def the_start_is_an_outward_launch_of_ab_with_negative_energy():
    kinetic = ((2 / 5) ** 2 + (1 / 150) ** 2) / 2 * 2 + (1 / 75) ** 2 / 2
    potential = -(1 / 16) - 2 * (1 / 17)  # r_ab = 16, r_ca = r_cb = sqrt(64 + 225) = 17
    return (
        show(8**2 + 15**2 == 17**2)
        and show(kinetic + potential < 0)
        and show(16**2 < 17**2)
        and show(1 / 75 + 1 / 150 == 1 / 50)
    )


# The leg, by hand comparison (md section 6) with these checked numbers.
s6, r6, R6, rho6, A6, B6 = (unknown(n) for n in ("s6", "r6", "R6", "rho6", "A6", "B6"))
S6, v6, w6, r06, T6 = 15, 1 / 50, 4 / 5, 16, 6
R_HI = S6 + v6 * T6  # R6' <= v6 on the leg
R_LO = S6
r_HI = r06 + w6 * T6  # r6' <= w6 always
r_LO = r06
RHO_LO, RHO_HI = 17, 92 / 5
A_HI = 3 * R_HI / RHO_LO**3
A_LO = 3 * R_LO / RHO_HI**3
B_HI = 2 / r_LO**2 + r_HI / RHO_LO**3
s_LO = 2 * v6 / A_HI
s_HI = 2 * v6 / A_LO


@theorem
def rho_is_between_17_and_92_fifths_on_the_box():
    with given(R6 >= R_LO, R6 <= R_HI, r6 >= r_LO, r6 <= r_HI, rho6 > 0):
        with given(rho6**2 == R6**2 + r6**2 / 4, example=[R6 == 15, r6 == 16, rho6 == 17]):
            return show(rho6 >= RHO_LO) and show(rho6 <= RHO_HI)


@theorem
def the_pull_on_R_is_between_A_LO_and_A_HI():
    with given(
        R6 >= R_LO,
        R6 <= R_HI,
        rho6 >= RHO_LO,
        rho6 <= RHO_HI,
        A6 * rho6**3 == 3 * R6,
        example=[R6 == 15, rho6 == 17, A6 == 45 / 17**3],
    ):
        return show(A6 <= A_HI) and show(A6 >= A_LO)


@theorem
def the_pull_on_r_is_at_most_B_HI():
    with given(
        r6 >= r_LO,
        r6 <= r_HI,
        rho6 >= RHO_LO,
        B6 * r6**2 * rho6**3 == 2 * rho6**3 + r6**3,
        example=[r6 == 16, rho6 == 17, B6 == (2 * 17**3 + 16**3) / (256 * 17**3)],
    ):
        return show(B6 <= B_HI)


@theorem
def the_return_time_is_between_s_LO_and_s_HI_and_before_T():
    return show(s_LO > 4) and show(s_HI < 28 / 5) and show(s_HI < T6)


@theorem
def R_stays_above_S_before_s_LO():
    with given(s6 > 0, s6 < s_LO):
        return show(v6 * s6 - A_HI * s6**2 / 2 > 0)


@theorem
def r_keeps_growing_on_the_window():
    with given(s6 >= 0, s6 <= T6):
        return show(w6 - B_HI * s6 > 0)


@theorem
def at_the_return_the_tie_is_below_the_third_gap():
    with given(s6 >= s_LO, s6 <= T6, r6 >= r06 + w6 * s6 - B_HI * s6**2 / 2):
        return (
            show(r6 > 19) and show(3 * r6**2 > 4 * S6**2) and show(r6**2 - (S6**2 + r6**2 / 4) > 45)
        )


@theorem
def the_return_is_transversal():
    with given(s6 >= s_LO):
        return show(v6 - A_LO * s6 < -(1 / 100))


# The same leg for the full planar three-body equations, validated by `reaches`.
_P = [(unknown(f"x{n}"), unknown(f"y{n}")) for n in range(3)]
_V = [(unknown(f"u{n}"), unknown(f"w{n}")) for n in range(3)]
tt = unknown("t")


def _sq(i, j):
    return sum((a - b) ** 2 for a, b in zip(_P[i], _P[j]))


def _planar_rates():
    out = []
    for i in range(3):
        for k in range(2):
            pull = [
                (_P[j][k] - _P[i][k]) / sqrt(_sq(min(i, j), max(i, j))) ** 3
                for j in range(3)
                if j != i
            ]
            out += [(_P[i][k], _V[i][k]), (_V[i][k], sum(pull))]
    return out + [(tt, 1)]


_START = [
    _P[0][0] == -8,
    _P[0][1] == 0,
    _P[1][0] == 8,
    _P[1][1] == 0,
    _P[2][0] == 0,
    _P[2][1] == 15,
    _V[0][0] == -2 / 5,
    _V[0][1] == -1 / 150,
    _V[1][0] == 2 / 5,
    _V[1][1] == -1 / 150,
    _V[2][0] == 0,
    _V[2][1] == 1 / 75,
    tt == 0,
]
_Yx = _P[2][0] - (_P[0][0] + _P[1][0]) / 2
_Yy = _P[2][1] - (_P[0][1] + _P[1][1]) / 2
_Yu = _V[2][0] - (_V[0][0] + _V[1][0]) / 2
_Yv = _V[2][1] - (_V[0][1] + _V[1][1]) / 2


@theorem
def the_full_planar_orbit_reaches_a_tied_re_entry_between_4_and_6():
    with given(_sq(0, 1) > 0, _sq(0, 2) > 0, _sq(1, 2) > 0):
        return reaches(
            _planar_rates(),
            start=_START,
            goal=[
                _Yx**2 + _Yy**2 == 225,
                _Yx * _Yu + _Yy * _Yv < 0,
                tt > 4,
                tt < 6,
                3 * _sq(0, 1) > 1000,
                _sq(0, 2) < _sq(0, 1),
                _sq(1, 2) < _sq(0, 1),
            ],
            within=6,
            digits=8,
            bends=1,
        )


# --------------------------------------------------------------- 7. what is not shown


@theorem
def next_launch_pair_is_the_s2_conclusion():
    return sorry(
        "nearest pair at the next OUTWARD crossing, after the compact phase: this is S2 (and "
        "s2-transversal-exit-section H-jump); no estimate at the inbound crossing gives it"
    )
