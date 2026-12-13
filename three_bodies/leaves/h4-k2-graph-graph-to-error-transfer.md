# h4-k2-graph-graph-to-error-transfer. Does the graph error bound the chart error?

Lemma `h4-k2-graph-graph-to-error-transfer`, kind reduction. It serves core k2-graph of
[LEAF_B.md](../../LEAF_B.md) section H, on the H6 range `exp(-a/p^3) <= d <= d0`.
Program: [h4-k2-graph-graph-to-error-transfer.chem.py](h4-k2-graph-graph-to-error-transfer.chem.py).

**Verdict: refuted.** The assigned claim — the `C^5` graph error `h_inf` of the graph-transform
lemmas passes to the chart error `e = (e1, e2)` with `p`-power bounds, `||e||_C1 <= C p^(N-65)`
and `||e||_C5 <= C p^(N-65-k)`, uniformly in `d` — is **false as an implication from `h_inf`**.
It is not a near miss: the previous pass gave one witness, this pass proves a **no-go** (section
3), so no proof of the implication exists. The correct statement is the conditional transfer
`(T'')` of section 6, given the restoration estimate `(ERR)`. **Strict closure: no** (no
second-agent check; `(ERR)`, D2 and the graph transform are read joins).

## 0. What this pass adds over the previous one

1. **The counterexample is upgraded to a no-go (section 3).** The previous pass exhibited one
   shifted map. Here the whole affine family `F_c = F_0 + c` is shown to have the **same
   graph-transform data** — the same `D`, the same `r`, and the same value of every derivative of
   `F - id` (a constant cancels in every difference) — while `e` ranges over `R^2`. So `e` is not
   a function of the data the graph transform sees, and the implication fails for a *structural*
   reason, not through an unlucky example.
2. **The irreducible part of the obstruction is isolated (section 4).** The drift `e2` is the
   lambda-mean of the `j`-row, i.e. the signed flux; `(FLUX)` at the barrier circle makes the
   drift power-small. The part that survives `(AREA)` **and** `(FLUX)` is the `lambda`-row: the
   `lambda`-advance can differ from `omega_0` by a constant. The previous pass used a
   nonzero-flux drift witness beside the clean witness without separating them; here the split is
   made.
3. **The graph half is a consumer, not a supplier, of the exponential (section 5).** For the real
   map the graph hypothesis `A5` (`r(x,0) <= C p^N`) holds at *arbitrary* `N` precisely because
   the forcing is exponentially small (`D4`). Only with that arbitrary `N` is the graph's
   `h_inf`, and hence the frequency part of `e`, exponentially small. With `A5` at its
   existence level `N_av = M_gr + 7` the frequency part is only power-small, and a power cannot
   beat the floor twist. So the graph half does **not** feed `e` to Strategy 1 without consuming
   the exponential — this answers the strategy sentence "M exists with `d`-free bounds and feeds
   `e`".
4. **The transfer is sharpened to one exponential (section 6).** Given `(ERR)`, and using 3, the
   estimate is `||e||_C5 <= C p^-m d^-q exp(-c0/p^3)`, small on the floor iff `c0 > q a`, the
   chart's own rate.

## 1. The statement, made precise

Chart of the sibling leaves: `U = S^1 x I0`, `I0 = {|j - 7/2| <= 2/5}`, `j = t/d`, `x = (lambda,
T)` with `T = j/ell`, `ell = eps^12`, `eps = p d`, and `y` in `R^4` the normal displacement over
the scaled graph. The map is

    x+ = F(x,y),        y+ = D(T) y + r(x,y).                                            (1)

`M` is the exact return map, `M_NF` the normal-form map: `M_NF` has zero `j`-drift (zero
`T`-drift) and `lambda`-increment `omega_NF(j,z)`, and its invariant graph is `y = 0`, i.e.
`z = z_*(j)`. The graph transform of [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md)
(with the abstract iteration of [h41-graph-transform-gap](h41-graph-transform-gap.md), hypotheses
A1 to A6) gives the exact map a `C^5` invariant graph

    Gamma = {z = z_*(j) + P(j) ell h_inf},   ||h_inf||_{C^5(lambda,T)} <= rho_* = (4C/kappa) eps^(N_av-5).  (2)

The **model twist** is `omega_0(j) = omega_NF(j, z_*(j))` (fixed data D2). On `Gamma`,
parametrised by `(lambda,j)`, the exact restricted return is

    G(lambda,j) = (lambda + omega_0(j) + e1, j + e2),     e = (e1, e2).                    (3)

`h_inf` is a **normal displacement** (a vector in the `y` direction, scaled by `ell`). `e` is a
**discrepancy of the map** in the `(lambda,j)` plane. The assigned claim is

> **(T)** From `h_inf` alone, `||e||_C1 <= C p^(N-65)` and `||e||_C5 <= C p^(N-65-k)`, uniformly in
> `d` on `exp(-a/p^3) <= d <= d0`.

Section 3 refutes (T). Section 6 proves the corrected statement.

## 2. The decomposition of `e`, and what `h_inf` can see

On `Gamma` write `Delta = z - z_* = P ell h_inf`. Both maps are evaluated in the `(lambda,j)`
chart and `e` is their difference:

    e = M|_Gamma - M_NF|_{y=0}
      = [ M_NF|_Gamma - M_NF|_{y=0} ] + [ (M - M_NF)|_Gamma ].                             (4)

* **Frequency bracket.** `M_NF` evaluates its `lambda`-increment `omega_NF(j,z)` at the displaced
  graph point `z_* + Delta` instead of at `z_*`. This **is** controlled by `h_inf` (section 5).
  Its `j`-row is zero, because the normal form has no `j`-drift.
* **Restoration bracket.** `(M - M_NF)|_Gamma`, the map's own distance from the normal form on the
  graph. It is a function of the map, not of `h_inf` (sections 3 and 5). This is the input
  `(ERR)`.

The graph transform constrains the map's `x`-row only through the **derivatives** of `F - id`
(A2) and its **finiteness** (A1); the `x`-row's *values* are free. That is the exact gap.

## 3. The no-go: the graph is blind to a constant `x`-row shift

**Theorem (no-go).** Let `(D, r, F_0)` satisfy A1 to A6 with `r(x,0) = 0`. For `c in R^2` put
`F_c = F_0 + c`. Then

1. `(D, r, F_c)` satisfies A1 to A6 with the **same** constants `C, kappa, N_av`: the value of
   `F_c - id` at a point is the value of `F_0 - id` there plus `c`, so `c` cancels in every
   *difference*; in particular `D^k(F_c - id) = D^k(F_0 - id)` for `1 <= k <= 6` (A2 unchanged),
   and `sup |F_c - (lambda-shift)| = sup |F_0 - (lambda-shift)| + |c| < infinity` (A1 unchanged).
   `D`, `r` are literally the same (A3 to A5 unchanged).
2. The fixed graph is unchanged. With `r(.,0) = 0`, `n_s(0) = (D_s 0 + r_s(.,0)) o f_0^-1 = 0`
   and `n_u(0) = D_u^-1 (0 - r_u(.,0)) = 0` for every `F`, so `h = 0` is a fixed point of the
   graph map; uniqueness of the contraction (`h41` Lemma B) makes it *the* fixed graph:
   `h_inf = 0` **exactly**, for every `c`.
3. The chart error is the shift. The restricted return is `G_c = G_0 + c` in the `x`-coordinate;
   in `(lambda,j)`, `e1 = c_1` and `e2 = ell c_2`. So `||e||_C0 = max(|c_1|, ell |c_2|)`, which is
   as large as we like.

**The clean witness.** `r = 0`, the sibling's `D` (A3), and `F_0(lambda,T,y) = (lambda +
omega_0(j), T)`, `j = ell T` (the normal-form map itself). Then `h_inf = 0` and `G = (lambda +
omega_0(j) + c_1, j)`, so `e = (c_1, 0)`. Take `c_1 = 1/4`. Then `||e||_C0 = 1/4 > 1/420`, the
chart threshold of [h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md), while for
every fixed `N` and small `p`, `C p^(N-65) < 1/4`. So (T) fails: a map with an *exact* invariant
graph has an `O(1)` chart error.

**Why this is a no-go, not an example.** The family `F_c` has **identical graph-transform data**
for every `c` (part 1), yet `e` ranges over a `2`-parameter set that contains points of size `1/4`
(part 3). Hence `e` is not a function of the data, and **no** estimate proved from A1 to A6 and
`h_inf` can bound `||e||`. The obstruction is not a gap in one estimate; it is the absence of any
estimate. This is machine-checked only for its scalar content (the cancellation in part 1, the
fixed point in part 2, `e1 = c_1` and `1/4 > 1/420` in part 3); the derivative-invariance of A2
and the contraction uniqueness are the named `sorry`
`the_constant_shift_preserves_A1_to_A6` of the program.

## 4. The drift half is removed by `(FLUX)`; the lambda-row half is not

Split the two rows of `e`.

**The drift `e2` needs no re-centring.** `e2 = ell (T-row of F on Gamma - T)` is defined by the
map alone and does not mention `omega_0`; changing the model `omega_0 -> omega_0 + h(j)` shifts
`e1` by `-h` but leaves `e2` untouched. A constant `T`-shift `c_2` gives `e2 = ell c_2`, so a
bounded `e2 = E` needs `c_2 = E/ell = E eps^-12`, a fixed finite number for each `p`, with zero
derivatives (A2 holds). The drift witness `F = (lambda + omega_0, T + c_2)` therefore satisfies
A1 to A6 with `h_inf = 0` and `e2 = ell c_2`.

**`(FLUX)` removes the drift obstruction.** The lambda-mean of the drift is the signed flux:

    integral_0^{2 pi} e2(lambda, j) d lambda  =  integral ( j(G(lambda, j)) - j ) d lambda,

the signed area between the circle `{j}` and its image. Zero signed flux (the parent's `(FLUX)`,
"the return map is exact for the form `j dlambda`") says this mean is zero. If in addition
`sup |d_lambda e2| <= M`, then `e2`, being `2 pi`-periodic with zero mean, is at most `pi M`:
integrate from a zero of `e2`. By A2, `|d_lambda e2| = ell |d_lambda(F_2 - T)| <= C p^9`. So

> `(FLUX)` **+** A2 give `||e2||_{C^0} <= C p^9` **at the barrier circle**: a power bound.

So the drift witness is excluded by `(FLUX)`. But a power bound on `e2` is still **not** what the
chart needs: claim (c) of the shear chart needs `M_tw ||e||_C1 <= 1/4` with `M_tw ~ p^-3 d^(-3/2)
= p^-3 exp(3 a y/2)` on the floor, so `||e||_C1 <= p^3 exp(-3 a y/2)` — exponential, which no fixed
power meets. Hence even the drift half must be exponentially small, and `(FLUX)` alone does not
give that.

**The lambda-row half is robust.** The clean witness `G = (lambda + omega_0(j) + c_1, j)` has
`DG = [[1, omega_0'], [0,1]]`, `det DG = 1` (exactly area preserving), and its image of the circle
`j = j_0` is that circle, so its flux is `0`. It satisfies `(AREA)` and `(FLUX)` and still has
`e1 = 1/4`. So the part of the obstruction that **no** hypothesis among A1 to A6, `(AREA)`,
`(FLUX)` removes is the mismatch between the `lambda`-advance and `omega_0`.

## 5. The frequency part is the only thing the graph controls, and it is exponential only if `A5` is

**Frequency part (controlled by `h_inf`).** By (4), J-D2 and J-graph,

    ||M_NF|_Gamma - M_NF|_{y=0}||_{C^5(lambda,j)}
      <= ||d_z omega_NF||_{C^0} . ||Delta||_{C^5(lambda,j)}
      <= C p^-3 d^-3/2 . C eps^(N_av-53)
       = C p^(N_av-56) d^(N_av-109/2) <= C p^(N_av-56)     (N_av >= 55).                 (5)

The C^0 version is `C p^(N_av+4)`. Both exponents are below the claimed `N-65` (the differences
are `69` and `9`, checked). So the graph transform controls **only** the frequency part of `e1`,
and it does so by a power of `p` with no `d` loss: the `j`-chart gain `d_j = d d_t`, `d <= 1`,
converts the `eps^12` chart with no `1/d`.

**`A5` at arbitrary order is the exponential forcing.** In (5), `N_av` is the exponent in the
graph hypothesis A5, `r(x,0) <= C p^(N_av)`. If A5 is taken at its existence level `N_av = M_gr
+ 7` (the smallest value for which the `C^6` ball is invariant), the exponent is `M_gr - 49`: a
**power**. The frequency part is then only power-small, and a power cannot meet the floor's
`exp(-3 a y/2)` (section 4). To make the frequency part smaller than every fixed power one needs
`N_av` arbitrary. For the real map that arbitrary `N_av` is available **only** because the forcing
is exponentially small: the sibling's A5 is `r(x,0) <= C eps^-B exp(-b0/p^3)` (D4's y-row), which
is below `eps^Q` for every `Q` after enlarging `Q` finitely. So

> the graph half's exponential input is exactly the restoration estimate's `y`-row. It consumes
> the exponential; it does not supply an independent route to it.

This is the named join J-A5 (read, not rederived). It settles the strategy sentence "if this
holds, `M` exists with `d`-free bounds and feeds `e` to Strategy 1": `M` **does** exist with
`d`-free power bounds (branch (A) of
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md)), but feeding `e` at the
exponential scale the chart needs requires A5 at arbitrary order, i.e. the exponential itself.

## 6. The corrected transfer `(T'')`

Given the restoration estimate `(ERR)` — the exact map minus the normal form on the graph is
`C p^-m d^-q exp(-c0/p^3)` in `C^5(lambda,j)`, `c0` free of `d`, `q` a fixed finite power (the
sharpest sibling value is `q = 5/2`, [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md);
[q = 5 in the return-comparison leaf, `17/2` in the absolute-error leaf] — the two brackets of (4)
combine. By (5) and J-A5 the frequency bracket is `C exp`, and by `(ERR)` the restoration bracket
is `C p^-m d^-q exp(-c0/p^3)`. Both are dominated by the latter, so

    ||e||_C5 <= C p^-m d^-q exp(-c0/p^3).                                                  (6)

On the floor `d >= exp(-a/p^3)`, `d^-q <= exp(q a/p^3)`, so the right side is `C p^-m
exp(-(c0 - q a)/p^3)`, which is smaller than every fixed power of `p` when `c0 > q a`. The H6
cutoff `a = c0/N_H`, `N_H = B + J + 11 >= 18`, gives `a < 2c0/5`, which `c0 > (5/2) a` contains.
So:

> **(T'')** From `h_inf` **and** `(ERR)` (and A5 at arbitrary order), `||e||_C5 <= C
> exp(-beta/p^3)` with `beta = c0 - q a > 0`, hence `||e||_C5 <= C p^(N-65)` for small `p`,
> uniformly in `d` on the H6 range. No `d`-power survives: the graph conversion (5) is `d`-free,
> and the `d^-q` of `(ERR)` is absorbed by the strict rate `c0 > q a`.

`(T'')` adds **no hypothesis** to what the chart already imposes: the rate `c0 > q a` is the one
[h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) and
[h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) already need.

## 7. Consequences for the parent

1. **`(GRAPH)` does not imply `(ERR)`, by a no-go.** In
   [h4-k2-graph-chart-flux-assembly](h4-k2-graph-chart-flux-assembly.md) and
   [h4-k2-graph-absolute-assembly](h4-k2-graph-absolute-assembly.md) the chart side takes `M` and
   `e` as given and lists "existence of `M`" as the separate obligation `S4(EXCL)`. Section 3
   shows the implication `(GRAPH) => (ERR)` is false structurally, so `(GRAPH)` cannot discharge
   `(ERR)`.
2. **`(GRAPH)` is not an independent route to the chart error.** Its A5 input *is* the
   exponential forcing (section 5). The graph half supplies `M` and, from `(ERR)`'s `y`-row, the
   frequency part of `e`; the `lambda`-row restoration of `e` remains an independent input. The
   honest dependency picture is: `(ERR)`'s `y`-row -> `M` and the frequency part; `(ERR)`'s
   `x`-row -> the restoration part; both are `(ERR)`.
3. **No `d^(-N(d))` loss appears, and the fallback does not apply.** The graph conversion (5) is
   `d`-free (the `j`-chart gain), and the only `d`-loss is the fixed integer `q` of `(ERR)`,
   absorbed by the strict rate `c0 > q a`. This agrees with the "only-mechanism" lemma of
   [h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) section 4: a
   `d^(-N(d))` would need a growing forcing loss `q(d)`, which the fixed `B` excludes. So the
   task's fallback ("restate `S4` with powers of `1/eps`") is **not** triggered; `S4` keeps its
   fixed-power form, and the floor's role is the rate condition, exactly as
   [H-ROUND3](H-ROUND3.md) records.
4. **The obstruction is a scale obstruction, not a `d`-power.** Every component of `e` is small;
   the question is only whether it is small at the **exponential** scale the floor twist forces.
   The graph gives the frequency part at whatever scale A5 supplies; the restoration is a free
   `O(1)` for a general A1 to A6 map. So the lemma as assigned is not repairable by a better
   graph estimate; it is repairable only by adding `(ERR)`, which `(T'')` already assumes.

## 8. What is not shown

* The direct graph transform (J-graph) and its contraction constants: hand functional analysis in
  the sibling; only the exponent arithmetic is checked here.
* The no-go's A1 to A6 invariance (`the_constant_shift_preserves_A1_to_A6`) and the fixed-point
  computation: a hand proof in section 3; a named `sorry` in the program.
* `(ERR)`, D2 and A5-as-D4 (`J-ERR`, `J-D2`, `J-A5`): read from the siblings, not re-derived. The
  corrected transfer `(T'')` is conditional on them.
* A second-agent check of this argument. Under the strict rule, that alone prevents closure.

## 9. Sources and read status

Read in this worktree:

* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md) all;
  [H-ROUND2.md](H-ROUND2.md) k2 and G2/G3; [H-ROUND3.md](H-ROUND3.md) k2;
  [CORE-H-k2-graph.md](CORE-H-k2-graph.md) all. **Read.**
* [h41-graph-transform-gap.md](h41-graph-transform-gap.md) all and its program. **Read.** Its
  abstract iteration, hypotheses A1 to A6, Lemmas A and B, and its section 6 exponent `N-65`.
* [h4-k2-graph-graph-transform.md](h4-k2-graph-graph-transform.md) all and its program. **Read.**
  Its bound (2), original-coordinate bounds (15) to (17), A5 in section 2 (the forcing from D4),
  and its section 5 identification of `G` and `e`. Its program exits 1 at line 127 (cannot show
  `p^65 - p^65 d^65 >= 0`), a chemlean step; I did not edit it.
* [h4-k2-graph-j-chart-transform.md](h4-k2-graph-j-chart-transform.md), [h4-k2-graph-uniformity-decision.md](h4-k2-graph-uniformity-decision.md)
  all. **Read.** The `eps^12` chart and branch (A) with the only-mechanism lemma.
* [h4-k2-graph-absolute-graph-error.md](h4-k2-graph-absolute-graph-error.md),
  [h4-k2-graph-absolute-error-c1.md](h4-k2-graph-absolute-error-c1.md),
  [h4-k2-graph-absolute-assembly.md](h4-k2-graph-absolute-assembly.md),
  [h4-k2-graph-chart-flux-assembly.md](h4-k2-graph-chart-flux-assembly.md),
  [h4-k2-graph-return-comparison.md](h4-k2-graph-return-comparison.md),
  [h4-k2-graph-exponential-assembly.md](h4-k2-graph-exponential-assembly.md). **Read**: the unit
  obstruction `e2 = Delta t / d`, the separation `(GRAPH)`/`(ERR)`, the flux/absolute reduction,
  and the losses `q = 17/2, 5, 5/2`.
* [r3-k2-graph-hyperbolic-m-ends-d-range-check.md](r3-k2-graph-hyperbolic-m-ends-d-range-check.md)
  all, and [r3-k2-graph-exp-small-drift-in-nf-chart.md](r3-k2-graph-exp-small-drift-in-nf-chart.md)
  sections 1 to 4. **Read.** Requirement R (`||e||_C5 <= K exp(-beta/p^3)`, `beta > 6a`), E1, E2,
  E3, and the statement that E2 is not a technicality.
* Note [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md) header and section 5;
  [184-b-polar-band.md](../notes/184-b-polar-band.md) section 3 through the siblings. **Read in
  part** (185 section 5; 184 section 3 quoted). Notes 183, 186, 187 **quoted through the leaves,
  not read**. No paper is used; Hirsch-Pugh-Shub, Fenichel, Neishtadt are **not read and not
  cited as proof**.

## 10. Joins that no program checks

* **J-graph.** The direct graph transform has a `C^5` invariant graph with `||h_inf||_{C^5(lambda,T)}
  <= rho_* = (4C/kappa) eps^(N_av-5)`, hence `||z - z_*||_{C^5(lambda,j)} <= C p^(N_av-65)`. Hand
  functional analysis in the sibling.
* **J-D2.** `d_z omega_NF = O(p^-3 d^(-3/2))`, read from D2 of the graph-transform leaf; used only
  for the frequency part.
* **J-ident.** `e = (e1,e2)` is the deviation of the restricted return `G` from `(lambda +
  omega_0(j), j)`, not the normal displacement `z - z_*`; joined to the real return by section 5
  of the graph-transform leaf.
* **J-ERR.** The restoration estimate: the exact map minus the normal form, restricted to the
  graph, is `C p^-m d^-q exp(-c0/p^3)`. Open in the siblings; consumed by `(T'')`.
* **J-A5.** For the real map, A5 at arbitrary order is D4's `y`-row forcing; the graph half
  consumes the exponential (section 5).
* **J-flux.** The lambda-mean of the drift is the signed flux (section 4); `(FLUX)` says it is
  zero at the barrier circle.
* **J-textbook.** Faa di Bruno, the inverse function theorem, the mean value theorem, Arzela-Ascoli,
  a `2 pi`-periodic function with zero mean is bounded by `pi` times its derivative's supremum,
  and "exp beats every fixed power", from memory.

## 11. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-graph-to-error-transfer.chem.py

The exact outputs are recorded with this revision. The program (30 theorems) checks the `j`-chart
gain, the `eps^12` conversion, the exponents `N-65`, `N-53`, `N+4`, `N-56`, `N-109/2`, `N+11/2`;
the no-go's cancellation, the fixed graph, `e1 = c_1` and `1/4 > 1/420`; the drift units and the
nonzero flux of a constant `T`-shift; the frequency-only `A5` mechanism; and the rate condition
`c0 > q a`, `q = 5/2`. It does not check derivatives, functional analysis or dynamics. No float
run is used as proof. Full-repository `ruff`, `pytest` and `general_theorem --sorries` belong to
the final judge.
