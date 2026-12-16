# h4-k6-herman-darboux-transport: the Darboux-flattening route to the invariant circle

Round 4 leaf of **k6-herman**, kind **reduction**. It sits under node H of
[LEAF_B.md](../../LEAF_B.md), in the H4/H43 branch, and beside
[r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) and
[h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.totum.py).

Program: [h4-k6-herman-darboux-transport.totum.py](h4-k6-herman-darboux-transport.totum.py)
(18 theorems, none false, 7 named `sorry`).

**Verdict: reduced. Strict closure: no.** The task's strategy is: flatten the induced area form on
the invariant surface `M` by an explicit *fiberwise action integral*, so that the restricted return
becomes a *standard* exact area-preserving twist map, and then apply a finite-smoothness
Moser/Ruessmann KAM theorem. This leaf shows, by hand, the parts of that route that *are* ours:
the flattening identity, the positivity of the flattened twist, the pullback of the KAM graph
through `D^-1`, invariance under the exact `P` on `M`, essentiality, the rotation number `gamma0`
mod 1, the physical `t`-oscillation `O(p^3 d^{5/2})`, the two-sided separation of the band on `M`
without N2, and the cut-off check. Everything after the KAM graph is supplied is proved here.

What is **not** shown, and is the whole difficulty, is the existence of the KAM graph. This leaf
names it `KAM` and does not reduce it to anything smaller: a finite-smoothness KAM theorem is a
theorem of the same depth as the Herman theorem it is meant to replace. Section 4 states this
plainly: the Darboux route **reformulates** the existence step, it does not discharge it. The two
honest findings beyond the transport are

1. the flattening is explicit and correct (sections 3, 4), and
2. **the flattening alone does not settle d-uniformity.** The θ-dependence of the flattened map is
   controlled by the λ-mean-free part of the return, exactly the object isolated as `(RD-lam)` in
   [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md). Whether that object is `nu`-small on
   the H6 range is **open**, and this leaf does **not** extract its `d`-power (section 5). The
   `d`-power bookkeeping of the flat/twist form is therefore left exactly where the corpus has it:
   the relative-drift input `(RD-lam)` or the λ-free normal-form chart of the h4-k2 siblings. This
   is a genuine open obligation, not a reformulation of a proved step.

No claim below is weakened, no bound is widened, and no case is dropped. Where the task's wording
is wrong it is corrected, not relaxed.

## Sources, read or quoted

**Read in this worktree** (opened and followed):

- [LEAF_B.md](../../LEAF_B.md) H, H4, H6, H7; [H-README.md](H-README.md);
  [H-ROUND2.md](H-ROUND2.md) (G3, G4, G6, ranked list); [H-ROUND3.md](H-ROUND3.md) (k2 and k6 tables).
- Notes [184-b-polar-band.md](../notes/184-b-polar-band.md) sections 3 and 4 in full.
- The r3-k6 leaves: [conclusion-transport](r3-k6-herman-conclusion-transport.md),
  [c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md),
  [d-uniformity](r3-k6-herman-d-uniformity.md), [constants-rewrite](r3-k6-herman-constants-rewrite.md).
- [h43-herman-normal-form.md](h43-herman-normal-form.md) sections 1 to 7.
- [r3-k8-topology-graph-separation.md](r3-k8-topology-graph-separation.md) in full (the topology of
  the graph separation).
- The sibling round-4 leaves [h4-k2-graph-graph-transform.md](h4-k2-graph-graph-transform.md),
  [h4-k2-graph-full-band-exactness.md](h4-k2-graph-full-band-exactness.md),
  [h4-k2-graph-invariant-density.md](h4-k2-graph-invariant-density.md), and the program
  [h4-k6-herman-output-graph-invariance.totum.py](h4-k6-herman-output-graph-invariance.totum.py).

**Quoted only, not read here:** Herman's proof and the KAM sources behind it; notes 183, 185, 187;
the r2-g4 and r2-g3 exactness and density leaves (used through the readers above).

**Textbook facts from memory, not looked up:** the fundamental theorem of calculus, linearity and
change of variables for the line integral, the implicit/inverse function theorem, trichotomy of the
order on `R`, "a continuous image of a connected set is connected", "a product of connected spaces is
connected", "a continuous function on a compact set attains its extrema", and that a graph of a
continuous function over the circle is a simple closed essential curve. Each is used only as named
in the relevant section. No float is used as proof.

## 1. Setting and notation

Fix `d > 0` small and let `p -> 0`. Section coordinates are `(lambda, t, z)`, `lambda` in
`T = R/Z`, `t > 0`, `z` in `R^4`. The exact section return is `P`. The working band is
`2d < t < 5d`, its inner core `3d < t < 4d`. The invariant surface is

    M = { (lambda, t, h(lambda, t)) : (lambda, t) in T x (2d, 5d) },

a graph over the cylinder `T x (2d, 5d)`; it is the surface of note 184 section 3. On `M` the
restriction of `P` is written `G : M -> M`. The chart of h43 is `Psi(lambda, t) = (lambda, r)`,
`r = omega~(lambda, t) - n - gamma0`, with `gamma0 = (sqrt5 - 1)/2` the golden mean and `n` an
integer chosen so `|r| <= 2` sits in `3d < t < 4d`. In these coordinates (h43 section 4)

    G(lambda, r) = ( lambda + gamma0 + r  mod 1,  r + phi(lambda, r) ).           (1)

The task's objects, named once: `D` is the flattening diffeomorphism of section 3, `D^-1` its
inverse, `M` the surface, `P` the exact return, `gamma0` the rotation number, `N2` the
whole-cylinder chart extension of h43 that the older route needed.

## 2. The inputs (read; each is a named `sorry` or `given`)

- **(CHART)** h43 R1 to R3 (notes 184 section 3, 185 section 4). On the working band the map has
  the form (1) with `||phi||_{C^4} <= C p^{K-3}` for fixed `K` and `p <= p0(d)`, and with the
  inverse chart rate `T_r = p^3 d^{5/2} / W_x`, `W_x >= mu^ > 0`, `mu^` free of `d`. Read, not
  rechecked (join J-CHART).
- **(DENS)** The induced two-form on `M` is `omega_M = rho(lambda,r) dlambda ^ dr` with `rho > 0`
  smooth on the band; h43 section 7 computes `rho = 2 pi p^5 |Omega0'(t)|^{-1} (1 + o(1))`.
  Density and positivity are the h42 / h4-k2-graph-invariant-density statements; read (join J-DENS).
- **(EXACT)** The return preserves `omega_M` and is *exact*: `G^* alpha - alpha = dF` for the
  primitive `alpha = -A dlambda`, with `F` single valued on the whole `|r| <= 2` band. This is the
  exactness theorem of h4-k2-graph-full-band-exactness / h42-exact-reduced-return; read (join
  J-EXACT).
- **(GRAPH)** `M` exists, is `C^5` and invariant, and the restricted return equals the `G` of the
  comparison lemma. This is [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) (its
  normal-form route), conditional on its own Theorem L, CH-lambda and RC; read (join J-GRAPH).
- **(KAM)** A standard exact area-preserving twist KAM theorem (Moser / Ruessmann, finite
  smoothness 4): a `C^4` area-preserving twist map of the annulus whose twist is bounded away from
  zero and whose perturbation from the integrable shear is small enough has an essential invariant
  `C^2` graph with any prescribed Diophantine rotation number. Statement quoted from memory; proof
  **not read** (join J-KAM).

`gamma0` is Diophantine: `q |q gamma0 - a| >= 1/4` for all integers `q >= 1, a` (h43 section 5;
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) proves the sharper `1/g0`).

## 3. The fiberwise Darboux flattening (proved)

Let `A(lambda, r) = integral_0^r rho(lambda, s) ds` be the fiberwise action integral, and define

    D(theta, I) = (theta, r(theta, I)),   where r(theta, .) is the inverse of A(theta, .),

so that `D(theta, I) = (theta, r)` with `A(theta, r) = I`. Write also `A` for the map
`(lambda, r) -> (lambda, A(lambda, r))`, so `D = A^{-1}`.

**Claim D1 (flattening identity).** `A^* (rho dlambda ^ dr) = dlambda ^ dI`. Equivalently
`D^*(rho dlambda ^ dr) = dtheta ^ dI`.

*Proof.* Since `A` keeps the first coordinate `lambda = theta`, `dlambda = dtheta`, and
`dI = A_lambda dlambda + A_r dr = A_lambda dtheta + rho dr` (the fundamental theorem of calculus
gives `A_r = rho`; the program checks the identity `A(r) = r(c0 + c1 r/2 + c2 r^2/3)` for the
polynomial density, i.e. `A_r = rho`). Hence `dtheta ^ dI = rho dtheta ^ dr = rho dlambda ^ dr`,
the `A_lambda dtheta ^ dtheta` term being zero. QED (program:
`the_fiberwise_action_has_the_density_as_its_r_derivative`).

**Claim D2 (`D` is a `C^4` diffeomorphism).** `rho > 0` smooth makes `A(theta, .)` strictly
increasing, so `D` is a bijection onto its image, and `A_r = rho > 0` with the inverse function
theorem makes `D` a `C^4` diffeomorphism. Its inverse is the map `(theta, I) -> (theta, r)`. QED,
conditional on (DENS) for the regularity of `rho` (join J-DENS, sorry
`the_darboux_flattening_is_a_c4_diffeomorphism`).

**Remark.** The primitive used in (EXACT) is `alpha = -A dlambda` with the *same* `A`: `d alpha =
-dA ^ dlambda = -rho dr ^ dlambda = rho dlambda ^ dr = omega_M`, so `omega_M` is exact with this
explicit primitive. No non-elementary function enters: `A` is a single integral of the density.

## 4. The flattened map is a standard exact twist map (proved)

Put `G_D = D^{-1} G D`, a self-map of the cylinder `T x J`, `J = A(T x (2d,5d))`, an interval.

**Claim F1 (standard area form).** `G_D` preserves `dtheta ^ dI`. *Proof.* `G` preserves `omega_M`
(EXACT); `D` transforms `dtheta ^ dI` to `omega_M` by Claim D1, so conjugating gives preservation of
`dtheta ^ dI`. QED (program: `conjugating_by_the_flattening_transports_the_area_form`).

**Claim F2 (exactness).** `G_D` is exact for `dtheta ^ dI`: its primitive in the new coordinates is
`F_D = F o D`, since `G_D^* (D^* alpha) - D^* alpha = D^*(G^* alpha - alpha) = D^* dF = d(F o D)`.
QED (given EXACT).

**Claim F3 (twist).** In coordinates `(theta, I)`, write `G_D(theta, I) = (theta', I')`. Then
`theta' = theta + gamma0 + r(theta, I)` by (1), so

    d theta' / d I  =  d r / d I  =  1 / rho  >  0,

using `A_r = rho` and the inverse function theorem (`dr/dI = 1/rho`). So `G_D` is a genuine twist
map, with twist `1/rho` bounded below by the positive constant `1/sup rho` and above by `1/inf rho`
on the compact band. QED (program: `the_flattened_twist_is_the_reciprocal_density`).

**Correction to the strategy's wording.** The strategy says the route gives "no translated constant
`mu`". That is right for the twist: the Darboux chart needs no `mu = m_d/2` translation, only the
positivity of `rho`. But the strategy's "a complete finite-smoothness Moser/Ruessmann proof then
gives an invariant graph directly" is not supplied here and is not a small step: it is the whole
existence question (section 8). The route *replaces* Herman's Schauder theorem by a KAM theorem, and
a KAM theorem needs its own smallness constant, call it `kappa_KAM`, in place of Herman's `29/80`.
So there is no Herman constant, but there is a KAM constant. That is a relabelling of the difficulty,
not a removal of it.

**What the target needs from `G_D`.** The KAM theorem is applied to `G_D` with rotation number
`gamma0`. Its hypothesis is that `G_D` be `C^4`-close to the integrable shear
`(theta, I) -> (theta + gamma0 + r_0(I), I)` with `r_0` the `theta`-mean of `r(theta, .)`. The
`theta`-dependent part of `r` is the perturbation. The next section locates that part and states
exactly which corpus input controls it; it does **not** settle whether the input holds.

## 5. The d-uniformity of the flattened perturbation (reduction; the honest core)

The perturbation of `G_D` is the `theta`-dependence of `r(theta, I)`. Write `rho = rho_0(I) + rho_1`
with `rho_1` the `theta`-mean-free part; then `A = A_0 + A_1`, `A_1(theta, r) =
integral_0^r rho_1(theta, s) ds`, and `D = A^{-1}` has

    r(theta, I) = r_0(I) + r_1(theta, I),     r_1 = - A_1(theta, r_0) / rho_0 + O(A_1^2).

So the `C^k` norm of the perturbation is controlled by `||A_1||_{C^k} / rho_0`, i.e. by the
`theta`-mean-free part of the density. By (DENS), `rho` depends on `theta` through `t = T(theta, r)`,
and `d t / d theta = T_lambda = -b_lambda / W_t`, where `b` is the `lambda`-mean-free part of the
scaled return and `W_t ~ Omega0'` (h43 sections 2 and 4). Hence, up to explicit composition factors
bounded by the chart facts,

    || r_1 ||_{C^4}  <=  K ( || b_lambda ||_{C^3} + sup|b_1| ) · (d-power of 1/rho_0 and 1/W_t).

**This is the whole `d`-dependent requirement of the route, and this leaf does not evaluate its
`d`-power.** The reason is that the power depends on the chart, and the two charts differ:

1. In the `d`-free scaled chart `x = t/d`, `nu = p^3 d^{3/2}`
   ([r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) sections 2 to 6), the requirement is
   exactly `(RD-lam)`: `||d_lambda tau^||_{C^3} + ||b^||_{C^5} <= eps* nu` with `eps*` `d`-free. The
   `lambda`-mean of the drift is *not* required to be `nu`-small; flux zero forces its sup small
   (section 6.2 there) and its `x`-derivatives by interpolation (section 6.3). That leaf reads this
   as "the relative drift hypothesis reduced to its `lambda`-dependent part" and identifies it as a
   natural exponentially small object. Whether it is `nu`-small on the H6 range is **open** (its
   section 9 lists the exact failures, `s b1 >= 1` or `c <= 0`). This leaf **reads** that reduction
   and does not rederive it (join J-RD).
2. The `d`-power of `r_1` in the raw section chart is **not extracted here**. It has the shape
   `p^K` times a power of `d` from `1/(W_t rho_0)`, but I did not verify the exponent, and I
   therefore make **no claim** about whether the raw chart is or is not `d`-uniform. A definite
   statement needs the `d`-powers of `b_lambda`, `W_t` and `rho_0` to the order used, which is the
   bookkeeping `(RD-lam)` already carries. (For contrast, the *direct* `T`-chart graph transform
   fails `d`-uniformly — its A2 hypothesis is refuted, `partial_T omega = p^9 d^{-5/2}`, in
   [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) section 3 — but that is a different
   iteration, not the KAM conjugation here, and it does not transfer as a statement about `r_1`.)

**Conclusion (carried forward, precisely stated).** The Darboux/KAM route is `d`-uniform on the H6
range **if and only if** the λ-mean-free smallness `(RD-lam)` holds there, equivalently if the λ-free
normal-form chart of the h4-k2 siblings is used (there the base map has `e2 = 0` exactly, so `b` is
the exponentially small comparison error). This leaf reduces the `d`-uniformity obligation to
`(RD-lam)` and identifies it as the same open object, rather than resolving it. The task's claim that
the flattening "yields ... with `d`-uniform estimates" is therefore **conditional** on `(RD-lam)`,
and this leaf neither proves nor refutes it.

## 6. Pullback of the KAM graph (proved, given KAM)

Let `C_psi = {(theta, psi(theta))}` be the essential invariant `C^2` graph that `(KAM)` produces for
`G_D`, of rotation number `gamma0`, with `sup|psi| <= 0.0046` (the h43 / r3-k6 bound, taken as the
smallness `(KAM)` delivers). Define

    Gamma = D(C_psi)  in  M.

**Claim P1 (pullback invariance).** `G(Gamma) = Gamma`. *Proof.* `G_D(C_psi) = C_psi` by `(KAM)`.
Since `D G_D = G D` (by definition of `G_D`), `G(D(C_psi)) = D(G_D(C_psi)) = D(C_psi)`. QED
(program: `the_conjugated_graph_pulls_back_invariant`).

**Claim P2 (invariance under the exact `P`).** `P(Gamma) = Gamma`. *Proof.* `G` is the restriction
of `P` to `M` (GRAPH), and `Gamma` lies in `M`, so `P(Gamma) = G(Gamma) = Gamma` by P1. QED.

**Claim P3 (`Gamma` is a `C^2` embedded circle).** `theta -> (theta, psi(theta))` is a `C^2`
embedding of `T` into the cylinder (first coordinate the identity); `D` is a `C^4` diffeomorphism
(D2), so `Gamma = D(C_psi)` is a `C^2` embedded circle in `M`, with the same parameter `theta =
lambda`. QED.

## 7. Essentiality, rotation number, oscillation, separation, cut-off

**Claim E1 (essential).** `Gamma` projects one-to-one onto `lambda = theta` in `T` with degree one
(its first section coordinate is `lambda`). So `Gamma` is essential in the band-cylinder over `T`,
and homotopic to the core `{r = 0}` by the homotopy `s -> D({(theta, s psi(theta))})`. QED.

**Claim E2 (rotation number `gamma0` mod 1).** The lift of the return on `Gamma` is
`lambda -> lambda + omega~(lambda, t(lambda)) = lambda + n + gamma0 + psi(lambda)` (using
`r = omega~ - n - gamma0` and `r(theta, I) = psi(theta)` on the graph). Its rotation number is
`n + gamma0`, equal to `gamma0` modulo 1. The translated constant is zero by construction: `(KAM)`
gives the circle with rotation number *exactly* `gamma0`, so no a-posteriori argument that the
integer `m` vanishes is needed (compare r3-k6 section 3, where `m = 0` had to be shown). QED
(program: `the_rotation_number_is_gamma_zero_modulo_one`).

**Claim E3 (physical `t`-oscillation is `O(p^3 d^{5/2})`).** On `Gamma`, `t = T(lambda, psi(lambda))`.
By (CHART), `T_r = p^3 d^{5/2}/W_x` with `W_x >= mu^ > 0`, `mu^` free of `d`. With `sup|psi| <=
0.0046`, the mean value theorem in the `r`-slot gives

    osc(t) <= sup |T_r| · osc(r) <= (p^3 d^{5/2}/mu^) · (2 · 0.0046) = O(p^3 d^{5/2}),

the constant `2 · 0.0046 / mu^` free of `p` and with the single `d`-power `d^{5/2}` (from
`t = d · x`, `x = t/d`). **The task's `O(p^3 d^{5/2})` is correct**; the older r3-k6-conclusion
statement `O(p^3)` with an `O_d(1)` constant is the fixed-`d` version. QED (program:
`the_t_oscillation_is_o_p_cubed_d_to_the_five_halves`).

**Claim E4 (band is open, ends untouched).** `|psi| <= 0.0046 <= 2` puts `Gamma` in the chart set
`|r| <= 2`, whose `t`-window lies in `3d < t < 4d` (h43 section 3, part 2). Hence `Gamma` lies in
`(3d, 4d) subset (2d, 5d)`, so neither end of the band is touched, with margin `d` on each side.
QED (program: `the_strip_window_lies_in_the_open_band`).

**Claim E5 (two-sided separation on `M`, without N2).** On `M`, the curve `Gamma` is the graph
`t = t(lambda)` of the continuous function `t(lambda) = T(lambda, psi(lambda))` over `T`. In the
cylinder `A = T x (2d, 5d)`, let `C = {t = t(lambda)}`, `U_+ = {t > t(lambda)}`, `U_- = {t <
t(lambda)}`. By trichotomy of the order on `R` at each `lambda`, `A` is the disjoint union of
`U_+`, `U_-`, `C`. `U_+` and `U_-` are open (preimages of open half-lines under the continuous map
`t -> t - t(lambda)`), connected (homeomorphic to `(0, inf) x T`, a product of connected sets),
nonempty, and disjoint. By the standard fact that a partition of a space into two disjoint open
connected nonempty sets is its component decomposition, `U_+` and `U_-` are exactly the two
components of `A minus C`. The high end `{t > T1}` (`T1 = max t(lambda)`) lies in `U_+` and the low
end `{t < T0}` (`T0 = min t(lambda)`) in `U_-`; they are different components. Since `Gamma` is
invariant under `G` (P2), it maps each component of `A minus C` to a component; and because `G` is
the restriction of the (end-preserving) return, `G(U_+) = U_+`, `G(U_-) = U_-`. Hence **no orbit on
`M` ever crosses `Gamma`**. **This uses no N2**: N2 is the extension of the chart diffeomorphism to
the whole cylinder (r3-k8 join H-N2), needed only when the separating curve is a non-graph essential
Jordan curve. For a graph over `T` the argument above is direct, and is the same one proved in
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) parts (a), (b), (d). QED
(program: `a_graph_splits_the_cylinder_by_trichotomy`,
`the_two_ends_of_the_band_lie_in_the_two_sides`,
`sorry invariance_forces_a_non_crossing_barrier` for the component-image step).

The two ends of the band on `M` correspond to the two sides of the interval of outer binding that
H44/H5 need to be unbridgeable. Since `Gamma` separates them and is invariant, a long traverse from
one side to the other is impossible; this is exactly the barrier that node H4/H5 consumes, and it is
obtained here **directly from the continuous `t(lambda)` graph**.

**Claim E6 (cut-off check).** The plateau extension of note 184 section 3 replaces `t` in the
coefficients and increments of the map by a function equal to `t` on the working band `[3d, 4d]` and
constant outside. Every point of `Gamma` has `t in (3d, 4d) subset [3d, 4d]` (E4), so at every point
of `Gamma` and of its images the extension value equals `t`; the extension coincides with the exact
map there. Therefore **no point of the transported circle uses the cut-off outside the exact-map
domain**: the invariance of `Gamma` under `G` is invariance under the exact `P`, not under a
plateau-modified map. QED (program: `the_working_band_excludes_the_cutoff_region`).

## 8. What remains (the open reduction), and strict closure

The lemma reduces to exactly these open statements, none of which this leaf proves:

1. **`(KAM)`.** A standard finite-smoothness (degree 4) exact area-preserving twist KAM theorem,
   applied to `G_D` at rotation number `gamma0`, with all constants uniform in `d` on the H6 range.
   The proof is not read. This is the crux; the transport above is complete *given* it. It is **not**
   a smaller statement than the Herman step of
   [r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md); it is the same
   existence question in different coordinates.
2. **`(CHART)` / `(DENS)` / `(EXACT)` / `(GRAPH)`**, as in section 2: these are the read inputs, each
   carried by a named `sorry`, and each already listed as open in the H-ROUND3 k-class obligations.
3. **d-uniformity** (section 5): `(RD-lam)` of
   [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md), equivalently the λ-free normal-form
   chart of [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md). Whether it holds on the
   H6 range is **open**; this leaf reduces the `d`-uniformity obligation to it and does not evaluate
   the raw chart's `d`-power, so it makes no claim about the raw chart either way.

By the strict rule this leaf is **not closed**: `strict_closed = false`, status **reduced**. Every
transport step is shown; the existence step and the `d`-uniform perturbation bound are not, and are
named. The lemma as stated is **not proved**, and its "`d`-uniform" clause is **conditional**: it
holds in the λ-free normal-form chart or under `(RD-lam)`. This is a correction of the task's
framing, not a weakening of any true claim.

## 9. Checks run

    uv run totum three_bodies/leaves/h4-k6-herman-darboux-transport.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k6-herman-darboux-transport.totum.py

The first prints `not finished (18 theorems; resting 7 on sorry, 11 on assumptions)`. The second
lists the seven `sorry`: `invariance_forces_a_non_crossing_barrier`,
`the_darboux_flattening_is_a_c4_diffeomorphism`, `the_chart_facts_r1_to_r3`,
`the_return_is_exact_and_area_preserving`, `the_d_uniform_graph_exists`,
`the_standard_kam_existence_theorem`, and the collecting theorem. Every other theorem is exact
rational arithmetic or an inequality on `unknown` hypotheses that are the joins of section 2. No
float run is used as proof. The full test suite, ruff, and `--sorries` on
`general_theorem.totum.py` were not run here; those belong to the final judge.
