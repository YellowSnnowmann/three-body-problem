# h6-shared-join-25-h-unit-conversion-refutes-p4

Shared join **25** of the H cluster. Type: arithmetic / J-coordinates. It closes, once, the unit
conversion that the H4 pullback uses in `v = (C - sigma p)/p^2`, and the resulting refutation of the
task's condition `d >= K'' p^4`. Program:
[h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py](h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py).

**Status: proved. No `sorry`, no join made only by reading, no open reduction, no missing case.**
Every algebraic step is exact and is checked by the companion program for every case. The one step
outside exact algebra is the restatement `d = p^s` of the test `p^5 <= d` as `s <= 5`; it is proved
below from `ln p < 0` and the monotonicity of `ln` (section D), not read from any note or leaf. The
node is **not** strictly closed only because [H-CLOSURE](H-CLOSURE.md) additionally requires an
independent second-agent check, which this single-agent pass did not perform. That is the same bar
that leaves the sibling shared join
[h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md)
`proved` but not strictly closed.

## The shared statement

Let `p > 0`, and let `C`, `sigma`, `d` be real. Define the chart

    v(C) := (C - sigma p)/p^2,          at fixed p and sigma.                                  (C)

**SJ25 (unit conversion and the three thresholds).**

1. **(Shift.)** For every real `delta`, `v(C + delta) - v(C) = delta/p^2`. For the actual shift
   `delta = p^7` this is `p^5`. *(Program: `a_C_shift_by_delta_moves_v_by_delta_over_p2`,
   `a_C_shift_by_p_seven_moves_v_by_p_five`.)*
2. **(Tube.)** A tube of radius `d p^2` in `C` is a tube of radius `d` in `v`:
   `(d p^2)/p^2 = d`. *(Program: `a_C_tube_of_radius_d_p2_is_d_in_v`.)*
3. **(Converted pullback test.)** Comparing the `v`-shift `p^5` with the `v`-tube radius `d` gives
   `p^5 <= d`. With `d = p^s` and `0 < p < 1` this is `s <= 5`; if the comparison is strict,
   `p^5 < d`, it is `s < 5`. *(Sections B and D; the inequality itself is the conversion of 1 and 2.)*
4. **(Literal reading.)** Comparing the `v`-shift `p^5` with the **unconverted** `C`-radius `d p^2`
   gives `p^5 <= d p^2`, which for `p > 0` is exactly `d >= p^3`. With `d = p^s` it is `s <= 3`
   (strictly `s < 3`). *(Program: `the_literal_reading_implies_d_at_least_p_cubed` and its
   converse.)*
5. **(Where `p^4` comes from.)** An unweighted `p^6` error compared with the `C`-radius `d p^2`
   gives `p^6 <= d p^2`, exactly `d >= p^4` (`s <= 4`). This is the first attempt's rejected test.
   It is **not** produced by the shift `p^7`: the converted exponent is `7 - 2 = 5`, not `4`.
   *(Program: `the_unweighted_p_six_error_implies_d_at_least_p_fourth` and its converse;
   `the_exponent_bookkeeping_of_the_three_readings`.)*
6. **(Ordering.)** For `0 < p < 1`, `p^5 < p^4 < p^3`. Hence `d >= p^4` is strictly stronger than
   the converted test `d >= p^5`, and strictly weaker than the literal test `d >= p^3`; the three
   thresholds are different. *(Program: `the_three_thresholds_are_strictly_ordered`.)*
7. **(Route B.)** The two-end energy pullback of route B imposes **no** polynomial lower bound
   `d >= K p^k`. Its conditions on `d` are `d <= d0` and the band width; the only `d`-`p` link is
   the exclusion's exponential cutoff `d >= h_* = exp(-a/p^3)`. The p-only error constant
   `A = C p^4` contains `p^4`, but never as a threshold on `d`. Thus neither `p^3` nor `p^4`
   occurs as a polynomial `d`-threshold in route B. *(Section E, read from the consumer.)*

The statement to be closed is exactly: **the coordinate conversion is the substitution (C); it gives
`p^5` and `d`, hence `p^5 <= d` (`s <= 5`); the literal reading gives `d >= p^3`; the exponent `4`
comes only from the unweighted `p^6` comparison `6 - 2 = 4`; route B has none of these.**

## Consumer

Only one consumer is listed in the task.

* **[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)**, **read in
  full** (303 lines). Its instances:
  - **Section 7**, "The answer to the question as posed, and the refutation of `d >= K'' p^4`",
    states the shared arithmetic in the same words: "in `v = (C - sigma p)/p^2` a shift `p^7` in
    `C` is `p^5` in `v`, a tube `d p^2` in `C` is `d` in `v`, so the pullback test would be
    `p^5 <= d` (`s < 5`), not `s < 4`; read literally (`p^5` against the radius `d p^2`) it needs
    `d >= p^3`. Neither `p^3` nor `p^4` occurs in the derived route-B conditions, which carry no
    `p` on the `d` side at all."
  - **Section 6** uses the corrected statement: the pullback closes every `s > 0`, and the only
    exclusion cutoff is `d >= h_* = exp(-a/p^3)`.
  - **Sections 3 to 5** supply the route-B structure quoted in section E: the two end tests have
    `p`-only smallness conditions and `d`-only range conditions.
  - **Its companion program** (`h4-k4-cnew-traverse-end-energy-tests.chem.py`), read from the
    header through the energy section and again at the unit theorem: line 458,
    `the_task_test_d_above_kpp_p4_has_the_wrong_units`, checks `p**5 <= p**3`,
    `p**4 <= p**3`, `5 - 2 == 3` and `7 - 2 == 5`. The present leaf proves the sharper exact
    equivalences (`iff`) for both the literal and the unweighted comparisons, the actual chart
    shift `p^7 -> p^5`, and the strict ordering of the three thresholds. It therefore covers, and
    strengthens, the consumer's instance; no case of the consumer is dropped.

## Sources, with read status

* **h4-k4-cnew-traverse-end-energy-tests.md**: **read in full**, all 303 lines. Used for the
  consumer instance and the route-B structure.
* **h4-k4-cnew-traverse-end-energy-tests.chem.py**: **read**: header (lines 1 to 60), the unit
  theorem (lines 458 to 467), the straddle theorem (lines 473 to 481), and the named-input
  section (lines 486 to 500). The unread parts are the scalar energy algebra, which is not a
  premise here.
* **[r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md)**: **read in full** (200 lines). The
  arithmetic is in the verdict item 1 (lines 13 to 16) and section 6 (lines 175 to 176); section 5
  (the table, lines 154 to 169) records the unweighted `O(p^6)` row whose ceiling is `s < 4`, which
  is where `p^4` belongs. Section 7 is the remaining-obligations list.
* **r3-k4-cnew-h4-pullback.chem.py**: **read**: header (lines 1 to 22) and
  `the_task_test_p5_inside_dp2_needs_d_above_p3_not_p4` (lines 28 to 32), which checks
  `5 - 2 == 3`, `4 + 2 > 5`, `7 - 2 == 5`.
* **[Note 185](../notes/185-b-shrinking-band.md)**: sections 1, 2 and 5, and the end of section 4,
  **read** (lines 1 to 120 and 240 to 360). Used only for the exclusion cutoff
  `exp(-a/p^3) <= d <= d0` (section 1) and the exponential width of section 5; the unit conversion
  does not depend on it. Sections 3, 6 and 7 not read in this pass.
* **Related occurrences, read for coverage, not premises**: [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md)
  section 6 (lines 285 to 300: `p^5 <= p^4 < p^6 < p^7`, "no physical shift meets the `p^M`
  tube") and [CORE-H-k4-cnew](CORE-H-k4-cnew.md) item 4 (lines 200 to 202: the same unit
  refutation). They state the same facts; this file covers them.
* No paper was read. No float run was used.

## Proof

### A. The chart conversion is one substitution

`v(C + delta) = ((C + delta) - sigma p)/p^2` and `v(C) = (C - sigma p)/p^2`, both at the same `p`
and `sigma`. Subtracting,

    v(C + delta) - v(C) = ((C + delta - sigma p) - (C - sigma p))/p^2 = delta/p^2.

This is an identity for every `delta`, with no approximation and no hypothesis except `p != 0` (and
`p > 0` in the tree). Taking `delta = p^7` gives `p^7/p^2 = p^5`. The same scaling acts on a tube:
a `C`-tube of radius `d p^2` is the set `|C' - C| <= d p^2`, whose image is

    |v(C') - v(C)| = |C' - C|/p^2 <= (d p^2)/p^2 = d,

so its `v`-radius is `d`. This is SJ25(1), (2).

### B. The converted test and the literal test

The pullback test is: the `v`-shift lies inside the `v`-tube. By A the shift is `p^5` and the tube
radius is `d`, so

    p^5 <= d.                                                                                  (2)

If instead one forgets to convert the tube and compares the `v`-shift `p^5` with the `C`-radius
`d p^2`, the test is

    p^5 <= d p^2.                                                                              (3)

Since `p > 0`, `p^2 > 0`; dividing (3) by `p^2` gives `p^3 <= d`. Conversely `d >= p^3` multiplied
by `p^2 > 0` gives (3). So (3) is exactly `d >= p^3`. This is SJ25(3), (4), and both directions are
program theorems.

### C. The exponent `4` is the unweighted `p^6` test, not the shift

The exponents in the three readings are read off by subtraction:

| reading | comparison | exponent on `d` | threshold |
|---|---|---|---|
| converted | `p^7/p^2 <= d` | `7 - 2 = 5` | `d >= p^5` (`s <= 5`) |
| converted tube | `(d p^2)/p^2` | `2 - 2 = 0` | radius `d` |
| literal | `p^5 <= d p^2` | `5 - 2 = 3` | `d >= p^3` (`s <= 3`) |
| unweighted first attempt | `p^6 <= d p^2` | `6 - 2 = 4` | `d >= p^4` (`s <= 4`) |

The first row is the actual shift: the `C`-shift is `p^7`, not `p^6`. The last row is the rejected
first attempt, whose error in `E` or `B` was the unweighted `O(p^6)` and whose tube was `d p^2`; the
source records its ceiling `s < 4` at section 5, row 1. So `p^4` is `6 - 2`, and it would come from
the conversion only if the `C`-shift were `p^6` (`p^4 * p^2 = p^6`). The tree's shift is `p^7`, and
`p^6 != p^7` for `p != 1`; the program checks both. This is SJ25(5).

For `0 < p < 1` the three thresholds are strictly ordered: `p^5 < p^4 < p^3` (multiply `p^4 < p^3`
by `p > 0` to get `p^5 < p^4`). Hence `d >= p^4` is strictly stronger than the converted test
`d >= p^5`: it throws away the real bands with `p^5 <= d < p^4`, i.e. `4 < s <= 5`. It is also
strictly weaker than the literal test `d >= p^3`. So `d >= K'' p^4` is neither the converted test
(2) nor the literal test (3). This is SJ25(6).

### D. The `s` restatement

Let `d = p^s` with `0 < p < 1` and `d > 0`, and put `s = ln d / ln p`; this is the definition of the
exponent with base `p`. Because `0 < p < 1`, `ln p < 0`. The logarithm is strictly increasing on
`(0, oo)`, so

    p^5 <= d   iff   5 ln p <= ln d   iff   5 >= ln d / ln p = s,

where the last step divides by `ln p < 0` and reverses the inequality. Thus the converted test (2)
is exactly `s <= 5`; when the test is strict, `p^5 < d` gives `s < 5`. Applying the same argument to
(3) and to the unweighted test gives `s <= 3` and `s <= 4`. These are the senses in which the
pullback threshold is `s < 5`, the literal threshold is `s < 3`, and `s < 4` belongs to the
unweighted comparison. The two facts used are `ln p < 0` for `0 < p < 1` and the monotonicity of
`ln`; both are elementary properties of the logarithm, stated here, not read from a note. The exact
algebraic content (2), (3) and `6 - 2 = 4` is fully checked by the program without this step.

### E. Route B has no polynomial `d`-threshold

Route B is the two-end energy pullback of the consumer, sections 3 to 5. It tests only the two ends
of the traverse through the energy identity

    D(t) = -rho B_phys/p^2 + e,      |e| <= A xi^3,      A = C p^4,      C free of d.

The two tests are:

* **(L)** at a remote point, with `A xi_max^2 <= rho K/4` (a condition on `p` alone, free of `d`);
* **(H)** at the start, with `A xi_max^3 <= rho b0/2` (again `p` alone) and `d <= d0`
  (`d0 = rho b0/14`, or the sharp `2 rho b0/25`).

Their conclusions are `t <= 2d` and `t >= 5d`. The only conditions on `d` are `d <= d0` and the
band width; there is no lower bound `d >= K p^k`. The only place where `d` and `p` are linked in
route B is the exclusion cutoff `d >= h_* = exp(-a/p^3)` of note 185 section 5, which is
exponential, not a monomial. The quantity `A = C p^4` does contain `p^4`, but it appears in the
p-only smallness conditions `A xi_max^2 <= rho K/4`, `A xi_max^3 <= rho b0/2`, never as a lower
bound on `d`; it is not a counterexample to "no polynomial `d`-threshold". The symbol `p^3` appears
in route B only inside `exp(-a/p^3)`, which is the exponential cutoff, not `d >= K p^3`. This is
SJ25(7); the structural facts are read from the consumer's sections 3 to 5 and note 185 section 5.

### F. What is refuted

The task's condition `d >= K'' p^4` is not implied by the coordinate conversion. The conversion
gives `p^5 <= d`, i.e. `d >= p^5` (`s <= 5`). The literal reading gives `d >= p^3` (`s <= 3`). The
exponent `4`, and hence `d >= p^4`, comes only from comparing an unweighted `p^6` error with the
`C`-tube `d p^2`. That unweighted reading was the first attempt; it is not route A's pullback in
`v`, and it is not route B. Route B imposes no polynomial threshold at all. Therefore the task's
`s < 4` ceiling is an artifact of the unweighted first attempt, and the pullback itself adds no
ceiling: the converted test allows every `s <= 5`, the result used by the consumer.

## Consumer instance, checked

The consumer's `C`, `sigma`, `p` are the tree's; its shift is `p^7` at sections; its tube is the
`C`-tube of radius `d p^2`; its route B is the two-end energy pullback. Substituting those values
into SJ25(1)-(7) gives exactly the consumer's section 7 statements, with the sharper `iff` forms and
the explicit origin of `p^4`. Its program's `p**5 <= p**3`, `p**4 <= p**3`, `5 - 2 == 3`,
`7 - 2 == 5` are the ordering and the two subtractions here (`the_three_thresholds_are_strictly_ordered`,
`the_exponent_bookkeeping_of_the_three_readings`). No consumer case is dropped, no bound is widened,
and the claim `d >= K'' p^4` is refuted rather than assumed.

## What is strict, and what remains

* **Program.** `uv run chemlean` on the companion program: `ok (10 theorems; resting 9 on
  assumptions)`. The 9 are the `with given` every-case hypotheses (`p > 0`, the defining equations,
  the antecedent inequality), not open obligations, exactly as in the consumer's program. There is
  **no `sorry`**: `uv run chemlean --sorries` lists nothing. There is no open reduction.
* **No read join.** The arithmetic rests on no note or leaf. The consumer is read to identify the
  instance, and the route-B structural claim in E is a reading of the consumer's own derivation;
  the algebraic refutation F does not depend on it. Note 185 is read only for the exponential
  cutoff, which is context for E, not a premise of the conversion.
* **The one non-algebraic step** is the change of variable `d = p^s` in D. It is proved from
  `ln p < 0` and the monotonicity of `ln`. If the tree counts that elementary real fact as an
  analysis base, it is the only one, and it is not a read join.
* **Strict closure.** Not claimed, under [H-CLOSURE](H-CLOSURE.md)'s rule that a node needs an
  independent second-agent check. This pass is single-agent. Nothing mathematical remains open.

## Checks run

```
uv run chemlean three_bodies/leaves/h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py
uv run ruff check three_bodies/leaves/h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py
uv run ruff format --check three_bodies/leaves/h6-shared-join-25-h-unit-conversion-refutes-p4.chem.py
```

`chemlean` -> `ok (10 theorems; resting 9 on assumptions)`; `--sorries` lists nothing;
`ruff check` -> `All checks passed!`; `ruff format --check` -> `1 file already formatted`. Only the
two files of this leaf were written; no other file was edited. `--sorries` on
`general_theorem.chem.py` was not run: this leaf edits no file that program imports. No float run.
