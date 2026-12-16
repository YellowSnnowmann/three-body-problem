# r3-k8-topology-audit-global-extension: which topology H still needs

Round 3 leaf of K8 (topology), kind reduction. Program:
[r3-k8-topology-audit-global-extension.totum.py](r3-k8-topology-audit-global-extension.totum.py)
(15 theorems; 5 rest on a named `sorry`, 8 on stated assumptions).

**Verdict: reduced, and sharper than the first pass.** This is a reading audit,
with one short new proof (Lemma G, section 4). The answer to both questions is
that **no Jordan theorem, no Schoenflies theorem, no invariance of domain and no
winding number about a point is needed anywhere on the path of H.** What is left
of topology is graph separation (T1 to T3, proved by hand in
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md)) and the
intermediate value theorem. Everything else that was called topology is either
analysis (Banach, calculus) or a dynamical join that H needs anyway.

Two ideas do this. Neither is in the round 2 leaves.

1. **The global map is built, not extended.** The graph map of H41 is already a
   homeomorphism of the whole cylinder with bounded displacement, by Banach. It
   is the base map of the extended system (A1 of h41) and is the same object as
   `f` in h43 5(i) and S4 of h44. So h5's `G~` need not be made from the band
   map by Jordan and Schoenflies. This also removes the "orbit in the band" gap
   that the first pass of this audit found (its P2).
2. **Herman's translated-graph theorem plus a flux count on graphs.** Herman 11.3
   gives an invariant graph *translated by `mu`* with no intersection property.
   Then `mu = 0` follows from exactness on graph loops and a density of one sign,
   by a Fubini count between two graphs (Lemma G). So the intersection property
   for arbitrary Jordan curves, the smoothing, the "region between two curves",
   and Stokes on that region are all off the path.

## Sources, and what was read

All sources are files in this checkout. No paper was read for this leaf. No
theorem is quoted from memory as a basis for a claim; the textbook names below
are those of the cited leaves.

| Source | Status |
|---|---|
| LEAF_B.md section H | read (tree) |
| ROUND2.md, G3 and G4 tables and "what remains" | read |
| h5-graph-crossing-contradiction | read in full |
| h5-two-sided-zero-threshold-decay | read sections 1, 4, 5 |
| h41-graph-transform-gap | read sections 1 to 5 and 7 (A1, Lemma B) |
| h43-herman-hypotheses-and-separation | read sections 2 to 5 |
| h44-shadow-and-crossing | read joins S1 to S5, R, C1, sections 3 to 5 |
| h42-area-density-and-crossing | not reread in this pass; its section B and section 6 as reported by the first pass and by ROUND2 |
| r2-g3-annulus-embedding-extends, r2-g3-graph-map-embeds-band, r2-g3-circle-location-and-graph-form | read headers, statements and joins |
| r2-g4-herman-second-source | read sections 0 and 1 (the statement 11.3 as that leaf read it, the pair 5 and 0.154) |
| r2-g4-herman-statement-read | read section 5 (H3) |
| r3-k8 siblings (local-barrier, graph-separation, essential-jordan, smooth-jordan-mod2, two-curves, schoenflies-collar, invariance-of-domain) | read headers and joins |
| Herman, Asterisque 144, VII 11.3 | **not read by me.** Read (page images) by r2-g4-herman-second-source. Its proof is not read by anyone (that leaf's join P). Herman 4.7 is not used here |
| Notes 183 to 187 | **not reread.** Quoted only as the leaves above quote them |

**Joins by reading (no program checks them):**

- **R1.** A1 and A2 of h41 hold on the whole extended cylinder: the lift of the
  base map `f` is `id + b`, `b` bounded, periodic in `lambda`, with derivative of
  norm `k < 1` (h41 uses `k <= 1/100`). Also `f = G` on the working band. Read in
  h41, h43 5(i) and h44 S4. This is not topology. Its range in `d` is the open
  item of G2 and G3 (section 6).
- **R2.** The circle `C` is `f`-invariant with `f(C) = C` exactly, and is the
  graph of a continuous `c(lambda)` in the `(lambda, T)` chart. h43 section 4,
  and r2-g3-circle-location-and-graph-form (IVT and monotonicity of `r` in `T`).
- **R3.** Exactness E on graph loops (h43 (e) step 4, h42 J3,
  r2-g3-exact-return-on-graph-loops): for a C^1 loop `gamma` of graphs in
  `|r| < 1`, `int over F o gamma of alpha = int over gamma of alpha`. A
  dynamical join, not topology.
- **R4.** The density: `d alpha = a dlambda ^ dr` with `|a| >= m > 0` and `a` of
  one sign on `|r| <= 1` (h43 (e) step 5, r2-g4-density-one-sign). Which sign is
  not used.
- **R5.** Herman 11.3 as read in r2-g4-herman-second-source, with that leaf's
  pair `c = 5`, `C2 = 0.154` (its joins P and R).
- **R6.** My reading of each cited step (the table). Each is a claim about a
  text.

Textbook facts used and not read: Banach's fixed point theorem; T1 to T3
(proved by hand in the graph-separation leaf); the intermediate value theorem;
differentiation under the integral sign; the fundamental theorem of calculus;
the substitution rule; `W^{3,2}(T)` functions are C^2 (one variable). These are
the program's five `sorry` (with Herman 11.3).

Names. (i) global homeomorphism of the cylinder extending the base or graph
map; (ii) Jordan (J1); (iii) Schoenflies (J2); (iv) invariance of domain (J3);
(v) winding number (J4). J1 to J4 are the names of
r2-g3-annulus-embedding-extends. JCT, ARC, COV, IFT, WS, C1M, ST, CL are those
of r2-g4-annulus-topology.

## 1. The table, one row per use

"Off path" means the step is no longer used once sections 3 and 4 are adopted.
"Kept" names what is still needed.

### G3 and h5

| # | Where | Invokes | Use there | Verdict |
|---|---|---|---|---|
| 1 | h5 Z4 | (i) | `G~` global end preserving homeomorphism | **Kept, but not as topology.** `G~ = f` of h41 (R1): a bijection by Banach, with continuous inverse, ends kept by bounded displacement (section 3) |
| 2 | h5 step 3 | (i) | every iterate `G~^(l-m)(g_m)` exists | **Kept**, same source. No band confinement of the graph orbit is needed |
| 3 | h5 step 4, separation | (ii) in name | `U+`, `U-` connected, two components | **Graph separation** (T1 to T3). No Jordan |
| 4 | h5 step 4, end preservation | (i) | `G~(U+) subset U+` | **Bounded displacement** `B` (programs `a_point_high_enough...`, `a_point_low_enough...`). No step bound S needed for this |
| 5 | r2-g3-annulus-embedding-extends step 1 | (ii), (v) | edge loops separate the ends | **Off path** |
| 6 | same, steps 1, 2, 4 | (iii) | closed discs, region `R` connected | **Off path** |
| 7 | same, step 4 | (iv) | `F(int B)` open | **Off path**. Where openness is wanted, `f` is a homeomorphism by Banach |
| 8 | same, steps 5 to 7 | (i) | collar construction of `F~` | **Off path** (row 1 builds `F~` directly) |
| 9 | r2-g3-barrier-from-extension | (i) | barrier from `G~` | Its steps 2 and 3 are section 3 here. Its step S is **not needed** (bounded displacement replaces it) |
| 10 | r2-g3-graph-map-embeds-band, degree 1 of the base loop | (v), weak | real lift of `Delta` | **Off path.** For `f = id + b` with `b` periodic, degree 1 is built in |
| 11 | r2-g3-circle-location-and-graph-form | none | IVT: `C` is a graph | **Kept** (R2) |
| 12 | r2-g3-first-return-smooth-injective | none | IFT, path lifting | not topology of kinds (i) to (v) |
| 13 | r2-g3-exact-return-on-graph-loops, discs | (iii) | `Phi(D)` is a disc | **Off path**: only graph loops enter (R3) |
| 14 | same, winding of `psi` | (v), weak | re-rotation angle of degree 0 | a dynamical join (R3), not topology |
| 15 | r3-k8-topology-local-barrier, J4 | none | orbit nodes in `B` | **Off path.** Only needed if R1 fails (section 6) |

### G4 (h42 B, h43 (e), h44, r2-g4)

| # | Where | Invokes | Use there | Verdict |
|---|---|---|---|---|
| 16 | h43 5(i) | (i) | `f` homeomorphism of `Z` by Banach | **Kept**. It is row 1 |
| 17 | h43 5(ii) | (ii) | `Z \ C` has two components | **Graph separation** (C a graph, R2) |
| 18 | h43 5(iii), (iv) | (i) | `f(U+) = U+` | section 3 |
| 19 | h44 section 5, sorry `an_invariant_essential_circle...` | (i), (ii) | same, for C1 | section 3, with C1 taken from h43 (a graph). h44's C1 as written ("simple closed essential curve") should read "graph" |
| 20 | h44 section 3 and 4, `f^-1` | (i) | backward graph orbit | **Kept**, from row 1 |
| 21 | h43 (e) item 1, smoothing | (ii) for rough curves | smooth `C'` near Jordan `C` | **Off path** (section 4) |
| 22 | h43 (e) item 2 | none | `F(C')` simple, winds once | **Off path** |
| 23 | h43 (e) item 3 | (ii), smooth non-graph | region between in `|r| <= 2` | **Off path** |
| 24 | h43 (e) item 6; h42 B steps 1 to 3 | (ii), (iii); JCT, ARC, COV, IFT, ST | region `R` between `C'` and `F(C')`, Stokes | **Off path.** Lemma G replaces it with a one-variable calculation between two graphs |
| 25 | h42 B step 2 (homology class, signs) | none | boundary chain | **Off path** |
| 26 | h42 section 6 (polygon smoothing) | none | smoothing | **Off path** |
| 27 | r2-g4-stokes-intersection J-wind | (v) | simple essential curve has winding +-1 | **Off path** |
| 28 | r2-g4-annulus-topology (all of JCT, ARC, COV, IFT, WS, C1M, ST, CL) | (ii), (iii) | intersection property | **Off path** |
| 29 | r2-g4-exactness-period-join Claim 1 | none | closed form, equal periods | **Kept** as part of R3 (analysis, no Jordan) |
| 30 | r2-g4-embedding-injective J2 | none | compact injective immersion | **Off path** for topology: `f` is a homeomorphism by row 1 |
| 31 | Herman's own proof | not audited | | outside this audit (R5) |

## 2. The two decisions

**(A) The G3 chain h5 Z4 -> barrier -> contradiction needs none of J1 to J4.**
It needs (i), but (i) is not topology: it is Banach applied to the map that H41
already constructs (section 3). With it, the only topology is graph separation,
which T1 to T3 prove. "All orbit nodes lie in B" is **not needed**: the barrier
holds on the whole cylinder. The local barrier leaf is a fallback (section 6).

**(B) No G4 step needs a Jordan theorem, for graphs or for any other curve.**
The non-graph curves enter only through Herman's intersection property. Section
4 replaces that hypothesis by Herman's translated-graph form and Lemma G. The
steps h43 (e) items 1, 3, 6 and h42 B steps 1 to 3 then leave the path. If one
keeps the intersection-property route (for the better pair 5.8, 0.081), the first
pass of this audit applies: those steps need Lemma A of r2-g4-annulus-topology
for smooth non-graph curves, which rests on a Jordan theorem for proper
polygonal lines (JCT-P). I do not recheck that route here; it is not needed.

## 3. The global barrier from the map H41 builds

**Setting.** `Z = T x R` with coordinates `(lambda, T)`. By R1 the lift of `f` is
`F(x) = x + b(x)` on `R^2`, `b` continuous, `b(lambda + 1, T) = b(lambda, T)`,
`|b(x) - b(y)| <= k |x - y|` with `k < 1`, and `|b_T| <= B` for its `T` part.

**Step 1. `f` is a homeomorphism of `Z`.** For fixed `y`, the map
`x -> y - b(x)` is a contraction of `R^2` with constant `k`. By Banach it has one
fixed point `x`, and `F(x) = y`. So `F` is a bijection of `R^2`. The inverse is
Lipschitz: `|x1 - x2| <= |y1 - y2| + k |x1 - x2|`, so
`|x1 - x2| <= |y1 - y2|/(1 - k)`. Uniqueness is the program's
`a_contraction_has_at_most_one_fixed_point`; existence is the `sorry`
`the_extended_base_map_is_a_bijection_of_the_lift`. Since `b` is periodic,
`F(x + (1,0)) = F(x) + (1,0)`, and the same holds for `F^-1` (apply `F^-1` to
both sides). So `F` and `F^-1` descend to `Z`. This is h41 Lemma B and h43
5(i). It does not need a band, a degree count, or any curve.

**Step 2. Two sides.** `C` is the graph of a continuous `c` (R2). Put
`U+ = {T > c(lambda)}`, `U- = {T < c(lambda)}`. They are open, connected,
disjoint, and `Z \ C = U+ u U-` (graph-separation leaf (a), (b); program
`sorry` `the_graph_of_a_continuous_function_cuts_the_cylinder_in_two`).

**Step 3. `f(U+) subset U+`.** `U+` is connected and `f` is continuous, so
`f(U+)` is connected (T2). It misses `C`: if `f(x)` is in `C = f(C)`, then
`f(x) = f(z)` with `z` in `C`, and injectivity gives `x = z` in `C`. So `f(U+)`
lies in `U+` or in `U-` (T3). Take `x` with `T(x) > max c + B`; it is in `U+`,
and `T(f x) >= T(x) - B > max c >= c(lambda(f x))`, so `f(x)` is in `U+`
(program `a_point_high_enough_is_mapped_above_the_circle`). Hence
`f(U+) subset U+`. The same with the low end gives `f(U-) subset U-`
(`a_point_low_enough_is_mapped_below_the_circle`).

**Step 4. The contradiction.** The graph orbit is `g_l = f^(l - m)(g_m)`, which
exists for all `l` by step 1, and `g_(l+1) = f(g_l)` for every `l`. If `g_0` is
in `U+`, then `g_n = f^n(g_0)` is in `U+` by step 3 and induction. h5 step 3 and
h44 section 5 put `g_0` in `U+` and `g_n` in `U-` (or the reverse, which uses
`f(U-) subset U-`). Contradiction. Only the forward map is used in step 4.

**What this uses.** Banach, T1 to T3, IVT (inside R2), and arithmetic. Not S,
not the band, not the location of the orbit, not surjectivity onto a band.

**Why the round 2 leaves did more.** r2-g3-graph-map-embeds-band starts from the
true return `Phi` on `M` over the band and asks whether *that* map extends. It
does, by J1 to J4, but the question is not needed: the graph transform of h41 is
done for the extended system on the whole cylinder (its A1), and its base map is
global from the start. On the band it is the true map (R1), which is all that
Z1 (h5-two-sided-zero-threshold-decay, (H3)) compares: (H3) evaluates `f` only
at actual nodes, which lie in the band. The graph orbit `g_l` may leave the band.
That is harmless now, because steps 1 to 4 hold on all of `Z`.

## 4. Lemma G: `mu = 0` from the flux, on graphs only

**Herman 11.3 (R5, statement only).** For `F(theta, r) = (theta + alpha + r,
r + phi(theta, r))` on `A_delta` with `||phi||_{C^4} <= c gamma^2` (seminorm,
orders 1 to 4) there is a pair `(mu, psi)`, `psi` in `W^{3,2}(T)`, with
`F(theta, psi(theta)) = (f(theta), psi(f(theta)) + mu)`, `f = Id + psi + alpha`,
and `|mu| <= ||phi||_{C^0}`. No intersection property and no area form are
assumed. The pair is `c = 5`, `C2 = 0.154` (second-source leaf), so at
`Gamma = 1/4` the threshold is `5/16` (program
`the_threshold_without_the_intersection_property`) in place of `29/80`. The
graph lies in `|r| < 1/400` by h43's bound `C2 c Gamma/(6 sqrt 210)` with
`sqrt 210 > 14` (program `the_translated_graph_is_far_inside_the_strip`).

**Lemma G.** Let `alpha = P dtheta + Q dr` be C^1 on `T x (-1, 1)` with
`d alpha = a dtheta ^ dr`, `a` continuous, and `a >= m > 0` everywhere (or
`a <= -m < 0` everywhere). Let `psi` be C^1 and 1-periodic. Let `mu` be real with
`|psi + s| < 1` for all `s` between `0` and `mu`. Put

    I(s) = int_0^1 [ P(theta, psi + s) + Q(theta, psi + s) psi'(theta) ] dtheta,

the integral of `alpha` over the graph of `psi + s`. Then

    I(mu) - I(0) = - int_0^mu ( int_0^1 a(theta, psi(theta) + s) dtheta ) ds,

and so `I(mu) != I(0)` when `mu != 0`.

*Proof.* The integrand of `I` is C^1 in `s`, with continuous derivative on the
compact set `[0,1] x [s0, s1]`, so `I` is C^1 and we may differentiate under the
integral:

    I'(s) = int_0^1 [ d_r P + d_r Q psi' ] dtheta.

Pointwise, `d_r P + d_r Q psi' = (d_r P - d_theta Q) + (d_theta Q + d_r Q psi')`
(program `the_pointwise_identity_behind_the_graph_flux_formula`). The first
bracket is `-a`, since `d alpha = (d_theta Q - d_r P) dtheta ^ dr`. The second is
`d/dtheta [Q(theta, psi(theta) + s)]`, a derivative of a 1-periodic C^1
function, so its integral over a period is zero. Hence
`I'(s) = - int_0^1 a(theta, psi + s) dtheta`, and the fundamental theorem of
calculus gives the display. With `A(s) >= m` the right side is `<= -m mu < 0`
for `mu > 0` and `>= m |mu| > 0` for `mu < 0`; with `a <= -m` the signs swap
(programs `a_positive_density_..._up`, `..._down`,
`a_negative_density_gives_the_same_conclusion`). QED

**Corollary (`mu = 0`).** Apply Lemma G in the chart `(theta, r) = (lambda, r)`
of h43 to `alpha` restricted to `M` (R3, R4), with `psi` from 11.3 (C^2, as
`W^{3,2}` in one variable). Let `gamma(theta) = (theta, psi(theta))`.

1. The loop `F o gamma` is `theta -> (f(theta), psi(f(theta)) + mu)`. Its lift
   has `f(theta + 1) = f(theta) + 1` since `psi` is periodic. For a 1-periodic
   continuous `g` with primitive `G`,
   `int_0^1 g(f(theta)) f'(theta) dtheta = G(f(0) + 1) - G(f(0)) = int_0^1 g`.
   So `int over F o gamma of alpha = I(mu)`. Monotonicity of `f` is not used.
2. By exactness (R3), `int over F o gamma of alpha = int over gamma of alpha = I(0)`.
3. So `I(mu) = I(0)` and Lemma G gives `mu = 0`.

The margins: `|psi| < 1/400` and `|mu| <= ||phi||_{C^0} <= 1/2` (h43 Fix 1), so
every graph `psi + s` lies in `|r| < 1` where R3 and R4 are stated (program
`the_shifted_graphs_stay_in_the_chart`).

Then `F(C) = C` for `C` the graph of `psi`: `f` is onto the circle (IVT on the
lift, since `f(theta + 1) = f(theta) + 1`), so `F(C)` is the whole graph of
`psi + 0`. This is h43 section 4, now without the intersection property.

**What this removes.** Herman's intersection property was the only reason any
non-graph curve entered H. With Lemma G the curves are two graphs. There is no
smoothing, no region between curves, no Stokes on a region, and no Jordan
theorem. The sign dispute about the density (ROUND2, G4: h43 sections 4 and 7
against the density leaf) does not matter either: Lemma G uses only that `a` has
one sign.

**What it costs.** The pair `(5, 0.154)` in place of `(5.8, 0.081)`, and so the
threshold `5/16` in place of `29/80`. h43 needs only some absolute threshold, and
the `C^4` norm of `phi` tends to zero (N1), so the cost is a smaller `p0`. Both
pairs rest on the same unread proof (join P of the second-source leaf); the pair
`(5, 0.154)` also rests on that leaf's reading of the formulas (join R).

**Is this a weakened claim?** No. The conclusion (an invariant essential graph in
`|r| < 1/400`) is the same. The hypothesis "intersection property for every
simple essential curve" is replaced by "exactness on graph loops", which h43
step 4 already used to prove the intersection property. So the inputs shrink.

## 5. Corrections to the first pass of this audit

- Its row 15 said h43 5(i) (Banach) is "not needed for the barrier". That was
  wrong in effect: it is the cheapest route, and it makes the first pass's
  "new gap" vanish.
- Its gap "the graph orbit is not in `B = [2,5]`" and its P1 and P2 (a wider band
  `[3/2, 11/2]`, a shadow induction with local Banach) are **true statements about
  the local route** and are **not needed on the global route**. They stay valid
  as a fallback (section 6). The margins for the wider band are no longer in the
  program, as nothing on the path uses them.
- Its P4 to P7 (Lemma A, region between, smoothing, JCT-P) are **off path** once
  section 4 is used.

## 6. What could break this, and the fallback

- **R1 over the whole range of `d`.** Banach needs `Lip b < 1` on the whole
  extended cylinder. In the chart `T = t/p^12` the twist part of `Db` is
  `|d_T R| <= C_R p^9` (h44 R), where `C_R` depends on `d`. It is small for `d`
  bounded below by a power of `p`, but not obviously for `d` down to
  `exp(-a/p^3)`. The `ell` chart of G2 (`T = t/ell`, `ell = c p^12 d^(5/2)`)
  makes this twist free of `d`. That is G2's item, already ranked first and
  second in ROUND2 for H. It is analysis, not topology. Note that h41 needs the
  **same** bound (`e <= 1/100` in Lemma B) to build `M` at all. So wherever `M`
  exists by h41, step 1 of section 3 holds with no extra hypothesis.
- **Fallback.** If one ever has the graph map only on a band, the local route of
  r3-k8-topology-local-barrier works, but then (a) the graph orbit must be shown
  to stay in a band on which the barrier hypotheses hold (a band wider than
  `[2,5]`, since the shadow is within `delta` of nodes in `(2,5)`), and (b) the
  backward graph orbit needs a local inverse (a local Banach step). Neither is
  written. This is why the global route is preferred.
- **R3** (exactness on graph loops) is the real join of G4. Lemma G does not
  weaken or strengthen it; it uses it for one loop, the graph of `psi`.
- **Herman 11.3** itself (R5) stays a `sorry`.

## 7. The required statements, each one a leaf

| Id | Statement | Kind | Status |
|---|---|---|---|
| Q1 | `f = id + b` on the lift, `b` periodic, bounded, `Lip b < 1` on the whole extended cylinder; `f = G` on the band (R1) | analysis (G2, G3) | join; d-range open (section 6) |
| Q2 | Banach: `f` is a homeomorphism of `Z` with bounded displacement | textbook | `sorry` (existence); uniqueness and the end step checked |
| Q3 | `C` is the graph of a continuous `c(lambda)` (R2) | IVT and monotonicity | r2-g3-circle-location-and-graph-form; for h43's chart the same argument |
| Q4 | Graph separation (T1 to T3) | elementary | proved by hand in r3-k8-topology-graph-separation |
| Q5 | Global barrier (section 3) | elementary | proved here from Q1 to Q4 |
| Q6 | Herman 11.3, translated graph, pair `(5, 0.154)` | quoted | `sorry`; statement read by the second-source leaf |
| Q7 | Lemma G and its corollary `mu = 0` | calculus | proved by hand here; three calculus facts are `sorry` |
| Q8 | Exactness on graph loops (R3); density of one sign (R4) | dynamical | joins, as before |

Topological statements on the path: Q4 and the IVT. Nothing else.

## 8. Sorries and checks

`uv run totum three_bodies/leaves/r3-k8-topology-audit-global-extension.totum.py`
prints the two summary lines and reports "not finished (15 theorems; resting 5 on
sorry, 8 on assumptions)". `--sorries` lists five:

1. `the_extended_base_map_is_a_bijection_of_the_lift`: Banach existence (Q2).
2. `the_graph_of_a_continuous_function_cuts_the_cylinder_in_two`: Q4, proved by
   hand in the graph-separation leaf.
3. `the_graph_flux_formula`: Lemma G's calculus (proved by hand in section 4).
4. `the_image_loop_has_the_same_integral_as_the_shifted_graph`: the substitution
   rule (proved by hand in section 4, item 1).
5. `herman_translated_graph_theorem`: Q6.

I did not run `--sorries` on `general_theorem.totum.py`, the test suite, or ruff.
No file that `general_theorem.totum.py` uses is touched. No float run is used.

## 9. Edits that follow, to be made elsewhere (not made here)

- h5 Z4 and F3: `G~` is h41's base map `f` (Q1, Q2). Step 4: use section 3.
- h44 C1: "graph", taken from h43; section 5 `sorry`: section 3 here.
- h43 (e): replace items 1 to 6 by Herman 11.3 and Lemma G; (d): pair
  `(5, 0.154)`, threshold `5/16`.
- r3-k8-topology-local-barrier J4: mark the leaf as the fallback route; its J4
  must read "the graph orbit, in a wider band".
- ROUND2 G3 and G4 "what remains": the topology items (G3 item 4, G4 item 4,
  H item 9) reduce to Q4 and the IVT.
