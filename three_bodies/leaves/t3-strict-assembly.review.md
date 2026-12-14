# Review of t3-strict-assembly: child T3 of parent T

Independent, adversarial review of the assembly report
[t3-strict-assembly.md](t3-strict-assembly.md) for child **T3** ("Coverage of every remaining
rational input") of parent **T** ("Combine sound certificates with a proof of termination"). The
report and every claimed dependency were read; no proof, program, ledger or report was edited.

## Verdict

**`strict_closed = false`. Classification `math-open` confirmed.** The report is sound and its
classification is correct, with two non-blocking wording imprecisions noted below. No consumer
program exists, and none should exist: the four strict micro-leaves that name T3 do not entail the
child, and the child's hard core is genuinely open mathematics, not a missing chemlean feature.

## The exact child statement

[LEAF_B.md](../../LEAF_B.md) row T3 is "Coverage of every remaining rational input"; row T is
"Combine sound certificates with a proof of termination". [m1-extract-t3.md](m1-extract-t3.md)
splits T3 into fifteen eligible one-step obligations (T3-01 … T3-15). [b4-t-termination-coverage.md](b4-t-termination-coverage.md)
is the canonical leaf: it is **reduced, not closed**, and its program is `not finished (14
theorems; resting 11 on sorry)`. The report's statement of the child — decidable `V_B, V_P, V_O`
complete and sound on the promise set `X`, with `X = B ⊔ P ⊔ O` — matches the ledger. No case of
the child is omitted or moved between children: T3-01 … T3-15 are exactly the eligible ledger
rows, and each is either consumed or listed as an open clause.

## The four strict micro-leaves

Only four rows of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) name T3 as consumer (grep over
the whole registry confirms exactly four). Each was read with its program and its `.review.md`;

| micro-leaf | ledger row | statement | independent verdict |
|---|---|---|---|
| [g1207](m2-g1207.md) | T3-01 | `A_K ∩ X = K` given `X ⊆ U`, `K ⊆ X`, `A_K = (U\X) ∪ K` | `m2-g1207.review.md`: sound, strict `true` |
| [g1337](m2-g1337.md) | T3-03 | `Acc ⊆ A_K` given the four set hypotheses | `m2-g1337.review.md`: sound, strict `true` |
| [g0949](m2-g0949.md) | T3-13 | five equal-bit-length Collatz pairs with `c(a) ≠ c(b)` | `m2-g0949.review.md`: sound, strict `true` |
| [g0366](m2-g0366.md) | T3-15 | `{Dense, H0}` is a dichotomy, `H0 := ¬Dense` | `m2-g0366.review.md`: sound, strict `true` |

Adversarial checks on the leaves themselves:

- **No hidden statement.** g1207's two conditional theorems rest on exactly the indicator encoding
  of `X ⊆ U`, `K ⊆ X`, the indicator Boolean law and `A_K = (U\X) ∪ K`; the conclusion
  `iA·iX = iK` is not among the givens. g1337's conditional theorems rest on exactly H1–H4, and
  its own control theorems show H2, H3, H4 are each load-bearing. Neither leaf smuggles the parent
  claim.
- **No `sorry`, no float, no source step.** `--sorries` lists nothing on all four; all four are
  exact finite Boolean/integer/set algebra. Each `.md` declares no join by reading, and I found
  none: the only moves not literally executed are "pointwise equality of indicators gives set
  equality" and "every element has one of the 16 membership patterns", both the definition of the
  encoding, not a sourced or numerical step.
- **Scope is honest.** g0949 and g0366 say in their own words that they carry no coverage content;
  g1207 and g1337 say they close only one set-algebra row. None claims T3-03, T3 or T.
- **One documentation blemish, not a soundness defect.** g1337's `.md` still says "strict closure
  is not claimed here", but its independent review grants strict and the frozen registry lists it;
  the assembly correctly relies on the registry + review, not on the stale status line. g0366's
  `.md` cites a sensitivity theorem name (`wrong_h0_is_refused`) absent from its program; the
  review records this and confirms soundness is unaffected. Neither changes any consumed
  statement.

## Why the four do not compose into T3

Verified independently. g1207 and g1337 are implications over an arbitrary kind set `K`; they say
"if a set `K` has such an accepted set, then this set identity holds". They do not assert that
`B`, `P`, `O` are r.e., do not construct a decidable presentation of any `A_K`, and do not mention
`V_B, V_P, V_O` or the flow. g0949 and g0366 are finite bookkeeping with no coverage content. The
conjunction of the four therefore does not entail "there exist decidable `V_B, V_P, V_O`
complete and sound on all of `X`". The gap is exactly the dropped content D1–D24 of
`m1-extract-t3.md`: D4's existence of the presentation, the dynamics (D1, D2, D13, D15, D17,
D18), recursion theory (D3, D11, D12), flow computability (D5, D6, D19), the Herman/Zariski/thin-set
inputs (D8, D9, D14), the embedding (D16), and the unread sources (D7, D10, D22). Writing a
consumer that took those as givens would be disguised composition; the author's refusal to write
one is correct.

The eligible-rows accounting is correct: 4 rows have strict leaves (T3-01, T3-03, T3-13, T3-15),
and the other 11 (T3-02, T3-04 … T3-12, T3-14) are named as open clauses, 4 + 11 = 15.

## Classification check

`CHEMLEAN-GAP-MAP.md` line 149 tags T3 `OD PF SJ MO` and names `flow_computable_on_X`, the
textbook `Sigma_1` step, the open `h0_Mc`, and unread Chazy/N27. The canonical program's eleven
named gaps are exactly those in the report:
`chazy_trichotomy_on_X`, `witness_search_is_semidecision`, `flow_computable_on_X`,
`escape_two_quantifiers`, `reduced_herman_on_M_full`, `h0_Mc`,
`vx_is_computable_from_the_start`, `no_certificate_outside_kepler_homographic_sitnikov`,
`um_universal_machine_in_flow`, `robust_scheme_incompleteness_input_N27`,
`a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour`. Some of these are textbook
recursion theory rather than open research (J5, D3, D11), but D4's existence of a presentation,
D13 `H0(M_c)`, D15 completeness off the three strata, and D16 the dynamics-preserving universal
embedding are open mathematics, and the named sources are quoted not read. Filling `ode-flow` and
`program-formula` would not decide any of them. So `math-open`, not `missing-chemlean-feature`, is
the right label, and `strict_closed = false`. This agrees with the independently written sibling
reports [t1](t1-strict-assembly.md) and [t2](t2-strict-assembly.md).

## Fresh checks (this review)

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

- `uv run chemlean` on `m2-g0366.chem.py`, `m2-g0949.chem.py`, `m2-g1207.chem.py`,
  `m2-g1337.chem.py` — all exit 0, `ok (8 / 7 / 3 / 10 theorems)`; g1207's two conditional
  theorems rest on its stated antecedents. Matches the report.
- `uv run chemlean three_bodies/leaves/b4-t-termination-coverage.chem.py` — exit 0, three exact
  theorems (`the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple`,
  `finite_bit_strings_inject_into_dyadic_rationals`,
  `input_size_does_not_determine_a_fixed_rule_s_behaviour`), then
  `not finished (14 theorems; resting 11 on sorry)`. Matches.
- `uv run chemlean --sorries` on the same program — exit 0, lists exactly the eleven named gaps
  above. Matches the report line for line.
- `uv run ruff check` on the five programs — `All checks passed!`; `uv run ruff format --check` —
  `5 files already formatted`. Matches.
- No assembly program exists, so there is no assembly program to check; that is correct given no
  consumer is written. No new program was added, so no new-program check is owed.

## Non-blocking observations

1. **"No other registry row feeds T3" is literally true but could be read too strongly.** Rows
   naming parent `T` only — e.g. g0005 (finite `B,P,O` partition model) and g0601 (the same
   Collatz finite shadow) — contain fragments overlapping T3-07/T3-13, and a strict row could in
   principle be reused across children. I checked them: none supplies any coverage, presentation
   or `V_K` content, so adding them would not change the verdict. The sentence is about
   T3-consumer rows and is accurate as written.
2. **D4 naming slippage.** `m1-extract-t3.md` defines D4 as the equivalence "coverage iff `A_K` is
   r.e." (which needs D3), while the report calls D4 "existence of a decidable presentation of
   `A_K`". The substance is right — the missing mathematical content is the existence, and the
   equivalence itself is textbook — but the label is used for the hard core rather than the
   ledger's equivalence. A reader should not take this to change what remains open.

Neither observation is a gap, a `sorry`, a read join or an open reduction in the assembly's own
reasoning.

## Scope

This certifies the assembly report only. It closes neither T3 nor T, and no `sorry` of the tree is
discharged. T3 remains open: four of its fifteen eligible obligations are strict; the coverage core
(D4), the Herman/arithmetic inputs (D8, D9, D13, D14), the embedding (D16) and the unread sources
(D7, D10, D22) are all still open or unread.
