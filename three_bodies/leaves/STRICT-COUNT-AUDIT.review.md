# Independent strict-count audit

Date: 2026-12-14. Base commit at the start of the audit: `f6ad98f`.

## Rule and verdict

The monitoring rule is stronger than mathematical soundness or independent review. A strict leaf must have **every step of its exact obligation chemlean-checked**, with no `sorry`, no read-only join, and no open reduction. A complete hand proof that passes review is **reviewed-not-strict**, even when all its hypotheses are explicit and its companion program passes `--sorries`.

**Verdict: the proposed correction is confirmed.** Remove the four hand-proof entries from the older 26 H leaves, and do not admit the new extended-cylinder Lipschitz hand proof. The scalar package and all five K7 leaves remain. I found **no further removal** among those retained leaves.

The corrected count is **467 strict leaves: 220 H and 247 non-H**.

## Exact arithmetic

At the base commit, `H-README.md` lines 50-76 contain 26 older H rows other than the scalar package, plus one scalar-package row. They are distinct rows. The original count therefore decomposes as

```text
219 pre-K7 H = 192 mechanical H + 26 older H + 1 scalar package.
```

The actual table in `M2-STRICT-REGISTRY.md` contains 439 unique `gNNNN` rows. A fresh parse found no duplicate ID, no missing `.md` file, no missing `.chem.py` file, and no executable-looking `sorry(...)` call in those 439 programs. Its branch labels recount as **192 H and 247 non-H**. Thus the registry prose saying “246 non-H” is a typo: `192 + 246 = 438`, not 439. The table itself gives `192 + 247 = 439`.

After the four older-H removals:

```text
retained older H = 26 - 4 = 22
retained nonmechanical additions = 22 older H + 1 scalar + 5 K7 = 28

H     = 192 + 22 + 1 + 5 = 220
non-H = 247
Total = 439 + 22 + 1 + 5 = 467 = 220 + 247

pre-K7 H after correction = 192 + 22 + 1 = 215
pre-K7 total after correction = 439 + 22 + 1 = 462.
```

The current pre-K7 total is therefore **462**, not 461. The earlier **461** was the 438-row checkpoint: `438 + 22 + 1 = 461`. Adding the five K7 leaves to that old checkpoint gives 466; using the actual 439-row registry gives the current 467.

`h5-extended-cylinder-lipschitz` is new and is not one of the original older 26. It contributes zero to this sum. It must not be subtracted a second time from 467.

## The five disputed entries

| Entry | Decision | Direct evidence |
|---|---|---|
| `h5-extended-cylinder-lipschitz` | **Confirm removal / non-admission.** | There is no companion `.chem.py` file. The note says at lines 7-9 that it is a reviewed hand proof, `strict_closed=false`, and that no chemlean program checks the vector calculus. Independent review does not change that classification. |
| `h4-k3-twist-ext-poisson-weight-class` | **Confirm removal.** | Its `.chem.py` lines 27-30 explicitly restrict the program to scalar/polynomial checks and leave flow existence, Cauchy, maximum-principle, inner-Kepler, Legendre and reciprocal-induction steps to hand proofs. Its markdown now says `strict_closed=false`. |
| `h4-k5-tie-clock-t-even-intrinsic` | **Confirm removal.** | Its `.chem.py` lines 18-21 says the outer-order chain rule, schematic inductions and frequency-split linear algebra are not checked and remain hand arguments. Passing finite bracket/table checks does not check the full parity and invariance theorem. |
| `h4-k8-topology-graph-separation-elementary` | **Confirm removal.** | Its `.chem.py` lines 13-15 says chemlean cannot state continuity, connectedness, openness or homeomorphism; the topology is in the markdown and only real-order algebra is checked. That is precisely a reviewed-not-strict hand proof. |
| `h6-shared-join-0-h-jacobi-canonical-two-form` | **Confirm removal.** | Its `.chem.py` lines 9-24 distinguishes the general hand coefficient identity from finite examples and determinant/mass checks. It checks no wedge product, exterior derivative, or general canonical two-form statement. |

All four older entries have programs with no `sorry`, so `--sorries` alone would produce a false positive under this monitoring rule. Any older review text still saying `strict_closed=true` is superseded by the actual unchecked scope above.

## Search for additional hand-proof entries

I inspected the program/docstring boundary for every older H row and the scalar row, rather than relying on the strict-list prose. I also inspected the five K7 programs and their integral certificates' stated use. The retained 22 older H leaves are:

```text
h5-mech-k3-k7-maj-exp
h5-mech-k3-k7-r-rate
h5-mech-k4-cn-01
h5-mech-k4-cn-02
h5-mech-k4-sa-02
h5-mech-k4-ss-01
h5-mech-k7-d07b
h5-mech-k3-f2-lower
h5-mech-k3-f2-unsquared
h5-mech-k3-k7-d09-rem
h5-mech-k3-k7-n08-linear
h5-mech-k3-k7-spin-rate
h5-mech-k4-ss-02
h6-rewrite-k3-k7-return-inv
h6-shared-join-17-h-physical-energy-lower-bound
h6-shared-join-20-h-monotonicity-g
h6-shared-join-21-h-xi4-le-xi3-correction
h6-shared-join-24-h-start-energy-band
h6-shared-join-38-h-j-telescope
h6-shared-join-39-h-j-coeff
h6-shared-join-40-h-j-lambda-bounds
h9-i-vector-tide
```

The following apparent keyword hits are not hidden hand-proof steps in the counted obligations:

* `h5-mech-k3-f2-lower` discusses square-root extraction in prose, but its exact counted obligation is the **squared** inequality. `h5-mech-k3-f2-unsquared` separately proves both unsquared bounds by checked sign algebra, taking `d >= 0` and the squared norm characterisation as explicit hypotheses.
* `h5-mech-k7-d07b` takes the radial identity as an explicit equality hypothesis and checks the scalar inference. Its twice-integrated consequence is outside the obligation. “Taken as checked” references to sibling results are not unproved read-only premises of this exact theorem.
* `h6-rewrite-k3-k7-return-inv` states the parent's rate, remainder, bounds and definitions as `given` antecedents. Its reciprocal and clock conclusions are checked; integral substitution is outside its claim.
* `h6-shared-join-20-h-monotonicity-g` does not leave monotonicity to prose. The program checks algebraic difference identities and coordinatewise monotonicity over arbitrary positive reals, then the full square bound.
* `h9-i-scalar-action-package` checks the generic scalar theorem, three route composites and the common exact-minimum theorem. The reciprocal packages and positive actions are explicit antecedents. Source, vector and consumer identifications are outside this scalar obligation, not hand steps inside it.

For K7, the actual programs for **I01a, I06a, I07a, I08a and I11a** use chemlean's checked `integral` and exact-wave rules. Their former FTC and trigonometric read joins are no longer leaf-level assumptions. The reviews' whole-turn/literal-`pi` and double-angle spelling caveats concern representation at the parent interface; they are not unproved steps in the exact integral/bound obligations counted here. Explicit `whole_turn`/window hypotheses in I11a are permitted antecedents. These are not hand proofs passing review; their mathematical inference steps are chemlean-checked.

**Additional removals: none.** This conclusion is about the requested older/scalar/K7 scope, not a fresh semantic re-review of all 439 mechanical registry rows.

## Fresh checks

The audit performed a fresh static scan of actual `.chem.py` files for executable `sorry(...)` calls. It then ran both `uv run chemlean FILE` and `uv run chemlean --sorries FILE` on every one of the 32 distinct programs in the requested older-H-plus-scalar/K7 scope. **All 64 commands exited 0.** Every `--sorries` run printed the same `ok` summary as the ordinary run and listed no `sorry` entry. There were no timeouts or failures.

The first batch repeated two rows after a concurrent edit to the index from which it had read its names. The four non-strict controls omitted by that edit were then run explicitly, and the five K7 and three slow retained programs were also reproduced explicitly. The table below is deduplicated and reports only completed commands.

| Program | Fresh result of **each** of `chemlean` and `chemlean --sorries` |
|---|---|
| `h5-mech-k3-k7-maj-exp` | `ok (3 theorems)` |
| `h5-mech-k3-k7-r-rate` | `ok (3 theorems; resting 3 on assumptions)` |
| `h5-mech-k4-cn-01` | `ok (5 theorems)` |
| `h5-mech-k4-cn-02` | `ok (8 theorems)` |
| `h5-mech-k4-sa-02` | `ok (3 theorems; resting 2 on assumptions)` |
| `h5-mech-k4-ss-01` | `ok (4 theorems; resting 2 on assumptions)` |
| `h5-mech-k7-d07b` | `ok (5 theorems; resting 5 on assumptions)` |
| `h5-mech-k3-f2-lower` | `ok (1 theorems; resting 1 on assumptions)` |
| `h5-mech-k3-f2-unsquared` | `ok (1 theorems; resting 1 on assumptions)` |
| `h5-mech-k3-k7-d09-rem` | `ok (5 theorems; resting 5 on assumptions)` |
| `h5-mech-k3-k7-n08-linear` | `ok (4 theorems; resting 4 on assumptions)` |
| `h5-mech-k3-k7-spin-rate` | `ok (4 theorems; resting 4 on assumptions)` |
| `h5-mech-k4-ss-02` | `ok (6 theorems; resting 6 on assumptions)` |
| `h4-k3-twist-ext-poisson-weight-class` — non-strict control | `ok (30 theorems; resting 6 on assumptions)` |
| `h4-k5-tie-clock-t-even-intrinsic` — non-strict control | `ok (14 theorems; resting 5 on assumptions)` |
| `h4-k8-topology-graph-separation-elementary` — non-strict control | `ok (10 theorems; resting 8 on assumptions)` |
| `h6-rewrite-k3-k7-return-inv` | `ok (6 assertions, 18 theorems; resting 17 on assumptions)` |
| `h6-shared-join-0-h-jacobi-canonical-two-form` — non-strict control | `ok (7 theorems; resting 4 on assumptions)` |
| `h6-shared-join-17-h-physical-energy-lower-bound` | `ok (8 theorems; resting 7 on assumptions)` |
| `h6-shared-join-20-h-monotonicity-g` | `ok (10 theorems; resting 9 on assumptions)` |
| `h6-shared-join-21-h-xi4-le-xi3-correction` | `ok (9 theorems; resting 7 on assumptions)` |
| `h6-shared-join-24-h-start-energy-band` | `ok (8 theorems; resting 5 on assumptions)` |
| `h6-shared-join-38-h-j-telescope` | `ok (6 theorems; resting 2 on assumptions)` |
| `h6-shared-join-39-h-j-coeff` | `ok (5 theorems; resting 5 on assumptions)` |
| `h6-shared-join-40-h-j-lambda-bounds` | `ok (16 theorems; resting 14 on assumptions)` |
| `h9-i-vector-tide` | `ok (6 theorems; resting 6 on assumptions)` |
| `h9-i-scalar-action-package` | `ok (5 theorems; resting 5 on assumptions)` |
| `h5-mech-k7-i01a` | `ok (4 theorems; resting 2 on assumptions)` |
| `h5-mech-k7-i06a` | `ok (10 theorems; resting 4 on assumptions)` |
| `h5-mech-k7-i07a` | `ok (4 theorems)` |
| `h5-mech-k7-i08a` | `ok (6 theorems)` |
| `h5-mech-k7-i11a` | `ok (6 theorems; resting 6 on assumptions)` |

The four controls are a direct demonstration that successful chemlean and `--sorries` runs do not make a hand proof strict: their programs pass while their own docstrings disavow checking the claimed analytic, topological, or general exterior-algebra steps.

No file other than this audit was edited by this review. The general theorem was not changed, and this count promotes no parent or consumer.
