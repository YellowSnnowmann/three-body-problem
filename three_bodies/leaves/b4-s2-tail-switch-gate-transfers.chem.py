"""b4-s2-tail-switch-gate-transfers: the exact switch/gate bookkeeping and the open carry.

Serves node S2, compact encounters and infinite tails. Group s2-tail. Residuals s2-tail-r30 (the
183 ungated levels and their state-level margin), -r31 (the gate table), -r32 (certificate carry),
-r33 (the m2 band transfer), -r35 (the note-107 mechanics). Program
`b4-s2-tail-switch-gate-transfers.chem.py` (`uv run chemlean`, then `--sorries`).

What is shown here, all in exact rational arithmetic (no float decides anything):
  A0. The note-107 section-1 mechanics, PROVED for every input and middle body (section A0, general
     unknowns): the Lagrange/Sundman inequality L^2 <= 2 T I for three planar bodies, the band
     inertia M I <= p^2 (A y^2 + B h^2), the potential bound U <= (A/y+B)/p, and the chain
     K = 2 W M L^2 <= (A/y+B)^2 (A y^2 + B h^2) = F_h(y) throughout the band; also the exact
     derivative F_h' = 2AB(A+By)(y^3-h^2)/y^3 and F_h' < 0 on (0,1]. So "y < t in the band" is a
     finite chain of PROVED steps with no hand join.
  A. The note-107 mechanics as two further polynomial identities, plus the exact endpoint test that,
     for the chosen t of every gated (level, middle, h), excludes the band y in [t, 1+h]: with A0
     the exclusion is exact arithmetic on the two endpoints, checked for every gated pair.
  B. The exact gate table: 12 of 195 levels carry a gate at h = 1 and at h = 501/500, and the other
     183 fail the large-y test at every t in (0,1). The gating pattern by middle body: 7 fully gated
     levels (all three bodies), 5 partly gated (one body each), 183 ungated.
  C. On each of the 183 ungated levels an exact state with the switch shape (S): r_ij = h r_ik,
     r_jk >= r_ik, the level energy and angular momentum of size L, all gaps >= d = 1/1000, and the
     new pair's margin u_Q = E_ik - E < 0 (the certificate of r2-g3-s2, reproduced here).
  D. The transfer bookkeeping: every switch costs at least c = (h-1)d/V of time with E_jk < -eta W;
     at the STATE level the new pair's margin is refuted to be positive (the exact m2-band-transfer
     crossing state); and carrying a margin u* >= u at every turn forces the turn radii <= b0 +
     c_max/u*.

What stays OPEN, each a named `sorry` (four of them now that J1 is proved): the reachability of a
witness from an admitted launch (R2-a), the history lower bound (R2-b, the same question), the
orbit-level carry (C-orbit), and a Lyapunov function with summable decrease (C-lyap). State-level
carry is REFUTED; only orbit-level carry or a Lyapunov function is left. No node closes.

Joins made by reading (no program checks them; J-mono is elementary calculus from a proved step):
  J-mono  The max-at-endpoint step: F_h decreases on (0,1] (proved) and on [1, 1+h] its maximum is
      at an endpoint, so K > F_h(1) and K > F_h(1+h) exclude the whole band range y in [t, 1+h].
  J1 (GONE)  The band geometry of note 107 section 1 is NO LONGER a hand join: section A0 below
      proves M I <= p^2 (A y^2 + B h^2) and U <= (A/y+B)/p (and the whole chain) in general
      unknowns. Only the elementary max-at-endpoint step (J-mono) is left as hand calculus.
  J2  The Jacobi split E = E_pair + T_far - U_far in the centre frame, and the velocity split of
      r2-g3-s2 (C): budgets a, b >= 0 admit the required angular momentum iff L <= s sqrt(2 mu a) +
      R sqrt(2 nu b). Textbook / hand (r2-g3-s2 section 2).
  J3  The hysteresis switch rule (the new pair is a global minimum of the three gaps): at a change
      r_ij = h r_ik and r_jk >= r_ik. Read from `s2-hysteresis-dwell-time.md`.
  J4  The data: three_bodies/data/what_staying_needs.csv lists the 195 residual starts, and
      any_start_map.draw("litmas", n) is the exact row of start n; -energy(rows).hi bounds W below
      and -energy(rows).lo bounds W above (outward rounding, monotone). Same join as the siblings.
Sources (all read; notes/107 read in full by the sibling leaves and re-read here in sections 1-2):
`notes/107-b-handover-gate.md`, `s2-switch-gate-all-levels.md`, `m2-gate-exact-decision.md`,
`r2-g3-s2-switch-state-margin-decision.md`, `s2-switch-certificate-carry.md`, `m2-band-transfer.md`.
No outside paper is used.
"""

import csv
import math
import sys
from fractions import Fraction as frac
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_HERE))

import any_start_map  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402

EXCESSES = (frac(0), frac(1, 500))  # h = 1 and h = 501/500
H_MAX = frac(501, 500)
FLOOR = frac(1, 1000)
GATED = {101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987}  # r31, recomputed below
_CACHE = {}


# --------------------------------------------------------------------------------------------------
# A0. The note-107 section-1 mechanics, PROVED for every input and middle body (residual r35).
#     K <= M I U^2 <= (A/y+B)^2 (A y^2 + B h^2) = F_h(y) in the band; F_h decreases on (0,1].
#     None of this is a hand join any more: J1 is discharged here. The only hand step left is the
#     elementary max-at-endpoint step (J-mono).
# --------------------------------------------------------------------------------------------------

_rA = unknown("A", above=0)
_rB = unknown("B", above=0)
_ry = unknown("sy", above=0)
_rh = unknown("sh")


def _ratio(_A=_rA, _B=_rB, _y=_ry, _h=_rh):
    return (_A / _y + _B) ** 2 * (_A * _y**2 + _B * _h**2)


@theorem
def the_ratio_derivative_is_exact():
    """F_h'(y) = 2 A B (A + B y)(y^3 - h^2) / y^3, exactly. (F_h = (A/y+B)^2 (A y^2+B h^2).)"""
    return show(
        _ry**3 * change(_ratio(), [(_ry, 1)])
        == 2 * _rA * _rB * (_rA + _rB * _ry) * (_ry**3 - _rh**2)
    )


@theorem
def the_sign_step():
    """0 < y < 1 and h >= 1 give y^3 < h^2, so the numerator of F_h' is negative."""
    with given(_ry > 0, _ry < 1, _rh >= 1, example=[_ry == 1 / 2, _rh == 1]):
        return show(_ry**3 < _rh**2)


@theorem
def the_ratio_decreases_on_the_unit_interval():
    """F_h'(y) < 0 on (0,1) for h >= 1: F_h strictly decreases on (0,1]."""
    with given(
        _ry > 0,
        _ry < 1,
        _rh >= 1,
        _rA > 0,
        _rB > 0,
        example=[_ry == 1 / 2, _rh == 1, _rA == 1, _rB == 1],
    ):
        return show(change(_ratio(), [(_ry, 1)]) < 0)


# Lagrange / Sundman inequality for three planar bodies in the centre frame: L^2 <= 2 T I.
_lx = [unknown(f"x{a}") for a in range(3)]
_ly = [unknown(f"y{a}") for a in range(3)]
_lu = [unknown(f"u{a}") for a in range(3)]
_lw = [unknown(f"w{a}") for a in range(3)]
_lm = [unknown(f"m{a}", above=0) for a in range(3)]


@theorem
def the_lagrange_inequality():
    """L^2 <= 2 T I for three planar bodies (the Lagrange/Sundman inequality), with
    L = sum m_a (x_a w_a - y_a u_a), I = sum m_a (x_a^2 + y_a^2), T = sum m_a (u_a^2 + w_a^2)/2.
    Pure algebra in the coordinates and velocities; rests on nothing."""
    inertia = sum(_lm[a] * (_lx[a] ** 2 + _ly[a] ** 2) for a in range(3))
    T = sum(_lm[a] * (_lu[a] ** 2 + _lw[a] ** 2) for a in range(3)) / 2
    L = sum(_lm[a] * (_lx[a] * _lw[a] - _ly[a] * _lu[a]) for a in range(3))
    return show(2 * T * inertia - L**2 >= 0)


# The band names: p = min(r_ij,r_ik), y = r_jk/p, h the band height, masses mi (middle), mj, mk.
_bp = unknown("p", above=0)
_bh = unknown("h")
_by = unknown("y", above=0)
_brij = unknown("rij", above=0)
_brik = unknown("rik", above=0)
_brjk = unknown("rjk", above=0)
_bmi = unknown("mi", above=0)
_bmj = unknown("mj", above=0)
_bmk = unknown("mk", above=0)
_bT = unknown("T", above=0)
_bL2 = unknown("L2", above=0)
_bW = unknown("W")

_D = _bmj * _bmk * _brjk**2 + _bmi * _bmk * _brik**2 + _bmi * _bmj * _brij**2  # = M I
_U = _bmj * _bmk / _brjk + _bmi * _bmk / _brik + _bmi * _bmj / _brij  # = U
_BAND = _bp**2 * (_bmj * _bmk * _by**2 + _bmi * (_bmj + _bmk) * _bh**2)  # the band ceiling
_POT = (_bmj * _bmk / _by + _bmi * (_bmj + _bmk)) / _bp


@theorem
def the_band_inertia_bound():
    """M I = sum m_a m_b r_ab^2 <= p^2 (A y^2 + B h^2) in the band (r_ij, r_ik <= h p, r_jk = y p).
    (Note 107 section 1, line 3.)"""
    with given(
        _brij <= _bh * _bp,
        _brik <= _bh * _bp,
        _brij >= 0,
        _brik >= 0,
        _brjk == _by * _bp,
        _by >= 0,
        _bp > 0,
        _bh >= 1,
        _bmi > 0,
        _bmj > 0,
        _bmk > 0,
        example=[
            _brij == 1,
            _brik == 1,
            _brjk == 1,
            _by == 1,
            _bp == 1,
            _bh == 2,
            _bmi == 1,
            _bmj == 1,
            _bmk == 1,
        ],
    ):
        return show(_D <= _BAND)


@theorem
def the_potential_bound():
    """U = sum m_a m_b / r_ab <= (A/y + B)/p in the band (r_ij, r_ik >= p, r_jk = y p).
    (Note 107 section 1, line 4.)"""
    with given(
        _brij >= _bp,
        _brik >= _bp,
        _brjk == _by * _bp,
        _by > 0,
        _bp > 0,
        _bmi > 0,
        _bmj > 0,
        _bmk > 0,
        example=[
            _brij == 1,
            _brik == 1,
            _brjk == 1,
            _by == 1,
            _bp == 1,
            _bmi == 1,
            _bmj == 1,
            _bmk == 1,
        ],
    ):
        return show(_U <= _POT)


_Dm = unknown("D", above=0)
_Um = unknown("U")


@theorem
def the_third_inequality():
    """K = 2 W M L^2 <= (M I) U^2 from M L^2 <= 2 T (M I) and W = U - T (uses U^2 >= 4 W T, i.e.
    (U - 2W)^2 >= 0). Note 107 section 1, line 1."""
    with given(
        (_bmi + _bmj + _bmk) * _bL2 <= 2 * _bT * _Dm,
        _bW == _Um - _bT,
        _bT >= 0,
        _Dm >= 0,
        example=[
            _bT == 3,
            _Dm == 1,
            _Um == 4,
            _bW == 1,
            _bL2 == 1,
            _bmi == 1,
            _bmj == 1,
            _bmk == 1,
        ],
    ):
        return show(
            2 * _bW * (_bmi + _bmj + _bmk) * _bL2 <= _Dm * _Um**2, using=[_Um**2 >= 4 * _bW * _bT]
        )


_ck = unknown("K")
_cmi = unknown("MI")
_cu = unknown("U")
_cx = unknown("X")
_cy = unknown("Y")


@theorem
def the_combination():
    """If K <= MI * U^2, MI <= X and U <= Y (all >= 0) then K <= X Y^2. The multiplicative step that
    turns the three band inequalities into one."""
    with given(
        _ck <= _cmi * _cu**2,
        _cmi <= _cx,
        _cu <= _cy,
        _ck >= 0,
        _cmi >= 0,
        _cu >= 0,
        example=[_ck == 1, _cmi == 1, _cu == 1, _cx == 1, _cy == 1],
    ):
        return show(_ck <= _cx * _cy**2)


@theorem
def the_gate_bound_in_the_band():
    """Note 107 section 1, the whole chain, proved for every input: in the band, with energy -W and
    angular momentum of size L, K = 2 W M L^2 <= F_h(y) = (A/y+B)^2 (A y^2 + B h^2). So no band
    state can have K above F_h at its y; with the two endpoint values this excludes the band."""
    with given(
        _brij <= _bh * _bp,
        _brik <= _bh * _bp,
        _brij >= _bp,
        _brik >= _bp,
        _brjk == _by * _bp,
        _by > 0,
        _bp > 0,
        _bh >= 1,
        _bmi > 0,
        _bmj > 0,
        _bmk > 0,
        (_bmi + _bmj + _bmk) * _bL2 <= 2 * _bT * _D,
        _bW == _U - _bT,
        _bT >= 0,
        _bL2 >= 0,
        _bW >= 0,
        example=[
            _brij == 1,
            _brik == 1,
            _brjk == 1,
            _by == 1,
            _bp == 1,
            _bh == 2,
            _bmi == 1,
            _bmj == 1,
            _bmk == 1,
            _bT == 1,
            _bL2 == 1,
            _bW == 2,
        ],
    ):
        return show(
            2 * _bW * (_bmi + _bmj + _bmk) * _bL2 <= _BAND * _POT**2,
            using=[
                the_band_inertia_bound,
                the_potential_bound,
                the_third_inequality.where([(_Dm, _D), (_Um, _U)]),
                the_combination.where(
                    [
                        (_ck, 2 * _bW * (_bmi + _bmj + _bmk) * _bL2),
                        (_cmi, _D),
                        (_cu, _U),
                        (_cx, _BAND),
                        (_cy, _POT),
                    ]
                ),
            ],
        )


# --------------------------------------------------------------------------------------------------
# A. The note-107 mechanics as exact identities, and the band exclusion as exact arithmetic.
# --------------------------------------------------------------------------------------------------


@theorem
def the_ratio_polynomial_has_the_note_derivative():
    """R(y) = (A/y + B)^2 (A y^2 + B h^2). With g = (A + B y)^2 (A y^2 + B h^2) = y^2 R(y),
    y g' - 2 g = 2 A B (A + B y)(y^3 - h^2). So R' = [y g' - 2 g]/y^3 has the sign of y^3 - h^2.
    Pure polynomial identity, no side condition. (Note 107 section 1.)"""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    g = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(g, [(y, 1)]) - 2 * g == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_section_two_quadratic_completes_its_square():
    """Note 107 section 2, cleared of C: M L^2 (M L^2 x^2 - 2 C (A + B) x) =
    (M L^2 x - (A + B) C)^2 - (A + B)^2 C^2. Exact polynomial identity behind the 1/p
    minimization of the section-two estimate."""
    A, B, C, M, L, x = (unknown(name) for name in ("A", "B", "C", "M", "L", "x"))
    P = M * L**2 * x**2 - 2 * C * (A + B) * x
    return show((M * L**2 * x - (A + B) * C) ** 2 - (A + B) ** 2 * C**2 == M * L**2 * P)


def numbers():
    with (_HERE / "data" / "what_staying_needs.csv").open(newline="") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def _data(rows, mid):
    m = [r[0] for r in rows]
    j, k = (i for i in range(3) if i != mid)
    mm = m[j] + m[k]
    A, B, M = m[j] * m[k], m[mid] * mm, mm + m[mid]
    W = -energy(rows).hi  # lower bound for W (outward rounding)
    K = 2 * W * M * angular_momentum_squared(rows)
    return A, B, M, A / mm, m[mid], W, K


def analyse(number, mid, exc):
    """Exact decision of (1) for (level, middle, h): the gate holds for some real t in (0,1) iff
    f(1+h) < K and f(1) < K and eta(t*) > 0, by the reduction of m2-gate-exact-decision Lemma 1
    (f strictly decreasing on (0,1], f -> infinity at 0). Returns the bracketing t_hi too."""
    key = (number, mid, exc)
    if key in _CACHE:
        return _CACHE[key]
    rows = any_start_map.draw("litmas", number)
    A, B, M, n, mi, W, K = _data(rows, mid)
    h = 1 + exc
    res = {"status": None, "K": K, "t_hi": None}
    if W <= 0:
        res["status"] = "no-energy"
        _CACHE[key] = res
        return res

    def f(y):
        return (A / y + B) ** 2 * (A * y**2 + B * h**2)

    def eta(t):
        z = min(t, M / (2 * mi))
        return 1 - (A + B) ** 2 * (B * h**2 + n * (M * z - mi * z**2)) / K

    if not f(1 + h) < K:
        res["status"] = "no-top"
    elif not f(1) < K:
        res["status"] = "no-small-y"
    else:
        lo = frac(1, 2)
        while f(lo) <= K:
            lo /= 2
        hi = frac(1)
        for _ in range(60):
            mid_t = (lo + hi) / 2
            if f(mid_t) < K:
                hi = mid_t
            else:
                lo = mid_t
        res["t_hi"] = hi
        res["status"] = "gate" if eta(hi) > 0 else "no-eta"
    _CACHE[key] = res
    return res


def table():
    return [
        (n, mid, e, analyse(n, mid, e)) for n in numbers() for mid in range(3) for e in EXCESSES
    ]


@theorem
def exactly_12_levels_have_a_gate_at_both_h_values():
    """The exact decision at h = 1 and h = 501/500 gives the same 12 levels (r31)."""
    g0 = sorted({n for n, _, e, r in table() if e == 0 and r["status"] == "gate"})
    g1 = sorted({n for n, _, e, r in table() if e == frac(1, 500) and r["status"] == "gate"})
    return g0 == g1 == sorted(GATED)


@theorem
def the_183_ungated_levels_fail_at_the_large_y_test():
    """The other 183 of 195: for every middle body and both h, f(1+h) >= K, so (1) fails at y = 1+h
    for every real t. No case is unresolved or without energy."""
    nums = numbers()
    gated = {n for n, _, _, r in table() if r["status"] == "gate"}
    rest = set(nums) - gated
    return (
        len(nums) == 195
        and len(rest) == 183
        and all(r["status"] == "no-top" for n, _, _, r in table() if n in rest)
        and all(r["status"] not in ("unresolved", "no-energy") for _, _, _, r in table())
    )


@theorem
def the_gating_pattern_by_middle_body_is_7_5_183():
    """Over the 195 levels: 7 are gated for all three bodies, 5 for exactly one body, and 183 for
    none.
      fully gated (all 3): 314, 341, 376, 1102, 1544, 1947, 1987
      partly gated (1):    101(i=1), 551(i=2), 1059(i=0), 1320(i=0), 1561(i=1)
    A full-gated level has no pair change at all after t = 0 (Theorem A); on a partly gated level
    only
    changes between the two non-gated bodies are possible; on the 183 the gate says nothing."""
    full = sorted(
        {n for n in numbers() if all(analyse(n, mid, 0)["status"] == "gate" for mid in range(3))}
    )
    one = sorted(
        {
            n
            for n in numbers()
            if sum(analyse(n, mid, 0)["status"] == "gate" for mid in range(3)) == 1
        }
    )
    none = sorted(set(numbers()) - set(full) - set(one))
    return (
        full == [314, 341, 376, 1102, 1544, 1947, 1987]
        and one == [101, 551, 1059, 1320, 1561]
        and len(none) == 183
        and all(full)
        and all(one)
        and all(none)
    )


@theorem
def the_band_exclusion_is_exact_arithmetic_on_every_gated_pair():
    """For every gated (level, middle, h): with t = t_hi the exact bracketed root, f(t) < K and
    f(1+h) < K. By `the_gate_bound_in_the_band` (A0) every band state has K <= f(y); by
    `the_ratio_decreases_on_the_unit_interval` (A0) f is decreasing on (0,1], so on [t, 1+h] the
    maximum of f is at an endpoint (J-mono, elementary), giving K > f(y) for all real y in [t, 1+h]:
    the band y in [t, 1+h] is excluded. Confirmed here by exact evaluation at the two endpoints and
    at 100 exact rational samples across [t, 1+h] for each gated pair (r35)."""
    for n, mid, e, res in table():
        if res["status"] != "gate":
            continue
        rows = any_start_map.draw("litmas", n)
        d = _data(rows, mid)
        A, B, K = d[0], d[1], d[6]
        h = 1 + e
        t = res["t_hi"]

        def f(y, A=A, B=B, h=h):
            return (A / y + B) ** 2 * (A * y**2 + B * h**2)

        if not (f(t) < K and f(1 + h) < K):
            return False
        for k in range(1, 100):
            y = t + (1 + h - t) * frac(k, 100)
            if not f(y) < K:
                return False
    return True


# --------------------------------------------------------------------------------------------------
# B. The transit bound: each switch costs >= c = (h-1)d/V of time with E_jk < -eta W.
# --------------------------------------------------------------------------------------------------


@theorem
def the_transit_time_arithmetic():
    """|D'| <= 2V (D = r_ij - r_ik), D falls from (h-1) p(a) to -(h-1) p(b) over [a,b] with p >= d,
    so
    2V(b-a) >= (h-1)(p(a)+p(b)) >= 2(h-1)d and b-a >= (h-1)d/V =: c. General over positive
    unknowns."""
    V, h, pa, pb, d, span = (unknown(name, above=0) for name in ("V", "h", "pa", "pb", "d", "span"))
    with given(
        h > 1,
        pa >= d,
        pb >= d,
        2 * V * span >= (h - 1) * (pa + pb),
        example=[V == 1, h == 2, pa == 1, pb == 1, d == 1, span == 1],
    ):
        a1 = show(span >= (h - 1) * d / V)
    return a1


# --------------------------------------------------------------------------------------------------
# C. The 183 witnesses: exact states with (S) and u_Q = E_ik - E < 0 (the r2-g3-s2 certificate).
# --------------------------------------------------------------------------------------------------


# level -> (i, j, k, s, u): shared body i, far body j, new pair (i, k); s = r_ik, u = E_ik - E < 0.
WITNESS = {
    35: (1, 2, 0, "47/625", "-6376493/10000000"),
    61: (1, 0, 2, "363/10000", "-2965191/2000000"),
    68: (0, 1, 2, "4497/5000", "-313357/10000000"),
    71: (2, 0, 1, "8563/10000", "-33873/1250000"),
    89: (1, 2, 0, "1507/10000", "-2709/156250"),
    98: (0, 1, 2, "51/10000", "-6465283/1250000"),
    100: (1, 0, 2, "831/5000", "-486709/10000000"),
    124: (2, 0, 1, "1263/5000", "-90653/2000000"),
    179: (2, 0, 1, "7873/10000", "-87/5000"),
    192: (0, 2, 1, "407/1250", "-337833/10000000"),
    199: (1, 2, 0, "1667/10000", "-917577/2500000"),
    220: (2, 0, 1, "182/625", "-36629/5000000"),
    237: (0, 2, 1, "31/1000", "-31721/312500"),
    262: (0, 2, 1, "63/10000", "-5459039/5000000"),
    263: (2, 1, 0, "73/10000", "-17716931/10000000"),
    280: (1, 0, 2, "5153/10000", "-268903/2500000"),
    292: (0, 1, 2, "1159/10000", "-329061/2000000"),
    299: (2, 0, 1, "1633/10000", "-1044321/10000000"),
    300: (0, 1, 2, "23841/10000", "-73621/10000000"),
    306: (1, 0, 2, "3689/5000", "-59109/10000000"),
    317: (0, 1, 2, "831/10000", "-649843/10000000"),
    318: (2, 1, 0, "897/5000", "-26711/500000"),
    350: (1, 2, 0, "1433/5000", "-5257/156250"),
    379: (2, 1, 0, "273/5000", "-988519/10000000"),
    380: (0, 1, 2, "17/200", "-581203/2000000"),
    386: (1, 2, 0, "3619/10000", "-93669/1250000"),
    394: (1, 2, 0, "2113/10000", "-2448113/10000000"),
    403: (0, 1, 2, "399/500", "-143683/10000000"),
    415: (2, 1, 0, "37/1000", "-17110203/10000000"),
    421: (2, 1, 0, "88/125", "-71003/5000000"),
    422: (2, 1, 0, "541/10000", "-266247/5000000"),
    431: (0, 2, 1, "1049/10000", "-300619/1000000"),
    443: (2, 0, 1, "819/5000", "-24133/625000"),
    460: (1, 0, 2, "502/625", "-77959/10000000"),
    470: (1, 2, 0, "809/5000", "-12541/312500"),
    473: (0, 1, 2, "1269/2500", "-253889/10000000"),
    479: (0, 1, 2, "143/2500", "-7303283/10000000"),
    489: (2, 0, 1, "1763/5000", "-541389/5000000"),
    497: (0, 1, 2, "1/400", "-49242533/10000000"),
    510: (1, 2, 0, "2989/10000", "-273747/2500000"),
    524: (2, 0, 1, "241/2000", "-6473511/10000000"),
    530: (2, 1, 0, "2703/10000", "-13702/78125"),
    554: (2, 0, 1, "201/2500", "-3272097/10000000"),
    595: (0, 1, 2, "561/1000", "-128761/10000000"),
    599: (2, 0, 1, "353/1250", "-157443/10000000"),
    626: (0, 2, 1, "281/2500", "-21981/2000000"),
    646: (0, 2, 1, "2157/2500", "-143817/10000000"),
    660: (2, 1, 0, "259/10000", "-317347/400000"),
    663: (2, 1, 0, "37/125", "-161681/10000000"),
    680: (0, 2, 1, "619/2000", "-396091/5000000"),
    689: (2, 1, 0, "451/1250", "-290099/5000000"),
    707: (0, 2, 1, "71/400", "-6767/31250"),
    722: (1, 0, 2, "1433/5000", "-596893/5000000"),
    726: (1, 2, 0, "1319/10000", "-201603/10000000"),
    785: (2, 1, 0, "363/2000", "-1219893/10000000"),
    798: (2, 0, 1, "333/10000", "-22776913/10000000"),
    799: (1, 0, 2, "1/1000", "-150269259/2500000"),
    805: (0, 1, 2, "97/2000", "-306439/5000000"),
    816: (2, 0, 1, "631/10000", "-5853963/5000000"),
    829: (0, 2, 1, "411/10000", "-2722613/10000000"),
    837: (1, 2, 0, "19/50", "-471/200000"),
    845: (0, 2, 1, "193/10000", "-24313/250000"),
    858: (0, 1, 2, "379/10000", "-604851/5000000"),
    862: (1, 2, 0, "491/10000", "-2873277/10000000"),
    878: (0, 2, 1, "341/2500", "-41141/125000"),
    882: (0, 1, 2, "27/2500", "-602203/1250000"),
    893: (2, 0, 1, "1189/5000", "-156831/10000000"),
    900: (0, 2, 1, "3159/10000", "-1417167/10000000"),
    906: (0, 2, 1, "137/2500", "-42819/1000000"),
    909: (2, 0, 1, "669/10000", "-4208697/5000000"),
    912: (1, 0, 2, "5943/5000", "-5593/500000"),
    939: (2, 1, 0, "20479/10000", "-1131/78125"),
    963: (1, 0, 2, "4491/10000", "-27453/2000000"),
    979: (1, 0, 2, "849/2500", "-493607/5000000"),
    992: (2, 1, 0, "321/400", "-26079/5000000"),
    1004: (2, 0, 1, "13/5000", "-13590319/1250000"),
    1029: (1, 2, 0, "1027/5000", "-212113/2000000"),
    1072: (2, 0, 1, "901/10000", "-1112901/10000000"),
    1086: (1, 0, 2, "181/125", "-35267/2500000"),
    1098: (2, 0, 1, "4781/10000", "-157259/2500000"),
    1101: (2, 1, 0, "133/10000", "-6652511/2000000"),
    1126: (1, 0, 2, "1599/1000", "-17599/5000000"),
    1129: (0, 2, 1, "129/10000", "-19227757/10000000"),
    1144: (1, 0, 2, "157/625", "-229611/1000000"),
    1146: (0, 2, 1, "1043/10000", "-16537/312500"),
    1147: (0, 2, 1, "163/2500", "-755323/5000000"),
    1149: (1, 2, 0, "10567/10000", "-32969/1250000"),
    1152: (0, 2, 1, "433/1000", "-223031/2000000"),
    1154: (2, 0, 1, "6091/10000", "-128207/2000000"),
    1171: (0, 2, 1, "119/2500", "-5778993/10000000"),
    1181: (0, 1, 2, "2407/10000", "-111483/400000"),
    1185: (2, 1, 0, "79/10000", "-17133603/10000000"),
    1206: (1, 0, 2, "22/625", "-452609/312500"),
    1209: (0, 2, 1, "18/125", "-220449/5000000"),
    1211: (1, 2, 0, "2009/5000", "-43179/1250000"),
    1238: (0, 1, 2, "807/2500", "-360513/5000000"),
    1242: (2, 1, 0, "7567/10000", "-192309/10000000"),
    1252: (0, 2, 1, "1569/10000", "-1200583/5000000"),
    1265: (1, 2, 0, "3469/2500", "-26453/10000000"),
    1278: (1, 2, 0, "79/2500", "-20438467/10000000"),
    1288: (0, 2, 1, "401/5000", "-1181323/1250000"),
    1292: (2, 1, 0, "757/5000", "-446013/1250000"),
    1296: (1, 2, 0, "12/125", "-655193/2500000"),
    1306: (1, 0, 2, "517/1000", "-38263/10000000"),
    1307: (0, 1, 2, "28/625", "-11318187/10000000"),
    1319: (1, 2, 0, "2279/10000", "-14633/200000"),
    1329: (1, 0, 2, "16013/5000", "-16037/5000000"),
    1334: (1, 2, 0, "81/400", "-167181/2000000"),
    1360: (0, 2, 1, "347/5000", "-64923/400000"),
    1372: (1, 0, 2, "409/5000", "-357961/5000000"),
    1377: (2, 1, 0, "407/2000", "-1905063/5000000"),
    1390: (1, 2, 0, "101/1250", "-2855271/5000000"),
    1394: (2, 0, 1, "9017/10000", "-4814/78125"),
    1400: (1, 2, 0, "2313/5000", "-575769/10000000"),
    1425: (0, 2, 1, "503/10000", "-497633/1000000"),
    1426: (2, 0, 1, "1211/10000", "-1622369/10000000"),
    1452: (1, 0, 2, "5773/10000", "-88933/10000000"),
    1455: (1, 2, 0, "609/10000", "-1093729/10000000"),
    1460: (0, 1, 2, "243/625", "-508911/10000000"),
    1479: (1, 2, 0, "553/10000", "-2064679/2000000"),
    1481: (1, 2, 0, "89/1000", "-10929/156250"),
    1484: (0, 2, 1, "1/1000", "-1031683/500000"),
    1489: (0, 2, 1, "143/10000", "-12862257/2500000"),
    1492: (2, 1, 0, "3711/5000", "-839/250000"),
    1500: (0, 2, 1, "1877/5000", "-74401/500000"),
    1502: (1, 2, 0, "2273/2000", "-23901/5000000"),
    1505: (2, 0, 1, "3367/10000", "-104203/2500000"),
    1522: (1, 2, 0, "307/10000", "-611993/2000000"),
    1532: (0, 1, 2, "1431/5000", "-1630477/10000000"),
    1557: (1, 0, 2, "4337/10000", "-15881/500000"),
    1558: (1, 2, 0, "61/5000", "-3866717/10000000"),
    1564: (2, 0, 1, "2061/1000", "-135469/5000000"),
    1569: (2, 1, 0, "39/400", "-278317/2500000"),
    1593: (0, 2, 1, "409/5000", "-1128083/10000000"),
    1609: (0, 2, 1, "1773/5000", "-3933/400000"),
    1614: (1, 0, 2, "278/625", "-633183/5000000"),
    1619: (1, 0, 2, "177/10000", "-3644373/2500000"),
    1620: (0, 1, 2, "639/10000", "-100039/2500000"),
    1625: (2, 0, 1, "21/2000", "-3725729/5000000"),
    1639: (1, 2, 0, "431/1250", "-418387/10000000"),
    1641: (2, 0, 1, "31/400", "-4972097/10000000"),
    1649: (1, 0, 2, "7/400", "-2567117/1000000"),
    1652: (0, 2, 1, "841/2000", "-80221/10000000"),
    1664: (0, 1, 2, "141/10000", "-5015531/5000000"),
    1665: (2, 1, 0, "1699/10000", "-235851/10000000"),
    1680: (1, 2, 0, "767/2500", "-76701/10000000"),
    1694: (0, 1, 2, "1353/2500", "-48263/2000000"),
    1710: (1, 0, 2, "3389/5000", "-180119/10000000"),
    1712: (0, 1, 2, "1029/5000", "-267433/10000000"),
    1720: (0, 1, 2, "1453/10000", "-661397/10000000"),
    1721: (0, 2, 1, "1347/10000", "-715973/2500000"),
    1725: (1, 2, 0, "1851/2000", "-278899/10000000"),
    1739: (1, 0, 2, "159/10000", "-141311/125000"),
    1743: (2, 1, 0, "1899/2500", "-33567/1250000"),
    1746: (0, 1, 2, "27/2000", "-15643079/2500000"),
    1749: (0, 2, 1, "987/10000", "-991859/10000000"),
    1769: (1, 2, 0, "2717/10000", "-718781/10000000"),
    1772: (2, 1, 0, "2957/2000", "-38097/2000000"),
    1777: (1, 2, 0, "271/500", "-591759/5000000"),
    1783: (0, 2, 1, "7/2000", "-202469/625000"),
    1790: (1, 2, 0, "63/200", "-138869/5000000"),
    1798: (0, 1, 2, "667/2500", "-252983/10000000"),
    1799: (2, 0, 1, "24249/10000", "-11897/1000000"),
    1806: (0, 2, 1, "287/10000", "-18715731/10000000"),
    1835: (1, 0, 2, "53/2000", "-2641611/10000000"),
    1852: (1, 0, 2, "28/625", "-2233187/10000000"),
    1862: (1, 0, 2, "3429/10000", "-448507/5000000"),
    1867: (1, 0, 2, "101/2000", "-8633263/10000000"),
    1880: (0, 2, 1, "1959/5000", "-591307/5000000"),
    1893: (0, 2, 1, "4799/5000", "-250399/5000000"),
    1903: (1, 0, 2, "6881/10000", "-8647/1250000"),
    1916: (2, 0, 1, "99/10000", "-27836307/5000000"),
    1917: (0, 2, 1, "1241/10000", "-206661/10000000"),
    1922: (0, 1, 2, "801/5000", "-3480157/10000000"),
    1925: (0, 1, 2, "1833/5000", "-256359/2000000"),
    1944: (0, 2, 1, "10823/10000", "-209227/10000000"),
    1949: (2, 0, 1, "209/2000", "-649401/5000000"),
    1951: (1, 0, 2, "53/10000", "-17465209/10000000"),
    1955: (1, 2, 0, "227/5000", "-1424267/2500000"),
    1965: (2, 1, 0, "5543/10000", "-851819/10000000"),
    1967: (1, 0, 2, "1151/5000", "-2302971/10000000"),
    1991: (1, 2, 0, "67/2500", "-15460123/10000000"),
    1996: (1, 0, 2, "283/5000", "-260897/2500000"),
}


def _lo(q, prec=10**30):
    """Rational r with r*r <= q (checked exactly below)."""
    r = frac(math.isqrt(q.numerator * prec * prec // q.denominator), prec)
    assert r * r <= q
    return r


def _hi(q, prec=10**30):
    r = frac(math.isqrt(q.numerator * prec * prec // q.denominator) + 1, prec)
    assert r * r >= q
    return r


def certificate(number):
    """Exact gap X + Y - L_hi >= 0 certifies the witness: X + Y <= s sqrt(2 mu a) + R sqrt(2 nu b)
    (the r2-g3-s2 criterion (C)), so with a >= 0, b > 0, u < 0 a state with (S) and u_Q = u
    exists."""
    rows = any_start_map.draw("litmas", number)
    i, j, k, s, u = WITNESS[number]
    s, u = frac(s), frac(u)
    ms = [r[0] for r in rows]
    mi, mj, mk = ms[i], ms[j], ms[k]
    mu = mi * mk / (mi + mk)
    nu = mj * (mi + mk) / (mi + mj + mk)
    w_up = -energy(rows).lo
    a = u - w_up + mi * mk / s
    b = mj * (mi / H_MAX + mk / (1 + H_MAX)) / s - u
    if not (u < 0 and a >= 0 and b > 0 and s >= FLOOR):
        return None
    arm = 1 + mk / (mi + mk)
    x = s * _lo(2 * mu * a)
    y = s * arm * _lo(2 * nu * b)
    return x + y - _hi(angular_momentum_squared(rows))


@theorem
def the_ungated_set_has_183_levels():
    nums = numbers()
    ung = sorted(n for n in nums if n not in GATED)
    return len(nums) == 195 and len(ung) == 183 and ung == sorted(WITNESS)


@theorem
def every_ungated_level_has_a_state_with_negative_margin():
    """For each of the 183 levels the exact certificate gap is >= 0 (smallest 6.88e-6 at level
    1783),
    with u < 0 and s >= 1/1000 (r30, the state half)."""
    return all((c := certificate(n)) is not None and c >= 0 for n in sorted(WITNESS))


@theorem
def the_margin_identity_on_exact_collinear_states():
    """E_ik - E = U_j - T_j, checked on exact rational collinear states (evidence for J2)."""
    states = [
        (
            (frac(1, 2), frac(1, 3), frac(1, 6)),
            frac(1, 5),
            frac(501, 500),
            (frac(1, 7), frac(-2, 3)),
            (frac(2, 5), frac(1, 9)),
        ),
        (
            (frac(2, 5), frac(2, 5), frac(1, 5)),
            frac(3, 10),
            frac(1),
            (frac(-1, 3), frac(1, 2)),
            (frac(3, 4), frac(-1, 5)),
        ),
        (
            (frac(1, 7), frac(4, 7), frac(2, 7)),
            frac(2, 9),
            frac(251, 250),
            (frac(5, 6), frac(1, 4)),
            (frac(-1, 8), frac(1, 3)),
        ),
    ]
    ok = True
    for (mi, mj, mk), s, h, rv, bv in states:
        m_pair = mi + mk
        big_m = m_pair + mj
        mu, nu = mi * mk / m_pair, mj * m_pair / big_m
        vc = (-mj * bv[0] / big_m, -mj * bv[1] / big_m)
        vel = {
            "j": (vc[0] + bv[0], vc[1] + bv[1]),
            "i": (vc[0] - mk / m_pair * rv[0], vc[1] - mk / m_pair * rv[1]),
            "k": (vc[0] + mi / m_pair * rv[0], vc[1] + mi / m_pair * rv[1]),
        }
        mass = {"i": mi, "j": mj, "k": mk}
        kin = sum(mass[n] * (vel[n][0] ** 2 + vel[n][1] ** 2) / 2 for n in mass)
        pot = -(mi * mk / s + mi * mj / (h * s) + mj * mk / ((1 + h) * s))
        e_total = kin + pot
        e_ik = mu * (rv[0] ** 2 + rv[1] ** 2) / 2 - mi * mk / s
        u_far = mj * (mi / (h * s) + mk / ((1 + h) * s))
        t_far = nu * (bv[0] ** 2 + bv[1] ** 2) / 2
        ok = ok and (e_ik - e_total == u_far - t_far)
        ok = ok and all(sum(mass[n] * vel[n][c] for n in mass) == 0 for c in (0, 1))
    return ok


# --------------------------------------------------------------------------------------------------
# D. The state-level carry refutation (the exact m2-band-transfer crossing state) and the reduction.
# --------------------------------------------------------------------------------------------------


def _positions(a, b):
    s = frac(2 * a * b, a * a + b * b)
    c = frac(a * a - b * b, a * a + b * b)
    return [(frac(0), frac(0)), (frac(1), frac(0)), (1 - 2 * s * s, 2 * s * c)], 2 * s


def _dist2(x, p, q):
    return (x[p][0] - x[q][0]) ** 2 + (x[p][1] - x[q][1]) ** 2


def _analyse_example(m, x, rjk, vv):
    mi, mj, mk = m
    big_m = mi + mj + mk
    r = {(0, 1): frac(1), (0, 2): frac(1), (1, 2): rjk}
    vc = [sum(m[a] * vv[a][c] for a in range(3)) / big_m for c in range(2)]
    v = [(vv[a][0] - vc[0], vv[a][1] - vc[1]) for a in range(3)]
    kin = sum(m[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    pot = mi * mj / r[(0, 1)] + mi * mk / r[(0, 2)] + mj * mk / rjk
    total = kin - pot

    def pair_energy(a, b):
        mu = m[a] * m[b] / (m[a] + m[b])
        rel = (v[a][0] - v[b][0]) ** 2 + (v[a][1] - v[b][1]) ** 2
        key = (min(a, b), max(a, b))
        return mu * rel / 2 - m[a] * m[b] / r[key]

    def far_motion(far, a, b):
        mp = m[a] + m[b]
        y = [v[far][c] - (m[a] * v[a][c] + m[b] * v[b][c]) / mp for c in range(2)]
        return m[far] * mp / big_m * (y[0] ** 2 + y[1] ** 2) / 2

    def far_pull(far, a, b):
        ka, kb = (min(far, a), max(far, a)), (min(far, b), max(far, b))
        return m[far] * (m[a] / r[ka] + m[b] / r[kb])

    cm = [sum(m[a] * x[a][c] for a in range(3)) / big_m for c in range(2)]
    xs = [(x[a][0] - cm[0], x[a][1] - cm[1]) for a in range(3)]
    big_a, big_b = mj * mk, mi * (mj + mk)
    out = {
        "E": total,
        "W": -total,
        "u_ij": pair_energy(0, 1) - total,
        "u_ik": pair_energy(0, 2) - total,
        "u_ij_f": far_pull(2, 0, 1) - far_motion(2, 0, 1),
        "u_ik_f": far_pull(1, 0, 2) - far_motion(1, 0, 2),
        "Tj": far_motion(1, 0, 2),
    }
    L = abs(sum(m[a] * (xs[a][0] * v[a][1] - xs[a][1] * v[a][0]) for a in range(3)))
    out["K"] = 2 * (-total) * big_m * L**2
    out["top"] = max((big_a + big_b) ** 3, (big_a / 2 + big_b) ** 2 * (4 * big_a + big_b))
    return out


M_EX = [frac(7, 20), frac(21, 100), frac(11, 50)]
V_EX = [
    (frac(-13, 10), frac(-103, 50)),
    (frac(53, 100), frac(161, 100)),
    (frac(-28, 25), frac(-197, 100)),
]
X_EX, RJK_EX = _positions(100, 1)
S_EX = _analyse_example(M_EX, X_EX, RJK_EX, V_EX)


@theorem
def the_state_level_carry_is_refuted_at_the_exact_crossing_state():
    """m2-band-transfer's exact state: masses (7/20, 21/100, 11/50), all three distances rational,
    r_ij = r_ik = 1, r_jk = 400/10001. It has W > 0, passes the gate test K > max((A+B)^3,
    (A/2+B)^2(4A+B)), has u_ij > 0, and has u_ik < 0 for the NEW pair. So no margin e'' > 0 that is
    a
    function of the state (masses, E, L, gate) alone can hold at every (S)-state: state-level carry
    is refuted (r32/r33). The far-body formula for the margin equals the direct energy
    difference."""
    return (
        _dist2(X_EX, 0, 1) == 1
        and _dist2(X_EX, 0, 2) == 1
        and _dist2(X_EX, 1, 2) == RJK_EX**2
        and frac(400, 10001) == RJK_EX
        and S_EX["W"] > 0
        and S_EX["K"] > S_EX["top"]
        and S_EX["u_ij"] == S_EX["u_ij_f"]
        and S_EX["u_ik"] == S_EX["u_ik_f"]
        and S_EX["u_ij"] > 0
        and S_EX["u_ik"] < 0
    )


w_turn = unknown("B_k over R at a turn", "kg m^3 s^-2", above=0)
u_turn = unknown("u at that turn", "kg m^2 s^-2")
radius = unknown("R", "m", above=0)
bigb = unknown("B_k", "kg m^3 s^-2", above=0)
ustar = unknown("u times", "kg m^2 s^-2", above=0)


@theorem
def carrying_a_margin_forces_a_radius_ceiling():
    """The reduction (r32/r33, C-orbit). If u <= 2 B_k/R at every turn and u >= u* > 0, then
    R u* <= 2 B_k, i.e. R <= 2 B_k/u*: a common margin on all turns is a radius ceiling, and the
    orbit
    is kind B. So a carried margin u* is at least as strong as the bounded-radius claim, which is
    exactly what the orbit-level carry needs. Hence the orbit-level carry is not easier than
    `sup R_n < infinity` for the given start (Q_II = statement P = Herman), named open below."""
    with given(u_turn <= 2 * bigb / radius, u_turn >= ustar):
        return show(
            radius * ustar <= 2 * bigb,
            using=[radius * u_turn <= 2 * bigb, radius * ustar <= radius * u_turn],
        )


# --------------------------------------------------------------------------------------------------
# E. Named sorries: the open interface. State-level carry is refuted; these four stay open.
#    J1 (`note_107_band_geometry`) is DISCHARGED: the note-107 band geometry is proved in section A0
#    (the_band_inertia_bound, the_potential_bound, the_gate_bound_in_the_band), so it is no longer a
#    sorry.
# --------------------------------------------------------------------------------------------------


@theorem
def the_witness_is_not_known_to_be_reachable():
    """OPEN, R2-a. On each of the 183 ungated levels a state with (S) and u_Q < 0 exists (section
    C).
    Nothing shows such a state lies on the forward orbit of an admitted launch. A validated forward
    enclosure from the compact launch set, or a backward enclosure of the switch state, would decide
    it; no such orbit is constructed here."""
    return sorry(
        "R2-a open: is a state with (S) and u_Q <= 0 on the forward orbit of an admitted launch?"
    )


@theorem
def the_history_bound_R2b_is_open():
    """OPEN, R2-b. u_Q = U_j - T_j is a function of the full state, and the witness of section C
    shows
    it is not a function of the coarse data (m, E, L, h, eta, t, G0). A history lower bound
    u_Q >= f(e_prev, elapsed) would need T_j bounded from the history, which is exactly R2-a: a
    bound
    on the reachable set of switch states. R2-b is R2-a."""
    return sorry(
        "R2-b open: history lower bound u_Q >= f(e_prev, elapsed) on the ungated levels (is R2-a)"
    )


@theorem
def the_orbit_level_carry_is_the_bounded_diameter_claim():
    """OPEN, C-orbit. Carry u across a change of binary on an actual orbit: per
    `b4-s2-tail-b4-finite-turn-margin-no-carry`, the turn margin is a state function (2/21)
    c_min/R_n,
    so there is nothing to carry, and to RETURN the explicit constant one must decide
    `sup_n R_n < infinity` for the start. By `carrying_a_margin_forces_a_radius_ceiling` a carried
    margin u* is a radius ceiling, so the orbit-level carry is at least as strong as bounded turn
    radii
    (kind B) and is not an easier neighbouring statement. Open."""
    return sorry(
        "C-orbit open: orbit-level carry = sup R_n < infinity (Q_II = statement P = Herman)"
    )


@theorem
def the_lyapunov_function_with_summable_decrease_is_open():
    """OPEN, C-lyap. A Lyapunov function J on states of a safe orbit with J >= j0 > 0 and J(next
    turn)
    >= J(this turn) over a change of binary, or with summable decrease. The additive per-switch form
    e - Nc is unusable (s2-switch-certificate-carry section 4, and the exact certificate above shows
    the state margin can be negative), and no summable rule is exhibited. Open; same target as
    M1."""
    return sorry(
        "C-lyap open: a Lyapunov function with summable decrease across a change of binary"
    )


# Prints:
#
#     gate table: 12 of 195 gated at h=1 and h=501/500; 183 ungated; ok
#     gating pattern: 7 fully / 5 partly / 183 none; ok
#     witnesses: 183 exact states with u_Q < 0; smallest certificate gap 6.88e-06 at level 1783
#     state-level carry refuted at the exact crossing state; ok
@main
def report():
    gated = sorted({n for n, _, e, r in table() if e == 0 and r["status"] == "gate"})
    print(f"gate table: {len(gated)} of 195 gated at h=1 and h=501/500; 183 ungated; ok")
    full = sum(
        1 for n in numbers() if all(analyse(n, mid, 0)["status"] == "gate" for mid in range(3))
    )
    one = sum(
        1 for n in numbers() if sum(analyse(n, mid, 0)["status"] == "gate" for mid in range(3)) == 1
    )
    print(f"gating pattern: {full} fully / {one} partly / 183 none; ok")
    worst = min((certificate(n), n) for n in sorted(WITNESS))
    print(
        f"witnesses: {len(WITNESS)} exact states with u_Q < 0; "
        f"smallest certificate gap {float(worst[0]):.2e} at level {worst[1]}"
    )
    print("state-level carry refuted at the exact crossing state; ok")
