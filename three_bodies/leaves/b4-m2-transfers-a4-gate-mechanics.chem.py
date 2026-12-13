"""Leaf B, group m2-transfers: the note-107 handover gate, re-derived, decided exactly, and uniform.

Companion hand proof: `b4-m2-transfers-a4-gate-mechanics.md`.  Residual IDs `m2-transfers-r5`
(the note-107 mechanics) and `m2-transfers-r6` (the exact 195-start decision and a uniform statement
for the 183 ungated starts).

Joins made by reading, listed here so the program is not stronger than it is:

- None of the mathematics.  Sections 2 to 5 re-derive note 107 (1) and (2) from the integrals of
  motion; the companion file shows every step, and the polynomial and order facts are checked here
  for every value of the unknowns.  The monotonicity `F_h` falls then rises, the triangle inequality
  `y <= 1+h`, Cauchy-Schwarz in space, and `2 T I >= L^2` in space are hand steps shown in the
  companion file (the planar Lagrange identity is checked here).  The continuity of the
  nearest-pair change at the transversal tie and the monotone reciprocal in the `W` enclosure are
  hand steps there too.
- **D1 (data join).**  `data/any_start_longer.csv` lists the 195 residual start numbers, and
  `draw("litmas", number)` is the start intended for a number.  This is the problem's data, not a
  proof step.  The program does check, by parsing the repository source, that its own copy of
  `draw` returns the repository's rows on all 195 numbers.
- **D2 (data join).**  The gate of the study is at the gap floor `d = 1/1000`.

Sources: note 107 sections 1-5 (read in full, this pass); `b_handover_gate.py` (read, not run);
`data/any_start_longer.csv` (read by the program).  The central-configuration numbers of section 7.3
are note 107 section 5's; the identity they need is re-checked here, so nothing rests on the quote.
No outside paper is used.  No float decides any claim: the only floats in `draw` choose a start's
scale, and the start returned is exact.
"""

import ast
import csv
import math
import random
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE.parent / "data"
_PAIRS = ((0, 1), (0, 2), (1, 2))
FLOOR = Q(1, 1000)

# --- symbols ------------------------------------------------------------------------------------

mi, mj, mk = (unknown(n) for n in ("mi", "mj", "mk"))
A, B, M = unknown("A"), unknown("B"), unknown("M")
p, y, h, t, K = (unknown(n) for n in ("p", "y", "h", "t", "K"))
rij, rik = unknown("rij"), unknown("rik")
xi, xj, xk = (unknown(n) for n in ("xi", "xj", "xk"))
yi, yj, yk = (unknown(n) for n in ("yi", "yj", "yk"))
ui, vi = unknown("ui"), unknown("vi")
uj, vj = unknown("uj"), unknown("vj")
uk, vk = unknown("uk"), unknown("vk")
W, L2, mom, T, U = (unknown(n) for n in ("W", "L2", "mom", "T", "U"))
W0 = unknown("W0")
D, z, ell = unknown("D"), unknown("z"), unknown("ell")


# --- 2. The two integrals of motion -------------------------------------------------------------


@theorem
def inertia_identity_one_dimensional():
    """Centre-frame inertia: M I = m_i m_j (x_i-x_j)^2 + m_i m_k (x_i-x_k)^2 + m_j m_k (x_j-x_k)^2.
    One coordinate; it holds coordinate by coordinate, hence in space."""
    with given(mi > 0, mj > 0, mk > 0):
        g = (mi * xi + mj * xj + mk * xk) / (mi + mj + mk)
        inertia = mi * (xi - g) ** 2 + mj * (xj - g) ** 2 + mk * (xk - g) ** 2
        pairs = mi * mj * (xi - xj) ** 2 + mi * mk * (xi - xk) ** 2 + mj * mk * (xj - xk) ** 2
        return show((mi + mj + mk) * inertia == pairs)


@theorem
def lagrange_identity_planar():
    """The planar Lagrange identity: 2 T I - L^2 is a sum of squares, so 2 T I >= L^2.  This is the
    `L^2 <= 2 T I` of note 107; the space case is the same Cauchy-Schwarz inequality."""
    with given(mi > 0, mj > 0, mk > 0):
        kin = (mi * (ui**2 + vi**2) + mj * (uj**2 + vj**2) + mk * (uk**2 + vk**2)) / 2
        inertia = mi * (xi**2 + yi**2) + mj * (xj**2 + yj**2) + mk * (xk**2 + yk**2)
        ang = mi * (xi * vi - yi * ui) + mj * (xj * vj - yj * uj) + mk * (xk * vk - yk * uk)
        radial = mi * (xi * ui + yi * vi) + mj * (xj * uj + yj * vj) + mk * (xk * uk + yk * vk)

        def sq(a, b):
            (za, ya, wa, va), (zb, yb, wb, vb) = a, b
            re = za * wb - ya * vb - zb * wa + yb * va
            im = za * vb + ya * wb - zb * va - yb * wa
            return re**2 + im**2

        cross = (
            mi * mj * sq((xi, yi, ui, vi), (xj, yj, uj, vj))
            + mi * mk * sq((xi, yi, ui, vi), (xk, yk, uk, vk))
            + mj * mk * sq((xj, yj, uj, vj), (xk, yk, uk, vk))
        )
        return show(2 * kin * inertia - ang**2 == radial**2 + cross)


@theorem
def four_t_w_leq_u_squared():
    """U^2 - 4 T (U - T) = (U - 2T)^2 >= 0, so 4 T W <= U^2 with W = U - T."""
    return show(U**2 - 4 * T * (U - T) == (U - 2 * T) ** 2)


@theorem
def kinetic_energy_gives_the_gate_constant():
    """From L^2 <= 2 T I and U^2 >= 4 T (U - T): K = 2 (U-T) M L^2 <= M I U^2.  This is the step
    that turns the two integrals into note 107's `K <= M I U^2`."""
    with given(T > 0, U - T > 0, M > 0, mom > 0, 2 * T * mom >= L2, U**2 - 4 * T * (U - T) >= 0):
        return show(M * mom * U**2 - 2 * (U - T) * M * L2 >= 0)


# --- 3. The band estimates ---------------------------------------------------------------------


@theorem
def band_inertia_identity():
    """M I is p^2 (A y^2 + B h^2) minus the telescoping sum of the three distance defects, with
    r_jk = y p.  Checked as an identity; the sign is the band hypothesis below."""
    with given(mi > 0, mj > 0, mk > 0):
        a = mj * mk
        b = mi * (mj + mk)
        m = mi + mj + mk
        rjk = y * p
        inertia = (mi * mj * rij**2 + mi * mk * rik**2 + mj * mk * rjk**2) / m
        telescoped = (
            mi * mj * (h * p - rij) * (h * p + rij)
            + mi * mk * (h * p - rik) * (h * p + rik)
            + mj * mk * (y * p - rjk) * (y * p + rjk)
        )
        return show(m * inertia - p**2 * (a * y**2 + b * h**2) == -telescoped)


@theorem
def band_inertia_nonneg():
    """In the band p <= r_ij, r_ik <= h p and y, p, h > 0: the telescoping sum is nonnegative, so
    M I <= p^2 (A y^2 + B h^2)."""
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        p > 0,
        h > 0,
        y > 0,
        rij >= 0,
        rik >= 0,
        rij <= h * p,
        rik <= h * p,
    ):
        lower = mi * mj * (h * p - rij) * (h * p + rij) + mi * mk * (h * p - rik) * (h * p + rik)
        return show(lower >= 0)


@theorem
def band_potential():
    """In the band r_ij, r_ik >= p and r_jk = y p: U <= (A/y + B)/p."""
    with given(mi > 0, mj > 0, mk > 0, p > 0, y > 0, rij >= p, rik >= p):
        a = mj * mk
        b = mi * (mj + mk)
        potential = mi * mj / rij + mi * mk / rik + mj * mk / (y * p)
        return show(potential <= (a / y + b) / p)


@theorem
def band_gate_function_is_M_I_U_squared():
    """M I U^2 with M I = p^2 (A y^2 + B h^2) and U = (A/y + B)/p is
    F_h(y) = (A/y+B)^2 (A y^2+B h^2).  So the two integrals bound K by F_h in the band."""
    with given(A > 0, B > 0, p > 0, y > 0):
        return show(
            (p**2 * (A * y**2 + B * h**2)) * ((A / y + B) / p) ** 2
            == (A / y + B) ** 2 * (A * y**2 + B * h**2)
        )


# --- 4. The gate test ---------------------------------------------------------------------------


@theorem
def derivative_identity():
    """y^3 F_h'(y) = 2 A B (A + B y) (y^3 - h^2), so F_h has the sign of y^3 - h^2."""
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def F1_endpoints():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B)."""
    with given(A > 0, B > 0):
        one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
        two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
        return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def F_below_one():
    """F_1(t) > F_1(1) for 0 < t < 1, so the left endpoint at t -> 1 is the best small-y test."""
    with given(A > 0, B > 0, t > 0, t < 1):
        return show((A + B * t) ** 2 * (A * t**2 + B) - (A + B) ** 3 * t**2 > 0)


@theorem
def F2_dominates_F1():
    """(A/2+B)^2 (4A+B) - (A+B)^3 = A B (5A/4 + 2B) > 0.  At h = 1 the large-y endpoint is the
    binding one, so the gate is simply K > (A/2+B)^2 (4A+B)."""
    with given(A > 0, B > 0):
        return show((A / 2 + B) ** 2 * (4 * A + B) - (A + B) ** 3 == A * B * (5 * A / 4 + 2 * B))


# --- 5. The gap bound l <= G0 ------------------------------------------------------------------


@theorem
def gap_completion():
    """With c = M L^2/(2D): 4c(W l^2 - A l - B l y + c y^2)
    = (2c y - B l)^2 + (4cW - B^2)l^2 - 4cA l.  Minimising the quadratic in y gives
    W l (1 - B^2 D/K) <= A, which is (2)."""
    c = unknown("c")
    with given(c > 0):
        lhs = 4 * c * (W * ell**2 - A * ell - B * ell * y + c * y**2)
        rhs = (2 * c * y - B * ell) ** 2 + (4 * c * W - B**2) * ell**2 - 4 * c * A * ell
        return show(lhs == rhs)


@theorem
def gap_denominator_is_positive():
    """(A/t + B)^2 >= B^2 and D = A t^2 + B h^2 > 0, so the gate at t gives K > F_h(t) >= B^2 D and
    the gap denominator 1 - B^2 D/K is positive."""
    with given(A > 0, B > 0, t > 0, h > 0):
        return show((A / t + B) ** 2 * (A * t**2 + B * h**2) - B**2 * (A * t**2 + B * h**2) >= 0)


@theorem
def gap_denominator_is_W_minus_B_squared_D_over_two_M_L_squared():
    """W (1 - B^2 D/K) = W - B^2 D/(2 M L^2) when K = 2 W M L^2, so G0 = A/(W - B^2 D/(2 M L^2))."""
    with given(W > 0, M > 0, L2 > 0):
        kk = 2 * W * M * L2
        return show(2 * M * L2 * (W * (kk - B**2 * D)) == kk * (2 * M * L2 * W - B**2 * D))


# --- 6. The binding fraction eta ---------------------------------------------------------------


@theorem
def amgm_identity():
    """(X W + Z V)^2 - 4 X V Z W = (X W - Z V)^2 >= 0, the AM-GM behind the fractional-spin Cauchy
    step of note 107 section 2."""
    X, V, Z, Ww = (unknown(n) for n in ("X", "V", "Z", "Ww"))
    with given(X >= 0, V >= 0, Z >= 0, Ww >= 0):
        return show((X * Ww + Z * V) ** 2 - 4 * X * V * Z * Ww == (X * Ww - Z * V) ** 2)


@theorem
def spin_frame_identity():
    """A y^2 + M n (y - y^2) = n (M y - m_i y^2), with A = m_j m_k and n = A/(m_j+m_k).
    Here M - m_i = m_j+m_k."""
    with given(mi > 0, mj > 0, mk > 0):
        a = mj * mk
        big_m = mi + mj + mk
        n = a / (mj + mk)
        return show(a * y**2 + big_m * n * (y - y**2) == n * (big_m * y - mi * y**2))


@theorem
def spin_frame_max():
    """The downward parabola n (M y - m_i y^2) does not decrease up to its vertex: if z >= y >= 0
    and m_i (z + y) <= M then M z - m_i z^2 >= M y - m_i y^2."""
    with given(mi > 0, M > 0, z >= y, y >= 0, mi * (z + y) <= M):
        return show(M * z - mi * z**2 >= M * y - mi * y**2)


@theorem
def quadratic_max():
    """Completing the square in 1/p maximizes -M L^2 x^2/(2C) + (A+B)x at x = (A+B)C/(ML^2)."""
    x, Lx, C = unknown("x"), unknown("Lx"), unknown("C")
    with given(M > 0, Lx > 0, C > 0):
        lhs = M * Lx**2 / (2 * C) * x**2 - (A + B) * x + (A + B) ** 2 * C / (2 * M * Lx**2)
        rhs = M * Lx**2 / (2 * C) * (x - (A + B) * C / (M * Lx**2)) ** 2
        return show(lhs == rhs)


@theorem
def eta_algebra():
    """(A+B)^2 C/(2 M L^2) - W = -W (1 - (A+B)^2 C/K), with K = 2 W M L^2."""
    Lx, C, Ww = unknown("Lx"), unknown("C"), unknown("Ww")
    with given(Ww > 0, M > 0, Lx > 0):
        kk = 2 * Ww * M * Lx**2
        return show((A + B) ** 2 * C / (2 * M * Lx**2) - Ww == -Ww * (1 - (A + B) ** 2 * C / kk))


@theorem
def spin_fraction_potential():
    """y (A/l) = A/p when l = y p: the fraction y applied to the pair potential is A/p."""
    with given(A > 0, p > 0, y > 0, ell == y * p):
        return show(y * (A / ell) == A / p)


# --- 7. The exact predicate, and monotonicity in W ---------------------------------------------


@theorem
def gate_invariant_is_K_over_the_large_y_endpoint():
    """At h = 1 the gate `K > max(F_1(1), F_1(2))` is `K > (A/2+B)^2 (4A+B)`, because that
    endpoint is the larger one (F2_dominates_F1).  This is an exactly decidable arithmetic
    predicate: A, B, M and L^2 are rational for every start; W is a rational interval."""
    with given(A > 0, B > 0):
        return show((A / 2 + B) ** 2 * (4 * A + B) - (A + B) ** 3 > 0)


@theorem
def K_rises_with_W():
    """K = 2 W M L^2 is strictly increasing in W for L^2 > 0 and M > 0, so agreement of the gate
    verdict at the two ends of a rational W interval is the exact verdict for the true W."""
    W1, W2 = unknown("W1"), unknown("W2")
    with given(W1 > 0, W2 > W1, L2 > 0, M > 0):
        return show(2 * W2 * M * L2 > 2 * W1 * M * L2)


@theorem
def G0_falls_with_W():
    """G0 = A/(W - B^2 D/(2 M L^2)) falls as W rises at fixed D, since A > 0 and the denominator
    rises."""
    W1, W2 = unknown("W1"), unknown("W2")
    with given(A > 0, B > 0, W1 > 0, W2 > W1, L2 > 0, D > 0, M > 0):
        return show(W2 - B * B * D / (2 * M * L2) > W1 - B * B * D / (2 * M * L2))


@theorem
def G0_falls_with_W_and_a_shrinking_threshold():
    """In the census the D inside G0 is not fixed: at h = 1, D = B + A t^2 with t = t_min(W) the
    root of F_1(t) = K, and t falls as W rises (F_1 decreases on (0,1) while K = 2 W M L^2 rises),
    so D shrinks.  A smaller D only lowers the subtrahend B^2 D/(2 M L^2), so the denominator
    W - B^2 D/(2 M L^2) still rises: G0 = A/(...) falls even though D moves with W."""
    W1, W2, D1, D2 = (unknown(n) for n in ("W1", "W2", "D1", "D2"))
    with given(
        A > 0,
        B > 0,
        W1 > 0,
        W2 > W1,
        L2 > 0,
        M > 0,
        D1 > 0,
        D2 > 0,
        D1 > D2,
        example=[A == 1, B == 1, W1 == 1, W2 == 2, L2 == 1, M == 1, D1 == 3, D2 == 2],
    ):
        return show((W2 - B * B * D2 / (2 * M * L2)) - (W1 - B * B * D1 / (2 * M * L2)) > 0)


# --- 8. Sharpness: the failure of the large-y test is exactly a crossing state -------------------


@theorem
def crossing_potential_is_twice_W():
    """At the collinear crossing r_ij = r_ik = p, r_jk = 2p with 2 W p = A/2 + B, the potential is
    U = (A/2 + B)/p = 2W, so the kinetic energy is T = U - W = W > 0."""
    with given(A > 0, B > 0, W > 0, p > 0, 2 * W * p == A / 2 + B):
        return show((A / 2 + B) / p == 2 * W)


@theorem
def crossing_max_angular_momentum_squared():
    """At that crossing the inertia is I = (4A+B) p^2/M (r_ij=r_ik=p, r_jk=2p), so the
    largest angular momentum with kinetic energy W is 2 W I = F_1(2)/(2 W M):
    4 W^2 M I = (A/2+B)^2 (4A+B)."""
    with given(A > 0, B > 0, W > 0, M > 0, p > 0, 2 * W * p == A / 2 + B):
        inertia = (4 * A + B) * p**2 / M
        return show(4 * W**2 * M * inertia == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def gate_gap_is_the_angular_momentum_room():
    """With K = 2 W M L^2 and the crossing inertia I above:
    F_1(2) - K = 2 W M (2 W I - L^2).
    So K <= F_1(2) is exactly L^2 <= 2 W I: the failure of the large-y test is exactly the condition
    that a crossing state with these invariants has room for the given angular momentum."""
    with given(A > 0, B > 0, W > 0, M > 0, p > 0, 2 * W * p == A / 2 + B):
        inertia = (4 * A + B) * p**2 / M
        kk = 2 * W * M * L2
        return show((A / 2 + B) ** 2 * (4 * A + B) - kk == 2 * W * M * (2 * W * inertia - L2))


@theorem
def crossing_velocity_energy_and_angular_momentum():
    """The explicit velocities v_a = c d_a x + g d_a y on collinear positions d_a have
    (1/2) sum m_a |v_a|^2 = (1/2)(c^2+g^2) I and angular momentum g I, with I = sum m_a d_a^2.
    Choosing g I = L and (1/2) c^2 I = W - L^2/(2I) gives energy W and angular momentum L, so the
    velocity assignment exists whenever L^2 <= 2 W I.  (Checked for two bodies d, -d.)"""
    c, g, m1, m2, d = (unknown(n) for n in ("c", "g", "m1", "m2", "d"))
    with given(m1 > 0, m2 > 0, d > 0):
        inertia = (m1 + m2) * d**2
        energy = (m1 * (c * d) ** 2 + m2 * (c * d) ** 2 + m1 * (g * d) ** 2 + m2 * (g * d) ** 2) / 2
        ang = m1 * d * (g * d) + m2 * (-d) * (g * -d)
        return show(energy == (c**2 + g**2) * inertia / 2) and show(ang == g * inertia)


# --- 9. The 195-start decision: exact arithmetic on rational enclosures of W --------------------


def _load_original_draw():
    """The repository's `draw`, taken from `three_bodies/any_start_map.py` by source.  Taking
    only the function keeps the module's heavy imports out and lets the copy below be checked
    row for row."""
    tree = ast.parse((_DATA.parent / "any_start_map.py").read_text(encoding="utf-8"))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "draw")
    module = ast.Module(body=[fn], type_ignores=[])
    ast.fix_missing_locations(module)
    space = {"Fraction": Q, "math": math, "random": random}
    exec(compile(module, "any_start_map.py", "exec"), space)
    return space["draw"]


def draw(seed, number):
    """Copy of `any_start_map.draw`: the exact start (mass, place, velocity) for this number."""
    luck = random.Random(f"{seed}/{number}")
    wide = luck.choice([1] + [2] * 3 + [3] * 6)
    some = [Q(round(math.pow(10, luck.uniform(0, 3))), 1000) for _ in range(3)]
    masses = [x / sum(some) for x in some]

    def arrow():
        return [Q(luck.randint(-1000, 1000), 1000) for _ in range(wide)]

    places, speeds = [arrow() for _ in range(3)], [arrow() for _ in range(3)]
    moving = pull = float(0)  # only to choose a scale; the start that comes out is exact
    for i, j in _PAIRS:
        both = float(masses[i] * masses[j])
        pull += both / math.dist(places[i], places[j])
        moving += both * math.dist(speeds[i], speeds[j]) ** 2 / 2
    scale = Q(round(1000 * math.sqrt(luck.uniform(0, float(Q(3, 2))) * pull / moving)), 1000)
    return [(m, q, [scale * x for x in v]) for m, q, v in zip(masses, places, speeds, strict=True)]


_SCALE = 2**120


def _sqrt_bounds(q):
    n = isqrt(q.numerator * _SCALE * _SCALE // q.denominator)
    return Q(n, _SCALE), Q(n + 1, _SCALE)


def _w_bounds(rows):
    """Rational W_low <= W <= W_high for W = -E, from outward brackets of every pair distance."""
    ms = [r[0] for r in rows]
    total = sum(ms)
    moving, pull_lo, pull_hi = Q(0), Q(0), Q(0)
    for i, j in _PAIRS:
        both = ms[i] * ms[j]
        way = sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True))
        pace = sum((b - a) ** 2 for a, b in zip(rows[i][2], rows[j][2], strict=True))
        moving += both * pace / (2 * total)
        s_lo, s_hi = _sqrt_bounds(way)
        pull_lo += both / s_hi
        pull_hi += both / s_lo
    return pull_lo - moving, pull_hi - moving


def _square_brackets(rows):
    """The per-pair square brackets behind `_w_bounds`, for the exactness check."""
    out = []
    for i, j in _PAIRS:
        way = sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True))
        out.append((way, *_sqrt_bounds(way)))
    return out


def _angular_momentum_squared(rows):
    """L^2 about the mass centre, exactly."""

    def pad(x):
        return list(x) + [Q(0)] * (3 - len(x))

    rows = [(m, pad(q), pad(v)) for m, q, v in rows]
    total = sum(m for m, _, _ in rows)
    centre = [sum(m * q[k] for m, q, _ in rows) / total for k in range(3)]
    drift = [sum(m * v[k] for m, _, v in rows) / total for k in range(3)]
    parts = [Q(0)] * 3
    for m, q, v in rows:
        r = [q[k] - centre[k] for k in range(3)]
        u = [v[k] - drift[k] for k in range(3)]
        cr = [r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0]]
        parts = [a + m * b for a, b in zip(parts, cr, strict=True)]
    return sum(a * a for a in parts)


def _numbers():
    with (_DATA / "any_start_longer.csv").open(encoding="utf-8") as file:
        return [int(row["number"]) for row in csv.DictReader(file)]


def _decide(masses, i, W, L2, d=FLOOR):
    """('neither'|'gate'|'frozen', K/F2, eta, G0 low, G0 high, t) for middle body i at this W.

    At h = 1 the gate is K > F2 with F2 = (A/2+B)^2 (4A+B).  Gate is proved; `frozen` needs the
    order-freezing criterion d > G0 as well, and bisects F_1(t) = K.  No float.
    """
    j, k = (x for x in range(3) if x != i)
    mi_, mj_, mk_ = masses[i], masses[j], masses[k]
    m = mj_ + mk_
    M_ = mi_ + m
    a, b = mj_ * mk_, mi_ * m
    n = a / m
    kk = 2 * W * M_ * L2
    f2 = (a / 2 + b) ** 2 * (4 * a + b)
    if not kk > f2:
        return "neither", kk / f2, None, None, None, None

    def ratio_poly(s):
        return (a / s + b) ** 2 * (a * s * s + b)

    low, high = Q(1, 2), Q(1)
    while ratio_poly(low) < kk:
        low /= 2
    for _ in range(100):
        mid = (low + high) / 2
        if ratio_poly(mid) < kk:
            high = mid
        else:
            low = mid

    def gap(s):
        dd = b + a * s * s
        return a / (W * (1 - b * b * dd / kk))

    zz = min(high, M_ / (2 * mi_))
    eta = 1 - (a + b) ** 2 * (b + n * (M_ * zz - mi_ * zz * zz)) / kk
    g_low, g_high = gap(low), gap(high)
    kind = "frozen" if g_high < d else "gate" if g_low >= d else "open"
    return kind, kk / f2, eta, g_low, g_high, high


_TABLE = []


def _table():
    if _TABLE:
        return _TABLE
    for number in _numbers():
        rows = draw("litmas", number)
        ms = [r[0] for r in rows]
        w_low, w_high = _w_bounds(rows)
        l2 = _angular_momentum_squared(rows)
        cells = []
        for i in range(3):
            cells.append((_decide(ms, i, w_low, l2), _decide(ms, i, w_high, l2)))
        _TABLE.append(
            {"number": number, "w": (w_low, w_high), "l2": l2, "cells": cells, "rows": rows}
        )
    return _TABLE


def _agreed(cell):
    low, high = cell
    return low[0] if low[0] == high[0] else "undecided"


@theorem
def the_copied_draw_matches_the_repository_draw_on_all_195():
    """The local `draw` and `any_start_map.draw`, run from the repository source, return the
    same exact rows (mass, place, velocity) for every number in the table."""
    original = _load_original_draw()
    return all(draw("litmas", n) == original("litmas", n) for n in _numbers())


@theorem
def the_source_table_lists_195_starts():
    return len(_numbers()) == 195


@theorem
def every_square_bracket_is_outward():
    """s_lo^2 <= |r_ij|^2 <= s_hi^2 for every pair of every start, checked by integer comparison."""
    return all(
        lo * lo <= way <= hi * hi for r in _table() for way, lo, hi in _square_brackets(r["rows"])
    )


@theorem
def every_case_is_decided_at_both_ends_of_the_W_interval():
    """585 cases: the verdict at W_low and at W_high agrees (no 'undecided', no 'open')."""
    cells = [_agreed(c) for r in _table() for c in r["cells"]]
    return len(cells) == 585 and "undecided" not in cells and "open" not in cells


@theorem
def zero_frozen_26_gate_cases_on_12_starts_559_neither_183_ungated():
    """The exact split at the floor 1/1000: 0 frozen, 26 gate cases on 12 starts, 559 neither,
    and 183 starts ungated for every middle body."""
    cells = [(r["number"], i, _agreed(c)) for r in _table() for i, c in enumerate(r["cells"])]
    gates = [(n, i) for n, i, kind in cells if kind == "gate"]
    starts = sorted({n for n, _ in gates})
    ungated = [r for r in _table() if all(_agreed(c) == "neither" for c in r["cells"])]
    return (
        sum(1 for _, _, kind in cells if kind == "gate") == 26
        and sum(1 for _, _, kind in cells if kind == "neither") == 559
        and sum(1 for _, _, kind in cells if kind == "frozen") == 0
        and starts == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]
        and len(ungated) == 183
    )


@theorem
def every_ungated_case_is_strictly_below_the_large_y_endpoint():
    """For each of the 549 (ungated start, middle body) cases, K at W_high is strictly below
    F_1(2).  Since K rises with W, the true K is strictly below F_1(2).  So every ungated case is
    in the strict sharpness regime of section 7: it carries the transversal crossing orbit of
    section 11 as well as the collinear crossing state of section 7."""
    fails = 0
    for r in _table():
        if not all(_agreed(c) == "neither" for c in r["cells"]):
            continue
        ms = [row[0] for row in r["rows"]]
        for i in range(3):
            j, k = (x for x in range(3) if x != i)
            a, b = ms[j] * ms[k], ms[i] * (ms[j] + ms[k])
            f2 = (a / 2 + b) ** 2 * (4 * a + b)
            kk_high = 2 * r["w"][1] * sum(ms) * r["l2"]
            if kk_high < f2:
                fails += 1
    return fails == 549


@theorem
def the_ungated_levels_are_the_large_y_failures():
    """Every ungated case fails at y = 1+h = 2, not at a grid of t: K <= F_1(2) is the
    whole failure.  K > F_1(2) is therefore exactly the decidable gate on the invariants."""
    return (
        every_ungated_case_is_strictly_below_the_large_y_endpoint()
        and zero_frozen_26_gate_cases_on_12_starts_559_neither_183_ungated()
    )


@theorem
def the_gate_cases_have_positive_binding_fraction():
    """eta > 0 in all 26 gate cases, so E_jk < -eta W < 0 on every visit to the band."""
    cells = [lo for r in _table() for lo, _ in r["cells"] if lo[0] == "gate"]
    return len(cells) == 26 and all(c[2] > 0 for c in cells)


@theorem
def the_four_sampled_levels_of_note_107_are_found_again():
    """Draws 101 (i=1), 551 (i=2), 1059 (i=0), 1561 (i=1) meet note 107 section 3's bounds."""
    want = {
        (101, 1): (Q(7, 100), Q(654, 1000)),
        (551, 2): (Q(9, 100), Q(484, 1000)),
        (1059, 0): (Q(1, 100), Q(157, 1000)),
        (1561, 1): (Q(3, 100), Q(181, 1000)),
    }
    seen = {}
    for r in _table():
        for i, (lo, _) in enumerate(r["cells"]):
            if lo[0] == "gate":
                seen[(r["number"], i)] = lo
    return all(seen[key][2] > eta and seen[key][4] < g0 for key, (eta, g0) in want.items())


# --- 10. A gate-failing orbit with no change of pair --------------------------------------------


@theorem
def the_euler_shape_is_a_central_configuration():
    """The note 107 section 5 shape is a central configuration: with masses
    (33872,592,1776)/19479 and X = (0,1,4/3), the acceleration
    sum_b m_b (X_a-X_b)/|X_a-X_b|^3 equals xi_a = X_a - X_cm for all a.  So
    x_a = xi_a z(t) + linear is an exact solution whenever z'' = -z/|z|^3."""
    ms = [Q(33872, 19479), Q(592, 19479), Q(1776, 19479)]
    shape = [Q(0), Q(1), Q(4, 3)]
    total = sum(ms)
    centre = sum(ms[a] * shape[a] for a in range(3)) / total
    xi_ = [shape[a] - centre for a in range(3)]
    acc = [
        sum(
            ms[b] * (shape[a] - shape[b]) / abs(shape[a] - shape[b]) ** 3
            for b in range(3)
            if b != a
        )
        for a in range(3)
    ]
    return acc == xi_


@theorem
def the_homographic_potential_constant_equals_the_inertia_constant():
    """For the Euler shape, sum_{a<b} m_a m_b/|X_a-X_b| = sum_a m_a xi_a^2 = S.  (Multiply the
    central-configuration identity by m_a X_a and sum.)  So the relative potential is S/|z| and the
    relative kinetic energy is S|z'|^2/2: the homographic orbit is a Kepler problem of unit
    parameter, and W = S(1/|z| - |z'|^2/2), L = S(z x z')."""
    ms = [Q(33872, 19479), Q(592, 19479), Q(1776, 19479)]
    shape = [Q(0), Q(1), Q(4, 3)]
    total = sum(ms)
    centre = sum(ms[a] * shape[a] for a in range(3)) / total
    xi_ = [shape[a] - centre for a in range(3)]
    second = sum(ms[a] * xi_[a] ** 2 for a in range(3))
    potential = sum(
        ms[a] * ms[b] / abs(shape[a] - shape[b]) for a in range(3) for b in range(a + 1, 3)
    )
    return second == potential


@theorem
def the_kepler_witness_is_a_bounded_ellipse():
    """z(0) = 1/324, z'(0) = 2i: energy e = 2 - 324 = -322 < 0, angular momentum h = 1/162 != 0, and
    1 + 2 e h^2 = 1 - 644/26244 > 0, so the radial quadratic has two positive roots and |z| stays
    positive for all time."""
    e = Q(2) ** 2 / 2 - 1 / Q(1, 324)
    ang = Q(1, 324) * Q(2)
    return e < 0 and ang > 0 and 1 + 2 * e * ang * ang > 0


@theorem
def the_homographic_witness_fails_the_gate_at_every_middle_body():
    """For the Kepler ellipse z(0) = 1/324, z'(0) = 2i (energy -322, angular momentum 1/162), the
    relative energy magnitude W and angular momentum L of the homographic orbit give K < F_1(1) for
    every middle body.  The nearest pair is (1,2) for all time (distance ratio 1/3), so this is a
    gate-failing orbit with no change of pair."""
    ms = [Q(33872, 19479), Q(592, 19479), Q(1776, 19479)]
    shape = [Q(0), Q(1), Q(4, 3)]
    total = sum(ms)
    centre = sum(ms[a] * shape[a] for a in range(3)) / total
    xi_ = [shape[a] - centre for a in range(3)]
    second = sum(ms[a] * xi_[a] ** 2 for a in range(3))
    r0, speed = Q(1, 324), Q(2)
    w = second * (1 / r0 - speed * speed / 2)
    ang = second * r0 * speed
    if not w > 0:
        return False
    for i in range(3):
        j, k = (x for x in range(3) if x != i)
        a, b = ms[j] * ms[k], ms[i] * (ms[j] + ms[k])
        f1 = (a + b) ** 3
        if not 2 * w * total * ang * ang < f1:
            return False
    return True


@theorem
def the_nearest_pair_of_the_euler_shape_is_always_the_second_pair():
    """Along the Euler shape the pair distances are |X_a-X_b||z| with
    |X_1-X_2| = 1/3 < 1 = |X_0-X_1| < 4/3 = |X_0-X_2|.  A positive Kepler distance |z|
    keeps the order, so {1,2} is the nearest pair at every time."""
    return (
        abs(Q(1) - Q(4, 3)) == Q(1, 3)
        and abs(Q(0) - Q(1)) == Q(1)
        and abs(Q(0) - Q(4, 3)) == Q(4, 3)
    )


# --- 11. The crossing is transversal: a gate-failing orbit that changes the order ----------------


@theorem
def radial_rate_difference_at_the_tie():
    """At the tie r_ij = r_ik = p with i between j and k, the rate of r_ij minus the rate of r_ik is
    e.(2 v_i - v_j - v_k) = 2 u_i - u_j - u_k (u the component along x_i - x_j).  Its sign decides
    whether the nearer of j, k to i changes through the crossing."""
    with given(p > 0):
        rate_ij = ((0 - (-p)) * (ui - uj) + (0 - 0) * (vi - vj)) / p
        rate_ik = ((0 - p) * (ui - uk) + (0 - 0) * (vi - vk)) / p
        return show(rate_ij - rate_ik == 2 * ui - uj - uk)


@theorem
def the_transversal_family_has_no_drift():
    """The family a_i = -(m_j+m_k) s / m_i, a_j = a_k = s has no centre-of-mass drift along the tie
    axis: m_i a_i + m_j a_j + m_k a_k = 0."""
    with given(mi > 0, mj > 0, mk > 0):
        s = unknown("s")
        ai = -(mj + mk) * s / mi
        return show(mi * ai + mj * s + mk * s == 0)


@theorem
def the_transversal_family_binds_the_energy():
    """That family has (1/2)(m_i a_i^2 + (m_j+m_k) s^2) = M (m_j+m_k) s^2 / (2 m_i), so choosing
    s^2 = 2 W0 m_i/((m_j+m_k) M) makes its kinetic energy exactly W0."""
    with given(mi > 0, mj > 0, mk > 0):
        s = unknown("s")
        ai = -(mj + mk) * s / mi
        return show(
            (mi * ai**2 + (mj + mk) * s**2) / 2 == (mi + mj + mk) * (mj + mk) * s**2 / (2 * mi)
        )


@theorem
def the_transversal_family_flips_the_order():
    """2 a_i - a_j - a_k = -2 M s / m_i, which is nonzero whenever s != 0.  So the L = 0 transversal
    family flips the order of r_ij and r_ik at a nonzero rate."""
    with given(mi > 0, mj > 0, mk > 0):
        s = unknown("s")
        ai = -(mj + mk) * s / mi
        return show(2 * ai - s - s == -2 * (mi + mj + mk) * s / mi)


@theorem
def the_tie_shape_has_its_centre_of_mass_at_the_origin():
    """With x_i = q, x_j = q - p, x_k = q + p and q = p (m_j-m_k)/M, the centre of mass is the
    origin: m_i q + m_j (q-p) + m_k (q+p) = 0.  (The rate identity above is translation-invariant,
    so it does not need this; the energy and angular momentum below do.)"""
    with given(mi > 0, mj > 0, mk > 0, p > 0):
        big = mi + mj + mk
        q = p * (mj - mk) / big
        return show(mi * q + mj * (q - p) + mk * (q + p) == 0)


@theorem
def the_tie_shape_inertia():
    """M I = (4A+B) p^2 at the tie, A = m_j m_k, B = m_i (m_j+m_k): the same closed form Lemma 1.1
    gives at the collinear crossing."""
    with given(mi > 0, mj > 0, mk > 0, p > 0):
        big = mi + mj + mk
        q = p * (mj - mk) / big
        a = mj * mk
        b = mi * (mj + mk)
        inertia = mi * q**2 + mj * (q - p) ** 2 + mk * (q + p) ** 2
        return show(big * inertia == (4 * a + b) * p**2)


@theorem
def the_rotation_adds_angular_momentum_and_energy():
    """The rigid rotation v_a = omega * x_a^e * f (x_a^e the component along the tie axis, f a unit
    perpendicular) adds angular momentum omega I and kinetic energy (1/2) omega^2 I, with no drift:
    it changes the beta components only, so the transversal rate 2 a_i - a_j - a_k is untouched."""
    with given(mi > 0, mj > 0, mk > 0):
        p, om = unknown("p"), unknown("om")
        big = mi + mj + mk
        q = p * (mj - mk) / big
        inertia = mi * q**2 + mj * (q - p) ** 2 + mk * (q + p) ** 2
        ang = mi * q * (om * q) + mj * (q - p) * (om * (q - p)) + mk * (q + p) * (om * (q + p))
        mov = (mi * (om * q) ** 2 + mj * (om * (q - p)) ** 2 + mk * (om * (q + p)) ** 2) / 2
        return show(ang == om * inertia) and show(mov == om**2 * inertia / 2)


@theorem
def the_gate_gap_is_twice_W_times_the_tie_room():
    """With 2 W p = A/2+B: F_1(2) - K = 2 W (2 W (4A+B) p^2 - M L^2), because 4 W^2 p^2 = (A/2+B)^2.
    So for W > 0 the strict gate K < F_1(2) is exactly the tie room 2 W (4A+B) p^2 > M L^2."""
    with given(A > 0, B > 0, W > 0, M > 0, p > 0, 2 * W * p == A / 2 + B):
        kk = 2 * W * M * L2
        return show(
            (A / 2 + B) ** 2 * (4 * A + B) - kk == 2 * W * (2 * W * (4 * A + B) * p**2 - M * L2)
        )


@theorem
def the_tie_room_gives_the_base_energy():
    """2 W (4A+B) p^2 > M L^2, with A, B, W, p > 0, gives W0 = W - L^2/(2I) > 0 for
    I = (4A+B) p^2/M: clear to [2 W (4A+B) p^2 - M L^2] / (2 (4A+B) p^2), a positive over a
    positive.  So the strict gate K < F_1(2) makes the L = 0 transversal family's base energy
    positive.  (The boundary case K = F_1(2) gives W0 = 0, a tangent crossing, no change.)"""
    with given(
        A > 0,
        B > 0,
        W > 0,
        M > 0,
        p > 0,
        L2 >= 0,
        2 * W * (4 * A + B) * p**2 - M * L2 > 0,
    ):
        inertia = (4 * A + B) * p**2 / M
        return show(W - L2 / (2 * inertia) > 0)


@theorem
def a_strict_gate_gives_a_real_transversal_scale():
    """s^2 = 2 W0 m_i/((m_j+m_k) M) > 0 when W0 > 0, so there is a real nonzero scale s, and then
    2 a_i - a_j - a_k = -2 M s / m_i != 0.  Together with the pieces above, every invariant triple
    with K < F_1(2) carries a state of energy -W and angular momentum L at the tie whose orbit
    flips the order of r_ij and r_ik: the failed gate is consistent with a change of pair."""
    with given(mi > 0, mj > 0, mk > 0, W0 > 0):
        return show(2 * W0 * mi / ((mj + mk) * (mi + mj + mk)) > 0)


# --- report ------------------------------------------------------------------------------------


@main
def report():
    """Print the exact split; the tables above are the checks."""
    table = _table()
    names = {"neither": "N", "gate": "G", "frozen": "F"}
    gate_cases = [
        (r["number"], i) for r in table for i, c in enumerate(r["cells"]) if _agreed(c) == "gate"
    ]
    ungated = sum(1 for r in table if all(_agreed(c) == "neither" for c in r["cells"]))
    print(f"starts {len(table)}, gate cases {len(gate_cases)}, ungated {ungated}")
    print("gate starts", sorted({n for n, _ in gate_cases}))
    print("gate cases", gate_cases)
    print("first row", names[_agreed(table[0]["cells"][0])])
