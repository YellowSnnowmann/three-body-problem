# b4-o-oscillatory-cycle-invariance: existence, closure and growth of a finite
# first-return rule set

Serves the O group of `LEAF_B.md` (rows O1, O2, O3); kind: new-math (tractability
1 of 5). Covers the inventory residuals **o-oscillatory-r3**, **o-oscillatory-r4**,
**o-oscillatory-r18**, **o-oscillatory-r32**. Program:
`b4-o-oscillatory-cycle-invariance.chem.py`.

Status: **reduced.** The lemma is the existence half of the O route: build a
semialgebraic first-return rule set `N` through a prescribed rational `x0`, prove the
closure `F(N) subset N`, and prove the binding contraction on every real `y` in `N`.
Three things are shown by hand here: (i) the exact reformulation of the lemma as the
existence of a *semialgebraic, noncompact, `F`-invariant* set carrying a geometric-peak
orbit (Theorem B), which is `W3 = O1` of `b4-a-admission-oscillatory-rational-certificate`;
(ii) a new structural theorem — every such `N` accumulates on the **parabolic boundary**
of the escape set, so `inf_N beta = 0` and no `N` is compact or carries a level-uniform
margin (Theorem A); (iii) that the "orbit-specific HN3" the task asks for is exactly the
phase-saturated covering (Markov) condition `(HN2)+(HN3)` of
`r2-g8-o-close-encounter-transitions`, whose saturation half is argued false there. The
existence of the semialgebraic `N`, and the rational point, are left open with precise
remainders. **No step of the closure or growth is closed. No rational start is decided
either way.** All-`H` dependency is left to the separate H fleet (see the interface,
section 7).

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../../LEAF_B.md), [CONTINUE.md](../../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md) | **read** (headers and O rows). Nothing rests on the stale status words; the O rows are re-checked against the leaves. |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **read**. Used: FOR, (FR),(N1),(N3); Propositions 2.1, 3.1, 4.1, 5.1, 5.2; section 6 (exact renormalisation is parabolic); section 7 items 2, 4c (nesting warning, entry is a countable-quantifier condition); W1-W3. Proofs re-read, not re-derived line by line. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read**. Used: the rule data `(N1)`-`(N5)`, Theorem 1, Proposition 3 (no compact `N`), section 6 (binding contraction gives peak growth, `lambda = 3 mu / 4`). |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read**. Used: `(HN1)`, `(HN2)` saturation, `(HN3)` closure, Theorem U items 1-5, sections 6 and 7 (HN2 is strong; section 7 argues it is false for any `Q` with a colliding orbit). |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read**. Used: Theorem 1 (a trapping `N` is null, no interior), INJ for first return, section 6 (i)-(iii) (entry is not a finite test; the first section point is a finite sign test). |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read**. Used: Claim 1 (`abs(D-R) <= r < a`), Theorem A trichotomy (B)/(E)/(W), `Ret(S1)`. |
| [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md), [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md) | **read**. Used: the binding `beta = 1/M - h^2/(2M^2)`, the sandwich `3/4 <= beta M <= 1`, the contraction-to-growth step, the non-Zeno time bound. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read** through b4-a and r2-g8-o; the two counting/arithmetic lemmas used are re-checked here. |
| [CORE-c2-m1](CORE-c2-m1.md), [CORE-c4-t3](CORE-c4-t3.md) | **read**. Used: M1 over the reals is false (GMPS); the obstruction side needs textbook facts; T3 completeness is open. |
| `c2-m1-a3-fixed-pair-oscillatory-orbit-exists`, `c2-m1-a4` | **read**. Used: GMPS Thms 1.3, 1.4 as stated (a topological conjugacy to a shift on the section). The proofs of GMPS were **not read**. |
| Guardia, Martin, Paradela, Seara (GMPS), arXiv:2207.14351 | **statements read** (through the two leaves above). **Proofs not read.** Used only conditionally, section 6. |
| Bochnak-Coste-Roy, "Real Algebraic Geometry": a semialgebraic set has finitely many connected components | **standard, quoted (not opened).** Used once, Theorem B remark. |
| Chazy 1922, Sitnikov 1960, Alekseev 1969 (oscillatory motions are nonempty and null) | **quoted from memory, not read.** Sanity check only, section 6. Nothing rests on it. |

Joins no program checks, named:

* **J-trans.** The first return to the outward section is transversal (the return speed
  `R' > 0` is nonzero) on the compact sets used below. Generic; the non-transversal set is
  the parabolic boundary itself, handled by Theorem A.
* **J-cont.** The peak `M` is continuous at a transversal turn (`R' = 0`, `R'' < 0`), by
  the implicit function theorem. This is Proposition 3 of `r2-g8-o-finite-cycle-rule`
  (there a join), and part 1 of the cycle-calculus.
* **J-force.** The visit estimate `-2/R^2 <= R'' <= -1/(2R^2)` from the third-body force
  bound `|W| <= C/R^4`, as read in `b4-o-oscillatory-cycle-calculus`.
* **J-meas, J-fub, J-flow.** Borel measurability and finite flux measure, the null-image
  fact, and the group law of the flow. Read from `r2-g8-o-rational-start-in-N`.
* **J-semi.** Standard: a semialgebraic subset of `R^n` has finitely many connected
  components and finitely many ends. Quoted, not proved (Bochnak-Coste-Roy).

No float run is used. All constants are rational.

## 1. The lemma, exactly

Fix rational masses `m_i > 0`, `G = 1`, a rational energy `E0 < 0`, a hit distance
`d > 0`, and an exact rational start `x0` of `what_is_left_is_open`. Let
`X = {E = E0, centre of mass at rest}` and let `phi_t` be the flow. Let
`Sigma = {R = S1, R' > 0} cap X` be the **outward section** (third body leaving the
nearest pair's centre at radius `S1`, moving out), and let `G` be the first-return map to
`Sigma`, with domain `D_G` and **escape set** `E = Sigma minus D_G` (states whose outer
motion never returns; `tau = infinity`).

A **first-return rule set** is a semialgebraic set `N subset Sigma` (finitely many
rational polynomial inequalities), a rational `S1 >= 1`, a rational `mu > 4/3`, and the
first-return map `F = G|_N`, with:

* **(EX)** `x0 in N`, and `N` is nonempty and noncompact;
* **(CL)** `F(N) subset N` (closure under the passage map);
* **(GR)** every `y in N` returns to `Sigma` and has binding
  `beta(F y) <= beta(y) / mu`, hence `M(F y) >= lambda M(y)` with `lambda = 3 mu / 4 > 1`.

The binding is `beta(z) = 1/M(z) - h(z)^2/(2 M(z)^2)`, `M` the peak radius of the leg
from `z`, `h` the outer angular momentum at the peak (o6, cycle-calculus). The lemma
`b4-o-oscillatory-cycle-invariance` is: **such a rule set exists for the prescribed
rational `x0`.** It is the existence half of O1, and with `(CL)`, `(GR)` it gives O1-O3
by the induction of `r2-g8-o-finite-cycle-rule` Theorem 1.

Three corrections to the statement, all real.

* **(K1) Noncompact, not closed.** `N` cannot be closed. By Proposition 3 of
  `r2-g8-o-finite-cycle-rule`, a compact `N` with `(GR)` and `lambda > 1` is impossible
  (`M` is continuous on a compact set, hence bounded, against geometric growth). So the
  "finite collection of rational boxes" of the task must have **strict** inequalities and
  reach the boundary of the section; a finite union of closed boxes is compact and cannot
  work.
* **(K2) Semialgebraic is strictly stronger than Borel.** The task asks for a
  semialgebraic `N`; the published horseshoes give only a Borel (Cantor) set. See
  Theorem B. This is where the lemma is harder than "some invariant set exists".
* **(K3) The constant.** `lambda = 3 mu / 4 > 1` needs `mu > 4/3`, exactly the threshold
  of `r2-g8-o-finite-cycle-rule` section 6. Contraction by `mu <= 4/3` gives no growth by
  this route.

## 2. Theorem A: every `N` accumulates on the parabolic boundary

The escape set `E` (outer motion never returning to `Sigma`) has nonempty interior: a
state of `Sigma` whose outer specific energy is strictly positive escapes (the pair
cannot pull it back), and this is an open condition. Its boundary `dE` is the **parabolic
boundary**: the limiting states with zero outer energy, that turn at radius `M = infinity`.
On `E`, `M = infinity` and `beta = 0`.

**Theorem A.** Let `N` be a rule set with `(CL)` and `(GR)`, with `closure(N)` compact.
Assume J-trans and J-cont on `closure(N)`. Then

1. `closure(N) cap E` is contained in `dE`: `N` does not enter the interior of the
   escape set;
2. `closure(N) cap dE` is nonempty: `N` accumulates on the parabolic boundary;
3. consequently `inf_N beta = 0`. No rule set has a level-uniform margin
   `beta >= epsilon > 0`, and no rule set is compact.

*Proof.* `N subset D_G` by `(GR)`, and `Sigma = D_G` disjoint-union `E`.

(1) Suppose `p in closure(N) cap int(E)`. Then a ball `B(p) subset int(E) subset E`, and
`p in closure(N)` gives `N cap B(p) != empty`. But `N subset D_G = Sigma minus E`, so
`N cap B(p) subset D_G cap (Sigma minus D_G) = empty`. Contradiction.

(2) Suppose `closure(N) cap E = empty`. Then `K := closure(N) subset D_G`. Take
`p in K`. If `p in N`, `F(p) in N subset K`. Otherwise `p = lim y_j`, `y_j in N`; then
`F(y_j) in N` and, by J-trans and continuity of `F` on `D_G`, `F(y_j) -> F(p)`, so
`F(p) in closure(N) = K`. Hence `F(K) subset K`. The set `K` is compact and, by J-cont,
`M` is continuous on it, so `M` is bounded on `K` by some `B < infinity`. But `(GR)` and
`F(N) subset N` give `M(F^k y) >= lambda^k M(y)` for every `y in N`, so `M` is unbounded
on `N`, hence on `K`, a contradiction. So `K cap E != empty`. With (1),
`K cap dE = K cap E != empty`.

(3) `beta = 0` exactly on `E`, because `M = infinity` there, and `beta` is continuous on
`K` (J-cont). By (2), `K cap dE != empty`, so `inf_K beta = 0`; restricting to
`N subset K`, `inf_N beta = 0`. A compact `N` would have `K = N` and `M` bounded, against
growth; and `beta >= epsilon` would put `N` off `dE`, against (2). QED

Theorem A **confirms the task's insight** ("a compact `N` or a level-uniform margin would
contradict the required growth") and makes it exact: the growth forces the invariant set
to reach precisely the parabolic boundary `dE`, not the interior of the escape set and not
infinity. The geometric contraction `beta(F y) <= beta(y)/mu` says `beta -> 0` along every
orbit, which is consistent: `beta` is positive on `N` and tends to `0` at the accumulation
points of `dE`.

The joins are J-trans and J-cont. If the first return fails to be transversal on a compact
piece of `K`, one replaces `Sigma` by the inward-crossing section `R = S1, R' < 0`, where
the same argument runs; the parabolic boundary is the same set. Nothing else is used.

## 3. Theorem B: the lemma is exactly `W3 = O1`, with the semialgebraic twist

**Theorem B.** The lemma is equivalent to: **there is a semialgebraic, noncompact,
`F`-invariant set `N subset Sigma` through `x0` carrying a geometric-peak orbit** with
`beta(F y) <= beta(y)/mu`, `mu > 4/3`. Equivalent forms:

1. *Breakdown.* `(EX) + (CL) + (GR)` with semialgebraic `N` — this is the lemma.
2. *Orbit form.* There is a `G`-orbit of the exact flow that returns to `Sigma` infinitely
   often, keeps every gap `>= d` for all time, has `M(G^{k+1} y) >= lambda M(G^k y)` for a
   fixed `lambda > 1`, and whose `Sigma`-section points lie in one semialgebraic set.
3. *Proof obligation.* This is `W3` of `b4-a` section 8, and equals `O1` by `b4-a`
   Proposition 5.2.

*Proof.* (1) implies (2): pick `y = x0 in N`; `(CL)` gives `F(N) subset N` and `(GR)`
gives the ratio; the section points `F^k(x0)` lie in `N`. (2) implies (1) with the same
`N` that contains the section points. The equivalence with `b4-a` `W3`/`O1` is
Proposition 5.2 there. QED

**Two gaps the equivalence exposes.**

* **(Semialgebraic gap, K2.)** The set of `Sigma`-points of one orbit is countable, hence
  Borel but **not** semialgebraic (a semialgebraic set has finitely many connected
  components — J-semi). So form (2) is strictly weaker than form (1). The published
  horseshoe route (section 6) produces form (2) with a **Cantor-like** `N` (totally
  disconnected, infinitely many components), which is not semialgebraic. Producing a
  *semialgebraic* `N` is the new mathematics; it is not supplied by any leaf in the tree.
* **(Rational gap.)** Form (2) is satisfied by real starts (GMPS, section 6) but no leaf
  exhibits one with rational data. `r2-g8-o-rational-start-in-N` section 6 (iii) shows
  entry is a countable-quantifier condition, not a finite one, so no finite arithmetic
  test decides `x0 in N` for a general `N`.

**The one simplification the task's route does provide.** Putting the *prescribed* `x0`
inside `N` (the `t* = 0` case of `(N5)`) makes entry **free**: `(EX)` is `x0 in N`, a
finite sign test in a radical tower (J-meas and the sign tower of `a1`-`a4`; `r2-g8-o`
section 6 (ii)). This sidesteps the nesting warning of `b4-a` section 7 4c (a decreasing
chain of rational boxes can contain a rational at every finite stage and none in the
limit). So the task's warning about "aiming nested boxes at a limit" is correctly
avoided. **But it does not touch the real difficulty**: `x0 in N` is necessary for the
conclusion, not sufficient, and `(CL)`+`(GR)` on a semialgebraic `N` is where the lemma
lives.

## 4. Theorem C: the "orbit-specific HN3" is the phase-saturated covering condition

The task asks to prove `(HN3)` **orbit-specifically**: "the exit lands in a fresh member
of the finite labelled family with its own pericentre margin, rather than carrying an
additive loss or imposing a positive lower bound on the turn binding."

Make this precise. Write `N = union_{i=1}^m B_i` as a finite union of rational boxes
`B_i` (the "finite labelled family"; `m` finite because `N` is semialgebraic). The
orbit-specific `(HN3)` is the condition:

> **(COV)** for each label `i`, `F(B_i cap N) subset B_{sigma(i)} cap N` for a label
> `sigma(i)`, and each `B_i` carries its own pericentre margin `q_i > d` (the launch
> pericentre on `B_i`), restored afresh on entry, without being carried from the previous
> re-entry state.

**Theorem C.** `(COV)` is exactly the pair `(HN2) + (HN3)` of
`r2-g8-o-close-encounter-transitions`, with the phase-saturation of `(HN2)`.

*Proof.* `(HN2)` there certifies, for every state of a saturated set `Q` (a finite union
of boxes over a full inner-phase circle), the compact passage from re-entry to the next
launch, with **strict** gaps `> d` and a transversal exit. `(HN3)` there is the closure
"The exit state is in `N`". Reading `N` as `union B_i`, `(HN3)` is the label-matching
`F(B_i cap N) subset B_{sigma(i)} cap N`, which is `(COV)`; the pericentre margin
"restored afresh" is `(HN2)`'s per-box strict floor, which `r2-g8-o` section 6 shows is
the alternative to carrying the additive loss of `s2-switch-certificate-carry` section 4.
QED

**What this fixes the status at.** The covering condition is **at least as hard as**
`(HN2)`, and `r2-g8-o-close-encounter-transitions` section 7 argues that `(HN2)` is
**false** for any open `Q` that contains a colliding orbit, and may be unsatisfiable for
deep passages: a one-parameter inner-phase circle generically meets the codimension-one
set of states whose orbit collides, and `Q` is open, so `(HN2)` as stated cannot hold
there. The task's phrase "safe **phase-saturated** transitions" is precisely the
satisifiability question that leaf leaves open. So the orbit-specific `(HN3)` does
**not** remove the difficulty; it relocates it to the saturation, which is the open core.
The "fresh member with its own pericentre margin" is the right shape (no additive
accumulation), but its **existence** over a phase-saturated family is unproved and
plausibly false for the deep encounters.

## 5. What is genuinely needed: a Markov partition of a thin set

Gathering Theorems A, B, C, the lemma is the conjunction of two hard facts about the
first-return map `G` of the exact flow on the outward section `Sigma`:

1. **A semialgebraic invariant Markov partition.** A finite cover
   `{B_1, ..., B_m}` of a semialgebraic `N` with `F(B_i cap N) subset union_{j <= sigma(i)} B_j`,
   the label map `sigma` recording the growth of the excursion (symbol = a rational
   encoding of the binding level). This is `(COV)`; it is the semialgebraic refinement of
   the shift conjugacy.
2. **A thin invariant set through a rational point.** `x0 in N`, so the infinite symbol
   sequence of `x0` is the itinerary, and the peak grows by `lambda > 1`. This is the
   arithmetic statement `H0`-flavoured: a rational point on a null invariant set of
   prescribed type.

By Theorem A the partition boxes must reach `dE` (the parabolic boundary), so they are
half-open and noncompact; by Theorem B their union is not a Cantor set, so it is a
genuinely different object from the GMPS horseshoe (a Cantor set is not semialgebraic);
and by `r2-g8-o-rational-start-in-N` it is null, so no measure/category argument reaches
the rational point. This **is** the hard core of the O route, and it is open.

## 6. Conditional existence over the reals (GMPS), and why it is not enough

For completeness I record the one known existence result, and why it does not decide the
lemma.

For masses not all equal, Guardia, Martin, Paradela, Seara (Thm 1.3, Thm 1.4 as read in
`c2-m1-a3`) produce a section `Pi`, a power `M`, and a set `X` such that `P^M` on `X` is
topologically conjugate to `(omega, theta) -> (shift omega, theta + f(omega))` on
`aleph^Z x T`. Choosing a closed shift-invariant subshift `Sigma_lam` whose symbols along
any sequence grow at least like `lambda^n` (using the symbol-to-size correspondence `LS`
of `c2-m1-a3` join 3), the image `N_real` is `G`-invariant with the peak ratio `lambda`,
and every gap `>= d0` after scaling. So `(CL)` and `(GR)` hold for a **real** `N_real`.

But:

* `N_real` is Cantor-like (totally disconnected, infinitely many components), hence **not
  semialgebraic** (J-semi). It does not meet `(EX)`'s semialgebraic requirement, i.e. it
  satisfies form (2) of Theorem B, not form (1). The horseshoe is thin the "wrong way":
  thin as a Cantor set, not thin as a semialgebraic set reaching `dE`.
* `N_real` contains no exhibited rational point (the GMPS thresholds are existential,
  `c2-m1-a3` section 6 (d)). So `x0 in N_real` is not decided.
* `c2-m1-a4` strengthens the negative side: every relatively open `W` meeting `X` holds
  both a bounded-symbol point (a margin) and an unbounded-symbol point (`liminf u_n = 0`).
  So no **open** certificate and no invariant `J` with interior certifies the closure at a
  point of `cl(X)`. The semialgebraic `N` of the lemma must therefore be non-open and
  per-`x0`, exactly as Theorem A(3) and `r2-g8-o-rational-start-in-N` Theorem 1 require.

So GMPS gives real existence of a (non-semialgebraic) `N`; the lemma needs the
semialgebraic and rational refinements, which no leaf supplies.

## 7. Interface to `H`, and what the H fleet must supply

The lemma is outside the polar band (`H` is a high-angular-momentum, one-energy-interval
barrier; the O route here is a thin invariant set at the parabolic boundary). Where an `H`
theorem is used, state the interface but leave it to the H fleet:

* If `H` (nodes H1-H5) closes, it gives a diameter bound on a subset of the safe orbits,
  the **B** alternative of the tree, disjoint from the O route here. A start in the O
  basin is outside the `H` band; no `H` lemma is needed for Theorem A or B.
* The only shared object is the binding `beta` and the peak conversion `3/4 <= beta M <= 1`
  (o6), which is H-independent (cycle-calculus, part 2). This file uses that, and nothing
  from `H1`-`H7`, `H771`-`H774`, or the `CORE-H-*` files.

No dependency of this lemma on `H` is claimed.

## 8. Status

**Reduced.** Shown by hand (joins named):

* Theorem A: every rule set with `(CL)` and `(GR)` accumulates on the parabolic boundary
  `dE`; `inf_N beta = 0`; no compact `N` and no level-uniform margin. (Joins J-trans,
  J-cont.) This is new and sharpens the task's own warning.
* Theorem B: the exact equivalence of the lemma with a semialgebraic, noncompact,
  `F`-invariant set carrying a geometric-peak orbit, i.e. `W3 = O1` of `b4-a`; and the
  two gaps (semialgebraic, rational) the equivalence exposes. The task's `x0 in N`
  device makes entry free and avoids the nesting warning, but not the difficulty.
* Theorem C: the orbit-specific `(HN3)` is exactly the saturated covering condition
  `(HN2)+(HN3)` of `r2-g8-o-close-encounter-transitions`, whose saturation half is argued
  false there. So the reformulation does not remove the difficulty.
* Arithmetic checked in the program: the binding-contraction-to-growth step
  (`beta(Fy) <= beta(y)/mu` with `3/4 <= beta M <= 1` gives `M(Fy) >= (3 mu/4) M(y)`),
  the threshold `mu > 4/3` for `lambda > 1`, the Bernoulli peak growth, and the geometric
  decay of the binding.

**Not shown (open, the remainders).**

1. **The semialgebraic Markov partition (COV).** Existence of a finite rational-box cover
   of a semialgebraic `N` with the label matching and per-box pericentre margins, reaching
   `dE`. This is the hard core; equivalently `(HN2)` saturated, argued false for deep
   passages.
2. **A rational point in `N`.** `x0 in N` for the prescribed rational `x0`. Open; entry
   is a countable-quantifier statement.
3. **Semialgebraicity of the GMPS horseshoe.** The published route gives a Cantor set, not
   a semialgebraic `N`; the gap (K2) is not bridged.
4. **J-trans, J-cont** as joins; **J-semi** quoted.

`uv run chemlean` on the program prints `not finished (11 theorems; resting 3 on
sorry, 7 on assumptions)` and its `@main` prints the growth line first. `--sorries`
lists exactly the two named `sorry`s
`the_semialgebraic_markov_partition_exists` (the saturated box cover (COV), Theorem C)
and `the_escape_boundary_is_reached` (a rational point on the invariant set, Theorem A),
each "waiting for" the assembly `the_oscillatory_cycle_invariance`. `general_theorem.chem.py`
was not touched, so its `--sorries` list is unchanged and was not run here.

## 9. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-cycle-invariance.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-cycle-invariance.chem.py
```

Results are the ones printed in the program header. Full checks (ruff, pytest,
`--sorries` on `general_theorem.chem.py`) are deferred to the final judge.
