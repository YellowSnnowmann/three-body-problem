# h4-k6-herman-seminorm-and-embedding: Herman's C^4 seminorm, the h43 estimate, and the embedding of A_1

Serves the k6-herman core, kind interface/reduction. Program:
[h4-k6-herman-seminorm-and-embedding.chem.py](h4-k6-herman-seminorm-and-embedding.chem.py)
(22 theorems, none false; 3 named `sorry`). Parent: node H4 (leaf
[h43](../h43-herman-hypotheses-and-separation.md)) of [LEAF_B.md](../../../LEAF_B.md), through the
k6-herman core. This leaf writes only its own two files.

**Verdict: proved-conditional, not strictly closed.** The lemma is an exact reconciliation. Every
step of it is shown; the only steps not shown are three reads, and no open reduction remains.

1. Herman's `C^4` quantity in 11.3 is the **seminorm** `N_4(phi) = max_{1 <= i+j <= 4}
   ||d_r^i d_theta^j phi||_{C^0}`, with **no `C^0` term** (read from the page image of 11.1, printed
   p. 174, this run). h43 controls `phi` in the recursive `C^4` norm `R` (a **sum**, with the `C^0`
   sup). The inclusion runs the right way: `N_4 <= R`.
2. The estimate `N_4(phi) <= C p^(K-3)` is **derived here** from h43 section 4's decomposition
   `phi = P1 + P2`. New this pass: the same derivation bounds `R(P1) + R(P2)`, and since `R >= N_4`
   **and** `R >= ||phi||_{C^0}`, the **seminorm bound and the `C^0` bound both follow from the one
   estimate**. The inclusion is therefore independent of which `C^4` convention h43 intends.
3. This pass adds the obstruction the earlier leaf only gestured at, as an exact statement on the
   **Lemma-B route**: **the theorem's own hypothesis does not reach Join E through Lemma B.** Lemma B
   turns `N_4 <= c gamma^2` into the order-1 sum `<= 2 c gamma^2`; at `gamma = 1/4` this is `0.63 <
   1`, but at the actual `gamma = g_0` it is `1.47 > 1`. So the leaf imposes the **stronger**
   threshold `N_4 <= 5/16` (checked to lie inside the printed `A.4` demand `5.04/16 = 0.315`), which
   gives the order-1 sum `<= 2 . 5/16 = 5/8 < 1` and the embedding.

Both hypotheses of Herman 11.3 (`F` a `C^4` embedding of the exact form; `N_4(phi) <= c gamma^2`)
hold for the physical return map, for `p <= p_0`, at the **licensed** constants: the printed
theorem's own headline `(c, C_2) = (5.04, 0.153)` (`delta >= gamma`, printed p. 176, pointing at
table row 11.11 4). This leaf uses the conservative rounding `(5, 0.154)` and the threshold `5/16`.
No comparison of `1/4` with `29/80` is used. The status is **proved-conditional** because the base
reads are joins made by reading and no second agent has checked the whole (section 9). There is no
`sorry` that stands for a dropped case, and no open reduction.

## Sources, and what I read

**Read as page images this run.** Herman, *Sur les courbes invariantes par les diffeomorphismes de
l'anneau*, vol. 2, **Asterisque 144** (1986), numdam scan `AST_1986__144__1_0.pdf` (printed page `N`
= PDF page `N + 1`), at `/home/ubuntu/dl-h4/src/ast-144.pdf`. Opened this run:

- printed **p. 174** (PDF 175): section **11.1** — the norm/seminorm definition and the `k`-vector
  (quoted verbatim in section 2 below);
- printed **pp. 175-176** (PDF 176-177): **11.2** (the reduction to the invariant-curve theorem) and
  the statement of **11.3**, the *theoreme de la courbe translatee*, with the printed headline pair
  `c = 5,04`, `C_2 = 0,153` for `delta >= gamma`;
- printed **p. 177** (PDF 178): the side condition (1) `xy/(6 sqrt 210) < delta`, "automatiquement
  verifiee si `delta/gamma >= 0,123`", and the equations (2), (3), (4);
- printed **pp. 176-180** (PDF 177-181): the printed proof opening of 11.3 (the Schauder set `K_x`,
  the map `Phi`, Schauder-Tychonoff, the fixed point);
- printed **p. 187** (PDF 188): the constants `C_1` (cases `lambda != 1` and `lambda = 1`), `d_2`,
  `C_2`, `c = inf(x/C_2, v)`, the conditions **11.10** 1)-4), and **remark 1** ("si le
  diffeomorphisme `F` a la propriete d'intersection, alors on a necessairement `lambda = 1`");
- printed **pp. 188-190** (PDF 189-191): the numerical table **11.11** rows A.1 to A.4.

The statement, the definition, the conditions and the rows are transcribed below from those images,
not from another leaf.

**Read in full, in the worktree.** [h43-herman-normal-form](h43-herman-normal-form.md) (the form of
the map and the estimate's chain); [r2-g4-embedding-injective](r2-g4-embedding-injective.md) (the
statement and its hand proof); [r2-g4-c4-composition-bound](r2-g4-c4-composition-bound.md) (its J3
defines the recursive norm `R`, its sec 4 is the chain of section 4 below);
[r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) (the same chain with
explicit constants; its sec 4 gives `N_4` directly);
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) (constant bookkeeping);
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) (the exact rescaling `nu = p^3 d^(3/2)`,
used in section 8); [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md)
(the lambda-free theorem with the seminorm `M` and the pair `(5, 0.154)`);
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) (the
`lambda = 1` obstruction to row A.2).

**Read through a sibling.** The recomputation of `(5, 0.154)` from the printed 11.8/11.9
([r2-g4-herman-second-source](r2-g4-herman-second-source.md), join **P**). Only `c > 0` and the
number `5` are used from it.

**Not read.** The proofs of 10.3 and of chapters V, VI, VIII; the IHES 49 memoir. Nothing in this
leaf rests on them.

## 1. What the lemma must show

Herman 11.3 applies to `F` if two things hold:

- **(H-form)** `F : A_delta -> T x R` is a `C^4` **embedding** (a *plongement*) of
  `A_delta = T x [-delta, delta]`, of the exact form `F(theta, r) = (theta + alpha + r, r + phi)`.
- **(H-small)** `N_4(phi) <= c gamma^2`, `N_4` the seminorm of 11.1, `gamma` the Markoff constant.

This leaf shows both for the physical return map, for `p` small. It does not prove 11.3 itself
(that is [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md)).

## 2. The seminorm, quoted from the source (11.1)

Section **11.1**, printed p. 174, read as a page image this run, verbatim in substance: for `delta >
0` and `A_delta = T x [-delta, delta]`, `C^k(A_delta)` carries the norm `||phi||_{C^0} = max|phi|`
for `k = 0`, and for `k >= 1` the **semi-norm**

    ||phi||_{C^k} = sup_{1 <= i+j <= k}  max_{A_delta} | (d^(i+j) / (d theta^i d r^j)) phi | .

**It has no `C^0` term, and it is a maximum over the mixed partials of orders 1 to k.** For `k = 4`,

    N_4(phi) := ||phi||_{C^4} = max_{1 <= i+j <= 4} || d_r^i d_theta^j phi ||_{C^0(A_delta)} .

There are `n + 1` pairs `(i,j)` at order `n`, so `2 + 3 + 4 + 5 = 14` partials (program
`the_seminorm_ranges_over_fourteen_mixed_partials`).

The page also defines a vector `k = (k_1, k_2, k_3)`, `1 >= k_1 >= k_2 >= k_3 > 0`, with
`||phi||_{C^{4-j}} <= k_j ||phi||_{C^4}` for `1 <= j <= 3`; **one may always take `k = (1, 1, 1)`**
(the seminorm is increasing in `k`, so `N_{4-j} <= N_4`), and for `phi` **periodic in `r`** one may
take `k = (1/4, 1/32, 1/192)` (3.8). **We use `k = (1,1,1)`; the physical `phi` is not periodic in
`r`, so the periodic constants belong to row A.1 and are not ours** (section 7).

h43 and [r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) instead work
with the **recursive** `C^4` norm of [r2-g4-c4-composition-bound](r2-g4-c4-composition-bound.md) J3:

    R(phi) = ||phi||_{C^0} + sum_i || d_i phi ||_{C^3},
    ||f||_{C^k} = sup|f| + sum_i || d_i f ||_{C^(k-1)},   ||f||_{C^0} = sup|f|.

Expanded, `R(phi)` is the `C^0` sup **plus the sum** over every mixed partial of orders 1 to 4 of
its `C^0` sup, with the multiplicities the recursion produces. So `R` is a **sum of sup norms plus a
nonnegative `sup|phi|`**, while `N_4` is a **max over a subcollection of those same sup norms**.

## 3. Lemma A, and the robustness of the inclusion

**Lemma A.** For every `phi in C^4(A_delta)`: `N_4(phi) <= R(phi)` **and** `||phi||_{C^0} <= R(phi)`.

*Proof.* `N_4(phi)` is the maximum of a finite set of nonnegative numbers, each a summand of
`R(phi)`; a maximum of nonnegative summands is at most their sum, and the extra `sup|phi| >= 0`
term and the multiplicities only increase `R`. `||phi||_{C^0} = sup|phi|` is the added summand. QED.
Program `the_recursive_c4_norm_dominates_the_seminorm`.

**Lemma A'** (subadditivity). `R` is a norm on `C^4`, so `R(phi) <= R(P1) + R(P2)` when
`phi = P1 + P2`. Program `the_recursive_norm_is_subadditive`.

**Robustness.** Section 4 bounds `R(P1) + R(P2) <= C p^(K-3)`. Lemmas A and A' then give, at once,

    N_4(phi) <= C p^(K-3),    R(phi) <= C p^(K-3),    ||phi||_{C^0} <= C p^(K-3).

So the physical `phi` is small in the seminorm, in the recursive norm **and** in the `C^0` sup, from
the one estimate. This is new over the round-4 leaf, which used Lemma A only as a fallback; it means
the inclusion does not depend on the seminorm-vs-norm reading of 11.1. Program
`the_estimate_bounds_the_seminorm_the_recursive_norm_and_the_sup`.

**Direction.** If the theorem had asked for the recursive norm and h43 had bounded the seminorm
only, `R` could exceed `N_4` by up to the number of terms and the theorem would not follow. The
inclusion that holds is `N_4 <= R`, the harmless direction; the robustness remark shows the
distinction is moot here because section 4 bounds `R` directly.

## 4. The estimate `N_4(phi) <= C p^(K-3)` from h43 section 4

**Setup (h43 sections 1 to 4, read).** In the chart `(lambda, t)` the section return is
`G(lambda, t) = (lambda + omega~, t + tau)`. Put `W = p^3 omega~`; define `r(lambda, t) = omega~ - n
- gamma_0`, with `n` chosen so `|r| <= 2` lies in the band `3d <= t <= 4d`. On `|r| <= 2` the map
`(lambda, t) -> (lambda, r)` is a `C^5` diffeomorphism; write its inverse `(lambda, r) -> (lambda,
T(lambda, r))`, and its norm is free of `p` (r2-g4 sec 3/4). Split `W = a(t) + b(lambda, t)`,
`a(t) = p^3 omega_m(t, z_*(t))`.

**h43 section 4 decomposition.** With `lambda_+ = lambda + gamma_0 + r` (mod 1), `t = T(lambda, r)`,
`tau^ = tau(lambda, T)`,

    phi = P1 + P2,
    P1 = p^-3 [ W(lambda_+, T + tau^) - W(lambda_+, T) ] = p^-3 tau^ Q,
         Q(lambda, r) = integral over s in [0,1] of W_t(lambda_+, T + s tau^),
    P2 = p^-3 [ b(lambda_+, T) - b(lambda, T) ] .

**Base reads (J2; the only inputs, taken as read).**

- (i) `tau^ = tau o Phi_0`, `Phi_0 = (lambda, T)`. Since `Phi_0` is `C^4` with norm free of `p` and
  `||tau||_{C^4} <= C p^N` (h43 R1, sec 2), the composition bound gives `||tau^||_{C^4} <= C p^N`.
- (ii) `b = W - a` is `C^5` with `||b||_{C^5} <= C p^K` for every fixed `K` (h43 R2, R3, sec 2).
- (iii) `W` is `C^5` with `||W||_{C^5} <= M` free of `p` and `W_t >= mu > 0`; hence `Q`, an integral
  of the `C^4` function `W_t` composed with `(lambda, r) -> (lambda_+, T + s tau^)`, is `C^4` with
  `||Q||_{C^4} <= C(M, mu, d)` free of `p` (r2-g4 sec 4; `W in C^5` is exactly what makes `Q in
  C^4`).
- (iv) `lambda_+ - lambda = gamma_0 + r` is bounded by `2` on `|r| <= 1`; the mean value theorem in
  the `lambda`-slot gives `b(lambda_+, T) - b(lambda, T) = (gamma_0 + r) integral_0^1
  (d_lambda b)(lambda + s (gamma_0 + r), T) ds`, and `||d_lambda b||_{C^4} <= ||b||_{C^5} <= C p^K`.

**The bound.** The seminorm is subadditive at a fixed order (`|d^k (P1 + P2)| <= |d^k P1| + |d^k
P2| <= N_4(P1) + N_4(P2)`; program `the_seminorm_is_subadditive_at_a_fixed_order`), and Lemma A
bounds each piece by its recursive norm:

    N_4(phi) <= N_4(P1) + N_4(P2) <= ||P1||_{C^4,rec} + ||P2||_{C^4,rec} .

By (i) and (iii) and the Leibniz bound `||fg||_{C^4,rec} <= 2^4 ||f|| ||g||`,

    ||P1||_{C^4,rec} <= p^-3 . 2^4 . ||tau^||_{C^4} . ||Q||_{C^4} <= 16 p^-3 . C p^N . C'
                     = C_1 p^(N-3) .

By (ii) and (iv), with `|gamma_0 + r| <= 2`,

    ||P2||_{C^4,rec} <= p^-3 . 2 . ||d_lambda b||_{C^4} <= 2 p^-3 . C p^K = C_2 p^(K-3) .

Hence `N_4(phi) <= (C_1 + C_2) p^(K-3) = C p^(K-3)`, `C = C(M, mu, d, gamma_0)` free of `p` (the
`d`-dependence is section 8). With `K >= 4` this is at most `C p`. The one factor `p^-3` is the
prefactor of `phi`, **paid once** (h43 sec 6; program
`one_inverse_cube_is_paid_once_not_per_derivative`). **Named sorry
`the_h43_estimates_are_taken_as_read` stands for the base reads (i) to (iv).**

## 5. Lemma B, the embedding, and the exact obstruction

`theta` is h43's `lambda`; they are the same variable, and `d_r` is the same in both charts.

**Lemma B.** For every point of `A_delta`: `|d_theta phi| + |d_r phi| <= 2 N_4(phi)`.

*Proof.* `d_theta phi` and `d_r phi` are the mixed partials of orders `0+1` and `1+0`, both in the
max defining `N_4`; each is at most `N_4` in sup norm; the sum of two numbers each at most `N_4` is
at most `2 N_4`. QED. Program `the_first_order_sum_is_at_most_twice_the_seminorm`.

**Join E (read proof).** [r2-g4-embedding-injective](r2-g4-embedding-injective.md): if `phi` is
`C^1` on `A_1` and `sup(|d_theta phi| + |d_r phi|) <= eps` with `eps < 1`, then `F(theta, r) =
(theta + gamma_0 + r, r + phi)` is `C^1`, its differential is invertible (`det DF = 1 + phi_r -
phi_theta >= 1 - eps > 0`), it is injective, and hence an embedding on `A_1`. The proof works for
every `eps < 1`, not only `eps <= 1/4` (its remark). The injection step lifts to `S = R x [-1,1]`,
supposes `F(x) = F(y)`, and with `dt = t - t'`, `dr = r - r'`, `|dt| <= 1/2`, `dt + dr = k in Z`,
uses the mean value inequality `|phi(x) - phi(y)| <= eps max(|dt|,|dr|)` from Lemma B's bound;
`|dr| <= eps m` with `m = max(|dt|,|dr|)`; if `m = |dr|` then `dr = 0` (as `eps < 1`); if `m = |dt| >
|dr|` then `|k| <= 1/2 + eps/2 < 1`, so `k = 0` and `dt = -dr`, contradicting `|dt| > |dr|`; hence
`dt = dr = 0`. Its joins J1 to J3 are textbook (mean value inequality on a convex set; a continuous
bijection from a compact space onto a Hausdorff space is a homeomorphism).

**The obstruction on the Lemma-B route (new).** The theorem's hypothesis alone does **not** reach
Join E through Lemma B. Lemma B turns `N_4(phi) <= c gamma^2` into the order-1 sum
`<= 2 c gamma^2`, and with the printed `c = 5.04`:

- at `Gamma = 1/4` the demand is `5.04/16 = 0.315`, so `2 c Gamma^2 = 0.63 < 1`, and Join E would
  apply **there**;
- at the actual `gamma = g_0 = (3 - sqrt 5)/2` the theorem's demand is `c gamma^2` and `2 c gamma^2
  = 1.47 > 1`, so Join E's sufficient condition `eps < 1` is **not reached through this route**.

Program `the_theorem_hypothesis_alone_misses_join_e_at_the_markoff_gamma` checks both numbers. This
is what the leaf needs: the Lemma-B route from the hypothesis stops short, so the leaf imposes the
**stronger** threshold

    N_4(phi) <= 5/16,     5/16 = 5 . (1/4)^2 <= 5 . g_0^2 <= 5.04 gamma^2 ,

which is a demand strictly inside the printed `A.4` demand `5.04/16 = 0.315` at `Gamma = 1/4`
(programs `five_sixteenths_is_at_most_five_gamma_squared` and
`five_sixteenths_lies_inside_the_printed_a4_threshold`). This is legitimate because `N_4(phi) -> 0`:
choose `p <= p_0` with `C p_0^(K-3) = 5/16`, then `N_4(phi) <= 5/16`. By Lemma B,

    sup_{A_1}( |d_theta phi| + |d_r phi| ) <= 2 N_4(phi) <= 2 . (5/16) = 5/8 < 1 .

Join E applies with `eps = 5/8 < 1`, and since `phi` is `C^4`, `F` is a `C^4` embedding of `A_1`.
Program `the_threshold_itself_gives_the_embedding_bound`. This sharpens the earlier leaf, which chose
`p_0` with `C p_0^(K-3) = 1/8` to reach the literal `1/4`; r2-g4's remark makes that unnecessary, and
the theorem's minimum viable threshold is not the theorem's hypothesis but `1/2`. The same estimate
gives `sup|phi| <= R(phi) <= 5/16 < 1/2`, so the image lies in `|r| <= 3/2` (available, not needed
for 11.3).

## 6. The exact inclusion, and the comparison that is not used

The round-3 intersection-property leaf withdrew an earlier comparison of `1/4` with `29/80`. This
section replaces it by the exact statements. The two bounds act on **different functionals**:

| Bound | Functional | Where |
|---|---|---|
| `1/4` | `sup( |d_theta phi| + |d_r phi| )`, a **sum** of the two order-1 partials | r2-g4 |
| `5/16` (or `29/80`) | `N_4(phi) = max_{1 <= i+j <= 4} ||d_r^i d_theta^j phi||_{C^0}`, a **max over orders 1 to 4** | Herman 11.3 |

So `1/4` is neither stronger nor weaker than `29/80`; the numbers are not comparable as bounds on one
quantity.

**(a) Max implies sum (valid).** `N_4(phi) <= T` gives `|d_theta phi| + |d_r phi| <= 2 T`. With `T =
5/16` this is `5/8 < 1`; with `T = 29/80` it is `29/40 < 1`. Either threshold already implies r2-g4's
injection condition with `eps = 2T < 1`. Programs `two_times_the_a2_threshold_is_below_one`, and the
`5/16` case above.

**(b) Sum does not imply max (the comparison fails).** A bound on the order-1 sum says nothing about
orders 2, 3, 4. Explicit counterexample: `phi(r) = r^4 / 16` on `A_1` has `d_theta phi = 0`,
`d_r phi = r^3 / 4`, so `sup_{|r| <= 1}(|d_theta phi| + |d_r phi|) = 1/4` (at `r = 1`), meeting the
injection bound `1/4`; but `d_r^4 phi = 24/16 = 3/2`, so `N_4(phi) = 3/2 > 5/16`. Hence the
injection bound alone does **not** give the theorem's seminorm hypothesis. Programs
`the_quartic_counterexample_has_small_first_derivative_and_large_fourth`,
`the_quartic_first_derivative_is_at_most_one_quarter_on_the_unit_interval`.

**What is true for the physical map.** h43's estimate makes `R(phi) -> 0`, hence the max, the sum and
`sup|phi|` are all small for the same `p <= p_0`. The reconciliation is not "compare `1/4` with
`29/80`" but: **both bounds follow from the one estimate; the theorem's norm is the max and the
injection bound is the sum; the max controls the sum, not conversely.**

## 7. Application to Herman 11.3, and the constants

**Theorem (Herman 144 VII.11.3, statement read from printed pp. 175-176 as page images this run,
not its proof).** Let `delta > 0`, `alpha` of constant type with Markoff constant `gamma = inf_{p/q
in Q} q^2 |alpha - p/q| > 0`, and `F : A_delta -> T x R` a **plongement** of the form `F(theta, r) =
(theta + alpha + r, r + phi(theta, r))` with `phi in C^4(A_delta)`. There are constants `c, C_2 > 0`
(11.11) such that if `||phi||_{C^4} <= c gamma^2`, there are `(mu, psi) in R x W^{3,2}(T)` with
`f = Id + psi + alpha` of rotation number `alpha` and `F(theta, psi(theta)) = (f(theta), psi o
f(theta) + mu)`, with `||psi||_{W^{3,2}} <= C_2 gamma^{-1} ||phi||_{C^4}` and `|mu| <= ||phi||_{C^0}`.
When `delta >= gamma`, the printed headline gives `c = 5,04`, `C_2 = 0,153` (printed p. 176). (The
printed statement also asserts uniqueness of `(mu, psi)`; the sibling leaves record that its proof
does not establish it. This leaf uses only existence.)

**Application.** Take `alpha = gamma_0 = (sqrt 5 - 1)/2` (constant type, Markoff constant `g_0 =
(3 - sqrt 5)/2 > 1/4`), `delta = 1`, and `F` the section return in the `(lambda, r)` chart of h43
section 1, which is **exactly** of the form `(lambda + gamma_0 + r, r + phi(lambda, r))` with the
twist exactly `1` (h43 sec 1 part 3: "no correction in the first slot"). Let `p <= p_0` be as in
sections 4 and 5. Then:

1. **`F` is a `C^4` embedding of `A_1`** — section 5, Join E with `eps = 5/8 < 1`.
2. **`N_4(phi) <= c gamma^2`** — `N_4(phi) <= 5/16 = 5 (1/4)^2 <= 5 g_0^2 = 5 gamma^2 <= 5.04
   gamma^2`, since `gamma = g_0 >= 1/4`. So the hypothesis holds for `c = 5` and a fortiori for the
   printed `c = 5.04`. Programs `five_sixteenths_is_at_most_five_gamma_squared`,
   `the_printed_headline_pair_is_licensed_here`.

The conservative pair `(c, C_2) = (5, 0.154)` is the lambda-free replacement for the printed
`(5.04, 0.153)` (recomputed in [r2-g4-herman-second-source](r2-g4-herman-second-source.md)); it
agrees with the printed headline row 11.11 4. The side conditions hold: `delta = 1`, `gamma = g_0`
about `0.382`, so `delta >= gamma` and `delta/gamma = 1/g_0 = (3 + sqrt 5)/2 > 2.6 >= 0.123` (the
ratio is `delta/gamma`, with `gamma` the Markoff constant; [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md)
sec 2(c)).

**Which printed row, and why `5.8/0.081` / `29/80` are not licensed.** The rows of 11.11 (printed
pp. 188-190, read this run) are, with `r = sin(pi gamma)/(2 gamma)`, `gamma = g_0`, `r = 1`:

| Row (11.11) | Conditions | `(c, C_2)` |
|---|---|---|
| 1 (called A.1) | `k = (1/4, 1/32, 1/192)`, `lambda = 1` | `(14.0, 0.097)` |
| 2 (called A.2) | `k = (1,1,1)`, `lambda = 1` | `(5.8, 0.081)` |
| 3 | `k = (1/4, 1/32, 1/192)`, `lambda != 1` | `(13.6, 0.099)` |
| 4 (called A.4) | `k = (1,1,1)`, `lambda != 1` | `(5.04, 0.153)` |

- **Row 1 is not licensed**: its `k = (1/4, 1/32, 1/192)` holds only for `phi` periodic in `r` (3.8),
  and the physical `phi` is not. So the parent [h43](h43-herman-hypotheses-and-separation.md)'s
  `c_1 = 14`, threshold `7/8`, must be replaced (program `the_a1_periodic_threshold_is_seven_eighths`
  records the number only).
- **Row 2 (`5.8/0.081`, threshold `29/80`) is not licensed as a general row**: it uses the `lambda =
  1` constant `C_1` of formula 9.4 (15), which needs `lambda = 1` for **every** `psi_1` of the
  Schauder set `K_x`. 11.10 **remark 1** (printed p. 187, read this run) says the intersection
  property gives `lambda = 1` only for the map `F` at the fixed point, and `lambda(psi_1) < 1` off the
  rotation even for `phi = 0` ([r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md)).
  `29/80` becomes usable only if that step `L` is shown; nothing downstream needs it.
- **Row 4 (the theorem's own headline) is licensed**: it needs `lambda != 1`, which the theorem does
  not assume, and `k = (1,1,1)`, which always holds. Its pair `(5.04, 0.153)` contains `(5, 0.154)`,
  and its demand `5.04/16 = 0.315` contains the `5/16` used here. Only `c >= 5` is load-bearing: the
  threshold `5/16 = 5 (1/4)^2` needs `c >= 5`, so the result holds under either the printed
  `(5.04, 0.153)` or the recomputed conservative `(5, 0.154)`.

**Correction to the parent.** [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
currently uses `c_1 = 14`, threshold `7/8`. The correct row is row 4 / the theorem headline, with
threshold `5/16` (`29/80` only with `L`). The conclusion is unchanged (both thresholds exceed `N_4 ->
0`), but the number to cite is `5/16`. This leaf does not edit the parent.

## 8. The `d`-dependence, precisely

The constant `C = C(M, mu, d, gamma_0)` in section 4 is free of `p` but depends on `d`, in the
unscaled `(lambda, r)` chart, through `M = sup||W||_{C^5}` (which dominates `||W||_{C^4}`) and `mu =
inf W_t`. On the band `t in [2d, 5d]`, `Omega_0^{(k)}(t) ~ t^{-3/2-k}`, so `M` and `mu` carry a
negative power of `d`. The threshold `p_0` solving `C p_0^(K-3) = 5/16`,

    p_0 = ( 5 / (16 C(d)) )^(1/(K-3)) ,   K = min(N, K_b) ,

therefore decreases as `d` decreases, and the seminorm bound is **not `d`-uniform as stated**: it
holds at each fixed `d`, for `p <= p_0(d)`.

This is **not** a gap in the inclusion. The exact rescaling of
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) section 2, with `x = t/d`, `W^ = d^(3/2)
p^3 omega~`, `nu = p^3 d^(3/2)`, shows the model twist `Omega^(x) = G x^{-3/2}` is `d`-free on
`[2,5]`, so in the scaled chart the composition and Leibniz constants `A_1, A_2` are **free of `d`**
and the whole estimate becomes

    N_4(phi) <= A_1 ||tau^||_{C^4} + A_2 ( ||d_lambda tau^||_{C^3} + ||b^||_{C^5} ) / nu .

The `d`-dependence is carried entirely by `nu = p^3 d^(3/2)` and by the supply `||d_lambda tau^||_{C^3}
+ ||b^||_{C^5}`. The requirement that the supply be `<= eps* nu` (the budget (E*) of that leaf) is the
one open input there, reduced to `SUP_lam` (note 185 (6)). So the honest statement is: **the
inclusion is proved at each fixed `d`; its `d`-uniform form is the separate obligation
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md), open on `SUP_lam`**, and this leaf relies
on that leaf for it rather than claiming it. (The round-4 leaf's "section 8" framed the same fact as
a growing `C(d)` in the unscaled chart; the scaled form above is the sharp one, and the earlier
`M, mu ~ d^{-5/2}` understated the `C^5` growth.)

## 9. Joins, named sorries, and the honest status

**Joins (no program checks these).**

- **J1.** Herman Ast. 144 VII.11.1: the `C^4` quantity is the max over orders 1 to 4, no `C^0` term.
  **Read from the printed page image this run** (printed p. 174 / PDF 175). Named sorry
  `herman_seminorm_definition_was_read_from_the_page`.
- **J2.** h43 section 2 and 4 with notes 184 section 3 and 185: `tau` in `C^4` of size `p^N`, `b` in
  `C^5` of size `p^K`, `W` in `C^5` with norm free of `p`, and the inverse chart `(lambda, T)` of
  `C^4` norm free of `p` (h43 R1, R2, R3). The base reads of the estimate. Named sorry
  `the_h43_estimates_are_taken_as_read`.
- **J3.** r2-g4 J1 to J3, textbook (mean value inequality on a convex set; a continuous bijection from
  a compact space onto a Hausdorff space is a homeomorphism). Named sorry
  `the_embedding_facts_are_textbook`.
- **J4.** [r2-g4-c4-composition-bound](r2-g4-c4-composition-bound.md) Lemma A (composition
  `||f o Psi||_{C^k} <= A_k ||f||_{C^k} ||Psi||_{C^k}`) and its Leibniz bound
  `||fg||_{C^k} <= 2^k ||f|| ||g||`, at `k = 4`: hand-proved in that leaf, used in section 4 for
  `P1 = p^-3 tau^ Q` and `P2 = p^-3 (b o Phi - b o Phi_0)`. Disclosure, not a new sorry.
- **G.** The statement of 11.3 and its printed headline pair `(5.04, 0.153)` (printed pp. 175-176),
  the conditions 11.10 and remark 1 (printed p. 187), and the rows of 11.11 (printed pp. 188-190),
  read as page images this run. Only the hypothesis-inclusion content is used.
- **M.** The Markoff constant of `gamma_0` is `g_0 = (3 - sqrt 5)/2 > 1/4` (h43 sec 5;
  [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) sec 2(c)). Only `gamma >= 1/4`
  is used.
- **P.** The re-derivation of `(5, 0.154)` from the printed 11.8/11.9; only `c > 0` and the number
  `5` are used.

**Not used.** No area form, no periodicity in `r`, no row 2, no `lambda = 1` on `K_x`, no comparison
of `1/4` with `29/80`.

**Why this is proved-conditional, not proved (strict closure fails).** The argument above is complete
given the named reads, but J1 is a **definition** read from the paper (it is not a theorem that could
be proved here), J2 is another leaf's conditional output, and J3 is textbook; under the strict rule
(no join made only by reading) this leaf is **not** closed, and cannot be closed from inside: no step
of the argument replaces the need to have read 11.1. There is no `sorry` that stands for a dropped
case, and no open reduction of its own.

**Residuals.** No strict closure (J1 to J3 are reads; no second agent has checked the whole). The
base reads J2 are themselves conditional in h43 on its own R1 to R3. The `d`-uniform form is the
separate obligation of section 8. The truth (existence half) of 11.3 is not established here.

**What is new over the round-4 attempt of this leaf.**

1. The source is read **first-hand as page images this run** at printed pp. 174-181 and 187-190:
   11.1, 11.2, 11.3 and its headline, the side condition and the printed proof opening, 11.10 (the
   conditions and remark 1 tying `lambda = 1` to the intersection property), and the whole 11.11
   table.
2. **Robustness** (section 3): the one estimate bounds the seminorm, the recursive norm and the
   `C^0` sup at once, so the inclusion does not depend on the norm convention; this is checked.
3. **The obstruction on the Lemma-B route** (section 5) that the round-4 leaf only gestured at: the
   theorem's own hypothesis would reach Join E at `Gamma = 1/4` (`0.63 < 1`) but not at the actual
   `gamma = g_0` (`1.47 > 1`), so the leaf imposes `5/16`, which is checked to lie inside the printed
   `A.4` demand.
4. Section 8 replaces the round-4 "`C(d)` grows" framing with the exact scaled statement (`nu = p^3
   d^(3/2)`, `d`-free `A_1, A_2`), and locates the open input precisely at `SUP_lam`.

## 10. Program and checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-seminorm-and-embedding.chem.py
    -> seminorm and embedding scalar steps: all true
    -> not finished (22 theorems; resting 4 on sorry, 10 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-seminorm-and-embedding.chem.py
    -> the same two lines, then it lists exactly three: herman_seminorm_definition_was_read_from_the_page,
       the_h43_estimates_are_taken_as_read, the_embedding_facts_are_textbook, each waited for by
       the_leaf_h4_k6_herman_seminorm_and_embedding.
    uv run ruff check <file>            -> All checks passed
    uv run ruff format --check <file>   -> 1 file already formatted

The 22 theorems are all true. The ones resting on assumptions are the `given` inequalities; each is a
true real-number implication checked by chemlean's exact arithmetic (the one irrational comparison of
`the_theorem_hypothesis_alone_misses_join_e_at_the_markoff_gamma` uses a square-root bound that the
comparison settles, not a float literal). The program checks the order counts, the domination and subadditivity
steps, the robustness step, the order-1 `2x` relation, the single-`p^-3` accounting, the threshold's
embedding consequence, the two thresholds (`5/8`, `29/40`), the golden `gamma >= 1/4` step, the
licensed headline pair, the `5/16` vs `63/200` containment, the obstruction pair (`0.63` and `1.47`),
the unlicensed rows (`14/16 = 7/8`, `5.8/16 = 29/80`) and the quartic counterexample. No float run was
used; every number is exact.
