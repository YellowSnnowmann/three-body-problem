# b4-m1-margin-b9: J5 computability of the GMPS conjugacy, and the discontinuity of M1 on X

Node M1 outside H. Inventory residual covered: **m1-margin-r17** ("J5 computability") of
`B-NONH-AUDIT.md` section 6. Serves hard cores c1 (`CORE-c1-drift.md`) and c2 (`CORE-c2-m1.md`).
This version **rewrites and corrects** the earlier `b4-m1-margin-b9`; it also sharpens
`b4-m1-margin-negative-03`. Program:
[b4-m1-margin-b9-j5-computability.chem.py](b4-m1-margin-b9-j5-computability.chem.py)
(`--sorries` lists 8; 24 theorems; exact arithmetic, no float).

**Status: reduced.** J5 is neither proved nor refuted; but the reduction is now to **effectivity of the
GMPS construction**, not to the summability of a per-symbol deficit. The earlier reduction rested on a
premise that is the **opposite** of what GMPS prove (section 2). The geometric half of J5 holds
**uniformly on all of X** (section 4): the contraction is a single effective constant in `(0,1)`,
independent of the symbol (the read `mu` times the bounded chart-change constant `C`), so the
expansion deficit is bounded below and is not summable. The discontinuity question is
**decided yes, conditional on J1-J3 and the margin/diameter equivalence**, M1 is discontinuous at every
point of X, and that uses no computability (section 5). `strict_closed = false`.

This file attacks the lemma itself. The new content over the earlier version of this leaf, over
`c2-m1-c3` and over `negative-03`, is: (i) the earlier leaf's premise is contradicted by a **read**
source, GMPS section 12.4; (ii) the deficit is therefore bounded below and the "unbounded-symbol"
residual is **removed**; (iii) the whole residual of J5 is one **uniform** constant, named;
(iv) the discontinuity is proved from the H-free margin/diameter equivalence, dropping the turn
sandwich the earlier version assumed.

## 1. What changed, and why

The earlier version of this leaf reduced J5 to a **summability condition** on a per-symbol "expansion
deficit" `delta(k)`: it held that J5 (plain) holds iff `sum_k delta(k) = infinity`, and named the
"unbounded-symbol" points as the only open part. It rested on the premise

> delta(w) is nonincreasing and `delta(w) -> 0` as `w -> infinity` (a far window is weakly expanding).

**That premise is false, and GMPS prove the opposite.** GMPS section 12.4 (read, section 2 below) shows
the return map is **uniformly hyperbolic** with one contraction constant `mu in (0,1)`, and the map is
*more* expanding for *larger* symbols: the unstable stretching rate `lambda` is **unbounded** as the
strip coordinate `tau -> 0`, i.e. for deep excursions. So the **stable** contraction `c(w)` is bounded
above by `mu` (up to the fixed chart-change constant `C`, section 4(a)), uniformly in the symbol, and
the deficit is **bounded below** by a positive constant, `delta(w) >= (C mu)^{-1} - 1 > 0`. It does not
decrease to `0`. GMPS state **no** monotonicity of `c(w)`; the growth of `lambda` concerns the unstable
direction and is not used here. The summable profiles that the earlier version's model ran (`1/k^2`,
`2^-k`) fall below any positive floor and so are unreachable (program:
`a_deficit_with_a_positive_floor_is_not_summable`).

Consequence: the summability question the earlier version flagged is **settled — non-summable — and
the "unbounded symbols" are not where J5 can fail**. The whole residual moves to effectivity
(section 4).

## 2. Sources, read status, and joins

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 v1 (Guardia, Martin, Paradela, Seara), local text `gmps.txt` | **read here**: §1.1 (Thm 1.4), §2.5 (outline), §6.1-6.2 (Thm 6.1, Prop 6.4, Prop 6.5, Thm 6.3), §12 intro, §12.1 (Lemma 12.1), §12.2 (Lemma 12.2, proof of Prop 6.4), §12.3 (Lemma 12.3, Prop 12.4), §12.4 (proof of Prop 6.5). **Not read:** §3-5, §7-11, App A-C (the analytic estimates feeding Lemma 12.1 and Prop 12.4). |
| GMPS Proposition 6.5 (uniform cone condition H2) | **read** (line "Ψ̃ satisfies H2 with κ_u = O(δ)+O(κ̃), κ_s = O(1) and μ = O(κ̃)"). This is the new load-bearing source. |
| GMPS Proposition 12.4 (adapted basis `C = C_{2,1} C~ C^S_b`) | **read**. `C~` off-diagonal `a, b = O(tau^{3/5-Ca} delta^{1/5})`; Lemma 12.3 gives its entries `O(tau^{1/5-Ca}, delta)`. `C^S_b` off-diagonal `|V_{2,1}| = O(kappa~)` (Theorem 4.7 item 3). `C_{2,1}` of the form `(0,1,0,0; 1,O(delta),O(delta),O(delta); 0,a~,1,0; 0,b~,0,1)` with `sup|a~|, sup|b~| = O(1)`. Every perturbation tends to `0`, so `cond(C) = O(1)` uniformly. |
| GMPS section 12.4 | **read** (line "λ is unbounded in Q_δ as τ→0" and "λ > λ̂_S > 1"). |
| `b4-m1-margin-negative-03-computable-horseshoe` | **read**, incl. its section 7 (first noncomputable constant = the cone-field threshold). Agrees; this leaf corrects, not repeats, the earlier `b9`. |
| `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts` | **read in full.** J1-J7, the guess counter, the promise reading. |
| `b4-m1-margin-a2-margin-iff-bounded-diameter` | **read** (head and its Theorem A). The H-free equivalence "uniform margin iff bounded diameter", used for the discontinuity. |
| `b4-o-oscillatory-c9-m1-interface` | **read** (its section 4). The strip-width rate obstruction `h^+_{1,n} -> 0` with no rate. That is a different quantity (section 6), not the contraction. |
| `CORE-c2-m1.md`, `B-NONH-AUDIT.md` section 6, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | read. |
| Wiggins, *Global Bifurcations and Chaos*, Thms 2.3.3 and 2.3.5 (GMPS cite them for Thm 6.1) | **not opened.** HYP-UNI below is the standard consequence; named, not derived. |

Joins made by reading, which no program checks (each a named `sorry` in the program):

* **J1.** GMPS Thm 1.4: `X ~ N^Z x T`, and `P^M` on X is conjugate to `(w, th) -> (sigma w, th + f(w))`.
* **J2.** Uniform control on X: pair `{0,1}` nearest, gaps `>= d0 > 0`, `E < 0`, all `t >= 0`.
* **J3.** Symbol size: `Psi(w_n) <= R_n <= Phi(max symbols near n)`, `Psi -> infinity`, `Phi` finite
  nondecreasing.
* **margin-diameter.** The H-free equivalence of `b4-m1-margin-a2` Theorem A: a uniform turn margin
  exists iff the far-body diameter is bounded. So M1 on X is `sup_n R_n < infinity`.
* **H2.** GMPS Prop 6.5: the return map satisfies the cone hypotheses H1, H2 with one `mu in (0,1)`,
  `mu` depending on `delta, kappa~` only, **not on the symbol**.
* **CHART.** GMPS Prop 12.4: the adapted basis `C(omega) = C_{2,1} C~ C^S_b` has `C_{2,1}` with
  entries `O(1)` (`sup |a~|, |b~| = O(1)`), `C~` off-diagonal `a, b = O(tau^{3/5-Ca} delta^{1/5})`
  (Lemma 12.3: entries `O(tau^{1/5-Ca}, delta)`), and `C^S_b` off-diagonal `|V_{2,1}| = O(kappa~)`.
  Each perturbation tends to `0`, so `cond(C(omega)) = O(1)` uniformly on X; write `C` for that
  constant. Hence H2 is uniform in the fixed Euclidean metric, at the cost of the fixed factor `C`.
* **HYP-UNI.** Uniform hyperbolicity with cone contraction `mu` shrinks the cylinder fixing `m`
  backward and `n` forward symbols to diameter `O(mu^{min(m,n)})`. Standard coding theory; not opened.
* **EFFECTIVITY.** The rational boxes `B_u` (limits `h(w,0)`) are computable from `u`, with a
  computable modulus. This is the residual (section 4).

A float run is a guess and not a proof. No float is used; the program is exact rational arithmetic.

## 3. The counter and the deficit (the arithmetic)

The counter is `c2-m1-c3` section 3: for a Sigma_2 set `A` with decidable matrix `P`, `a_s(e)` is the
least `a <= s` with `P(e,a,b)` for all `b <= s` (else `s+1`), `c(e,s)` counts the changes of `a` up to
`s`, and `w^e_n = 1 + c(e,n)` (`= 1` for `n < 0`). It is computable uniformly in `e`, nondecreasing,
bounded iff `e in A`, and `-> infinity` iff `e not in A`. The step fact (checked):
`0 <= c(e,n) - c(e,n-1) <= 1` and `c(e,n) <= n`, so `w^e_n <= n + 1`
(`the_counter_symbol_is_at_most_one_more_than_its_index`).

Let `c(w) in (0,1]` be the contraction factor of the return map on its stable direction at a window with
symbol `w`, and `delta(w) = 1/c(w) - 1 >= 0` the **expansion deficit**. The cylinder around `h(w,0)`
that fixes `n` forward symbols `w^e_0..w^e_{n-1}` (and the past symbols, all `1`, for `m` steps) has
stable width `<= (const) * prod_{k<=n} c(w^e_k)` and unstable width `<= (const) * mu^m`, so its
diameter is at most the larger. With `w^e_k <= k+1`, a **diagonal** bound on `delta(k)` is the right
object. The earlier version stopped here and asked for summability; section 4 answers it.

## 4. GMPS gives a uniform deficit, so J5 is effectivity

**(a) The deficit is bounded below.** GMPS Prop 6.5 (read) gives H2: there are `kappa_u, kappa_s, mu`
with `0 < mu < 1 - kappa_u kappa_s`, `kappa_u = O(delta) + O(kappa~)`, `kappa_s = O(1)`,
`mu = O(kappa~)`, such that on all of X the unstable cone expands by at least `mu^{-1}` and the stable
cone contracts by at most `mu` **in the adapted basis**. That is not yet the fixed metric: Prop 12.4
(read) gives the adapted basis `C(omega) = C_{2,1} C~ C^S_b` whose perturbations from the fixed
`O(1)`-entry matrix `C_{2,1}` are `O(tau^{3/5-Ca} delta^{1/5})` and `O(kappa~)`, both `-> 0` (section
2). So `cond(C(omega)) <= C` for one constant `C` independent of `omega` and the symbol, and the
per-return stable contraction in the fixed metric is `c(w) <= C mu` for **every** symbol `w`. Since
`mu = O(kappa~)` and `kappa~` is taken small enough that `C mu < 1`,

    delta(w) = 1/c(w) - 1 >= (C mu)^{-1} - 1 =: delta_0 > 0,   uniformly in w.

The earlier draft wrote `mu^{-1} - 1` and dropped the chart-change constant `C`; the correct uniform
floor is `(C mu)^{-1} - 1`. It is still positive, because `C` is fixed and `mu < 1/C`, so the
conclusion is unchanged.

**(b) `delta -> 0` is false.** Part (a) alone gives `delta(w) >= delta_0 > 0` for **every** symbol, so
`delta` does not tend to `0` and the earlier version's premise is refuted. GMPS §12.4 (read) adds that
the *unstable* stretching rate `lambda` (of the two rates `lambda, lambda_S` with `lambda > lambda_S >
1`) is **unbounded as `tau -> 0`**, the deep excursion with a large symbol, so the map is *more*
expanding for larger symbols; that is consistent with the uniform lower bound but is **not** needed for
it. GMPS state no monotonicity of the *stable* contraction `c(w)`: "nonincreasing" is neither claimed
nor used here, and nothing here asserts that `delta` increases with the symbol.

**(c) Therefore the deficit is not summable.** `delta(k) >= delta_0 > 0` gives `sum_k delta(k) =
infinity`. The program checks the arithmetic: a constant deficit `d0` gives the exact product
`(1/(1+d0))**n` (`a_constant_deficit_gives_a_geometric_product`), which reaches any precision
(`the_uniform_product_tends_to_zero`); and no summable profile stays above a positive floor
(`a_deficit_with_a_positive_floor_is_not_summable`).

**(d) The geometric content of J5 holds uniformly.** With effective per-symbol contraction
`mu' := C mu < 1`, the cylinder around any `h(w,0)` shrinks at rate `mu'` in either block length
(HYP-UNI), uniformly in `w` (`uniform_contraction_makes_the_cylinder_shrink`,
`a_two_sided_cylinder_reaches_any_precision`). So the shrinking part of J5 is **not** where the open
part lies, and there is **no** unbounded-symbol residual.

**(e) J5 reduces to effectivity.** Shrinking to a point is not computability: to *compute* `h(w,0)` the
boxes `B_u` must be computable, with a computable modulus. GMPS print every threshold as "large or
small enough" (`Theta*, rho, kappa~_0, M`, and the cone threshold), so no modulus is published. The
first noncomputable constant is the uniform expansion on the cone (the same constant `negative-03`
names). This residual is **the same at every point of X**; it does not split by symbol. So:

> **The GMPS route to J5 is effective iff its boxes are computable.** J5 itself is neither proved nor
> refuted; it is reduced to **EFFECTIVITY** of the GMPS construction. If the cone threshold and the box
> data are effective, the GMPS construction computes `h(w,0)` at every point of X, so J5 holds; if they
> are not, this route establishes J5 nowhere and J5 is left open (another effective construction might
> still give it).

This is the sharpest form of the residual. It dissolves the earlier "summability / unbounded-symbol"
framing and locates the one open constant.

## 5. The discontinuity of M1 on X — decided, conditional on J1-J3 and margin-diameter

This part uses no computability, no J5, no H2; only J1-J3 and the H-free margin/diameter equivalence.
It answers the task's second question.

**Theorem C.** Under J1-J3 and margin-diameter, for `x in X`:

    M(x)   iff   sup_n w_n < infinity.

In `X ~ N^Z x T` the M1 set is the bounded-forward-symbol set. It is **meagre**, **dense** and
**codense** in X, and its indicator is **discontinuous at every point of X**.

*Proof.* *The identity.* By J2, on all of X the pair `{0,1}` is nearest, all gaps `>= d0`, `E < 0`; so
"same pair on consecutive trips" holds automatically and M reduces to the radius and the common margin.
By margin-diameter, a common margin exists iff `sup_n R_n < infinity`.

(<-) If `sup_n w_n <= k`, then by J3 and `Phi` nondecreasing `R_n <= Phi(k) =: K` for all `n`, so the
diameter is bounded and M holds.

(->) If `sup_n w_n = infinity`, take `n_j` with `w_{n_j} -> infinity`. By J3 `Psi(w_{n_j}) -> infinity`
so `R_{n_j} -> infinity`, whence `sup_n R_n = infinity`, so by margin-diameter there is no common
margin and M fails. ∎

*Meagre.* `M = union_{K>=0} C_K`, `C_K = {w : w_n <= K for all n >= 0} x T`. Each `C_K` is closed (a
countable intersection of the closed coordinate conditions `w_n <= K`). It has empty interior: a basic
open set of `N^Z x T` fixes finitely many coordinates and an arc, leaving a forward coordinate free;
set it to `K+1` to leave `C_K`. So each `C_K` is nowhere dense and M is a countable union of nowhere
dense sets.

*Dense and codense.* Any basic open set contains a bounded-forward point (set the free forward
coordinates to `1`) and an unbounded-forward point (set a free forward coordinate large), so M and its
complement are both dense. The complement is `intersection_K (X \ C_K)`, a countable intersection of
open dense sets, hence dense `G_delta` (Baire).

*Discontinuous everywhere.* At any `x in X`, every neighbourhood meets M and its complement, so the
indicator of M is not continuous at `x`. ∎

Program checks: every cylinder has a free forward coordinate and meets a bounded and an unbounded
sequence (`every_cylinder_meets_bounded_and_unbounded_sequences`,
`a_free_forward_coordinate_always_exists`); `C_K` has empty interior in the model
(`the_bounded_symbol_set_has_empty_interior_in_the_model`).

**Answer to the task's question.** "Is the M1 set discontinuous everywhere on X?" — **yes**. It is a
topological fact about the bounded-symbol set in `N^Z x T`, independent of J5, H2 and the boxes. The
earlier version derived the identity from the turn sandwich; here it follows from the H-free
margin/diameter equivalence (which itself rests on that sandwich), so the identity is the same.

## 6. Two different quantities that must not be confused

The repo carries two "rates", and the earlier `b9` conflated them:

* **The strip-width rate** `h^+_{1,n} -> 0` (`c9-m1-interface`): the p-extent of the strip `H_n`. Prop
  6.4 (read) fixes **no** rate for it. It governs the **apocentre** scaling (LS), not the cylinder
  contraction.
* **The contraction rate** per return: a single `mu in (0,1)` from H2 (Prop 6.5, read). It is uniform in
  the symbol and is what governs J5.

`H_n` being thin does **not** weaken the contraction; a thinner strip only makes the cylinder smaller.
So `c9`'s honest "no rate for `h^+_{1,n}`" is a statement about the apocentre and does not reopen J5.
What J5 needs is `mu` (uniform), and its *effective* value. This separation is the point of sections 4
and 5.

## 7. What is not shown

* **EFFECTIVITY.** The whole residual. An effective rerun of the GMPS §4-6 construction (explicit
  `Theta*`, `kappa~_0`, and the cone threshold) would prove J5; a proof that the cone threshold has no
  computable witness would refute it. Neither is done here.
* **H2 and CHART.** Read as statements of GMPS, used as joins. The analytic estimates that feed Prop
  6.5 (§5, §7-11, App A-C) were not read; nothing here depends on their content beyond Prop 6.5's
  conclusion.
* **HYP-UNI.** Standard (Wiggins 2.3.3, 2.3.5, which GMPS cite for Thm 6.1), not opened. This is the
  one dynamical join the corrected geometric claim rests on.
* **The inverse conjugacy.** Not what the reduction uses; `c2-m1-c3` Correction 1 stands. This leaf is
  about the forward map `h`.
* **Rational starts, and `m0 = m1`.** Untouched, as in `c2-m1-c3` and `b4-a-admission-m1-hardness`.
  GMPS's J1 needs `m0 != m1`.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-b9-j5-computability.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b9-j5-computability.chem.py
```

Both print the six `@main` lines (recorded above `@main` in the program), then
`not finished (24 theorems; resting 11 on sorry, 4 on assumptions)`. The direct assumptions are the
three `given`s of the counter theorem and the two `given`s of the chart-change lemma (`C >= 1`,
`C mu < 1`); the two assembly theorems inherit them, which is the count of 4. All are supplied by GMPS
(the bounded condition number) and by taking `kappa~` small (`C mu < 1`). `--sorries` lists the eight
named sorries of section 2: `gmps_theorem_1_4_skew_shift`, `gmps_uniform_control`, `gmps_symbol_size`,
`the_margin_is_the_diameter`, `gmps_uniform_cone_condition`,
`the_adapted_charts_have_bounded_condition_number`,
`uniform_hyperbolicity_gives_a_geometric_coding_modulus`, `the_gmps_boxes_are_computable`. No theorem is
false. Exact rational arithmetic only; no float literal. Markdown is under 500 lines. `general_theorem.chem.py`
and every other leaf were not touched. The owned program passes `uv run ruff check` and
`uv run ruff format --check` with no error (no E501, B007, RUF005 or RUF060); the earlier note that
every leaf carries `E501` was wrong, as `b4-m1-margin-a2` is also clean.
