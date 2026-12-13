"""Leaf c5-s2tail-A2: if A1 holds, Q_II (kind O is empty in Case II) is false over the reals.

A1 is NOT a theorem proved here. It is the following reading of Guardia, Martin, Paradela, Seara
(2022, arXiv 2207.14351; "GMPS"), stated in section 1 of the markdown:

  A1(i)   For masses with m_0 != m_1 there is a real planar orbit of kind OS^+ (limsup of the largest
          gap is infinite, liminf is finite) at negative energy -W and angular momentum L, for every W
          in a nonempty range and every L above a threshold (GMPS Theorem 1.3, read as an abstract and
          introduction only).
  A1(ii)  On that orbit the pair {i,j} stays near circular all the time: for all t >= 0
          a_W/2 <= r_ij <= 3 a_W/2, a_W = m_i m_j/(2W), and the far body stays at R >= 2 a_W. (GMPS
          section 2, "hierarchical regime", read as an outline. A displayed uniform-in-time bound was
          NOT located. This is the weakest join.)

Joins that no program checks (each a `sorry` below, or hand text in the markdown):

- J_A1. A1(i) and A1(ii) above. Literature, read in outline only.
- J_ROT. For the middle body i of the gate, either member of the pair may be taken, because when k is
  far both r_ij < r_ik and r_ij < r_jk. Taken from the reading of note 107 through
  `m2-frozen-reduces-to-M1.md` (read), not from note 107.
- J_T. Theorem T of `r2-g3-s2-caseII-restated-trichotomy.md` (read): kind O is the same as "no common
  margin at turns". It rests there on J1 to J4 of that leaf. Used only for the words "kind O".
- J_LOG. The logic of section 4 of the markdown (a proof that uses only data and flow applies to
  the real orbit too). Hand.

Sources: Theorem T and C1 to C4 of the trichotomy leaf (read); `m2-frozen-reduces-to-M1.md` (read)
for the gate, G0, b and Case II; GMPS (outline read, not the proofs); `o7-rational-start-on-the-
infinite-orbit.md` section 1 (read) for "rational data do not give rational E". Float: none used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. The Case II window, as algebra ------------------------------------------------------------


@theorem
def a_case_two_floor_forces_a_heavy_pair_member():
    """Gate: d W (1-c) > A = m_j m_k with c = B^2 D/K in (0,1). Case II: 2 W d <= m_i m_j.
    Then 2 m_k < m_i (1-c), so m_i > 2 m_k and the margin is exactly the factor 1-c."""
    d, W, s, mi, mj, mk = (unknown(n) for n in ("d", "W", "s", "mi", "mj", "mk"))  # s = 1 - c
    with given(W > 0, mj > 0, mk > 0, s > 0, s < 1, d * W * s > mj * mk, 2 * W * d <= mi * mj,
        example=[d == 1, W == 1, s == Q(1, 2), mj == 1, mk == Q(1, 100), mi == 2]):
        step = show(2 * W * d * s <= mi * mj * s)  # multiply Case II by s > 0
        return step and show(2 * mj * mk < mi * mj * s) and show(2 * mk < mi * s)


@theorem
def a_case_two_floor_exists_when_the_margin_is_there():
    """Conversely, if 2 m_k < theta m_i (1-c) with 0 < theta <= 1, then d = theta m_i m_j/(2W) has
    d W (1-c) > A and 2 W d <= m_i m_j. So the window G0 < d <= a_W is nonempty."""
    W, s, th, mi, mj, mk = (unknown(n) for n in ("W", "s", "th", "mi", "mj", "mk"))  # s = 1 - c
    with given(W > 0, mj > 0, mk > 0, s > 0, s < 1, th > 0, th <= 1, mi > 0, 2 * mk < th * mi * s,
        example=[W == 1, s == Q(1, 2), th == 1, mj == 1, mk == Q(1, 100), mi == 1]):
        d_ = th * mi * mj / (2 * W)
        return show(d_ * W * s == th * mi * mj * s / 2) and show(th * mi * mj * s / 2 > mj * mk) and show(2 * W * d_ <= mi * mj)


@theorem
def the_gap_floor_follows_from_the_hierarchical_bounds():
    """From A1(ii): r_ij >= a/2 and r_ij <= 3a/2 and R >= 2a give r_ik, r_jk >= R - r_ij >= a/2.
    So every gap is at least d = a/2 (a = a_W)."""
    a, R, rij, rik = (unknown(n) for n in ("a", "R", "rij", "rik"))
    with given(a > 0, rij >= a / 2, rij <= 3 * a / 2, R >= 2 * a, rik >= R - rij,
        example=[a == 1, R == 3, rij == 1, rik == 2]):
        return show(rij >= a / 2) and show(rik >= a / 2)


# --- 2. One exact datum --------------------------------------------------------------------------

MI, MJ, MK = Q(1), Q(1, 2), Q(1, 100)  # m_i != m_j as GMPS needs, m_i > 2 m_k
MU, MTOT = MI + MJ, MI + MJ + MK
W0 = Q(1)  # energy -1
A_W = MI * MJ / (2 * W0)  # = 1/4, the Kepler axis of the pair at far turns
D0 = A_W / 2  # the hit distance: 1/8
T_GATE = Q(1, 2)
A, B = MJ * MK, MI * (MJ + MK)
DD = B + A * T_GATE**2


def gate_poly(y):
    return (A / y + B) ** 2 * (A * y**2 + B)


def kk(L):
    return 2 * W0 * MTOT * L**2


def g0(L):
    return A / (W0 * (1 - B**2 * DD / kk(L)))


@theorem
def the_datum_is_in_the_frozen_case_two_for_every_L_from_one():
    """Masses (1, 1/2, 1/100), W = 1, d = 1/8, t = 1/2. For L = 1 and L = 2, 10, 1000: the gate holds at
    y = t and y = 2, B^2 D < K, d > G0, 2 W d <= m_i m_j. G0 falls as L grows, so L >= 1 all work
    (K = 2 W M L^2 is increasing in L and the two gate polynomials do not depend on L)."""
    checks = []
    for L in (Q(1), Q(2), Q(10), Q(1000)):
        checks.append(
            kk(L) > gate_poly(T_GATE)
            and kk(L) > gate_poly(Q(2))
            and B**2 * DD < kk(L)
            and D0 > g0(L)
            and 2 * W0 * D0 <= MI * MJ
        )
    return all(checks) and MI > 2 * MK and MI != MJ


@theorem
def the_gate_is_monotone_in_L():
    """K = 2 W M L^2 grows with L, so K > gate polynomial at L = 1 gives it for every L >= 1."""
    L, W, M, P = (unknown(n) for n in ("L", "W", "M", "P"))
    with given(L >= 1, W > 0, M > 0, 2 * W * M > P, example=[L == 1, W == 1, M == 1, P == 1]):
        return show(2 * W * M * L**2 > P)


@theorem
def the_floor_sits_below_the_width_bound_b():
    """Note 107 gives r_ij <= b = B/(W - A/d). The hierarchical pair has r_ij <= 3 a_W/2.
    Exact check that 3 a_W/2 <= b, so A1(ii) does not contradict note 107."""
    b = B / (W0 - A / D0)
    return W0 - A / D0 > 0 and 3 * A_W / 2 <= b and D0 <= A_W and D0 == A_W / 2


# --- 3. The literature and the logic ---------------------------------------------------------------


@theorem
def a_1_gmps_real_orbit_exists():
    """A1: for masses with m_0 != m_1, at energy -W and angular momentum L above a threshold, there is a
    real orbit with limsup of the largest gap infinite, liminf finite, the pair {0,1} near circular,
    and the third body at R >= 2 a_W for all t >= 0. GMPS Theorem 1.3 and section 2 (outline read)."""
    return sorry(
        "A1: GMPS 2022 Theorem 1.3 plus a uniform-in-time hierarchical floor for the whole orbit (not read in full)"
    )


@theorem
def the_real_orbit_is_in_case_two_of_the_leaf():
    """Combine: A1 gives an orbit with all gaps >= d = a_W/2 (no hit), E = -W < 0, liminf R finite (no
    final departure), sup R infinite (kind O). The data are in the frozen Case II (the exact datum).
    So Q_II as stated fails over the reals for this datum, once A1 is granted."""
    return (
        the_gap_floor_follows_from_the_hierarchical_bounds()
        and the_datum_is_in_the_frozen_case_two_for_every_L_from_one()
        and the_floor_sits_below_the_width_bound_b()
        and a_1_gmps_real_orbit_exists()
    )


@theorem
def no_proof_uses_only_the_data_and_the_flow():
    """If Q_II holds for a rational start x0 with data tau, a proof using only tau, the gate and the flow
    would also prove 'not kind O' for the real orbit above with the same tau. So it must use more.
    Needs: for each datum tau in the region there is a real O orbit with that tau (A1(i) for the
    whole region, with the scaling x -> lambda x). Hand logic, section 4 of the markdown."""
    return the_real_orbit_is_in_case_two_of_the_leaf() and sorry(
        "hand logic: the real orbit has the same data as x0 (A1 for every energy and angular momentum in the region)"
    )


@theorem
def are_there_rational_starts_of_kind_O_in_case_two():
    """The residue. Open. This is node O (a rational start on an O orbit) and node T3 (coverage)."""
    return sorry("rational points of kind O in Case II: arithmetic of the O set, nodes O and T3")


@main
def show_the_datum():
    print("a_W =", A_W, " d =", D0, " G0(L=1) =", float(g0(Q(1))), " b =", float(B / (W0 - A / D0)))
