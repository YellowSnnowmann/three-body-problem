# b4-x-integration-r-node: node R, the arithmetic route is provably circular

Serves node R of [`LEAF_B.md`](../../LEAF_B.md) (group **x-integration**). Residual IDs
covered: **x-integration-r44** (grid route dead), **r45** (r5/r6), **r46** (Claim W),
**r47** (r7 soft). The later-crossing interface **r43** is cited, not re-proved.

Files: this note and [b4-x-integration-r-node.chem.py](b4-x-integration-r-node.chem.py)
(`uv run chemlean FILE` prints `not finished (26 theorems; resting 3 on sorry, 16 on
assumptions)`; `--sorries` lists the three of section 9).

**Status: reduced.** Node R is **not closed** and no rational start is decided. This is
version 2 of the leaf. It does **not** repeat the v1 reduction; it changes the result:

* **The exponent condition is corrected.** The sibling
  [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) Theorem A says
  `App(A)` and `Ex(C)` conflict **iff `A > C`**, and proves it from `R^-A < dist <
  R^-C`. The direct reading of `App(A)` (`dist < R^-A`) and `Ex(C)` (`dist > R^-C`) is
  `R^-C < dist < R^-A`; the two conflict **iff `A >= C`**. The boundary `A = C`, which
  is exactly Claim (W), **does** conflict. With the sibling's `A > C`, (W) would be
  harmless and the sibling's own conclusion `(W) => departure excluded` would fail.
  Section 3.
* **The route circularity is now a theorem, not a sorry.** The route closes node R
  **iff** it proves an approximant at exponent reaching `C(H,D)`, i.e. **iff** it proves
  (W). So the note-178..182 route is not a strict reduction of node R: its sufficiency
  half *is* node R's arithmetic form. The v1 named sorry `the_grid_route_is_the_lemma_itself`
  is replaced by the proved Theorems 3.2 to 3.4 and the box-vacuity Theorem 4.2.
* **The nullness impossibility is no longer a sorry.** Its content (countable sets are
  null; null classes are closed under countable change; the finite model) is proved in
  Part F of the program and stated by hand as r7's meta-theorem; the v1 named sorry
  `nullness_cannot_exclude_the_rational_starts` is gone. Section 7.
* **The framing is corrected.** Node R is a **per-start** hypothesis (RETURN for the
  given start), not a universal statement; the universal form is false because
  positive-speed escapes (F2) have a final outward leg. Section 1.

What remains open is exactly the three genuine cores: **sorry C** (equal-mass circular
order), **statement P** (circular first leg) and **Claim (W)** (the non-circular
departure). Sections 5 and 6 name each with the exact reason it blocks.

`status = proved` and `strict_closed = true` would need every step shown with no
`sorry`, no read-only join and no open reduction. That is false here, so
`strict_closed = false`.

## 0. What is new against v1, in one place

| Item | v1 | v2 |
| --- | --- | --- |
| exponent condition | `A > C` (sibling Theorem A) | **`A >= C`** (corrected, §3) |
| route circularity | named sorry `the_grid_route_is_the_lemma_itself` | **proved** Theorems 3.2-3.4 (§3) |
| grid route | named sorry, `(CH) = node R` | **proved** box-vacuity 4.2 + gap 4.1 (§4) |
| nullness | named sorry `nullness_cannot_exclude_...` | **proved** content (§7), meta-step by hand |
| framing | stated node R universally | **per-start**; universal form false (§1) |
| named sorries | 5 | **3** (sorry C, P, (W)) |

The three remaining sorries are the genuine deep cores; the two v1 meta-sorries were
obstructions and are now proved (or proved-away into a cited hand theorem).

## 1. Node R made exact, and the framing correction

**Node R** ([`LEAF_B.md`](../../LEAF_B.md) line 109, table row R): *a launch reached by
the same orbit, at any trip index: force a return or already have a global radius bound.*
With `u` the inner-pair energy minus `E` at a turn, the B-row (line 98) gives: under
NOHIT, **R and M together are equivalent to bounded diameter**. Writing `RETURN` for *no
trip is unbounded above* ([b4-r-return-bounded-diameter-equivalence](b4-r-return-bounded-diameter-equivalence.md),
[b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md)),
node R is exactly `RETURN holds for the given start`, i.e. **not P**, in the per-start
trichotomy B / O / P.

**Framing correction.** v1 section 0 stated node R's obligation *universally*: "for every
exact start with `E < 0`, `L` and a positive floor `d`, there is no final outward leg".
That is **false**: a positive-speed escape (the F2 case, `v_inf > 0`) has a final outward
leg and is not bounded. Node R as the tree uses it is **per-start** and, inside the B
subtree, with positive-speed escapes already excluded (F2) — so its content is the
zero-speed departure (the P case of the trichotomy). Program Part A: a final outward leg
has `v_inf >= 0` (so it is F2 or zero-speed); a zero-speed departure is noncircular
(`e_inf = 0`) or circular, exclusively. The task text's phrase "a rational last-leg start"
is consistent with the per-start reading; there is no universal theorem here.

Three corrections to the computed task text.

1. **"Claim (W) (a finite rule forcing unbounded peaks on a rational last-leg start)" is
   not the (W) of node R.** The inventory's (W) (r46) is statement **(W)** of
   [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md)
   section 6, restated in [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md)
   section 7: *there are `H, D` and infinitely many integers `R` with a real algebraic
   four-tuple of entry degree `<= D` and height `<= R^H` within `R^(-C(H,D))` of `X(R)`.*
   That is a Diophantine statement about approximants to the record, not about peaks. Two
   other objects called "W" are not this one: m0's hypothesis (W) (`closure(Hit)` meets
   `{g > 0}`, owned by S2/M0) and the O-side "finite rule forcing unbounded peaks"
   (README item 8, owned by O1/O2).
2. **The grid route is not a route.** r3's hypothesis (CH) is dead (section 4); this is
   the sense of residual r44.
3. **"sorry C cut to N1/N2" is already the reduction of the equal-mass circular mean**
   ([r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md)),
   so section 5 records it and does not re-open r6.

## 2. Sources, and read status

"My" = read this session, in this worktree. A source used only through a leaf is marked
**not read** at the file level.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` sections 11 | **read** |
| notes **132**, **131**, **178**, **182** | **read in full this session** |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | read in full; proved |
| [r4-exponent-comparison](r4-exponent-comparison.md), [r5-circular-limit](r5-circular-limit.md), [r6-forced-eccentricity](r6-forced-eccentricity.md), [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read in full** |
| [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md), [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md), [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | **read in full** |
| [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md), [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md), [b4-r-return-bounded-diameter-equivalence](b4-r-return-bounded-diameter-equivalence.md), [b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md) | **read in full** |
| notes 41, 125, 129, 130, 180, 181 | **not read as files.** 41 and 130 are used only as quoted inside r1, r6, r2-g6 and 182; nothing here rests on their content except where a `sorry` says so |
| any paper outside the repo (Chazy, McGehee, Marchal-Saari, GMPS, Herman, Fejer, Khinchin-Groshev, Borel-Cantelli) | **not read.** Named only where a `sorry` says so |

Joins made by reading, not checked by any program (named `J` in the program header):

* **J1.** Node R of `LEAF_B.md` (row R; the B-row equivalence "R and M together are
  bounded diameter"): a reading of `LEAF_B.md` and the two bounded-diameter leaves.
* **J2.** Note 132 section 3: the exclusion `Ex(C)` is a **necessary** condition for a
  crossing that meets the first-leg hypotheses.
* **J3.** The chain `C(H) > 2H + 5` (plane), `> 2H + 6` (space) and "`p` ineffective":
  r2-g6-r-ch-exponent-chain, cited through r4 and the alpha-below-one leaf.
* **J4.** The grid `App(H)` and its sharpness at exponent `H`: r3 sections 1-2 and
  r2-g6-r-ch-alpha-below-one Theorem 5.
* **J5.** r1 and note 41: `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`,
  `tau` not in the limit data.
* **J6.** r6: `e(R) = C (a/R)^(5/2)(1 + O(R^-1/2))`; equal masses `O(R^-3)`.
* **J7.** note 182's threshold `e >= R^(-1/2-delta)`, `delta < 1/2`; note 130's ceiling.
* **J8.** r7: countable sets are null; nullness/Hausdorff-dimension/first-category are
  closed under countable change.
* **J9.** Monotonicity of `t -> R^(-t)` for `R > 1`: textbook; used in Theorem 3.1.

## 3. The exponent dichotomy (corrected) and the route circularity

Fix `A, C > 0`, `R > 1`. `App(A)` is "`dist(X(R), A_{R^H}) < R^-A` for some large `R`";
`Ex(C)` is "`dist > R^-C` for all large `R`".

**Theorem 3.1 (corrected dichotomy; proved, program
`an_approximant_reaches_an_exclusion_exactly_when_its_exponent_is_at_least_it`).**
`App(A)` and `Ex(C)` are contradictory at a common `R` **iff `A >= C`**.

*Proof.* At `A >= C`, `R > 1` gives `R^-A <= R^-C` (J9), so `dist < R^-A <= R^-C <
dist`, a contradiction. At `A < C`, `R^-C < R^-A`, so the open interval
`(R^-C, R^-A)` is nonempty and `App(A) ∧ Ex(C)` is consistent. The program checks the
exponent form `A >= C iff not (A < C)`. ∎

**Correction.** [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md)
Theorem A states the condition as `A > C` and proves it by writing `R^-A < dist <
R^-C`. The direct reading is `R^-C < dist < R^-A`, which is nonempty iff `A < C`; so
"both hold" is possible iff `A < C`, and contradictory iff `A >= C`. The boundary
`A = C` matters: Claim (W) is `App` at exponent `C(H,D)` itself, i.e. `A = C`. Under the
sibling's `A > C`, (W) would not conflict with `Ex(C)`, and the sibling's own conclusion
(`(W)` excludes the departure) would be unsupported. The corrected condition repairs it.
(The sibling's other uses — the grid at `A = H < 2H+5` does not conflict; the inventory
form `A = 2H+6` beats `Ex(C)` iff `C <= 2H+6` — are unaffected up to the boundary `C =
2H+6`, where the corrected form now says it *does* win.)

**Theorem 3.2 (grid gap; proved,
`the_grid_supplies_only_app_h_which_never_reaches_the_chain_exclusion`).** The grid gives
`App(H)` (J4). By 3.1 it conflicts with `Ex(C_chain)` only if `H >= C_chain`, i.e. only
if `H >= 2H + 5`, which fails for every `H >= 0`. So the grid never refutes the chain
exclusion.

**Theorem 3.3 (slope-one bound; proved, `any_slope_one_approximant_falls_short_of_the_exclusion`).**
A power series in `R^(-1/2)` with `R`-independent coefficients gives at best `A = H/d +
1/2 <= H + 1/2 < 2H + 5 <= C_chain` (J3, tradeoff leaf). So no expansion of the record
reaches the exclusion exponent: the dynamics supplies no approximant of the needed kind.

**Theorem 3.4 (the route circularity; proved,
`the_route_closes_node_r_iff_it_supplies_claim_w`).** Note 132 gives `Ex(C)` as a
necessary condition (J2): the departure implies `Ex(C)`. By 3.1, turning `Ex(C)` into the
exclusion of the departure requires an approximant `App(A)` with `A >= C`. At `A = C` that
approximant is exactly Claim (W). Hence: **the route excludes the departure iff it proves
(W)**. Since (W) implies node R (through `Ex(C)` and 3.1), proving (W) proves node R. **So
the note-178..182 route is not a strict reduction of node R** — its sufficiency half is
node R's arithmetic form. This is residual r46.

Theorem 3.4 replaces the v1 named sorry `the_grid_route_is_the_lemma_itself`: the
"grid route = the lemma itself" fact is now the proved statement 3.1-3.4, with the
meta-identification ("= node R") made explicit as "the departure is excluded".

## 4. The grid route: vacuity and the exponent gap (residual r44)

**Theorem 4.1 (chain bound; proved, `the_chain_bound_is_above_the_height`).** `2H + 5 >
H` for every `H >= 0`, so any exclusion the chain gives has `C > H`.

**Theorem 4.2 (box vacuity; proved,
`the_whole_box_is_within_the_grid_tolerance_when_the_height_covers_the_exponent`).** If
`C < H`: the rounding grid gives, for every `X` in `[-B,B]^4` and `R^H >= 2(B+1)`, a
rational four-tuple of height `<= R^H` at distance `<= (B+1) R^-H < R^-C` for large `R`.
So `Ex(C)` is **false at every point of the box**. The grid refutes `Ex(C)` exactly when
`C < H`; r3's route lives at `C < H` and is vacuous there, while the chain's `C > 2H + 5`
is not refuted. This is the proved content of residual r44. (Owns r4 Theorem A.)

The four facts together: the chain gives `C > 2H + 5 > H` (4.1); the grid gives only
`App(H)` and `H < C` (3.2); a slope-one expansion gives `A <= H + 1/2 < C` (3.3); and
`Ex(C)` is vacuous in the box for `C < H` (4.2). So no box-only or expansion route
reaches the exclusion, and the only way through is `App` at exponent `>= C`, i.e. (W)
(3.4). Residuals r44 and r46 are thereby reduced to the single open statement (W).

## 5. r5/r6 to order R^-5/2 and the sub-threshold circular limit (residual r45)

**r5's four steps** ([r5-circular-limit](r5-circular-limit.md) section 6): L (the limits
`E_in, s, A, h` exist), Q (their rates), A/B (r6's asymptotics), O (a note-132/178/182
obstruction that stays finite as `eta -> R^(-5/2)`, or a proof none exists). L and Q are
proved in [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md); A/B is r6; O is open
and is the nonvanishing of one coefficient (covered by statement P below).

**r6 to order `R^-5/2` (unequal masses, `d = (m2-m1)/m != 0`).** The octupole secular
source forces

    e(R) = C (a_inf/R)^(5/2) (1 + O(R^(-1/2))),   C^2 = (9/128)(m1-m2)^2 m3^2 / (m^3 (m+m3)).

The program checks the exact constants: the tail factor `((15/16)(2/5))^2/2 = 9/128`
(`the_octupole_tail_constant_squares_to_nine_over_128`), the sample `C^2 = 1/256`
(`the_forced_eccentricity_coefficient_on_the_sample_masses`), the completed square
`|g|^2 = (9/4)(c - 5/9)^2 + 32/9` and the sharp range `[32/9, 9] = [(4 sqrt2/3)^2, 3^2]`
(`the_forced_oscillation_has_the_exact_completed_square`,
`the_forced_oscillation_range_is_sharp`). **The order `R^-5/2` itself rests on r6's
sorries A and B** (the averaging remainder with variable `R, theta, a`, and the outer
orbit corrections): the arithmetic is checked here, the order is not. This is not closed.

**Equal masses (`d = 0`).** r6's sorry C: the mean eccentricity vector stays zero beyond
every finite order, so `e(R) in [(4 sqrt2/3), 3] mu3 (a/R)^3 (1 + O(R^(-3/2)))` (planar).
It is reduced in [r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md)
to N1 (equivariant normal form) plus N2 (the composition); the closing step is the
backwards-Gronwall inequality `M <= theta M + b`, `theta <= 1/2`, giving `M <= 2b`, which
the program checks (`the_backward_gronwall_closes_the_equal_mass_mean`). The plane is
shown there; the spatial form is an interface. **Open** (named `sorry`).

**The sub-threshold circular limit (exact comparisons).** `e_inf = 0` gives
`e(R) = C R^(-5/2)` or `O(R^-3)`.

* **Proposition 5.1 (proved, `the_unequal_mass_circular_order_is_below_the_note_182_threshold`,
  `the_equal_mass_circular_order_is_below_the_note_182_threshold`).** For every
  `delta < 2`, `5/2 > 1/2 + delta` and `3 > 1/2 + delta`. Note 182 needs `e >=
  R^(-1/2-delta)` with `delta < 1/2`, so **the circular limit is below note 182's
  floor**: note 182 gives nothing there.
* **Proposition 5.2 (proved, `the_circular_order_is_inside_the_note_130_ceiling`).** For
  every `eps <= 1/2`, `5/2 >= 1 + eps`. So the circular limit is **inside** note 130's
  ceiling but **below** note 182's floor; the strip between is uncovered by every
  first-leg note ([r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md)
  section 3). The reason is a **method gap**, not only a statement gap: a zero-speed
  departure has bounded outer angular momentum, so the outer motion is radial, and on a
  radial orbit the note-129 descent's order-5 pole degenerates (Proposition D there).

**The open core (named `sorry`, `statement_P_the_sub_threshold_circular_first_leg`).**
**Statement P**: unequal inner masses, compact family with spin slack, the velocity box
of note 125, polynomial input height, radial outer data, and **no** lower bound on the
inner angular momentum: one fixed clock order separates permanent fast escape from a turn
and re-entry for all large `R`. The equal-mass form P-eq may be false as a statement
about formal arcs. P is the (r45) separator of the sub-threshold circular limit and is
not proved. [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md)
reduces P to the outer energy's coefficient cascade (`D, b6, Psi, ...`) with the leading
orders explicit; what blocks it is that the deciding order is not bounded over the
compact family (no no-flat-algebraic-arc descent on the radial small-`H` strip).

## 6. Claim (W): the irreducible arithmetic core (residual r46)

**Statement (W)** (tradeoff leaf section 6; record coordinates in
[b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) section 7):

> There are `H, D` and, for infinitely many integers `R`, a real algebraic four-tuple of
> entry degree `<= D` and entry height `<= R^H` within `R^(-C(H,D))` of `X(R)`.

**Why it is not a reduction (proved).** By the corrected Theorem 3.1, `(W)` is `App` at
exponent `A = C(H,D) = C`, so it conflicts with `Ex(C)`; hence `(W)` implies the departure
is excluded, i.e. `(W)` implies node R (Theorem 3.4). So `(W)` is node R's arithmetic
form, not a smaller step toward it.

**Why the route cannot supply it (read).** The record carries a fast phase
`X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`, and `tau` is **not
determined by the limit data** (J5, note 41: "there is no binary phase in `Z`"). So
`X(R)` has no `R^(-1/2)` power series with algebraic coefficients; `X(R)` is dense on
`Gamma`; and `(W)` is a Diophantine condition on `tau`. **Proposition 6.1 (proved,
`the_degree_one_count_threshold_is_below_the_chain_bound`).** The Borel-Cantelli count
for degree-1 approximants gives sparsity (finitely many `R`) exactly above exponent
`2H + 1 < 2H + 5 <= C`. So at the chain exponent, rational approximants occur for only
finitely many `R`, for almost every `tau`: **`(W)` at degree one is generically false**.
For `D >= 2 + 4/H` the count threshold `(D+1)H + 1` can exceed `2H+5` and the count does
not settle it, but the notes give no lower bound on `C(H,D)` beyond `C(H,1)`, so whether
the record falls in the window is undecided. **(W) is open** (named `sorry`,
`claim_W_is_the_only_remaining_arithmetic_statement`).

## 7. r7's soft-exclusion impossibility (residual r47)

**Proposition 7.1 (proved content, program Part F).** A countable set is null: cover
`c_n` by a ball of measure `eps/2^n`; the partial sum `sum_{n=1}^N eps/2^n =
eps(1 - 2^-N) < eps` for every `N` (checked to `N = 30`,
`the_geometric_cover_has_total_measure_eps`). Subsets and countable unions of null sets
are null, so the classes null / measure zero / Hausdorff dimension `<= d` / first category
are closed under countable change. The finite model `Z = empty`, `Q = {1,2,3}` shows the
shape (`insensitivity_is_the_finite_model_of_the_impossibility`).

**Theorem 7.2 (r7, by hand; the meta-step is not a chemlean claim).** Let `Q_data` be the
countable set of rational starts and `Z` the bad set of node R. If a proof of
`Z cap Q_data = empty` used about `Z` only that `Z` is null (or any class closed under
countable change), the same proof gives `Z' cap Q_data = empty` for `Z' = Z union
Q_data`. But `Z'` is null (7.1) and `Z' cap Q_data = Q_data`, which is **nonempty**. So no
such proof exists. Chemlean cannot quantify over proofs, so this stays a hand theorem
([r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) sections 2 and 4, proved
there); it is **not** a `sorry`, because its mathematical content is 7.1.

**Consequence.** No measure, dimension or category argument can close node R. The only
property distinguishing `Q_data` from a general countable set is its **arithmetic**
(heights, algebraic numbers) — exactly what `(W)` is a condition on. Residual r47.

## 8. Assembly into node R, and the H interface

**Assembly into R + M iff bounded diameter (J1, read).** With `u` the inner-pair Kepler
energy minus `E` at a turn: (i) if there is no final outward leg and `u >= u_min > 0` at
every turn, the turn radii have a finite upper bound, so the diameter is bounded (B); (ii)
conversely a diameter bound gives no final outward leg and a turn-radius bound. So node R
is one half of `R and M iff B`; the `M` half is the separate hard core c1/c2/c5
([CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c5-s2tail.md](CORE-c5-s2tail.md)), taken here as
the interface.

**What would close node R, in one place.**

1. **Non-circular (`e_inf > 0`) departures.** Note 132 gives `Ex(C)`, `C > 2H+5`; by
   Theorem 3.4 a closure needs an approximant at exponent `>= C`, i.e. **Claim (W)**.
2. **Circular (`e_inf = 0`) departures.** **Statement P** (section 5), with the
   equal-mass order from **sorry C**.
3. **The positive-speed escape and the return cases** belong to F2 and O, not to R.

**H interface (left to the separate H fleet).** H, as the task states it, supplies a
family of starts with a uniform diameter bound `D_max`; by the bounded-diameter
equivalence this gives `RETURN` on the family (an unbounded trip would exceed `D_max`) and
the common margin `u >= 104 B_min/(441 D_max)`. So **H is one sufficient route to node R
for the polar band**, and the outside-H content above (the arithmetic route) is separate.
H is neither used nor renamed here.

## 9. What is shown, what is not, and the three sorries

**Shown by hand and checked in chemlean** (the program prints 26 theorems):

* the per-start framing and the zero-speed case split (Part A);
* the corrected exponent dichotomy `App(A) ∧ Ex(C)` contradictory iff `A >= C`, the
  boundary `A = C`, and the route circularity (Theorem 3.1, 3.4);
* the grid gap and the slope-one bound (3.2, 3.3);
* the chain bound `2H+5 > H` and the box vacuity (4.1, 4.2);
* the octupole tail constant `9/128`, the sample coefficient `1/256`, the completed
  square and the sharp range `[32/9, 9]` (5);
* the backwards-Gronwall closure `M <= M/2 + b => M <= 2b` (5);
* the sub-threshold comparisons `5/2, 3 > 1/2 + delta` and `5/2 >= 1 + eps` (5.1, 5.2);
* the degree-one count threshold `2H+1 < 2H+5` (6.1);
* the countable-cover arithmetic and the finite model (7.1).

**Three named sorries** (`--sorries`, three):

1. `claim_W_is_the_only_remaining_arithmetic_statement` — Claim (W) (r46). Open.
2. `statement_P_the_sub_threshold_circular_first_leg` — Statement P (r45). Open.
3. `sorry_C_is_cut_to_N1_and_N2` — r6's sorry C (equal-mass circular order; r45). Open.

The 16 "assumptions" are the `given(...)` hypotheses of the analytic steps. No float run
is used; every number above is exact.

**Not shown, and not claimed:** that (W), P or P-eq holds or fails for the true orbit;
that the r6 `R^-5/2` order holds (it rests on r6's sorries A and B); that any rational
start is in the parabolic-elliptic set; any closure of node R or of the `M` half; any
upper bound on `C(H,D)`; that notes 132/178/182 are true (they are hand proofs, read at
the file level here). **Supersedes:** the v1 form of this leaf and, in the exponent
condition, the statement half of `b4-r-return-record-arithmetic` Theorem A (section 3);
it edits neither.

## 10. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b4-x-integration-r-node.chem.py        # All checks passed!
uv run ruff format --check three_bodies/leaves/b4-x-integration-r-node.chem.py  # already formatted
uv run chemlean three_bodies/leaves/b4-x-integration-r-node.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-r-node.chem.py
```

Recorded exactly: `uv run chemlean` prints `not finished (26 theorems; resting 3 on
sorry, 16 on assumptions)`, no error; `--sorries` lists exactly the three named above
(lines 306, 324, 340). `--sorries three_bodies/general_theorem.chem.py` was not run: no
file there changed (the final judge owns it). No node closes.
