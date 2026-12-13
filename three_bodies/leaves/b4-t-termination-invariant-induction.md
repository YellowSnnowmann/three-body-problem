# b4-t-termination-invariant-induction: the invariant-set (trip) induction over real states

Node **T** of [`LEAF_B.md`](../../LEAF_B.md), residual **`t-termination-r19`** ("invariant-set
induction"; [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 10, "r17-r19"). Program:
[b4-t-termination-invariant-induction.chem.py](b4-t-termination-invariant-induction.chem.py).
Kind: the induction itself, and the two steps that were still joins.

## Status

**proved-conditional**, `strict_closed = false`.

* **Theorem A (section 5) is shown in full, by hand, from its hypotheses (a)-(d).** It is the t1
  invariant-set induction: a rational start accepted by `chi_K` has an orbit for all `t`, the
  distance floor `d` at every time, and the uniform diameter bound `D(u0)`.
* **The flow gluing is now proved by hand, and reduced to its minimal input (section 6).** The
  earlier version left `J-GLUE` as "the group law `phi_{t_k+s}(x0) = phi_s(y_k)` of an autonomous
  flow and the existence of the maximal flow on the union of the trips". That is stronger than the
  proof needs. This pass proves, by an elementary hand lemma (Lemma 6.1), that the gluing needs
  **no group law and no uniqueness**: at a launch the two-sided rate is the one number `F(y_k)`,
  because both pieces solve the same field, so C^1 pieces that agree in value join into one C^1
  solution. The group-law/uniqueness form used by
  [`b4-x-integration-t1-induction`](b4-x-integration-t1-induction.md) section 8 and by the earlier
  version of this leaf is not required. The residual input is only that the Newtonian field is a
  single function of the state (autonomous) and continuous away from collisions -- definitional
  properties of the field. The program records Lemma 6.1 as a `sorry` only because chemlean has no
  type for a C^1 curve or a flow; the step itself is shown, not asserted.
* **The cover of all time is exactly a hypothesis, not hidden in the gluing (section 2).** Without
  a least trip time the launch times can converge (`tau_n = 2^-n`, sum `< 2`): Zeno. The condition
  the cover needs is that the launch times diverge; `(b2)` is a sufficient uniform form.
* Hypotheses (a)-(d) are the leaves A, S1, S2, R, M0, M1, M2, none proved here. They are
  **hypotheses**, not `sorry`s: this leaf proves the implication `(a)-(d) => Theorem A`, and
  section 7 says exactly what each leaf must deliver. This open interface is the reason the leaf is
  `proved-conditional`: it does not prove its own hypotheses.

The program checks the induction, the cover, the **concatenation algebra** (a theorem resting on
nothing but its own numbers), the uniform diameter step, both halves of the Zeno exclusion, the
launch-sequence model and a modelled row of flights. Its two `sorry`s are the elementary gluing for
the true field (proved by hand here, section 6) and the honest status. Exact output:

```
b4-t-termination-invariant-induction: induction carries T >= k tau0 and u >= u0 (k trips);
segments glue into one motion with one rate (no group law, no uniqueness); uniform diameter
diam <= D(u0); Zeno excluded with (b2), and possible without it
... not finished (9 theorems; resting 2 on sorry, 4 on assumptions)
uv run chemlean --sorries ...  -> the two sorries below
```

The four "on assumptions" are exactly the `each`/`given` inputs of the interface: two for the
induction (`tau >= tau0`, `u_next >= u0`) and two for the diameter step (`D` nonincreasing, `u >=
u0`). The `lasts` model rests on its own `given`/`throughout`/event condition, as a model must.

## Joins made by reading, and sources

No program checks the following. Each is a hand argument and is named in the text.

1. **J-GLUE** (section 6). The per-trip solution curves of the true Newtonian field join into one
   C^1 all-time solution. This is **shown by hand (Lemma 6.1)**, from two facts: the field is a
   single function of the state (autonomy), and C^1 pieces that agree in value join into a C^1
   piece. The program cannot check it and records it as a `sorry`: chemlean has no C^1 curves, no
   flow on a state space and no event times. It is a hand step whose content is now elementary, but
   it is not a program result, so `strict_closed` stays false. The join J-AUT (the field is
   autonomous and continuous) is the only external input, and it is definitional.
2. **J-IFACE** (section 7). That the leaves S, R, M (and A) deliver hypotheses (a)-(d) as worded is
   a join by reading of `LEAF_B.md` and the leaf statements.
3. **J-NOHIT** (section 1). `NOHIT(d)` means every pair distance is at least `d` at every
   `t >= 0`. Repo convention (`the_end_state.chem.py` line 11, `r12, r13, r23 >= d`), quoted via
   the leaves, not re-read here.
4. **J-ZENO** (section 4). An abstract system `(K, chi_K, Phi, d, u, D)` meeting (a), (b), (c), (d)
   but not `(b2)`, with trip times `tau_n = 2^-n`, exists. Built by hand.
5. **J-D1** (section 3). `chi_K` runs **once**, at the rational start; no later state need be
   rational. Illustration only; the proof never uses rationality after step 0.
6. **J-AUT** (section 6). The Newtonian field is a single function of the state, `F = F(x)`
   (autonomous) and smooth away from collisions. Definitional. It is what lets hypothesis (b)
   say "the flow of `y`" with no launch time, and it gives the one number `F(y_k)` at a launch.
7. **J-MODEL** (section 4). The modelled bouncer is a flow chemlean can run; it is **not** the
   three-body flow, so it demonstrates the gluing rule, not the join for the true field.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (whole), `CONTINUE.md` (whole) | read |
| `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (section 10) | read |
| `CORE-c4-t3.md` (whole); the 16 `c4-t3-*` leaves (headers and status) | read |
| `t1-invariant-set-induction.md` and `.chem.py` (whole) | read |
| `b4-x-integration-t1-induction.md` and `.chem.py` (whole) | read |
| chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`, `orbits.md` | read |
| chemlean `examples/bouncing_ball.chem.py` (the `lasts`+`events` pattern) | read |
| `the_end_state.chem.py` (the NOHIT convention, line 11) | quoted via the leaves; not re-read |
| Picard-Lindeloef / Hartman, existence-uniqueness of the flow | **quoted**, not read; **not used** here (section 6 needs neither) |
| Lindemann-Weierstrass (section 3, D1 illustration) | **quoted**, not read; nothing rests on it |
| notes 87, 89, 108, 132, 178, 182; GMPS, Herman, McGehee, BFM, Chazy | **not read**; named only |

## 1. Statement, data, hypotheses

Fix masses, `G > 0`, a hit distance `d > 0` and negative total energy `E`. A *state* is a point of
phase space; `phi_t` is the flow of the Newtonian ODE, whose field `F : U -> R^18` is smooth and
autonomous on the collision-free set `U`. `X` is the set of states of energy `E` with zero
centre-of-mass motion. For a state `y` write `floor(y,[0,t]) >= d` (every pair distance `>= d` on
`[0,t]`), `diam(y,[0,t])` (largest pair distance there), and `u(y)` (inner-pair energy minus `E`,
the margin).

**Data.** `K` is a subset of `X` of **real** launch states. `chi_K` halts on every rational state
and answers `x in K`. `tau : K -> (0, infinity]` is the trip time. `Phi` is the return map,
defined only on the returning states `{y in K : tau(y) < infinity}`, into `K`.

**Hypotheses.**

* **(a) Decidable start.** `chi_K` halts on every rational `x` and is correct for the real `K`.
* **(b) Floor on each trip, and the next launch.** For every `y in K` the flow of `y` exists on
  `[0, tau(y)]` (no collision or blow-up), and `floor(y, [0, tau(y)]) >= d`, with `[0, infinity)`
  when `tau(y) = infinity`. If `tau(y) < infinity` then `phi_{tau(y)}(y) = Phi(y)`. The **same**
  `d` at every `y`.
* **(b2) No Zeno.** There is `tau0 > 0` with `tau(y) >= tau0` for all `y in K`.
* **(c) Margin and a diameter bound.** There are `u0 > 0` and a function `D` on `[u0, infinity)`
  with `u(y) >= u0` and `diam(y, [0, tau(y)]) <= D(u(y))` for all `y in K`.
* **(d) Invariance.** `Phi` maps its domain into `K`. This carries the margin, since `u >= u0` is
  part of the definition of `K`.

**Remark.** The earlier version asked `D` nonincreasing; that is **without loss** but not
necessary: the margin is bounded above by the data (`u(y) <= M := G(m1 m2 + m1 m3 + m2 m3)/d`,
[`b4-x-integration-t1-induction`](b4-x-integration-t1-induction.md) Lemma 1), so `u(K)` lies in
`[u0, M]` and one may take `D* = sup_{[u0,M]} D`. This leaf keeps the monotone form for the program
and notes the sharper form; the proof is the same either way.

## 2. The cover of all time, in its exact form

The trips `[t_k, t_{k+1})` cover `[0, infinity)` **iff** the launch times diverge:
`t_k -> infinity`, i.e. `sum_k tau(y_k) = infinity` along the orbit. This is the condition the
proof needs.

* **Sufficient uniform form `(b2)`.** If `tau(y) >= tau0 > 0` on `K` then `t_k >= k tau0`, so the
  launch times diverge. The program shows this by induction
  (`the_induction_over_the_real_launch_quantities`, `keeps = [k tau0 <= T, u >= u0]`).
* **Exact uniform form `(b2')`.** "Every launch sequence in `K` has divergent launch times." Then
  `(b2) => (b2')`, and `(b2')` is exactly what Theorem A uses. `(b2')` does not require any
  infimum to be positive: only divergence of each orbit's sum.
* **`(b2')` cannot be dropped.** The witness `tau_n = 2^-n` has sum `s_n = 2 - 2 h_n < 2`, so all
  trips lie in `[0, 2)`; program `without_a_least_trip_time_the_trips_cover_only_a_finite_span`.
  That an abstract `(K, Phi, d, u, D)` with these trip times and (a)-(d) exists is join J-ZENO.

`(b2)` is a hypothesis about the trip time, not about the flow. On the true three-body `K` no
`tau0` (nor `(b2')`) is proved here; the leaves S/R would supply it, from a speed bound `v_max(d,E)`
and a least distance travelled per trip. This leaf does not prove it.

## 3. The corrections to the posed statement

The posed lemma asks that a rational `x0` "stays rational-checkable at each step". It is ill-posed
in four places; each correction is forced.

* **(D1) `Phi(x0)` need not be rational.** Nothing makes a launch state rational (the flow at an
  event time is generally transcendental; the two-body radial fall reaching a rational radius is
  the illustration, *quoted*, not used). The proof never uses rationality after step 0: `chi_K`
  runs **once** at `x0`, and every later state is in `K` by the **universal** statement (d), proved
  once over real states. So `K` is a real set. (Join **J-D1**.)
* **(D2) Zeno.** (a)-(c) without `(b2)` do not cover all times. Section 2, witness `tau_n = 2^-n`.
* **(D3) Final trips.** A trip can be infinite (a bounded tail, the M0 case), so `Phi` is a
  **partial** map and `tau` takes the value `infinity`. Program:
  `an_infinite_final_trip_ends_the_launch_sequence`.
* **(D4) The "O-case" is excluded, not covered.** (c) gives one bound for **every** trip (program:
  `the_same_diameter_bound_holds_on_every_trip`), so unbounded returns cannot occur under (c). If
  the margin may vanish, the induction still gives NOHIT but no bound: Theorem B (section 8). O2
  (divergent peaks) is a separate obligation.

## 4. What the program checks, and the modelled row of flights

Checked (exact arithmetic, `repeats`, finite models; no float):

* the induction over real launch quantities:
  `the_induction_over_the_real_launch_quantities` (`keeps = [k tau0 <= T, u >= u0]`,
  `each = [tau >= tau0, u_next >= u0]`), and the cover
  `with_a_least_trip_time_the_trips_cover_all_time`;
* **the concatenation algebra:** `the_segments_concatenate_into_one_motion_with_one_rate`
  (`keeps = [y == x0 + c T]` for the affine model `y_next = y + c tau`). The evidence is
  "rests on nothing but its own numbers": whatever the trip times, the pieces are one motion with
  one rate `c` and no kink. This is the algebra the gluing needs, machine-checked;
* the uniform diameter step `the_same_diameter_bound_holds_on_every_trip`;
* the Zeno exclusion, both halves: the cover above and
  `without_a_least_trip_time_the_trips_cover_only_a_finite_span`;
* the launch-sequence model (D3) `an_infinite_final_trip_ends_the_launch_sequence`;
* a **modelled row of flights**, `a_modelled_row_of_flights_is_glued_by_chemleans_own_rule`: a
  concrete 1-D flow with a `lasts`+`events` rule keeps an energy invariant in every flight, after
  any number of events. This shows chemlean **has** the mechanism of gluing flight segments at
  events (its semantics: "the motion is a row of flights, and the next flight starts from what the
  event makes of the last state"). It is a **model** (join J-MODEL): the event is assumed to
  happen when its `when` holds, and `lasts` "says nothing after events pile up". So the rule glues
  and preserves invariants, but it neither proves the event occurs nor gives the all-time cover;
  the cover is `(b2)`, not the rule. (This is a correction to the framing of
  [`b4-x-integration-t1-induction`](b4-x-integration-t1-induction.md) section 8, which reads the
  rule as making the group-law half "not a join at all": the rule does assume the union of
  flights, and stops at pile-up.)

## 5. Proof of Theorem A

> **Theorem A.** Assume (a), (b), (b2) (or `(b2')`), (c), (d). Let `x0` be a rational state with
> `chi_K(x0) = true`. Then
> 1. the orbit through `x0` exists for all `t >= 0`;
> 2. **NOHIT**: every pair distance is `>= d` for all `t >= 0`;
> 3. **uniform bound**: every pair distance is `<= D(u0)` for all `t >= 0`;
> 4. either there is a last trip with `tau = infinity` and the orbit is bounded after it, or there
>    are infinitely many trips, each returning to `K`.

*Proof.*

**Launch sequence.** Set `y_0 = x0`; by (a) and `chi_K(x0) = true`, `y_0 in K`. While
`tau(y_k) < infinity`, set `y_{k+1} = Phi(y_k)`, which is in `K` by (d). Let `N` be the number of
finite trips, in `{0, 1, 2, ...}` or `infinity`. Put `t_0 = 0`, `t_{k+1} = t_k + tau(y_k)` for
`k < N`.

**The orbit (1).** By (b), for each `k < N` there is a C^1 curve `gamma_k : [0, tau(y_k)] -> U`
with `gamma_k(0) = y_k`, `gamma_k' = F(gamma_k)`, and `gamma_k(tau(y_k)) = Phi(y_k) = y_{k+1}`; for
`k = N` finite there is such a curve on `[0, infinity)`. Define
`gamma(t) = gamma_k(t - t_k)` for `t in [t_k, t_{k+1})` (`[t_N, infinity)` if `N` is finite).
Lemma 6.1 (below) shows `gamma` is a well-defined C^1 solution, given that the launch times
diverge (`(b2')`, hence `(b2)`; or `N` finite, where the last piece is defined on `[0, infinity)`).
So `gamma` is an all-time orbit from `x0`. **[J-GLUE: Lemma 6.1, proved below.]**

**NOHIT (2).** Any `t >= 0` lies in a piece `[t_k, t_{k+1})`, and there `gamma(t) = gamma_k(t-t_k)`
or `gamma_N(t - t_N)`; all pair distances of these are `>= d` by (b). In particular a launch
`gamma(t_k) = y_k` is a point of the piece on both sides, so the floor agrees there.

**Uniform bound (3).** On the same piece `diam(gamma_k, [0, tau(y_k)]) <= D(u(y_k)) <= D(u0)`,
since `u(y_k) >= u0` and `D` is nonincreasing. So every pair distance at time `t` is `<= D(u0)`,
with no dependence on the trip index. (Program: `the_same_diameter_bound_holds_on_every_trip`.)
With a possibly non-monotone `D`, use `D* = sup_{[u0,M]} D` (section 1).

**Dichotomy (4)** holds by construction: `N` finite gives a final infinite trip and a bounded
tail; `N` infinite gives infinitely many returns to `K`.

**Cover of the cases.** Every case is handled: `N` is finite or infinite; on a finite `N` the last
trip is infinite by construction and covers `[t_N, infinity)`; on an infinite `N` the launch times
diverge by `(b2')` and the pieces cover `[0, infinity)`. The base case `N = 0`
(`tau(y_0) = infinity`) is the first line of the finite case. The floor `d` and the bound are shown
on the whole union of the pieces. `QED.`

## 6. Lemma 6.1: the gluing, without the group law or uniqueness

> **Lemma 6.1 (concatenation).** Let `F : U -> R^18` be **continuous** on an open `U` and
> **autonomous** (`F = F(x)`). Let `y_0, y_1, ... in U`, `t_0 = 0`, `tau_k > 0`,
> `t_{k+1} = t_k + tau_k`, with `t_k -> infinity`. Suppose for each `k` there is a C^1 curve
> `gamma_k : [0, tau_k] -> U` with `gamma_k(0) = y_k`, `gamma_k' = F o gamma_k`, and
> `gamma_k(tau_k) = y_{k+1}`. Then `gamma(t) := gamma_k(t - t_k)` on `[t_k, t_{k+1})` is a
> well-defined C^1 curve on `[0, infinity)` and `gamma' = F o gamma` everywhere.

*Proof.*

* **Well-defined.** An interior time lies in one half-open piece, so the piece is unique. At a
  junction `t_k` (`k >= 1`) the `k`-th piece gives `gamma_k(0) = y_k`, and the `(k-1)`-th gives
  `gamma_{k-1}(tau_{k-1}) = y_k`. Equal, so `gamma(t_k)` is single-valued. (This is exactly the
  matching hypothesis (b), `gamma_k(tau_k) = Phi(y_k) = y_{k+1}`.)
* **Derivative away from junctions.** On `(t_k, t_{k+1})`, `gamma(t) = gamma_k(t - t_k)`, so
  `gamma'(t) = gamma_k'(t-t_k) = F(gamma_k(t-t_k)) = F(gamma(t))`.
* **Derivative at a junction.** The one-sided rates are
  `lim_{t upward t_k} (gamma(t) - gamma(t_k))/(t - t_k) = gamma_{k-1}'(tau_{k-1}) =
  F(gamma_{k-1}(tau_{k-1})) = F(y_k)`, and
  `lim_{t downward t_k} (gamma(t) - gamma(t_k))/(t - t_k) = gamma_k'(0) = F(y_k)`.
  **They are equal** because both pieces solve the same field `F`, so the two-sided rate at the
  common value `y_k` is the one number `F(y_k)`. This needs *no* group law, *no* uniqueness and
  *no* maximality; it uses only that `F` is a single function of the state (autonomy), which is
  what makes "the flow of `y`" in (b) refer to the same map at every launch. So `gamma` is
  differentiable at `t_k`, with `gamma'(t_k) = F(y_k) = F(gamma(t_k))`.
* **Continuity of the derivative.** On each open piece `gamma' = F o gamma` is continuous
  (`F` continuous, `gamma` continuous from differentiability). At a junction, `gamma'(t) =
  F(gamma(t)) -> F(gamma(t_k)) = gamma'(t_k)` because `F` and `gamma` are continuous. So `gamma`
  is C^1 with `gamma' = F o gamma` on `[0, infinity)`. `QED.`

**The finite `N` case** is the same argument on `[0, t_N] union [t_N, infinity)`, using the single
piece `gamma_N` on `[0, infinity)`; no divergence of launch times is needed there.

**Remarks.**

* The **existence** of the pieces is hypothesis (b), not the lemma. The lemma only concatenates
  them. So the residual input is autonomy + continuity of `F` (join **J-AUT**, definitional for
  the Newtonian field away from collisions) plus the elementary step above.
* To speak of "*the* orbit" (the maximal flow through `x0`), either take `gamma` as the
  definition of the orbit -- an all-time solution from `x0`, which is what the parent needs -- or
  note that standard uniqueness identifies `gamma` with the maximal flow. Uniqueness is **not**
  used for conclusions 1-3; it is only needed to match the definite article. The earlier version
  and [`b4-x-integration-t1-induction`](b4-x-integration-t1-induction.md) invoked the group law
  and the maximal-flow/uniqueness theorem; both are now removed from the requirement.

## 7. The interface: exactly what S, R, M must deliver

One trip at a time, Theorem A needs exactly the following (join J-IFACE; a reading of `LEAF_B.md`
and the leaf statements). The program's `each` in the induction is exactly the `(b2)` and `(c)+(d)`
rows: `tau >= tau0` and `u_next >= u0`, one trip at a time.

| Hypothesis of A | Exact one-trip input | Leaf |
| --- | --- | --- |
| (a) | `chi_K` halts on the rational `x0` and is correct for the real `K` | **A** |
| (b) exterior floor | every exterior launch keeps all gaps `>= d` up to re-entry, or for the whole final leg | **S1** |
| (b) interior floor | every inward crossing / initial compact state keeps all gaps `>= d` until the next launch, or the whole infinite tail | **S2** |
| (b) gluing target | the next-launch state equals `Phi(y)`, in the new Jacobi variables after a pair change | **S2** |
| (b) return clause | every launch has `tau < infinity`, or the tail is bounded with floor `d` | **R** |
| (b2) | a least trip time `tau0 = (least distance per trip) / v_max(d,E) > 0` | **S1/S2/R** |
| (c) margin | `u(Phi(y)) >= u0`, same pair (**M1**) or after a change (**M2**), one `u0` | **M1/M2** |
| (c) diameter | `D(u(y))` depending only on `u`; `D` nonincreasing is automatic (section 1) | **M0/M1/M2 or R** |
| (d) invariance | `Phi(y)` is again a `K`-state with margin carried | **M1/M2** (with **S2**) |

The point the induction forces: **the same `d`, `u0` and `D` at every trip.** They are constants
of `K`, not of the trip, so (b), (c), (d) must be proved as a **universal** statement over the real
set `K`, not as a chain of trip-by-trip estimates. A proof that gives `u_n >= u0 - sum of eps_k` is
Theorem B (section 8), not A, unless `sum eps_k < u0` is shown (note 108, quoted).

## 8. Theorem B, and what this does not show

**Theorem B (no uniform margin: the O-side).** Assume (a), (b), `(b2)`, (d), and (c') `u(y) > 0`
on `K`. Then 1, 2 and 4 of Theorem A hold, and the diameter on trip `n` is at most `D(u_n)` with
`u_n = u(y_n)`, so the sup of the diameter over all time is at most `sup_n D(u_n)`. This is
infinite only if `u_n -> 0` and `D(u_n)` is unbounded; the theorem neither says it is infinite nor
that the peaks diverge (that is O2). So the "O-case" of the posed statement is **not** a
consequence of the induction -- it is a separate claim about the same orbit. Today's leaves give no
proved common `u0` (M1/M2 are open), so Theorem B is the operative form.

This leaf does **not** show:

* that a suitable `K, d, u0` (with `(b2)`) exists for any start. That is T3; the induction only
  says what a **successful** `chi_K` gives. Completeness is the hard core `c4`
  ([`CORE-c4-t3.md`](CORE-c4-t3.md)).
* that S, R or M deliver their rows. Section 7 lists the demands; none is proved here.
* the P branch (final zero-speed escape) or O2 (divergent peaks).
* anything from a float run: none was made.

## 9. Relation to the other leaves

This is the **T-node** statement of the same induction as
[`b4-x-integration-t1-induction`](b4-x-integration-t1-induction.md) (x-integration **r82**) and
[`t1-invariant-set-induction`](t1-invariant-set-induction.md), and it owns residual
**`t-termination-r19`**. It edits neither old leaf. It differs from both in one substantive way:
the flow gluing is **proved** (Lemma 6.1) and reduced to autonomy, with **no** group law and **no**
uniqueness, where r82 and the earlier version kept the group-law/maximal-flow form as the join. It
also states the cover in its exact form `(b2')`, and records that chemlean's `lasts`+events rule
represents a glued row of flights but assumes the gluings and stops at pile-up. The t1 program held
the induction as the plain `sorry` `the_induction_over_real_states`; here the induction, the
concatenation algebra, the diameter step and both halves of the Zeno exclusion are machine-checked.
