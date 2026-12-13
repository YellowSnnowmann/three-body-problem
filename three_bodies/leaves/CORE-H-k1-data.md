# CORE-H-k1-data: strict judge verdict

Judge of the core **k1-data** of node H of [LEAF_B.md](../../LEAF_B.md): the normal-form
data, the tube `N0`, the interface `S4a`, and reality, which together unlock G1, G2 and
H6. This file reads the round-4 `h4-k1-data-*` leaves, their round-3 and round-2
dependencies, and the notes they cite; it runs the relevant `chemlean` checks; and it
decides whether the conjunction of the leaves closes the core under the strict rule. It
does not trust the workflow JSON. It writes only itself.

## 1. The exact original obligation

For the H21 equivariant normal form of the polar-band section, with `p` a holomorphic
parameter, the core asserts, **unconditionally**:

- **(D1)** `Psi = p^6 psi`, holomorphic in `(z,p)` on a complex tube `T_sigma x P0`,
  `|p| <= sqrt(t*)`, with `|psi| <= M |y|^-3` and the relative real-tube constants
  `r0 = 1/16`, `Rq0 = 169/100`, `t* = 5/2704`, all free of `d`.
- **(D2)** `rho B = p^2 rho J'`, `J' = V'.V'/2 - k0/|Y'|`.
- **(D3)** the scaled bracket `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`.
- **(D4)** the inner Kepler circle action `g_t` is `2 pi`-periodic, holomorphic, canonical,
  with `omega = I^-3` bounded away from zero, **together with** the nested same-centre
  Cauchy property (S1: the per-coordinate polydisc union `T_tau` is `g_t`-invariant with the
  same outer centre; S2: nested Cauchy on `T_tau(c)` with the same centre).
- **N0**: the corrected tube statement for `Phi_n` — real analytic on a complex tube
  `U_sigma(K)` of the real set `K`, `sigma` a fixed power of `d`.
- **S4a**: `||Z||_{C^9} <= C_n d^(-(beta0 + beta1 n)) p^n` on the arc, `beta1 = 0`, plus the
  near-identity bound `||Phi~_n - id||_{C^9} <= C p^6 d^(-beta0')`, all constants free of
  `d`, feeding the contract ledger `b0 = beta0 + 27 beta1 + 27` (`beta0 = beta0' = 9`,
  `b0 = 36`).
- **Reality** of the generators; and a **second-agent soundness check** of the whole.

The contract states S4a as `eps := ||Z||_{C^9} <= C_n d^(-(beta0+beta1 n)) p^n`
([r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) lines 221,
383); its ledger is `b0 = beta0 + 27 beta1 + 27` (lines 102-107, 273-274). **Strict closure**
means a second agent checked the whole argument sound, with no `sorry`, no join made only by
reading, no open reduction, and no missing case.

## 2. Verdict

**closed = false.** The conjunction of the round-4 leaves does **not** close the core, and
it does not merely leave it open: the round-4 refutation cluster proves the S4a clause **as
originally stated** (the `p^(n-3)` clocked remainder and the `p^6` near-identity displacement)
is **false** for the contract's reduced-action chart. The corrected statement `S4a'` is
proved-conditional, not proved, and rests on two inherited hypotheses (`H1`, `H2`) that are
open at their sources plus one read identification. Every one of the six clauses above is
still open or refuted:

| Clause | Round-4 status |
|---|---|
| D1 | proved-conditional on the relative-branch → Schwarz → relative-Cauchy chain (reads) |
| D2, D3 | exact algebra, but premises read |
| D4 + S1/S2 | the S1/S2 repair (reverse-time Gronwall) is still unwritten |
| N0 | **false as written**; only a corrected forward statement on `sigma <= sigma_F d` and an inverse `(I)` survive |
| S4a `p^(n-3)`, `p^6` | **refuted**; corrected to `p^(n-5)` (reindex `n+5`) and `p^4` |
| Reality | proved-conditional on five read joins |
| Second-agent check | absent for every k1 leaf |

This matches H-ROUND3 ("none of k1 to k9 is closed", k1 "N0 false as written; S1/S2 repair
unwritten; constants uncollected"). The round-4 work sharpens the S4a verdict from
"conditional" to "the original statement is false".

## 3. Strategies tried, and their outcomes

### 3.1 Strategy A — prove the two-power cancellation — REFUTED
Leaves: [invariant-kernel](h4-k1-data-invariant-kernel.md),
[v-row-cancel](h4-k1-data-v-row-cancel.md),
[v-displacement-p6](h4-k1-data-v-displacement-p6.md),
[v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md).

The rescue assumed the leading `v`-row coefficient is a function of `(K,Lambda)` alone and is
therefore killed by the fast average, restoring `p^6`. The exact chain rule
`{v,F}_p = (dv/dLambda){Lambda,F}_p` with `dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1`,
`A'(Lambda) = -rho(K+Lambda^2)/(2 Lambda^2) != 0`, shows the opposite: a function of
`(K,Lambda)` is a **fixed point** of the fast average (retained, not removed), and the only
normal-form freedom (adding a fast-invariant generator) shifts `{Lambda,G_s}` by a mode-0
term, so a nonzero fast mode cannot be cancelled. For the actual order-six generator the
`Lambda`-row is the resonant fast mode 2 at `p^7`, giving `v`-row `p^4`. **Outcome: the
cancellation does not exist; the branch is decided against the contract's `p^6`.**

### 3.2 Strategy B — re-base on scaled Cartesian variables — REDUCED
Leaves: [cart-clock-cancel](h4-k1-data-cart-clock-cancel.md),
[cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md),
[cart-displacement](h4-k1-data-cart-displacement.md),
[ledger-rebase](h4-k1-data-ledger-rebase.md),
[consumer-cart](h4-k1-data-consumer-cart.md).

The idea: transport is what introduced the `d^-9` and the two-power loss, so prove the
remainder and displacement directly in scaled Cartesian variables on the d-free relative tube,
getting `beta0 = 0` and `b0 = 27`. **Outcome: reduced, not proved.** The plain Cartesian `C^9`
is d-free (`beta0 = 0`), but the consumers (CL_W's `eps`, H41's A5') use the **chart** `C^9`,
whose `theta`/`t` directions are `d`-scaled, so `b0 = 27` is not reachable through the
contract; the ledger is `28 <= b0 <= 36`. This route does not close S4a and does not reach
the consumers.

### 3.3 Strategy C — carry the obstruction; re-base the contract — PARTIAL
Leaves: [quadrupole-v-coeff](h4-k1-data-quadrupole-v-coeff.md),
[reindex-n5](h4-k1-data-reindex-n5.md),
[contract-correct](h4-k1-data-contract-correct.md),
[no-weaker-theorem](h4-k1-data-no-weaker-theorem.md),
[h41-survival](h4-k1-data-h41-survival.md),
[beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md).

This is the honest outcome: state the true exponents, carry the refutation to the contract,
and record what survives. **Outcome: the corrected `S4a'` and the reindex `n+5` are
proved-conditional; the `b0 = 36` d-ledger survives as pure `d`-arithmetic; REM_C8 and
KAPPA_o1 do **not** follow and are re-attributed; H41 survives with corrected thresholds; H44
survives only via route B; H6 is not closed.**

### 3.4 The majorant / one-shot route — superseded, and inconsistent with the refutation
Leaves: [majorant-s4a](h4-k1-data-majorant-s4a.md),
[majorant-data](h4-k1-data-majorant-data.md),
[majorant-generator](h4-k1-data-majorant-generator.md),
[majorant-single-flow](h4-k1-data-majorant-single-flow.md),
[majorant-arc-chart](h4-k1-data-majorant-arc-chart.md).

`majorant-s4a` claims the **original** S4a: `||c X_(Z_(n+3))||_{C^9} <= C_n d^-9 p^n` and
`||Phi~_(n+3) - id||_{C^9} <= C p^6 d^-9`, with the join "JC transfers the same count to the
contract chart" (line 304). Its section 5 table lists `tau, Lambda, m, nhat, ev, ehat, theta,
inner` — **it never computes the contract's reduced action row `v`** — and it relies on the
join `JC`, which [angle-s4a](h4-k1-data-angle-s4a.md) section 1 and
[cart-s4a](h4-k1-data-cart-s4a.md) refute. `contract-correct` section 8 states this explicitly:
"the `p^(n-3)`, `p^6` claim of majorant-s4a is false for the contract's reduced-action row, for
the reason its Cartesian rows never examine `v`." **Outcome: superseded and, as written,
false; it is not a competing proof of the core.**

## 4. Refutations and their parent consequences

1. **N0 is false as written** ([r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md)
   section 3): counterexample A (`tau-hat` derivative of order `rho k0 sigma/(|y|(1+sigma)d)`,
   order `d^-1`), counterexample B (a real radial orbit with `Lam = |Y' x V'| = 0` inside
   `R_sigma` for `d <= sigma^2 rho k0^2/(2 Lambda_0^2)`, so `m`, `c` and the chart are
   undefined), counterexample C (the `theta` inverse Jacobian `1/(1-e) >= rho k0^2/(16 d
   Lambda_+^2)`). Consequence: only the forward statement on `sigma <= sigma_F d` and the
   inverse `(I)` on a fixed chart tube survive; `D1`/`S4a` use `(I)`, and in the absolute
   Cartesian tube `s = 1` for all variables. The consumer
   `r2-g2-normal-form-domain-contains-arc` is satisfied only through this correction.
2. **S4a `p^(n-3)`, `p^6` is false** ([cart-s4a](h4-k1-data-cart-s4a.md),
   [angle-s4a](h4-k1-data-angle-s4a.md), [invariant-kernel](h4-k1-data-invariant-kernel.md),
   [no-weaker-theorem](h4-k1-data-no-weaker-theorem.md)): the clocked remainder of weight `a` is
   `O(p^(a-5))` and the near-identity `v`-displacement is `p^4`. The loss is the exact `p^-2` in
   `v = (C - sigma p)/p^2`; it is intrinsic to the chart, not an artefact of an estimate.
   Consequence: `S4a'` = `||Z_(n+5)||_{C^9} <= C_n d^-9 p^n`, `||Phi~_n - id||_{C^9} <= C p^4
   d^-9`, `beta0 = beta0' = 9`, `beta1 = 0`. The `d`-ledger `b0 = 36`, `b1 = 0` is untouched
   (the deficit is a pure `p`-power). The contract's internal order moves `N+27 -> N+32`,
   which is `d`-free and invisible downstream.
3. **The `beta0` symbol conflict** ([beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md)):
   the d-free leaf's `beta0 = 0` is the `d`-slope of its relative sup-norm constants; the
   contract's `beta0 = 9` is the chart `C^9` `d`-power. They are different objects; the
   contract's `9` is right and `b0 = 27` is wrong. But `beta0 = 9` is only an **upper bound**
   from the nine-derivative Cauchy count; the available two-sided statement is `1 <= beta0 <= 9`,
   hence `28 <= b0 <= 36`, and the contract takes the safe `36`.
4. **REM_C8 and KAPPA_o1 do not follow from the `p^4` displacement**
   ([contract-correct](h4-k1-data-contract-correct.md) sections 6, 7): the `(a_R, B_R) = (4, 19/2)`
   of the previous attempt is the **centred-chart** value; the contract's physical REM_C8
   `d`-power is left open. `a_o = 4` is a reading of note 184 by analogy, not a derived exponent.
5. **The chart `C^9` and the Cartesian `C^9` are not d-equivalent**
   ([consumer-cart](h4-k1-data-consumer-cart.md), [ledger-rebase](h4-k1-data-ledger-rebase.md)):
   the `theta`-direction Jacobian `|dV/dtheta|/|V| = 1/(1-e) >= c/d` makes the chart `C^9` carry
   `d^-9`, so Strategy B's `b0 = 27` is unreachable. The exact chart exponent is open in `[1,9]`.

## 5. Verified unconditional results

Genuine, but none of them about the actual normal form:

- The exact reduced-action Laurent form `v = rho(K-Lambda^2)/(2 Lambda) p^-3 - (1/(2 rho Lambda)
  + sigma) p^-1` and `dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1` with `A' != 0` everywhere
  (exact rationals; invariant-kernel, angle-s4a, cart-s4a, v-row-cancel all agree). **I re-derived
  this by hand and confirmed it.**
- The valuation law `val({v,F}_p) = val({Lambda,F}_p) - 3`, exact, mode-agnostic.
- The quadrupole `psi_6 = gamma(3(N.q)^2 - q.q)/(2|Y'|^3)` derived from note 95's interaction
  (dipole cancels, quadrupole coefficient `nu`), checked exactly.
- The order-six `Lambda`-row `(3 gamma/(4 rho)) p^7` (mode 2) and the `v`-row `p^4` with a
  generically nonzero coefficient on a dense open subset of the arc; `|Delta v| >= (3 gamma/16) p^4`
  on a one-parameter rational arc family with `tau = d` fixed and `p -> 0`.
- The ledger arithmetic `b0 = beta0 + 27 beta1 + 27 = 36`, `b1 = 0`, `P3: p <= c d^(12/(n-3))`,
  `P4: p <= c_N d^(36/N)`.
- The pointwise clock cancellation `|c| |y|^-3 <= C(L, Lambda_-, r0) |p|^-3` with no power of `d`
  (cart-clock-cancel), and the plain Cartesian `C^9` is d-free (`beta0 = 0`, cart-c9-cauchy /
  cart-displacement), conditional on the inherited H1.
- The `C^9` Cauchy count `beta0 <= 9` (nine chart coordinates, at most one `d^-1` each).

## 6. Remaining mathematical blockers

These are open mathematical statements, not technicalities.

1. **The S4a statement itself is unresolved in corrected form.** `S4a'` (`p^(n-5)`, reindex
   `n+5`, `p^4`) is proved-conditional on `H1` and `H2`; the original `p^(n-3)`/`p^6` is false.
   The core asked for the original; it cannot be supplied.
2. **`H1`** — the d-free weighted induction `|Z_a| <= C_a p^a |y|^-3` on the anisotropic
   Cartesian tube with derivative bounds. Open at its source
   ([r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md)), which
   carries a **gap in hypothesis S**.
3. **`H2`** — direction `(I)` of the inverse outer Kepler chart on the arc tube and its
   `Lambda` band. Its constants are inherited, not collected; its forward direction is refuted.
4. **The S1/S2 repair is unwritten.** The saturated-tube leaf gives only `S_sigma` inside
   `T_(C sigma)` with a Hermitian norm and possibly different inner centre; S1 (same-centre
   invariance) and S2 (nested same-centre Cauchy) are assumed, not proved. The one-line
   reverse-time Gronwall `g_-t = g_(2 pi - t)` with inner widths `a_q/C`, `a_u/C` and start
   `delta0/C` is named but not written.
5. **N0 as originally stated is false**; the corrected chart and its constants `C_F, C_I,
   sigma_F, sigma_I` are named but not collected, and the J3 `Lambda` band on `K` is unproved.
6. **`JQ` / `NF-IDENTIFICATION`** — the identification `Z_6 = -(Psi - <Psi>)` and the outer
   bracket identity are **read** from h21/note 183, not re-derived. The refutation of the actual
   remainder is conditional on this one read.
7. **Reality of the generators** rests on five read joins (R-Psi, R-I, R-g, R-pi, I5) plus the
   join that real tube points lie in the data domain `U`.
8. **`beta0 = 9` is an upper bound, not a value** (`28 <= b0 <= 36`); sharpness is not proved.
9. **No second-agent check of any k1 leaf.** The only independent reviews are of the arc
   interface alone, and both returned "gap; not strictly closed".
10. **One program fails:** `h4-k1-data-angle-regularized-atlas.chem.py:147` —
    `TypeError: unsupported operand type(s) for ** or pow(): 'dict' and 'int'`.

## 7. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

- `uv run chemlean` on all 31 `h4-k1-data-*.chem.py`. **30 exit 0**; one exits 1
  (`angle-regularized-atlas.chem.py:147`, `TypeError`). Every central refutation leaf runs:
  `angle-s4a` (10 theorems), `cart-s4a` (10), `invariant-kernel` (23, 2 sorry),
  `v-displacement-p6` (17, 2 sorry), `quadrupole-v-coeff` (14), `reindex-n5` (13),
  `contract-correct` (18), `no-weaker-theorem` (14), `v-row-cancel` (13),
  `v-laurent-firstintegral` (17), `cart-clock-cancel` (15), `cart-c9-cauchy` (17),
  `cart-displacement` (10), `ledger-rebase` (12), `consumer-cart` (10), `h41-survival` (13),
  `beta0-ledger-reconcile` (13), and the five `majorant-*` (8 to 15).
- `uv run chemlean --sorries` on the central leaves lists exactly the shared reads: `H1`, `H2`,
  `JQ`/`JC`/`NF-IDENTIFICATION`/`ACTUAL-NF-STRUCTURE`, `OUTER-BRACKET-BETA`, plus the refutation
  leaves' `S4a-RESCUE` (declared impossible) and the textbook `ANALYSIS`/`SMOOTH-FLOW`. The
  outputs match the printed lines in the `.md` files.
- I re-derived by hand, and confirmed against the programs: the Laurent form of `v` and
  `dv/dLambda`; the chain rule and the two-power loss; the quadrupole and the mode-2 `p^7`
  `Lambda`-row; the `p^4` `v`-row; and the `b0 = 36` ledger. I read `majorant-s4a`, `angle-s4a`,
  `cart-s4a`, `invariant-kernel`, `contract-correct`, `no-weaker-theorem`, `reindex-n5`,
  `quadrupole-v-coeff`, the contract, and the r3 dependencies in full.
- Full-repo `ruff`, `pytest` and `general_theorem --sorries` were **not** run (they belong to
  the final judge). No float run is used as proof. Only this file was written; nothing was
  committed.

## 8. One precise highest-value next step

**Prove `H1` (the d-free weighted induction on the Cartesian tube) and `H2` (the corrected
inverse outer chart with its collected constants), and discharge the S1/S2 reverse-time
Gronwall — then the corrected `S4a'` becomes unconditional in the `p`-power and the `d`-power
separately.**

Why this step: the `p`-exponent is already settled (`p^(n-5)`, reindex `n+5`, `p^4`, and the
refutation of `p^(n-3)`/`p^6` is exact algebra); the `d`-exponent is the only part still
inherited, and it is exactly `H1` (the d-free constant `C_n` and the domain) plus `H2` (the
`d^-9` chart Cauchy count and the `Lambda` band). Both are open at their sources, and the S1/S2
repair is the single unwritten join that `H1` needs. Concretely: (1) write the reverse-time
Gronwall `g_-t = g_(2 pi - t)` on the saturated tube with inner widths `a_q/C`, `a_u/C` and
start `delta0/C`, showing S1 and S2; (2) collect `C_F, C_I, sigma_F, sigma_I` and state the
corrected chart `(I)`; (3) prove the `J3` `Lambda` band on `K`; (4) re-derive `JQ` from h21
rather than reading it, so the refutation of the actual remainder becomes unconditional. Until
then `S4a'` stays conditional, the core's original `S4a` clause stays refuted, and the core
stays **not closed**. Note that even this does not close the core as *originally* stated: the
original `S4a` (`p^(n-3)`, `p^6`) is false and cannot be proved; the core must be re-based on
`S4a'` first.
