"""Leaf b4-s2-tail-turn-margin-core: the turn-margin core of S2.

Group s2-tail.  Residual ids s2-tail-r13 (B1 far geometry), -r14 (B2 turn margin),
-r15 (B3 admission).  Textbook core, tractability 2/5.  The hand proof is in the
`.md` of the same name.

G = 1.  Masses m_i, m_j, m_k > 0, centre of mass at rest, energy E = T - U = -W < 0,
Sigma = m_i m_j + m_i m_k + m_j m_k, b0 = Sigma/W.  For a nearest pair {i,j} with far
body k:  q = x_j - x_i,  r = |q|,  Q = x_k - c_ij,  R = |Q|,  c_ij = (m_i x_i + m_j x_j)/mu,
mu = m_i + m_j,  M = mu + m_k,  B_k = c_k = m_k mu,  f = B_k/M,  nu = mu m_k/M,
u_P = E_pair - E,  Phi = m_k(m_i/d_i + m_j/d_j),  T_out = (nu/2)|Q'|^2.

WHAT THIS PROGRAM CHECKS (exact algebra and scalar calculus, every case):
  * B1: the smallest gap is at most b0 = Sigma/W at every time;
  * the one radius: Reading C = (mu/M) Reading A (vector identity) and Reading B within
    r of Reading A (radius sandwich on the norm identities), so the three readings agree
    up to a mass factor (resolves the Reading-C residual);
  * the two widths: the note-107 gate width b = B/(W - A/d) against b0 = Sigma/W
    (b <= b0 iff d >= b0), so no mass factor is lost (resolves the width residual);
  * the strict-pair section R >= S1 = 8 b0 (the no-kink step);
  * the scalar form of the RR'' identity and the turn bound on the outer kinetic energy;
  * the turn pinch (2/21) c_k/R <= u_P <= c_k/(R - b0), its sharp form 104/441, and
    u_P R -> c_k (the two-sided bound has width O(1/R));
  * Theorem F: the clearances d1, d_adm, the window length T*, and the composition
    floor >= d on [t_L, t_L + T*]  =>  admitted at S with clearance d_adm.

WHAT IT DOES NOT CHECK.  Two things, and no more:

  * ONE named hand step -- the four-phase walk of J = r r' (J7), the single `sorry`
    `the_four_phase_walk_reaches_d1_within_T_spin`.  chemlean has no construct for a
    rate that switches sign when a body crosses a line (a `lasts`/`event` formula is
    fixed once, per cases.md), so the piecewise sign walk is written out by hand in the
    .md and is not mechanised here.

  * The MODEL INPUTS, taken as `given` hypotheses of the theorems that consume them
    (they are the definitional Jacobi facts and elementary norm facts of the setting,
    not steps of this argument): the Jacobi change of variables, i.e. the energy and
    angular-momentum splits E = E_pair + T_out - Phi and L = L_p + L_o; the RR''
    identity and the turn bound T_out <= B_k R/(2 (R - r)^2); the reverse triangle
    inequality giving d_i, d_j >= R - r and <= R + r; and the continuity that makes the
    strict innermost pair locally constant beyond 3 b0.  Each is listed in the .md under
    "joins no program checks".  The program checks their scalar consequences.

The S1 launch test (admission test and excursion theorem) is a READING of node S1.  It is
used here only as the definition of the word "admitted"; the leaf's own claim does not
rest on the excursion theorem, which is named in the .md as a cross-node pointer.
"""

from dataclasses import dataclass

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 0.  The mass constants the pinch uses, in one place.
# ---------------------------------------------------------------------------------------------


@theorem
def the_mass_constants_the_pinch_uses():
    """B_k = m_k (m_i + m_j), M = (m_i + m_j) + m_k, and Sigma = B_k + m_i m_j.
    These three are the only mass relations the width b0, the pinch and the gate use."""
    mi = unknown("m_i", above=0)
    mj = unknown("m_j", above=0)
    mk = unknown("m_k", above=0)
    Bk = unknown("B_k", above=0)
    Sig = unknown("Sigma", above=0)
    Mt = unknown("M", above=0)
    with given(
        mi > 0,
        mj > 0,
        mk > 0,
        Bk == mk * (mi + mj),
        Mt == mi + mj + mk,
        Sig == mi * mj + mi * mk + mj * mk,
    ):
        return show(Sig == Bk + mi * mj) and show(Mt == (mi + mj) + mk)


# ---------------------------------------------------------------------------------------------
# 1.  B1: the smallest gap is at most b0 = Sigma/W, at every time, for every orbit with E < 0.
# ---------------------------------------------------------------------------------------------


@theorem
def the_smallest_gap_is_at_most_b0():
    """U = W + T >= W and U g <= Sigma give g <= b0 = Sigma/W.  No gate, no floor, no history:
    only E = -W < 0 and the definition of U."""
    g = unknown("gmin", above=0)
    W = unknown("W", above=0)
    U = unknown("U", above=0)
    T = unknown("T", above=0)
    Sig = unknown("Sigma", above=0)
    b0 = unknown("b0", above=0)
    with given(U == W + T, T >= 0, U * g <= Sig, b0 * W == Sig, W > 0):
        return show(g * W <= Sig) and show(g <= b0)


# ---------------------------------------------------------------------------------------------
# 2.  One consistent radius: the three readings of R.
# ---------------------------------------------------------------------------------------------


@theorem
def reading_C_is_a_mass_multiple_of_reading_A():
    """M (x_k - c_G) = mu (x_k - c_ij) as vectors, so R_C = (mu/M) R_A exactly.  This closes the
    Reading-C residual of B1: the total-barycentre radius is the pair-centre radius times mu/M."""
    mi = unknown("m_i", above=0)
    mj = unknown("m_j", above=0)
    mk = unknown("m_k", above=0)
    xi = unknown("x_i")
    xj = unknown("x_j")
    xk = unknown("x_k")
    with given(mi > 0, mj > 0, mk > 0):
        c_ij = (mi * xi + mj * xj) / (mi + mj)
        c_G = (mi * xi + mj * xj + mk * xk) / (mi + mj + mk)
        return show((mi + mj + mk) * (xk - c_G) == (mi + mj) * (xk - c_ij))


@theorem
def the_far_gaps_are_reading_A_plus_a_pair_vector():
    """x_k - x_i = (x_k - c_ij) + (m_j/mu)(x_j - x_i) and
    x_k - x_j = (x_k - c_ij) - (m_i/mu)(x_j - x_i).  With |x_j - x_i| = r and
    m_i/mu, m_j/mu in (0,1) the reverse triangle inequality (a listed join) gives
    |d_i - R_A| <= r, so R_A - r <= d_i, d_j <= R_A + r."""
    mi = unknown("m_i", above=0)
    mj = unknown("m_j", above=0)
    xi = unknown("x_i")
    xj = unknown("x_j")
    xk = unknown("x_k")
    with given(mi > 0, mj > 0):
        c_ij = (mi * xi + mj * xj) / (mi + mj)
        a = show(xk - xi == (xk - c_ij) + (mj / (mi + mj)) * (xj - xi))
        b = show(xk - xj == (xk - c_ij) - (mi / (mi + mj)) * (xj - xi))
    return a and b


@theorem
def the_radius_sandwich_from_the_reverse_triangle():
    """R_B = max(r, d_i, d_j) and R_A <= max(d_i, d_j) and d_i, d_j <= R_A + r give
    R_A <= R_B <= R_A + r.  This is the norm join (J-norm) in scalar form: the reverse
    triangle inequality on the two vector identities above is taken as `given`."""
    RA = unknown("R_A", above=0)
    di = unknown("d_i", above=0)
    dj = unknown("d_j", above=0)
    r = unknown("r", above=0)
    RB = unknown("R_B", above=0)
    with given(max(r, di, dj) == RB, max(di, dj) >= RA, di <= RA + r, dj <= RA + r):
        return show(RA <= RB) and show(RA + r >= RB)


@theorem
def reading_C_is_bounded_by_reading_A():
    """R_C M = mu R_A with M >= mu > 0 and R_A >= 0 give R_C <= R_A and
    R_A = (M/mu) R_C <= (M/mu) R_A.  So a bound stated in Reading A transfers to
    Reading C with the mass factor M/mu <= M/(M - m_max)."""
    RC = unknown("R_C", above=0)
    RA = unknown("R_A", above=0)
    mu = unknown("mu", above=0)
    Mt = unknown("M", above=0)
    with given(RC * Mt == mu * RA, Mt >= mu, mu > 0):
        return show(RC <= RA) and show((Mt / mu) * RC >= RA)


# ---------------------------------------------------------------------------------------------
# 3.  The two widths: the note-107 gate width b = B/(W - A/d) against b0 = Sigma/W.
# ---------------------------------------------------------------------------------------------


@theorem
def gate_width_below_b0_when_the_floor_exceeds_b0():
    """Sigma = A + B, W d > A and d >= Sigma/W give b = B/(W - A/d) <= Sigma/W = b0.  So a hit
    floor at least b0 makes the gate no wider than b0: the section 6 b0 already covers the gate."""
    A = unknown("A", above=0)
    Bg = unknown("B", above=0)
    Sig = unknown("Sigma", above=0)
    W = unknown("W", above=0)
    d = unknown("d", above=0)
    with given(
        A > 0,
        Bg > 0,
        Sig == A + Bg,
        W * d > A,
        d >= Sig / W,
        W > 0,
        example=[A == 1, Bg == 1, Sig == 2, W == 1, d == 3],
    ):
        gate = Bg / (W - A / d)
        return show(gate <= Sig / W)


@theorem
def b0_below_gate_width_when_the_floor_is_below_b0():
    """Converse: Sigma = A + B, W d > A and d <= Sigma/W give b >= b0.  So b <= b0 holds exactly
    when d >= b0.  The two widths differ by a data-and-mass factor and are ordered by the single
    comparison d vs b0: using b0 in the pinch loses no mass factor, it only fixes the section at
    6 b (with b from the same mass constants) when d < b0."""
    A = unknown("A", above=0)
    Bg = unknown("B", above=0)
    Sig = unknown("Sigma", above=0)
    W = unknown("W", above=0)
    d = unknown("d", above=0)
    with given(
        A > 0,
        Bg > 0,
        Sig == A + Bg,
        W * d > A,
        d <= Sig / W,
        W > 0,
        example=[A == 1, Bg == 1, Sig == 2, W == 1, d == 2],
    ):
        gate = Bg / (W - A / d)
        return show(gate >= Sig / W)


# ---------------------------------------------------------------------------------------------
# 4.  The strict-pair section S1 = 8 b0 (the no-kink step of B3/K3).
# ---------------------------------------------------------------------------------------------


@theorem
def beyond_the_section_the_pair_is_strict():
    """R >= S1 = 8 P/e and r = g <= P/e give r <= R/8, R - r >= 7R/8 > r.  So the nearest pair is
    strict there, hence locally constant (a listed continuity join), and a turn beyond S1 is a
    smooth local maximum of one fixed pair's radius.  No gate, no switch history enters."""
    R = unknown("R", above=0)
    r = unknown("r", above=0)
    g = unknown("g", above=0)
    P = unknown("P", above=0)
    e = unknown("e", above=0)
    S1 = unknown("S1", above=0)
    with given(8 * P / e == S1, R >= S1, g <= P / e, r == g, e > 0, P > 0):
        a = show(r <= R / 8)
        b = show(R - r >= 7 * R / 8)
        c = show(R - r > r)
    return a and b and c


# ---------------------------------------------------------------------------------------------
# 5.  The turn pinch: the scalar RR'' identity, the upper bound, the sharp 104/441, the 2/21.
# ---------------------------------------------------------------------------------------------


@theorem
def the_rr_double_prime_identity():
    """R^2 = Q.Q gives R R' = Q.Q' and R'^2 + R R'' = |Q'|^2 + Q.Q''.  This is the scalar
    rearrangement the Jacobi radial equation gives (a listed model input); at a turn
    R' = 0, R'' <= 0 it reads |Q'|^2 <= -Q.Q''."""
    R = unknown("R", above=0)
    Q = unknown("Q")
    Qp = unknown("Qp")
    Qpp = unknown("Qpp")
    Rp = unknown("Rp")
    Rpp = unknown("Rpp")
    with given(2 * R * Rp == 2 * Q * Qp, Rp * Rp + R * Rpp == Qp * Qp + Q * Qpp):
        return show(R * Rpp == Qp * Qp + Q * Qpp - Rp * Rp)


@theorem
def the_turn_bound_on_the_outer_kinetic_energy():
    """At a turn R' = 0, R'' <= 0 give |Q'|^2 <= -Q.Q''; with the model bound
    -Q.Q'' <= M R/(R - b0)^2 and nu M = B_k, the outer kinetic energy T_out = (nu/2)|Q'|^2
    is at most B_k R/(2 (R - b0)^2).  Division-free form (multiply by 2 (R - b0)^2 > 0)."""
    Qp2 = unknown("Qp2", above=0)
    mQQ = unknown("mQQ", above=0)  # -Q.Q''
    R = unknown("R", above=0)
    b0 = unknown("b0", above=0)
    M = unknown("M", above=0)
    nu = unknown("nu", above=0)
    B = unknown("B_k", above=0)
    Tout = unknown("T_out", above=0)
    dd = (R - b0) ** 2
    with given(
        Qp2 <= mQQ,
        mQQ * dd <= M * R,
        Tout == (nu / 2) * Qp2,
        nu * M == B,
        nu > 0,
        dd > 0,
        example=[
            Qp2 == exact("1/10"),
            mQQ == exact("1/10"),
            R == 10,
            b0 == 1,
            M == 1,
            nu == 1,
            B == 1,
            Tout == exact("1/20"),
        ],
    ):
        return show(2 * Tout * dd <= B * R)


@theorem
def the_energy_split_and_the_upper_turn_bound():
    """E = E_pair + T_out - Phi (the Jacobi split, a listed model input), so u_P = Phi - T_out.
    T_out >= 0 and Phi <= B_k/(R - r) give u_P <= B_k/(R - r).  This is the upper half of the
    pinch, and it is a state function."""
    B = unknown("B_k", above=0)
    R = unknown("R", above=0)
    wr = unknown("R_minus_r", above=0)
    pot = unknown("Phi", above=0)
    Tout = unknown("T_out", above=0)
    u = unknown("u_P")
    with given(u == pot - Tout, Tout >= 0, pot <= B / wr, wr > 0, R > 0):
        return show(u <= B / wr)


@theorem
def the_upper_turn_bound_uses_b0_for_r():
    """u_P <= B_k/(R - r) and r <= b0 < R give u_P <= B_k/(R - b0): the upper half of the pinch in
    the form the lemma states, with the energy width b0 in place of the gap r."""
    B = unknown("B_k", above=0)
    R = unknown("R", above=0)
    r = unknown("r", above=0)
    b = unknown("b0", above=0)
    wr = unknown("R_minus_r", above=0)
    u = unknown("u_P")
    with given(wr > 0, wr == R - r, r <= b, b < R, R - b > 0, u <= B / wr):
        return show(u <= B / (R - b))


@theorem
def the_turn_margin_lower_bound():
    """At a far turn (8 r <= R): Phi >= B_k/(R + r) >= 8 B_k/(9 R) and
    T_out <= B_k R/(2 (R - r)^2) <= 32 B_k/(49 R) (both model inputs, listed), so
    u_P = Phi - T_out >= 104 B_k/(441 R)."""
    B = unknown("B_k", above=0)
    R = unknown("R", above=0)
    r = unknown("r", above=0)
    wr = unknown("R_minus_r", above=0)
    pot = unknown("Phi", above=0)
    Tout = unknown("T_out", above=0)
    u = unknown("u_P")
    with given(
        8 * r <= R,
        r < R,
        wr == R - r,
        pot >= B / (R + r),
        Tout <= B * R / (2 * wr**2),
        u == pot - Tout,
        R > 0,
        B > 0,
        example=[
            B == 2,
            R == 9,
            r == 1,
            wr == 8,
            pot == 1,
            Tout == exact("1/10"),
            u == exact("9/10"),
        ],
    ):
        a1 = show(B / (R + r) >= 8 * B / (9 * R))
        a2 = show(B * R / (2 * wr**2) <= 32 * B / (49 * R))
        a3 = show(u >= 104 * B / (441 * R))
    return a1 and a2 and a3


@theorem
def the_margin_relaxes_to_two_over_twentyone():
    """For R >= 6 b0: Phi - T_out >= B_k/(R + b0) - B_k R/(2 (R - b0)^2) >= (2/21) B_k/R > 0.
    This is the constant the lemma states, weaker than the 104/441 of the S1 section."""
    R = unknown("R", above=0)
    b = unknown("b0", above=0)
    c = unknown("B_k", above=0)
    with given(b > 0, c > 0, 6 * b <= R):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_two_margin_constants_agree():
    """104/441 = 8/9 - 32/49 and 104/441 >= 2/21.  The sharp S1-section constant is above the
    relaxed 6 b0 constant; both are the same pinch at two sections."""
    return show(8 / 9 - 32 / 49 == 104 / 441) and show(104 / 441 >= 2 / 21)


# ---------------------------------------------------------------------------------------------
# 6.  The limit: u_P R -> c_k along turns with R -> infinity.
# ---------------------------------------------------------------------------------------------


@theorem
def u_times_R_tends_to_c():
    """For R >= 2 b0: c_k - (c_k b0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b0/R.  Both edges
    tend to c_k, so u_P R -> c_k along turns with R -> infinity.  Lam depends only on the masses,
    W and |L| (B2, step 5); no gate, no switch history."""
    u = unknown("u_P")
    R = unknown("R")
    b = unknown("b0")
    c = unknown("c_k")
    Phi = unknown("Phi")
    K = unknown("K")
    Lam = unknown("Lam")
    nu = unknown("nu")
    with given(
        b > 0,
        c > 0,
        nu > 0,
        2 * b <= R,
        K >= 0,
        u == Phi - K,
        Phi * (R + b) >= c,
        Phi * (R - b) <= c,
        K * (2 * nu * R**2) <= Lam**2,
        example=[R == 10, b == 1, c == 11, Phi == 1, K == 0, u == 1, nu == 1, Lam == 0],
    ):
        low = show(u * R >= c - (c * b + Lam**2 / (2 * nu)) / R)
        high = show(u * R <= c + 2 * c * b / R)
    return low and high


@theorem
def the_sandwich_shrinks_to_c():
    """From the two-sided bound, for any eps > 0 and R >= max(D/eps, E/eps) the value u_P R is
    within eps of c_k.  This is the limit, as a statement about an explicit threshold in R."""
    u = unknown("u_P")
    R = unknown("R", above=0)
    c = unknown("c_k", above=0)
    D = unknown("D", above=0)
    E = unknown("E", above=0)
    eps = unknown("eps", above=0)
    with given(
        c > 0,
        D >= 0,
        E >= 0,
        eps > 0,
        R > 0,
        u * R >= c - D / R,
        u * R <= c + E / R,
        eps >= D / R,
        eps >= E / R,
    ):
        return show(u * R >= c - eps) and show(u * R <= c + eps)


# ---------------------------------------------------------------------------------------------
# 7.  Theorem F: the explicit clearances, the window, and the composition.
# ---------------------------------------------------------------------------------------------


@theorem
def the_two_clearances_follow_from_d_and_theta():
    """d1 = (1 - theta/2) d and d_adm = (1 - theta) d; for 0 < theta <= 1 and d > 0,
    0 <= d_adm <= d1 <= d.  The clearance is a fixed rational multiple of the floor d."""
    th = unknown("theta", above=0)
    d = unknown("d", above=0)
    with given(th <= 1, th > 0, d > 0):
        return (
            show((1 - th) * d <= (1 - th / 2) * d)
            and show((1 - th / 2) * d <= d)
            and show((1 - th) * d >= 0)
        )


@theorem
def the_spin_window_constants_are_explicit():
    """G_theta = theta^2 d^2 eps_min > 0, gamma* = G_theta/2, j*^2 = gamma*/2 = G_theta/4: the
    spin step, the spin margin and the floor of the phase walk in Theorem F."""
    th = unknown("theta", above=0)
    d = unknown("d", above=0)
    emin = unknown("eps_min", above=0)
    with given(th > 0, d > 0, emin > 0):
        G = th**2 * d**2 * emin
        return show(G / 4 == (G / 2) / 2) and show(G > 0)


@theorem
def the_phase_length_bounds_sum_to_T_spin():
    """The four phases of the walk have lengths at most rho0^2/j* (P1), h_max/beta (P2),
    rho0 sqrt(2/beta) (P3), rho0^2/j* (P4); their sum is T_spin = 2 rho0^2/j* + h_max/beta
    + rho0 sqrt(2/beta).  T* = max(T_ax, T_spin) with T_ax explicit (md section 5)."""
    rho = unknown("rho0", above=0)
    js = unknown("j_star", above=0)
    hmax = unknown("h_max", above=0)
    beta = unknown("beta", above=0)
    tp = rho**2 / js
    Tspin = tp + hmax / beta + rho * sqrt(2 / beta) + tp
    return show(Tspin == 2 * rho**2 / js + hmax / beta + rho * sqrt(2 / beta))


@theorem
def the_window_floor_gives_the_clearance():
    """If every gap is >= d on the window [t_L, t_L + T*] and theta <= 1, then every gap is
    >= d_adm = (1 - theta) d there; by Theorem F the state is admitted at S with clearance
    d_adm (the S1 test), so (S1 excursion theorem) every gap is >= d_adm for the excursion."""
    floor = unknown("window_floor", above=0)
    th = unknown("theta", above=0)
    d = unknown("d", above=0)
    with given(floor >= d, d > 0, th <= 1):
        return show((1 - th) * d <= floor)


@theorem
def the_four_phase_walk_reaches_d1_within_T_spin():
    """J7.  Hand argument (md sections 9 and 10; c5-s2tail-B3 section 6.4): with P_0(d1) >= gamma*
    and every gap >= d (NH), J = r r' has at most one zero, at r > b_t, from + to -; on
    [d1, b_t] the radius is monotone at rate >= j*/rho0; beyond b_t the virial rate is <= -beta.
    So the walk visits P1..P4 in order, each of bounded length, and ends at r = d1 < d,
    contradicting (NH).  Not mechanised: no chemlean construct models a rate that switches sign
    when the radius crosses the moving level b_t."""
    return sorry(
        "hand: the four-phase walk of J = r r' (md section 10): J vanishes only where r > b_t; "
        "J' <= -beta there, so J crosses zero at most once, from + to -; r - b_t crosses zero "
        "only outward while J > 0 and only inward while J < 0; the four phases have lengths "
        "rho0^2/j*, h_max/beta, rho0 sqrt(2/beta), rho0^2/j*; the walk ends at r = d1 < d"
    )


# ---------------------------------------------------------------------------------------------
# 8.  The ledger: every admission condition is data, launch-state, or the window floor.
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Condition:
    """One condition of next-launch admission, and which kind it is."""

    key: str
    kind: str


CONDITIONS = (
    Condition("E < 0", "DATA"),
    Condition("gaps >= d at the launch instant", "LAUNCH"),
    Condition("r12 <= 2 b0, pair identity", "B1"),
    Condition("R = S >= S*, R' >= 0", "LAUNCH"),
    Condition("eps_bar < 0", "B1"),
    Condition("axis row, strict case", "LAUNCH"),
    Condition("axis row, Case I and boundary", "FLOOR"),
    Condition("spin slack", "FLOOR"),
    Condition("STAY: a turn exists", "LAUNCH"),
    Condition("STAY: margin u_n >= e at the turn", "B2"),
    Condition("floor on the compact phase before the launch", "FLOOR"),
)

KINDS = {"DATA", "LAUNCH", "B1", "B2", "FLOOR"}


@theorem
def every_admission_condition_is_data_launch_state_or_the_window_floor():
    """The table of md section 9.  No row names a switch time, a gate, or a carried margin.
    The rows needing more than the launch state need one thing: the gap floor on one bounded
    window, the compact phase together with [t_L, t_L + T*].  This is the interface B3 asks for."""
    keys = [c.key for c in CONDITIONS]
    floor = [c for c in CONDITIONS if c.kind == "FLOOR"]
    return (
        len(set(keys)) == len(keys)
        and all(c.kind in KINDS for c in CONDITIONS)
        and len(floor) == 3
        and not any("switch" in c.key or "gate" in c.key for c in CONDITIONS)
    )


# ---------------------------------------------------------------------------------------------
# 9.  The pinch is a state function: its inputs are the turn state and the data only.
# ---------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class PinchInput:
    """One input the pinch (section 5) uses, and whether it is data or a turn quantity."""

    name: str
    kind: str


PINCH = (
    PinchInput("R at the turn", "TURN"),
    PinchInput("b0 = Sigma/W", "DATA"),
    PinchInput("c_k = m_k (m_i + m_j)", "DATA"),
    PinchInput("Phi at the turn", "TURN"),
    PinchInput("T_out at the turn", "TURN"),
    PinchInput("R' = 0, R'' <= 0", "TURN"),
)


@theorem
def the_pinch_uses_only_the_turn_state_and_the_data():
    """Every input of the pinch is the data or the state at one turn; none is a gate width, a
    switch time, or a switch count.  So at every pair change the margin is computed afresh from
    that turn's state (the point the strategy needs)."""
    return (
        all(p.kind in {"TURN", "DATA"} for p in PINCH)
        and len(PINCH) == 6
        and sum(1 for p in PINCH if p.kind == "TURN") == 4
        and not any("gate" in p.name or "switch" in p.name for p in PINCH)
    )


# ---------------------------------------------------------------------------------------------
# 10.  The core assembled: the pinch and the reduction, one statement.
# ---------------------------------------------------------------------------------------------


@theorem
def the_turn_margin_core():
    """The whole core, in one place.

    (i)  B1: gmin <= b0 at every time (the_smallest_gap_is_at_most_b0).
    (ii) One radius (reading_C_is_a_mass_multiple_of_reading_A, the_far_gaps_are_reading_A_plus_
         a_pair_vector, the_radius_sandwich_from_the_reverse_triangle,
         reading_C_is_bounded_by_reading_A) and the two-width comparison
         (gate_width_below_b0_when_the_floor_exceeds_b0, b0_below_gate_width_when_the_floor_is_
         below_b0).
    (iii) At every turn with R >= S1 = 8 b0, for any innermost pair, no gate and no switch
         history: (2/21) c_k/R <= u_P <= c_k/(R - b0), sharply 104 B_k/(441 R), and
         u_P R -> c_k as R -> infinity (the_turn_margin_lower_bound, the_margin_relaxes_to_two_
         over_twentyone, the_energy_split_and_the_upper_turn_bound, u_times_R_tends_to_c).
    (iv) Theorem F: the window floor gives admission at clearance d_adm (the_two_clearances_
         follow_from_d_and_theta, the_window_floor_gives_the_clearance).

    Conditional on ONE named hand step, the phase walk J7
    (the_four_phase_walk_reaches_d1_within_T_spin), and on the model inputs taken as `given`
    (the Jacobi splits, the RR'' identity and the turn bound, the reverse triangle inequality,
    the strict-pair continuity)."""
    return (
        the_smallest_gap_is_at_most_b0()
        and reading_C_is_a_mass_multiple_of_reading_A()
        and the_far_gaps_are_reading_A_plus_a_pair_vector()
        and the_radius_sandwich_from_the_reverse_triangle()
        and reading_C_is_bounded_by_reading_A()
        and gate_width_below_b0_when_the_floor_exceeds_b0()
        and b0_below_gate_width_when_the_floor_is_below_b0()
        and beyond_the_section_the_pair_is_strict()
        and the_rr_double_prime_identity()
        and the_turn_bound_on_the_outer_kinetic_energy()
        and the_energy_split_and_the_upper_turn_bound()
        and the_upper_turn_bound_uses_b0_for_r()
        and the_turn_margin_lower_bound()
        and the_margin_relaxes_to_two_over_twentyone()
        and the_two_margin_constants_agree()
        and u_times_R_tends_to_c()
        and the_sandwich_shrinks_to_c()
        and the_two_clearances_follow_from_d_and_theta()
        and the_spin_window_constants_are_explicit()
        and the_phase_length_bounds_sum_to_T_spin()
        and the_window_floor_gives_the_clearance()
        and the_four_phase_walk_reaches_d1_within_T_spin()
        and every_admission_condition_is_data_launch_state_or_the_window_floor()
        and the_pinch_uses_only_the_turn_state_and_the_data()
    )


# Prints nothing; this is a proof program, checked above.
@main
def report():
    print("b4-s2-tail-turn-margin-core: B1 gap bound, the turn pinch, and Theorem F's window")
