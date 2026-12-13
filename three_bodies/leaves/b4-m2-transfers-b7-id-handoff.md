# b4-m2-transfers-b7-id-handoff

Group `m2-transfers`. Residual IDs covered: **m2-transfers-r34** (`ID`, the pair at the next
outward launch) and **m2-transfers-r36** (`A5'`, the compact-passage interface S2 owes M1). Serves
node M2 of [LEAF_B.md](../../LEAF_B.md), the handoff of
[r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md)
and the interface of
[r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md). Program:
[b4-m2-transfers-b7-id-handoff.chem.py](b4-m2-transfers-b7-id-handoff.chem.py)
(`uv run chemlean`: 34 theorems; resting 9 on `sorry`, 13 on assumptions; no false line;
`--sorries` lists exactly the nine named in section 9).

**Status: stuck, with a precise obstruction. `strict_closed = false`.** This is not a new
reduction; it is the *precise location* of the one step the earlier version left, plus two exact
partial results that do close. The lemma asks to prove `ID` (the pair at the next launch is the
conclusion of S2) and to state `A5'`. The obstruction:

> `ID` is the statement `N(x) = route(C(x))`, where `x` is the inbound crossing state, `C(x)` is
> the state at the next outward crossing, and `N(x)` is the pair nearest there. So deciding `ID`
> needs the compact passage `C(x)` (`N(x)` is a value of it). `C` is node S2, which is open
> ([CORE-c5-s2tail](CORE-c5-s2tail.md)). The negative direction — that no data at the inbound
> crossing decides `N(x)` — is **not** proved here: the earlier version claimed it by a label
> model, which is not the true flow, and that overclaim is withdrawn (section 3).

Two things are proved that the earlier version did not have (section 5):

* **Isosceles concavity.** In the equal-mass mirror plane the outer Jacobi distance obeys
  `R'' = -(2m+mu) R / rho^3 < 0` wherever `R > 0`: there is no centrifugal term, since the outer
  pair has zero spin. So `R` is concave on each arc between its zeros, and the launch pair is
  nearest exactly when `3 r^2 < 4 R^2`.
* **The router's undecided set misses every rational isosceles state.** The undecided set is
  `3 r^2 = 4 R^2`, i.e. `2 R / r = sqrt 3`; on a rational isosceles state `R` and `r` are both
  rational, and no positive rational squares to 3 (descent). This closes L4 section 9 item 3
  *within the isosceles family*: a rational isosceles start never re-enters in the launch-pair
  tie. It does not close the general question.

## 1. Joins made by reading, and sources

No program checks these. Each is a hand proof or a quoted hypothesis.

| Join | What it is | Status |
| --- | --- | --- |
| **J-route** | The interval square bounds and the three-way `route` are read from `r2-g4-ledger-L4` sections 2 and 3 and restated at a crossing. The scalar core is proved here. | read |
| **J-rev** | On the true flow a reversing involution `rho` (`rho Phi_t rho = Phi_{-t}`, `rho^2 = id`, `rho(S) = S`, `rho` swaps the two halves of `Sigma`) gives `rho C rho = C^{-1}`. The matrix model is checked; the flow derivation and the typing are hand. | hand |
| **J-poincare** | Poincare-map regularity: transversality makes the return time analytic (IFT), so `C` is continuous; a transversal section meets each half-orbit at most once, so `C` is injective. | hand, standard |
| **J-iso** | In the equal-mass mirror plane the outer Jacobi vector is `Y = (0, y_c - y_a)`, so it is vertical and has zero spin; the radial equation is `R'' = -(2m+mu) R / rho^3` with no centrifugal term. Read from `r2-g4-ledger-L4` section 5; the concavity is re-derived here. | read, re-derived |
| **J-criterion** | The router's undecided set for the launch pair is `{r_L = min other gap}`; in the isosceles plane that is `{r = rho}`, i.e. `{3 r^2 = 4 R^2}` by J-iso. | read (L4 s3), re-derived |
| **J-descent** | No positive rational has square 3 (descent). | hand, standard |
| **J-TOP2** | Lemma NS uses two recalled theorems, **not read**: (i) a closed set of covering dimension `<= n-2` does not separate a connected `n`-manifold (Hurewicz-Wallman); (ii) the KAM conjugacy is a homeomorphism of `T^2 x A` (Poschel). | recalled, unread |
| **J-PI** | `pi < 22/7` (Archimedes), recalled; used only for `2 pi < 7`. | recalled |
| **J-spatial** | The spatial slow space is 4D even at fixed `L`, so Lemma NS applies already with A6. Read in the assembly leaf, section 7. | read |
| **J-gate** | The note-107 gate `K > max((A+B)^3,(A/2+B)^2(4A+B))`, `K = 2 W M L^2`, is a state function; the width enters only through routing. Note 107 is read: its band gate is `K > F_h(t)` and `K > F_h(1+h)` with `F_h(y) = (A/y+B)^2(A y^2+B h^2)`; at `h = 1` the endpoint form is `max(F_1(1), F_1(2))`. The reduction to the `max(...)` test is re-proved with no `sorry` in `b4-m2-transfers-gate-from-first-principles`, sections 1-3. | read (note 107 and the leaves) |
| **J-Hjump** | The exit section must be transversal at every crossing used, and `[S1,2S1]` must not be covered by the jump intervals of a labelled `R`. Open. | read (`s2-transversal-exit-section`) |
| **J-Bin** | `B_in` is the inbound box of `b4-m2-transfers-dwell-and-reentry-interface` B.6: `R = S`, `R' < 0`, `|I-I_0| <= DI`, `|A-A_0| <= De`, `h <= H_B`, pair slack `> 4(1-c)a_0 S`, transversality `R' <= -1/100`. The inbound crossing is **not** a launch. | read |

Sources, with read status:

| Source | Status |
| --- | --- |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` (+ `.chem.py`) | **read in full**; program rerun, passes |
| `r2-g2-m1-assembly-with-s2-interface.md` | **read in full** (A5' and A6; section 2.1, 2.2, 3, 9) |
| `b4-s2-tail-next-launch-id.md`, `b4-m2-transfers-next-launch-and-a5-prime.md` | **read in full**; the pair-identity split, the router |
| `b4-m2-transfers-b5-spin-floor.md`, `...-b1-carry-iff-diameter.md`, `...-b9-switch-carry.md` | **read** (heads and the named open interfaces) |
| `b4-m2-transfers-dwell-and-reentry-interface.md` | **read** (`B_in`, part B.6) |
| `CORE-c5-s2tail.md` | **read in full** |
| `LEAF_B.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `CONTINUE.md`, chemlean `language.md` | **read** |
| note 107 | **read in full**; its band gate is the source of J-gate |
| `b4-m2-transfers-gate-from-first-principles.md` | **read** (sections 1-3): re-proves the note-107 gate, no `sorry` |
| Hurewicz-Wallman, Poschel | **quoted through the leaves, not read.** Only J-TOP2 names them |

No outside paper is used. No float is used in any claim; every number in the program is exact (an
`int` or a `Fraction`). The exact re-entry tie of the rational start is the `reaches` theorem of the L4
program; it was rerun, not copied.

## 2. The lemma, exactly

`G = 1`, exact rational masses, energy `E = -W < 0`, hit distance `d`, and the finite section
`S = max(S1, 6 b0, 2 b0/delta)` of `...-section-and-kink-repair`. Let `B_in` be the inbound box
(J-Bin), an inward crossing of `R = S` after a launch of pair `L`. The **next launch** is the next
*outward* crossing of `R = S` after `B_in`. Between them lies the compact phase.

**(ID).** From `B_in` and the compact passage, decide the nearest pair at the next outward
crossing, including the case where two gaps are equal. `ID` is the statement the named step
`next_launch_pair_is_the_s2_conclusion` stands for.

**(A5').** State the compact passage `C` (inbound crossing to next outward crossing) as the
interface S2 must supply M1: (i) existence on the admissible set; (ii) injectivity and continuity;
(iii) reversibility `rho C rho = C^{-1}`; (iv) carry of the exact integral `L~`. Together with A6
(the exact integral), A4 (one autonomous invariant graph pair), and Lemma NS (the only route that
could avoid A6).

## 3. `ID` made exact, and the obstruction

Let `x` be the exact state at the inbound crossing and `C(x)` the state at the next outward
crossing, if it exists. The pair nearest there, `N(x)`, is `route_pair(C(x))`: the router of
section 4 applied to `C(x)`. So

> **Deciding `ID` needs the compact passage value `C(x)`: `N(x)` is a value of it.**

One direction is all that is used. If `C(x)` is supplied and the router is decided there, then
`N(x)` is decided; if `C(x)` is supplied at a tie, the router returns the candidates (section 4).
So deciding `ID` reduces to supplying `C(x)`: `N(x)` is a value of `C(x)`, and this leaf has no
rule that reads `N(x)` off the inbound box alone. This is a one-way reduction, not an
equivalence — knowing `N(x)` does not by
itself supply the whole state `C(x)` — and it names the missing object: the compact passage `C(x)`,
node S2.

**The earlier version's witness does not prove this.** Its reduction witness was a *label model*:
two abstract involutions of the three-pair set, from one inbound answer, giving two next-launch
pairs. The model is kept here (`the_model_shows_the_pair_is_not_a_function_of_the_inbound_answer`,
`both_model_passages_are_involutions_and_keep_the_pair_set`) but is labelled a model, not a proof.
A label model can never establish the true-flow non-locality, which would need two *genuine orbits*
in one inbound box with different next-launch pairs. None is exhibited here. So the negative
direction — "no data at `B_in` decides `N(x)`" — is **not** proved; it is exactly as open as "does
the compact passage's pair identity vary on `B_in`", which is the S2 passage itself.

**What would settle the negative direction.** An exact, rational, true-flow pair switch inside one
compact passage: two admissible inbound states in one box, differing only inside `B_in`, whose
next outward crossings are nearest to different pairs. The L4 exact start shows a pair switch
across the *complementary* passage `P` (an outward launch of `{a,b}` whose next, inward crossing
has the far pair nearest — L4 section 6, rerun). By reversibility `C` satisfies the same relation
`rho C rho = C^{-1}` as `P`, but a switch across `P` on one orbit does **not** yield a switch across
`C` on the same orbit; that gap is the obstruction, and it is not closed here.

**The four outcomes** (section 4, `the_four_next_launch_outcomes_are_exhaustive`): strict minimum;
tie among the candidates; tie involving the launch pair; no next launch. `ID` is decided in the
first, gives candidates in the second, is the bare S2 tail in the fourth, and is the router's
undecided case in the third. In the third, `N(x)` still exists; only a finite box test fails.

## 4. The decision at a crossing (proved)

A state is three coordinate boxes. For a pair `p`, the squared gap `r_p^2` lies in a rational
interval `[L_p, U_p]`, computed exactly with no square root: difference, then the three sign cases
of the square, then a sum. `decide` returns the unique nearest pair with a rational squared margin,
or `undecided`. `route(L)` returns `M1` (the launch pair certified strictly nearest), `M2` (some
other pair certified strictly below it, with candidates), or `undecided`.

* **Soundness** (`a_certified_squared_slack_gives_a_gap_order`, `the_router_is_sound_when_it_returns_m1`,
  `the_router_is_sound_when_it_returns_m2`). For every box that contains the true state, an `M1`
  answer makes the launch pair strictly nearest, and an `M2` answer puts some other pair strictly
  below it.
* **A tie is never certified** (`a_tie_of_the_two_smallest_gaps_is_never_certified`); the program
  in addition checks widths `2^-1` to `2^-59` on the exact tie state.
* **The three routing cases are exhaustive and exclusive**
  (`the_three_routing_cases_are_exhaustive_and_exclusive`): exactly one of `lo > r_L`, `lo < r_L`,
  `lo == r_L` holds, so `route(L)` is undecided **iff** `r_L` ties the smallest other gap.
* **The four next-launch outcomes are exhaustive** (`the_four_next_launch_outcomes_are_exhaustive`).

The two `route` outputs on the exact tie state: `a_tie_between_the_candidates_is_routed_to_m2_with_the_candidates`
(the lemma's tie case: `decide` undecided for every width, `route` gives `M2` with candidates
`01`,`02`) and `a_tie_involving_the_launch_pair_is_where_the_router_is_undecided` (the other tie:
`route(L)` is undecided). The gate (J-gate) is a state function of the masses, `W = -E` and `L^2`;
its width does not enter, so it must not be treated as a function of the box width.

## 5. The isosceles plane (new)

Equal masses `m_a = m_b = m`, third mass `mu`, mirror `x -> -x`:
`a = (-x, y_a)`, `b = (x, y_a)`, `c = (0, y_c)`. Then `r = 2x`, and the outer Jacobi vector is
`Y = c - CM_ab = (0, y_c - y_a)`, so `R = |y_c - y_a|` and the outer pair has zero spin (J-iso).

**Concavity (`the_isosceles_outer_distance_is_strictly_concave_wherever_it_is_positive`).** The
radial equation, cleared of denominators, is `R'' rho^3 = -(2m + mu) R` with `rho > 0`; hence
`R'' < 0` wherever `R > 0`. So `R` is concave on each arc of `{R > 0}`: on such an arc it meets a
level at most twice, and after an inward crossing it keeps falling until `R = 0` (`|Y| = 0`). At
`R = 0` the function `R = |Y|` has a corner, so a reflected orbit may re-launch. (This fixes a
temptation: `R` is not globally concave, because of the corner at `|Y| = 0`.)

**The pair criterion** (`the_pair_criterion_identity_is_four_times_the_gap_between_the_far_and_inner_squares`,
`the_pair_criterion_gives_the_order_below`, `the_pair_criterion_gives_the_order_above_or_tie`).
`rho^2 = R^2 + r^2/4`, hence `4(rho^2 - r^2) = 4 R^2 - 3 r^2`. So the launch pair `{a,b}` is
nearer than a far pair exactly when `3 r^2 < 4 R^2`; it ties a far pair when `3 r^2 = 4 R^2`. The
launch pair of an isosceles orbit is always `{a,b}`: the two far gaps are equal, so a far pair is
never *strictly* nearest, and a launch needs a strict nearest (L4 section 5, read). The smallest
other gap is then `rho`, so the launch-pair tie is `{3 r^2 = 4 R^2}`.

**The launch-pair tie misses every rational isosceles state**
(`no_rational_isosceles_state_lies_on_the_launch_pair_tie`, hand; criterion
`the_undecided_set_needs_two_R_squared_times_four_to_equal_three_r_squared`). The tie is
`3 r^2 = 4 R^2`, i.e. `(2 R / r)^2 = 3`. On a rational isosceles state `R = |y_c - y_a|` and
`r = 2x` are both rational, so `2 R / r` would be a positive rational with square 3. There is none
(J-descent: write `p/s` in lowest terms; `p^2 = 3 s^2` forces `3 | p`, then `3 | s`, against lowest
terms). **Consequence.** The router is never undecided on a rational isosceles state: it returns
`M1` or `M2`. This closes L4 section 9 item 3 inside the isosceles family — a rational isosceles
start never re-enters in the launch-pair tie — and leaves the general (non-isosceles) question open.

The program checks the two ends of the L4 arc explicitly: the launch is off the undecided set
below (`the_rational_launch_is_off_the_undecided_set_below`: `r^2 = 256`, `R^2 = 225`,
`rho^2 = 289 = R^2 + r^2/4`, `3 r^2 < 4 R^2`), and the re-entry is off it above
(`the_rational_re_entry_is_off_the_undecided_set_above`: `r > 19`, `R = 15`, `3 r^2 > 4 R^2`). So
the exact rational start of L4 never sits on the router's undecided set; its tie is the
symmetry-forced far-far tie `r_ca = r_cb`, which is the section-4 tie routed to `M2`.

## 6. A5', the interface S2 owes M1

`A5'` replaces the false near-identity `A5` of the M1 box (assembly section 2.1): there the outer
pericentre is `O(1)`, so `C` is not `O(S^-3)`-close to the identity. It is **not** asked to be near
the identity.

* **(i) Existence on the admissible set.** *Open* (`a5_prime_existence_on_the_admissible_set`).
  Every admissible launch returns to `R = S`. This is node S2; the no-return case is the compact
  tail `NB(d,S1)` (section 8). No estimate at `B_in` supplies it.
* **(ii) Injectivity and continuity.** *Proved by hand* (J-poincare), named
  `a5_prime_regularity_injectivity_and_continuity`: transversality gives an analytic return time by
  the IFT, so `C` is continuous; a transversal section meets each half-orbit at most once, so `C`
  is injective.
* **(iii) Reversibility `rho C rho = C^{-1}`.** The typing is checked
  (`the_time_reversal_swaps_the_two_halves_of_the_section`: `rho` sends `R' -> -R'`, swapping
  `Sigma_+` and `Sigma_-`, so `rho C rho` and `C^{-1}` are both `Sigma_+ -> Sigma_-`), and the
  matrix identity is checked (`a5_prime_reversibility_matrix_model`: `rho P rho = P^{-1}` while
  `rho P != P rho` for a rotation; `rho`-commuting would force `C = C^{-1}`, an involution). The
  flow derivation (`a5_prime_reversibility_from_the_time_reversal`) uses that the forward return
  time of `rho x` equals the backward return time of `x`; it is hand, so it stays a named `sorry`.
* **(iv) The exact integral `L~`.** *Open* (`a6_exact_second_integral`). The carry is proved
  (`a5_prime_integral_carry_model`): if `P` and `C` both keep a continuous `L~ = L + O(S^-3)`, then
  `F = C P` and `C^{-1}` keep it. Whether such an exact `L~` exists is A6.

**A5' is the S2 to M1 interface,** consumed by the assembly of `r2-g2-m1-assembly-with-s2-interface`
section 2.1. It is not an M2 closure: M2 consumes the *routing* (section 4).

## 7. A6, A4, and Lemma NS

**Lemma NS** (`kam_tori_do_not_separate_the_four_dimensional_section`; arithmetic
`a_long_enough_integer_vector_stretches_any_difference_past_two_pi`). Non-resonant invariant
2-tori of the 4D return map do not separate it. The arithmetic is exact: a frequency difference
`delta != 0` is stretched past `2 pi` by `k = (N,0)`, `N = ceil(7/|delta|)`, and `2 pi < 7` by
`pi < 22/7` (J-PI). The separation statement is J-TOP2, so the program holds Lemma NS as a named
`sorry`. Consequence: on the perturbative route, A6 is **necessary**, not only sufficient. The
planar count is checked (`the_planar_reduced_section_is_four_dimensional`: `8 -> 6 -> 3`,
level `5`, section `4`), so a 2-torus is codimension 2 in the section and codimension 1 in a level
of an exact integral.

**A6** (`a6_exact_second_integral`) and **A4** (`a4_invariant_graphs_of_one_autonomous_map`) are
open, not refuted. The spatial obstruction keeps the spatial case separate. The program checks only
the raw count (`the_spatial_phase_space_count_at_fixed_J_and_L`: `18 -> 12`, `6` degrees of freedom,
section `10`, `7` after `J`, `6` after `L` — the last number is `6`, not `4`). The `4D` statement
itself is the read join J-spatial (assembly leaf section 7): the spatial *slow* section is 4D even
at fixed `L`, so Lemma NS applies already with A6.

## 8. The handoff, and the interface to H

* **M1** (the launch pair still nearest at the next crossing). Use the floor `d - C S^{-3/2}`, **not**
  `d - C S^{-2}` (`m1o` Theorem B). This leaf adds nothing to that rule.
* **M2** (the launch pair certified not nearest). For each candidate `p = {s,n}` sharing body `s`,
  apply the S2 Jacobi change map and run the M2 gate (J-gate) for every candidate. The gate reads
  `W` and `L^2`, not `B`.
* **S2 must return** for the next outward crossing: a validated rational box of the crossing state
  (residual r23), the pair or the candidate list from the router, and the A5' properties. No rule
  here reduces the pair at the next launch to `B_in`; whether `B_in` alone decides it is the open
  negative direction of section 3.
* **The compact tail** (`the_compact_tail_certificate_is_the_spin_floor`). If there is no crossing
  at any later time, S2 must return the `Pi_1` certificate `NB(d,S1)`, equivalently a spin floor
  `|ell_P(t)| >= sigma_0 > 0` for all time. Open (core c5). The oscillatory alternative is the
  same dichotomy (`the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius`).
* **Dependency on H, stated as an interface only.** The compact tail and the spatial obstruction
  need the all-time diameter bound. The exact interface: H (H21-H5, core c5) must supply either the
  contraction factor `rho < 1` of the section return map or the equivalent `sup_n R_n < infinity`,
  together with the spin floor for all time. Given `rho < 1`, A5'(i) and the tail close. Nothing
  here proves or assumes H; no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file is touched.

## 9. What is proved, and what is open

**Proved (hand plus exact program).**

1. `ID` is the reduction `N(x) = route(C(x))`: `N(x)` is a value of `C(x)`, so deciding it is
   evaluating `C`, node S2 (section 3). The converse is not claimed.
2. The reduction witness is a *model*, not a true-flow proof; the negative direction is exactly the
   open "pair switch inside a compact passage" (section 3, correction of the earlier version).
3. Router soundness for every box; a tie is never certified; the three routing cases are exhaustive
   and exclusive; the four next-launch outcomes are exhaustive (section 4).
4. Isosceles concavity `R'' < 0` on `{R > 0}`; the pair criterion `3 r^2 : 4 R^2`; the two ends of
   the L4 arc are off the router's undecided set (section 5).
5. **The launch-pair tie misses every rational isosceles state** (hand descent), so the router is
   never undecided on a rational isosceles state — L4 section 9 item 3 closed for that family.
6. A5'(ii), A5'(iii) typing, the reversibility matrix model, and the integral carry for `F = C P`
   and `C^{-1}`.

**Open (named `sorry`s).**

1. `next_launch_pair_is_the_s2_conclusion` — `ID`, node S2 (the router applied to `C(x)`).
2. `a5_prime_existence_on_the_admissible_set` — A5'(i), node S2 existence.
3. `a5_prime_regularity_injectivity_and_continuity` — A5'(ii) hand proof, not formalised.
4. `a5_prime_reversibility_from_the_time_reversal` — A5'(iii) flow derivation (J-rev).
5. `no_rational_isosceles_state_lies_on_the_launch_pair_tie` — the descent (J-descent), hand.
6. `a6_exact_second_integral` — A6.
7. `a4_invariant_graphs_of_one_autonomous_map` — A4.
8. `kam_tori_do_not_separate_the_four_dimensional_section` — Lemma NS (J-TOP2, unread).
9. `the_compact_tail_certificate_is_the_spin_floor` — `NB(d,S1)`, core c5.

**Open but not a `sorry`.** A true-flow pair switch inside one compact passage (section 3) — the
precise obstruction to `ID`; whether a rational *non-isosceles* start re-enters with `r_L` exactly
the smallest other gap (L4 section 9 item 3); and the validated-crossing enclosure (residual r23).

## 10. Residual IDs

* **m2-transfers-r34** (`ID`): sections 3 and 4. `ID` is the reduction to the S2 passage (`N(x)` is
  a value of `C(x)`); the
  router is sound, tie-safe and exhaustive; the four outcomes are exhaustive. The negative direction
  is the open pair switch; the actual pair is the open S2 conclusion.
* **m2-transfers-r36** (`A5'`): section 6. (ii) and (iii) proved (typing and matrix model checked);
  (i) and (iv) are the named open inputs A5'(i) / A6.

## 11. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-b7-id-handoff.chem.py
```

Results:

* `chemlean`: `not finished (34 theorems; resting 9 on sorry, 13 on assumptions)`, exit 0.
* `--sorries`: lists exactly the nine named `sorry`s of section 9.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

The 13 "resting on assumptions" are the conditional scalar theorems that take their hypotheses as
`given` (and the one `example=` witness). Full checks (ruff on the tree, pytest, `--sorries` on
`general_theorem.chem.py`) belong to the final judge. No float is used in any claim. No old leaf,
other worktree or chemlean file is edited; nothing is committed.
