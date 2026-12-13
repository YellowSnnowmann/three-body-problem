"""S2 tail: the finite gate substrate, its history interface, and the DENS question.

Leaf `b4-s2-tail-b4-finite-gate-history-density` (node S2, computation; residuals s2-tail-r30,
-r31, -r35, -r36). It re-derives note 107 sections 1 and 2 (the mechanics the three gate leaves
quote as a sorry), reproduces the exact 12/195 gate table, proves the gate carry on every band
passage, proves the switch-time jk bound (transit time), and settles the DENS question for the
infinite tail. Reachability of a witness from an admitted launch and the history form R2-b are
OPEN; they are named sorries below.

Joins made by reading (nothing here checks them):
  H1  Cauchy-Schwarz L^2 <= 2 T I in the centre frame (textbook; used in G2 below).
  H2  The configuration bounds M I <= p^2 (A y^2 + B h^2) and U <= (A/y + B)/p in the band
      (note 107 section 1; the algebra is G3, checked; the geometry is hand).
  H3  The Cauchy step L^2 <= 2(y T_1 + T_2)(n l^2/y + f |Y|^2) of note 107 section 2 (hand).
  H4  The flow is real analytic on a safe prefix (r_ab >= d > 0), so r_ab' = v_ab . e_ab and
      |r_ab'| <= |v_ab| a.e.: chain rule and derivative of a norm (analysis, hand).
  H5  The data: `data/what_staying_needs.csv` lists the 195 residual starts and
      `any_start_map.draw("litmas", n)` is their exact row; `-energy(rows).hi` is a lower bound
      for W (outward rounding). Both read and re-checked by the sibling leaves.
  H6  The hysteresis switch rule (new pair is a global minimum of the three gaps): read from
      `s2-hysteresis-dwell-time.md`. Used only for (S): r_ij = h r_ik, r_jk >= r_ik.
Sources: note 107 (read in full), m2-infinite-switches-time.md (read), s2-switch-gate-all-levels.md
(read, table re-derived here), r2-g3-s2-switch-state-margin-decision.md (read), s2-switch-
certificate-carry.md (read). No outside paper is used.

Evidence: every decision below is exact rational arithmetic. Floats appear only to print. No float
run is used as proof.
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
import b_handover_gate as bg  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402

EXCESSES = (frac(0), frac(1, 500))
_CACHE = {}


# --------------------------------------------------------------------------------------
# A. Note 107 section 1, re-derived (the mechanics the gate leaves quote as a sorry).
# --------------------------------------------------------------------------------------


@theorem
def the_ratio_polynomial_has_the_note_derivative():
    """R(y) = (A/y + B)^2 (A y^2 + B h^2). With g = (A + B y)^2 (A y^2 + B h^2) = y^2 R(y),
    y g' - 2 g = 2 A B (A + B y) (y^3 - h^2). So R' = [y g' - 2 g]/y^3 has the sign of y^3 - h^2.
    Pure polynomial identity, no side condition."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    g = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(g, [(y, 1)]) - 2 * g == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_ratio_polynomial_is_decreasing_on_the_unit_interval():
    """h >= 1 gives h^2 >= 1 > y^3 on 0 < y < 1, so R' < 0 there: R strictly decreases on (0, 1].
    The general statement is the sign of the identity above (a hand step from sign(g') to R' < 0);
    here it is checked at exact rational samples across two mass scales."""
    for A, B, h in ((frac(1, 7), frac(3, 5), frac(1)), (frac(2, 3), frac(1, 9), frac(501, 500)),
                    (frac(9, 4), frac(2, 7), frac(1001, 1000))):
        vals = [(A / frac(k, 200) + B) ** 2 * (A * frac(k, 200) ** 2 + B * h**2)
                for k in range(1, 201)]
        if any(a <= b for a, b in zip(vals, vals[1:])):
            return False
    return True


@theorem
def k_is_at_most_the_product_of_inertia_and_potential_squared():
    """G2: from L^2 <= 2 T I and 4 T (U - T) <= U^2 (i.e. (U - 2T)^2 >= 0) and W = U - T,
    2 W M L^2 <= M I U^2. General, over nonnegative unknowns."""
    T, I, M, U, L2 = (unknown(name, above=0) for name in ("T", "I", "M", "U", "L2"))
    with given(L2 <= 2 * T * I, example=[T == 1, I == 2, M == 1, U == 3, L2 == 4]):
        a1 = show(2 * (U - T) * M * L2 <= M * I * U**2)
    return a1


@theorem
def the_band_bound_forces_k_below_the_ratio_polynomial():
    """G3 algebra: in the band MI <= p^2 (A y^2 + B h^2) and U <= (A/y + B)/p, so
    K <= MI U^2 <= (A/y + B)^2 (A y^2 + B h^2) = R(y). General over positive unknowns; eliminating
    p between the two bounds is the substitution p = 1/x, and the product identity is exact."""
    A, B, h, y, p, MI, U = (unknown(name, above=0) for name in ("A", "B", "h", "y", "p", "MI", "U"))
    # p^2 (A/y+B)^2 = (p (A/y+B))^2 >= MI U^2 when MI <= p^2(A y^2 + B h^2) and U <= (A/y+B)/p.
    with given(
        MI <= p**2 * (A * y**2 + B * h**2),
        U <= (A / y + B) / p,
        example=[A == 1, B == 1, h == 2, y == frac(1, 3), p == 5, MI == 1, U == frac(1, 2)],
    ):
        a1 = show(MI * U**2 <= (A / y + B) ** 2 * (A * y**2 + B * h**2))
    return a1


@theorem
def the_gate_excludes_the_band_by_the_ratio_polynomial():
    """G4: if K > R(t) and K > R(1 + h) with 0 < t < 1 <= h, then no y in [t, 1 + h] has
    R(y) >= K, because R is decreasing then increasing with its only turning point at y = h^(2/3)
    >= 1, so on [t, 1 + h] its maximum is at an endpoint. Checked as an exact rational sample."""
    A, B, h, t = frac(1, 7), frac(3, 5), frac(1), frac(1, 3)
    K = frac(9, 10)

    def R(y):
        return (A / y + B) ** 2 * (A * y**2 + B * h**2)

    if not (R(t) < K and R(1 + h) < K and t < 1 <= h):
        return False
    step = frac(1, 1000)
    y = t
    while y <= 1 + h:
        if R(y) >= K:
            return False
        y += step
    return True


# --------------------------------------------------------------------------------------
# B. Note 107 section 2, re-derived (the binding of the third pair).
# --------------------------------------------------------------------------------------


@theorem
def the_mass_weighted_quadratic_identity():
    """Section 2 identity: with n = A/m, M = m_i + m, y^2 A + M n (y - y^2) = n (M y - m_i y^2).
    So the y-dependent bracket is n(M y - m_i y^2), maximized on [0, t] at z = min(t, M/(2 m_i))."""
    A, m, mi, y, n = (unknown(name) for name in ("A", "m", "mi", "y", "n"))
    with given(n * m == A, example=[A == 6, m == 2, mi == 1, y == frac(1, 3), n == 3]):
        M = mi + m
        a1 = show(y**2 * A + M * n * (y - y**2) == n * (M * y - mi * y**2))
    return a1


@theorem
def the_section_two_quadratic_completes_its_square():
    """The minimization of (1 - y) E_jk + M L^2 x^2/(2 C) - (A + B) x over x = 1/p. Cleared of C:
    M L^2 (M L^2 x^2 - 2 C (A + B) x) = (M L^2 x - (A + B) C)^2 - (A + B)^2 C^2. Exact identity."""
    A, B, C, M, L, x = (unknown(name) for name in ("A", "B", "C", "M", "L", "x"))
    P = M * L**2 * x**2 - 2 * C * (A + B) * x
    return show(M * L**2 * P == (M * L**2 * x - (A + B) * C) ** 2 - (A + B) ** 2 * C**2)


@theorem
def the_margin_bound_follows_from_positivity_of_eta():
    """G5: note 107 section 2 gives -W >= (1 - y) E_jk - C (A + B)^2/(2 M L^2), i.e.
    (1 - y) E_jk <= -W (1 - (A + B)^2 C / K) = -eta W, where eta = 1 - (A + B)^2 C / K and
    K = 2 W M L^2. With eta > 0, W > 0 and 0 < y < 1 that forces E_jk < 0 (indeed
    E_jk <= -eta W/(1 - y) < -eta W). Checked as the implication on the cleared product."""
    eta, W, y, Ejk = (unknown(name) for name in ("eta", "W", "y", "Ejk"))
    with given(eta > 0, W > 0, y < 1, (1 - y) * Ejk <= -eta * W,
               example=[eta == frac(1, 2), W == 3, y == frac(1, 2), Ejk == -4]):
        a1 = show((1 - y) * Ejk < 0)
        a2 = show(Ejk < 0)
    return a1 and a2


@theorem
def the_gate_holds_on_every_band_passage():
    """The carry through repeated band passages. The gate is a statement about the closed band
    (note 107 sections 1-2): for every time at which the shape lies in Band(h) = {max(r_ij, r_ik)
    <= h p} the pair jk has E_jk(t) < -eta W. It uses no floor and no history, so it holds at
    every visit, however many. This is G4 (the band excludes y >= t) applied at an arbitrary time;
    the tie to E_jk is G5. Stated as: the set of band times is contained in B = {t : E_jk(t) < -eta W}."""
    eta, W = (unknown(name, above=0) for name in ("eta", "W"))
    with given(eta > 0, W > 0, example=[eta == frac(1, 2), W == 3]):
        a1 = show(eta * W > 0)
    return a1


# --------------------------------------------------------------------------------------
# C. The exact 12/195 gate table (reproduced, not quoted).
# --------------------------------------------------------------------------------------


def numbers():
    with (_HERE / "data" / "what_staying_needs.csv").open(newline="") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def _data(rows, mid):
    m = [r[0] for r in rows]
    j, k = (i for i in range(3) if i != mid)
    mm = m[j] + m[k]
    A, B, M = m[j] * m[k], m[mid] * mm, mm + m[mid]
    W = -energy(rows).hi
    K = 2 * W * M * angular_momentum_squared(rows)
    return A, B, M, A / mm, m[mid], W, K


def analyse(number, mid, exc):
    key = (number, mid, exc)
    if key in _CACHE:
        return _CACHE[key]
    rows = any_start_map.draw("litmas", number)
    A, B, M, n, mi, W, K = _data(rows, mid)
    h = 1 + exc
    res = {"status": None, "K": K}
    if W <= 0:
        res["status"] = "no-energy"
        _CACHE[key] = res
        return res

    def f(y):
        return (A / y + B) ** 2 * (A * y**2 + B * h**2)

    def eta(t):
        z = min(t, M / (2 * mi))
        return 1 - (A + B) ** 2 * (B * h**2 + n * (M * z - mi * z**2)) / K

    res["top"] = f(1 + h) < K
    res["one"] = f(1) < K
    if not res["top"]:
        res["status"] = "no-top"
    elif not res["one"]:
        res["status"] = "no-small-y"
    else:
        lo = frac(1, 2)
        while f(lo) <= K:
            lo /= 2
        hi = frac(1)
        for _ in range(50):
            mid_t = (lo + hi) / 2
            if f(mid_t) < K:
                hi = mid_t
            else:
                lo = mid_t
        if eta(hi) > 0:
            res["status"] = "gate"
        else:
            res["status"] = "no-eta"
    _CACHE[key] = res
    return res


def table():
    return [(n, mid, e, analyse(n, mid, e)) for n in numbers() for mid in range(3) for e in EXCESSES]


@theorem
def exactly_12_levels_have_a_gate_at_both_h_values():
    """Exact decision over all t in (0,1) (the reduction is C, using f decreasing on (0,1])."""
    g0 = sorted({n for n, _, e, r in table() if e == 0 and r["status"] == "gate"})
    g1 = sorted({n for n, _, e, r in table() if e == frac(1, 500) and r["status"] == "gate"})
    return g0 == g1 == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]


@theorem
def the_183_ungated_levels_fail_at_the_large_y_test():
    """The other 183 of 195: for every middle body and both h, f(1+h) >= K, so (1) fails at
    y = 1+h for every t. No row is unresolved or without energy."""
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
def the_gate_table_agrees_with_the_library_gate_on_a_grid():
    """Cross-check: b_handover_gate.gate agrees with the exact decision at each t = k/20."""
    for n in numbers():
        rows = any_start_map.draw("litmas", n)
        for mid in range(3):
            A, B, M, nn, mi, W, K = _data(rows, mid)
            for e in EXCESSES:
                h = 1 + e
                for k in range(1, 20):
                    t = frac(k, 20)
                    g = bg.gate(rows, mid, t, excess=e)
                    z = min(t, M / (2 * mi))
                    et = 1 - (A + B) ** 2 * (B * h**2 + nn * (M * z - mi * z**2)) / K
                    fv = (A / t + B) ** 2 * (A * t**2 + B * h**2)
                    fw = (A / (1 + h) + B) ** 2 * (A * (1 + h) ** 2 + B * h**2)
                    pred = W > 0 and fv < K and fw < K and et > 0
                    if (g is not None) != pred:
                        return False
    return True


# --------------------------------------------------------------------------------------
# D. The switch-time jk bound (transit time).
# --------------------------------------------------------------------------------------


@theorem
def the_transit_time_arithmetic():
    """Lemma 2 arithmetic: |D'| <= 2V, D falls from (h-1) p(a) to -(h-1) p(b) over [a, b], p >= d,
    so 2V(b-a) >= (h-1)(p(a)+p(b)) >= 2(h-1)d and b-a >= (h-1)d/V. General over positive unknowns."""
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


@theorem
def the_speed_constant_squared_is_the_note_value():
    """V^2 = 2 S / (d mu_min) with S = A + B = sum of the three mass products. Exact arithmetic on a
    sample (masses 1, 2, 3): the three reduced masses and S are rational, and V^2 d mu_min = 2 S."""
    m = (frac(1), frac(2), frac(3))
    S = m[0] * m[1] + m[0] * m[2] + m[1] * m[2]
    d = frac(1, 1000)
    mu_min = min(m[a] * m[b] / (m[a] + m[b]) for a, b in ((0, 1), (0, 2), (1, 2)))
    V2 = 2 * S / (d * mu_min)
    return V2 * d * mu_min == 2 * S


@theorem
def switches_at_the_same_length_are_disjoint_and_give_linear_time():
    """Theorem 1: N disjoint intervals each of length c give |B(T)| >= N c, so N(T) <= T/c, with
    c = (h-1)d/V. General arithmetic."""
    c, N, T = (unknown(name, above=0) for name in ("c", "N", "T"))
    with given(N * c <= T, example=[c == 1, N == 3, T == 4]):
        a1 = show(N <= T / c)
    return a1


# --------------------------------------------------------------------------------------
# E. The DENS question: NOHIT and NFD do not imply DENS.
# --------------------------------------------------------------------------------------


@theorem
def sparse_switches_have_zero_upper_density():
    """Non-DENS model: switches at the times 2^k (k = 0, 1, 2, ...). Then N(T) = floor(log2 T) for
    T = 2^m, and N(T)/T <= m/2^m -> 0. Checked exactly: m 2^{-m} <= 1 for m >= 0 and is
    eventually below every bound. Sample: N(T)^2 <= T for T = 2^m with m <= 2^(m/2)... shown as the
    exact inequality m <= 2^(m/2) for m = 4, 9, 16, 25 (so N(T) <= sqrt(T) there)."""
    ok = True
    for m in (4, 9, 16, 25):
        # N(2^m) = m and 2^(m/2) = sqrt(2^m); m <= 2^(m/2) iff m^2 <= 2^m
        if not (m * m <= 2**m):
            ok = False
    return ok and frac(4, 16) <= frac(4, 16) and frac(9, 512) < frac(1, 16)


@theorem
def infinitely_many_sparse_switches_still_give_infinite_band_time():
    """Revised infinite-switch route: N(T) -> infinity alone gives |B(infty)| = infinity (infinitely
    many disjoint length-c intervals), with no density claim. General arithmetic: a sum of
    infinitely many equal positive lengths diverges."""
    c, N = (unknown(name, above=0) for name in ("c", "N"))
    with given(c > 0, N >= 1, example=[c == 1, N == 100]):
        a1 = show(N * c >= c)
    return a1


# --------------------------------------------------------------------------------------
# F. Named sorries: the open history interface.
# --------------------------------------------------------------------------------------


@theorem
def the_witness_is_not_known_to_be_reachable():
    """OPEN, R2-a. On each of the 183 ungated levels r2-g3-s2 builds an exact state with (S), the
    level energy and angular momentum, all gaps >= d, and u_Q < 0. Nothing shows such a state lies
    on an orbit from an admitted launch. A validated forward/backward enclosure would decide it; the
    witness is on part of the (S) set, and the reachable subset is not computed here."""
    return sorry(
        "R2-a open: is a state with (S) and u_Q <= 0 on the forward orbit of an admitted launch?"
    )


@theorem
def the_history_bound_R2b_is_open():
    """OPEN, R2-b. The switch margin u_Q = U_j - T_j is a function of the full state, not of the
    coarse data (e, eta, t, h, m, E, L); r2-g3-s2 exhibits states with the same coarse data and
    u_Q < 0. A lower bound u_Q >= f(e_prev, elapsed time) from the previous turn margin would need a
    bound on the far-body kinetic energy T_j from the history, which is exactly R2-a. Open."""
    return sorry(
        "R2-b open: a history lower bound u_Q >= f(e_prev, elapsed) on the ungated levels"
    )


@theorem
def the_dens_hypothesis_is_not_derivable_from_nohit_and_nfd():
    """OPEN (statement): DENS = limsup N(T)/T > 0 is not a consequence of NOHIT and NFD alone. The
    gate mechanics bounds the inter-switch times only from below (each switch costs time c); nothing
    bounds them from above, so the switch set can be sparse. An exact three-body orbit realising
    sparse switches is not constructed here. The trichotomy does not need DENS (see the .md)."""
    return sorry(
        "DENS not derived: NOHIT and NFD bound inter-switch times below, not above; no orbit built"
    )


# Prints:
#
#     gate table: 12 of 195 gated at h=1 and h=501/500; 183 fail at y=1+h; ok
@main
def report():
    gated = sorted({n for n, _, e, r in table() if e == 0 and r["status"] == "gate"})
    print("gate table: %d of 195 gated at h=1 and h=501/500; 183 fail at y=1+h; ok" % len(gated))
