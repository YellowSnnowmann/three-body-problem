"""c5-s2tail A1: do the GMPS oscillatory orbits meet the Case II gate of note 107?

Joins made by reading, which no program checks (each is a named sorry):

- `gmps_regime_and_uniform_control`: GMPS arXiv:2207.14351, Theorems 1.3, 1.4, 4.3, 4.5, 4.7 and the
  setting of section 3: the two bodies {0,1} are near circular, the third is near parabolic and far, the
  energy is fixed and the angular momentum Theta is large, and the orbits of OS lie in the invariant set X.
  That, for Theta large, along every orbit of X for all time, (a) the axis of {0,1} is within eta of
  a = m0 m1 / (2W) and its eccentricity is below e_max, so r_01 >= a(1 - e_max) - eta, and (b) the third body
  stays at a distance above d from both others. Only the first control (|eta| <= rho Theta^(-3/2) at
  infinity, so e_max -> 0) was read. The uniform-in-time version is NOT read. Section 3 of the markdown.
- `note_107_gate_freezes_the_order`: note 107 sections 1, 2, 4 (read through m2-frozen-reduces-to-M1).
- `scaling_symmetry`: x -> s x, t -> s^(3/2) t sends W -> W/s, L -> s^(1/2) L, K = 2 W M L^2 -> K.
- `theorem_T_applies`: r2-g3-s2-caseII-restated-trichotomy, Theorem T (read), which is itself conditional
  on its own joins J1 to J4.

What is checked here, exactly: the algebra of the d-window, of d > G0 and of the two gate inequalities,
and one numeric instance. Sources: see the markdown. A float is not used.
"""

from fractions import Fraction as Q

from chemlean import *

# --- 1. The window for d is not empty -------------------------------------------------------------


@theorem
def the_limit_of_G0_is_twice_a_times_mk_over_mi():
    """With a = m_i m_j / (2W) (the Kepler axis of a pair of energy -W): A / W = 2 a m_k / m_i,
    where A = m_j m_k. So the lower end of the window is the limit of G0."""
    W, mi, mj, mk = (unknown(name) for name in ("W", "mi", "mj", "mk"))
    with given(W > 0, mi > 0, mj > 0, mk > 0):
        a = mi * mj / (2 * W)
        return show(mj * mk / W == 2 * a * mk / mi)


@theorem
def the_window_is_open_when_the_far_mass_is_below_half_and_e_is_small():
    """If 2 m_k < m_i (1 - e) then 2 a m_k / m_i < a (1 - e). So with eta > 0 small enough
    (eta < a(1-e) - 2 a m_k/m_i) there is a d between them."""
    W, mi, mj, mk, e = (unknown(name) for name in ("W", "mi", "mj", "mk", "e"))
    with given(W > 0, mi > 0, mj > 0, mk > 0, e >= 0, e < 1, 2 * mk < mi * (1 - e)):
        a = mi * mj / (2 * W)
        return show(2 * a * mk / mi < a * (1 - e))


@theorem
def the_window_needs_a_far_mass_below_half_the_inner_mass():
    """Conversely d > 2 a m_k/m_i and d < a (strictly, e >= 0) force m_k < m_i / 2. So the hypothesis
    m_k < m_i/2 of the task is necessary, and it is the L1 of m2-frozen-reduces-to-M1."""
    W, mi, mj, mk, d = (unknown(name) for name in ("W", "mi", "mj", "mk", "d"))
    with given(W > 0, mi > 0, mj > 0, mk > 0, d * W > mj * mk, 2 * W * d <= mi * mj):
        return show(2 * mk < mi)


# --- 2. Case II, G0 and the gate hold for K large -------------------------------------------------


@theorem
def two_W_d_below_the_pair_product():
    """d <= a gives 2 W d <= m_i m_j (a = m_i m_j/(2W)). A fortiori for d < a (1 - e) - eta."""
    W, mi, mj, d, e, eta = (unknown(name) for name in ("W", "mi", "mj", "d", "e", "eta"))
    with given(W > 0, mi > 0, mj > 0, e >= 0, eta >= 0, 2 * W * d < mi * mj * (1 - e) - 2 * W * eta):
        return show(2 * W * d < mi * mj)


@theorem
def d_above_G0_once_K_is_large():
    """Let c = B^2 D / K lie in (0,1), d W > A, and K (d W - A) > d W B^2 D. Then
    d W (1 - c) > A, that is d > G0 = A / (W (1 - c)). The threshold on K is explicit, and it
    falls as d W/(d W - A) falls."""
    K, d, W, A, BD = (unknown(name) for name in ("K", "d", "W", "A", "BD"))
    with given(K > 0, W > 0, A > 0, BD > 0, d * W > A, K * (d * W - A) > d * W * BD):
        return show(d * W * (1 - BD / K) > A)


@theorem
def K_grows_like_Theta_squared_at_fixed_energy():
    """K = 2 W M L^2. At fixed W and masses, K > K* iff L^2 > K* / (2 W M). So large L gives any
    finite threshold, and the thresholds above do not depend on L."""
    K, W, M, L, Ks = (unknown(name) for name in ("K", "W", "M", "L", "Ks"))
    with given(W > 0, M > 0, K == 2 * W * M * L**2, L**2 * (2 * W * M) > Ks):
        return show(K > Ks)


# --- 3. One exact instance of the whole window ----------------------------------------------------

MI, MJ, MK = Q(2), Q(1), Q(1, 2)  # m_k = 1/2 < m_i/2 = 1
WPOS = Q(1)
M_TOT = MI + MJ + MK
A_, B_ = MJ * MK, MI * (MJ + MK)
AXIS = MI * MJ / (2 * WPOS)
E_MAX, ETA = Q(1, 100), Q(1, 100)
D_FLOOR = Q(7, 10)
T_GATE = Q(1, 2)
D_ = B_ + A_ * T_GATE**2


def gate_poly(y):
    return (A_ / y + B_) ** 2 * (A_ * y**2 + B_)


K_STAR = max(gate_poly(T_GATE), gate_poly(Q(2)), D_FLOOR * WPOS * B_**2 * D_ / (D_FLOOR * WPOS - A_))
THETA_STAR2 = K_STAR / (2 * WPOS * M_TOT)  # L^2 must exceed this


@theorem
def an_instance_with_masses_2_1_half():
    """m = (2, 1, 1/2), W = 1 (a = 1), e_max = eta = 1/100, d = 7/10, t = 1/2. Then
    2 a m_k/m_i = 1/2 < d < a (1 - e_max) - eta = 0.98; for every L with L^2 > THETA_STAR2
    the gate (1) at y = t and y = 2, B^2 D < K, d > G0 and 2 W d <= m_i m_j hold. Checked at L = 4."""
    L = Q(4)
    K = 2 * WPOS * M_TOT * L**2
    G0 = A_ / (WPOS * (1 - B_**2 * D_ / K))
    return (
        MI != MJ
        and 2 * MK < MI
        and 2 * AXIS * MK / MI < D_FLOOR
        and D_FLOOR < AXIS * (1 - E_MAX) - ETA
        and L**2 > THETA_STAR2
        and K > gate_poly(T_GATE)
        and K > gate_poly(Q(2))
        and B_**2 * D_ < K
        and D_FLOOR > G0
        and 2 * WPOS * D_FLOOR <= MI * MJ
    )


# --- 4. What is not shown ------------------------------------------------------------------------


@theorem
def gmps_regime_and_uniform_control():
    """OS orbits of GMPS Theorems 1.3 and 1.4, for Theta large: for all time r_ij >= a (1 - e_max) - eta and
    r_ik, r_jk >= d, where a = m_i m_j/(2W), and no hit. Read in part (the near-infinity control
    of (eta, xi) and L). The uniform-in-time version is not extracted."""
    return sorry("gmps-uniform-control: for all time, gaps >= d on the OS orbits (paper's isolating block)")


@theorem
def note_107_gate_freezes_the_order():
    """Note 107 sections 1, 2, 4: gate (1) and d > G0 on a safe prefix freeze the order and give r_ij <= b."""
    return sorry("note 107 sections 1, 2, 4, read through the m2 leaf")


@theorem
def scaling_symmetry():
    """x -> s x, t -> s^(3/2) t maps solutions to solutions, with W -> W/s and L -> s^(1/2) L, so K and
    the gate are unchanged, and d, G0, a scale like s."""
    return sorry("scaling symmetry of the Newtonian equations with G = 1: by hand")


@theorem
def theorem_T_applies():
    """r2-g3-s2-caseII-restated-trichotomy Theorem T: in the frozen Case II setting with no final
    departure, an orbit with sup R = infinity is of kind O. OS+ has liminf of the diameter finite and limsup infinite."""
    return sorry("Theorem T of r2-g3-s2-caseII-restated-trichotomy, with its joins J1 to J4")


@theorem
def gmps_orbits_meet_the_case_II_gate():
    """The lemma, conditional on the four sorries above: the algebra is checked, the mechanics are not."""
    return (
        an_instance_with_masses_2_1_half()
        and gmps_regime_and_uniform_control()
        and note_107_gate_freezes_the_order()
        and scaling_symmetry()
        and theorem_T_applies()
    )
