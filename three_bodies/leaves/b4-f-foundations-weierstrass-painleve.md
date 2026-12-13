# b4-f-foundations-weierstrass-painleve

Residual **f-foundations-r11** (group f-foundations, node F2, D parent) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1: "dependency sorries in `for_ever_time` (1)".
The obligation is the one named `sorry` inside
[`three_bodies/for_ever_time.chem.py`](../../three_bodies/for_ever_time.chem.py), the theorem at
lines 1040 to 1057 (the `sorry` itself is at 1053 to 1056).
Its text is:

> textbook: a distance that changes without a jump, and is above 0 at each time from 0 to T, has
> a least value above 0 there (Weierstrass); and if the least of the three distances goes to 0 at
> the end of a motion, that of one pair does (Painleve, 1895, not read)

Program: [`b4-f-foundations-weierstrass-painleve.chem.py`](b4-f-foundations-weierstrass-painleve.chem.py).

**Status: proved-conditional; the parent's path has no named `sorry`.** This second repair round
leaves one `sorry` in the file, and it is off the parent's path.

1. It **discharges (W) from the repo**. The extreme value theorem that the parent
   `a_motion_ends_only_in_a_collision` needs is already proved, with no `sorry`, as
   `for_ever_escapes.distances_have_a_floor_up_to_any_time` (its distance floor is exactly (W)),
   built from `for_ever_escapes.a_function_above_zero_on_a_closed_stretch_has_a_floor`, the
   halving row of `fact_a_motion_exists` closed by the `settles` rule. The leaf now cites it, so
   the earlier claim that this needs a **new chemlean rule** was wrong: the rule (`settles`) is
   already there. What chemlean cannot express is continuity itself, and that is one read join, the
   same one section 3 uses.
2. The continuation step ("a finite endpoint is a collision") needs **completeness** and the repo
   span theorem `fact_a_motion_in_four_directions.one_step_exists_in_four_directions`, both joined
   by reading; no `sorry`.
3. It **settles the dependency claim**. The sorry is reached only by `steps_reach_every_time`,
   which is called only by `for_ever.the_run_never_gets_stuck`, and `for_ever.chem.py` is used by
   no program. So the original sorry is off the critical path to `what_is_left_is_open`: the
   residual's premise, "everything downstream that uses a least distance or continuation inherits
   this sorry", is false.

The program reports `not finished (10 theorems; resting 2 on sorry, 9 on assumptions)` and
`--sorries` lists exactly **one** named input: `painleve_a_finite_time_singularity_is_a_collision`
(the strong reading only; the parent does not use it). `strict_closed = false`, because the
Painleve primary was not read and the remaining steps are read joins.

## 0. The claim, exactly, and a reading correction

Three point masses `m_i > 0`, `G > 0`, positions `x_i` in a real inner product space of finite
dimension, velocities `v_i`, pair distances `r_ij = |x_i - x_j|`. The motion obeys

```text
x_i' = v_i,     m_i v_i' = sum_{j != i} G m_i m_j (x_j - x_i) / r_ij^3.
```

Call a motion **collision-free on an interval** when `r_ij(t) > 0` for every pair and every `t`
there. The sorry has two clauses, and I keep the previous pass's reading of them, which is correct:

* **(W) the least distance.** A motion there and collision-free on a closed interval `[0, T]` has
  `d > 0` with `r_ij(t) >= d` for every pair and `t` in `[0, T]`.
* **(P1) continuation.** A motion defined on `[0, T)` and collision-free there, with a positive
  floor on a tail, extends past `T`. Equivalently, a maximal motion with a finite right endpoint
  `T*` has `liminf_{t -> T*} min_ij r_ij(t) = 0`.
* **(P2) Painleve.** A maximal motion with a finite time `T*` has some fixed pair `ij` with
  `r_ij(t) -> 0` as `t -> T*`.

**Reading correction (unchanged, still the point).** Read over all time and every start, "the
distance between two bodies attains a least positive value" is false: a start with a finite-time
binary collision has no positive least over `[0, infinity)`. (An escaping pair is not the failure:
its distance is unbounded above, but its least value is still attained, at the start or at closest
approach.)
The `E = 0` homothetic collapse start of
[f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md) (masses
`1, 1, 1` at `-10, 0, 10`, speeds `1/2, 0, -1/2`) has all three meet at `t = 40/3`. The true and
intended statement is the compact-interval form (W), which is exactly the parent's. (W) is not a
weakening: it is the only form the parent consumes.

A second point, also unchanged. If the motion is defined only on `[0, T)` and `T` is a finite
collision, no `d > 0` works on all of `[0, T)`: the distances tend to 0 at `T`. So the parent's
"until then" must mean "the motion is defined on the closed `[0, T]`". Under the other reading the
statement is false; the correct statement is (P1)'s contrapositive, which the parent does not
consume but `for_ever_after.only_a_collision_can_end_the_motion` states.

## 1. What this pass changes

The first pass split the sorry into (W), (P1), (P2) and named three `sorry`s in the program, one
for each, plus a `picard_lindelof` gap. That over-counts the gaps. Two facts remove it.

* **Local existence is in the repo, without a `sorry`.** The span theorem
  `fact_a_motion_in_four_directions.one_step_exists_in_four_directions` builds a motion for a span
  from a start whose distances are at least `d` (see its header: "From each start with distances at
  least d and relative speeds at most V there is a motion for a span h, from d, G M, and V alone").
  It is the Picard-Lindelof content, already proved. So continuation is **not** an external input.
* **The parent's conclusion needs only (W).** The parent says "distances stay above some `d`". That
  is (W) and nothing more. The continuation is a *different* statement -- "a finite endpoint is a
  collision" -- and it is what the lemma's clause (ii) asks, not what the parent's conclusion asks.

So the program now names **no** `sorry` on the parent's path: (W) is cited from `for_ever_escapes`
and continuation is derived from (W), the machine-checked bounds, and the repo span theorem. The
only `sorry` (Painleve) is reached only by the strong reading. This round removes the Weierstrass
`sorry` by citing the repo proof; the first pass had named it as a new rule, which was wrong.

## 2. Sources, and whether read

| Source | Status |
| --- | --- |
| `three_bodies/for_ever_time.chem.py`, the sorry (lines 1053-1056), `steps_reach_every_time` (1061), and `steps_reach_every_time_when_the_floor_is_given` (1088) | **read in full** |
| `three_bodies/fact_a_motion_in_four_directions.chem.py`, header and `one_step_exists_in_four_directions` (314), `speeds_in_four_have_a_ceiling_while_the_bodies_are_apart` (389), `the_motion_goes_on_in_four_directions` (504) | **read** |
| `three_bodies/fact_the_motion_goes_on.chem.py`, header and `spans_reach_any_time` (63), `two_motions_from_one_start_are_one` (98) | **read** |
| `three_bodies/for_ever_escapes.chem.py`, `a_function_above_zero_on_a_closed_stretch_has_a_floor` (658) and `distances_have_a_floor_up_to_any_time` (689) | **read this round**; `--sorries` on the file leaves no gap in either, so (W) is cited, not open |
| `three_bodies/fact_a_motion_exists.chem.py`, the halving-row lemmas (section 5: `the_row_settles`, `there_is_a_number_for_the_row`, `the_limit_is_above_each_low_side`) | **read this round**; sorry-free (`--sorries`: 26 theorems, resting only on assumptions) |
| `three_bodies/for_ever_after.chem.py`, `only_a_collision_can_end_the_motion` (980) | **read** |
| `three_bodies/for_ever.chem.py` line 53 (`steps_reach_every_time`) and its header | **read** |
| `three_bodies/general_theorem.chem.py` (the sole direct `sorry` is `what_is_left_is_open`, line 328) | **read** |
| `three_bodies/leaves/B-NONH-AUDIT.md` section 1, residual r11 | **read** |
| Wikipedia, "Extreme value theorem" | **read** last pass: statement, compact form, Weierstrass attribution. No `1895` Weierstrass source is mentioned. |
| Wikipedia, "Painleve conjecture" | **read this pass**: "for n = 3 any solution with a finite time singularity experiences a collision singularity"; a collision singularity is "q(t) tends to a definite limit". References: Painleve 1895 Stockholm lectures, and Painleve 1897, *Lecons sur la theorie analytique des equations differentielles* (Hermann, Paris); *Oeuvres de Paul Painleve*, Tome I (1972). |
| Painleve 1895 and 1897 | **primary NOT read.** Only the secondary restatement above. The clause (P2) rests on the read secondary statement, and the primary is named and marked unread. |
| Weierstrass | **primary not located.** The extreme value theorem is standard; I use the read secondary statement. The year `1895` in the sorry is unsupported by anything read. |
| Xia (1988/1992), Xue (2014/2020) | quoted from the read Painleve-conjecture page only; used to say the `n = 3` hypothesis is essential. |

Nothing rests on a source that was only quoted.

## 3. (W): the least distance, proved by hand

**(W1) distances are continuous.** For a motion on an interval, each `r_ij` is continuous there,
and so is `r = min(r_12, r_13, r_23)`. Proof. A solution has `x_i` of class `C^1`, hence
continuous. The norm and the difference of continuous maps are continuous, so each `r_ij` is
continuous; a minimum of finitely many continuous real functions is continuous. `[]`

**(W2) the extreme value theorem.** A continuous real `f` on a nonempty closed interval `[0, T]`
attains its least value. Proof. First `m = inf f` is finite (not `-infinity`): if `f` were
unbounded below, choose `t_n` with `f(t_n) < -n`, so `|f(t_n)| -> infinity`; by Bolzano-Weierstrass
on the closed bounded `[0, T]` some subsequence `t_{n_k} -> t*`, and continuity at `t*` gives
`f(t_{n_k}) -> f(t*)`, contradicting `f(t_{n_k}) -> -infinity`. So `m` is a finite lower bound.
Choose `t_n` with `f(t_n) < m + 1/n`; pass to `t_{n_k} -> t*` in `[0, T]`; continuity gives
`f(t*) = m`, so `m` is attained. `[]`

**(W).** Under the hypotheses of (W) there is `d > 0` with `r_ij(t) >= d` for all pairs and `t` in
`[0, T]`. Proof. By (W1) `r` is continuous on `[0, T]`; by (W2) it attains its least value at some
`t*`; collision-free gives `r(t*) > 0`; set `d = r(t*)`. `[]`

This is a complete proof. It uses completeness of the reals, the Bolzano-Weierstrass property of a
closed bounded interval, and continuity -- the foundations of real analysis. No paper is needed.

The repo already checkpoints the same argument inside chemlean:
`for_ever_escapes.a_function_above_zero_on_a_closed_stretch_has_a_floor` halves `[0, T]`, takes the
half with no floor, and gets the limit point from the `settles` rule (`fact_a_motion_exists`); the
only analytic input is "no jumps", a read join. `distances_have_a_floor_up_to_any_time` applies it
to the three distances. The program cites that theorem, so (W) is not a `sorry`; the hand proof
above is what it stands for.

## 4. (P1): continuation, from the repo span theorem

The statement: a motion that stays collision-free with a positive floor on a tail cannot stop at a
finite time. The classical proof continues past the endpoint; I set out every piece and name the
one that is an external foundation.

**Setup.** The motion is defined on `[0, T)` and `r_ij(t) >= d > 0` on `[0, T)`, with `T < infinity`.
Write `k_ij = G m_i m_j > 0`.

**P1a (energy bound).** The energy
`E = (1/2) sum_i m_i |v_i|^2 - sum_{i<j} k_ij / r_ij` is constant, so on `[0, T)`
`(1/2) sum_i m_i |v_i(t)|^2 <= E + sum_{i<j} k_ij / d =: K`, and `|v_i| <= V_i := sqrt(2 K / m_i)`.
Proof. `E` is a first integral of the Newtonian equations (differentiate and substitute; the inner
products cancel in pairs). This is the repo's `speeds_in_four_have_a_ceiling_while_the_bodies_are_apart`
and `the_energy_stays_the_same_in_four_directions`, both **sorry-free**. From `r_ij >= d`,
`sum k_ij/r_ij <= sum k_ij/d`. `[]` This is machine-checked here as `a_floor_bounds_the_speeds`.

**P1b (acceleration bound).** On `[0, T)`, `|v_i'(t)| <= A_i := sum_{j != i} k_ij / (m_i d^2)`.
Proof. `m_i v_i' = sum_j k_ij (x_j - x_i)/r_ij^3` and `|x_j - x_i| = r_ij`, so each term has size
`k_ij/r_ij^2 <= k_ij/d^2`; divide and add. `[]` Machine-checked here as
`a_floor_bounds_the_accelerations`.

**P1c (pair-closing rate).** With `|v_i|, |v_j| <= V`, `|r_ij'| <= 2 V`, since
`r_ij r_ij' = (x_i - x_j).(v_i - v_j)` and `|v_i - v_j| <= |v_i| + |v_j|`. `[]` Machine-checked here
as `a_floor_bounds_how_fast_a_pair_closes`.

**P1d (the limit state).** As `t -> T^-`, `x_i(t)` and `v_i(t)` have finite limits `x_i*`, `v_i*`.
Proof. For `s < t < T`, P1b gives `|v_i(t) - v_i(s)| <= A_i |t - s|` and P1a gives
`|x_i(t) - x_i(s)| <= V_i |t - s|`. Both right sides go to 0, so the state is Cauchy as `t -> T`.
**The step from a Cauchy family to a limit is completeness of the finite-dimensional space** -- the
one external foundation of (P1). Passing to the limit gives `r_ij* >= d`. `[]` The finite content
(the bound by which the state can move in a short gap) is machine-checked here as
`a_floor_survives_a_short_gap`.

**P1e (restart).** At `(x*, v*)` every distance is at least `d > 0`, and every `|v_i*| <= V_i`. So
the repo's span theorem `one_step_exists_in_four_directions`, applied with floor `d` and speed
ceiling `V`, gives a motion on `[T, T + h)` for `h = h(d, G M, V) > 0`. By uniqueness
(`fact_the_motion_goes_on.two_motions_from_one_start_are_one`) it agrees with the given motion on
`[0, T)`, so it continues it past `T`. `[]`

**P1.** A maximal motion with a finite right endpoint `T*` has no positive floor on any tail: for
each `d > 0` and `t_0 < T*` there is `t` in `(t_0, T*)` with `min_ij r_ij(t) < d`. Proof. A floor on
`[t_0, T*)` lets P1d-P1e restart the motion at `T*`, contradicting maximality. `[]`

So "a motion does not end except in a collision" is proved in the weak sense -- "it ends only where
the least distance goes to 0" -- from (W), the machine-checked bounds, **completeness**, and the
repo span theorem. The only named input is (W); completeness is an ambient foundation, listed as a
join in section 6.

## 5. (P2): one pair meets, cited

(P2) is strictly stronger than P1: a fixed pair's distance has a limit 0. It is **not** a
topological consequence of (P1). Last pass gave a counterexample: with `theta(t) = 1/(1 - t)` on
`[0, 1)` and three collinear points at `0`, `(1 + sin theta)/2`, `1`, the least distance becomes
arbitrarily small (its liminf is 0) while no pair distance converges: `r_12 = (1 + sin theta)/2`
and `r_23 = (1 - sin theta)/2` oscillate over `[0, 1]`, and `r_13 = 1`. These are not a Newtonian
solution; that is the point. So the second clause of the sorry is genuinely dynamical, and is
Painleve's theorem.

**Painleve's theorem, `n = 3`.** For the Newtonian three-body problem with masses `> 0` and `G > 0`,
every finite-time singularity of a solution is a collision: the positions have a finite limit and
at least one pair distance tends to 0. (Read secondary statement: "for n = 3 any solution with a
finite time singularity experiences a collision singularity", a collision singularity being
"q(t) tends to a definite limit".)

**Hypotheses, pinned.** (i) exactly three bodies -- the statement is false for `n >= 4` (noncollision
singularities: Xia, `n >= 5`, 1988/1992; Xue, `n = 4`, 2014/2020; both quoted from the read
secondary page), so `n = 3` is essential, not a convenience; (ii) Newtonian point-mass potential,
`G > 0`, `m_i > 0`; (iii) the singularity is a finite right endpoint of the maximal solution.

**Citation and read status.** Painleve 1897, *Lecons sur la theorie analytique des equations
differentielles* (Hermann, Paris), from the 1895 Stockholm lectures; also *Oeuvres de Paul
Painleve*, Tome I (1972). The year `1895` in the sorry names the lectures; the result is in the
1897 *Lecons*. **The primary was not read**; the statement is taken from the read secondary page,
which also gives the references.

**What the parent needs.** The parent needs only (W). (P1) is what lets a failed run be read as a
collision, and `for_ever_after` states that weaker version and says so. (P2) is needed only if
"collide" means one fixed pair meets. So the strong clause is extra, and citing it does not hold up
the parent's forward step.

## 6. Joins by reading, not checked

1. That the true motion is the repo's Newtonian motion, with `k_ij = G m_i m_j`, and is of class
   `C^1`. (`for_ever_time`; `fact_a_motion_in_four_directions`.)
2. That the energy `E` is conserved, and that the `d` of P1a-P1c is one number.
   (`speeds_in_four_have_a_ceiling_while_the_bodies_are_apart`, `the_energy_stays_the_same_in_four_directions`.)
3. That the repo span theorem **continues** a motion whose distances stay above `d`: its `input`
   floor is `d`, its output floor is `d / 2`, so it applies at the limit state (floor `d`) and
   extends. Its statement is used, not its proof. The continuation is stated only in prose here (the
   theorem bodies are conjunctions of the bound theorems), so the leaf does not formalise this step
   as a `use` of `fact_a_motion_in_four_directions`; it stays a join.
4. **Completeness**: that a Cauchy family of states has a limit in the (finite-dimensional) space
   of states. This is the ambient foundation that turns "the state is Cauchy" into "the limit state
   exists". It is the one external fact of (P1).
5. That the parent is used in the reading "the motion is defined on `[0, T]`" (section 0).
6. That the maximal motion of P1 is the same object as the repo's, so `two_motions_from_one_start_are_one`
   glues the restart to the given motion.

## 7. The dependency finding

The sorry is not on the path to the target. The static graph, checked by reading the imports:

* `for_ever_time.a_motion_ends_only_in_a_collision` is called only by
  `for_ever_time.steps_reach_every_time` (line 1061). The floor-given variant
  `steps_reach_every_time_when_the_floor_is_given` does **not** call it, and says why in its
  docstring.
* `steps_reach_every_time` is called only by `for_ever.the_run_never_gets_stuck` (line 53).
* `use("for_ever")` appears in no program.

So no program reaches the sorry through `general_theorem.chem.py`. This is consistent with the
`general_theorem` header ("There is one, and it is open: ... `what_is_left_is_open`") and with the
audit's own note that the D parent's sole direct `sorry` is `what_is_left_is_open`. The residual's
premise -- that the F2 branch and the parent inherit this sorry -- does not hold. The residual
blocks only the standalone `for_ever.chem.py`.

## 8. Where the obstruction actually is

The first pass named a **new proof rule** as the obstruction. That was wrong, and this round
corrects it. chemlean's rules include, besides polynomial reasoning, induction (`repeats`,
`for_each_n`) and forward invariance (`lasts`, `change`, `happens`, `gronwall`), the convergence rule
`settles` and the combining rule `joined`. `settles` is exactly the nested-interval step of (W): a
row that never rises and has a floor settles at a limit, and `joined` reads the two sides against
it. `for_ever_escapes.a_function_above_zero_on_a_closed_stretch_has_a_floor` uses them to prove
that a function positive and without jumps on `[0, T]` has a floor, and
`distances_have_a_floor_up_to_any_time` applies it to a motion. Both are sorry-free.

What chemlean cannot do is *say* that a motion's distances are continuous; that is read, not
proved. So the obstruction is a **read join**, not a missing rule: the one analytic fact is
"distances change without jumps", the same (W1) of section 3. The compactness itself is carried by
`settles`, which is in the language. So (W) is cited from the repo and is no longer a `sorry`; the
only `sorry` left in the leaf is Painleve, reached by the strong reading alone and not by the
parent.

The alternative that closes D even more cheaply is still open: take the floor as given.
`steps_reach_every_time_when_the_floor_is_given` needs no `sorry`, and `general_theorem` uses it.

## 9. The program, and its checks

`uv run chemlean three_bodies/leaves/b4-f-foundations-weierstrass-painleve.chem.py` reports:

```text
not finished (10 theorems; resting 2 on sorry, 9 on assumptions)
```

`uv run chemlean --sorries` on the same file lists exactly **one** named input:

```text
theorem 'painleve_a_finite_time_singularity_is_a_collision'
  waiting for it: 'a_collision_is_one_pair_meeting'
```

The machine-checked theorems are the two bounds (`a_floor_bounds_the_speeds`,
`a_floor_bounds_the_accelerations`), the finite floor step (`a_floor_keeps_the_pairs_apart`), the
closing-rate bound (`a_floor_bounds_how_fast_a_pair_closes`), and the short-gap floor
(`a_floor_survives_a_short_gap`). `weierstrass_a_continuous_positive_distance_has_a_least_value`
calls `for_ever_escapes.distances_have_a_floor_up_to_any_time`, which `--sorries` shows is
sorry-free. The parent `a_motion_ends_only_in_a_collision` calls the bounds and that theorem, and
has no `sorry`. `ruff check` and `ruff format --check` pass on the program. Full checks (repo ruff,
pytest, `--sorries` on `general_theorem.chem.py`) belong to the final judge.

## 10. Residual f-foundations-r11 after this leaf

* The sorry is split into (W), (P1) and (P2) with exact hypotheses. (W) is now cited from the repo,
  sorry-free; the parent's path has **no** `sorry`.
* (W) is cited as `for_ever_escapes.distances_have_a_floor_up_to_any_time`, whose argument is the
  `settles` halving row and a continuity read join. The earlier "new chemlean rule" framing was
  wrong and is corrected in section 8.
* (P1) is proved from (W), the machine-checked bounds, **completeness**, and the repo span theorem
  (`one_step_exists_in_four_directions`, sorry-free). The classical Picard-Lindelof gap of the
  first pass is closed: the repo already has it.
* (P2), the fixed-pair statement, is cited from Painleve 1897 (secondary read; primary not read),
  and is the one `sorry` left; the parent does not use it.
* The dependency claim is settled: the original sorry is off the critical path to
  `what_is_left_is_open`.
* Still open for strict closure: the Painleve primary (so the strong reading remains a `sorry`), an
  independent sound check, and the six read joins of section 6. Not a chemlean change. The
  alternative that closes D now is the floor-given variant already in the repo.
