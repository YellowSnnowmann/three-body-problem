# b4-s2-tail-next-launch-id: the pair identity at the next launch, resolved to the return enclosure

Serves node S2 of `LEAF_B.md` (the compact encounters and the infinite tail), and residual ids
**s2-tail-r18** (ID, pair identity), **s2-tail-r19** (L2), **s2-tail-r20** (L3), **s2-tail-r41**
(m1o same-pair re-entry floor). Kind: computation and reduction.
Program: `b4-s2-tail-next-launch-id.chem.py`
(`uv run chemlean`: 10 assertions, 26 theorems; resting 6 on `sorry`, 16 on assumptions; no false
line. `--sorries` lists exactly the five named in section 10. `uv run ruff check` and
`ruff format --check` pass on the file.)

**Status: proved-conditional.** The previous attempt left the lemma split into **P** (routing at the
re-entry crossing, proved) and **N** (the pair at the next launch is "not decided by any finite test
on the enclosure", held as the `sorry` `next_launch_pair_is_the_s2_conclusion`). This round replaces
**N**:

* **The lemma is decided.** The enclosure a validated certificate holds is the **L1 return
  enclosure**: a validated tube of the true flow from a launch box `B_0` to a box `B_1` at the
  **next outward crossing** `t_1`, with no outward crossing in `(t_0, t_1)` (L1's word, read in
  `r2-g4-ledger-L3`). So `B_1` **contains** the next-launch state `z_1`, and `t_1` **is** the lemma's
  "next outward crossing". Routing `route(B_1, L)` on `B_1` — the same three interval tests of
  `r2-g4-ledger-L4`, re-proved here on their scalar core — then decides the pair identity at the
  **next** launch: sound for every `B_1`, total, complete off the exit tie set. It is a **finite**
  computation. Hence the next-launch pair identity is **L1 composed with routing**, and r18 needs
  **no separate `sorry`**: it is L1's own completeness (`validated_return_enclosure_L1`), which was
  already named in the previous version.
* **The one reading that is not decided is the single-instant box**, and the obstruction is exact:
  if the certificate has only a box at the re-entry `C` (no tube), the next-launch state is `Phi(z_C)`
  with `Phi` the compact-phase map, and `Phi` is not the identity (`R'` is `< 0` at `C` and `> 0` at
  the next outward crossing). A box of width `w` does not pin `Phi(z_C)`; deciding from it needs
  `Phi`, i.e. the flow, i.e. L1 again. So **no reading** leaves the pair identity as an obligation
  beyond L1.

Settled as well: the **M1 interface** (`route = M1` is exactly node M1's "same inner pair on two
consecutive launches"); the **exit tie set** (codimension 1, realized at an exact rational state, and
never persistent for a rational start because the all-gaps-equal shape needs `sqrt 3`).

`strict_closed = false`: the named `sorry` for L1 and the joins by reading remain. This is not
closure.

## 1. Joins made by reading, and sources

Joins that no program checks:

1. **J1. One component stands for the vector.** The scalar theorems are about one Cartesian
   component or one squared gap; the plane and space cases follow by summing. Textbook, read.
2. **J2. The sign of the section derivative.** At an inward re-entry `R' < 0`; at an outward crossing
   `R' > 0`. Read (`r2-g3-s2-inertia-section`, `s2-transversal-exit-section`), used only for the
   single-instant obstruction of section 6.
3. **J3. Code against cases.** `route`, `decide`, `_gap2`, `_sq` are read against the proved interval
   cases (difference / square / sum containment), exactly as in
   `r2-g4-ledger-L4-reentry-pair-identity-handoff`. No program checks that the code matches the
   cases.
4. **J4. The `given` hypotheses** in each theorem are read from the physical claims they stand for
   (a squared gap lies in its interval; the true slack is positive; the chain time is a sum of
   trips). Read.
5. **J5. `sqrt 3` is not rational.** The algebra that pins the equilateral shape is checked
   (`equilateral_pins_the_third_vertex_at_half_the_side_and_height_three_quarters`); the
   number-theory step `3/4` is not a rational square is textbook, read from memory. It is why a
   rational start has no persistent (symmetry-forced) exit tie.
6. **J6. L1's tidings.** That `B_1` lies at the **next** outward crossing, and contains the true
   next-launch state, is L1's own word, read in `r2-g4-ledger-L3` section 1 (`L1(b)` puts `X(t_1)` in
   `B_1` on `S` going out; `L1(c)` says no outward crossing in `(t_0, t_1)`). It names the instant; it
   is not an inequality this leaf proves.

| Source | Status |
| --- | --- |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | **read in full.** The routing, the three-way split, the tie, the quantifier table, the exact rational example. |
| `r2-g4-ledger-L3-p1-launch-finite-chain.md` | **read in full.** The chain, and the definition of L1 with condition (c), the "next outward crossing". |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` | **read in full.** Admission from an enclosure; the two textbook steps; the box/tube distinction. |
| `r2-g4-ledger-L1-validated-return-enclosure.md` | **read in part.** Header, joins, "Problems with the statement". It encloses the flow of the whole box over a window; soundness and termination are hand proofs; completeness is one named `sorry`. |
| `m1o-reentry-same-pair-gap-floor.md` | **read in full.** The sharp `C S^-3/2` floor (Theorem A) and the `S^-2` refutation (Theorem B); its hand joins AV and PC and one float run. |
| `CORE-c5-s2tail.md` | **read in full.** The three open pieces (T, Q_II, Sw) and the reduced interface. |
| `B-NONH-AUDIT.md` section 4 | **read** (the r18-r22 and r36-r41 residual rows). |
| `b4-s2-tail-b4-finite-continuous-exit-and-pair-id.md`, `b4-s2-tail-b4-finite-validated-return-engine.md`, `b4-s2-tail-b4-finite-continuous-exit-and-pair-id.chem.py` | **read.** The two sibling leaves that also touch r18 and the exit engine. |
| `LEAF_B.md`, `leaves/README.md` | **read.** |
| `s2-transversal-exit-section.md`, `r2-g3-s2-inertia-section.md`, `s2-exit-margin-lipschitz.md`, `m2-gate-exact-decision.md` | **not read in full.** Used only as cited by L1, L2, L3, L4 and the sibling. Nothing rests on them except the named `sorry`s that say so. |
| Notes 105, 107, 108 | **not read.** The M2-gate `sorry` rests on 107. |
| GMPS, Fejoz, Zhao, Herman, Meyer; Lohner, Moore, Tucker, Makino-Berz | **not read.** Named only as where the textbook facts are. |

No outside paper was read. No float run is used as proof.

## 2. What the lemma says, and where the two attempts differ

The lemma: from a validated enclosure, decide the unique nearest pair at the **next outward crossing**
of `R = S` after a launch of pair `L`, output M1 / M2, and the pair is decided unless `r_L` equals the
smallest other gap.

Two instants can be confused:

* the **re-entry crossing `C`** (inward), whose state a box `B` describes;
* the **next outward crossing `t_1`** (the next launch), after the whole compact phase.

The previous attempt (and `r2-g4-ledger-L4` and the sibling) applied `route` at a box at `C`. That
answers "is `L` still nearest at the re-entry", a different question. The lemma asks about the **next
outward crossing**. The word "next" is exactly L1's condition (c), which fixes `t_1` and lands the box
`B_1` there. So the correct instant to route at is `t_1`'s box, and L1 hands it over. Part 3 makes the
link; part 4 redraws the routing at that box; part 5 states the resolution.

The lemma's parenthetical ("decided unless `r_L` equals the smallest other gap") describes the
routing's failure set — the **exit** tie `{r_L(z_1) = min_{o != L} r_o(z_1)}` (part 7), a codimension-1
set. It is not forced by symmetry, and (for a rational start) it is never persistent.

## 3. The two instants, and the L1 enclosure (linking)

**Lemma 1 (L1 lands at the next launch; a join by reading, J6).** The L1 hypothesis of
`r2-g4-ledger-L3` section 1 says: a validated tube holds the true flow from the launch box `B_0` to a
box `B_1`; there is a time `t_1` with `X(t_1) in B_1` and `X(t_1) on S` going **out**; and there is no
outward crossing of `S` in the open interval `(t_0, t_1)`. Hence `z_1 := X(t_1)` is the true
**next-launch state**, `z_1 in B_1`, and `t_1` is the **next outward crossing** after the launch at
`t_0`. The program checks the ordering half (`the_return_box_instant_is_after_the_launch`: `t_0 < t_1`
gives `t_1 > t_0`). The landing on the next crossing is L1's word.

*Two readings, one conclusion.* Under L3's reading, L1 spans one chain step from a launch to the next
(a tube over the whole compact phase), so `B_1` is the box at `t_1` in one step. Under L2's reading,
L1 spans launch to re-entry; then two L1 windows compose, launch → re-entry → next launch, and the
second window's box is `B_1` at `t_1`. Either way, validated integration (L1) produces the box at the
next outward crossing, and `t_1` is the next launch.

**So the lemma's "validated enclosure" is the L1 exit box `B_1`, and the lemma's "next outward
crossing" is `t_1`.** The pair identity is to be read on `B_1`.

## 4. The finite routing at the exit box (proved)

`B` is a box of rational intervals for the three positions. For each pair `p`, the exact rational map
of L4 sections 2 and 7 gives a squared-gap interval `[L_p, U_p]` that contains the true `r_p^2`, with
no square root taken. `route(B, L)` reads only these intervals and returns one of:

* **M1** with a rational margin `m > 0`, if `min_{o != L} L_o - U_L = m > 0`;
* **M2** with the candidate list `{p : L_p <= min_q U_q}`, if some `U_o < L_L`;
* **refine**, otherwise.

`decide(B)` returns the unique nearest pair with a margin, or "undecided" at any tie.

**Lemma 2 (soundness; checked).** For every box `B` that contains the true state at the crossing:

* M1 implies `L` is strictly nearest, with `r_L^2 + m <= r_o^2` for both other pairs
  (`the_strict_test_is_sound`).
* M2 implies `L` is not nearest (`r_o^2 <= U_o < L_L <= r_L^2`), and every pair the box cannot exclude
  from the minimum is listed (`the_not_nearest_test_is_sound`).

The tests are **instant-free**: they read only the state at the crossing, so the same proof is the
soundness of the routing at the re-entry (L4) **and** at the exit box `B_1` (part 5). That is a
corollary of Lemma 2, not a new computation.

**Lemma 3 (a tie is never certified; checked).** If at the crossing the true state ties
`r_L^2 = r_o^2`, then no box passes a strict test either way
(`a_tie_is_never_certified_as_strictly_below`, `..._above`). So `route` returns M2 with the tied
candidates, or refine; never a strict M1 or M2. This is the lemma's "decided unless `r_L` equals the
smallest other gap".

**Lemma 4 (the deciding width is the slack; checked).** If the true slack `r_o^2 - r_L^2 >= delta` and
the two interval half-widths above the true values sum to less than `delta`, the strict test passes
(`a_positive_slack_beyond_the_interval_widths_passes_the_strict_test`). A single coordinate of
half-width `e` gives a squared interval of width `4 dc e`, linear in `e`
(`the_square_interval_width_is_linear_in_the_box_half_width`). So **no uniform `w_0` decides near the
exit tie** — the honest cost, a completeness problem and not a soundness one.

## 5. The resolution: the pair identity is L1 composed with routing

**Theorem (new; `routing_the_return_enclosure_decides_the_next_launch_pair`).** Given the L1 exit box
`B_1` (Lemma 1; its existence is the named `sorry` `validated_return_enclosure_L1`), the routing
`route(B_1, L)` decides the pair identity at the **next launch**:

* **M1**: the launch pair `L` is still strictly nearest at `t_1`, with a rational squared margin
  (Lemma 2, read on `B_1`);
* **M2**: some other pair is strictly below `L` at `t_1`, with the candidate list (Lemma 2);
* **refine**: the box is too wide — a smaller box decides (Lemma 4).

It is **finite** (three interval computations and the tests), **sound for every `B_1`** (Lemma 2),
and **complete off the exit tie** `{r_L(z_1) = min_{o != L} r_o(z_1)}` (Lemmas 2 and 3). This is the
lemma's "output M1 / M2", with "undecided" exactly the exit tie.

**Consequence (r18 is discharged to L1).** The pair identity at the next launch is `L1 ∘ route`: it is
L1's job to produce the box `B_1`, and routing is the finite step proved here. So the previous leaf's
separate `sorry` `next_launch_pair_is_the_s2_conclusion` is **redundant** — it is not a distinct
obligation; it is L1's own completeness, which was already a named `sorry`
(`validated_return_enclosure_L1`). The difference is real: the old `sorry` asserted that *no* finite
test decides the pair, whereas L1's completeness is **provable per input** — for a given rational
start the validated integrator either converges (and then `route` decides, finitely) or reports
failure; only "for every input it converges" is the named gap. The program now carries **five** gaps,
not six: the six-gap version's all-time pair `sorry` is gone, because the finite object it stood for
is the exit-box routing.

**M1 interface (new; `route_M1_is_the_same_inner_pair_on_two_consecutive_launches`).** `route(B_0, L)`
= M1 certifies `L` strictly nearest at the launch `t_0`; `route(B_1, L)` = M1 certifies `L` strictly
nearest at the next launch `t_1`. Together they are exactly node M1's hypothesis, "same inner pair on
consecutive trips", each with a positive rational margin. So the ID certificate **is** the check the
M1 node consumes: the pair identity and the M1 margin are the same object read at two consecutive
launches.

## 6. The single-instant reading, and its exact obstruction

Suppose the certificate has only a box `B` at the re-entry `C` (no tube). `B` fixes `z_C` only up to
its width `w`. The next-launch state is `Phi(z_C)`, with `Phi` the compact-phase map (launch to next
launch). Two facts pin the obstruction:

* **J2.** `R'(z_C) < 0` (inward re-entry) and `R'(z_1) > 0` (outward crossing). So `R' ∘ Phi` takes a
  value of the opposite sign to `R'` at `C`: `Phi` is **not** the identity on `R'`
  (`the_radius_rate_flips_sign_across_the_compact_phase`).
* Therefore a finite-precision box at `C` does not determine `Phi(z_C)`; to decide the next-launch
  pair *from the box alone* one must apply `Phi`, i.e. integrate, i.e. **L1 again**.

So the single-instant reading does not avoid L1; it merely hides it. The lemma is well-posed only with
the tube reading of section 3, and there it is decided. **No reading leaves the pair identity outside
L1.** This is the precise sense in which the previous "N" was an artifact of routing at the wrong
instant.

## 7. The exit tie: codimension 1, rational, never persistent for a rational start

The routing fails exactly at the **exit tie** `{r_L(z_1) = min_{o != L} r_o(z_1)}` — where `L`'s gap at
the next launch ties the smallest other gap.

**Lemma 5 (codimension 1, not a symmetry identity; checked).** The tie is the zero set of the nonzero
polynomial `r_L^2 - r_o^2` in the state. Two exact rational planar states, one on it and one off it,
show it is not identically zero (`the_tie_equation_takes_the_value_zero_and_a_nonzero_value`): on the
state `(0,0),(1,0),(0,1)` the gaps are `1, 1, sqrt 2` and `r_01 = r_02`, and the far state
`(0,0),(1,0),(10,0)` is off it. Hence the tie set is closed, Lebesgue-null and nowhere dense, and it is
not a body-swap symmetry identity. It is the same polynomial at the re-entry and at the exit crossing
(the tests are instant-free).

**A rational state on the route-failure tie (new; checked).** Take `(0,0),(1,0),(0,1)` with launch
pair `01`. Then `r_L^2 = r_01^2 = 1` equals the smallest other gap `r_02^2 = 1`, so the route-failure
tie holds at an **exact rational** configuration. On it the program's `route(..., "01")` returns
`("refine", None)` and `decide` returns `("undecided", None)` (assertions in the program). This is the
lemma's "unless `r_L` equals the smallest other gap", realized on a rational state.

**No persistent tie for a rational start (new; checked, with join J5).** The only **persistent** tie
is the all-gaps-equal (equilateral) shape, where `r_L` equals both other gaps at every crossing, so no
width ever decides and the tie is forced by the full symmetry. For `a = (0,0)`, `b = (1,0)`,
`c = (x, y)` the equal side squares force `x = 1/2` and `y^2 = 3/4`
(`equilateral_pins_the_third_vertex_at_half_the_side_and_height_three_quarters`), and `3/4` is not the
square of a rational (J5). So **no rational configuration is exactly equilateral**, and a rational
start never carries the persistent exit tie: its exit ties, if any, are transversal codimension-1
events. (At an exit tie both tied candidates go to the M2 gate, which reads only the first integrals
`W, L^2` and the masses, so the **admission** is decided even where the identity is not; the gate
`the_m2_gate_is_sufficient` is the named `sorry` for it.)

## 8. Part F: the sharp re-entry floor is `C S^-3/2`, not `C S^-2`

`m1o-reentry-same-pair-gap-floor` (read in full) proves, for a same-pair trip, the sharp floor

    d' = d - C S^-3/2,   C = (4096 sqrt2/3) mu a0^(5/2) (kappa M0)^(-1/2) + o(1),

and refutes `S^-2` by exhibiting planar launches with a gap below `d - c S^-3/2` (Theorem B). Its
proof rests on the hand joins AV (averaging) and PC (passage) and one float run, which is **evidence
only**. I do not re-prove Theorem A or B; I re-derive only the order comparison.

Write `S = t^2` with `t > 1`. Then `S^-3/2 = t^-3` and `S^-2 = t^-4`, and

    t^-3 > t^-4        (the_loss_order_is_sharp_part_one),
    t^4  > t^3         (the_loss_order_is_sharp_part_two).

So the sharp floor lies strictly **below** the refuted one:

    d - C S^-2  >  d - C S^-3/2     for C > 0, S > 1
    (the_S_minus_2_floor_lies_above_the_sharp_floor).

A claimed floor `d - C S^-2` is therefore false for large `S`. This is the lemma's "sharp
`C S^-3/2` (not `S^-2`)".

## 9. Part C: with L2 and L3, P1's launch is a finite chain

`r2-g4-ledger-L2` (read in full): from an enclosure `B(c, w)` at a nearby time `t'`, with H-box,
H-vel, H-label, H-trans (`Y.V/|Y| >= tau`), H-F and H-enc, the crossing state `z*` lies in `B(c, r)`,
`r = w + F(|rho(c)| + w)/tau`, and `mu(c) - L_j r >= u' > 0` gives `z* in A_{u'}`, admitted. A
**finite** `w` suffices whenever the true `mu(z*) > u'`. `r2-g4-ledger-L3` (read in full): a witness of
`k` launches is a **sound** certificate of the past and of the launches being admitted, by induction;
the check is `2k` exact tests; and with a least trip time `tau0 > 0` the chain length obeys
`k <= tot/tau0` (`a_least_trip_time_bounds_the_chain_length`; the count
`two_k_admission_tests_are_finite`).

So **given** L2 and L3, P1's launch is decided by a finite chain: soundness by induction, finiteness by
counting. What L3 does **not** give: existence of a witness for every input (that is T3), any statement
past `t_k`, or that `t_k` is the last outward crossing. The routing of part 4 is the pair identity
consumed at each step — and, by part 5, that same routing is the pair identity at the **next** launch,
so the chain's step and the lemma's object coincide.

## 10. The L4 rational example (concrete)

Masses `1, 1, 1`, `G = 1`, plane `z = 0`, `S = 15` (L4 section 6):

    a = (-8, 0),  a' = (-2/5, -1/150)
    b = ( 8, 0),  b' = ( 2/5, -1/150)
    c = ( 0, 15), c' = ( 0,    1/75)

`r_ab = 16 < r_ca = r_cb = 17`, `R = 15 = S`, `R' = 1/75 + 1/150 = 1/50 > 0`, and
`E = 4/25 + 1/7500 - 1/16 - 2/17 < 0`: the start is an outward launch of `{a,b}`
(`the_rational_start_is_an_outward_launch_of_ab_with_negative_energy`). The leg increases `r_ab` past
`19`, so at the inward re-entry the two equal gaps `r_ca = r_cb` are the two smallest and the launch
pair `{a,b}` is the **largest**
(`at_the_re_entry_the_equal_pair_gaps_are_the_two_smallest`;
`the_isosceles_tie_criterion_is_three_r_squared_against_four_R_squared`). The program runs `route` on
this exact re-entry state and gets **M2 with candidates `02` and `12`**. This is the concrete routing
the lemma needs, and (with part 3) the same routing answers the lemma at the next launch once L1
supplies that box.

## 11. What is proved, and the named sorries

Proved (hand proofs above, given the joins J1-J6):

* **P** (Lemma 2): routing soundness for every box, at any crossing; **Lemma 3**: a tie is never
  certified; **Lemma 4**: the deciding width is the slack and there is no uniform `w_0` near the tie.
  (Checked on the scalar core.)
* **The resolution** (part 5): the next-launch pair identity is `L1 ∘ route`, finite, sound, complete
  off the exit tie; r18 is discharged to L1 with no separate `sorry`; the M1 interface. (Checked.)
* **The exit tie** (part 7): codimension 1, a rational state on the route-failure tie, and no
  persistent tie for a rational start. (Checked, with J5.)
* **F** (part 8): the sharp loss `S^-3/2` exceeds `S^-2` for `S > 1`, so the `S^-2` floor is false.
  (Checked.)
* **C** (part 9): the L3 chain soundness and the least-trip-time length bound. (Checked.)
* The L4 rational launch/re-entry arithmetic and the `route` outputs on three states, including the
  exact route-failure tie. (Checked.)

Named `sorries` (from `--sorries`), each for what it stands for:

1. `validated_return_enclosure_L1` — **the one input the ID certificate needs**: a validated tube
   from the launch box to a box at the next outward crossing, with L1(c). Soundness is L1; the
   completeness constant and termination are textbook (Makino-Berz / Lohner / Moore), not derived.
   r18 adds no second gap.
2. `ode_continuation_and_the_root_is_unique` — L2's ODE continuation and the intermediate value
   theorem (textbook).
3. `the_mean_value_inequality_on_the_ball` — L2's Lipschitz step on the convex ball (from
   `s2-exit-margin-lipschitz`).
4. `m1o_sharp_reentry_floor` — m1o Theorems A/B, the sharp `S^-3/2` floor and the `S^-2` refutation
   (r41). Restated, not re-proved; rests on the hand joins AV and PC and one float run.
5. `the_m2_gate_is_sufficient` — the M2 gate admits (note 107 mechanics, not read). At an exact exit
   tie both tied candidates are gated jointly; the gate reads only masses, `W`, `L^2`.

## 12. Corrected statement

> Let `B_1` be the L1 exit box: a validated enclosure that contains the true state `z_1` at the **next
> outward crossing** `t_1` of `R = S` after a launch of pair `L` at `t_0`, with no outward crossing in
> `(t_0, t_1)`.
>
> 1. **Decided (proved-conditional).** In finitely many exact rational operations, `route(B_1, L)`
>    returns M1 (with a rational squared margin, `L` strictly nearest at `t_1`), or M2 (with every
>    pair that cannot be excluded from the minimum), or refine. It is sound for every `B_1` and
>    complete off the exit tie `{r_L(z_1) = min_{o != L} r_o(z_1)}`, a nonzero polynomial equation,
>    hence a closed codimension-1 nowhere-dense set, not a symmetry identity. The width needed to
>    decide is the true slack, so no uniform width works near the tie.
> 2. **Obligation (reduced to L1).** The next-launch pair identity is `L1 ∘ route`. It is not a
>    separate obligation beyond the L1 return enclosure; the `sorry` `validated_return_enclosure_L1`
>    is the only gap the ID certificate adds.
> 3. **Single-instant reading (obstruction).** With only a box at the re-entry `C`, the next-launch
>    state is `Phi(z_C)` and `Phi` is not the identity (`R'` flips sign), so the box does not decide
>    the pair; the flow (L1) is needed, and the reading reduces to 1.
> 4. **M1 interface.** `route(B_0, L) = M1` and `route(B_1, L) = M1` are node M1's hypothesis, "same
>    inner pair on two consecutive launches".
> 5. **Sharp floor.** The same-pair re-entry gap loss is `C S^-3/2`, sharp; the `S^-2` floor is false
>    for large `S`. (m1o Theorems A/B.)
> 6. **Chain.** With L2 and L3, P1's launch is decided by a finite chain: soundness by induction,
>    finiteness by counting; existence of a witness for every input is T3.

## 13. Residual and interface

* **s2-tail-r18 (ID pair identity).** Discharged to L1: the next-launch pair identity is `L1 ∘
  route`, finite and sound, complete off the exit tie. Not an independent open item.
* **s2-tail-r19 (L2 admission).** Stated from `r2-g4-ledger-L2`; two textbook steps named `sorry`.
* **s2-tail-r20 (L3 finite chain).** Soundness and length bound stated from `r2-g4-ledger-L3`.
* **s2-tail-r41 (m1o floor).** Sharp `C S^-3/2` stated from m1o; the order algebra re-derived.
* **The all-time obligation (T / NB).** That a next launch exists at all, or that every gap stays
  `>= d` in an infinite compact tail, is `spin_floor_for_all_time` / `NB(d, S1)`, node S2's own
  conclusion. It is a **different** obligation from ID: ID is vacuous when there is no next launch,
  and decided by `L1 ∘ route` when there is one. This leaf does not close it.
* **No H dependency.** Parts 1-13 are outside subtree H. Where an outside-H S2 claim would need a
  floor from the polar band (notes 183, 184), that is left to the separate H fleet.

## 14. Summary

* The lemma is **decided**, not merely reduced. Its "validated enclosure" is the L1 return enclosure,
  whose box lies at the **next outward crossing** (L1's word). Routing on that box — the same three
  interval tests as L4 — decides the pair identity at the next launch: finite, sound, complete off the
  exit tie.
* The previous `sorry` `next_launch_pair_is_the_s2_conclusion` is **redundant**; the finite object it
  stood for is the exit-box routing, and the only input is the L1 return enclosure. The ID certificate
  adds no gap beyond `validated_return_enclosure_L1`.
* The exit tie is codimension 1, realized at an exact rational state, and never persistent for a
  rational start (equilateral needs `sqrt 3`).
* The M1 interface is the same routing read at two consecutive launches.
* `strict_closed = false`: the L1 `sorry` and the joins by reading remain.
