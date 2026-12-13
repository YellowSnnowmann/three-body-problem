# r3-k6-herman-p-formulas-valid: are the formulas of 11.8 and 11.9 bounds that the proofs give?

Serves k6-herman, kind textbook. Program:
[r3-k6-herman-p-formulas-valid.chem.py](r3-k6-herman-p-formulas-valid.chem.py)
(23 theorems, none false, 6 `sorry`). Follows
[r2-g4-herman-second-source](r2-g4-herman-second-source.md) (join P) and
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md).

**Verdict: reduced.** The sorry P is gone and in its place stand five smaller, named statements.
The result is mixed.

1. **The formulas are bounds that the printed proof gives, for the case "lambda free".** I read the
   proof of 10.3 and chapters 3 to 9 of VII, and I redid every bound of 11.8 and 11.9 on my own, term
   by term. A, A', J1, J2, J3, y, f0, b0, C1 (14), d2, C2 and the chain 10.3, 10.5 all match my
   derivation. This covers the pair (c, C2) = (5, 0.154) of r2-g4, and every row of A.3 and A.4 (those
   rows use the formula (14)).
2. **The pair (5.8, 0.081) is not licensed by the printed proof.** It uses formula (15), which needs
   lambda = 1 inside the Schauder map, at every psi1 of K_x. Remark 1 of 11.10 gives lambda = 1 only
   when the graph is invariant. For phi = 0 and psi1 not constant, lambda < 1 (section 5). The same
   holds for A.1 (14.0, 0.097). r2-g4 and the lambda-mu leaf found this from the other side. Here it is
   seen inside the proof, with the line where it breaks.
3. **The task text is wrong in three places** (section 1): the scheme is not Newton, the norm that is
   bounded is the third derivative, and the strip condition is stated for the wrong gamma.
4. **Uniqueness** (in the statement 11.3) has no proof in the printed text of 11.3.
5. **The proof rests on [H, IX] and [H, II-III]** (Herman, Publ. IHES 49), not read.

No program proves the analysis. What the program proves is the small algebra and the exact constants
(section 6). The rest is by hand, marked.

## Joins by reading, and sources

**Read in this run.** I fetched the numdam scan `AST_1986__144__1_0.pdf` (Herman, *Sur les courbes
invariantes par les difféomorphismes de l'anneau*, vol. 2, Asterisque 144, 1986, 249 pages). I read
it through the OCR text layer, and the following book pages as images (110 dpi): 157, 158, 160, 161,
174, 176, 177, 179.

- Chapter VII, all of 1 to 11.11, book pages 129 to 191. That is: 1 (introduction), 2, 3 (Sobolev,
  with proofs), 4 (rotation number), 5 (composition), 6 (compactness), 7, 8, 9 (all proofs),
  10.1 to 10.9 including **the whole proof of 10.3 (pages 162 to 167)**, 11.1 to 11.11.
- **Not read:** 11.12, 12, 13; chapters V, VI, VIII, and the references [H, II], [H, III], [H, IX]
  (Herman, *Sur la conjugaison différentiable des difféomorphismes du cercle à des rotations*,
  Publ. IHES 49, 1979), [S] (Schmidt), [Y] (Yoccoz), [HS] (Hewitt-Stromberg).

**Quoted only. Nothing but the named sorries rests on these.**

- [H, IX]: openness of the set U in 10.3, and continuity of f -> h. [H, II] and [H, III.4]: the
  properties (i) to (vi) of the rotation number in 4.2, and 4.3.
- Schauder-Tychonoff, Ascoli, Poincare (one invariant measure), Denjoy. Textbook.
- zeta(2) = pi^2/6, zeta(4) = pi^4/90, zeta(6) = pi^6/945. Textbook.

**Joins by hand or by scratch code. No chemlean program checks these.**

- **T.** My reading of the OCR and the images. I checked every formula that I rely on against an
  image or against my own derivation.
- **S.** The expansion of D^2 B2 of 11.7 was redone by sympy (scratch script, not kept; the expansion
  is printed in section 4, item J3). The comparison of 11.8 with my bounds is by hand.
- **K.** Green kernel: phi = G_k * D^k phi for phi of mean zero, G_k = B_k(t)/k! (Fourier series).
- **N.** The norm inequalities I call "change of variable" (5.3: the integral of g o f Df is the
  integral of g) and Cauchy-Schwarz.
- **M.** Monotone substitution (r2-g4, join M). I re-checked the form of C1: every factor of (14) and
  (15) is positive and grows with b0, l0 and z, so an upper bound for b0 may be put in.
- **R.** The numbers at the points (x, v) are r2-g4's program, not repeated here.

## 1. What the statement says, corrected

The task text, and its three corrections.

1. **"Newton-type scheme in W^{3,2}."** There is no Newton scheme in chapter VII. The proof of 11.3
   (pages 175 to 181) defines a map Phi on the compact convex set
   K_x = {psi in W^{3,2} : ||D^3 psi||_L2 <= x gamma, rho(Id + psi + alpha) = alpha}
   and applies **Schauder-Tychonoff**. 10.3, remark 2, says so for 10.3 as well ("on aurait pu
   utiliser Schauder-Tychonoff, mais cette méthode fournit une moins bonne valeur de c1"). The map is
   one linear solve per step: psi1 -> (a, eta) -> solve (7) -> shift by lambda_alpha. So the fixed
   point is a fixed point, not a limit of iterates.
2. **"||psi||_{W^{3,2}} <= 0.081 Gamma^{-1} * seminorm."** The printed statement (p. 176) has
   ||psi||_{W^{3,2}} <= C2 gamma^{-1} ||phi||_{C^4}, but the proof bounds **||D^3 psi||_{L2}**
   (inequality 8 on p. 180). The two differ by the mean of psi. psi = psi1 + lambda - alpha with psi1
   of mean zero, so mean(psi) = -psi1(theta0) and |mean(psi)| <= ||D^3 psi|| / (12 sqrt 210) (3.7). The
   factor is sqrt(1 + 1/30240) < 1.00002, and 0.0808 * 1.00002 < 0.081 (program). So the statement
   in W^{3,2} follows, with room.
3. **"gamma with q|q gamma - p| >= Gamma, delta >= 0.123 Gamma."** Herman's gamma is the exact Markoff
   constant, the infimum. With Gamma <= gamma the hypothesis ||phi|| <= c Gamma^2 and the conclusion
   pass to gamma (r2-g4). **The strip condition does not.** The proof needs x gamma / (6 sqrt 210) <
   delta for the x of the table (p. 177, inequality 1). Herman's 0.123 is the sufficient condition
   for every x <= 10.67. For the pair (5.8, 0.081), x0 = 0.47 and the need is delta > 0.00541 gamma.
   Since gamma <= (3 - sqrt 5)/2 < 0.382 (8.1), **delta >= 0.0021 is enough for every gamma**, and
   "delta >= 0.123 gamma" is enough too. But "delta >= 0.123 Gamma" with Gamma much smaller than gamma
   is not what the proof uses, and it is not enough when Gamma < 0.045 gamma and delta is near 0.123 Gamma.
   The corrected statement is in section 7.
4. **Uniqueness.** The printed proof of 11.3 proves existence of a fixed point in K_x, the bounds, and
   mu = -integral of phi o G o h. It has no argument that the pair is unique in R x W^{3,2}. Named
   sorry `uniqueness_of_the_pair_mu_psi_in_11_3`. Existence and the bound are all that the later
   leaves of k6 use.
5. **The intersection property** is not in 11.3. It enters through 4.7 (mu = 0) and through
   11.10 remark 1 (lambda = 1), which is what A.1 and A.2 use.
6. **Sign of mu.** The statement writes F(theta, psi) = (f, psi o f + mu). The proof (eq. 2, and the
   end) has psi o f = psi + phi o G + mu. So mu(proof) = -mu(statement). Only |mu| <= ||phi||_C0 is
   used, so nothing changes.
7. **"C^4 seminorm, orders 1 to 4"** is Herman's 11.1: the sup over 1 <= i + j <= 4. Orders 3 and 4
   are needed because eta = B2 (Df)^{-2} must lie in W^{2,2}, and D^2 B2 has fourth derivatives of phi.

## 2. The scheme, in the order the proof uses it

Notation: X = x gamma; P = ||phi||_{C^4} <= v gamma^2; G(theta) = (theta, psi(theta)); f = Id + psi + alpha;
t = X / (12 sqrt 5); h the conjugacy of 10.3, f = h R_alpha h^{-1}; h0 = exp ||Log Dh||_C0; s = 16 pi sqrt 3 r;
r = sin(pi ||alpha||) / (2 ||alpha||) >= 1.

**Step 0. Functional setting (p. 176).** For psi1 of mean zero with ||D^3 psi1|| <= X: ||D psi1||_C0 <= t
(3.7), so Df > 0 and f in D^{3,2}. The shift lambda_alpha(psi1) of 4.3 makes rho = alpha, and
psi = psi1 + lambda - alpha has ||psi||_C0 <= 2 ||psi1||_C0 <= X / (6 sqrt 210) (3.7, 4.2 v). That gives
the strip condition.

**Step 1. The equation.** F(theta, psi) = (f, psi o f + mu) becomes psi o f - psi = phi o G + mu (eq. 2).
Two derivatives (checked here by hand): D^2 psi o f (Df)^2 - D^2 psi (1 - D psi o f + phi_r o G) = B2, with
B2 = phi_tt o G + 2 phi_tr o G D psi + phi_rr o G (D psi)^2. Divide by (Df)^2: u o f - a u = eta, u = D^2 psi,
a = (Df)^{-2} g, g = 1 - D psi o f + phi_r o G, eta = B2 (Df)^{-2}.

**Step 2. Linear solve at a given psi1 (7).** Compose with h, and with R_{-alpha}: w - a' w o R_{-alpha} = eta'
+ v, a' = (a o h) o R_{-alpha}. Remark 1 of 10.6 says the constants are the same. This is 9.6 for the
measure Dh dtheta. 9.6 comes from 9.3 applied twice (once with the measure dtheta, for D psi, once with
l0 = h0).

**Step 3. Map and fixed point.** Phi(psi1) = psi~ + lambda_alpha(psi~) - alpha. If ||phi||_{C^4} <= c gamma^2
with c = inf(x / C2, v), then ||D^3 psi~|| <= gamma^{-1} C2 P <= gamma C2 v <= x gamma, so Phi(K_x) is in K_x.
Phi is continuous in the C^2 topology. Schauder-Tychonoff gives a fixed point.

**Step 4. At the fixed point.** Multiply (7) by (Df)^2: D^2(psi o f - psi - phi o G) = v (Df)^2. The left side
has integral 0, (Df)^2 > 0, so v = 0, so psi o f - psi - phi o G is constant = mu. Compose with h and
integrate: mu = -integral of phi o G o h, |mu| <= ||phi||_C0.

## 3. The map: each printed inequality, the step that uses it, and its status

Status codes. **H** = proved by hand in section 4. **P** = proved in the chemlean program (the arithmetic
only; the analysis in the step is H). **X** = external theorem, not read. **R** = number evaluated by
r2-g4. **-** = not checked.

| Printed | What it says | Step that uses it | Status |
|---|---|---|---|
| 3.3 | sup of phi - mean <= ||D phi||_L2 / (2 sqrt 3) | 0 (not used), 2 (||D^2 psi||_C0 <= X / (2 sqrt 3)), 10.3 | H + P (constant) |
| 3.4 | phi vanishing somewhere: sup <= ||D phi||_L2 / 2 | 10.3 (|Log Dh| <= half), 9.6 (20) | H |
| 3.6 | ||phi - mean||_L2 <= ||D^r phi|| / (2 pi)^r | ||D^2 psi||_L2 <= X / (2 pi); ||D psi||_L2 <= X / (2 pi)^2 | H |
| 3.7 | sup <= ||D^2 phi|| / (12 sqrt 5), ||D^3 phi|| / (12 sqrt 210) | t = X / (12 sqrt 5); strip; mean(psi) | H + P |
| 3.8 | sup <= u_k sup |D^k phi|, u = (1/4, 1/32, 1/192) | the u_i in A, A', J (all rows) | H + P (Green kernel) |
| 4.2, 4.3 | rho continuous; lambda_alpha unique, continuous | Step 0 and 3 | X |
| 5.3 to 5.6, 5.7 | change of variable, W^{r,2} composition | steps 2, 7.5 | H (N) |
| 6.3, 6.4 | weak and C^{r-1} topologies agree on a ball; K_x convex compact | 10.3 closing, Step 3 | H (Ascoli) |
| 7.1 | l_+ <= a, 1/a_- <= ... <= 1/(1 - ||a - 1||) | f0, h0 | H + P |
| 7.5 | ||D^2(phi o h)|| <= ||D^2 phi|| (h0^{3/2} + h0 ||D Log Dh|| / (2 sqrt 3)) | H = h0^{3/2} + h0 K / (2 sqrt 3) | H |
| 7.6, 7.7 | ||D^2 Log Df|| / gamma <= l_gamma(x) | y of 11.9 (1) | H + P |
| 8.2, 8.3 | constant C <= 1 / (4 pi (1 + l_-) r gamma); 1 / (8 pi r gamma) at lambda = 1 | 9.3 (8), 9.3 (3) | H + P |
| 9.3 (3) to (13) | the b-conjugation, mu0, psi bounds | C1 | H + P |
| 9.4 (14), (15) | C1(l0, a) | C1 in 11.9 (4) | H + P |
| 9.6 (16) to (21) | d(a), bound on ||D psi|| | d2, C2 | H + P |
| 10.3 (1) a priori | ||D Log Dh|| <= y h0^{3/2} / (8 pi r (1 - h0 y / s)) | K of 11.9 (1) | H + P |
| 10.3 (2) U open, V closed | the continuity argument | existence of h | **X** ([H, IX]) |
| 10.3 (3) B connected | path D g_t = mu_t (Dg)^t | existence of h | H |
| 10.3 closing | smooth approximation, compactness | h in D^{2,2} | H |
| 10.4, 10.5 | G_y, H_y; h0 <= z_n; c2, c3 | h0 of 11.9 (1) | H + P + R |
| 10.6 | the proposition: equation over a diffeo | step 2 | H |
| 11.8 | A, A', J1, J2, J3 | d2, C2 | H (term by term, S) |
| 11.9 (1) to (7) | the chain c = inf(x / C2, v) | whole | H structure; **R** numbers |
| 11.10 (1) to (4) | conditions | domain of Phi | H |
| 11.10 remark 1 | lambda = 1 under the intersection property | A.1, A.2 only | **fails** inside Phi (section 5) |

## 4. The hand proofs

I give each in the order of the table. Where the proof is a few lines, I give it whole.

**3.3, 3.6, 3.7.** For phi = sum a_n e(n theta): sup |phi - a_0| <= sum |a_n| <= (sum (2 pi n)^{-2k})^{1/2}
||D^k phi||_L2, and sum over n != 0 of n^{-2k} = 2 zeta(2k). With zeta(2), zeta(4), zeta(6) the constants
are 1/12, 1/720, 1/30240, i.e. 1 / (2 sqrt 3), 1 / (12 sqrt 5), 1 / (12 sqrt 210). Program:
`fourier_constants_of_3_3_and_3_7_squared`. 3.4 (vanishing somewhere) is Herman's two lines.

**3.8 (Favard).** Herman proves k = 1 and leaves 2, 3 to the reader. By join K and |G_k - c| integrals,
(1/4, 1/32, 1/192) follow: for k = 2, G = (u^2 - 1/12) / 2 with u = t - 1/2 and c = -1/96 gives
I1 + I2 = 2/192 + 4/192 = 1/32; for k = 3, int |B_3| / 6 = 2 (1/64) / 6 = 1/192. Program:
`favard_constants_u1_u2_u3_of_3_8`. These are the sharp Favard constants. 3.8 needs mean zero in theta
only. So the u_i apply to every derivative of phi that contains a theta, for any phi. That is why they
hold without periodicity in r.

**8.2, 8.3.** |1 - lam e^{i x}|^2 = (1 - lam)^2 + 4 lam sin^2(x / 2) >= (1 + lam)^2 sin^2(x/2) (identity plus
(1 - lam)^2 (1 - w) >= 0; program `modulus_of_one_minus_lambda_exponential`). Then the multiplier of
the equation phi - lam phi o R = eta at frequency n is bounded by 1 / (2 pi |n| (1 + l_-) sin(pi ||n alpha||)).
Claim: sin(pi ||n alpha||) >= 2 r gamma / |n|. If ||n alpha|| <= ||alpha||, sin(pi t) / t decreases on [0, 1/2], so
sin(pi t) >= 2 r t >= 2 r gamma / |n| (n ||n alpha|| >= gamma by the definition of gamma). If ||n alpha|| >
||alpha||, sin(pi t) >= sin(pi ||alpha||) = 2 r ||alpha|| >= 2 r gamma >= 2 r gamma / |n| (gamma <= ||alpha||, q = 1).
So C <= 1 / (4 pi (1 + l_-) r gamma). At lam = 1 the first inequality is |1 - e^{ix}| = 2 |sin(x/2)|, so
1 / (8 pi r gamma). Program: `small_divisor_bound_of_8_2`.

**9.3, 9.4.** Write a = lam b o R / b (8.4, 8.2: ||D Log b||_L2 <= z / (8 pi r) with z = gamma^{-1} ||D^2 Log a||;
||Log b||_C0 <= ||D Log b|| / (2 sqrt 3) <= z / s). Multiply by b: bpsi - lam (b psi) o R = b eta + b v.
The solution family is psi_mu = (phi0 + mu A) / b, with 1/b0 <= A <= b0 (9.2 for lam != 1, A = 1 for lam = 1).
Then (10): mu0 int A l / b = int (1 - l/b) phi0 (since int phi0 = 0), A l / b >= 1 / (l0 b0^2), |1 - l/b| <= l0 b0 - 1.
So |mu0| <= l0 b0^2 (l0 b0 - 1) ||phi0||. (11): ||psi|| <= b0 (||phi0|| + |mu0| b0). The factor of (9) is
D(b eta + v0 b) = b D eta + D b (eta + v0), with |v0| <= b0 (b0 - 1) ||D eta|| / (2 pi) and ||eta||_C0 <=
||D eta|| / (2 sqrt 3). Everything multiplies to the printed C1 (14), and to (15) at lam = 1. Program:
`mu0_bound_and_assembly_of_c1_14`, `lambda_one_case_of_c1_15`, `the_two_sided_bound_for_one_minus_ratio`.
The step "int phi0 = 0 gives mu0" needs the normalisation int psi dsigma = 0, with dsigma = l dtheta.

**9.6.** Differentiate psi - a psi o R = eta + v: D psi - a D psi o R = A + v0' with A of mean zero
and D A = D^2 eta + D^2 a psi o R + D a D psi o R. Apply 9.3 with l = 1 (the normalisation of D psi is
dtheta, since int D psi = 0). This gives (19). Then ||psi||_C0 <= ((l0 - 1)/2 + 1/(2 sqrt 3)) ||D psi||
(because int psi dtheta = int (1 - l) psi, and (3.3)) and ||D a||_C0 <= ||D^2 a|| / (2 sqrt 3). Sum:
d(a) = ((l0 - 1)/2 + 1/sqrt 3) C1 gamma^{-1} ||D^2 a||. Program: `d_of_a_assembly_of_9_6`.

**10.3 a priori inequality (page 164).** From f o h = h o R: D(Log Df o h) = D Log Dh o R - D Log Dh.
8.3 with k = 1: ||D Log Dh|| <= ||D^2(Log Df o h)|| / (8 pi r gamma). By 7.5,
||D^2(Log Df o h)|| <= ||D^2 Log Df|| (h0^{3/2} + h0 K / (2 sqrt 3)), K = ||D Log Dh||_L2. With y =
gamma^{-1} ||D^2 Log Df||: K (1 - y h0 / s) <= y h0^{3/2} / (8 pi r), as 2 sqrt 3 * 8 pi r = s. This is (2).
Then (1): ||Log Dh||_C0 <= K / 2, and if y <= c1 (1 - eps), h0 < e^{2/3}, K <= y e / (8 pi r (1 - k)) with
k = c1 e^{2/3} / s. The value k = 2 / (2 + 3 sqrt 3 e^{1/3}) = 0.21617 makes this 2/3 (1 - eps)
(program `k_of_10_2_solves_the_bootstrap_equation`, `k_and_c1_over_r_of_10_2_are_the_printed_numbers`).
**The continuity argument** is: B = {||D^2 Log Df|| < c1 gamma (1 - eps)}, U = {||Log Dh|| < 2/3}, V = {||Log Dh|| <= 2/3
(1 - eps)}; the a priori inequality gives B inter U inside V; U is open and V closed in F_alpha^infinity
(this is [H, IX], **X**); R_alpha is in B inter U; B is connected (path D g_t = mu_t (Dg)^t, which scales
D Log Dg by t); so B is inside U. Closing: f in D^{3,2} is a limit of smooth f_n with y_n < c1; the h_n are
bounded in W^{2,2}; by 6.3 a subsequence converges in C^1, and f = h R h^{-1}, with the weak lower
semicontinuity of K. Uniqueness of h is Poincare (one invariant measure, h(0) = 0).

**10.4, 10.5.** h0 <= exp(K / 2) <= G_y(h0). Better: ||D h - 1||_C0 <= h0 K / (2 sqrt 3) (3.3 on D h - 1, whose
derivative has norm <= h0 K) and 7.1 (h0 <= 1 / (1 - ||D h - 1||), since h0 < e^{2/3} < 2). With K from (2):
h0 <= 1 / (1 - q y / (s - t y)) = (s - t y) / (s - y (t + q)) = H_y(t) at t = h0, q = t^{5/2} (program
`the_function_h_y_of_10_5_from_3_3_and_the_bound_on_k_of_10_3`, `e_to_two_thirds_is_below_two`). H_y increases on
[0, pole). So z0 = e^{2/3} >= h0, and h0 <= H_y(h0) <= H_y(z_n) = z_{n+1}: **h0 <= z_n for every n**.
For y <= c2 the sequence z_n decreases to the least fixed point h2 above 1, so h0 <= h2. c3 = l_gamma^{-1}(c2).
r2-g4 certifies any Z with H_y(Z) < Z below the pole, which gives h2 < Z.

**11.8.** I derived each bound independently.

- f0 = max(sup Df, sup 1/Df) <= 1 / (1 - t), as Df = 1 + D psi, |D psi| <= t (program `sup_df_is_at_most_f0_of_11_8`).
- **y.** D^2 Log Df = D^3 f / Df - (D^2 f / Df)^2. ||(D^2 f)^2||_L2 <= ||D^2 f||_C0 ||D^2 f||_L2 <= X^2 / (4 pi sqrt 3).
  So y <= X f0 + f0^2 X^2 / (4 pi sqrt 3) (program `y_bound_of_7_7`). Same as 7.7.
- **a.** g = 1 - D psi o f + phi_r o G, |g - 1| <= t + k3 gamma^2 v = tau, since ||phi_r|| <= k3 P (11.1 with j = 3).
- **A (1/gamma ||D^2 a||).** D^2 a = D^2((Df)^{-2}) g + 2 D((Df)^{-2}) D g + (Df)^{-2} D^2 g. I get
  (i) 2 f0^3 X (1 + 3 f0 X / (4 pi sqrt 3)) (1 + tau), from D^2((Df)^{-2}) = -2 D^3 psi (Df)^{-3} + 6 (D^2 psi)^2 (Df)^{-4};
  (ii) 4 f0^2 (X / (2 pi)) (X / (2 sqrt 3) + f0 gamma^2 v (u2 + k2 t)), from the L2 norm of D^2 psi and the sup of
  D g = -D^2 psi o f Df + phi_{rt} + phi_rr D psi; (iii) sqrt(f0) X, from D^3 psi o f (Df)^{1/2} having the norm of D^3 psi;
  (iv) f0^2 A1, A1 = X^2 / (4 pi sqrt 3 gamma) + v gamma A2 with A2 = u1 + (X / (2 pi)^2)(2 u1 + k1 t) + k2 X / (2 pi),
  from the remaining terms of D^2 g (phi_{rtt}, 2 phi_{rtr} D psi, phi_rrr (D psi)^2, phi_rr D^2 psi, -D^2 psi o f D^2 psi).
  This is `A` in r2-g4's `herman_chain`, term for term.
- **A'.** D^2 Log a = -2 D^2 Log Df + D^2 g / g - (D g)^2 / g^2: A' <= 2 y + A1' A2' + A1'^2 A2'^2 gamma / (4 pi sqrt 3), with
  A1' = 1 / (1 - tau), A2' = (1/gamma) ||D^2 g|| <= x f0^{3/2} + f0^2 A1. Same as r2-g4.
- **J1, J2.** D^2 eta = D^2((Df)^{-2}) B2 + 2 D((Df)^{-2}) D B2 + (Df)^{-2} D^2 B2, with the sup of B2 <=
  P (u2 + 2 u2 t + k2 t^2) and the sup of D B2 <= P (u1 (1 + 3t + 3t^2) + k1 t^3 + 2 u2 X / (2 sqrt 3) + 2 k2 t X / (2 sqrt 3)).
  Same as the printed J1, J2.
- **J3.** sympy expansion of D^2 B2 (join S):
  F40 + 4 F31 Dp + 6 F22 Dp^2 + 4 F13 Dp^3 + F04 Dp^4 + 5 F21 D2p + 10 F12 Dp D2p + 5 F03 Dp^2 D2p
  + 2 F11 D3p + 2 F02 Dp D3p + 2 F02 (D2p)^2 (F_ij = d_t^i d_r^j phi o G, Dp = D psi). This is the printed
  11.7 term for term. Taking each term's L2 norm with one L2 factor (Dp: X / (2 pi)^2, D2p: X / (2 pi), D3p: X) and the others
  in sup gives exactly J3a, J3b, J3c of the program (J3a is the five pure terms; J3b the F21, F12, F03 terms; J3c the three
  with D3p or (D2p)^2). J3' of the page has the misprint of r2-g4 (second line); the first line is right.
- **z, b0.** z = (1/gamma) ||D^2 (Log a o h)|| <= A' H by 7.5, b0 <= e^{z / s} by 9.3 (3). The lambda lower
  bound: Log lambda = int Log g o h (since int Log Df o h = 0), so lambda >= 1 - tau; Herman's printed 1 - x / (12 sqrt 5) - k3 v gamma^2
  (no gamma) is smaller, so valid (program `lambda_lower_bound_uses_only_the_integral_of_log_df_being_zero`).
- **d2, C2.** d2 = d(a o h) with ||D^2 (a o h)|| <= gamma A H, l0 = h0, C1 = C1(1, a o h) (p. 160: C1(a) = C1(1, a)).
  C2 = C1 h0^{1/2} H J / (1 - d2): from 10.6 ||D psi|| <= h0^{1/2} ||D (psi o h)|| and ||D^2 (eta o h)|| <= H ||D^2 eta||.

So **c = inf(x / C2, v) with the chain (14) is a constant of the proved inequalities.** The only inputs are
the elementary Sobolev facts above, [H, IX], and the evaluation of the chain at a point (R).

## 5. The two gaps that remain in the printed proof of 11.3

**(a) lambda = 1 at the points of K_x that are not fixed.** A.1 and A.2 use (15), which needs
Log lambda = int Log g o h dtheta = 0. 11.10 remark 1 says this holds "necessarily" under the intersection
property, citing V 6.6. V 6.6 is about an invariant graph. But Phi is evaluated at every psi1 in K_x
(the equation (7) and the bound (8) are needed on all of K_x, to show Phi(K_x) is in K_x). For phi = 0:

- F has the intersection property (it is integrable). Let psi in K_x, with D psi not identically 0.
- int Log (1 + D psi) o h dtheta = int Log Df o h dtheta = 0 (shown above).
- Log lambda = int Log (1 - D psi o f) o h = int Log (1 - D psi) o h. Add the two lines:
  2 ... Log lambda = int Log (1 - (D psi o h)^2) dtheta < 0, because 1 - d^2 < 1 pointwise and the integrand is
  not zero on a set of positive measure (program `jensen_step_lambda_is_below_one_when_phi_is_zero`, the pointwise step).

So lambda < 1 strictly. (15) is not available at such psi. The gap is small in size (1 - lambda is of order
||D psi||^2, about 10^-4 at x = 0.47) but formula (14) and (15) do not join at lambda = 1: (15) has A = 1,
(14) has A in [1/b0, b0] and the factor b0^3. **A perturbative version of 9.3 near lambda = 1 is not printed.**
An a-posteriori argument would be: the fixed point has lambda = 1, so (15) holds there. This improves the bound
but not the existence: existence in the ball x = 0.47 needs Phi(K_x) in K_x, which needs (15) everywhere.
A continuation in the size of phi (Leray-Schauder) would need a priori bounds for all solutions and a degree
on a set that is not open in the right topology. I did not find a way to make it work. Named sorry
`lambda_equal_one_holds_at_every_psi1_of_the_schauder_map`.

**What is licensed.** Existence with the pair (5, 0.154), by the chain with (14), lambda_- from tau, at
(x, v) = (0.77, 5) at gamma = (3 - sqrt 5)/2, r = 1 (r2-g4, R; the pair printed by Herman, 5.04 and 0.153, is not
given by the formulas, as r2-g4 found). Monotone in gamma, r (r2-g4 G, M). The pair (5.8, 0.081): reduced
to sorry (a). The pairs of A.1: same.

**(b) Uniqueness.** See section 1, item 4.

## 6. What the program proves (and does not)

    uv run chemlean three_bodies/leaves/r3-k6-herman-p-formulas-valid.chem.py
    -> not finished (23 theorems; resting 6 on sorry, 13 on assumptions)

Proved (the `given` ones rest on the stated unknown assumptions only): the Fourier constants 1/12, 1/720,
1/30240; the Favard constants 1/4, 1/32, 1/192 (from the kernel integrals, join K); the modulus bound
of 8.2 and the small divisor bound; the algebra of C1 (14), (15) and of d(a); k of 10.2 and the identity
that makes the bootstrap 2/3; c1 / r = 9.6628; e^{2/3} < 2; the identity giving H_y; y of 7.7; f0; the
lambda lower bound; the Sobolev factor; the pointwise step of the Jensen argument.

`uv run chemlean --sorries` lists six:

1. `openness_and_continuity_of_the_conjugacy_h_in_10_3`: [H, IX]. Not read.
2. `rotation_number_shift_exists_and_is_continuous`: [H, II], [H, III.4], 4.2 (i)-(vi). Not read.
3. `the_map_phi_is_continuous_in_the_c2_topology`: the compactness argument of p. 180. Read, short.
4. `uniqueness_of_the_pair_mu_psi_in_11_3`: no printed argument.
5. `lambda_equal_one_holds_at_every_psi1_of_the_schauder_map`: false as a statement; blocks A.1, A.2.
6. `numerical_evaluation_of_the_chain_is_not_repeated_here`: r2-g4 R, M.

I did not run `--sorries` on `general_theorem.chem.py`, changed no file there, and did not run
ruff or the full tests (the task said not to).

## 7. The corrected statements

**Corrected P1 (what is licensed).** Let alpha be of constant type, gamma = inf q ||q alpha|| its Markoff constant,
Gamma <= gamma, delta > 0.0089 gamma (or any delta >= 0.0034). Let F = (theta + alpha + r, r + phi) on
T x [-delta, delta], phi in C^4 with seminorm ||phi||_{C^4} <= 5 Gamma^2. Then there is (mu, psi) in R x W^{3,2}
with rho(f) = alpha, F(theta, psi) = (f, psi o f + mu) up to the sign of mu, ||psi||_{W^{3,2}} <= 0.154 gamma^{-1} ||phi||_{C^4}
<= 0.154 Gamma^{-1} ||phi||, |mu| <= ||phi||_C0. Needs: the numbers of r2-g4 (R, M), sorries 1 to 3. Unique:
not shown (sorry 4). (The threshold for delta: x0 gamma / (6 sqrt 210) with x0 = 0.77 is 0.0089 gamma, below 0.0034 for every gamma <= 0.382. So the text above should read delta > 0.0089 gamma, or delta >= 0.0034.)

**P2 (the pair of the task).** For ||phi|| <= 5.8 Gamma^2 and conclusion 0.081 Gamma^{-1}: **not proved.** It reduces
to sorry 5 and the conditions of P1.

**Smaller precise statements, in the order to attack them.**

- **L1.** For psi1 in K_x with x = 0.47, lambda(psi1) in [1 - c', 1], and C1 for such lambda is at most
  C1^{(15)} (1 + c'') with explicit c', c''. (A perturbative 9.3.) This would restore A.2 (and a smaller
  loss for A.1).
- **L2.** Uniqueness of the translated graph with rho = alpha in W^{3,2}, for ||phi|| small. (Not in VII 11.3;
  IV 5 or a Birkhoff argument.)
- **L3.** Read [H, IX] (the openness of U) and [H, III.4].

## 8. Next steps

1. L1 above. It is the only thing that separates 5.8 from 5.
2. Read [H, IX] and [H, III.4] (publ. IHES 49); then sorries 1 and 2 go.
3. h43's join S should read: "Herman, Ast. 144, VII 11.3. The pair (5, 0.154) follows from the printed
   proofs of 9.3, 9.6, 10.3, 10.5, 11.8 and 11.9 (read and re-derived), the evaluation of r2-g4, and [H, IX] (quoted). The pair
   (5.8, 0.081) follows only if lambda = 1 inside the Schauder map." I did not edit h43 (this leaf edits no other file).
