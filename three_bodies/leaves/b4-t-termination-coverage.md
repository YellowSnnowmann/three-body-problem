# b4-t-termination-coverage: T3, coverage of every rational input (escalated)

Serves node **T3** of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input"),
in the t-termination group. Inventory residual IDs covered: **r13** (t-termination coverage) and
**r27** (coverage reduction). Program:
[b4-t-termination-coverage.totum.py](b4-t-termination-coverage.totum.py).

This version **supersedes** the first pass of this leaf. The first pass proved the equivalence chain
`complete+sound on X <=> B, P, O each Sigma_1 rel X <=> one total decision program on X <=> each
kind Delta_1 rel X`, recorded the reframe, and listed the outside-H content as **three** named open
statements. That chain is cited here and **not repeated**. This pass goes after T3 itself and adds:

* **P1.** The outside-H content is a **two-horn dichotomy, not a triple**: `H0(M_c)` and "a
  Zariski-dense rational start of `X` exists" are exact logical negations, so the independent inputs
  are **two** (reduced Herman on `M_full`, and the arithmetic horn `H0(M_c)`).
* **P2.** With `X` lightface `Pi^0_1` and `V_x` computable from the start, the non-vacuity gate is
  `Sigma^0_2` and the arithmetic horn is `Pi^0_2` — both at the **bottom** of the arithmetical
  hierarchy, not merely "arithmetic".
* **P3.** The **"finite-data" principle** repeated from `r2-g9-t3-hardness-or-collapse` section 2 is
  **false as a general principle**, so it is **not** an obstruction to route (ii). A machine
  description is a finite string and injects into finite rational data (proved, checked), and a fixed
  finite machine can have undecidable finite-input behaviour (textbook). Hence the hardness route is
  **open, not blocked**; the only missing ingredient is a *dynamics-preserving* universal embedding.

## Status

**reduced.** T3 is not proved and not refuted. This pass moves the **status of one route** (route (ii)
goes from "blocked by a principle" to "open") and **corrects the bookkeeping of the reduction**
(three listed inputs, two independent ones). No complete scheme, no undecidability reduction, and no
unconditional obstruction for a named verifier class is obtained. `strict_closed = false`.

## Joins made by reading, and sources

A **join by reading** is a step no program checks. A source is **read** only if I opened it this
session; otherwise it is **quoted**, and nothing rests on its wording.

* **J-dup** (2026-12-17). J3, J1 and J2 are the same three steps as `chazy_trichotomy_on_X`,
  `flow_computable_on_X` and `escape_two_quantifiers` of `t3-necessary-semidecidability`. Both
  leaves take the same promise set `X` (`E < 0`, no hit at any `t >= 0`, no escape with positive
  limit speed; section 1 here and there), the same kinds `B, P, O`, and state the same hypotheses
  and conclusions. So the program calls those three theorems instead of holding its own `sorry`s,
  and each step is listed once in the tree.
* **J3.** Chazy trichotomy `X = B ⊔ P ⊔ O`. Was a **hypothesis** (`r2-g9-t3-chazy-partition`, read:
  status and its two textbook `sorry`s). Since 2026-12-17 `chazy_trichotomy_on_X` of
  `t3-necessary-semidecidability` (J-dup) calls the classification of `fact_what_is_left` (no
  `sorry`) and an order check; its join J3-W is in that leaf's md, section 9.
* **J5.** "`∃ w, V(x,w)`, `V` decidable" = "a program halts on `x`" (run `w = 0, 1, 2, ...`).
  **Textbook.** `sorry` `witness_search_is_semidecision`.
* **J1.** The orbit size at a rational time is a computable real, uniformly in the start. Read from
  `t3-necessary-semidecidability` section 3. `flow_computable_on_X` there (J-dup): since
  2026-12-17 it calls T2's validated Taylor integration and rests on three named `sorry`s of
  `t2-finite-checkability-of-witnesses`, open under T2 (join J1-T2 there).
* **J2.** For a start in `X` (`E < 0`, no hit), one body escapes iff a pair and a `T` have
  `r <= a`, `R >= b` for all `t >= T`. Read from `t3-necessary-semidecidability` section 3, from note 5 section 4.
  `escape_two_quantifiers` there (J-dup): since 2026-12-17 re-derived with constants from the
  checked far-body theorems of `fact_what_is_left` (join J2-W there).
* **J-S3.** `c4-t3-s3-l1-collapse-off-strata` Theorem 5. **Quoted**, from `CORE-c4-t3` section 2 and
  the citing leaves; I did **not** open `c4-t3-s3-l1` directly. For a Q-irreducible invariant stratum
  `W` with `Her(W)`: `T3-BV(W) <=> H0(W) <=> ` the hit-or-escape dovetail is total on `D(W)`. This is
  the reading that makes `Her` appear in P1's reduction.
* **J-Her.** `c4-t3-s1-l3` (**read directly**) and `c4-t3-s1-l4` (**quoted** via `CORE-c4-t3` and the
  citing leaves; not opened). The hypothesis reached is **reduced Herman on `M_full`**, the level of
  all integrals; it is *not* Herman's quoted energy-level question, and `Her` is false on the central,
  homographic and Sitnikov strata.
* **J-L5'.** Reported in `c4-t3-s2-l6` (head read by the first pass) and in
  `r2-g9-t3-parabolic-witness-L5prime`; I did **not** open either, and take it from `CORE-c4-t3` and
  the parent leaf: `V_x` is the intrinsic Q-Zariski closure of the orbit, exact and finite. This is
  the input of P2; named `sorry` `vx_is_computable_from_the_start`.
* **J-N27.** `r2-g9-t3-hardness-or-collapse` (read): the shift embeddings of notes 5 and 27 give
  **program-input** hardness only.
* **J-E** (2026-12-17). `robust_scheme_incompleteness_input_N27` is the conditional "under N27, no
  robust scheme covers the points `y_n`", which is Theorem E of `r2-g9-t3-hardness-or-collapse`
  (section 3 there, read in full). Its proof is read and checked here (section 9). It uses J5 and
  finite bookkeeping, so the theorem calls `witness_search_is_semidecision`. N27 is the hypothesis
  of the claim; nothing rests on note 27.
* **J-P1.** Definitional unpacking (P1). No program checks it; it is a comparison of the exact
  statements of `CORE-c4-t3` section 6 and the parent leaf. The program checks the resulting identity
  on every truth assignment.
* **J-P3.** The syllogism: (a) finite strings inject into finite rational data (proved in the
  program), and (b) a fixed finite machine has undecidable finite-input behaviour (textbook `sorry`
  `a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`). Together they refute the
  general principle. A hand join; no program checks the textbook step.

Sources **opened and read** this session: `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`
(g9-t3 and g10), `CORE-c4-t3.md` (full), `b4-t-termination-coverage.md` and its first-pass program,
`r2-g9-t3-coverage-reduction.md`, `t3-necessary-semidecidability.md`,
`r2-g9-t3-hardness-or-collapse.md`, `r2-g9-t3-rational-points-on-thin-sets.md`,
`t3-bounded-class-coverage-obstruction.md`, `b4-t-termination-bounded-thin-arithmetic.md`,
`b4-t-termination-coverage-parent-assembly.md`, `b4-o-oscillatory-arithmetic-t3.md`,
`b4-x-integration-t3-alternative.md`, `c4-t3-s1-l1-bounded-interior-is-nonwandering.md`,
`c4-t3-s1-l3-herman-forces-proper-varieties.md`, totum `docs/specs/language.md`.

Sources reached only **through citing leaves** (not opened): `c4-t3-s3-l1`, `c4-t3-s1-l4`,
`c4-t3-s2-l3`, `c4-t3-s2-l6` (head), `r2-g9-t3-parabolic-witness-L5prime`, `c4-t3-s3-l2`,
`c4-t3-s3-l5`. They enter only as the cited reading (J-S3, J-Her, J-L5') and the recorded refutations
of section 6.

Sources **quoted, not read**: Herman (ICM 1998), Julliard-Tosel, Bruns, Pila-Wilkie, Chazy's 1922
paper, Moore (1990), Smith (2006), GMPS 2022, notes 5, 27. Nothing here rests on any unread source;
every dynamic or arithmetic input is a named `sorry`.

No float run is used. The program is exact rational and set logic.

## 1. The statement (cited, not repeated)

A start `x` is a tuple of rationals. `G = 1`, hit distance `d > 0`. `X` is the **promise set**:
`E < 0`, no hit at any `t >= 0`, no escape with positive limit speed. `B`, `P`, `O` are the bounded,
escaping and remaining kinds; `X = B ⊔ P ⊔ O` (J3). `X` includes rational starts with **irrational**
mutual distances; the `S2`/`S3` frame is stated only for lifted-rational starts, a proper subset
(`b4-x-integration-t3-alternative` Theorem M3, read). **T3** is: there are decidable relations
`V_B, V_P, V_O` on (start, witness), complete on `X` and sound on `X`.

The equivalence chain `T3 <=> B, P, O each Sigma_1 rel X <=> one decision program <=> each kind
Delta_1 rel X` is `r2-g9-t3-coverage-reduction` Theorem A and `t3-necessary-semidecidability`
Theorem 1, and is **not** re-proved here.

## 2. P1: the outside-H content is a two-horn dichotomy, not a triple

Fix the top stratum: `M_full(c)` is the common level of energy, momentum, centre of mass and angular
momentum at the rational level `c`; write `M_c` for it. Let

```
P  :=  there is a rational start x of X with V_x = M_c        ("the non-vacuity gate"),
H0 :=  no rational start of X has V_x = M_c                   ("the arithmetic horn").
```

**Proposition P1.** `H0 = ¬P`, so `{H0, ¬H0}` is a dichotomy. Hence the outside-H content of T3 has
exactly **two** independent inputs: the dynamical input `Her(M_c)` (reduced Herman on `M_full`) and
the arithmetic input — the single statement `P` (equivalently `H0`). The first pass listed three
(namely `H0(M_c)`, reduced Herman, and "existence of a Zariski-dense rational start"); the third is a
function of the first, not a third unknown.

*Proof.* Both `P` and `H0` are built from the one predicate `V_x = M_c` on rational starts of `X`.
`H0` is the negation of the existential `P`; there is no third object. The first pass itself remarks
that "`H0(M_c)` false is exactly its existence", and yet still counts three. The frame's obstruction
(`c4-t3-s1-l3` Theorem 3, `c4-t3-s3-l1` Theorem 5) is stated **for a start with `V_x = M_full`**;
its hypothesis is therefore exactly `P`. So:

* in the `P` horn, `Her(M_c)` is the dynamical side and `H0` is vacuous-by-failure;
* in the `H0` horn, the obstruction is **vacuous** (no start to obstruct) and, by `CORE-c4-t3`
  section 4.3, the arithmetic core moves into `Z_all` (the union of the proper invariant varieties).

So `Her` enters only through the `P` horn; a claim that `Her` is needed "in general" over-counts a
`Her` that is idle unless `P`. ∎ (Program: `the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple`
checks the identity on every truth assignment of `(Her, P)`.)

**What this corrects.** The honest reduction line is:

```
T3 (off the special strata)  <=  [ Her(M_c): reduced Herman on M_full ]  AND  [ the dichotomy {P, H0} ]
```

two inputs, with `Her` used only under `P`. This does not decide either input; it stops double-counting
`H0` and its own negation.

## 3. P2: the arithmetic horn is at the bottom of the arithmetical hierarchy

**Proposition P2.** Assume (i) `V_x` is computable from the start (`J-L5'`) so that the predicate
"`V_x = M_c`" is decidable on rational starts, and (ii) the promise `X` is lightface `Pi^0_1` — the
repo's own reading of `X` (`t3-necessary-semidecidability` section 3: `E < 0` decidable, no hit and
no positive-speed escape each `Pi^0_1` from the finite witnesses `F1`, `F2`). Then the gate `P` is
`Sigma^0_2` and the arithmetic horn `H0` is `Pi^0_2`.

*Proof.* On a rational start the predicate "`V_x = M_c`" is decidable by (i). Membership in `X` is
`Pi^0_1` by (ii). So `{ x rational : x ∈ X and V_x = M_c }` is `Pi^0_1`, and `P` projects it:
`P` is `Sigma^0_2`. Its negation `H0` is `Pi^0_2`. ∎

**Reading.** So `H0` is a `Pi^0_2` arithmetic statement, not "an arbitrary arithmetic condition".
It sits strictly above the decidable sets unless it happens to collapse; by the classical facts of
`b4-o-oscillatory-arithmetic-t3` section 2 (read: a `Pi_2` set can be, or fail to be, `Sigma_1`), the
`Pi^0_2` *class* does not by itself decide the truth of `H0`. So P2 pins the complexity of the horn
without settling it. This is stated conditionally on both inputs: input (i) is the read join `J-L5'`;
input (ii) is the repo's own reading of `X` (`t3-necessary-semidecidability` section 3, the finite
witnesses `F1`, `F2`), which is a read join here, not a program `sorry`. P2 rests on no unread source.

## 4. P3: the "finite-data" obstruction is not a theorem

The first pass inherited from `r2-g9-t3-hardness-or-collapse` section 2 a **principle**: "a rational is
a finite object ... the bit that distinguishes 'witness exists' from 'no witness' is never present in
the finite data ... To read it off a finite rational the flow itself would have to *run* the `Pi_1`
search for the witness, from a finite program." The tree states it as a claim, under the name
`finite_data_cannot_hold_witness_bit` (`b4-x-integration-t3-alternative` section 5, read), and uses it
to argue that route (ii) — a many-one reduction from a known undecidable set to a rational start —
cannot exist. **P3 refutes the principle as a general statement.**

**Proposition P3.** The general principle "a fixed finite dynamical system driven by finite rational
data cannot carry the halting bit" is **false**. Hence no information-theoretic or cardinality fact
obstructs route (ii) for T3.

*Proof.* Two facts.

(a) **Finite strings are finite rational data, losslessly** (proved and checked here). The map
`encode(s) = |s| + value(s) / 2^{|s|}` sends a finite bit string `s` to a dyadic rational whose integer
part is the length and whose fraction is the value; distinct strings give distinct rationals
(program `finite_bit_strings_inject_into_dyadic_rationals`, exhaustive to length 7). So there is no
loss in storing a Turing-machine description, a finite object, as finitely many rationals.

(b) **A fixed finite machine has undecidable finite-input behaviour** (textbook; `sorry`
`a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`). A universal Turing machine is a
*fixed finite* program; `{ e : U halts on e }` is undecidable. A 2-tag system or Rule 110 makes the
"fixed local rule, finite initial configuration" reading literal.

By (a) and (b), a *fixed* finite system with *finite* input data can have an undecidable orbit
property. Therefore the principle — which predicts the opposite from finiteness alone — is not a
theorem. The program's `input_size_does_not_determine_a_fixed_rule_s_behaviour` gives the finite
shadow: for the fixed Collatz step, equal-size inputs already diverge. ∎ (Hand join `J-P3` for the
syllogism; the substantive half is the textbook `sorry`.)

**Consequences, stated precisely.**

1. **Route (ii) is open, not blocked.** UM ("a computable `M ↦ x_M` from machine codes to rational
   starts `x_M ∈ X` with `x_M ∈ B` iff `M` never halts") is not obstructed by any finite-data or
   cardinality argument. The only missing ingredient is a **dynamics-preserving** embedding: a fixed
   Newtonian three-body system whose flow *runs* a universal machine. That is an inverted dynamical
   statement (not an information statement) and it is open in both directions. So the hardness half
   of T3 is genuinely open.
2. **The specific claims of notes 5/27 are untouched.** `r2-g9-t3-hardness-or-collapse` section 2
   says the reductions *of notes 5 and 27* are shift embeddings whose symbol stream is the tape; a
   shift on infinitely many symbols is not a universal machine. I did not read notes 5 or 27 and do
   **not** dispute that. P3 refutes only the *general* extrapolation ("no finite-input system can
   carry the bit"), which the leaf states as a reason rather than as a claim about notes 5/27.

## 5. The three allowed answers, after this pass

The strategy admits exactly three forms of a complete answer. Their status:

1. **A complete scheme (T3).** Not built. By the cited equivalence chain this needs `B, P, O` each
   `Delta_1 rel X`. By P1 the outside-H content is one arithmetic dichotomy (`H0`) plus the dynamical
   input `Her`; both are open. Coverage remains open for **every** rational start off the Kepler,
   homographic and Sitnikov strata (`CORE-c4-t3` section 4.2, read).
2. **An undecidability reduction to rational starts.** **Not found — but, by P3, not blocked.** The
   tree records it as obstructed in principle (`finite_data_cannot_hold_witness_bit`,
   `b4-x-integration-t3-alternative` section 5); P3 removes that obstruction. The exact open statement
   is UM (a dynamics-preserving universal embedding).
3. **A precise obstruction for a named class of verifiers.** Only conditional: the **robust** class
   (`r2-g9-t3-hardness-or-collapse` Theorem E, under the program-input reduction N27) and the
   **semialgebraic** class (`c4-t3-s1-l3` Theorem 3 / `c4-t3-s3-l1` Theorem 5, under reduced Herman).
   Unchanged by this pass, and by P1 empty unless `P` holds (a Zariski-dense rational start exists).

So this pass **moves route (ii)** from "blocked by a principle" to "open", and **sharpens the
reduction** (three listed inputs, two independent). It does not reach any of (i), (ii), (iii).

**On hardness and lower bounds.** No lower bound for `B, P, O` on rational starts is known
(`t3-necessary-semidecidability` section 4, read). P3 says the reason is the *absence of an
embedding*, not the finiteness of the start. The lower bounds of note 5 are for program inputs.

## 6. Refuted parents, recorded as still open

The refuted "general principles" of the round each refute only themselves; none closes T3. Recorded,
with no new proof:

1. "No rational first integral implies finitely many orphans" is false (Picard VI),
   `c4-t3-s2-l3`.
2. "A zero-measure exceptional set cannot contain every rational point" is false for open sets;
   correct only for the complement of a box-and-variety accepted set,
   `r2-g9-t3-rational-points-on-thin-sets`.
3. "Herman on all strata" is false (central, homographic, Sitnikov), `c4-t3-s1-l4`.
4. "Every invariant variety obeys Herman" is false (a periodic orbit), `c4-t3-s1-l5`.
5. "`V_x = M`" never holds on the energy level; the ambient is `M_full`, `c4-t3-s1-l3`.
6. Soft routes are closed (closedness, measure, empty interior, computable frequency map do not
   decide `H0`), `c4-t3-s3-l2`, `c4-t3-s3-l1` Proposition 6, `c4-t3-s3-l5`.

## 7. Verdict

**Reduced, not closed.** What this pass adds, over the first pass of this leaf:

* **Proved (hand, re-checked as finite logic).** P1, the two-horn dichotomy: `H0(M_c) = ¬P`, so the
  outside-H content is two inputs `(Her, H0)`, not three. P3's encoding step (finite strings are
  finite rational data, losslessly) and the finite shadow that input size does not determine a fixed
  rule's behaviour.
* **Corrected.** P3, the "finite-data" principle: false as a general principle; route (ii) is open,
  not blocked. The specific shift-embedding claims of notes 5/27 are untouched.
* **Refined conditionally.** P2: with `X` `Pi^0_1` and `V_x` computable, the arithmetic horn `H0` is
  `Pi^0_2` — at the bottom of the arithmetical hierarchy.
* **Not decided.** T3 itself. Completeness is open for every rational start off the three strata; no
  hardness result for rational starts is known; the obstruction of route (iii) is conditional and,
  by P1, empty unless `P`.

**Residuals r13, r27.** `r27` (coverage reduction) is the cited equivalence chain; `r13` (coverage)
is the open completeness half, now stated as the two inputs `(Her, H0)` with `H0` a `Pi^0_2` dichotomy
horn. The parent `T` is not closed; `what_is_left_is_open` remains the sole direct `sorry`.

No `sorry` of any program in the tree is discharged. No old leaf and no `h-*`, `r3-*`, `h4-*` or
`CORE-H-*` file is edited.

## 8. Checks run

* `uv run totum three_bodies/leaves/b4-t-termination-coverage.totum.py`: exit 0; prints
  `3 theorems proved by finite search / exact check`, then the three names, then
  `11 named gaps ...`; ends `not finished (14 theorems; resting 11 on sorry)`. No theorem is false.
  The three proved theorems are exact finite checks: the two-horn identity over all truth
  assignments; injectivity of the finite-string encoding to length 7; and the Collatz-step shadow.
* `uv run totum --sorries three_bodies/leaves/b4-t-termination-coverage.totum.py` lists exactly
  eleven named gaps: `chazy_trichotomy_on_X` (J3), `witness_search_is_semidecision` (J5),
  `flow_computable_on_X` (J1), `escape_two_quantifiers` (J2), `reduced_herman_on_M_full`,
  `h0_Mc`, `vx_is_computable_from_the_start`, `no_certificate_outside_kepler_homographic_sitnikov`,
  `um_universal_machine_in_flow`, `robust_scheme_incompleteness_input_N27`,
  `a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`. None is replaced by cases.
  The first pass's separate `zariski_dense_rational_start_exists` is dropped: it is `¬h0_Mc` (P1).
* 2026-12-17 (J-dup): the program now calls the three steps J3, J1, J2 of
  `t3-necessary-semidecidability`. totum 0.6.0 `--sorries` still lists eleven gaps: the other
  eight at their lines here, and these three at lines 108, 117 and 126 of that program. `@main`
  prints one more line, `3 of them are those of t3-necessary-semidecidability, called here.`
* `uv run ruff check` and `uv run ruff format --check` on the program: both pass.
* Not run here (deferred to the final judge): `ruff`/`pytest` over the tree and `--sorries` on
  `general_theorem.totum.py`. This leaf edits no other program, so the general theorem's `sorry` list
  is unchanged.
* 2026-12-17 (round 3): `robust_scheme_incompleteness_input_N27` calls J5 (join J-E), and the
  three steps of `t3-necessary-semidecidability` are no longer `sorry`s there. totum 0.6.0
  `--sorries` lists ten: the seven named gaps here (`witness_search_is_semidecision`,
  `reduced_herman_on_M_full`, `h0_Mc`, `vx_is_computable_from_the_start`,
  `no_certificate_outside_kepler_homographic_sitnikov`, `um_universal_machine_in_flow`,
  `a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`) and three of
  `t2-finite-checkability-of-witnesses` (lines 466, 473, 614 then), open under T2 already (since
  2026-12-18: t2:471, t2:630 and p1-certified-prefix:114, the validated step that t2 calls). `@main`
  prints one more line. Check time 0.3 s before, about 49 s after: it now loads t2 (about 45 s)
  and `fact_what_is_left` (about 9 s), which the tree loads anyway.

## 9. Theorem E, read and checked (join J-E, 2026-12-17)

The claim of `robust_scheme_incompleteness_input_N27`: assume N27, that is, a computable map from n
to a program that approximates a real start `y_n` in `X`, with `y_n` in `B` iff `n` is in `S`, and
`S` not decidable (N27 makes it `Sigma_2`-complete). A robust scheme is an r.e. family of balls
`(x, e, k)`, each sound: every real start of `X` within `e` of `x` has kind `k`. Let `G` be the
union of the balls. Then infinitely many `y_n` lie outside `G`.

Proof (from `r2-g9-t3-hardness-or-collapse` section 3, checked line by line). "`y_n` is in the open
ball `(x, e)`" is a `Sigma_1` condition on the approximations of `y_n`. So `W = {n : y_n in G}` is
r.e.: search the pairs (ball, approximation) in one list (J5). When the search halts with kind `B`,
soundness and `y_n` in `X` give `y_n` in `B`, so `n` is in `S`; with kind `P` or `O`, `n` is not in
`S`. So `S cap W` and `W minus S` are r.e., and `S` is decidable on `W`. If `W` were cofinite, `S`
would be decidable: decide `n` in `W` by the search, and the finitely many `n` outside `W` by a
table. That is against N27. So `W` is not cofinite. ∎

What it uses: J5 (a `Sigma_1` search is a semi-decision, the named `sorry`
`witness_search_is_semidecision`), the soundness of the balls (a hypothesis of the claim), and that
a set which a decidable rule gets right off a finite set is decidable (finite bookkeeping). The
statement is about program inputs, not rational starts: it neither proves nor refutes T3.
