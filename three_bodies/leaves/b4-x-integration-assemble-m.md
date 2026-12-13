# b4-x-integration-assemble-m: M0 & M1 & M2 => M, corrected

Group x-integration, residual id `x-integration-r4` (the assembly implication M0 & M1 & M2 => M).
Serves node M of [`LEAF_B.md`](../../../LEAF_B.md), "Keep a common positive margin on all turns",
whose children are M0 (no more distant excursions), M1 (same inner pair on consecutive trips)
and M2 (changes of the inner pair). Program: `b4-x-integration-assemble-m.chem.py` (runs; 15
theorems; `--sorries` lists 4).

**This is a second pass on the lemma, not a repeat of the first reduction.** It attacks the
lemma itself: it corrects which child carries the content, and it **refutes** a claim the first
pass made. The first pass read the shape as "M0 gives one uniform turn-radius bound `Sigma`, the
K3 / `c2-m1-a1` sandwich then gives the margin for free, and M1 and M2 are only well-posedness".
Three corrections, each machine-checked:

1. **The margin IS the bound.** Reading the turn pinch both ways shows
   `MG <=> BR`, where `MG` is "one `u_* > 0` at every far turn" and `BR` is "`sup_n R_n < ∞`".
   So the sandwich does not make the margin easier: it *consumes* the bound (`c5-s2tail-B5`
   Theorem 4.1, "MG <=> BR <=> bounded diameter"; `c2-m1-a1` Lemma (i)). `BR` is exactly the
   bounded half of the trichotomy.
2. **Only one child is easy.** M0's case hypothesis ("no more distant excursion past S1") gives
   `R <= S1` for all large `t`, so `BR` is trivial and the margin follows with **no hard core**.
   M1 and M2 live in the *other* case (infinitely many far turns), where `MG <=> BR` and `BR` is
   the whole c1/c2 hard core. So **M1 is the magnitude obligation there, not well-posedness**.
   The first pass's proof covers only the easy case.
3. **A refuted equality.** The first pass wrote "the two constants come from each other:
   `Sigma = P/e + B_max/u_*`" with `u_* = c B_min/Sigma`. That equality is **false**: the round
   trip bound -> margin -> bound is strictly expanding (`slope = (1/c)(B_max/B_min) >= 441/104 >
   1`), so it has no positive fixed point.

**Status: proved-conditional. `strict_closed = false`.** The composition is proved as the
equivalence `MG <=> BR` (both directions machine-checked), and the children are the case-routes
to `BR`. `M0`, `M1`, `M2` and `H` are the named `sorry`s and are open. Nothing here proves `BR`
for any start; no node is closed; no rational start is decided.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (F1-F5, Claims A and B) | **read in full.** Direction A (`u >= 104 B_k/(441 R)` at a far turn), direction B (`R <= P/e + B_max/u`), and F4 (`R <= diameter`). |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (Theorem, Lemma (i), remark) | **read in full.** The sandwich `275/686 B/R <= u <= 345/343 B/R` and the equivalence `(∃ m>0, u_n >= m) <=> sup R_n < ∞`; its remark that `B_n` takes at most three values is M2. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (Theorem 4.1, Cor 5.1, §7) | **read in full.** `MG <=> BR <=> bounded diameter`; §7(i) "the margin core is not smaller … to know u* one must already know Sigma" — the source of finding 1. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` (Lemma c1-a2 items 1, 2, §6) | **read in full.** (i)=>(ii) and (ii)=>(i-a); "the margin is a function of the bound, not of the previous trip". |
| `m0-confinement-bound.md` (parts (a), (b)) | **read in full.** M0's case gives `R <= S1`, then diameter `< S1 + 2P/e`; and `r <= P/e`. |
| `t1-hypothesis-ledger.md` (§1(c), §5, §6) | **read in full.** Class K = `M1.MARGIN_COMMON`, `M1.TRIP`, `M2.FINITE_CHANGES`; `M1.MARGIN_COMMON` and `M1.TRIP` are OPEN; the hidden clearance `C`. |
| `b4-x-integration-uniform-margin.md`, `b4-x-integration-fix-s-m-assembly.md`, `b4-x-integration-assemble-top.md` | **read in full.** The H-free certificate (Thm 2, `c = 275/686`), the one-normalisation assembly, the top implications. Used to compare `c` and the routing. |
| `b4-x-integration-assemble-m.md` (this file's first pass) | **read in full.** The claim corrected here. |
| `three_bodies/the_end_state.chem.py` (head; `staying_is_the_margin_at_every_turn`) | read (head), via K3 and `c1-a2`. J-stay. |
| `three_bodies/general_theorem.chem.py:328`, `fact_what_is_left.chem.py` | read (parent `sorry`, S1 formula). Orientation only. |
| `r2-g9-t3-chazy-partition.md` | header and statement read; B/O/P as limsup/liminf. Not used in the algebra. |
| GMPS, Chazy, Herman | **quoted, not read.** Orientation only in `c2-m1-a1`; nothing rests on them. |

Joins that no program checks:

1. **J-pinch.** At a far turn (`R' = 0`, `R'' <= 0`, `R >= S1 = 8P/e`), for the nearest pair,
   `c B_k/R <= u <= B_k/(R - r)` with `c = 104/441` (K3 direction A) and the upper side K3 (F5);
   or `275/686 B_k/R <= u <= 345/343 B_k/R` (`c2-m1-a1`). Only positivity of `c` matters.
2. **J-all.** An unknown stands for the far turn of an *arbitrary* `n`, so an inequality in it is
   "for every `n` at once". This is the reading of "for all `n`"; the first pass used it too.
3. **J-nolocal.** The far turns are locally finite in time (finitely many before any finite
   time). The no-Zeno input the S assembly also names (`b4-x-integration-fix-s-m-assembly` §4.4).
4. **J-def.** `u = E_pair - E`; `B_k = G m_k (M - m_k)`; `B_min`, `B_max` the least and greatest
   of the three; `P = m1m2+m1m3+m2m3`; `e = -E > 0`. Reading of K3 and `c2-m1-a1`.
5. **J-cover.** The far times are either (a) eventually `R <= S1` (no more distant excursion, M0)
   or (b) `R > S1` infinitely often; in case (b), if there is no final outward leg (node R), the
   excursions have infinitely many far turns (each excursion has a local maximum of `R` by
   J-nolocal), and the pair is the same every time (M1) or changes (M2). Every start is in one of
   these cases. Reading of `LEAF_B.md` nodes R, M0, M1, M2.

## 1. Setting, and the two statements

`G = 1` kept in `B`; masses positive; `E = -e < 0`; `NOHIT(d)`. Section `S1 = 8P/e`. A **far
turn** is a time with `R' = 0`, `R'' <= 0`, `R >= S1` for the nearest pair `{i,j}`, far body `k`
at `R = |Y|` from the pair centre; `u = E_pair - E` is the margin; `r` the inner gap.

**MG.** There is `u_* > 0` with `u_n >= u_*` at every far turn `n`. (Node M, the margin half.)
**BR.** `Sigma := sup_n R_n < ∞` (over the far turns; `sup ∅ = S1`). Node M's conclusion also
names a radius bound `S_*`; by Theorem 2 below the same numbers serve both halves.

## 2. Theorem (the equivalence MG <=> BR). The composition's real content

Proved (the algebra is machine-checked; "for all `n`" is J-all):

    BR => MG.   R_n <= Sigma  =>  u_n >= c B_k/R_n >= c B_min/R_n >= c B_min/Sigma =: u_* > 0.

    MG => BR.   u_* <= u_n <= B_k/(R_n - r_n) <= B_max/(R_n - r_n), and r_n <= P/e,
                so  R_n <= P/e + B_max/u_*     (one inequality, uniform in n).

Chem: `a_uniform_turn_radius_bound_gives_one_margin` (BR => MG, K3 A);
`a_common_margin_bounds_every_turn_radius` (MG => BR, K3 B);
`the_margin_and_the_radius_bound_are_equivalent` (both at one turn, one pair of constants).

So **MG and BR are one statement, not two**, and the radius bound in M is
`S_* = P/e + B_max/u_*` built from the same `u_*`. This is `c5-B5` Theorem 4.1
("MG <=> BR <=> bounded diameter") and `c1-a2` items 1 and 2. It is not new mathematics; the
point is that it is an **equivalence**, which is what the first pass read past.

## 3. The obstruction: no bound, no margin (why M1 is the magnitude)

**Claim C.** From the upper half of the pinch, `u R <= C B_max` (K3 F5, `C = 345/343`): at a far
turn with `R > C B_max/u_*`, the margin is `u < u_*`. Chem:
`an_unbounded_far_radius_forces_the_margin_below_any_floor`,
`no_uniform_margin_survives_an_unbounded_radius`.

**Consequence.** If the far radii are unbounded (`BR` fails), then for **every** candidate
`u_* > 0` some far turn has `u_n < u_*`, so `MG` fails. This is `c5-B5` Corollary 5.1 (kind O
pinches `u_n R_n` between two constants). Hence:

* In the **M0 case** (`R <= S1` eventually, J-cover case (a)): every far turn at time `>= t0` has
  `R_n <= S1`, and the finitely many earlier ones (J-nolocal) are bounded, so `BR` holds with a
  finite `Sigma = max(S1, R_pre)`, and Theorem 2 gives `u_* = 104 B_min/(441 Sigma) > 0`. **No
  hard core.** M0's case is the easy case; the first pass's proof covers exactly this.
* In the **M1 / M2 case** (infinitely many far turns, J-cover case (b)): Theorem 2 says
  `MG <=> BR`, and Claim C says the sandwich alone cannot supply `BR` (it *uses* it). So the
  margin a returning orbit needs is `BR` itself — a uniform turn-radius bound — which is the
  whole c1/c2 hard core (and for equal inner masses the `H6b`/`H6c` analysis, `CORE-c2-m1`).

So the first pass's sentence "M1 and M2 are well-posedness, not magnitude" is **wrong in the case
that matters**: M1 and M2 are the only case where M is not trivial, and there `BR` is the
magnitude. What M1 and M2 supply for free is only the turn sequence and the pair-agnostic
constants (sections 5 and 6).

## 4. Refutation of the first pass's equality (the round trip is expansive)

The first pass wrote "A and B are converses and the two constants come from each other:
`Sigma = P/e + B_max/u_*`" with `u_* = c B_min/Sigma`. Substituting gives the fixed-point
equation

    Sigma = P/e + (B_max/(c B_min)) Sigma.

**Claim D.** The round-trip map `Sigma |-> P/e + (B_max/(c B_min)) Sigma` has slope
`(1/c)(B_max/B_min) >= 1/c = 441/104 > 1`, and `P/e > 0`, so its value is **strictly greater**
than `Sigma` for every `Sigma > 0`. Hence the equation has **no positive solution**: the claimed
equality is false. The correct statement is the strict expansion, not a converse. Chem:
`the_round_trip_bound_to_margin_and_back_is_expansive`,
`no_positive_bound_is_a_fixed_point_of_the_round_trip`.

So A and B are an equivalence of *statements* (MG <=> BR) but **not** inverse maps of constants:
you cannot read a margin off a bound and a bound off the margin and get back where you started.
The bound must come from outside the sandwich (M0's case, or H, or M1's hard core).

## 5. M2: a pair change keeps the constants (no magnitude added)

Chem: `a_pair_change_keeps_the_same_constants`. For each of the three far bodies `B_min <= B_k <=
B_max`, so at a far turn of **any** pair, with the same bound `Sigma`, the same
`u_* = c B_min/Sigma` holds; the number of changes never appears (`c2-m1-a1` remark; `c5-B5` Cor
5.1). The state-level change cost `c_switch = 2 Sigma/d` (`b4-m2-transfers-a8` A2) is not needed
here. **But**: by Claim C a changed-pair orbit still needs `BR`, so M2 supplies "well-posedness +
`BR`", and `BR` is the pair-agnostic hard core.

## 6. M1: the same pair re-uses one constant (no magnitude added)

Chem: `the_same_pair_reuses_one_constant`. If the nearest pair at turn `n` and turn `n+1` is the
same, `B` is one number for both, so the same `u_*` serves both turns and nothing is carried.
**This is all M1 gives for free.** What M1 must also supply is the turn sequence (`RETURN`) and
the identity of the pair at the next launch (`ID`, L4) — well-posedness — **and `BR` in the
infinite case** — the magnitude. This is the named `sorry` `M1_gives_BR_in_the_infinite_case`.

## 7. No sum of per-trip bounds

Chem: `the_summed_carry_has_no_positive_floor`. A margin carried trip to trip, losing at least
`lambda > 0` each trip with the losses **added**, has no positive floor: for each `2^m` trips the
carry is `j_0 - S` with `S >= 2^m lambda`, and for `2^m > (j_0 - left)/lambda` it is below any
candidate floor `left > 0` (`for_each_n` / Archimedes). This is `m1o-no-summable-shortcut`. It is
the *same* conclusion as Theorem 2 from another side: the composed `u_*` is a function of the
bound `Sigma` (A), never a running total.

## 8. The corrected composition, and the class-K ledger

**(Composition.)** `M0 & M1 & M2 => M`, read correctly:

    cases (J-cover):   every start is in case (a) M0, or case (b) M1 or M2;
    case (a):          R <= S1 eventually  =>  BR (finite Sigma)  =>  MG  by Theorem 2; no hard core;
    case (b):          MG <=> BR (Theorem 2), and BR is supplied by M1 (same pair) or
                       M2 (changes) -- the c1/c2 hard core;
    ------------------------------------------------------------------------------------------
    M:                 MG and the radius bound S_* = P/e + B_max/u_*, one u_*, uniform in n, no sum.

So the composition has content exactly equal to producing `BR` in case (b); it is *not* a
reduction of M to something easier. This matches `c5-B5` §7(i): "the margin core is not smaller …
the remaining piece is the bounded half of the trichotomy."

**(t1 class K).** `t1-hypothesis-ledger` §6, class **K** = `M1.MARGIN_COMMON`, `M1.TRIP`,
`M2.FINITE_CHANGES`. Corrected reading:

    K  <=>  BR        (case (b)).
    M1.MARGIN_COMMON is A, i.e. it IS the bound: not a separate obligation.
    M1.TRIP is the turn sequence RETURN (well-posedness), and by Theorem 2 it is the only
      fully "free" part of K.
    M2.FINITE_CHANGES is E; c5-B5 retires the switch count from the margin, so the changes
      need not be finitely many -- but the bound is still needed.

So class K is not a separate hard problem: in case (b) it is `BR`. The other ledger obligations
(L, Rt, Z, E, W) and the hidden clearance `C` (`t1-hypothesis-ledger` §1(c): an accepting
verifier must prove `NOHIT`) are untouched here; `C` is separate from the margin.

## 9. The outside-H M1 interface, with the H dependency left open

Outside the polar band, M1 is the c1/c2 hard core and is open (named `sorry`
`M1_gives_BR_in_the_infinite_case`). Inside the polar band H is one route, owned by the H fleet
and not touched here. **The exact interface:** if H holds it gives ONE number `D_max` with
`diameter <= D_max` on every safe prefix; through `c5-B5` Theorem 4.1(c) that is `BR` with
`Sigma = D_max`, and through Theorem 2 (A) the margin `u_* = 104 B_min/(441 D_max)`. The program
states this as the named `sorry` `H_supplies_a_diameter_bound`. H is a route to `BR`, not a
separate use; **no other step of this composition uses H.**

## 10. Sorries, and what is not shown

`--sorries` lists exactly four:

* `M0_signs_the_uniform_turn_radius_bound` — M0's case hypothesis (no more distant excursion);
  with it `R <= S1` and `BR = Sigma = S1`. Open (node M0 / R, class Z). **The easy case.**
* `M1_gives_BR_in_the_infinite_case` — `RETURN` + `ID` (well-posedness) **and `BR`** (the
  magnitude; `MG <=> BR`). c1/c2, open. H is one route.
* `M2_gives_BR_across_changes` — pair-agnostic constants (proved) **and `BR`** across changes
  (`Q_II`, `m2-frozen-reduces-to-M1` Case II). Open.
* `H_supplies_a_diameter_bound` — the H interface; left to the H fleet.

Not shown: any of the four; that any rational start is in a case; that `BR` holds in case (b) for
any start. The pinch, J-all, J-nolocal and J-cover are joins by reading (section "Joins").

## 11. Replacement row for `LEAF_B.md` (for the parent to apply)

| Node | Assume | Required conclusion and use |
| --- | --- | --- |
| M | `E < 0`, NOHIT(d), far turns defined | **Not a separate obligation from the bound.** `MG <=> BR` (b4-x-integration-assemble-m, on `c2-m1-a1`, `c5-B5` 4.1): one common margin and one uniform turn-radius bound are the same statement, `u_* = 104 B_min/(441 Sigma)`, `S_* = P/e + B_max/u_*`, uniform in the trip index, no sum. M0's case (no distant excursion) gives `BR` with `Sigma = S1` and is easy; M1 and M2 supply `BR` in the infinite case and are the c1/c2 hard core (H is one route). The first pass's "M1, M2 are well-posedness" is wrong, and the equality `Sigma = P/e + B_max/u_*` is false (the round trip is strictly expanding). |

## 12. Check

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-assemble-m.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-assemble-m.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-m.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-m.chem.py
```

Exact results: `chemlean` prints
`not finished (15 theorems; resting 5 on sorry, 11 on assumptions)` — every theorem `True`, the
`5` being the four named `sorry`s and the summary theorem that calls them. `--sorries` lists
exactly the four named steps above, each `waiting for it: theorem
'the_composition_M0_and_M1_and_M2_give_M'`. `ruff check`: all checks passed; `ruff format
--check`: already formatted. No float literal is in the program; every number is an exact
fraction (`104/441`, `345/343`, `545/104`), and no float run is used. Only this leaf's two files
were written; no old leaf, no chemlean file, and no other worktree was touched. Full `pytest` and
`--sorries` on `general_theorem.chem.py` belong to the final judge and were not run.
