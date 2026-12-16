# b4-t-termination-dovetail: the dovetail is a semi-decision, the corrected runtime bound, and the disjointness of the three kinds

Serves node **T2** of [LEAF_B.md](../../LEAF_B.md), and the `t-termination` residual IDs **r10**
(the dovetail) and **r28** (flow runtime: the dependence of the bound on the machine descriptions).
Kind: computability reduction, with the schedule arithmetic machine-checked. Program:
[b4-t-termination-dovetail.totum.py](b4-t-termination-dovetail.totum.py).

This leaf attacks the dovetail head-on. It **supersedes**, for the schedule half, the T2 sections of
[t2-dovetail-semidecision](t2-dovetail-semidecision.md) and the `T_d` row of
[b4-exact-sound-dovetail-and-classification](b4-t-termination-b4-exact-sound-dovetail-and-classification.md).

What this pass adds over the first attempt:

1. **`H_X` is resolved, and the first attempt was wrong to call it a bare read.** The disjointness
   of the three kinds is a **proved** statement of the repo
   ([r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md), Lemma (a), status *proved*;
   `fact_what_is_left.totum.py`, `the_split_is_by_plain_logic`, no `sorry`). It is re-derived here
   and machine-checked (C6). The only thing left of `H_X` is one join made by reading, **J7** (the
   repo's prose kinds are the formal predicates of the classification's own case split). The
   program's `H_X` `sorry` is gone.
2. **The schedule lemma is now proved for every monotone acceptance predicate**, not for one table
   (C1): the first attempt checked a finite table, this checks all of them. That reduces **J1** to
   a statement about the machine model, and the model is stated (Section 8.3).
3. The runtime bound is kept and the model that makes `kappa` a constant is pinned (Section 8.3).

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1 (the machine model).** "`V_j(x, w)` accepts within `s` steps" is a total, decidable predicate
  of `(j, x, w, s)`: a universal machine with a fuel counter. The program models it by a threshold,
  i.e. an arbitrary monotone predicate, and C1 checks the schedule for every one. This is a choice
  of model, not a missing mathematical step; the model is fixed in Section 8.3. Named `sorry`.
* **J2 (finite, computable witness lists).** For each `s` the list of witnesses with `|w| <= s` is
  finite and computable from `s`, and grows with `s`. For a `b`-letter alphabet the count is
  `E(s) = (b^(s+1) - 1)/(b - 1)`. Textbook.
* **J3 (`H_S`).** For every verifier `V_j` and every start `x` in the domain, acceptance of `(x, w)`
  by `V_j` implies `answer(j)` is the true kind of `x`. This is `S+(V_j)` of
  [t1-hypothesis-ledger](t1-hypothesis-ledger.md) Section 1 (soundness on the promise, plus
  clearance). A **hypothesis** here; owned by T1. Named `H_S`.
* **J4 (`H_X`, now proved, with one read).** On the domain, `B`, `P` and `O` are pairwise disjoint.
  The disjointness itself is proved (Section 6, C6); the one read left is **J7** below.
* **J5 (totality, `r28`).** Each verifier is total with an explicit operation bound in `(m, N, B, n)`,
  from [b4-exact-validation-substrate](b4-t-termination-b4-exact-validation-substrate.md) E8 /
  Theorem 6. Named `r28`; it supplies the overhead term of the corrected bound.
* **J6 (domain).** `X = {E < 0, NOHIT(d), no positive-speed escape}`, and `X = B ⊔ P ⊔ O` by
  [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md). Read, not re-proved.
* **J7 (the kind identification).** The repo's three kinds are the three formal predicates of the
  classification's case split: kind 1 = bounded; kind 2 = not bounded and eventually above the
  explicit size; kind 3 = not bounded and returning below it. This is a reading of
  `fact_what_is_left.totum.py` (`the_split_is_by_plain_logic`, and the file header, read in this
  session) and of [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) Section 2 (the same three
  cases of `limsup` and `liminf` of the size, its program `the_cover_is_the_case_split`, read and
  run). It stands for every start. It is a **read**, not a program `sorry`: the mathematical content
  of the old `H_X` (the disjointness) is proved (C6), and only the reading of the prose is left. It
  still blocks strict closure, which needs no join made only by reading.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (T, T1, T2, T3 rows and the tree) | read |
| [t2-dovetail-semidecision](t2-dovetail-semidecision.md), [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) | read in full |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md), [t1-sign-and-equality-verifier](t1-sign-and-equality-verifier.md) | read in full |
| [b4-exact-sound-dovetail-and-classification](b4-t-termination-b4-exact-sound-dovetail-and-classification.md), [b4-exact-validation-substrate](b4-t-termination-b4-exact-validation-substrate.md) | read in full |
| [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) | read in full; its program run |
| `fact_what_is_left.totum.py` (header, `the_split_is_by_plain_logic`) | read; no `sorry` in the file |
| [CORE-c4-t3](CORE-c4-t3.md), [r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md), [t3-necessary-semidecidability](t3-necessary-semidecidability.md) | read |
| Rogers, *Theory of Recursive Functions*; Sipser, *Introduction to the Theory of Computation* | **named, not read**; nothing rests on them (Sections 3 to 5 are self-contained) |

Nothing below rests on a source that was only quoted. No float run is used; the program is exact.

## Status

**proved-conditional**, and strictly stronger than the first attempt. Shown by hand for arbitrary
`n`, with the schedule arithmetic checked for every monotone predicate on a small shape:

* the stage lemma, the halting theorem (Lemma 1, Theorem 1): **proved**;
* `H_X`, the disjointness of the three kinds (Section 6, C6): **proved**, up to the one read J7;
* the corrected runtime bound (Theorem 4) and the general refutation of a witness-length-only bound
  (Theorem 5): **proved**, conditional on J1 (the model) and, for the total-verifier case, on J5.

Conditional on the two named hypotheses:

* correctness when it halts (Theorem 2): conditional on `H_S` (J3).

Still not shown here: `H_S` (T1), the machine model J1, `r28` (J5), the read J7, and coverage (T3).
`strict_closed` is **false**. Coverage is the open half of T3 and is **not** touched.

## 1. Setting

Fix `n` verifiers `V_1, ..., V_n`. A verifier is a machine on pairs `(x, w)`; `x` is a start and `w`
a finite witness. Write `t_j(x, w)` for the number of steps until `V_j` accepts `(x, w)`, and
`t_j(x, w) = infinity` if it never accepts. "`V_j` accepts on `x`" means `t_j(x, w) < infinity` for
some `w`. Each `V_j` is tied to one **answer** `answer(j)`, one of the kinds `B`, `P`, `O`. `|w|` is
the code length of `w`, over a fixed finite alphabet (two letters suffice).

The domain is `X` (J6). `H_S` is the hypothesis (J3): for every `j`, every `x in X` and every `w`,
if `V_j` accepts `(x, w)` then `answer(j) = kind(x)`. `H_X` is no longer a hypothesis: Section 6
proves it.

## 2. The dovetail

`D(x)`: for `s = 1, 2, 3, ...`; for `j = 1, 2, ..., min(n, s)`; for each witness `w` with
`|w| <= s` in a fixed order (shortlex); run `V_j(x, w)` for `s` steps; if it accepted, return
`(j, w)` and stop.

Each stage does finitely many step-bounded runs, so each stage **ends**. The only way `D(x)` fails
to halt is to pass through every stage. Write `c(j, w) = max(j, |w|, t_j(x, w))` for an accepting
pair, and `c(x) = min over accepting pairs of c(j, w)` (and `c(x) = infinity` if there is none).

The program does not commit to one acceptance table. It fixes a shape (`n = 2`, witnesses of length
`<= 1`, stages `1..3`) and runs `D` on **every monotone acceptance predicate** on that shape, i.e.
every threshold `t(j, w) in {1, 2, 3, infinity}`. A predicate is monotone when
`acc(j, w, s) implies acc(j, w, s + 1)`, and then it is exactly a threshold, `acc(j, w, s)` iff
`t(j, w) <= s`. There are `4^6 = 4096` of them.

## 3. Lemma 1 (the stage lemma)

**Lemma 1.** For any monotone acceptance predicate `acc`, stage `s` finds a pair `(j, w)` if and only
if `j <= s`, `|w| <= s` and `acc(j, w, s)`. For a fixed accepted pair the least finding stage is
exactly `c(j, w) = max(j, |w|, t(j, w))`.

*Proof.* Stage `s` tests exactly the pairs with `j <= min(n, s)` and `|w| <= s`, running each for `s`
steps; it reports an acceptance iff the run accepts within `s` steps, i.e. `acc(j, w, s)`. Since
`j <= n` always, `j <= min(n, s)` is the same as `j <= s`. So the condition is `j <= s`, `|w| <= s`,
`acc(j, w, s)`. Monotonicity makes the finding stages of a fixed pair exactly
`{s : s >= c(j, w)}`, whose least element is `c(j, w)`. ∎

The program checks the "finds iff the condition" half by comparing the scan's early return
(`stage_finds`) with an independent membership test (`stage_condition`) for every predicate and
every stage (`the_schedule_finds_exactly_the_eventually_accepted_pairs`).

## 4. Theorem 1 (halting, and the exact stage)

**Theorem 1.** (a) `D(x)` halts if and only if some pair accepts. (b) If it halts, it returns an
accepted pair, and the halt stage is exactly `c(x)`. (c) The returned pair is the first in scan
order (index ascending, then shortlex) among the pairs with `c(j, w) = c(x)`.

*Proof.* (a) Each stage ends (Section 2), so `D(x)` halts iff some stage returns, iff some pair is
found, iff by Lemma 1 some pair accepts. (b) If some pair accepts, `c(x)` is finite. No stage
`s < c(x)` returns: a returned pair would have `c(j, w) <= s < c(x)`, contradicting the definition
of `c(x)` as a minimum. At stage `c(x)` the pair attaining the minimum is tested — it has
`j <= c(j, w) = c(x)`, `|w| <= c(x)`, `acc(j, w, c(x))` — so it is found, and `D` returns at stage
`c(x)`. A returned pair passed the test, so it accepts. (c) Within stage `c(x)` the scan is in the
fixed order; the first acceptance is returned, and minimality gives `c(j, w) = c(x)`. ∎

The program checks (a), (b) and the "returned pair is accepted" part over all `4096` predicates.

## 5. Theorem 2 (correctness when it halts, given H_S)

**Theorem 2.** Assume `H_S` (J3). For every `x in X`: if `D(x)` halts and returns `(j, w)`, then
`answer(j) = kind(x)`.

*Proof.* By Theorem 1(b) the returned pair is accepted, so `V_j` accepts `(x, w)`. Since `x in X`,
`H_S` gives `answer(j) = kind(x)`. ∎

`H_S` is needed only for the pair actually returned, but `D` cannot know which that will be, so one
assumes it for every `V_j` that accepts on `x`. It is the **acceptance** that must be sound, not
"`V_j` outputs `answer(j)` when it halts"; a `V_j` that loops or rejects says nothing. The program
checks the finite shadow over every model of `H_S` (test
`accepted_pairs_inherit_the_sound_answer_given_H_S`).

Remark on clearance. `H_S` here is `S+(V_j)` of the T1 ledger — soundness **on the promise plus
clearance**, acceptance implies `x in X`. Soundness on the promise alone does not suffice: the
ledger's `V_BAD` is sound on `X` yet accepts an exact start that hits (`t1-hypothesis-ledger`,
Lemma 4), so a dovetailer using it answers for a point off the domain. This leaf takes `H_S` to be
the full `S+(V_j)`, which is what T1 must supply; the interface is in Section 9.

## 6. H_X, resolved: the three kinds are a partition of the domain

The first attempt called `H_X` "plausible but not stated by the classification docstring". That was
too weak. The classification is a **proved** statement, and its proof contains the partition.

### 6.1 Two descriptions of the same three kinds

*Branch description* (`fact_what_is_left.totum.py`, `the_split_is_by_plain_logic`, no `sorry`). With
`bounded` = "the size is bounded" and `never_back` = "the size stays above an explicit size from
some time on", the three kinds are

    kind 1 (B) = bounded,    kind 2 (P) = not bounded and never_back,    kind 3 (O) = not bounded and not never_back.

The docstring of that theorem tiles the four combinations of `(bounded, never_back)` with exactly
these three predicates.

*Limsup/liminf description* ([r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md), Lemma (a),
status *proved*). With `sup` and `inf` the limsup and liminf of the size,

    B = (sup finite),    O = (sup infinite and inf finite),    P = (inf infinite).

Since `inf <= sup`, the combination (sup finite, inf infinite) does not occur. (Lemma (a)'s
disjointness half is the tautology on the four `(sup, inf)` cases, checked by that leaf's program
`the_cover_is_the_case_split`, which is `sorry`-free; the leaf's two named `sorry`s are its other
steps, J-B and J-C.)

The two descriptions coincide. `bounded` = `sup finite` is immediate. The branch-2 case — unbounded
and above the explicit size from some time on — is `P`: the far body then has `R' >= 0` from some
time on and limit speed `l`; `l > 0` is the excluded escape, and `l = 0` with an unbounded size
forces `R -> infinity`, so the size tends to infinity, i.e. `inf` is infinite. This is
[r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) (b) and (c) together with the argument in
`the_split_is_by_plain_logic`. The branch-3 case — unbounded and back below the size again and
again — is `O`. So kind 1 = B, kind 2 = P, kind 3 = O.

### 6.2 The theorem (C6)

**Theorem 3 (disjointness, = `H_X`).** On the domain each start has at most one kind.

*Proof.* C6a: the three branch predicates are exhaustive and pairwise disjoint on the four branch
combinations (a boolean tiling, checked). C6b: the three limsup/liminf classes are exhaustive and
pairwise disjoint on the feasible combinations of `(sup, inf)` (checked; this re-derives Lemma (a)
of `r2-g9-t3-chazy-partition`). C6c: the two descriptions are the same function of the start, with
`(bounded, never_back) = (sup finite, inf infinite)` and the combination `(bounded, never_back) =
(true, true)` infeasible (checked). A partition gives exactly one member, hence at most one. ∎

The program checks C6a, C6b and C6c with no `sorry`
(`the_three_kinds_partition_the_domain`, `the_limsup_liminf_kinds_partition_the_size_function`,
`the_two_descriptions_are_the_same_kinds`, and their conjunction
`the_three_kinds_are_pairwise_disjoint_on_the_domain`).

**The one remaining read (J7).** That the repo's prose kinds *are* these formal predicates is a
reading of the two sources above; it is J7, listed at the top, and it is the only thing left of the
first attempt's `H_X` `sorry`. It is strictly smaller than `H_X`: it identifies prose with a proved
partition, and it carries no mathematical claim of its own.

### 6.3 Why disjointness matters (the exact failure mode)

**Proposition 3.1.** For a fixed `x`, "every accepted pair on `x` has one answer" is **equivalent**
to "no two verifiers with different answers both accept on `x`".

*Proof.* If two verifiers `j, j'` with `answer(j) != answer(j')` both accept on `x`, their accepted
pairs disagree. Conversely if every accepted pair agrees, any two accepting verifiers `j, j'`
satisfy `answer(j) = answer(j')`, because `(j, w)` and `(j', w')` are accepted pairs. ∎

So without disjointness the output depends on the scan order. The program's
`without_disjointness_the_answer_depends_on_the_order` exhibits one start with two verifiers of
different answers both accepting, where scanning index ascending returns the first verifier's answer
and scanning descending the second's. `H_S` alone does not fix the answer; the partition (C6) does.

## 7. Non-total verifiers are allowed

**Lemma 2.** Theorems 1 and 2 hold for any `V_j`, including verifiers that loop or reject on some
`(x, w)`.

*Proof.* The only property of `V_j` used is J1: "accepts within `s` steps" is decidable. It is
decidable for any machine, since it is a bounded simulation. A looping run is cut at `s` steps and
counted as not accepting at that stage; at a larger stage it may be run longer and, if it accepts at
time `t`, it is found by stage `max(j, |w|, t)` (Lemma 1). If it never accepts it is never found and
does not delay any other test. ∎

What is **not** allowed: a `V_j` whose acceptance is defined by a limit that cannot be seen in
finite time. Acceptance must be a halting event. This is T2's requirement that each returned witness
is checked in finitely many operations.

## 8. The corrected runtime bound

### 8.1 The claim as stated is false

The task's first-posed claim is that the runtime of `D(x)` is bounded by a computable function of
the length of the shortest accepted witness alone. This is false.

**Theorem 5 (no witness-length-only bound, general).** For every unbounded function `T : N -> N`
(computable or not) there is a single verifier `V*` with one answer, and a computable family
`{x_k}` of starts, such that for every `k`: `V*` accepts `(x_k, "")` and no other witness on `x_k`,
the dovetail over the one-verifier list halts on `x_k` at stage exactly `T(k)`, and the shortest
accepted witness has length `0`. Hence no `g` satisfies
`time(D, x) <= g(`shortest accepted witness length of `x`)` for all such `x`.

*Proof.* Let `V*` decode `k` from `x` and: on `w = ""`, run a counter `T(k)` times and accept;
otherwise reject. On `x_k` the only accepted pair is `(1, "")` with `t = T(k)`, so by Lemma 1 the
least stage is `max(1, 0, T(k)) = T(k)`, and the shortest accepted witness has length `0`. If a `g`
existed, `T(k) = time(D, x_k) <= g(0)` for all `k`, contradicting that `T` is unbounded. ∎

The program checks the finite shadow for `t = 1..6`
(`runtime_is_not_a_function_of_the_shortest_witness_length`): the shortest accepted witness is `""`
in every case, the halt stage equals `t`, and the stages are distinct.

### 8.2 The corrected statement

**Theorem 4 (corrected runtime bound).** Let the witnesses be strings over an alphabet of size `b`,
let `E(s) = (b^(s+1) - 1)/(b - 1)` be the number of strings of length at most `s` (J2), and let
`kappa` be a constant of the model (Section 8.3) such that one test at stage `s` — one run of a
verifier for `s` simulated steps, with its setup — costs at most `kappa * s` model steps. Then on an
input `x` for which `D(x)` halts, the total work of `D(x)` is at most

    F(c(x), <V_1, ..., V_n>)  =  kappa * c(x) * ( c(x) * min(n, c(x)) * E(c(x)) ),

where `c(x) = min over accepting pairs of max(j, |w|, t_j(x, w))` (Theorem 1). `F` is total,
computable and increasing in `c(x)`, and is a function of `c(x)` and the machine descriptions
`(n, kappa, b, the enumeration code)`.

*Proof.* By C5, the number of tests before the halt stage is at most
`T(c(x)) = c(x) * min(n, c(x)) * E(c(x))`: stage `s <= c(x)` tests at most `min(n, s)` verifier
indices and, for each, at most `E(s)` witnesses of length `<= s`. Each such test is a run of at most
`s <= c(x)` simulated steps with its setup, so it costs at most `kappa * c(x)` model steps. `D(x)`
halts at stage `c(x)` (Theorem 1(b)), so the total work is at most `kappa * c(x) * T(c(x)) = F`.
`F` is computable from its arguments; `kappa`, `n`, `b` are constants of the model. ∎

The program checks the counting part (`work_before_the_halting_stage_is_a_function_of_the_stage`):
for every predicate, the tests run are at most `sum_{s<=c} min(n, s) E(s) <= c min(n, c) E(c)` for
every `c`. The scheduler's work is a function of the halt stage `c(x)` and the shape alone, not of
which predicate.

### 8.3 The model, and why `kappa` is a constant (r28)

`F` needs `n`, `kappa` and `b`. `n` and `b` are fixed by the verifier list and the encoding. `kappa`
is a constant **only in a model where the input `x` is on a read-only tape and the work tape is
reset per test**: a multi-tape Turing machine, or a random-access machine with unit-cost steps.
Then simulating one step of `V_j` costs a bounded number of model steps (the index `j` sits in a
register, the finite control table is part of the simulator), and the per-test setup is `O(|w|)` and
so at most `s`. In a **single-tape** model the overhead per simulated step is not bounded (the head
must shuttle to the input), so `kappa` would depend on `|x|` and `s`; that model is not used. This
is the sharpened form of J1: not "there is some simulator", but "in this model the overhead is a
constant".

With the verifiers total (J5, `r28`) the fuel counter is replaced by each `V_j`'s explicit bound:
`t_j(x, w) <= tau_j(|x|, |w|)`, so

    c(x) <= max(n, min over accepting (j, w) of max(|w|, tau_j(|x|, |w|))),

and the runtime is a computable function of `|x|` (through `tau_j`), the shortest accepted witness,
and the descriptions. This is the `r28` interface: the finite flow-runtime bound of
[b4-exact-validation-substrate](b4-t-termination-b4-exact-validation-substrate.md) E8 is what makes
`kappa` and `tau_j` finite and explicit.

## 9. What this gives for T2, and the interface to T3

Given `H_S` (J3), the partition (C6, up to the read J7) and the model (J1): `D` is a **semi-decision**
for "a certificate exists". It halts with a correct answer on every `x` that has an accepted witness;
it runs for ever on every `x` that has none, and gives no negative information. With the partition,
the answer is unique (Theorem 3).

A decision for "which answer" on **all** of `X` needs one more thing: **coverage**, that every
`x in X` has an accepted witness for its kind. The program states this as an equivalence at finite
size (`totality_on_a_finite_domain_needs_a_witness_at_every_point`): the dovetail is total on the
domain iff every point has an accepted pair. That is T3, it is open
([CORE-c4-t3](CORE-c4-t3.md), [r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md),
[t3-necessary-semidecidability](t3-necessary-semidecidability.md)), and it is **not** supplied here.
So this leaf closes the schedule half of T2 and states T3 as the exact remaining obligation; it does
not close T2.

Interfaces (the dependency is left to the owning leaf or fleet):

| Input | What it supplies | Owner |
| --- | --- | --- |
| `H_S` = `S+(V_j)` | soundness on the promise plus clearance | [t1-hypothesis-ledger](t1-hypothesis-ledger.md) (T1); `V_BAD` shows clearance is needed |
| C6 (`H_X`) | `B, P, O` pairwise disjoint on the domain | proved here; residual is the read J7, of `r2-g9-t3-chazy-partition` |
| J1 | the machine model with a total fuel-bounded test | this leaf, Section 8.3 |
| `r28` = J5 | each `V_j` total, explicit operation bound | [b4-exact-validation-substrate](b4-t-termination-b4-exact-validation-substrate.md) E8 |
| effective thresholds | a computable sound test | [r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) |
| coverage (T3) | a witness for every `x in X` | open, `CORE-c4-t3` |

## 10. Checks

```
uv run totum three_bodies/leaves/b4-t-termination-dovetail.totum.py
  -> not finished (14 theorems; resting 4 on sorry)
uv run totum --sorries <same>
  -> lists exactly three named sorrys:
     H_S_soundness_of_every_verifier,
     the_step_bounded_test_is_a_universal_simulation,
     verifier_totality_and_flow_runtime_r28;
     dovetail_is_a_semidecision waits on them.
uv run ruff check <program>          -> All checks passed!
uv run ruff format --check <program> -> 1 file already formatted
```

The `sorry`-free theorems include `the_schedule_finds_exactly_the_eventually_accepted_pairs`,
`accepted_pairs_inherit_the_sound_answer_given_H_S`,
`without_disjointness_the_answer_depends_on_the_order`,
`runtime_is_not_a_function_of_the_shortest_witness_length`,
`work_before_the_halting_stage_is_a_function_of_the_stage`,
`the_three_kinds_partition_the_domain`,
`the_limsup_liminf_kinds_partition_the_size_function`,
`the_two_descriptions_are_the_same_kinds`,
`the_three_kinds_are_pairwise_disjoint_on_the_domain`, and
`totality_on_a_finite_domain_needs_a_witness_at_every_point`. The first attempt had four named
`sorry`s; the `H_X` one is gone, replaced by the proved C6 plus the read J7. Full checks (ruff on
the tree, pytest, `--sorries` on `general_theorem.totum.py`) belong to the final judge.

## 11. Verdict

**proved-conditional.** For arbitrary `n`, the dovetail is a semi-decision: it is correct whenever
it halts (Theorem 2, given `H_S`) and it halts iff some witness accepts (Theorem 1); its answer is
unique (Theorem 3, the partition C6). The first-posed runtime claim is **refuted** (Theorem 5), and
the corrected bound `F(c(x), descriptions)` is proved (Theorem 4), with the model that makes `kappa`
a constant pinned (Section 8.3). `H_X` is resolved: its content (the disjointness of `B, P, O`) is
proved, twice (the repo's [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) Lemma (a) and this
leaf's C6), and the only thing left is the read J7.

What remains open, and blocks strict closure: `H_S` = `S+(V_j)` (T1), the model J1, `r28` (J5), the
read J7, and coverage (T3). No `sorry` stands inside Lemma 1, Theorem 1, Theorem 4 or Theorem 5;
they are shown. `strict_closed` is **false**: the three named `sorry`s and the read J7 are exactly
the open steps, and coverage is a separate open obligation.
