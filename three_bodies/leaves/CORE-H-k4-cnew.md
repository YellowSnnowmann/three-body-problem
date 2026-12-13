# CORE-H-k4-cnew: judge's verdict on the original core

Worktree `worktrees/h-polar-leaves`, branch `h-polar-leaves`, HEAD `e3fcd35`.
This is the strict Sonnet judge for the original core **k4-cnew** (node H4/H5 of
[LEAF_B.md](../../LEAF_B.md); the k4 row of [ROUND3.md](ROUND3.md) and [H-ROUND3.md](H-ROUND3.md):
move H3 and H4 to `C_new` after the ROUND2-G5 refutation of the physical barrier `C_old`).

**VERDICT: closed = false.** The fifteen new h4-k4-cnew leaves reduce the core sharply and settle
several of its questions (the octupole sign, the row-1/row-2 leading rows, the `v`-uniformity
question, the per-circuit obstruction, the two-end pullback tests), but **no** part of the core is
unconditional. Every program rests on named `sorry` (1 to 4 each); every leaf is
`proved-conditional`, `reduced`, or a checker gap; the single irreducible estimate **S_avg** (the
first-order averaging/normal-form bridge) is quoted, not proved, and the rows 3 and 4 of the core
are *equivalent* to it; and no independent second agent has re-checked the conjunction.

## 1. The original core, stated exactly

After ROUND2-G5 showed the physical barrier `C_old` fails (its per-circuit increment carries a
`p^4` ripple, section 6.1), the core asks to move the H3/H4 barrier argument to the normal-form
function. Concretely, on the band `B(d,V)` of note 183 (1), along the **true** flow, at the
sections `theta = 0`, with `D0` the per-circuit increment divided by `Delta = 2 pi a0 p^3`:

1. **Barrier and its identity.** `C* := C(|L|, H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` read in the
   coordinates (1); the task's `C_new := C_old o Phi - {C,G}` equals `C* + R` with
   `R = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H + t))`, `t = H o Phi - H`, `M = |L|^2 - 1`,
   and `||R||_{k,D_k} <= K_R p^12` given `S-H`.
2. **The four rows.** `D0 u1 = 2u2 + w Y1/4 + O(p)`, `D0 u2 = 3u1 + O(p)`,
   `D0 phi = p^2 v + O(p^3)`, `D0 C* = p^4 [T + O(p)]`, with
   `T = 5 nu X Y1/16 + 15(1-3nu) X Y1/32 - w X u2/4 = Lambda X Y1` on the graph,
   `Lambda = (15 - 35 nu + w^2)/32 >= 25/128`.
3. **Label covariance.** All four rows and `T` covariant under `(u1,u2,w) -> (-u1,-u2,-w)`,
   conditionally on the normal form being label-natural.
4. **Monotonicity.** `v* = (C* - sigma p)/p^2` strictly per-circuit monotone when
   `Lambda |X Y1| >= 2 M_r p`; `v_old` is not per-circuit monotone (only sums telescope).
5. **Transfer.** H33 transfers to `C*` with constants `M1 + eta`, `M2 + eta`; H4/H5 run in the
   coordinates (1) and pull back only the two traverse ends, so the pullback adds no ceiling on
   `d = p^s`.

The core also carries the naming reconciliation (the leaves use `C_new` in two senses; adopt `C*`
for the coordinate function) and the audit rewrite of the class-A/B/C consumers.

## 2. What was actually checked

Read in this worktree (opened and followed, not only the JSON): LEAF_B.md H/H6/H7; H-README.md;
H-ROUND3.md section k4; ROUND3.md k4; and the fifteen new h4-k4-cnew leaves
[cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md),
[row12-hamiltonian-derivation](h4-k4-cnew-row12-hamiltonian-derivation.md),
[label-natural-normal-form](h4-k4-cnew-label-natural-normal-form.md),
[cstar-rows34](h4-k4-cnew-cstar-rows34.md),
[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md),
[row4-v-completion](h4-k4-cnew-row4-v-completion.md),
[monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md),
[summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md),
[physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
[classification-closure](h4-k4-cnew-classification-closure.md),
[d-uniform-a1](h4-k4-cnew-d-uniform-a1.md),
[xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md),
[exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md),
[mean-tide-bound](h4-k4-cnew-mean-tide-bound.md),
[traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md),
plus the anchors [r3-k4-cnew-definition](r3-k4-cnew-definition.md), [r3-k4-cnew-rows](r3-k4-cnew-rows.md),
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) (program), [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md),
[r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md), [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md).

Programs run with `uv run chemlean` and `uv run chemlean --sorries` (all exit 0). `ok` means no
`sorry`; `not finished` lists the `sorry` count.

| Program | Result | Named `sorry` |
|---|---|---|
| cstar-sh-remainder | not finished (15; 2 sorry) | T-flow, C-hol |
| row12-hamiltonian-derivation | not finished (34; 4 sorry) | S-avg, S-freeze, S-c, S-j2 |
| label-natural-normal-form | not finished (19; 1 sorry) | N1 |
| cstar-rows34 | not finished (27; 4 sorry) | S1_tail, J_row3, S_avg, B_d_V |
| cstar-section-increment | not finished (12; 3 sorry) | S-avg, J-map, J-phase |
| row4-v-completion | not finished (17; 4 sorry) | J-note, J-drift, J-rows, J-old |
| monotonicity-obstruction | ok (14 theorems) | none (13 on `given`) |
| summed-lipschitz-transfer | not finished (19; 1 sorry) | 12 conjoined joins |
| physical-per-circuit-impossible | not finished (20; 4 sorry) | S-SHIFT, S-ROWS, S-ADVANCE |
| classification-closure | not finished (18; 3 sorry) | J-WEIGHTS, CLASSIFICATION |
| d-uniform-a1 | not finished (7; 1 sorry) | S-graph, S-xi, S-dyn, S-ecc, H32, Jgraph |
| xi-weighted-lie-series | not finished (26; 2 sorry) | T-Cauchy, T-Flow |
| exterior-chart-identification | not finished (20; 3 sorry) | J-NF, J-t, J-smooth |
| mean-tide-bound | not finished (9; 2 sorry) | G-geom, H-mean |
| traverse-end-energy-tests | not finished (19; 4 sorry) | E-identity, J-far, J-traverse, J-conj |

No program is `ok` with the core's dynamics inside it; the one `ok` program
(monotonicity-obstruction) is a scalar impossibility resting on a `reduced` hypothesis. The
hamilton-rows checker gap is confirmed: in [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md)
`ROW1` and `ROW2` are typed in (`ROW1 = 2 u2 + w Y1/4`, `ROW2 = 3 u1`); the program only checks
`ROW1 = dU/du2`, `ROW2 = -dU/du1`. The repo-level check
`uv run chemlean --sorries three_bodies/general_theorem.chem.py` returns
"not finished (10 theorems; resting 1 on sorry, 9 on assumptions)", the one `sorry` being
`what_is_left_is_open` (the open problem itself), so the general theorem imports none of these
leaves' dynamics.

## 3. Strategy 1 (C*-primitive reduction: every dynamical claim to the scalar H)

- **[cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md): proved-conditional.** S-lie and S-H,
  `||t - {H,G}||_{k,D_k} <= K_H p^12`, are proved by hand from the exact composition identity and
  the weight count, re-based on the **scaled Cartesian** coordinates where bracket weight-additivity
  is a theorem (no negative coefficient). The exponent `12` is exactly the normal-form **floor**
  J-nf: if a generator after `G` had weight 9 or 11, `R` would be `O(p^9)`. Inputs: T-flow, C-hol
  (textbook), J-weights, J-nf, J-transfer. Corrected constant `K_R = rho K_H (1 + O(p))`.
- **[cstar-rows34](h4-k4-cnew-cstar-rows34.md): proved-conditional.** Rows 3 and 4 hold on `B(d,V)`.
  Two of the five first-attempt items (S1 tail, J-row3) are now bounded by hand via the proved
  parity table; S3 is exact algebra given the flow estimates. The **irreducible core is one
  estimate, S_avg**; S2 and S7a *are* S_avg.
- **[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md): proved-conditional.** S7a for
  `C*`: a sign error in the intermediate `D0 H` is corrected; the `C^j` bound and the derivative-loss
  obstruction for a `lam`-oscillating `R` are proved via the analyticity radius; and **Lemma 6** shows
  the `C*` row is *equivalent* to the `H` row, so no exact algebra can close it.
- **[row12-hamiltonian-derivation](h4-k4-cnew-row12-hamiltonian-derivation.md): proved-conditional.**
  Rows 1 and 2 are derived exactly at `c = 0` from `{q,p}=1` and the averaged potential, and the
  **octupole sign is corrected**: `kappa = c_3/c_2 = +delta`, `w = +5 delta/4` (note 183's frame
  uses note 95's `q`, opposite to r2-g5's), so the equilibrium is `z = -w Y1/8 = -5 delta Y1/32`.
  Open: S-avg (hand-proved, not machine-checkable), S-freeze (the `O(p)` from freezing `b` and the
  moving frame — a precise algebraic obstruction is stated), S-c (`c = O(p)`), S-j2 (absolute time
  weight, possible `1/K`).
- **[label-natural-normal-form](h4-k4-cnew-label-natural-normal-form.md): proved-conditional.** The
  displayed rows and `T` covariance and every `c_n U_n` invariant are **unconditional** (given the
  model definition); the all-orders normal form is label-natural only given **N1** (the construction
  by zero-mean primitives), and an obstruction shows N1 cannot be dropped for the all-orders
  statement (a `lam`-independent free part yields a label-odd `p^12` term).

**Strategy 1 outcome.** The reduction works: every dynamical claim is made a claim about the one
scalar `H` under `Phi`, and the exact algebra is machine-checked. It does not close, because S_avg
(the first-order averaging bridge) is quoted and the rows are equivalent to it, and because
S-freeze/S-c/S-j2 and J-nf remain.

## 4. Strategy 2 (xi-weighted exterior chart for d-uniformity)

- **[exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md): reduced.** Two of
  the three readings are proved exactly (the same rational expression; the weights `W = q0 xi`); the
  outer chart change is exact. The one genuine join is **J-NF** (the two normal-form maps are the same
  map), which is **not** implied by normal-form uniqueness (uniqueness allows a circle-commuting `K`
  that moves `H` and hence `C*`); it is supported only by the notes' own statements.
- **[xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md): proved-conditional.** J-xi is
  proved from the chart's structure with two named textbook inputs T-Cauchy, T-Flow (the earlier
  third input T-max is eliminated by carrying `xi^3` as an object on the space `V`).
- **[mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): proved-conditional.** `|<Psi>| <= C_Psi p^6 xi^3`
  with `C_Psi = G m3 M r_+^2`, free of `d`, proved by a finite two-term split (no Legendre series);
  two hand steps G-geom, H-mean.
- **[traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md): proved-conditional.** The
  two-end energy tests (`D <= 3d/2, t <= 2d` low; `D >= 7d, t >= 5d` high; sharp `d0 = 2 rho b0/25`)
  are program-checked. J-xi and J-tide are discharged by the siblings; open: E-identity, J-far
  (`R p^2 >= rho K p^{-s}` at `d = p^s`, stronger than `R p^2 -> oo`), J-traverse (IVT), J-conj.
- **[d-uniform-a1](h4-k4-cnew-d-uniform-a1.md): reduced.** The second attempt's `A1_xi` is shown
  **not** to be the target A1 (different norm and vector), and the `H31` citation is shown to be
  outside its range (`C p^4 <= d`, i.e. `s <= 4`). The true supplier of A1's fast row is **S-graph**
  (`|u - u_*(t)| = O(p^6 xi^3)`, constants free of `d`), which is **not proved** and is a load-bearing
  statement the cited sources do not state. A1 itself is not shown.

**Strategy 2 outcome.** The `d`-uniform route is reduced to S-graph (A1's fast row), J-NF, and the
E-identity/J-far/J-conj chain; none is closed, and J-conj is an open reduction.

## 5. Strategy 3 (settle the v-uniformity and per-circuit question; run H4 summed)

- **[row4-v-completion](h4-k4-cnew-row4-v-completion.md): proved-conditional.** The complete `p^5 v`
  coefficient of `D0 C*` is `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`, **nonzero**; the three sources
  reinforce and do not cancel. Row 4 holds on `B(d,V)` with a constant at least `V max|Theta|`; it is
  **not** uniform over `|c| <= c_bar p` (where `v` can be `~ 1/p`). Open: J-note, J-drift, J-rows, J-old.
- **[monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md): proved-conditional (the one
  `ok` program).** Given the row `(R)`, the per-circuit increment of `v*` takes **both signs** on
  `R_p = {|X Y1| < 2 M_r p/Lambda}`; the sharp sign threshold is `Lambda |s| > M_r p`; the existence
  condition is corrected to `3 M_r p/Lambda <= (1-d)^2`. Consequence: **no uniform/region-wide
  per-circuit sign** of `v*`; the region-wide monotone route to H4 is dead. Honest boundary:
  orbit-level monotonicity is **not** settled (it reduces to the undetermined core sign of
  `v Theta + R_1`), and the shrinking-band (`d = p^s`) uniformity of the obstruction is not
  established (it needs a power lower bound on `M_r(d)`).
- **[summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md): proved-conditional.** H33new,
  H33old and the H4 traverse are re-derived from the **size** rows alone (no per-circuit sign); the
  section shift telescopes (`sum_j p^2 J_j = O(p^5)` in `v`). Twelve named joins, including the open
  reduction **J-conj** (H41-H44 and H5 in the new coordinates on `[2d,5d]`, = H64/G6c).
- **[physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md): proved-conditional.**
  No per-circuit statement on `v_old` that is a function of the slow data can hold: the leading term
  `p^4 J`, `J = (nu K/(4 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]`, takes both signs at the two
  exact phases `lam_0 = 0, pi/2` whenever the advance is not in `pi Z`. The old quarter-turn input is
  weakened to "avoid `pi Z`". Consequences carried: physical `v` may meet the `C*` barrier only at
  sections with slack `O(p^5)`, never inside the `p^M` tube (`M > 12`); h5 Z1/Z2 must read the orbit
  in (1). Open: S-SHIFT, S-ROWS, S-ADVANCE.
- **[classification-closure](h4-k4-cnew-classification-closure.md): reduced.** NF_SIZES is reduced to
  J-WEIGHTS (supported by two proved leaves); R1 is retired (no positive consumer needs the sharp
  `O(p^7)`); CLASSIFICATION is mechanically enumerated, and one missed class-A consumer is found
  (h323 lines 66-67). Residual: J-WEIGHTS's `C^k`-smoothness part (S-lie/S-H) and the reading itself.

**Strategy 3 outcome.** The per-circuit question is settled as an **impossibility** for the
region-wide route; the summed (Lipschitz) route survives with the obstruction in place, but it still
needs the twelve joins and the open J-conj. This is the honest route, and it is not closed.

## 6. Refutations, and their consequences for the parent

1. **The physical `C_old` as the barrier is false.** At `y = 0` its oscillating part is
   `(3 nu/4) W p^4 sin 2 lam`, the same order `p^4` as the signal. Consequence: h332 (3.1) is a
   statement about `C*`; its conclusion may be carried to `C_old` only at section times (`O(p^5)` in
   `v`), never per circuit and never inside a `p^M` tube.
2. **The task's first-order `C_new` fails wherever `D0` is differentiated twice.** `D0 R` loses `p^3`
   per derivative, so in `C^2` it is `p^3` and beats the `p^4` signal; use `C*`.
3. **The bare zero-mean primitive `G_I` without the chain generator `G_II` fails** (leaves
   `lam`-dependence of weight 9). Consequence: (ii) needs `G = G_I + G_II`.
4. **The task's H4 pullback test `d >= K'' p^4` is refuted on units:** `p^5` against `d p^2` needs
   `d >= p^3`; in `v`-units `p^5 <= d`, i.e. `s < 5`; h44's tube `2 p^M` with `M > 12` cannot be
   pulled back at all. Consequence: use route B (two-end energy pullback).
5. **Per-circuit monotonicity of `v_old` is false;** the per-circuit increment difference is
   `(3 nu sqrt K/8) W^3 p^5 [cos 2 lam_1 - cos 2 lam_0]`, of size `p^5` with no sign; only the sum
   over circuits telescopes.
6. **Uniformity of row 4 over `|c| <= c_bar p` is false:** the frame factor `kappa = 1 + p v/sigma`
   yields the nonzero `p v Theta` term, so the constant is at least linear in `V = sup|v|`.
7. **Unweighted `O(p^6)/O(p^7)` shifts read at `xi ~ 1` impose a ceiling `s < 4`;** avoidable only by
   the `xi`-weighted note 185 exterior chart.
8. **Note 183 (1) on its fixed band `-B/p^2 >= b0` can reach the H64 band `[2d,5d]` only while
   `d >= b0`;** must use the exterior-chart change for `d = p^s`.
9. **"Rows 1 and 2 derived from the brackets" is an overclaim** in r3-k4-cnew-hamilton-rows: the
   program types `ROW1`/`ROW2` in and checks only the Hamilton-equation form. The leading rows are now
   derived (row12 leaf), but the `O(p)` remainder is not.
10. **`K = K0(1 + O(p))` is too loose;** with no odd weight below 9 it is `K0(1 + O(p^2))`.
11. **The per-circuit threshold `|phi - pi Z| >= K p/(Lambda |A|)` is too weak;** since
    `X Y1 = |A|^2 sin(2 phi)/2`, the correct threshold is `K p/(Lambda |A|^2)`.
12. **The task statement that `C_new` and `C*` name one object is false;** the leaves use `C_new` in
    two senses and require the reconciliation (adopt `C*` for the coordinate function).

## 7. Verified unconditional results

Unconditional here means: given the model Hamiltonian and the stated averaged potential (both read
from note 183), the statement is exact and machine-checked by chemlean, with no `sorry` and no read
join in the *statement itself*. The dynamics it is attached to is not unconditional.

- The exact identity `R = C_new - C* = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H + t))` for
  every `M, h1` and `rho, H, H + t > 0`; and the exact expansion `dC* = -(rho + C*/H) dH`.
- `C*` is exactly free of `lam`; `C* = sigma p + p^2 v + O(p^3)`; `C*` is one rational function of
  `(|L|, H)`.
- The scalar facts: `Lambda = (15 - 35 nu + w^2)/32` with `w^2 = 25(1-4nu)/16`, hence
  `Lambda >= 25/128` for `nu <= 1/4`; the octupole `kappa = +delta`, `w = +5 delta/4`, and
  `z = -w Y1/8 = -5 delta Y1/32`; the `p^5 v` coefficient `Theta != 0`; the monotonicity
  obstruction (both signs on `R_p` given `(R)`).
- The displayed leading normal form, and rows 1 to 4 and `T`, are label-covariant under
  `(u1,u2,w) -> (-u1,-u2,-w)`, and every `c_n U_n` is invariant for all `n` (using
  `P_n(-t) = (-1)^n P_n(t)`).
- The mean-tide bound `|<Psi>| <= C_Psi p^6 xi^3` (algebraic heart, no `sorry`), conditional only on
  the two hand steps G-geom, H-mean.
- The two-end energy tests and the traverse (conditional only on E-identity and the IVT).
- `C_old` is refuted as the barrier; the physical per-circuit impossibility.

## 8. Remaining blockers (mathematical)

1. **S_avg — the first-order averaging (normal-form) bridge of note 183 (1).** The section map of the
   **true** flow differs from that of the **averaged** equations by `C(d,V) p^5` in `D0 H`
   (equivalently `D0 H = -p^4 [T/rho + O(p)]`). This is the single irreducible open estimate: rows 3
   and 4, S7a, S2 and S3's flow remainders all reduce to it, and the `C*` row is **equivalent** to it
   (Lemma 6 of cstar-section-increment; section 8 of cstar-rows34). It is a quoted theorem, not
   proved in any leaf.
2. **Rows 1 and 2's `O(p)` remainder.** The leading rows are proved exactly (row12 leaf), but the
   `O(p)` is S-freeze (freeing `b` over a circuit, `O(p^3)` in the scaled rates; and the moving frame,
   `O(p)` per unit `tau`) plus S-c (`c = O(p)` on the band). S-freeze is an analytic estimate with a
   stated algebraic obstruction; S-c is read; S-j2 (the absolute time weight, a possible `1/K` factor)
   is unresolved.
3. **The normal-form floor J-nf.** S-H's exponent `12` holds iff every generator after `G_I, G_II` has
   weight `>= 12`; if a generator had weight 9 or 11, `R` would be `O(p^9)` and the linear bridge
   would propagate the smaller bound. J-nf is the sibling normal-form leaf's content, read here.
   Alongside: J-weights (the multipole weights), J-transfer (the norm comparison), and the textbook
   T-flow, C-hol.
4. **The definition leaf's remaining sorries.** S-K (the constant `K0(1+O(p^2))`), S-p (smoothness in
   `p`), S-ecc (the eccentric-pair weight-12 `lam`-dependence, not computed), S-D0 (folded into `C*`'s
   S-avg).
5. **Label-naturalness N1** for the all-orders normal form; the obstruction shows N1 cannot be
   dropped for the higher-order terms (order `p^12` and beyond), though rows 1-4 and `T` do not need it.
6. **The H4 pullback chain.** J-xi (T-Cauchy, T-Flow), J-NF (the two charts are the same map — a join
   *not* implied by normal-form uniqueness), **J-conj** (H41-H44 and the H5 contradiction in the new
   coordinates on `[2d,5d]`, = H64/G6c — an **open reduction**, the largest remaining piece), and
   J-far (`R p^2 >= rho K p^{-s}` at `d = p^s`, not produced).
7. **The `d`-uniform A1.** Its fast row is supplied only by **S-graph** (`|u - u_*(t)| = O(p^6 xi^3)`,
   constants free of `d`), which is a load-bearing statement not stated by the cited note 184/ h41
   sources; the earlier reduction (A1_xi, H31) is unsound as a reduction of A1. Also S-dyn, S-ecc,
   H32, Jgraph.
8. **CLASSIFICATION** is still a reading of enumerated lines; J-WEIGHTS's `C^k`-smoothness part is
   S-lie/S-H (proved-conditional).
9. **No second-agent check** of any h4-k4-cnew leaf; the hamilton-rows checker gap is narrowed
   (leading rows proved) but not closed (`O(p)` not derived).

## 9. Quantifiers and degenerate cases

- The band is `B(d,V)`: `0 < b0 <= -B/p^2 <= b1 < K/2`, `d <= |A| <= 1-d`, `|u| <= K`, `|v| <= V`,
  `0 < p <= p0(d,V)`; the row-4 constant depends on `d` and on `V` (at least linearly). The `d`-range
  `d = p^s` is reached only through the exterior chart; note 183 (1)'s fixed band reaches `[2d,5d]`
  only while `d >= b0`.
- The per-circuit obstruction is a **fixed-`d`** statement; its shrinking-band uniformity is not
  established (needs a power lower bound on `M_r(d)`). Orbit-level monotonicity is **not** settled.
- The monotonicity window `R_p` is the `p`-neighbourhood of the zeros of `X Y1`, i.e. the saddles
  `phi in pi Z` **and** the centres `phi in pi/2 + pi Z`; the both-signs points sit at the saddles.
- Row 4 is uniform over `|v| <= V` but **not** over `|c| <= c_bar p` (where `v` can be `~ 1/p`).
- The H4 pullback covers both traverse directions via the IVT (Claim T); the far point at `d = p^s`
  is a hypothesis (J-far), not produced.
- `C_new` vs `C*`: `R` is `O(p^12)`, so a tube of width `>= p^11` does not see the difference;
  anything differentiating `D0` twice must use `C*`.

## 10. Verdict and the one highest-value next step

**closed = false.** The core's questions are largely settled (the physical-`C` refutation, the
octupole sign, the leading rows 1 and 2, the row-4 `v`-non-uniformity, the per-circuit obstruction,
the two-end pullback, the `d`-uniform exterior-chart route), and the exact algebra is machine-checked.
But the core is not closed: every program carries named `sorry` (1 to 4), every leaf is
proved-conditional/reduced, the rows 3 and 4 are equivalent to the quoted estimate S_avg, the H4
pullback's J-conj is an open reduction, the `d`-uniform A1 rests on the unproved S-graph, and no
independent second agent has re-checked the conjunction. Conditional progress is not closure.

**Highest-value next step.** Prove **S_avg: the first-order averaging (normal-form) bridge of note
183 (1)** — that along the true flow in the coordinates (1), the section map differs from the
averaged (normal-form) equations by `C(d,V) p^5` in `D0 H`, i.e. `D0 H = -p^4 [T/rho + O(p)]` with
`T = Lambda X Y1` on the graph and `Lambda = (15 - 35 nu + w^2)/32`. This is the single irreducible
estimate: rows 3 and 4, S7a, S2 and S3's flow remainders all reduce to it, and by Lemma 6 of
[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md) the `C*` row is *equivalent* to it,
so no exact algebra, torque identity or multipole mean can replace it. It is the precise step note
183 (1) states and no leaf proves. The second-priority step is **J-conj** (H41-H44 and the H5
contradiction for the image orbit in the coordinates (1) on `[2d,5d]`, = H64/G6c), the open reduction
that blocks the H4/H5 pullback side of the core.
