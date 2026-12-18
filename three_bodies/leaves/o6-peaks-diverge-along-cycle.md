# O6 leaf: the peak of a trip is fixed by its binding

Serves node O2 of LEAF_B.md. Status: **proved-conditional**, on the named join
J2 below and the reading in J1. One totum file checks the algebra:
`o6-peaks-diverge-along-cycle.totum.py` (one sorry, exactly J2; J1 is checked
for every state, up to its reading).

## Sources and joins

- [Note 143](../notes/143-b-infinite-matches.md) sections 1, 3, 4, 7. **Read.**
  Used: the statement that maxima exceed targets (section 1), the choice of
  `b_i` "by note 38" (section 3), the diagonal limit with bindings in compact
  intervals inside `(0, b_i)` (section 4), no ratio bound on binding scales
  (section 7). Their proofs are note 143's, not rechecked.
- [Note 41](../notes/41-b-matched-limits.md) sections 1 and 3. **Read.**
  Used: `|h| < H` with the pair nearest, `H^2/S + C/S^2 < 1/2`, `R'' <= -1/(2R^2)`.
- [Note 38](../notes/38-b-critical-time.md) section 1, equation (2). **Read.**
  It states `beta M -> 1`. This leaf replaces that limit by an explicit
  two-sided inequality. Note 38's own proof of (2) is not used.
- [Note 39](../notes/39-b-reentry.md) section 1, the formula
  `beta = 1/M - |b_M|^2/(2 S M^2)`. **Read.** J1 is this formula.
- [o2-visit-peak-time-lower-bound.md](o2-visit-peak-time-lower-bound.md)
  (a sibling leaf in this repo). **Read.** Used for the durations in section 4.
- Note 142 (strict clearance, `B_m` asymptotic). **Not opened.** Used only as a
  black box in the "gaps >= d" part (section 4, item 3).

Joins made by reading, checked by no program:

- **J1 (binding at the peak).** The binding of a trip is
  `beta = 1/M - h^2/(2 M^2)`, where `M` is the peak radius and `h = |Y x V|`
  at the peak. This is the outer Kepler energy at the turn with its sign
  flipped, since `R' = 0` there and `|V| = |h|/M`. In note 38/39 units
  (scaled by `S`) the binding is `S` times this one. Both are checked by
  `binding_at_the_peak`, for every place `Y` (not 0) and velocity `V` in space:
  `Y.V = 0` gives `2 b M^2 = 2M - |Y x V|^2` with `M = |Y|`,
  `b = 1/|Y| - |V|^2/2`, and `Y = S xi`, `V = zeta/sqrt(S)` give
  `1/|xi| - |zeta|^2/2 = S b`. What is read: that `Y`, `V` are the far body's
  place from the pair centre and its velocity (note 41's units, outer Kepler
  energy `|V|^2/2 - 1/|Y|`), that a peak is a turn (`R' = Y.V/R = 0`), that
  note 38's `beta = -F` at the maximum is `1/|xi| - |zeta|^2/2`, and that the
  `b`, `M`, `j` of the other theorems are these.
- **J2 (visit bounds).** On every visit `M >= S`, `h^2 <= H^2`, and
  `S > 2 H^2` (note 41 section 1: `H^2/S < 1/2`).

A float run is not used anywhere.

## 1. What the statement gets wrong, and the corrected form

The task text suggests the relation `M ~ P/|binding|` from "the ratio of outer
binding to the outer energy at S". Two readings fail.

1. **Hypothesis H alone is too weak.** From `-2/R^2 <= R'' <= -1/(2R^2)` one gets
   only `1/S - 1/M <= v(S)^2 <= 4 (1/S - 1/M)` (o2 leaf, inequality (E)). Taking
   `M = infinity` is consistent with every `v(S)^2` in `[1/S, 4/S]`. So the speed at
   `S` cannot force a large peak. The factor-4 window is too wide.
2. **The binding measured at `S` is not enough either.** Write
   `B(R) = v^2/2 + h^2/(2R^2) - 1/R`. Then `dB/dt = v (e.W) + h h'/R^2`, with
   `|W| <= C/R^4` and `|h'| <= C/R^3` (note 41 sections 1, 2). Integrated over the
   ascent, `B(S)` and `B(M)` differ by a term of size about `S^-3`, which does not
   tend to zero with the binding. So `1/M = -B(S) + O(S^-3)` carries an error that
   does not shrink as `M` grows. (This is my own computation from the cited bounds,
   not a line of note 143.)

The sound reading is the one note 143 uses. The binding `beta` is the coordinate
**at the maximum** (note 38, `beta = -F`, `F` taken at the endpoint; note 39,
`E, beta, Z, alpha` "at the maximum"). Then the peak is a function of `beta` by
pure algebra and no tidal error enters. That is what is proved here.

## 2. The one-step relation

**Proposition 1.** Under J1 and J2, for every visit with binding `beta > 0`,

    3/(4 beta)  <=  M  <=  1/beta.        equivalently   3/4 <= beta M <= 1.

*Proof.* J1 gives `2 beta M^2 = 2M - h^2`.

- Upper. `h^2 >= 0`, so `beta M^2 <= M`. Divide by `M > 0`: `beta M <= 1`.
- Lower. By J2, `h^2 <= H^2 < S/2 <= M/2`. So `2 beta M^2 >= 2M - M/2 = 3M/2`.
  Divide by `2M`: `beta M >= 3/4`. QED

Checked in totum: `the_binding_is_at_most_one_over_the_peak`,
`the_binding_is_at_least_three_quarters_over_the_peak`.

**Remark (sharper form).** `1 - H^2/(2M) <= beta M <= 1`. So `beta M -> 1` as
`M -> infinity`, which is note 38 (2) with an explicit rate. The constant `3/4` is this bound once `M > 2 H^2`, where `H^2/(2M) < 1/4`.

**Corollary 2 (choice of the binding bound).** Fix a target `T > 0`. Put
`b0 = 3/(4T)`. Every visit with binding `0 < beta < b0` has `M > T`.

*Proof.* `4 beta M >= 3 = 4 b0 T > 4 beta T`, so `M > T`. QED
(totum: `a_small_enough_binding_forces_a_high_peak`.)

For note 143 section 3, take `T = max(t_i, i + 2S)` and
`b_i := min(b_i^old, 3/(4T))`, where `b_i^old` is every other upper bound the
construction already imposes. The requirement "all bindings below `b_i` give maxima
above the target and above `i + 2S`" is then met by Corollary 2, with no appeal to
the asymptotics of note 38. Since each other requirement is also an upper bound on
`beta`, taking the minimum keeps all of them.

**Units of `b_i` and the target.** Scaling gives `beta_scaled * M_scaled =
beta * M` (the factors `S` and `1/S` cancel), so the product bound `3/4 <= beta M <= 1`
holds in either unit system. The rule `b_i <= 3/(4T)` is valid if `b_i` and `T` are
both unscaled, both scaled, or `b_i` scaled with `T` unscaled (then
`3/(4T) <= 3S/(4T)` since `S >= 1`). It is NOT valid for an unscaled `b_i` with a
target `T` given in scaled radius: there use `b_i <= 3/(4 S T)`. Note 143 section 3
does not say which it means (it mixes "i + 2S" with note 38's scaled `M`); state the
unit when this rule is wired in. (Added by adversarial check; a hand join.)

## 3. Independence from the transition errors

`b0` depends only on `T`. It does not depend on `S`, `H`, `C`, the masses, the
tolerances, the radii `r_i`, the boxes, or the middle passages. The only inputs
on the visit are J1 and J2, and J2 is a property of every visit on the level, not
of the construction. So the divergence rate (how fast `T_i` may grow) is free, and
the errors of the transitions only restrict `b_i` further downwards. Note 143
section 7 says there is no lower bound on the ratio of successive binding scales.
That is consistent: `b_i` may be as small as needed, and `M_i >= 3/(4 beta_i)`
grows as `beta_i` falls.

## 4. The orbit: unbounded, not escaping, gaps

Take the orbit of note 143 sections 3, 4 and 7, with each trip `i` having binding
`beta_i` in a closed interval `I_i` inside `(0, b_i)`.

1. **Peaks.** Each trip is an actual safe visit of the limit orbit (a returning
   trip from `S` to `S`). J1 and J2 hold for it, with its own `beta_i <= max I_i <
   b_i`. By Corollary 2, `M_i > T_i`. The strictness survives the diagonal limit
   because `I_i` is closed and sits strictly inside `(0, b_i)`. Hence
   `limsup R >= sup M_i = infinity`, whenever `T_i -> infinity`.
2. **No escape.** Every trip returns to `R = S`. The trips are disjoint, ordered
   in time, and infinitely many. So there are times `t_i -> infinity` (the return
   times, once the durations below show the visits fill all of the future) with
   `R(t_i) = S`. So `R` does not tend to infinity, and `liminf R <= S`. The orbit is
   unbounded and does not escape.
3. **Times.** Each visit lasts at least `2 c1 M_i^(3/2) - 2 C0`, with `c1 = pi/4`,
   by the o2 leaf (hypothesis H there is the `v'` bound of note 41, which J2
   covers). So `D_i -> infinity` and `sum D_i = infinity`. The orbit is defined for
   all forward time.
4. **Gaps >= d.** This is note 143's own claim (strict clearance of each leg and
   passage, note 142, and the limiting statement in section 4). It is **not**
   re-derived here. I take it as a black box named J3 (Note 142, not opened).

So items 1 to 3 are proved from J1 and J2 and note 143's construction; item 4
rests on note 143 and note 142.

## 5. What remains

- J1: checked by `binding_at_the_peak` (the binding at a turn and its scaling by
  `S`). Only the reading of J1 above is left.
- J2: the output of note 41 section 1. Not rechecked here.
- J3: gaps >= d, from notes 142 and 143.
- The claim of note 143 that a **single** orbit exists with these bindings
  (fixed point in sections 4 and 7) is not part of this leaf.

Status: **proved-conditional** (the reading in J1, J2, and J3 for item 4 only).
