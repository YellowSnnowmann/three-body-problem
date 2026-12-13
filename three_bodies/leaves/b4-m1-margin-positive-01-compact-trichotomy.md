# b4-m1-margin-positive-01-compact-trichotomy: the per-start margin equivalence for M1, without H

Serves node M1 outside H and the residual ids **m1-margin-r18** (trichotomy adoption),
**m1-margin-r26** (margin iff diameter) and **m1-margin-r39** (fixed-pair diameter). Group
`m1-margin`. Kind: integration. Program:
[b4-m1-margin-positive-01-compact-trichotomy.chem.py](b4-m1-margin-positive-01-compact-trichotomy.chem.py)
(15 theorems, 6 resting on a named `sorry`, 6 on `assumptions`; `--sorries` lists the six below).

**Status: proved-conditional.** Both directions of the margin equivalence are proved by hand and their
arithmetic checked by chemlean. The one change with content is that **H is not used**: the margin is the
turn sandwich with the diameter bound as the hypothesis, so no `K3`-from-`H` step is needed (section 2).
The dependence is only on quoted inputs, each named `sorry`: the turn sandwich, the turn hypotheses,
Painlevé continuation, "R is largest on a trip at its turn", the upper sandwich side `u <= B_k/(R-r)`,
and the pair bound `r <= P/e`. Nothing here decides M1 for any start, in either direction.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) | **read in full.** The per-start trichotomy and its faults; the `J-margin` step I replace. |
| [r2-g4-ledger-K3-margin-from-diameter-bound.md](r2-g4-ledger-K3-margin-from-diameter-bound.md) | **read in full.** (F3), (F5), direction A and B; the "H sources the diameter bound" point. |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | **read in full.** The Case II escaping start, the refuted note-107 diameter bound, the routing. |
| [c2-m1-a1-margin-iff-bounded-apocentres.md](c2-m1-a1-margin-iff-bounded-apocentres.md) | **read in full.** The sandwich, and the sup-over-turns step (J-time, section 5). |
| [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md) | **read in full.** The two named calculus `sorry`s and the turn hypotheses it rests on; the source of my `S1` and `S2`. |
| [c1-a2-uniform-margin-iff-bounded-with-strict-floor.md](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) | **read in full.** START(S) and RET(S), stated as I state them. |
| [m0-confinement-bound.md](m0-confinement-bound.md) | **read in full.** Part (a), the pair bound `r <= P/e` (`S6`); part (b), diameter from `R`. |
| `three_bodies/the_end_state.chem.py` | **first 90 lines read.** The definition of trips, turns, and `S1`. My `J-max` join is its "R is largest at a turn". |
| `three_bodies/fact_what_is_left.chem.py` | **grep only.** The explicit size `S1 = max(8 rho, 2C/K)`; not re-read past that. |
| [LEAF_B.md](../../LEAF_B.md), [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | read. The node M, the two hard-core verdicts (both "no node closes"). |
| GMPS (arXiv:2207.14351), Chazy classes, McGehee, Herman, KAM, Liouville, Baire | **quoted, not read.** Named for orientation only. Nothing here rests on any of them, and **no H input and no GMPS input is used.** |
| Taylor's formula, the mean-value inequality, the Hessian of `1/abs(z)`, Painlevé continuation | textbook, hand-proved or cited (sections 5, 6); not read from a text. |

## Joins made by reading, and the named sorries

Joins that no program checks (each is a named `sorry` in the program, or a hand step below):

| Join | Name | Statement, and where it is proved |
| --- | --- | --- |
| J-sand | `S1` | At every turn beyond `S1`: `c B_k <= u R <= C B_k`, `c = 275/686`, `C = 345/343`. `b4-m2-transfers-uniform-turn-sandwich` E1/E2. |
| J-hyp | `S2` | At every turn beyond `S1`: `R >= 8 r` and `R >= 2 h^2/(G M)`. `fact_what_is_left`, re-derived in the sandwich leaf section 2. |
| J-cont | `S3` | A motion kept in a compact gap-floor set exists for all `t >= 0` and the flow is continuous. `for_ever_after.only_a_collision_can_end_the_motion`. |
| J-max | `S4` | On a trip (a maximal interval with `R > S1`) the largest `R` is at its turn. `the_end_state`; hand-proved in `c2-m1-a1` section 5. |
| J-f5 | `S5` | `u <= B_k/(R - r)` at every time with `R > r`. Hand from the Jacobi split, `r2-g4-ledger-K3` (F5). |
| J-f3 | `S6` | The nearest-pair gap obeys `r <= P/e`. `m0-confinement-bound` part (a). |
| J-def | — | A turn of the far body is `R' = 0`, `R'' <= 0`, `R >= S1`. A trip is a maximal interval with `R > S1`. |
| J-seq | — | The step from the pointwise sandwich to `sup`, `inf`, `liminf`, `limsup` (section 4). |
| J-tri | — | `d_i, d_j >= R - r` and `R <= max(d_ik, d_jk)` (triangle; hand). |

The two genuine real-analysis facts inside `S1` (the Taylor remainder and the mean-value inequality)
are hand-proved in the sandwich leaf section 3 and are kept as `sorry` there because chemlean has no
rule for an integral remainder or a mean-value inequality. A new rule would be a chemlean pull request,
which this leaf does not make. They are the only analysis inputs; everything else is algebra.

## 1. Setting and statement

`G = 1` (else put `G` in every `B`), masses `m_1, m_2, m_3 > 0`, `E < 0`, `e = -E > 0`,
`NOHIT(d)` (every gap `>= d` for all `t >= 0`). Fix the inner pair `{i, j}` and far body `k`:

    P = m1 m2 + m1 m3 + m2 m3,   M_p = m_i + m_j,   B_k = G m_k M_p,   u = E_pair - E,

with `q = x_j - x_i`, `r = |q|`, `Y = x_k - (m_i x_i + m_j x_j)/M_p`, `R = |Y|`, `h = |Y x Y'|`.
`B_min = min_k B_k`, `B_max = max_k B_k`. `S1 = max(8 rho, 2 C/K)` is the explicit size of
`fact_what_is_left`. `diam(t)` is the largest of the three gaps. Let `J = cl{ phi_t(x) : t >= 0 }`.

**Claim (per start, H-free).** For a fixed-pair `NOHIT(d)` orbit with `E < 0`:

* **(A)** if `D := sup_t diam(t) < infinity`, then `J` is compact and forward invariant, every gap on
  `J` is `>= d`, and at every turn `u >= c B_min / D > 0`, `c = 275/686`;
* **(B)** if there is `u_* > 0` with `u >= u_*` at every turn, and RET holds, and START holds, then
  `R <= S' := max(S1, R(0), P/e + B_max/u_*)` and `diam <= S' + P/e < infinity`.

Here **START** is `R(0) <= S` for the section size `S >= S1` (the start is in the section; equivalently
the term `R(0)` in `S'` is finite), and **RET** is "no final outward leg", stated precisely as: for
every `T` there is `t >= T` with `R(t) <= S1` (so every excursion above `S1` is a trip that ends).
Equivalently `liminf_{t->infinity} R(t) <= S1`. `RET` holds if there are infinitely many launches
through `S1`, and it holds if `R` is bounded. It fails exactly on a final outward leg (node R / P).

So, under RET, **bounded forward diameter is equivalent to a compact forward-invariant `J` with a
uniform gap floor and a uniform positive turn margin**, with explicit constants. The forward direction
uses no extra hypothesis; the converse is `RET` (and `START` for the initial state). This is exactly
residual `m1-margin-r26`, and items (A)/(B) are `m1-margin-r39` and `m1-margin-r18`.

## 2. What is new: H is not used

In `c2-m1-c4` section 2 the step "B implies (i)" ends with a margin from `J-margin`, named there as
`K3`/`K6` Corollary E and flagged as **conditional on H and RETURN**, with the open point "I have not
re-checked that its hypotheses hold on a compact `J`". In `r2-g4-ledger-K3` the same direction is
"a diameter bound gives a margin", and H appears there only as the **source** of the diameter bound
(`D_max`).

Here the diameter bound is the **hypothesis** of direction (A), so H is not invoked at all. The margin
is read off the turn sandwich at the turn directly:

    u >= c B_k / R >= c B_min / R >= c B_min / D,        (A-num)

using `R <= diam <= D` (J-tri, `R <= max(d_ik, d_jk) <= diam`). The sandwich `S1` is pure turn
calculus; it is H-free. So (A) is H-free. This is the whole content of the residual and the reason
the leaf exists. It does **not** assert that any bounded start exists; it states exactly what a positive
per-start certificate must produce: one number `D`, from which `u_* = c B_min / D` follows.

## 3. Direction (A): a bounded diameter gives the compact set and the margin

Let `D = sup_t diam(t) < infinity`.

1. **Existence.** `NOHIT(d)` keeps the motion collision-free for all `t >= 0` (`S3`,
   `only_a_collision_can_end_the_motion`). So `phi_t(x)` is defined for every `t >= 0`.
2. **Compactness.** `diam(t) <= D` bounds the positions (fix a origin at the centre of mass, which is
   at rest: every body is within `D` of every other, hence within a fixed ball). The kinetic energy is
   `U - |E| <= U <= G sum m_a m_b / d` (energy split, `S2`'s setting; `E < 0`, gaps `>= d`), so the
   velocities are bounded. Hence the phase point `phi_t(x)` lies in a compact set for all `t`, and its
   closure `J` is compact.
3. **Forward invariance.** `phi_t` is continuous (`S3`), and `phi_s(phi_t(x)) = phi_{s+t}(x)`, so
   `phi_s(J) = phi_s(cl A) <= cl(phi_s A) <= cl A = J` for `A = {phi_t(x)}`, `s >= 0`.
4. **Gap floor.** The gaps are continuous on the collision-free set and `>= d` on the orbit, so `>= d`
   on `J`. (Chemlean checks only arithmetic; this is the continuity join.)
5. **Margin.** At a turn, `R >= S1 >= 8 r` and `R >= 2 h^2/(G M)` (`S2`), so the sandwich `S1` applies:
   `u >= c B_k / R >= c B_min / R`. With `R <= diam <= D` this is `u >= c B_min / D > 0`, one number
   for every turn in `J`, independent of the turn index and the far body.
   Program: `T3_a_bounded_diameter_gives_the_uniform_turn_margin` (`c B_min <= u R`, `R <= D`,
   `u >= 0`, `D > 0` give `u >= c B_min / D`). []

The pair clause is dropped (as in `c2-m1-c4`): whether the limit orbits of `J` keep the same inner pair
at their turns is not used. `Z_delta` is not used either.

## 4. Direction (B): the margin and RET give the diameter bound

Let `u >= u_* > 0` at every turn, with `u_*` independent of the turn.

1. **Radius at a turn.** At a turn `R >= S1 > r`, so the upper sandwich side `S5` gives
   `u <= B_k/(R - r) <= B_max/(R - r)`. With `u >= u_*`: `R <= r + B_max/u_*`.
   Program: `T4_a_uniform_turn_margin_bounds_the_turn_radius`.
2. **With the pair bound.** `r <= P/e` (`S6`), so `R <= P/e + B_max/u_*` at every turn. Program:
   `T5_the_radius_ceiling_with_the_pair_bound_gives_the_diameter_bound`.
3. **Everywhere.** Put `S' = max(S1, R(0), P/e + B_max/u_*)`. Claim `R(t) <= S'` for all `t`. If not,
   some `t` has `R(t) > S' > S1`; let `(a, b)` be the maximal interval with `R > S1` containing it,
   with `R(a) = S1` (or `a = 0`, and then `R(0) <= S' < R(t)`). On `[a, b]`, `R` attains its maximum
   `M > S1` at an interior critical point, which is a turn (`S4`, J-max). By step 2, `M <= P/e + B_max/u_* <= S'`,
   a contradiction. So `R <= S'` everywhere.
4. **Diameter.** `m0-confinement-bound` part (b): with `R <= S1'` for all `t >= t0`, the diameter is
   less than `S1' + a` for every `a > P/e`. Take `S1' = S'`: `diam <= S' + P/e < infinity`. []

The radius bound uses only the sandwich upper side and `RET` + `START`. If `RET` fails — a final outward
leg with no turn — step 3 has `b = infinity` and `M` need not be a turn, so the argument stops. This is
why `RET` is needed, matching `r2-g4-ledger-K3` section 4 ("B needs RETURN, not STAY").

## 5. All turn types

The sandwich `S1` has two routes to the lower constant (sandwich leaf section 5):

* **apocentre route**, valid at every time with `R'' <= 0`: `u >= (275/686) B_k/R`;
* **spin route**, valid at every far turn (uses only `R >= 8 r`, `R >= 2 h^2/(G M)`):
  `u >= 0.74 B_k/R > (275/686) B_k/R`.

Both need `R >= S1`; both hold at every turn by J-def, so the constant is `c = 275/686` uniformly.

* **Strict apocentre** (`R'' < 0`): both routes apply.
* **Grazing apocentre** (`R'' = 0`): `R'' <= 0` holds, so the apocentre route applies; the spin route
  applies too. A grazing turn is a turn.
* **Plateau** (`R` constant on an interval): every point has `R' = R'' = 0`, so every point is a grazing
  turn; the sandwich applies at each.
* **Three far bodies.** At a turn of far body `k`, the sandwich is `c B_k/R <= u <= C B_k/R` with
  `B_k in [B_min, B_max]`, so `c B_min <= u R <= C B_max` at **every** turn of **every** far body
  (`T2_the_turn_sandwich_is_one_number_pair_for_every_far_body`). Since the inner pair is fixed, the
  far body is fixed too, so `B_k` is actually constant here; the three-valued form is the form node M2
  needs and is kept for that reason.

The constant `c = 275/686 > 0.4008` is not tight (the float edge is near `1/2`; the sandwich leaf
section 4). Only its positivity is used. No float is used in any claim.

## 6. The exhaustive per-start split

**Theorem (trichotomy, per start).** For a fixed-pair `NOHIT(d)` orbit with `E < 0`, exactly one holds:

* **(i)** `limsup_t S(t) < infinity` — bounded diameter; by sections 3 and 4 this is the compact
  forward-invariant `J` with a gap floor and a uniform turn margin;
* **(ii)** `limsup_t S(t) = infinity` and `liminf_t S(t) < infinity` — fixed-pair OS+ (node O);
* **(iii)** `liminf_t S(t) = infinity`, i.e. `S(t) -> infinity` (nodes R and P).

*Proof.* Let `ls = limsup_t S(t)`, `li = liminf_t S(t)` in the extended reals, so `li <= ls` and each
is finite or infinite. The three cases are `ls` finite; `ls` infinite and `li` finite; `li` infinite.
They are exhaustive and exclusive by the four-way truth table of (`ls` finite?, `li` finite?) cut down
by `li <= ls` (which rules out "`ls` finite, `li` infinite"). Program:
`T6_the_forward_orbit_is_exactly_one_of_bounded_oscillatory_or_escaping`. Case (i) is B; (ii) is O;
(iii) is P of the Chazy classification (`c2-m1-c4`; the classification itself is quoted, not read,
and only its limsup/liminf content is used, which is elementary). []

The range of `t` in `sup`/`limsup` is the whole forward orbit; the `J` of (i) is `cl{phi_t(x)}`, which
(by section 3) is compact iff `ls < infinity`. **The "no positive-speed escape" hypothesis** of the
task rules out the part of (iii) decided by node F2: a departure of `k` at positive speed is a
positive-speed escape, and F2 (`general_theorem`) settles it from a finite-time witness. It leaves (ii)
and the zero-speed part of (iii), which is node P. So under fixed pair, `NOHIT`, `E < 0`, and no
positive-speed escape, the orbit is in `B union O union P_0`, with `P_0` the zero-speed escapes.

The assembly is `T7_the_margin_equivalence_and_the_trichotomy_assembled`.

## 7. Frozen Case II: routing before M1

From `m2-frozen-reduces-to-M1`: in Case II (`d > G0` and `2 W d <= m_i m_j`) the note-107 diameter
bound **fails**. That leaf gives an exact rational start, safe for all time, with
`R(t) >= 1 + 3t/2 -> infinity`. So Case II contains an escape with **no** diameter bound.

**Routing.** Before asking M1 for `m1_fixed_pair_diameter`, split Case II by the fate of the far body
`k`:

| Fate of `k` | Route |
| --- | --- |
| final departure at positive speed | **F2** (hit or positive-speed escape) |
| final departure at zero speed (`S -> infinity`, speed `-> 0`) | **P** (recognize the zero-speed escape) |
| no final departure | **M1**: `m1_fixed_pair_diameter` (M1 for the one pair) |

Program: `T8_case_two_routing_sends_escaping_starts_away_from_m1`. The third row is exactly the residual
`m1-margin-r39`; sections 3 and 4 give its content (`sup R_n < infinity` mirrors the margin).

**The note-107 bound must not be used on an escaping start.** The gate (`d > G0` and its inequalities)
holds at the bounded and at the escaping Case II start alike, so "gate true" does not imply "bounded".
Program: `T9_the_note_107_gate_does_not_imply_a_diameter_bound` (a finite model: the gate predicate is
true at a bounded and at an escaping start, so it cannot entail the bound). Applying the note-107
diameter bound to a start the gate accepts but which escapes is unsound — this is the refutation of
`m2-frozen-reduces-to-M1`, and the reason the escaping rows must be split off first.

## 8. What is hand and what is checked

* **Checked exactly by chemlean** (linear/exact arithmetic on numbers, from the pointwise sandwich):
  `T1` the `B_k` are positive; `T2` the sandwich is one number pair for every far body; `T3` direction
  (A) (`u >= c B_min/D`); `T4` direction (B) radius ceiling; `T5` the radius ceiling with the pair
  bound; `T6` the trichotomy; `T7` the assembly; `T8` the Case II routing; `T9` the gate does not
  imply the bound.
* **Hand** (sections 3 to 7): the compactness and forward-invariance steps (continuity joins); the
  maximal-interval argument of section 4 step 3; the sup-over-turns step (J-max); the limsup/liminf
  reading of the trichotomy; the routing table.
* **Named `sorry`s (6)** — all quoted inputs, hand-proved or proved in the cited leaf: `S1` the turn
  sandwich; `S2` the turn hypotheses; `S3` Painlevé continuation and flow continuity; `S4` the trip
  maximum is at its turn; `S5` `u <= B_k/(R-r)`; `S6` `r <= P/e`.
* The two calculus facts underneath `S1` (Taylor remainder, mean-value inequality) are hand-proved in
  the sandwich leaf section 3 and in section 5 of this file's program docstring; chemlean has no rule
  for either, and adding one would be a separate chemlean pull request, not made here.

## 9. What this does and does not do

* **Does.** Removes H from the margin side of M1's per-start statement: (A) is the H-free direction,
  and with (`RET`, `START`) it is an equivalence. Gives the exclusive, exhaustive per-start split and
  the Case II routing, so M1 is asked only for the non-escaping fixed-pair start.
* **Does not.** Decide M1 for any start, rational or real, in either direction. Assert that a bounded
  start exists. Discharge the six quoted inputs. Use H, GMPS, or any source not read.
* The residual `m1-margin-r39` (`m1_fixed_pair_diameter`) stays **open**: sections 3 and 4 say what a
  positive certificate must deliver (one diameter bound `D`, or equivalently one margin `u_*`), and
  section 6 says the negative side is node O (fixed-pair OS+) or node P (zero-speed escape).

## 10. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-01-compact-trichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-01-compact-trichotomy.chem.py
~~~

Exact result: the first prints the `@main` line and
`not finished (15 theorems; resting 6 on sorry, 6 on assumptions)`. `--sorries` lists exactly the six
named sorries: `S1_the_pointwise_turn_sandwich`, `S2_the_turn_hypotheses_beyond_S1`,
`S3_painleve_continuation_and_flow_continuity`, `S4_the_trip_maximum_is_at_its_turn`,
`S5_the_upper_sandwich_side_u_times_R_minus_r`, `S6_the_pair_bound_r_at_most_P_over_e`. No float is
used in any claim. `ruff`/`pytest` and `--sorries` on `general_theorem.chem.py` are the final judge's.
