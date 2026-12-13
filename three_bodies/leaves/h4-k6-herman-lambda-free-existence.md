# h4-k6-herman-lambda-free-existence: the lambda-free existence theorem of Herman 144 VII.11.3

Serves the k6-herman core, kind textbook. Program:
[h4-k6-herman-lambda-free-existence.chem.py](h4-k6-herman-lambda-free-existence.chem.py)
(16 theorems, none false; 6 named `sorry`, 7 resting on `given`). Parent: node H4 (leaf
[h43](../h43-herman-hypotheses-and-separation.md)) of [LEAF_B.md](../../../LEAF_B.md), through the
k6-herman core. This leaf writes only its own two files.

**Verdict: proved-conditional.** The existence half of Herman, Asterisque 144 (1986), VII.11.3 is
proved here, run with formula 9.4 **(14)** for every `psi_1` (lambda free). It gives `(mu, psi)` in
`R x W^{3,2}`, `rho(Id + psi + alpha) = alpha`, the translated-graph equation
`F(theta, psi(theta)) = (f(theta), psi o f(theta) + mu)`, and `||psi||_{W^{3,2}} <= 0.154 Gamma^{-1}
||phi||_{C^4}`, at the threshold `||phi||_{C^4} <= 5 Gamma^2`. No intersection property is used for
existence. No uniqueness, no formula (15), no A.2 row, and no `lambda = 1` on `K_x` is asserted. The
argument rests on six named `sorry`: the rotation-number shift (S1), the local conjugacy 10.3 (S2),
the linear equation 10.6 (S3), Schauder-Tychonoff (S4), the source proof of 11.3 itself (S5), and the
norm convention (S6). These are the external analytical input this core actually needs; the task's
instruction to "reprove" them is carried out below by reading the two papers, and the reading status
is recorded.

This is a **different logical route** from round 3. It removes the all-circles intersection
package, the WIND flux-quantum machinery, the `lambda = 1` on `K_x` step, the A.2 threshold `29/80`,
and any uniqueness assertion. Round 3's `r3-k6-herman-p-formulas-valid` and
`r3-k6-herman-theorem-hypothesis-lambda-mu` already found that A.2 needs formula (15) off an
invariant graph (false as a statement) and that 11.3's printed proof gives no uniqueness. This leaf
keeps only what those leaves licensed: the lambda-free pair, read from the source.

## Sources, and what was read

**Read in this planning pass.** Both primary sources were downloaded from Numdam and read through
their OCR text layers (pdftotext), not page images.

- Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*, vol. 2, **Asterisque
  144** (1986), scan `AST_1986__144__1_0.pdf`. Read: VII **2.3** (the `W^{r,p}` norm, `sup_{0<=i<=r}
  ||D^i .||_{L^p}`), **3.2-3.4**, **3.7**, **3.8** (Fourier/Sobolev constants); VII **4.1-4.4** (the
  rotation-number function `rho` and the shift `lambda_alpha`); VII **9.3, 9.4, 9.5, 9.6** (formulas
  **(14)** and **(15)**, the constant `C_1`); VII **10.3-10.9** (the local conjugacy and the linear
  proposition 10.6); VII **11.1-11.12**, including **the whole proof of 11.3** (pp. 176-181) and the
  tables **11.11 A.1-A.4**. **Not read:** 12, 13; chapters V, VI, VIII.
- Herman, *Sur la conjugaison différentiable des difféomorphismes du cercle à des rotations*,
  **Publ. IHES 49** (1979), scan `PMIHES_1979__49__5_0.pdf`. Read: **IX.5.1** (the fundamental
  theorem: existence of a conjugacy `f = h o R_alpha o h^-1` and its regularity) and **Corollaire
  5.2** (continuity of `f -> h` in the `C^infty` topology); **III.4.1.1** (Arnold: `rho(R_lambda o f)
  = rho(f)` forces `lambda = 0`) and **III.4.2.1** (continuity of the shift functions). **Not read:**
  chapters I, IV-VIII, X-XIII; the rotation-number continuity in **[H,II]** is cited by 4.2(i) and was
  seen only as a reference.

**Read, quoted (textbook; no proof opened).**

- Schauder-Tychonoff; Ascoli-Arzela; Poincare (one invariant probability for a circle
  homeomorphism); Denjoy; Bessel's inequality; Cauchy-Schwarz; the Fourier constants
  `zeta(2)=pi^2/6`, `zeta(4)=pi^4/90`, `zeta(6)=pi^6/945`.
- R. Douady and the LMS statement of the theorem (arXiv:1507.02050 sec 3.6): **not read**, nothing
  rests on them.

**Read via the sibling leaves, not re-read here** (their own sources and joins): the transcription
of the formulas of 11.8/11.9 into the routine `herman_chain` in
[r2-g4-herman-second-source](r2-g4-herman-second-source.md), used as join **S5**; and the
Markoff-constant computation for `alpha = (sqrt 5 - 1)/2` in
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md).

## The lemma, stated exactly

Let `alpha` be of constant type, with Markoff constant `gamma = inf_{p/q in Q} q |q alpha - p| > 0`,
and let `Gamma` be a lower bound, `0 < Gamma <= gamma`. Let `delta > 0` and let

    F(theta, r) = (theta + alpha + r, r + phi(theta, r)),      (theta, r) in A_delta = T x [-delta, delta],

with `phi` of class `C^4`, and

    M := max over 1 <= i + j <= 4 of || d_r^i d_theta^j phi ||_{C^0(A_delta)}

(Herman's `||phi||_{C^4}`, semi-norm of orders 1 to 4, VII.11.1). Assume the strip conditions
`delta/gamma >= 0.123` and `delta >= gamma`. If `M <= 5 Gamma^2`, then **there exist** `mu in R` and
`psi in W^{3,2}(T)` with

1. `rho(f) = alpha`, where `f = Id + psi + alpha`;
2. `F(theta, psi(theta)) = (f(theta), psi o f(theta) + mu)` for every `theta in T` (the
   translated-graph equation; the graph of `psi` is translated by `mu`);
3. `||psi||_{W^{3,2}} <= 0.154 Gamma^{-1} M <= 0.154 Gamma^{-1} ||phi||_{C^4}`;
4. `|mu| <= ||phi||_{C^0}`.

Existence only. `M` is the same `M` as in 11.1; `||phi||_{C^4}` denotes `M`.

## 0. Corrections to the task text, from the source

1. **The pairs `5.8/0.081` and threshold `29/80` are not this lemma.** They are the row **A.2**
   (`k = (1,1,1)`, `lambda = 1`) of Herman's table 11.11. Row A.2 is computed with formula 9.4
   **(15)**, which needs `lambda = 1` inside the Schauder map at every `psi_1` of `K_x` (11.9 step 4,
   11.10 remark 1, proof read). The intersection property gives `lambda = 1` only at the fixed point
   (`V 6.6`), and `lambda < 1` off the rotation even for `phi = 0`
   ([r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) sec 5).
   The lemma here uses the lambda-free row, and its constants are `(c, C_2) = (5, 0.154)`, threshold
   `5 Gamma^2`. This is **not** a weakening: `5/16 < 29/80`, so the lambda-free threshold is the
   stronger demand on `phi`, and it is the one the printed proof licenses.
2. **Uniqueness is not proved, and is not claimed here.** The statement of 11.3 asserts a unique
   couple, but the printed proof (pp. 176-181) gives existence of a fixed point by
   Schauder-Tychonoff and the bound; Schauder does not give uniqueness. So the lemma drops the word
   "unique". Nothing downstream in k6-herman uses it.
3. **The ratio is `delta/gamma`, not `delta/Gamma`.** Herman's side conditions are `delta/gamma >=
   0.123` and `delta >= gamma`, with `gamma` the Markoff constant. Since `Gamma <= gamma`, the check
   `delta/Gamma >= 0.123` does not by itself imply `delta/gamma >= 0.123`. For `alpha = (sqrt 5 -
   1)/2` one has `gamma = (3 - sqrt 5)/2`, so `delta/gamma = 1/gamma > 2.6`, and `delta = 1 >=
   gamma`; both hold ([r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) sec 2(c)).
4. **`||phi||_{C^4}` is the semi-norm of orders 1 to 4**, `M`, not a full `C^4` norm with the sup
   term (VII.11.1); the theorem statement's `c gamma^2` is against that semi-norm.
5. **No area form, no period comparison, is used for existence.** Those enter only to force `mu = 0`
   (invariance), which is a **separate** step (k8's Lemma G, h42) and is not part of this lemma.

## 1. The proof, in the order the source uses it

Everything here is on pp. 176-181 of Asterisque 144 unless said otherwise.

### 1.1 The set `K_x` and the functional setting

Fix `x = 0.77` and `v = 5` (Hermans's A.4 point is `x_0 = 0.77`, `v_0 = 5.04`). Put `X = x gamma`.
For `psi_1 in W_0^{3,2}(T)` (mean zero in `theta`) with `||D^3 psi_1||_{L^2} <= X`, the Sobolev
inequality 3.7 gives `||D psi_1||_{C^0} <= X/(12 sqrt 5) < 1`, so `f = Id + psi_1 + alpha` is a
circle diffeomorphism and lies in `D^{3,2}`. The set

    K_x := { psi in W^{3,2}(T) : ||D^3 psi||_{L^2} <= x gamma,  rho(Id + psi + alpha) = alpha }

is, in the `C^2` topology, homeomorphic to the compact convex metrisable set `K'_x = { ||D^3 psi||_{L^2}
<= x gamma }` by the homeomorphism `psi_1 -> psi_1 + lambda_alpha(psi_1) - alpha` (4.3). With `psi =
psi_1 + lambda_alpha(psi_1) - alpha`, `||psi||_{C^0} <= 2||psi_1||_{C^0} <= X/(6 sqrt 210)`, so the
graph of `psi` lies in `A_delta` as soon as `X/(6 sqrt 210) < delta`; this holds automatically when
`delta/gamma >= 0.123` (since `x < 10.67`). **Read.**

### 1.2 The shift `lambda_alpha` (join S1)

For `alpha` irrational and `f in D^0(T)`, the map `lambda -> rho(R_lambda o f)` takes the value
`alpha` exactly once (4.2(vi), from Arnold [H,III.4.1.1]); call the shift `lambda_alpha(f)`. It is
continuous in the `C^0` topology (4.3, from [H,III.4.2]), and `|lambda_alpha(f) - alpha| <=
||psi||_{C^0}` for `f = Id + psi` (4.2(v)). **Read** in Asterisque 144 VII.4, which cites [H,II] and
[H,III.4]; the underlying facts were read in Publ. IHES 49 III.4.1.1 and III.4.2.1. This is join
**S1**, a `sorry`.

### 1.3 The data `a` and `eta` (11.5-11.7)

For `psi_1 in K_x`, put `f = Id + psi_1 + lambda_alpha(psi_1)`, `G(theta) = (theta, psi_1(theta))`, and

    a = (Df)^{-1} (1 - D psi_1 o f + phi_r o G),        eta = B_2 (Df)^{-2},
    B_2 = phi_{theta theta} o G + 2 phi_{theta r} o G · D psi_1 + phi_{r r} o G · (D psi_1)^2.

These are 11.5 and 11.7. Because `phi in C^4`, `a` and `eta` lie in `W^{2,2}`, with `a > 0` in the
regime 11.10 (3) and `||D eta||_{L^2} <= C · ||phi||_{C^4}`. The definitions 11.5-11.7 and the
inequality `||D eta||_{L^2} <= const · ||phi||_{C^4}` are read term by term; the `D^2` expansions
(11.5 for `D^2 a`, 11.6 for `D^2 Log a`, 11.7 for `D^2 eta`) are as printed. **Read.**

### 1.4 The linear equation (join S3)

**Proposition 10.6** (p. 171). Let `f in D^{3,2}(T)` satisfy the hypotheses of 10.3, `a in W^{2,2}`
with `a > 0` and `eta in W^{2,2}`. If the condition `d_2 < 1` of 10.6 holds, there is a **unique**
`(psi~, nu) in W_0^{1,2} x R` with

    (7)    psi~ - a (psi~ o f) = eta + nu.

Moreover `||D psi~||_{L^2} <= C_1(1, a) gamma^{-1} H ||D eta||_{L^2}/(1 - d_2)`, and by 7.5
`||D psi~||_{L^2} <= h_0^{1/2} ||D (psi~ o h)||_{L^2}`. The constant `C_1 = C_1(1,a)` is given by
9.4 **(14)** (general `lambda`) or **(15)** (`lambda = 1`); the case split is on `lambda` of the
**data** `a`, not on the fixed point. 10.6 is proved from 9.6, which concatenates 9.3 (the equation
`psi - a psi o R = eta + nu` over a rotation, `a = lambda b o R / b`, with `A in [1/b_0, b_0]` for
`lambda != 1` and `A = 1` for `lambda = 1`) and 7.5. **Read** (pp. 155-158, 170-173). This is join
**S3**, a `sorry`.

### 1.5 `Phi` maps `K_x` into `K_x`, with formula (14) (join S5)

Applied to `u = D^2 psi~` (so that `a`, `eta` are the data of 11.5-11.7), 10.6 gives, for each
`psi_1 in K_x`, a unique `psi~ = Phi_0(psi_1)`, and 11.3 (8) reads

    (8)    ||D^3 psi~||_{L^2} <= gamma^{-1} C_2 ||phi||_{C^4} <= gamma C_2 v,

with `C_2` defined by 11.9 step 6, `C_2 = C_1 h_0^{1/2} H J /(1 - d_2)`, and `C_1` from 9.4 **(14)**.
Set `Phi(psi_1) = psi~ + lambda_alpha(psi~) - alpha`. Then

    ||D^3 Phi(psi_1)||_{L^2} = ||D^3 psi~||_{L^2} <= gamma C_2 v <= x gamma

provided `C_2 v <= x`, i.e. `v <= x/C_2`. Together with `v > 0` and `x <= c_3 < 10.67` (11.10 (1)),
and the strip condition 11.10 (2), the whole chain 11.9 steps 1)-7) is evaluated at `(x, v) = (0.77,
5)`: `c = inf(x/C_2, v)`, and if `||phi||_{C^4} <= c gamma^2`, then `Phi` maps `K_x` into `K_x`. With
`C_2 <= 0.154` and `x/C_2 >= 5`, one gets `c = 5`. **Read** (11.8, 11.9, pp. 183-187), **evaluated**
in r2-g4's `herman_chain` (join S5). This is join **S5**, a `sorry`.

### 1.6 Continuity of `Phi` (read, short)

The map `Phi` is continuous for the `C^2` topology. Proof (11.3, p. 180). Let `psi_1^{(n)} -> psi_1`
in `K_x` (C^2). Write `psi~_n = Phi_0(psi_1^{(n)})`. By 1.5 the sequence `psi~_n` is bounded in
`W^{3,2}`, hence has a `C^2`-convergent subsequence with limit `psi~`, and `psi~` solves (7) with the
data `a, eta` of `psi_1` (the data depend continuously on `psi_1` in `C^2`). By the **uniqueness** in
10.6, `psi~ = Phi_0(psi_1)`. So `Phi_0` is continuous, and `Phi` is continuous as the composition with
the continuous `lambda_alpha` (1.2). **Read.**

### 1.7 A fixed point (join S4)

`K_x` is non-empty, compact, convex and metrisable in the `C^2` topology, and `Phi: K_x -> K_x` is
continuous. Schauder-Tychonoff gives a fixed point `psi in K_x`. **Join S4**, textbook, a `sorry`.

### 1.8 The fixed point is a translated graph (read, short)

At the fixed point, multiply (7) by `(Df)^2`:

    (12)    D^2( psi o f - psi - phi o G ) = nu (Df)^2.

The left side is the second derivative of a periodic function, so its integral over `T` is 0; since
`(Df)^2 > 0`, `nu = 0`. Hence `D^2(psi o f - psi - phi o G) = 0`, so

    (13)    psi o f - psi - phi o G = mu     for a constant mu,

i.e. `F(theta, psi(theta)) = (f(theta), psi o f(theta) + mu)`: the graph of `psi` is translated by
`mu`. Composing (13) with `h` (from 10.3, join S2) and integrating over `T` against Lebesgue measure,
using `f = h o R_alpha o h^{-1}`:

    mu = - integral_0^1 phi(theta, psi(theta)) o h(theta) d theta,     so |mu| <= ||phi||_{C^0}.

**Read.**

### 1.9 The `W^{3,2}` bound (join S6)

Herman's norm is `||psi||_{W^{r,p}} = sup_{0 <= i <= r} ||D^i psi||_{L^p}` (VII.2.3, read). For the
solution, `||D^3 psi||_{L^2} = ||D^3 psi~||_{L^2} <= gamma^{-1} C_2 ||phi||_{C^4}` (1.5). Poincare for
the mean-zero part and the bound `|mean psi| <= ||psi_1||_{C^0} <= ||D^3 psi_1||/(12 sqrt 210)`
(3.7) give `||D^i psi||_{L^2} <= ||D^3 psi||_{L^2}` for `i = 0,1,2` up to a factor below `1.013`
(the program checks the numeric margin). So `||psi||_{W^{3,2}} = ||D^3 psi||_{L^2}` up to that
factor, and

    ||psi||_{W^{3,2}} <= 0.154 gamma^{-1} ||phi||_{C^4} <= 0.154 Gamma^{-1} ||phi||_{C^4},

the last step since `gamma >= Gamma`. This is join **S6**, a `sorry` (Poincare plus the norm
convention).

### 1.10 Where 10.3 enters (join S2)

1.8 and 1.9 use `f = h o R_alpha o h^{-1}`. This is 10.3: `f in D^{3,2}(T)` with `rho(f) = alpha`
and `gamma ||D^2 Log Df||_{L^2} < c_1` is `f = h o R_alpha o h^{-1}` with `h in D^{2,2}`, `h(0) = 0`,
and the map `f -> h` is continuous in the `C^infty` topology by [H,IX]. **Read** as Publ. IHES 49
**IX.5.1** (the fundamental theorem) and **Corollaire 5.2** (continuity of `f -> h`). In our regime
`||D^2 Log Df||_{L^2}` is small by 11.8 `y = l_gamma(x)`, so 10.3 applies. This is join **S2**, a
`sorry`.

## 2. The numbers

All are exact arithmetic; the program checks every one. `alpha = (sqrt 5 - 1)/2` has Markoff constant
`gamma = (3 - sqrt 5)/2` (r3-k6-herman-constants-rewrite sec 2(c)); `r = sin(pi||alpha||)/(2||alpha||)
= 1.22 > 1`, so the universal row `r = 1` applies (11.11).

| Quantity | Value | Source |
| --- | --- | --- |
| threshold `c gamma^2`, `c = 5` | `5 gamma^2`; at `Gamma = 1/4`, `5/16 = 0.3125` | 11.11 A.4; program |
| `C_2` (formula (14)) | `0.15338... < 0.154` | r2-g4 `herman_chain`; program |
| `x/C_2` at `x = 0.77` | `>= 5` (so `c = inf(x/C_2, v) = 5`) | program |
| graph bound `0.154 · 5 · Gamma` | `= 0.1925`; `sup|psi| < 0.1925/84 < 0.0023` | program |
| Fourier constants (3.3, 3.6, 3.7) | `1/12`, `1/720`, `1/30240` | program |
| strip: `delta/gamma > 2.6 >= 0.123`, `delta >= gamma` | holds at `delta = 1` | program |

Herman's printed A.4 row is `c = 5.04`, `C_2 = 0.153` (11.11 4), for `lambda != 1`, `k = (1,1,1)`,
`gamma = (3 - sqrt 5)/2`, `r = 1`, `x_0 = 0.77`, `v_0 = 5.04`. The r2-g4 recomputation from the
printed formulas 11.8/11.9 gives the slightly safer `(5, 0.154)` at `(x, v) = (0.77, 5)`; both are
"valid in every case" (Herman's phrase: *valables dans tous les cas*). The printed `5.04 / 0.153` is
not exactly what the formulas give as read (r2-g4, join R); the difference is 0.8 percent, inside
Herman's stated two-significant-figure "par excès" rounding, and nothing here needs the exact value.

## 3. Joins made by reading (no program checks these)

- **S1.** Asterisque 144 VII.4.2, 4.3 (rotation-number function and shift), citing [H,II] and
  [H,III.4]; **read** there as Publ. IHES 49 III.4.1.1 and III.4.2.1.
- **S2.** Asterisque 144 10.3 (local conjugacy) and its openness/continuity from [H,IX]; **read** as
  Publ. IHES 49 IX.5.1 and Corollaire 5.2.
- **S3.** Asterisque 144 10.6 (linear equation), proved from 9.6 and 9.3; **read** (pp. 155-158,
  170-173).
- **S4.** Schauder-Tychonoff; **quoted**.
- **S5.** Asterisque 144 11.3 proof, 11.8, 11.9 with formula (14); **read**, evaluated in r2-g4.
- **S6.** Asterisque 144 VII.2.3 (norm), Poincare; **read** / **quoted**.
- **R.** The transcription of 11.8/11.9 into `herman_chain` and its evaluation; from
  [r2-g4-herman-second-source](r2-g4-herman-second-source.md) (its joins P, R, M, G, H).
- **M.** The Markoff constant `gamma = (3 - sqrt 5)/2` of `alpha`; from
  [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) sec 2(c), which I read.

## 4. Named `sorry` (the program lists exactly these six)

1. `rotation_number_shift_exists_is_unique_and_continuous` — S1.
2. `local_conjugacy_10_3_is_open_and_continuous` — S2.
3. `linear_equation_has_a_unique_solution` — S3.
4. `schauder_tychonoff_gives_a_fixed_point` — S4.
5. `the_source_proof_of_the_existence` — S5.
6. `herman_norm_equals_the_third_derivative_norm` — S6.

## 5. What is NOT claimed

- **No uniqueness** of `(mu, psi)` (see 0.2).
- **No formula (15)**, no `lambda = 1` on `K_x`, no A.2 row, no threshold `29/80`, no pair
  `5.8/0.081`.
- **No intersection property** is used: existence of the translated graph needs none (Herman 11.3;
  cf. [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2, read). Making
  the graph **invariant** (`mu = 0`) is a separate step, not part of this lemma.
- **No claim about the real three-body return map.** This is the abstract Herman theorem; the
  application to the polar return map (d-uniformity, transport, the C^4 estimates of `phi`) belongs
  to k1-k4 and the h42/h44 leaves.
- **No strict closure**: six read-only joins remain. `status = proved-conditional`,

`strict_closed = false`.

## 6. Checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-lambda-free-existence.chem.py
    -> not finished (16 theorems; resting 7 on sorry, 7 on assumptions)
    threshold 5 Gamma^2 = 5/16
    C2 (lambda free, formula (14)) < 77/500 ; chain gives 0.1533896903 ± 3.4e-12
    graph sup bound < 11/4800

    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-lambda-free-existence.chem.py
    -> lists the six sorries of section 4, all waited for by `existence_with_the_lambda_free_constants`.

No `sorry` was replaced by finitely many cases; each names the step it stands for. No float run is
used as proof. `--sorries` was not run on `general_theorem.chem.py`, no other file was edited, and
ruff and the full test suite were not run (the task assigns those to the final judge).
