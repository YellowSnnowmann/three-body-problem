"""Checks for r3-k6-herman-theorem-hypothesis-lambda-mu (see the markdown beside it).

Joins by reading or by hand, which no program here checks:
  T  Herman, Asterisque 144, VII 4.5-4.9, 9.3-9.4, 10.6 (statement), 11.3 with its proof (pp. 176-181), 11.9-11.11,
     13.1, and V 6.6: read from the OCR text layer of the numdam scan, not from page images. The formulas fed to
     herman_chain are those of r2-g4-herman-second-source (its joins P, R, M, G, H, read from page images there).
  U  Unique ergodicity of a circle homeomorphism with irrational rotation number (Poincare), uniform convergence of
     Birkhoff averages of a continuous function (Oxtoby), Denjoy. Textbook, quoted, not read here.
  S  The Taylor step s' = s B + R with |R| <= K s^2 near an invariant C^2 graph. Hand step in the markdown.
  E  phi = 0 gives an exact integrable map with the intersection property (Stokes, Herman 4.7). Quoted.
  W  Bessel: the Fourier coefficients of an L^2 function tend to 0. Textbook, quoted. Named sorry below.
  FP The a posteriori step: at a fixed point psi of Herman's map Phi, Phi(psi) = psi is the unique solution of (7)
     for the data of psi itself, so the 10.6 bound with the lambda(psi) = 1 constant (15) applies to psi. Hand
     step in the markdown, section 6; it rests on T.
What the programs below check: the algebra the hand proofs use, and the exact-arithmetic value of the constant
C2 of the a posteriori bound.
Sorries: the threshold half of A.2 (Herman's Schauder map with lambda = 1 on all of K_x: not shown by anyone),
the integral step of the phi = 0 example (join U), and Bessel (join W).
"""

from chemlean import *

second_source = use("r2-g4-herman-second-source")


@theorem
def two_minus_t_times_t_is_at_most_one():
    """Log(t (2 - t)) <= 0: the pointwise step behind 'lambda < 1 for every non invariant f in the case phi = 0'.
    t = Df in (0, 2). t (2 - t) = 1 - (t - 1)^2 <= 1, with equality only at t = 1."""
    t = unknown("t", above=0)
    with given(t < 2):
        return t * (2 - t) <= 1


@theorem
def two_minus_t_times_t_is_below_one_off_one():
    u = unknown("u")  # u = t - 1, so t (2 - t) = (1 + u) (1 - u)
    if u > 0:
        return (1 + u) * (1 - u) < 1
    if u < 0:
        return (1 + u) * (1 - u) < 1
    return True  # u = 0: t = 1, equality, which is the case 'f is a rotation'


@theorem
def weight_identity_for_n_equal_3():
    """With L_k = Log B(f^k theta), S_j = L_0 + ... + L_(j-1), Log w = (S_0 + S_1 + S_2) / 3, we get
    Log w(f theta) - Log w(theta) + L_0 = S_3 / 3. So B w(f theta) / w(theta) = exp(S_3 / 3). General N: the markdown."""
    l0, l1, l2 = unknown("L0"), unknown("L1"), unknown("L2")
    logw_theta = (0 + l0 + (l0 + l1)) / 3
    logw_ftheta = (0 + l1 + (l1 + l2)) / 3
    return logw_ftheta - logw_theta + l0 == (l0 + l1 + l2) / 3


@theorem
def a_vertical_shift_of_a_graph_misses_it():
    """mu = 0 step: the graph of psi and the graph of psi + mu share a point only if mu = 0. At a common theta:
    psi(theta) = psi(theta) + mu, so mu = 0."""
    p, mu = unknown("p"), unknown("mu")
    if mu > 0:
        return p < p + mu
    if mu < 0:
        return p > p + mu
    return True  # mu = 0: the graph is invariant, which is what 4.7 concludes


@theorem
def lambda_one_is_not_automatic_on_k_x():
    """phi = 0, F(theta, r) = (theta + alpha + r, r) has the intersection property. Take any psi_1 in K_x with
    f = Id + psi_1 + alpha, t = Df. Then a = (Df)^-1 (1 - Dpsi_1 o f) = (Df)^-1 (2 - Df o f), so
    Log a = -Log Df + Log(2 - Df o f), and with the invariant measure m: Log lambda = int Log(2 - Df) dm
    <= int -Log Df dm = 0, with equality only if Df = 1. Pointwise algebra: previous two theorems.
    The integral step is by hand (join U)."""
    return sorry("Jensen-free integral step: int Log Df dm = 0 and Log(2 - t) <= -Log t, so Log lambda < 0 unless f is a rotation")


@theorem
def schauder_map_with_lambda_one_on_all_of_k_x():
    """Herman 11.9 step 4 uses 9.4 (15) (lambda = 1) for every psi_1 in K_x. The previous theorem shows lambda(psi_1) < 1
    for non invariant psi_1, even when F has the intersection property. Whether the table rows A.1 and A.2 can be
    saved by a changed map is not shown here and not claimed."""
    return sorry("Herman's Schauder map on K_x with the lambda = 1 constant: not shown, see the markdown, sections 5 and 7")


@theorem
def a_posteriori_c2_with_lambda_one_at_the_a4_point():
    """Section 6. At the A.4 replacement point (x = 0.77, v = 5, k = (1,1,1), gamma = (3 - sqrt 5)/2, r = 1, h0 bound
    1.0094545, printed lambda_-), the existence step uses (14) and gives C2 < 0.154 (second-source leaf). The fixed
    point psi has lambda(psi) = 1 (sections 3, 4), so the 10.6 bound with constant (15), evaluated with the same
    x, v and h0 bound, also holds for psi (join FP). Its value is below 0.0835, and all side conditions of 11.10
    still hold (d2 < 1 included)."""
    x, v = exact("0.77"), exact(5)
    ss = second_source
    free = ss.herman_chain(x, v, ss.G0, exact(1), ss.ONES, False, exact("1.0094545"), lam_minus_uses_x=True)
    one = ss.herman_chain(x, v, ss.G0, exact(1), ss.ONES, True, exact("1.0094545"), lam_minus_uses_x=True)
    return (
        ss.side_conditions_hold(free, x, v, ss.G0)
        and ss.side_conditions_hold(one, x, v, ss.G0)
        and free["C2"] < exact("0.154")
        and x >= 5 * free["C2"]
        and one["C2"] < exact("0.0835")
        and one["C2"] > exact("0.0834")
    )


@theorem
def a_fast_wiggle_keeps_its_third_derivative():
    """Section 7. eta_n = kappa n^-3 sin(tau n theta), tau = 2 pi: the third derivative has amplitude kappa tau^3 for
    every n, while the second derivative has amplitude kappa tau^2 / n, which tends to 0."""
    k = unknown("kappa", above=0)
    n = unknown("n", above=0)
    tau = unknown("tau", above=0)
    return k * n**-3 * (tau * n) ** 3 == k * tau**3


@theorem
def a_fast_wiggle_is_small_in_c2():
    k = unknown("kappa", above=0)
    n = unknown("n", above=0)
    tau = unknown("tau", above=0)
    return k * n**-3 * (tau * n) ** 2 == k * tau**2 / n


@theorem
def the_wiggled_point_leaves_k_x():
    """Section 7. Write g2 = ||D^3 psi||^2 <= x2 = (x gamma)^2 as x2 = g2 + d^2, big = (X gamma)^2 - (x gamma)^2 > 0, and
    the cross term <D^3 psi, D^3 eta_n> = (big / 4) (1 - q)/(1 + q) with q > 0, which is every value in
    (-big/4, big/4); Bessel makes it that small for n large (join W). With s^2 = (x2 + X2)/2 - g2 the wiggled point
    has ||D^3 (psi + eta_n)||^2 = g2 + s^2 + 2 * cross, strictly above x2. (Written without `given`: see the
    markdown, section 9, for why.)"""
    g2 = unknown("g2", above=0)
    d = unknown("d")
    q = unknown("q", above=0)
    big = unknown("big", above=0)
    x2 = g2 + d * d
    cross = big / 4 * (1 - q) / (1 + q)
    s2 = (x2 + x2 + big) / 2 - g2
    return g2 + s2 + 2 * cross > x2


@theorem
def the_wiggled_point_stays_in_k_big_x():
    """... and strictly below X2 = x2 + big, so the point lies in K'_X."""
    g2 = unknown("g2", above=0)
    d = unknown("d")
    q = unknown("q", above=0)
    big = unknown("big", above=0)
    x2 = g2 + d * d
    cross = big / 4 * (1 - q) / (1 + q)
    s2 = (x2 + x2 + big) / 2 - g2
    return g2 + s2 + 2 * cross < x2 + big


@theorem
def the_wiggle_size_is_real():
    """s^2 > 0, so the wiggle amplitude s exists."""
    g2 = unknown("g2", above=0)
    d = unknown("d")
    big = unknown("big", above=0)
    x2 = g2 + d * d
    return (x2 + x2 + big) / 2 - g2 > 0


@theorem
def bessel_cross_term_tends_to_zero():
    """For g = D^3 psi in L^2(T): <g, cos(2 pi n .)> -> 0 as n -> infinity (Bessel's inequality). Textbook, join W."""
    return sorry("Bessel: Fourier coefficients of an L^2 function tend to 0")
