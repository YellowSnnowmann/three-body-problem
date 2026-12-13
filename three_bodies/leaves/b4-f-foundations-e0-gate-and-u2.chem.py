"""Leaf b4-f-foundations-e0-gate-and-u2: the E=0 gate with an EXACT clearance criterion, the
small-spin transfer, the collinear unstable branch, and the transverse Hessian index (P1).

See b4-f-foundations-e0-gate-and-u2.md.  This program checks the algebra the .md actually uses.
The dynamical and calculus steps are hand joins, named at the end and in the .md.  Nothing here is
a float.

Sections:
  A. E=0 gate: the crossing test at r=d (Part A of f3-never-near), the negative ceiling, and the
     EXACT clearance criterion: the limiting spin c_inf^2 decides, against the threshold
     Theta(d) = 2 g d + 2 h_inf d^2, both as a sufficient and as a sharp necessary condition.
     (c_inf^2 > Theta(d) gives clearance; c_inf^2 < Theta(d) rules it out; the equality boundary
     is tangential and left open.)
  B. U2 small-spin transfer: the radial restoring floor, the tidal constant, the spin margin, the
     time to pass d, the worked example, and the refutation of U2c.
  C. Unstable branch: the collinear slice (v' = w^2/2, the Jensen step, the saddle, equal masses)
     and P1, the transverse Hessian index of the Euler point on the shape sphere.

Residuals kept as named sorries: the hand joins J1..J6 of the gate; the limiting spin c_inf of a
given orbit (the input to the exact criterion); U2b (reaching the transfer state); the planar
lambda-lemma exit P2 and the higher-Euler exclusion P3; and the pair-energy limit at the collinear
binary collision.  U2c is REFUTED here, not left open, and P1 is closed here (Lemma C1).
"""

from chemlean import *

# ---------------------------------------------------------------- A. E = 0 gate

d = unknown("d", above=0)
g = unknown("g", above=0)
h = unknown("h")
q = unknown("q")
c2 = unknown("c2", above=0)
p2 = unknown("p2", above=0)
rp2 = unknown("rp2", above=0)


@theorem
def the_energy_identity_at_distance_d():
    """From J4 at r = d — the polar split |x'|^2 = r'^2 + c^2/r^2 together with
    h = |x'|^2/2 - g/r, assumed here as the given h = r'^2/2 + c^2/(2 d^2) - g/d — clear the
    denominators:
        c^2 + d^2 r'^2 = 2 h d^2 + 2 g d,
    the cleared form the crossing test uses.  J4 itself is a hand join (the polar split is not
    derived here); this theorem only rearranges its r = d instance.  Identity, no sign used."""
    with given(h == rp2 / 2 + c2 / (2 * d**2) - g / d):
        return show(c2 + d**2 * rp2 == 2 * h * d**2 + 2 * g * d)


@theorem
def a_crossing_at_d_forces_the_test_to_fail():
    """Part A of f3-never-near, restated exactly.  Suppose at some time r = d, r'^2 >= 0, the spin
    satisfies c^2 >= p^2, and the pair energy h <= q.  Then p^2 <= 2 q d^2 + 2 g d.

    Hence a state with c >= p >= 0, h <= q and p^2 > 2 q d^2 + 2 g d can never reach r = d from
    above: the test forbids the crossing.  Only d^2 > 0 multiplies h <= q; no sign of q is used."""
    with given(
        c2 + d**2 * rp2 == 2 * h * d**2 + 2 * g * d,
        c2 >= p2,
        h <= q,
    ):
        rp = d**2 * rp2 >= 0
        low = c2 + d**2 * rp2 - 2 * g * d >= p2 - 2 * g * d
        return show(p2 <= 2 * q * d**2 + 2 * g * d, using=[rp, low])


@theorem
def a_negative_ceiling_makes_the_distance_test_cheap():
    """For the E=0 gate q < 0: 2 q d^2 + 2 g d <= g^2 / (-2 q) for every d, because
    (g + 2 q d)^2 >= 0.  So p^2 > g^2/(-2 q) passes the test for every d at once."""
    with given(q < 0):
        sq = (g + 2 * q * d) ** 2 >= 0
        ident = show(
            (-2 * q) * (g**2 / (-2 * q) - (2 * q * d**2 + 2 * g * d)) == (g + 2 * q * d) ** 2
        )
        return show(2 * q * d**2 + 2 * g * d <= g**2 / (-2 * q), using=[sq, ident])


# --- The sharp (exact) criterion: the spin at a pericentre is monotone in its radius.

big_a = unknown("big_a", above=0)  # big_a = g/(-h) = 2 a (the pair's diameter); h < 0


@theorem
def a_pericentre_above_d_forces_the_sharp_spin_bound():
    """At a radial minimum of a bound pair: c^2 = 2 q (g + h q), h < 0.  With A = g/(-h) = 2a > 0,
    the periastron q satisfies q <= a and q + d <= A whenever d <= q.  Then

        c^2 = 2 q (g + h q) >= 2 d (g + h d) = Theta(d),

    because 2 q (g + h q) - 2 d (g + h d) = 2 (q - d)(g + h (q + d)) and q - d >= 0,
    g + h (q + d) = (-h)(A - (q + d)) >= 0.  This is the SHARP necessity: passing to the late
    pericentre gives c_inf^2 >= Theta(d), not merely the earlier weak c_inf^2 >= g d."""
    with given(h < 0, big_a > 0, big_a * (-h) == g, d <= q, q + d <= big_a):
        gap = big_a - (q + d) >= 0
        nh = -h > 0
        bracket = g + h * (q + d) >= 0
        qd = q - d >= 0
        ident = 2 * q * (g + h * q) - 2 * d * (g + h * d) == 2 * (q - d) * (g + h * (q + d))
        return show(2 * q * (g + h * q) >= 2 * d * (g + h * d), using=[gap, nh, bracket, qd, ident])


@theorem
def the_threshold_is_below_twice_g_d():
    """With h_inf < 0 the exact threshold Theta(d) = 2 g d + 2 h_inf d^2 is strictly below 2 g d.
    So the sufficient spin is below the naive 2 g d, and the sharp necessary bound is above the
    earlier g d: the criterion is exact (both bounds are Theta(d)), not 'within a factor 2'."""
    hinf = unknown("hinf")  # h_inf < 0
    with given(hinf < 0, d > 0):
        return show(2 * g * d + 2 * hinf * d**2 < 2 * g * d)


@theorem
def sharp_gate_example():
    """An exact rational instance of the exact criterion: g = 1, d = 1/10, h_inf = -1/2,
    c_inf = 1/2.  Then c_inf^2 = 1/4 > Theta(d) = 2 g d + 2 h_inf d^2 = 1/5 - 1/100 = 19/100,
    so the pair clears d.  And Theta(d) = 19/100 > g d = 1/10, so the sharp necessary bound is
    strictly stronger than the earlier c_inf^2 >= g d."""
    gv, dv, hi, ci = exact("1"), exact("1/10"), exact("-1/2"), exact("1/2")
    threshold = 2 * gv * dv + 2 * hi * dv**2
    return (
        ci**2 > threshold
        and threshold == exact("19/100")
        and threshold > gv * dv
        and exact("1/10") == gv * dv
    )


# ---------------------------------------------------------------- B. U2 small-spin transfer

mu = unknown("mu", above=0)  # g = M = m_i + m_j of the pair
eps = unknown("eps", above=0)  # 0 < eps <= 1
R = unknown("R", above=0)
rmax = unknown("rmax", above=0)
c2u = unknown("c2u", above=0)  # the pair spin squared on the window
eta0 = mu * d * eps / (2 * rmax**3)


@theorem
def radial_restoring_floor():
    """c^2 <= mu d (1 - eps/2), d <= R <= rmax: (mu R - c^2) / R^3 >= eta0.  (Step 6 of U2.)"""
    with given(c2u <= mu * d * (1 - eps / 2), d <= R, rmax >= R, eps <= 1):
        a = mu * R - c2u >= mu * d * eps / 2
        b = (mu * d * eps / 2) * (rmax**3 - R**3) >= 0
        return show(mu * R - c2u >= eta0 * R**3, using=[a, b])


mk = unknown("mk", above=0)
L = unknown("L", above=0)
phi = 128 * mk * rmax / L**3


@theorem
def tidal_constant_below_half_restoring():
    """phi = 128 mk rmax / L^3 <= eta0/2 once L^3 >= 512 mk rmax^4/(mu d eps).  Condition (b)."""
    with given(512 * mk * rmax**4 / (mu * d * eps) <= L**3):
        return show(phi <= eta0 / 2)


u = unknown("u", above=0)
delta = unknown("delta", above=0)


@theorem
def spin_stays_below_threshold():
    """u^2 <= 1 - eps, delta <= eps/5, eps <= 1, u <= 1: (u + delta)^2 <= 1 - eps/2.
    (Step 2 of U2: the spin drift keeps c^2 <= mu d (1 - eps/2).)"""
    with given(u**2 <= 1 - eps, delta <= eps / 5, eps <= 1, u <= 1):
        a = 2 * u * delta <= 2 * eps / 5
        b = delta**2 <= eps**2 / 25
        c = eps**2 / 25 <= eps / 10
        return show((u + delta) ** 2 <= 1 - eps / 2, using=[a, b, c])


eta = unknown("eta", above=0)
sgap = unknown("sgap", above=0)


@theorem
def time_to_pass_d():
    """sgap^2 = 2 rmax/eta: rmax - eta sgap^2/2 = 0.  Step 7: the pair reaches d within tau."""
    with given(sgap**2 == 2 * rmax / eta):
        return show(rmax - eta * sgap**2 / 2 == 0)


@theorem
def worked_example_bounds():
    """The exact example of the source leaf.  m_i = m_j = m_k = 1, G = 1, mu = 2, h0 = 4, rmax = 1,
    d = 1/10, eps = 1/2, spin c0^2 = 1/10, leaver at L = 2400.  tau <= 289; (a)-(e) hold."""
    muv, dv, ev, rm, mkv, h0 = (
        exact("2"),
        exact("1/10"),
        exact("1/2"),
        exact("1"),
        exact("1"),
        exact("4"),
    )
    eta_v = muv * dv * ev / (4 * rm**3)
    V0 = exact("7")
    S = exact("9")
    tau = V0 / eta_v + S
    Lv = exact("2400")
    phi_v = 128 * mkv * rm / Lv**3
    Vk = exact("4")
    ok_a = Lv >= 4 * rm
    ok_b = Lv**3 >= 512 * mkv * rm**4 / (muv * dv * ev)
    ok_c = (rm * phi_v * tau) ** 2 < ev**2 * muv * dv / 25
    ok_d = V0 * phi_v * tau < h0 / 2
    ok_e = Vk * tau < Lv / 2
    ok_vk = 3 * (exact("3") + 8 / Lv) <= Vk**2
    ok_c0 = exact("1/10") <= muv * dv * (1 - ev)
    return tau == exact("289") and ok_a and ok_b and ok_c and ok_d and ok_e and ok_vk and ok_c0


@theorem
def u2c_small_total_angular_momentum_does_not_give_a_small_pair_spin():
    """REFUTATION of U2c.  In the plane the total angular momentum is L_tot = mu_r c_0 + mu_k c_k
    (scalars), with mu_r = m_i m_j/M, mu_k = m_k M/(M+m_k).  Take masses 1,1,1: M = 2,
    mu_r = 1/2, mu_k = 2/3.  Then c_0 = 4, c_k = -3 give
        L_tot = (1/2)(4) + (2/3)(-3) = 2 - 2 = 0,
    yet the pair spin c_0 = 4 is large.  So small L_tot does NOT bound c_0 from above: the transfer
    must take c_0 small as a hypothesis.  (The same holds for any c_0 with c_k = -(3/4) c_0.)"""
    mur, muk = exact("1/2"), exact("2/3")
    c0, ck = exact("4"), exact("-3")
    return mur * c0 + muk * ck == 0 and c0 == exact("4") and ck == -3 * c0 / 4


# ---------------------------------------------------------------- C. Unstable branch (collinear)

v = unknown("v", above=0)
w = unknown("w")
Ut = unknown("Ut")


@theorem
def speed_is_monotone():
    """With U~ = v^2/2 + w^2/2, v' = v^2/2 + w^2 - U~ = w^2/2 >= 0.  (The Lyapunov step (M).)"""
    with given(Ut == v**2 / 2 + w**2 / 2):
        vprime = v**2 / 2 + w**2 - Ut
        return show(vprime == w**2 / 2, using=[])


m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)
a_pos = unknown("a_pos", above=0)
b_pos = unknown("b_pos", above=0)


@theorem
def jensen_two_terms():
    """(m2/a + m3/b)(m2 a + m3 b) - (m2 + m3)^2 = m2 m3 (a - b)^2/(a b) >= 0.  (Lemma 6.1.)"""
    gap = (m2 / a_pos + m3 / b_pos) * (m2 * a_pos + m3 * b_pos) - (m2 + m3) ** 2
    return show(gap == m2 * m3 * (a_pos - b_pos) ** 2 / (a_pos * b_pos), using=[]) and show(
        m2 * m3 * (a_pos - b_pos) ** 2 / (a_pos * b_pos) >= 0, using=[]
    )


psaddle = unknown("psaddle", above=0)
ksaddle = unknown("ksaddle", above=0)


@theorem
def euler_point_is_a_saddle_in_the_shape_plane():
    """lam^2 + (v*/2) lam - k = 0 with p = v*/2 > 0, k = U~'' > 0: discriminant p^2 + 4k > 0 and
    product of roots -k < 0, so one positive and one negative root.  (Lemma C2.)"""
    return show(psaddle**2 + 4 * ksaddle > 0, using=[]) and show(-ksaddle < 0, using=[])


@theorem
def equal_mass_end_value_below_euler_value():
    """Masses 1,1,1.  Euler (-1,0,1): U~ = (5/2) sqrt 2, so U~^2 = 25/2.
    Pair 23 collision: U~_b = 2 sqrt(2/3), so U~_b^2 = 8/3 < 25/2.  (Lemma C11, exact.)"""
    ustar2 = exact("5/2") ** 2 * 2
    ub2 = exact("4") * exact("2/3")
    return ustar2 == exact("25/2") and ub2 == exact("8/3") and ub2 < ustar2


# --- P1: the transverse Hessian index of the Euler point on the shape sphere (closed here).

# Collinear order 1,2,3, r12 = a, r23 = b, r13 = a + b.  Re-derived from r2-g7-f3-U1 and re-checked.
pa, pb = unknown("pa", above=0), unknown("pb", above=0)
pm1, pm2, pm3 = (unknown(n, above=0) for n in ("pm1", "pm2", "pm3"))
pc = pa + pb
pM = pm1 + pm2 + pm3

pA = (pm1 + pm2) / pa**3 - pm3 * (1 / pb**2 - 1 / pc**2) / pa
pB = (pm2 + pm3) / pb**3 - pm1 * (1 / pa**2 - 1 / pc**2) / pb

pw12, pw13, pw23 = pm1 * pm2 / pa**3, pm1 * pm3 / pc**3, pm2 * pm3 / pb**3
pN = [
    [(pw12 + pw13) / pm1, -pw12 / pm1, -pw13 / pm1],
    [-pw12 / pm2, (pw12 + pw23) / pm2, -pw23 / pm2],
    [-pw13 / pm3, -pw23 / pm3, (pw13 + pw23) / pm3],
]
pD = pM * (pw12 * pw13 + pw12 * pw23 + pw13 * pw23) / (pm1 * pm2 * pm3)


def pminor(i, j):
    return pN[i][i] * pN[j][j] - pN[i][j] * pN[j][i]


@theorem
def second_symmetric_function_is_the_tree_product():
    """e2(N) = pD for the weighted Laplacian N = M^-1 L (matrix-tree form)."""
    return show(pminor(0, 1) + pminor(0, 2) + pminor(1, 2) == pD)


pnum = (
    pa**8 * pm2 * pm3
    + pa**8 * pm3**2
    + 4 * pa**7 * pb * pm2 * pm3
    + 4 * pa**7 * pb * pm3**2
    + 6 * pa**6 * pb**2 * pm2 * pm3
    + 6 * pa**6 * pb**2 * pm3**2
    - 5 * pa**5 * pb**3 * pm1 * pm3
    + 3 * pa**5 * pb**3 * pm2 * pm3
    + 3 * pa**5 * pb**3 * pm3**2
    - 11 * pa**4 * pb**4 * pm1 * pm3
    + 3 * pa**3 * pb**5 * pm1**2
    + 3 * pa**3 * pb**5 * pm1 * pm2
    - 5 * pa**3 * pb**5 * pm1 * pm3
    + 6 * pa**2 * pb**6 * pm1**2
    + 6 * pa**2 * pb**6 * pm1 * pm2
    + 4 * pa * pb**7 * pm1**2
    + 4 * pa * pb**7 * pm1 * pm2
    + pb**8 * pm1**2
    + pb**8 * pm1 * pm2
)
_psq = [
    (pm3 * pa**4 - pm1 * pb**4) ** 2,
    6 * (pm3 * pa**3 * pb - pm1 * pa * pb**3) ** 2,
    pa * pb * (2 * pm3 * pa**3 - exact("5/4") * pm1 * pa * pb**2) ** 2,
    pa * pb * (2 * pm1 * pb**3 - exact("5/4") * pm3 * pa**2 * pb) ** 2,
]
_prest = (
    pa**8 * pm2 * pm3
    + 4 * pa**7 * pb * pm2 * pm3
    + 6 * pa**6 * pb**2 * pm2 * pm3
    + 3 * pa**5 * pb**3 * pm2 * pm3
    + (3 - exact("25/16")) * pa**5 * pb**3 * pm3**2
    + 3 * pa**4 * pb**4 * pm1 * pm3
    + (3 - exact("25/16")) * pa**3 * pb**5 * pm1**2
    + 3 * pa**3 * pb**5 * pm1 * pm2
    + 6 * pa**2 * pb**6 * pm1 * pm2
    + 4 * pa * pb**7 * pm1 * pm2
    + pb**8 * pm1 * pm2
)


@theorem
def gap_is_the_polynomial():
    """D - A B = num / (a^5 b^5 (a + b)^4), identically (A, B the Euler-gap forms)."""
    return show((pD - pA * pB) * pa**5 * pb**5 * pc**4 == pnum)


@theorem
def the_numerator_is_positive():
    """num = four squares + terms with positive coefficients: num > 0 for positive a, b, m_i."""
    return show(pnum == _psq[0] + _psq[1] + _psq[2] + _psq[3] + _prest, using=[]) and show(
        _prest > 0, using=[]
    )


@theorem
def p1_transverse_hessian_is_negative_on_the_shape_sphere():
    """P1, the transverse Hessian index of the Euler point on the shape sphere.

    At a collinear CC: lam = A = B > 0 and lam mu3 = D > A B = lam^2, so mu3 > lam > 0 (the third
    eigenvalue of N = M^-1 L).  On the shape sphere {I=1}/SO(2) with the mass metric the Hessian of
    U~ at the Euler point is diagonal, longitudinal eigenvalue (2 mu3 + lam)|y3|^2 > 0,
    transverse eigenvalue (lam - mu3)|y3|^2 < 0.  So the Euler point is a saddle of U~: Morse index
    one.  This closes P1 (the congruence "positive along the collinear circle, negative across")."""
    lam, mu3 = unknown("lam", above=0), unknown("mu3", above=0)
    Av, Bv, Dv, y2 = unknown("Av"), unknown("Bv"), unknown("Dv"), unknown("y2", above=0)
    with given(lam == Av, lam == Bv, lam * mu3 == Dv, Dv > Av * Bv):
        return (
            show(lam < mu3, using=[lam**2 < lam * mu3])
            and show((lam - mu3) * y2 < 0)
            and show((2 * mu3 + lam) * y2 > 0)
        )


# --- Equal masses, exact P1 numbers.
pr = unknown("pr", above=0)


@theorem
def equal_mass_transverse_value():
    """Equal masses, I = 1: lam = 5 sqrt2/2, mu3 = 6 sqrt2; longitudinal 29 sqrt2/2,
    transverse -7 sqrt2/2 < 0.  (Reproduces r2-g7-f3-U1 section 6.)"""
    with given(pr > 0):
        lam, mu3 = 5 * (2 * pr) / 4, 3 * (2 * pr)
        return (
            show(lam == 5 * pr / 2)
            and show(mu3 == 6 * pr)
            and show(2 * mu3 + lam == 29 * pr / 2)
            and show(lam - mu3 == -7 * pr / 2)
            and show(lam - mu3 < 0)
        )


# ---------------------------------------------------------------- Named residuals and joins


@theorem
def the_energy_split_and_the_rates_are_joined_by_reading():
    """J1..J6 of the gate leaf, as named hand joins: the Jacobi energy split
    E = mu h + mu3 V^2/2 + U, U >= -m3 M/L, V >= R', the polar split, the tidal bound and the
    three rates, and the bootstrap by continuity that closes the two inequalities.  Read/proved
    by hand in the .md; no program checks."""
    return sorry(
        "J1..J6: Jacobi split, e_i >= R - L, V >= R', polar split, tidal bound and rates, "
        "bootstrap by continuity (hand, in the .md)"
    )


@theorem
def the_limiting_spin_of_the_arithmetic_orbit_is_not_derived():
    """OPEN (the r34 core).  The exact criterion is c_inf^2 vs Theta(d) = 2 g d + 2 h_inf d^2; both
    directions are proved in the .md and their algebra is checked above.  What is not derived is the
    value (or a positive lower bound) of c_inf for a particular rational start.  E=0, h<=q<0 and
    r<=rho do not bound the spin from below; c_inf=0 is not excluded by the energy.  This is a fact
    about the orbit's spin, and CORE-c5 records that over the reals no state-only floor exists."""
    return sorry(
        "the limiting spin c_inf (equivalently c_inf^2 >/< Theta(d)) for the orbit at hand"
    )


@theorem
def u2b_the_state_with_a_bound_pair_and_a_far_leaver_is_not_produced():
    """OPEN (U2b).  The transfer takes as hypothesis a bound pair with a far leaver at time t1.
    That a nearby non-stable E=0 orbit reaches such a state is the departure statement (U2
    proper), not shown here."""
    return sorry(
        "U2b: a nearby non-stable E=0 orbit reaches a bound pair with a far leaver and small spin"
    )


@theorem
def the_planar_exit_p2_and_the_higher_euler_exclusion_p3_are_open():
    """OPEN (P2, P3).  P1 is closed above (the Euler point is a saddle of U~ on the shape sphere).
    P2 is the lambda-lemma exit: every planar E=0 orbit near the Euler state but off W^s comes
    within d.  P3 is the exclusion of the two higher Euler central configurations as limit shapes
    (the speed/energy argument excludes only the strictly lower-U~ Lagrange point).  Neither is
    proved here.  Corollary D (no open clearance near Euler) uses only the collinear collision
    orbit and continuity, so it does not need them."""
    return sorry(
        "P2 (planar lambda-lemma exit) and P3 (exclusion of higher Euler central configurations)"
    )


@theorem
def the_pair_energy_limit_at_binary_collision_is_hand():
    """HAND.  At the collinear binary collision h_23(t) -> (U_b - v_c^2/2)/r_c.  Jacobi
    decomposition and w sin(alpha) -> 0, proved by hand in the .md (Section C).  Not encoded."""
    return sorry("pair energy limit at the collinear binary collision (hand, in the .md)")


# Prints:
#
#     E=0 gate: exact criterion c_inf^2 vs Theta(d) = 2 g d + 2 h_inf d^2;
#     U2 constants; U2c refuted; collinear saddle; P1 transverse Hessian negative.
#
@main
def show_it():
    print(
        "E=0 gate: exact criterion c_inf^2 vs Theta(d) = 2 g d + 2 h_inf d^2; "
        "U2 constants; U2c refuted; collinear saddle; P1 transverse Hessian negative"
    )
