# b4-m2-transfers-next-launch-and-a5-prime

Group `m2-transfers`. Residual IDs covered: **m2-transfers-r34** (pair identity `ID` at the next
outward launch) and **m2-transfers-r36** (`A5'`, the corrected compact-passage interface). Serves
node M2 of [LEAF_B.md](../../LEAF_B.md), the interface of
[r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md) section 9 and
[r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md).
Program: [b4-m2-transfers-next-launch-and-a5-prime.chem.py](b4-m2-transfers-next-launch-and-a5-prime.chem.py).

**Status: proved-conditional. `strict_closed = false`.** The lemma is split into the three parts
the task names. Part 1 (the next-launch decision) is proved as a *routing* theorem: sound for
every box, complete off the tie set, with the four outcomes exhaustive; the one case the router
cannot decide (a tie of the launch pair with the smallest other gap) is identified exactly, and
it is a codimension-1 set. Part 2 (`A5'`) is proved for regularity (injectivity, continuity) and
for reversibility (`rho C rho = C^{-1}`, a full derivation from the time reversal), and its two
remaining clauses (existence, and the exact integral `L~`) are named open inputs. Part 3 re-derives
**Lemma NS** and proves that the perturbative invariant-torus route is impossible without `A6`;
`A6` itself is open and not refuted, and the spatial dimensional obstruction is kept separate. The
load-bearing open inputs are named `sorry`s (eight) and read joins (five). Nothing here closes node
M2 or node S2.

## 1. Joins made by reading, and sources

No program checks these. Each is a hand proof or a quoted hypothesis; the program checks only exact
arithmetic.

| Join | What it is | Status |
| --- | --- | --- |
| **J-rev** | On the true flow, a reversing involution `rho` (`rho Phi_t rho = Phi_{-t}`, `rho^2 = id`, `rho(S)=S`) gives `rho C rho = C^{-1}` for the first-return map `C` (section 4). The matrix identity is checked; the flow derivation is by hand. | hand, derived |
| **J-poincare** | Poincare-map regularity of `C` (section 4): transversality makes the return time analytic (implicit function theorem), so `C = Phi . tau` is continuous; a transversal section meets each half-orbit at most once, so `C` is injective. | hand, standard |
| **J-route** | The interval square bounds and the three-way `route` are the ones of `r2-g4-ledger-L4` sections 2 and 3, restated at the outward crossing. `decide`/`route` are read against the proved scalar cases. | read |
| **J-gate** | The note-107 gate `K > max((A+B)^3, (A/2+B)^2(4A+B))`, `K = 2 W M L^2`, is a state function. Read via `m2-gate-exact-decision` and `s2-switch-gate-all-levels`; note 107 itself **not read**. | read (leaves), quoted |
| **J-TOP2** | Lemma NS uses two recalled theorems, **not read**: (i) a closed set of covering dimension `<= n-2` does not separate a connected `n`-manifold (Hurewicz-Wallman); (ii) the KAM conjugacy of a nondegenerate near-integrable map is a homeomorphism of `T^2 x A` (Poschel). | recalled, unread |
| **J-PI** | `pi < 22/7` (Archimedes), recalled; used only for `2 pi < 7`. | recalled |
| **J-spatial** | The spatial slow space is 4D even at fixed `L` (`r2-g2-m1-spatial-obstruction`), so Lemma NS applies already with `A6`. Read in the assembly leaf, section 7. | read |
| **J-encl** | The effective lower bound `eps_b` on `|I'|` at a crossing needs the validated enclosure (`s2-validated-segment-floor` Part D). Not available unconditionally. | read |

Sources, with read status:

| Source | Status |
| --- | --- |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` (+ `.chem.py`) | **read in full** |
| `r2-g2-m1-assembly-with-s2-interface.md` (+ `.chem.py`) | **read in full** |
| `b4-m2-transfers-dwell-and-reentry-interface.md` (Part B, the inbound box `B_in`) | **read in full** |
| `b4-m2-transfers-continuous-validated-sections.md` | **read in full** |
| `b4-m2-transfers-exact-compact-switch-carry.md`, `...-switch-density-and-accumulated-exchange.md` | **read in full** |
| `CORE-c2-m1.md`, `CORE-c5-s2tail.md` | **read** (sections 1-3, 6) |
| `LEAF_B.md`, `leaves/README.md`, `README.md`, `CONTINUE.md` | **read** |
| chemlean `docs/specs/language.md`, `sorry.md`, `every-case.md` | **read** |
| `three_bodies/leaves/b4-m2-transfers-orbit-level-carry.md` | read (head) |
| Pöschel, Hurewicz-Wallman, Moser, Xia, GMPS | **quoted from the leaves above, not read here.** Nothing below rests on them except through J-TOP2, which is named. |
| note 107 | **not read.** Used only through J-gate. |

No outside paper is used. No float run is used in any claim; every number in the program is an
exact `Fraction`. The one integration cited (`reaches` in `r2-g4-ledger-L4`) is not rerun here.

## 2. The lemma, exactly

Fix `G = 1`, exact rational masses, energy `E = -W < 0`, the hit distance `d`, and the section
`S = max(S1, 6 b0, 2 b0/delta)` of `b4-m2-transfers-section-and-kink-repair` (`delta` the explicit
mass ratio in `(0,1/2]`; the section is finite from the data alone). Let `B_in` be the **inbound
box** of `b4-m2-transfers-dwell-and-reentry-interface` B.6: a rational box at an inward crossing
`R = S`, `R' < 0`, with the pair slack `delta_pair > 4(1-c) a0 S` and the transversality
`R' <= -1/100`, together with the candidate list from `route`. `B_in` is **not** a launch.

The **next launch** is the next *outward* crossing of `R = S` after `B_in`. Between `B_in` and it
lies the compact phase. The lemma must do three things.

**(Part 1) The next-launch decision.** From `B_in` and the compact phase, produce for the next
outward crossing one of four outcomes, exhaustively and with the pair:
1. *strict minimum*: a unique nearest pair, certified with a rational squared margin;
2. *tie among the candidates*: the two smallest gaps tie, and both are candidates (not the
   launch pair `L`);
3. *tie involving the launch pair*: `L` ties the smallest other gap;
4. *compact tail with no next launch*: no outward crossing of `R = S` at any later time.
Decide with `route` (three-way, with candidates), never with `decide` at a tie; never use the
note-107 gate as a function of the box width.

**(Part 2) `A5'`.** The compact passage `C` (`B_in` to the next outward crossing, same pair
nearest) satisfies: (i) it is defined on the admissible set; (ii) injective and continuous;
(iii) reversible, `rho C rho = C^{-1}`; (iv) it keeps the exact integral `L~` of `A6`.

**(Part 3) Planar assembly.** Either construct `A6` and its autonomous invariant graphs `A4` with
checked topology and constants, or prove that route impossible and supply a nonperturbative
replacement; keep the spatial dimensional obstruction separate.

## 3. Part 1: the next-launch decision

The routing is the one of `r2-g4-ledger-L4` sections 2 and 3, applied at the **outward** crossing
instead of the inbound one. A state is given as three coordinate boxes; for each pair `p` the
squared gap `r_p^2` lies in a rational interval `[L_p, U_p]`, computed with no square root
(difference, then square with the three sign cases, then a sum; `difference_interval_holds`,
`square_interval_*`, `sum_interval_holds` in the program). `route(box, L)` returns `M1` with a
margin, `M2` with the candidate pairs, or `undecided`.

**Theorem 3.1 (soundness).** For every box containing the true state, if `route` returns `M1` the
launch pair is strictly nearest, and if it returns `M2` some other pair is strictly below it.
*Program:* `the_router_is_sound_when_it_returns_m1`, `the_router_is_sound_when_it_returns_m2`,
`a_certified_squared_slack_gives_a_gap_order`.

**Theorem 3.2 (completeness off the tie set).** If the true state has a strict nearest pair, every
thin enough box is decided (`a_strict_launch_pair_is_routed_to_m1_by_a_thin_box`). If the two
smallest gaps tie, no box certifies either, and `decide` is `undecided` for every width
(`a_tie_of_the_two_smallest_gaps_is_never_certified`).

**Theorem 3.3 (the four outcomes are exhaustive).** Whether a next outward launch exists is a
dichotomy (`a_gap_is_below_or_at_least_the_hit_distance`); if it does, the minimum is strict or a
tie; a tie involves `L` or not. So every orbit lands in exactly one of the four outcomes of
Part 1 (`the_four_next_launch_outcomes_are_exhaustive`).

**Theorem 3.4 (the undecided case, exactly).** Cases 1 and 2 are handled: the strict minimum is
routed to `M1` or `M2`; a tie among the candidates (not `L`) is routed to `M2` with the two
candidates — the program's exact tie state with launch `12` gives `route = ("M2", ["01","02"])`.
Case 3 is the **one** case the router cannot decide: when `r_L` equals the smallest other gap,
`route(L)` is `undecided` (it is not strictly nearest, and no other pair is strictly below it).
*Program:* `a_tie_involving_the_launch_pair_is_exactly_where_the_router_is_undecided`. This is the
codimension-1 set of `r2-g4-ledger-L4` section 7; whether a rational start hits it is open (its
section 9 item 3). So Part 1 decides cases 1 and 2 unconditionally (given the box), names case 3
sharp, and routes case 4 to the tail.

**Theorem 3.5 (the gate reads the state, not the width).** The gate of note 107 is
`K > max((A+B)^3, (A/2+B)^2(4A+B))`, with `K = 2 W M L^2`; its two sides are built from the masses,
`W = -E` and `L^2` only. No box width appears. So the gate cannot be made a function of the
enclosure width (the task's warning). The width enters the transfer only through the routing
(`2w < delta_pair`) and the `phi w` from which S2 propagates. *Program:*
`the_gate_reads_the_state_not_the_box_width`.

**Case 4 (the oscillatory alternative).** The task requires that where a compact return map fails,
the lemma produce the oscillatory alternative rather than declare a margin. On a bounded window the
turn sandwich `u R >= c B_min` gives: a radius ceiling `Sigma` yields the margin floor
`c B_min / Sigma`; conversely a margin `<= e` forces a radius `>= c B_min / e`. So a vanishing
margin *is* an unbounded radius, and the alternative is produced.
*Program:* `the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius`. The case with no
next launch at all is the `Pi_1` tail `NB(d,S1)` (spin floor), open (Theorem 6.1).

**What Part 1 does not decide.** The *existence* of the outward crossing (cases 1-3 versus case 4)
is the whole compact phase: `B_in` alone cannot give it, as `r2-g4-ledger-L4` section 1 and `m1o`
section 8 say. So Part 1 is a routing theorem on an *assumed* validated crossing box; the
existence is node S2 (named `sorry`). The validated box itself (an effective rational enclosure at
the crossing) is the enclosure obligation of `b4-m2-transfers-continuous-validated-sections`
(residual s2-tail-r23), also named.

## 4. Part 2: `A5'`, the compact-passage interface

`A5'` replaces the false near-identity `A5` of the M1 box (`r2-g2-m1-assembly` section 2.1: the
outer pericentre is `O(1)`, so `Psi` is not `O(S^-3)`-close to the identity). Its four clauses are
treated separately.

**(i) Existence on the admissible set.** *Open* (`a5_prime_existence_on_the_admissible_set`). This
is the statement that every admissible launch returns to the section, equivalently node S2. The
contrapositive is the compact tail (no return), which is the open `Pi_1` statement `NB(d,S1)`
(spin floor for all time). No estimate at `B_in` supplies it.

**(ii) Injectivity and continuity.** *Proved by hand (J-poincare).*
`a5_prime_regularity_injectivity_and_continuity`.

*Continuity.* Let `Sigma` be the section and `g = R - S`. At a transversal crossing `g = 0`,
`d_t g = R' != 0`, so the implicit function theorem gives an analytic first-return time
`tau(x)` near the state; `C = Phi` composed with `tau` is continuous. `R' <= -1/100` at `B_in`
transfers to a lower bound on `|R'|` at the next crossing on a neighbourhood (the same argument as
`b4-m2-transfers-dwell-and-reentry-interface` B.4, the bootstrap).

*Injectivity.* If `C(x) = C(x') = y` with `x, x'` in the admissible set, then `x` and `x'` lie on
one orbit, so `x' = Phi_{-s}(x)` for some `s > 0`; but a transversal section meets each half-orbit
of a flow at most once (if `Phi_{t_1} x, Phi_{t_2} x` are both on `Sigma` with `t_1 < t_2`, then
the orbit segment between them is tangent to `Sigma` somewhere, contradicting transversality).
Hence `x = x'`. So `C` is injective. ∎

**(iii) Reversibility `rho C rho = C^{-1}`.** *Proved by hand (J-rev)*
(`a5_prime_reversibility_from_the_time_reversal`; the matrix model is checked in
`a_reflection_conjugates_a_rotation_to_its_inverse_and_does_not_commute_with_it`).

Let `rho` be an involution with `rho Phi_t rho = Phi_{-t}` and `rho(Sigma) = Sigma`. Let
`tau_+(x) = min{t > 0 : Phi_t x in Sigma}` and `tau_-(y) = min{t > 0 : Phi_{-t} y in Sigma}` be
the forward and backward first-return times. Then

    C(x) = Phi_{tau_+(x)}(x),        C^{-1}(y) = Phi_{-tau_-(y)}(y).

Compute `rho C rho (x)` with `y = rho x`:

    rho C rho (x) = rho C(y) = rho Phi_{tau_+(y)}(y) = Phi_{-tau_+(y)}(rho y) = Phi_{-tau_+(rho x)}(x),

using `rho y = rho^2 x = x`. It remains to see `tau_+(rho x) = tau_-(x)`. By the reversal,
`Phi_{-t} x in Sigma iff rho Phi_{-t} x in Sigma iff Phi_t rho x in Sigma`; so the two sets of
return times `{t > 0 : Phi_{-t} x in Sigma}` and `{t > 0 : Phi_t (rho x) in Sigma}` are equal, and
their least elements agree. Hence

    rho C rho (x) = Phi_{-tau_-(x)}(x) = C^{-1}(x).   ∎

**The corrected condition, and why "commutes with `rho`" is wrong.** If `C` both commuted with
`rho` (`rho C = C rho`) and satisfied `rho C rho = C^{-1}`, then `C = rho C rho = C^{-1}`, so
`C^2 = id`: `C` would be an involution, contradicting a near-identity compact passage.
*Program:* `commutation_with_the_reversing_symmetry_would_force_an_involution`. The matrix model
(`rho = diag(1,-1)`, a rotation) shows `rho P rho = P^{-1}` while `rho P != P rho`. This is the
repair of the wrong wording in `A5` (`r2-g2-m1-assembly` section 2.2).

**(iv) The exact integral `L~`.** *Hypothesis `A6`*
(`the_integral_is_carried_by_both_the_passage_and_its_inverse`). If `P` and `C` both keep a
continuous `L~ = L + O(S^-3)`, then `F = C P` keeps it and so does `C^{-1}`; each level of `L~` is
invariant under `F`. This is the carry the planar assembly needs. Whether such an exact `L~`
exists is `A6`, open (Part 3).

## 5. Part 3: `A6`, Lemma NS, and the nonperturbative replacement

**Lemma NS (re-derived).** *Proved by hand (J-TOP2)*
(`kam_tori_do_not_separate_the_four_dimensional_section`, arithmetic in
`a_long_enough_integer_vector_stretches_any_difference_past_two_pi`). Setting: `A` an open
connected set of actions `(I1, I2)` in the plane; `U = h(T^2 x A)` a region of the 4D section,
`h` a homeomorphism; invariant tori `h(T^2 x {I})`, `I` in a compact `Lambda` inside `A`; a
continuous injective frequency map `omega`; every `omega(I)` non-resonant. Then `U` minus the
tori is connected.

*Proof.* (1) Each component of `Lambda` is one point: if `I_a != I_b` in a component, `omega`
takes every value on the connected arc; with `k = N e_i`, `N = ceil(7/|delta|)` where `delta` is
their frequency coordinate difference, `k.omega` spans an interval of length `>= 7 > 2 pi`
(`2 pi < 7` by `pi < 22/7`), so it hits a resonant `2 pi m`, a contradiction. (2) So `Lambda` is
compact and totally disconnected, of covering dimension `0 = 2 - 2`; by J-TOP2 (i), `A \ Lambda`
is connected. (3) `T^2` is connected, so `T^2 x (A \ Lambda)` is connected, and its `h`-image is
`U` minus the tori. ∎

*Why it matters.* "Invariant circles bounding `K_d`" is not available in the true 4D planar map
without an exact integral: a totally disconnected action set does not separate a plane. So the
perturbative (`KAM`-torus) route **is impossible without `A6`** — the task's "prove that route
impossible" half — with the arithmetic kept exact. This mirrors `r2-g2-m1-assembly` section 3.

**`A6` (exact second integral).** *Open, not refuted*
(`a6_exact_second_integral`). No leaf supplies it, and non-integrability of the reduced map is not
proved either. By Lemma NS it is *necessary* on the torus route, so it is at least as strong as the
M1 margin; `A6`-weak (`L` confined) is not enough (it leaves the non-autonomous class, refuted by
the Moser leaf's Theorem 1). This matches `r2-g2-m1-assembly` section 5.

**The nonperturbative replacement.** Where `A6` fails, the only candidate is a trap that is not a
union of near-integrable tori: a Lyapunov function, an invariant circle/barrier (subtree H), or a
compact forward-invariant set with a margin. The lemma supplies the *criterion* only: a compact
forward-invariant `Omega` with gaps `>= d`, `I <= S` and `u >= eps` traps the tail and gives the
margin at every launch (equivalently the bounded-radius branch of
`b4-m2-transfers-switch-density-and-accumulated-exchange` section 6); its existence for a rational
start is node B. So the route is named, not closed. `A4` (one autonomous invariant graph pair per
`A6`-level) is the corresponding hypothesis, also named (`a4_invariant_graphs_of_one_autonomous_map`).

**The spatial obstruction, kept separate.** *Proved as a count (J-spatial)*
(`the_spatial_reduced_section_stays_four_dimensional_at_fixed_L`). Planar: `8 -> 6 -> 3` degrees
of freedom, level `5`, section `4`, a 2-torus codimension `2` (does not separate) without `A6` and
codimension `1` (separates) with it — exactly why `A6` is the missing ingredient. Spatial: the
reduced section has dimension `>= 4` **even at fixed `L`**, so Lemma NS applies *with* `A6`: an
exact integral does not reduce the spatial section to a 3D level. The spatial case is therefore not
a corollary of the planar one; it is a separate obstruction.

## 6. What is proved, and what is open

**Proved (hand plus exact program; no `sorry` on these paths):**

1. Router soundness for every box (Thm 3.1), completeness off the tie set (Thm 3.2),
   exhaustiveness of the four outcomes (Thm 3.3).
2. The exact tie cases: the tie among the candidates routes to `M2` with the candidates, and the
   tie involving `L` is exactly the router's `undecided` case, a codimension-1 set (Thm 3.4).
3. The gate is a state function and not a function of the box width (Thm 3.5).
4. The oscillatory alternative: vanishing margin iff unbounded radius on a window (Part 1, case 4).
5. `A5'` (ii): `C` injective and continuous (J-poincare); `A5'` (iii): `rho C rho = C^{-1}` (J-rev,
   full derivation); and the integral carry for `F = C P` and `C^{-1}` (iv).
6. Lemma NS (J-TOP2), with the exact `2 pi < 7` arithmetic.
7. The planar and spatial dimension counts (J-spatial for the spatial `4`).

**Open (named `sorry`s):**

1. `a5_prime_existence_on_the_admissible_set` — `A5'` (i), node S2 existence / the compact tail.
2. `the_compact_tail_certificate_is_the_spin_floor` — the `Pi_1` tail `NB(d,S1)` (core c5 T).
3. `a6_exact_second_integral` — `A6`.
4. `a4_invariant_graphs_of_one_autonomous_map` — `A4`.
5. `kam_tori_do_not_separate_the_four_dimensional_section` — Lemma NS rests on J-TOP2 (unread).
6. `a5_prime_regularity_injectivity_and_continuity` — `A5'` (ii), the standard Poincare facts.
7. `a5_prime_reversibility_from_the_time_reversal` — `A5'` (iii), the flow derivation (J-rev).
8. `the_effective_crossing_derivative_bound` — the enclosure, residual s2-tail-r23.

**Open but not a `sorry`** (listed in the residual index of `B-NONH-AUDIT.md` group 7): whether a
rational start re-enters with `r_L` exactly equal to the smallest other gap (Thm 3.4 case 3). It is
a codimension-1 event; not shown, not refuted.

**Dependency on H (left to the separate H fleet).** The compact tail (case 4) and the spatial
obstruction depend on subtree H only through the all-time diameter bound. The exact interface: H
(H21-H5, core c5) must supply either the contraction factor `rho < 1` of the section return map, or
the equivalent diameter bound `sup_n R_n < infinity`, together with the spin floor for all time.
Given `rho < 1`, Part 1 case 4 and `A5'` (i) close. Nothing here proves or assumes H, and no
`h-*`, `r3-*`, `h4-*` or `CORE-H-*` file is touched.

## 7. Residual IDs covered

* **m2-transfers-r34** (`ID`, pair identity at the next launch): Part 1. Cases 1 and 2 are decided
  (`route`); case 3 is named exactly (codimension 1); case 4 is the S2 tail. The existence of the
  crossing is node S2, not this leaf.
* **m2-transfers-r36** (`A5'`): Part 2. Clauses (ii) and (iii) proved; (i) and (iv) are the named
  open inputs `A5'`(i) / `A6`.

## 8. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-next-launch-and-a5-prime.chem.py
```

Results:

* `chemlean`: `not finished (25 theorems; resting 8 on sorry, 6 on assumptions)`, exit 0.
* `--sorries`: lists exactly the eight named `sorry`s of section 6.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

The 6 "resting on assumptions" are the conditional scalar theorems that take their hypotheses as
`given` (the router soundness/completeness lemmas, the gap dichotomy, the oscillatory alternative).
No `general_theorem` check and no full test suite were run: the task assigned those to the final
judge. No float is used in any claim.
