"""Lemma b4-a-admission-m2-gate (node A, residual a-admission-r14): the exact M2 gate.

Three jobs, all in exact rational arithmetic, and no sorry:

1. The note-107 mechanics, re-derived for every value, at h = 1 (the crossing set
   r_ij = r_ik, which is what the decision and the frozen-order argument use).  On that
   band p = min(r_ij, r_ik) = r_ij = r_ik, ell = r_jk, y = ell/p, the gate
   K = 2 W M L^2 > F_1(t), F_1(2) excludes the band, and it also gives ell <= G0.
   The chain is
       K <= M I U^2 <= p^2 (A y^2 + B) ((A/y + B)/p)^2 = F_1(y),
   from L^2 <= 2 T I and W = U - T; and the section-2 consequences
       ell <= A / (W (1 - B^2 D/K)) = G0,
       E_jk <= -eta W/(1-y),  eta = 1 - (A+B)^2 C/K.
   Every algebraic step is checked here for every value, and so is the SHAPE of F_1:
   the polynomial inequalities the_gate_function_does_not_rise_on_the_left (F_1 falls on
   (0,1]) and the_gate_function_does_not_fall_on_the_right (F_1 rises on [1,2]) are
   checked for all values, with no derivative and no calculus.  The two band-exclusion
   steps (the_gate_excludes_the_band_on_the_short_side / _long_side) are then checked
   for every value as well.  What remains is only the standard facts L^2 <= 2 T I and
   T = n|q'|^2/2 + f|Y'|^2/2 (checked here for one coordinate as
   the_lagrange_form_of_the_moment_of_inertia and the_jacobi_energy_split; the vector
   Cauchy-Schwarz L^2 <= 2 T I is the one hand argument, textbook, in the .md), and the
   continuity step of Lemma 1, which is not needed on the 195 (every gate case has an
   explicit rational t, checked as
   every_gate_case_has_an_explicit_fraction_with_the_gate_below_one).

2. The exact interval gate over the 195 repository starts.  W = -E is not rational in
   general (E has square roots), so W is carried as an outward rational interval
   [W_lo, W_hi].  K, G0 and eta are monotone in W (checked for every value as
   the_gate_and_gap_are_monotone_in_w and the_binding_fraction_rises_with_w), so
   agreement of the class at W_lo and W_hi gives the exact class for the true W.
   Recomputed at 200 bits: 0 frozen, 26 gate cases on 12 starts, 183 starts with no gate.

3. What is left after the gate, as a computed partition: the gate reduces nothing of the
   183 ungated (the test fails, which proves nothing about a change of pair); it leaves
   the 26 gate cases to the (separate, open) post-gate band transfer; and no start is
   frozen, so the frozen reduction to M1 is unused.  Band transfer and a verdict for the
   183 are other leaves, and this lemma does not reduce to them: its own claim (the gate
   decision is exact rational arithmetic, and the split is 0/26/183) is complete.

Copy of draw: verified equal, row for row, to any_start_map.draw on all 195 numbers
(compared exactly, outside this program).  The 195 numbers are data/any_start_longer.csv,
which lists the same numbers as data/what_staying_needs.csv.  No float enters a claim;
the one float in draw fixes a start's scale only, and the start that comes out is exact.
"""

import csv
import math
import random
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
FLOOR = Q(1, 1000)
PAIRS = ((0, 1), (0, 2), (1, 2))


# ==================================================================================================
# 1. Note 107 section 1: the gate excludes the band
# ==================================================================================================


@theorem
def the_band_potential_is_at_most_the_far_pull():
    """U = mi mj/rij + mi mk/rik + mj mk/ell <= (A/y + B)/p with y = ell/p, A = mj mk,
    B = mi (mj+mk), given p = min(rij,rik) <= rij, rik and p > 0.  The mj mk/ell term is A/y
    over p; the other two are at most mi (mj+mk)/p because rij, rik >= p."""
    mi, mj, mk = unknown("mi"), unknown("mj"), unknown("mk")
    rij, rik, ell, p = unknown("rij"), unknown("rik"), unknown("ell"), unknown("p")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        p > 0,
        ell > 0,
        rij >= p,
        rik >= p,
        example=[mi == 1, mj == 1, mk == 1, p == 1, ell == 1, rij == 1, rik == 1],
    ):
        return show(
            mi * mj / rij + mi * mk / rik + mj * mk / ell
            <= (mj * mk / (ell / p) + mi * (mj + mk)) / p,
            using=[mi * mj * (1 / p - 1 / rij) + mi * mk * (1 / p - 1 / rik) >= 0],
        )


@theorem
def the_band_moment_of_inertia_is_bounded():
    """M I <= p^2 (A y^2 + B h^2), y = ell/p, A = mj mk, B = mi (mj+mk), given the Lagrange
    form M I = mi mj rij^2 + mi mk rik^2 + mj mk ell^2 and max(rij,rik) <= h p, h >= 1.
    The mj mk ell^2 = p^2 A y^2 term cancels; mi mj rij^2 + mi mk rik^2 <= mi (mj+mk) h^2 p^2."""
    mi, mj, mk = unknown("mi"), unknown("mj"), unknown("mk")
    rij, rik, ell, p, h = unknown("rij"), unknown("rik"), unknown("ell"), unknown("p"), unknown("h")
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        p > 0,
        ell > 0,
        h >= 1,
        rij >= p,
        rik >= p,
        rij <= h * p,
        rik <= h * p,
        example=[mi == 1, mj == 1, mk == 1, p == 1, ell == 1, h == 1, rij == 1, rik == 1],
    ):
        return show(
            mi * mj * rij**2 + mi * mk * rik**2 + mj * mk * ell**2
            <= p**2 * (mj * mk * (ell / p) ** 2 + mi * (mj + mk) * h**2),
            using=[mi * mj * (h**2 * p**2 - rij**2) >= 0, mi * mk * (h**2 * p**2 - rik**2) >= 0],
        )


@theorem
def the_energy_gives_k_at_most_m_i_u_squared():
    """K = 2 W M L^2 = 2 (U-T) M L^2 <= M I U^2, given L^2 <= 2 T I, U > 2T > 0, M,I > 0.
    The gap is 2 (U-T) M (2 T I - L^2) + M I (U-2T)^2, both terms >= 0."""
    M, Iner, U, T, L2, W, K = (unknown(n) for n in ("M", "I", "U", "T", "L2", "W", "K"))
    with given(
        M > 0,
        Iner > 0,
        T > 0,
        L2 >= 0,
        W == U - T,
        K == 2 * W * M * L2,
        2 * T * Iner >= L2,
        U > 2 * T,
        example=[M == 1, Iner == 1, T == 1, U == 3, L2 == 1, W == 2, K == 4],
    ):
        return show(
            M * Iner * U**2 >= K,
            using=[2 * (U - T) * M * (2 * T * Iner - L2) >= 0, M * Iner * (U - 2 * T) ** 2 >= 0],
        )


@theorem
def the_mechanics_puts_k_at_most_the_band_function():
    """The chain K <= M I U^2 <= p^2 (A y^2 + B h^2) ((A/y+B)/p)^2, cleared of y^2:
    K y^2 <= (A + B y)^2 (A y^2 + B h^2) = y^2 F_h(y).  Assumes the three pieces above."""
    A, B, M, Iner, U, p, y, h, K = (
        unknown(n) for n in ("A", "B", "M", "I", "U", "p", "y", "h", "K")
    )
    with given(
        A > 0,
        B > 0,
        M > 0,
        Iner > 0,
        U > 0,
        p > 0,
        y > 0,
        h >= 1,
        M * Iner * U**2 >= K,
        M * Iner <= p**2 * (A * y**2 + B * h**2),
        A + B * y - U * p * y >= 0,
        example=[A == 1, B == 1, M == 1, Iner == 1, U == 1, p == 1, y == 1, h == 1, K == 1],
    ):
        return show(
            K * y**2 <= (A + B * y) ** 2 * (A * y**2 + B * h**2),
            using=[
                U**2 * y**2 * (p**2 * (A * y**2 + B * h**2) - M * Iner) >= 0,
                (A * y**2 + B * h**2) * ((A + B * y) ** 2 - U**2 * p**2 * y**2) >= 0,
                y**2 * (M * Iner * U**2 - K) >= 0,
            ],
        )


@theorem
def the_band_function_has_the_note_107_derivative():
    """With f = (A+By)^2 (A y^2 + B h^2) and F_h = f/y^2: y f' - 2 f = 2 A B (A+By)(y^3 - h^2),
    so y^3 F_h' has the sign of y^3 - h^2 and F_h turns at y = h^(2/3)."""
    A, B, y, h = (unknown(n) for n in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def below_one_the_gate_function_exceeds_its_value_at_one():
    """For A, B > 0, h >= 1 and 0 < t < 1: F_h(t) > F_h(1), cleared of t^2.  Hence K > F_h(1) is
    the left-end condition at the best (smallest) t, and (a) <=> (b) in Lemma 1."""
    A, B, t, h = (unknown(n) for n in ("A", "B", "t", "h"))
    with given(A > 0, B > 0, t > 0, t < 1, h >= 1):
        return show(
            (A + B * t) ** 2 * (A * t**2 + B * h**2) - (A + B) ** 2 * (A + B * h**2) * t**2 > 0
        )


@theorem
def the_two_ends_at_h_equal_one_are_the_closed_forms():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B).  So at h = 1 the gate is
    K > max((A+B)^3, (A/2+B)^2 (4A+B))."""
    A, B = unknown("A"), unknown("B")
    one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
    two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
    return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


# ==================================================================================================
# 2. Note 107 section 2: the gap bound ell <= G0
# ==================================================================================================


@theorem
def a_gate_makes_the_gap_denominator_positive():
    """K > F_h(t) = (A/t+B)^2 D >= B^2 D for A, B, t > 0 and D = A t^2 + B h^2, so
    1 - B^2 D/K > 0 and G0 is well defined wherever the gate holds."""
    A, B, t, h = (unknown(n) for n in ("A", "B", "t", "h"))
    D = A * t**2 + B * h**2
    with given(A > 0, B > 0, t > 0, D > 0):
        return show((A / t + B) ** 2 * D - B**2 * D > 0)


@theorem
def the_gap_bound_is_the_minimum_of_a_quadratic_in_y():
    """W ell^2 - A ell - B ell y + c y^2 = c (y - B ell/(2c))^2 + (W - B^2/(4c)) ell^2 - A ell,
    with c = M L^2/(2D).  Cleared of 4c, this turns the band inequality into ell <= G0."""
    W, A, B, c, ell, y = (unknown(n) for n in ("W", "A", "B", "c", "ell", "y"))
    lhs = 4 * c * (W * ell**2 - A * ell - B * ell * y + c * y**2)
    rhs = (2 * c * y - B * ell) ** 2 + (4 * c * W - B**2) * ell**2 - 4 * c * A * ell
    return show(lhs == rhs)


@theorem
def the_gap_bound_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared():
    """G0 = A / (W (1 - B^2 D/K)) with K = 2 W M L^2; W (1 - B^2 D/K) = W - B^2 D/(2 M L^2).
    Cleared: 2 M L^2 (W (K - B^2 D)) = K (2 M L^2 W - B^2 D)."""
    W, B, D, M, L = (unknown(n) for n in ("W", "B", "D", "M", "L"))
    K = 2 * W * M * L**2
    return show(2 * M * L**2 * (W * (K - B**2 * D)) == K * (2 * M * L**2 * W - B**2 * D))


@theorem
def the_gap_bound_clears_to_ell_times_the_positive_factor():
    """The minimum value of the quadratic, with c = M L^2/(2D), is
    W ell^2 - A ell - B^2 D ell^2/(2 M L^2) = ell (W ell (1 - B^2 D/K) - A).
    So min <= 0 and ell > 0 give ell <= A/(W (1 - B^2 D/K)) = G0, the denominator positive."""
    W, A, B, D, M, L, ell, K = (unknown(n) for n in ("W", "A", "B", "D", "M", "L", "ell", "K"))
    with given(K == 2 * W * M * L**2, W > 0, M > 0, L > 0, K > 0, ell > 0):
        return show(
            W * ell**2 - A * ell - B**2 * D * ell**2 / (2 * M * L**2)
            == ell * (W * ell * (1 - B**2 * D / K) - A)
        )


# ==================================================================================================
# 3. Note 107 section 2: the binding fraction eta (section-2 Cauchy step)
# ==================================================================================================


@theorem
def the_moment_identity_after_removing_the_pair_term():
    """A y^2 + B h^2 - M n y^2 = B h^2 - n mi y^2, with n = A/m, A = mj mk, B = mi m,
    m = mj+mk, M = m+mi.  Used to read off f |Y|^2 from the moment bound."""
    mi, mj, mk, m, M, n, y, h = (unknown(k) for k in ("mi", "mj", "mk", "m", "M", "n", "y", "h"))
    with given(m == mj + mk, m + mi == M, m > 0, n * m == mj * mk):
        return show(mj * mk * y**2 + mi * m * h**2 - M * n * y**2 == mi * m * h**2 - n * mi * y**2)


@theorem
def the_far_motion_bound_comes_from_the_moment_bound():
    """If M (n ell^2 + f |Y|^2) <= p^2 (A y^2 + B h^2) and ell = y p, then
    f |Y|^2 <= p^2 (B h^2 - n mi y^2)/M.  This is the moment identity above, cleared."""
    mi, mj, mk, m, M, n, f, y, h, ell, p, Y2 = (
        unknown(n) for n in ("mi", "mj", "mk", "m", "M", "n", "f", "y", "h", "ell", "p", "Y2")
    )
    A, B = mj * mk, mi * m
    with given(
        m + mi == M,
        m == mj + mk,
        n * m == A,
        f * M == B,
        ell == y * p,
        M > 0,
        m > 0,
        p > 0,
        y > 0,
        h > 0,
        M * (n * ell**2 + f * Y2) <= p**2 * (A * y**2 + B * h**2),
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            m == 2,
            M == 3,
            n == Q(1, 2),
            f == Q(2, 3),
            y == 1,
            h == 1,
            ell == 1,
            p == 1,
            Y2 == 0,
        ],
    ):
        return show(
            f * Y2 <= p**2 * (B * h**2 - n * mi * y**2) / M,
            using=[p**2 * (A * y**2 + B * h**2) - M * (n * ell**2 + f * Y2) >= 0],
        )


@theorem
def the_far_quadratic_rises_on_the_short_side():
    """For 2 mi t <= M and 0 <= y <= t: n (M y - mi y^2) <= n (M t - mi t^2).  The difference is
    n (t-y)(M - mi(t+y)) and both factors are >= 0."""
    mi, M, n, t, y = (unknown(n) for n in ("mi", "M", "n", "t", "y"))
    with given(mi > 0, n > 0, t >= 0, y >= 0, y <= t, 2 * mi * t <= M):
        return show(
            n * (M * y - mi * y**2) <= n * (M * t - mi * t**2),
            using=[(t - y) * (M - mi * (t + y)) >= 0],
        )


@theorem
def the_far_quadratic_is_bounded_by_its_vertex():
    """For 2 mi t >= M and 0 <= y: n (M y - mi y^2) <= n M^2/(4 mi).  The gap is
    n mi (y - M/(2 mi))^2."""
    mi, M, n, t, y = (unknown(n) for n in ("mi", "M", "n", "t", "y"))
    with given(mi > 0, n > 0, y >= 0, 2 * mi * t >= M):
        return show(
            n * (M * y - mi * y**2) <= n * M**2 / (4 * mi),
            using=[n * mi * (y - M / (2 * mi)) ** 2 >= 0],
        )


@theorem
def the_cauchy_second_factor_is_at_most_p_squared_c_over_m():
    """With z = min(t, M/(2 mi)), C = B h^2 + n (M z - mi z^2), the second factor of the
    section-2 Cauchy bound is at most p^2 C/M:
        n ell^2/y + f |Y|^2 <= n y p^2 + p^2 (B h^2 - n mi y^2)/M = p^2 (B h^2 + n (M y - mi y^2))/M
        <= p^2 C/M,
    given the moment bound, ell = y p, and the quadratic maximum over [0,t] (hand, two cases)."""
    mi, mj, mk, m, M, n, f, y, h, ell, p, Y2, t, z, C = (
        unknown(k)
        for k in ("mi", "mj", "mk", "m", "M", "n", "f", "y", "h", "ell", "p", "Y2", "t", "z", "C")
    )
    with given(
        m + mi == M,
        m == mj + mk,
        n * m == mj * mk,
        f * M == mi * m,
        ell == y * p,
        y > 0,
        y <= t,
        t > 0,
        M > 0,
        m > 0,
        p > 0,
        z == t,
        mi * m * h**2 + n * (M * z - mi * z**2) == C,
        f * Y2 * M <= p**2 * (mi * m * h**2 - n * mi * y**2),
        n * (M * y - mi * y**2) <= n * (M * z - mi * z**2),
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            m == 2,
            M == 3,
            n == Q(1, 2),
            f == Q(2, 3),
            y == 1,
            h == 1,
            ell == 1,
            p == 1,
            Y2 == 0,
            t == 1,
            z == 1,
            C == 3,
        ],
    ):
        return show(
            M * (n * ell**2 + f * Y2 * y) <= p**2 * C * y,
            using=[
                p**2 * y * (C - (mi * m * h**2 + n * (M * y - mi * y**2))) >= 0,
                y * (p**2 * (mi * m * h**2 - n * mi * y**2) - f * Y2 * M) >= 0,
            ],
        )


@theorem
def the_eta_bound_clears_to_a_square():
    """The gate eta = 1 - (A+B)^2 C/K and the minimisation of -K/(4 W C p^2) + (A+B)/p give
    (A+B)/p - K/(4 W C p^2) + (A+B)^2 C W/K >= 0.  Cleared of the positive factor:
    K^2 - 4 K W p C (A+B) + 4 W^2 p^2 C^2 (A+B)^2 = (K - 2 W p C (A+B))^2 >= 0."""
    K, W, p, C, A, B = (unknown(n) for n in ("K", "W", "p", "C", "A", "B"))
    return show(
        K**2 - 4 * K * W * p * C * (A + B) + 4 * W**2 * p**2 * C**2 * (A + B) ** 2
        == (K - 2 * W * p * C * (A + B)) ** 2
    )


# ==================================================================================================
# 3b. The standard facts, the section-2 identity, the W-monotonicity and the shape of F_1,
#     each checked here for every value
#
# The first pass listed these as hand joins (J-Lamb, J-jacobi, J-cauchy, J-chain, J-mono, J-turn).
# Each is now a polynomial identity, inequality or shape statement checked here for every value.
# The shape of F_1 in particular is checked WITHOUT calculus: the two polynomial inequalities
# below say F_1 is nonincreasing on (0,1] and nondecreasing on [1,2], so no derivative is named.
# The only steps of the note-107 mechanics still made by hand are the vector Cauchy-Schwarz
# L^2 <= 2 T I (textbook; the two-vector core is checked here) and the continuity line of Lemma 1,
# which is not needed on the 195 (each gate case has an explicit rational t, checked below).
# ==================================================================================================


@theorem
def the_lagrange_form_of_the_moment_of_inertia():
    """For one coordinate and three bodies: sum_{a<b} m_a m_b (x_a-x_b)^2 = M sum_a m_a (x_a-X)^2,
    with M = m_i+m_j+m_k and the mass centre X, M X = m_i x_i + m_j x_j + m_k x_k.  Summed over the
    coordinates this is the Lagrange form M I = mi mj rij^2 + mi mk rik^2 + mj mk l^2 used above."""
    mi, mj, mk, xi, xj, xk, M, X = (
        unknown(n) for n in ("mi", "mj", "mk", "xi", "xj", "xk", "M", "X")
    )
    with given(
        mi + mj + mk == M,
        mi * xi + mj * xj + mk * xk == M * X,
        M > 0,
        example=[mi == 1, mj == 1, mk == 1, xi == 0, xj == 1, xk == 2, M == 3, X == 1],
    ):
        return show(
            mi * mj * (xi - xj) ** 2 + mi * mk * (xi - xk) ** 2 + mj * mk * (xj - xk) ** 2
            == M * (mi * (xi - X) ** 2 + mj * (xj - X) ** 2 + mk * (xk - X) ** 2)
        )


@theorem
def the_jacobi_energy_split():
    """One coordinate of the kinetic energy splits into the centre term, the pair term and the far
    term: (1/2)(mi ui^2 + mj uj^2 + mk uk^2) = (1/2) M V^2 + (1/2) n (uj-uk)^2
    + (1/2) f (ui - (mj uj + mk uk)/m)^2, with m = mj+mk, V the centre velocity, n = mj mk/m and
    f = mi m/M.  Summed over the coordinates this is T = n|q'|^2/2 + f|Y'|^2/2."""
    mi, mj, mk, ui, uj, uk, M, V, n, f = (
        unknown(x) for x in ("mi", "mj", "mk", "ui", "uj", "uk", "M", "V", "n", "f")
    )
    m = mj + mk
    with given(
        mi + m == M,
        m * n == mj * mk,
        M * f == mi * m,
        mi * ui + mj * uj + mk * uk == M * V,
        M > 0,
        m > 0,
        example=[
            mi == 1,
            mj == 1,
            mk == 1,
            ui == 0,
            uj == 1,
            uk == 2,
            M == 3,
            V == 1,
            n == Q(1, 2),
            f == Q(2, 3),
        ],
    ):
        return show(
            (mi * ui**2 + mj * uj**2 + mk * uk**2) / 2
            == M * V**2 / 2 + n * (uj - uk) ** 2 / 2 + f * (ui - (mj * uj + mk * uk) / m) ** 2 / 2
        )


@theorem
def the_angular_momentum_cauchy_step():
    """The two-vector Cauchy-Schwarz of section 2, for real a, b, a', b':
    (a a' + b b')^2 <= (a^2 + b^2)(a'^2 + b'^2), the gap being (a b' - b a')^2 >= 0.  Applied with
    a = sqrt(y T_1), b = sqrt(T_2), a' = |L_1|/sqrt(y T_1), b' = |L_2|/sqrt(T_2), it is
    (|L_1|+|L_2|)^2 <= (y T_1 + T_2)(|L_1|^2/(y T_1) + |L_2|^2/T_2) >= L^2.  So J-cauchy is here,
    given only the scalar Cauchy for the two components (|L| <= |L_1| + |L_2|, a triangle step)."""
    a, b, ap, bp = (unknown(n) for n in ("a", "b", "ap", "bp"))
    return show(
        (a * ap + b * bp) ** 2 <= (a**2 + b**2) * (ap**2 + bp**2),
        using=[(a * bp - b * ap) ** 2 >= 0],
    )


@theorem
def the_exchange_identity():
    """The section-2 chain identity.  With E_jk = T_1 - A/l, W = P_i + A/l - T_1 - T_2 (the energy,
    P_i the far pull) and the fraction y A/l = A/p (from y = l/p),
        (1-y) E_jk + (y T_1 + T_2) - P_i - A/p = -W."""
    T1, T2, A, ell, p, y, Pi, W, Ejk = (
        unknown(n) for n in ("T1", "T2", "A", "ell", "p", "y", "Pi", "W", "Ejk")
    )
    with given(
        ell > 0,
        p > 0,
        y * p == ell,
        Ejk * ell == T1 * ell - A,
        W * ell == Pi * ell + A - (T1 + T2) * ell,
    ):
        return show((1 - y) * Ejk + (y * T1 + T2) - Pi - A / p == -W)


@theorem
def the_quadratic_in_one_over_p_peaks_at_the_eta_value():
    """The minimisation of the section-2 quadratic in 1/p.  With eta = 1 - (A+B)^2 C/K, for every
    p > 0, -K/(4 W C p^2) + (A+B)/p - W <= -W eta.  Cleared of the positive factor it is the square
    (K - 2 W p C (A+B))^2 >= 0 (already checked as the_eta_bound_clears_to_a_square)."""
    K, W, p, C, A, B = (unknown(n) for n in ("K", "W", "p", "C", "A", "B"))
    with given(K > 0, W > 0, C > 0, p > 0):
        eta = 1 - (A + B) ** 2 * C / K
        return show(
            -K / (4 * W * C * p**2) + (A + B) / p - W <= -W * eta,
            using=[(K - 2 * W * p * C * (A + B)) ** 2 >= 0],
        )


@theorem
def the_gate_and_gap_are_monotone_in_w():
    """J-mono, the K and G0 parts.  With M, L^2, A, B, D fixed and positive, K = 2 W M L^2 rises
    with W and G0 = A/(W - B^2 D/(2 M L^2)) falls: for 0 < W1 < W2 with both denominators positive,
    K1 < K2 and G0(W2) < G0(W1).  So a gate that holds at W_lo holds at every larger W and a
    freezing that fails at W_hi fails at every smaller W."""
    M, L2, W1, W2, A, B, D, g1, g2 = (
        unknown(n) for n in ("M", "L2", "W1", "W2", "A", "B", "D", "g1", "g2")
    )
    with given(
        M > 0,
        L2 > 0,
        A > 0,
        W1 > 0,
        W1 < W2,
        g1 * (2 * M * L2) == 2 * M * L2 * W1 - B**2 * D,
        g1 > 0,
        g2 * (2 * M * L2) == 2 * M * L2 * W2 - B**2 * D,
        g2 > 0,
        example=[M == 1, L2 == 1, A == 1, W1 == 1, W2 == 2, B == 0, D == 0, g1 == 1, g2 == 2],
    ):
        return show(2 * W1 * M * L2 < 2 * W2 * M * L2) and show(A / g2 < A / g1)


@theorem
def the_binding_fraction_rises_with_w():
    """J-mono, the eta part.  eta = 1 - (A+B)^2 C/K rises with W: for K1 < K2 and 0 < C2 <= C1,
    1 - (A+B)^2 C2/K2 > 1 - (A+B)^2 C1/K1.  Here C2 <= C1 because the feasible fraction t = t_min
    falls as W rises (F_1 decreasing) and C(t) = B + n(M z - mi z^2) is nondecreasing in t."""
    A, B, C1, C2, K1, K2 = (unknown(n) for n in ("A", "B", "C1", "C2", "K1", "K2"))
    with given(
        K1 > 0,
        K1 < K2,
        C1 >= C2,
        C2 > 0,
        A > 0,
        B > 0,
        example=[A == 1, B == 1, C1 == 2, C2 == 1, K1 == 1, K2 == 2],
    ):
        return show(1 - (A + B) ** 2 * C2 / K2 > 1 - (A + B) ** 2 * C1 / K1)


@theorem
def the_gate_function_does_not_rise_on_the_left():
    """The shape of F_1 on (0,1], as an all-values polynomial inequality (no derivative, no
    calculus): for A, B > 0 and 0 < t <= y <= 1, F_1(t) >= F_1(y).  So F_1 is nonincreasing on
    (0,1] and the maximum of F_1 on [t,1] is at t."""
    A, B, t, y = (unknown(n) for n in ("A", "B", "t", "y"))
    with given(A > 0, B > 0, t > 0, t <= y, y <= 1, example=[A == 1, B == 1, t == 1, y == 1]):
        return show(
            y**2 * (A + B * t) ** 2 * (A * t**2 + B) - t**2 * (A + B * y) ** 2 * (A * y**2 + B) >= 0
        )


@theorem
def the_gate_function_does_not_fall_on_the_right():
    """The shape of F_1 on [1,2], as an all-values polynomial inequality: for A, B > 0 and
    1 <= t <= y <= 2, F_1(t) <= F_1(y).  So F_1 is nondecreasing on [1,2] and its maximum on
    [1,2] is at 2.  Together with the left-side shape this makes the maximum of F_1 on [t,2] an
    endpoint."""
    A, B, t, y = (unknown(n) for n in ("A", "B", "t", "y"))
    with given(A > 0, B > 0, t >= 1, t <= y, y <= 2, example=[A == 1, B == 1, t == 1, y == 1]):
        return show(
            y**2 * (A + B * t) ** 2 * (A * t**2 + B) - t**2 * (A + B * y) ** 2 * (A * y**2 + B) <= 0
        )


# ==================================================================================================
# 4. The exact interval gate and the decision, recomputed over the 195 starts
# ==================================================================================================

_BITS = 200
_SCALE = 1 << _BITS


def _sqrt_bounds(q):
    """Rational (lo, hi) with lo <= sqrt(q) <= hi, from integer square roots at 2^200."""
    n = isqrt(q.numerator * _SCALE * _SCALE // q.denominator)
    return Q(n, _SCALE), Q(n + 1, _SCALE)


def draw(seed, number):
    """The start numbered number, as exact (mass, place, velocity).  Same random calls as
    any_start_map.draw; a float chooses the scale only, the start returned is exact."""
    luck = random.Random(f"{seed}/{number}")
    wide = luck.choice([1] + [2] * 3 + [3] * 6)
    some = [Q(round(math.pow(10, luck.uniform(0, 3))), 1000) for _ in range(3)]
    masses = [x / sum(some) for x in some]

    def arrow():
        return [Q(luck.randint(-1000, 1000), 1000) for _ in range(wide)]

    places, speeds = [arrow() for _ in range(3)], [arrow() for _ in range(3)]
    moving = pull = float(0)
    for i, j in PAIRS:
        both = float(masses[i] * masses[j])
        pull += both / math.dist(places[i], places[j])
        moving += both * math.dist(speeds[i], speeds[j]) ** 2 / 2
    scale = Q(round(1000 * math.sqrt(luck.uniform(0, float(Q(3, 2))) * pull / moving)), 1000)
    return [(m, p, [scale * x for x in v]) for m, p, v in zip(masses, places, speeds, strict=True)]


def w_interval(rows):
    """(W_lo, W_hi) with W_lo <= W = -E <= W_hi.  W = T - U; U has square roots, outward rounded."""
    ms = [r[0] for r in rows]
    total = sum(ms)
    moving, pull_lo, pull_hi = Q(0), Q(0), Q(0)
    for i, j in PAIRS:
        both = ms[i] * ms[j]
        way = sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True))
        pace = sum((b - a) ** 2 for a, b in zip(rows[i][2], rows[j][2], strict=True))
        moving += both * pace / (2 * total)
        s_lo, s_hi = _sqrt_bounds(way)
        pull_lo += both / s_hi
        pull_hi += both / s_lo
    return pull_lo - moving, pull_hi - moving


def angular_momentum_squared(rows):
    """L^2 about the mass centre, exactly."""

    def pad(x):
        return list(x) + [Q(0)] * (3 - len(x))

    rows = [(m, pad(x), pad(v)) for m, x, v in rows]
    total = sum(m for m, _, _ in rows)
    centre = [sum(m * x[k] for m, x, _ in rows) / total for k in range(3)]
    drift = [sum(m * v[k] for m, _, v in rows) / total for k in range(3)]
    parts = [Q(0)] * 3
    for m, x, v in rows:
        r = [x[k] - centre[k] for k in range(3)]
        u = [v[k] - drift[k] for k in range(3)]
        cr = [r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0]]
        parts = [s + m * q for s, q in zip(parts, cr, strict=True)]
    return sum(s * s for s in parts)


def classify(masses, i, W, L2, d=FLOOR):
    """('neither'|'gate'|'frozen'|'open', ratio, eta, G0_lo, G0_hi) for middle body i at W.

    The gate holds iff K > F_1(1) and K > F_1(2) (Lemma 1, closed forms).  Then t_min is the
    root of F_1(t) = K in (0,1), bracketed to 2^-100.  G0 rises with t, so G0(t_low) <= G0(t_min)
    <= G0(t_high).  'frozen' needs G0(t_high) < d; 'gate' needs G0(t_low) >= d.
    """
    j, k = (x for x in range(3) if x != i)
    mi, mj, mk = masses[i], masses[j], masses[k]
    m = mj + mk
    M = mi + m
    A, B = mj * mk, mi * m
    n = A / m
    K = 2 * W * M * L2
    top = max((A + B) ** 3, (A / 2 + B) ** 2 * (4 * A + B))
    ratio = K / top
    if not top < K:
        return "neither", ratio, None, None, None, None

    def f1(t):
        return (A / t + B) ** 2 * (A * t * t + B)

    low, high = Q(1, 2), Q(1)
    while f1(low) < K:
        low /= 2
    for _ in range(100):
        mid = (low + high) / 2
        if f1(mid) < K:
            high = mid
        else:
            low = mid

    def gap(t):
        D = B + A * t * t
        return A / (W * (1 - B * B * D / K))

    z = min(high, M / (2 * mi))
    eta = 1 - (A + B) ** 2 * (B + n * (M * z - mi * z * z)) / K
    g_lo, g_hi = gap(low), gap(high)
    kind = "frozen" if g_hi < d else "gate" if g_lo >= d else "open"
    return kind, ratio, eta, g_lo, g_hi, (A, B, K, high)


def numbers():
    """The 195 start numbers, from the repository table."""
    with (_HERE.parent / "data" / "any_start_longer.csv").open(encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


_TABLE = []


def table():
    """One row per start: dim, and the class of each middle body i at W_lo and at W_hi."""
    if _TABLE:
        return _TABLE
    for number in numbers():
        rows = draw("litmas", number)
        ms = [r[0] for r in rows]
        w_lo, w_hi = w_interval(rows)
        L2 = angular_momentum_squared(rows)
        cells = [(classify(ms, i, w_lo, L2), classify(ms, i, w_hi, L2)) for i in range(3)]
        _TABLE.append({"number": number, "dim": len(rows[0][1]), "cells": cells})
    return _TABLE


def _agreed(cell):
    lo, hi = cell
    return lo[0] if lo[0] == hi[0] else "undecided"


# --- what the exact decision says (recomputed) ----------------------------------------------------


@theorem
def every_start_and_middle_body_is_classified():
    """585 cases (195 starts, 3 middle bodies): the class at W_lo and at W_hi agrees in each, so
    by monotonicity it is the exact class for the true W (which need not be rational)."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    return (
        len(table()) == 195
        and len(cells) == 585
        and "undecided" not in cells
        and "open" not in cells
    )


@theorem
def no_start_is_frozen_at_the_floor_one_thousandth():
    """0 frozen cases at d = 1/1000: the frozen reduction to M1 is unused on the 195.
    Checked at both ends of the W interval; frozen rises with W, so not frozen at W_hi rules
    out frozen throughout."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    hi_kinds = [c[1][0] for r in table() for c in r["cells"]]
    return (
        all(k != "frozen" for k in cells)
        and all(k != "frozen" for k in hi_kinds)
        and sum(1 for k in cells if k == "frozen") == 0
    )


@theorem
def the_gate_holds_in_26_cases_on_12_starts():
    """26 'gate' cases, on exactly these 12 starts."""
    cells = [(r["number"], i, _agreed(c)) for r in table() for i, c in enumerate(r["cells"])]
    gates = [(n, i) for n, i, k in cells if k == "gate"]
    starts = sorted({n for n, _ in gates})
    return len(gates) == 26 and starts == [
        101,
        314,
        341,
        376,
        551,
        1059,
        1102,
        1320,
        1544,
        1561,
        1947,
        1987,
    ]


@theorem
def the_other_183_starts_are_ungated_for_every_middle_body():
    """183 starts have no gate for any i (559 'neither' cases), and 26 + 559 = 585.  The gate
    leaves their M2 untouched: a failed sufficient test says nothing about a change of pair."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    ungated = [r for r in table() if all(_agreed(c) == "neither" for c in r["cells"])]
    return (
        len(ungated) == 183
        and sum(1 for k in cells if k == "neither") == 559
        and sum(1 for k in cells if k == "gate") == 26
        and sum(1 for k in cells if k == "frozen") == 0
    )


@theorem
def the_binding_fraction_is_positive_in_every_gate_case():
    """eta > 0 in all 26 gate cases: on every visit to the band the third pair has
    E_jk < -eta W, and eta(t_high) > 0 certifies the optimum t_min since eta falls with t."""
    etas = [lo[2] for r in table() for lo, _ in r["cells"] if lo[0] == "gate"]
    return len(etas) == 26 and all(e > 0 for e in etas)


@theorem
def the_gate_cases_are_at_least_twenty_eight_times_the_floor_away_from_freezing():
    """The smallest lower bound of G0 over the 26 gate cases is above 28/1000, 28 times
    d = 1/1000: the freezing route (d > G0) is far from applying.  Checked at both ends of the
    W interval; the high end is a lower bound for the true G0, and G0 falls with W."""
    lows = [lo[3] for r in table() for lo, _ in r["cells"] if lo[0] == "gate"]
    highs = [hi[3] for r in table() for _, hi in r["cells"] if hi[0] == "gate"]
    return len(lows) == 26 and min(lows) > Q(28, 1000) and min(highs) > Q(28, 1000)


@theorem
def the_note_107_sampled_levels_are_recovered():
    """The four sampled levels of note 107 section 3, with eta and G0 against its table."""
    want = {
        (101, 1): (Q(7, 100), Q(654, 1000)),
        (551, 2): (Q(9, 100), Q(484, 1000)),
        (1059, 0): (Q(1, 100), Q(157, 1000)),
        (1561, 1): (Q(3, 100), Q(181, 1000)),
    }
    seen = {}
    for r in table():
        for i, (lo, _) in enumerate(r["cells"]):
            if lo[0] == "gate":
                seen[(r["number"], i)] = lo
    return all(seen[key][2] > e and seen[key][4] < g for key, (e, g) in want.items())


@theorem
def what_is_left_after_the_gate_is_a_named_open_partition():
    """The decision leaves three disjoint groups, exactly: 0 frozen (frozen reduction to M1
    unused), 26 gate cases (each needs the separate post-gate band transfer, leaf m2-band-transfer,
    open), 183 ungated starts (the test fails, so M2 there is untouched).  This is a partition of
    the 195 by exact arithmetic; it is not a proof of M2, and no group is closed here."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    return (
        sum(1 for k in cells if k == "frozen") == 0
        and sum(1 for k in cells if k == "gate") == 26
        and sum(1 for k in cells if k == "neither") == 559
        and 26 + 559 == 585
    )


@main
def report():
    names = {"neither": "N", "gate": "G", "frozen": "F", "open": "?"}
    print("number dim  i=0 i=1 i=2   (G gate, F frozen, N neither)")
    for r in table():
        print(f"{r['number']:5d}  {r['dim']}   " + " ".join(names[_agreed(c)] for c in r["cells"]))
    print("frozen:", sum(1 for r in table() for c in r["cells"] if _agreed(c) == "frozen"))
    print("gate:", sum(1 for r in table() for c in r["cells"] if _agreed(c) == "gate"))
    print("neither:", sum(1 for r in table() for c in r["cells"] if _agreed(c) == "neither"))
    print(
        "ungated starts:",
        sum(1 for r in table() if all(_agreed(c) == "neither" for c in r["cells"])),
    )


@theorem
def every_gate_case_has_an_explicit_fraction_with_the_gate_below_one():
    """For each of the 26 gate cases the bracket's upper end gives a rational t = high in (0,1) with
    K > F_1(t) = (A/t+B)^2 (A t^2 + B), so condition (a) of Lemma 1 ("K > F_1(t) for some t in
    (0,1)") is witnessed by exact arithmetic for the 195 and no continuity step is used on them."""
    witnesses = []
    for r in table():
        for lo, _ in r["cells"]:
            if lo[0] == "gate":
                A, B, K, t = lo[5]
                witnesses.append(0 < t < 1 and (A / t + B) ** 2 * (A * t * t + B) < K)
    return len(witnesses) == 26 and all(witnesses)


@theorem
def the_gate_excludes_the_band_on_the_short_side():
    """The band is excluded where y in [t,1].  For A,B>0, 0<t<=y<=1 and K > F_1(t):
    K > F_1(y).  Uses the checked shape the_gate_function_does_not_rise_on_the_left."""
    A, B, t, y, K = (unknown(n) for n in ("A", "B", "t", "y", "K"))
    with given(
        A > 0,
        B > 0,
        t > 0,
        t <= y,
        y <= 1,
        K * t**2 > (A + B * t) ** 2 * (A * t**2 + B),
        example=[A == 1, B == 1, t == 1, y == 1, K == 100],
    ):
        return show(
            K * y**2 > (A + B * y) ** 2 * (A * y**2 + B),
            using=[
                y**2 * (A + B * t) ** 2 * (A * t**2 + B) - t**2 * (A + B * y) ** 2 * (A * y**2 + B)
                >= 0
            ],
        )


@theorem
def the_gate_excludes_the_band_on_the_long_side():
    """The band is excluded where y in [1,2].  For A,B>0, 1<=y<=2 and K > F_1(2):
    K > F_1(y).  Uses the checked shape the_gate_function_does_not_fall_on_the_right."""
    A, B, y, K = (unknown(n) for n in ("A", "B", "y", "K"))
    with given(
        A > 0,
        B > 0,
        y >= 1,
        y <= 2,
        K * 4 > (A + 2 * B) ** 2 * (4 * A + B),
        example=[A == 1, B == 1, y == 1, K == 100],
    ):
        return show(
            K * y**2 > (A + B * y) ** 2 * (A * y**2 + B),
            using=[
                4 * (A + B * y) ** 2 * (A * y**2 + B) - y**2 * (A + 2 * B) ** 2 * (4 * A + B) <= 0
            ],
        )
