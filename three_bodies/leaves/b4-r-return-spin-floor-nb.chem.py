from chemlean import *

# Lemma b4-r-return-spin-floor-nb.  See b4-r-return-spin-floor-nb.md.
#
# Nodes R / M0 of LEAF_B.md.  Residual r-return-r11 (NB(d, S1) on the compact tail,
# equivalently the all-time spin floor spin_floor_for_all_time).
#
# This program checks the EXACT algebra of this leaf's new step (the localisation of
# near-radial passages to large R, Theorem L) and of the cited state-level threshold,
# at explicit rational data; the two genuinely open steps are named sorry at the end.
#
# chemlean has no vectors; the following identities are standard and proved by hand in
# the .md, not checked here:
#
#  J1. Jacobi angular-momentum split:  L = mu_in * s + mu_out * h,  where
#        q = x_i - x_j, u = q', s = q x u (pair specific spin, a scalar in the plane),
#        X = (m_i x_i + m_j x_j)/(m_i+m_j), Y = x_k - X, V = Y', h = Y x V,
#        mu_in = m_i m_j/(m_i+m_j), mu_out = m_k (m_i+m_j)/M, M = m_1+m_2+m_3.
#  J2. Jacobi kinetic split:  T = (1/2) mu_in |u|^2 + (1/2) mu_out |V|^2 =: T_in + K_out.
#  J3. Energy:  T = E + U,  U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk > 0.
#     On the compact tail (all gaps >= d, R <= S1, E = -W < 0): K_out <= T < U <= mu_s/d,
#     with mu_s = m_1 m_2 + m_1 m_3 + m_2 m_3.
#  J4. Lagrange identity in the plane:  h^2 <= |Y|^2 |V|^2 = R^2 |V|^2.
#  J5. Reverse triangle inequality:  |mu_in s| = |L - mu_out h| >= |L| - mu_out |h|.
#  J-red. The reduction "spin floor => gap floor" (Theorem 1 / 1' of this leaf; proved in
#     the sibling b4-r-return-all-time-encounter-floor and cited).
#
# Every number below is an exact Fraction.  No float literal appears.

# =====================================================================================
# Part A.  Exact datum D1: a zero-spin state of the compact region, E < 0, and the
#          new localisation bound R >= S1 (ell - mu_in sigma) / Hc holds there.
# =====================================================================================
# masses (1, 1, 1); pair {1, 2}; third body 3.
#   x1 = (-3, -4/3), x2 = (3, -4/3), x3 = (0, 8/3)              (centre of mass at 0)
#   v1 = v2 = (1/5, 0), v3 = (-2/5, 0)                            (total momentum 0)
# gaps: r12 = 6, r13 = r23 = 5; R = 4; d = 1; S1 = 4.
x1 = (exact("-3"), exact("-4/3"))
x2 = (exact("3"), exact("-4/3"))
x3 = (exact("0"), exact("8/3"))
v1 = (exact("1/5"), exact("0"))
v2 = (exact("1/5"), exact("0"))
v3 = (exact("-2/5"), exact("0"))

m1 = exact("1")
m2 = exact("1")
m3 = exact("1")
M = m1 + m2 + m3
mu_in = m1 * m2 / (m1 + m2)
mu_out = m3 * (m1 + m2) / M
mu_s = m1 * m2 + m1 * m3 + m2 * m3

d = exact("1")
S1 = exact("4")


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def norm2(a):
    return a[0] * a[0] + a[1] * a[1]


@theorem
def datum_d1_has_centre_of_mass_at_rest_and_gaps_at_least_d():
    """m1 x1 + m2 x2 + m3 x3 = 0; total momentum 0; r12 = 6 >= d, r13 = r23 = 5 >= d."""
    com = (m1 * x1[0] + m2 * x2[0] + m3 * x3[0], m1 * x1[1] + m2 * x2[1] + m3 * x3[1])
    mom = (m1 * v1[0] + m2 * v2[0] + m3 * v3[0], m1 * v1[1] + m2 * v2[1] + m3 * v3[1])
    r12_2, r13_2, r23_2 = norm2(sub(x1, x2)), norm2(sub(x1, x3)), norm2(sub(x2, x3))
    return com == (0, 0) and mom == (0, 0) and r12_2 == 36 and r13_2 == 25 and r23_2 == 25


@theorem
def datum_d1_jacobi_split_holds():
    """L = mu_in * s + mu_out * h exactly at D1 (join J1)."""
    L = m1 * cross(x1, v1) + m2 * cross(x2, v2) + m3 * cross(x3, v3)
    q = sub(x1, x2)
    u = sub(v1, v2)
    s = cross(q, u)
    X = ((m1 * x1[0] + m2 * x2[0]) / (m1 + m2), (m1 * x1[1] + m2 * x2[1]) / (m1 + m2))
    Y = sub(x3, X)
    Vc = sub(v3, ((m1 * v1[0] + m2 * v2[0]) / (m1 + m2), (m1 * v1[1] + m2 * v2[1]) / (m1 + m2)))
    h = cross(Y, Vc)
    return exact("8/5") == L and s == 0 and h == exact("12/5") and mu_in * s + mu_out * h == L


@theorem
def datum_d1_has_zero_pair_spin_and_negative_energy():
    """s = 0 (near-radial passage), T < U, so E < 0; R = S1."""
    q = sub(x1, x2)
    u = sub(v1, v2)
    s = cross(q, u)
    X = ((m1 * x1[0] + m2 * x2[0]) / (m1 + m2), (m1 * x1[1] + m2 * x2[1]) / (m1 + m2))
    Y = sub(x3, X)
    Vc = sub(v3, ((m1 * v1[0] + m2 * v2[0]) / (m1 + m2), (m1 * v1[1] + m2 * v2[1]) / (m1 + m2)))
    K_out = mu_out * norm2(Vc) / 2
    T = norm2(u) * mu_in / 2 + K_out
    U = m1 * m2 / 6 + m1 * m3 / 5 + m2 * m3 / 5
    R2 = norm2(Y)
    return s == 0 and T < U and R2 == 16 and K_out <= mu_s / d


@theorem
def datum_d1_obeys_the_outer_cap():
    """(mu_out |h|)^2 <= Hc^2 = 2 S1^2 mu_out mu_s / d at D1 (join J4)."""
    X = ((m1 * x1[0] + m2 * x2[0]) / (m1 + m2), (m1 * x1[1] + m2 * x2[1]) / (m1 + m2))
    Y = sub(x3, X)
    Vc = sub(v3, ((m1 * v1[0] + m2 * v2[0]) / (m1 + m2), (m1 * v1[1] + m2 * v2[1]) / (m1 + m2)))
    h = cross(Y, Vc)
    Hc2 = 2 * S1 * S1 * mu_out * mu_s / d
    return (mu_out * h) ** 2 <= Hc2 and Hc2 == 64


@theorem
def datum_d1_obeys_the_localisation_bound():
    """R >= S1 (ell - mu_in sigma) / Hc at D1 with sigma = 0 (Theorem L).

    Hc = S1 sqrt(2 mu_out mu_s / d), so Hc^2 = 64, Hc = 8; R = 4, S1 ell / Hc = 4 (8/5)/8 = 4/5.
    """
    L = m1 * cross(x1, v1) + m2 * cross(x2, v2) + m3 * cross(x3, v3)
    ell = L
    Hc2 = 2 * S1 * S1 * mu_out * mu_s / d
    # (ell - mu_in sigma) <= R Hc / S1, squared:  ell^2 <= R^2 Hc^2 / S1^2  (ell >= 0).
    lhs = (ell - 0) ** 2 * S1 * S1
    rhs = 16 * Hc2
    return lhs <= rhs and ell == exact("8/5") and Hc2 == 64


# =====================================================================================
# Part B.  The reading of the lemma: its hypotheses are its conclusions (Proposition 1).
# =====================================================================================
@theorem
def the_reading_is_a_restatement():
    """Finite model of Proposition 1: the hypothesis set and the conclusion set coincide.

    'NOHIT(d)' is the set {t : gap(t) >= d}; the first conjunct of NB is the same set.
    'no final departure' is {t >= t0 : R(t) <= S1}; the second conjunct is the same set.
    So the implication is the identity; this model checks only that, not the general claim.
    """
    times = [0, 1, 2, 3]
    gaps = {0: 7, 1: 3, 2: 5, 3: 2}
    radius = {0: 9, 1: 4, 2: 6, 3: 1}
    dd = 2
    S1 = 4
    t0 = 1
    no_hit = {t for t in times if gaps[t] >= dd}
    first_conjunct = {t for t in times if gaps[t] >= dd}
    no_departure = {t for t in times if t >= t0 and radius[t] <= S1}
    second_conjunct = {t for t in times if t >= t0 and radius[t] <= S1}
    return no_hit == first_conjunct and no_departure == second_conjunct


# =====================================================================================
# Part C.  The state-level threshold Hc, and the floor above it (cited; re-checked).
# =====================================================================================
mu_out_u = unknown("mu_out", "kg", above=0)
mu_in_u = unknown("mu_in", "kg", above=0)
mu_s_u = unknown("mu_s", "kg^2", above=0)
d_u = unknown("d", "m", above=0)
S1_u = unknown("S1", "m", above=0)
ell_u = unknown("ell", "kg m^2 s^-1", above=0)
Hc_u = unknown("Hc", "kg m^2 s^-1", above=0)
mh_u = unknown("mh", "kg m^2 s^-1", above=0)  # mu_out |h|
s_u = unknown("s", "m^2 s^-1", above=0)  # |pair spin|
sigma_u = unknown("sigma", "m^2 s^-1", above=0)  # a bound on |pair spin|
R_u = unknown("R", "m", above=0)
W_u = unknown("W", "kg m s^-1", above=0)  # mu_out |V| = sqrt(2 mu_out K_out)


@theorem
def the_localisation_bound_general():
    """Theorem L: (ell - mu_in sigma) <= mu_out|h| <= R W and W S1 <= Hc give
    R Hc >= S1 (ell - mu_in sigma).

    W = sqrt(2 mu_out K_out) and the cap K_out <= mu_s/d give W S1 <= Hc.  With
    ell - mu_in |s| <= mu_out |h| (join J5) this localises every state with |s| <= sigma
    to R >= S1 (ell - mu_in sigma) / Hc.
    """
    with given(ell_u - mu_in_u * sigma_u <= mh_u, mh_u <= R_u * W_u, W_u * S1_u <= Hc_u):
        step = R_u * Hc_u - S1_u * (ell_u - mu_in_u * sigma_u) >= 0
        return show(S1_u * (ell_u - mu_in_u * sigma_u) <= R_u * Hc_u, using=[step])


@theorem
def a_large_total_angular_momentum_floors_the_pair_spin():
    """If ell > Hc then |s| >= (ell - Hc)/mu_in > 0 (joins J5 + cap).

    The cap mu_out |h| <= Hc is the sibling b4-m1-margin-c7 theorem (Theorem 1 there,
    cited); here it is a hypothesis, and only the chain J5 + cap is checked.
    """
    with given(mu_in_u * s_u >= ell_u - mh_u, mh_u <= Hc_u):
        step = mu_in_u * s_u - (ell_u - Hc_u) >= 0
        return show(mu_in_u * s_u >= ell_u - Hc_u, using=[step])


@theorem
def a_zero_spin_state_lies_below_the_threshold():
    """At s = 0, L = mu_out h, so ell = mu_out |h| <= Hc: the complement is ell <= Hc."""
    with given(ell_u <= mh_u, mh_u <= Hc_u):
        step = Hc_u - ell_u >= 0
        return show(ell_u <= Hc_u, using=[step])


# =====================================================================================
# Part D.  The reduction "spin floor => gap floor" (Theorem 1 / 1', cited; re-checked).
# =====================================================================================
r_u = unknown("r", "m", above=0)
C_u = unknown("C", "m^3 s^-2", above=0)
sig2_u = unknown("sig2", "m^4 s^-2", above=0)
ell2_u = unknown("ell2", "m^4 s^-2", above=0)


@theorem
def cap_and_lagrange_give_the_gap_floor():
    """ell^2 <= C r and ell^2 >= sigma^2 give r >= sigma^2 / C (the reduction)."""
    with given(ell2_u <= C_u * r_u, ell2_u >= sig2_u):
        step = C_u * r_u - ell2_u >= 0
        return show(r_u >= sig2_u / C_u, using=[step])


@theorem
def the_reduction_at_exact_data():
    """C = 2 (m_i m_j + 2 kappa_3) / mu; sigma = 3/2, C = 2 give r >= 9/8."""
    sigma = exact("3/2")
    C = exact("2")
    return sigma**2 / C == exact("9/8")


# =====================================================================================
# Part E.  The known failure state W1 lies in the complement (ell <= Hc): the threshold
#          is a proved ceiling of the state-level failure set; whether the ceiling is
#          attained is open (sibling b4-m1-margin-c7 §4).
# =====================================================================================
@theorem
def the_known_failure_state_lies_in_the_complement():
    """W1 (masses (1,1,2), zero pair spin, |L| = 15/16): Hc^2 = 10, ell^2 = 225/256 < 10.

    At W1 a genuine zero-spin state of the compact region exists (the sibling
    b4-m2-transfers-b5-spin-floor, read), so no state-level bound floors |s| on the
    complement ell <= Hc: the state-level method is complete there.
    """
    mu_out_w = exact("1")
    mu_s_w = exact("5")
    S1_w = exact("1")
    d_w = exact("1")
    Hc2 = 2 * S1_w * S1_w * mu_out_w * mu_s_w / d_w
    ell2 = exact("15/16") ** 2
    return Hc2 == 10 and ell2 == exact("225/256") and ell2 < Hc2


# =====================================================================================
# The open steps, by name.
# =====================================================================================
@theorem
def the_all_time_spin_floor_on_the_compact_tail():
    """For an exact start confined with R <= S1, |s_P(t)| >= sigma_0 > 0 for all t >= t0."""
    return sorry(
        "the all-time spin floor of the nearest pair on an M0 compact tail; equivalently "
        "the gap floor NB(d, S1); the c5/M1 hard core, not proved"
    )


@theorem
def the_isolated_pair_robustness_estimate_at_large_R():
    """The new residual R1 of Theorem L': a near-radial passage at large R plunges or escapes.

    There are explicit R_star < infinity and sigma_1 > 0 such that a state with |s_P| <= sigma_1,
    gaps >= d, and R >= R_star reaches a gap < d in finite forward or backward time.  The
    isolated-pair radial criterion is the R = infinity, sigma_1 = 0 case; R1 is the robustness
    bridge across the singular approach r -> 0, and it is what would give the floor in the
    sub-complement ell >= c_0 Hc with c_0 S1 >= R_star.
    """
    return sorry(
        "R1: an isolated-pair radial criterion stable under the O(a/R^3) tide at large R "
        "(explicit R_star and sigma_1); it would give the floor in the sub-complement "
        "ell >= c_0 Hc with c_0 S1 >= R_star, and is the missing step of Theorem L'"
    )


@main
def show_it():
    print("b4-r-return-spin-floor-nb checked")
