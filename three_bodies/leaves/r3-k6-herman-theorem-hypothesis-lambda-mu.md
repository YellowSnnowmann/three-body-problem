# r3-k6-herman-theorem-hypothesis-lambda-mu: what "lambda = 1, mu = 0" in Herman's table A.2 really is

Serves k6-herman, kind textbook. Program:
[r3-k6-herman-theorem-hypothesis-lambda-mu.chem.py](r3-k6-herman-theorem-hypothesis-lambda-mu.chem.py)
(13 theorems, none false; 3 rest on `sorry`, 1 on a `given`).

**Verdict: reduced. The question as posed is ill-posed, and A.2 splits into two halves.**

1. **The premise is wrong.** In Herman's chapter VII, lambda is not a twist coefficient and mu is not a
   theta-shift in a normal form. Both are numbers read off the *solution graph* (section 1). The twist is
   exactly 1 by the form of F in 11.3. Our F has that form by the definition of r.
2. **mu = 0 is proved by hand** (section 3). In the sense the task asks for: mu is the mean of phi along
   the graph against the invariant measure of f, and the intersection property makes it 0.
3. **lambda = 1 at an invariant graph is proved by hand** (section 4), up to textbook ergodic theory.
4. **lambda = 1 fails on the rest of K_x** (section 5), even for phi = 0. Herman's Schauder map uses the
   lambda = 1 constant (15) on all of K_x in rows A.1 and A.2. Remark 11.10.1 does not license that.
5. **New: the size half of A.2 holds** (section 6). Run the existence step with formula (14). Then at the
   fixed point lambda = 1, so the (15) bound applies to the fixed point itself. At the A.4 point
   (threshold c = 5) this gives **C2 < 0.0835** in place of 0.154. Exact arithmetic in the program.
6. **New: the threshold half of A.2 cannot be had by continuation in Herman's topology** (section 7).
   An a priori bound at fixed points plus a degree argument is the obvious repair. It fails because in
   the C^2 topology every open set of K'_X reaches the top level of K'_X (proved by hand, algebra checked).
   Any such argument needs a bound for Phi at points that are not fixed points, which is the gap again.
7. **Periodicity in r is not needed for A.2** (section 8). k = (1, 1, 1) is always allowed (11.1).

**Corrected statement** (section 10). Under the intersection property, with the threshold of the
lambda-free row, (c, C2) = (5, 0.0835) is licensed by the printed proof. That is 5/16 at Gamma = 1/4,
and a graph about as small as A.2 promises. The threshold 29/80 (c = 5.8) is still not licensed.
Nothing downstream needs it (r3-k6-herman-constants-rewrite, section 3, read).

## Sources, and what I read

**Read in this run.** Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*,
vol. 2, Asterisque 144 (1986), numdam scan `AST_1986__144__1_0.pdf`, through its **OCR text layer**,
not page images:

- VII 9.3 and 9.4 (pp. 156 to 158): the factor A, A = 1 if lambda = 1, the free parameter y, formulas
  (14) and (15). Read.
- VII 11.3, statement and proof (pp. 176 to 181): K_x, K'_x, the homeomorphism psi_1 -> psi_1 +
  lambda_alpha(psi_1) - alpha, equation (7), definition of lambda, Schauder-Tychonoff, continuity of Phi
  by uniqueness. Read.
- VII 11.9 step 4 (p. 186): "if lambda != 1, (14); if lambda = 1, (15)". 11.10 remark 1 (p. 187). Read.
- VII 13.1 (p. 204): lambda = 1 is the only case treated, "since otherwise the circle is normally
  hyperbolic". Read, not used.

**Read in the previous run of this leaf, also OCR layer, not re-read now:** VII 4.5 to 4.9, V 6.6,
11.1, 11.4, 11.10 side conditions, 11.11 A.1 to A.4. The formulas behind `herman_chain` were read from
page images in [r2-g4-herman-second-source](r2-g4-herman-second-source.md) (its joins P, R, M, G, H).

**Not read.** Proofs of 10.3, 10.6, 11.8 and 4.3. Chapters 1 to 6 of VII other than the pages above.

**Repo files read:** r2-g4-herman-second-source (program, lines 1 to 160, and the table rows),
r3-k6-herman-constants-rewrite (sections 3 and 5), r3-k6-herman-intersection-property-on-band
(head and section 1), ROUND2 section G4.

**Quoted, nothing rests on them without a named join:** Poincare (one invariant probability for a
circle homeomorphism with irrational rotation number), Oxtoby (uniform convergence of Birkhoff averages
on a uniquely ergodic system), Denjoy (C^2 with irrational rotation number gives conjugacy to the
rotation), Bessel's inequality. Textbook; no source opened.

**Joins by hand, which no program checks:**

- **T.** My reading of Herman's text from the OCR layer.
- **U.** Poincare, Oxtoby, Denjoy, as above.
- **S.** The Taylor step of section 4.
- **E.** phi = 0 gives a map with the intersection property (exact, homotopic to the identity; 4.7).
- **W.** Bessel: Fourier coefficients of an L^2 function tend to 0. Named sorry.
- **FP.** The a posteriori step of section 6 (Phi(psi) = psi, so the 10.6 bound for lambda(psi) = 1
  applies to psi). Rests on T.
- **P, R, M, G, H** of r2-g4-herman-second-source, inherited for every number taken from `herman_chain`.

## 1. The statement, and what lambda and mu are

Herman 11.3: A_delta = T x [-delta, delta], alpha of constant type with Markoff constant gamma,
F : A_delta -> T x R an embedding of the form

    F(theta, r) = (theta + alpha + r, r + phi(theta, r)),   phi in C^4(A_delta).

If ||phi||_{C^4} <= c gamma^2 (orders 1 to 4, 11.1), there is a unique (mu, psi) in R x W^{3,2}(T) with
f = Id + psi + alpha of rotation number alpha, such that F maps the graph of psi onto the graph of
psi translated vertically by a constant. In the OCR of p. 177 the equation is (1):
psi o f - psi = phi o G + mu, with G(theta) = (theta, psi(theta)). The translation is then by -mu.
The previous run of this leaf wrote it with +mu. The sign does not matter below.

- **The twist is exactly 1.** It is a *form* assumed on F. In our F(theta, r) = (theta + gamma0 + r,
  r + phi) it holds because we *defined* r := (old variable) - n - gamma0. That is a statement about F.
- **mu** is the translation of the graph. Integrate (1) against the invariant probability m of f. The
  left side has integral 0 because m is f-invariant. So

      mu = - integral of phi(theta, psi(theta)) dm(theta).

  **mu is minus the mean of phi along the graph, against the invariant measure.** That is the exact
  sense of the task's "mean of phi along the curve vanishes".
- **lambda** is defined in the proof of 11.3 (p. 179): Log lambda = integral of Log a(h(theta)) d theta,
  with a = (Df)^-1 (1 - Dpsi o f + phi_r o G) and f = h o R_alpha o h^-1. The Log Df part integrates
  to 0, so Log lambda = integral of Log B dm, with **B := 1 - Dpsi o f + phi_r o G**, the derivative of F
  across the graph (section 4). lambda is the geometric mean of the normal multiplier.

**Where lambda enters.** 9.3 solves psi - a psi o R = n + nu with a = lambda b o R / b. If lambda != 1,
the general solution is psi_0 + y A with A = (1 - lambda) L^-1(b) and 1/b0 <= A <= b0. If lambda = 1, A = 1.
Formula (14) is valid for every lambda. Formula (15) is for lambda = 1. 11.11: A.1 and A.2 assume
lambda = 1; A.3 and A.4 do not.

**The hypotheses of A.2 are:** the form of 11.3 (twist 1); k = (1, 1, 1); lambda = 1; the side
conditions of 11.10; gamma <= (3 - sqrt 5)/2 and r >= 1 (r2-g4 join G). mu = 0 is **not** a
hypothesis. It is part of the conclusion, and we need it only to make the graph invariant.

## 2. The question restated

- **Q1 (mu).** Intersection property and a translated graph: is mu = 0? Yes, section 3.
- **Q2 (lambda at the solution).** Invariant graph and intersection property: is lambda = 1? Yes, section 4.
- **Q3 (lambda on K_x).** Is lambda(psi_1) = 1 for every psi_1 in K_x? No, section 5.
- **Q4 (what of A.2 survives).** Which half of A.2 can be licensed without Q3? Sections 6 and 7.
- **Q5 (periodicity).** Does A.2 need phi periodic in r? No, section 8.

## 3. mu = 0 (Q1)

Hypothesis: F has the **intersection property** on A_delta (4.7): every C^0 embedded circle C in A_delta,
homotopic to {r = const}, meets F(C). Let (mu, psi) be as in 11.3 with sup |psi| <= delta.

1. f = Id + psi + alpha has Df = 1 + Dpsi > 0 (|Dpsi| <= x gamma/(12 sqrt 5) < 1, p. 176). So f is a
   homeomorphism of T.
2. As theta runs over T, f(theta) runs over T. So F(C) is the graph of psi translated by -mu.
3. If mu != 0, the two graphs are disjoint, so F(C) misses C. That contradicts the intersection property.
   So mu = 0 and **the graph is F-invariant**. Equivalently, the m-mean of phi along the graph is 0. QED.

The algebra of step 3 is `a_vertical_shift_of_a_graph_misses_it`. sup |psi| <= delta is automatic if
delta/gamma >= 0.123 (p. 177). No area form is used.

## 4. lambda = 1 at an invariant graph (Q2)

Setting: as in 11.3 with the intersection property; psi in C^2 (true for W^{3,2}); f with irrational
rotation number alpha; mu = 0; sup |psi| < delta; B > 0 (condition 3 of 11.10).

**Normal coordinate.** Put s = r - psi(theta). Then theta' = f(theta) + s and
s' = psi(theta) + s + phi(theta, psi(theta) + s) - psi(f(theta) + s). At s = 0 this is 0. Taylor (join S):

    s' = B(theta) s + R(theta, s),   |R| <= K s^2,   K = (1/2) sup |phi_rr| + (1/2) sup |D^2 psi|.

**Step A: the integral of Log Df dm is 0.** Let l be that integral, and suppose l > 0. By Oxtoby (join U),
Log (f^n)' >= n l/2 everywhere for large n. An arc I of length 1/2 then has an image of length
>= e^{n l/2}/2 > 1, but f^n(I) is a proper arc. Contradiction. If l < 0, use f^-1. So l = 0.

**Step B.** h_* Leb = m and Log a = Log B - Log Df, so Log lambda = chi := integral of Log B dm.

**Step C: chi = 0.** Suppose chi > 0. Let L = Log B and S_j = L + L o f + ... + L o f^{j-1}. Choose N with
S_N/N >= chi/2 everywhere (Oxtoby). Put Log w = (S_0 + ... + S_{N-1})/N. Telescoping gives

    B(theta) w(f(theta)) / w(theta) = exp(S_N(theta)/N) >= e^{chi/2} > 1

(`weight_identity_for_n_equal_3` checks N = 3). Let C' = {s = eps/w(theta)}, a C^0 essential circle in
A_delta for small eps. On F(C'): w(theta') s' >= (1 - o(1)) e^{chi/2} eps - K' eps^2 > eps for small eps,
using uniform continuity of w. So F(C') misses C'. Contradiction. chi < 0 is the same with reversed
inequalities. So chi = 0 and **lambda = 1**. QED.

This uses only a C^2 invariant graph, irrational rotation number, B > 0 and the intersection property
near the graph. It replaces the one-line proof of V 6.6. It says nothing about psi_1 that is not invariant.

## 5. lambda = 1 is not automatic on K_x (Q3)

**What 11.3 does.** For each psi_1 in K_x = {psi in W^{3,2} : ||D^3 psi||_{L2} <= x gamma,
rho(Id + psi + alpha) = alpha}, Herman builds a and n from psi_1, solves (7)
D^2 psi~ o f - a D^2 psi~ = n + nu by 10.6 (unique (nu, psi~)), and sets Phi(psi_1) := psi~, shifted back
into K_x. Schauder-Tychonoff on the compact convex K'_x (C^2 topology) gives a fixed point. The bound
Phi(K_x) inside K_x must hold for **every** psi_1. In rows A.1 and A.2 it is computed with (15).

**But V 6.6 needs an invariant circle.** For psi_1 not a solution, nothing makes lambda(psi_1) = 1.

**Proposition (hand proof).** Let phi = 0. F(theta, r) = (theta + alpha + r, r) has the intersection
property (join E). Let f = Id + psi_1 + alpha be a C^2 circle diffeomorphism with rotation number alpha,
not a rotation, 0 < Df < 2. Then lambda(psi_1) < 1.

*Proof.* B = 1 - Dpsi_1 o f = 2 - Df o f. For t in (0, 2), t (2 - t) = 1 - (t - 1)^2 <= 1, with equality
only at t = 1. So Log(2 - t) <= -Log t. Integrate against m, which is f-invariant, and use Step A:
Log lambda = integral of Log(2 - Df) dm <= -integral of Log Df dm = 0. Equality forces Df = 1 on the
support of m, which is all of T (Denjoy, join U). QED.

Pointwise algebra: `two_minus_t_times_t_is_at_most_one`, `..._below_one_off_one`. The integral step is
the sorry `lambda_one_is_not_automatic_on_k_x`. Float check (evidence, not proof): for
f = theta + alpha + eps cos(2 pi theta) + c(eps), the orbit average of Log B is -0.0079 at eps = 0.02,
close to -(2 pi eps)^2/2.

**Consequence.** The printed proof uses (15) at points with lambda < 1, where 9.3 gives A != 1 and only
(14). So A.1 and A.2 are not licensed by remark 11.10.1. A.3 and A.4 use (14) and are licensed.

## 6. The size half of A.2 holds a posteriori (new)

The table entry A.2 claims two things: a threshold c = 5.8 (existence) and a size C2 = 0.081 (the
bound on the graph). The gap of section 5 is in the existence step. The size bound can be had anyway.

**Proposition.** Take the hypotheses of 11.3 at the A.4 replacement point of r2-g4: k = (1, 1, 1),
gamma <= (3 - sqrt 5)/2, r >= 1, x = 0.77, v = 5, ||phi||_{C^4} <= 5 gamma^2, the strip condition,
and the intersection property on A_delta. Then the invariant graph psi satisfies

    ||D^3 psi||_{L2} <= 0.0835 gamma^-1 ||phi||_{C^4}.

*Proof.*

1. *Existence.* With (14) for every psi_1, Phi maps K_x into K_x and has a fixed point psi
   (r2-g4-herman-second-source: C2 < 0.154 and x >= 5 C2; joins P, R, M, G, H).
2. *Translated graph.* By pp. 180 and 181, the fixed point solves (1) for some mu (join T).
3. *Invariance.* By section 3, mu = 0. By section 4, lambda(psi) = 1. Section 4 needs psi in C^2,
   B > 0 and sup |psi| < delta, all part of 11.3's side conditions.
4. *A posteriori bound (join FP).* Phi(psi) is the unique solution of (7) with the data a, n of psi
   (10.6). Since lambda(psi) = 1, 9.3 gives A = 1 and the constant C1 of (15). All other inputs of 10.6
   and 11.8 (f0, y, h0, b0, A, A', J) are bounds valid for every psi_1 in K_x, so for psi too. Condition 6
   of 11.3 (d2 < 1) holds with this C1. So ||D^3 Phi(psi)|| <= gamma^-1 C2^(15) ||phi||_{C^4}, with
   C2^(15) the value of 11.9 step 6 with (15) at x = 0.77, v = 5 and the same h0 bound 1.0094545.
5. Phi(psi) = psi. The program computes C2^(15) in exact arithmetic: **0.0834 < C2^(15) < 0.0835**, with
   all side conditions of 11.10 true and d2 < 0.15
   (`a_posteriori_c2_with_lambda_one_at_the_a4_point`). QED.

**What this gives.** With threshold 5/16 at Gamma = 1/4 (unchanged), the graph is about 0.54 times the
size the (5, 0.154) pair gives. It is close to the A.2 size 0.081. It does not give the A.2 threshold.

**What it rests on.** FP is a reading of Herman's structure: the bound of 10.6 is for the solution of
(7) with given data a, n, and the case split of 9.3 is on lambda of those data. I read that in 9.3,
9.4, 11.3 and 11.9 step 4 (OCR). I did not read the proof of 10.6 itself. If 10.6 used lambda of some
other function, FP would fail. I saw no sign of that.

## 7. The threshold half: continuation does not repair it (new)

**The obvious repair.** Let F_t have phi_t, t in [0, 1], with phi_0 = 0, phi_1 = phi and each F_t having
the intersection property. Any fixed point of Phi_t is an invariant graph. By section 6, step 4, it
satisfies the (15) bound, so it lies strictly inside K'_x if ||phi_t|| < 5.8 gamma^2 (A.2 numbers).
Leray-Schauder or the fixed-point index would then carry the fixed point of Phi_0 = 0 to t = 1.

**Why it fails in Herman's setting.** The index needs: an ANR Y (here a compact convex set K'_Z, C^2
topology) containing Phi_t(cl U); a set U open in Y; Phi_t defined and continuous on cl U; no fixed point
on the boundary of U. The a priori bound would say "no fixed point on the boundary". But:

**Lemma O.** Let 0 <= x < X. In K'_X = {psi in W^{3,2} : ||D^3 psi||_{L2} <= X gamma} with the C^2 topology,
every neighbourhood of every psi in K'_x contains a point of K'_X outside K'_x.

*Proof.* Let eta_n(theta) = kappa n^-3 sin(2 pi n theta). Then D^3 eta_n = -kappa (2 pi)^3 cos(2 pi n theta)
has the same L^2 norm s = kappa (2 pi)^3 / sqrt 2 for every n (`a_fast_wiggle_keeps_its_third_derivative`).
The C^2 norm of eta_n is at most kappa (2 pi)^2 / n -> 0 (`a_fast_wiggle_is_small_in_c2`). Choose kappa so
that s^2 = (x^2 + X^2) gamma^2 / 2 - ||D^3 psi||^2. This is positive (`the_wiggle_size_is_real`). Then

    ||D^3 (psi + eta_n)||^2 = ||D^3 psi||^2 + s^2 + 2 <D^3 psi, D^3 eta_n>.

The cross term tends to 0 by Bessel (join W, sorry `bessel_cross_term_tends_to_zero`). Once it is below
(X^2 - x^2) gamma^2 / 4 in size, the sum lies strictly between (x gamma)^2 and (X gamma)^2
(`the_wiggled_point_leaves_k_x`, `the_wiggled_point_stays_in_k_big_x`). So psi + eta_n is in K'_X, not in
K'_x, and tends to psi in C^2. QED.

Apply O repeatedly, from a point of U with norm below x gamma: U contains points of K'_Z with
||D^3|| as close to Z gamma as we like. So cl U reaches the top level of Y, and Phi_t must map such
points back into K'_Z. Those points are not fixed points. The a priori bound says nothing about them. The
only bound I have there is (14), and then the threshold is again the lambda-free one. With Y = K'_Z and
U = Y, the index argument is just Schauder at level Z with (14).

**Norm topology does not help.** In the W^{3,2} norm the strict ball is open, but then Phi must be compact
in that norm. It is not, as far as I can see: a and n are only W^{2,2} for psi_1 in W^{3,2}, and solving
(7) with a constant-type alpha loses one derivative, so psi~ is only W^{3,2}. No gain, so no compactness.
This is a sketch (it rests on the regularity of 10.6, not read), not a proof that no compact version exists.

**Also open, and not needed if the above fails:** a path F_t with the intersection property for each t.
For our F the straight path t phi does not keep the invariant form a dlambda ^ dr, so the intersection
property along it is not free (r3-k6-herman-intersection-property-on-band, (i) and (ii)).

**Reduced open statement (L).** There is a level Z and, for the A.2 numbers (x, v) = (0.47, 5.8), a set U
open in K'_Z (C^2 topology) containing 0, such that Phi_t maps cl U into K'_Z for all t. By Lemma O this
needs a bound for Phi_t at non-invariant psi_1 near the top level of K'_Z. That is the lambda = 1 bound
off the solution in a weaker form, the sorry `schauder_map_with_lambda_one_on_all_of_k_x`. I found no
proof, and I do not claim A.2 is false.

**Why a quick rescale also fails** (previous run). Replacing a by a/lambda(psi_1) makes lambda = 1 on K_x,
but a fixed point then solves a different equation. The integration step on p. 181 that recovers (1)
needs lambda(psi) = 1 already. Circular as it stands.

## 8. Periodicity in r (Q5)

- 11.1: for phi in C^4(A_delta) one may always take k = (1, 1, 1). If phi is 1-periodic in r, k = u =
  (1/4, 1/32, 1/192) (3.8). A.1 uses u; **A.2 uses k = (1, 1, 1)**.
- So A.2 needs **no** periodicity in r. A.1 (and LMS c1 = 14) need it.
- Nothing in A.2 needs an area form, a normalisation of phi in the mean, or phi(theta, 0) = 0. mu = 0 is
  a conclusion (section 3), not a hypothesis.

## 9. What the program checks

    uv run chemlean three_bodies/leaves/r3-k6-herman-theorem-hypothesis-lambda-mu.chem.py
    -> not finished (13 theorems; resting 3 on sorry, 1 on assumptions)

- `two_minus_t_times_t_is_at_most_one` (rests on its `given` t < 2), `..._below_one_off_one`.
- `weight_identity_for_n_equal_3`, `a_vertical_shift_of_a_graph_misses_it`.
- `a_posteriori_c2_with_lambda_one_at_the_a4_point`: exact arithmetic through `herman_chain` of the
  second-source program (by `use`). Both chains, (14) and (15), meet all side conditions. C2 is below 0.154
  with (14), and between 0.0834 and 0.0835 with (15).
- `a_fast_wiggle_keeps_its_third_derivative`, `a_fast_wiggle_is_small_in_c2`, `the_wiggled_point_leaves_k_x`,
  `the_wiggled_point_stays_in_k_big_x`, `the_wiggle_size_is_real`: the algebra of Lemma O.

`--sorries` lists three:

1. `lambda_one_is_not_automatic_on_k_x`: the integral step of section 5 (join U).
2. `schauder_map_with_lambda_one_on_all_of_k_x`: statement L of section 7. **The open item.**
3. `bessel_cross_term_tends_to_zero`: textbook (join W).

The second-source chain itself rests on that leaf's joins, which are not sorries in its program.

**A chemlean observation, not acted on.** Written with `given(big + 4 * c > 0, ...)`, the inequality
lemmas of Lemma O failed with counterexamples that break the `given`. The failures moved between
theorems from run to run: the first such theorem in a file failed, and identical later copies passed.
This is a refusal, not a false pass. I checked that a false variant is still rejected. So I wrote the
lemmas without `given`, as identities in free parameters (x2 = g2 + d^2, cross term
(big/4)(1 - q)/(1 + q) with q > 0). The chemlean checkout was not touched. Someone should look at it there.

I did not run `--sorries` on `general_theorem.chem.py`, changed no other file, and ran no ruff or
full test suite (as instructed).

## 10. Corrected statements

**The task's three claims.**

1. *Wrong as stated.* A.2 is not "twist coefficient = 1 and theta-shift mu = 0". The twist is 1 by the
   form of F (true for our F, by definition of r). lambda and mu are properties of the solution graph.
   A.2 is the row "k = (1, 1, 1), lambda = 1".
2. *True, proved here.* If F has the intersection property on A_delta, and (mu, psi) is as in 11.3 with
   sup |psi| < delta and B > 0, then mu = -(m-mean of phi along the graph) = 0 (section 3) and lambda = 1
   (section 4). These are facts about the solution, not about K_x.
3. *True.* A.2 needs no periodicity in r.

**What is licensed now, for every F of the 11.3 form with the intersection property on A_delta** (modulo
the joins listed, and r2-g4's P, R, M, G, H): if ||phi||_{C^4} <= 5 gamma^2 (5/16 at Gamma = 1/4),
there is an invariant graph with rotation number alpha and ||D^3 psi||_{L2} <= 0.0835 gamma^-1
||phi||_{C^4}.

**What is not licensed:** the threshold 5.8 gamma^2 (29/80). It needs statement L.

**Effect on k6-herman.** Keep the threshold 5/16, as r3-k6-herman-constants-rewrite recommends. Where the
size of the graph matters, C2 = 0.154 may be replaced by 0.0835, citing section 6 of this leaf, with join
FP. I edited no other file. The r2-g4 sorry `no_area_form_needed_but_intersection_property_gives_mu_zero`
is now: mu = 0 (proved, section 3), lambda = 1 at the solution (proved up to U and S, section 4), and the
threshold half of the lambda = 1 rows (open, L).

## 11. Next steps, smallest first

1. Read the proof of 10.6 as page images, to check join FP: that the case split of 9.3 is on lambda of
   the data of psi_1.
2. Look for a bound on Phi(psi_1) at lambda(psi_1) close to 1 that tends to (15). A is (1 - lambda)
   L^-1(b). Its mean is the mean of b, and its oscillation is (1 - lambda) times L^-1 of b minus its mean.
   A rough hand estimate makes the oscillation of order x z b0, not small. So I expect no gain, but it is
   not checked.
3. Rüssmann 1970, which Herman quotes for the lambda = 1, k = u case: does it have the same step? Not read.
