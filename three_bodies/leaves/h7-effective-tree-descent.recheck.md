# Independent recheck: h7-effective-tree-descent, after repair

Verdict: **all findings of the original review are fixed in the repaired text,
with no claim weakened to make a check pass and no blocker hidden.**
`strict_closed = false`. The leaf is still a conditional hand reduction of the
finite-tree implication for the bounded subfamily. `NS` (B2) and the subpower
transport to H7 (B4) remain open, and no program checks the tree.

The reviewer of this pass did not edit the proof, launch agents or workflows,
and did not commit. The only file written is this recheck.

## What was read and run

* Read in full: the repaired `h7-effective-tree-descent.md` (461 lines,
  under the 500-line limit), the original `h7-effective-tree-descent.review.md`,
  and the `git diff` of the repair against `HEAD`.
* There is **no `h7-effective-tree-descent.chem.py`**. This leaf is a hand
  proof. So there is no program of this leaf to run under chemlean or Ruff;
  that part of the instruction is vacuous for this leaf. The parent program
  was used instead to check the leaf's programme-status claim.
* Fresh `uv run chemlean --sorries three_bodies/leaves/h7-effective-threshold-or-impossibility.chem.py`
  reports 10 theorems, `resting 4 on sorry, 6 on assumptions`, and names
  `bezout_lowers_dimension_and_multiplies_degree`,
  `descent_runs_on_every_irreducible_subvariety`,
  `no_algebraic_arc_of_the_series_with_all_orders_vanishing` and
  `dynamical_constants_are_explicit`. This is exactly the four the leaf lists.
* `uv run ruff check` / `ruff format --check` on the parent program reports
  pre-existing `E501` and `E741` violations (last touched in commit
  `c0d55a2`). They are not introduced by this repair and do not touch this
  leaf. The repaired file itself is Markdown, so Ruff/format do not apply to it.

## Finding-by-finding check

1. **NS unproved; the parent sorry is not discharged.** Fixed. Section 7 B2 now
   says the local-to-global certificate is "open and is not discharged by this
   leaf", and names `descent_runs_on_every_irreducible_subvariety` as staying
   `sorry`. The "Program status" paragraph repeats the four sorries, confirmed
   by the fresh run above. No overclaim.

2. **W1 boundedness is false for the H7 serial families; Section 6 had
   contradicted blocker 4.** Fixed and, if anything, strengthened. The old
   sentence that the notes "asserted to avoid precisely this problem by
   boundedness" is gone. Section 6 now says the subpower regime "is not a
   hypothetical for H7: it is the H7 regime", with the `x_c^2/H_c` example.
   A subpower hypothesis W1' (and W2', W3') is stated in section 2, explicitly
   as an unproved hypothesis. The opener and new "Scope of the lemma" both
   narrow FT to the bounded subfamily. Join 6 records that W1 is quoted and
   false for H7. "Only NS remains" is explicitly withdrawn in section 7. This
   is the key correction, and it is honest.

3. **W3 was strengthened from a sequence statement to an all-points statement
   without a listed join.** Fixed. W3 now says "This is an all-points
   statement" and spells out the gap from note 125 (4); join 7 lists it, and
   the "Smaller unlisted premises" list repeats it. It rests only on parent
   join 4 (uniform height), which is labelled quoted.

4. **The constant `O_P` in `(D)` must be uniform over `X cap A`; not derived.**
   Fixed. Step 2 now states the uniformity requirement, says it "is asserted,
   not derived, here (join B4a)", and separates the subpower version (B4b).
   The "Smaller unlisted premises" list repeats it. Marking a computation as an
   unshown join is conservative, not a weakening.

5. **Computable `s_0 = min_A s_A` needs exact comparison.** Fixed. Joins 8 and
   the new "Computable thresholds" paragraph in section 2 require the
   thresholds to be rational or exact real-algebraic, and B4a repeats it.

6. **Two small unlisted premises.** Both fixed. Section 2 now states the
   explicit premise `X` is contained in `W(R)`, records it as a join, and the
   "Smaller unlisted premises" list repeats it. Section 4 adds a dedicated
   "`s` identically zero on `A`" case as a vacuous leaf, separated from the
   nonzero-constant case, which keeps the case split exhaustive.

## B1 to B5

All five remain open and are now labelled to match the review. B4 is split into
B4a (bounded subfamily: uniform `O_P`, thresholds, number-field degree) and B4b
(subpower transport for H7). B4 is stated as **independent of NS** and as
blocking H7 even if NS is granted. That is the correction the review demanded.
B2 is named the true bottleneck.

## Independent check of the retained mathematics

The central implication still reads correctly after the edit. Termination is by
Krull's principal ideal theorem (a nonzero nonunit `P_A` in the domain `Q[A]`
forces a dimension drop), width is finite through (Z), and the recursion closes
without Konig. The cover is exhaustive because a real point of `A cap V(P_A)`
lies on a minimal prime, hence on some `Q`-irreducible child. The base cases
(`d=0` Galois orbit, `s` identically zero, positive-dimensional constant `s`,
unit `s`, `d=1` unit ideal, `d>=2` Hilbert search) exhaust the node types. The
subpower rewrite in step 4 is arithmetically consistent: choosing
`0<epsilon<(k-Cl)/2` keeps `k-Cl-2 epsilon>0`, and the `Cl+epsilon` form of
(W3') matches that margin. None of this was weakened in the repair; the added
text only narrows scope and lists hypotheses.

## Residual blockers after the repair

* **B1.** No-arc to local unit, at every node. Hand proposals.
* **B2.** Local-to-global certificate at an arbitrary irreducible `A` (note 125
  sections 3 to 5). Open. The parent sorry stays `sorry`.
* **B3.** Hilbert/Bezout facts. Standard, not proved here.
* **B4a.** Uniform `O_P`, rational thresholds, number-field degree in the
  bounded case.
* **B4b.** W1', W2', W3' and the subpower `(D)`/NS rewrite for the H7 serial
  families. Not formalised here.
* **B5.** Each series/fractional-root variant needs its own `W`, `F`, subpower
  check and NS.
* **Program.** No chemlean file for this leaf. The parent keeps four sorries.

## Bottom line

The repair fixes every finding of the original review, changes the scope claim
to the bounded subfamily where W1 actually holds, adds the missing W1'/W2'/W3'
statement as an unproved hypothesis, and withdraws the false "only NS remains".
No blocker was removed or softened. The leaf is still not an H7 result:
`strict_closed = false`.
