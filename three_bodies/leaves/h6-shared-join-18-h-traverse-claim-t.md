# h6-shared-join-18-h-traverse-claim-t: the traverse of a straddled band, proved once

Shared join **H-traverse (Claim T)** (an analytic rule, not a chemlean rule). This file closes,
once, the intermediate-value step that
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) carries as
**J-traverse**, and that its section 6 proves in words: if a continuous `t` is at or above `5 d`
at one time and at or below `2 d` at another, then it traverses the band `[2 d, 5 d]`, with
`t = 5 d` at one end and `t = 2 d` at the other.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The one analysis base is the order completeness of `R` together with the `epsilon`-`delta`
definition of continuity (A1 and A2 below). Chemlean cannot check a supremum, a minimum of a
closed set, or the intermediate value theorem. By [H-CLOSURE](H-CLOSURE.md) an unshown analysis
base bars strict closure, exactly as it does for the sibling shared joins
[h6-shared-join-3-h-banach-contraction](h6-shared-join-3-h-banach-contraction.md),
[h6-shared-join-5-h-cauchy-estimate](h6-shared-join-5-h-cauchy-estimate.md) and
[h6-shared-join-14-h-cauchy-factor-two](h6-shared-join-14-h-cauchy-factor-two.md). The join
itself is no longer a read join: it is a theorem with a written proof.

## The shared statement

Let `I` be an interval of `R` (any interval, open, closed or half-open), let `t : I -> R` be
continuous, let `d > 0`, and let `s_0, s_1` be points of `I`. Suppose

    t(s_0) >= 5 d        and        t(s_1) <= 2 d.                                      (hyp)

**HT (traverse of the band `[2d,5d]`).**

1. **(Forward order.)** If `s_0 < s_1`, there are `s', s*` with
   `s_0 <= s' < s* <= s_1`, `t(s') = 5 d`, `t(s*) = 2 d`, and
   `2 d <= t(s) <= 5 d` for every `s` in `[s', s*]`.
2. **(Reverse order.)** If `s_1 < s_0`, there are `s*, s'` with
   `s_1 <= s* < s' <= s_0`, `t(s*) = 2 d`, `t(s') = 5 d`, and
   `2 d <= t(s) <= 5 d` for every `s` in `[s*, s']`.

In both cases the inequalities are **strict** on the open segment: `2 d < t(s) < 5 d` for every
`s` strictly between the two selected times. The endpoints attain `5 d` and `2 d`.

The task states clause 1 (`s' < s*`, `t(s') = 5d`, `t(s*) = 2d`, `2d <= t <= 5d` on `[s',s*]`).
The consumer's `J-traverse` asks for "either time order", so clause 2 is proved with it. The
strict interior is stronger than the task's weak inequality and is what the consumer's markdown
uses; no case is dropped.

**The hypothesis `d > 0` is necessary, not decoration.** For `d < 0` the ends reverse
(`5 d < 2 d`), and for `d = 0` they coincide (`2 d = 5 d`); in both cases the stated conclusion
can fail. Section D gives counterexamples. In the consumer `d = v = rho K xi_ph` is a positive
length, so this costs it nothing.

## Consumer

Only one consumer is listed in the task.

* **h4-k4-cnew-traverse-end-energy-tests** (`h4-k4-cnew-traverse-end-energy-tests.md`). Read in
  full this pass (303 lines). Its instances:
  - **Section 6**, "The traverse (Claim T)", states exactly this lemma and gives the same
    min/max proof. Section 8 item 3 records `J-traverse. Claim T (section 6); the intermediate
    value theorem.`
  - **Section 4** uses it: at a far point with `v = rho K xi_ph <= d0`, `(L')` gives
    `t <= 2 v` at the far point and `(H)` gives `t >= 5 v` at the start, so "Claim T then
    traverses `[2 v, 5 v]`". The fixed-`d` reading, `d` in `(0, d0]`, is the same application
    with `v <= d`.
  - **Section 5** supplies the `d`-uniform small-`p` conditions that let the two tests be
    re-run at any `d` in `[v, d0]`; the lemma statement and section 4 record the resulting
    traverse of `[2 d, 5 d]`.
* **Its companion program** (`h4-k4-cnew-traverse-end-energy-tests.chem.py`): read the header and
  the traverse section, lines 1 to 60 and 438 to 535. `the_two_end_tests_straddle_the_band` at
  line 474 checks `2 d <= 5 d`, `2 d < 5 d`, `5 d <= 5 d`;
  `the_traverse_holds_at_the_far_point_scale` at line 445 checks `2 v < 5 v` at the natural
  scale; `J_traverse_continuity_is_claim_T` at line 516 is the `J-traverse` sorry this file
  discharges. The program's scalar straddle is not the shared theorem; the shared theorem is the
  existence of the two times and the band, which the program cannot state.

**The consumer's instance, checked in section E:** `I` is the time interval of the safe prefix,
`t = (I - I_inf)/p^2` is continuous on it, `d = v = rho K xi_ph > 0` (or any `d` in `(0,d0]`),
the high end `t(s_0) >= 5 d` is at the start, the low end `t(s_1) <= 2 d` is at the later far
point, so `s_0 < s_1` and clause 1 supplies precisely the traverse of `[2d,5d]`.

## Related occurrences (not task consumers)

These use the same statement. I read the named excerpts only; none is a premise here. This
file's statement covers each, so they would not need a second proof, but this file does not
claim to close their other obligations.

* [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md), section 2, **Claim T**,
  with the strict form `2 d < t < 5 d` "in either order", used in section 6 to locate a traverse
  and listed as one of the program's two sorries in section 8. Head, section 2 and section 8
  read.
* [h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md), section 3, "The traverse, in both
  time orders", and its program `IVT_traverse_selection`. Section 3 excerpt and program lines
  300 to 330 read.
* [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md), item (iii) of
  its H4 assembly ("With `t >= 5 d` at one time and `t <= 2 d` at another, the intermediate value
  theorem gives two times ... Claim T, proved in words in traverse-end-energy-tests section 5").
  Excerpt read. (The cross-reference says "section 5"; in the current consumer file the proof is
  section 6. The statement cited is the same.)
* [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md), section 6:
  "By h5 section 2 (its Claim T), a shadow segment exists as soon as ... `t(s_0) >= 5d` at one
  time and `t(s_1) <= 2d` at another." The same file's section 1 notes that the intermediate
  value theorem is not used elsewhere in its lemma. Excerpts read.
* [r2-g6a-tide-bound](r2-g6a-tide-bound.md) also has a "Claim T", but it is a different
  statement (a distance bound along a segment), not this band traversal. Not a user of this
  file.

## Sources actually read

* **h4-k4-cnew-traverse-end-energy-tests.md**: **read in full**, all 303 lines, including the
  verdict, the statement of the lemma, sections 3 to 5 (the two end tests, J-far, the two
  scales), section 6 (Claim T and its proof), section 7 and section 8 (J-traverse, the named
  inputs), and the "Joins made by reading" list. This file proves exactly the step called
  `J-traverse` there.
* **h4-k4-cnew-traverse-end-energy-tests.chem.py**: **partly read**: the header (lines 1 to 60,
  which lists the named inputs including `J-traverse`) and the traverse section (lines 438 to
  535: `the_traverse_holds_at_the_far_point_scale`, `the_task_test_d_above_kpp_p4_has_the_wrong_units`,
  `the_two_end_tests_straddle_the_band`, `E_identity_discharged_by_the_sibling_leaves`,
  `J_far_far_point_at_a_fixed_threshold`, `J_traverse_continuity_is_claim_T`,
  `J_conj_barrier_in_new_coordinates`). Not the whole file; the unread parts are the scalar
  energy algebra, which is not a premise here.
* **h5-graph-crossing-contradiction.md**: head, section 2 and section 8 **read**; sections 3 to 7
  not read. The quoted Claim T is the same statement. Not a premise.
* **h4-k4-cnew-map-h4-two-ends.md**: section 3 **read** (lines 110 to 140); its program lines 300
  to 330 **read**. The rest not read. Not a premise.
* **h4-k4-cnew-summed-lipschitz-transfer.md**: the excerpt around its item (iii) **read**. Not a
  premise.
* **h4-k8-topology-global-barrier-endpoint.md**: the excerpts at lines 60 to 75 and 215 to 230
  **read** (its section 1 analysis base and section 6 use). Not a premise.
* **H-CLOSURE.md**: **read** the strict-closure rule, section 1 (the exact checks), section 2
  (node verdicts) and section 5 (the closure verdict). Used only for the status convention.
* **h6-shared-join-14-h-cauchy-factor-two.md** and **h6-shared-join-5-h-cauchy-estimate.md**:
  the first **read in full**, the second's head **read**, as the format and status precedents for
  a shared join proved once. Not premises.
* **chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`** (the editable checkout):
  the sections on programs, exact numbers, `@theorem`, `unknown`, `given`, `show`, and proofs for
  every case **read**, before writing the companion program. `sorry.md` was not read.

No external paper or textbook is quoted. The two analysis facts of section A are recalled and
stated, not looked up.

## A. Standard analysis base (stated, not read)

**A1 (order completeness of `R`).** Every nonempty subset of `R` that is bounded above has a
least upper bound, and every nonempty subset bounded below has a greatest lower bound.

*Consequence (A1').* A nonempty closed bounded subset `S` of `R` contains its infimum and its
supremum, so it has a minimum and a maximum.

*Proof.* Let `m = inf S`, which exists by A1 since `S` is nonempty and bounded below. For each
`n >= 1`, `m + 1/n` is not a lower bound, so there is `s_n` in `S` with `m <= s_n < m + 1/n`.
Then `s_n -> m`. Since `S` is closed, `m` lies in `S`; hence `m = min S`. The supremum is the
same argument applied to `-S`, which is also nonempty closed and bounded. ∎

**A2 (continuity).** `t : I -> R` is continuous at `s` in `I` when: for every `epsilon > 0` there
is `delta > 0` such that every `u` in `I` with `|u - s| < delta` satisfies
`|t(u) - t(s)| < epsilon`.

*Consequences used.*

* (A2a) For any `c` in `R`, the sets `{s in I : t(s) <= c}` and `{s in I : t(s) >= c}` are closed
  in `I` (relative to `I`). Proof: if `s_k` is in the first set and `s_k -> s` in `I`, then
  `t(s_k) <= c` for all `k` and continuity gives `t(s) <= c`. The second set is the first for
  `-t`.
* (A2b) If `s_k` in `I` converges to `s` in `I`, then `t(s_k) -> t(s)`. This is the sequential
  form of A2.
* (A2c) One-sided form. If `s' < s*` are in `I` and `t(s) < 5 d` for all `s` in `(s', s*]`, then
  continuity at `s'` from the right gives `t(s') <= 5 d`: take `s_k = s' + 1/k` for `k` large,
  which lies in `(s', s*]`, use A2b, and pass to the limit in `t(s_k) < 5 d`. The mirrored
  statement holds on the left.

A1 and A2 are the order completeness of `R` and the definition of continuity. They are the
analysis base this file shares with the tree's other hand proofs. No claim about `t`'s formula,
no derivative, and no dynamical statement is assumed.

## B. The forward traverse (clause 1)

Assume `s_0 < s_1`. Note first that `2 d < 5 d` because `d > 0` (section D records that the
inequality fails for `d <= 0`).

**Step 1. `t(s*) = 2d` at the first time the band is reached from above.**
Let `S = {s in [s_0,s_1] : t(s) <= 2 d}`. It is nonempty, since `s_1` is in `S` by (hyp). It is
closed in `[s_0,s_1]` by A2a (and `[s_0,s_1]` is closed in `I` because `I` is an interval). It
is bounded. By A1' let `s* = min S`. Then `s*` is in `S`, so `t(s*) <= 2 d`. If `t(s*) < 2 d`,
then `t(s_0) >= 5 d > 2 d > t(s*)`, so `s* > s_0` (as `s* >= s_0`). By A2 with
`epsilon = 2 d - t(s*) > 0` there is `delta > 0` with `t(u) < 2 d` for every `u` in `I` with
`|u - s*| < delta`. Shrink `delta` so that `delta/2 < s* - s_0`; then
`u = s* - delta/2` lies in `(s_0, s*]`, hence in `I`, and `|u - s*| < delta`, so `t(u) < 2 d`
and `u` is in `S` below `s*`, contradicting minimality. Hence `t(s*) = 2 d`. In particular
`s* > s_0`.

**Step 2. `t(s') = 5d` at the last time before `s*` that the high end is reached.**
Let `S' = {s in [s_0,s*] : t(s) >= 5 d}`. It is nonempty (`s_0` is in it by (hyp)), closed in
`[s_0,s*]` by A2a, and bounded. By A1' let `s' = max S'`, so `t(s') >= 5 d`. Since
`t(s*) = 2 d < 5 d`, `s*` is not in `S'`; hence `s' < s*`.

For every `s` in `(s', s*]`, `s` lies in `[s_0,s*]` and is above `s' = max S'`, so `s` is not in
`S'`, that is `t(s) < 5 d`. By A2c (right-hand continuity at `s'`, applied on the interval
`(s', s*]`) this gives `t(s') <= 5 d`. With `t(s') >= 5 d` we get `t(s') = 5 d`.

**Step 3. The band.** Let `s` be in `(s', s*)`. Then `s` is in `[s_0,s_1]` and `s > s'`, so if
`t(s) >= 5 d` then `s` would be in `S'` above its maximum `s'`; hence `t(s) < 5 d`. Also `s < s*`
and `s` is in `[s_0,s_1]`, so if `t(s) <= 2 d` then `s` would be in `S` below its minimum `s*`;
hence `t(s) > 2 d`. Therefore `2 d < t(s) < 5 d` on the open segment. At the ends,
`t(s') = 5 d` and `t(s*) = 2 d`. Hence `2 d <= t(s) <= 5 d` on `[s', s*]`. Finally
`s_0 <= s' < s* <= s_1`. This is clause 1, with the strict interior. ∎

## C. The reverse traverse (clause 2)

Assume `s_1 < s_0`. Apply section B to the time-reversed function. Put `J = {-u : u in I}`,
which is again an interval, and `u(tau) = t(-tau)` for `tau` in `J`. Then `u` is continuous on
`J`. Let `tau_0 = -s_0` and `tau_1 = -s_1`; since `s_1 < s_0`, `tau_0 < tau_1`. By (hyp),
`u(tau_0) = t(s_0) >= 5 d` and `u(tau_1) = t(s_1) <= 2 d`. Section B, applied to `u`, gives
`tau', tau*` with `tau_0 <= tau' < tau* <= tau_1`, `u(tau') = 5 d`, `u(tau*) = 2 d`, and
`2 d <= u <= 5 d` on `[tau', tau*]`.

Set `s* = -tau*` and `s' = -tau'`. Then `s* < s'`, and the order reverses:
`s_1 = -tau_1 <= -tau* = s*` and `s' = -tau' <= -tau_0 = s_0`, so `s_1 <= s* < s' <= s_0`.
Also `t(s*) = u(tau*) = 2 d` and `t(s') = u(tau') = 5 d`. For `s` in `[s*, s']`, the point
`tau = -s` lies in `[tau', tau*]`, so `2 d <= t(s) = u(tau) <= 5 d`. This is clause 2, and the
strict interior transports the same way. ∎

The two clauses cover every case of (hyp), because `s_0 != s_1` (section D) and the real order is
total.

## D. `d > 0` is necessary, and the two times are distinct

**`s_0 != s_1`.** If `s_0 = s_1` then (hyp) gives `5 d <= t(s_0) <= 2 d`, hence `3 d <= 0`,
contradicting `d > 0`.

**A negative width.** Let `d = -1`, `I = [0,1]`, `t(s) = -3` for all `s`, `s_0 = 0`,
`s_1 = 1`. Then `t(s_0) = -3 >= -5 = 5 d` and `t(s_1) = -3 <= -2 = 2 d`, so (hyp) holds. But the
conclusion of clause 1 would require times with `t = 5 d = -5` and `t = 2 d = -2`, and `t`
attains neither. The conclusion is false. The arithmetic reason is that `2 d <= 5 d` fails:
for `d < 0`, `5 d < 2 d`.

**A zero width.** Let `d = 0`, `I = [0,1]`, `t(s) = 1/2 - s`, `s_0 = 0`, `s_1 = 1`. Then
`t(s_0) = 1/2 >= 0 = 5 d` and `t(s_1) = -1/2 <= 0 = 2 d`, so (hyp) holds with `s_0 < s_1`. The
conclusion would need two times `s' < s*` with `t(s') = t(s*) = 0`. But `t` is injective
(strictly decreasing), so there is only one time with `t = 0`, namely `s = 1/2`. The conclusion
is false. Equivalently, `2 d < 5 d` fails at `d = 0`, and the band is the single value `0`.

In the consumer `d` is `v = rho K xi_ph` with `rho, K, xi_ph > 0`, or a window `d` in `(0,d0]`,
so `d > 0` holds and neither counterexample applies. Nothing is weakened: `d > 0` is the
consumer's actual hypothesis.

## E. The consumer's instance, checked

1. **The interval and continuity.** The consumer's `t = (I - I_inf)/p^2` is a smooth function of
   the image orbit on the safe prefix (its section 6, with note 185 section 2 and `J-xi`; h5 F6
   records the same continuity). Take `I` to be that time interval. Continuity is a hypothesis of
   HT, and the consumer's J-xi supplies it; this file does not assert it.
2. **The width.** At the far point's own scale, `d := v = rho K xi_ph`. The constants `rho, K`
   are positive and `xi_ph = 1/(p^2 R_phys) > 0`, so `d > 0`. For the fixed-`d` reading, `d` is
   any point of `(0, d0]`, and `d0 = rho b0/14 > 0`. In both readings the hypothesis of section D
   holds.
3. **The high end at the start.** `(H)` gives `t(s_0) >= 5 d` at the start for every `d <= d0`
   (`high_end_test_at_the_start`; the sharpened `d0 = 2 rho b0/25` is wider than the consumer
   needs). Take `s_0` to be the start time.
4. **The low end at the far point.** `(L')` gives `t(s_1) <= 2 v` at the far point with
   `d = v` (`low_end_test_at_the_natural_scale`); for the fixed-`d` reading, `(L)` gives
   `t(s_1) <= 2 d` whenever `v <= d`. Take `s_1` to be the far point's time.
5. **The order.** The far point is later in time than the start, so `s_0 < s_1`.
6. **The conclusion.** Clause 1 of HT gives `s' < s*` with `t(s') = 5 d`, `t(s*) = 2 d` and
   `2 d <= t <= 5 d` on `[s', s*]`. This is exactly the traverse the consumer states in its
   section 6 and uses in sections 4 and 5, at the natural scale `d = v` and at any fixed
   `d` in `[v, d0]`. The consumer's program checks the scalar straddle
   (`the_two_end_tests_straddle_the_band`, `the_traverse_holds_at_the_far_point_scale`); HT adds
   the existence of the two times and the band, which no chemlean program states.

No consumer statement changes. The consumer's conclusion `2 d <= t <= 5 d` on `[s', s*]` is
exactly clause 1; the strict interior proved here is stronger. The consumer's `s_0 < s_1` is
its actual time order, and clause 2 covers the other order if another user has it.

## F. Why one proof suffices, and the exact blocker to strict closure

The step is the intermediate value theorem, applied at `c = 5 d` and `c = 2 d`; the min/max
argument of section B is its proof. The only hand inputs are A1 (order completeness) and A2
(continuity). The proof is not reduced to any open obligation, and no leaf or note is a premise.

**No new chemlean proof rule is essential.** HT is a theorem about the order topology of `R`, not
a new rule of proof such as a certificate form for a limit. chemlean's prover works with exact
rational arithmetic and polynomial inequalities; it has no term for a supremum, a minimum of a
closed set, or a limit of a continuous function, so it cannot state HT. That is a limit of the
prover's language, not a missing inference rule for an existing statement. Accordingly this file
proposes no chemlean PR, no `certificates.py` entry, no test and no ADR. If the tree later wants
this step mechanized rather than proved by hand, the required change would be a real-analysis
rule (a supremum or intermediate-value certificate) with its `certificates.py` implementation,
tests and ADR, submitted as a chemlean pull request; that is a design change, not a minimality
fix, and it is not needed for the hand proof or for this leaf.

**The exact blocker to `strict_closed`:** A1 and A2 are not checkable by chemlean. This is the
same bar [H-CLOSURE](H-CLOSURE.md) applies to the tree's other standard-analysis leaves and to
the consumer's own hand proof. The right status is `proved` with `strict_closed = false`, and the
residual is A1-A2.

## G. Joins made by reading (none)

No assertion of another leaf or note is a premise. A1 and A2 are standard analysis, stated
precisely in section A. The consumer's continuity of `t` (J-xi) is not imported: continuity is a
hypothesis of HT, and the consumer supplies it from its own inputs. The related occurrences of
section "Related occurrences" are not premises. The only non-scalar facts used are A1 and A2.

## H. The companion program

[h6-shared-join-18-h-traverse-claim-t.chem.py](h6-shared-join-18-h-traverse-claim-t.chem.py)
checks only exact scalar arithmetic:

* `a_positive_width_makes_the_band_nonempty_and_strict`: for `d > 0`, `2d <= 5d` and
  `2d < 5d`, the straddle;
* `a_negative_width_reverses_the_band` and `a_zero_width_collapses_the_band`: for `d < 0`,
  `5d < 2d`; for `d = 0`, `2d = 5d = 0`. These are the arithmetic behind section D's
  counterexamples;
* `a_value_at_or_above_five_d_is_above_the_low_end` and
  `a_value_at_or_below_two_d_is_below_the_high_end`: `t >= 5d` gives `t >= 2d`, and `t <= 2d`
  gives `t <= 5d` (the two ends lie in the band);
* `a_strict_band_value_lies_in_the_closed_band`: `2d < t < 5d` gives `2d <= t <= 5d`;
* `the_two_ends_are_strictly_separated`: (hyp) with `d > 0` gives `t(s_1) < t(s_0)`, which is
  what makes the traverse nondegenerate (`s' < s*`), via
  `t(s_0) - t(s_1) = (t(s_0) - 5d) + 3d + (2d - t(s_1)) >= 3d > 0`;
* `a_strictly_ordered_pair_is_a_nonempty_segment`: `a < b` gives `a <= b` and `a != b`.

It does not check A1, A2, the existence of `min S` or `max S'`, or the passage to the limit.
Those are the hand proof of sections B and C.

## I. Checks

Exact commands and outputs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py
    three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py: ok (8 theorems; resting 8 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py
    three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py: ok (8 theorems; resting 8 on assumptions)

    uv run ruff check three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py
    All checks passed!

    uv run ruff format --check three_bodies/leaves/h6-shared-join-18-h-traverse-claim-t.chem.py
    1 file already formatted

Both chemlean runs exit `0`; `--sorries` lists no `sorry`. The 8 theorems "resting on
assumptions" each rest on their `given` hypotheses (`d > 0`, `d < 0`, `d = 0`, `t >= 5d`,
`t <= 2d`, `2d < t < 5d`, `a < b`), not on an unproven step. `ruff check` and
`ruff format --check` both pass on the program. No float is used anywhere in the program or the
proof.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run: this leaf edits
no file that program imports or uses, and the task restricts this pass to the two new files. No
other file was edited and nothing was committed. No whole-repo `ruff` or `pytest` run is claimed;
those belong to the final judge.
