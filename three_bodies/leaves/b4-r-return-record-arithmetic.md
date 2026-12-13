# b4-r-return-record-arithmetic

Serves node R of `LEAF_B.md` (round 4, outside H). Kind: new math, with the
exponent arithmetic proved and the rest reduced to named open statements.

Status: **reduced.** One arithmetic theorem is proved (Theorem A, exponent
compatibility), one reduction is proved (Theorem B, (a) implies (b)), and the
logical combination with the audited exclusion is proved (Theorem C). None of the
three outcomes (a), (b), (c) of the lemma is shown for the true record, and the
leaf proves that none can be shown from the notes alone. There is no counterexample
and no rational witness. What replaces "prove one of (a)/(b)/(c)" is the sharp
open statement (W) of the tradeoff leaf, restated here in record coordinates, plus
the exact arithmetic that tells how big the approximant exponent must be.

Files: this note and `b4-r-return-record-arithmetic.chem.py`. `uv run chemlean`
says "not finished (14 theorems; resting 3 on sorry, 11 on assumptions)". The three
sorries are named in section 9. This file reads no source that is not already in the
repository; every external paper is marked below.

## 0. The lemma, made exact

The lemma asks: for a putative zero-speed final departure with `e_inf > 0`, prove
**one of**

* **(a)** the true record `X(R)` is algebraic of bounded degree with polynomial height;
* **(b)** there are bounded-degree algebraic approximants of error strictly smaller than
  the exclusion radius `R^(-C(H,D))` — in particular the inventory's `R^(-2H-6)` form
  whenever `C(H,D) < 2H+6`, and a larger exponent otherwise;
* **(c)** a direct first-leg test proves the departure does not exist;

and then combine (a)/(b) with the audited exclusion, or (c) directly, to rule the
departure out. A global radius bound for the start, or a fully proved exact rational
parabolic witness routed to P, is an acceptable replacement conclusion.

Three corrections to the statement, none of them weakening.

1. **(a) is a special case of (b).** An exact algebraic record of degree `<= D` and
   height `<= R^H` is an approximant of error 0, which is below `R^-A` for every
   `A > 0`. So the outcomes are really "the record is itself admissible" or "the
   record is approximable but not itself admissible". Theorem B below.
2. **"strictly smaller" is not automatic and is the whole point.** An approximant of
   exponent `A` refutes an exclusion of exponent `C` exactly when `A > C` (Theorem A).
   The inventory's `A = 2H+6` beats `C` only when `C < 2H+6`; it *ties* the spatial
   chain bound `C > 2H+6` and loses to any `C >= 2H+6`. The task's own wording
   ("or otherwise using a larger approximation exponent") is the honest one; a proof
   that assumes `R^(-2H-6)` beats every `C` would be wrong.
3. **`C(H,D)` is not a function that can be evaluated.** The exponent chain shows
   only `C(H,D) >= C(H,1) > 2H+5` (planar), `> 2H+6` (space); the clock order `p`
   of note 125 is not effective, so no upper bound on `C` is readable. So even
   "does the inventory form beat the exclusion" is not decided by the notes.

## 1. Joins made by reading, and sources

Read in full for this leaf, inside this worktree:

| Source | Status |
| --- | --- |
| `r4-exponent-comparison.md` | read (Theorem A and B of that leaf, sections 2, 3, 5) |
| `r2-g6-r-ch-exponent-chain.md` | read (sections 2, 3, 6, 8) |
| `r2-g6-r-ch-alpha-below-one-or-refute.md` | read (sections 1, 5, 6) |
| `r2-g6-r-ch-use-of-degree-and-height-tradeoff.md` | read (sections 2, 3, 4, 5, 6) |
| `r3-grid-approximation.md` | read (sections 1 to 3, status) |
| `r2-hypotheses-at-later-crossings.md` | read (full) |
| `r1-parabolic-asymptotics.md` | read (parts (a), (b), (c), section 7) |
| `r6-forced-eccentricity.md` | read (sections 0, 5, 6) |
| `r5-circular-limit.md` | read (sections 0 to 6) |
| `CORE-c3-p2.md` | read (sections 1, 2, 4) |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| notes 41, 132, 178, 179, 182 | **not read here.** Used only as quoted inside the leaves above. |
| Dirichlet, Khinchin-Groshev, Weil height, Fejer, Borel-Cantelli, Hermite-Lindemann | **quoted from memory, not read.** Standard. Nothing rests on them except the named sorries. |

Joins made by reading, not checked by any program:

* **J1.** The record `X(R)`, the exclusion `Ex(C,H,D,R)` and its constants `C(H,D)`,
  `R0` are as written in note 132 (through `r4` section 1 and `r3` section 3).
* **J2.** The chain lower bound `C(H,1) > 2H+5` (planar), `> 2H+6` (space), and "no
  effective upper bound on `C`": `r2-g6-r-ch-exponent-chain` sections 2 and 6.
* **J3.** The degree-`D` count threshold `(D+1)H + 1`: tradeoff leaf section 5.
* **J4.** `X(R) = Gamma(M(R)) + O(R^-1/2)` with `Gamma` an algebraic curve and `M(R)`
  a fast phase: tradeoff leaf sections 2 and 3.
* **J5.** Monotonicity of `t -> R^-t` for `R > 1`: textbook.
* **J6.** `M0` gives a global radius bound: `m0-confinement-bound` (round 1, proved).

## 2. Setup

Fix masses, `E < 0`, `L`, a positive floor `d` (NOHIT), and `D, H >= 1`. Let
`A_N` be the set of real algebraic four-tuples of entry degree at most `D` and entry
height at most `N`. For a zero-speed departure, let `X(R)` be the note 132 four-tuple
at the integer radius `R`. Write

* **Ex(C)** for "`dist(X(R), A_{R^H}) > R^-C` for all large integer `R`" (the
  conclusion of note 132, i.e. `(H132)` of `r3`);
* **App(A)** for "`dist(X(R), A_{R^H}) < R^-A` for some large integer `R`" (the
  approximation statement (b)).

The audited exclusion is `Ex(C_chain)` with `C_chain = C_chain(H,D)` and, by J2,
`C_chain > 2H+5` (planar) or `> 2H+6` (space).

## 3. Theorem A (proved in the program): exponent compatibility

**Claim.** For `A, C > 0`, `App(A)` and `Ex(C)` are contradictory at any integer for
which both hold **iff `A > C`**. So an approximant refutes an exclusion exactly when
its error exponent is strictly larger.

**Proof.** At such an `R` one has `R^-A < dist < R^-C`; since `R > 1`, `R^-A < R^-C`
iff `A > C` (J5). Program: `an_approximant_refutes_the_exclusion_exactly_when_its_exponent_is_larger`.

Consequences, all checked in the program as arithmetic in `H, C, A, D`:

* The grid of `r3` gives `App(H)` (exponent `A = H`): `the_grid_gives_exponent_h`.
* `H < 2H + 5` for `H >= 0`, so `App(H)` never conflicts with `Ex(C_chain)`:
  `the_grid_exponent_falls_short_of_the_planar_chain_bound`. The gap is
  `C_chain - H > H + 5`, which grows with `H`: the grid gets *relatively worse* as
  the height exponent grows. This is the grid route's death, read from the
  approximation side (compare `r4` and `r2-g6-r-ch-alpha-below-one-or-refute`).
* The inventory form `A = 2H+6`: against `C > 2H+5` it wins by an exponent below 1,
  `2H+6 - C < 1`; it beats `Ex(C)` iff `C < 2H+6`; against the spatial chain bound
  `C > 2H+6` it loses, `2H+6 - C < 0`. Program:
  `inventory_exponent_exceeds_the_planar_chain_bound_by_under_one`,
  `inventory_exponent_beats_the_exclusion_in_the_window_only`,
  `inventory_exponent_does_not_beat_the_spatial_chain_bound`.

So the inventory form is *not* automatic. In the plane it wins only inside the window
`2H+5 < C < 2H+6`; in space it never wins and a strictly larger exponent is needed.
Since `C_chain` is not effective (J2), whether the record even falls in the window is
undecided by the notes. **This is the exponent compatibility the task asked to
quantify.**

## 4. Theorem B (proved): (a) implies (b)

**Claim.** If `X(R)` is algebraic of entry degree at most `D` and entry height at most
`R^H` (outcome (a)), then for every `A > 0`, `dist(X(R), A_{R^H}) = 0 < R^-A`; that is,
outcome (b) holds at every exponent `A`.

**Proof.** `X(R)` itself lies in `A_{R^H}`, at distance 0. Program:
`an_exact_low_height_record_is_a_zero_error_approximant`. This is the first-launch
case of notes 180 and 182 (`r4` section 5(a)): a record that is itself algebraic
kills `Ex(C)` at every `C`.

So the outcomes are nested: `(a) ⊆ (b)`. The lemma is really "the record is
admissible, or close to admissible enough to contradict the exclusion".

## 5. Theorem C (proved): the combination, and why it never fires for the grid

**Claim.** `App(A) ∧ Ex(C)` is a contradiction when `A > C` (Theorem A). So:

* If outcome (b) is proved at an exponent `A > C_chain`, the departure is ruled out.
* The grid supplies only `A = H < C_chain` (Theorem A), so by itself it proves
  nothing against `Ex(C_chain)`. Program:
  `grid_app_and_chain_exclusion_do_not_conflict`.

This is the reason the arithmetic route cannot close node R from the box alone:
`App` at the required exponent is a strictly stronger statement than `App(H)`, and
the box gives exactly `App(H)` and no more. Sharpness of `App(H)` is
`r2-g6-r-ch-alpha-below-one-or-refute` Theorem 5 (the worst-case distance at height
`N` lies in `[1/(2(N+1)), (B+1)/N]` for every degree bound). Each of the three
outcomes is now examined.

## 6. Outcome (a): the record is algebraic

**It is false in general, and the notes prove no instance.** By J4,
`X(R) = Gamma(M(R)) + O(R^-1/2)`, where `Gamma` is an algebraic curve over the limit
field and `M(R) = n_inf t(R) + tau` is a fast inner phase. Two facts, both in the
tradeoff leaf and read here:

* The constant `tau` is **not** a function of the limit data (note 41 section 2, as
  quoted in that leaf and in `r2-hypotheses-at-later-crossings`): "there is no binary
  phase in `Z`".
* An algebraic point of the limit Kepler curve forces its eccentric anomaly, hence
  `M`, to be transcendental (Kepler's equation plus Hermite-Lindemann). So an
  algebraic `X(R)` needs a very special `tau`.

Neither the rational start nor `E, L` fixes `tau`. So (a) holds only on a null set of
departures (in the model where `tau` is free), and the notes contain no departure for
which it is shown to hold. It is not refuted for the one true orbit; it is simply
unavailable. Named sorry `limits_of_the_record_are_not_algebraic_in_general`.

## 7. Outcome (b): the record is approximable past the exclusion

This is statement **(W)** of the tradeoff leaf, restated now in record coordinates:

> **(W)** There are `H, D` and, for infinitely many integers `R`, a real algebraic
> four-tuple of entry degree at most `D` and entry height at most `R^H` within
> `R^(-C(H,D))` of `X(R)`.

By Theorem A with `A = C(H,D)` this is the exact negation of `Ex(C(H,D))`; by `r4`
section 2 and `r2-g6-r-ch-alpha-below-one-or-refute` Theorem 1, `Ex(C*)` at the best
constant `C*` is *equivalent to node R*. So (W) is neither implied nor refuted by the
box; it is a Diophantine condition on the departure's own `tau`. What is known of it:

* **The grid gives `App(H)`, not `App(A)` for `A > H`.** By `r3` sections 1 and 2,
  every `X(R)` is within `R^-H` of a rational tuple of height `R^H`; by Theorem A this
  is short of `Ex(C_chain)` by the exponent `C_chain - H > H + 5`.
* **The count gives sparsity, never existence.** By J3 the Borel-Cantelli count for
  degree-`D` tuples needs `A > (D+1)H + 1`. Its offset from the chain bound `2H+5` is
  `(D-1)H - 4`; for `D > 1 + 4/H` the threshold exceeds the chain bound, so the count
  does not settle those degrees. Program: `the_degree_d_count_threshold_offset`,
  `the_count_does_not_settle_large_degree`. For `D = 1` the threshold is `2H+1`, and
  the chain gives `C_chain > 2H+5`, a margin of 4: rational approximants at the
  chain's exponent occur for only finitely many `R`, for almost every `tau`. This is
  a statement about the model, not about the one departure.
* **The curve `Gamma` gives nothing below `R^-1/2`.** By J4 the record is at distance
  at most `R^-1/2` from `Gamma`, but the grid already gives distance `R^-H`, which is
  smaller for `H > 1/2`. So the arithmetic cannot benefit from the limit curve at any
  scale below `R^-1/2`, and the exclusion radius is far below that.

Named sorry `the_true_offset_gives_no_low_height_approximant`. In one line: (b) at
the required exponent is exactly (W), and (W) is open.

## 8. Outcome (c): the first-leg test, and the replacement conclusion

**(c), the first-leg test.** The test of notes 132/178/182 proves `Ex(C)` with
`C = C(H,D) > 2H+5`. By Theorem A that test can only rule out the departure if it is
combined with an approximant at exponent above `2H+5`, and the test itself does not
supply one. `r2-g6-r-ch-exponent-chain` proves the test cannot be run at `C < H`
(which is what `r3` section 3 would need); so (c) alone is not a closure. It is
exactly the audited exclusion, and it is the hypothesis, not the conclusion.

**The radial-circular first-leg alternative.** At the launch section the outer limit
orbit is a parabola (zero speed at infinity). Its angular momentum `h_inf = lim Y x V`
(J4, and `r1` part (b)) gives an exhaustive and mutually exclusive split:

* **non-radial** (`h_inf != 0`): a genuine parabola in a plane; the transverse speed
  is `|h_inf|/R -> 0`;
* **radial** (`h_inf = 0`): the outer body leaves along a straight line through the
  pair barycentre.

`r1` part (b) proves `h` converges, so the split is complete; nothing in `r1`, NOHIT
or the arithmetic excludes either case. In both cases the record still carries the
inner phase `M(R)`, so the arithmetic non-incidence is the same problem and neither
case is closed. This is why the "complete first-leg alternative" does not by itself
yield a proof: it is a case split of the same open statement (W).

**The replacement conclusion: a global radius bound.** Node R allows "force a return
or already have a global radius bound". A departure has `R(t)` unbounded, so it
exceeds any global bound `Rb` (program `an_unbounded_radius_exceeds_any_global_bound`);
hence a global radius bound *forbids* the departure. The proof that supplies one is
`m0-confinement-bound` (round 1, proved): under `M0` (no later passage beyond `S1`)
the diameter is at most `S1 + 2P/(-E)`. So the replacement conclusion is:

> **If `M0` holds for the start, then the departure is excluded** — the orbit is
> confined and node R's "global boundedness" branch is met (J6).

This is a *conditional* closure, resting on `M0`, which is open (it is one of `M0`,
`M1`, `M2` in `LEAF_B.md`). It is not a closure of node R.

## 9. What is shown, and what is not

Shown by hand and checked in chemlean (Theorem A, B, C):

* the exponent compatibility `App(A) ∧ Ex(C)` contradictory iff `A > C`;
* the grid exponent `H` falls short of the chain bound by more than `H + 5`;
* the inventory exponent `2H+6` wins in the plane only inside `(2H+5, 2H+6)` and
  loses in space;
* the degree-`D` count threshold `(D+1)H+1` and its offset `(D-1)H - 4`;
* `(a) => (b)`;
* a global radius bound is exceeded by any unbounded departure.

Named sorries (`uv run chemlean --sorries`, three):

* `limits_of_the_record_are_not_algebraic_in_general`: `X(R)` carries a fast phase,
  so (a) is false away from a special `tau` (tradeoff leaf sections 2 and 3).
* `the_true_offset_gives_no_low_height_approximant`: (b) at the required exponent is
  statement (W); the count gives only sparsity for almost every `tau` (tradeoff
  section 5, quoted).
* `no_exact_rational_parabolic_witness_is_known`: no rational start is known to lie
  in the parabolic-elliptic set `W` (`CORE-c3-p2` section 2, question Q1).

Not shown, and not claimed: that (a), (b) or (c) holds for the true record; that the
departure exists or does not; any exact rational witness; any closure of node R; any
upper bound on `C(H,D)`; that `M0` holds.

## 10. Status and what replaces the lemma

**Reduced.** The lemma's three outcomes are not proved, and this leaf shows why none
can be proved from the repository's notes: (a) is false in general (§6), (b) is the
open Diophantine condition (W) (§7), and (c) is the audited exclusion itself, bounded
below by `2H+5` (§8). The proved content is the exact arithmetic of what an
approximant must beat (Theorem A), the nesting (a) ⊆ (b) (Theorem B), the
non-firing of the grid against the chain exclusion (Theorem C), and the reduction of
the "global boundedness" branch to `M0`.

**Precise replacement (the reduction), in one place:**

1. **(W).** As in §7 — the only statement of the three that, by Theorem A, would
   close the arithmetic route. It is a Diophantine condition on the departure's phase
   constant `tau`, generically false by the count.
2. **(Ex-any).** An exclusion at an exponent below `H` (which `r3` section 3 would
   use); `r2-g6-r-ch-exponent-chain` shows the note 125/131/132 chain cannot give it.
   A different mechanism for `Ex` is needed (`r4` section 5(c)).
3. **(M0).** A proof that no later passage exceeds `S1`, which by J6 gives the global
   radius bound and hence the replacement conclusion.
4. **(Q1).** An exact rational start in the parabolic-elliptic set `W` (`CORE-c3-p2`
   section 2): the counterexample route to P. This is the hard-core existence
   question and is not reachable by the arithmetic here.

## Checks run

* `uv run chemlean three_bodies/leaves/b4-r-return-record-arithmetic.chem.py`: "not
  finished (14 theorems; resting 3 on sorry, 11 on assumptions)". No error.
* `uv run chemlean --sorries` on the same file: the three sorries of section 9.
* No float run, no full test suite, no ruff, by instruction.
