# b4-x-integration-h-interface: the outside-H M1 interface, stated exactly

Group `x-integration`. Residual id **`x-integration-r10`** (the audit groups "the nine
assembly implications plus the H interface" as `r1-r10`; this leaf is the H interface, the
M1/subtree-H boundary). Serves node **M1** of [LEAF_B.md](../../LEAF_B.md), outside subtree H.
Kind: interface / reduction. Program:
[b4-x-integration-h-interface.totum.py](b4-x-integration-h-interface.totum.py)
(runs; 19 theorems, `--sorries` lists 6 resting on sorry that the assembly waits for).

**Status: proved-conditional. `strict_closed = false`.** This file states the interface
exactly, checks its logic and arithmetic, resolves the read status of one of the two GMPS
inputs (U), and establishes a precise obstruction for the other (LS). It proves no dynamics
and closes no node. The H subtree is left to the H fleet, with no silent import.

## 0. What the lemma asks, and what this file is

The lemma asks: *state, exactly and with its own hypotheses, the outside-H M1 interface.* The
interface is the per-start trichotomy of [c2-m1-c4](c2-m1-c4-rescope-node-m1.md) Theorem 1
(itself adopted as the replacement row for M1 in `LEAF_B.md`):

> Under M1-hyp (Section 2), **exactly one** of (i) bounded diameter with a compact
> forward-invariant `J` and a common margin, (ii) fixed-pair OS+ (= node O), (iii) `S -> inf`
> (= nodes R and P) holds.

The file does four things. (1) It states M1-hyp and the trichotomy exactly (Sections 2, 3),
with the corrections c2-m1-c4 found. (2) It **resolves U**: GMPS was downloaded and read, so
U is a published GMPS estimate plus one named coverage join, not an unread input (Section 4a).
(3) It **obstructs LS**: the quantitative large-symbol rate is absent from the paper, and
Section 4b gives an exact witness that the paper's strip data cannot yield it. (4) It states
the exact H dependency and leaves it to the H fleet (Section 5), with a structural check that
no H node is used as a proof.

This is the difference from the first pass of this leaf, which marked **both** U and LS as
"unread GMPS inputs". That was stale: a sibling leaf
[b4-x-integration-source-gmps](b4-x-integration-source-gmps.md) performed the read, and this
leaf now performs its own read of the same PDF and records the corrected status. The interface
still rests on U and LS as named inputs; only their provenance changes.

It is the sibling of [b4-x-integration-uniform-margin](b4-x-integration-uniform-margin.md),
[b4-x-integration-m1-outside-h](b4-x-integration-m1-outside-h.md),
[b4-x-integration-assemble-m](b4-x-integration-assemble-m.md) and
[b4-x-integration-gmps-sources](b4-x-integration-gmps-sources.md). This leaf is the dedicated
**interface statement**: it does not add new dynamics, it fixes the exact hypotheses and the
exact open inputs so the separate leaves compose.

## 1. Sources, and whether read

| Source | Status |
| --- | --- |
| GMPS = A. Guardia, P. Martin, A. Paradela, T. M. Seara, arXiv:2207.14351 (v1 PDF, downloaded locally) | **READ for this leaf.** Read directly: section 5.1 (McGehee coordinates, the normal form `L = L0 + (x^2-y^2)/(2 nu) + O2`, eq. (11) `rho~ = L^2 (1 - e cos E)`); Theorem 4.3 and its exit estimates (36) `|Y*| <= Theta^-3, |Lambda*| <= C Theta^-6, |alpha*| <= Theta^-3, |beta*| <= C Theta^-3 ln Theta`; Theorem 5.4 (the local leg, constants uniform in the point); the end of section 6.2 (the qualitative large-symbol sentence, quoted in Section 4b); Proposition 6.4 and section 12.2 (the strips `H_n -> {p = 0}`, rate-free, `sup_n Lip = O(kappa~) + O(delta)`). Read as **statements**: Theorem 5.2, Prop 6.5, Theorems 1.3, 1.4. **Not read**: sections 7-9, the proofs in 10-11, Appendix C. |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) (Theorem 1, Sections 2, 5, 6) | **read in full.** The trichotomy, the corrections to the posed text, the replacement row. |
| [CORE-c2-m1.md](CORE-c2-m1.md) (Sections 1 to 4, 6) | **read in full.** The core verdict: M1 is per-start; the unequal-pair counterexample is conditional on U and LS; the equal-pair branch is a second-order splitting. Its Section 6 names `c2-m1-a6` as the read task for U and LS. |
| [b4-x-integration-source-gmps.md](b4-x-integration-source-gmps.md) | **read in full.** The sibling that read GMPS for U and LS; this leaf confirms its U and LS conclusions from the PDF. |
| [c2-m1-a2-gmps-dictionary.md](c2-m1-a2-gmps-dictionary.md) (status, Section 1, the U/LS/SEC joins) | **read.** The dictionary; U, LS, SEC as its named sorries. |
| [c2-m1-b4-audit-where-gmps-use-n3.md](c2-m1-b4-audit-where-gmps-use-n3.md) (Sections 0, 1, 7.5, 7.6, 9) | **read.** The equal-pair second-order splitting H6b and the ring modulation H6c. |
| [c2-m1-a1-margin-iff-bounded-apocentres.md](c2-m1-a1-margin-iff-bounded-apocentres.md) (Lemma (i), the sandwich) | **read.** The turn sandwich `275/686 B/R <= u <= 345/343 B/R`. |
| [r2-g4-ledger-K3-margin-from-diameter-bound.md](r2-g4-ledger-K3-margin-from-diameter-bound.md) (F1 to F5, the safe-prefix reading) | **read.** `u <= B_k/(R-r)` (F5), `r <= P/e` (F3), the safe-prefix reading of H. |
| [r2-g9-t3-chazy-partition.md](r2-g9-t3-chazy-partition.md) (Section 1, 2) | **read.** B / O / P are the three cases of limsup and liminf of the size; proved by hand, Chazy not used. |
| [t1-hypothesis-ledger.md](t1-hypothesis-ledger.md) (Section 1, 2 Lemma U, 6) | **read.** NOHIT is the floor (DOM under the promise reading); clearance C is the total-reading obligation. |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | **read.** |
| `three_bodies/general_theorem.totum.py` (lines 300 to 347), `fact_what_is_left.totum.py` | **read** (the parent `what_is_left_is_open` and the one-of-three-kinds theorem). |
| Chazy 1922, Herman 1998, Liouville, Baire, ODE continuation | **quoted, not read.** Named only where load-bearing (as a leaf's own `sorry`). |

No float run is used as proof. Every number in the program is an exact fraction.

## 2. The data and the hypotheses M1-hyp, stated exactly

**Data.** Three masses `m1, m2, m3 > 0`, gravity `G > 0`, hit distance `d > 0`, and an exact
start `x0` (positions and velocities, exact rationals). `E = E(x0) < 0`. Write `S(t)` for the
largest of the three pairwise distances, and `B, O, P` for the Chazy classes of `S`:
`B` is `limsup_t S < inf`; `O` is `limsup_t S = inf` and `liminf_t S < inf`; `P` is
`liminf_t S = inf` (so `S -> inf`). `S1 = max(8 rho, 2C/K)` is the size of
`fact_what_is_left`. A **turn** beyond `S1` is a time with `R' = 0`, `R'' <= 0`, `R >= S1`,
where `R` is the distance of the far body from the centre of the nearest pair `{i, j}`; the
**margin** is `u = E_pair - E`, with `E_pair` the Kepler energy of the pair `{i, j}`.

**M1-hyp.** The interface's own hypotheses, exactly:

1. masses, `G`, `d` and `x0` as above, with `E < 0`;
2. **NOHIT(d):** every one of the three gaps is at least `d` at every `t >= 0`;
3. **no positive-speed escape** (the promise of F2: no body leaves a bound pair with a
   positive limit speed);
4. **same inner pair:** the nearest pair is the same `{i, j}` at every turn `n >= n0` beyond
   `S1`;
5. the start is **outside the polar band** `Z_delta` (this is the "outside H" reading).

Two corrections c2-m1-c4 found and this file keeps. **(C1)** The set `J` in (i) carries **no
pair clause**: whether every orbit in the closure of the forward orbit keeps the same pair at
its turns is not shown, and nothing needs it. **(C2)** `Z_delta` is **not used** by the
trichotomy; hypothesis 5 only changes the reading (outside the band there is no *open*
certificate of (i); inside the band the polar leaves H may differ). Both are recorded, not
silently dropped.

## 3. Theorem (the interface): the trichotomy and the routing

**Theorem (stated; the trichotomy logic is machine-checked).** Under M1-hyp, exactly one of
(i), (ii), (iii) holds:

* **(i) bounded diameter.** There is a compact set `J`, with `x0` in `J`, forward invariant
  under the flow, with all gaps at least `d` on `J`, and a number `u_* > 0` such that every
  orbit in `J` has `u >= u_*` at every turn. **(i) is B**, and conversely **B is (i)** under
  NOHIT: the two are one statement (Section 3.2).
* **(ii) fixed-pair OS+.** `limsup_t S = inf` and `liminf_t S < inf`. **This is node O**
  (O1 to O3).
* **(iii) `S -> inf`.** **This is node R** (exclude a last outward leg) and, to recognise it,
  **node P** (P1 to P3).

**3.1 The three cases are exactly the case split of `(limsup S, liminf S)`.** With
`ls = limsup_t S` and `li = liminf_t S`, one has `li <= ls`, so the four truth patterns of
`(ls finite?, li finite?)` cut to exactly three: `(finite, finite) = B = (i)`,
`(infinite, finite) = O = (ii)`, `(infinite, infinite) = P = (iii)`; `(finite, infinite)` is
impossible. No dynamics enters. This is the partition of
[r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) Section 2 (J-chazy). Program:
`the_trichotomy_on_limsup_and_liminf_is_exactly_three_cases`,
`the_three_cases_are_the_branches_i_ii_iii`.

**3.2 (i) and B are one statement, H-free.** At a far turn the sandwich gives
`c B_k <= u R` with `c = 275/686` (J-sand), and K3 F5 gives `u <= B_k/(R - r)` with
`r <= P/e` (`e = -E`, `P = m1m2 + m1m3 + m2m3`). So:

* a diameter bound `D` (i.e. `R <= D`) gives `u >= c B_min / D` at **every** far turn, one
  constant, no sum (direction A);
* a common margin `u >= u_* > 0` gives `R <= P/e + B_max/u_*` at every far turn (direction B).

The two directions use the **same** pair of numbers, so `(i)` (compact `J` with a common
margin) and `B` (bounded diameter) are one statement. **H is not used** in either direction:
the margin is read off `D`, never summed. Program:
`a_bounded_diameter_gives_the_common_turn_margin`,
`a_common_turn_margin_gives_the_diameter_bound`,
`the_margin_and_the_bounded_diameter_are_one_statement`. The step from "a diameter bound on
`J`" to "one `u_*` at **every** turn" (not only the far ones) is the hand join J-margin
(Section 4d, named `sorry`). What is **not** shown: that `D` is finite for a given start. That
is branch (i) itself, i.e. node M0/R, and is open.

## 4. The positive branch: U (read), LS (obstructed), the equal pair, the margin join

Branch (i) is certified only **per start and non-open** (c2-m1-c4 Theorem 2c: an open
(i)-certificate forces an open set of non-wandering points; Theorem 3: near the GMPS set
`cl(X)` no open certificate exists at all). U and LS are not a certificate of (i) for a
general start — they are the inputs for (a) the bar on open certificates near `cl(X)` and
(b) exhibiting a fixed-pair OS+ orbit (node O) in the unequal regime. This file states each
input exactly.

**(a) U (uniform pair size and gap floor) — now READ from GMPS.** There are `0 < c1 <= c2` and
a threshold `Theta_U` such that for **every** orbit of the GMPS set `X` and **every** real
`t`: `c1 L0^2 <= |q(t)| <= c2 L0^2` and `|Q(t)| >= 2 |q(t)|`, with constants depending only on
the masses, `L0`, `nu` and the section data, never on `t` and never on the symbol.

*Read (this leaf).* GMPS Theorem 4.3's exit estimates (36) are uniform in the phase `gamma`
(hence in the symbol); Theorem 5.4's local-leg constants are uniform in the point; section
5.1 gives the normal form `L = L0 + O(rho^2)` and (11) `rho~ = L^2 (1 - e cos E)`. The pair
annulus: `L in [L0/2, 3L0/2]`, eccentricity `e <= 1/2`, `cos E in [-1, 1]` give
`(1/8) L0^2 <= |q| <= (27/8) L0^2` (the exact tight upper constant is `27/8`; the earlier `4`
is valid but loose). The far ratio: with `G0 = Theta - 3` and the threshold
`G0^2 mu1 m0 m1 >= 4 kappa P_tilde`, the far body obeys `|Q| >= 2 |q|`. Program:
`the_pair_size_has_a_uniform_upper_bound`, `the_pair_size_has_a_uniform_lower_bound`,
`the_far_body_is_at_least_twice_as_far`.

*The one remaining join.* The paper controls the global legs and the local legs **separately**;
it never writes the single statement "for every orbit of `X` and every `t`, the orbit lies in
one of the two charts". Turning the two legs into U needs: the flow orbit of a point of `X` is
covered at every time by one chart, and `X` is invariant (Theorem 1.4/6.3). This is continuity
on a compact stretch, `delta` small. Named `sorry` `U_orbit_coverage_by_local_and_global_charts`.
So **U is proved-conditional on one join** — it is not an unread input.

**(b) LS (large symbol => far excursion) — a genuine gap, not a reading.** LS is: there are
increasing functions `r_-, r_+ : N -> (0, inf)` with `r_-(n) -> inf`, such that the apocentre
on the `n`-th return of an orbit of `X` with symbol sequence `omega` lies in
`[r_-(omega_n), r_+(omega_n)]`.

*What the paper says (read).* The only assertion about large symbols is the qualitative
sentence at the end of section 6.2, labelled "by construction": a bounded symbol sequence
gives a bounded orbit, an unbounded one gives `OS`. It has no proof written out, no rate, and
no apocentre functional. Proposition 6.4 / section 12.2 give the strips
`H_n -> {p = 0}` (Hausdorff), `h^±_{1,n} -> 0` uniformly, with `sup_n Lip h^±_{2,n} = O(kappa~)
+ O(delta)`, uniform in `n`: a **rate-free** limit and a uniform Lipschitz constant.

*The precise obstruction (exact arithmetic, new in this file).* The paper's datum on each
strip is a **spread**: the apocentre of every point of `H_n` differs from a base value by at
most `s_n`, with `sup_n s_n` finite. A spread is an upper bound on differences, never a lower
bound on the apocentre. Witness: set the base apocentre `A_n_base = 0` for every `n` and
`s_n <= 1`. Then every apocentre obeys `-1 <= A_n <= 1`, so `sup_n A_n <= 1 < inf`: the
paper's data is consistent with **bounded** apocentres. In this witness LS fails (it needs
`A_n >= r_-(n) -> inf`). Program:
`a_uniform_strip_width_does_not_make_the_apocentre_diverge`. So the step from a shrinking strip
width to a diverging apocentre needs a lower bound — a rate, an apocentre functional — that the
paper never states. LS stays a named `sorry`. The composition step of LS is checked
separately: if the apocentre lies in `[r_-(n), r_+(n)]` and `r_-(n) > S1`, then a large symbol
gives an excursion beyond `S1` (`a_large_symbol_puts_the_apocentre_beyond_any_fixed_size`).

**(c) The equal-inner-pair branch.** GMPS need `m0 != m1` (the leading correction `N3`
vanishes at equal masses), so U and LS give **nothing** when the inner pair is equal. There
the one new piece is a **second-order splitting estimate** (H6b: the linear-in-`z` first
harmonic known to `o(Theta^(-3/2)) e^(-a)` and the power-law linear part to `o(Theta^-6)`)
and the **ring modulation** H6c. Both are **new mathematics**, not a citation. Program:
`equal_mass_second_order_splitting_H6b`, `equal_mass_ring_modulation_H6c`. Sources:
[c2-m1-b4](c2-m1-b4-audit-where-gmps-use-n3.md) Sections 7.6, 7.5, 9.

**(d) The J-margin join.** Under NOHIT(d) and `E < 0`, a diameter bound on a compact
forward-invariant `J` gives one `u_* > 0` at every turn. For far turns it is the turn
sandwich (K6 Corollary E, c2-m1-a1); for the other turns it is the K3 direction. K3 needs
`H` and `RETURN`, and its safe-prefix hypothesis on a compact `J` is not re-checked here.
Program: `the_bounded_diameter_gives_the_common_margin`.

## 5. The H dependency: the exact interface, left to the H fleet

Inside the polar band the branch is **node H**, owned by the separate H fleet. The exact
outside-H use of H is a **single** input:

> **H interface.** If H holds it gives one number `D_max` with `diameter <= D_max` at every
> time of every safe prefix (r2-g4-ledger-K3, join 1). Feeding `D_max` into direction A gives
> `u_* = c B_min / D_max > 0`, `c = 275/686`, one number for every turn.

Program: `the_H_interface_feeds_a_positive_margin`,
`H_supplies_a_diameter_bound_on_every_safe_prefix` (the named input).

**No silent import.** The H subtree is the twelve nodes `{H, H1, ..., H7, H771, H772, H773,
H774}`. The program's only H input is the single interface name above, and
`the_H_nodes_are_named_but_not_used` checks structurally that the H node set has twelve
entries and is disjoint from the used H input set. No H node (H1 to H7, H771 to H774) is
invoked as a proof. This leaf therefore leaves the H dependency exactly as the H fleet left
it, and restates it; it does not assume H, and it does not prove it.

## 6. Corrections carried

- **(C1)** the pair clause is dropped from `J`; **(C2)** `Z_delta` is not used by the
  trichotomy (both from c2-m1-c4).
- **(C3)** the sandwich lower constant is `275/686`, the corrected value (K6's `2325/4802` is
  not needed for positivity; c2-m1-a1).
- **(C4)** the floor row is DOM under the promise reading (t1-hypothesis-ledger Lemma U:
  NOHIT(d) *is* the floor); the **total** reading adds the clearance obligation **C** (accept
  implies NOHIT), which is a separate T1 obligation and is **not** part of this interface.
- **(C5, new)** U is **read**, not quoted: GMPS Theorem 4.3 + Theorem 5.4 + section 5.1 give
  the uniform estimate up to one coverage join. The first pass of this leaf said "unread";
  that is corrected.
- **(C6, new)** U's exact tight upper constant is `27/8`, not `4` (checked); `4` remains valid
  but loose.

## 7. Joins made by reading (no program checks them)

* **J-chazy.** `S` is the largest gap; `B / O / P` are the three cases of its limsup and
  liminf (r2-g9-t3-chazy-partition Section 2). The program checks the case split; that these
  are the limits of the size function is the read.
* **J-sand.** At a far turn `c B_k <= u R` with `c = 275/686` (c2-m1-a1; K3).
* **J-hyp.** The turn hypotheses `R >= 8 r` and `R >= 2 h^2/(GM)` (fact_what_is_left).
* **J-cont.** Painleve continuation and flow continuity on the collision-free compact `J`
  (c2-m1-c4 joins J-cont, J-top): used to say (i) implies `S` is bounded.
* **J-margin.** The step from a diameter bound to one `u_*` (named `sorry`, Section 4d).
* **J-NOHIT.** NOHIT(d) means every gap `>= d` at every `t >= 0` (t1-hypothesis-ledger
  Lemma U).
* **J-U.** The GMPS uniform-control extraction (Theorem 4.3, Theorem 5.4, section 5.1; read)
  plus the coverage join (named `sorry`).
* **J-LS.** The GMPS large-symbol extraction: the paper's datum is a spread, and the jump to a
  divergence is the named `sorry` (Section 4b).

## 8. What the program checks, exactly

Exact rational algebra, no vectors, no flow, no float. Every analytic or dynamical input is a
`given` hypothesis or a named `sorry`.

* `the_trichotomy_on_limsup_and_liminf_is_exactly_three_cases`,
  `the_three_cases_are_the_branches_i_ii_iii` — the logic: four patterns cut to three,
  disjoint, in the order `B, O, P`.
* `a_bounded_diameter_gives_the_common_turn_margin` — direction A (`u R >= c B_min`,
  `R <= D`, `D > 0` => `u >= c B_min/D`).
* `a_common_turn_margin_gives_the_diameter_bound` — direction B
  (`u <= B_k/(R - r)`, `u >= u_*`, `r <= P/e` => `R <= P/e + B_max/u_*`).
* `the_margin_and_the_bounded_diameter_are_one_statement` — A and B at the same turn give the
  same two constants.
* `the_pair_size_has_a_uniform_upper_bound`, `the_pair_size_has_a_uniform_lower_bound` — the
  annulus `(1/8) L0^2 <= |q| <= (27/8) L0^2` (U, first half).
* `the_far_body_is_at_least_twice_as_far` — `|Q| >= 2 |q|` (U, second half).
* `a_large_symbol_puts_the_apocentre_beyond_any_fixed_size` — LS's composition step.
* `a_uniform_strip_width_does_not_make_the_apocentre_diverge` — the LS obstruction witness:
  base `0`, half-width `<= 1` => `-1 <= A_n <= 1`, so the paper's spread datum is consistent
  with bounded apocentres.
* `the_H_interface_feeds_a_positive_margin` — `u_* = c B_min/D_max > 0`.
* `the_H_nodes_are_named_but_not_used` — the H exclusion, structural.

Named `sorry`s (`--sorries` lists these six; the assembled theorem waits for them):
`U_orbit_coverage_by_local_and_global_charts`, `LS_large_symbol_means_a_far_excursion`,
`the_bounded_diameter_gives_the_common_margin`, `equal_mass_second_order_splitting_H6b`,
`equal_mass_ring_modulation_H6c`, `H_supplies_a_diameter_bound_on_every_safe_prefix`.

## 9. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-x-integration-h-interface.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-h-interface.totum.py
uv run ruff check three_bodies/leaves/b4-x-integration-h-interface.totum.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-h-interface.totum.py
```

Exact results. `totum` prints the `@main` line
`outside-H M1 interface: trichotomy i/ii/iii; U read, LS absent; H left open` and ends
`not finished (19 theorems; resting 7 on sorry, 10 on assumptions)`. `--sorries` lists the
six of Section 8. `ruff check` — `All checks passed!`. `ruff format --check` — `1 file
already formatted`. `--sorries` on `general_theorem.totum.py` was **not** run (this file
touches no other program, so its sorry list is unchanged: the sole direct `sorry` is
`what_is_left_is_open`).

## 10. What is shown, what is not

**Shown (machine-checked).** The trichotomy logic; the H-free numeric core (margin <-> bounded
diameter); U's arithmetic content (the annulus `[1/8, 27/8] L0^2` and the far ratio); LS's
composition step and the witness that a uniform strip width alone does not yield LS; the H
interface arithmetic; the structural H exclusion. All the exact arithmetic.

**Named open inputs (not shown).** U's coverage join (U is otherwise read from GMPS); LS
(absent from GMPS — the precise obstruction); the J-margin join; the equal-pair H6b and H6c
(new mathematics); the H interface (left to the H fleet). None is assumed proved.

**Not decided.** Any exact rational start's branch. No node is closed; the parent
`what_is_left_is_open` is untouched. This is a **reduction** in the sense of Section 7 of
CONTINUE.md: it fixes the interface exactly and names every open input, so the separate
leaves compose on identical predicates and constants, but it does not close M1 or any node.

## 11. What still blocks the parent (M1 outside H)

1. **LS** for unequal inner masses: the quantitative large-symbol rate is not in GMPS
   (Section 4b). This is the obstruction this leaf newly pins.
2. **H6b and H6c** for equal inner masses (new mathematics).
3. **The J-margin join** (K3/K6 on a compact `J`), and U's single coverage join.
4. **Node H** (the polar band), owned by the H fleet; this leaf states only the interface.
5. **A rational start in M1**, in either direction (no leaf supplies one).

This leaf adds the interface row: node M1 outside H is the per-start trichotomy (i)/(ii)/(iii),
with (i) certified only per-start and non-open, obstructed at 1 (unequal), 2 (equal) or 4
(band), and (ii)/(iii) handed to nodes O and R/P. It is the M1 half of the cross-node assembly
(`x-integration-r10`) and is consumed by
[b4-x-integration-assemble-m](b4-x-integration-assemble-m.md) and
[b4-x-integration-uniform-margin](b4-x-integration-uniform-margin.md).
