# b4-r-return-hit-closure-test: closure(Hit) against the safe set {g > 0}

Serves nodes R and M0 of `LEAF_B.md` (residual id **r-return-r17**: hypothesis W of
`m0-tail-spin-floor.md` section 6). Kind: new math. Files: this note and
[`b4-r-return-hit-closure-test.chem.py`](b4-r-return-hit-closure-test.chem.py).

**Status: reduced.** The lemma asks to *decide* W, either by producing a proved exact safe start
in `closure(Hit)` or by proving `closure(Hit)` disjoint from `{g > 0}`. Neither is done, and the
leaf shows why: W is a global dynamical (chaos) question, and the codimension/regularisation
count it asks for — made rigorous here — is *necessary but not sufficient*. What is proved:

* **Theorem R** (section 1): `Hit` is a countable union of codimension-one (planar) or
  codimension-two (spatial) C^1 submanifolds, so it is meager and Lebesgue-null. This replaces
  the hand count of `m0` section 6 by a checked argument with two named analytic inputs.
* **Theorem W** (section 2): the dichotomy `W <=> closure(Hit) cap bd{g > 0} =/= empty`.
* **Theorem D** (section 3): the exact regime of continuous lower bounds. A continuous `f <= g`
  can be positive at `x*` iff `x*` lies in `D = {g_* > 0}` (`g_*` the lower-semicontinuous
  envelope of `g`); the maximal such `f` is `g_*`. The jump example shows this regime is strictly
  smaller than `{g > 0}` in general.
* **Theorem I** (section 4): the codimension data of Theorem R is compatible with both answers to
  W, by two checked finite models and a measure/category example. So no count decides W.
* The applications in both cases of the task (section 5), and two conditional decisions
  (section 6): `Hit` dense `=>` W, and `{g > 0}` open `=>` not W.

`status = reduced`, `strict_closed = false`. No exact rational safe start in `closure(Hit)` is
produced, and no proof that `closure(Hit)` misses `{g > 0}` is offered. The blocking step is named.

## Joins made by reading, and sources

| Item | Read status |
| --- | --- |
| `m0-tail-spin-floor.md` (all) | **read.** Theorem A, B, E; sections 2 and 6 define `Hit`, `g`, W. |
| `b4-s2-tail-b4-analytic-spin-omega-and-w.md` (all) | **read.** Its section 6 states W (as `s2-tail-r45`) and leaves it undecided; its Theorem 1 gives `K(d, S1)` compact. |
| `LEAF_B.md` (nodes R, M0), `CONTINUE.md`, `leaves/README.md` | **read.** |
| Levi-Civita 1904, Kustaanheimo-Stiefel 1965 (regularisation) | **quoted from memory, NOT read.** Named `sorry` `binary_collision_is_regularizable`. |
| Morse-Sard / transversality, Smale-Birkhoff (horseshoe) | **quoted from memory, NOT read.** Named steps in sections 1 and 6. |
| Fejoz, Zhao, GMPS, Xia | **quoted only, NOT read.** Cited as where colliding dense sets or KAM barriers would live; nothing rests on them. |

Joins made by reading (no program checks them, and no source is cited): **none** outside the named
`sorry` steps. The two analytic inputs of Theorem R are named, not joins. The only standing join is
the whole tree's: the true three-body motion satisfies the Newtonian model used below (the model,
not a claim here). No float run is used; every number in the program is exact.

## 0. Setting, and the statement

`G = 1`, exact rational masses `m_a > 0`, centre of mass at rest. Let

* `X` be a compact subset of the level `{H = E0, L = L0, com = 0}`, `E0 < 0`, `L0 != 0`, on
  which the flow is defined off collisions. (Planar: `dim X = 6`; spatial: `dim X = 8`. Both
  counts are in the program.)
* `gap(x) = min_{i<j} |r_i - r_j|`, and `g(x) = inf_{t >= 0} gap(Phi_t x)`, with `g = 0` on
  states that reach a collision. `{g > 0}` is the set of **uniformly safe** states.
* `Hit = { x in X : the forward orbit of x reaches a collision of some pair at a finite t > 0 }`,
  for a genuine collision (a gap equal to 0), following `m0` section 2.

**Hypothesis W.** `closure(Hit)` meets `{g > 0}`: some collision-free state with a uniform
positive gap floor is a limit of colliding states.

**What Theorem E needs.** `m0` Theorem E: if `f: X -> R` is continuous with `f <= g`, then
`f <= 0` on `closure(Hit)`. So the no-go applies only at points of `closure(Hit)`; whether it
applies to *any* safe start is exactly W (up to the N2 refinement of Theorem D). Deciding W is
therefore what fixes whether a continuous explicit bound is even a possible M0 certificate at a
given start. The task's two cases are (a) W true and (b) W false.

## 1. Theorem R: Hit is meager and null (a checked codimension/regularisation argument)

The hand count of `m0` section 6 is: "two conditions on the position at a time, one free time".
Here is the rigorous version.

Fix a pair `{i,j}` with third body `k`, and let `q = r_i - r_j` and `w` be the regularised
binary coordinate (`q = w^2` in the complex Levi-Civita chart, planar; `q = w^2` in the
quaternionic Kustaanheimo-Stiefel chart, spatial), with regularised time `tau`. Write
`Phi_tau` for the flow in the regularised variables and

    G : X x (0, inf) -> R^2 (planar)  or  R^3 (spatial),    G(x, tau) = w(Phi_tau x).

**Theorem R.** `Hit` is contained in a countable union of C^1 submanifolds of `X` of codimension
one (planar) or two (spatial). Consequently `Hit` is meager (first Baire category) and
Lebesgue-null in `X`.

*Proof.*
**(i) Regularity.** By the named step `binary_collision_is_regularizable` (J-R1, textbook LC/KS),
a neighbourhood of a collision of `{i,j}`, with body `k` bounded away, carries a chart in which
`Phi_tau` is C^infty and the collision is the regular point `w = 0`. On `X` every collision is
binary: a triple collision needs `L = 0` (Sundman; `m0` Lemma S re-derives it in the `L != 0`
case), and `L0 != 0` here. The third body is then bounded away, off the `g = 0`-interior, by the
isolated-pair lemma (`m0` Lemma S'); that excluded locus is a further meager set.
**(ii) Transversality.** By the named step `the_first_collision_time_is_a_submersion` (J-R2, a
Morse-Sard-type statement), off a meager set the incidence map `G` is a submersion. Note the
planar `grad_x r_ij^2` vanishes at the collision (`r_ij^2` has a quadratic zero), which is why the
regular chart, not `r_ij^2 = 0`, is used. On the submersion locus `Z_{ij} = G^{-1}(0)` is a C^1
submanifold of codimension 2 (planar) / 3 (spatial) in `X x (0, inf)`.
**(iii) Free time.** Stratify by the collision time: `Z_{ij,n} = Z_{ij} cap { 1/(n+1) <= tau <= n }`,
compact for each `n`. On `Z_{ij,n}` the first-collision-time map `tau(x)` is C^1 (implicit function
theorem, a standard calculus input), so the projection `pr_X` is a local C^1 diffeomorphism and
`Hit_{ij,n} := pr_X(Z_{ij,n})` is an immersed C^1 submanifold of codimension `2 - 1 = 1` (planar)
or `3 - 1 = 2` (spatial).
**(iv) Counting.** `Hit = union over the 3 pairs and all n of Hit_{ij,n}` (the pre-images of the
time windows cover `(0, inf)`), plus the meager degeneracy locus of (i) and (ii). A countable
union of codimension-`>= 1` C^1 submanifolds is meager and null: each `Hit_{ij,n}` is a compact
Lipschitz image of a codimension-`>= 1` set, hence nowhere dense and measure zero. `[]`

The counts `dim X`, `dim Hit`, `codim` for both the planar and the spatial problem are checked
exactly by the program (`the_collision_set_has_codimension_one_or_two`). This is the checked
replacement for the hand count; the two analytic inputs (J-R1, J-R2) are named `sorry` steps.

**Consequence for W, and its limit.** Meagerness and nullness of `Hit` say nothing about
`closure(Hit)`: `Q cap [0,1]` is meager and null with closure `[0,1]`, and the Cantor set is meager
and null with closure itself. So Theorem R alone leaves W open; Theorem I (section 4) makes this
precise.

## 2. Theorem W: the dichotomy

Recall `bd{g > 0} = {g > 0} \\ int{g > 0} = {g > 0} cap closure{g = 0}` (the second equality is
definitional in a topological space).

**Theorem W.** `W` holds iff `closure(Hit) cap bd{g > 0}` is nonempty.

*Proof.* `Hit <= {g = 0}` (a colliding state has infimum of gap equal to 0), so
`closure(Hit) <= closure{g = 0} = X \\ int{g > 0}`. Intersecting with `{g > 0}`,

    closure(Hit) cap {g > 0} = closure(Hit) cap {g > 0} cap (X \\ int{g > 0})
                             = closure(Hit) cap bd{g > 0}.                       `[]`

So W is decided by the boundary of the safe set, not by its interior: every W-witness lies on
`bd{g > 0}`, i.e. is a safe point accumulated by zero-gap points. The program checks the identity
`bd{g > 0} = {g > 0} cap closure{g = 0}` and the equivalence on the finite models
(`the_W_dichotomy_holds_on_both_models`).

## 3. Theorem D: the exact regime of continuous lower bounds

Let `g_*(x) = liminf_{y -> x} g(y)` be the lower-semicontinuous envelope of `g`. Since `g` is an
infimum of the continuous functions `x -> gap(Phi_t x)`, `g` is upper semicontinuous, and `g_*` is
its lower-semicontinuous regularisation, `g_* <= g`. Put

    D = union over n of int{ g >= 1/n } = { x : g >= c > 0 on some neighbourhood of x }
      = { x : g_*(x) > 0 }.

**Theorem D.** For `x*` in `X`:

1. If `f: X -> R` is continuous with `f <= g`, then `f <= g_*`; so `f <= 0` on `closure{g = 0}`.
2. A continuous `f <= g` with `f(x*) > 0` exists iff `x*` lies in `D`.
3. `D <= {g > 0} \\ closure{g = 0}`; the inclusion can be strict.

*Proof.* 1. `f` continuous and `f <= g` give `f(x) = liminf_{y->x} f(y) <= liminf_{y->x} g(y) =
   g_*(x)`. On `{g = 0}`, `f <= g = 0`, so `f <= 0` on the closure.
2. (=>) If `f(x*) = d > 0`, continuity gives `f > d/2` on a neighbourhood `V`; then `g >= f > d/2`
   on `V`, so `x*` in `int{g >= d/2} <= D`.
   (<=) If `x*` in `D`, fix `c > 0` and a neighbourhood `V` with `g >= c` on `V`. Let `phi` be a
   continuous bump with `0 <= phi <= 1`, `phi(x*) = 1`, support in `V`. Then `f = (c/2) phi`
   satisfies `f <= g` everywhere (`f = 0` off `V`, `f = (c/2)phi <= c/2 <= g` on `V`) and
   `f(x*) = c/2 > 0`.
3. If `x*` in `D`, `g >= c` on a neighbourhood `V`, so `V cap {g < c}` is empty, hence `V cap
   {g = 0}` is empty and `x*` is not in `closure{g = 0}`. For strictness see the jump example below.

**The jump example (why (3) is strict).** On `X = R`, set `g(x*) = 1` at a single point and
`g(x) = |x - x*|` otherwise. Then `{g = 0}` is empty, `closure{g = 0}` is empty, `x*` is not in
it, yet `x*` is not in `D` (no neighbourhood has `g >= c > 0`). Every continuous `f <= g` has
`f(x*) = 0`. So the regime `D` is genuinely smaller than `{g > 0} \\ closure{g = 0}`; the extra
points are upward jumps of the upper-semicontinuous `g`. The program checks the criterion on a
finite model (`continuous_bounds_are_positive_exactly_off_closure_of_g_zero`).

**Combining with Theorem W.** `closure(Hit) <= closure{g = 0} <= X \\ D`, so W implies
`D` is a strict subset of `{g > 0}`: W forces a safe start at which *no* continuous lower bound is
positive. The converse fails (the jump example is a `D`-gap with no collision accumulation), so the
no-go for continuous bounds is decided by `closure{g = 0}`, and W is the "collision part" of it.

## 4. Theorem I: the codimension data does not decide W

**Theorem I.** The information "`Hit` is meager and Lebesgue-null, contained in `X`, and `{g > 0}`
is nonempty" is compatible with both W and not-W.

*Proof (worked examples, and finite models checked by the program).*
* **W true, `Hit` meager and null.** On `X = [0,1]` put `Hit = Q cap [0,1]` (meager, null) and
  `g = 1` on the irrationals, `g = 0` on `Hit`. Then `closure(Hit) = [0,1]` meets the nonempty
  `{g > 0}`: W holds. (Not a flow; a category/measure illustration.)
* **W false, `Hit` meager and null.** On `X = [0,1]` put `Hit = {1/n : n >= 2} cup {0}` (meager,
  null) and `g = 1` off `Hit`, `g = 0` on `Hit`. Then `closure(Hit) = Hit` meets `{g > 0}` in
  nothing: W fails. (Also not a flow.)
* **Finite models, checked.** On `X = {0, 1, 2}` with `Hit = {1, 2}`, `g(0) = 1`, `g(1) = g(2) = 0`:
  under the indiscrete topology `closure(Hit) = X` and W holds; under the discrete topology
  `closure(Hit) = Hit` and W fails. Both realise the same "thin `Hit`" data. The program enumerates
  the open sets and checks both (`codimension_data_leaves_W_undecided`).

So the codimension count is sound and necessary but cannot decide W; a dynamical argument is
needed. This is the sense in which the task's codimension/regularisation request is answered: it is
done (Theorem R), and it is shown to be insufficient (this theorem). `[]`

## 5. The two cases of the task

**Case (a): W holds.** Let `z` in `closure(Hit)` with `g(z) > 0`. By Theorem D, `z` is not in `D`,
so there is no continuous `f <= g` with `f(z) > 0`; and `m0` Theorem E gives this directly: for
`x_n in Hit -> z`, `f(z) = lim f(x_n) <= lim g(x_n) = 0`. So **no continuous explicit lower
bound is a possible M0 certificate at `z`.** The no-go is not vacuous: it bites at every W-witness.
The program checks the quantifier pattern of this argument on a finite model
(`theorem_E_rules_out_every_continuous_bound_under_W`).

**Case (b): W fails.** Then `closure(Hit) cap {g > 0}` is empty, and the continuous-certificate
regime is exactly `D = {g_* > 0}` (Theorem D): a continuous `f <= g` can be positive on all of `D`
and on no point outside it. The boundary of the regime is `bd D`; the part of `{g > 0}` excluded
from `D` is `{g > 0} cap closure{g = 0}`, which contains the W-set defined there (empty in this
case) together with the N2-type set `{g > 0} cap (closure{g = 0} \\ closure(Hit))` — safe points
accumulated by *collisionless* zero-gap orbits (`b4-s2-tail-b4-analytic-spin-omega-and-w` section 7
calls these N2). So even when W fails, a continuous bound can still fail to be positive at rational
starts inside `closure{g = 0}`; the certificate regime is `D`, not `{g > 0}`.

## 6. Conditional decisions of W

Two clean sufficient conditions, each resting on a named dynamical input.

**Proposition (density => W).** If `Hit` is dense in `X` and `{g > 0}` is nonempty, then W holds.
*Proof.* `closure(Hit) = X` then meets any nonempty subset of `X`. `[]`
The density is a chaos input: a horseshoe (Smale-Birkhoff) carrying a colliding orbit, or Xia-type
near-collision diffusion. It is **not proved here** (named `hit_is_dense_implies_W`, J-R3).

**Proposition (open safe set => not W).** If `{g > 0}` is open in `X`, then W fails.
*Proof.* `Hit <= {g = 0} = X \\ {g > 0}`; with `{g > 0}` open, `closure(Hit) <= closure(X \\ {g > 0})
= X \\ int{g > 0} = X \\ {g > 0}`, so `closure(Hit) cap {g > 0}` is empty. `[]`
`{g > 0}` open is the Lyapunov-stability scenario: a uniformly safe open region separated from
`Hit`. Its existence is the same barrier input node S2 needs (`m0` Theorem B; class-K barrier of
`c5-s2tail-C4`); **not proved here** (named `a_lyapunov_barrier_gives_not_W`, J-R4). By Theorem D,
`{g > 0}` open forces `D = {g > 0}` (no jump), so in this case the continuous-certificate regime is
the whole safe set.

## 7. Status, sorries, and what blocks the parent

* **Decided:** Theorem R (checked codimension/regularisation, replacing the hand count), Theorem W
  (dichotomy), Theorem D (continuous-certificate regime and its boundary), Theorem I (the count
  does not decide W), and the two case analyses of section 5.
* **Not decided:** W itself (residual `r-return-r17`). No exact rational safe start in `closure(Hit)`
  and no proof that `closure(Hit)` misses `{g > 0}` is offered.
* **Blocking step.** W is equivalent to the existence of a safe orbit that is a limit of colliding
  orbits; this needs the global dynamics (a horseshoe/diffusion, J-R3, or a barrier, J-R4), not
  dimension counting. Until one is proved, `m0` Theorem E remains a conditional no-go whose
  hypothesis (W) is open.
* **Named `sorry`s** (`uv run chemlean --sorries`, five): `binary_collision_is_regularizable`
  (J-R1), `the_first_collision_time_is_a_submersion` (J-R2), `hypothesis_W`, `hit_is_dense_implies_W`
  (J-R3), `a_lyapunov_barrier_gives_not_W` (J-R4).
* **Interface left to the H fleet / node S2.** The class-K barrier input (J-R4) is the S2
  certificate question and is not touched here; the H-dependent spin floor is not used.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-hit-closure-test.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-hit-closure-test.chem.py
```

The first reports `not finished (11 theorems; resting 6 on sorry)` and no error. The second lists
exactly the five named `sorry`s above. No float run. No other file edited; nothing committed. Full
checks (`ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`) belong to the final judge.
