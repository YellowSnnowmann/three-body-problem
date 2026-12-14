# h6-shared-join-38-h-j-telescope: the ripple increments telescope for every `N`

Shared join **h-j-telescope**. The source is section 8 of
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
display (8.1) and the sentence after it: the ripple increments telescope over `N` consecutive
sections because `end_j = start_{j+1}`. The consumer's program checks one three-increment
instance, four section values, and its theorem says "the general case is the same sum" without a
general proof. This file proves it once, for every `N`, by the finite induction of the task.

Program: [h6-shared-join-38-h-j-telescope.chem.py](h6-shared-join-38-h-j-telescope.chem.py).
`uv run chemlean` on it says "ok (6 theorems; resting 2 on assumptions)".
`--sorries` lists no `sorry`. `uv run ruff check` and `uv run ruff format --check` pass.

**Verdict: independently strict.** A second Sonnet agent returned `sound`, `strict_closed=true`,
and fresh coordinator checks passed. Every step of the induction is shown below, and the general induction is
checked by chemlean's `repeats` rule (proof by induction over any number of steps). There is no
`sorry`, no new join made by reading, and no open reduction. The statement is an **implication**:
its one hypothesis is H-SECT, `delta(end_j) = delta(start_{j+1})`, the consecutive-section
identity the consumer already states. H-SECT is not proved or re-derived here; it is the
statement's premise. Nothing about the dynamics, the size of `delta`, or the section construction
is assumed beyond it.

## The shared statement

Let `N >= 1` be a whole number. Let `delta` be a real-valued function of the section state. Let

    s_0, s_1, ..., s_N

be `N + 1` consecutive section states, circuit `j` running from `s_j` to `s_{j+1}`. Write
`start_j := s_j` and `end_j := s_{j+1}`, so that (H-SECT, the sections are consecutive)

    (H-SECT)     delta(end_j) = delta(start_{j+1})     for j = 0, 1, ..., N-1.

Then

    (T)   sum_{j=0}^{N-1} [delta(end_j) - delta(start_j)] = delta(end_{N-1}) - delta(start_0),

and, with `t_j := delta(s_j)`, the same identity is

    (T')  sum_{j=0}^{N-1} (t_{j+1} - t_j) = t_N - t_0.

In the consumer `end_j` and `start_{j+1}` are the same section state, so H-SECT holds by the
indexing of its consecutive circuits (section 8's parenthetical). The abstract statement keeps it
as a named per-step fact so that the arithmetic is self-contained: the program's `each` is
exactly H-SECT, and the induction would fail without it (see "Sharpness" below).

`N = 0` is excluded: the empty sum is `0`, while the right side would name `end_{-1}`, which the
statement does not define. The consumer's (8.1) is the case `N >= 1`; it needs nothing at `N = 0`.

**What the statement does not claim.**

* It does not prove H-SECT. That the sections of the true flow are consecutive is the consumer's
  own construction (its section 8 says so). The join to be closed is the telescoping, not the
  construction.
* It says nothing about the size of a single increment, its sign, or any limit. `delta` may be any
  real-valued function on the sections, and the `N` increments are arbitrary subject to H-SECT.
* It does not identify the section states with any coordinates, and does not use the dynamical
  meaning of `delta`. In the consumer `delta = C_old - C*`; here it is only a name for the real
  number attached to a section.
* It says nothing about `N = 0`, no circuits, or about a limit `N -> infinity`. It is a statement
  about every fixed finite `N`.

## Consumer, and how its instance is covered

One consumer is listed in the task:
**[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
read in full (sections 1 to 12, the sources, the joins and the checks), together with its program.

1. **Section 8, display (8.1).** The consumer writes

       sum_{j=0}^{N-1} [delta(end_j) - delta(start_j)] = delta(end_{N-1}) - delta(start_0),   (8.1)

   "because `end_j = start_{j+1}` (the sections of the true flow are consecutive)". This is
   exactly (T), with H-SECT, for the consumer's `delta = C_old - C*` and its section states. Read.

2. **The consumer's program.** The theorem
   `the_ripple_increments_telescope_over_any_number_of_circuits` checks

       (d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0

   with four arbitrary values: `N = 3` in this file's notation (`d0 = t_0`, ..., `d3 = t_3`, three
   increments). Its docstring calls this "four circuits", counting the four section values; the
   arithmetic is the three-increment case. This file supplies the general case, and the program
   checks the four-value and five-value forms explicitly (`the_four_value_sum_telescopes`,
   `the_five_value_sum_telescopes`) alongside the general induction. Read.

3. **Display (8.2).** The consumer then uses `|delta| <= K_d p^7` at the sections to conclude
   `|delta(end_{N-1}) - delta(start_0)| <= 2 K_d p^7`, i.e. `v_old - v* = O(p^5)` at the sections
   for every `N`. That is the identity plus the triangle inequality; the program checks the size
   step (`the_total_shift_is_bounded_by_the_two_end_values`), and the division by `p^2` to pass
   from `C` to `v` units is the consumer's own step (its `D0 v = D0 C/p^2`). Read.

4. **What this does not change.** The consumer's part (v) still rests on its S-SHIFT for the bound
   `|delta| <= K_d p^7` and on its S-ROWS elsewhere. This leaf proves only the telescoping; it
   neither removes nor weakens those named inputs. Read (its sections 2 and 12).

The consumer's symbols map to the statement as follows: `delta := C_old - C*` at a section
(section 2, (2.1)); `start_j` and `end_j` are the section states at the beginning and end of
circuit `j`; `end_j = start_{j+1}` is H-SECT; and the sum (8.1) is (T). No other consumer symbol
enters the proof.

## Why one proof suffices

The claim is arithmetic on a finite list, not a dynamical claim. There is no `p`, no `d`, no
section map and no flow in it: only `N + 1` real numbers `t_0, ..., t_N` and the sum of their
consecutive differences. A finite induction proves it once for every `N`. The consumer's check is
the three-increment case `N = 3`; it does not, by itself, prove the general case, which is why
this leaf exists. The program's `repeats` theorem below is the general induction, kernel-checked;
the explicit four-value and five-value checks are there so a reader sees the finite instances as
well.

## The proof

**A.1 From sections to one sequence.** Put `t_j := delta(s_j)` for `j = 0, ..., N`. Since
`start_j = s_j` and `end_j = s_{j+1}`, H-SECT gives `t_{j+1} - t_j = delta(end_j) - delta(start_j)`;
also `t_N = delta(s_N) = delta(end_{N-1})` and `t_0 = delta(start_0)`. Nothing else is assumed
about the numbers.

**A.2 The identity (T').** We prove

    S_N := sum_{j=0}^{N-1} (t_{j+1} - t_j) = t_N - t_0

for every whole `N >= 1`, by induction on `N`.

*Base `N = 1`.* `S_1 = t_1 - t_0`, which is the right side with `N = 1`. (Program:
`the_one_circuit_sum_is_its_own_increment`.)

*Step.* Assume `S_N = t_N - t_0`. Then

    S_{N+1} = S_N + (t_{N+1} - t_N)
            = (t_N - t_0) + (t_{N+1} - t_N)
            = t_{N+1} - t_0.

The first line is the definition of `S_{N+1}`, the second the induction hypothesis, and the third
cancels `t_N`. Every step is an identity in the field of real numbers; no inequality, no sign, no
limit, and no case split is used. This proves (T') for every `N >= 1`.

**A.3 The same sum by direct cancellation.** Expanding the sum,

    S_N = (t_1 + t_2 + ... + t_N) - (t_0 + t_1 + ... + t_{N-1}) = t_N - t_0,

because each interior `t_j` (`1 <= j <= N-1`) occurs once with `+` and once with `-`. This is the
same identity; A.2 is the form that generalises and that the program checks. The program also
checks this finite form over four, five and seven values with arbitrary entries
(`the_four_value_sum_telescopes`, `the_five_value_sum_telescopes`,
`the_seven_value_sum_carries_each_increment_once`).

**A.4 Undoing the abbreviation.** Since `t_0 = delta(start_0)`,
`t_N = delta(s_N) = delta(end_{N-1})`, and `t_{j+1} - t_j = delta(end_j) - delta(start_j)` by
A.1, A.2 is exactly (T). No case of `N >= 1` remains.

**A.5 The size consequence.** Suppose in addition that `|delta| <= K p^7` at every section, with
`K > 0`, `p > 0`. Then

    |sum_{j<N} [delta(end_j) - delta(start_j)]| = |delta(end_{N-1}) - delta(start_0)|
        <= |delta(end_{N-1})| + |delta(start_0)| <= 2 K p^7.

Only the identity and the triangle inequality are used; the number of circuits does not enter the
bound. Program: `the_total_shift_is_bounded_by_the_two_end_values`. This is the arithmetic of the
consumer's (8.2), not a new claim about `v`.

## How the program carries the induction

Chemlean has a rule `repeats` that proves a claim by induction over any number of steps
(chemlean's `docs/specs/every-case.md`, "Any number of steps"). The program uses it with three
changing numbers and two numbers that are new at each step:

    state after j circuits:  acc  = sum_{i<j} (delta(end_i) - delta(start_i))
                             at   = delta(start_j)
                             last = delta(end_{j-1})        (last := d0 before the first)
    step of circuit j:       acc  -> acc + end - at
                             at   -> nxt
                             last -> end
    new numbers at the step: end = delta(end_j),  nxt = delta(start_{j+1})
    start:                   acc = 0, at = d0, last = d0
    kept:                    acc == last - d0,   at == last
    each step (H-SECT):      end == nxt

*The start.* `0 = d0 - d0` and `d0 = d0`, so both kept claims hold before the first step.

*The step.* Assume `acc = last - d0` and `at = last` before the step, and `end = nxt` at it.
After the step, `acc' = acc + end - at = (last - d0) + end - last = end - d0 = last' - d0`, and
`at' = nxt = end = last'`. So both kept claims hold after the step. The program's check of the
step is real: a negative control with the subtraction dropped (`acc -> acc + end`) is rejected,
with the concrete failing state `acc = -10, d0 = 0, end = -1000, nxt = -1000, at = -10,
last = -10`.

*The conclusion.* `repeats` shows the kept claims after any number of steps. After `N` steps,
`last` is the `N`-th end value, i.e. `delta(end_{N-1})`, and `acc` is the partial sum, so
`acc = last - d0` reads exactly (T). The identification "after `N` steps, `last` is the end value
of circuit `N-1`" is the definition of the step (`last -> end`, applied `N` times), not an extra
assumption. The `at == last` invariant records H-SECT at the last step; `acc == last - d0` is the
telescoped value.

The program's two "resting on assumptions" are exactly the two things not proved here: the
induction theorem rests on the per-step fact `end == nxt`, which is H-SECT (`--evidence` prints
"at every step: `end - nxt == 0`"), and the optional size addendum rests on its `with given`
bounds `K > 0`, `p > 0` and the four two-sided bounds on `a` and `b`. The four finite-instance
theorems rest on nothing but their own numbers.

## Sharpness: what the hypotheses are for

1. **`N >= 1`.** At `N = 0` the sum is empty and the right side names no `end_{-1}`. The
   consumer only sums over `N >= 1` consecutive sections, so this is the stated range.
2. **H-SECT cannot be dropped.** Without `end_j = start_{j+1}` the sum is not a difference of two
   endpoint values in general. At `N = 1` the identity is the trivial `e_0 - t_0 = e_0 - t_0`,
   whatever `e_0` is, so a counterexample needs two circuits. Take `t_0 = 0`, `e_0 = 5`, `t_1 = 1`
   (so H-SECT fails at `j = 0`), `t_2 = 2`, `e_1 = 7`. The two-circuit sum is
   `(5 - 0) + (7 - 1) = 11`, while `e_1 - t_0 = 7`. So the identity for every `N` genuinely needs
   H-SECT at every step: these numbers violate it at `j = 0` and at `j = 1`, and break (T). The
   hypothesis is not decoration.
3. **The interior values are irrelevant.** The identity holds whatever the interior section
   values are, because they cancel. Only `delta(end_{N-1})` and `delta(start_0)` remain. This is
   why the consumer's three-increment check and its general claim have the same content once the
   induction is supplied.
4. **No size, sign or monotonicity is assumed.** The numbers `t_j` are arbitrary reals; the
   identity is an algebraic identity, not an inequality. The size bound A.5 is a separate,
   optional addendum.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all 12 sections, the sources list, the joins list and the checks. The
  relevant places are section 2 (the definition of `delta` and `D0`), section 8 (displays (8.1)
  and (8.2)), section 10 (the consequences), and section 12 (what still blocks strict closure).
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read**, in particular `the_ripple_increments_telescope_over_any_number_of_circuits`, the
  section 6 comment and theorem `the_total_shift_in_v_is_bounded_by_the_two_end_values`.
* [h6-shared-join-21-h-xi4-le-xi3-correction](h6-shared-join-21-h-xi4-le-xi3-correction.md):
  **read**, for the shared-join format, the status and strict-closure wording, and the convention
  that a finite-algebra join may report strict closure while the tree's independent second-agent
  recheck is still owed.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule.
* chemlean `docs/specs/language.md` (the words `unknown`, `given`, `show`, `repeats`) and
  `docs/specs/every-case.md` ("Any number of steps"): **read** before writing the program.
* **No note of this tree and no paper was read for this leaf.** Nothing rests on note 183. The
  consumer supplies the statement and the H-SECT hypothesis, and h6-21 supplies the format;
  neither supplies a premise of the induction. The statement is about arbitrary real numbers.

## Joins made by reading

**None new.** The only premise is H-SECT, the hypothesis of the shared statement, which the
consumer already states in section 8 ("because `end_j = start_{j+1}`; the sections of the true
flow are consecutive") and which the task names as the reason the identity holds. This file does
not prove H-SECT, does not re-read a source for it, and does not make any other statement by
reading. The telescoping itself is proved, not read.

## Strict closure, and what is still owed

As a proof of the implication H-SECT `=>` (T) for every `N >= 1`, the node is strict:

* **No `sorry`.** `--sorries` lists none, and the program has no `sorry` call.
* **No open reduction.** The proof is not reduced to another obligation. A.2 is a complete
  induction, and `repeats` checks it.
* **No new join made by reading.** The only premise is the statement's hypothesis H-SECT.
* **The base is exact arithmetic.** The induction state is a list of real unknowns; every step is
  an identity in ordered-field arithmetic, and the `repeats` rule checks the start, the step and
  that a step is possible.

The independent second-agent check required by [H-CLOSURE](H-CLOSURE.md) returned `sound`,
`strict_closed=true`, with no remaining join or sorry. Fresh coordinator runs reproduced the checks
below. The consumer remains `proved-conditional` for its own reasons (S-SHIFT, S-ROWS, J-NFLAM,
J-KEPLER); this leaf removes only the finite-instance gap in its part (v), and does not make the
consumer strict.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-38-h-j-telescope.chem.py
    # ok (6 theorems; resting 2 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-38-h-j-telescope.chem.py
    # ok (6 theorems; resting 2 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h6-shared-join-38-h-j-telescope.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h6-shared-join-38-h-j-telescope.chem.py
    # 1 file already formatted, exit 0

The negative control used to confirm that the induction checks its step: a copy with the step
`acc -> acc + end` in place of `acc -> acc + end - at` is rejected at the step with the concrete
failing state `acc = -10, d0 = 0, end = -1000, nxt = -1000, at = -10, last = -10` (exit 1). The
copy was made and removed outside the worktree; no other file was edited.

The full pytest suite and `general_theorem.chem.py --sorries` were not run: this leaf imports
nothing it edits and changes no shared program. Only the two owned files, this `.md` and its
`.chem.py`, were written; no chemlean source, no consumer and no other leaf was edited; nothing
was committed.

## What is not claimed

* Not H-SECT, and not the section construction.
* Not the size bound `|delta| <= K_d p^7`; that is S-SHIFT in the consumer. A.5 only shows what
  follows once it holds.
* Not the consumer's `D0 v` normalisation, its `p^2` division, its class-C consequences, or its
  part (v) beyond the telescoping.
* Not any statement about `N = 0`, about infinitely many circuits, or about a limit.
* No new chemlean rule is needed or proposed; `repeats` is an existing rule.
