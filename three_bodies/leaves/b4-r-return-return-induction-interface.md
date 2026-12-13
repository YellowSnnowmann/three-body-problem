# B4-R: the return induction and the RETURN interface

Lemma `b4-r-return-return-induction-interface`. Serves node R and node M0 of
[LEAF_B.md](../../LEAF_B.md) (node R row, node M0 row) and the R-to-t1 join. Kind:
integration. Residual IDs r-return-r22 (t1 induction interface) and r-return-r23
(Ret(S1)). Program: `b4-r-return-return-induction-interface.chem.py` (5 theorems, runs,
no `sorry`; `--sorries` lists nothing).

**Status: proved-conditional.** Two things are shown in full, by hand, with no `sorry`
and no open reduction:

* **(A) the real-state t1 induction.** Theorem A below is the induction of
  [t1-invariant-set-induction](t1-invariant-set-induction.md) section 3, stated with the
  exact interface that node R and node M0 must feed, and proved again here end to end
  (decidable admission, floor per trip, a least trip time, a monotone diameter function, a
  partial return map, and the `tau = infinity` bounded tail). Its four inputs (a) to (d)
  are named hypotheses; the arithmetic of the induction is in the program with no `sorry`.
* **(B) the interface theorem.** Theorem B proves
  `RETURN + exclusion of a final bounded exterior leg ⟹ Ret(S1) and Ret(S1 + a)`,
  where `RETURN` is exactly node R's output `tau(y) < infinity or a bounded floored tail`
  and the exclusion is exactly node M0's output (confinement). Node M0's output is stated
  as the interface the second strategy (the direct arithmetic route to R) must deliver,
  not as a free assumption; section 6 records which part of it is automatic.

The statement as posed is not wrong, but three of its phrases need pinning down; sections
1, 5 and 7 do that. Nothing here proves node R or node M0: it says exactly what each must
give and proves that their stated outputs, together, give the returns that O, t1 and T read.
No rational start is decided. No source outside the repo is used.

## Sources and joins

Sources, all read in this worktree:

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), nodes R, M0, S, M and the "B to the encounter problems" table | read |
| [t1-invariant-set-induction.md](t1-invariant-set-induction.md) and `.chem.py` | read in full; the template (Theorem A, B, sections 1 to 5) |
| [o1-rational-peak-obstruction.md](o1-rational-peak-obstruction.md) | read in full; Claim 1, Theorem A (trichotomy), Lemma B |
| [m0-dichotomy-last-trip.md](m0-dichotomy-last-trip.md) | read in full; the turn/trip split and the opening leg |
| [m0-confinement-bound.md](m0-confinement-bound.md) | read in full; diameter below `S1 + a` |
| [r2-g8-o-finite-cycle-rule.md](r2-g8-o-finite-cycle-rule.md) | read; restated in section 8 |
| [r2-hypotheses-at-later-crossings.md](r2-hypotheses-at-later-crossings.md) | read; what node R needs at later crossings |
| [r2-g1-drift-hyperbolic-and-no-return.md](r2-g1-drift-hyperbolic-and-no-return.md) | read; the `R -> infinity` (escape) corner |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 5 | read; the r-return residual index |
| `the_end_state.chem.py`, `fact_what_is_left.chem.py` | header and the named theorems, read (not re-proved) |

Hand joins (no program checks them), inherited from t1 section "Joins":

* **J-flow.** The flow of an autonomous ODE, its group law `phi_{a+b} = phi_a o phi_b`, and
  "an orbit with all gaps `>= d` on a bounded interval continues" (`only_a_collision_can_
  end_the_motion`). Used at 3.2 below. Textbook; as t1 join 3.
* **J-outer.** Beyond `S1` the far-body distance `R` is `C^2` with `R'' < 0`, and a trip
  that is unbounded in time has `R -> infinity` (F3 of m0-dichotomy, from
  `a_far_body_in_a_bounded_stretch_turns_back`). This is read from `fact_what_is_left`.
* **J-claim1.** o1 Claim 1, `abs(D - R) <= r < a`. Re-proved in section 4 here from the
  energy identity; the energy identity itself (`E = T - U`) is textbook.
* **J-interface.** That node R delivers `(R)` and node M0 delivers `(EX)`, as worded in
  LEAF_B, is a reading. The whole point of this leaf is that those two wordings, made exact
  in section 5, are enough; whether the leaves prove them is not claimed here.

## 1. Setting and conventions

Fix masses `m_i > 0`, gravity `G > 0`, total energy `E < 0`, and hit distance `d > 0`.
`X` is the set of real phase states of energy `E` with the centre of mass at rest; `phi_t`
is the maximal flow. Write `D(t)` for the diameter (the largest of the three gaps) and `r(t)`
for the smallest gap at time `t`. A state is **NOHIT-floored** at `d` when every gap is
`>= d`.

Fix the explicit size `S1` of `fact_what_is_left` (the end-state section). Two facts about
it are read, not re-proved (J-outer):

* Beyond `S1` one body is far, at distance `R` from the mass centre of the other two (a
  strictly nearest pair, gap `r`). A **trip** is a maximal time interval on which `R > S1`.
* A trip bounded above in time ends with `R = S1`; a trip unbounded above in time has
  `R -> infinity` (an escape) and is one P-leg.

Let `a = 2 P / (-E)` with `P = sum_{i<j} m_i m_j` throughout, so `a > P/(-E)`; this is
o1's choice. By o1 Claim 1 (section 4) `abs(D - R) <= r < a` at every time.

**Convention on `R`.** At a tie for the nearest pair, `R` depends on the pick; every
statement below holds for every pick, and the tie times are a set of measure zero in time
(analyticity of the collision-free motion, J-outer). This is m0-confinement-bound's reading.

## 2. The t1 interface: what R, M0, S and M must feed

`K` is a set of real states (the admitted launch states), and for `y` in `K`:

* `tau(y)` in `(0, infinity]` is the time from the launch `y` to the next launch; `tau(y) =
  infinity` when there is no next launch.
* `Phi(y)` in `K`, defined only for `tau(y) < infinity`, is the next launch state.
* `floor(y,[0,t]) >= d` means every gap of `phi_s(y)` is `>= d` for `0 <= s <= t`
  (`[0,tau(y))` when `tau(y) = infinity`).
* `diam(y,[0,t])` is the largest gap of `phi_s(y)` for `0 <= s <= t`.
* `u(y)` is the margin of LEAF_B: the inner-pair energy minus `E` at the launch `y`.

The four inputs, exactly as in t1:

* **(a) Decidable admission.** `chi_K` halts on every rational state and is correct for the
  real set `K`. (A join: `chi_K` decides the true set, not a float neighbour.)
* **(b) Floor and next launch.** For every `y` in `K`, `floor(y,[0,tau(y)]) >= d`; and if
  `tau(y) < infinity` then `phi_{tau(y)}(y) = Phi(y)`. One `d` for all of `K`. This is S1
  (exterior launch) joined to S2 (compact encounter) at the launch.
* **(b2) Least trip time.** There is `tau0 > 0` with `tau(y) >= tau0` for all `y` in `K`.
  (Delivered by R or S from a speed bound; t1 section 4.)
* **(c) Margin and a monotone diameter bound.** There are `u0 > 0` and a nonincreasing
  function `D` on `[u0, infinity)` with `u(y) >= u0` for all `y` in `K` and
  `diam(y,[0,tau(y)]) <= D(u(y))`. (Delivered by M, or by R and M together; D is
  nonincreasing so a larger margin never gives a larger bound.)
* **(d) Invariance.** `Phi` maps its domain into `K`. This carries the margin, since
  `u >= u0` is part of `K`. (M1 and M2 together.)

I keep t1's four corrections to the posed statement: `K` is real (D1), a least trip time is
needed (D2), `Phi` is partial (D3), and one diameter bound per trip is what (c) gives (D4).

## 3. Theorem A (the real-state induction)

Assume (a), (b), (b2), (c), (d). Let `x0` be rational with `chi_K(x0) = true`. Then:

1. the orbit of `x0` exists for all `t >= 0`;
2. **NOHIT:** every gap is `>= d` for all `t >= 0`;
3. **STAY:** every gap is `<= D(u0)` for all `t >= 0`, uniformly in the number of trips;
4. either there is a last launch `y_N` with `tau(y_N) = infinity`, and the orbit is in a
   bounded tail after `t_N`, or there are infinitely many launches and each returns to `K`.

**Proof.** By (a), `y_0 = x0` is in `K`. Define `y_{k+1} = Phi(y_k)` while `tau(y_k) <
infinity`, and stop otherwise. Let `N` be the number of finite trips, `N` in `{0,1,...}`
union `{infinity}`, and set launch times `t_0 = 0`, `t_{k+1} = t_k + tau(y_k)` for
`k < N`.

*Launch agrees with the orbit.* Claim: for every `k <= N`, `phi_{t_k}(x0) = y_k` and the
orbit exists on `[0, t_k]` with floor `>= d`. Induction on `k`. The case `k = 0` is
`phi_0(x0) = x0`. Step: by (b) the flow of `y_k` exists on `[0, tau(y_k)]` with floor
`>= d`; by the group law (J-flow) `phi_{t_k + s}(x0) = phi_s(y_k)` for `s` in
`[0, tau(y_k)]`; so the orbit exists on `[0, t_{k+1}]` with floor `>= d`, and
`phi_{t_{k+1}}(x0) = phi_{tau(y_k)}(y_k) = Phi(y_k) = y_{k+1}` by (b). Done.

*Covering all times.* If `N` is finite, the last launch `y_N` has `tau(y_N) = infinity`; by
(b) its floor is `>= d` on `[0,infinity)`, so the orbit exists on `[t_N, infinity)`; with the
claim it exists on `[0, infinity)`. If `N` is infinite, then `t_k >= k tau0` by (b2), so
`t_k -> infinity` and the intervals `[t_k, t_{k+1}]` cover `[0, infinity)`. (The program:
`the_trips_cover_all_time`.)

*NOHIT and STAY.* Each `t >= 0` lies in some trip; the gap floor there is `d` by (b), which
is item 2. The diameter there is at most `diam(y_k,[0,tau(y_k)]) <= D(u(y_k)) <= D(u0)`,
using `u(y_k) >= u0` and `D` nonincreasing, which is item 3. Items 1 and 4 are the
covering and the launch construction above. QED.

**Remark (why (b2) or a final trip is needed).** Without (b2) and without a final infinite
trip, the trips can add up to a finite time: `tau(y_k) = 2^{-k}` gives `t_k = 2 - 2^{1-k}
< 2`, so the hypotheses say nothing after `t = 2`. This is t1 (D2); the program checks it
(`trip_times_that_halve_add_up_to_less_than_two`). The three-body `K` is not claimed to be
Zeno; only that the stated hypotheses must exclude it.

## 4. Claim 1 of o1, from scratch

**Claim (distance sandwich).** At every time, with any chosen nearest pair of gap `r` and
`R` the third body's distance to the pair centre, `abs(D - R) <= r`, and `r < a`.

*Proof.* `D = max(r, |x_k - x_i|, |x_k - x_j|)` where `k` is the third body. The pair centre
`c` is on the segment `x_i x_j`, so `|c - x_i| <= r` and `|c - x_j| <= r`; the triangle
inequality gives `R - r <= |x_k - x_i| <= R + r` and the same for `j`. Hence
`R - r <= D <= R + r`, that is `abs(D - R) <= r`. For `r < a`: the potential obeys
`U <= P / r`, so from `E = T - U` and `T >= 0` we get `U >= -E`; then `-E <= P / r`, i.e.
`r <= P/(-E) < a`. (The program: `the_diameter_is_within_the_far_distance` and
`the_smallest_gap_is_below_a`.) QED.

**Consequence.** At a time with `R <= S1`, the diameter is `<= S1 + r < S1 + a`. This is the
only bridge between the `R`-section at level `S1` (node R's section) and the diameter
section at level `S1 + a` (o1's `Ret`). (The program:
`the_section_return_bounds_the_diameter`.)

## 5. R's output and M0's output, made exact

**(R) RETURN.** For every launch `y` in `K` reached by the orbit: `tau(y) < infinity`, or the
forward orbit `phi_{[0,infinity)}(y)` is bounded (its diameter is bounded) and floored at
`d` for all `t >= 0`.

This is node R's row: "Force a return or already have a global radius bound. No last outward
leg with no return." The first alternative is an exact return; the second is a global radius
bound, i.e. boundedness without a return.

**(EX) No final bounded exterior leg.** If the orbit has a launch `y` with `tau(y) =
infinity` and bounded floored tail, then `R(t) <= S1` for all `t >= T0` for some `T0`.

This is node M0's row: "No subsequent passage beyond `S1`: prove confinement for all later
times." A "final bounded exterior leg" is a bounded tail with `R > S1` forever; (EX) is its
negation, i.e. confinement at the `S1` level.

**(O) Escape.** A trip unbounded in time has `R -> infinity` and so unbounded diameter.
This is J-outer (m0-dichotomy F3), a dynamical fact from `fact_what_is_left`, not an
interface.

## 6. Theorem B (the interface)

Assume (a), (b), (b2), (c), (d) and (R) and (EX). Let `x0` be rational with
`chi_K(x0) = true`. Then, with `N` the number of finite trips from Theorem A:

1. `N` is infinite or finite (trichotomy of `N`);
2. **Ret at `S1`:** `R(t) <= S1` at arbitrarily large times; and if `N = infinity` the
   launches `t_k -> infinity` have `R(t_k) = S1` exactly (the section is returned to
   infinitely often);
3. **Ret at `S1 + a`:** `D(t) <= S1 + a` at arbitrarily large times.

**Proof.** `N` is a nonnegative integer or `infinity`; that is item 1.

*Case `N = infinity`.* By (b2) the launch times `t_k >= k tau0 -> infinity`. Each `y_k` is a
launch state, and a launch state is at the section: `R(y_k) = S1` for all `k`. So
`R(t_k) = S1` at arbitrarily large times, which is the exact form of item 2. By section 4,
`D(t_k) <= S1 + r < S1 + a`, so `D <= S1 + a` at arbitrarily large times, which is item 3.

*Case `N < infinity`.* The last launch `y_N` has `tau(y_N) = infinity` and a bounded floored
tail by (R) (its second alternative, the first being impossible). By (EX) the tail is
confined: `R(t) <= S1` for all `t >= T0`. Then `R <= S1` at arbitrarily large times, which
is the weak form of item 2, and by section 4 `D(t) <= S1 + r < S1 + a` for all `t >= T0`,
which is item 3. (There is no exact `R = S1` claim here: confinement bounds `R` above, it
does not make the orbit touch the section again.) QED.

**Corollary (node R as a return statement).** If in addition every reachable launch returns,
i.e. `tau(y) < infinity` for all `y` in `K`, then `N = infinity` and the section `R = S1` is
returned to at times `t_k -> infinity`. So `Ret_R(S1)` holds in its strongest form and node R
is a pure return statement, with no global-bound alternative.

**Remark (which part of (EX) is automatic).** (R) already excludes an *unbounded* final leg
(its bounded clause). The content that is *not* automatic is the confinement `R <= S1`: a
bounded floored tail with `R > S1` forever would satisfy (R)'s second clause yet fail item 2.
By (O) such a tail cannot be a single trip unbounded in time (that would have `R ->
infinity`), so it would have to be infinitely many bounded trips above `S1`; (EX) rules this
out. This is exactly node M0's remaining obligation, and it is what the second strategy (the
direct arithmetic route to R) delivers as its global-boundedness branch. This leaf does not
prove the second strategy; it proves that (R) plus its conclusion, made exact, give item 2
and item 3.

## 7. The opening-leg exception

m0-dichotomy F4: the only trip with no turn that is bounded above is one that starts at
`t = 0` with `R(0) > S1` and `R'(0) < 0` — the **opening leg**. It comes in to `R = S1` and
has no turn. On it `R > S1` at `t = 0`, so `x0` is already outside the section and the first
launch is not `y_0 = x0` but `y_1 = Phi(y_0)`.

The exception does not change Theorem A or Theorem B:

* The opening leg is bounded and comes in, so `tau(y_0) < infinity`, and `y_1 = Phi(y_0)` is
  a genuine launch state with `R(y_1) = S1`. The induction of section 3 starts at `y_0` in
  `K` as written; nothing about the opening leg is special except that its state is not
  itself at the section. Item 2 counts returns from `t_1` on, and `t_1 < infinity`.
* At most one trip is an opening leg (F4), so it cannot hide a missing return at every index.
* If `x0` is already at `R <= S1` (the usual admitted start), `y_0 = x0` is itself the first
  section state and there is no exception; the count starts at `t_0 = 0`.

So the "every trip beyond `S1` ends in a turn" of the end state must read "except possibly
the opening leg", or the count must start at the first launch. This is a wording gap in the
end state, not an error, as m0-dichotomy section 5 says.

## 8. Restating o1 and the finite-cycle rule with these hypotheses

If (R) and (EX) are *not* granted, Theorem B is not available, and the return structure has
to reappear as a hypothesis of every downstream statement. This is how o1 and the r2-g8 rule
read then:

* **o1 Lemma B** ("the exact formula") is stated **under `Ret(S1 + a)`**. Its items (a) to
  (e) are equivalent exactly when `Ret(S1 + a)` holds; without it, the case (E) escape makes
  item (c) false (o1 section 4). Theorem B is what discharges `Ret(S1 + a)` from (R) and
  (EX); absent them, `Ret(S1 + a)` is a named hypothesis.
* **The r2-g8 finite-cycle rule** proves its returns (item 3, `Ret(S1 + a)`) from its own
  cycle hypotheses (N1) to (N5), not from R. It is a *different* route to the same section
  return: where Theorem B gets `Ret` from R and M0, the rule gets it from a self-forcing
  itinerary. The two agree on the level: both produce `R = S1` at times `t_k -> infinity`
  and hence `D <= S1 + a` (o1 Claim 1). Either route may be used as the `Ret(S1 + a)`
  hypothesis for o1 Lemma B.

So the interface is used only through the single disequality `R <= S1` at arbitrarily large
times; the rest is the t1 induction, which is route-independent.

## 9. What is shown, what is not

Shown by hand, no `sorry`, no open reduction:

* Theorem A: the real-state t1 induction on (a) to (d).
* Theorem B: `(R) + (EX) ⟹ Ret_R(S1) and Ret_D(S1 + a)`, with the opening-leg exception
  handled.
* The restatements of section 8.

Not shown:

* **(R)** and **(EX)** themselves: these are the open outputs of node R and node M0. (R)
  (no last outward leg with no return) is node R; (EX) (confinement) is node M0, delivered
  by the second strategy. This leaf proves the implication from them, not them.
* **(a) to (d):** the other open inputs (A, S1, S2, M, M1, M2). Named as hypotheses.
* No rational start is decided, and no node is closed. In particular this leaf does not show
  that any `x0` admits, nor that `K` is nonempty beyond the start.

## 10. chemlean

`uv run chemlean three_bodies/leaves/b4-r-return-return-induction-interface.chem.py` prints

    ok (5 theorems; resting 4 on assumptions)

`uv run chemlean --sorries` on the same file lists nothing: the program has no `sorry`. The
five theorems are the arithmetic of sections 3, 4 and 6 in exact rational form: the trip
cover (`the_trips_cover_all_time`), the distance sandwich
(`the_diameter_is_within_the_far_distance`), the energy gap
(`the_smallest_gap_is_below_a`), the section-to-diameter bridge
(`the_section_return_bounds_the_diameter`), and the Zeno alternative
(`trip_times_that_halve_add_up_to_less_than_two`). The real-state flow and the sets `K`,
`Phi` are not modelled; the four theorems that "rest on assumptions" do so only because
their hypotheses ((b2), the energy identity, `R <= S1`, `r < a`) are stated as `given`,
exactly the interface this leaf is about.
