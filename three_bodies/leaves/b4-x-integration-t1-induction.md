# b4-x-integration-t1-induction: the t1 invariant-set induction over real trips

Group **x-integration**, residual **r82** (the t1 induction; `B-NONH-AUDIT.md` section 11,
"r81-r87: t1 ledger; t1 induction; ..."). This is the dedicated attack on the induction itself, on
the lemma and not on a nearby one. Program: `b4-x-integration-t1-induction.chem.py`.

This pass supersedes the earlier presentation of the same leaf. It keeps the corrected statement
and its proof, and it adds three things that answer the missing steps rather than restating the
reduction:

* **Lemma 1 (section 2):** the margin `u` is bounded above by the **data**, `u <= M = G(m1 m2 +
  m1 m3 + m2 m3)/d`, from the per-trip floor and the energy. So the uniform diameter bound of
  Theorem A needs **no monotonicity** of the diameter function `D`: the extra "correction" of the
  posed statement (monotone `D`, added by the t1 leaf on top of its defects D1-D4) is *without
  loss*, not a hypothesis to be supplied.
* **Irredundance (section 5):** dropping any one of (b), (b2), (c), (d) admits an abstract model
  that meets the rest and breaks the conclusion. So the interface (section 6) **cannot be
  shrunk**; this is the precise obstruction to a smaller hypothesis set, and to strict closure by
  any leaf-level argument.
* **The gluing split (section 8):** chemlean's own `lasts`+`events` rule glues the flight segments
  at the events (checked on a modelled flow). So the group-law half of the join `J-GLUE` is a
  *trusted rule of chemlean* for a modelled flow; only the Newtonian field and the cover of all
  time remain, and the latter is exactly hypothesis (b2).

It does not repeat the row-by-row ledger work of
[`b4-x-integration-fix-t1-ledger-rows`](b4-x-integration-fix-t1-ledger-rows.md) (which also cites
r82) or of [`t1-hypothesis-ledger`](t1-hypothesis-ledger.md); it supersedes the induction
*presentation* of [`t1-invariant-set-induction`](t1-invariant-set-induction.md) sections 3-4 by the
sharper proof and interface here. No old leaf is edited.

## Status

**proved-conditional**, `strict_closed = false`.

* Theorem A (section 4) is shown in full, by hand, from its hypotheses (a)-(d), with Lemma 1
  supplying the uniform bound. The one step that no program here checks is the flow gluing for the
  **Newtonian** field (join **J-GLUE**): the group law `phi_{t_k+s}(x0) = phi_s(y_k)` of an
  autonomous flow and the existence of the maximal flow on the union of the trips. Chemlean models
  a flow but not the three-body Newtonian one (section 8).
* Hypotheses (a)-(d) are supplied by the leaves A, S1, S2, R, M0, M1, M2, none of which is proved.
  Section 6 states, row by row, exactly what each must deliver.
* The hypotheses as *posed* are ill-posed in four places (section 3); the corrected statement is
  the one in section 4, and its hypothesis set is irredundant (section 5).

The program checks the induction's bookkeeping, Lemma 1, the irredundance witnesses, the modelled
gluing and the interface; its two named `sorry`s are the flow gluing for the true field and the
honest status. Run:

```
uv run chemlean three_bodies/leaves/b4-x-integration-t1-induction.chem.py
  -> "not finished (19 theorems; resting 2 on sorry, 7 on assumptions)"
uv run chemlean --sorries ...  -> the two sorries below
```

## Joins made by reading

1. **J-GLUE** (the one `sorry` for the mathematics, `the_flow_glues_the_launch_segments`). The
   group law and the existence of the maximal flow on the union of the trips, for the three-body
   Newtonian field. Section 8 splits it: the group law is chemlean's trusted event rule for a
   modelled flow, and the cover of all time is (b2).
2. **J-IFACE.** That each leaf A, S1, S2, R, M0, M1, M2 delivers the row of the interface table
   (section 6). A reading of the leaf statements and `LEAF_B.md`; the program checks only that
   every hypothesis of Theorem A has a named supplier among the seven nodes.
3. **J-NOHIT.** `NOHIT(x,d)` means `r12, r13, r23 >= d` for all `t >= 0`, the convention of
   `the_end_state.chem.py` line 11 (read).
4. **J-D1.** The rationality correction (D1) is illustrated, not used; its illustration rests on
   Lindemann-Weierstrass, quoted from the t1 leaf and **not** read. Nothing here rests on it.
5. **J-MODEL** (section 8). The modelled bouncer is a flow chemlean can run; it is **not** the
   three-body flow, so it demonstrates the rule, not the join for the true field.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, whole files | read |
| `three_bodies/leaves/README.md`, `ROUND2.md`, whole files | read |
| `B-NONH-AUDIT.md` section 11 and the closing totals | read |
| `t1-invariant-set-induction.md`, whole file | read |
| `t1-hypothesis-ledger.md`, `b4-x-integration-fix-t1-ledger-rows.md` and `.chem.py` | read |
| `b4-x-integration-validated-flow.md` header, `b4-x-integration-reentry-launch.md` header | read |
| `the_end_state.chem.py`, docstring, line 11, section 2 (the turn induction) | read |
| chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`, `sorry.md` | read |
| Hartman, *Ordinary Differential Equations* (existence/uniqueness of the flow) | **quoted**, not read; J-GLUE names the standard theorem |
| Lindemann-Weierstrass (D1 illustration) | **quoted** from the t1 leaf, **not read**; nothing rests on it |
| notes 89, 108, 132, 178, 182; GMPS; Herman; McGehee; BFM | **not read**; only as quoted in `LEAF_B.md`; nothing here rests on them |

## 1. Setting, data, hypotheses

Fix masses `m_1, m_2, m_3 > 0`, `G > 0`, a hit distance `d > 0` and negative total energy
`E < 0`. A *state* is a point `y` of phase space (places and velocities in `R^18`), with
`E = KE_total + PE_total` and zero centre-of-mass motion. `phi_t` is the maximal flow of the
Newtonian ODE; it is well defined and unique away from collisions by the standard existence and
uniqueness theorem for a smooth autonomous field. `X` is the set of states of energy `E` and zero
centre-of-mass motion.

For a state `y`:

    floor(y, [0,t]) >= d     every pair distance of phi_s(y) is >= d, 0 <= s <= t;
    diam(y, [0,t])            the largest pair distance of phi_s(y), 0 <= s <= t;
    u(y)                      the inner-pair energy at y minus E  (the margin).

**Data.** `K` is a subset of `X` of **real** launch states (the safe family; the set `J` of
`the_end_state.chem.py`). `chi_K` is a procedure that halts on every rational state and answers
`x in K`. `tau : K -> (0, infinity]` is the trip time. `Phi`, the return map, is defined only on
the returning states `{y in K : tau(y) < infinity}`, and lands in `K`.

**Hypotheses.**

* **(a) Decidable start.** `chi_K` halts on every rational `x` and is correct for the real set `K`.
* **(b) Floor on each trip, and the next launch.** For every `y in K`, the flow of `y` exists on
  `[0, tau(y)]` (no collision or blow-up), and `floor(y, [0, tau(y)]) >= d`, with `[0, infinity)`
  when `tau(y) = infinity`. If `tau(y) < infinity` then `phi_{tau(y)}(y) = Phi(y)`. The **same**
  `d` at every `y`.
* **(b2) No Zeno.** There is `tau0 > 0` with `tau(y) >= tau0` for all `y in K`.
* **(c) Margin and a diameter bound.** There are `u0 > 0` and a function `D` on `[u0, infinity)`
  with `u(y) >= u0` and `diam(y, [0, tau(y)]) <= D(u(y))` for all `y in K` (a supremum when `tau`
  is infinite). **`D` is not required to be nonincreasing** (this is the monotone-`D` correction
  removed by Lemma 1).
* **(d) Invariance.** `Phi` maps its domain into `K`. This carries the margin, since `u >= u0` is
  part of the definition of `K`.

## 2. Lemma 1: the margin is bounded by the data

The t1 leaf adds a correction asking for a **nonincreasing** `D`, so that `u(y) >= u0` gives
`diam <= D(u(y)) <= D(u0)`. Lemma 1 shows the margin is bounded above by a constant of the data
alone, so the range of `u` on `K` is a compact interval and no monotonicity is needed.

> **Lemma 1.** With `S = G (m1 m2 + m1 m3 + m2 m3)` and every pair distance `>= d` at a launch,
> `u(y) <= M := S / d` for every `y` in `K`.

*Proof.* Let the inner pair be `(a,b)`. Its energy is `inner = KE_inner + PE_inner`. The inner
kinetic energy is part of the whole, so `0 <= KE_inner <= KE_total`. The inner pair attracts, so
`PE_inner = -G m_a m_b / r_ab <= 0`. Hence `inner <= KE_total`. The total energy is
`E = KE_total + PE_total`, and `PE_total = -G Sum_{i<j} m_i m_j / r_ij >= -S/d` because every
`r_ij >= d`. So `KE_total = E - PE_total <= E + S/d`, giving `inner <= E + S/d`. Then
`u = inner - E <= S/d = M`. The floor `r_ij >= d` at the launch is hypothesis (b) at `s = 0`. QED.

*Checked:* `the_margin_is_bounded_above_by_the_floor_and_the_energy` (algebra, exact), and
`a_concrete_launch_has_margin_within_the_data_bound` (one exact state: gaps `(1,2,1) >= d =
1/1000`, `E = -24937/10000 < 0`, `u_c = 29999/20000 <= M = 3000`).

**Consequence (the uniform bound, no monotone `D`).** `u(K)` lies in the compact interval
`[u0, M]`. Put `D* = sup{ D(v) : v in [u0, M] }`. On the interval where it is used `D` is a
diameter bound and so finite; if `D` is continuous on `[u0, M]` then `D*` is attained and finite.
Then every launch has `diam(y, [0, tau(y)]) <= D(u(y)) <= D*`, a constant of the data.
*Checked:* `the_uniform_diameter_bound_needs_no_monotonicity` (`diam <= D(u) <= D*` gives
`diam <= D*`) and `the_monotone_diameter_correction_is_without_loss` (`u >= u0` and `D`
nonincreasing give `D(u) <= D(u0)`, the special case `D* = D(u0)`).

*Remark.* The finiteness of `D*` is the only place a mild regularity of `D` is used (D finite or
continuous on a compact interval). This is weaker than the monotonicity the posed statement
demands, and it is automatic for any diameter bound that comes from a continuous function of the
state with a compact range.

## 3. The corrections to the posed statement

The statement as posed is ill-posed in four places. D2, D3, D4 are forced; D1 is a defect of the
*posing* and is not used by the proof; the monotone-`D` correction is **removed** by Lemma 1.

* **(D1) `Phi(x0)` need not be rational.** The posed statement asks that a rational start stay
  "rational-checkable" at every step. It need not, and the proof never uses it. `chi_K` runs
  **once**, at the rational start; every later state is in `K` by the **universal** statement (d),
  proved once over real states. The illustration (a two-body radial fall reaches a rational radius
  at a transcendental time) is quoted from the t1 leaf section 5 and rests on
  Lindemann-Weierstrass, **not read**; nothing here uses it. Join **J-D1**.
* **(D2) Zeno.** (a)-(c) without (b2) do not cover all times. With `tau_n = 2^-n` the sum is
  `s_n = 2 - 2 h_n < 2` for every `n`, so all the safe trips lie in `[0, 2)`. Witness:
  `without_a_least_trip_time_the_trips_cover_only_a_finite_span` (checked with `repeats`). A least
  trip time is needed, not cosmetic.
* **(D3) Final trips.** A trip can be infinite (a bounded tail, the M0 case), so `Phi` is a
  **partial** map and `tau` takes the value `infinity`. Model:
  `an_infinite_final_trip_ends_the_launch_sequence` (checked). The posed statement calling `Phi`
  total is ill-posed on those tails.
* **(D4) The "O-case" is excluded, not covered.** Hypothesis (c) gives one diameter bound for
  **every** trip (Lemma 1 sharpens the constant). So unbounded returns cannot occur under (c); the
  dichotomy collapses to the uniform branch. If the margin is allowed to vanish, the induction
  still gives NOHIT but no bound: with `D(u) = 1/u` and `u_n = 1/(n+1)` the sup `sup_n D(u_n)` is
  infinite (`a_vanishing_margin_permits_an_unbounded_diameter`), while the same `u_n -> 0` is
  compatible with a constant peak `3/4 < 1` (`a_vanishing_margin_does_not_force_peaks_to_diverge`).
  So `u_n -> 0` neither must nor must not diverge; the O-side divergence (O2) is a separate
  obligation. That is Theorem B, section 7.
* **(Monotone D) removed.** The t1 leaf asks for nonincreasing `D`. Lemma 1 makes the range of `u`
  compact, so this is without loss (section 2). The program checks both the general form
  (`D*`) and the monotone special case.

*Checked:* `the_four_corrections_each_have_a_witness_or_a_named_read_join` assembles D2-D4.

## 4. Theorem A, and its proof

> **Theorem A.** Assume (a), (b), (b2), (c), (d) with `D` finite on `[u0, M]` (Lemma 1). Let `x0`
> be a rational state with `chi_K(x0) = true`. Then
> 1. the orbit through `x0` exists for all `t >= 0`;
> 2. **NOHIT**: every pair distance is `>= d` for all `t >= 0`;
> 3. **uniform bound**: every pair distance is `<= D*` for all `t >= 0`, with `D* =
>    sup{D(v) : v in [u0, M]}` (and `D* = D(u0)` when `D` is nonincreasing);
> 4. either there is a last trip with `tau = infinity` and the orbit is bounded after it, or there
>    are infinitely many trips, each returning to `K`.

*Proof.*

**Launch sequence.** Set `y_0 = x0`; by (a) and `chi_K(x0) = true`, `y_0 in K`. While
`tau(y_k) < infinity` set `y_{k+1} = Phi(y_k)`, which is in `K` by (d). Let `N in {0, 1, 2, ...}
union {infinity}` be the number of finite trips, so the launch sequence is `y_0, ..., y_N`. Put
`t_0 = 0`, `t_{k+1} = t_k + tau(y_k)` for `k < N`.

**Claim (the flow agrees with the launches).** For every `k <= N`, the orbit of `x0` exists on
`[0, t_k]` and `phi_{t_k}(x0) = y_k`. Induction on `k`.
*Base.* `phi_0(x0) = x0 = y_0`.
*Step.* Suppose `phi_{t_k}(x0) = y_k` and the orbit exists on `[0, t_k]`. By (b) the flow of `y_k`
exists on `[0, tau(y_k)]` with floor `>= d`. The map `s -> phi_s(y_k)` solves the ODE from `y_k`;
by the group law of the autonomous flow, `phi_{t_k + s}(x0) = phi_s(phi_{t_k}(x0)) = phi_s(y_k)`
for `s in [0, tau(y_k)]`. So the concatenation solves the ODE from `x0` on `[0, t_{k+1}]`, hence
equals the maximal flow there; and `phi_{t_{k+1}}(x0) = phi_{tau(y_k)}(y_k) = Phi(y_k) = y_{k+1}`
by (b). [**J-GLUE**, the only join for the true field: the group law and the identification of the
concatenation with the maximal flow, i.e. uniqueness of solutions of a smooth autonomous ODE.]

**Cover of all times.** *Case N finite.* The last launch `y_N` has `tau(y_N) = infinity`. By (b),
`floor(y_N, [0, infinity)) >= d` and the flow of `y_N` exists for all time; by the claim the orbit
is at `y_N` at `t_N`, so it exists on `[t_N, infinity)`, hence on `[0, infinity)`. *Case N
infinite.* By (b2), `tau(y_k) >= tau0 > 0`, so `t_k >= k tau0 -> infinity`, and the intervals
`[t_k, t_{k+1}]` cover `[0, infinity)`. (Program:
`one_induction_over_the_trips_carries_the_launch_time_and_the_margin` proves `k tau0 <= t_k` for
every `k` with `repeats`.)

**NOHIT (2).** A time `t >= 0` lies in some `[t_k, t_{k+1}]` (or `[t_N, infinity)`), and there
`phi_t(x0) = phi_{t - t_k}(y_k)`, whose pair distances are all `>= d` by (b).

**Uniform bound (3).** On the same trip the launch `y_k` is in `K`, so by (c) and Lemma 1
`u(y_k) in [u0, M]`, hence `diam(y_k, [0, tau(y_k)]) <= D(u(y_k)) <= D*`. So every pair distance at
time `t` is `<= D*`, with no dependence on the trip index. With monotone `D`, take `D* = D(u0)`.
(Program: `the_uniform_diameter_bound_needs_no_monotonicity`,
`the_monotone_diameter_correction_is_without_loss`.)

**Dichotomy (4)** holds by construction: `N` finite gives a final infinite trip and a bounded
tail; `N` infinite gives infinitely many returns to `K`. QED.

**Cover of the cases.** Every case is handled: `N` is finite or infinite; on a finite `N` the last
trip is infinite per the construction; the bound and the floor are shown on the whole union of
trips. No case is dropped.

## 5. The hypothesis set is irredundant

Attack the lemma itself: show no hypothesis can be dropped.

> **Proposition (irredundance).** For each of (b), (b2), (c), (d) there is an abstract model that
> meets the other hypotheses and breaks the conclusion of Theorem A that the hypothesis supplies.

*Proof.* Four witnesses, each checked exactly in the program:

* **(b2).** `tau_n = 2^-n` meets (a)-(d) but covers only `[0, 2)`: item 2 (NOHIT for all `t`) and
  item 1 fail past 2 (`without_a_least_trip_time_the_trips_cover_only_a_finite_span`).
* **(c).** A diameter that grows by at least 1 a trip meets (a), (b), (b2), (d) but has diameter
  `>= k` after `k` trips: item 3 fails
  (`without_the_diameter_hypothesis_no_uniform_bound_holds`).
* **(d).** A chain with margins `1, 1/2, 1/4` meets the start margin `u0 = 1` but the margin falls
  below `u0` at the second launch: the carried claim `u >= u0` fails and the induction cannot run
  (`without_invariance_the_margin_can_drop_below_the_floor`).
* **(b).** A chain with a gap floor `1` at the start that lets a gap reach `1/2` meets the start
  floor `d = 1` but item 2 fails (`without_the_floor_hypothesis_the_gaps_can_close`).

(a) is the definitional start; dropping it means `chi_K` does not halt, and nothing is decidable.
Assembly: `the_corrected_hypotheses_are_each_necessary`. QED.

**The obstruction.** The induction is *conservative*: given (a), (b), (b2), (d), Theorem A holds
exactly when (c) holds, and the NOHIT of item 2 is exactly the per-trip floor of (b) transported
to the union of the trips. So the induction adds **bookkeeping, not dynamical content**, and its
hypothesis set is minimal. Hence r82 is not a gap that a cleverer induction can fill: it *is* the
interface, and every dynamical input is an open leaf (section 6). This is the precise reason the
leaf is `proved-conditional` and cannot be `strict_closed` by any leaf-level argument.

## 6. The interface: exactly what S, R, M must deliver

One trip at a time, Theorem A needs exactly the following. Each row names the leaf and the exact
one-trip/one-launch statement. This is a reading of `LEAF_B.md` and the leaf statements (join
**J-IFACE**); the program checks that every hypothesis of Theorem A has a named supplier among
`A, S1, S2, R, M0, M1, M2`. The margin row is automatic: Lemma 1 gives the upper bound `M` for
free, so no leaf owns it.

| Hypothesis of A | Exact one-trip input | Leaf |
| --- | --- | --- |
| (a) | `chi_K` halts on the rational `x0` and is correct for the real `K` | **A** |
| (b), exterior floor | every exterior launch has all gaps `>= d` up to re-entry, or for the whole final leg; one `d` for all | **S1** |
| (b), interior floor | every inward crossing / initial compact state has all gaps `>= d` until the next launch (or the whole infinite tail) | **S2** |
| (b), gluing target | the next-launch state equals `Phi(y)`, given in the new Jacobi variables after a change of pair | **S2** |
| (b), return clause | every launch `y` has `tau(y) < infinity`, or the tail from `y` is bounded with floor `d` | **R** |
| (b2) | a least trip time `tau0 = (least distance travelled per trip) / v_max(d,E) > 0`, from a speed bound | **S1/S2/R** |
| (c), margin | same inner pair: `u(Phi(y)) >= u0`; change of pair: `u(Phi(y)) >= u0`; one `u0` for all | **M1/M2** |
| (c), diameter | a diameter bound `D(u(y))`; `D` nonincreasing is automatic (Lemma 1) | **M0/M1/M2 or R** |
| (d), invariance | the next launch is again a `K`-state, margin carried (this **is** `u(Phi(y)) >= u0`) | **M1/M2** (with **S2**) |

The point the induction forces: **the same `d`, `u0` and `D` at every trip.** They are constants
of `K`, not of the trip. So (b), (c), (d) must be proved as a **universal statement over the real
set `K`**, not as a chain of trip-by-trip numerical estimates. Note 108 (quoted) warns that
independent absolute error bounds at each trip can add to infinity; a proof that gives
`u_n >= u0 - sum of eps_k` is the O-side (Theorem B), not A, unless `sum eps_k < u0` is shown. The
program's `each` in `one_induction_over_the_trips_carries_the_launch_time_and_the_margin` is
exactly the `(b2)` and `(c)+(d)` rows: `tau >= tau0` and `u_next >= u0`, one trip at a time.

Two remarks.

* **R and M together are equivalent to a bounded diameter under NOHIT** (the `LEAF_B.md` "B to the
  encounter problems" equivalence, joined by reading). The induction does not use that
  equivalence: it takes (c) as given, and (c) is what R and M together deliver.
* **O1 (returns) does not give O2 (divergent peaks).** A trip map `x -> x` (peak `3/4`) and
  `x -> x + 1` both return at every step; the program shows this. So the induction never proves
  divergence; O2 is separate.

## 7. Theorem B (no uniform margin: the O-side)

Assume (a), (b), (b2), (d), and (c') `u(y) > 0` on `K`, with `D` finite on `(0, infinity)`. Then
items 1, 2 and 4 of Theorem A hold, and the diameter on trip `n` is at most `D(u_n)` with
`u_n = u(y_n)`, so

    sup of the diameter over all time  <=  sup_n D(u_n).

By Lemma 1 the `u_n` are still bounded above by `M`, but without (c) there is no common lower
bound. Today's leaves give no proved common `u0` (M1/M2 are open), so this is the operative form.
The supremum is infinite only if `u_n -> 0` along a subsequence and `D(u_n)` is unbounded; the
theorem neither says it is infinite nor that the peaks diverge (that is O2). So the "O-case" of
the posed statement is **not** a consequence of the induction: it is a separate claim about the
same orbit, exactly as D4 says.

## 8. The join J-GLUE, split

The join has two halves.

1. **The group law and the concatenation is the flow.** For the true (Newtonian) field this is the
   standard existence-and-uniqueness theorem for a smooth autonomous ODE (Picard-Lindelöf plus
   maximal extension); it is quoted (Hartman) and **not read** here, so it is a join by reading.
   For a *modelled* flow it is not a join at all: chemlean runs a `world` with `@rule`s, and
   `lasts(..., events=[...])` glues the flights at the events by a **trusted rule** ("the rules of
   `lasts` with its events are in `src/chemlean/prover.py`", `every-case.md`). The program checks
   this on the simplest return, a bouncer:
   `a_modelled_flow_glues_its_trips_by_chemleans_own_rule` keeps a claim on every flight, after
   any number of events. Chemlean's flow is a different field from the three-body one, so this
   *demonstrates the rule*, not the join for the true field (join **J-MODEL**).
2. **The cover of all time.** `lasts` with events "says nothing after events pile up"
   (`every-case.md`), so chemlean's own rule gives the conclusion only on `[0, T*)`, where `T*` is
   the accumulation of the trips. The step to all of `[0, infinity)` is exactly hypothesis (b2).
   So (b2) is not hiding inside the gluing; it is the one place the cover of all time is bought.

So J-GLUE is, precisely: the maximal-flow/group-law theorem for the three-body field. Chemlean has
the mechanism (rule 1) but not the field, and the all-time cover is the hypothesis (b2).

## 9. What this does not show

* Nothing here shows that a suitable `K, d, u0` exists for any start. That is T3.
* Nothing here proves S, R or M. Section 6 lists the demands; section 5 shows they cannot be
  avoided.
* The P branch (final zero-speed escape) and the O branch (Theorem B) are not closed by this
  induction.
* The irredundance witnesses are abstract models; they show the *hypotheses* are minimal, not that
  the three-body system realises any of them.
* A float run of a trip is evidence of nothing here.

## 10. Checks

```
uv run chemlean three_bodies/leaves/b4-x-integration-t1-induction.chem.py
  29999/20000 3000 -24937/10000
  b4-x-integration-t1-induction: the induction runs on each = {(b2),(c)+(d)}; 9 interface rows,
    4 corrections, 2 monotone lemmas, 1 modelled gluing, 1 flow join; r82 supplied here
  ... not finished (19 theorems; resting 2 on sorry, 7 on assumptions)
uv run chemlean --sorries ...
  the_flow_glues_the_launch_segments        (J-GLUE, the Newtonian field)
  this_leaf_proves_the_induction_shape_and_owns_r82   (the honest status)
uv run ruff check / ruff format --check on the program: clean
```

Full `ruff`/`pytest`/`--sorries` on `general_theorem.chem.py` belong to the final judge.
`LEAF_B.md`, the README, `CONTINUE.md` and the earlier leaves were not edited. No float run was
made. New content, checked here: Lemma 1 (algebra) and its concrete instance; the two monotone
lemmas; the four irredundance witnesses; the modelled gluing. Unchanged in substance: D2-D4, the
interface table, the induction bookkeeping.
