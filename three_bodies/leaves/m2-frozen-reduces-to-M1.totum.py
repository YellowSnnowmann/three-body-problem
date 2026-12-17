"""Leaf B, node M2: a frozen gate leaves only M1 or an escape, and Case II really contains escapes.

Joins made by reading, which no program checks:

- Note 107 sections 1 and 2 (the gate, l <= G0 in the band, and the binding bound) are shown
  for every state in space by `m2-note-107-gate`, which `note_107_gate_and_concavity` calls;
  read are its joins J1 (its unknowns are note 107's state in Jacobi arrows), J2 (p, z and the
  other named unknowns) and J3 (modus ponens from its checked theorems). Note 107 section 4: that
  d > G0 freezes the order of r_ij, r_ik, that r_ij <= b, and that 2Wd > m_i m_j gives the
  diameter bound by the concavity estimate, is the narrower sorry there.
  Nothing here re-proves it.
- The Jacobi equations of motion, the tide bound |DF| <= 2/|x|^3 for F(x) = x/|x|^3, the rates
  e' = q'.tide and c' = q x tide, and the continuity (bootstrap) argument of section 5 of the
  markdown. Written out there in full, by hand. They are the sorry
  `the_bootstrap_for_the_escaping_start`. Every number that argument needs is checked exactly below.
- That the trips beyond a section of size at least max(S1, 3b) all have inner pair {i,j} (section 3
  of the markdown), and that raising S1 is allowed in `the_end_state` (by reading its docstring).

Sources: note 107 (read in full); `m2-gate-exact-decision.totum.py` (read in part); note 92 (not
re-read, only quoted through note 107); `LEAF_B.md` (read); `the_end_state.totum.py` lines 15 to 40
(read). Notes 183, 184 are not used. No outside paper.
"""

from fractions import Fraction as Q

from totum import *

_gate = use("m2-note-107-gate")

# --- 1. The frozen case and the mass condition ---------------------------------------------------


@theorem
def the_gate_gives_a_floor_on_W_times_d():
    """With c = B^2 D/K in (0,1) and d > G0 = A/(W(1-c)), W > 0, A > 0: d W > A. Because
    d W (1-c) > A and 1-c < 1."""
    A, W, d, c = (unknown(name) for name in ("A", "W", "d", "c"))
    with given(A > 0, W > 0, c > 0, c < 1, d * W * (1 - c) > A):
        return show(d * W > A)


@theorem
def an_open_frozen_case_needs_the_inner_mass_above_twice_the_far_mass():
    """If d W > m_j m_k (from the gate) and 2 W d <= m_i m_j (the case not covered by note 107
    section 4), with m_j > 0, then m_i > 2 m_k."""
    W, d, mi, mj, mk = (unknown(name) for name in ("W", "d", "mi", "mj", "mk"))
    with given(mj > 0, d * W > mj * mk, 2 * W * d <= mi * mj):
        return show(mi * mj > 2 * mj * mk) and show(mi > 2 * mk)


@theorem
def the_pair_virial_is_exact():
    """g = n r^2/2 has g'' = 2 E_p + a/r + q.tide. Algebra only: 2(T - a/r) + a/r = 2T - a/r."""
    T, a, r = (unknown(name) for name in ("T", "a", "r"))
    with given(r > 0):
        return show(2 * T - a / r == 2 * (T - a / r) + a / r)


@theorem
def note_107_gate_and_concavity():
    """Note 107 sections 1, 2, 4: d > G0 freezes the order of r_ij, r_ik on every safe prefix, gives
    r_ij <= b, and if 2Wd > m_i m_j gives a diameter bound.

    Sections 1 and 2 are shown for every state in space by `m2-note-107-gate` (y < t, l <= G0
    and the binding bound in the band). Section 4 is a hand proof there, not re-derived: the
    narrower sorry."""
    return (
        _gate.the_gate_excludes_the_band()
        and _gate.the_gap_is_at_most_G0()
        and _gate.the_gate_binds_the_third_pair()
        and sorry(
            "note 107 section 4: d > G0 freezes the order of r_ij, r_ik on every safe prefix "
            "(a change passes r_ij = r_ik, in the band at h = 1, where l <= G0 < d), r_ij <= b, "
            "and if 2Wd > m_i m_j the concavity estimate of note 92 bounds the diameter"
        )
    )


@theorem
def far_from_the_pair_the_nearest_pair_is_the_pair():
    """If r_ij <= b and k is at R > 2b from the ij centre, then r_ik, r_jk >= R - b > b >= r_ij.
    (The ij centre is within r_ij of i and of j.) As numbers: R - b > b when R > 2b."""
    R, b = unknown("R"), unknown("b")
    with given(b > 0, R > 2 * b):
        return show(R - b > b)


# --- 2. The tools of the escape bootstrap ---------------------------------------------------------


@theorem
def the_kepler_radial_identity():
    """With |q'|^2 = rdot^2 + c2/r^2 and e = |q'|^2/2 - mu/r: 2 e r^2 + 2 mu r - c2 = r^2 rdot^2 >= 0.
    So at every time r = |q| lies where the current f(r) = 2 e r^2 + 2 mu r - c2 is >= 0."""
    r, rdot, c2, mu = (unknown(name) for name in ("r", "rdot", "c2", "mu"))
    with given(r > 0):
        e = (rdot**2 + c2 / r**2) / 2 - mu / r
        return show(2 * e * r**2 + 2 * mu * r - c2 == r**2 * rdot**2)


@theorem
def the_tide_integral_has_this_antiderivative():
    """d/ds [ -1/(2 w (X + w s)^2) ] = 1/(X + w s)^3, so the integral over [0, oo) is 1/(2 w X^2).
    And d/ds [ -1/(w (X + w s)) ] = 1/(X + w s)^2, integral 1/(w X)."""
    X, w, s = (unknown(name) for name in ("X", "w", "s"))
    with given(X > 0, w > 0, s >= 0):
        cube = change(-1 / (2 * w * (X + w * s) ** 2), [(s, 1)])
        square = change(-1 / (w * (X + w * s)), [(s, 1)])
        return show(cube == 1 / (X + w * s) ** 3) and show(square == 1 / (X + w * s) ** 2)


@theorem
def the_far_body_bootstrap_closes():
    """With w = v/2 and v^2 X > 4 M: v - M/(w X) > w. So R >= R0 + (v - M/(wX)) t improves R >= R0 + w t."""
    v, X, M = (unknown(name) for name in ("v", "X", "M"))
    with given(v > 0, X > 0, M > 0, v**2 * X > 4 * M):
        return show(v - M / ((v / 2) * X) > v / 2)


# --- 3. An exact start in Case II that escapes ---------------------------------------------------

MI, MJ, MK = Q(1), Q(1), Q(1, 100)
FLOOR = Q(1, 1000)
MU = MI + MJ
MTOT = MU + MK
N1 = MI * MJ / MU
F1 = MU * MK / MTOT
# Jacobi data: q = x_j - x_i, Q = x_k - (ij centre). All in the plane z = 0.
R_PAIR, U_PAIR = Q(3, 1000), Q(26)  # q0 = (3/1000, 0, 0), q0' = (0, 26, 0)
R_OUT, V_RAD, V_TAN = Q(1), Q(3), Q(1)  # Q0 = (1, 0, 0), Q0' = (3, 1, 0)

KIN = N1 * U_PAIR**2 / 2 + F1 * (V_RAD**2 + V_TAN**2) / 2
R_IK = R_OUT + R_PAIR * MJ / MU  # collinear start, so every gap is rational
R_JK = R_OUT - R_PAIR * MI / MU
POT = MI * MJ / R_PAIR + MI * MK / R_IK + MJ * MK / R_JK
W = POT - KIN
L = N1 * R_PAIR * U_PAIR + F1 * R_OUT * V_TAN
A, B, PAIR_A = MJ * MK, MI * (MJ + MK), MI * MJ
K = 2 * W * MTOT * L**2
T_GATE = Q(1, 2)
D = B + A * T_GATE**2
G0 = A / (W * (1 - B**2 * D / K))


def gate_poly(y):
    return (A / y + B) ** 2 * (A * y**2 + B)


@theorem
def the_start_is_in_the_frozen_case_two():
    """Middle body i, near neighbour j, far body k, h = 1, t = 1/2. Energy -W < 0; gate (1) at y = t and
    y = 2; d > G0; and 2 W d <= m_i m_j, so it is Case II. Exact rational arithmetic."""
    return (
        W > 0
        and K > gate_poly(T_GATE)
        and K > gate_poly(Q(2))
        and B**2 * D < K
        and FLOOR > G0
        and 2 * W * FLOOR <= PAIR_A
        and R_PAIR < R_IK
        and R_PAIR < R_JK
        and MI > 2 * MK
    )


RHO, D_STAR, V_PAIR = Q(1, 250), Q(1, 500), Q(37)
W_OUT = V_RAD / 2
X_OUT = R_OUT - RHO
TAU = MK * RHO / (W_OUT * X_OUT**2)  # bound on the integral of |tide on q| over all time
E0 = U_PAIR**2 / 2 - MU / R_PAIR  # Kepler energy of q per unit reduced mass
C0 = R_PAIR * U_PAIR  # its angular momentum per unit reduced mass
DE, DC = 2 * V_PAIR * TAU, 2 * RHO * TAU  # the bootstrap allowances


def kepler_f(e, c, r):
    return 2 * e * r**2 + 2 * MU * r - c**2


@theorem
def the_bootstrap_numbers_close():
    """The inequalities of section 5 of the markdown, exactly:
    (a) v^2 (R0 - rho) > 4 M, so the far body keeps R >= R0 + (v/2) t;
    (b) R0 - rho > d, so the gaps to k stay above d;
    (c) 2 (e0 + DE + mu/d*) <= V^2, so |q'| <= V while |q| >= d*;
    (d) e0 + DE < 0 and c0 - DC > 0;
    (e) f < 0 at d* and at rho, f > 0 at the middle m, for every e, c in the allowances,
        so every root of f lies in (d*, rho); and d < d* < r0 < rho."""
    m = MU / (-2 * E0)
    return (
        V_RAD**2 * X_OUT > 4 * MTOT
        and X_OUT > FLOOR
        and 2 * (E0 + DE + MU / D_STAR) <= V_PAIR**2
        and E0 + DE < 0
        and C0 - DC > 0
        and kepler_f(E0 + DE, C0 - DC, D_STAR) < 0
        and kepler_f(E0 + DE, C0 - DC, RHO) < 0
        and kepler_f(E0 - DE, C0 + DC, m) > 0
        and D_STAR < m < RHO
        and FLOOR < D_STAR < R_PAIR < RHO
        and kepler_f(E0, C0, R_PAIR) >= 0
    )


@theorem
def the_bootstrap_for_the_escaping_start():
    """Hand proof, section 5 of the markdown: for this start, for all t >= 0, the motion exists,
    d* < |q| < rho, R >= 1 + 3t/2, so every gap stays above d and the diameter is unbounded."""
    return sorry(
        "hand: Jacobi equations, tide bound, rates of e and c, and the continuity argument of section 5"
    )


@theorem
def case_two_has_no_diameter_bound():
    """There is an exact start with d > G0 and 2Wd <= m_i m_j that is safe for all time and whose
    diameter is unbounded. So no diameter bound holds on all of Case II."""
    return (
        the_start_is_in_the_frozen_case_two()
        and the_bootstrap_numbers_close()
        and the_bootstrap_for_the_escaping_start()
    )


@theorem
def m1_fixed_pair_diameter():
    """The open part: d > G0, 2Wd <= m_i m_j, and no final departure of k (no escape at positive or
    zero speed). Then a common margin at every turn, that is M1 for one fixed pair {i,j}, far body k,
    width <= b, floor d. Not shown."""
    return sorry("m1-fixed-pair-margin: M1 for one fixed pair in Case II, for orbits where k does not escape")


# Prints:
#
#     W = 164.30358, L = 0.04895, K = 1.58264, G0 = 0.00017520, 2Wd = 0.32861
#     tau = 2.6881e-05, b = 0.0065455
#
@main
def show_the_start():
    b = B / (W - A / FLOOR)
    print(f"W = {float(W):.5f}, L = {float(L):.5f}, K = {float(K):.5f}, G0 = {float(G0):.8f}, 2Wd = {float(2 * W * FLOOR):.5f}")
    print(f"tau = {float(TAU):.4e}, b = {float(b):.7f}")
