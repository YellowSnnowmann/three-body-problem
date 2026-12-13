# h4-k6-herman-essential-graph-output: the engine's translated graph is invariant, by the intersection property

Leaf under `k6-herman`, in the route "independent finite-smoothness twist engine". Kind: reduction,
with a sharpness result. Program:
[h4-k6-herman-essential-graph-output.chem.py](h4-k6-herman-essential-graph-output.chem.py).

This is the assigned lemma: **from the engine's output (a translated or essential graph) prove
`C_psi` is an essential `F`-invariant `C^2` graph, `F(C_psi) = C_psi`, via the translated-to-invariant
step together with strip containment.**

**Verdict: proved-conditional; `strict_closed = false`.** The implication
`(S) + (J) + strip containment => F(C_psi) = C_psi` is shown here in full, with every step written
down and no `sorry` standing for a case. It rests on two named read joins, `(S)` (the engine theorem,
statement read, proof not read) and `(J)` (the intersection property, derived conditionally elsewhere),
and those are what keep it from strict closure. An independent second route through exactness is also
proved in full (section 5), conditional on `EXACT` and `DENSITY`; it is not the assigned route but it
discharges the same conversion and is the route the repo's exact return map actually supplies.

The constants `5.8/0.081`, `29/80`, `5/0.154` are **not used**. The conversion needs only `C1 C2 <= 1`
and `gamma <= delta`, the *existence* of `(psi, lam)`, and the intersection property. Only positivity
of the engine's threshold enters, as the strategy says, so this leaf is unaffected by the constant
dispute (G4 of [H-ROUND2](H-ROUND2.md)) and by the `29/80` refutation.

## Joins made by reading, and sources

**Read** means the text was opened in this worktree and the statement followed. It does **not** mean
the proof was read or checked. The Herman papers were not opened again in this pass; their status is
what the cited leaves record, and nothing here rests on a source beyond their named join.

| Source | Status | What was read, and what it supplies |
|---|---|---|
| Herman, Asterisque 103-104 (1983), ch. IV, 5.1 to 5.4 | statement read in [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2, from page images. **Proof not read.** | The translated-curve theorem: `k >= 4`, existential `C1, C2 <= 1`, the strip hypothesis `2 >= delta >= gamma`, and `F(C)` is `C` translated by `lam`. This is the engine `(S)`. |
| Herman, Asterisque 144 (1986), VII.11.3 | statement read via [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) and [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md). Proof not read. | The `W^{3,2}` alternative: a graph `psi in W^{3,2}(T)` and a translation `-mu`, with `||psi||_W <= C2 gamma^{-1}||phi||`. Same output form. |
| [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) sec 3 | **read** secs 1 to 3. | The hand proof that `mu = 0`: with the intersection property and `(mu, psi)` as in 11.3, a nonzero vertical shift makes `F(C)` miss `C`, contradicting `(J)`. This is the assigned step. |
| [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2 | **read** secs 1 to 3. | The same translated-to-invariant step, and the strip containment `||psi|| + |lam| <= C1 C2 gamma <= delta` (program `the_circle_and_the_shift_stay_in_the_strip`). |
| [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) | **read** head and secs 1 to 4. | The conditional derivation of `(J)` from zero flux with six named standard facts. It is the source of the `(J)` join; not re-derived here. |
| [r2-g4-embedding-injective](r2-g4-embedding-injective.md) | **read** statement and proof. | Injectivity of `F` (part `(F)` of the `(J)` Claim) from `|d_theta phi| + |d_r phi| <= eps < 1`. It is the hypothesis repair (a) of the verdict; not used elsewhere. |
| [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md) | **read** in full. | The flux identity `c(F; C_psi) = mu * I`, `I > 0`, and `mu = 0` by exactness. This leaf's second route (section 5) is the same identity written for `lam`. |
| [h42-exact-reduced-return](h42-exact-reduced-return.md) | **read** in full. | Exactness of the reduced return `Phi*theta - theta = d(W - |l| psi^)`. The input `EXACT`. |
| [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) | **read** in full. | Transfer of `EXACT` to `|r| <= 2`, and the density `omega|_M = a dlambda ^ dj` with `a > 0`. The inputs `EXACT` and `DENSITY`. |
| [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) | **read** in full. | `c(F; C) = -2 pi |l| w(C)`, so zero flux is `WIND`. Used only to show the exactness route is compatible with `(J)` (section 6). |
| [h43-herman-normal-form](h43-herman-normal-form.md) | **read** secs 1 to 4. | The chart `(lambda, r)`, the map `F(lambda, r) = (lambda + gamma0 + r, r + phi)`, the band, `delta = 1`, `||phi||_{C^4} = O(p)`. |
| [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) sec 2 | **read**. | `C1, C2 <= 1`, `delta = 1 >= gamma = g0 = (3-sqrt5)/2`. |
| [r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) sec 2 | **read**. | `W^{3,2}(T) subset C^2(T)` in one dimension. |
| [h4-k6-herman-read-russmann-finite-smooth](h4-k6-herman-read-russmann-finite-smooth.md) | **read** in full. | The finite-smoothness provenance (`C^{4+eps}`, `C^{3+eps}`); the independent Rüssmann sources were not obtained. Nothing here rests on them. |

Quoted, nothing rests on it: none.

**Joins no program checks.**

* **`(S)` The engine theorem.** Output: a graph `C = {(t, psi(t))}` over `T`, at least `C^2`, and a
  real `lam`, with `F(C) = L_lam(C)` and `||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi||` under
  `||phi|| <= C1 gamma^2`, `C1, C2 <= 1`, `2 >= delta >= gamma`. It is the sorry
  `engine_translated_graph_output`. The printed form is Herman 103-104 IV.5.4; the `W^{3,2}` form is
  Herman 144 VII.11.3. The engine also gives the rotation number of `L_{-lam} o F` on `C_psi`; this
  leaf does **not** use it.
* **`(J)` The intersection property.** Every embedded circle `C` in `A_delta`, homotopic to
  `{r = const}`, meets `F(C)`. It is the sorry `intersection_property_of_the_return_map`, derived
  conditionally in [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md).
  It is **not** a smallness fact: the toy in section 7 is area-preserving and small, yet misses its
  own translate. It is the assigned input of the conversion.
* **`EXACT` Exactness of the reduced return.** For the section primitive `theta`,
  `int_{Phi(c)} theta = int_c theta` for every closed loop `c` of the band `|r| <= 2`. Supplied by
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), inheriting
  [h42-exact-reduced-return](h42-exact-reduced-return.md); proved-conditional there. The sorry
  `exactness_of_the_reduced_return`. Used only on the second route.
* **`DENSITY` Positive area density.** On `M` the reduced form is `omega = a dlambda ^ dr` with `a`
  continuous and `a > 0` on the band holding `C_psi` and its translate. Source `J-area` of
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) and
  [h42-area-density-and-crossing](h42-area-density-and-crossing.md). The sorry
  `positive_area_density_on_the_band`. Only the sign of `a` is used, and only on the second route.
* **`TEXT` Textbook steps.** A graph over `T` is a simple closed essential curve homotopic to
  `{r = 0}` (section 4); `W^{3,2}(T) subset C^2(T)` and `C^{k-1+beta} subset C^2` for `k >= 4`
  (section 4); the fundamental theorem of calculus and linearity of the integral (section 5); the
  flux is independent of the primitive for loops of equal winding (section 5).

## 1. Setting, and the quantifiers of the engine output

Let `T = R/Z`, `A_delta = T x [-delta, delta]`, `delta = 1`, and let the return map in the chart be

    F(theta, r) = (theta + gamma0 + r, r + phi(theta, r)),   gamma0 = (sqrt5 - 1)/2,

with `gamma = g0 = (3 - sqrt5)/2` the Markoff constant of `gamma0`
([h43-herman-normal-form](h43-herman-normal-form.md) sec 1; [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md)
sec 2). The first slot has **no correction**, so the twist is exactly one. The engine theorem gives
the following and nothing more:

    (S)  there are psi : T -> R of class at least C^2 and lam in R with
         F(C_psi) = L_lam(C_psi),   C_psi = {(t, psi(t))},   L_lam(t, r) = (t, r + lam),
         ||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi||,   under   ||phi|| <= C1 gamma^2,
         C1, C2 <= 1,   and   2 >= delta >= gamma.

Two quantifiers matter. The engine returns a **bound** on `||psi|| + |lam|`, symmetric in `lam`, and
it does **not** contain `lam = 0`: it gives a *translated* circle. So `lam = 0` is an extra input,
supplied by `(J)` in section 3 (or by `EXACT` in section 5).

An *essential* curve here means a simple closed curve in `A_delta` whose projection to `T` has degree
one, equivalently homotopic in `A_delta` to `{r = 0}`. A graph of a continuous `psi : T -> R` is such
a curve (section 4).

## 2. Strip containment: the graph and its translate lie in `A_delta`

Since the `C^{k-1+beta}` norm dominates the sup norm and `||phi|| <= C1 gamma^2`,

    ||psi||_{C0} + |lam| <= C2 gamma^{-1} ||phi|| <= C1 C2 gamma <= gamma <= delta = 1.   (2.1)

The program `the_strip_containment` checks this arithmetic from `0 < C1, C2 <= 1`, `0 < gamma <= delta`,
`0 <= ||phi|| <= C1 gamma^2`, and `(||psi|| + |lam|) gamma <= C2 ||phi||`. Two consequences:

* `C_psi` lies in `A_delta`, because `|psi(t)| <= ||psi||_{C0} <= 1`.
* `F(C_psi) = L_lam(C_psi) = {(t, psi(t) + lam)}` lies in `A_delta`, because
  `|psi(t) + lam| <= ||psi||_{C0} + |lam| <= 1`.

This is the only place the engine's constants appear. In the h43 application `||phi|| = O(p)` is
tiny, so `||psi|| + |lam| = O(p)` is far inside `A_1`; any version of `(J)` on the closed strip or its
interior therefore applies. No case is lost at the boundary.

## 3. The assigned step: `(J)` plus strip containment forces `lam = 0`

**Theorem 1 (translated-to-invariant).** Assume `(S)` and `(J)`. Then `lam = 0`, and
`F(C_psi) = C_psi`.

*Proof.* By `(S)`, `F(C_psi) = L_lam(C_psi) = {(t, psi(t) + lam) : t in T}`. By (2.1) both `C_psi`
and `F(C_psi)` lie in `A_delta`. The curve `C_psi` is an embedded circle in `A_delta` homotopic to
`{r = 0}` (section 4), so `(J)` applies to it: `F(C_psi)` meets `C_psi`. Let `p` be a common point.
Since `F(C_psi)` is the graph `{(t, psi(t) + lam)}` and `C_psi` is `{(t, psi(t))}`, the point `p`
has the form `(t, psi(t) + lam) = (t, psi(t))` for one `t`, so `psi(t) + lam = psi(t)`. Hence
`lam = 0`, and `F(C_psi) = L_0(C_psi) = C_psi`. QED.

The scalar content of the last step is `a + lam = a => lam = 0` at a fixed `t`
(program `a_translated_graph_that_meets_its_image_has_zero_shift`). The whole theorem is the
translated-to-invariant step of Herman 5.3b, reproduced by hand in
[r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2 and
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) sec 3. It
is an implication of `(S)` and `(J)` and needs no area form, no exactness, and no density.

**Remark 3.1 (no hidden case).** The only way the argument could fail is if `F(C_psi)` were not a
vertical translate of `C_psi`, or if the two graphs could meet with `lam != 0`. The first is literal
in `(S)` (`F(C) = L_lam(C)`). The second is impossible for `lam != 0`, because at each `t` the heights
`psi(t)` and `psi(t) + lam` differ by `lam` (program `a_nonzero_shift_of_a_graph_is_disjoint`). No
regularity beyond continuity of `psi` is used for Theorem 1; `C^2` enters only in section 4's
statement of the output, not in the invariance argument.

## 4. `C^2` regularity and essentiality of `C_psi`

**Regularity.** Either engine route gives at least `C^2`. Herman 103-104 IV.5.4 gives
`psi in C^{k-1+beta}` with `k >= 4`, hence `C^{3+beta} subset C^2`. Herman 144 VII.11.3 gives
`psi in W^{3,2}(T)`, and in one dimension `W^{3,2}(T) subset C^2(T)` by Fourier Parseval plus
Cauchy-Schwarz ([r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) sec 2). So
`t -> (t, psi(t))` is a `C^2` embedding `T -> T x R`. Named join `TEXT`.

**Essentiality.** `t -> (t, psi(t))` is a continuous injection with identity first component, hence an
embedding and a homeomorphism onto its image; its first-coordinate projection is the identity on `T`,
of degree one, so `C_psi` is essential and not null-homotopic in `A_delta`. The straight-line homotopy
`(s, t) -> (t, (1 - s) psi(t))` runs inside `A_delta` from `C_psi` to `{r = 0}`, since
`|(1 - s) psi(t)| <= |psi(t)| <= 1`. So `C_psi` is homotopic to `{r = 0}` in `A_delta`, the form
`(J)` asks for. Named join `TEXT`.

This is the essential `C^2` graph the parent H43/H44 uses. Combined with Theorem 1, `C_psi` is
`F`-invariant.

## 5. The independent second route: exactness kills the shift (flux identity)

The conversion can also be had without `(J)`, from exactness of the return map. The argument is a
two-line computation of two line integrals.

**Flux identity.** Let `omega = a dtheta ^ dr` be the reduced area form (`DENSITY`), and
`A(theta, r) = int_0^r a(theta, s) ds`, `alpha0 = -A dtheta`. Then `d alpha0 = a dtheta ^ dr = omega`,
so `alpha0` is a `C^1` primitive. Both `C_psi` and `F(C_psi)` are graphs over `theta` (the engine
gives `F(C_psi) = L_lam(C_psi)` as this graph). The flux of `F` through `C_psi` is

    c(F; C_psi) = int_{F(C_psi)} alpha0 - int_{C_psi} alpha0
                = int_0^1 [ A(t, psi(t)) - A(t, psi(t) + lam) ] dt.

*Theorem 2 (flux).* With `I = int_0^1 int_0^1 a(t, psi(t) + sigma lam) dsigma dt`,
`c(F; C_psi) = -lam * I`, and `I > 0` under `DENSITY`.

*Proof.* For fixed `t`, the fundamental theorem of calculus on the vertical segment from `psi(t)` to
`psi(t) + lam` gives `A(t, psi) - A(t, psi + lam) = -lam * int_0^1 a(t, psi(t) + sigma lam) dsigma`,
by the substitution `s = psi(t) + sigma lam`. Both endpoints lie in `A_delta` by (2.1) and the
segment stays there (`A_delta` is convex in `r`), so the density is evaluated where `DENSITY` holds.
Linearity of the `t`-integral gives the identity. The inner integrand is `a > 0` on a compact set, so
its integral is `>= a0 > 0` for every `t`, and `I >= a0 > 0`. QED.

The program checks the bracket identity for a cubic density
(`the_flux_integrand_identity_is_the_fundamental_theorem`), the general polynomial case, and exactly
for constant density (`a_constant_density_makes_the_flux_exactly_minus_lam_times_the_area`); the
general smooth case is the named join `TEXT`.

*Theorem 3 (conversion via exactness).* Under `(S)`, `EXACT`, `DENSITY`, the shift is zero and
`F(C_psi) = C_psi`.

*Proof.* By (2.1) both `C_psi` and `F(C_psi)` lie in `|r| <= 1 < 2`, inside the band of `EXACT`. The
flux with `alpha0` equals the flux with the section primitive `theta`: `theta - alpha0` is closed on
`M` (both are primitives of `omega`), and its period over a loop of winding one is a fixed constant,
the same over `C_psi` and over `F(C_psi)` (both have winding one), so the two periods cancel. Hence
`c(F; C_psi) = int_{F(C_psi)} theta - int_{C_psi} theta = 0` by `EXACT`. Theorem 2 gives
`-lam * I = 0` with `I > 0`, so `lam = 0` (program
`zero_flux_and_a_positive_density_force_the_shift_zero`), and `F(C_psi) = C_psi`. QED.

The program assembles this route in `the_conversion_translated_to_invariant`. Its cost is `EXACT +
DENSITY`, both structural properties of a Poincaré return map of a Hamiltonian flow, supplied in the
repo through [h42-exact-reduced-return](h42-exact-reduced-return.md) and
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) (conditionally). It uses
**only the one loop** `C_psi`, not any all-circles intersection machinery.

## 6. The two routes are compatible: exactness gives the intersection property

The two routes are not in conflict. `EXACT` gives zero flux on the band, which is the `WIND`
statement ([r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) sec 2), and the Stokes
argument of
[r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) sec 4
turns `F*omega = omega` plus zero flux into `(J)` under the Claim's other hypotheses: the size bound
`|phi| <= 1/2`, the `C^1` positivity of the density `(R)`, and injectivity of `F` (part `(F)`). All
three are h43 structural data; injectivity follows from the `C^1` smallness of `phi`
([r2-g4-embedding-injective](r2-g4-embedding-injective.md), read). That derivation carries six named
standard facts and is conditional, so this leaf does
not use it to *claim* `(J)`; it only records that `EXACT` is a sufficient input for the same
conversion, and that in the repo's chain it is the exactness of the return map, not an independent
topological axiom, that ultimately supplies either route. Section 5 uses `EXACT` directly, so it does
not presuppose `(J)`.

## 7. Sharpness: neither the engine nor area-preservation alone gives `lam = 0`

The toy map

    F(theta, r) = (theta + alpha + r, r + eps),   0 < eps <= B,

is `C^infty`, `det DF = 1` (area-preserving), `d theta'/dr = 1` (twist one), of the form of `(S)`
with `phi = eps` constant. Its circle `T x {0}` is a translated graph with shift `lam = eps`; its
radius drifts by `eps` a step (`the_toy_orbit_drifts_by_eps`,
`the_toy_has_no_recurrent_radius`); and `phi = eps = C1 gamma^2/2` satisfies the engine's smallness
(`the_toy_satisfies_the_engine_hypothesis`). Any strip bound `||psi|| + |lam| <= B` is realised with
`lam = eps != 0` (`the_toy_defeats_every_strip_bound`). So **no bound and no engine hypothesis forces
`lam = 0`**: smallness plus area-preservation is not enough.

What the toy does **not** satisfy is exactness. With density `a = 1` and `A(y) = y`, Theorem 2 gives
`c(F; T x {c}) = c - (c + eps) = -eps != 0` for every `c`, so the toy is area-preserving but not exact
(`the_toy_has_nonzero_flux_so_it_is_not_exact`). Nor does it have the intersection property: `T x {c}`
and its translate `T x {c + eps}` are disjoint. So the correct sharp statement is:

* engine `+` area-preservation alone cannot give `lam = 0` (the toy);
* engine `+` `(J)` does (Theorem 1);
* engine `+` `EXACT` does (Theorem 3);
* and `(J)` and `EXACT` are exactly the inputs the toy fails and the h43 map has (through its exact
  return map).

This is a precise obstruction to the strategy as worded ("reduce the h43 map to the engine and convert
its existential output"): the conversion needs an extra input beyond the engine. It is also why the
strategy remains usable: the extra input is structural for the h43 map.

## 8. Honest status and what is joined

**Lemma (assembled).** Assume `(S)` and `(J)`. Then `C_psi` is an essential `F`-invariant `C^2`
graph in `A_delta`: `F(C_psi) = C_psi`.

*Proof.* `(S)` and (2.1) put both `C_psi` and its translate in `A_delta`; `(J)` makes them meet;
Theorem 1 gives `lam = 0`; section 4's regularity/essentiality gives the `C^2` essential graph.
QED. Alternatively, replace `(J)` by `EXACT + DENSITY` and use Theorem 3.

If the engine instead returns an **invariant** graph directly (`lam = 0` given), take `lam = 0` and
skip sections 3 and 5; the strip containment and section 4 still give the statement. Both output
forms the task names, "a translated or essential graph", are covered.

**Status: proved-conditional; `strict_closed = false`.** Every step of Theorems 1, 2, 3 is written
above and checked where scalar. The conditionality is exactly the named inputs:

1. **`(S)`** is a read-only join: the engine theorem's statement was read (via
   [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2 and
   [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md)) and its
   proof was not read. Reading a proof is itself a read join, so this cannot reach strict closure.
2. **`(J)`** is the assigned structural input, derived conditionally in
   [r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) (six
   named standard facts); not re-derived here.
3. On the second route, **`EXACT`** and **`DENSITY`** are cited from
   [h42-exact-reduced-return](h42-exact-reduced-return.md) and
   [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), proved-conditional there.
4. **`TEXT`** collects the textbook steps named at section 4 and 5.

No second agent has checked this leaf. Under the repo's strict rule this is not closure.

**Not weakened, and no case dropped.** The conclusion is `F(C_psi) = C_psi`, the essential `C^2`
graph the parent needs. No `sorry` in this leaf stands for a case; the four program sorries are the
named inputs `(S)`, `(J)`, `EXACT`, `DENSITY`, not case splits. No float run is used as proof and no
numerical table is used: only `C1 C2 <= 1`, `gamma <= delta`, and the positivity of the density.

## 9. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-essential-graph-output.chem.py
    -> not finished (21 theorems; resting 7 on sorry, 13 on assumptions), exit 0, no false theorem.

    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-essential-graph-output.chem.py
    -> lists exactly four sorries, at lines 73, 84, 93, 105:
         engine_translated_graph_output (line 73),
         exactness_of_the_reduced_return (line 84),
         positive_area_density_on_the_band (line 93),
         intersection_property_of_the_return_map (line 105),
       waiting respectively on:
         the_conversion_via_intersection_property, the_conversion_translated_to_invariant,
         the_lemma_h4_k6_herman_essential_graph_output;
         the_conversion_translated_to_invariant;
         the_conversion_translated_to_invariant;
         the_conversion_via_intersection_property, the_lemma_h4_k6_herman_essential_graph_output.
       The seven theorems resting on sorry are these four plus the three collecting theorems
       (the_conversion_via_intersection_property, the_conversion_translated_to_invariant,
       the_lemma_h4_k6_herman_essential_graph_output).

    uv run ruff check ... -> All checks passed.
    uv run ruff format --check ... -> 1 file already formatted.

**Repair applied after the independent verdict.** The verdict found the argument sound and named two
non-load-bearing textual imprecisions. (a) Section 6's citation of the `EXACT => (J)` derivation gave
only the size bound `|phi| <= 1/2`; it now also names injectivity of `F` (part `(F)` of that Claim)
and the `C^1` density hypothesis `(R)`, and cites [r2-g4-embedding-injective](r2-g4-embedding-injective.md)
for injectivity. (b) The earlier abstract phrase "and it is available" was already removed in the
rewrite, so nothing remained to change. The claim, the bounds and every case are unchanged.

The assembled lemma theorem rests only on `(S)` and `(J)` (the assigned route); the exactness route is
checked as an independent theorem. The flux identity, the positivity step, the zero-flux step, the
invariance step, and all five toy/obstruction theorems are exact arithmetic, no `sorry`. Full-repo
`ruff`, `pytest`, and `--sorries` on `general_theorem.chem.py` belong to the final judge. No other
file was edited; no round-1/2/3 leaf, chemlean, other worktree or the main checkout was touched;
nothing was committed.
