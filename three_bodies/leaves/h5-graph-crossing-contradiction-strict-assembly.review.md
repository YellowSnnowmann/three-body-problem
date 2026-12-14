# h5-graph-crossing-contradiction-strict-assembly.review: independent review

Reviewer pass, 2026-12-14, of
[h5-graph-crossing-contradiction-strict-assembly.md](h5-graph-crossing-contradiction-strict-assembly.md)
for parent **H5**, child **h5-graph-crossing-contradiction**.

**Verdict: the assembly's conclusion is confirmed.** The child is not strict
(`strict_closed=false`) and its exact classification is **`math-open`**. Two
stated reasons and one table fact in the assembly are imprecise; neither changes
the verdict. Details and evidence below.

## 1. Fresh checks (re-run by this reviewer)

All from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

- `uv run chemlean three_bodies/leaves/h5-graph-crossing-contradiction.chem.py`
  exit 0, prints `not finished (20 theorems; resting 2 on sorry, 16 on
  assumptions)`. Matches the assembly exactly.
- `uv run chemlean --sorries ...` lists exactly the two named gaps, at lines 166
  (`the_circle_separates_the_two_ends_of_the_extended_cylinder`) and 172
  (`a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d`). Matches.
- `uv run ruff --version` is 0.17.7. `uv run ruff check` on the untouched child
  program reports 4 `E501` errors; `ruff format --check` says "1 file would be
  reformatted". This is the pre-existing state the assembly reports; the worktree
  baseline is dirty from unrelated scratch files.
- **No assembly program exists.** `ls three_bodies/leaves/h5-graph-crossing-contradiction-strict-assembly*`
  returns only the `.md`. No new chemlean or Ruff target, as the assembly states.
- `general_theorem.chem.py --sorries` was not re-run here. No proof file was
  changed by the assembly, so its standing single `sorry`
  (`what_is_left_is_open`, line 328) is untouched by this pass.

## 2. Classification: `math-open` confirmed

Independent support, not merely repeated from the assembly:

- [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md) line 240 tags the child `EH EL SJ OT`.
- The same file lists it under "Still blocked by `math-open`/`other` even if
  filled" in two groups: line 76 (`events-happen`) and line 106 (`exp-log`).
  So the named chemlean features are insufficient by the map's own accounting.
- [h5-graph-crossing-contradiction.md](h5-graph-crossing-contradiction.md)
  lines 76-79 and 320-325 record that the invariant-curve theorem is **quoted,
  not read**, and that Z2 and the constants are ineffective. That is an open
  reading, not a missing checker rule.
- [H-README.md](H-README.md) proves-conditional row: "Two `sorry`, joins Z1 to
  Z6, P1 to P5. Weakest: Z4 (extension to a whole-cylinder homeomorphism)."

`missing-chemlean-feature` is wrong: filling the listed features would still
leave the quoted Herman theorem and the hand analyses Z2, P1, P2, P4. `strict`
is wrong: two program `sorry` plus the read joins.

## 3. Dependencies the assembly claims, checked

| Assembly claim | Independent check | Result |
|---|---|---|
| No row of `M2-STRICT-REGISTRY.md` names this child as consumer | grep of registry for `h5-graph-crossing-contradiction`, `graph-crossing`, `graph.crossing` finds nothing; only H5 row is `g1725` for sibling `h5-hyperbolic-max-step` | Confirmed |
| Z1 is the conclusion of non-strict `h5-two-sided-zero-threshold-decay` (joins J1-J6) | Read that leaf: joins J1-J6 listed at its top, J3 flagged as "most worth a second look"; its Part B is the shadow bound | Confirmed non-strict |
| Z2, Z5, Z6 are hand analyses from notes 184/185 | Child §"Joins by reading" states them as note statements; no program checks them; extract D02, D05, D06 are marked unproved reads | Confirmed |
| Z3 weighted metric and F2 are reads; F3 says Z4's strip-to-cylinder extension was not constructed | Child lines 341-355 (F2, F3) read directly; F3: "I did not construct it" | Confirmed |
| P1, P2, P4 are hand analysis; P5 structural | Child §5.1-5.4 and Z/P list read directly; no exact certificate in the program | Confirmed |
| h6-shared-join-20 does not match P2's hypotheses | Read join-20: it proves `3/4 <= g <= 5/4` only on the square `|x-1|, |y-1| <= 1/20`. Child P2 assumes only "`g` between two positive constants". Hypotheses do not match | Confirmed |
| h6-shared-join-17 is strict scalar but supplies no non-scalar step | Read join-17: exactly strict (`sound`, `strict_closed=true`); it proves `B_phys >= -K/R_phys` for the `h4-k4` consumer, scalar only. H-CLOSURE corroborates "physical energy" among the eight strict shared joins | Confirmed |
| Other touching leaves are non-strict | Read the status lines of `global-barrier-endpoint`, `shadow-impossible`, `herman-direct-band-separation`, `herman-circle-is-a-graph`; all `proved-conditional` on read joins | Confirmed |
| The graph-separation leaf "cannot be composed" | See section 4 | Conclusion right, stated reason imprecise |

## 4. Does the strict topology leaf compose into step 4?

The child's step 4 (child lines 156-172) needs four things: (a) the graph `C`
separates the cylinder into two open connected sides with `A\C = U+ u U-`;
(b) `G~` maps each side into a side; (c) `G~` is an end-preserving homeomorphism
of the **whole** cylinder with `G~(C)=C`; (d)
[h4-k8-topology-graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md)
supplies (a) in full, in words, and its own section 8 explicitly **does not
supply** the side-selection or the global extension: "Which side an invariant
graph's homeomorphism preserves ... That is h5's Z4". So the leaf cannot compose
into the whole of step 4.

Two corrections to the assembly's *framing*:

1. **The "words, not chemlean" reason is too strong as stated.** The assembly
   says the leaf cannot compose because "chemlean cannot state continuity,
   connectedness or a homeomorphism". But the project's strict bar accepts an
   independently reviewed words-level proof: H-CLOSURE lines 18-23 count the
   eight shared joins and older H leaves as strict on exactly that basis, and the
   topology leaf claims `strict_closed=true`. The decisive reason is not "words
   vs chemlean" but that the leaf disclaims exactly the end-preservation, global
   extension and invariant-circle content step 4 still needs (parts b and c).
2. **Calling that leaf a "strict leaf" is contested.** H-CLOSURE (written
   2026-12-14 04:33, after the leaf's 2026-12-13 22:13) records at lines
   172-175: the k8 `graph-separation-elementary` "second agent" pass "is a
   self-read", and lists its `strict_closed=true` claim as not a genuine
   independent check. Under the project's own later closure audit the leaf is
   **not** genuinely strict. This only strengthens `strict_closed=false`.

Neither correction changes the outcome: even granting the full words-level
separation, step 4 still rests on Z4 (a quoted theorem plus an unconstructed
extension), which no strict leaf supplies.

A related point on Claim T: the assembly says the IVT needs "a rule chemlean does
not have". The same topology leaf actually proves the IVT in words (its Lemma
D'). The genuine open input for Claim T is the **continuity of `t`** on the
prefix (child F6), which comes from the smooth chart of note 185 section 2 (P1),
a read join. Again the verdict stands, but the reason is continuity, not the IVT.

## 5. Whole-statement coverage

The assembly quotes the child statement verbatim from child section 1 (compare
lines 83-91). Both parts are handled: Part 1 (exclusion) rests on Claim T
(`sorry`) and step 4 (`sorry`); Part 2 (conversion) uses Part 1 through `d >= h_*`
(child §5.6), and rests on P1-P4 and the scalar checks. No case is dropped: the
reverse direction is by reading (child lines 188-192), and the prefix-length-80
case is F5. The assembly does not overclaim: it states plainly no consumer is
written and no fake composition is offered.

## 6. Findings

1. **Confirmed verdict.** `strict_closed=false`; classification `math-open`.
   The two program `sorry` and the read joins Z1-Z6, P1-P5, the quoted Herman
   theorem and the F2/F3 defects all block strict closure. The gap map
   independently places the child under "blocked even if features filled".
2. **Reasoning imprecision (non-fatal).** The assembly's central argument
   "chemlean cannot state topology/IVT, so it cannot compose" is weaker than the
   project's actual strict bar, which accepts independently reviewed words-level
   proofs. The correct reasons are the leaf's own disclaimer of end-preservation
   and the global extension, and the fact that Z4 (Herman) is quoted, not read.
3. **Mislabel (non-fatal).** The assembly calls
   `h4-k8-topology-graph-separation-elementary` a "strict leaf". H-CLOSURE
   lines 172-175 (later than the leaf) records its second-agent pass as a
   self-read and its `strict_closed=true` claim as not a genuine independent
   check. The label is at least contested.
4. **Unsupported table fact (minor).** The assembly's P3 row says "the child's
   own program already proves its scalar use". The child program has no theorem
   deriving `B_ph >= -K/R` or `-rho B_ph/p^2 <= rho K xi_ph`; P3 is a hypothesis
   there. Join-17 does supply that scalar bound, but the child program does not.
5. **The assembly correctly refuses to write a program.** A
   `-strict-assembly.chem.py` here would only rename the two `sorry` strings or
   restate Z/P as `given` hypotheses; that is disguised composition, which the
   project forbids. No such file exists.

## 7. What this review does not do

No proof, report, ledger or program was edited; only this review file was
written. No agents or workflows were launched. Nothing was committed. The
assembly's own no-consumer program is consistent with the strict rule.
