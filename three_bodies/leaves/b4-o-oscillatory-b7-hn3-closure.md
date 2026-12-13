# b4-o-oscillatory-b7-hn3-closure: the closure F(N) in N, and the two objects called "the margin"

Group `o-oscillatory`, node O3 of [LEAF_B.md](../../LEAF_B.md). Inventory residual
**o-oscillatory-r32** ("HN3 is M1"). Kind: new-math. Program:
[b4-o-oscillatory-b7-hn3-closure.chem.py](b4-o-oscillatory-b7-hn3-closure.chem.py)
(`uv run chemlean`: 12 theorems; resting 5 on `sorry`, 10 on assumptions; `--sorries` lists two).
This file states the corrected reading of the lemma in full; the three changes that produce it are
listed under "What is new" below, and the reduction itself is not repeated.

## Verdict

**reduced, with the floor clause refuted at the level of the rule set.** The lemma as transmitted
fuses **two different quantities both called "the margin"**, and each is a different statement:

1. **With a turn-margin floor** (`u_n >= m > 0`, where `u_n = I(t_n) - E` is the Kepler energy of the
   inner pair minus the total, at a turn) **HN3 is exactly the bounded-diameter (P)/M1 statement**
   and it is the **H** branch, not this one; on any invariant-growth rule set `N` the binding
   infimum is `0` (accumulation on the parabolic boundary), which forces `inf_N u = 0`, so **no such
   floor exists, orbit-specific or level-uniform** (§2, §3). This is the part of HN3 that is
   **refuted**: the task's premise, that an orbit-specific floor escapes the level-uniform
   obstruction, is false twice over.
2. **With the launch margin** (`J >= j_*`, the `J` of the M1-margin leaves, `J = (kappa/a)(q-d)(Q-d)`)
   HN3 is a **level-uniform** admission clause that contains no outer radius, so it does **not**
   forbid unbounded returns (§4). This is the object HN3's words "the launch margin **restored**"
   name.
3. **Floor-free**, HN3 (closure `F(N) in N` + nondecreasing/growing peaks) is exactly **O1**, which
   is open (§5). The closure itself is automatic for the orbit's own section points, so the whole
   difficulty is the existence.

`strict_closed = false`. Two named `sorry`s (the set-level conclusion `inf_N beta = 0`, and the
honest closure `= O1`), plus the read joins below. **No rational start is decided either way.**

### What is new against the earlier version

The earlier reading showed the forward step "a positive floor gives a per-orbit radius ceiling" and
concluded the floor form is refuted. This version changes three things:

* the dichotomy is stated **both ways** (`floor <=> bounded radius`) and **pinned to the (P)/H
  branch** of [b4-o-oscillatory-c9-m1-interface](b4-o-oscillatory-c9-m1-interface.md) §1, so the
  floor clause is not "false on kind-O orbits" but "the wrong branch of M1";
* the obstruction is now **set-level, not orbit-level**: it is `inf_N beta = 0` on the invariant
  set, via the exact comparability of `u` and `beta` at a turn. This is why orbit-specific flooring
  cannot help: the ceiling uses only the floor's **positivity**, and the invariant set itself
  cannot carry a positive floor;
* the **launch margin** is exhibited as a level constant with no outer radius (§4), which corrects
  the task's premise in the *opposite* direction to the earlier version.

## Sources, read and quoted

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md), [ROUND2.md](ROUND2.md) | **read** (ROUND2 read in part: its O rows and the "review verdict gap" line for `r2-g8-o-close-encounter-transitions`). O rows and the residual index re-checked against the leaves, not trusted as printed. |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read**, in full. `(HN1)` launch admission; `(HN2)` saturation; `(HN3)` closure `F(N) in N`; Theorem U; §7 (`(HN2)` is false for any open `Q` meeting a colliding orbit); §9 ("`closure_of_the_passage_map` (HN3) ... it is M1"). |
| [m2-band-transfer](m2-band-transfer.md) | **read**, in full. §4 (C1)-(C4): margin floor `<=>` radius ceiling; a level-uniform floor forbids unbounded returns. The direct parent of §2. |
| [c2-m1-a1-margin-iff-bounded-apocentres](c2-m1-a1-margin-iff-bounded-apocentres.md) | **read** (statement, §1). The **turn sandwich** `(275/686) B <= u_n R_n <= (345/343) B` at every far turn, `B = G m_k (m_i + m_j)`. Supplies the **converse** of §2. |
| [b4-o-oscillatory-c9-m1-interface](b4-o-oscillatory-c9-m1-interface.md) | **read**, in full. §1: the M1 split into **(P)** bounded diameter (the **H** branch) and **(N)** fixed-pair OS+ (the **O** route); the turn identity `M1 <=> sup_n R_n < infinity`. |
| [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md) | **read**, in full. Theorem A (every invariant set with growth is noncompact and accumulates on `dE`, `inf_N beta = 0`); Theorem B (`= W3 = O1`); Theorem C (orbit-specific HN3 `=` the saturated cover `(HN2)+(HN3)`). |
| [b4-o-oscillatory-a2-invariant-rule](b4-o-oscillatory-a2-invariant-rule.md) | **read**, in full. Theorem A (a rule set is never closed in the section; `N = cl(N) cap D`); Theorem E (the equivalence with a semialgebraic invariant set); the covering condition `(COV)` and its obstruction. |
| [b4-x-integration-oscillatory-itinerary](b4-x-integration-oscillatory-itinerary.md) | **read**, in full. §5 `(HN2)` unsatisfiable as posed and the **pointwise** replacement `(HN2')`; §6(b) "closure `F(N) in N` is (N2) ... it is M1". |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **read**, in full. FOR; Proposition 5.2 (`N` nonempty iff one orbit with the uniform peak ratio); Proposition 6.2 (exact self-similarity is parabolic). |
| [b4-o-oscillatory-real-peak-assembly](b4-o-oscillatory-real-peak-assembly.md) | **read** (header and the binding sandwich section). The binding `beta = 1/M - h^2/(2 M^2)` and `3/4 <= beta M <= 1` at a turn. |
| [CORE-c1-drift](CORE-c1-drift.md), [CORE-c2-m1](CORE-c2-m1.md) | **read**, in full. The M1 margins `u_n` and `J_n = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q-d)(Q-d)`; `j_* = kappa (delta/2)^2/a_hi`; the planar real counterexample to M1 (GMPS). |
| [b4-o-oscillatory-b8-gate-pairchange](b4-o-oscillatory-b8-gate-pairchange.md), [b4-o-oscillatory-c9-m1-interface](b4-o-oscillatory-c9-m1-interface.md) | **read**, in full. HN3 named `closure_of_the_passage_map`; the label-free statewise floor. |
| [o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md), [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md), [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) | **read** (through the leaves above). Peaks `= limsup`; the binding/peak sandwich; `(E*)` open. Not reopened line by line. |
| notes 39, 41, 107, 143, 182 | **quoted, not read here.** Reached through the leaves above; nothing here rests on them directly. |
| GMPS, arXiv:2207.14351 | **quoted** through `c2-m1-a1`/`c9`; **proofs not read.** Used only to say that M1 as an all-orbit statement is false (background, not load-bearing). |

Joins made by reading, checked by no program (each is named where the program uses it):

* **J-sand.** The turn sandwich `(275/686) B <= u_n R_n <= (345/343) B` at every far turn with the
  same pair, `B = m_k (m_i + m_j)`
  ([c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md); [m2-turn-margin-formula](m2-turn-margin-formula.md)).
  Only the two positive constants are used, so their values are not load-bearing.
* **J-bind.** The binding `beta = 1/M - h^2/(2 M^2)` and the at-peak sandwich `3/4 <= beta M <= 1`
  ([o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md),
  [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md)).
* **J-peak.** At a turn (`R' = 0`, `R'' < 0`) the peak `M` of the leg equals the turn radius `R_n`.
* **J-A.** Theorem A of [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md),
  for `N` with `F(N) subset N`, the growth contraction, and compact `closure(N)`: `N` accumulates
  on the parabolic boundary `dE`, where `beta = 0`. The infimum used here, `inf_N beta = 0`,
  follows directly from the contraction alone (`beta(F y) <= beta(y)/mu`, `mu > 1`) and does not
  need the compactness hypothesis; see §3, Step C.
* **J-peri.** Launch admission `(HN1)`: at a launch `a in [a_lo, a_hi]`, `e <= 1 - eta`, and
  `d < a_lo eta` ([r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md)
  `(HN1)`; [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md)).
* **J-eq.** Floor-free HN3 (closure + growth) `<=>` O1
  ([b4-a](b4-a-admission-oscillatory-rational-certificate.md) Proposition 5.2;
  [cycle-invariance](b4-o-oscillatory-cycle-invariance.md) Theorem B).

No float run is used. All constants are rational.

## 1. The lemma, and the two margins it fuses

Fix rational masses, `G = 1`, energy `E < 0`, hit distance `d > 0`, and the section radius `S1`. Let
`Sigma = {R = S1, R' > 0}` be the outward section, `F` the first-return map on a set `N subset Sigma`.
HN3, as transmitted, is:

> **HN3.** `F(N) subset N`: the exit state of the compact passage returns to `N`, with the launch
> margin **restored** and peaks nondecreasing, **with an orbit-specific margin floor**.

Here "peaks nondecreasing" is read in the strong sense used by the O route,
`M(F^{k+1} y) >= lambda M(F^k y)` for a fixed `lambda > 1` (growth, `(N3)`;
[r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) §9, "peaks grow
`(N3)`"). The literal weak reading `M(F y) >= M(y)` is not used: it gives neither the growth
contraction (J-A, §3) nor the ratio (c) of Theorem 7.

The sentence fuses **two different quantities** called "the margin":

1. **The turn margin.** At the `n`-th turn `R' = 0`, `R'' < 0`, put `u_n = I(t_n) - E`, `I` the Kepler
   energy of the inner pair. A **turn-margin floor** is `m > 0` with `u_n >= m` for all `n`. This is
   the object of M1. The task's parenthetical ("a floor valid on all orbits of a level would forbid
   unbounded returns") names **this** quantity, via [m2-band-transfer](m2-band-transfer.md) §4 (C4).
2. **The launch margin.** At a launch (outward crossing `R = S1`) the pair is a Kepler ellipse of
   semi-major `a` and eccentricity `e`; the **launch margin** is
   `J = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q-d)(Q-d)`, `q = a(1-e)`, `Q = a(1+e)`,
   `kappa = m_i + m_j` ([CORE-c1-drift](CORE-c1-drift.md) §1). It involves the **inner pair's size**,
   not the outer radius. HN3's words "the launch margin **restored**" name **this** quantity
   ([r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) §9: "the launch
   margin `J >= j_*` is restored").

Everything below separates the two, and shows that the phrase "orbit-specific margin floor" attaches
to the wrong branch for the O route.

## 2. The turn-margin dichotomy: floor `<=>` bounded radius (the (P)/H branch)

The turn sandwich (J-sand) is pointwise on the orbit, with constants `clo = 275/686` and
`chi = 345/343` and one fixed `B` while the pair is fixed.

> **Theorem 1 (forward).** `u <= chi B / R_n` and `u >= m > 0` give `R_n <= chi B / m`.
> Only the **positivity** of `m` is used; nothing uses that `m` is the same for every orbit.
> Program: `a_turn_margin_floor_forces_a_per_orbit_radius_ceiling`.

> **Theorem 2 (converse).** `clo B / R_n <= u` and `R_n <= Rmax` give `u >= clo B / Rmax`.
> Program: `a_radius_bound_forces_a_per_orbit_turn_margin_floor`.

> **Theorem 3 (the dichotomy).** With the full sandwich at every far turn,
> `inf_n u_n > 0  <=>  sup_n R_n < infinity`, with the constants above. Program:
> `the_turn_margin_floor_and_the_bounded_diameter_are_the_same_statement`.

Theorem 1 is the earlier leaf's ceiling step. **Theorem 2 is new here** and makes the statement an
equivalence: a turn-margin floor is exactly a bounded turn radius. This is the turn identity of
[b4-o-oscillatory-c9-m1-interface](b4-o-oscillatory-c9-m1-interface.md) §1 ("M1 holds for one orbit
exactly when `sup_n R_n < infinity`"). So:

> **HN3 with a turn-margin floor is the (P)/M1 statement, the H branch of the M1 split.**
> It is not the O-transition clause. The two are disjoint alternatives of the c4 trichotomy
> (bounded diameter vs fixed-pair OS+).

Nothing in Theorems 1-2 uses level-uniformity. So reading "orbit-specific" as "the floor may depend
on the orbit" **buys nothing**: the same `m > 0` produces the same ceiling. This corrects the task's
premise directly.

## 3. Set-level obstruction: no floor on an invariant-growth rule set

The earlier leaf's refutation was orbit-level ("a kind-O orbit diverges, so `u_n -> 0`"). The sharper
form is **set-level**: the obstruction is a property of the invariant set itself.

**Step A: `u` and `beta` are comparable at a turn.** At a turn, `M = R_n` (J-peak); the binding obeys
`3/4 <= beta M <= 1` (J-bind) and the margin obeys `clo B <= u R_n <= chi B` (J-sand). Hence

    clo B beta <= u <= (4 chi / 3) B beta.

Program: `the_turn_margin_and_the_binding_are_comparable_at_a_turn`. So `inf u > 0 <=> inf beta > 0`
along the turns, with the same constants.

**Step B: a turn floor is a binding floor.** From `u <= (4 chi B/3) beta` and `u >= m > 0`:
`beta >= 3 m / (4 chi B) > 0`. Program: `a_turn_margin_floor_is_a_binding_floor`. Contrapositive:
`inf beta = 0 => inf u = 0`.

**Step C: `inf_N beta = 0`.** For `N` with `F(N) subset N` and the growth contraction
`beta(F y) <= beta(y)/mu`, `mu > 4/3`, take any `y in N`: then `F^k y in N` and
`beta(F^k y) <= beta(y)/mu^k -> 0`, so `inf_N beta = 0` (and `beta >= 0`, so the infimum is not
negative). This uses only the contraction. Theorem A of
[b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md) adds the structural
statement (with `closure(N)` compact, `N` accumulates on the parabolic boundary `dE`, where
`beta = 0`), but the conclusion used here does not need it.

> **Theorem 4 (the set-level obstruction).** No nonempty `N` with `F(N) subset N` and growth carries
> a positive turn-margin floor: J-A gives `inf_N beta = 0`, Step A gives `inf_N u = 0`. Program:
> `no_rule_set_with_growth_carries_a_turn_margin_floor` (rests on the named `sorry`
> `the_binding_infimum_is_zero_on_an_invariant_growth_set`, J-A, cited not re-proved).

This is the sharp correction of the task's premise. The floor fails **not because one orbit
diverges** but because the **invariant set cannot carry a positive floor at all**: it must
accumulate on the parabolic boundary. Hence the task's remedy ("a bespoke invariant/barrier for the
one orbit") is impossible — there is no orbit-specific floor to find, and making the floor
orbit-specific does not change the set that carries it. This agrees with
[cycle-invariance](b4-o-oscillatory-cycle-invariance.md) Theorem A and with
[CORE-c2-m1](CORE-c2-m1.md) §2 (a4): no **open** certificate, no `J` with interior, certifies the
closure at a point of `cl(X)`, so the invariant set must be non-open and per-`x0`.

## 4. The launch margin is a level constant with no outer radius

The object "restored" by HN3 is the launch margin `J`, not the turn margin. Two facts, both checked.

> **Theorem 5 (identity).** `J = |s|^2 - 2 kappa d + kappa d^2/a`, with `|s|^2 = kappa a (1-e^2)`,
> equals `(kappa/a)(q-d)(Q-d)` for `q = a(1-e)`, `Q = a(1+e)`. Program:
> `the_launch_margin_identity`.

> **Theorem 6 (level floor).** Under `(HN1)` (`a in [a_lo, a_hi]`, `e <= 1 - eta`, `d < a_lo eta`,
> `kappa > 0`),
>     J >= (kappa / a_hi) (a_lo eta - d)^2 =: j_* > 0.
> Program: `the_launch_margin_floor_is_level_uniform`.

The expression for `j_*` contains `kappa, a_lo, a_hi, eta, d` and **no outer radius `R`**. So the
launch-margin floor is **level-uniform** and **does not forbid unbounded returns** — unlike the turn
floor of §3. This is the mirror image of the task's premise: the quantity the task worried about
(the one whose level-uniform form forbids unbounded returns) is the **turn** margin, and the
quantity HN3's words name (the launch margin) is already level-uniform. So "orbit-specific" is
neither needed nor possible, and HN3's useful content is the **closure**, not the floor.

At a launch in `(HN1)` the floor is just the launch admission (pericentre `q > d`), which is node A
of the tree, not the transition clause. So `J >= j_*` at every launch is harmless for O.

## 5. The honest HN3 is the closure, and it is exactly O1

Drop the floor. The honest HN3 is the **floor-free closure**:

> **HN3'.** `F(N) subset N`; the peaks are nondecreasing, indeed growing by the binding contraction.

> **Theorem 7.** HN3' holds for a rational start `x0` **iff** there is an orbit of the exact flow that
> (a) returns to `Sigma` infinitely often, (b) keeps every gap `>= d` for all time, and (c) has
> `M(F^{k+1} y) >= lambda M(F^k y)` for a fixed `lambda > 1`. This is O1.

*Proof.* (`<=`) Take `N = {F^k y : k >= 0}` (the orbit's own section points). Then `F(N) subset N` by
construction and (c) is the growth. (`=>`) Any nonempty `N` with `F(N) subset N` and growth carries
such an orbit. This is [b4-a](b4-a-admission-oscillatory-rational-certificate.md) Proposition 5.2;
[cycle-invariance](b4-o-oscillatory-cycle-invariance.md) Theorem B. The countability of
`N = {F^k y}` is what makes the **semialgebraic** strengthening strictly harder, but it does not
change the equivalence at the level of HN3'. QED

The program names this as the open `sorry` `the_hn3_closure_is_the_open_o_core` and assembles
`the_honest_hn3_is_the_open_o_core`. **The point of Theorem 7:** the closure `F(N) subset N` is
**automatic** for the orbit's own section points, so the closure is *not* the difficulty; the
difficulty is the existence of the orbit, which is O1. The "peaks nondecreasing" clause is the
binding contraction `beta(F y) <= beta(y)/mu`, `mu > 4/3` (the strong reading fixed in §1), which
with J-bind gives
`M(F y) >= (3 mu/4) M(y) > M(y)`; the program of the sibling
[b4-o-oscillatory-real-peak-assembly](b4-o-oscillatory-real-peak-assembly.md) checks that ratio.

## 6. Interface to H (stated only, not used)

By §2, HN3-with-a-turn-margin-floor is the **(P)** branch of M1: a diameter bound `sup_n R_n <=
chi B/m` on a stated family with a common margin `m > 0`. **That branch is the H obligation**
([b4-o-oscillatory-c9-m1-interface](b4-o-oscillatory-c9-m1-interface.md) §1, §7) and is routed there;
this leaf uses no polar-band input, and no `H1`-`H7`, `H771`-`H774` or `CORE-H-*` file. The only
shared object is the binding `beta` and the peak sandwich `3/4 <= beta M <= 1` (J-bind,
cycle-calculus), which is H-independent. If H closes it supplies the **(P)** row, which is the
**opposite** of the O route's needs (a start in the O basin has divergent peaks, so it is not
diameter-bounded and no H lemma applies to it).

## 7. What is shown, what is open

**Shown (by hand; joins named; arithmetic checked in exact rational chemlean).**

* §2 Theorems 1-3: the turn-margin floor `<=>` a bounded turn radius, per orbit; the dichotomy is the
  (P)/M1 statement = the H branch. Orbit-specific `=` level-uniform.
* §3 Theorem 4 (with Steps A-C): the **set-level** obstruction — no invariant-growth rule set carries
  a positive turn floor. The obstruction is accumulation on the parabolic boundary, not one orbit's
  divergence.
* §4 Theorems 5-6: the launch margin identity and the level floor `j_*`, with no outer radius.
* §5 Theorem 7: the honest (floor-free) HN3 is the closure `+` growth `=` O1.

**Not shown (open, each with its exact place).**

1. `the_binding_infimum_is_zero_on_an_invariant_growth_set` (J-A). The set-level conclusion
   `inf_N beta = 0` for an invariant-growth `N`. It follows directly from the contraction (§3,
   Step C); [cycle-invariance](b4-o-oscillatory-cycle-invariance.md) Theorem A supplies the
   structural accumulation statement. Kept as a named `sorry` because the program has no
   set-infimum construct; not re-proved inside chemlean.
2. `the_hn3_closure_is_the_open_o_core` (O1). A rational start with the closure and the growth ratio.
   Equal to O1; open in every O leaf. This is the honest remainder of the lemma.
3. The read joins J-sand, J-bind, J-peak, J-A, J-peri, J-eq. Not program-checked here.
4. The transitions: the **phase-saturated** `(HN2)` is false for any open `Q` meeting a colliding
   orbit ([r2-g8-o](r2-g8-o-close-encounter-transitions.md) §7;
   [b4-x-integration](b4-x-integration-oscillatory-itinerary.md) §5), so no finite cover certifies
   it; the correct per-start form is the **phase-sliced** `(HN2')` (the actual re-entry phase, a
   function of the state). This leaf does not address the transitions (they belong to `b6`/`b8`);
   it records that HN3 (closure) remains the target.

No step of the closure is closed. No rational start is decided either way.

## 8. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-b7-hn3-closure.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b7-hn3-closure.chem.py
```

First command prints the four `@main` lines and ends
`not finished (12 theorems; resting 5 on sorry, 10 on assumptions)`. Second command lists exactly two
named `sorry`s: `the_binding_infimum_is_zero_on_an_invariant_growth_set` (waiting for
`no_rule_set_with_growth_carries_a_turn_margin_floor` and
`hn3_with_a_turn_margin_floor_is_not_the_o_clause`) and `the_hn3_closure_is_the_open_o_core` (waiting
for `the_honest_hn3_is_the_open_o_core` and `hn3_with_a_turn_margin_floor_is_not_the_o_clause`).
`uv run ruff check` and `uv run ruff format --check` pass. No float run is used.
`general_theorem.chem.py` was not touched, and its `--sorries` was not run here (full checks belong
to the final judge). This leaf edits no old leaf.
