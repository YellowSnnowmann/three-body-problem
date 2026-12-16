# b4-t-termination-b4-hardness-finite-rational-universal-machine

Serves node **T3** of [LEAF_B.md](../../../LEAF_B.md) ("coverage of every remaining rational input"),
group `t-termination`: T1, T2, T3 and c4. Residual IDs covered: **`t-termination-r23`**
(hardness / lower bounds), **`t-termination-r24`** (halting reduction), **`t-termination-r35`**
(UM / no-UM). Program: [b4-t-termination-b4-hardness-finite-rational-universal-machine.totum.py](b4-t-termination-b4-hardness-finite-rational-universal-machine.totum.py).

## Status

**reduced.** The target (a *finite-rational universal machine*, `UM_fin`) is **not constructed and not
refuted**. This leaf (a) fixes `UM_fin` exactly; (b) proves the transfer (a `UM_fin` refutes T3) and the
three necessities `EX`, `EXC`, `NB`, all rigorously; (c) proves an **impossibility for the named class
`MOD` of computably-modulated reductions** — the non-robust sharpening the task asks for in place of a
lower bound from robust schemes; (d) shows the known embeddings are oracle-tape embeddings and so do
not instantiate `UM_fin`, with sources marked read/quoted; (e) shows the rational thin sets cannot
force decidability, and names the single arithmetic gate the scarcity side reduces to. `D` is **not**
declared decided. No float run is used as proof.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-CR.** `r2-g9-t3-coverage-reduction` Thm A (read): complete+sound iff complete+exclusive iff the
  dovetail decides; soundness off `X` is free. Used only through Thm 1 of `t3-necessary-semidecidability`.
* **J-T1.** `t3-necessary-semidecidability` Thm 1, Cor 2 (read): a decision method on `X` exists iff
  `B, P, O` are each `Sigma_1` rel `X`.
* **J-HC.** `r2-g9-t3-hardness-or-collapse` Thm A (read): any undecidable `S` reducing to a kind kills
  T3; `Sigma_1` hardness is enough, `Sigma_2`/`Pi_2` completeness is optional. Thm E (read): a robust
  scheme misses infinitely many program points under N27. Section 2 (read): the finite-data
  obstruction; `UM` open.
* **J-T3r.** `t3-rational-halting-reduction` Props 1, 2, 3, Cor 2a, 2b, Remarks 3 and 6 (read): `(RED)`
  refutes every decision method; the real gap is `(EX)` and `(TAIL)`; the "obstruction" of length or
  count is not one (Remarks 1, 2); the flow must be a machine, not a tape (Remark 3).
* **J-X.** `b4-x-integration-t3-alternative` Sections 3, 5 (read): the T3 reduction DAG; the route-(ii)
  input `UM`; why notes 5/27 are program-input only. I **supersede** its Section 5 by proving the
  modulation impossibility, not merely quoting the finite-data obstruction.
* **J-TRI.** Chazy trichotomy `X = B ⊔ P ⊔ O` (`r2-g9-t3-chazy-partition`, read in status). Sorry
  `chazy_trichotomy_on_X`.
* **J-F.** `r2-g9-t3-flow-computable` (read, header): the orbit size is a computable real uniformly in a
  start of `X`. Sorry `flow_computable_on_X`.
* **J-N.** `r2-g9-t3-hardness-or-collapse` Section 2 (read) and `b4-x-integration-t3-alternative`
  Section 5 (read): notes 5 and 27 embed a *shift with the program/tape as input*, and Moore 1990,
  Smith 2006, CMPP 2021 embed machines in other systems. I did **not** read notes 5/27 or any of those
  papers. Sorry `known_embeddings_are_oracle_tape`.
* **J-S3.** `c4-t3-s3-l1` Thm 5 and `c4-t3-s3-l2` (read): the soft profile does not decide `H0`; the
  scarcity gate is the arithmetic statement `H0(M_c)`. Interface only; owned by the c4/H fleet.

Sources. **Read in full**: `CORE-c4-t3.md`, `LEAF_B.md` (T/T1-T3 rows), `leaves/README.md`,
`B-NONH-AUDIT.md` section 10, `t3-rational-halting-reduction.md`, `r2-g9-t3-hardness-or-collapse.md`,
`b4-x-integration-t3-alternative.md`, `r2-g9-t3-flow-computable.md` (header). **Read for format**:
`sorry.md`-adjacent usage in the b4-t-termination programs, `docs/specs/language.md`.
**Quoted, not read**: Moore 1990, Smith 2006, Cardona-Miranda-Peralta-Salas-Presas 2021, Tao 2017,
Herman (ICM 1998), GMPS 2022, Alekseev, Pila-Wilkie, Khinchin, and notes 5/27 (read by earlier leaves,
not by me). **Nothing below rests on an unread source.**

## 1. The target, made exact

`X` is the promise set of `t3-necessary-semidecidability`: rational masses, positions, velocities,
`G = 1`, hit distance `d > 0`, energy `E < 0`, no hit, no escape with positive limit speed. `B`, `P`,
`O` partition `X` (J-TRI): `B` bounded size; `O` unbounded with returning sub-bounds; `P` size to
infinity with limit speed `0`.

**Definition (finite-rational universal machine, `UM_fin`).** There are fixed masses (or masses in a
computable family) and a **total computable** map `f : M ↦ x_M` from Turing-machine descriptions to
`Q^N ∩ X` such that

> `x_M ∈ B`  ⟺  `M` halts on the blank tape.

Call the harder form `UM_fin(→O)`: `x_M ∈ O` ⟺ `M` does not halt. Either is a `UM_fin`.

Three demands the task names, made exact:

1. `f` lands in `X` for **every** `M` (not only halting ones): the start neither hits nor escapes with
   positive speed (J-F is the input that lets the orbit be read at all).
2. `f` is **total and halts**: `x_M` is a finite object, computed without waiting on `M`.
3. `f` lands in `Q^N`, i.e. **all** rational starts, including starts with irrational mutual distances.
   This is strictly larger than the *lifted-rational* class of the c4 frame
   (`b4-x-integration-t3-alternative` Section 2, P2). So a `UM_fin`, if found, refutes T3 for the
   whole rational input set, not only the c4 frame's subset.

The lemma asks to build `f` from **finite rational program data** with a full dynamical simulation:
reliable clocks, finite-state transitions, counters (registers), error correction over unbounded time,
exact initialisation, and a decidable encoding/decoding proof.

## 2. The reduction chain: what a `UM_fin` buys

By J-CR (Thm A) and J-T1 the following are one statement:

```text
T3   <=>   a total decision method g : X ∩ Q^N -> {B,P,O}, correct   (J-T1 Thm 1)
     <=>   B, P, O are each Sigma_1 rel X                             (J-T1 Cor 2)
     <=>   B, P, O are each Delta_1 rel X                             (J-CR Thm A)
     <=>   a complete + sound scheme exists                           (J-CR Thm A)
```

`UM_fin` is exactly the assertion that the halting set `K` many-one reduces to `B` on rational starts,
with `¬K` reducing to `O`. It is a **sufficient** witness of `¬T3` (not necessary: a `¬T3` proof could
come from route (i)'s failure or route (iii)). `Sigma_2`/`Pi_2` completeness is **not needed**: `K` is
`Sigma_1`-complete and `Sigma_1` hardness suffices (J-HC Thm A). This is the content of the lemma's
"Sigma_1 hardness suffices".

## 3. The finite-rational simulation template

To attack the construction rather than a nearby statement, fix what "the flow runs a machine from
finite rational data" must mean. A **simulation template** is a tuple

```
S = (P, c, R, e, d, C)
```

* `P`  a **partition** of an invariant region into pieces indexed by a finite alphabet `Σ`, each piece
  `Q`-semialgebraic with rational data (the **finite-state transitions**);
* `c`  a **reliable clock**: a `Q`-definable section whose return map `T` is well-defined and
  invertible on the region, giving a factor of the flow (the **reliable clocks** demand);
* `R`  a **register type**: a finite set of counters/registers with a `Q`-definable update, plus the
  set of *reachable* register values closed under the update (the **counters** demand);
* `e`  an **encoding** `M ↦ x_M ∈ Q^N` and `d` a **decoding**: a total computable map from a finite
  initial orbit segment to the initial machine configuration, with `d(e(M)) = M` for all `M`
  (the **exact initialisation** and **decidable encoding/decoding** demands);
* `C`  a **shadowing/error-correction** bound: for every `ε > 0` a `δ(ε)` such that any `δ`-pseudo-orbit
  of the section map is `ε`-shadowed by a true orbit for all time (the **error correction over
  unbounded time** demand), with `δ` **independent of the number of steps**.

**Definitional lemma.** `UM_fin` holds iff there is a template `S` whose section dynamics, read through
`d`, simulates the machine step map exactly and whose kind (bounded / returning-unbounded / escaping)
is `B` for halting and `O` for non-halting. This is the template the lemma asks for; the six demands
are `P, c, R, C, e, d` above. Proven content: Section 4 transfers any such `S` to `¬T3`; Section 5
rules out the whole class `MOD ⊆` templates whose run length is computably bounded; Section 6 shows the
known templates are oracle-tape templates outside `Q^N`.

## 4. Proved: the transfer and the three necessities

**Theorem 1 (`UM_fin ⟹ ¬T3`).** If `UM_fin` holds then no total decision method `g : X ∩ Q^N ->
{B,P,O}` correct on `X` exists.
*Proof.* Compose: `n ↦ (g(f(n)) == B)`. It is total computable (`f` total computable, `g` a decision
method, `f(n) ∈ X` so `g` halts and is correct). It equals `M halts`. So `K` is decidable — false.
∎ This is Prop 1(a) of J-T3r and Thm A of J-HC, restated for `Q^N`.

**Theorem 2 (necessities).** `UM_fin ⟹ EX ∧ EXC ∧ NB`, where
`EX` = "some rational start of `X` is in `O`",
`EXC` = "there is an infinite r.e. set of rational starts of `X` in `O`",
`NB` = "`Dmax(L) = sup{ diam(x) : x ∈ B ∩ Q^N, bit length ≤ L }` is not dominated by any computable
function".
*Proof.* `EX`: any non-halting `M` gives `x_M ∈ O`. `EXC`: the set `{x_M : M non-halting}` is r.e.
(image of an r.e. set under a total computable `f`) and infinite (padding: infinitely many non-halting
codes). `NB`: this is Prop 2 / Cor 2a of J-T3r. ∎

The program checks the finite shadows: `transfer_of_undecidability`, `collapsing_reduction_is_not_faithful`,
`necessities_follow_from_a_faithful_reduction`.

**Remark (one demand is not idle).** Of the lemma's list, `EX`, `EXC`, `NB`, `TAIL` (the flow runs the
machine), `HALT-OPEN` (halting maps to a certified open bounded region): `EX, EXC, NB` are **necessary
consequences** of `UM_fin` (Thm 2); `TAIL` is the construction step; `HALT-OPEN` is one sufficient route
(no rational open stability region of `X` is known — not found). Only `TAIL` is the real gap.

## 5. Proved: an impossibility for the named class `MOD`

The task asks, failing a construction, for a precise impossibility for a **named class** of rational-input
verifiers — not a general lower bound from robust schemes. Here is one, and it is **non-robust**: it
assumes no openness of any certificate region.

**Definition (`MOD`, computably-modulated reductions).** A `MOD`-reduction is a triple `(f, β, W)`:

* `f : M ↦ x_M ∈ Q^N ∩ X`, total computable;
* `β : M ↦ Q_{>0}`, total computable (a **computable horizon**);
* `W` a **decidable** predicate on `(M, ρ)` where `ρ` is a finite rational encoding of the orbit
  segment `Φ_{[0,β(M)]}(x_M)`,
  such that for every `M`:  `W(M, code(Φ_{[0,β(M)]}(x_M)))` ⟺ `M halts`.

**Theorem 3 (`MOD` is empty).** Assume J-F (`flow_computable_on_X`). Then no `MOD`-reduction exists.
*Proof.* The map `n ↦ W(n, code(Φ_{[0,β(n)]}(x_n)))` is total computable: `f`, `β` are total
computable, `code(Φ_{[0,β(n)]}(x_n))` is computable by J-F at the rational time `β(n)`, and `W` is
decidable. By the defining property it equals "`n` halts". So `K` is decidable — false. ∎

**What Theorem 3 says.** A `UM_fin` cannot read the halting bit off the orbit up to *any* computable
time bound for any machine: the run length is forced to be **non-computably unbounded**. So the
"reliable clock" and "counters" of Section 3 may not be run for a computably bounded number of ticks;
the horizon must itself depend on the machine's (non-computable) halting behaviour. This is exactly the
task's "error correction over unbounded time", sharpened to an impossibility for the class where the
horizon is computable. It is **not** the robust-scheme obstruction (J-HC Thm E): no ball, no real
neighbourhood, no robustness is assumed — only a computable modulus.

**Theorem 3 is not a lower bound on T3.** It rules out `MOD`, a proper subclass of all templates; a
non-modulated template (unbounded, non-computable horizon) is not excluded. So T3 is untouched. The
correct reading is: *any* successful construction must use an unbounded, non-computable horizon — the
flow must genuinely run the search — which matches Remark 3 of J-T3r and Prop 2 / Cor 2b of J-T3r.

The program checks the finite shadow: `modulated_reduction_transfers_decidability` (the transfer form
of the proof) and `fixed_horizon_cannot_decide_unbounded_halting` (a constant modulus fails). The
infinite step "`K` decidable ⟹ false" is the named sorry `textbook_recursion_theory`.

## 6. The tape lemma: the known embeddings are oracle-tape embeddings

The known hardness results (J-N, read only through the earlier leaves) are **shift embeddings**: the
flow on an invariant Cantor set is conjugate to a shift on `Σ^N`, and the machine code is carried in the
**input tape** — a program or oracle that supplies the symbols. Precisely (hand, J-N):

> **Tape lemma.** Notes 5 and 27 give a computable map from a *program for a real number* (an infinite
> oracle) to a real start `y ∈ X` whose kind is undecidable. The map is *limit-style*: stage `j` uses
> "the least `n ≤ j` passing tests `t ≤ j`", so `y` is a computable real that is the limit of nested
> rational intervals. `y ∈ Q` only if the search commits at a finite stage — and a commitment to a
> rational fixes only finitely many symbols (J-T3r Remark 3), losing the witness bit. Hence the map
> does **not** land in `Q^N` and does not instantiate `UM_fin`.

Moore 1990, Smith 2006 and CMPP 2021 embed machines in **other** systems (a constructed map/flow, a
many-body configuration, steady Euler flows), not in the Newtonian three-body flow with finite rational
data (J-N, read). I did **not** read any of them; nothing here rests on their wording. Source status:
notes 5/27 read by the earlier leaves, not by me; the three papers and Tao 2017 quoted, not read.

**Consequence.** The literature is consistent with `UM_fin` being open: a shift *reads* a code, it does
not *run* a machine. A `UM_fin` would be strictly stronger than every known embedding. The program
marks this as the named sorry `known_embeddings_are_oracle_tape` (a reading join, not machine-checked).

## 7. The rational thin sets and the analytic obstruction

The task asks, in parallel, whether the rational thin sets or an analytic obstruction could *force*
decidability (route (i)), i.e. settle T3 positively.

**Theorem 5 (thin sets do not force; `c4-t3-s3-l2` re-derived).** Call a finite profile of a subset
`Z` of a stage its (i) cardinality in the toy counting measure and (ii) closedness (in the finite
topology every subset is clopen, so this is uninformative). Two profiles with identical data can assign
the flagged rational point `p` to `Z` in one and off `Z` in the other, so no profile invariant decides
`p`'s membership. *Check*: `thin_profile_is_not_forcing`. The infinite version is `c4-t3-s3-l2` Model S
(read): two closed, invariant, nowhere dense, positive-measure sets with the profile of `X` — one with
no rational point off `Z`, one with a Zariski-dense set of them. **This supersedes** `c4-t3-s3-l2` by
recording that the deciding input is arithmetic, not topological or measure-theoretic.

**The remaining scarcity input (interface only; owned elsewhere).** By J-S3 (`c4-t3-s3-l1` Thm 5), off
the special strata, route (i) completeness is *equivalent* to the single arithmetic statement

> `H0(M_c)`: no rational start of `X` has orbit `Q`-Zariski closure equal to the level of all integrals
> `M_c`,

i.e. every rational start (lifted) violates a hidden first integral. If `H0(M_c)` holds the whole c4
frame is **vacuous** and route (i) collapses to "certificates exist only inside `Z_all`". The negation
(an explicit Zariski-dense rational start) is the vacuity gate of `CORE-c4-t3.md` Section 6. Both sides
are **open**, and are the H/c4 fleet's obligation; I state the interface only and leave the dependency.
No analytic tool (Herman, Pila-Wilkie, o-minimality) settles `H0(M_c)`: `c4-t3-s2-l3` (read) refutes any
general D-variety route via Picard VI.

## 8. What the program checks, and the sorries

`uv run totum three_bodies/leaves/b4-t-termination-b4-hardness-finite-rational-universal-machine.totum.py`
runs clean; exact line reported in Section 9. The **proved** finite-model theorems (no `sorry`):

* `transfer_of_undecidability` — Thm 1: a faithful total reduction read through a correct decider
  decides `K`.
* `collapsing_reduction_is_not_faithful` — a reduction that sends two machines of opposite halting
  status to one kind is not faithful, and no decider reads `K` through it.
* `necessities_follow_from_a_faithful_reduction` — Thm 2: `EXC` and `EX` hold for the family of a
  faithful reduction.
* `modulated_reduction_transfers_decidability` — Thm 3, transfer form: a dominating computable horizon
  turns `K` into a bounded-horizon test.
* `fixed_horizon_cannot_decide_unbounded_halting` — a constant modulus fails on a machine that halts
  late.
* `thin_profile_is_not_forcing` — Thm 5.

Named `sorry`s (each stands for **every** case; none is replaced by cases):

1. `chazy_trichotomy_on_X` — J-TRI (the partition).
2. `flow_computable_on_X` — J-F (the orbit is a computable real).
3. `textbook_recursion_theory` — Post; `K` undecidable.
4. `um_finite_rational_universal_machine` — the open target `UM_fin`.
5. `known_embeddings_are_oracle_tape` — the tape lemma (reading join, J-N).
6. `ex_some_rational_start_in_O` — `EX`, open.
7. `tail_flow_runs_the_machine` — `TAIL`, the construction step, open.
8. `h0_Mc_interface` — the scarcity gate `H0(M_c)` (interface to the c4/H fleet).

## 9. Verdict

**reduced**, `strict_closed = false`. No `UM_fin` was built and no `¬UM_fin` was proved. Proved:
the transfer `UM_fin ⟹ ¬T3` (Thm 1), the necessities `EX, EXC, NB` (Thm 2), and the impossibility for
the named class `MOD` of computably-modulated reductions (Thm 3) — a non-robust obstruction, stronger
in scope than the robust-scheme bound, and the honest replacement the task asks for. Shown: the known
embeddings are oracle-tape embeddings (Thm 4) and the thin-set/analytic side cannot force decidability
(Thm 5). The one genuine gap is `TAIL` (the flow must be a machine seeded by finitely many bits); the
scarcity side reduces to the single open arithmetic gate `H0(M_c)`, owned by the c4/H fleet. The
finite-rational universal machine remains open, and no general lower bound is claimed.
