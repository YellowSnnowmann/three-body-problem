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

**Status: proved-conditional; reduced to one named rule.** This pass does three things the first
pass did not.

1. It **sharpens the split to a single external input**. The parent
   `a_motion_ends_only_in_a_collision` -- its conclusion "if nothing collides up to `T`, all
   distances stay above some `d > 0` until then" -- needs only the extreme value theorem (W). The
   continuation step ("a finite endpoint is a collision") needs (W) plus **completeness**, and
   nothing else: the local existence it needs is already in the repo, without a `sorry`, as the
   span theorem `fact_a_motion_in_four_directions.one_step_exists_in_four_directions`. So the
   parent's path has **one** gap, not three, and the whole lemma needs **two** (the second only for
   the strong reading of "collide").
2. It **settles the dependency claim**. The sorry is reached only by `steps_reach_every_time`,
   which is called only by `for_ever.the_run_never_gets_stuck`, and `for_ever.chem.py` is used by
   no program. So the sorry is **off the critical path to `what_is_left_is_open`**: the residual's
   premise, "everything downstream that uses a least distance or continuation inherits this
   sorry", is false.
3. It gives the **precise obstruction**: the missing step is a *proof rule* the language does not
   have (the minimum of a continuous function on a closed interval), not unpublished mathematics.

The program reports `not finished (10 theorems; resting 5 on sorry, 8 on assumptions)` and
`--sorries` lists exactly two named inputs: `weierstrass_a_continuous_positive_distance_has_a_least_value`
(the parent's only gap) and `painleve_a_finite_time_singularity_is_a_collision` (the strong
reading only). `strict_closed = false`, because (W) is a new rule the language would need and the
Painleve primary was not read.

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

So the program now names **one** `sorry` on the parent's path (the extreme value theorem) and
derives continuation from (W), the machine-checked bounds, and the repo span theorem. The second
`sorry` (Painleve) is reached only by the strong reading.

## 2. Sources, and whether read

| Source | Status |
| --- | --- |
| `three_bodies/for_ever_time.chem.py`, the sorry (lines 1053-1056), `steps_reach_every_time` (1061), and `steps_reach_every_time_when_the_floor_is_given` (1088) | **read in full** |
| `three_bodies/fact_a_motion_in_four_directions.chem.py`, header and `one_step_exists_in_four_directions` (314), `speeds_in_four_have_a_ceiling_while_the_bodies_are_apart` (389), `the_motion_goes_on_in_four_directions` (504) | **read** |
| `three_bodies/fact_the_motion_goes_on.chem.py`, header and `spans_reach_any_time` (63), `two_motions_from_one_start_are_one` (98) | **read** |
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
attains its least value. Proof. Let `m = inf f`, finite, since otherwise a sequence with
`|f(t_n)| -> infinity` has, by Bolzano-Weierstrass on the closed bounded `[0, T]`, a convergent
subsequence `t_{n_k} -> t*`, contradicting continuity at `t*`. Choose `t_n` with `f(t_n) < m + 1/n`;
pass to `t_{n_k} -> t*` in `[0, T]`; continuity gives `f(t*) = m`, so `m` is attained. `[]`

**(W).** Under the hypotheses of (W) there is `d > 0` with `r_ij(t) >= d` for all pairs and `t` in
`[0, T]`. Proof. By (W1) `r` is continuous on `[0, T]`; by (W2) it attains its least value at some
`t*`; collision-free gives `r(t*) > 0`; set `d = r(t*)`. `[]`

This is a complete proof. It uses completeness of the reals, the Bolzano-Weierstrass property of a
closed bounded interval, and continuity -- the foundations of real analysis. No paper is needed.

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
`[0, 1)` and three collinear points at `0`, `(1 + sin theta)/2`, `1`, the least distance goes to 0
while no pair distance converges (`r_13` and `r_23` oscillate over `[0, 1]`, `r_12 = 1`). These are
not a Newtonian solution; that is the point. So the second clause of the sorry is genuinely
dynamical, and is Painleve's theorem.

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
   extends. Its statement is used, not its proof; it is not in `leaves/`, so the program cannot
   `use` it.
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

## 8. The precise obstruction

The missing step is a **proof rule**, not a theorem. chemlean's rules are: (i) polynomial
real-algebraic reasoning over `unknown`/`given`/`show`; (ii) discrete-time induction (`repeats`,
`for_each_n`); (iii) continuous-time forward invariance from a start (`lasts`, `change`); (iv)
certificate-based forward existence (`reaches`, `arrival`). None of them yields a **global minimum
of a continuous function on a closed interval from pointwise positivity**. That is exactly the
compactness step of (W): a sequence of times with distance -> 0 has a convergent subsequence whose
limit has distance 0, contradicting positivity. chemlean cannot speak of continuity, of a closed
stretch of time, or of the limit of a sequence of states. `lasts` is the closest rule, and it gives
only a barrier forward from a start, which is strict for the lower bound but says nothing about an
attained minimum on a closed interval.

So to discharge (W) -- and hence the parent's one gap -- chemlean must gain a rule for the minimum
of a continuous function on a closed bounded interval. By this repo's rules that is a **chemlean
change**: a rule, its part in `certificates.py`, its tests, and an ADR, sent as a pull request
("A new rule of proof belongs in chemlean ... and goes there as a pull request. Never make the
checker laxer"). This fleet may not modify chemlean. Therefore residual r11 is blocked on a proof
rule, not on unpublished mathematics: the mathematics is (W) (the extreme value theorem, proved by
hand in section 3) plus completeness (section 4). Both are foundational; neither is deep.

The alternative that closes D **without** the rule is already in the repo: take the floor as given.
`steps_reach_every_time_when_the_floor_is_given` needs no `sorry`, and `general_theorem` uses it.

## 9. The program, and its checks

`uv run chemlean three_bodies/leaves/b4-f-foundations-weierstrass-painleve.chem.py` reports:

```text
not finished (10 theorems; resting 5 on sorry, 8 on assumptions)
```

`uv run chemlean --sorries` on the same file lists exactly **two** named inputs:

```text
theorem 'weierstrass_a_continuous_positive_distance_has_a_least_value'
  waiting for it: 'a_motion_ends_only_in_a_collision', 'the_motion_goes_on_while_the_distances_stay_apart',
  'a_collision_is_one_pair_meeting'
theorem 'painleve_a_finite_time_singularity_is_a_collision'
  waiting for it: 'a_collision_is_one_pair_meeting'
```

The machine-checked theorems are the two bounds (`a_floor_bounds_the_speeds`,
`a_floor_bounds_the_accelerations`), the finite floor step (`a_floor_keeps_the_pairs_apart`), the
closing-rate bound (`a_floor_bounds_how_fast_a_pair_closes`), and the short-gap floor
(`a_floor_survives_a_short_gap`). The parent `a_motion_ends_only_in_a_collision` calls only the
bounds and the one `sorry`. `ruff check` and `ruff format --check` pass on the program. Full checks
(repo ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final judge.

## 10. Residual f-foundations-r11 after this leaf

* The sorry is split into (W), (P1) and (P2) with exact hypotheses, and the parent's path is cut to
  **one** named gap (W). The first pass named three.
* (W) is proved by hand from the extreme value theorem, which is proved too. It is the one new
  **rule** the language would need; named.
* (P1) is proved from (W), the machine-checked bounds, **completeness**, and the repo span theorem
  (`one_step_exists_in_four_directions`, sorry-free). No new `sorry`. The classical
  Picard-Lindelof gap of the first pass is closed: the repo already has it.
* (P2), the fixed-pair statement, is cited from Painleve 1897 (secondary read; primary not read).
* The dependency claim is settled: the sorry is off the critical path to `what_is_left_is_open`.
* Still open for strict closure: a chemlean rule for the minimum of a continuous function on a
  closed interval (a chemlean PR), an independent sound check, and the Painleve primary. The
  alternative that closes D now is the floor-given variant already in the repo.
