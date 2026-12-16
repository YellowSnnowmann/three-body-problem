# b4-x-integration-fix-s-m-assembly: S1 & S2 => S, and M0 & M1 & M2 => M, on one fixed normalisation

Group **x-integration**, coverage-completion pass, **second pass of this leaf**. Residual ids
**x-integration-r3** (the assembly implication S1 & S2 => S) and **x-integration-r4** (M0 & M1 & M2
=> M), from [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 11. It serves [LEAF_B.md](../../../LEAF_B.md)
node **S** ("keep the distance floor at every time", children S1, S2) and node **M** ("keep a common
positive margin on all turns", children M0, M1, M2).

Files: this note and
[`b4-x-integration-fix-s-m-assembly.totum.py`](b4-x-integration-fix-s-m-assembly.totum.py).

```sh
uv run totum three_bodies/leaves/b4-x-integration-fix-s-m-assembly.totum.py
# prints "S1 & S2 => S and M0 & M1 & M2 => M on one fixed normalisation"
# then    "ok (20 theorems; resting 17 on assumptions)"
uv run totum --sorries ...          # lists nothing: there is no `sorry`
uv run ruff check ...                  # All checks passed!
uv run ruff format --check ...         # 1 file already formatted
```

**Status: proved-conditional. `strict_closed = false`.** The two implications are proved, with
content, on one normalisation. What is **not** shown is the open content itself: START, S1, S2, M0,
M1, M2, the K3 sandwich and the H interface are the **hypotheses** of the two theorems (the named
open cores), not `sorry`s.
No theorem is weakened, no bound widened, no case dropped, no refutation used as closure. No rational
start is decided and no node of the tree is closed. Strict closure is not met, for two honest reasons:
the inputs are open, and the joins below (J-repo, J-norm, J-sandwich, J-cont, J-cover) are made by
reading.

## 1. What this pass changes against the first pass

The first pass of this leaf proved the two implications as propositional identities, wrapped the
inputs in seven `sorry`s, and covered the time line by *rounds*, which forced a least-time-per-piece
hypothesis (no Zeno) as a further `sorry`. This pass does not repeat that.

| # | First pass | This pass |
| --- | --- | --- |
| 1 | cover by rounds `[t, t+x+y]`; needed `the_alternation_has_no_zeno` | cover by the **pointwise dichotomy** `R >= S or R <= S` and the **first-bad-time** lemma; **no Zeno, no least time** |
| 2 | the cover began at the first launch; the initial partial excursion was not separated | the **START** clause (`the_first_piece_is_covered`): the initial state is an admitted launch or in the initial compact state, so the first piece is covered; this is node A's job (c1-a2 START(S)) |
| 3 | S1, S2, M0, M1, M2, H as `sorry`s | the inputs (START, S1, S2, M0, M1, M2, H, and the K3 sandwich) are the **hypotheses** of the two assembly theorems; `--sorries` is empty |
| 4 | M0 & M1 & M2 all conjoined to give M | **M0 alone gives M**; M1, M2 are needed only to establish M0's case, not to assemble M |
| 5 | ledger counts `15` and `20` hardcoded | counted from the 40-row table in the program |
| 6 | the M composition "takes the sandwich as given" in prose | the sandwich is an explicit hypothesis of the M algebra |

## 2. The NOHIT / S(V)-DOM conflict, settled (r3)

**Lemma U (t1-hypothesis-ledger section 2; restated).** If `NOHIT(x, d)` with `d > 0`, then
`inf_{t >= 0} min(r12, r13, r23) >= d > 0`. Reason: by the repo's own convention
(`the_end_state.totum.py` line 11) `NOHIT(x, d)` says *every* gap is at least `d` at *every*
`t >= 0`; so `d` is a lower bound of the set of gaps and the infimum is at least `d > 0`. The
program checks the arithmetic (`nohit_is_a_positive_floor`); the step to the infimum is the
definition of an infimum.

**The two readings.** With `D0 = {E < 0, NOHIT(x, d), no positive-speed escape}`:

* **Promise reading `S(V)`.** `V(x, w) = accept(k)` implies kind `k`, for `x in D0`. The domain
  contains NOHIT, so by Lemma U every floor row is DOM: node S has nothing to do.
* **Total reading `S+(V) = S(V) and C(V)`.** `C(V)`: `V(x, w) = accept(k)` implies `x in D0`, for
  every exact `x` with `E < 0`. The domain is `{E < 0}` alone, so `V` must prove NOHIT: node S is
  real.

**Which reading is D's official one: the total reading.** This is a join by reading of the repo
(**J-repo**), with the exact evidence:

1. D's target is *STAY and NOHIT* (`the_end_state.totum.py` lines 10-14): "STAY and NOHIT ... Both
   together say that the start is in a closed, bounded set of states with no hit that the motion
   never leaves." NOHIT is "a claim of the same kind" as STAY: "a 'for all t', which no run of
   finite length can show, and one run can refute." A claim of that kind is proved, not promised.
2. The `stay` verdict of `any_start.totum.py` (table, lines 13-16) reads "They stay within a distance
   of each other. **No two are ever within `size`.**" The NOHIT part is *output*, not input.
3. D answers *every* exact start at energy 0 or below (`general_theorem.totum.py`,
   `what_is_left_is_open`), and a **hit** is one of the outcomes F2 finds
   (`a_hit_or_a_leaver_with_speed_to_spare_is_always_found`). If D assumed NOHIT, it could not
   answer a hitting start.

**Proof of the insufficiency of `S(V)` (the shape, program-checked).** A verifier `V_BAD` may be
`S`-sound and still accept a hitting start: `S(V)` constrains `V` only on `D0`, and a hitting start
is not in `D0`, so `S(V_BAD)` holds vacuously there while `C(V_BAD)` fails. A dovetailer that runs
`V_BAD` then answers STAY on a start that hits, which is wrong. So `S(V)` alone does not make a
dovetailer right, and D needs `S+`. The finite model is
`promise_soundness_does_not_give_the_total_reading`; the full argument is Lemma 4 of
t1-hypothesis-ledger.

**The two readings differ in exactly five rows.** The program holds the t1 ledger (section 5) as a
40-row table and counts it (`the_total_reading_adds_exactly_the_five_clearance_rows`): 15 OPEN rows
under the promise reading, 20 under the total reading, and the OPEN-status difference is exactly the
five clearance rows `S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL`.

**Consequence.** Under D's official reading, S is real, and it must be assembled from S1 and S2,
which cover the line between them. That is §4.

## 3. The one fixed normalisation

Both implications are stated on **one** set of objects, so that the separate leaves compose
(**J-norm**, joins by reading):

* **Hit distance `d`**: the repo's, one fixed `d > 0`. A hit is a gap below `d`; the floor is every
  gap `>= d` (the repo's NOHIT convention).
* **Section `S`**: the section `S1 = max(8 rho, 2C/K)` of `fact_what_is_left`, **fixed by the
  start** (masses, `G`, `E`, `L`, `d`) — proved in
  [`b4-x-integration-fix-r-m0-m2`](b4-x-integration-fix-r-m0-m2.md) §3.1. It does not depend on the
  later orbit.
* **The section function**: `R` is the distance from the far body to the centre of mass of the
  nearest pair (the Jacobi radius). It is continuous and `R <= diam`. The **largest gap** `D` is the
  H-jump fix of [`b4-x-integration-fix-s1-s2-drift`](b4-x-integration-fix-s1-s2-drift.md) §2.3: the
  largest-gap section does not jump at a label switch, but it is only Lipschitz (a corner at a tie);
  the smooth section is the sum of squared gaps. `R` and `D` differ by at most the smallest gap
  (J-TOL).
* **Launch / re-entry / turn**: an outward crossing of `R = S` (`R' >= 0`) is a launch; an inward
  crossing (`R' <= 0`) is a re-entry; a turn is a far time with `R' = 0`, `R'' <= 0`. A **compact
  phase** is a maximal interval with `R <= S`; an **excursion** (trip) is a maximal interval with
  `R >= S`. The two alternate at the crossings of the *same* `S` and their union is the line.
* **Margin `u = E_pair - E`** at a turn; **constant `B_k = G m_k (M - m_k)`**, `B_min`, `B_max` the
  least and greatest of the three; `P = m1 m2 + m1 m3 + m2 m3`; `e = -E > 0`.
* **`Sigma`**: one uniform turn-radius bound, `R_n <= Sigma` for every turn `n`.

## 4. S1 & S2 => S, assembled (r3)

Node S: every pair gap is `>= d` at every `t >= 0`.

### 4.1 The cover

At every time `t`, the nearest-pair radius is `R(t) >= S` (a far time) or `R(t) <= S` (a near time):
the total order of the reals (`every_time_is_far_or_near`). The far times and the near times are all
the times. The cover starts at `t = 0` (**START**, `the_first_piece_is_covered`): the initial state
is either an admitted exterior launch (so S1 applies to the first excursion, which has no launch
crossing before it) or in the initial compact state (so S2 applies from `t = 0`). Without START the
first partial excursion is uncontrolled (c1-a2 START(S)); START is node A's job.

### 4.2 The floor on each kind of time

S1 keeps every gap `>= d` on every excursion (in fact `>= d + m`, `m >= 0`, the strict drift floor of
the s1 leaves). S2 keeps every gap `>= d` on every compact phase, or `NB(d, S1)` on an infinite
compact tail. At an arbitrary time the gap floor is the far floor or the near floor (4.1), and both
are at least `d`, so it is at least `d` (`the_union_floor_is_at_least_d`). Since the dichotomy is
exhaustive, the same holds at every time.

### 4.3 The first-bad-time lemma (no Zeno)

Let `B = {t >= 0 : some gap < d}`. Suppose `B` is nonempty and let `T* = inf B`.

* On `[0, T*)` every gap is `>= d` (the definition of an infimum).
* Hence no collision occurs before `T*`, and the flow exists on `[0, T*)` and extends to `T*`; if it
  did not, the only way to end the motion is a collision (`only_a_collision_can_end_the_motion`,
  the repo's continuation statement, J-cont), which would put a gap `0 < d` before `T*`.
* The gaps are continuous on `[0, T*]`, so `gap(T*) >= d`; a floor `>= d` and a strict violation
  `< d` cannot both hold at one time (`the_first_bad_time_cannot_be_bad`).
* At `T*`, apply 4.1 and 4.2: `T*` is far or near, and S1 or S2 gives `gap >= d` on a full
  neighbourhood of `T*`. So no time just after `T*` is in `B`, contradicting `T* = inf B`.

Hence `B` is empty: every gap is `>= d` at every `t >= 0`, node S. **No least time per piece is
used.** The first pass covered the line by *rounds* and so needed a positive least round time; the
first-bad-time argument needs none, because the dichotomy (4.1) is pointwise.

### 4.4 The next-launch certificate

At a re-entry S1 leaves a **positive** margin: `J >= 3 j_l/4 > 0` (the S1 loss is at most `j_l/4`
for `S >= S_0`). S2, at the end of the compact phase, returns the **next outward crossing of `S`**,
admitted with a launch margin `J_next >= j_l > 0`, in the same normalisation (`R = S`, `R' >= 0`,
`a in [a_lo, a_hi]`). That state **is** an admitted launch, exactly what S1 consumes at its next
input (`the_next_launch_certificate_is_an_admitted_launch`, `the_reentry_margin_is_positive`). So the
output of S2 is the input of S1, the alternation closes, and S1 and S2 tile the line with one `S`
and one `d`. If instead the compact phase is infinite (a compact tail), there is no next launch and
S2 supplies `NB(d, S1)`; the alternation ends there. This is the "return a valid certificate for
the next launch" of LEAF_B's S2 row.

### 4.5 The assembly theorem

`s1_and_s2_give_node_S` conjoins §2, §4.1-4.4. The inputs S1 and S2 are the hypotheses of
`the_union_floor_is_at_least_d` (the far floor and the near floor) and of the certificate, and the
START clause is `the_first_piece_is_covered`. So

    (START) and (S1 floor) and (S2 floor + next launch)  =>  node S,

on the one normalisation. The content is that the two pieces tile the line (they share the same `S`
and `d`), the first-bad-time lemma removes the Zeno hypothesis, and the certificate closes the
alternation; the floor itself is the two open inputs.

## 5. M0 & M1 & M2 => M, on the same normalisation (r4)

Node M: there are `u_* > 0` and `S_*` with `u_n >= u_*` and `R_n <= S_*` at **every** turn `n`,
uniform in `n`, with no sum of per-trip bounds.

### 5.1 The case cover

At a turn, either no later excursion exists (M0's case: "no subsequent passage beyond `S_1`"), or a
later excursion exists and its nearest pair is the same (M1) or changed (M2). So M0, M1, M2 cover
the turns. M1 and M2 partition the turns that have a successor; M0 is the rest. This is the shape
of the tree, made explicit.

### 5.2 M0 alone gives M (the sharpening)

M0's stated conclusion is *confinement for all later times*: one diameter bound `D` with
`diam(t) <= D` at every time. A turn radius is at most the diameter (`R <= diam`), so `R_n <= D`
for every turn. Direction A with `Sigma := D` gives `u_* = c B_min/D > 0` at every turn, independent
of the pair and of the trip index (`one_bound_alone_gives_the_margin`). So **M follows from M0
alone**; the composition's hypothesis is weaker than `M0 & M1 & M2`. M1 and M2 are needed only to
*establish M0's case* (the recurrent case), not to assemble M.

### 5.3 ONE bound gives ONE margin (A)

At a turn `u_n >= c B_k/R_n` with `c = 104/441` (the K3 sandwich, J-sandwich), `B_k >= B_min`,
`R_n <= Sigma`. Then `u_n >= c B_k/R_n >= c B_min/Sigma = u_*`, **one** inequality, **one** constant,
no term that depends on `n`, nothing summed (`a_uniform_turn_radius_bound_gives_one_margin`).

### 5.4 ONE margin gives the bound back (B)

At a turn `u_n <= B_k/(R_n - r_n)` (K3 F5), so `u_* <= u_n <= B_max/(R_n - r_n)` gives
`R_n - r_n <= B_max/u_*`; with `r_n <= P/e` this is `R_n <= P/e + B_max/u_* = S_*`, again for every
`n` in one inequality (`a_common_margin_bounds_every_turn_radius`).

### 5.5 The two directions are converses (class K)

A and B at the same turn, with `R_n <= Sigma` and the two halves of the sandwich, are satisfied by
the **same** pair of constants `u_* = c B_min/Sigma` and `S_* = P/e + B_max/u_*`
(`the_two_directions_are_converses`). So the margin is a function of the bound, not a carried
quantity. This is the t1 class-K reading (t1-hypothesis-ledger section 6: `M1.MARGIN_COMMON`,
`M1.TRIP`, `M2.FINITE_CHANGES`): the margin is the bound.

### 5.6 M2 and M1

**M2.** For each of the three far bodies `B_min <= B_k <= B_max`, so at a turn of **any** pair the
same `Sigma` and the same `u_*` hold; the identities of the pairs and the number of changes do not
appear (`a_pair_change_keeps_the_bound_and_the_margin`). This is the constant level; the orbit-level
carry across changes is the open input (Q_II).

**M1.** If the nearest pair at turn `n` and `n+1` is the same, `B` is one number for both, so the
same `u_*` serves both and nothing is carried (`the_same_pair_reuses_one_constant`). What M1
supplies besides this (RETURN, the next-launch identity `ID`, and a common margin outside the polar
band) is the open input.

### 5.7 No sum of per-trip bounds

A margin **carried** trip to trip, losing `>= lambda > 0` each trip with its losses added, has
**no** positive floor: for each number `2^m` of trips the carry is `j_0 - S` with `S >= 2^m lambda`,
and for `2^m > (j_0 - left)/lambda` it drops below any candidate floor `left > 0`
(`the_summed_carry_has_no_positive_floor`, an `for_each_n` Archimedes step). This is the obstruction
of `m1o-no-summable-shortcut` and the point of `c1-a2`: the composed `u_*` is read off the bound
`Sigma`, not accumulated.

### 5.8 The assembly theorem

`m0_and_m1_and_m2_give_node_M` conjoins §5.1-5.7. So

    (M0 one bound) and (M1 same pair) and (M2 pair changes)  =>  node M,

producing ONE `u_* = 104 B_min/(441 Sigma) > 0` and ONE radius bound `S_* = P/e + B_max/u_*`,
uniform in the trip index, with no sum. The content is §5.2 (M0 alone suffices), the two directions
and their converse (5.3-5.5), pair-agnosticism (5.6), and the no-sum fact (5.7). The open inputs are
M0, M1, M2.

## 6. The named open inputs, joins, and sources

The hypotheses of the two implications, with owner leaves and status:

| Input | What it delivers | Owner leaf (status) |
| --- | --- | --- |
| START | the initial state is an admitted launch or in the initial compact state | node A, `a5-kepler-state-table` / `a7-section-propagation` (open) |
| S1 | floor `>= d` on each excursion; re-entry margin `3 j_l/4`; one `S_0` | `b4-x-integration-s1-drift`, `s1-far-gaps-and-pair-identity` (conditional) |
| S2 | floor `>= d` on each compact phase / `NB(d,S1)` on a tail; admitted next launch | `b4-x-integration-s2-tail`, `c5-s2tail-B5` (conditional) |
| K3 | at a far turn `c B_k/R <= u <= C B_k/R` | `r2-g4-ledger-K3`, `c2-m1-a1`, `c5-s2tail-B5` Thm 4.1 (proved) |
| M0 | one turn-radius / diameter bound | `m0-confinement-bound`; node M0 / R (open) |
| M1 | same pair at consecutive turns; a common margin | c1/c2 hard core; H is one route (open) |
| M2 | one margin across every pair change | Q_II; `m2-frozen-reduces-to-M1` Case II (open) |
| H | one diameter bound (interface only) | H fleet (open) |

`the_open_inputs_are_the_named_open_cores` names them. Nothing here proves any of them.

Joins by reading, no program checks them:

* **J-repo.** D's target is STAY and NOHIT, NOHIT is a claim of the same kind, and a hit is an
  outcome; so the official reading is the total one (§2). Read in `the_end_state.totum.py`,
  `general_theorem.totum.py`, `any_start.totum.py`.
* **J-norm.** The one normalisation (§3). `S` start-data from `b4-x-integration-fix-r-m0-m2` §3.1;
  the largest-gap/smooth section and J-TOL from `b4-x-integration-fix-s1-s2-drift` §2.3.
* **J-sandwich.** At a far turn `c B_k/R <= u <= C B_k/R` (K3, `c2-m1-a1`, `c5-s2tail-B5` Thm 4.1).
  A hypothesis of §5.3-5.5.
* **J-cont.** With the floor `>= d` on `[0, T*)`, the flow exists on `[0, T*]`
  (`only_a_collision_can_end_the_motion`). Read.
* **J-cover.** Excursions and compact phases alternate at the crossings of the one `S`, and the
  nearest pair is unique beyond `S` (so `R` is smooth off switch instants). Read from
  `fact_what_is_left`, `c5-s2tail-B5` §3.

Sources, and whether read:

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes S, S1, S2, R, M), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` §11 | **read** |
| `t1-hypothesis-ledger.md`, `t1-invariant-set-induction.md` | **read in full** |
| `b4-x-integration-spine.md`, `-assemble-m.md`, `-s1-drift.md`, `-s2-tail.md`, `-m0-m2.md`, `-uniform-margin.md`, `-fix-s1-s2-drift.md`, `-fix-r-m0-m2.md` | **read in full** |
| `s1-far-gaps-and-pair-identity.md`, `c1-a2-...md`, `c5-s2tail-B5-...md`, `c2-m1-c4-rescope-node-m1.md` | **read** (the parts used) |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c5-s2tail.md` | **read** |
| `the_end_state.totum.py`, `general_theorem.totum.py`, `any_start.totum.py`, `fact_what_is_left.totum.py` | **read** (the parts used) |
| GMPS (arXiv 2207.14351), Chazy, Herman, McGehee, Pila-Wilkie, Fejoz, Zhao | **quoted, not read**; named only as in the sibling leaves. Nothing here rests on their wording. |

## 7. Residual coverage, corrections, and what still blocks the parent

**Residuals covered.** `x-integration-r3` (S1 & S2 => S): §2 reconciled, §4 assembled with the
first-bad-time cover and the next-launch certificate. `x-integration-r4` (M0 & M1 & M2 => M): §5,
ONE `u_*` and ONE radius bound, class-K, no sum; and the sharpening that M0 alone suffices. Both on
the one normalisation (§3).

**Corrections carried.** The far-gap test holds for `d <= a`, not `d <= 2a`
(`s1-far-gaps-and-pair-identity`); the re-entry loss is `S^(-3/2)`, not `S^(-2)`
(`m1o-reentry-same-pair-gap-floor`); the endpoint exponent `5/2` for the net spin change is false,
`3/2` is true (`b4-x-integration-fix-s1-s2-drift` §2.1); the largest-gap section is only Lipschitz
and H-jump for the labelled section is a finite decision (§2.3); `Q_II` is not statement P (§2.4).
None of these reaches this leaf's two implications, which use only the floor, the certificate and
the class-K algebra.

**What still blocks the parent, exactly.** S1 and S2 (§6) are open (the S1 grazing equality is node
P2/P3; the S2 infinite compact tail is the spin floor / `NB(d, S1)`). M0 (the case hypothesis "no
more distant excursion") and M1 outside the polar band (c1/c2) are open. So node S and node M are
**not closed**, and `strict_closed = false`. The gain of this leaf is that the two implications are
no longer propositional identities and no longer need a Zeno hypothesis: they are proved on one
normalisation, the reading conflict is settled, M0 alone is shown to give M, and the margin is one
number read off one bound.

**The H interface.** H, if it holds, gives one `D_max` bounding every safe prefix; via K3 direction A
that is `u_* = 104 B_min/(441 D_max)`. This leaf uses H only as the named input; the H dependency is
stated and left to the H fleet. No polar (isosceles) instance is used.

## 8. What is not claimed

* No rational start is decided, in either direction.
* No node of the tree is closed; `D` remains open.
* The cover (§4.1-4.3) and the certificate hand-over (§4.4) are hand arguments over the real flow,
  joined by reading J-cover and J-cont; the program checks the dichotomy, the union floor, the
  first-bad-time arithmetic and the positive margins. The strict rule (second-agent sound check, no
  read-only join) is not met, so this is not closure.
* Subtree H is not used, crossed or assumed beyond the stated one-number interface.

## 9. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-x-integration-fix-s-m-assembly.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-fix-s-m-assembly.totum.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-s-m-assembly.totum.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-s-m-assembly.totum.py
```

Exact results:

* `uv run totum`: prints `S1 & S2 => S and M0 & M1 & M2 => M on one fixed normalisation`, then
  `ok (20 theorems; resting 17 on assumptions)`. Every theorem is `True`; the 17 assumptions are the
  `given` hypotheses of the two implications (the open inputs).
* `--sorries`: lists nothing. There is no `sorry` in the program.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

No float literal appears in the program; every number is an exact fraction or exact integer, and no
float run is used as proof. Full `pytest` and `--sorries` on `general_theorem.totum.py` were **not**
run: no file there was changed, and the full suite belongs to the final judge. This leaf writes only
its own two files; it edits no other leaf, does not touch totum, and adds no proof rule.
