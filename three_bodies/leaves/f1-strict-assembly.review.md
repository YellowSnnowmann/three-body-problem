# f1-strict-assembly.review: independent review of the F1 assembly

Date: 2026-12-14. Independent adversarial review of
[`f1-strict-assembly.md`](f1-strict-assembly.md) for canonical parent F, child F1, in the
`h-polar-leaves` worktree. I read the exact child statement, the assembly report, the child
source `b4-f-foundations-validated-tracking.md` and `.chem.py`, the claimed dependencies, and
the chemlean composition rules. I re-ran every check the report cites. No proof, program,
ledger or report was edited; only this review file was written. Nothing was committed.

**Verdict: `strict_closed = false`, classification `math-open` — confirmed.** The report's
conclusion and its list of blockers are correct. One supporting reason in the report is
factually wrong (section 4.1 / section 8: chemlean *does* compose separate programs), but
correcting it does not change the verdict, because no strict theorem states either half of
F1 and importing the non-strict theorems carries their sorries.

## 1. Whole-statement coverage

The F1 row in `LEAF_B.md` ("Exact sign and finite tracking") is a conjunction. The report
splits it into:

- **Clause A, exact sign.** Decide the sign of `E` exactly for a valid rational start. The
  report's decomposition (zero test first, then strict sign, three distinct square-free
  radicals with rational coefficients) matches `LEAF_B.md` "D to Q" and
  `b4-f-foundations-sign-versus-critical-speed.md` section 2.
- **Clause B, finite tracking.** For every finite horizon `T` with the orbit in a compact
  collision-free subset, a validated interval/Taylor enclosure width `-> 0`. This is leaf
  (E) and the named sorry `enclosure_width_tends_to_zero_as_precision_grows`. The
  compactness hypothesis is stated, and the close-approach extension (LC/KS) is correctly
  marked *beyond* (E), with triple collision reported and not claimed. No case of (E) is
  dropped.
- **Clause C, boundary equality.** The report explicitly hedges that this may be part of the
  child's literal words or only the leaf's assigned conjunction, and treats it as open either
  way. That is the honest reading and it adds no hidden assumption.

I found no missing case in the report's decomposition. The only thing F1's neighbour F2
carries (hit or positive-speed escape search) is correctly not attributed to F1.

## 2. Checks, re-run fresh this session

All numbers reproduce the report exactly.

- `uv run chemlean --sorries b4-f-foundations-validated-tracking.chem.py` -> `not finished
  (28 theorems; resting 7 on sorry, 14 on assumptions)`, listing exactly J1..J7:
  `picard_lindelof_local_existence_and_uniqueness`,
  `the_interval_value_contains_the_range`, `taylor_remainder_with_integral_form`,
  `mean_value_theorem_for_a_C1_crossing`,
  `intermediate_value_theorem_for_a_continuous_crossing`,
  `levi_civita_and_ks_regularize_a_binary_collision`,
  `no_enclosure_rule_decides_a_transcendental_boundary_equality`.
- `b4-f-foundations-kepler-table-complete.chem.py` -> `not finished (19 theorems; resting 1
  on sorry, 9 on assumptions)`, sorry `the_critical_speed_equality_is_the_open_p2_separation_core`.
- `b4-f-foundations-multiquadratic-independence-and-sign.chem.py` -> `ok (12 theorems;
  resting 1 on assumptions)`, no sorry.
- `b4-f-foundations-sign-versus-critical-speed.chem.py` -> `ok (16 theorems)`, no sorry.
- `b4-f-foundations-span-basis-and-tower.chem.py` -> `ok (15 theorems; resting 2 on
  assumptions)`, no sorry.
- eight a7 programs `m2-g0490/g0491/g0820/g0952/g1209/g1341/g1860/g2391` -> all exit 0, no
  sorry, theorem counts 11/8/4/8/7/10/8/7.
- `three_bodies/general_theorem.chem.py` -> `not finished (10 theorems; resting 1 on sorry,
  9 on assumptions)`, one sorry `what_is_left_is_open`; unchanged.
- `uv run ruff check` on the five F1 programs -> `All checks passed!`;
  `uv run ruff format --check` -> `5 files already formatted`.

## 3. The report's dependency claims, verified

- **No registry row names F1.** `M2-STRICT-REGISTRY.md` (438 rows) has no `F1` and no
  "parent F" row; the header says "No consumer or parent is promoted by this list". Confirmed.
- **No strict row states either clause.** Keyword sweeps of the registry for `radical`,
  `square-free`, `independen`, `multiquadratic`, `enclosure`, `tracking`, `validated`,
  `width`, `flow`, `taylor`, `Picard`, `interval` find nothing that states F1's sign decider
  or tracking convergence. The only `independen` rows are H fifth-pole determinant algebra
  (unrelated); the only `validated` row is `g1200` (T1 floor data). Confirmed.
- **The eight a7 rows are scalar/box pieces, not F1's clauses.** Their registry conclusions
  confirm the report's table: `g0490`/`g0491` are the single-radical two-body `E = k - 1/r`;
  `g0820` is rational polynomial sign; `g0952`/`g1860` assume the validated box already
  contains the image (which is Clause B); `g1209`/`g1341`/`g2391` are interval/scalar
  bookkeeping. Conjoining them does not entail Clause A or B. Confirmed.
- **Clause A's obstruction is machine-checked.** `real_coefficients_break_independence`
  (program line 372) proves `(-sqrt2) + 1*sqrt2 = 0` with nonzero real coefficients, so
  "distinct square-free radicals are Q-independent" is false over the reals chemlean
  quantifies over; the multiquadratic leaf says closure needs a rational/integer type plus
  field theory (a new chemlean rule, separate PR). Confirmed.
- **Clause B is non-strict.** Seven named sorries (J1..J7) and six hand joins H1..H6 are
  listed in the leaf; J4/J5 are now explicit, not hidden. Confirmed.
- **Gap map.** `CHEMLEAN-GAP-MAP.md` tags F1 `TM OD EH PF SJ MO` and lists it under "still
  blocked by `math-open`/`other` even if filled" four times (lines 70, 76, 82, 112).
  Confirmed.
- **Inventory and audit.** `m1-micro-inventory.md` line 55: "exact sign and finite tracking;
  validated-prefix open". `B-NONH-AUDIT.md`: F1 `proved-conditional`, third strict claim
  rejected ("acceleration majorant is false for masses `(1/10,1,1)`", "no horizon totality"),
  `f-foundations` has "F1 field sign" open. Confirmed.

## 4. Correction: the composition argument is wrong

The report's section 4 point 1 and its StructuredOutput summary say: "Chemlean does not
compose separate programs... `using=` is a hint, `theorem.where()` instantiates a theorem
defined in the same file... there is no import of another `.chem.py`... a new F1 file could
only restate the needed theorems, not reuse the strict leaves' proofs." **This is false.**

- Chemlean has `use(name)`: "Check another program and return what it defines"
  (`chemlean/src/chemlean/library.py:59`; `docs/specs/language.md:213`). `public` is every
  top-level name not starting with `_` (`checker.py:55`), which includes theorems.
- The repository already composes across files. `settled_by_proof.chem.py` does
  `_motion = use("fact_the_motion_goes_on")` and then
  `return _motion.the_motion_goes_on_while_it_stays_apart()` inside its own theorem;
  likewise `_sooner = use("tree_escapes_sooner")` and `_sooner.a_yes_of_leaves_sooner_lasts()`.
  `for_ever_staying.chem.py` uses six other programs.
- Importing a theorem *does* propagate its unfinished steps: `_used` calls
  `use_theorem(..., assumed=False)` and `rest_on` adds `other.sorry` to the caller's evidence
  (`evidence.py:205,230`); `Result.unproved` includes "every step missing here, or in a
  theorem from elsewhere that a claim here uses" (`checker.py:65`). So the import is sound,
  not free.

So the report could in principle have written a consumer that `use()`s the a7 programs and
the validated-tracking program. That does not rescue F1, for two independent reasons:

1. **No importable theorem states either clause.** The eight a7 theorems are the scalar/box
   statements above; the validated-tracking program's clause (E) conclusion lives only in
   prose plus the J1..J7 sorries. Importing them cannot produce a theorem that says "the sign
   of the three-radical `E` is decided" or "the enclosure width tends to zero".
2. **Importing the non-strict theorems carries J1..J7.** A consumer resting on the tracking
   program would list the same seven sorries, so it cannot be strict.

The report's *conclusion* — no strict consumer exists, `strict_closed = false` — is therefore
correct, and its `used_micro_leaves = []` is right. But the stated reason is wrong, and this
matters: a future assembler that trusts "chemlean can't compose files" could wrongly abandon a
leaf that genuinely is composed across files. This review replaces section 4.1's claim with
the two reasons above.

## 5. Classification: `math-open`, confirmed (with the exact basis)

`strict_closed = false` is certain: two clauses, neither stated by any strict micro-leaf; the
tracking half has seven named sorries and six read joins; the exact-sign half has hand-only
field theory that chemlean cannot state. No program was written, and no fake consumer is
offered.

The label `math-open` (rather than `missing-chemlean-feature`) is confirmed by the project's
own gap map, which lists F1 under "still blocked by `math-open`/`other` even if filled" in all
four feature sections, and by the open `Z_Q` (p2 N4) carried by Clause C. A caveat worth
recording: if one reads the child as the *literal* words "exact sign and finite tracking"
only, with Clause C excluded, then Clause A looks feature-plus-hand-join and Clause B looks
textbook-plus-hand-join, which alone could be argued as `missing-chemlean-feature`. The label
`math-open` is nonetheless correct on the project's canonical reading because (a) the gap map
puts F1 beyond the named feature fills, (b) `m1-micro-inventory.md` records the
"validated-prefix open" status, and (c) the assigned derivation includes the open `Z_Q`. The
report's own hedging of Clause C is the right way to present this.

## 6. Residual findings for the parent

- **Fixed in this review, not in the proof:** section 4.1 / section 8 of the report overstate
  chemlean's isolation; see section 4 above. The proof content is unaffected.
- **The report is otherwise faithful.** All commands reproduce; all sourries, joins, and
  classifications it names are present; the `math-open` label matches the gap map; no claim
  was weakened to pass.
- **What still blocks F1:** Clause A needs a rational/integer sort plus field-theory rule and
  a machine-checked independence proof; Clause B needs ode-flow, taylor-mvt, events-happen,
  and discharge of J1..J7 and H1..H6 in a machine-checked proof (and resolution of the
  validated-prefix/horizon-totality gap); Clause C is the open `Z_Q` on rational starts.
- **Closing note:** any future strict consumer must go through `use()` and show that the
  imported theorem's sorries are gone, not assume the checked files are unreachable.
