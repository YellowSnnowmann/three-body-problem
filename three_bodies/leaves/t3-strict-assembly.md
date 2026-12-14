# t3-strict-assembly: strict-assembly attempt for child T3 of parent T

Date: 2026-12-14. Assembly author's report. **No consumer program is written**: the child cannot
be made strict by composing existing strict results, so a `.chem.py` here would be a fake consumer.
This file classifies T3 exactly and lists what remains. No existing proof, program, ledger or
chemlean file was edited; no new chemlean rule is used; nothing is committed.

## Classification: `math-open`

T3 is **not** `strict` and not closable by a missing chemlean feature alone. It is `math-open`.
The `CHEMLEAN-GAP-MAP.md` tag for T3 is `OD PF SJ MO` (ode-flow, program-formula, source-join,
math-open). The chemlean features `ode-flow` and `program-formula` are genuinely needed, but
filling them would still leave open dynamical and arithmetic statements and unread sources, so
the exact classification is `math-open`, not `missing-chemlean-feature`. `strict_closed = false`.

## The exact child statement

From [LEAF_B.md](../../LEAF_B.md) row T3, "Coverage of every remaining rational input", and
[m1-extract-t3.md](m1-extract-t3.md):

> There are decidable relations `V_B, V_P, V_O` on (rational start, witness) such that, on the
> promise set `X` (`E < 0`, no hit, no positive-speed escape), each `V_K` is **complete** on `X`
> for its kind `K` (`K ⊆ Acc_V`) and **sound** on `X` (`Acc_V ∩ X ⊆ K`), with `X = B ⊔ P ⊔ O`.

Equivalently each kind is `Sigma_1` relative to `X`, and each `A_K = (U \ X) ∪ K` supports a
decidable presentation. The hard content of this equivalence is whether the presentation exists
(`D4` below); only the set-algebra half is mechanical.

## Strict micro-leaves that feed this child

Exactly four rows of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) name T3 as consumer. All four
are strict and all four pass fresh checks (below). They cover four of the fifteen eligible
ledger obligations:

| Micro-leaf | Ledger row | Strict conclusion | Role |
|---|---|---|---|
| [g1207](m2-g1207.md) | T3-01 | `A_K ∩ X = K` given `X ⊆ U`, `K ⊆ X`, `A_K = (U\X) ∪ K` | set-algebra half of soundness |
| [g1337](m2-g1337.md) | T3-03 | `Acc ⊆ A_K` given `K ⊆ X`, `A_K = (U\X) ∪ K`, `Acc ⊆ U`, `Acc ∩ X ⊆ K` | domination of any sound scheme |
| [g0949](m2-g0949.md) | T3-13 | five equal-bit-length pairs with `c(a) ≠ c(b)` | finite Collatz shadow of `P3` |
| [g0366](m2-g0366.md) | T3-15 | `{Dense, H0}` is a dichotomy, `H0 := ¬Dense` | bookkeeping; carries no coverage |

No other registry row feeds T3. There is no strict micro-leaf for T3-02, T3-04 through T3-12, or
T3-14. So the strict set supplies 4 of 15 eligible obligations and none of the dropped content.

## Why the four strict leaves cannot be composed into T3

Chemlean composes theorem by theorem: a consumer `using`/`where` these programs would conclude
only the conjunction of `A_K ∩ X = K`, `Acc ⊆ A_K`, the Collatz shadow, and the `Dense/H0`
dichotomy. That conjunction does **not** entail "there exist decidable `V_B, V_P, V_O` complete
and sound on all of `X`". The gap between the conjunction and the child statement is exactly the
dropped content `D1`–`D24` of [m1-extract-t3.md](m1-extract-t3.md): the presentation existence
(`D4`), the dynamical classification (`D1`, `D2`, `D17`), recursion theory (`D3`, `D11`, `D12`),
flow/escape computability (`D5`, `D6`), the Herman/Zariski/arithmetic inputs (`D8`, `D9`, `D13`,
`D14`), the open coverage and embedding statements (`D15`, `D16`), and the read lifts (`D7`,
`D10`, `D18`). A consumer importing the four leaves would disguise those named open inputs as
composition. It is not a valid strict assembly, so none was written.

## Remaining clauses

Eligible ledger obligations with no strict micro-leaf, hence still open clauses of T3:

- `T3-02` maximum set is complete on `X` (`K ⊆ A_K ∩ X`).
- `T3-04` coverage follows from a decidable presentation of `A_K` (needs `D4` for the existence).
- `T3-05` set identity for the converse direction (`A_K = A ∪ (U\X)`; its r.e. step is `D3`).
- `T3-06` sound-plus-complete equals relative `Sigma_1` for one kind.
- `T3-07` the three kinds are a finite case split (instantiation to orbits is `D1`).
- `T3-08` two kinds do not suffice; `T3-09` the accepting kind is unique.
- `T3-10` restriction to the lifted-rational subset; `T3-11` subset coverage is not enough.
- `T3-12` finite strings inject into dyadic rationals (`P3(a)`); `T3-14` acceptance off `X` is free.

Dropped content, each still an open clause of the exact statement (with reason):

- **Open dynamics / arithmetic:** `D4` existence of a decidable presentation of `A_K` (the hard
  core); `D13` `H0(M_c)` and its negation; `D15` no certificate outside the Kepler, homographic
  and Sitnikov strata; `D16` a dynamics-preserving universal embedding (route (ii)).
- **Dynamical classification:** `D1` existence of `limsup`/`liminf` of `S`; `D2` Chazy
  trichotomy as a dynamical classification; `D17` stratum membership; `D18` lift-frame reading.
- **Recursion theory / textbook:** `D3` `Sigma_1 = r.e.` closure; `D11` a fixed finite machine has
  undecidable finite-input behaviour; `D12` the `Sigma^0_2`/`Pi^0_2` level of the gate and horn.
- **Computability of the flow:** `D5` flow computability on `X`; `D6` the two-quantifier escape
  test; `D19` class bounds `B,P ∈ Sigma_2`, `O ∈ Pi_2`.
- **Sources, read-only:** `D7` `c4-t3-s3-l1` Theorem 5; `D8` reduced Herman on `M_full`;
  `D9` `V_x` is the computable `Q`-Zariski closure; `D10` program-input hardness of notes 5/27;
  `D14` thin-set arithmetic; `D22` every quoted-but-unread source.
- **Out of scope for T3:** `D20` dovetail totality and full-scheme soundness (siblings T1, T2);
  `D21` the dynamical two-horn applicability; `D23` numeric evidence; `D24` A06/A15/wave rules.

## Needed features (insufficient alone)

- **chemlean `ode-flow`** — for `D5`, `D6`, `D19`; the validated integration and escape tests.
- **chemlean `program-formula`** — for the model-to-code joins around `V_K` and `D4`.
- **Source reads** — Chazy (1922), Herman (ICM 1998) and Julliard-Tosel, Pila-Wilkie and Bruns,
  notes 5 and 27, GMPS (2022). Each is currently quoted, not read, and nothing rests on it.
- **Open mathematics** — `D4`, `D13`, `D15`, `D16` must be decided by a proof, not by a rule;
  these are why the classification is `math-open` rather than `missing-chemlean-feature`.

## Joins made by reading, and sources

The four consumed strict leaves declare **no** join by reading and use **no** outside source as a
proof step. Their steps are set extensionality, a finite truth table, integer evaluation, and
Boolean bookkeeping. This report adds no join: it is a read-only classification. The child's own
open content already rests on the named joins `J3`, `J5`, `J1`, `J2`, `J-S3`, `J-Her`, `J-L5'`,
`J-N27`, `J-P3`, `J6`, `J7`, all unchanged and all still open.

Sources opened and read this session: `LEAF_B.md` rows T and T3, `b4-t-termination-coverage.md`
and its `.chem.py`, `M2-PARENT-INVENTORY.md`, `M2-STRICT-REGISTRY.md`, `CHEMLEAN-GAP-MAP.md`,
`m1-extract-t3.md`, and the four micro-leaf `.md` files `m2-g1207`, `m2-g1337`, `m2-g0949`,
`m2-g0366` with their programs. Sources quoted, not read: Chazy, Herman, Julliard-Tosel, Bruns,
Pila-Wilkie, GMPS, notes 5 and 27; nothing here rests on them.

## Checks run (fresh, this session)

No new program was written, so there is no new program to check. The consumed programs were run
fresh:

- `uv run chemlean` on `m2-g0366.chem.py`, `m2-g0949.chem.py`, `m2-g1207.chem.py`,
  `m2-g1337.chem.py`: all exit 0 (`ok (8 / 7 / 3 / 10 theorems)`); `g1207` rests 2 of 3 on its
  stated antecedents.
- `uv run chemlean three_bodies/leaves/b4-t-termination-coverage.chem.py`: exit 0,
  `3 theorems proved by finite search / exact check`, `not finished (14 theorems; resting 11 on
  sorry)`.
- `uv run chemlean --sorries three_bodies/leaves/b4-t-termination-coverage.chem.py`: exit 0,
  lists the same 11 named gaps: `chazy_trichotomy_on_X`, `witness_search_is_semidecision`,
  `flow_computable_on_X`, `escape_two_quantifiers`, `reduced_herman_on_M_full`, `h0_Mc`,
  `vx_is_computable_from_the_start`, `no_certificate_outside_kepler_homographic_sitnikov`,
  `um_universal_machine_in_flow`, `robust_scheme_incompleteness_input_N27`,
  `a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`. None is discharged.
- `uv run ruff check` on the five programs above: `All checks passed!`.
- `uv run ruff format --check` on the same five: `5 files already formatted`.

## What is not claimed

No strict closure. No consumer is written and no fake composition is offered. T3 remains open:
four of its fifteen eligible obligations are strict, and its coverage core (`D4`) plus the
Herman, arithmetic, embedding and source inputs are all open or unread.
