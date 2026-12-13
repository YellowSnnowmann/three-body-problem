"""Checks for r3-k6-herman-p-formulas-valid (see the markdown beside it).

What this program checks: the arithmetic and algebra of the small steps in Herman, Asterisque 144, VII, that I
re-derived by hand from the printed proofs. It does not check the analysis (Sobolev facts, the Schauder-Tychonoff
step, Herman's openness theorem [H, IX]). Those are the named sorries at the end.

Joins by reading, which no program here checks:
  S  The expansion of D^2 B2 (11.7) and the term-by-term comparison of Herman's A, A', J1, J2, J3 (11.8) with my own
     bounds: done by hand and by a scratch sympy script that is not kept. Stated in the markdown, section 4.
  T  My reading of the page images and OCR text of the numdam scan AST_1986__144__1_0.pdf (pages 129 to 192 of the
     book, i.e. VII 1 to 11.11, read in this run).
  K  The Green-kernel representation used for the Favard constants: for phi of mean zero on R/Z,
     phi = G_k * phi^(k) with G_k the mean-zero kernel B_k(t)/k! (a Fourier-series fact).
  Z  The values zeta(2) = pi^2/6, zeta(4) = pi^4/90, zeta(6) = pi^6/945 (textbook, quoted).
  E  [H, IX] (Herman, Publ. IHES 49, ch. IX), Schauder-Tychonoff, Poincare, Denjoy: quoted, not read.
"""

from chemlean import *

R3 = sqrt(exact(3))
R5 = sqrt(exact(5))


# ---------------------------------------------------------------------------------------------------------
# Section 3 of VII: the sharp constants.  Fourier: sup |phi - mean| <= (2 zeta(2k) / (2 pi)^(2k))^(1/2) ||D^k phi||_L2.
# ---------------------------------------------------------------------------------------------------------


@theorem
def fourier_constants_of_3_3_and_3_7_squared():
    """3.3: 2 zeta(2)/(2 pi)^2 = 1/12, so the constant is 1/(2 sqrt 3). 3.7: 2 zeta(4)/(2 pi)^4 = 1/720 (constant
    1/(12 sqrt 5)) and 2 zeta(6)/(2 pi)^6 = 1/30240 (constant 1/(12 sqrt 210)). The sum of |a_n| is at most
    (sum_{n != 0} (2 pi n)^(-2k))^(1/2) ||D^k phi||_L2 by Cauchy-Schwarz; sum_{n != 0} n^(-2k) = 2 zeta(2k)."""
    p = unknown("p")
    with given(p > 0):
        a = show(2 * (p**2 / 6) / (2 * p) ** 2 == exact("1/12"))
        b = show(2 * (p**4 / 90) / (2 * p) ** 4 == exact("1/720"))
        c = show(2 * (p**6 / 945) / (2 * p) ** 6 == exact("1/30240"))
    return a and b and c


@theorem
def favard_constants_u1_u2_u3_of_3_8():
    """3.8: sup|phi| <= u_k sup|D^k phi| for phi of mean zero, u = (1/4, 1/32, 1/192). By join K, phi = G_k * g with
    g = D^k phi, |g| <= M, and the mean of g is 0, so |phi| <= M min_c int |G_k - c|. The three integrals:
    k = 1: G = 1/2 - t, c = 0: 2 * (1/8) = 1/4.
    k = 2: G = (u^2 - 1/12)/2 with u = t - 1/2, c = -1/96: int = I1 + I2, I1 = 1/64 - 1/192, I2 = 7/192 - 1/64.
    k = 3: G = B_3(t)/6, c = 0: int_0^(1/2) B_3 = 1/4 * 1/16 - 1/2 * 1/8 + 1/4 * 1/4 = 1/64, so int |G| = 2/64/6."""
    k1 = 2 * (exact(1) / 2) ** 2 / 2
    i1 = exact("1/64") - exact("1/192")
    i2 = (exact("1/8") - exact("1/64")) / 3 - exact("1/16") * exact("1/4")
    k2 = i1 + i2
    b3_half = exact("1/4") * exact("1/16") - exact("1/2") * exact("1/8") + exact("1/4") * exact("1/4")
    k3 = 2 * b3_half / 6
    return k1 == exact("1/4") and k2 == exact("1/32") and k3 == exact("1/192")


# ---------------------------------------------------------------------------------------------------------
# 8.2 and 8.3: the difference equation with constant coefficients.
# ---------------------------------------------------------------------------------------------------------


@theorem
def modulus_of_one_minus_lambda_exponential():
    """8.2: |1 - lam e^(i theta)|^2 = (1 - lam)^2 + 4 lam w, with w = sin^2(theta/2) in [0, 1]. For lam >= lm >= 0
    this is at least (1 + lm)^2 w, because (1 + lam)^2 w = (1 - lam)^2 w + 4 lam w <= (1 - lam)^2 + 4 lam w."""
    lam, lm, w, u, v = (unknown(c) for c in ("lam", "lm", "w", "u", "v"))
    ident = show((1 - lam) ** 2 + 4 * lam * w - (1 + lam) ** 2 * w == (1 - lam) ** 2 * (1 - w))
    with given(u >= 0, v >= 0):
        prod = show(u * v >= 0)  # used with u = (1 - lam)^2, v = 1 - w
    with given(lm >= 0, lam >= lm):
        sq = show((lam - lm) * (2 + lam + lm) >= 0) and show((1 + lam) ** 2 - (1 + lm) ** 2 == (lam - lm) * (2 + lam + lm))
    return ident and prod and sq


@theorem
def small_divisor_bound_of_8_2():
    """8.2: with sin(pi ||n alpha||) >= 2 r gamma / |n|, the multiplier 1 / (2 pi |n| (1 + lm) sin(pi ||n alpha||)) is at
    most 1 / (4 pi (1 + lm) r gamma). Put S = sin(...) >= 2 r g / n, all positive."""
    n, S, r, g, lm = (unknown(c) for c in ("n", "S", "r", "g", "lm"))
    p = unknown("p")
    with given(n >= 1, S > 0, r > 0, g > 0, lm >= 0, p > 0, n * S >= 2 * r * g):
        return show(1 <= (2 * p * (1 + lm) * n * S) / (4 * p * (1 + lm) * r * g))


# ---------------------------------------------------------------------------------------------------------
# 9.3, 9.4: assembly of C1.
# ---------------------------------------------------------------------------------------------------------


@theorem
def mu0_bound_and_assembly_of_c1_14():
    """9.3 (10), (11): with p0 = ||phi0||_L2, m = |mu0|: m <= l b^2 (l b - 1) p0 and ||psi|| <= b (p0 + m b). Then
    ||psi|| <= b p0 (1 + l b^3 (l b - 1)). With (8), (9): p0 <= Q b N / (4 pi (1+a) r g), Q the bracket of (14), so
    C1 = b^2 (1 + l b^3 (l b - 1)) Q / (4 pi (1+a) r), as printed in (14). The last product is a rearrangement."""
    b, l, p0, m, psi = (unknown(c) for c in ("b", "l", "p0", "m", "psi"))
    with given(b >= 1, l >= 1, p0 >= 0, m >= 0, psi >= 0, m <= l * b**2 * (l * b - 1) * p0, psi <= b * (p0 + m * b)):
        return show(psi <= b * p0 * (1 + l * b**3 * (l * b - 1)))


@theorem
def lambda_one_case_of_c1_15():
    """9.3 (12), (13) with A = 1: m <= l b (l b - 1) p0 and ||psi|| <= b (p0 + m); so
    ||psi|| <= b p0 (1 + l b (l b - 1)). With 8.3, p0 <= B / (8 pi r g), this is the formula (15)."""
    b, l, p0, m, psi = (unknown(c) for c in ("b", "l", "p0", "m", "psi"))
    with given(b >= 1, l >= 1, p0 >= 0, m >= 0, psi >= 0, m <= l * b * (l * b - 1) * p0, psi <= b * (p0 + m)):
        return show(psi <= b * p0 * (1 + l * b * (l * b - 1)))


@theorem
def the_two_sided_bound_for_one_minus_ratio():
    """9.3 (10): with q = l b >= 1 and x in [1/q, q], one has |1 - x| <= q - 1."""
    x, q = unknown("x"), unknown("q")
    with given(q >= 1, x * q >= 1, x <= q):
        return show(x - 1 <= q - 1) and show(1 - x <= q - 1)


@theorem
def d_of_a_assembly_of_9_6():
    """9.6 (19) to (21): with X = ||D psi||_L2, M = C1 g^-1 ||D^2 eta||, Ca = ||psi||_C0 <= ((l-1)/2 + 1/(2 sqrt 3)) X,
    ||D a||_C0 <= S2 / (2 sqrt 3) with S2 = ||D^2 a||: X <= C1 g^-1 (||D^2 eta|| + S2 Ca + (S2/(2 sqrt 3)) X)
    gives X (1 - d) <= M with d = ((l - 1)/2 + 1/sqrt 3) C1 g^-1 S2, since 1/(2 sqrt 3) + 1/(2 sqrt 3) = 1/sqrt 3.
    Here w = 1/(2 sqrt 3) and the claim is checked with w > 0."""
    X, M, C, S, l, w = (unknown(c) for c in ("X", "M", "C", "S", "l", "w"))
    with given(X >= 0, M >= 0, C >= 0, S >= 0, l >= 1, w > 0, X <= M + C * S * ((l - 1) / 2 + w) * X + C * S * w * X):
        # C stands for C1/g. d = ((l-1)/2 + 2 w) C S.
        return show(X * (1 - ((l - 1) / 2 + 2 * w) * C * S) <= M)


# ---------------------------------------------------------------------------------------------------------
# 10.3: the constants of the a priori inequality.
# ---------------------------------------------------------------------------------------------------------


@theorem
def k_of_10_2_solves_the_bootstrap_equation():
    """10.3 step 1: with E = e^(1/3), k = 2 / (2 + 3 sqrt 3 E) one has sqrt 3 E k / (1 - k) = 2/3. This is what turns
    ||Log Dh||_C0 <= sqrt 3 E k (1 - eps) / (1 - k) into 2/3 (1 - eps)."""
    S, E = unknown("S"), unknown("E")
    with given(S > 0, E > 0):
        k = 2 / (2 + 3 * S * E)
        return show(S * E * k / (1 - k) == exact("2/3"))


@theorem
def k_and_c1_over_r_of_10_2_are_the_printed_numbers():
    """10.2 prints k = 0.21617..., c1 = s k e^(-2/3) = r * 9.6628... with s = 16 pi sqrt 3 r."""
    E = exp(exact(1) / 3)
    k = 2 / (2 + 3 * R3 * E)
    c1 = 16 * pi * R3 * k * exp(-exact(2) / 3)
    return k > exact("0.21617") and k < exact("0.21618") and c1 > exact("9.6628") and c1 < exact("9.6629")


@theorem
def e_to_two_thirds_is_below_two():
    """10.5: h0 <= e^(2/3) < 2, so ||Dh - 1||_C0 < 1 and 7.1 applies."""
    return exp(exact(2) / 3) < 2


@theorem
def the_function_h_y_of_10_5_from_3_3_and_the_bound_on_k_of_10_3():
    """10.5: h0 <= 1/(1 - D) with D = h0 K / (2 sqrt 3) and K <= y h0^(3/2) / (8 pi r (1 - h0 y / s)), s = 16 sqrt 3 pi r.
    Since 2 sqrt 3 * 8 pi r = s, D <= q y / (s - t y) (t = h0, q = h0^(5/2)), and 1/(1 - q y/(s - t y)) =
    (s - t y)/(s - y (t + q)) = H_y(t)."""
    t, q, y, s = (unknown(c) for c in ("t", "q", "y", "s"))
    with given(t > 0, q > 0, y > 0, s > 0, s - t * y > 0, s - y * (t + q) > 0):
        return show(1 / (1 - q * y / (s - t * y)) == (s - t * y) / (s - y * (t + q)))


@theorem
def jensen_step_lambda_is_below_one_when_phi_is_zero():
    """For phi = 0, Log lambda = int Log(1 - D psi o h) dtheta and int Log(1 + D psi o h) dtheta = 0, so
    Log lambda = int Log(1 - (D psi o h)^2) dtheta. Pointwise 1 - d^2 < 1 when d != 0 (here d^2 > 0).
    The integral step (Log of a number below 1 is negative, so the mean is negative unless d = 0 a.e.) is a hand step."""
    d2 = unknown("d2")
    with given(d2 > 0, d2 < 1):
        return show(1 - d2 < 1)


# ---------------------------------------------------------------------------------------------------------
# 11.8: y = l_gamma(x) from 7.6, 7.7 (the other bounds A, A', J were compared term by term in the markdown).
# ---------------------------------------------------------------------------------------------------------


@theorem
def y_bound_of_7_7():
    """7.6/7.7: D^2 Log Df = D^3 f/Df - (D^2 f)^2/(Df)^2, ||D^2 f||_C0 <= X/(2 sqrt 3), ||D^2 f||_L2 <= X/(2 pi),
    ||D^3 f|| = X, Df and 1/Df at most f0: ||D^2 Log Df|| <= f0 X + f0^2 X^2 / (4 pi sqrt 3) = X f0 (1 + f0 X / (4 pi sqrt 3)).
    Put w for 1/(4 pi sqrt 3) (w > 0)."""
    f0, X, w = unknown("f0"), unknown("X"), unknown("w")
    with given(f0 >= 1, X >= 0, w > 0):
        return show(f0 * X + f0**2 * X**2 * w == X * f0 * (1 + f0 * X * w))


@theorem
def sup_df_is_at_most_f0_of_11_8():
    """7.1: Df - 1 = D psi with |D psi| <= t < 1. Then Df <= 1 + t <= 1/(1 - t) and 1/Df <= 1/(1 - t)."""
    t = unknown("t")
    with given(t >= 0, t < 1):
        return show(1 + t <= 1 / (1 - t)) and show(1 / (1 + t) <= 1 / (1 - t))


@theorem
def lambda_lower_bound_uses_only_the_integral_of_log_df_being_zero():
    """11.3: Log lambda = int Log g o h, g >= 1 - tau (tau = t + k3 gamma^2 v < 1), so lambda >= 1 - tau; with the printed
    x in place of x gamma (gamma < 1) the bound 1 - x/(12 sqrt 5) - k3 gamma^2 v is smaller, hence still valid."""
    x, g, c, k = (unknown(n) for n in ("x", "g", "c", "k"))
    with given(x >= 0, g > 0, g <= 1, c > 0, k >= 0):
        return show(1 - x / c - k <= 1 - x * g / c - k)


@theorem
def printed_pair_5_8_and_0_081_in_the_w32_norm():
    """The statement of 11.3 puts ||psi||_{W^{3,2}}, the proof bounds ||D^3 psi||_L2. r2-g4 checked that
    mean(psi) <= ||D^3 psi|| / (12 sqrt 210) makes the factor sqrt(1 + 1/30240) < 1.00002. The pair then needs
    C2 * 1.00002 <= 0.081: r2-g4 proved C2 < 0.0808, and 0.0808 * 1.00002 < 0.081."""
    return exact("0.0808") * exact("1.00002") < exact("0.081")


# ---------------------------------------------------------------------------------------------------------
# The sorries.
# ---------------------------------------------------------------------------------------------------------


@theorem
def openness_and_continuity_of_the_conjugacy_h_in_10_3():
    """10.3 uses [H, IX]: for f in D^infinity(T) with rotation number alpha Diophantine, f = h R_alpha h^-1 with h in
    D^infinity, and f -> h - id is continuous for the C^infinity topology (so U is open). Not read."""
    return sorry("Herman, Publ. IHES 49 (1979), ch. IX: smooth conjugacy for Diophantine rotation number, with continuity")


@theorem
def rotation_number_shift_exists_and_is_continuous():
    """4.3, 4.4: for f = Id + psi, a unique real lambda_alpha(f) with rho(R_lambda o f) = alpha, continuous in C^0.
    The proof is two lines from 4.2 (i)-(vi), which cite [H, II] and [H, III.4]. Not read."""
    return sorry("Herman, Publ. IHES 49, ch. II and III.4: properties (i) to (vi) of the rotation number")


@theorem
def the_map_phi_is_continuous_in_the_c2_topology():
    """11.3: the Schauder map is continuous on K_x for the C^2 topology. The printed argument (limit points solve (7),
    unique solution) is a short compactness argument; I read it and did not write it out."""
    return sorry("Herman 11.3: continuity of the Schauder map via uniqueness in 10.6 (read, not written out)")


@theorem
def uniqueness_of_the_pair_mu_psi_in_11_3():
    """The statement of 11.3 says there is a unique pair (mu, psi) in R x W^{3,2}. The printed proof gives existence of
    a fixed point in K_x and the bounds. I found no uniqueness argument in the proof."""
    return sorry("Herman 11.3: uniqueness of (mu, psi) in W^{3,2} (statement only; no argument printed in 11.3)")


@theorem
def lambda_equal_one_holds_at_every_psi1_of_the_schauder_map():
    """Rows A.1 and A.2 of 11.11 use formula (15), which needs lambda = 1. Remark 1 of 11.10 gives lambda = 1 only for an
    invariant graph. The map of 11.3 is applied to every psi1 in K_x, and for phi = 0, lambda < 1 (the Jensen step above)
    as soon as D psi != 0. So the printed proof does not license (15) inside the map."""
    return sorry("Herman 11.10 remark 1 / 11.3: lambda = 1 for every psi1 in K_x (false for phi = 0, psi1 != const)")


@theorem
def numerical_evaluation_of_the_chain_is_not_repeated_here():
    """Join M (monotone substitution of upper bounds in 11.9) and the numerical evaluations R: done by r2-g4-herman-second-source,
    not repeated here."""
    return sorry("r2-g4-herman-second-source: numerical evaluation of the chain at (x, v) for each pair (join R, M)")
