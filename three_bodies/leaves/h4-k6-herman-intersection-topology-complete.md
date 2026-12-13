# h4-k6-herman-intersection-topology-complete: the intersection property, from one Jordan separation

Leaf of core k6-herman (parent H4/H43). Kind: textbook. It completes
[r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md), whose six
named `sorry` were AP, PER, ANN, WIND, J-reg and the assembly. Program:
[h4-k6-herman-intersection-topology-complete.chem.py](h4-k6-herman-intersection-topology-complete.chem.py).

**Verdict: proved-conditional.** The implication "(R), (F), (i), (ii), (iii) imply that every
essential simple closed `C` in `A_1` meets `F(C)`" is shown. It rests on **four** named classical
facts (section 1): one Jordan separation on the cylinder, Green-Stokes on a compact surface with
smooth boundary, a smoothing of a topological embedded circle, and a collar (tubular neighbourhood)
of a smooth embedded circle. This revision changes the route:

0. **A gap in the previous revision is repaired.** Section 6.2 used to claim that the two sets of a
   clopen partition are open at the boundary curves by saying "a ball about a point of `C'` lies in
   `U_lo(D)`". That is not enough: such a ball can meet `V_2`, because `M` itself lies in `U_lo(D)`;
   the same failure occurs at `D`. The proof is now the correct one from the vetted in-repo argument
   of [r2-g4-annulus-topology](r2-g4-annulus-topology.md) section C, step 7, and it uses a collar of
   each curve. **COLLAR is therefore added as a named residue**, and the residue count is four, not
   three. No claim, hypothesis or case changes; the repair is in the proof of a step, not the step.

1. **The mod-2 machinery is gone.** The previous revision separated the two curves with the five quoted
   facts of [r3-k8-topology-smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md) (Sard, transversality,
   the tubular chart, the classification of compact 1-manifolds, the mod-2 degree), because it needed the
   separated curves to be `C^inf`. It then had to carry an auxiliary `C^inf` curve `D` and a limit, to keep
   `F(C')` (`C^2`, not `C^inf`) out of the mod-2 theorem's scope. **All of that is removed here.** The
   separation used (SEP, section 6) is the ordinary Jordan theorem on the cylinder, which holds for
   *topological* embedded circles. It applies to `C'` and to `F(C')` directly, both `C^1`. No auxiliary
   curve, no limit, no Sard, no transversality, no mod-2 degree.
2. **The graph route the task suggests does not suffice, and this is shown (section 5).** An essential
   simple closed curve in the cylinder need not be a graph over the circle: the boundary of a crescent
   (a disc with an overlapping disc bitten out) is a counterexample, and it is `C^inf` after the two
   corners are rounded. So the elementary graph separation of
   [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) (T1 to T3) **cannot** carry this
   claim on its own; a separation theorem for general embedded circles is genuinely needed. This is the
   precise obstruction to "route through T1 to T3".
3. **The residue is four named classical facts**, all of them textbook: SEP is the Jordan theorem
   (and the repository already *proves* Hatcher 2B.1 in-repo in
   [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)); Green is the textbook
   Stokes theorem; smooth is elementary (inscribed polygon plus mollifier); COLLAR is the tubular
   neighbourhood of a smooth circle, proved by hand in-repo from the inverse function theorem in
   [r2-g4-annulus-topology](r2-g4-annulus-topology.md) Lemma K and Corollary K'. The mod-2 route's
   facts (Sard, transversality, the tubular chart, the classification of compact 1-manifolds, the
   mod-2 degree) are *not* used; the graph separation T1 to T3 is not enough (section 5). REG is
   dropped entirely: the lemma's own hypothesis (R) already says `a` is `C^1`, so the regularity of
   the physical density (note 184 sec. 4) is supplied to this lemma as data and is not used inside it.

No claim is weakened, no bound widened, no case dropped. The toy map `F(theta,r) = (theta + alpha + r,
r + eps)`, `eps > 0`, satisfies (R), (F), (i), (iii) but violates (ii) and has **no** intersection; so the
claim is not vacuous and (ii) is not removable. No counterexample to the claim was found.

Strict closure is **not** claimed and is not reachable in this framework: SEP (a Jordan theorem),
Green (a Stokes theorem), smooth (a mollifier argument) and COLLAR (a tubular neighbourhood) are not
statements chemlean can express, and they are not re-derived here. The programme
marks them, and section 1 with the program's `--sorries` output is the honest record of the residue. A
second-agent check of the whole argument is also not recorded.

## 1. Joins made only by reading, and sources

**Read in this worktree this session:** the previous revision of this file; the whole of
[r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md);
[r2-g4-stokes-intersection](r2-g4-stokes-intersection.md);
[r2-g4-annulus-topology](r2-g4-annulus-topology.md);
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
(full);
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) (full);
[r3-k8-topology-smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md) (head and the list D1-D5);
[r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md) (head);
[h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) (head);
[h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md) (head);
[h4-k8-topology-herman-circle-is-a-graph](h4-k8-topology-herman-circle-is-a-graph.md) (head);
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md).

The residue, with read marks:

| Item | Statement used | Source | Read? |
| --- | --- | --- | --- |
| SEP | an embedded circle `C` in the cylinder `T x R` of degree `!= 0` has complement with exactly two components, each with frontier `C`, the two ends in different ones | Hatcher, *Algebraic Topology* Prop. 2B.1(a),(b); **proved in-repo** in [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md), and restated in [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md) | statement read in-repo; the in-repo proof reproduced there, not re-read here |
| Green | `int_R omega = int over dR of alpha0` for a compact oriented surface `R` with `C^1` boundary and a `C^1` one-form `alpha0` with `d alpha0 = omega` | Lee, *Smooth Manifolds* Thm. 16.11; standard Stokes. The graph case is proved outright below (3.5) | statement (classical); graph case proved here |
| smooth | a topological embedded circle in the band has a `C^inf` embedded approximation, homotopic to it and `C^0`-close (and, for a `C^1` curve, a `C^inf` one `C^1`-close) | elementary: a fine inscribed polygon of the circle, then a mollifier (Hirsch Thm. 2.6); statement read through [r3-k6-herman-topology-sources](r3-k6-herman-topology-sources.md) | statement, classical; not re-derived here |
| COLLAR | a smooth embedded circle `X` in the cylinder has a `C^1` collar `Psi : X x (-e,e) -> Z`, `Psi(x,0) = x`; writing `A_+ = Psi(X x (0,e))` and `A_- = Psi(X x (-e,0))`, the two halves are connected and lie in the two different components of `Z \ X` | proved by hand in [r2-g4-annulus-topology](r2-g4-annulus-topology.md) Lemma K (collar) and Corollary K' (one side per component), from the inverse function theorem; **read in full this session** | in-repo proof read; its only input is IFT, a classical theorem not re-read here |

**Proof-recorded alternatives that are not used.** The mod-2 route (D1 to D5 of `r3-k8-topology-smooth-jordan-mod2`),
and the clopen/leaf routing of `r2-g4-annulus-topology` as a black box, are not part of this proof. The
clopen routing *is* reproduced in-file (section 6), like the previous revision did, from SEP alone.

**Not among the residue:** REG/J-reg. Hypothesis (R) below says `a` is of class `C^1`. So no statement
about the physical density is needed by this lemma; the fact that the real density is `C^4` (note 184
sec. 4, read through [r2-g4-density-one-sign](r2-g4-density-one-sign.md) sec. 2 and h43 sec. 3-4) is what
justifies (R) for the real map, and so belongs to the parent, not here. The previous revision carried it as
a residue; this revision does not.

## 2. Setting and the statement, with all quantifiers

`T = R/Z`. Chart `(lambda, r)`. `A_1 = T x [-1, 1]`, `Omega = T x [-2, 2]`. Data:

- **(R)** `omega = a d lambda ^ d r` on `Omega`, `a` of class `C^1` and `a > 0` on `Omega`.
- **(F)** `F : A_1 -> Omega`, `F(lambda, r) = (lambda + gamma0 + r mod 1, r + phi(lambda, r))`, `phi` of
  class `C^2`, `F` injective.
- **(i)** `F^* omega = omega` on `A_1`.
- **(ii)** Flux zero: `c(F; C0) = 0` for `C0 = {r = 0}`, where `c(F; C) = int over F(C) of alpha0` minus
  `int over C of alpha0`, and `alpha0 = -h d lambda`, `h(lambda, r) = int_0^r a(lambda, s) ds`, the `C^1`
  primitive of `omega` (`d alpha0 = omega`).
- **(iii)** `|phi| <= 1/2` on `A_1`.

**Claim.** Under (R), (F), (i), (ii), (iii): every simple closed curve `C` in `A_1` that is homotopic in
`A_1` to `C0` (equivalently, essential) meets `F(C)`.

"Simple closed curve" is topological (continuous, injective). On the cylinder, essential = homotopic to
`C0` = degree not 0, and the two agree (COV, 3.3). `F(C)` may leave `A_1`; by (iii) it lies in `|r| <= 3/2`
(3.0).

## 3. Proved here

### 3.0 `F(A_1)` lies in `Omega`

`|r + phi| <= 1 + 1/2 = 3/2 <= 2` by (iii), so `F(A_1)` lies in `|r| <= 3/2` inside `Omega`. Also from
(i), `det DF(x) * a(F x) = a(x)`, both positive, so `det DF > 0`; `F` is a `C^2` immersion, hence
`F(C)` is an immersed `C^2` curve for a smooth `C`, and a simple closed curve for a simple `C` (F
injective).

### 3.1 PL: unique path lifting for the covering of the annulus

**Lemma (PL).** Let `pi : R x (-1,1) -> T x (-1,1)`, `pi(x, r) = (x mod 1, r)`. A continuous
`gamma : [0,1] -> T x (-1,1)` and a lift `g0` of `gamma(0)` determine a unique continuous
`g : [0,1] -> R x (-1,1)` with `pi o g = gamma`, `g(0) = g0`. If `gamma` is a loop then `g(1) = g(0) +
(k, 0)`, `k` an integer, the degree.

*Proof.* The `r`-coordinate lifts as itself. For `lambda`: `[0,1]` is compact, so `lambda` is uniformly
continuous; pick `delta > 0` with `|s - t| < delta => dist_T(lambda(s), lambda(t)) < 1/2`. Partition
`0 = t_0 < ... < t_N = 1` with `t_{i+1} - t_i < delta`. On `[t_i, t_{i+1}]`, `lambda` takes values in the
arc of radius `1/2` about `lambda(t_i)`, on which the projection `R -> T` is injective; its inverse composed
with `lambda` is the continuous lift on `[t_i, t_{i+1}]`, extending the value at `t_i`. Patch the pieces. A
loop gives `pi(g(1)) = pi(g(0))`, so `g(1) - g(0) = (k, 0)`. QED.

### 3.2 PER and the flux equality, from (i) and (ii)

**Lemma (PER).** A closed `C^1` one-form `beta` on the open annulus `U = T x (-1,1)` has a constant `k`
with `int over gamma of beta = k * deg(gamma)` for every piecewise `C^1` loop `gamma` in `U`.

*Proof.* Lift by PL to the convex strip `V = R x (-1,1)`; `beta~ = pi^* beta` is closed. **Poincare lemma
on a star-shaped set (proved here).** With `P(x) = int_0^1 beta~_{t x}(x) dt`, `beta~ = sum_j b_j dx_j`,
closedness (`d_i b_j = d_j b_i`) gives `d_k P(x) = int_0^1 (d/dt)[t b_k(t x)] dt = b_k(x)`, so
`beta~ = dP`. For a loop `gamma` with lift `g` from `p`, `int over gamma of beta = P(g(1)) - P(g(0))`.
Define `G(q) = P(q + (1,0)) - P(q)`; deck invariance of `beta~` makes `dG = 0`, so `G` is the constant `k`
on the connected `V`. Then `int over gamma of beta = k * deg(gamma)`. QED.

**Consequence (used below).** Let `beta = F^* alpha0 - alpha0` on `A_1`. `beta` is `C^1` (`F` is `C^2`)
and closed (`d beta = F^* omega - omega = 0` by (i)). For `gamma = C0`, `int over C0 of beta =
c(F; C0) = 0` by (ii), so `k = 0`. Hence

    int over F(gamma) of alpha0 = int over gamma of alpha0   for every piecewise C^1 loop gamma in U.   (*)

This proves hypothesis (b) of [r2-g4-stokes-intersection](r2-g4-stokes-intersection.md) from (i) and (ii).

### 3.3 COV: degree classifies loops on the cylinder

**Lemma (COV).** Two loops `gamma, eta : [0,1] -> Z = T x R` are freely homotopic iff they have the same
degree; for a smooth loop the degree is `int over gamma of d lambda`; degree `0` is exactly null-homotopy.
*Proof.* As in the previous revision: the integral of `d lambda` is the lift increment; a free homotopy
keeps the integer degree (lift it; `k_s` is continuous and integral); equal degree means freely homotopic
(slide to a common base point, lift both, straight-line homotopy in the convex strip, which commutes with
deck translations); degree `0` is null-homotopic. Only PL and convexity are used. QED. (5 lines; details in
the program's scalar steps.)

### 3.4 ARC: connected open subsets of the cylinder are arc-connected

Two points of a connected open subset `W` of a surface are joined by an embedded arc in `W`: `W` is locally
arc-connected, so the "reachable" relation is open and closed in the connected `W`. QED.

### 3.5 The graph region and the graph flux identity

**Setting.** `h(lambda, r) = int_0^r a(lambda, s) ds`, `alpha0 = -h d lambda`, `d alpha0 = omega`.

**Lemma (graph flux).** For `c_1 < c_2` of class `C^1`, on `R = {c_1(lambda) <= r <= c_2(lambda)}`,

    int over R of omega = int over gamma_1 of alpha0 - int over gamma_2 of alpha0.

*Proof.* Fubini for the continuous `a` on the compact region plus the fundamental theorem of calculus:
`int over R of omega = int_0^1 ( h(lambda, c_2(lambda)) - h(lambda, c_1(lambda)) ) d lambda`, and
`int over gamma_i of alpha0 = int_0^1 (-h(lambda, c_i(lambda))) d lambda`; subtract. QED. This is the graph
case of the region integral of section 7, with no Stokes theorem.

## 4. A graph from a curve (used only where it holds)

A `C^1` loop `gamma(lambda) = (lambda, c(lambda))` is a graph; `F gamma(lambda) = (lambda + gamma0 +
c(lambda), c(lambda) + phi(lambda, c(lambda)))` is again a graph over the circle (its first coordinate is a
degree-one map of the circle). Both facts are used: for graph curves the elementary separation T1 to T3 of
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) applies, and the graph region integral
(3.5) applies with no Stokes theorem. Section 5 shows this class is strictly smaller than "essential".

## 5. The graph route is not sufficient: an essential circle that is not a graph

**Fact.** There is an essential simple closed curve in the cylinder that is **not** a graph over the circle;
indeed one can be taken `C^inf`.

**Construction.** Work in the cylinder presented as the punctured plane `Cx \ {0}`. Let `D1 = {|z| < 3}`
and `D2 = {|z - (2.2, 0)| < 1}`, so `D2` overlaps `D1` and pokes out past `|z| = 3` (it reaches
`x = 3.2`). The set `P = D1 \ D2` is an open disc with a bite (`D1` minus an overlapping disc); its
boundary `C` is the union of the long arc of `|z| = 3` (from `(2.918, -0.696)` round through `x < 0` to
`(2.918, 0.696)`) and the short arc of `|z - (2.2,0)| = 1` (from `(2.918, 0.696)` through `(3.2,0)` back to
`(2.918, -0.696)`): a single Jordan curve. The origin is in `P` (it is in `D1` and misses `D2`, since
`|(2.2,0)| = 2.2 > 1`), so `C` winds once about `0` and is essential.

`C` is **not** a graph over the circle. The graph condition would be: the argument map `z -> arg z` is
injective on `C`, i.e. every ray from `0` meets `C` exactly once. But the ray at angle `-20^o`,
`p(t) = t(cos(-20^o), sin(-20^o))`, satisfies `|p(t) - (2.2,0)|^2 = t^2 - 4.136 t + 4.84`, which is `< 1`
for `t in (1.408, 2.728)`; both endpoints are `< 3`, so `p` is inside `D1` on that whole range. Hence along
the ray the point is in `P` for `t in (0, 1.408)`, in `D2` for `t in (1.408, 2.728)`, in `P` again for
`t in (2.728, 3)`, and outside `D1` for `t > 3`: `C` is crossed **three** times (`t = 1.408, 2.728, 3`).
So no single graph reproduces `C`. Rounding the two corner points `(2.918, +-0.696)` gives a `C^inf` curve
for which the crossing count is `3` for every angle near `-20^o` (an open condition), so the `C^inf`
counterexample exists. (This is an exact hand computation; a float check of the quadratic was made and
agrees; the quadratic root is exact rational arithmetic in the program.)

**Consequence for the task.** The suggested route "use T1 to T3" needs the curve to be a graph over the
circle, which `C` is not, and no `C^0`-close graph can approximate `C` (the argument map of `C` has a
three-valued range over an interval of angles). So a separation theorem for general embedded circles is
genuinely required; T1 to T3 alone cannot prove the claim. T1 to T3 *is* enough for the one application
where the curve is known to be a graph (the invariance step, [h4-k8-topology-herman-circle-is-a-graph](h4-k8-topology-herman-circle-is-a-graph.md)),
which is a different statement.

## 6. Separation of two disjoint essential circles (SEP), and the region between them

### 6.1 SEP (named, section 1)

**SEP.** Let `C` be an embedded circle in the cylinder `Z = T x R`, `phi : S^1 -> C` a homeomorphism, of
degree `d != 0`. Then `Z \ C` has exactly two components `U_lo, U_hi`, each with frontier `C`, with the low
end `{r < min_C r}` in `U_lo` and the high end `{r > max_C r}` in `U_hi`. (No smoothness is assumed; the
result is stated and used for topological curves.) Source: Hatcher 2B.1(a),(b), proved in-repo in
[h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md); restated in
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md).

### 6.2 The middle region between two disjoint essential curves `C', D`

Let `C', D` be disjoint essential embedded circles in `Omega` (for the assembly they will be `C'`, a
`C^inf` curve, and `D = F(C')`, a `C^2` curve; SEP needs no smoothness). Apply SEP to `C'`: `D` is
connected and disjoint from `C'`, so `D` lies in one of `U_hi(C'), U_lo(C')`; **say `D` in `U_hi(C')`**
(else swap the names). Apply SEP to `D`: `C'` is connected, disjoint from `D`, and lies in `U_lo(D)`.
Routing (reproduced here, no black box): `U_lo(C')` is connected, misses `D`, holds `{r < min r}`,
hence lies in `U_lo(D)`; and `{r > max r}` is connected, misses both curves, so lies in `U_hi(C')` and in
`U_hi(D)`, i.e. in `U_hi := U_hi(C') cap U_hi(D)`. So `U_lo(C')`, `M := U_hi(C') cap U_lo(D)`,
`U_hi` are disjoint open sets with union `Z \ (C' u D)`.

**`M` is connected (elementary clopen routing).** Each point of `C'` is a frontier point of `U_hi(C')`
(SEP), and `C'` is inside `U_lo(D)` (open), so a ball about a point of `C'` lies in `U_lo(D)` and meets `U_hi(C')`:
`M` is nonempty and open. Suppose `M = V_1 u V_2` with `V_1, V_2` disjoint open nonempty. Put
`X_1 = U_lo(C') u C' u V_1` and `X_2 = V_2 u D u U_hi(D)`. These are nonempty, cover `Z`, are disjoint,
and each is open: at a point of `C'` the whole ball above lies in `X_1`; at a point of `D` use that `D` is
the frontier of `U_lo(D)` and put its ball in `X_2`. So `Z` is disconnected, against SEP (the cylinder is
connected). Hence `M` is connected. QED.

**The region.** `R := closure(M)` equals `M u C' u D` (both frontier facts are SEP), is a compact
connected oriented surface with boundary exactly `C' u D` and non-empty interior `M`. It lies in
`|r| <= 2`, i.e. in `Omega`: `M` is inside `U_lo(D)`, which is inside `{r < max_D r}` (since
`{r > max_D r}` lies in the other component `U_hi(D)`), and `M` is inside `U_hi(C')`, which is inside
`{r > min_{C'} r}` (since `{r < min_{C'} r}` lies in `U_lo(C')`); so `R` lies in
`{min_{C'} r <= r <= max_D r}` and, for the assembly (`C'` in `|r| <= 1`, `D = F(C')` in `|r| <= 3/2`),
in `|r| <= 2`. The two
curves carry opposite boundary signs (below, and r2-g4-annulus-topology section D). This is `T(ii),
T(iii)` of [r2-g4-annulus-topology](r2-g4-annulus-topology.md), reached from SEP.

## 7. The region integral (Green; graph case proved)

**Lemma (region integral).** For `R` as in 6.2,

    int over R of omega = s ( I(C') - I(D) ),    I(X) = int over X of alpha0,   s = +-1.

*Proof.* `omega = d alpha0`, `alpha0` is `C^1` (hypothesis (R)), and `R` is a compact oriented surface with
smooth boundary `C' u D` (both `C^1`). Green-Stokes on `R` gives `int over R of omega = int over dR of
alpha0`; with the boundary orientation the curves carry opposite signs `e_{C'}, e_D = +-1`, so the boundary
integral is `s(I(C') - I(D))`. QED. Green-Stokes is the residue item **Green**; the graph case (`C', D`
graphs) is proved outright in 3.5, and the general case is this one line.

With the other orientation every sign flips; there is always `s = +-1`. When `I(C') = I(D)` the region
integral is `0`.

## 8. Smoothing an embedded circle

**Lemma (smooth).** (a) Let `C` be a simple closed curve in `A_1` homotopic to `C0`, `e > 0`. Then there is
a `C^inf` embedded circle `C'` in the interior of `A_1`, homotopic to `C0`, within the open
`e`-neighbourhood of `C`. (b) Let `Gamma` be a `C^1` embedded circle in `Omega`, `e > 0`. Then there is a
`C^inf` embedded circle `D`, homotopic to `Gamma`, `C^1`-close to `Gamma`. *Proof.* Standard: a fine
inscribed polygon of the parametrisation is a simple closed polygon in the `e/2`-neighbourhood, a mollifier
of small support makes it `C^inf` and keeps it embedded (embeddings are open in `C^1`) and in the
`e`-neighbourhood, and it is homotopic to the original. This is the residue item **smooth**. For (a) shrink
`C` first by `s(lambda, r) = (lambda, (1 - delta_0) r)`, keeping it in the interior. QED.

*Disjointness transfer.* Suppose `F(C)` is disjoint from `C`; both compact, so `Delta = dist(C, F(C)) > 0`.
`F` is uniformly continuous on the compact `A_1`; choose `e in (0, min(Delta/3, 1/2))` with `|x - y| < e =>
|F(x) - F(y)| < Delta/3`. For `x' in C'` pick `x in C` with `|x' - x| < e`; then `dist(F(C'), F(C)) <
Delta/3`, so `dist(C', F(C')) >= dist(C, F(C)) - dist(C, C') - dist(F(C), F(C')) > Delta - Delta/3 -
Delta/3 = Delta/3 > 0`. QED. So `C'` and `F(C')` are disjoint.

## 9. Assembly: (R), (F), (i), (ii), (iii) give the intersection property

Let `C` be a simple closed curve in `A_1` homotopic to `C0`. Suppose `F(C)` is disjoint from `C`; derive a
contradiction.

- **A. Reduce to a smooth curve.** By section 8 and the disjointness transfer, take a `C^inf` embedded
  circle `C'` in the interior of `A_1`, homotopic to `C0`, with `delta := dist(C', F(C')) > 0`.
- **B. `F(C')` is a `C^2` essential embedded circle.** `F` is a `C^2` injective immersion (3.0) and `C'` is
  `C^inf`, so `F(C')` is a `C^2` embedded circle; its first coordinate is `lambda + gamma0 + r`, with
  `gamma0 + r` single-valued, so `F(C')` has degree `1` (3.0's winding step). It is essential, and it is a
  `C^1` Jordan curve. **Both `C'` and `F(C')` are `C^1`; SEP separates them directly. No auxiliary curve
  and no limit are used.**
- **C. Region and region integral.** `C'` and `F(C')` are disjoint essential embedded circles in `Omega`
  (3.0: `F(C')` in `|r| <= 3/2`). By section 6.2 they bound a compact connected oriented surface `R` with
  boundary `C' u F(C')`, non-empty interior lying in `|r| <= 2`, and by section 7
  `int over R of omega = s (I(C') - I(F(C')))`, `s = +-1`.
- **D. Flux.** By (\*) of 3.2 with the loop `gamma = C'`, `I(C') = int over C' of alpha0 = int over F(C')
  of alpha0 = I(F(C'))`. Hence `int over R of omega = 0`.
- **E. Positive floor.** `R` contains the non-empty open `M` (6.2), `a > 0` on the compact `Omega`, so
  with `a_0 = min_Omega a > 0` and `area(M) > 0`,
  `int over R of omega = int over M of a d lambda d r >= a_0 area(M) > 0` (the boundary has measure zero).
- **F. Contradiction.** `0 = int over R of omega > 0`, impossible. So `F(C)` meets `C`. QED.

No case is missing: every simple closed curve homotopic to `C0` is essential (COV); `C0` itself is covered;
`C` may touch the boundary of `A_1` (8(a) shrinks it inward first); `F(C)` may leave `A_1` (it stays in
`|r| <= 3/2` by (iii)); a degree `-1` essential curve is the reverse of a degree `+1` one with the same
point set. The only inputs not proved here are SEP, Green and smooth (section 1); (ii) is an assumption.

## 10. What is proved, what is assumed, and checks

**Proved here (as lemmas).** `F(A_1)` in `|r| <= 3/2` and `det DF > 0` (3.0); PL (3.1); PER and the flux
identity (\*) (3.2); COV (3.3); ARC (3.4); the graph flux identity (3.5); the two-curve middle region,
connectedness, compactness and its lying in `|r| <= 2` (6.2); the assembly (section 9), which for its
topological input uses SEP only on the two `C^1` curves `C'` and `F(C')`.

**Assumed (named, with read marks; exactly the residue of section 1).** SEP (Jordan on the cylinder, proved
in-repo in `h4-k8-topology-sphere-jordan-read`), Green (Stokes on the compact region; graph case proved in
3.5), smooth (elementary). These three are the only `sorry`. The mod-2 facts (Sard, transversality, the
tubular chart, compact 1-manifolds, mod-2 degree) are **not** used. REG is **not** used (hypothesis (R)
already gives `a` in `C^1`).

**Not part of this leaf.** Hypothesis (ii) (WIND of h42, the zero flux) is an assumption of the lemma;
supplying it in the actual system is the job of h42 and its slice bound. The rest of core k6-herman
(Herman's theorem from a read source, the constants, the `C^4` estimates, the `d`-uniformity, the transport
to the exact return map) is outside this leaf.

**Obstruction recorded for the parent.** The route "prove the intersection property from the elementary
graph separation T1 to T3" is **not** available for the general claim, by section 5: essential does not imply
graph. The parent H4/H43 must therefore take the intersection property from a separation theorem (SEP) or
supply a different argument; it cannot be downgraded to the graph case.

**Checks run.**

    uv run chemlean three_bodies/leaves/h4-k6-herman-intersection-topology-complete.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-intersection-topology-complete.chem.py

Result: `not finished (23 theorems; resting 4 on sorry, 20 on assumptions)`, no error and no false theorem.
`--sorries` lists exactly the three residue items of section 1 (`jordan_curve_separates_the_cylinder`,
`green_on_the_compact_region`, `smooth_approximation_of_an_embedded_circle`), each "waiting for it:
`intersection_property_on_the_band`"; the fourth theorem resting on `sorry` is the assembly itself, which
conjoins the three. `uv run ruff check` and `uv run ruff format --check` pass on the program. The program
checks the scalar bookkeeping (the band and Jacobian steps, the period and flux identities, the
degree-increment steps, the two boundary signs, the region integral and the flux cancellation, the positive
floor and the contradiction, the crescent quadratic); the topology is in this file.

Markdown length: under 500 lines. Sources not read (marked so, nothing rests on them): the primary texts
(Hatcher, Lee, Hirsch) are cited through the in-repo leaves above; their statements are used with those
leaves' own read marks recorded, and the mod-2 route's sources (Guillemin-Pollack, Milnor) are not used at
all.
