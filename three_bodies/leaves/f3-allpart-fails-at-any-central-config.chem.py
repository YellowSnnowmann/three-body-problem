from chemlean import *

# Lemma f3-allpart-fails-at-any-central-config.  See the .md of the same name.
#
# JOINS BY READING (no program here checks them):
#  J1. A central configuration (CP) with homothetic motion: x_i = c + (rho/rho0)(y_i - c) solves the
#      motion, because a_i(y) = -L0 (y_i - c) with L0 > 0, and a_i scales as rho^-2. Read.
#  J2. Euler's homogeneity step: sum m_i (y_i - c).a_i(y) = -U(y) gives L0 * M = U(y) when
#      sum m_i |y_i - c|^2 = M. Read.
#  J3. The triangle inequality for the vector a_i - a_j (three vectors, norms summed). Read.
#  J4. That `all_part` tests exactly the inequality written in `all_part_pair_test` below (for_ever_parting
#      lines 92 to 117, quoted in the .md). Read.
#  J5. Interval/float soundness is not used. No float appears here.
# Sources: none needed. Marchal and Saari (1976) and Saari and Hulkower (1981) are NOT read and NOT used.
# The Euler quintic is NOT needed: the proof is the same for every central configuration.

G = unknown("G", above=0)
R = unknown("R", above=0)  # the pair distance r_k
S = unknown("S")  # r_k', the pair speed
A2 = unknown("A2")  # r_k''
K = unknown("K", above=0)  # K = G * Lambda_k, so that r'' = -K / r^2


@theorem
def zero_energy_and_pull_give_w2r_equals_half_r2_times_minus_r2prime():
    """r'' r^2 = -K and r'^2 r = 2 K (energy 0, one-dimensional Kepler). Then (r'/2)^2 r = -(1/2) r^2 r''."""
    with given(A2 * R**2 == -K, S**2 * R == 2 * K, example=[R == 2, K == 1, S == 1, A2 == -1 / 4]):
        return show((S / 2) ** 2 * R == -A2 * R**2 / 2)


@theorem
def energy_zero_gives_rho_prime_squared_rho_equals_2_L0():
    """E = M rho'^2/2 - U0/rho with U0 = L0 M (J2). E = 0 gives rho'^2 rho = 2 L0."""
    M = unknown("M", above=0)
    rho = unknown("rho", above=0)
    rp = unknown("rp")
    L0 = unknown("L0", above=0)
    with given(M * rp**2 / 2 - L0 * M / rho == 0):
        return show(rp**2 * rho == 2 * L0)


@theorem
def pair_distance_follows_the_same_law():
    """r = c rho, r' = c rho', r'' = c rho'' = -c L0/rho^2. Then r'' r^2 = -c^3 L0 and r'^2 r = 2 c^3 L0."""
    c = unknown("c", above=0)
    rho = unknown("rho", above=0)
    rp = unknown("rp")
    L0 = unknown("L0", above=0)
    with given(rp**2 * rho == 2 * L0):
        r = c * rho
        s = c * rp
        a = -c * L0 / rho**2
        return show(a * r**2 == -(c**3) * L0) and show(s**2 * r == 2 * c**3 * L0)


@theorem
def all_part_pair_test_is_the_same_as_w2r_above_G_times_loss():
    """w - G[(mi+mj)/(w r) + ml/(w' r') + ml/(w'' r'')] > 0, times w r > 0, is w^2 r > G[(mi+mj) + ml (w r)/(w' r') + ml (w r)/(w'' r'')]."""
    w, r = unknown("w", above=0), unknown("r", above=0)
    mij, ml = unknown("mij", above=0), unknown("ml", above=0)
    p, q = unknown("p", above=0), unknown("q", above=0)  # p = w' r', q = w'' r''
    lhs = w - G * (mij / (w * r) + ml / p + ml / q)
    rhs = w**2 * r - G * (mij + ml * w * r / p + ml * w * r / q)
    return show(lhs * (w * r) == rhs)


@theorem
def with_homothetic_scaling_the_ratios_are_ratios_of_squared_distances():
    """w_k r_k / (w_a r_a) = c_k^2 / c_a^2 = r_k^2 / r_a^2, since w r = c^2 rho rho' / 2."""
    ck, ca = unknown("ck", above=0), unknown("ca", above=0)
    rho, rp = unknown("rho", above=0), unknown("rp", above=0)
    wk, ra = ck * rp / 2, ca * rho
    wa = ca * rp / 2
    rk = ck * rho
    return show(wk * rk / (wa * ra) == (rk / ra) ** 2)


@theorem
def a_pull_below_the_sum_of_its_parts_fails_the_test_by_a_factor_two():
    """If w^2 r = -(1/2) r^2 r'' and G A >= r^2 (-r'') with A > 0, then w^2 r <= G A / 2 < G A."""
    w2r = unknown("w2r")
    A = unknown("A", above=0)
    pull = unknown("pull")  # pull = -r'' >= 0
    with given(w2r == R**2 * pull / 2, G * A >= R**2 * pull):
        return show(w2r <= G * A / 2) and show(w2r < G * A)


# --- An exact central configuration, for any masses: bodies at -1, 0, 1, masses m, mu, m. ---
# Body at 1 feels G (mu + m/4) toward the middle: a_i = -kappa (x_i - 0), kappa = G (mu + m/4).
# Zero energy: s'^2 s = 2 kappa, so w_k^2 r_k = d_k^3 kappa / 2 for a pair at scale distance d_k.

m, mu = unknown("m", above=0), unknown("mu", above=0)
kappa = mu + m / 4


@theorem
def euler_symmetric_the_outer_pair_has_ratio_exactly_one_half():
    """Pair (1,3): d = 2, third body mu in the middle, the other pairs have d = 1. LHS = 4 kappa."""
    lhs = 2**3 * kappa / 2
    rhs = (m + m) + mu * (2**2 / 1**2 + 2**2 / 1**2)
    return show(lhs == rhs / 2) and show(lhs < rhs)


@theorem
def euler_symmetric_an_inner_pair_fails_strictly():
    """Pair (1,2): d = 1, third body m at the end, other pairs d = 2 (to body 3) and d = 1 (mid to body 3)."""
    lhs = 1**3 * kappa / 2
    rhs = (m + mu) + m * (1**2 / 2**2 + 1**2 / 1**2)
    return show(lhs < rhs / 2)


@theorem
def euler_symmetric_two_inner_pairs_are_alike_and_all_three_fail():
    """Same as above by symmetry; the whole test needs all three, and none holds. No mass choice helps."""
    lhs_in = kappa / 2
    rhs_in = (m + mu) + m * (1 / 4 + 1)
    lhs_out = 4 * kappa
    rhs_out = 2 * m + 8 * mu
    return show(lhs_in < rhs_in) and show(lhs_out < rhs_out)
