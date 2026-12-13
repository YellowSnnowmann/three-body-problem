# h4-k6-herman-darboux-smallness: the go/no-go assembly of the Darboux + exact-twist KAM route

Leaf `h4-k6-herman-darboux-smallness`, part of core `k6-herman`, under the
strategy "Explicit fiberwise Darboux flattening followed by standard exact-twist
KAM". Its four siblings in that strategy are `h4-k6-herman-fiber-darboux`,
`h4-k6-herman-standard-twist-estimates`, `h4-k6-herman-moser-complete-proof` (the
three preceding lemmas) and `h4-k6-herman-darboux-transport` (the following one).
Program: [h4-k6-herman-darboux-smallness.chem.py](h4-k6-herman-darboux-smallness.chem.py).

**Verdict: reduced.** The assembly is written out and its scalar arithmetic is
checked exactly. It reduces the whole route to **three named inputs** (A), (B),
(C) and one textbook fact. **None of the three inputs exists**: the three sibling
agents were killed before writing their files, so (A), (B), (C) are statements, not
proved lemmas. No step here is a float run. Strict closure is **not** reached: the
three inputs are open reductions and their proofs are unread, so this leaf is
`reduced`, not `proved` or `proved-conditional`. The assembly does its real job:
it shows exactly what the route needs simultaneously, exhibits the Darboux exponent
loss, and shows that the route is viable iff the C^{4+beta} perturbation of the
flattened map is d-free (or carries a d-power beaten by the exponential), with the
base condition `b0 > a (B + 3/2)`.

## 0. The statement of this lemma

Fix `p > 0` and `0 < d <= d0`. On the invariant surface `M` (the graph of
`h4-k2-graph-invariant-density`) the restricted symplectic form is

    mu = rho dlambda ^ dj,   rho = 2 pi p^2 d (1 + eta) > 0,   j = t/d,        (0.1)

with `eta` small (h4-k2 (A)). Let `G` be the return map on `M`; `G^* mu = mu`
(h4-k2 (B), exactness / zero flux). The strategy avoids Herman's shear-coordinate
Schauder proof: it *flattens* `mu` by an explicit fiberwise action integral, so that
the map becomes a **standard exact area-preserving twist map**, and then applies a
complete finite-smoothness Moser/Ruessmann theorem.

**Lemma h4-k6-herman-darboux-smallness (the assembly).** Assume the three inputs
(A), (B), (C) of section 1. Then there is an explicit `p0 > 0`, **free of d**, such
that for every `0 < p < p0` and every `exp(-a/p^3) <= d <= d0`, simultaneously:

1. **Domain and image.** The flattened chart covers the band `2 < x < 5`
   (`x = t/d`) and the flattened map sends the strip `|x - 7/2| <= 1/2` into
   `2 < x < 5`; the action interval has positive width, no collapse (section 2).
2. **Exact symplecticity.** The flattened map preserves `dI ^ dj` exactly (it is
   the pullback of `G^* mu = mu`; section 2).
3. **Twist lower bound.** `|d_x Omega^| >= m_app > 3G/112`, a d-free number
   (input (B), section 3).
4. **C^{4+beta} smallness.** The C^{4+beta} norm of the flattened perturbation is
   `< c_MR`, an absolute number (input (B), section 3). Equivalently the exponential
   supply meets the budget: `b0 > a (B + 3/2 + q_D)`, `q_D` the Darboux loss
   (section 5).
5. **Diophantine.** The frequency `gamma0` is Diophantine with `Gamma = 1/4`
   (section 3). `Gamma = inf_{q>=1, r in Z} q|q gamma0 - r|`.
6. **Conclusion.** The Moser/Ruessmann invariant circle lies strictly inside
   `3 < x < 4` and is a C^2 essential graph `x = psi(lambda)` (section 6).

No hypothesis of this lemma involves `29/80` (section 7).

## 1. The three preceding lemmas (inputs)

The three siblings of the same strategy are states, not proofs. Their content is
fixed here so the assembly is unambiguous. (Each is the `sorry` of the program.)

**(A) h4-k6-herman-fiber-darboux.** On the band, with `mu = rho dlambda^dj`,
`rho > 0`, the fiberwise action

    I(lambda, j) = int_0^lambda rho(s, j) ds                                       (1.1)

is an exact Darboux chart: `dI ^ dj = rho dlambda ^ dj = mu`. In the chart `(I, j)`
the return map `G~ = (I,j) -> (I',j')` is a C^{4+beta} **exact** area-preserving
twist map, and its C^{4+beta} distance to the integrable twist is

    || G~ - T ||_{C^{4+beta}} <= C_D (p d)^{-B} exp(-b0/p^3) * d^{-q_D},           (1.2)

where `T` is the integrable twist, `q_D >= 0` is the **Darboux exponent loss** of the
chosen chart, and the constants are free of `d` and `p`. Unproved (file absent).

**(B) h4-k6-herman-standard-twist-estimates.** After the rescaling
`x = t/d`, `nu = p^3 d^{3/2}`, `W^ = d^{3/2} p^3 omega~`, `tau^ = tau/d`, the
flattened map has, uniformly in `d` on `exp(-a/p^3) <= d <= d0`:

* `(b1)` twist lower bound `|d_x Omega^| >= m_app > 3G/112`, with
  `Omega^(x) = G x^{-3/2}` the d-free model profile;
* `(b2)` `|| G~ - T ||_{C^{4+beta}} < c_MR`, `c_MR` absolute (the Moser/Ruessmann
  smallness threshold);
* `(b3)` domain/image inclusions `2 < x < 5`;
* `(b4)` exactness (zero flux) `G~^* (dI^dj) = dI^dj`.

Unproved (file absent).

**(C) h4-k6-herman-moser-complete-proof.** A complete finite-smoothness
Moser/Ruessmann theorem: an exact area-preserving C^{4+beta} twist map on a strip
that is `eps`-small (`eps < eps_MR`, absolute) with Diophantine frequency `gamma0`
(`Gamma = inf q|q gamma0 - r| > 0`) has a C^2 essential invariant graph
`x = psi(lambda)` with `||psi||_{C^0} <= K_0 eps`, `K_0` absolute, **no translated
constant mu and no Herman constants**. Statement read from a genuine source
(section 8); proof to be read. Unproved (file absent).

## 2. Input (A) made concrete: the flattening and no collapse

The elementary part of (A) is a two-line computation, given here so the assembly
does not hide it.

**Flattening.** `I(lambda, j) = int_0^lambda rho(s,j) ds` gives
`dI = rho dlambda + (d_j int rho) dj`. Antisymmetry kills the `dj` term in
`dI ^ dj`, so `dI ^ dj = rho dlambda ^ dj = mu`. The pairing
`dI^dj(d_lambda, d_j) = rho` is what the program checks
(`the_fiberwise_action_flattens_the_density`). Since `rho > 0` (h4-k2 (A)), the map
`lambda -> I` is a diffeomorphism for each `j`: the chart is exact.

**No action-domain collapse.** Over one turn of `lambda` the action runs over an
interval of width

    W_I = 2 pi p^2 d (1 + eta_mean) >= 2 pi p^2 d (1 - eps_rho) > 0             (2.1)

(`the_action_width_is_positive`), with `eps_rho = sup|eta| < 1` (h4-k2 (C)). The
width shrinks like `p^2 d`, but it is strictly positive on the whole range
`exp(-a/p^3) <= d <= d0`; it does not collapse, and the Moser/Ruessmann theorem below
is applied to a genuine strip, not a point. This is the first thing the assembly must
not hide, and it is fine.

**Exact symplecticity.** `G^* mu = mu` (h4-k2 (B)) and `mu = dI ^ dj` give
`G~^* (dI ^ dj) = dI ^ dj`: the flattened map is exact symplectic. This is input (B)
(b4), a pullback of h4-k2 (B).

## 3. Input (B) made concrete: the scaled twist and the Diophantine frequency

**Scaling.** `x = t/d`, `W^ = d^{3/2} p^3 omega~`, `tau^ = tau/d`, `nu = p^3 d^{3/2}`
(`the_scaled_parameter_is_p_cubed_d_to_the_three_halves`). The scaled model twist is
`Omega^(x) = d^{3/2} Omega0(d x) = G x^{-3/2}`, free of `d` (r3-k6-herman-d-uniformity
sec 2). The whole `d`-dependence of the budget is the `d^{3/2}` in `nu`
(`three_halves_is_three_times_a_half`).

**Window.** The strip `|r| <= 2` has `x`-half-width `4 nu/mu^ = 8 nu/m_app`, with
`mu^ = m_app/2`. It fits in `[3,4]` (half-width `1/2` about `x = 7/2`) iff
`nu <= m_app/16` (`the_window_half_width_is_eight_nu_over_m`). Since `d <= 1`,
`nu = p^3 d^{3/2} <= p^3`, so `p <= p_W := (m_app/16)^{1/3}` is a **d-free** window
bound (`the_window_condition_is_a_d_free_upper_bound_on_p`). The task's phrasing
"`p^3 << d`" is wrong; the condition is `p^3 d^{3/2} <= m_app/16`.

**Twist.** `(b1)` gives `|d_x Omega^| >= m_app > 3G/112`. This is d-free by
construction of the scaled profile.

**Diophantine.** `gamma0` is Herman's frequency; the route takes the golden mean,
whose continued fraction `[1;1,1,...]` has `inf q|q gamma0 - r| = 1/sqrt 5`. Since
`1/4 < 1/sqrt 5` iff `5 < 16`
(`the_golden_mean_gap_exceeds_a_quarter`), `Gamma = 1/4` satisfies `Gamma <= inf q|q
gamma0 - r|`, and `Gamma <= 1/2` as the definition of `Gamma` demands. The frequency
condition is **independent of p and d**.

## 4. Input (C): the complete finite-smoothness theorem

The route replaces Herman's Schauder theorem by a Moser/Ruessmann twist theorem. Its
statement was **read** (section 8): for an exact area-preserving C^{4+beta} twist map
on a strip, `eps`-small with Diophantine frequency and positive twist, there is a C^2
essential invariant graph, `||psi||_{C^0} <= K_0 eps` with `K_0` absolute. There is
**no translated constant** `mu` and **no** Herman constant `(c1, C2)`: the smallness
is `eps < eps_MR`, an absolute threshold. This is why the route has "no condition
involving 29/80". The proof is a named `sorry` (`moser_ruessmann_complete_proof`);
the sibling lemma (C) is to carry it, and its proof is to be read from a genuine
source.

## 5. The assembly: simultaneity and the explicit p0

We must meet (1)–(6) of section 0 at one `p0`, for all `d` in
`exp(-a/p^3) <= d <= d0`. The conditions split into a **d-free part** and one
**d-carrying budget**.

### 5.1 The d-free part

`p_W` (window), `p_F = (s/4)^{1/3}` (flux, `s = rho sqrt K`), `p_T` (twist, input
(B)), and `Gamma = 1/4` (Diophantine) are all free of `d`. So
`min(1, p_W, p_F, p_T)` is a d-free number, and the frequency condition does not
involve `p` at all.

### 5.2 The d-carrying budget and its rate

Put `d = exp(-a/p^3)`, so `d^{3/2} = exp(-(3/2) a/p^3)`. Input (B) (b2) asks
`||G~ - T||_{C^{4+beta}} < c_MR`, and by (1.2) with the `nu`-budget of the route
(r3-k6-herman-d-uniformity sec 5, 8) this is

    C_D (p d)^{-B} exp(-b0/p^3) d^{-q_D} <= eps* nu = eps* p^3 exp(-(3/2) a/p^3).

Divide by `p^3 exp(-(3/2)a/p^3)`:

    C_D p^{-(B+3)} d^{-(B+q_D)} exp(-(b0 - (3/2) a)/p^3) <= eps*.

With `d^{-(B+q_D)} = exp((B + q_D) a/p^3)` this reads

    C_D p^{-(B+3)} exp(-c/p^3) <= eps*,   c := b0 - a (B + 3/2 + q_D).            (5.1)

So the exponential rate is `c = b0 - a (B + 3/2 + q_D)`
(`the_exponential_budget_exponent`, `the_darboux_loss_enters_the_rate_additively`).
Condition (4) of section 0 is exactly `c > 0`, i.e. `b0 > a (B + 3/2 + q_D)`
(`a_positive_rate_is_the_budget_inequality`).

### 5.3 The explicit p0

From `exp(-c/p^3) <= ((k+1)!/c^{k+1}) p^{3(k+1)}` (the `exp` polynomial inequality
`e^u >= u^{k+1}/(k+1)!`), condition (5.1) holds once
`p^3 <= (c^{k+1}/(Q (k+1)!))^{1/3}` with `Q = C_D/eps*` and `k >= (B+3)/3`
(`the_third_power_comes_from_the_exp_polynomial`). Hence

    p0 = min( 1, p_W, p_F, p_T, ( c^{k+1} / (Q (k+1)!) )^{1/3} ),   c = b0 - a (B + 3/2 + q_D),

free of `d`, with each listed factor positive and d-free except `p_T(d)` and the last,
both finite on the range (`the_explicit_p_zero`). For fixed `d` the last term is a
number; on the exponential range it is the cube root above. This is the explicit p0 and
the averaging/graph orders the lemma was asked to produce.

## 6. The circle lies in 3 < x < 4 and is a C^2 essential graph

**Strip.** By (C), `||psi||_{C^0} <= K_0 eps < 1`. For Herman's pairs (recorded only
for comparison) the sharper bound is `sup|psi| <= 0.0182 Gamma = 0.00455 < 1`
(`the_graph_lies_in_a_small_strip`). Either way `sup|psi| < 1 < 2`.

**Location.** The chart strip `|r| <= 2` lies in `3d < t < 4d`, i.e. in `3 < x < 4`
with a positive margin `d/2` on each side (r3-k6-herman-conclusion-transport Claim 3).
Our graph has `|r| <= sup|psi| < 1`, well inside `|r| <= 2`, so the circle lies
strictly inside `3 < x < 4` (`the_strip_maps_into_the_open_band_three_four`).

**C^2 essential graph.** `psi` is C^2 (Moser/Ruessmann) or in `W^{3,2}` (Herman);
`W^{3,2}` embeds in C^2 by Cauchy-Schwarz. The map `lambda -> (lambda, psi(lambda))`
has degree-one projection to `T`, hence is essential
(`the_circle_is_a_c_two_essential_graph`).

## 7. No condition involves 29/80

The route's smallness is `||G~ - T||_{C^{4+beta}} < c_MR`, an absolute constant of
the Moser/Ruessmann theorem, and its twist is `|d_x Omega^| >= m_app`. Neither
`29/80` (= 5.8/16, Herman's A.2 threshold) nor `7/8` (= 14/16, A.1) appears
(`the_route_does_not_use_twenty_nine_over_eighty`); no `(c1, C2)` table is cited, and
the constant `mu` of Herman's translated-graph form is not needed. This is the point
of the alternative route, and it is met by construction.

## 8. Sources, and what was read

**Read in this session.**

* arXiv:2502.10969v3, "Moser's twist theorem revisited" (HTML full text, fetched):
  Theorem 1 and its proof outline. It is a **finite-smoothness Moser twist theorem**:
  the generating function `G_n(x,x') = 1/2 (x-x')^2 + q_n^{-(4+eps)} V(q_n x')` with
  `V in C^{4+eps}`; the map is an exact area-preserving twist map (`Y dX - y dx = dH`);
  the perturbation is measured in `C^{3+eps'}` for every `eps' < eps`; the conclusion
  is a homotopically nontrivial invariant circle of constant-type frequency, which is
  the graph of a `C^{2+eps'}` function. The proof is complete modulo cited external
  results (Katznelson-Ornstein, Mather, Herman). This is the statement of input (C);
  its proof is not fully self-contained in that paper.
* h4-k2-graph-invariant-density (sections 1 to 5): `mu = 2 pi p^2 d (1+eta)
  dlambda^dj` and `G^* mu = mu`. Read in the worktree.
* r3-k6-herman-d-uniformity (sections 2, 3, 5, 8, 10): the scaling
  `nu = p^3 d^{3/2}`, the window `nu <= m_app/16`, the exponent arithmetic
  `c = b0 - a(B+3/2)`, the explicit p0. Read in the worktree.
* r3-k6-herman-c4-estimates-explicit (sections 0, 1, 4, 5): the one factor `p^-3`
  sits in `phi = r_+ - r`, not in `psi`; the C^4 composition constants. Read.
* r3-k6-herman-conclusion-transport (sections 2 to 4): the `W^{3,2} -> C^2` graph and
  the strip `3d < t < 4d`. Read.
* r2-g4-herman-statement-read (sections 1 to 5): Herman's theorem statement and the
  fact that its threshold is `c1 Gamma^2`; recorded for comparison only, not used.

**Quoted, not read; nothing rests on them.** Herman, Asterisque 144, VII.11.3 and
11.11 (statement only); Rüssmann, Kleine Nenner I (1970) and LNM 1007 (1983) — read
only as bibliographic records via a search summary; Fejoz, "Introduction to KAM
Theory" (its text is the Kolmogorov torus theorem, not the twist theorem). The Darboux
theorem, the action-angle completion of the Kepler pair, and the Moser/Ruessmann
theorem are textbook facts used as named inputs or `sorry`, not re-derived here.

## 9. Failure modes (the go/no-go content)

The assembly exists to prevent a formally applicable KAM statement from hiding one of
three things.

1. **Loss of derivatives.** The flattening divides by `rho`. In the **scaled** chart
   every derivative of the chart is free of `d` (r3-k6-herman-d-uniformity sec 2), so
   the Darboux loss is `q_D = 0` and (5.2) reads `b0 > a (B + 3/2)`
   (`the_scaled_chart_has_no_darboux_loss`). In the **raw** chart
   `rho = 2 pi p^2 d (1+eta)` the action scales like `p^2 d^{5/2}`, so one
   action-derivative costs `d^{-5/2}` and the C^{4+beta} norm costs
   `q_D = (5/2)(4+beta) >= 10` (`the_unscaled_chart_loses_five_halves_per_derivative`;
   at `beta = 1/2`, `q_D = 45/4`). A raw-chart proof therefore needs the much
   stronger `b0 > a (B + 23/2 + beta/... )`. **The route's d-uniformity thus hinges
   entirely on doing the flattening in the scaled chart.** If input (A) cannot be done
   that way, `q_D` is large and the exponential budget must absorb it; if `q_D a >= b0`
   the route fails on the exponential range and the fallback is the `d >= p^s` range
   (which the tree has already shown is not the route to H6), not a silent retreat.
2. **Action-domain collapse.** Shown not to occur: `W_I >= 2 pi p^2 d (1-eps_rho) > 0`
   (2.1). The KAM strip is genuine.
3. **Exponential-budget mismatch.** The only `d`-carrying exponent is the `(B+q_D)a`
   in (5.1); the rate `c = b0 - a(B+3/2+q_D)` must be positive. This is exactly the
   condition r3-k6-herman-d-uniformity derives (`c = b0 - a(B+3/2)` there, with
   `q_D = 0`), so the Darboux route and the Herman route agree on the exponential
   condition when `q_D = 0`, and the Darboux route is strictly worse when `q_D > 0`.

**The honest go/no-go statement.** The route closes iff (A) delivers the flattening in
a `d`-free scaled chart (`q_D = 0`) with the C^{4+beta} perturbation bounded by
`C_D (p d)^{-B} exp(-b0/p^3)` and `b0 > a (B + 3/2)`, and (B), (C) hold as stated.
The assembly cannot decide this: it depends on the unproved inputs (A), (B), (C).

## 10. Program results, sorries, joins

`uv run chemlean three_bodies/leaves/h4-k6-herman-darboux-smallness.chem.py`:
"not finished (22 theorems; resting 5 on `sorry`, 17 on assumptions)". None false.

`uv run chemlean --sorries ...` lists five: `fiber_darboux_flattening` (input (A)),
`standard_twist_estimates` (input (B)), `moser_ruessmann_complete_proof` (input (C)),
`exp_beats_every_power` (textbook, no limits in chemlean), and the collecting theorem
`the_lemma_h4_k6_herman_darboux_smallness` that waits for them. Each `sorry` stands
for a general statement; no case was substituted for one.

**Joins made only by reading (no program checks them).** h4-k2 (A), (B)
(`mu = 2 pi p^2 d(1+eta) dlambda^dj`, `G^* mu = mu`); r3-k6-herman-d-uniformity
(the scaling, the window, the exponent arithmetic, the p0 shape); r3-k6-herman-c4
(the `p^-3` prefactor location); r3-k6-herman-conclusion-transport (the graph
regularity and the strip); and the textbook Darboux/action-angle material. The
Diophantine value `1/sqrt 5 > 1/4` is proved in the program from `5 < 16`.

## 11. What is left, ranked

1. **Prove (A)** `h4-k6-herman-fiber-darboux`: the flattening in the **scaled**
   chart, with the C^{4+beta} perturbation bound (1.2) and `q_D = 0`. This is the
   load-bearing input; without it the route has no d-uniform estimates.
2. **Prove (B)** `h4-k6-herman-standard-twist-estimates`: the twist lower bound, the
   `c_MR` smallness in C^{4+beta}, the domain/image inclusions, and exactness on the
   flattened chart.
3. **Prove (C)** `h4-k6-herman-moser-complete-proof`: read a complete proof (or a
   fully self-contained source) of the finite-smoothness exact-twist theorem.
4. Extract `C_D, B, b0, a, G, s, m_app, eps_MR, K_0` from the tree, or state which
   note supplies them.
5. A second-agent check of the whole chain, which no core has.

The root condition `b0 > a (B + 3/2 + q_D)` is the whole d-uniformity content. Under
`q_D = 0` it is the base condition already derived in r3-k6-herman-d-uniformity; the
new content of this leaf is the exhibition of `q_D` and the simultaneity of (1)–(6) at
one explicit `p0`. Under `q_D > 0` the route is strictly worse than the Herman route
and the assembly says so rather than hiding it.
