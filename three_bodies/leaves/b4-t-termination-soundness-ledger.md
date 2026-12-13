# b4-t-termination-soundness-ledger: S+ is the witness format, not the seven classes

Group **t-termination**, inventory residual **t-termination-r2** ("total method; soundness S+"; the
`r1-r9` line of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10). The lemma: for each of the three
composite verifiers prove the total-reading soundness `S+(V)`, and show the task's `S(V)` alone is
insufficient. Program: [b4-t-termination-soundness-ledger.chem.py](b4-t-termination-soundness-ledger.chem.py)
(`uv run chemlean`: "not finished (12 theorems; resting 1 on sorry)"; `--sorries` lists the one
`sorry`; `ruff check` and `ruff format --check` clean).

## Status

**proved-conditional. `strict_closed = false`.**

This supersedes the earlier reduction, which cut `S+(V)` into the seven true-orbit classes
`L, K, Rt, Z, E, W, C` and stopped. The correction proved here, in exact finite models:

1. **`S+` is a soundness statement, and it decomposes into the *format* and the *assembly*** (section 2).
   For a composite `V` with components `i`, write `A_i` for the set of starts component `i` accepts
   and `Q_i` for the property it *claims* (the property that its certificate asserts of the true
   orbit). Then

   * `sigma(V)`: every `A_i` is inside `Q_i` (the format is sound: acceptance implies the claim);
   * `alpha(V)`: the intersection of the `Q_i` is inside `GOOD[k]` (`x in X` and its kind);
   * `S+(V_k)`: the intersection of the `A_i` is inside `GOOD[k]`.

   `sigma and alpha` imply `S+` (checked, exhaustively). `alpha` alone does not (checked). The
   earlier reduction consumed the classes as true-orbit properties, that is as `alpha`'s hypotheses;
   the missing step is `sigma`, a property of the *verifier*.
2. **`S+` is independent of completeness, and the seven classes are completeness (T3)** (section 3).
   The reject-all verifier has `S+` and not `EX`; the accept-everything verifier has `EX` and not
   `S+`. So the classes, which are existence, are neither implied by nor imply `S+`: they are T3's
   object, not the lemma's residual.
3. **The lemma's premise "`S+` needs all of `S, R, M` sound" is false** (section 4). `S+` needs a
   *sound certification of the conclusion*, not every component sound. A composite with a redundant
   unsound support component still satisfies `S+` (checked).
4. **The single format obstruction is the osculating floor** `S1.TRUE_ORBIT` (section 6). A floor
   read off the osculating ellipse accepts a confined-but-hitting start, so `C` and `S+` **fail**.
   With a validated-enclosure format `sigma` holds and `S+` follows.

`S+(V_j)` for the three composites therefore follows from `sigma(V_j)` and the assembly, is FALSE
for `V_STAY` with the osculating `S1`, and is proved-conditional: `sigma` is the format soundness
supplied by [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md), which
rests on its own three textbook sorries and does not show that the repo's components use its
formats. **`status=proved` and `strict_closed=true` would need `sigma` for the repo's composites
shown with no `sorry`, no read-only join and no open reduction; that is false and is reported
false.** No node T1 closes and no rational start is decided either way.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-model.** The six-state model of section 1 is an abstraction of exact starts, not a flow. It
  keeps only the four facts the statement `S+` quantifies over: a start is in `X` or not, and its
  kind. `H1` ("confined but hits") is the one state that separates `NOHIT` from confinement; it is
  the model of the real case "a bounded orbit whose gaps still dip below `d`".
* **J-ledger.** The component-to-verifier split (`V_STAY = A,S1,S2,R,M0,M1,M2`; `V_PARTING =
  P1,P2,P3`; `V_SWINGING = O1,O2,O3`) and each component's claimed property are
  [t1-hypothesis-ledger](t1-hypothesis-ledger.md) and
  [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md) section 2, read. The
  program does not re-derive them.
* **J-t2.** That the witness formats `F_B, F_P, F_O` are sound — an accepted validated Taylor chain
  encloses the true flow, and a barrier/certificate form gives an all-time claim — is
  [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) Theorems 1 to 4,
  read. Its three textbook sorries (the Taylor recurrence, Picard-Lindeloef, interval arithmetic)
  are its own; its J6 (that the repo's integrator is an instance of the scheme) is **not shown**.
* **J-nohit.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py` line
  11, `negative_energy_tree.chem.py` line 9; read through the t1 leaf, not re-read).
* **J-osc.** That `S1.TRUE_ORBIT` is the osculating floor — "the S1 bounds are for the osculating
  ellipse. No bound to the true flow" — is [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 5,
  read. That an osculating bound is positive at `H1` while the true gaps dip below `d` is the
  content of `H1`, by J-model.
* **J-assembly.** Section 5: the kind comes from the conclusion-asserting property. The program
  checks the set algebra; the identification of *which* property is conclusion-asserting is a
  reading of the ledger.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes T, T1 to T3); `CONTINUE.md`; `B-NONH-AUDIT.md` section 10 | read |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) `.md` and `.chem.py` | read in full |
| [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md) | read in full |
| [b4-x-integration-clearance](b4-x-integration-clearance.md) | read in full; its section 3 (a reject-all verifier satisfies `S+`) is the same independence as section 3 here, for `C` alone |
| [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) | header, section 0 and section 1 read; its Theorems 1 to 5 and J6 taken as stated |
| [CORE-c4-t3.md](CORE-c4-t3.md) | read in full |
| class-owner leaves [ledger-l](b4-t-termination-ledger-l.md), [ledger-rt](b4-t-termination-ledger-rt.md), [ledger-z](b4-t-termination-ledger-z.md), [ledger-e](b4-t-termination-ledger-e.md) | headers and status read |
| `the_end_state.chem.py`, `negative_energy_tree.chem.py` | read through the t1 leaf, not re-read |
| notes 41, 132, 178, 182; Chazy 1922; Herman 1998; GMPS; McGehee, Robinson, Baldoma-Fontich-Martin | **not read**, quoted only; nothing here rests on them |

No float run is used. Every number in the program is an exact fraction or an integer.

## 1. The statement, and the two objects

Fix an exact start `x` (rational masses, places, velocities), `G = 1`, hit distance `d > 0`, and let
`S(t)` be the largest of the three gaps. The promise set is

    X = {x : E(x) < 0, NOHIT(x, d), no escape with positive limit speed}.

By [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) (read), `X = B |_| P |_| O`, where `B` is
`limsup_t S(t) < infinity`, `O` is `limsup = infinity, liminf < infinity`, and `P` is
`liminf = infinity`. Three composite verifiers, each running its components and accepting when all
pass: `V_STAY` (answer STAY, kind `B`), `V_PARTING` (kind `P`), `V_SWINGING` (kind `O`).

A verifier is a machine `V(x, w)` on a pair (start, finite witness string). For the answer `k`:

* **`S(V_k)`** (the task's): for `x in X`, `V_k(x, w) = accept(k)` implies `kind(x) = k`.
* **`C(V_k)`** (clearance): for `x` with `E(x) < 0`, `V_k(x, w) = accept(k)` implies `x in X`.
* **`S+(V_k) = S(V_k) and C(V_k)`**: for `x` with `E(x) < 0`, `V_k(x, w) = accept(k)` implies
  `x in X` and `kind(x) = k`.

`S+` is exactly the soundness the dovetailing method needs ([t1-hypothesis-ledger](t1-hypothesis-ledger.md)
Lemma 4: every answer of a dovetailer is true iff each accepted pair is sound and the searches are
sound). Completeness — that every start of `X` has an accepted witness — is a *different* statement,
and is T3 ([CORE-c4-t3.md](CORE-c4-t3.md)).

**The two objects.** A composite's acceptance is a check of a finite witness. For component `i` of
`V_k`, let `A_i` be the set of starts on which `i` accepts *some* witness, and `Q_i` the property
that `i`'s certificate *claims* of the true orbit. Then define

    sigma(V_k) = for every i, A_i is a subset of Q_i        (format soundness)
    alpha(V_k) = the intersection of the Q_i is a subset of GOOD[k]   (the assembly)
    S+(V_k)    = the intersection of the A_i is a subset of GOOD[k]

where `GOOD[k]` is `X` intersected with kind `k`. `sigma` speaks of the verifier; `Q_i` and `alpha`
speak of the starts. The earlier reduction used the classes as the `Q_i` and called the residual
"the seven classes"; that is `alpha`'s hypotheses, not `sigma`. The next section shows `sigma` is the
step `S+` actually needs.

## 2. The decomposition: `sigma and alpha` imply `S+`, and `alpha` alone does not

**Theorem (decomposition).** For any composite, `sigma(V_k) and alpha(V_k)` imply `S+(V_k)`.

*Proof.* Suppose every component of `V_k` accepts on the pair `(x, w)`. Then `x` is in every `A_i`,
so `x` is in the intersection of the `A_i`. By `sigma`, each `A_i` is inside `Q_i`, so the
intersection of the `A_i` is inside the intersection of the `Q_i`; by `alpha` that is inside
`GOOD[k]`. So `x` is in `X` of kind `k`. ∎

The program checks this exhaustively on a four-state universe and two components, over all accept
sets and property sets (`the_soundness_decomposes_into_format_soundness_and_the_assembly`): no
counterexample. The step is pure set algebra; no dynamics enters.

**`alpha` alone is not enough (the earlier reduction's gap).** Take two components with
`A_1 = {B0, H1}`, `Q_1 = {B0}`, `A_2 = {B0, H1, P0}`, `Q_2 = {B0, P0}`. The claimed properties
intersect to `{B0}`, so `alpha` holds: the properties already pin kind `B`. Yet the composite accepts
`H1` and `P0`, outside the kind, because each component's format accepts more than its property
(`sigma` fails). So `alpha` does not give `S+`
(`the_assembly_alone_does_not_give_soundness_the_previous_reductions_hypotheses`). The earlier
reduction consumed the classes as `alpha`'s hypotheses and never checked `sigma`; that is its gap,
made exact.

## 3. Completeness is independent of `S+`; the seven classes are T3

The seven classes `L, K, Rt, Z, E, W, C` are statements that a certificate *exists* (or that a
property holds) for the true orbit: `L` "produce a certificate that the next launch is admitted",
`Z` "a finite check that no later passage happens", `E` "an exact test of equality", `W` "a finite
rule forcing infinitely many returns", `K` "one `u` and one constant set", and `C` "a proof that
`NOHIT` holds". Read as existence on `X`, they are the completeness of the method — that every start
of `X` has a witness — which is T3.

**Theorem (independence).** Over every accept set on the six-state model and every kind, the pair
`(S+, EX)` takes all four values (`soundness_and_completeness_are_independent_over_every_verifier`),
where `EX` is "every good start has an accepted witness".

* The reject-all verifier `A = {}` has `S+` (vacuously) and not `EX`
  (`the_reject_all_verifier_has_soundness_and_no_completeness`). So `S+` alone is satisfiable and
  carries no requirement on the flow.
* The accept-everything verifier `A = STATES` has `EX` for every kind (the empty witness) and not
  `S+` for any kind (`the_accept_everything_verifier_has_completeness_and_no_soundness`): the
  classes are met while `S+` fails.

So the classes neither imply nor are implied by `S+`, and they are not the residual of the lemma.
This agrees with [b4-x-integration-clearance](b4-x-integration-clearance.md) section 3, which shows
the same for the clearance clause `C` alone; here it holds for `S+` and the whole composite
structure.

## 4. The lemma's premise "`S+` needs all of `S, R, M` sound" is false

The task's "why needed" reads: "Soundness is not proved for any composite; it needs all of `S, R, M`
sound plus clearance `NOHIT` for all `t`." The first clause is too strong. `S+` needs a *sound
certification of the conclusion*; a component whose only job is to carry the induction (the `L`,
`K`, `Rt` machinery) may be unsound without breaking `S+`, because `S+` is about what the composite
accepts, not about whether it accepts enough.

**Theorem (redundant unsound support is harmless).** Let `V_STAY` have a sound confinement
component (`A = {B0, H1}`, `Q = {B0, H1}`), a sound floor component (`A = Q = {B0, P0, O0}`, the
`NOHIT` starts), and a support component that accepts every state while claiming only `{B0}` (so it
is unsound). The composite accepts the intersection `{B0}`, inside `GOOD[B]`: `S+` holds, and the
unsound support component does not break it
(`a_redundant_unsound_support_component_does_not_break_soundness`). Conversely, if the component
that asserts the conclusion accepts a start outside the kind, `S+` fails
(`an_unsound_conclusion_asserting_component_breaks_soundness`). So the residual of `S+` is the
format soundness of the *conclusion-asserting* and *floor* components — `M0` for the kind, and the
floor rows for `NOHIT` — not all of `S, R, M`.

## 5. The assembly: the kind comes from one conclusion-asserting property

The program checks that the assembly `alpha` is carried by the conclusion-asserting property alone
(`the_assembly_of_each_composite_is_carried_by_its_conclusion_asserting_property_alone`): if that
one property lies in the kind, then its intersection with any support properties still lies in the
kind. So the support components `L, K, Rt` cannot help `alpha`; they matter only for completeness.

The three kinds are forced by one property each, among the feasible fates
(`each_composites_kind_is_forced_by_one_asserting_property_among_the_feasible_fates`). Reading a
fate by the pair (limsup of the size finite?, liminf finite?), `liminf <= limsup` kills (finite,
infinite), leaving exactly

| Composite | Answer | Conclusion-asserting property | Fate |
| --- | --- | --- | --- |
| `V_STAY` | STAY (`B`) | confinement `R(t) <= S1` for `t >= t0` | (finite, finite) |
| `V_SWINGING` | SWINGING (`O`) | infinitely many returns, and peaks beyond every bound | (infinite, finite) |
| `V_PARTING` | PARTING (`P`) | the size tends to infinity (departure) | (infinite, infinite) |

Confinement gives `limsup S(t) <= 2 S1 < infinity`, which is kind `B`; returns give `liminf` finite
and diverging peaks give `limsup` infinite, which is `O`; departure gives `liminf` infinite, which is
`P`. The `NOHIT` conjunct of `S+` is the floor component. The exclusion of a positive-speed escape is
automatic for `B` and `O` (their `liminf` is finite) and is the departure property itself for `P`, so
no composite needs a separate escape row (this is [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md)
section 4, read; the program re-checks the fate table).

## 6. The obstruction: the osculating floor `S1`

`t1-hypothesis-ledger` section 5 records `S1.TRUE_ORBIT` as: "the S1 bounds are for the osculating
ellipse. No bound to the true flow." That is the one place where a format is *unsound* for the true
orbit.

**Theorem (the osculating floor breaks `C`, hence `S+`).** Model the floor component of `V_STAY`. The
true property `Q_floor` is `NOHIT = {B0, P0, O0}`. State `H1` is `E < 0` and confined yet it hits:
its true gaps dip below `d`, so `H1` is not `NOHIT`. An osculating bound is positive at `H1`, so the
osculating format accepts it: `A_floor = {B0, P0, O0, H1}` is larger than `Q_floor`, and `sigma`
fails. The confinement component is sound and accepts `H1` (it is confined). So `V_STAY` accepts
`H1`, which hits: `C` (accept implies `NOHIT`) fails, and `S+` fails
(`the_osculating_floor_format_breaks_clearance_and_so_soundness`). A validated-enclosure format
instead has `A_floor = Q_floor`, so `sigma` holds and `S+` follows (section 2).

So `S+` for `V_STAY` is a property of the *format*, not of the dynamics alone: with the osculating
`S1` it is false; with a true-flow-validated enclosure it holds, and that format is
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) Theorem 1.

## 7. What is proved, and what is open

| Piece | Status |
| --- | --- |
| `sigma and alpha` imply `S+`; `alpha` alone does not | **proved** (program, exhaustive) |
| `S+` and completeness `EX` are independent | **proved** (program, exhaustive) |
| The classes are completeness, not the `S+` residual | **proved** (sections 3, 5) |
| "`S+` needs all of `S, R, M` sound" is false | **proved** (program, witness) |
| The assembly is carried by the conclusion-asserting property alone | **proved** (program, exhaustive) |
| The osculating floor `S1` makes `S+(V_STAY)` false | **proved** (program + J-osc) |
| `sigma(V_j)` for the repo's three composites (the witness format) | **open** — the one `sorry`; supplied by `t2` (read), conditional on its three textbook sorries and its unshown J6 |

**The corrected residual.** The lemma is not reduced to the seven classes. `S+(V_j)` follows from
`sigma(V_j)` (the format soundness of its conclusion-asserting and floor components) and the
assembly; the assembly is proved, and `sigma` is the witness format of
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md). The seven classes
`L, K, Rt, Z, E, W, C` are completeness — T3 — and are independent of `S+`. The single format
obstruction is `S1.TRUE_ORBIT`; the repo's other formats are sound (`t2` Theorems 1 to 4), so
`S+(V_j)` is conditional exactly on `t2` and on `t2` J6. **No node T1, T2 or T3 closes, and no
rational start is decided either way.**

Nothing here weakens a theorem, widens a bound, drops a case, or treats an open class as closed.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (12 theorems; resting 1 on sorry)`, no error. The eleven theorems
  other than the `sorry` all pass.
* `--sorries`: lists exactly one `sorry`,
  `the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes`, whose text
  names `sigma` as the residual and the osculating `S1` as the obstruction.
* `ruff check`: all checks passed. `ruff format --check`: already formatted.
* No float run. No chemlean file and no old leaf was edited; only the two files of this stem were
  written. Nothing is committed.
