from chemlean import *

# Lemma b4-r-return-all-time-encounter-floor.  See
# b4-r-return-all-time-encounter-floor.md.
#
# Joins by reading (chemlean has no vectors; these are standard identities):
#  J1. Lagrange identity |q x u|^2 + (q.u)^2 = r^2 |u|^2, so ell^2 <= r^2 |u|^2.
#  J2. Jacobi split of the energy, pair {i,j} with third body k:
#         E = mu eps + (1/2) mu3 |Y'|^2 - m_k m_i/r_ik - m_k m_j/r_jk,
#      mu = m_i m_j/(m_i+m_j), mu3 = m_k(m_i+m_j)/M, Y = x_k - X_pair,
#      eps = |u|^2/2 - (m_i+m_j)/r  (specific pair energy), u = q' = relative velocity.
#  J3. The pair's relative acceleration is q'' = -(m_i+m_j) q/r^3 + U_pert, and
#      |U_pert| <= 16 a/R^3 (note 41 section 1, read).
#  J4. The tide bound |s'| <= 16 a^2/R^3 and the integral bound of note 41 (2).
#
# Every theorem below is exact rational arithmetic. The identities are proved by
# hand in the .md; the program checks samples and the algebra of the steps.

# ---------- Part A. The spin cap, and the one-directional reduction ----------
r = unknown("r", "m", above=0)
kappa = unknown("kappa", "m^3 s^-2", above=0)
u2 = unknown("u2", "m^2 s^-2", above=0)  # |u|^2
ell2 = unknown("ell2", "m^4 s^-2", above=0)  # |ell|^2 (specific)
C = unknown("C", "m^3 s^-2", above=0)  # cap constant: |u|^2 <= C/r
sigma2 = unknown("sigma2", "m^4 s^-2", above=0)


@theorem
def cap_and_lagrange_give_the_gap_floor():
    """|u|^2 <= C/r and ell^2 <= r^2 |u|^2 give ell^2 <= C r, i.e. r >= ell^2/C."""
    with given(u2 <= C / r, ell2 <= r**2 * u2):
        step = r * (C / r - u2) >= 0
        return show(ell2 <= C * r, using=[step])


@theorem
def a_spin_floor_floors_the_gap():
    """ell^2 >= sigma^2 and ell^2 <= C r give r >= sigma^2 / C."""
    with given(ell2 >= sigma2, ell2 <= C * r):
        step = C * r - ell2 >= 0
        return show(r >= sigma2 / C, using=[step])


@theorem
def eps_le_zero_cap_uses_only_the_pair_constant():
    """eps <= 0 gives |u|^2 <= 2 kappa/r, hence ell^2 <= 2 kappa r (sharper C)."""
    with given(u2 / 2 - kappa / r <= 0, ell2 <= r**2 * u2):
        step = r * (2 * kappa - u2 * r) >= 0  # r>0 times (2 kappa - u2 r) >= 0
        return show(2 * kappa * r >= ell2, using=[step])


# The strict claim at eps = 0 is false: parabolic at pericentre gives equality.
@theorem
def equality_at_eps_zero_and_radial():
    """eps = 0 and q.u = 0 (parabolic pericentre) attain r = ell^2/(2 kappa) exactly."""
    u2_par = 2 * kappa / r
    ell2_par = r**2 * u2_par
    return (u2_par / 2 - kappa / r == 0) and (2 * kappa * r == ell2_par)


# ---------- Part B. An exact witness: gap floor, bounded, zero spin, eps > 0 ----------
@theorem
def witness_energy():
    """Masses (1,1,1); x1=(-1,0), x2=(1,0), x3=(4,0); v1=(1,1/10), v2=(-1,1/10), v3=(0,-1/5)."""
    ke = (exact("1") + exact("1/100") + exact("1") + exact("1/100") + exact("1/25")) / 2
    pe = exact("1/2") + exact("1/5") + exact("1/3")
    return ke - pe == exact("-1/300")


@theorem
def witness_has_every_pointwise_property_and_zero_spin():
    """E<0, gmin>=d, R<=S1, nearest pair {1,2} with ell=0, and eps=1>0 at the state."""
    E = exact("-1/300")
    r12, r13, r23 = exact("2"), exact("5"), exact("3")
    gmin = min(r12, r13, r23)
    # pair {1,2}: q = x1-x2 = (-2,0), u = v1-v2 = (2,0); ell = qx u_y - qy u_x = 0
    ell = (-2) * 0 - 0 * 2
    d, S1 = exact("1/2"), exact("10")
    R = exact("4")  # |x3 - (x1+x2)/2|
    eps = (2**2) / 2 - (1 + 1) / r12  # |u|^2/2 - kappa/r, kappa = m1+m2 = 2
    return (E < 0) and (gmin >= d) and (R <= S1) and (ell == 0) and (eps == 1) and (eps > 0)


@theorem
def witness_jacobi_identity_holds():
    """The Jacobi split E = mu eps + (1/2) mu3 |Y'|^2 - m_k m_i/r_ik - m_k m_j/r_jk."""
    mu = exact("1/2")  # m1 m2/(m1+m2)
    eps = exact("1")
    mu3 = exact("2/3")  # m3(m1+m2)/M
    Yp2 = exact("9/100")  # |Vp3 - (Vp1+Vp2)/2|^2
    inter = exact("1/5") + exact("1/3")
    return mu * eps + mu3 * Yp2 / 2 - inter == exact("-1/300")


# ---------- Part C. eps' = u . U_pert : the central part cancels ----------
kap = unknown("kappa", "m^3 s^-2", above=0)
rr = unknown("r", "m", above=0)
rp = unknown("rprime", "m s^-1")
uq = unknown("u_dot_q", "m^2 s^-1")
central = unknown("central", "m^2 s^-3")  # u . (-kappa q/r^3)
potrate = unknown("potrate", "m^2 s^-3")  # d(-kappa/r)/dt


@theorem
def the_central_force_does_not_change_the_pair_energy():
    """u.q = r r' and central = -kappa (u.q)/r^3 give central + potrate = 0."""
    with given(uq == rr * rp, central == -kap * uq / rr**3, potrate == kap * rp / rr**2):
        return show(central == -potrate)


# ---------- Part D. The finite-stretch sum, which need not converge ----------
@theorem
def finite_stretch_bound_is_not_summable_in_general():
    """sum_{n=1..N} n^{-1} is the divergence model; each dyadic block adds >= 1/2."""
    block = sum(exact("1") / k for k in range(5, 11))  # k = 5..10
    return block >= exact("1/2")


# ---------- The open core ----------
@theorem
def all_time_spin_floor_on_the_compact_tail():
    """For an exact start confined with R<=S1, |s(t)| >= sigma_0 > 0 for all t >= t0."""
    return sorry(
        "the all-time spin floor on an M0 compact tail; equivalently the all-time "
        "gap floor NB(d,S1) or a global invariant, is the c5/M1 hard core and is not proved"
    )


@main
def show_it():
    print("b4-r-return-all-time-encounter-floor checked")
