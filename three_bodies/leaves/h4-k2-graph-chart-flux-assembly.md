# h4-k2-graph-chart-flux-assembly. The chart from the task's five leaves, and the exact obstruction

Leaf of core k2-graph of [LEAF_B.md](../../LEAF_B.md) section H and the H6 range
`d = exp(-a/p^3)`. Kind: reduction, with one obstruction. Program:
[h4-k2-graph-chart-flux-assembly.chem.py](h4-k2-graph-chart-flux-assembly.chem.py)
(38 theorems, 5 `sorry`).

**Verdict: reduced. Strict closure: no.** This pass repairs and sharpens the previous
reduction. It applies the verdict's four defects: the max-versus-recursive `C^5` norm,
the sum-versus-largest `N`, the orientation sign in `(C4F)`'s `(H4)`, and the `Delta`
join from the area leaf's `(1.1)` rather than its stated `(1.2)`.

1. **The implication.** From the five leaves named by the task the chart claims (a) to
   (d) follow, with constants free of `d`, on the whole range `exp(-a/p^3) <= d <= d0`.
   Each input is itself open or reduced in its own leaf. The proof is sections 2 to 6.
2. **The load-bearing repair (the previous pass's gap).** The previous pass claimed (d)
   needs a `C^5` budget that no task leaf supplies, so the task's five leaves sufficed
   only for (a) to (c). That is wrong. The task's own leaf
   [h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md) has hypothesis
   **(CMP-q)**, a **max-over-orders `C^5` bound** `||e||_C5^max <= C p^-3 d^-q
   exp(-c0/p^3)`; its step 4 concludes, at one and the same `p1`, the **sum** bound
   `N <= 1/420` and the **max** bound `||e||_C5^max <= 1/2520`. Read at proof level, the
   same leaf supplies both the `C^1` chart input and the `C^5` budget. No sixth leaf is
   needed (section 5). `(C4F)` uses a recursive `C^5` norm, at most `63` times the max
   norm; the budget is routed through the small-`p` threshold, not a fixed one (section
   5).
3. **The obstruction, sharpened.** The three chart-side inputs — a small `C^1` error
   `N`, a near-constant density, zero flux — with a bounded `kappa`, do **not** imply
   claim (d). An exact, area-preserving, zero-flux annulus map with `kappa = 1` and
   `N <= 1/420` has `||phi||_C4 > 1/4` while `||phi||_C1 <= 1/4`. Beyond the previous
   pass, the ratio `||phi||_C4 / ||e||_C1` is **unbounded** on this family (`> 100000` at
   a higher frequency), so no constant `C(kappa, N)` in a `C^1` bound can ever give (d)
   (section 7). Hence (C4F) is a genuinely independent fifth input.

The route is the corrected one of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md)
Lemma D. Area preservation and zero flux remove the twist `M_tw` from the `C^1`
estimate; the twist-free `C^4` bound removes it from the `C^4` estimate. The target is
not replaced by `d >= p^s`; all thresholds are fixed rationals. No float run is used as
proof.

## Sources, and what was read

Read in full in this worktree:

- [h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md). Input `(ERR)`. Its
  (CMP-q) (a max-norm `C^5` bound), its step 4, and its section 4 model are the source of
  sections 5 and 7; its `N` is the sum of the six sups.
- [h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md). Input `(C4F)`; its
  hypotheses (H1) to (H6), its **recursive** `C^k` norm, its `(H4')` orientation sign, and
  its cap `|d_l^b e2| <= min(eps, C(eps+eta_4)/m)` are used in section 4; its header says
  **proved-conditional**.
- [h4-k2-graph-area-density-d-uniform](h4-k2-graph-area-density-d-uniform.md). Input
  `(AREA)`; its `(1.1)` `||eta||_C4 <= C p^J'` and its section-8 identity (J-Delta) give
  the vanishing `Delta`; its stated `(1.2)` is only the fixed `1/(25 kappa)`.
- [h4-k2-graph-flux-full-band](h4-k2-graph-flux-full-band.md). Input `(FLUX)`; its
  closed-one-form argument and its `431/1884`/`1/840` arithmetic.
- [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
  Lemma F, Lemma C, Lemma D. The engine of sections 3.
- [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md). Claims
  (a), (b) and the exact shear formula; restated in section 2.
- [LEAF_B.md](../../LEAF_B.md) H and H6/H7, [H-README.md](H-README.md), and the k2
  section of [H-ROUND3.md](H-ROUND3.md).

Read at header and statement level (not re-derived):

- [h4-k2-graph-exact-twist-ratio](h4-k2-graph-exact-twist-ratio.md). Input `(TW)`:
  `M_tw/m <= 17/3 < 6`, `m >= 11`.
- [h4-k2-graph-absolute-graph-error](h4-k2-graph-absolute-graph-error.md) and
  [CORE-H-k2-graph](CORE-H-k2-graph.md). The sibling that also supplies a `C^5` bound,
  and the core judge's independent status list.

Quoted, not read: note 185 (6) and note 184 section 3, as they reach this leaf through
the sibling headers; nothing here rests on a numerical value of them. No paper is used.

## Joins made only by reading, which no program checks

- **J-chart.** Claims (a), (b) and the exact shear formula of
  r3-k2-graph-shear-chart-relative-c1. Its inverse-function and intermediate-value steps
  are reproduced here; the arithmetic is rechecked in the program.
- **J-LemmaF-C.** Lemma F (zero flux makes the drift small) and Lemma C of the decision
  leaf, including Stokes and `int_0^1 min(x,1-x) dx = 1/4`. Only the arithmetic is
  rechecked here.
- **J-C4F.** The abstract theorem of h4-k2-graph-twist-free-c4 and its hypotheses
  (H1) to (H6). Its operator calculus is read, not reproduced.
- **J-ERR.** The step of h4-k2-graph-absolute-error-c1 that yields the sum `N <= 1/420`
  and, at the same `p1`, the max norm `||e||_C5^max <= 1/2520`, from (CMP-q) and the
  floor. It is its step 4 with `N <= 6 ||e||_C5^max`; read, and the scalar comparison is
  rechecked in the program (`the_error_leaf_supplies_both_norms`).
- **J-norms.** The relation `||f||_C5^rec <= 63 ||f||_C5^max` between `(C4F)`'s recursive
  norm and `(ERR)`'s max norm, and the small-`p` transfer of `(C4F)`'s `(H2)`. The term
  count `2^6 - 1 = 63` is a combinatorial identity; its value is machine-checked.
- **J-orientation.** `det DG = +rho/rho(G)` (not only its modulus) for the real reduced
  map. `(C4F)`'s `(H4')` flags it as an extra hypothesis beyond measure preservation; it
  holds for the real symplectic Poincaré map (under J-graph), not from `(AREA)` alone.
- **J-Delta.** `Delta <= C p^J'` from the area leaf's `(1.1)` and its section-8 identity
  `rho/rho_min - 1 = (eta + m)/(1 - m)`, `0 <= m <= eta_0`; its stated `(1.2)` is only the
  fixed `1/(25 kappa)`. The factor `1/(1 - m) <= 2` is by hand.
- **J-graph.** The invariant graph `M` and its error `e` are the real reduced return in
  the shear chart. The route task says to take them as given; existence of `M`
  (S4(EXCL)) is a separate obligation of H6 and is not claimed here.
- **J-model.** The model of section 7: that `G` is a diffeomorphism of the annulus (its
  inverse `lambda' = lambda + Mj + e1`, `j = j' - e2` is written out), that
  `phi(lam,r) = M a psi(lam + r + n + gamma0)`, and the flux integrals
  `int_0^1 psi = int_0^1 psi psi' = 0`. The scalar arithmetic is machine-checked; the
  calculus is by hand.
- **J-textbook.** Mean value, intermediate value, inverse function, implicit function,
  Stokes, `int_0^1 min(x,1-x) dx = 1/4`, `int_0^1 sin = int_0^1 sin cos = 0`, "exp beats
  every fixed power", and `K^4/(1+K) -> infinity`, from memory.

## 1. Setting and the five inputs

Let `U = S^1 x I0`, `I0 = {|j - 7/2| <= 2/5}`, and, with lifts on the invariant graph,

    G(lambda,j) = (lambda + omega0(j) + e1, j + e2),   e = (e1,e2),
    r = omega0(j) + e1 - n - gamma0,                   Psi = (lambda,r),
    F = omega0(j+e2) - omega0(j) + e1(G) - e1,         phi = F o Psi^-1.

Here `e` is `C^5` and 1-periodic in `lambda`, `n` is an integer, `gamma0` is real. Put

    m = min|omega0'|,   M_tw = max_{1<=k<=5} sup|omega0^(k)|,   kappa = M_tw/m,
    N = sum_{i=1,2}(sup|e_i| + sup|e_i_lambda| + sup|e_i_j|),   N_max = the largest of the six,
    N_5 = ||e||_C5 = (C4F)'s recursive C^5 norm.

Here `N` is the **sum** of the six sup norms, the convention of `(ERR)` and of the
section-7 model; Lemma F and Lemma C use `N_max`, the largest. Each term is nonnegative,
so `N_max <= N`, and `N <= 6 N_5^max` where `N_5^max` is the max-over-orders `C^5` norm.
`(C4F)`'s `C^4`/`C^5` norm is the **recursive** one, `||f||_Ck = sup|f| + sum_i
||d_i f||_{C(k-1)}`; in two variables it expands into `2^{k+1} - 1` terms, each
`sup|D^alpha f|` with `|alpha| <= k`, so `||f||_C5^rec <= 63 ||f||_C5^max`. Section 5
reconciles the `1/420`, `1/2520`, `1/840` and `1/6300` choices.

All statements are on `0 < p < p1`, `exp(-a/p^3) <= d <= d0 <= 1`. The five inputs are
exactly the task's five leaves:

> **(FLUX).** The signed `rho`-flux through every circle `j = j0` with
> `|j0 - 7/2| <= 251/1000` vanishes — every circle that meets the full `|r| <= 2` band.

> **(AREA).** `G` preserves `rho dlambda^dj` with `min rho = 1`, `delta := sup(rho/rho_min
> - 1) <= 1/(25 kappa)`, and `Delta := ||rho/rho_min - 1||_C4 <= C p^J'` for fixed
> `C, J' > 0` free of `d` (so `Delta -> 0` as `p -> 0`). This `Delta` is the area leaf's
> `(1.1)` `||eta||_C4 <= C p^J'` with its section-8 identity (J-Delta); its **stated**
> `(1.2)` is only the fixed `1/(25 kappa)`. The orientation `(C4F)` needs,
> `det DG = +rho/rho(G)` rather than `|det DG| = rho/rho(G)`, is **not** part of this
> input: it is J-orientation, true for the real symplectic Poincaré map, not a
> consequence of measure preservation alone.

> **(ERR).** The sum `N <= 1/(60 kappa + 60)` and the max norm `||e||_C5^max <= 1/2520`
> at one `p1`; the recursive `N_5 <= 1/100` for a smaller `p1` (section 5).

> **(C4F).** Under its own (H1) to (H6), on `|r| <= 2`,
> `||phi||_C4 <= C4(kappa)(N_5 + Delta)`, `C4(kappa) = C kappa^4` free of `M_tw`, `p`, `d`.

> **(TW).** `M_tw <= 6 m` and `m >= 11`, uniformly in `d`.

Their present sources and honest status:

| Input | Source | Status |
|---|---|---|
| (FLUX) | h4-k2-graph-flux-full-band | proved-conditional (J-graph/S4(EXCL), h42 exactness reads) |
| (AREA) | h4-k2-graph-area-density-d-uniform | reduced (graph input ROWS, section input Lemma P) |
| (ERR) | h4-k2-graph-absolute-error-c1 | proved-conditional (CMP-q, J-ident, J-twist, H6) |
| (C4F) | h4-k2-graph-twist-free-c4 | proved-conditional (its real-map joins) |
| (TW) | h4-k2-graph-exact-twist-ratio | proved-conditional (ND, ROWS) |

## 2. Claims (a) and (b): the chart and the shear

These are the explicit hypotheses of the r3 shear leaf, reproduced.

1. **Slope.** `r_j = omega0' + e1_j`, so `|r_j| >= m - N >= 11 - 1/420 >= 10`. `r_j` is
   continuous and nonzero on the connected `I0`, so it has one sign. For fixed `lambda`,
   `r(lambda,.)` is strictly monotone; `Psi` is injective with `r_j != 0`, hence a `C^5`
   diffeomorphism onto an open image.
2. **Image contains `|r| <= 2`.** Choose `n` nearest to `omega0(7/2) - gamma0`; then
   `|r(lambda,7/2)| <= 1/2 + sup|e1| <= 51/100`. At `j = 7/2 +- 2/5`, the mean value
   theorem gives `|r - r(.,7/2)| >= 10 (2/5) = 4`, so `|r| >= 4 - 51/100 > 2` at both
   ends, with opposite signs. By the intermediate value theorem every `|r| <= 2` is
   attained for each `lambda`.
3. **Preimage.** If `|r| <= 2` and `h = |j - 7/2|`, then `10 h <= |r - r(.,7/2)| <=
   251/100`, so `h <= 251/1000`.
4. **Image stays in `U`.** `|e2| <= N <= 1/420`, so `|j + e2 - 7/2| <= 251/1000 + 1/420
   < 2/5`.

This proves (a). For (b), the lifted first coordinate is exactly `lambda + omega0 + e1 =
lambda + n + gamma0 + r`, so mod 1 it is `lambda + gamma0 + r`. The second coordinate of
`Psi G` is `r(G)`, and `r(G) - r = F`. Hence `Psi G Psi^-1 = (lambda + gamma0 + r mod 1,
r + phi)` on `|r| <= 2`. This is exact for every `e`; all of `phi` is the error. No bound
on `M_tw` enters (a) or (b).

## 3. Claim (c): the `C^1` bound with no `M_tw` in front of the error

**Lemma F (read).** Under `(AREA)`, `(FLUX)` and `N <= 1/100`, on every circle
`|j0 - 7/2| <= 0.26`, with `E = sup_lambda |e2(lambda,j0)|` and `P = delta + 2N + N^2`,
`E <= 2 |Fl| + P / (2 (m - N))`, where `Fl` is the signed flux. By `(FLUX)`, `Fl = 0`, so
`E <= P/(2(m-N))`.

*Why.* Expanding `det DG` gives `r_j e2_lambda = (1 - det) + e1_lambda + e2_j +
e1_lambda e2_j`, so `|e2_lambda| <= P/(m-N)`. Zero flux bounds the mean of `e2` over the
circle by `(delta + N) E`; the oscillation about the mean is at most `sup|e2_lambda|/4`.
Combining, `E <= (delta + N) E + P/(4(m-N))`, and `delta + N <= 1/2` gives the bound.

**Lemma C (read).** Under Lemma F, `N <= 1/(60 kappa + 60)`, `delta <= 1/(25 kappa)`, and
`phi_f := M_tw |Fl| / rho_min <= 1/40`, claims (a), (b) and `||phi||_C0 + sup|phi_r| +
sup|phi_lambda| <= 1/4` hold. The proof writes `q = M_tw/(m-N)`, `X := qN`, `Y := q
delta`, and
`M_tw E <= 2 phi_f + (Y + 2.01 X)/2`, `|phi| <= M_tw E + 2N`, `|phi_r| <= M_tw E/10.99 +
X + N + 2.01 N/10.99`, `|phi_l| <= Y + 2.01 X + 2.01 N + N(delta + 2.01 N)/10.99 + N
|phi_r|`. The only place `M_tw` appears is inside `q` and `phi_f`; by `(FLUX)`,
`phi_f = 0`, so the `C^1` estimate is absolute in `e`. The relative hypothesis is a
consequence, not an input.

**Constants.** From `(TW)`, `kappa <= 6`, `m >= 11`. The program checks
(`the_products_are_small`) that `q <= (1001/1000) kappa`, hence `X <= 1001/60000`,
`Y <= 1001/25000`, `N <= 1/120`, `delta <= 1/25`; substituting,
`the_c1_total_is_below_a_quarter` gives `||phi||_C1 <= 1/4`. At `kappa = 6` the tighter
windows `N <= 1/420`, `delta <= 1/150` give `<= 3/20`
(`the_c1_total_at_kappa_six_is_below_three_twentieths`); the implication needs only
`<= 1/4`. Zero flux also gives the old relative bound for free: `M_tw sup|e2| <= (Y +
2.01 X)/2 <= 37/1000 < 1/12` (`the_zero_flux_relative_bound_is_below_37_1000`).

**Two simplifications.** The recursive `C^4` norm dominates the `C^1` norm, so
`||phi||_C1 <= ||phi||_C4`; hence whenever claim (d) holds below `c_H <= 1/4`, claim (c)
follows at once (`the_c4_bound_subsumes_the_c1_bound`). And (a), (b) need only `N <=
1/100`: if the **max** `C^5` norm `N_5^max <= eps0 <= 1/840` then `N <= 6 eps0 <= 1/140 <=
1/100` (`the_c5_budget_supplies_the_c1_chart_input`). Here `1/840` is a small-`p` choice
for this alternative route, not the sum record `1/420`: six times `1/420` is `1/70 >
1/100`, which is why the two numbers must not be confused
(`the_sum_norm_needs_the_sharper_c5_choice`). The direct route is `(ERR)`'s sum bound
`N <= 1/420` itself.

## 4. Claim (d): the twist-free `C^4` bound, and (C4F)'s hypotheses

Input `(C4F)` is the twist-free `C^4` theorem of
[h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md). Its **own** hypotheses are
(H1) to (H6), and they are met here as follows — this replaces the previous pass's
garbled label map (its `(H0)`–`(H5)` did not match the leaf):

| (C4F) hypothesis | supplied by |
|---|---|
| (H1) `omega0` `C^5`, `m >= 11`, `kappa <= 6` | `(TW)` |
| (H2) `e` `C^5`, `eps = ||e||_C5^rec <= 1/100` | `(ERR)` read at proof level, the max-to-recursive norm transfer routed through the small-`p` budget (section 5) |
| (H3) the chart `Psi`, `Phi`, `phi`, `|r_j| >= m/2` | section 2 (chart (a), (b)) |
| (H4) `J-area`: `G^*mu = mu`, `rho` `C^4`, `rho >= 1`, orientation-preserving | `|det DG|` from `(AREA)`; the `+` sign from J-orientation (real symplectic Poincaré map), **not** from `(AREA)` |
| (H5) `J-flux`: zero flux through every circle | `(FLUX)` |
| (H6) `eps + ||eta||_C0 <= 1/2` | `(ERR)` + `(AREA)`: `<= 1/840 + 1/450 < 1/2`, small-`p` choices |

(H6) is the leaf's **real** extra condition, `eps + ||eta||_C0 <= 1/2`; the previous pass
checked only a wrong `< 1`, a non-sequitur. Here `eps` is `(C4F)`'s recursive `C^5` norm,
and `1/840`, `1/450` are small-`p` choices: the recursive norm is at most `63` times the
max norm, which is exponential in `p`, and `||eta||_C0 <= Delta -> 0`. `(H6)` holds with a
large margin (`the_h6_near_constant_density_holds`).

`(H4)` needs the **sign** of the Jacobian, not only its modulus: with `|det DG| =
rho/rho(G)` alone the differentiated identity reads `r_j e2_lambda = (1 + rho/rho(G)) +
...`, which is `O(1)` and ruins the estimate (the twist-free leaf's section 8). The sign
holds for the real symplectic Poincaré map and is declared J-orientation, under J-graph;
it is not a consequence of `(AREA)`, which gives only `G^*mu = mu`. The previous table's
"supplied by `(AREA)`" for all of `(H4)` was too strong.

**Claim (d).** Under `(C4F)` and the budget of section 6,
`||phi||_C4 <= C4(6)(N_5 + Delta) <= c_H <= 1/4`.

*Proof.* `(C4F)` is `||phi||_C4 <= C4(kappa)(N_5 + Delta)`. Write `C4(6)` for the fixed
maximum of `C4(kappa)` over the compact range `1 <= kappa <= 6`; it is finite and depends
on nothing else. Section 6 chooses the budget so `C4(6)(N_5 + Delta) <= c_H`. Since
`c_H <= 1/4`, claim (d) follows (`the_c4_norm_is_below_the_herman_threshold`). Nothing in
this step contains `M_tw`, `p` or `d`.

The point of `(C4F)` is that the twist cancels: in its chart `A = r_j^{-1} d_j` and
`B = d_lambda - (r_lambda/r_j) d_j` pull back `d_r` and `d_lambda|_r`, and `A G_1 =
B G_1 = 1` exactly, so the large term `omega0'` never multiplies a derivative of `e2`. The
differentiated Jacobian identity and the cap `|d_l^b e2| <= min(eps, C(eps+eta_4)/m)`
(`b <= 4`) keep every block at order. The result is `C4(kappa)(N_5 + Delta)`, not
`C4 M_tw^4 ||e||`. I read this in the twist-free leaf; I do not reproduce its operator
calculus (J-C4F). Section 7 shows `N_5` cannot be replaced by `||e||_C1`.

## 5. The `C^5` interface, the norm conventions, and the task's own (ERR) leaf

The previous pass held that no task leaf supplies `||e||_C5`, so (d) stayed open. Read at
proof level, the task's `(ERR)` leaf does supply it — once the two norm conventions are
separated.

[h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md) proves, from its
hypothesis **(CMP-q)** — itself a **max-over-orders** bound,

    ||e||_C5^max <= C p^-3 d^-q exp(-c0 y),   y = p^-3,

and the floor `d >= exp(-a y)` — that for small `p`, with `beta = c0 - q a > 0`,

    ||e||_C5^max <= C p^-3 exp(-beta y).

Its step 3 uses `N <= 6 ||e||_C5^max` (`N` its **sum** norm), and its step 4 chooses
`p1 = min(1, (beta^4/(10080 C))^{1/9})` (the `C` already absorbs the factor `6`) so the
**sum** bound is `N <= 24 C p^9/beta^4 <= 1/420`; at the same `p1`,
`||e||_C5^max <= 1/2520`. **Both from one hypothesis and one `p1`**:

> **(ERR), read at proof level.** On `exp(-a/p^3) <= d <= d0`, the sum `N <= 1/420`, and
> `||e||_C5^max <= 1/2520`.

The scalar chain `N <= 6 b`, `6 b <= 1/420` => `N <= 1/420`, `b <= 1/2520` is checked
(`the_error_leaf_supplies_both_norms`).

**Defect (1): the norm definitions differ.** `(ERR)` maximises over orders, while
`(C4F)` uses the recursive norm, which expands into `2^6 - 1 = 63` terms at `k = 5`, so
`||e||_C5^rec <= 63 ||e||_C5^max` (`the_norm_conventions_meet_the_c4f_threshold`). The
bare record gives `63/2520 = 1/40`, **not** `<= 1/100`: at a fixed threshold the max bound
does not transfer. It transfers **asymptotically**, which is all `(H2)` asks: `(CMP-q)` is
exponential, so shrinking `p1` to `||e||_C5^max <= 1/6300` gives `||e||_C5^rec <= 1/100`.
So `(H2)` is met for small `p`, and the five leaves suffice for (a) to (d); **the budget
is no longer routed through the bare `1/420 <= 1/100`.**

**Defect (2): `N` is the sum, not the largest.** The assembly's `N` is the **sum** of the
six sup norms, the convention of `(ERR)` and section 7; Lemma F and Lemma C use the
largest. Since each term is nonnegative, `N_max <= N`
(`the_max_norm_is_at_most_the_sum_norm`), so `(ERR)`'s `N <= 1/420` bounds `N_max` too,
and the chart inputs `sup|e1| <= N` and `N <= 1/100` hold. The `1/840` of the section-3
alternative route is a max-norm small-`p` threshold (`6/840 = 1/140 <= 1/100`), not the
sum record `1/420`; `6/420 = 1/70 > 1/100` (`the_sum_norm_needs_the_sharper_c5_choice`).
The two numbers are different objects, not a typo.

## 6. Uniformity in `d`, and the budget

Let `c_H > 0` be the smaller of `1/4` and the Herman threshold in the `C^4` norm; both are
fixed and `d`-free. The budget `(C4F)` consumes is the **joint** condition

    C4(6)(N_5 + Delta) <= c_H,      equivalently      N_5 + Delta <= c_H / C4(6).

Both terms are `p`-small: the recursive `N_5` is `<= 63 ||e||_C5^max`, and
`||e||_C5^max -> 0` exponentially by `(ERR)`; `Delta <= C p^J' -> 0` by `(AREA)`. Here
`Delta` is the area leaf's `(1.1)` through its section-8 identity (J-Delta), not its
stated fixed `(1.2)`. Choose any `e > 0` with `2 C4(6) e <= c_H`, for instance
`e = c_H/(4(1 + C4(6)))`; then for `p` small enough, `N_5 <= e` and `Delta <= e`, so
`C4(6)(N_5 + Delta) <= c_H` (`the_epsilon_budget_closes`). The order constant `63` and
`C4(6)` are fixed numbers; neither carries `d` or `p`.

This is where the previous pass's bookkeeping was wrong. It demanded fixed windows
`Delta <= eps_rho <= 1/450`, which the scalar spread `delta <= 1/(25 kappa)` does not
give. `(AREA)` as stated here gives the stronger `Delta <= C p^J'`, so `Delta <= e` holds
for small `p` and the budget closes. The fixed `1/420`, `1/25` windows are only
`p`-independent *records* of what the `p`-small quantities are below at `p = 1`; the budget
uses their `p`-smallness, not the records.

Every displayed constant is a fixed rational or a function of `kappa` alone: `m >= 11`,
`kappa <= 6`, the product windows `1001/60000`, `1001/25000`, `C4(6)` and `c_H`. None
contains `d`, `p`, or `M_tw`'s size; `(FLUX)` makes `phi_f` exactly `0` for every `d`.
Therefore the implication holds on all of `exp(-a/p^3) <= d <= d0`; no step assumes `d >=
p^s`. The `d`-dependence lives entirely in proving the five inputs, and that is where the
exponential rate restrictions of `(ERR)` enter — conditions on the inputs, not on this
assembly.

## 7. The obstruction, and its sharpening

Strategy Flux says the chart "closes with three absolute inputs". Sections 2 and 3 confirm
this for (a) to (c). It is **false for (d)**: the three chart-side inputs, even with a
bounded twist ratio, do not make `||phi||_C4` small. Beyond the previous pass, the failure
is not a fixed counterexample but an unbounded one.

**The family.** On the annulus `S^1 x R` put, with `M = 11`, frequency `K = 2 pi N > 6`,
`psi(x) = sin(K x)`, and any `a > 0`,

    omega0(j) = M j,   e1(lambda) = M a psi(lambda),   e2(lambda) = a psi(lambda),
    G(lambda,j) = (lambda + omega0(j) + e1(lambda), j + e2(lambda)).

`sup|psi| = 1`, `sup|psi'| = K`, `sup|psi''''| = K^4`, `sup|psi^(5)| = K^5`. It is a local
annulus map, not the three-body return: a counterexample to the *implication*, not to the
real theorem.

1. **Diffeomorphism, exactly.** `1 + e1_lambda = 1 + M a K cos > 0`. Inverse:
   `lambda = lambda' - M j'`, `j = j' - e2(lambda' - M j')`, since `lambda' - M j' =
   lambda + e1 - M e2 = lambda` (as `e1 = M e2`).
2. **Area-preserving with constant density, exactly.** `e1_lambda = M a K cos`,
   `e2_j = e1_j = 0`, `e2_lambda = a K cos`, so `det DG = (1 + M a K cos) - M (a K cos) =
   1` (`the_model_is_area_preserving`). `rho = 1`, `delta = Delta = 0`: (AREA) in its
   strongest form.
3. **Zero flux.** With `alpha = j dlambda`, the signed flux through `{j = j0}` is
   `int_0^1 e2 (1 + e1_lambda) dlambda = a int_0^1 psi + M a^2 int_0^1 psi psi' = 0`,
   since `int psi = 0` (odd about `1/2`) and `int psi psi' = (1/2) int (psi^2)' = 0`
   (J-model, textbook). (FLUX) in its strongest form.
4. **Bounded twist, `kappa = 1`.** `omega0' = M`, `omega0^(k) = 0` for `k >= 2`, so `m =
   M_tw = 11` and `kappa = 1` (`the_model_has_kappa_one`).
5. **Small `C^1` error.** `N = ||e||_C1 = (M+1) a (1+K)`. At `a = 1/11520` and `K = 2 pi`
   in `(6,7)`, `N = (1+K)/960 <= 1/120 = 1/(60 kappa + 60)` at the model's `kappa = 1`
   (`the_model_c1_error_is_below_the_chart_threshold`). Choosing instead
   `a = 1/(420(M+1)(1+K))` makes `N` exactly `1/420`, the `kappa = 6` record; that member
   still has `||phi||_C4 > 1/4` and `||e||_C5 > 1/4`
   (`the_normalised_model_c4_error_is_above_a_quarter`,
   `the_normalised_model_c5_error_is_above_a_quarter`).
6. **Claim (c) holds.** Since `e1 = M e2` and `omega0' = M`, the shear error collapses:
   `F = omega0(j+e2) - omega0(j) + e1(G) - e1 = M a psi(lambda + M j + e1(lambda))`. In the
   chart `r = M j + e1 - n - gamma0`, so `M j + e1 = r + n + gamma0` and `phi(lambda,r) =
   M a psi(lambda + r + n + gamma0)`. Hence `||phi||_C1 = M a (1 + 2K) <= 165/11520 < 1/4`
   (`the_model_c1_chart_error_is_below_a_quarter`).
7. **Claim (d) fails.** `sup|d_r^4 phi| = M a K^4`, so `||phi||_C4 >= M a K^4 =
   11 K^4/11520 > 99/80 > 1/4` (`the_model_c4_chart_error_is_above_a_quarter`).
8. **`||e||_C5` is large.** The recursive `||e||_C5 >= (M+1) a (1 + K^5) > 7777/960 >
   1/4` (the order-0 and order-5 terms already exceed it;
   `the_model_c5_error_norm_is_above_a_quarter`). So the model does **not** meet (C4F)'s
   hypothesis `N_5 <= 1/100`: (C4F) is a genuinely independent fifth input.
9. **The gap is unbounded (new).** `||phi||_C4 / ||e||_C1 >= M K^4/((M+1)(1+K)) =
   (11/12) K^4/(1+K)`. At `K in (6,7)` this exceeds `100`
   (`the_c1_norm_does_not_control_the_c4_chart_norm`); at `K in (100,101)` it exceeds
   `100000` (`the_sharpened_ratio_is_unbounded_on_the_family`), and as `K -> infinity` it
   grows like `(11/12) K^3`. So **no** constant `C(kappa, N)` gives `||phi||_C4 <= C
   ||e||_C1`: the `C^1` norm of the error carries no information about the `C^4` chart
   norm at all.

**Consequence.** The three chart-side inputs — small `C^1` error, near-constant density,
zero flux — with `kappa <= 6`, are sufficient for (a) to (c) and **insufficient for (d)**,
by an unbounded margin. The `C^5` budget of `(ERR)` is necessary and independent. The
model is a counterexample to a method, not a lower bound on the real return error: the
real `e` is exponentially small in `C^5` once (CMP-q) holds, which is exactly what
[absolute-error-c1](h4-k2-graph-absolute-error-c1.md) turns into the sum `N <= 1/420` and
the max `||e||_C5^max <= 1/2520`.

## 8. Interface corrections, stated not hidden

These correct the previous pass. None weakens a conclusion.

1. **The `C^5` budget is supplied, not missing.** The task's `(ERR)` leaf
   h4-k2-graph-absolute-error-c1 supplies the sum `N <= 1/420` and, at the same `p1`, the
   max `||e||_C5^max <= 1/2520` (section 5). The previous pass sourced the `C^5` part to a
   leaf the task did not name; section 5 shows that was unnecessary.
2. **`(C4F)`'s labels and its `(H6)`.** The mapping is (H1) from `(TW)`, (H2) from `(ERR)`
   through the norm transfer, (H3) from section 2, `|det DG|` in (H4) from `(AREA)` with
   the sign from J-orientation, (H5) from `(FLUX)`, (H6) from `(ERR)+(AREA)`, with the
   leaf's true `(H6)` `eps + ||eta||_C0 <= 1/2` (section 4).
3. **`(AREA)` gives `Delta <= C p^J'`, not merely a finite norm.** The budget of section 6
   uses this, not a fixed window. This vanishing form is the area leaf's `(1.1)` plus its
   section-8 identity (J-Delta); its stated `(1.2)` is only the fixed `1/(25 kappa)`. The
   scalar spread `delta` does not bound the `C^4` quotient; the differentiated ratio is
   what `(AREA)` supplies (`the_delta_norm_vanishes_with_eta`).
4. **`(C4F)`'s status.** h4-k2-graph-twist-free-c4's own header reads **proved-conditional**
   (conditionally on its real-map joins), not "reduced"; CORE-H-k2-graph's blocker 8
   records the extra `(H6)` it needs, which section 4 verifies.
5. **Provenance.** `(FLUX)` is sourced to h4-k2-graph-flux-full-band and `(AREA)` to
   h4-k2-graph-area-density-d-uniform, the task's leaves — not the older
   full-band-exactness and invariant-density.
6. **The "three inputs" claim.** The previous pass's "reduce to three inputs" was a
   presentation slip that hid the very gap it then reported. The assembly needs the five
   task inputs; `(FLUX)` and `(AREA)` are consumed by `(C4F)` for (d) and used directly
   for (c), so they cannot be dropped from the list.
7. **The norm conventions.** `N` is the sum of the six sups (as in `(ERR)`),
   `N_max <= N` (Lemma F/C), and `(C4F)`'s recursive `C^5` norm is at most `63` times
   `(ERR)`'s max norm. `(C4F)`'s `(H2)` is met through the small-`p` budget, not by
   `1/420 <= 1/100` at a fixed threshold; `1/840` is a distinct max-norm choice, not the
   record. The earlier `N = max` definition and the `1/420`/`1/840` mixture were the
   mismatch.
8. **The orientation sign.** `(C4F)`'s `(H4)` needs `det DG = +rho/rho(G)`; `(AREA)`
   gives only the modulus. The sign is J-orientation, true for the real symplectic
   Poincaré map, not a consequence of `(AREA)`; the previous "fully supplied by `(AREA)`"
   was too strong.

## 9. What is shown and what is not

Shown by hand and exact arithmetic:

- the chart and shear claims (a), (b), including `0.251`, `51/100`, and `5321/21000`;
- the `C^1` total `<= 1/4` from `(AREA)`, `(FLUX)`, `(TW)`, with no `M_tw` in the error
  term and `phi_f = 0`;
- (d) implies (c), and the `C^5` budget supplies the `C^1` chart input;
- the `C^4` conclusion from `(C4F)` below the fixed Herman threshold, with (C4F)'s
  (H1)-(H6) correctly mapped, `(H6)` verified, the orientation sign declared, and the
  max-to-recursive norm transfer of `(H2)` made explicit;
- that the task's `(ERR)` leaf supplies the sum `N <= 1/420` and the max
  `||e||_C5^max <= 1/2520`, and that `63 ||e||_C5^max <= 1/100` for small `p` (section 5);
- the `1/420`/`1/840` distinction: `6/420 = 1/70 > 1/100`, `6/840 = 1/140 <= 1/100`;
- the budget choice and the uniformity in `d`;
- the obstruction and its sharpening: area-preserving, zero-flux, `kappa = 1`, `N <=
  1/420`, yet `||phi||_C4 > 1/4`, `||e||_C5 > 1/4`, and `||phi||_C4 > 100000 ||e||_C1`.

Not shown, and still the five named sorries of the program:

- `(FLUX)`, `(AREA)`, `(ERR)`, `(C4F)`, `(TW)` themselves. Each is a separate leaf with
  its own open analytic content; none is proved here.
- The joins J-ERR (the step 4 reading), J-norms (`2^6 - 1 = 63`), J-orientation (the real
  map's Jacobian sign), and J-Delta (the area leaf's section-8 identity). These are read,
  not re-derived; only the scalar arithmetic is machine-checked.
- No second agent has checked this assembly. Under the strict rule, that alone prevents
  closure.

So this leaf is a complete implication from the task's five leaves, a sharpened
obstruction, and a repair — not a proof of k2 and not a proof of H6.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-chart-flux-assembly.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-chart-flux-assembly.chem.py

The program prints

    chart-flux assembly: 5 inputs; (a)-(d) checked; C5 budget from (ERR)
    norm conventions: N is the sum norm; (ERR) max, (C4F) recursive, order constant 63
    sharpened obstruction: kappa=1, zero flux, N<=1/420, ||phi||_C4 > 1/4, ratio unbounded
    strict closure not reached

and `chemlean` reports `not finished (38 theorems; resting 5 on sorry, 31 on
assumptions)`.
`--sorries` lists exactly the five inputs above and nothing else. `ruff check` and `ruff
format --check` pass. No float run is used as proof. Full-repo tests and `general_theorem
--sorries` belong to the final judge. No other file was edited; nothing was committed.
