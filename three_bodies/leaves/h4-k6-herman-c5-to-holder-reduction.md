# h4-k6-herman-c5-to-holder-reduction: C^5 to the Holder classes, and the exact smallness of phi

Leaf of **k6-herman** in [LEAF_B.md](../../LEAF_B.md) (nodes H43/H44). Kind: computation. Program:
[h4-k6-herman-c5-to-holder-reduction.chem.py](h4-k6-herman-c5-to-holder-reduction.chem.py).

**Verdict: proved-conditional. Strictly closed: no.** The program rests on one read `sorry` (the
inputs of h43). Two results are shown here, and a third pins the input exactly.

1. **The Holder embedding (proved in full).** Let `A_1 = T x [-1,1]`, `T = R/Z`, `0 < beta <= 1`. For
   every `phi in C^5(A_1)`,

       [D^4 phi]_beta <= 2 ||phi||_{C^5},      ||phi||_{C^{4+beta}} <= 3 ||phi||_{C^5},

   and for every `phi in C^4(A_1)`, `[D^3 phi]_beta <= 2 ||phi||_{C^4}` and
   `||phi||_{C^{3+beta}} <= 3 ||phi||_{C^4}`. Hence `C^5 subset C^{4+beta}`, `C^4 subset C^{3+beta}`,
   and (since `||phi||_{C^4} <= ||phi||_{C^5}`) also `C^5 subset C^{3+beta}` with
   `||phi||_{C^{3+beta}} <= 3||phi||_{C^5}`. This is the "Reduction B" of
   [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md), with the constants made
   explicit and correct.

2. **The smallness, with a weaker input than the earlier round-4 text used.** Fix `k >= 1`. Assume
   (sec 4.1): `W = p^3 omega~` is `C^k` on the band, `||W||_{C^k} <= M` free of `p`, `|W_t| >= mu > 0`;
   `tau in C^k` with `||tau||_{C^k} <= C p^sigma`; `b in C^k` with `||b||_{C^k} <= C p^sigma`; and
   `a(t) = p^3 omega_m(t, z_*(t))` is `C^{k+1}`. Then for `0 < p <= 1`

       ||phi_p||_{C^k} <= C' p^{sigma-3},     C' free of p.

   The earlier text took `sigma = 9` (from the `O(p^J)` graph refinement of note 184). **`sigma = 4`
   is enough** and is what a merely *bounded* `C^k` graph supplies: by R2 the `z`-derivative of
   `p^3 omega_m` is `O(p^4)`, so `b = O(p^4) ||h - z_*||`, and a bounded graph error gives `sigma = 4`
   (sec 4.4). With `k = 5` this is `||phi_p||_{C^5} <= C' p`, and by Part 1
   `||phi_p||_{C^{4+beta}} <= 3C' p`, `||phi_p||_{C^{3+beta}} <= 3C' p`.

3. **The input is exact (sharp, sec 5).** The sup norm of the displacement is *pinned* by the
   `lambda`-jump of `b`:

       p^{-3} Delta_b - C p^{N-3}  <=  ||phi_p||_{C^0}  <=  p^{-3} Delta_b + C p^{N-3},
       Delta_b := sup_{(lambda,r)} |b(lambda + gamma0 + r, T) - b(lambda, T)| .

   So `||phi_p||_{C^0}` tends to `0` **iff** `Delta_b = o(p^3)`, and equals `O(p)` iff `Delta_b = O(p^4)`;
   the sup norm of `b`, the size of `W` and the smallness of `tau` do **not** enter the leading term. The
   needed graph input is "`h - z_*` bounded in `C^k`" (sufficient by item 2; item 3 shows the graph's
   `lambda`-jump is what enters the leading term), with no `O(p^J)` refinement. This is the sharpening
   over the earlier round-4 text.

**The one read input (join J1).** In its reduced form (sec 4.1 and 5): a bounded-`C^k` graph plus the
`h43` section data. Sourced from notes [184](../notes/184-b-polar-band.md) sec 3 and
[185](../notes/185-b-shrinking-band.md) sec 4. This is the program's `sorry`
`R1_to_R3_of_h43_reduced`. Nothing downstream of it is read.

## Joins made by reading, and sources

"Read" means I read the printed statement or derivation; it does not mean a proof was checked.

| Source | Status | Used for |
|---|---|---|
| [h43-herman-normal-form](h43-herman-normal-form.md) | **read** (whole file) | R1 to R3; the split `W = a + b`; the form `phi = p^-3[W(lambda_+, T + tau^) - W(lambda, T)]`; the one factor `p^-3`; that `C^5` of the graph is the chart's output |
| [note 184](../notes/184-b-polar-band.md) sec 3 (both paras), sec 1 (last para), sec 4 | **read** | R3: the graph transform, the iterates `C^6`-bounded with a `C^5` limit; R1: the section return differs from the model by `O_d(p^N)` in `C^8`; R2: `p^3 omega_m -> Omega0(t)` in `C^8`, `z`-derivatives `O(p^4)`; the hyperbolic row bounds `O_d(p^9)`, `O_d(p^12)` |
| [note 185](../notes/185-b-shrinking-band.md) sec 4 claim (5) | **read** | R2: the relative error `O(p^4)` through eight derivatives |
| [r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) | **read** sec 0, 1, 2, 4 | the recursive norm; the composition/reciprocal/inverse recursions; `C^4` of the chart needs `W` in `C^4`; `p^3` per `r`-derivative |
| [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) | **read** sec 2, 4, 5 | the target classes; the `C^5 => 2||phi||_{C^5}` step; the read status of Herman IV.5.4; Lemma Q |
| [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md) | **read** (whole file) | Theorem M and its two branches; Reduction B; that Theorem M is the `sorry` there |
| [r2-g4-c4-composition-bound](r2-g4-c4-composition-bound.md) | **read** (whole file) | the norm convention J3; the `k = 4, 5` instances of the three inductions |
| Russmann 1970, *Kleine Nenner I*; Russmann-Herman 1983 (LNM 1007); Herman, Asterisque 103-104 IV.5.4 and 144 VII.11.3 | **not read** (proofs); **statements read** through the sibling leaves | only the *names of the classes* `C^{4+beta}`, `C^{3+beta}` and the shape of the map; the constants `5.8/0.081`, `29/80`, `5/16`, `0.154` are irrelevant here (only positivity of the threshold is used) |

Nothing here rests on a paper seen only quoted, beyond the *names* of the two target smoothness
classes. The class-membership facts this leaf proves are self-contained.

## Joins no program checks

* **J1.** The reduced input of sec 4.1 (bounded-`C^k` graph + the section data). The program's `sorry`
  `R1_to_R3_of_h43_reduced`. The only gap that is read rather than shown.
* **J2.** Lemmas A, B, C (the `k = 4, 5` C^k calculus) and the Leibniz count, hand proofs at sec 4.2.
  The program checks their scalar content only.
* **J3.** The norm conventions (sec 2). A convention, not a source.
* **J4.** Textbook: chain rule, Leibniz for the recursive `C^k` norm; the mean value inequality on a
  convex set; the inverse function theorem with a parameter (`C^1` form). Used, not re-proved.
* **J5.** `d <= d^beta` for `0 < d <= 1`, `0 < beta <= 1`. A real-exponent fact, given.

Float runs: none. Every number below is exact.

## 1. Statement

Let `phi_p` be the `r`-displacement of the reduced return map of
[h43-herman-normal-form](h43-herman-normal-form.md) in the chart `(lambda, r)`:

    F_p(lambda, r) = (lambda + gamma0 + r mod 1, r + phi_p(lambda, r)),    gamma0 = (sqrt 5 - 1)/2,

on `A_1 = T x [-1, 1]`. Parts 1, 2, 3 of the box: the embedding, the smallness `||phi_p||_{C^k} <= C'
p^{sigma-3}` with `sigma = 4` available, and the sharp `C^0` sandwich.

## 2. The two norms, and the domain

* **Recursive `C^k` norm (J3).** `||f||_{C^0} = sup|f|`, `||f||_{C^k} = sup|f| + sum_i ||d_i f||_{C^{k-1}}`,
  sups at interior points; for a map, the sum over components. Two facts: `||f||_{C^k} <= ||f||_{C^{k+1}}`,
  and `sup|D^alpha f| <= ||f||_{C^m}` for `|alpha| <= m`.
* **Holder norm.** `||f||_{C^{k+beta}} = ||f||_{C^k} + [D^k f]_beta`,
  `[D^k f]_beta = max_{|alpha| = k} sup_{x != y} |D^alpha f(x) - D^alpha f(y)| / |x - y|^beta`. This is
  the norm of the printed theorems.
* **Domain.** `A_1` is a compact cylinder. Lift to the universal cover `R x [-1,1]`, where `phi` is
  periodic in `lambda`, and note the mean value inequality applies with the intrinsic distance: a
  straight segment of length `d` between two points of the convex lift stays in `R x [-1,1]`. The
  argument uses only `d <= d^beta` on `(0,1]` (J5) and `d^beta >= 1` for `d > 1`.

## 3. Part A: the Holder embedding (proved)

Fix `alpha` with `|alpha| = k` (`k = 3` or `4`) and put `g = D^alpha phi`, a `C^1` function on the
convex lift. Let `x != y`, `d = |x - y|`, `L := sup|Dg|`, `g_0 := ||phi||_{C^k}`.

* **`d <= 1`.** The mean value inequality gives `|g(x) - g(y)| <= L d`. Every first partial of
  `g = D^alpha phi` is an order-`k+1` partial of `phi`, so `L <= ||phi||_{C^{k+1}} =: L_{k+1}`. Since
  `d <= d^beta` (J5), `|g(x) - g(y)| <= L_{k+1} d^beta`.
* **`d > 1`.** `|g(x) - g(y)| <= 2 sup|g| = 2 g_0`, and `d^beta >= 1`, so `|g(x) - g(y)| <= 2 g_0 d^beta`.

Since `g_0 <= L_{k+1}`, in both cases `|g(x) - g(y)| <= 2 L_{k+1} d^beta`. Maximising over the finitely
many `alpha` with `|alpha| = k`,

    [D^k phi]_beta <= 2 ||phi||_{C^{k+1}} .      (Lemma A1)

The two cases cover every pair; no case is missing. Adding `||phi||_{C^k} <= ||phi||_{C^{k+1}}`,

    ||phi||_{C^{k+beta}} <= ||phi||_{C^{k+1}} + 2 ||phi||_{C^{k+1}} = 3 ||phi||_{C^{k+1}} .  (Lemma A2)

For `k = 4`: `C^5 subset C^{4+beta}`, `||phi||_{C^{4+beta}} <= 3||phi||_{C^5}`. For `k = 3`:
`C^4 subset C^{3+beta}`, `||phi||_{C^{3+beta}} <= 3||phi||_{C^4}`. This part is complete.

*Remark (interpolation, and the `2`).* For `f = D^k phi`, `|f(x) - f(y)| <= min(2||f||_{C^0}, ||f'||_{C^0}
d)`, and `sup_d min(2A, Bd)/d^beta = 2^{1-beta} A^{1-beta} B^beta <= 2 A^{1-beta} B^beta` at `d = 2A/B`.
So the near/far split with constant `2` is exactly the interpolation between `||phi||_{C^k}` and
`||phi||_{C^{k+1}}`; the split is that bound written out. (Two weaker remarks: if `||phi||_{C^k} <=
Cp^{sigma-3}` is small and only `||phi||_{C^{k+1}} <= C_1` is bounded, the seminorm is
`<= 2 (Cp^{sigma-3})^{1-beta} C_1^beta`, still small — `C^{k+beta}` needs the next order merely
bounded; and the seminorm-without-`C^0` of Herman VII.11.1, `max_{1 <= i+j <= 4} ||d^j d^i phi||_C0`, is
at most `||phi||_{C^4,rec}`, so a bound on the recursive norm gives the seminorm too.)

## 4. Part B: the smallness, and the reduced input

### 4.1 The reduced read input, and why a bounded graph suffices

Fix `d > 0` small; all constants may depend on `d`. On the band `2d <= t <= 5d`:

* **W1 (twist and smoothness).** `W = p^3 omega~` is `C^k` with `||W||_{C^k} <= M` free of `p`, and
  `|W_t| >= mu > 0` (h43's twist: `a' + b_t` has the sign of `Omega0' < 0`; only `|W_t|` enters).
* **W2 (`tau`).** `tau in C^k` with `||tau||_{C^k} <= C p^sigma`.
* **W3 (`b`).** `b = p^3[omega_m(t,h) - omega_m(t,z_*)] + p^3 omega_e in C^k` with `||b||_{C^k} <= C p^sigma`.
* **W4 (`a` smooth).** `a(t) = p^3 omega_m(t, z_*(t))` is `C^{k+1}` (indeed smooth).

**Why `sigma = 4` suffices (W3).** `b`'s first term is `Phi . (h - z_*)` with `Phi = int_0^1
D_z(p^3 omega_m)(t, z_* + s(h - z_*)) ds`. By R2, `D_z(p^3 omega_m)` is `O(p^4)` in `C^k`; composing
with the path `z_* + s(h - z_*)` (whose `C^k` norm is bounded once `h - z_*` is bounded) keeps that
`O(p^4)` (Lemma A). So `||b_1||_{C^k} <= 2^k O(p^4) ||h - z_*||_{C^k}`, and a **bounded** `C^k` graph,
`||h - z_*||_{C^k} <= D` with `D` free of `p`, gives `||b_1||_{C^k} <= C'' p^4`. The second term is
`p^3 omega_e = O(p^{N+3})`. So `||b||_{C^k} <= C p^4`: **`sigma = 4`**. What is needed is only that the
graph error be *bounded* in `C^k` in the original `(lambda,t)` coordinates; note 184 gives more, namely
`O_d(p^J)` for any fixed `J` (its last paragraph, by taking its constant `M` and the averaging order
large). The round-4 text used that `O(p^J)` refinement with `J = 5` (`sigma = 9`); `J = 0` already
gives `sigma = 4`, which is all the conclusion needs.

### 4.2 The `C^k` calculus at `k = 4, 5` (shown by hand)

**Leibniz.** `||gh||_{C^m} <= 2^m ||g||_{C^m}||h||_{C^m}`.
*Proof.* `m = 0` clear. For `m >= 1`: `d_i(gh) = (d_i g)h + g(d_i h)`; by the case `m-1` and
`sum_i ||d_i g||_{C^{m-1}} = ||g||_{C^m} - sup|g|`, the derivative part is at most
`2^{m-1}[(||g||_{C^m} - sup|g|)||h||_{C^m} + ||g||_{C^m}(||h||_{C^m} - sup|h|)]`; adding `sup|g|sup|h|`
gives at most `2^m||g||_{C^m}||h||_{C^m}`, because the last two terms are at most
`-(2^m - 1)sup|g|sup|h| <= 0`. QED (program: `leibniz_count_for_a_product_in_c5`, `2^5 = 32`,
`2^4 = 16`).

**Lemma A (composition).** For `k >= 0`, `||f o Psi||_{C^k} <= A_k ||f||_{C^k}(1 + ||Psi||_{C^k})^k`
(`m = n = 2`), `A_0 = 1`, `A_k = 1 + 4*2^{k-1} A_{k-1}`: `A_1..A_5 = 5, 41, 657, 21025, 1345601`. The
sharper `A'_k = 1 + 2^{k-1}A'_{k-1}` gives `A'_1..A'_5 = 2, 5, 21, 169, 2705`. Both finite, free of `p`.
*Proof.* Induction. `k = 0`: `sup|f o Psi| <= sup|f|`. For `k >= 1`, `d_i(f o Psi) = sum_j (d_j f o
Psi) d_i Psi_j`; by Leibniz and the case `k-1` on `d_j f`,
`||d_i(f o Psi)||_{C^{k-1}} <= 2^{k-1} A_{k-1}||f||_{C^k}(1+||Psi||_{C^k})^{k-1} sum_j ||d_i Psi_j||_{C^{k-1}};`
summing the `m n = 4` pairs, using `sum_{i,j}||d_i Psi_j||_{C^{k-1}} <= ||Psi||_{C^k} <= 1 + ||Psi||_{C^k}`,
gives derivative part `<= 4*2^{k-1}A_{k-1}||f||_{C^k}(1+||Psi||_{C^k})^k`, plus `sup <= ||f||_{C^k}`,
absorbed because `(1+||Psi||_{C^k})^k >= 1`. QED (program: `composition_constants_recursion_a_k`).

**Lemma B (inverse chart).** Let `W in C^k(T x [2d,5d])`, `||W||_{C^k} <= M`, `|W_t| >= mu > 0`. The
solution `u(lambda,s)` of `W(lambda,u) = s` satisfies `||u||_{C^k} <= B(M,mu,d)` free of `p`, and
`T(lambda,r) = u(lambda, p^3(r+n+gamma0))` satisfies `d_lambda^j d_r^m T = p^{3m}(d_lambda^j d_s^m u)`, so
`||d_r T||_{C^{k-1}} <= p^3 B` (program: `the_inverse_chart_gains_p_cubed_per_r_derivative`).
*Proof.* `d_lambda^j d_r^m T = p^{3m}(d_lambda^j d_s^m u)` because the `s`-argument is linear in `r` with
slope `p^3` and `lambda`-free; `p^{3m} <= p^3 <= 1` for `0 < p <= 1`. For `u`: `u_s = (1/W_t) o Psi_u`,
`u_lambda = -(W_lambda/W_t) o Psi_u` with `Psi_u = (lambda,u)`; `1/W_t` and `W_lambda/W_t` are `C^{k-1}`
with norms bounded in `M, mu` (reciprocal lemma: `d_i(1/h) = -(1/h^2)d_i h`), so inducting on the order
via Lemma A raises `u` from `C^1` (parametrised inverse function theorem, `|W_t| >= mu`) to `C^k`. The
constant depends on `M, mu, d`, not `p`. QED.

**Lemma C (mean value in `C^k`).** Let `a in C^{k+1}` on the band, `T, tau^ in C^k` bounded, and
`R = int_0^1 a'(T(lambda,r) + s tau^) ds`. Then `R in C^k`, bounded in `||a||_{C^{k+1}}, ||T||_{C^k},
||tau^||_{C^k}`.
*Proof.* `Theta(lambda,r,s) = T + s tau^` is `C^k` and maps into the band; `a'` is `C^k`; so
`a' o Theta in C^k` (Lemma A), norm free of `p`. Each order-`<= k` derivative of `int_0^1 (a' o Theta) ds`
is `int_0^1 (derivative) ds` (differentiate under the integral), bounded by `sup|a' o Theta|_{C^k}`. QED.
(This is the only use of the smoothness of `a`, which is `C^infinity`.)

### 4.3 The three pieces of `phi`

With `t = T(lambda,r)`, `t_+ = t + tau^`, `lambda_+ = lambda + gamma0 + r`, and `tau^ = tau(lambda, T)`
(h43 sec 4), `phi = r_+ - r = p^-3[W(lambda_+, t_+) - W(lambda, t)]`. Split `W = a + b` and group by the
`t`-argument:

    phi = p^-3(P_a + P_b1 + P_b2),
    P_a  = a(T + tau^) - a(T),                       (Lemma C)
    P_b1 = b(lambda_+, T + tau^) - b(lambda_+, T),
    P_b2 = b(lambda_+, T) - b(lambda, T).

(The `a`-part of `b(lambda_+, T) - b(lambda, T)` cancels exactly: both have the same `t`-argument. This is
h43's `P2`; the split adds nothing and loses nothing.) Each piece:

* **`P_a`.** `= tau^ R`, `R = int_0^1 a'(T + s tau^) ds in C^k` (Lemma C). By Leibniz,
  `||P_a||_{C^k} <= 2^k ||tau^||_{C^k}||R||_{C^k} <= C p^sigma` (W2). No derivative of the graph enters.
* **`P_b1`.** `Psi_1 = (lambda_+, T + tau^)`, `Psi_2 = (lambda_+, T)` are `C^k` maps into the band with
  `C^k` norm free of `p` (a sum of the smooth `lambda_+`, `T in C^k` from Lemma B, and `tau^ in C^k`
  bounded). Lemma A gives `||b o Psi_i||_{C^k} <= C p^sigma` (W3), so `||P_b1||_{C^k} <= 2 C p^sigma`.
* **`P_b2`.** `(lambda,r) -> (lambda_+, T)` and `(lambda,r) -> (lambda, T)` are `C^k` with norm free of
  `p`, so `||P_b2||_{C^k} <= 2 C p^sigma`.

Adding and paying the single factor `p^-3` (not once per derivative):

    ||phi||_{C^k} <= p^-3(C p^sigma + 4 C p^sigma) = 5 C p^{sigma-3} =: C' p^{sigma-3} .

The three pieces cover every term of `phi`; no case is missing. With `sigma = 4`: `C' p`. The program's
`the_three_pieces_add_to_four_b_power_k` checks the count `2 + 2 = 4`, and
`the_displacement_power_sigma_minus_three_is_at_most_p` checks `p^{sigma-3} <= p` for `sigma = 4, 9`.

### 4.4 Why the order is never lost

The factorization `W(lambda_+, T + tau^) - W(lambda_+, T) = tau^ Q`, `Q = int_0^1 W_t(lambda_+, T + s
tau^) ds`, would need `W_t in C^k`, i.e. `W in C^{k+1}`, i.e. the graph in `C^{k+1}`. The split avoids
`Q`: the `a`-part is small because `a in C^{k+1}` and the difference runs along a curve of length `tau^`
(so `R` is `C^k` and bounded), and the `b`-parts are small because `b` itself is `O(p^sigma)` in `C^k`.
So the graph in `C^k` (W3) is exactly sufficient for `phi in C^k`, and no `(k+1)`-st derivative of the
graph is taken. `k = 5` needs the graph bounded in `C^5` (not `C^6`); `k = 4` needs it bounded in `C^4`.

## 5. Sharpness: the graph input is necessary, and the leading term is the `lambda`-jump of `b`

The exact bracket `U := W(lambda_+, T + tau^) - W(lambda, T)` satisfies an identity, not merely a bound:

    U = E1 + E2a + E2b,
    E1  = a(T + tau^) - a(T),                       |E1| <= delta_a := ||a'||_infty sup|tau^| ,
    E2a = b(lambda_+, T + tau^) - b(lambda_+, T),   |E2a| <= delta_tau := ||b_t||_infty sup|tau^| ,
    E2b = b(lambda_+, T) - b(lambda, T),            sup|E2b| =: Delta_b .

Since `|U - E2b| <= delta_a + delta_tau` pointwise, `sup|U|` lies in `[Delta_b - (delta_a + delta_tau),
Delta_b + (delta_a + delta_tau)]`. Multiplying by `p^-3` and noting `delta_a = O(p^N)`,
`delta_tau = O(p^{N+sigma})`:

    p^{-3} Delta_b - C p^{N-3}  <=  ||phi_p||_{C^0}  <=  p^{-3} Delta_b + C p^{N-3} .

**Consequence 1 (necessity).** If `||phi_p||_{C^0} <= K p`, then `Delta_b <= K p^4 + C p^N`. So the
graph term `b` must be `lambda`-free to order `p^4`; a graph error whose `lambda`-jump is `Theta(1)`
would force `Delta_b = Theta(p^4)` (the coefficient of `h - z_*` in `b` is `O(p^4)`, by R2) and, if the
coefficient is nonzero, `||phi_p||_{C^0} = Theta(p)`, not smaller; a graph error growing like
`p^{-4+epsilon}` would make `Delta_b = Theta(p^{epsilon})` and `||phi_p||_{C^0}` unbounded. This is the
precise obstruction to removing the one `sorry`: the conclusion needs the graph error bounded in the
`lambda`-direction, which W3 (`h - z_*` bounded in `C^k`) supplies and nothing weaker does.

**Consequence 2 (the leading term is not `||b||`).** `Delta_b` is a functional of `b` alone: in the
identity for `U`, the terms `E1` (the `a`-part) and `E2a` (the `t`-jump of `b`) are `O(p^N)`, and the
whole leading term `p^{-3}Delta_b` involves only the `lambda`-jump of `b`. So the hypotheses W1 (twist),
W2 (`tau` small) and W4 (`a` smooth) do **not** appear in the leading term: they cannot substitute for
control of `b`. Two further points: the earlier round-4 bound `2||b||_{C^k}` is crude in an *inessential*
direction, since a `lambda`-free large `b(t)` gives `Delta_b = 0` and `phi = O(p^{N-3})` even though
`||b||` is large; and what matters is only the `lambda`-dependence of `b`, i.e. the graph's
`lambda`-dependence. The program's `the_bracket_of_phi_is_pinned_by_the_lambda_jump_of_b` and
`the_lambda_jump_of_b_is_forced_below_by_the_sup_norm_of_phi` check the scalar content.

## 6. The `C^{3+beta}` route needs only order 4

**Corollary.** Assume W1 to W4 with `k = 4` (so the graph is bounded in `C^4`). Then `phi in C^4` with
`||phi||_{C^4} <= C' p`, and by Lemma A2 at `k = 3`,

    ||phi||_{C^{3+beta}} <= 3 ||phi||_{C^4} <= 3 C' p .

So the `C^{3+beta}` route (Russmann-Herman 1983; the branch `r = 3` of Theorem M) needs no order-5
composition bound, no inverse chart in `C^5`, and no mean value integral in `C^5`; it needs only the
`k = 4` instances. This corrects h43's bookkeeping: h43 sec 2, 4 derives `phi in C^4` through `Q = int
W_t`, needing `W in C^5` (graph in `C^5`); with the split, `phi in C^4` needs only `W in C^4` (graph in
`C^4`). Program: `the_c3_plus_beta_route_uses_only_the_order_four_input`.

## 7. The dependency obstruction: R3 consumes R1

The remaining `sorry` is not an independent computation that this leaf could inline. The graph input R3
(note 184 sec 3) is an iteration whose contraction factor and remainder bounds are read off the *same*
frequency estimate R1 supplies: the note's step "the lift `F` minus the identity has derivatives of
orders one through seven `O_d(p^9)`" and "`D` has positive-order derivatives `O_d(p^{12})`" are the
normal-form remainder, i.e. R1, not a consequence of the section's smoothness. So R3's graph transform
cannot be run without R1, and R1 (the high-order averaging remainder of notes 183/184) is the parent
obligation [h41](h41-graph-transform-gap.md)/[h43](h43-herman-normal-form.md). The `sorry` here is
therefore atomic with the parent's. This is why strict closure is not available inside the leaf.

## 8. What is left, and the program

* **J1 (the one `sorry`):** the reduced input W1 to W4 with `sigma = 4`, from notes 184/185. Not
  re-derived; the parent's, by sec 7.
* **Lemmas A, B, C (J2):** hand proofs at sec 4.2; the program checks their scalar content only.
* **Theorem M:** its statement is read elsewhere ([h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md),
  itself read from Liu-Wang); whether its hypotheses are met by the exact return map is the parent's
  obligation. Only the class is used here.
* The constants `C, C'` depend on `d`; the theorem is applied for each fixed `d`. A `d`-uniform version
  is the separate obligation [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md).
* The embeddings here fix an inconsistency in a sibling: [h4-k6-herman-moser-complete-proof](h4-k6-herman-moser-complete-proof.md)
  sec 5 heads its `C^5 in C^{4+beta}` step "with constant 1"; the correct constants are `2` (seminorm)
  and `3` (full norm), as shown at sec 3. Nothing downstream uses the numeral `1`, but the parent should
  cite `3`.

[h4-k6-herman-c5-to-holder-reduction.chem.py](h4-k6-herman-c5-to-holder-reduction.chem.py) checks:
the Part A case splits, `3 = 1 + 2`, `A_5 = 1345601` and `A'_5 = 2705`, the Leibniz counts, the `p^3`
per `r`-derivative, the split count `2 + 2 = 4`, `p^{sigma-3} <= p`, the `C^{3+beta}` route arithmetic,
the threshold implication, the `C^0` sandwich (the bracket pinned by the `lambda`-jump) and the forced
graph bound. Named gap: `R1_to_R3_of_h43_reduced`. Run:

    uv run chemlean three_bodies/leaves/h4-k6-herman-c5-to-holder-reduction.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-c5-to-holder-reduction.chem.py

Exact output (recorded at the top of the program): `not finished (16 theorems; resting 4 on sorry, 13
on assumptions)`; `--sorries` lists the single gap `R1_to_R3_of_h43_reduced`, waited for by
`the_displacement_is_small_in_c4`, `the_displacement_is_small_in_c5` and
`the_lemma_h4_k6_herman_c5_to_holder_reduction`.

**Change against the earlier round-4 leaf.** (a) The embedding constants are stated once and correctly
(`2`, `3`). (b) The smallness is now stated for each fixed order `k` (not uniformly in `k`: the constant
`C' = 5C` depends on `k` through the composition constant `A_k` and the Leibniz `2^k`), with `C'` free
of `p`, and it needs only `sigma = 4`, supplied by a
*bounded* `C^k` graph; the earlier text's `sigma = 9` (from note 184's `O(p^J)` refinement) was an
over-demand. (c) New: the sharp `C^0` sandwich, which shows the leading term of `||phi_p||_{C^0}` is
exactly `p^{-3}` times the `lambda`-jump of `b`, making the graph input necessary as well as sufficient
(sec 5). (d) New: the dependency obstruction (sec 7). The verdict is unchanged: conditional on the
parent's section data.
