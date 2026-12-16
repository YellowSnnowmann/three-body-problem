# h4-k6-herman-flux-zero-d-uniform: flux zero reduces to the slice bound, and the density is not the obstruction

Round 6 leaf, core **k6-herman**, kind new-math. It serves obligation (3) of the k6
section of [H-ROUND3](H-ROUND3.md) ("prove flux zero: FZQ and RD5, or hypothesis (C)")
and J3 of [h42-area-density-and-crossing](h42-area-density-and-crossing.md). Program:
[h4-k6-herman-flux-zero-d-uniform.totum.py](h4-k6-herman-flux-zero-d-uniform.totum.py).

**Verdict: proved-conditional. Strict closure: no.** Flux zero on the band holds for
`p <= p0` with `p0` free of `d` along **two independent routes**, and this pass shows the
route the previous pass took is the *weaker* one:

1. **Route A (exactness, sharpest).** The reduced return `Phi` is exact on the band,
   `Phi^*theta - theta = d(W - |l| psi^)`, whenever the slice `s` keeps a nonzero part
   perpendicular to `L` along the orbit segments — i.e. `|c| < 1`, `c = k.m`. Then the
   flux is zero with **no density input at all**. This is the theorem of
   [h42-exact-reduced-return](h42-exact-reduced-return.md) (Claim B, the Theorem), the
   same statement as Proof 2 of [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md)
   and as `J-flux` of [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md).
   Its input is hypothesis **(C)** of
   [r2-g3-slice-not-parallel](r2-g3-slice-not-parallel-to-L-along-segments.md), which the
   task names; the band gives it as `c = sigma p + O(p^2)`, `d`-free (note 183 section 2).
2. **Route B (quantisation + density).** `c(G;C)` is an integer multiple of the quantum
   `2 pi |l|`; if the density on the swept strip is `2 pi p^2 (1+e)` and the drift
   `sup|tau|` are small enough that `2 pi p^2 (1+e_max) sup|tau| < 2 pi s/p`, the integer
   is `0`. This is the previous pass's route; FZQ (`1+e <= 2`) and RD5 (`sup|tau^| <= 1/2`)
   are its inputs.

Two corrections, both made here rather than repeated.

* **The previous pass's "density obstruction" is spurious.** It concluded the genuine
  obstruction is a `d`-power `q >= b0/a` in the graph-`lambda`-tangent (density). It is
  not. The graph transform of
  [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) gives a **`d`-free**
  graph, `||z - z_*||_{C^5(lambda,t)} <= C p^{N_av-65} d^{N_av-70}`, a positive power of
  `d`. Its `lambda`-tangent, hence `1+e`, carries no `d`-power, so FZQ (Route B) holds as
  soon as the graph transform `ROWS` does. There is no residual density obstruction to
  carry.
* **Route B is not the only route, and not the sharpest.** Route A needs no density, no
  twist and no derivative bound; its single input is the slice bound `|c| < 1`. The
  previous pass reduced flux zero to FZQ and analysed (C) only as a possible second route,
  dismissing it. This pass reads the proof body of (C) (section 6) and separates the two
  routes.

What stays open: the input of Route A is the slice bound (C), read from the band; the
input of Route B is FZQ `= ROWS + FT`. Neither is machine-checked, no second agent has
checked this leaf, and the two are not independent (both rest, through the band, on the
same outer-eccentricity margin). No unconditional statement about the real map is claimed.

## Sources, read status, and joins

**Read** means opened in this worktree and followed. **Quoted** means repeated from
another file; nothing here checks it.

* [h42-exact-reduced-return](h42-exact-reduced-return.md), all. **Read in full.** Its
  Theorem is `Phi^*theta - theta = d(W - |l| psi^)` on `U`, `W` and the lifted re-rotation
  angle `psi^` single valued, under J1, J4, J5, **J6** (the slice `s` keeps a nonzero part
  perpendicular to `L` along every segment). J6 is `|c| < 1`, `c = k.m`.
* [r2-g4-exactness-period-join](r2-g4-exactness-period-join.md), all. **Read in full.**
  Claims 1 to 5: `c` is a flux, independent of the loop and the primitive; `c = -2 pi |l| w`
  with `w` the winding of the circle-valued `psi`; `w = 0` when the segments stay in the
  slice domain; the toy map with nonzero flux and no intersection property.
* [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), all. **Read in
  full.** Its `J-flux`: zero signed flux on the whole `|r| <= 2` band, conditional on
  `J6-slice` (from r2-g3), `J7-graph` (`S4(EXCL)`), `J7-base-flow` and `J7-drift`. Its
  section 8 is the averaged-chart exactness.
* [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md), all.
  **Read in full.** It consumes `EXACT` (flux zero) to show the Herman output graph is
  invariant (`mu = 0`). It does not supply flux zero; it is the consumer.
* [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md),
  all. **Read in full, including the proof body of (C)** (sections 2 to 5). Its conclusion
  is `|c| <= 1/2` along every segment from `U`, under G1 to G5 and J-chart. The bootstrap's
  binding condition is P5 (section 6 below).
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), all. **Read in full.** Its
  (16), (17) give the `d`-free `C^5` invariant graph from `ROWS` and `CT`.
* [h4-k2-graph-area-density-d-uniform](h4-k2-graph-area-density-d-uniform.md), all.
  **Read in full.** Its (2.2), (2.4) give `eta = -Omega_w(v_l, v_t)/(2 pi p^2)` with no `d`
  in the denominator; its section 6 the `C^4` product.
* [h4-k6-herman-d-uniform-graph-s4excl](h4-k6-herman-d-uniform-graph-s4excl.md), all.
  **Read in full.** `S4(EXCL)` and `SUP_lam`; the graph-gap loss is a fixed integer; the
  cutoff `a(B+J+10) < b0` covers it with `J >= N_av+2`.
* [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md), all. **Read in full.**
  Proof 1 (quantisation + chart bounds) and Proof 2 (the homotopy, `= (C)`).
* [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md), all. **Read in full.** Lemma
  FZ: flux zero from FZQ and RD5; the "zero on every circle" step.
* [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md)
  and [h42-area-density-and-crossing](h42-area-density-and-crossing.md), heads. **Read in
  part.**
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2. **Read.** Section 2 gives
  `c = sigma p + p^2 v + O(p^3)` with `v` bounded and `sigma` a constant (the band).
* [Note 184](../notes/184-b-polar-band.md), sections 2 to 4. **Read.** Section 2 the
  alignment argument (`c -> 0`), section 3 the graph construction with `O_d` constants,
  section 4 the flux/intersection argument (the "single small lift" sentence h42 corrects).
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5. **Read.** Section 3 the
  per-circuit `t`-drift `O(p^-5 exp(-b0/p^3))`; section 4 the twist (5) and the return
  error (6) `C eps^{-B} exp(-b0/p^3)`, `eps = p d`; section 5 the cutoff `a(B+J+10) < b0`.
* [LEAF_B.md](../../LEAF_B.md) (H, H6, H7), [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md),
  [H-ROUND3.md](H-ROUND3.md) (k6), [CORE-H-k6-herman](CORE-H-k6-herman.md). **Read.**
* [r3-k6-herman-flux-zero-slice.totum.py](r3-k6-herman-flux-zero-slice.totum.py) and the
  previous version of this file. **Read**, to avoid repeating their reduction.
* Notes 89 (3), 95, 100, 52, 101, 104, 105 and the earlier `h4-k6-herman-*` siblings.
  **Quoted** through the leaves above, not all re-read.
* Textbook, from memory, not looked up: a continuous path in the circle has a real lift
  from a given start; a circle map homotopic to a constant has winding zero; a closed
  one-form has equal periods on homologous loops; `H_1` of the annulus is `Z`; Stokes on a
  2-chain; `exp(z) >= z^N/N!` for `z >= 0`.
* Herman 1986, Rüssmann, Neishtadt, Arnold-Kozlov-Neishtadt, Lazzarini-Marco-Sauzin.
  **Not read and not used.** This leaf proves one hypothesis of Herman's application; it
  does not touch the theorem.

**Joins no program checks** (all by reading): the quantisation `c = -2 pi |l| w` and the
independence of `c` from the loop (r2-g4 Claims 1, 4, re-read not re-derived, named `sorry`);
the real lift of `psi` and the homotopy of r2-g4 Claim 5 (h42 Claim C); Stokes on a 2-chain
with `C^1` boundary; the Darboux pairing `Omega(E_lambda, E_t) = -2 pi p^2 + Omega_w(v_l, v_t)`
of h4-k2-graph-area-density (2.2); the chart identification of note 185 (`tau^ = e2`,
`j = t/d`); note 185 section 3's drift bound; note 183 section 2's `c = sigma p + O(p^2)`.

**Named sorries in the program (three):** `the_quantisation_joins_the_flux_to_the_winding`
(the r2-g4/r3-k6 claims, read), `the_real_lift_kills_the_winding` (h42 Claim C, read), and
`the_band_slice_bound_is_uniform_in_d` (the input of Route A, section 6).

## 1. Statement and notation

Fix unequal inner masses, floor one. Let `0 < p <= 1`, `0 < d <= d0 <= 1`, `t = d j`,
`lambda in R/Z`, and let `G(lambda,t) = (lambda + alpha, t + tau)` be the exact band return
map on the invariant graph `M` of the shrinking band `2d <= t <= 5d`, with `tau` the
`t`-drift and `tau^ = tau/d` the scaled drift (`alpha` is the rotation of the return, not the
form `omega` below). Let `theta` be the section primitive, and restrict its differential to
the invariant graph `M`. The Darboux pairing (join (vi)) is
`Omega|_M = (-2 pi p^2 + Omega_w) dlambda ^ dt`, so
`omega = d theta = -Omega|_M = 2 pi p^2 (1+e) dlambda ^ dt` with
`e = -Omega_w/(2 pi p^2)` and `1+e > 0` (the `-2 pi p^2 + Omega_w` form is `Omega`, never
`omega`; the two signs are fixed once and used consistently below). Let `C = {t = 5d/2}` be a
circle in the band. The flux is

    c(G; C) = int_{G(C)} theta - int_C theta.

Write `s = rho sqrt(K) > 0`, so that the quantum is `2 pi |l| = 2 pi s/p` (the program uses
`P = pi > 3`). The band drift bound of note 185 section 3 is

    sup|tau| <= C p^-5 exp(-b0/p^3),   C, b0 free of d,                     (D)

and H6's single cutoff note 185 section 5 is `a(B+J+10) < b0`, whence `a < b0` (`J >= 1`).

> **Lemma (flux zero, `d`-uniform).** For `0 < p < p0` with `p0` free of `d`, and every `d`
> in `[exp(-a/p^3), d0]`, the flux `c(G; C)` is zero. It holds on **Route A** under (C), the
> slice bound `|c| < 1` on the band, and on **Route B** under (FZQ) `1+e <= 2` and (RD5sup)
> `sup|tau^| <= 1/2`.

`p0` carries no `d`: that is the uniformity.

## 2. The flux is a quantum, so "small" means "below the quantum"

By the quantisation (join, r2-g4 Claim 4(ii), r3-k6-flux-zero-slice section 2),

    c(G; C) = -2 pi |l| w,    w in Z,   |l| = s/p.                           (2.1)

So `c = 0` if and only if `|c| < 2 pi |l| = 2 pi s/p`; a nonzero flux is at least one
quantum in absolute value and cannot be made zero by any smallness short of that
(`a_nonzero_flux_is_at_least_one_quantum`). Both routes therefore only have to bound `|c|`
below the quantum, `2 pi s/p`.

## 3. Route B: the strip bound, and its sharp form

Assume (FZQ) `1+e <= 2` on the band and (RD5sup) `sup|tau| <= d/2`. Here (RD5sup) is the
read reduction of the note 185 section 3 drift bound (D), not re-derived here; it is used as
a hypothesis, not claimed discharged. The image `G(C)` is the
graph `t = 5d/2 + tau(lambda)`; let `R` be the region between `C` and `G(C)`. It lies in the
strip `|t - 5d/2| <= d/2`, inside the band. With `d theta = omega|_M` and Stokes on the
smooth chain, `c = int_R 2 pi p^2 (1+e) dlambda ^ dt`, so

    |c| <= 2 pi p^2 (1+e_max) int_0^1 |tau(lambda)| dlambda =: 2 pi p^2 (1+e_max) I_tau,  (3.1)

where `e_max` is the sup of `e` over the strip. The program checks the two ends
(`the_strip_bound_is_density_times_drift`).

**The sharp form.** Route B does not need (FZQ) at all; it needs only that the product of
the density excess and the drift integral beat the quantum. Using (D),

    |c| <= 2 pi p^2 (1+e_max) C p^-5 exp(-b0/p^3),                          (3.2)

and `|c| < 2 pi s/p` holds as soon as

    1 + e_max < (s/C) p^2 exp(b0/p^3).                                      (3.3)

The right side is **exponentially large** in `p`. So the density may carry a `d`-power
`q` with `q a < b0` and (3.3) still holds (`a_d_power_below_b0_over_a_is_absorbed`). (FZQ),
`1+e_max <= 2`, is the special case `q = 0` and is more than sufficient: it gives
`|c| <= 4 pi p^2 d` and `p0 = (s/2)^{1/3}` free of `d`
(`fzq_is_a_special_case_of_the_sharp_condition`). The program checks both, and that the
strict inequality is what the quantisation needs.

## 4. Route B, corrected: FZQ follows from the graph transform; there is no density obstruction

The previous pass kept section 3 with (FZQ) as the input and concluded (its section 6) that
the exact obstruction is a `d`-power `q >= b0/a` in the graph-`lambda`-tangent. **That
conclusion is not correct.** The graph transform of
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) gives, from `ROWS` and `CT`,

    ||z - z_*||_{C^5(lambda,t)} <= C p^{N_av-65} d^{N_av-70},   N_av >= 70,   (4.1)

a **positive** power of both `p` and `d`. The forcing at the zero graph is `D4 = C eps^-B
exp(-b0/p^3)`, `eps = p d`; the `eps^-B` (equivalently `d^-B`) is **not** the graph's
`d`-power, because the invariant graph is the fixed point of a contraction of ratio
`1 - kappa p^5`, and the exponentially small forcing is `o(eps^{N_av})` for every prescribed
`N_av` (the `exp(-b0/p^3)` beats `eps^-B = p^-B d^-B`, since `d = exp(-a/p^3)` and the net
exponent `(b0 - B a)/p^3` is positive by H6's cutoff). So the graph, and its
`lambda`-tangent `d_lambda h`, are `d`-free small.

The density excess is `e = -Omega_w(v_l, v_t)/(2 pi p^2)` with `v_l = d_lambda wtilde =
d_lambda W + D_z W . d_lambda h` (h4-k2-graph-area-density (2.2), (6.1)). Its section part
`d_lambda W` is `d`-free by Lemma P of that leaf (the averaged Hamiltonian's
`lambda`-oscillatory part is the exponentially small remainder `F` of note 185 (1), whose
`lambda`-derivative is `d`-free small by Cauchy on the `d`-free tube). Its graph part
`D_z W . d_lambda h` is `d`-free by (4.1). So

    1 + e = 1 + O(p^{N_av-67})  (d-free),  hence 1 + e <= 2 for p <= p0.     (4.2)

So **(FZQ) holds as soon as `ROWS` does**; the density never carries a surviving `d`-power,
and the "obstruction `q >= b0/a`" of the previous pass does not arise
(`the_graph_transform_gives_no_surviving_d_power`). Route B's single substantive input is
therefore `ROWS`, the same input as `S4(EXCL)`, exactly as CORE-H-k6 states. What Route B
does **not** give is independence from `ROWS`.

## 5. Route A: exactness reduces flux zero to the slice bound, with no density

Route A is the sharper route and the previous pass under-used it. By
[h42-exact-reduced-return](h42-exact-reduced-return.md) (Claim B, the Theorem), under J1,
J4, J5 and **J6** `= {the slice `s` keeps a nonzero part perpendicular to `L` along every
orbit segment from `U`}`,

    Phi^*theta - theta = d(W - |l| psi^)   on U,                             (5.1)

with `W` (the action along the segment) and `psi^` (the **real** lift of the re-rotation
angle, the integral of the turning rate of `s` about `L` along the segment) both smooth and
**single valued**. Hence the period of `theta` over any loop in `U` equals the period over
its image: no quantisation, no density, no twist. On the invariant graph `M subset U` this
is `c(G; C) = 0` for every circle `C` in the band
(`exactness_forces_flux_zero_on_the_band`; program: the algebraic period identity).

The single input is J6 `=` (C). It is equivalent to the slice bound `|c| < 1`, `c = k.m`:
h42's J6 is `|s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2) > 0`, i.e. `|c| < 1`. Route A is
therefore flux zero **with no density input at all**, and it also gives the invariant-circle
conclusion directly: by [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md),
(5.1) is exactly the `EXACT` it consumes to force `mu = 0` for the Herman output graph.
Route A is the route the parent actually uses.

**Route A is `d`-uniform on the band.** By note 183 section 2, on the band
`c = sigma p + p^2 v + O(p^3)` with `v` bounded and `sigma = nu sqrt(K)/(2 gamma)` a
constant, both free of `d`. So `|c| <= 1/2` for `p <= p0` free of `d`
(`the_band_gives_the_slice_bound_free_of_d`). This is the (C) hypothesis itself, read from
the band (note 183 section 2, G3 of r2-g3, and the alignment argument of note 184 section
2). Under it, Route A closes with `p0` free of `d`.

## 6. Reading the proof body of (C) (the task's alternative)

Route A's input (C) is read from the band, but the task asks for its proof body, which was
unread in the earlier passes; this pass reads
[r2-g3-slice-not-parallel](r2-g3-slice-not-parallel-to-L-along-segments.md) in full. Its
result is `|c| <= 1/2` on every segment, by a bootstrap G(t1) with four constraints
(i) `eps <= -0.45`, (ii) `|s| >= 0.93`, (iii) `|A| <= a_+`, (iv) `0.9 P0 <= P <= 1.1 P0`.
Its constants are `C1 = 1.7e4 gamma / (sqrt(K) (1-a_+)^2)`, `T = 15 P0^{3/2}/(sqrt(K)
(1-a_+)^2)`, and the drift bounds are `|s(t)-s(0)| <= C1 pi0^3`, `|eps(t)-eps(0)| <=
C1 pi0^3`. The binding smallness condition is **P5**:

    6 C1 (1.05 p)/(rho K) < a_+^2 - a_max^2 = (1 - a_max)(1 + 3 a_max)/4,    (6.1)

with `a_max^2 <= 1 - 2 d/(rho K) + O(p)`, so `a_+^2 - a_max^2 = (1-a_max)(1+3a_max)/4`
satisfies `1 - a_max = O(d/(rho K) + p)` and the margin is `~ d/(rho K)`. With
`C1 ~ 1.7e4 (rho K/d)^2` (the `(1-a_+)^{-2} = (rho K/d)^2` in `C1`), (6.1) reads
`6.3 C1 p < d`, a **power law** in `d`; the program checks the algebra
(`the_p5_binding_condition_is_a_power_law`, with the margin step
`the_eccentricity_margin_is_d_over_rhoK`) and that even a `d`-free
tidal constant `C'` leaves the same margin condition `d >= 6.3 C' p`
(`a_d_free_tidal_constant_still_needs_the_margin`). So **r2-g3's written proof of (C) does
not reach `d = exp(-a/p^3)`** — exactly the previous pass's finding, which is confirmed.

**What this does and does not say.** It says the *proof* in r2-g3 is a power law. It does
not say the *hypothesis* (C) is false on the exponential range: the band value
`c = sigma p + O(p^2)` (note 183 section 2) is `d`-free, and the alignment argument of note
184 section 2 (`c -> 0`), which note 185 section 3 states persists uniformly to `t = 0`,
gives the same. The two are different statements, and the previous pass conflated them when
it wrote that the `(C)` route "is a power law and does not reach the exponential range": the
route's *input* reaches the exponential range (it is `c = O(p)`, `d`-free); only r2-g3's
crude constant `C1 ~ (rho K/d)^2` does not. So Route A's honest status is: flux zero,
`d`-uniform, conditional on the slice bound (C); and (C) is a read band input whose only
*independent written proof* is a power law, i.e. r2-g3 does not by itself discharge (C) on
the exponential range. That is the residual of Route A.

## 7. The obstruction, carried to the parent

The two routes bottom out in different places, and neither is a density obstruction.

* **Route A** needs the slice bound (C), `|c| < 1`. The band gives it (`d`-free), but the
  only written proof (r2-g3) is the power law (6.1), whose constant is `(1-a_+)^{-2}`. The
  genuine open step is a **`d`-uniform proof of (C)** — equivalently a bound on the drift of
  `c` over one circuit that beats the eccentricity margin `a_+^2 - a_max^2 ~ d/(rho K)`. The
  margin shrinks with `d`; a `d`-uniform proof needs the true (small) circuit drift of `s`,
  not r2-g3's `C1 pi0^3`.
* **Route B** needs (FZQ), which by section 4 is `ROWS + FT`, i.e. the `d`-uniform graph
  transform (`S4(EXCL)`), the same open input as the transport. It is not a density
  obstruction.

Both routes are therefore open **only** through inputs the round-3/4 audits already name:
`ROWS`/`S4(EXCL)` (for Route B, and for the segment inclusion of
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md)), and a `d`-uniform
slice bound (for Route A). There is **no** independent obstruction in the density, and the
previous pass's `q >= b0/a` boundary is withdrawn. The consequence is not weakened: it is
that flux zero is *not* blocked by the density, so the parent H43/H44 should carry its
flux input as **the slice bound (C)** (Route A, no density) with **FZQ** as a redundant
alternative, not as the sole input.

**A model that shows the input cannot be dropped.** The shear
`F(lambda,r) = (lambda + gamma + r, r + eps)`, `eps != 0`, is area preserving, twist-exactly-one
and flux `eps != 0`, and has no invariant essential circle (r2-g4 section 6). So area
preservation and a twist do **not** give flux zero; the slice bound is a real hypothesis,
not an artefact. The program checks the algebra of the toy
(`the_toy_has_determinant_one_and_flux_eps`); the map itself is the sibling leaf's.

## 8. What is shown, and what is not

Shown by hand and exact arithmetic:

1. The quantisation `c = -2 pi (s/p) w` and `c = 0 iff |c| < 2 pi s/p` (section 2).
2. Route B's strip bound (3.1), its sharp condition (3.3), and (FZQ) as the `q = 0`
   special case with `p0 = (s/2)^{1/3}` (section 3).
3. That the graph transform (4.1) makes the density excess `d`-free (4.2), so (FZQ) follows
   from `ROWS` and the previous pass's `d`-power obstruction does not arise (section 4).
4. Route A: exactness (5.1) gives flux zero with no density, and the band gives `(C)` as
   `c = sigma p + O(p^2)`, `d`-free (section 5).
5. r2-g3's bootstrap binding condition P5, the power law `d >= 6.3 C1 p`, and that a
   `d`-free tidal constant leaves the same margin condition (section 6).
6. The toy: area + twist does not give flux zero (section 7).

Not shown, and named open:

* **(C)**, the slice bound, as a `d`-uniform statement proved without r2-g3's crude
  constant. The band value `c = sigma p + O(p^2)` (note 183 section 2) and the alignment
  argument (note 184 section 2, note 185 section 3) are read, not re-derived. Named `sorry`
  as `the_band_slice_bound_is_uniform_in_d`.
* **The quantisation and the real lift** (2.1), (5.1): read from r2-g4 and h42, not
  re-derived. Named `sorry` as `the_quantisation_joins_the_flux_to_the_winding` and
  `the_real_lift_kills_the_winding`.
* **(FZQ) `= ROWS + FT`** for Route B: `ROWS` is open; the section flatness `FT` rests on
  `CH-lambda`'s `d`-free tube. Section 4 shows (FZQ) follows from them; it does not prove
  them.
* **Note 185 section 3** (the drift bound (D)) is read, its angular equations not
  re-derived; note 183 section 2's `c = sigma p + O(p^2)` is read.
* **A second-agent check** of this leaf.

**Strict closure: no.** Every step of sections 2 to 7 is shown or is a named read join, but
the two substantive inputs — the slice bound (C) `d`-uniformly, and `ROWS` for the density
route — are open, and no second agent has checked this argument. The reduction is exact and
the density is not an obstruction; closure is not claimed.

## 9. Checks run

    uv run totum three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py

    three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py: not finished
      (16 theorems; resting 3 on sorry, 13 on assumptions)

    uv run totum --sorries three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py

    three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py: not finished
      (16 theorems; resting 3 on sorry, 13 on assumptions)
      three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py:40: theorem 'the_quantisation_joins_the_flux_to_the_winding'
        to show: the quantisation c = -2 pi |l| w with w an integer and |l| = s/p, and c independent of the essential loop (read from r2-g4-exactness-period-join, not re-derived)
      three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py:53: theorem 'the_real_lift_kills_the_winding'
        to show: the real lift psi^ of the re-rotation angle exists under J6, so the winding is zero (h42-exact-reduced-return Claim C, read)
      three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py:295: theorem 'the_band_slice_bound_is_uniform_in_d'
        to show: the slice bound (C) |c| < 1 on the band uniformly in d (Route A's input; read from note 183 section 2 as c = sigma p + O(p^2), but r2-g3's written proof is the power law d >= 6.3 C1 p)

No false theorem, no error. The 13 non-sorry theorems are exact scalar algebra on `given`
hypotheses (each reports "rests on assumptions" because it is an implication, and totum
checks the implication holds in every case, as the probe below shows). The 3 sorries are the
named open inputs. No float run is used; all numbers are exact fractions.

Probe (in `/tmp`, not committed) that totum checks the implication and not merely the
`given`: `with given(x > 5): return show(x > 10)` fails with
`'- 10 + x > 0' does not hold in every case: it fails for x = 10`, while `show(x > 3)`
passes. So a passing theorem here is proved, not assumed.

`uv run ruff check three_bodies/leaves/h4-k6-herman-flux-zero-d-uniform.totum.py` gives
"All checks passed!" and `uv run ruff format --check` the same file gives "1 file already
formatted". The full-repository checks, `pytest`, and `--sorries` on
`general_theorem.totum.py` belong to the final judge and the assignment respectively, and
were not run here. Only this file and its program were written.
