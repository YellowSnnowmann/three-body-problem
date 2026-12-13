# CORE-H-k3-twist: the strict judge's verdict on the differentiated twist error

Judge's report on the round-2 core `k3-twist` (the sorry I2), after reading the
actual h4 and r3/r2 files and running chemlean on every program. Nothing here
trusts the workflow JSON; every statement below was checked against the file text
and the chemlean output.

**Repair update, 2026-12-13.** The exact weight-class obligation in
`h4-k3-twist-ext-poisson-weight-class` is now independently **strict**:
note 52 s.2-3 is re-derived in its section 8, and the independent recheck
found no remaining join inside that claim. Its conditional section-12
corollary is outside the strict claim. This closes one leaf only. The core
and its assembled parent remain open, so the historical verdict below is
unchanged. The old statements below that this leaf merely reads note 52 and
has no second-agent review are superseded for that exact obligation.

**Verdict: `closed = false`.** The conjunction of the h4 leaves does **not** close
the original core under the strict rule. The mathematical resolution is honest
(the two forms are a chart dichotomy, not rival bounds, and no true counterexample
exists), and a large unconditional algebraic core is established. But the
load-bearing analytic pivot and the entire N185-3/N185-4 chain are still **read**,
the parents are **not** re-based, and **no second agent has checked the assembled
argument**. Every one of the fifteen h4-k3-twist leaves disclaims strict closure in
its own status line.

## 1. The exact original obligation

> Fix the relative error, together with its first eight `(j,z)`-derivatives with
> constants free of `p` and of `d`, of the F-omitted circuit-map twist `p^3 omega`
> and return time `p^3 T` of H6 (band `d <= t <= 6d`, `j = t/d`, centred action
> `t = (I - I_inf)/p^2`, `|E + 1/2| <= eta p^2`, `|c| <= 1/2`), uniformly for
> `0 < d <= d0` and down to `d = exp(-a/p^3)`; decide whether that differentiated
> error is `O(p^4 + p^2 d)` or `O(p^4/d)`; and along with it prove the correlated
> physical-chart return-time remainder
> `|Rem| <= C Omega_0(t_B)(p^3 d^{-1/2} + p^4/d)` (the contract's C0), its `C^8`
> form REM_C8, the p0-ledger entries (i) `2 C_B p^4 <= d` and (ii-b) TWIST-ERR
> `C(p + p^4/d)`, so that H64's width exponent and the p0 ledger are fixed.

Five deliverables: (1) the differentiated error of `p^3 omega` and `p^3 T`;
(2) the decision `O(p^4+p^2 d)` vs `O(p^4/d)`; (3) contract C0 and REM_C8;
(4) p0-ledger (i) and (ii-b); (5) H64's width exponent and the p0 ledger.

## 2. What is unconditionally established (chemlean-checked algebra + standard hand identities)

These do **not** rest on a read of a note. They are the honest, reusable core.

* **Exact Kepler identities** `1 + e cos psi = (1-e^2)/(1-e cos E)`,
  `1/W = (1-e cos E)/(1-e^2)`, `1 - e cos E >= 1 - e > 0`, and the **exact
  return-time density** `p^3 dt/dE = K (rho/(2D))^{3/2} (1 - e cos E)`, a
  **negative** `d`-power `-3/2` with `K`-power `-1/2` (leaf
  `h4-k3-twist-eccentric-anomaly-integrand`, chem 15 theorems). Integrating gives
  `p^3 T = 2 pi K (rho/(2D))^{3/2}` = the outer Kepler period.
* **The literal `K/I^3` in `T` is false.** `T = 2 pi I^3 omega` (from
  `dlambda/dt = dH0/dI = 1/I^3`), so `I^3` cancels in the return time. Correct form
  `p^3 T = 2 pi K (rho/(2D(t)))^{3/2}(1+R)`. The `K/I^3` prefactor is right only for
  the turns `omega`. (chem `the_literal_prefactor_with_the_action_cube_in_the_time_is_false`.)
* **Exact benchmark scalar** `c(t) = P(D(t))/Omega_0(t) = I^{-3}(t/D)^{3/2}
  = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}`, exact; value `1 + O(p^2(d+eta))`,
  `j`-derivative `dc/dj = -(3/4) I_inf^{1/2}(...)^{-5/2} p^2 d = O(p^2 d)`; the
  `p^2 eta` is a constant shift of `I_inf` and has **zero** `(j,z)`-derivative.
* **Exact chart-shift identity** `p^2 (D_B - D) = U + F + rho(B - B_phys)`, i.e.
  `D_B = D(t) + p^4 Theta` with `Theta = (gamma/2) W0^3 (1 + O(p^2)) > 0` at a
  periapsis section. The physical-chart `x = p^4 Theta/D` is comparable to `p^4/d`
  from above and below; the twist ratio is exactly `(1+x)^{3/2}`, squeezed by
  `1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x + (3/8)x^2`.
* **Weight algebra (the pivot's algebra).** In note-52 chart 1 the exterior Poisson
  tensor has fixed `xi`-weights (row `xi`: 2, sphere and scaled-momentum rows: 1,
  inner rows: 0), so `{F,G} in W_{a+b+1}`; the class `W_3 = {F = xi^3 f}` is preserved
  by bracket, inner average `A`, generator `chi`, Lie pullback `P_v` and the halving
  recursion. **No operation manufactures `xi^{-1}`.** (leaf
  `h4-k3-twist-ext-poisson-weight-class`; the tensor's Jacobi identity and the
  factorization `{xi^3 f, G} = xi^3 q` are machine-checked.)
* **Base divisibility `BASE-DIV` is proved** (not read): with the pair potential
  `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`, the monopole sums to
  `alpha+beta = 1` and the **dipole cancels exactly** (`alpha beta - beta alpha = 0`),
  so `Psi = lambda r^2/R^3 h = xi^3 (lambda r^2 p^6 h)` with `R^{-3} = (p^2 xi)^3`.
  Had the dipole not cancelled the leading term would be `O(p^4 xi^2)` and the pivot
  would fail. (leaves `h4-k3-twist-centred-twist-c8` s.4, `h4-k3-twist-mixed-rate-gronwall`
  s.2.1, `h4-k3-twist-ext-poisson-weight-class` s.10; chem `the_dipole_coefficient_of_the_two_offsets_cancels`.)
* **Division-free energy root.** `G(d1) := d1(2 e0 + delta) + S^3 v = 0` with
  `S in [1/2,3/2]`, slope `>= 3/2`, no division by `W0`; `e - e0 = p^4 W^3 g`,
  `W = W0(1 + p^4 W0^2 k)`, `g,k` `C^8`-bounded free of `p,d` (leaf
  `r3-k3-twist-N185-4-all-orders`, given U-A, CHART, IFT, FLOW).
* **Frozen-Kepler estimates** `W_f >= c d` (h63 3a) and `D^k(1/W_f) = O(1/W_f)`
  through order 8 (h63 3c), now proved by hand from `D^i W_f = O(d)`
  (`h4-k3-twist-centred-twist-c8` s.8).
* **Band dichotomy.** Above the floor `d >= 8 M p^4` the two bands nest in each
  other's `[d/2,7d]` window and the chart `Phi = T o N` has slope `ds_B/ds = 1 + O(p^4)`
  for **every** `d` (the `1/d` in `d_s = (1/d)d_t` cancels the `d` in the shift; no
  non-monotonicity). Below `d < p^4 theta_m/12` every point of the physical band maps
  to centred `t < 0`, disjoint from H6, and the contract's C0 step
  `|B - B0|/|B0| <= 1/4` fails (relative drift `>= 1/2`). The model-slope mismatch
  against `Omega_0(t_B)` is at least `(5/12) theta_m p^4/d` and is attained.
  (leaf `h4-k3-twist-band-dichotomy`, `r3-k3-twist-band-recentering`.)
* **The exact chart shift gives the whole answer.** `f(D_B)(1+x)^{3/2} = f(D)` for
  `f = C0 D^{-3/2}`: the "dichotomy" is a single algebraic identity, not two facts.

## 3. The strategies and their outcomes

**S1 (fixed-tube weighted normal form).** Prove `xi^3` divisibility and the centred
`C^8` twist/return time. Outcome: the base case and the weight-preservation are
proved (section 2), the divided root is division-free, and `(CS1)`/`(CS1')` are
assembled — **conditional** on `CHART`, `SIZE-ROWS`, `AVG-52`, `KEP-mean`, `G6`
(leaf `h4-k3-twist-centred-twist-c8`, 5 sorries) and on `TUBE` / `NF-MAJORANT`
(leaves `h4-k3-twist-umean-chg-table` 1 sorry, `h4-k3-twist-fixed-tube-majorant`
"proved; not strictly closed"). The mixed-rate Gronwall and the `C^8(j,z)` circuit
functions are proved (`h4-k3-twist-mixed-rate-gronwall`), given nine reads.

**S2 (Hamilton-Jacobi two-point action).** Read `T` and `Delta lambda` off one
generating function. Outcome: the identity `T = d sigma/dE`, `Delta lambda = -d sigma/dI`
is sound; the correct scalar is the **tidal remainder** `Wred = sigma - I Dlam - 2 pi J`,
not `sigma = W - 2 pi I` (both `sigma - 2 pi I` and `sigma - 2 pi I - Phi_K` are
**false**); `(CS1)`/`(CS1')` are recovered with the relative error `O(p^4 d^{1/2}) <= O(p^4)`
(leaves `h4-k3-twist-hj-action-regularity` — verdict "gap" on its own central
`C^9` claim, now repaired via a fixed-limit eccentric-anomaly integral —
`h4-k3-twist-first-variation-boundary`, `h4-k3-twist-kepler-factoring`,
`h4-k3-twist-action-p4-preservation`). The route is **not independent**: its content
is the same no-`1/W` input U-A/N185-3 as S1.

**S3 (eccentric-anomaly regularization and parent re-basing).** Remove the apocentre
singularity by the real Kepler change of variable. Outcome: the **exact** density is
analytic in `E` with no `1/W` pole, and the `E`-density pointwise relative error is
`O(p^4/d)` near periapsis (a correction to the first pass's `R_E = R_psi`; correct
identity `R_E = R_psi + Q`, `Q = O(p^4/d)` near periapsis), while the **integral**
(return time) is `O(p^4)` because the `E`-weight `~ d` cancels. The route can
**confirm** but not **decide** the pole question (it is equivalent to the note-185
`xi`-factor). The parents are stated re-based but **not applied**
(leaf `h4-k3-twist-parent-rebasing`, 13 sorries; `SHARP-P4` open).

## 4. Refutations, and their consequences for the parents

All refutations below are carried through in the files; none overturns the core
dichotomy. They are corrections of earlier *intermediate* statements.

* The stated eccentric prefactor `K^{1/2}(1-e^2)^{1/2}` (a positive `d^{1/2}`) is
  **false**; the true density is `K(rho/(2D))^{3/2}(1-e cos E)`, `d`-power `-3/2`.
  The parent must not use the old form.
* The identity `R_E = R_psi` is **false** for the two orbits' own `E`-densities;
  `R_E = R_psi + Q`, `Q = O(p^4/d)` near periapsis. The parent never needs `R_E`,
  so no parent conclusion changes.
* The literal `p^3 T = 2 pi (K/I^3)(rho/(2D))^{3/2}(1+R)` is **false** (`I^3` cancels).
* The round-3 S2 intermediate `HJ-REG` about `sigma` (and its transfer
  `Prop 6.1`/`Cor 6.2`) is **false**: `sigma` contains `Phi_K = Theta(p^{-1}d^{-1/2})`,
  so no `d`-free `C^9` bound on `sigma` exists; the correct object is `Wred`.
* The first pass's "correction C-Q" (`q0 = 1 + O(p)`, `Theta` exponent `p`) is
  **false**; `q0 - 1 = O(p^2)` sharp, matching note 183 s.2.
* N185-3's `z' = p^3 g_z` is **false** for the spin row `v` (rate `p`).
* The p0-ledger `p0(d) = c d^{1/4}` and "the disagreement no longer matters" hold in
  the `t_B` chart **only**; the range `exp(-a/p^3) <= d < C_B p^4` has no p0 ledger
  unless re-based.
* **Parent consequence.** h41 (B), contract C0/REM_C8, the p0-ledger entries (i)/(ii-b),
  TWIST-ERR and H64 as written (in `t_B`, with `4 C_B p^4 <= d`) do not reach
  `exp(-a/p^3) <= d <= p^4 theta_m/12`: this is a **vacuous chart**, not a weak proof.
  They must be re-based on the centred `t`, not merely relabelled. H64 additionally
  needs `a(B - 3/2) < b0` beyond note 185's `a(B + J + 10) < b0`.

## 5. Remaining mathematical blockers (not generic suggestions)

1. **The pivot's preservation machinery is read.** `TENSOR-52` (note 52 s.1), `AVG-52`
   (note 52 s.2-3: the definitions of `A, chi, P_v` and the halving recursion) and
   `TUBE`/`NF-MAJORANT` (the fixed analytic tube, Cauchy estimates, contraction
   constants) are **read**, not derived. Every S1 leaf reads them
   (`h4-k3-twist-centred-twist-c8` 5 sorries; `h4-k3-twist-umean-chg-table` 1;
   `h4-k3-twist-mixed-rate-gronwall` 9; `h4-k3-twist-ext-poisson-weight-class`
   Lemma R reads note 52 s.2-3). `h4-k3-twist-fixed-tube-majorant` claims to prove
   the analytic part but is "not strictly closed (no independent reviewer)".
2. **U-A's exact size is read (`SIZE-MAJORANT`).** The `p^12` mean defect and the
   `C^10`/`C^11` fixed-tube bounds come from note 52 s.3's halving-recursion size
   estimate, read. The leaves prove the `xi^3`-divisibility and the `p^6` leading
   coefficient only.
3. **N185-3 and N185-4 rest on reads.** `r3-k3-twist-N185-3-smooth-slow-flow` and
   `r3-k3-twist-N185-4-all-orders` are conditional on U-A, CHART, RATES, KIN, IFT,
   FLOW. The centred `(CS1)` uses SLOW (=N185-3) at `C^8`; SLOW is read from note 185 s.3.
4. **G6 is read.** The F-restoration (note 185 (6)) and its exponential rate
   `NOTE52-S3` (`b0 = ln2 p^3/(4 mu)`) are the one irreducible analytic premise
   (leaf `h4-k3-twist-forced-action-tail`; note 52 (3) halving iteration).
5. **The parents are not re-based.** Core deliverables (3), (4), (5) are undone:
   contract C0 is proved only for `d >= 4 C_B p^4`, REM_C8 is open, the p0-ledger
   entries and TWIST-ERR still carry the physical-chart forms, and H64's exponent
   is not fixed. `h4-k3-twist-parent-rebasing` writes the inserts but does **not
   apply** them (`PARENT-WRITE`).
6. **`SHARP-P4` is open.** The centred error being `>= c p^4` against the exact
   prefactor (sharpness) is not shown; only the `p^2(d+eta)` lower bound against
   `Omega_0`. The core needs only the upper bound, so this does not block, but the
   "settled" claim is one-sided.
7. **No second-agent check of the assembled argument.** No leaf has had its whole
   chain independently verified; the strict rule requires it. The
   `h4-k3-twist-ext-poisson-weight-class` "second-agent pass" is the author's own
   review of its own file.

## 6. One precise highest-value next step

**Write the centred-chart re-basing of the five parents as new leaves** — the
contract `C0`/`REM_C8`, the p0-ledger entries (i) `2 C_B p^4 <= d` and (ii-b)
TWIST-ERR `C(p + p^4/d)`, h41 (B), and the H64 width exponent — using the already
assembled centred `(CS1)`/`(CS1')` of `h4-k3-twist-centred-twist-c8` (with the
centred `REM_C8` `a_R = 4`, `B_R = 19/2` and the centred `TWIST-ERR C(p + p^4)`),
and state each with the centred `t` and the H6 range `exp(-a/p^3) <= d <= d0`.

This is the concrete content the original core still lacks (deliverables 3-5): the
centred statements already exist, the re-basing is a bounded rewriting, and it is
what makes the sign of the barrier result reach H6 rather than stopping at `d ~ p^4`.
It does not depend on resolving the pivot further. Strict closure additionally needs
blockers 1, 3, 4 eliminated (re-derive note 52's construction and the U-A size) and
a genuine second-agent check of the whole chain; those are separate passes.

## 7. Checks run

* `uv run chemlean` on all fifteen `h4-k3-twist-*.chem.py` and the eight
  `r3-k3-twist-*.chem.py`: every program reports `ok` or `not finished
  (N theorems; resting M on sorry, K on assumptions)`. **No theorem fails; no
  chemlean counterexample exists.**
* `uv run chemlean --sorries` confirms the sorry sets quoted above (e.g.
  `h4-k3-twist-centred-twist-c8` -> `CHART, SIZE-ROWS, AVG-52, KEP-mean, G6`;
  `h4-k3-twist-band-dichotomy` -> `N185-1, CHG, POS, SLOW, N185-4, ETA-SMOOTH, G6`;
  `h4-k3-twist-parent-rebasing` -> 13 sorries including `SHARP-P4`, `PARENT-WRITE`,
  `SECOND-READ`).
* Files read in full: `LEAF_B.md` (H/H6/H7), `H-README.md`, `H-ROUND2.md`,
  `H-ROUND3.md`, `r3-k3-twist-chart-split.md`, `r3-k3-twist-C8-centred-return-time.md`,
  `r3-k3-twist-N185-3-smooth-slow-flow.md`, `r3-k3-twist-N185-4-all-orders.md`,
  `h4-k3-twist-centred-twist-c8.md`, `h4-k3-twist-ext-poisson-weight-class.md`,
  `h4-k3-twist-eccentric-anomaly-integrand.md`, `h4-k3-twist-band-dichotomy.md`,
  `h4-k3-twist-parent-rebasing.md`, `h4-k3-twist-hj-action-regularity.md`, and the
  status/summary sections of the remaining ten h4-k3 leaves and
  `r2-g2-corrected-interface-contract.md`.
* Not run (belongs to the final judge): full `pytest`, `ruff .`, and `--sorries` on
  `three_bodies/general_theorem.chem.py`. No float run used as proof. Only this file
  was written.
