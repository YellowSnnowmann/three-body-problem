# h4-k6-herman-essential-graph-output: the engine's translated graph is invariant, by exactness on that one loop

Leaf under `k6-herman`, in the route "independent finite-smoothness twist engine". Kind: reduction,
with a sharpness result. Program:
[h4-k6-herman-essential-graph-output.chem.py](h4-k6-herman-essential-graph-output.chem.py).

This is the escalation of the assigned lemma: **from the engine's output (a translated or essential
graph) convert it to the essential `F`-invariant `C^2` graph** that H43/H44 needs.

**Verdict: proved-conditional, and sharp at exactness.** This pass replaces the conditionality of the
earlier attempt of this leaf. That attempt routed the conversion through the intersection property
`(J)` or the graph-mean identity `(M)`, both called "open in the repo (WIND)", and concluded the
conversion was *sharp: `(J)/(M)` indispensable*. The honest and stronger statement is four points.

1. **The crux is exactness, and it is available.** For an **exact** area-preserving twist map the
   conversion is a short theorem in closed form: the flux of `F` through the one loop `C_psi` is
   `-lam * I` with `I > 0` (Theorem 1, section 3); exactness makes that flux zero, so `lam = 0` and
   `F(C_psi) = C_psi` (Theorem 2, section 4). Exactness of the reduced return is a *structural* fact
   — `Phi` is the return map of a Hamiltonian flow — and the repo proves it (conditionally on
   textbook facts) in [h42-exact-reduced-return](h42-exact-reduced-return.md) and transfers it to the
   full band in [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md). This is the
   same identity the sibling leaf
   [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md) uses; this leaf
   proves it (section 3) and makes it the primary route, which the earlier attempt left as an unused
   pointer ("(F) ... NOT verified here, and nothing depends on it").
2. **The earlier `(J)`, `(M)`, `WIND` inputs are consequences of exactness, not separate inputs.**
   Exactness gives zero flux on the band, hence the winding `WIND`; with the size estimate h43
   supplies it gives the intersection property `(J)` by the Stokes argument of
   [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md); and
   it gives the vanishing of the graph mean `(M)`. So the earlier fork "either `(J)` with WIND or
   `(M)`" collapses to the single structural input `EXACT` (section 5).
3. **The earlier sharpness is corrected.** The earlier obstruction was the toy
   `F(theta, r) = (theta + alpha + r, r + eps)`: area-preserving, satisfying the engine's smallness,
   yet `lam = eps != 0`. This pass observes what the earlier attempt did not: **the toy is not exact**
   — its flux is `-eps != 0`, so it violates `EXACT`. Hence the toy obstructs only the
   *area-preserving* reading of the conversion, not the *exact* one. `Exactness` is exactly the
   hypothesis the toy violates and the h43 map satisfies. The correct sharp statement is section 7:
   engine `+` area-preservation cannot give `lam = 0`; engine `+` exactness does; exactness is the
   exact crux.
4. **Obstruction carried to the strategy.** No engine output alone — Herman 103-104 IV.5.4, Herman
   144 VII.11.3, or a finite-smoothness Rüssmann or Moser theorem — supplies `lam = 0`, because the
   toy satisfies their hypotheses and has `lam != 0` (section 8). The "independent engine" therefore
   removes the *constant* dispute and the *author* dependence, but it does **not** remove the need for
   an exactness (equivalently intersection) input; that input comes from the *exact return map
   itself*, not from any invariant-curve theorem. This is a precise obstruction to the strategy as
   worded, and it is also the reason the strategy is still usable: the input it needs is one the h43
   map has.

The constants `5.8/0.081`, `29/80`, `5/0.154` are **not used**: the conversion needs only `C1 C2 <= 1`
and `gamma <= delta` (the strip containment, section 2), the *positivity* of the area density, and the
engine's *existence*. Only the positivity of the engine's threshold enters, as the task's strategy
says, so the leaf is unaffected by the constant dispute (G4 of [H-ROUND2](H-ROUND2.md)).

## Joins made by reading, and sources

**Read** means the text was opened in this worktree and the statement followed. It does **not** mean
the proof was read or checked. For the Herman and Moser–Rüssmann printed statements this pass did
**not** open the papers; the source status is what the cited leaves record, and nothing here rests on
a source beyond their named join.

| Source | Status | What was read, and what it supplies |
|---|---|---|
| Herman, Asterisque 103-104 (1983), ch. IV, 5.1 to 5.4 | statement read in [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2. **Proof not read.** | The translated-curve theorem: `k >= 4`, existential `C1, C2 <= 1`, and the strip hypothesis `2 >= delta >= gamma`. This is the primary engine `(S)`. |
| Herman, Asterisque 144 (1986), VII.11.3 | statement read via [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) and [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md). Proof not read. | The `W^{3,2}` output, the translation `-mu`, `||psi||_W <= C2 gamma^{-1}||phi||`. The `W^{3,2}` alternative to `(S)`. |
| [h4-k6-herman-read-russmann-finite-smooth](h4-k6-herman-read-russmann-finite-smooth.md) | **read** in full. | The finite-smoothness provenance (`C^{4+ε}`, `C^{3+ε}`), and that the *independent* engine is Rüssmann's (unobtained), Herman's being the readable one. Confirms `(S)` is the right existential form. |
| [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md) | **read** in full. | The flux identity `c(F; C_psi) = mu * I`, `I > 0`, and `mu = 0` by exactness. This leaf proves the same identity with the sign written for `lam` and uses it as the primary route. |
| [h42-exact-reduced-return](h42-exact-reduced-return.md) | **read** in full. | Exactness of the reduced return `Phi*theta - theta = d(W - |l| psi^)`, i.e. zero period on every loop of the chart. The input `EXACT`. |
| [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) | **read** in full. | Transfer of `EXACT` to the full `|r| <= 2` band, and the density `omega|_M = a dlambda ^ dj` with `a > 0`. The inputs `EXACT` and `DENSITY`. |
| [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) | **read** head and sections 1 to 4. | The Stokes argument: `F*omega = omega` and zero flux give the intersection property `(J)`. Used in section 5 to show `EXACT ⟹ (J)`. |
| [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) | **read** in full. | `c(F; C) = -2 pi |l| w(C)` with `w` the winding integer; so zero flux is `WIND`. Used in section 5 to show `EXACT ⟹ WIND`. |
| [h43-herman-normal-form](h43-herman-normal-form.md) | **read** sections 1 to 4. | The chart `(lambda, r)`, the map `F(lambda, r) = (lambda + gamma0 + r, r + phi)`, the band, `delta = 1`. |
| [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) sec 2 | **read**. | `C1, C2 <= 1`, `delta = 1 >= gamma = g0`, so the strip containment holds; `|r| <= 0.0046`. |
| [r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) sec 2 | **read**. | `W^{3,2}(T) subset C^2(T)` in one dimension (Fourier Parseval plus Cauchy–Schwarz). |

**Joins no program checks.**

* **`(S)` The engine theorem.** A theorem whose output is: a graph `C = {(t, psi(t))}` over `T`, of
  class at least `C^2`, and a real `lam`, with `F(C)` equal to `C` shifted vertically by `lam`, and the
  strip bound `||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi||` under `||phi|| <= C1 gamma^2`, with
  `C1, C2 <= 1`. It is the sorry `engine_translated_graph_output`. The printed form used is Herman
  103-104 IV.5.4; the `W^{3,2}` form is Herman 144 VII.11.3, the same output after one Fourier step.
  The engine also gives the rotation number of `L_{-lam} o F` on `C_psi` equal to `alpha`; this leaf
  does **not** use it.
* **`EXACT` Exactness of the reduced return.** For the section primitive `theta`,
  `int_{Phi(c)} theta = int_c theta` for every closed loop `c` of the working band `|r| <= 2`. Supplied
  by [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) (section 8; the flux form is
  its section 9), which inherits the exactness theorem of
  [h42-exact-reduced-return](h42-exact-reduced-return.md). It is the sorry
  `exactness_of_the_reduced_return`; it is proved-conditional there on `J1, J2, J4, J5, J6` and three
  textbook facts (Cartan, path lift, homotopy periods), not re-derived here.
* **`DENSITY` Positive area density on the band.** On `M` the reduced form is `omega = a dlambda ^ dr`
  with `a` continuous and `a > 0` on the band holding `C_psi` and its translate. It is the sorry
  `positive_area_density_on_the_band`; source is `J-area` of
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) and
  [h42-area-density-and-crossing](h42-area-density-and-crossing.md). Only the sign of `a` is used.
* **`TEXT` Textbook steps.** The fundamental theorem of calculus for `A(r) = int_0^r a(theta, s) ds`
  (section 3); the line integral is unchanged under a change of primitive for loops of equal winding
  (section 4); `W^{3,2}(T) subset C^2(T)` and `C^{k-1+beta} subset C^2` for `k >= 4` (section 6); a
  graph over `T` is a simple closed essential curve homotopic to `{r = 0}` (section 6).
* **Flux independence of the primitive.** `theta` and `alpha0 = -A dlambda` are both primitives of
  `omega|_M`; their difference is closed, and its period over a loop of winding one is a fixed
  constant, the same for `C_psi` and `F(C_psi)`, so it cancels (section 4; the same step as
  [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) sec 3,
  read).

## 1. Setting, and the engine output with its quantifiers

Let `T = R/Z`, `A_delta = T x [-delta, delta]`, and let the return map in the chart be

    F(theta, r) = (theta + alpha + r, r + phi(theta, r)),   alpha of constant type,

with `gamma` the Markoff constant of `alpha` and `delta = 1` ([h43-herman-normal-form](h43-herman-normal-form.md)
section 1). The first slot has **no correction** (it is the definition of `r = lambda_+ - n - gamma0`),
so the twist is exactly one. The engine theorem gives the following and nothing more:

    (S)  there are psi : T -> R of class at least C^2 and lam in R with
         F(C_psi) = L_lam(C_psi),   C_psi = {(t, psi(t))},   L_lam(t, r) = (t, r + lam),
         ||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi||,   under   ||phi|| <= C1 gamma^2,
         C1, C2 <= 1,  and  2 >= delta >= gamma.

`F(C_psi) = L_lam(C_psi)` is exactly the printed "`F` translates `C` by `lam`" (`L_{-lam} o F` fixes
`C_psi`). Two quantifiers matter. First, the engine returns a **bound** on `||psi|| + |lam|`, not an
equality, and the bound is symmetric in `lam`. Second, the engine output does **not** contain
`lam = 0`: it gives a *translated* circle
([r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2). So `lam = 0` is an
extra input, and sections 3 to 5 supply it from exactness.

## 2. Strip containment: the graph and its translate lie in `A_delta`

Since the `C^{k-1+beta}` norm dominates the sup norm and `||phi|| <= C1 gamma^2`,

    ||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi|| <= C1 C2 gamma <= gamma <= delta = 1.   (2.1)

The program `the_strip_containment` checks this arithmetic. Two consequences: `C_psi` lies in
`A_delta` (as `|psi(t)| <= ||psi||_{C0} <= 1`), and `F(C_psi) = L_lam(C_psi)` lies in `A_delta` (its
points are `(t, psi(t) + lam)`, with `|psi(t) + lam| <= ||psi||_{C0} + |lam| <= 1`). This is the only
place the engine's constants appear; they enter only through `C1 C2 <= 1` and `gamma <= delta`.

## 3. The flux identity: through `C_psi`, the flux is `-lam` times a positive quantity

Let `omega = a dtheta ^ dr` be the reduced area form (`DENSITY`), and

    A(theta, r) = int_0^r a(theta, s) ds,      alpha0 = -A dtheta.

Then `d alpha0 = -A_r dr ^ dtheta = a dtheta ^ dr = omega`, so `alpha0` is a `C^1` primitive of
`omega`. Both `C_psi = {(t, psi(t))}` and `F(C_psi) = {(t, psi(t) + lam)}` are graphs over `theta`,
parameterised by `t in T` (the engine gives `F(C_psi) = L_lam(C_psi)` literally as this graph). The
flux of `F` through `C_psi` is

    c(F; C_psi) = int_{F(C_psi)} alpha0 - int_{C_psi} alpha0
                = - int_0^1 A(t, psi(t) + lam) dt + int_0^1 A(t, psi(t)) dt
                = int_0^1 [ A(t, psi(t)) - A(t, psi(t) + lam) ] dt.

**Theorem 1 (flux identity).** With `I = int_0^1 int_0^1 a(t, psi(t) + sigma lam) dsigma dt`,

    c(F; C_psi) = - lam * I,   and   I > 0 under `DENSITY`.

*Proof.* Fix `t`. The fundamental theorem of calculus on the vertical segment from `psi(t)` to
`psi(t) + lam` gives

    A(t, psi) - A(t, psi + lam) = - int_{psi}^{psi+lam} a(t, s) ds
        = - lam * int_0^1 a(t, psi(t) + sigma lam) dsigma,

by the substitution `s = psi(t) + sigma lam`. Both endpoints lie in `A_delta` by (2.1), and the
segment stays there (`A_delta` is convex in `r`), so the density is evaluated where `DENSITY` holds.
Linearity of the `t`-integral gives `c(F; C_psi) = - lam * I`. The inner integrand is `a > 0` on a
compact set, so the inner integral is `>= a0 > 0` for every `t`, and `I >= a0 > 0`. QED.

The program checks the inner identity for a cubic density `a(s) = c0 + c1 s + c2 s^2`
(`the_flux_integrand_identity_is_the_fundamental_theorem`), which is the general polynomial case; the
general smooth case is the named join `TEXT`. The constant-density case, where `I` is exactly the
density and the coefficient of `lam` is exactly `1`, is
`a_constant_density_makes_the_flux_exactly_minus_lam_times_the_area`. The finite telescoping behind
the integral is `the_telescoping_of_a_primitive_is_exact`.

**Remark 3.1.** Theorem 1 uses **only** `F(C_psi) = L_lam(C_psi)`, that the two curves are graphs, and
`DENSITY`. It does **not** use the engine's rotation-number clause, the symmetry of the bound, or
anything about `F` off the two curves. It is a two-line computation of two line integrals. The
orientation of the image graph (the parameterisation `t -> f(t) = t + alpha + psi(t)`) fixes only the
overall sign of the coefficient of `lam`; nothing depends on it, because only `I > 0` enters the step
`-lam * I = 0 ⟹ lam = 0`, and the same conclusion holds with `+lam * I`. So the conversion is
orientation-independent. (The engine's side conditions give `|psi'| < 1`, so `f` is a homeomorphism of
`T` and the image is the graph traversed once; the sign of the coefficient is then `-1`, but even the
mere fact `coefficient != 0` would suffice.)

## 4. Theorem 2: exactness forces `lam = 0`, so the graph is invariant

**Theorem 2 (conversion via exactness).** Under `(S)`, `EXACT`, `DENSITY`, the shift is zero and the
graph is invariant, `F(C_psi) = C_psi`.

*Proof.* By (2.1) both `C_psi` and `F(C_psi)` lie in `|r| <= 1 < 2`, so both loops meet the band of
`EXACT`. The flux with the primitive `alpha0` equals the flux with the section primitive `theta`:
`theta - alpha0` is closed on `M` (both are primitives of `omega`), and its period over a loop of
winding one is a fixed constant, the same over `C_psi` and over `F(C_psi)` (both have winding one, the
first coordinate being the identity in the chart), so the two periods cancel. Hence
`c(F; C_psi) = int_{F(C_psi)} theta - int_{C_psi} theta = 0` by `EXACT`. Theorem 1 then gives
`- lam * I = 0` with `I > 0`, so `lam = 0` (program
`zero_flux_and_a_positive_density_force_the_shift_zero`), and `F(C_psi) = L_0(C_psi) = C_psi`
(program `a_graph_with_zero_shift_is_invariant`). QED.

The conversion's whole cost is therefore the single input `EXACT` (plus the structural `DENSITY` and
the engine `(S)`). This is the sharpest route: the input is the *exactness of the return map*, a
structural property of a Poincaré return map, not a separate topological or ergodic input.

## 5. The earlier `(J)`, `(M)`, `WIND` inputs are consequences of `EXACT`, not separate

The earlier attempt of this leaf reduced the conversion to the intersection property `(J)` or the
graph-mean identity `(M)`, and named their supplier `WIND`. This section shows the earlier inputs are
consequences of `EXACT` — `(M)` and `WIND` from `EXACT` alone, `(J)` from `EXACT` plus the size
hypothesis `|phi| <= 1/2` that h43 supplies — so none is an independent input.

**`EXACT ⟹ WIND`.** [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) sec 2 gives, from
the defect identity of [h42-exact-reduced-return](h42-exact-reduced-return.md), `c(F; C) = -2 pi |l| w(C)`
with `w(C)` the winding integer of the re-rotation angle. `EXACT` makes `c = 0`, so `w(C) = 0`: the
winding join `WIND` holds.

**`EXACT ⟹ (J)`.** The Stokes argument of
[r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) sec 4
shows that `F*omega = omega` together with zero flux on one loop gives the intersection property
`(J)`: every essential simple closed curve in the band meets its image, given the size hypothesis
`|phi| <= 1/2` (which is h43's estimate, [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md)
sec 7). `EXACT` supplies `F*omega = omega` (exactness of `alpha0` gives `F*omega = omega`) and zero
flux; the size hypothesis is `h43`'s, independent of `EXACT`. So `(J)` follows. The conversion does
**not** need `(J)` as a separate input: Theorem 2 uses `EXACT` directly. (The same leaf notes `(J)` is
*not* a smallness fact; section 7 below shows why the toy does not contradict this — the toy is not
exact.)

**`EXACT ⟹ (M)`.** The earlier leaf consumed `(M)` as the input `lam = 0` (equivalently
`mean_m(phi o G) = 0`), using Herman's identity `lam = -mu = mean_m(phi o G)` — the translation equal
to the mean of `phi` along the graph against the `f`-invariant measure `m`, which is Herman's equation
(1) integrated, a hand step read in
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) sec 3.
`EXACT` gives `lam = 0` directly by Theorem 2; the identity then gives the vanishing mean. So the
input the earlier leaf took from `(M)` is supplied by `EXACT`.

So the earlier fork collapses: the conversion's single input is `EXACT`, and `(J)`, `(M)`, `WIND` are
its consequences. The earlier attempt's statement that `(M)`'s supplier is "flux zero, i.e. WIND, two
textbook sorries" or "`(J)`, six sorries" is refined: the supplier is the exact return map, and the
winding and intersection statements are derived, not assumed.

## 6. `C^2` regularity and essentiality

**Regularity.** The engine output is at least `C^2` on either route. Herman 103-104 IV.5.4 gives
`psi in C^{k-1+beta}` with `k >= 4`, hence `C^{3+beta} subset C^2`. Herman 144 VII.11.3 gives
`psi in W^{3,2}(T)`, and in one dimension `W^{3,2}(T) subset C^2(T)` by Fourier Parseval plus
Cauchy–Schwarz ([r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) sec 2).
In both cases `C_psi` is a `C^2` graph. Named join `TEXT`.

**Essentiality.** `t -> (t, psi(t))` is a continuous injection `T -> T x R` with identity first
component, hence an embedding and a homeomorphism onto its image; its projection to `T` has degree
one, so `C_psi` is essential, not null-homotopic. The straight-line homotopy
`(s, t) -> (t, (1 - s) psi(t))` runs from `C_psi` to `{r = 0}` inside `A_delta`, since
`|(1 - s) psi(t)| <= |psi(t)| <= 1`. So `C_psi` is homotopic to `{r = 0}` in `A_delta`, the form in
which `(J)` asks for it. Named join `TEXT`.

## 7. Sharpness at exactness: the correct crux (a correction)

The earlier attempt proved the conversion sharp with the toy map

    F(theta, r) = (theta + alpha + r, r + eps),   0 < eps <= B.

It is `C^infty`, `det DF = 1` (area-preserving), `d theta'/dr = 1` (twist one), of the form of `(S)`
with `phi = eps`; its circle `T x {0}` is a translated graph with shift `lam = eps`; its radius drifts
by `eps` a step (`the_toy_orbit_drifts_by_eps`, `the_toy_has_no_recurrent_radius`), so it has no
invariant essential curve; and `phi = eps = C1 gamma^2/2` satisfies the engine's smallness
(`the_toy_satisfies_the_engine_hypothesis`). Hence **no bound and no engine hypothesis forces
`lam = 0`**; the earlier Proposition 6.1/6.2 stands.

**The correction.** The earlier attempt then concluded "*`(J)`/`(M)` indispensable*" and did not check
whether the toy is exact. It is **not**. With `a = 1` (the toy's density) and `A(y) = y`,
Theorem 1 gives

    c(F; T x {c}) = A(c) - A(c + eps) = c - (c + eps) = -eps != 0

for every `c` and every `eps > 0` (program `the_toy_has_nonzero_flux_so_it_is_not_exact`). So the toy
violates `EXACT`. The toy therefore obstructs only the **area-preserving** version of the conversion.
The exact statement is:

* engine `+` area-preservation alone cannot give `lam = 0` (the toy);
* engine `+` `EXACT` does give `lam = 0` (Theorem 2);
* and `EXACT` is exactly the hypothesis the toy fails and the h43 map has.

So the conversion is sharp **at exactness**, not "at `(J)`/`(M)`". The earlier phrase "the missing
ingredient is the vanishing of the mean of `phi` along the graph, i.e. zero flux" was right in
substance but was not carried to its consequence: zero flux is `EXACT`'s conclusion, and `EXACT` is
available, so the missing ingredient is present in the h43 map, not absent.

## 8. Obstruction carried to the engine strategy

The task's route is an "independent finite-smoothness twist engine" (Rüssmann 1970, `C^{4+beta}`;
Rüssmann–Herman 1983, `C^{3+beta}`), chosen to avoid the constant dispute and the single-author
(Herman) dependence, using *only the positivity* of its threshold. Section 7 shows precisely what such
an engine can and cannot do for this lemma.

* **What it does.** It replaces `(S)` by a different, independent theorem of the same output form
  (section 6 of [h4-k6-herman-read-russmann-finite-smooth](h4-k6-herman-read-russmann-finite-smooth.md):
  the finite-smoothness `C^{4+epsilon}`/`C^{3+epsilon}` theorem), whose numeric constants are not
  needed. The conversion of sections 3 and 4 uses only the *existence* of `(psi, lam)` and the
  *positivity* of `eps0`, so the constants `5.8/0.081/29/80/5/0.154` never enter. This is the
  strategy's valid part.
* **What it does not do.** Every such engine outputs a *translated* graph (Herman 5.4) or, in the
  analytic Rüssmann/Moser form, an invariant one *only because exactness is already assumed*. As an
  engine stated for a *general* twist map, its output is a translated graph, and section 7 shows a
  translated graph with `lam != 0` is consistent with the engine's own hypotheses. So the engine
  **cannot** supply `lam = 0`; the exactness/intersection input is still required, and it comes from
  the *return map being exact*, which is not part of any invariant-curve theorem.

This is a precise obstruction to the strategy as worded ("reduce the h43 map to it, and convert its
existential output into the essential invariant graph"): the *conversion* step needs an input the
engine does not carry. It is also the reason the strategy is not blocked: that input, `EXACT`, is a
structural fact the h43 map has.

## 9. Honest status

**Lemma (assembled).** Assume the engine output `(S)`, exactness `EXACT` of the reduced return on the
band, and a positive continuous density `DENSITY`. Then `C_psi` is an essential `F`-invariant `C^2`
graph in `A_delta`: `F(C_psi) = C_psi`.

*Proof.* (2.1) puts both curves in `A_delta`. Theorem 1 gives `c(F; C_psi) = -lam I` with `I > 0`;
`EXACT` makes `c = 0`; hence `lam = 0` and `F(C_psi) = C_psi`. Section 6 gives `C^2` regularity and
essentiality. QED.

If the engine instead returns an **invariant** essential graph directly (no translation, or `lam = 0`
given), take `lam = 0` and skip sections 3 to 5: the strip containment (2.1) and section 6 still give
the statement. The leaf therefore covers both output forms the task names, "a translated or essential
graph".

**Status: proved-conditional; `strict_closed = false`.** The conversion is shown with no `sorry` in
this leaf's own steps, but it rests on three named inputs, each a step not shown here:

1. **`(S)`** is a read-only join: the engine theorem's statement was read (second-hand, via
   [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2 and
   [h4-k6-herman-read-russmann-finite-smooth](h4-k6-herman-read-russmann-finite-smooth.md)) and its
   proof was not read. Reading a proof is itself a read join, so this cannot close strict closure.
2. **`EXACT`** is proved-conditional in [h42-exact-reduced-return](h42-exact-reduced-return.md) and
   [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), on `J1, J2, J4, J5, J6` and
   three textbook facts (`Cartan`, path lift, homotopy periods), and on the graph/band joins
   `J7-graph`, `J7-base-flow`. This leaf cites them; it does not re-derive them.
3. **`DENSITY`** is `J-area`, cited.

So the conditionality is **not** the earlier "`WIND` / the full intersection property", which sections
5 and 7 show are consequences of `EXACT`; it is `(S) + EXACT + DENSITY`. Under the repo's strict rule
this is not closure: `(S)` is a read join, `EXACT` and `DENSITY` are read citations, and no second
agent has checked this leaf.

**Not weakened, and no case dropped.** The conclusion is the same as before (`F(C_psi) = C_psi`, the
essential `C^2` graph). No `sorry` in this leaf stands for a case; the program's `sorry` steps are the
named inputs `(S)`, `EXACT`, `DENSITY`, not a case. No float run is used as proof, and no numerical
table is used: only `C1 C2 <= 1`, `gamma <= delta`, and the positivity of the density.

## 10. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-essential-graph-output.chem.py
    -> not finished (18 theorems; resting 5 on sorry, 11 on assumptions), exit 0, no false theorem.
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-essential-graph-output.chem.py
    -> lists exactly three sorries, at lines 60, 71, 79:
         engine_translated_graph_output (line 60),
         exactness_of_the_reduced_return (line 71),
         positive_area_density_on_the_band (line 79),
       each waited for by the_conversion_translated_to_invariant and
       the_lemma_h4_k6_herman_essential_graph_output. The five theorems resting on sorry are these
       three plus the two collecting ones.
    uv run ruff format --check ... -> 1 file already formatted.
    uv run ruff check ... -> All checks passed!

The flux identity, the positivity step, the zero-flux step, the invariance step, and all five
toy/obstruction theorems are exact arithmetic, no `sorry`. Full-repo `ruff`, `pytest`, and
`--sorries` on `general_theorem.chem.py` belong to the final judge. No other file was edited; no
round-1/2/3 leaf, chemlean, other worktree or the main checkout was touched; nothing was committed.
