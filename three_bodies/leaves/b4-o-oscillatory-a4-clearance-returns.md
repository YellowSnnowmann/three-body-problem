# b4-o-oscillatory-a4-clearance-returns: NOHIT over the whole rule orbit, the strict excursion floor, and the infinitely many returns

Group `o-oscillatory`, lemma **b4-o-oscillatory-a4-clearance-returns** (Strategy A, the
clearance-and-returns step). Serves nodes O1, O2, O3 of `LEAF_B.md`. Covers the inventory
residual IDs **o-oscillatory-r8** (strict floor / H1) and **o-oscillatory-r13** (Ret(S1)) of
`B-NONH-AUDIT.md` section 9. Program: `b4-o-oscillatory-a4-clearance-returns.chem.py`.

**Status: proved-conditional** (with a refutation of the earlier over-statement). Three
things, and the first two are proved.

* **(N) NOHIT over the whole itinerary, non-strict, is free.** `NOHIT(x0, d)` is defined
  **non-strictly** (`negative_energy_tree`, `the_end_state`: `for all t >= 0: r12, r13, r23
  >= d`). The rule's clause **(N2)** already *is* that bound: every pair distance is `>= d`
  on every trip, the same `d` for all `y in N`. The trips tile `[t*, infinity)`, so the whole
  itinerary keeps gap `>= d` and gap `> 0`. **No strict margin, no compact-passage
  certificate, no `HN2`.** This discharges the clearance half of `o-oscillatory-r8` as it is
  actually needed (by `o1`, `o2`, `o8`).
* **(E) The strict floor lives on the excursions, and is proved there.** On `R >= S1` the
  drift leaf gives every gap `>= d + dl`, `dl = mu0 - Cq S1^(-3/2) > 0`, **peak-free**, and
  it passes to the parabolic limit `B = infinity`. (Read join J-drift.) This is the strict
  floor that "passes to limits" in the task, and it is true exactly where the limits live.
* **(S) The strict floor over the *whole* itinerary is not a rule consequence (obstruction).**
  Clause (N2) gives only `gap >= d` on the passages. The scalar model `gap = d` (a non-derivability
  observation, not a constructed counter-orbit) meets (N2) and fails `gap >= d + delta` for
  every `delta > 0`. So a uniform strict floor is an
  **extra** condition on `x0`, not a consequence of (N1) to (N5). For the phase-saturated
  passage it is `HN2`, which `b4-o-oscillatory-b6-hn2-compact-certificate` **refutes**; its
  phase-local form is the orbit's own safety, equivalent to the conclusion. The earlier
  version of this leaf reduced the strict floor to `HN2` and left it open; that reduction was
  **over-requiring** and is replaced here.

`strict_closed = false`: `(N)` and `(RET)` are proved modulo the read joins J-rule, J-drift,
J-limit, J-flow; `(S)` is a refutation, not closure of the strict form. No rational start is
decided; nothing here closes node O.

## Sources, and what was read

| Source | Status |
| --- | --- |
| `negative_energy_tree.chem.py` (header), `the_end_state.chem.py` (quoted) | **read. Name of the target:** `NOHIT(x0, d): for all t >= 0: r12, r13, r23 >= d`. **Non-strict.** This fixes the whole reading. |
| `r2-g8-o-finite-cycle-rule.md` | **read, whole.** The rule `N` ((N1)-(N5)), Theorem 1 items 1-6 (item 2 is `NOHIT` at once; item 6 is the time bound), Propositions 2, 3, section 6. Model for sections 3 and 5. |
| `b4-o-oscillatory-cycle-drift.md` and `.chem.py` | **read, whole.** The excursion floor `q >= q0 - Cq S1^(-3/2)`, peak-free, uniform in `B`, and the parabolic limit. Supplied to section 4 as J-drift. Its own one `sorry` is the tidal Taylor step (in its file, not here). |
| `r2-g8-o-close-encounter-transitions.md` | **read, whole.** Theorem U items 1-5, `(HN1)`-`(HN3)`, section 7 (`HN2` may be unsatisfiable). Source of `HN2`, cited in section 6. |
| `b4-o-oscillatory-b6-hn2-compact-certificate.md`, `b4-o-oscillatory-cycle-saturated-cover.md` | **read, whole.** `HN2 = Q ∩ Sigma_c = ∅` (separation); the T2 obstruction; **`HN2` refuted** over the phase-saturated `Q` (conditional on J-wind-coll); the phase-local replacement `Theorem E'`. Cited in section 6. |
| `o8-long-gap-and-tangent-histories.md` | **read, whole.** Takes `(H1)` (strict clearance) as an **explicit hypothesis** for its limits; section 5 ("a gap floor `>= delta` is a closed condition ... passes to limits"). Supplies J-limit. |
| `o1-rational-peak-obstruction.md` | **read, whole.** Setting uses only "all gaps `>= d`"; Claim 1, Theorem A, `Ret(S1)`; the correction that peaks-unbounded fails without `Ret`. |
| `o2-visit-peak-time-lower-bound.md` | **not reopened here.** Reached through `r2-g8-o-finite-cycle-rule` (its Theorem 1 item 6 uses the o2 lower bound) and `o1`; treated as the finite-cycle leaf states it. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 9 | **read.** The O rows and the residual index (`r8` = strict floor, `r13` = `Ret(S1)`). Stale status words not trusted. |
| Notes 41, 142, 143 | **quoted, not read here.** Reached through the sibling leaves and `b4-*`; nothing here rests on their wording. |

Joins no program checks (the hand proof of each is in this file):

* **J-rule.** The rule `N`, the leg `sigma(y)`, the trip `tau(y)`, the peak `M(y)`, the
  clearance `d` (`r2-g8-o-finite-cycle-rule` section 2). Taken as the definition.
* **J-drift.** The excursion floor of `b4-o-oscillatory-cycle-drift` section 5 (and its
  parabolic limit, section 6), read and applied. Its tidal Taylor step is a textbook `sorry`
  in *its* file, not here.
* **J-limit.** A uniform **closed** condition passes to limits: if every gap of the orbit is
  `>= d`, then every diagonal limit has every gap `>= d` (closed set contains its limits;
  `o8` section 5). Used for the non-strict passage floor; for the strict excursion floor the
  passage is the drift leaf's own `B = infinity` result.
* **J-flow.** The group law of the flow and "a floored orbit on a bounded interval
  continues"; as in `r2-g8-o-finite-cycle-rule` (its J-flow). Used for the tiling in section 3.
* **J-tile.** The trips `[t_k, t_{k+1}]` cover `[t*, infinity)`, because `t_k -> infinity`
  (`r2-g8-o-finite-cycle-rule` Theorem 1 step 4-5).
* No float run is used. All constants are rational.

## 1. The target, made precise, and what NOHIT actually is

Masses `m_i > 0`, `G = 1`, hit distance `d > 0`, energy `E < 0`, and the rule `N` of
`r2-g8-o-finite-cycle-rule` section 2: a rational start `x0`, constants `S1 >= 1`, `d`,
`lambda > 1`, `T0 > 0`, a set `N` of states with a strictly nearest pair, and finite
certificates for (N1)-(N5). Write `phi_t` for the flow, `t*` for the entry time of (N5) with
`y_0 = phi_{t*}(x0) in N`, `y_k = F^k(y_0)`, `t_k = t* + sum_{j<k} tau_j`, `sigma_k =
sigma(y_k)`, `tau_k = tau(y_k)`. Let `g(t)` be the least of the three pair gaps.

The two clauses of the rule that matter:

* **(N2)** every `y in N` has `tau(y) >= sigma(y)` with `F(y) = phi_{tau(y)}(y) in N`, the
  flow existing on `[0, tau(y)]`, and **every pair distance of `phi_s(y)` at least `d` for `s
  in [0, tau(y)]`, the same `d` for all `y`.**
* **(N5)** there is `t* >= 0` with `phi_{t*}(x0) in N` and all pair distances `>= d` on `[0, t*]`.

The requirement of the whole tree is `NOHIT`, and it is **non-strict**
(`negative_energy_tree.chem.py` line 9, `the_end_state.chem.py` line 11):

> `NOHIT(x0, d): for all t >= 0: r12, r13, r23 >= d`.

So "clearance" here means `g >= d`, not `g > d` and not `g >= d + delta`. State

> **(N)** `g(t) >= d` for every `t >= t*`, and `g(t) > 0`.
> **(E)** on every excursion (`R >= S1`) of the rule, `g(t) >= d + dl`, `dl > 0`, peak-free,
> and the same at the parabolic limit.
> **(RET)** `R = S1` at times `s_0 < s_1 < ... -> infinity`.

`(N)` is `NOHIT(d)`. The residual `o-oscillatory-r8` names a "strict floor / `H1`"; `H1` is
`o8`'s strict hypothesis (`delta > d`). Sections 3 to 6 settle all three and separate the
free non-strict floor (N) from the strict floor (E, S).

## 2. What the statements get wrong

**(C1) `delta > d` is a notational slip for `gap >= d + delta`, `delta > 0`.** As in the
drift leaf's section 5: a bound "`gap > delta` with `delta > d`" is false (the gap is bounded
above by the launch apocentre). The correct statement is an excess `delta > 0` over `d`. The
program uses `d + delta` throughout.

**(C2, corrected) The strict floor is scoped to the excursions, not the whole itinerary.**
The task says the excursion keeps gaps `> d` "so `NOHIT` holds for the whole itinerary". Read
correctly: the excursion gives the *strict* floor; the *passage* gives the rule floor `>= d`
by (N2); together they give `NOHIT(d) = ` `(N)`, which is non-strict. There is **no** call
for a strict passage floor to get `NOHIT`. The earlier version of this leaf read (C2) the
other way (it demanded a strict passage floor, `HN2`), which **over-required**; section 6
shows the strict whole-itinerary floor is an extra condition, not a rule consequence.

Neither correction weakens a proved claim: `(N)` is exactly `NOHIT(d)`, and `(E)` is exactly
the strict floor the drift leaf proves.

## 3. (N) NOHIT over the whole itinerary, from (N2) (proved)

**Theorem N.** Assume (N2), (N5). Then `g(t) >= d` for every `t >= t*`, and `g(t) > 0`.
This is `NOHIT(d)`; it uses no strict margin and no compact-passage input.

*Proof.* By (N5) `y_0 in N`. By the induction of `r2-g8-o-finite-cycle-rule` Step 1, the flow
of `x0` exists on `[0, t_k]` with `phi_{t_k}(x0) = y_k in N` and all distances `>= d` there,
for every `k`. By (N2) every distance of `phi_s(y_k)`, `s in [0, tau_k]`, is `>= d`. The group
law (J-flow) makes `phi_{t_k + s}(x0) = phi_s(y_k)`, so every distance is `>= d` on
`[t_k, t_{k+1}]`. The intervals `[t_k, t_{k+1}]` cover `[t*, infinity)` because `t_k ->
infinity` (J-tile). Hence `g >= d` for all `t >= t*`, and `g > 0` because `d > 0`. [] (chemlean
`the_whole_itinerary_keeps_the_rule_floor`.)

This is the whole of the clearance requirement for `o1` and `o2`: `o1`'s setting is literally
"a start whose orbit has all three gaps `>= d` for all `t >= 0`", and `o2` uses the same
floor for global existence. The finite-cycle leaf's Theorem 1 item 2 is the same statement
at the rule level; Theorem N is it in the trip-tiling form used here.

## 4. (E) the strict excursion floor, and its passage to the parabolic limit (proved in the drift leaf)

On every excursion of `N`, `b4-o-oscillatory-cycle-drift` section 5 gives `q(t) = a(1-e) >=
q0 - C_q S1^(-3/2)`, with `q0 >= d + mu0` (HN1), and, for `S1 > (C_q/mu0)^(2/3)`,

    g(t) >= q(t) >= d + dl,     dl := mu0 - C_q S1^(-3/2) > 0.

Here `C_q = C_a + a_hi C_b` is built from the masses and `(a_lo, a_hi, da, eta, h_max, mu0,
S1)`: **no constant contains the peak `B`, the launch speed, or the trip index.** The other
two gaps are `>= 12 a_hi > 2 a_hi > r` (fixed strictly nearest pair). Section 6 of the drift
leaf carries the whole chain to the parabolic limit `B = infinity`, with the same `dl`. So
`(E)` holds on every excursion and on the parabolic limit: it is the strict floor **that
passes to limits**, and it is exactly what `o8`'s `H1` needs on the parabolic legs and what
`o1`'s `(d)` needs for the equivalence of peaks and limsup. (Read join J-drift; its tidal
Taylor input is a textbook `sorry` in `s1-tidal-force-and-potential-bounds-general`, not here.)

## 5. (RET) the orbit returns to the section infinitely often (proved)

**Theorem R.** Assume (N1), (N2), (N5) with `S1 >= 1`, and that the trip times diverge,
`t_k -> infinity` (the rule's Theorem 1 item 6, from (N3), (N4) and the o2 time bound). Then
there are times `s_0 < s_1 < ... -> infinity` with `R(s_k) = S1`.

*Proof.* By (N5), (N2) the flow of `x0` exists on `[0, t_k]` with `phi_{t_k}(x0) = y_k in N`
for every `k`. Put `s_k = t_k + sigma_k`. By (N1) `R > S1` on `(0, sigma_k)` and `R = S1` at
`sigma_k`, so `R(s_k) = S1`. Since `0 < sigma_k <= tau_k` (N2 gives `tau >= sigma`; `sigma >
0` by (N1)), `s_k` lies in `(t_k, t_{k+1}]`; and `s_{k+1} = t_{k+1} + sigma_{k+1} > t_{k+1}
>= s_k`, so the `s_k` strictly increase. By `r2-g8-o-finite-cycle-rule` Theorem 1 item 6,
`t_k -> infinity` (the o2 lower bound summed). Hence `s_k >= t_k -> infinity`. [] (chemlean
`the_returns_lie_in_the_trips_and_strictly_increase`, `the_returns_are_unbounded`.)

At `s_k` the pair `(1,2)` is nearest with gap `r < a` (o1 energy bound `-E <= P/r`) and `R =
S1`, so `D(s_k) <= S1 + a` (o1 Claim 1). That is `Ret(S1 + a)` in o1's D-notation, and `Ret(S)`
for every `S >= S1 + a`; the residual is indexed as `Ret(S1)` because `R = S1` is the section
return that matters, but the D-bound it yields is `S1 + a`, not `S1`. These are the same
returns the finite-cycle rule already states in Theorem 1 item 3, so `r13` is **not a new
result**; what is new here is that Theorem R derives them inside the trip-tiling bookkeeping
used by this leaf, with no hypothesis beyond `t_k -> infinity`. `Ret(S1)` is **not** assumed:
it is proved from the rule, so `o-oscillatory-r13` is discharged. It is what `o1` needs for
its equivalence `(a) <=> (e)`
(peaks unbounded `<=>` `D` unbounded): by o1 Theorem A, without `Ret` there is a case (E) orbit
with finitely many visits at every level, so "peaks unbounded" alone does not give "`D`
unbounded".

## 6. (S) the strict whole-itinerary floor is not a rule consequence (obstruction)

This is the sharp point, and it replaces the earlier reduction to `HN2`.

* **The rule floor is non-strict.** Clause (N2) says `gap >= d` on each trip. On the passage
  (`R <= S1`) no other clause mentions the pair gap at all: (N1) fixes the leg's geometry,
  (N3) the contraction, (N4) the threshold, (N5) the entry. So the only floor the rule gives
  on the passage is `>= d`, and nothing in (N1)-(N5) forces a positive margin on it. The
  witness is a **non-derivability observation, not a constructed counter-orbit**: the scalar
  model `gap = d` (a single gap value, not a flow) meets the clearance clause (N2) and fails
  `gap >= d + delta` for every `delta > 0` (chemlean `a_strict_excess_is_not_free`: from
  `gap == d` and `delta > 0`, `gap < d + delta`). Hence **no uniform strict floor over the
  whole itinerary follows from (N1)-(N5).**
* **It is an extra condition on `x0`, and its natural form is `HN2`.** A strict
  whole-itinerary floor is exactly a strict clearance on the compact passages. For the
  phase-saturated re-entry set that condition is `HN2` of
  `r2-g8-o-close-encounter-transitions` (Theorem U item 4). `b4-o-oscillatory-b6-hn2-compact-certificate`
  proves `HN2` is equivalent to the separation `Q ∩ Sigma_c = ∅` and **refutes it** whenever
  `Q` contains a colliding orbit (the deep encounters; conditional on J-wind-coll). Its
  phase-local replacement (Theorem E') says the phase-local passage certificate exists **iff**
  the actual re-entry points avoid the collision set — i.e. **iff the orbit is already safe**,
  which is the conclusion. So the strict floor is either false (saturated) or equivalent to
  the conclusion (phase-local): it is not a free input, and not a rule consequence.
* **Consequence for `o8`.** `o8`'s `(H1)` is the strict whole-orbit floor. Section 4 supplies
  it on the **excursions** and on the parabolic legs (the drift leaf's peak-free `dl`). On the
  low-`R` passages `o8`'s item 3 (`gaps >= delta`) needs more than (N2); that "more" is exactly
  (S). So `o8`'s `H1` is a genuine extra hypothesis on `x0`, not something this lemma (or the
  rule) supplies for free. `NOHIT` does not need it (section 3).

Why this is not "weakening a claim until it passes": the claim replaced is a **false
over-statement** of the target. `NOHIT` is defined non-strictly by the repository, and (N)
matches it exactly; (E) supplies the strict floor precisely where it is true and where the
limits are taken. The strict whole-itinerary floor was never an obligation of (N1)-(N5).

## 7. Assembly, and interface to O1, O2, O3

**Theorem A (the delivered statement).**

1. **(NOHIT)** `g(t) >= d > 0` for every `t >= t*` (Theorem N).
2. **(excursion strict floor)** `g(t) >= d + dl > d` on every excursion and on every
   parabolic limit (section 4).
3. **(limits)** every diagonal limit of `o8` Theorem A keeps every gap `>= d` (J-limit,
   closed condition), and each parabolic leg keeps `>= d + dl` (section 4). So the limits are
   `NOHIT`-compliant, and their parabolic legs carry the strict floor.
4. **(RET)** the section is returned to infinitely often (Theorem R), and the trip times
   diverge: `t_k >= (s/2)(k^2 - k) - c k -> infinity`, `s = (3/2) S1 (lambda - 1) > 0`
   (chemlean `one_step_of_the_bernoulli_peaks`, `the_trip_times_add_up_to_infinity`). No Zeno.

* **O1 (returns and time).** Theorem R gives the infinitely many returns; section 7.4 gives
  the non-Zeno lower bound `t_k -> infinity`.
* **O2 (peaks diverge).** This lemma does not prove peak divergence (that is (N3), the binding
  contraction `mu > 4/3`); it supplies `Ret(S1)`, the missing hypothesis under which `o1`
  makes peak divergence equivalent to `D` unbounded.
* **O3 (transitions).** The excursion strict floor is label-free; the passage floor is (N2)
  on the orbit. The strict passage clearance beyond (N2) is the residual (S) of section 6.
* **H is not used.** No polar band, invariant circle, or subtree-H input. The only "H" here
  is the visit `R''`-bound hypothesis `H` of note 41, taken by `r2-g8-o-finite-cycle-rule` and
  `o2` — a read join, not subtree `H`.

## 8. Program results

`uv run chemlean three_bodies/leaves/b4-o-oscillatory-a4-clearance-returns.chem.py`:

    whole itinerary keeps the rule floor d (NOHIT(d), non-strict, no margin);
    excursions keep the strict floor d + dl > d; returns R = S1 at s_k -> infinity
    ... ok (8 theorems; resting 8 on assumptions)

`uv run chemlean --sorries ...` lists **no** `sorry`: the program has none. The earlier
version's `the_compact_passage_keeps_a_strict_floor` (`HN2`) is gone, because NOHIT needs no
strict passage floor (section 3) and the strict whole-itinerary floor is an extra condition,
not a rule consequence (section 6). The 8 theorems rest only on their `given` assumptions
(assumption count is the `reaches`/`given` substrate; none is a `sorry`). `ruff check` and
`ruff format --check` pass for the file. `general_theorem.chem.py` was not touched.

Shown by the program in exact rational form: the trip clearance giving `NOHIT` and `g > 0`;
the excursion excess `dl = mu0 - Cq y^3 > 0`; the non-implication `gap = d` fails
`gap >= d + delta`; the tiling and the strict increase of the section crossings; the
unboundedness of the return times; the Bernoulli peak step and the quadratic time lower bound.

## 9. Status

**proved-conditional.** `(N)` (`NOHIT(d)`, non-strict) is proved from (N2) by the trip tiling,
with no `sorry`. `(RET)` (`Ret(S1)`) is proved from the rule (Theorem R), discharging
`o-oscillatory-r13` with the same returns as the finite-cycle rule's Theorem 1 item 3 (the
D-bound is `S1 + a`; the residual is named `Ret(S1)` for the section `R = S1`). `(E)` (the
strict excursion floor, peak-free, passing to the parabolic
limit) is the drift leaf's result, read as J-drift. The strict floor over the **whole**
itinerary is not a rule consequence: `(S)` gives the obstruction and names its true object
(`HN2`, refuted over the saturated set by `b4-o-oscillatory-b6-hn2-compact-certificate`;
phase-local, equivalent to the orbit's safety). So `o-oscillatory-r8` is resolved by
**separation**: the free non-strict floor `(N)` is proved, the strict floor is proved on the
excursions (where it passes to limits), and the strict whole-itinerary floor is proved **not**
to be an obligation of the rule.

`strict_closed = false`: the proofs rest on the read joins J-rule, J-drift, J-limit, J-flow,
J-tile (J-drift's own tidal Taylor step is a `sorry` in its file), and on the `HN2` interface
cited from `b4-*` siblings. This lemma does not decide a rational start and does not close
nodes O1, O2 or O3.
