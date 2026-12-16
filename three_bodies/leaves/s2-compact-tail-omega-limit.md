# S2 leaf: the infinite compact tail and its omega-limit set

Serves node S2 (and M0) of `LEAF_B.md`. Kind: new math.
**Status: reduced, with part (b) refuted as written and corrected.**

## Sources and joins

Read in this leaf: `the_end_state.totum.py` (the text about `what_j_has_to_be`),
the docstring of `no_wall_is_crossed_one_way_only` in
`what_staying_rests_on.totum.py` (not its proof, `fact_volume_is_kept`), the first
60 lines of `notes/13-j-nohit.md` (section 1). Quoted only, nothing rests on them
beyond the named `sorry`s: Sundman's theorem on triple collision; Levi-Civita/KS
regularisation and the manifold structure of the regularised space; Liouville's
theorem; Poincare recurrence; basic omega-limit facts. Not read: notes 5 and 7.
No paper is used. All textbook facts are textbook, not read here.

Joins made by reading, checked by no program:

- J1. Everything in sections 2, 4, 5 and 6 is hand proof. The program
  `s2-compact-tail-omega-limit.totum.py` checks only the scalar algebra of section 3
  (and the Lagrange identity in the plane). It has three named `sorry`s:
  `tail_lemma_needs_compactness`, `regularised_space_facts`,
  `inertia_stays_away_from_zero` (this last one is H_I below, not a textbook fact).
- J2. The step `(I'/2)^2 + |L|^2 <= 2 I T` in 3D uses the quaternion form of the
  Cauchy-Schwarz inequality. Only the planar scalar identity is checked.
- J3. Liouville's theorem is used for the flow in the original coordinates, in the
  region `F` of section 5, where no regularisation is needed. For a reading in the
  regularised space one needs a measure that the time-changed flow keeps. Quoted.
- J4. "Robust certificate" (section 5) is a definition of what finite validated data
  means. That every interval or box method is robust is a reading, not a theorem.
- J5. A float run is not used anywhere.

## 0. What the statement says, and what is wrong with it

Notation. `I = sum m_i |q_i|^2` (about the centre of mass), `T` kinetic energy,
`E = T - U < 0`, `L != 0` the angular momentum, `g(t) = g_min(t)` the least pair
gap, `X` the regularised phase space with triple collision removed, `Omega` the
omega-limit set of the orbit.

| Claim in the task | Verdict |
| --- | --- |
| (a) `Omega` nonempty, compact, invariant, "valid because Sundman" | **Conditional.** True if the orbit stays away from triple collision for all time (H_I). Sundman excludes triple collision *in finite time*. Uniform `inf I > 0` for `t -> infinity` is stronger and is not derived here (section 3). If `inf g > 0` it holds with no regularisation (section 2). |
| (b) `inf g >= d` iff (b1) and (b2) | **False as written, both ways.** Section 4. Corrected form: section 4, Theorem B. |
| (c) `Omega` meets the binary-collision set iff `liminf g = 0` | **Proved** (section 4). |
| (c') "no hit gives no floor" | Equivalent to: *there is* an orbit with no hit and `liminf g = 0`. **Not decided here.** What is proved: no hit plus `Omega` off the collision set gives a floor, but no computable value (Prop 4). |
| Leaf question: a rational start off symmetry, proved without KAM at the start | **No family found.** Theorem R (section 5) says what any robust method must produce, and gives a new necessary test (the past). |

## 1. Setting

Fix an exact start `x0`, `E < 0`, `L != 0`, no exit (`R(t) <= S1`, `R` the largest
mutual distance, so positions are bounded) and no hit (`g(t) > 0` for all `t >= 0`).

`X` is the phase space regularised at each binary collision and `phi_s` its flow in
the regularised time `s`. Facts used, named `regularised_space_facts` (a `sorry`):
`g` is continuous on `X`; the physical time `t(s) = int (Sundman factor)` is
increasing with `t <= C s`, so `t -> infinity` forces `s -> infinity`, and an orbit with no hit
does not stop at a finite `s`; `{g = 0}` in `X` is the set `Z` of
binary collisions (a smooth submanifold, no triple collision).

## 2. Part (a)

**Proposition 1 (floor case, proved, no regularisation).** If `inf_t g(t) = d0 > 0`
then the orbit stays in `K = {R <= S1, g >= d0, E fixed}`. This set is compact in
the ordinary phase space: positions are bounded, `U <= sum m m / d0` so `T = E + U`
is bounded, hence speeds are bounded. Triple collision is impossible there, as
`I >= c d0^2 > 0`. So `Omega` is nonempty, compact, invariant, and
`dist(x(t), Omega) -> 0` (textbook omega-limit facts, `tail_lemma_needs_compactness`).
Also `Omega subset {g >= d0}` since `g` is continuous and `{g >= d0}` is closed.

**Proposition 2 (general case, conditional on H_I).** Assume

> H_I: `inf_{t>=0} I(t) > 0`.

Then the orbit lies in a compact piece of `X` (positions bounded, `I >= c`, so a
near-collision pair has the third body at a distance bounded below from both, and the
regularised velocities are bounded by the regularised energy equation: **hand join**,
standard, not written out). Hence (a) holds in `X`. Without H_I the orbit may
approach triple collision as `t -> infinity`; then `Omega` lives in a compactification
that adds the triple-collision (McGehee) manifold, which is textbook and not read.

## 3. How far Sundman goes: a lower bound for I

The scalar steps are checked in the program. Let `I'' = 4E + 2U` (Lagrange-Jacobi),
`2T = I'' - 2E`.

- Sundman's inequality: `(I'/2)^2 + L^2 <= I * 2T = I (I'' - 2E)`. (Quaternion
  Cauchy-Schwarz, J2; the planar scalar step is `lagrange_identity_in_the_plane`.)
- Put `I0 = L^2 / (4 |E|)`. On `{I <= I0}`: `I I'' >= L^2/2 + I'^2/4`
  (`a_small_i_gives_half_the_spin_term`).
- With `u = I^(3/4)`: `u'' * I^(5/4) = (3/4)(I I'' - I'^2/4)`
  (`i_to_the_three_quarters_is_convex...`). So on any interval where `I < I0`,
  `u'' >= k u^(-5/3)`, `k = 3 L^2 / 8`, and `u` is convex.
- On a descent (`u' <= 0`) the quantity `u'^2/2 + (3k/2) u^(-2/3)` does not increase,
  because its derivative is `u'(u'' - k u^(-5/3)) <= 0`.

**Lemma 3 (proved by hand, from the above).** Let `M` be an upper bound for `|I'|`
at the times where `I` crosses `I0` downward, and at `t = 0` if `I(0) < I0`. Then
`I(t) >= I0 / (1 + M^2 / (2 L^2))^2` for all `t >= 0`.

Proof. On a maximal interval where `I < I0`, `u` is convex, so it first descends and
then ascends. On the descent, with `a = |u'| at entry = (3/4) I0^(-1/4) M`, the monotone
quantity gives `(3k/2) u^(-2/3) <= a^2/2 + (3k/2) u0^(-2/3)`, so
`u^(-2/3) <= u0^(-2/3) + a^2/(3k)` (`the_dip_depth_bound...`). Here `u^(-2/3) = I^(-1/2)`,
`a^2/(3k) = I0^(-1/2) M^2/(2 L^2)`. So `I^(-1/2) <= I0^(-1/2)(1 + M^2/(2L^2))`. On the
ascent `I` is larger than at the minimum. The same holds on a half-infinite interval.
QED.

So H_I follows from a uniform bound on `|I'|` at entry into `{I < I0}`. `I'` involves
the pair's `r r'` (bounded, as `r' r` is bounded for a Kepler pair with bounded `r`) and
the outer motion, but the partition of kinetic energy among the pairs is not controlled
uniformly in time by anything shown here. **H_I is not proved.** `inertia_stays_away_
from_zero` is the `sorry`. This corrects the task's remark that regularisation is
"valid because triple collision is impossible by Sundman".

## 4. Parts (b) and (c)

Work in the setting of Proposition 2 (or Proposition 1).

**(c), proved.** `Omega` meets `Z` iff `liminf g = 0`.
(=>) A point of `Omega` with `g = 0` is a limit of `x(t_n)`, `t_n -> infinity`, and `g`
is continuous, so `g(t_n) -> 0`. (<=) If `g(t_n) -> 0`, by compactness a subsequence
converges in `X` to some `p`, `p in Omega`, `g(p) = 0`, so `p in Z`. (A limit with
`g = 0` is a binary collision, since triple collision is excluded by H_I.) QED.

**Proposition 4 (no hit is not enough for a number, but is enough for a floor).**
No hit and `Omega cap Z = empty` imply `inf_t g > 0`. Proof: `g` is continuous and
positive on the compact segment `[0, T1]`; after `T1` it is at least `d'/2`, where
`d' = min_Omega g > 0` and `T1` is chosen by `dist(x(t), Omega) -> 0` and
continuity. QED. But `T1` and `d'` are not computable from any finite segment. For
the converse use (c): `liminf g = 0` iff `Omega` meets `Z`. Whether an orbit with no
hit and `liminf g = 0` exists in the full three-body problem is not shown here.
(It is the three-body form of "approaching a collision without reaching it" and I
have no construction.) So (c') stands as an *equivalence of what has to be shown*.

**(b) is refuted as written.** Let `d > 0`.

1. (b) `=>` is false. `inf g >= d` gives only `Omega subset {g >= d}` (closed
   condition), not the strict `d' > d`. The task already marks the equality case as
   separate, but then the claimed equivalence is not an equivalence.
2. (b) `<=` is false. Suppose `g >= d` on `[0, T0]` and `Omega subset {g >= d'}`, `d' > d`.
   Then there is `T1` with `g >= d` for `t >= T1`. Nothing says `T1 <= T0`. On
   `[T0, T1]` the orbit may dip below `d`. In a general flow on a compact space this
   happens: an orbit that starts at `g = 2d`, passes the bad set in a middle window
   and converges to a good fixed point has (b1) for small `T0` and (b2). I have no
   three-body example; the point is that nothing in (b1) and (b2) excludes it.

**Theorem B (corrected (b), proved from the above).** For `d' > d > 0` and a `T0`:
`g >= d` on all `[0, infinity)` iff `g >= d` on `[0, T0]` and the orbit from `T0` on
lies in a closed set `N` with `phi_t(N) subset N` for `t >= 0` and `N subset {g >= d}`.
(=>) Take `N` the closure of the forward orbit from `T0`; it is in `{g >= d}` as the
set is closed. (<=) clear. So the finite data must name a **forward-invariant set
inside `{g >= d}` that contains the state at `T0`**. A statement on `Omega` alone, with
an arbitrary `T0`, is not enough; the closeness of `x(T0)` to `Omega` is not enough
either (`dist(x(t), Omega) -> 0` is not monotone and `Omega` need not be stable).
The tautology `N = closure of the orbit` is useless as a certificate, since it is not
finitely given. Section 5 asks what a finitely given `N` has to be.

## 5. What a finite certificate has to produce

Let `F = F(S1, d)` be the set of states in the energy level with `R <= S1` and
`g >= d` for all `t >= 0`:
`F = {y : R(phi_t y) <= S1, g(phi_t y) >= d for all t >= 0}`.

- `F` is closed (an intersection over `t` of closed sets, the flow being continuous
  on the collision-free set that contains `F`).
- `F` is forward-invariant.
- `F` is contained in the compact set `K` of Proposition 1 (with `d0 = d`). So `F` is
  compact, and no regularisation is needed anywhere in this section.

**Definition (robust certificate).** A finite computation is *robust* at `x0` if it
is a validated enclosure: it concludes the floor for every state of some open box
`U` around `x0` (open in the energy level, or in the full phase space). This is
what interval and Taylor-model methods do (J4). A certificate that uses the exact
membership of `x0` in a thin set (a symmetry plane, a torus) is not robust, and is
outside this theorem.

**Theorem R (proved, J3).** If a robust certificate shows `x0 in F` then:

1. `U subset F`, so `W = int F` is open, nonempty, `x0 in W`, `phi_t(W) subset W`.
2. `A = closure(W)` is compact, `A subset F`, and `phi_t(A) = A` for all real `t`.
   So `A` is a union of whole orbits, and **the whole past of `x0` stays in `A`**:
   `R <= S1` and `g >= d` for all `t <= 0` too.
3. By Poincare recurrence (J3), for almost every `y in W` the orbit of `y`
   returns arbitrarily close to `y` at arbitrarily large times; so `y in Omega(y)`.

Proof. 1: `U` open, `U subset F`, so `U subset int F`. `phi_t(W)` is open and in
`F`, so in `int F = W`.
2: `A` is compact, closed forward-invariant (`phi_t(A) subset closure(phi_t W)
subset A`). By Liouville `vol(phi_t(A)) = vol(A) < infinity`. `A \ phi_t(A)` is open in
`A` (as `phi_t(A)` is compact) and has volume 0. `A = closure(int A)`, so every
nonempty open subset of `A` contains an open subset of the space and has positive
volume. So `A \ phi_t(A)` is empty, i.e. `phi_t(A) = A` for all `t >= 0`. For
`a in A`, `t > 0` there is `a' in A` with `phi_t(a') = a`; flow uniqueness gives
`a' = phi_{-t}(a)`, so the backward orbit exists and lies in `A subset F`. This is
the repository's `no_wall_is_crossed_one_way_only`, restated for `F`.
3: Poincare recurrence for the volume-preserving map `phi_1` on `A`. QED.

**Corollary R1 (a new, finite, checkable necessary test).** A robust certificate of
the floor `(S1, d)` for `x0` can exist only if the *past* of `x0` has `R <= S1` and
`g >= d` for all `t <= 0`. Integrating `x0` backward with validated enclosures to a
time where `R > S1` or `g < d` rules out every robust certificate of that `(S1, d)`
for `x0`. In the language of the leaf: a finite validated segment can show that no
certificate for the future exists, and it is often the *past* that does so. This costs
nothing beyond the segment code already in `s2-validated-segment-floor`.

**Corollary R2 (what the second option of the leaf asks, made precise).** Every
robust method that certifies (b2) for `x0` certifies a nonempty open subset `W` of
`F` and a compact set `A = closure(W)` made of whole orbits that contains it. That is
"the start lies on an invariant set that is a union of whole orbits". Two warnings.

- The set `A` is invariant but need not be a union of level sets of a *smooth* kept
  number. Any invariant set is a level set of its indicator function. A region
  trapped between invariant tori in two degrees of freedom, with a chaotic
  interior, is such an `A`, and the interior has no extra analytic integral. So the
  last clause of the leaf ("forces `J` to be level sets of a kept quantity") holds only
  for the *edge* and only in the weak sense. The text of `the_end_state.totum.py` ("or it
  is a surface of whole motions with no inside") covers it. It is not proved here that
  `J` must be given by a first integral.
- Theorem R gives nothing for non-robust certificates.

**Corollary R3 (what must be true of the dynamics).** If `int F(S1, d) = empty` for
the parameters at hand (for example if generic Arnold diffusion leaves every open
set), no robust finite computation can certify the floor for any start. Conversely a
robust certificate shows that the three-body flow has an open set of safe starts, of
positive volume, with the same `S1`, `d`. That is a theorem about the dynamics, not
about the start; this is why KAM or an equivalent is needed for the set `A` and not
only for the start. This is the same reading as `a_reading_of_one_start_is_a_reading_
of_those_near_it` of the repository (quoted from `the_end_state.totum.py`, not
re-checked).

## 6. What remains

Open pieces, each strictly smaller than the statement:

1. **H_I.** A uniform bound on `|I'|` at entry into `{I < I0}`, or any proof of
   `inf I > 0` for `t -> infinity` when `E < 0`, `L != 0`, no exit, no hit. Lemma 3 gives
   the explicit constant.
2. **Existence for (c').** An orbit with no hit, bounded, `E < 0`, `L != 0` and
   `liminf g = 0`, or a proof that none exists. Equivalent by (c) to an `Omega`
   that meets `Z`.
3. **Stability of `Omega`.** For Theorem B one needs a forward-invariant set around
   `Omega`; a Lyapunov-type condition. Nothing in (b2) gives it.
4. **The leaf question.** A family of rational starts, not on a symmetry, where a
   robust certificate exists without KAM tori. Theorem R shows such a family would
   give a positive-volume invariant set `A` with a floor `d` and no past exit, so
   at least the necessary test of Corollary R1 (backward segment) should be run
   on any candidate. No family is proposed here.
5. **Regularised measure.** Theorem R is stated in `K`, away from collision, where
   Liouville applies directly. For a certificate that uses the regularised flow
   (needed if `d` is tiny and the set is to touch `Z`), the volume invariance of the
   time-changed flow is quoted, not shown.

Not claimed: that any start is certifiable, that (c') has an example, that `A` is
nonempty for any `(S1, d)`.

## 7. Check commands

```sh
uv run totum three_bodies/leaves/s2-compact-tail-omega-limit.totum.py
uv run totum --sorries three_bodies/leaves/s2-compact-tail-omega-limit.totum.py
```

The first reports the five scalar theorems as shown and the file as "not finished",
because three theorems rest on a `sorry`. The second lists exactly those three.
