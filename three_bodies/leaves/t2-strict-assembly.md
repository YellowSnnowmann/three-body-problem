# t2-strict-assembly: strict-assembly attempt for child T2 of parent T

Date: 2026-12-14. Assembly author's report. **No consumer program is written**: the child cannot
be made strict by composing existing strict results, so a `.chem.py` here would be a fake consumer.
This file classifies T2 exactly and lists what remains. No existing proof, program, ledger or
chemlean file was edited; no new chemlean rule is used; no K7 integral+wave rule is used
(litmas#122 has not merged); nothing is committed.

## Classification: `math-open`

T2 is **not** `strict` and not closable by a missing chemlean feature alone. It is `math-open`.
`CHEMLEAN-GAP-MAP.md` gives T2 the first-pass tag `PF SJ` (program-formula, source-join); it does
not tag `math-open`, but that map is a one-reader first pass and says so. The child's own ledger
[m1-extract-t2.md](m1-extract-t2.md) and its leaf program show the open content directly: the
child's one surviving `sorry` is `H_S` (soundness of each format verifier), and the explicit
operation bound `Vb` needs a separation bound that `m1-extract-t2.md` records as "no bit-size
bound exists". Filling the chemlean features below would leave those open mathematical statements
and unread sources standing, so the exact classification is `math-open`, not
`missing-chemlean-feature`. `strict_closed = false`.

## The exact child statement

From [LEAF_B.md](../../LEAF_B.md) row T2, "Finite certificates for the positive answers of each
branch", and [m1-extract-t2.md](m1-extract-t2.md):

> Dovetail all searches by code length and running time. Check each returned witness in finitely
> many operations. No branch waits for a failed search to terminate.

The child's exact remaining claim (m1-extract-t2.md §"Scope and sources") is the finite-validation
half of [b4-t-termination-finite-validation-dovetail.md](b4-t-termination-finite-validation-dovetail.md):

- **Theorem V**, for the formats `F_B, F_P, F_O`: `Va` totality of a total verifier `V_F(x, W)`
  on every pair, `Vb` an explicit operation bound `Fop(|x|, |W|)`, `Vc` soundness (acceptance
  implies the true kind).
- **Theorem D**: the dovetail `D(x)` is a semidecision that halts exactly at the cost index
  `c(x) = min max(j, |w|, t_j(x,w))` and returns an accepting pair.
- **Proposition P1**: `H_X` — `B, P, O` are pairwise disjoint and cover each feasible
  `(liminf, limsup)` pair.
- **Uniqueness under `H_S`**: a start of unique kind gets one answer over all accepting verifiers,
  and two accepting verifiers of different kinds contradict `H_S`.

That is T2's whole statement. The strict micro-leaves below supply only the finite schedule
arithmetic, the finite partition model, and the soundness-contradiction truth table. They do not
supply Theorem V, the general dovetail over all machines, or `H_S`.

## Strict micro-leaves that feed this child

Exactly **seven** rows of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) name T2 as consumer.
All seven are `strict_closed=true` and all seven pass fresh checks (below). They cover 7 of the
14 eligible ledger obligations.

| Micro-leaf | Ledger row | Strict conclusion | Role |
|---|---|---|---|
| [g3320](m2-g3320.md) | T2-M02 | Stage `s` performs at most `K·s·min(n,s)·|W_s|` steps and ends | stage finiteness / work bound |
| [g1067](m2-g1067.md) | T2-M04 | `D` returns at stage exactly `c`, returned pair attains `c` | exact halting / cost index |
| [g2660](m2-g2660.md) | T2-M07 | `D` returns `(2,2,"")` at stage 2; empty-`V_1` branch does not delay it | non-blocking instance |
| [g0258](m2-g0258.md) | T2-M08 | `c = 3`; `D` returns `(3,2,"")` | bounded verifier found at `c`, instance |
| [g2243](m2-g2243.md) | T2-M10 | `N(s) ≤ N(s+1)`; `Σ_{s≤c} N(s) ≤ c·N(c)` | total-work growth |
| [g0005](m2-g0005.md) | T2-M12 | exactly one of `B,P,O` holds for each of the ten feasible pairs | finite partition `H_X` model |
| [g1975](m2-g1975.md) | T2-M14 | no single kind sound for both; `H_S(x)` fails; at most one of `B,P` is `k(x)` | soundness-contradiction truth table |

The strict sibling [g1974](m2-g1974.md) (row `T-M09` of the parent `T`) re-proves the same
`D`-returns-at-`c` schedule. It names `T`, not `T2`, as consumer, so it is not counted; it is the
same order core as g1067 and adds nothing beyond it for this child.

**Eligible ledger rows with no strict micro-leaf** (still open clauses of T2):
`T2-M01` (exact scan set and its cardinality), `T2-M03` (stage membership iff), `T2-M05`
(semidecision: `D` halts iff `A` nonempty), `T2-M06` (the returned pair is accepting), `T2-M09`
(runtime is not a function of witness length alone), `T2-M11` (`|W_s|` count and monotonicity),
`T2-M13` (a start of unique kind has one answer over all accepting verifiers). These are checked
finite fragments in the parent program's finite models but were not extracted as strict registry
rows.

## Why the seven strict leaves cannot be composed into T2

Chemlean composes theorem by theorem (a consumer would call `use`/`@theorem` on the seven names).
Their conjunction is: the stage work bound, the exact stage `c` on a given finite table, two
concrete finite instances, the scan-count growth, the four-level partition, and the
soundness-contradiction truth table. That conjunction does **not** entail "there exist total finite
verifiers `V_F` for `F_B, F_P, F_O` with an explicit bound and soundness, and a dovetail that
halts exactly at `c(x)`". The gap between the conjunction and the child statement is exactly the
dropped content `D01`–`D14` of [m1-extract-t2.md](m1-extract-t2.md): the concrete verifiers and
their totality/bound/soundness (`D01`–`D03`, `D11`), the general dovetail over all machines
(`D04`) and its fuel/listing predicates (`D05`, `D06`), the modulus (`D07`), the general sequence
partition (`D09`, `D10`), and the unconditional semidecision (`D13`). A consumer importing the
seven leaves would have to pass those named open inputs in as givens; that is disguised
composition, not composition, and it is forbidden. So none was written.

In particular the child's headline, "check each returned witness in finitely many operations",
is the content of `Va`/`Vc`; the seven leaves take the acceptance table as given and never prove a
verifier total, bounded, or sound. `Vc = H_S` is the parent program's one remaining `sorry`.

## Remaining clauses (dropped pieces, with reason)

Each names the criterion that excludes it: **A06** (definite integral/FTC2 or mean value), **A15**
(symbolic trigonometry), **W** (wave-integral composition), **S** (cited mathematical source),
**J** (unproved read-only join), **E** (external analysis), **N** (numerical evidence).

- **T2-D01 — Theorem V(a), totality of each concrete `V_F`, incl. the exact sign/zero test.** Needs
  a1 (square-root independence: hand proof, program `sorry`, no field theory in chemlean) and
  a2–a4 (nested-radical sign/zero towers) plus termination of the interval-refinement sign test.
  **S, J, A06.**
- **T2-D02 — Theorem V(b), the explicit operation bound.** Needs a4's separation bound on nonzero
  algebraic/radical values (a Weil-height lower bound). **No bit-size bound exists.** **S, E.**
- **T2-D03 — Theorem V(c) = `H_S`: acceptance implies the true kind.** The analytic substrate `L1`
  (Taylor recurrence, Picard–Lindelöf, interval inclusion), `L2` (tube constants), `L7` (integrator
  instance), and for `P`/`O` the inputs `Q_P`, `Q_T`, `H_O`/`H_MOS`/`H_LAM`. The t1 obligation.
  **A06, J, S.**
- **T2-D04 — Theorem D over arbitrary finite verifier lists, for all machines.** The general
  dovetail proof is hand join `J3`; the program checks only the `3×3` shape. **J.**
- **T2-D05 — "accepts within `s` steps" is total and decidable for an arbitrary machine.** Fuel
  loop, but an unproved read join `J1`. **J.**
- **T2-D06 — computable witness listing cost `E_j(s)` from `s` (join `J2`).** Only finiteness and
  monotonicity are eligible (T2-M11); computability of the listing is a read join. **J.**
- **T2-D07 — a uniform step-count modulus `M(x) ≥ c(x)`.** None is proved for any format; needs
  effective thresholds and algebraic height bounds. **E, S.**
- **T2-D08 — coverage / decision T3.** Every rational input of `X` has an accepting witness; the
  dovetail gives no negative information. This is the T3 coverage obligation. **E, S.**
- **T2-D09 — prose-kind identification `J-kind`.** The `liminf`/`limsup` branches equal the Chazy
  kinds. Read join. **J.**
- **T2-D10 — partition over all real sequences and over `X` as realized by orbits.** `liminf ≤
  limsup` for arbitrary real sequences is a read join; the finite four-level model is eligible
  (T2-M12). **J.**
- **T2-D11 — the four concrete encodings D1–D4 and their soundness** (validated Taylor step,
  Darboux/first-integral identities, vector barrier with sum-of-squares Gram data, closed graph of
  boxes). Semialgebraic/analytic, soundness read and quoted. **A06, A15, J, S.**
- **T2-D12 — numerical or float evidence.** A float run is a guess, not a proof. **N.**
- **T2-D13 — the unconditional semidecision of `D` with the concrete format verifiers.** Combines
  D01, D02, D03; no eligible row discharges it. **S, J, A06.**
- **T2-D14 — wave-integral or definite-integral term formers.** No T2 piece imports the K7
  wave-integral table. **W, A06.**

## Needed features (insufficient alone)

- **chemlean field theory / algebraic-radical exact arithmetic** — for `D01` (a1 zero test, a2–a4
  sign towers). `a1`'s program `sorry` is exactly "chemlean has no field theory".
- **chemlean `series` (real sequences, liminf/limsup, the `liminf ≤ limsup` order theory)** — for
  the general half of `D10`; the finite four-level model is already strict.
- **chemlean `program-formula` (machine model, fuel predicate, listing computability)** — for
  `D04`, `D05`, `D06`; the model-to-code joins around the verifiers.
- **Source reads** — Rogers, Sipser (recursion theory); Tarski/Collins/Bochnak–Coste–Roy (via a6);
  Bombieri–Gubler, Waldschmidt (Weil height); Moore/Lohner/Neumaier/Tucker; McGehee, Robinson,
  Baldoma–Fontich–Martin, Moeckel, Guardia–Martin–Paradela–Seara (via `Q_P`, `Q_T`); Chazy 1922,
  Marchal–Saari 1976. Each is quoted, not read, and nothing here rests on it.
- **Open mathematics** — `D02` (separation/bit-size bound), `D03` (`H_S`, the analytic substrate),
  `D07` (modulus), `D08` (T3 coverage), the general `D10` sequence statement, and `D11` concrete
  soundness must be decided by proof, not by a rule. These are why the classification is
  `math-open` rather than `missing-chemlean-feature`.

## Joins made by reading, and sources

The seven consumed strict leaves declare their joins and none is a source join or open reduction:
g0005 joins only the `+infinity` sentinel naming; g1067 joins the standard reading of `min` as the
attained least value plus the ledger's model of `D`; g1975 declares no join beyond unfolding a
definition; g3320, g2243, g0258, g2660 declare no join. This report adds no join; it is a read-only
classification. The child's own open content already rests on the named joins `J3`, `J1`, `J2`,
`J-kind`, `J-HS`, `J-model` and the source inputs above, all unchanged and all still open.

Sources opened and read this session: `LEAF_B.md` rows T and T2; `b4-t-termination-finite-
validation-dovetail.md` and `.chem.py`; `m1-extract-t2.md`; `M2-PARENT-INVENTORY.md`;
`M2-STRICT-REGISTRY.md`; `CHEMLEAN-GAP-MAP.md`; the seven micro-leaf `.md` files with their
`.chem.py`, and the g1067 recheck; the `t3-strict-assembly.md` precedent. Sources quoted, not
read: the readers, textbooks and notes listed under "Needed features"; nothing here rests on them.

## Checks run (fresh, this session)

No new program was written, so there is no new program to check. The consumed programs were run
fresh:

- `uv run chemlean` on `m2-g0005`, `m2-g0258`, `m2-g1067`, `m2-g1975`, `m2-g2243`, `m2-g2660`,
  `m2-g3320`: all exit 0 — `ok (13 / 10 / 7 / 3 assertions + 6 / 2 / 13 / 1 theorems; resting
  11 / 0 / 5 / 3 / 2 / 0 / 1 on assumptions)`. No `sorry` in any.
- `uv run chemlean --sorries` on the same seven: all exit 0 and list no `sorry`.
- `uv run chemlean three_bodies/leaves/b4-t-termination-finite-validation-dovetail.chem.py`:
  exit 0, `not finished (12 theorems; resting 1 on sorry)`.
- `uv run chemlean --sorries` on that program: lists the one gap at
  `b4-t-termination-finite-validation-dovetail.chem.py:244`, theorem
  `soundness_of_a_verifier_is_the_t1_obligation` (`H_S`). None discharged.
- `uv run ruff check` on the seven leaves and the parent program: `All checks passed!`.
- `uv run ruff format --check` on the same eight files: `8 files already formatted`.
- `chemlean --sorries three_bodies/general_theorem.chem.py` was not rerun; this report changes no
  program and imports nothing, so its sorry list is unchanged.

## What is not claimed

No strict closure. No consumer is written and no fake composition is offered. T2 remains open:
seven of its fourteen eligible ledger obligations are strict micro-leaves; Theorem V (`Va`, `Vb`,
`Vc = H_S`), the general dovetail and its fuel/listing predicates, the modulus, the general
sequence partition, and the concrete format encodings are open, unread, or outside current
chemlean.
