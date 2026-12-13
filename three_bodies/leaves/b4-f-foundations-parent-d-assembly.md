# b4-f-foundations-parent-d-assembly: the parent D, its cover, and its three joins

Node **F** foundations / the D parent of [`general_theorem.chem.py`](../general_theorem.chem.py).
Residual ids **`f-foundations-r10`** (the parent D sorry `what_is_left_is_open`),
**`f-foundations-r50`** (the invariants read join), **`f-foundations-r51`** (the answer-set read
join), **`f-foundations-r52`** (the assembly hand joins). Kind: cross-node assembly / reduction.
Program: [`b4-f-foundations-parent-d-assembly.chem.py`](b4-f-foundations-parent-d-assembly.chem.py).

**Status: reduced. `strict_closed = false`.** This supersedes the earlier pass, which read the
assembly as an implication `(F1 and F2 and F3) => D` among independent Boolean letters and refuted
it propositionally. That refutation is correct about the letter schema and does not touch `D`'s
content. In the repository `D = F u Q u T` is a union node (the dag writes `D = (F or Q) and T`):
either way `D` **is** a truth function of `F`, `Q`, `T`. The point is that the union identity is
**bookkeeping** — it is a proof of `D` only because `F`, `Q`, `T` cover every start (the spine
[`b4-x-integration-spine`](b4-x-integration-spine.md) section 2, J2; assemble-top J3). `D`'s content
is an **effective** cover plus the clearance `C` (assemble-top J3/J4), and that content is exactly
what stays open. This leaf states the cover, splits the domain by the energy sign, and gives:

- the assigned clause fails for the right reason: the whole negative-energy leg `Q` is undecided,
  not a missing `T` letter (`T` is folded into D's own words "a finite calculation that tells");
- the corrected assembly `(F1 & F2 & F3) & Q => D` holds, and the cover is **load bearing** (a
  class outside the two legs breaks `D` even with `F` and `Q`);
- the three parent joins attacked: join (ii) mechanized as a control-flow walk over the code's
  output labels; join (iii) re-checked over every truth assignment; join (i)'s arithmetic kept and
  its **non-circularity** shown as a simultaneous induction on an abstract finite model of the
  two-claim dependency, with the exact obstruction named;
- `D` cannot close here: F1's exact-sign decider, the F3 clearance, `Q` and `T` are open, and the
  cover is a named sorry.

## 1. The frame: the union identity is bookkeeping; D's content is a cover

The assignment says "the parent D sorry `what_is_left_is_open` is assembled as `(F1 and F2 and F3)
implies D`". Two things in the repo must be kept apart:

| Reading | Formula | Source |
| --- | --- | --- |
| union node (definition) | `D = F u Q u T`, `Q = B u P u O` (dag: `D = (F or Q) and T`) | LEAF_B.md; spine J1-J2; assemble-top J1; dependency-dag section 3 |
| content (what D is) | `(F and Q and cover and C) -> D`, an effective cover and the clearance `C` | assemble-top J3/J4 |

The union reading **is** a truth function of the node letters: `(F or Q) -> (F or Q or T)` is
valid. But that schema is a tautology, and assemble-top section 6 machine-checks a counterexample
showing it does **not** entail D's content: `f = q = t = cover = True, d = False` satisfies the
schema and falsifies `(f and q and cover) -> d`. So the union identity is bookkeeping; the work is
the cover, its effectiveness, and the clearance.

The earlier pass read the schema literally and refuted `(F1 and F2 and F3) => D` by
`F1=F2=F3=true`, `B=P=O=false`, `T=false`. That refutation is correct about the letter schema — `D`
is not the letter `F` — and worthless as a claim about `D`: the repository never claims `D` is the
letter `F`. The spine says `D = F u Q u T` is a proof of `D` **because `F`, `Q`, `T` cover every
start** (J2); assemble-top folds `T` into `D`'s words and puts the clearance `C` inside `D` (J4).
So `D` is discharged by an effective cover, and the union identity alone is not the content.

## 2. The domain, the cover, and the corrected assembly

**The domain of `D`.** The parent `sorry` asks about every exact start with **energy 0 or below**,
with `NOHIT(d)` and no positive-speed escape. `F1` (the exact sign) routes by the energy sign, so
the domain splits into two legs:

| Leg | Domain classes | Source (read) |
| --- | --- | --- |
| `F_leg` | the single `E = 0` class | `F3` = `fact_what_is_left.what_is_left_at_zero_energy`; the F3 leaf's Theorem R |
| `Q_leg` | the `E < 0` trichotomy `B, P, O` | `fact_what_is_left.the_three_kinds_below_zero`; `LEAF_B.md` |

On the residual (no hit, no positive-speed escape) `F2` (a hit or a positive-speed escape) is
**vacuous**, so the F node's decision content on the domain is the `E = 0` class plus `F1`'s sign
routing. This is join J3, read from `general_theorem.chem.py`; the program does not prove it.

**Program, section 1.** `DOMAIN = {zero, B, P, O}`, `F_LEG = {zero}`, `Q_LEG = {B, P, O}`.

- `the_domain_splits_into_the_f_leg_and_the_q_leg`: the two legs are disjoint, nonempty, and cover
  the domain. (This is the cover the spine requires.)
- `the_assigned_clause_fails_on_the_negative_leg`: in the content model (`D` requires every domain
  class decided) witness `zero = true`, `B = P = O = false`: the F leg is decided, the Q leg is
  not, so `D` fails. **The failure is exactly the `Q` leg**, not a missing `T` letter. The union
  schema `(F or Q) -> (F or Q or T)` is a tautology; this theorem is about the content, not it.
- `the_corrected_assembly_holds`: `(F1 & F2 & F3) & Q => D` over all `2^4` assignments, non-vacuous.
- `the_cover_is_load_bearing_not_a_tautology`: with one class `outside` added to the domain,
  `F` and `Q` both hold and the content `D` fails. So the cover is a premise, and it is the named
  sorry `f_and_q_cover_every_start` of the spine. **This is the content reading the earlier pass's
  letter schema missed.**

**The E = 0 leg is not `what_is_left_is_open`.** The F3 leaf
([`b4-f-foundations-f3-clearance-of-parabolic-orbits`](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 8, read) proves that at `E = 0` the whole verdict is the gap comparison `m(x) > d`, and
that `what_is_left_is_open` "says nothing about the `m(x)`-comparison at `E = 0`". So the `E = 0`
leg is a *separate* open obligation carried by F3, and the parent `sorry` is the `E < 0` leg plus
the assembly. The earlier pass's sentence "D cannot close without the open F3 clearance" is right,
but for the right reason: the cover's `F_leg` **is** the E = 0 clearance, not a subset of the
parent's wording.

## 3. Join (i): the circle (`f-foundations-r50`)

**The join.** `what_is_final_is_true` uses `for_ever_parting.the_invariants_give_r_r_prime_at_most_z_u`.
The docstring says the loose-pair case uses `a_leaver_outruns_a_loose_pair_for_ever`, which "takes
as true at every moment ... the one fact that does not come from gravity, `r r' <= z u`", and that
this fact "follows from what it keeps, by `the_invariants_give_r_r_prime_at_most_z_u`".

**What the code says** (read from `for_ever_parting.chem.py`, lines 319-536):

- `_loose_claims()` returns `always, kept, nature, fact` with
  `fact = _within * _within_rate <= _cover * _spread`, exactly `r r' <= z u`.
- `a_leaver_outruns_a_loose_pair_for_ever` passes `lasts(..., always=always, never_falls=kept,
  throughout=[*nature, fact], ...)`. So `fact` is **assumed** at every moment, not shown by `lasts`.
- `the_invariants_give_r_r_prime_at_most_z_u` takes the same `_loose_claims()` and
  `_loose_constants()`, uses `always[2], kept[1], kept[3], nature[1], nature[3]`, and concludes
  `fact` from the three theorems `the_energy_that_the_leaver_leaves_the_pair_is_at_most_B`,
  `the_pair_moves_at_most_as_fast_as_the_energy_allows`, `the_cover_outgrows_the_pair`.

**Why it is a read join, precisely.** `lasts` takes claims in `using`, not theorems (the file says
so at its top, items 3 and 5, and "The circle (3)"). So the prover cannot connect the lemma to the
`throughout` assumption. **This is an obstruction, not a gap:** the mutual dependency is a *cycle*
(the lemma needs `kept`, which is `lasts`'s output; `lasts` needs `fact`, which is the lemma's
output). chemlean's `joined` chains theorems "in order" and cannot order a cycle
(`for_ever_parting.chem.py` top, item 3: "it is not joined ... as that goes through theorems in
order and this one is needed by the one before it"). Checking the cycle would need a new chemlean
rule — a `lasts` whose `throughout` is derived from its own `never_falls` — which is a chemlean PR,
not a leaf. Recasting as `repeats` is blocked too: `repeats`'s steps and claims must be polynomial
and division-free, and the real claims divide by `ahead` and `gap`.

**What the program checks.**

- `the_cover_bound_follows_from_the_pair_speed_bound`: from `r <= z`, `B, I >= 0`,
  `m (r r')^2 <= 2 (B r^2 + I r)` and `B z^2 + I z <= m u^2 z^2 / 2`, derive `r r' <= z u`
  (`m > 0`). The arithmetic core of the circle.
- `the_last_orbit_test_is_the_factor_identity`: `(q - d)(Q - d) > 0` gives the local `nearer`
  claim of `a_later_hit_is_decided_too`.
- `the_circle_is_a_simultaneous_induction_not_a_circle`: on the model `v -> 10 - v`, keeping
  `v <= 10` needs `v >= 0` and keeping `v >= 0` needs `v <= 10`; one `repeats` with both as
  `keeps` shows both at every step. Each alone is refused (`keeps=[v <= 10]` fails at `v = -1000`;
  `keeps=[v >= 0]` fails at `v = 100`). **This is an abstract finite model of the two-claim mutual
  dependency**, not a faithful model of the repository's actual `lasts` semantics: the real
  `lasts` holds its `throughout` only up to the first failure of `never_falls`, and `v -> 10 - v`
  does not encode that. It shows only that the two claims can be carried together; the real join
  stays a read join (J4) with the obstruction named below.

**Verdict.** The arithmetic is checked and the non-circularity is modelled and accepted by
`repeats`. The *real* join stays a read join, with the exact obstruction above. No gap.

## 4. Join (ii): the answer set (`f-foundations-r51`)

**The join.** `by_any_time_there_is_an_answer`'s docstring: "**Joined by reading:** that `ask` in
`any_start._search` returns only these answers." The theorem lists six: `hit`, `stay`, `part`,
`leaves` final, `leaves` not final, `together`.

**The code's control-flow graph** (read from `any_start.chem.py` lines 146-246 and
`settled_by.chem.py` `_walk`, lines 314-334):

- `what_happens_to` returns `stay` (a mirror or a fixed shape) or a first-step `hit` before the
  search;
- `_search.ask` returns `_fate("part", ...)` (all three part), `_fate("leaves", ..., False)` when
  `first` is set, `_fate("leaves", ..., within=...)` when `never_this_near` also passes, or `None`;
- `_walk` returns a `hit`, or the sample's answer, or nothing at the horizon; `_search` then
  falls back to `leaves` not final (a leaver found, no pair floor) or to `together`.

**Program, section 3.** `search_labels()` encodes exactly those nodes and edges and walks them;
`the_search_returns_only_the_six_answers` checks the terminal set **equals** the six (nothing else
produced, each of the six produced). `a_hit_before_the_time_forces_the_hit_answer` enumerates the
consistent truth table of (hit ever, hit before T) over the six — the content of
`after_a_hit_the_answer_for_a_later_time_is_a_hit`. This is a structural enumeration of the code's
labels (J5), not a check of the code.

**Two precisions.** The join names `ask`, but the theorem uses the whole `_search` output, and the
`_search` fallbacks are in the six; and the `then` sentence of `together` is from
`the_tree.chem.py` and is explicitly outside the theorem. Read-only join.

## 5. Join (iii): the hand joins (`f-foundations-r52`)

**`a_later_hit_is_decided_too`** (docstring's four hand joins, read against
`fact_the_pair_returns.chem.py` and `for_ever_parting.chem.py`): the unknowns are those of
`for_ever_parting`; `never_this_near` computes the test with `p = c - k_c`, `q' = h + k_h` over
the reaches A of `every_hold`, the third independent of the pair's position
(`the_length_from_the_energy_passes_in_the_end`); `h, c` are the pair's with `|f| <= 2 G m3 A/L^3`;
the three cases at the moment `t`, with run errors below `d / 2000`.

Program checks: `the_last_orbit_test_is_the_factor_identity`;
`the_b_n_f_split_is_exhaustive_and_exclusive` (B else N else F, two comparisons, no tie);
`in_the_non_b_cases_a_hit_is_said` (`1.002 d < 1.003 d`); `the_far_leaver_loss_tends_to_zero`.

**`above_zero_energy_the_method_ends`** (read join: "'ends' of each premise of the case split is
the same `D`; and the order of choices"). Program: `the_method_ends_case_split` re-checks
`the_method_ends_by_logic.a_kind_that_is_found_ends_it` on all `2^6` assignments — with `first` it
ends if `D or L`, without if `D or kind 3`, and the control shows that dropping kind 3 makes the
`first` conclusion fail. `a_hit_or_a_leaver_of_a_bound_pair_ends_it_case_split` re-checks the
at-any-energy version with its control. The identification of the letters with the motion theorems
is J6.

**Verdict.** Sound by reading; the arithmetic and the splits are checked. Neither join touches D's
`E < 0` core.

## 6. What D cannot close without, and the H interface

1. **The cover `f_and_q_cover_every_start`** — a named sorry of the spine; `the_cover_is_load_bearing_not_a_tautology`
   shows the corrected assembly is not a tautology without it.
2. **F1's exact-sign decider** (`f1_exact_sign_decider_is_open`) — an explicit open input atom of
   the F premise per assemble-top J2: the a1-a4 field-sign programme (a1 `sqrt_independence`, a2-a4
   the multiquadratic reduction, a6 Tarski-Seidenberg, a7 validated enclosure), carried as
   `F1_DECIDER` and not called. `F1 & F2 & F3` is the antecedent of the corrected assembly, so this
   is the premise's own open input; it is named here for the same reason F3's clearance is.
3. **The F3 clearance** (`f3_clearance_of_parabolic_orbits`, open). The `E = 0` leg of the domain.
   On the residual it is the single comparison `m(x) > d` (F3 leaf Theorem R), equivalent to r38/O1
   (a rational completely parabolic start) plus r37 (the tie `m(x) = d`). Open.
4. **`Q = B or P or O` at `E < 0`** — the negative leg. `B` needs `A, S1, S2, R, M0, M1, M2`; `P`
   needs `P1, P2, P3`; `O` needs `O1, O2, O3`. None is closed. This is D's largest missing piece.
5. **`T`** — soundness (T1), finite validation (T2), coverage of every rational input (T3, hard
   core c4). Folded into D's words "a finite calculation that tells"; open.
6. **The refuted sufficiency.** `for_ever_parting.leaves_a_loose_pair` says a yes is "one leaves
   for good, **unless two of them hit**", and `fact_zero_one_leaves` assumes no hit. So a
   positive-speed escape is **not** a NOHIT certificate, and D's `E = 0` branch cannot use it.
   This is a **parent consequence**, not a closure; no new orbit is exhibited here.

**The exact H interface, stated and not used.** `M1` has the polar band `H` as an extern node
(`LEAF_B.md`): `H` supplies an all-time diameter bound (hence a common turn margin for one inner
pair) through one energy interval. Outside `H` (equal inner masses, or outside the band) `M1` is
open. This leaf uses no `H` result: the three joins are about `what_is_final_is_true`,
`by_any_time_there_is_an_answer`, `a_later_hit_is_decided_too` and `above_zero_energy_the_method_ends`,
none of which consumes `H`. The dependency is left to the H fleet and named only as `M1`'s interface.

## 7. Sources, with read status

Read for this leaf:

- `three_bodies/general_theorem.chem.py` in full, in particular `what_is_final_is_true`,
  `by_any_time_there_is_an_answer`, `a_later_hit_is_decided_too`,
  `above_zero_energy_the_method_ends`, `what_goes_on_for_ever_is_one_of_three_kinds`,
  `what_is_left_is_open` (line 328).
- `three_bodies/for_ever_parting.chem.py`: top docstring, `_loose_claims`, `_loose_constants`,
  the three theorems of the circle, `the_invariants_give_r_r_prime_at_most_z_u`,
  `a_leaver_outruns_a_loose_pair_for_ever`, `leaves_a_loose_pair`, `never_this_near`.
- `three_bodies/any_start.chem.py` in full, in particular `_search`, `ask`, `_one_that_leaves`.
- `three_bodies/settled_by.chem.py` (`_walk`, `_advance`, `_horizon`).
- `three_bodies/the_method_ends_by_logic.chem.py` in full.
- `three_bodies/fact_what_is_left.chem.py` (the E = 0 and E < 0 classification, statements).
- [`b4-f-foundations-f3-clearance-of-parabolic-orbits.md`](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
  and its `.chem.py`.
- `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` (the f3 section),
  [`b4-x-integration-spine.md`](b4-x-integration-spine.md) sections 1-2,
  [`b4-x-integration-assemble-top.md`](b4-x-integration-assemble-top.md),
  [`b4-x-integration-fix-d-b-top.md`](b4-x-integration-fix-d-b-top.md),
  [`b4-x-integration-dependency-dag.md`](b4-x-integration-dependency-dag.md) section 3,
  `chemlean/docs/specs/language.md`, `chemlean/docs/specs/every-case.md`.

Quoted, **not read**: Marchal and Saari 1976, Chazy 1922, McGehee 1974, Herman, KAM/Siegel-Moser,
GMPS. Each reaches this leaf only through an open named sorry or a read leaf; nothing here rests
on a paper I did not read. No float run is used; every number is an exact fraction.

F1's exact-sign decider leaves (a1 `sqrt_independence`, a2-a4, a6 Tarski-Seidenberg, a7 validated
enclosure) are named in assemble-top J2 and **not read** here; this leaf names the decider as an
open input and rests on none of those results.

## 8. Program checks, exact

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-f-foundations-parent-d-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-parent-d-assembly.chem.py
uv run ruff check three_bodies/leaves/b4-f-foundations-parent-d-assembly.chem.py
uv run ruff format --check three_bodies/leaves/b4-f-foundations-parent-d-assembly.chem.py
uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

Recorded exactly:

- `chemlean`: passes; prints
  `D cover checked; F leg {zero}, Q leg {B,P,O}; assigned clause fails on the Q leg` /
  `joins (i)-(iii): circle arithmetic + simultaneous induction; six labels; two splits` /
  `six open names`, and the status line
  `not finished (22 theorems; resting 7 on sorry, 3 on assumptions)`. The 3 on assumptions are the
  `given` hypotheses of the three arithmetic implications (the circle bound, the last orbit, the
  far-leaver loss). The 7 on sorry are `parent_d_sorry_r10`, `f1_exact_sign_decider_is_open`,
  `f3_clearance_of_parabolic_orbits`, `q_branch_is_open`, `t_branch_is_open`,
  `a_positive_speed_escape_is_not_a_nohit_certificate`, and `the_parent_consequence_d_is_unclosed`
  (which calls the first five).
- `--sorries` lists exactly those six named steps plus their consumer (the status theorem).
- `ruff check` and `ruff format --check` pass on the program.
- The single-claim refusals quoted in `the_circle_is_a_simultaneous_induction_not_a_circle` were
  confirmed on scratch programs: `repeats([(v, 10 - v)], start=[(v, 5)], keeps=[v <= 10])` fails
  with "it fails after v = -1000", and with `keeps=[v >= 0]` with "it fails after v = 100"; the
  pair is accepted.

- `--sorries three_bodies/general_theorem.chem.py` (the parent, unchanged by this leaf):
  `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`, sole sorry
  `what_is_left_is_open` at line 328. This leaf adds no theorem to it.

Not run here: `pytest`; the full checks belong to the final judge. No file outside the two owned
paths was edited.

## 9. What is shown, and what is not

**Shown (exact, machine-checked):** the domain splits into the two legs and the cover; the assigned
clause fails on the negative leg; the corrected assembly `(F1 & F2 & F3) & Q => D` holds over every
assignment; the cover is load bearing; the circle's arithmetic, the last-orbit identity, the B/N/F
split, the `1.002 d < 1.003 d` threshold, the far-leaver limit, the non-circularity as a
simultaneous induction, the six-answer label set, and the two method-ends case splits with their
controls.

**Sound by reading, not machine-checked:** J1 (the union identity is bookkeeping; the cover and its
effectiveness are the content), J2 (the domain's classes), J3 (F2 vacuous on the residual), J4 (the
circle's identification), J5 (the control-flow graph is the code), J6 (the letters are the motion
theorems). The real circle join is an obstruction: chemlean has no rule for a cycle through a
`lasts`'s `throughout`.

**Not shown / open:** `D` itself; the cover; F1's exact-sign decider (`F1_DECIDER`, a1-a4); the F3
clearance (`m(x) > d` at `E = 0`); `Q = B or P or O` at `E < 0`; `T1, T2, T3`. No rational start is
decided either way. The parent `sorry` stands.

`status = reduced`, `strict_closed = false`.
