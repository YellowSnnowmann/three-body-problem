# h6-shared-join-15-h-xi-max-bound: the pocket bound R >= c p^-2 and xi_max = O(1)

Shared join **h-xi-max-bound** (a geometric lower bound, not a chemlean rule). It closes, once, the
statement that the consumer [h4-k4-cnew-traverse-end-energy-tests] reads from note 185 section 2:

> on the pocket, `R >= const p^-2` and `r = O(1)`, hence `xi = 1/(p^2 R) <= X = O(1)`, with `X`
> independent of the window width `d`.

The consumer uses this only as a hypothesis: `d_uniformity_holds_when_xi_max_is_bounded` takes
`xi_max <= X` and shows that the two small-`p` conditions of the pullback are then free of `d`.

**Status: proved-conditional; not strictly closed.** The implication from the pocket hypotheses to
the bound is proved in full below. Every step is shown. There is no `sorry`, no open reduction and no
missing case. The hypotheses are the consumer's own setting (the safe prefix of note 184's
counterexample, in the exterior chart of note 185 section 2); they are stated exactly, not imported
as an unproved assertion. The conditional is the pocket itself. Strict closure is barred by the
tree's own analysis-base rule of [H-CLOSURE](H-CLOSURE.md): the proof uses the convexity of
`x -> 1/|x|`, a second-order Taylor remainder, the textbook Kepler relations, and elementary
limits and inequalities, none of which chemlean checks. The independent second-agent check is also
absent. No chemlean rule is missing and no PR to chemlean is proposed.

**This file does not claim note 185 section 2's blanket form.** For an arbitrary safe prefix, with
no band on `B`, the bound is derived in note 185 section 2 from note 89 (3), the low-spin hit
theorem; that is an unprogrammed read join (H-CLOSURE section 4 lists "note 89 (3)"). The consumer
does not need the blanket form: it needs the bound on the banded pocket, where `B < 0` and
`-B/p^2` is bounded above. On that pocket the argument below avoids note 89 completely. The reason
is that the band replaces the lower bound on the inner semimajor axis that note 89 would supply; an
upper bound on the semimajor axis, which energy alone gives, is all that is needed to bound the
inner spin above.

## The shared statement

Work in the units of note 95 (floor one, inner gravitational parameter one), with the notation of
notes 183, 184 and 185:

    q, u       inner relative position and velocity of pair 12,
    Y, V       third body relative to the pair centre,
    r = |q|,   R = |Y|,   N = Y/R,
    s = q x u,  h = Y x V,  H = |h|,
    eps = |u|^2/2 - 1/r,   B = |V|^2/2 - K/R,
    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ],
    L = s + rho h,   E = eps + rho B - Psi,   p = rho sqrt(K)/|L|,
    A = V x h/K - N,   e = |u x s - q/r|.

Here `K = 1 + gamma > 0`, `rho > 0`, `alpha, beta > 0` with `alpha + beta = 1`, and
`lambda > 0` are fixed mass data.

**Pocket hypotheses.** At a point of the safe prefix, for fixed positive constants
`p_0, eta, b_1` with `b_1 < K/2`:

* **(P1)** `0 < p < p_0` and `|E + 1/2| <= eta p^2`.
* **(P2)** `0 < -B/p^2 <= b_1`.
* **(P3)** all three pairwise distances are at least `1`, and pair 12 is the closest pair:
  `|Y + beta q| >= r`, `|Y - alpha q| >= r`, and `r >= 1`.

**Conclusion.** There are fixed constants `c > 0` and `C < infinity`, depending only on the mass
data, `b_1`, `eta` and the floor `1`, such that

    R >= c p^-2,        r <= C,        xi := 1/(p^2 R) <= X := 1/c.

In particular `X` contains no `d`. The proof gives `X = 8` as one convenient fixed value after
shrinking `p_0`; only the existence of a `d`-free `X` matters.

The hypotheses are pointwise. Applied at every point of the pocket, they give a uniform bound; no
continuity or persistence assertion is made here.

## Consumer, and the instance checked

Only one consumer is listed in the task.

* **h4-k4-cnew-traverse-end-energy-tests** (h4-k4-cnew-traverse-end-energy-tests.md), section 5
  ("`d`-uniformity follows from `xi_max` bounded") and its companion program
  (h4-k4-cnew-traverse-end-energy-tests.chem.py, `d_uniformity_holds_when_xi_max_is_bounded`). Its
  instance is the traverse of note 184, in the exterior chart. The pocket hypotheses are the
  consumer's own setting, checked as follows:
  1. **(P1).** The counterexample has `E + 1/2 = o(p^2)` (consumer sources, note 184 section 1), so
     `|E + 1/2| <= eta p^2` for every fixed `eta > 0` once `p` is small.
  2. **(P2).** The band is note 183's fixed band `0 < b_0 <= -B/p^2 <= b_1 < K/2`, quoted in the
     consumer's sources. On the traverse `-B/p^2` is positive and at most `6d` (note 184 section 1),
     and at the far point `B >= -K/R` gives `-B/p^2 <= K xi_ph <= d_0/rho`; both are below
     `b_1` once `d_0 <= rho b_1`. The lower end `b_0` is not needed by the proof.
  3. **(P3).** The safe prefix has all gaps at least `1` ("floor one"), and pair 12 is closest
     (note 184 section 1; note 185 section 2 uses the same pocket).
  The consumer's `xi_max` is a bound over the image orbit in this pocket, so `xi_max <= 8` is an
  admissible instance of `xm <= X`. The consumer's theorem and conclusion are unchanged: it only
  needs some fixed `X`, and `8` is one.

No consumer statement is weakened, and no consumer is dropped.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md): sections 1 to 7, **read in full** this pass,
  including section 2's pocket `R >= const p^-2`, `r = O(1)`, `H = sqrt(K)/p + O(1)`, and its
  derivation from note 95 section 2 and note 89 (3). This file proves the pocket bound without
  note 89; the general derivation is not re-used.
* [Note 95](../notes/95-b-forced-pair.md): sections 1 and 2, **read**. The units, the definitions
  of `eps`, `B`, `Psi`, `L`, `E`, the exact identities `1/R = K(1 + A.N)/|h|^2` and
  `B = K^2(|A|^2 - 1)/(2|h|^2)`, and the weak-floor estimates "velocities bounded by energy, the
  closest gap bounded" that give `R >= const/p`.
* [Note 183](../notes/183-b-polar-torque.md): sections 1 and 2, **read**. The notation, the
  pocket band `0 < b_0 <= -B/p^2 <= b_1 < K/2`, and the chart statement
  `H = sqrt(K)/p + O(1)`, `I = 1 + O(p^2)`.
* [Note 184](../notes/184-b-polar-band.md): section 1, **read**. The counterexample setting:
  `pair 12 closest`, `all gaps >= 1`, `E + 1/2 = o(p^2)`, and the traverse of `-rho B/p^2`.
* [Note 89](../notes/89-b-binary-clock.md): sections 1 to 5, **read** for the exact sense in which
  its test (3) is a low-spin hit theorem. **It is not a premise of this file.** No assertion of
  note 89 is used below; see "Joins made by reading".
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md): sections 1 to 8,
  **read in full**, and its companion program's header and
  `d_uniformity_holds_when_xi_max_is_bounded`, **read**. The consumer's statement and its use of a
  bounded `xi_max`.
* [H-CLOSURE](H-CLOSURE.md): sections 1, 2, 5 and 6, **read**, for the strict-closure rule and the
  analysis-base bar.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (the editable checkout):
  **read**, before writing the companion program.

No outside paper or textbook is quoted. The standard analysis of section A is recalled and stated,
not looked up.

## Joins made by reading (none new)

No assertion of another leaf or note is a premise of the proof. In particular:

* **Note 89 (3) is not used.** The note's lower bound `a_inner (1 - |b|) >= 1 - O(R^-3)` would give
  a lower bound on the inner semimajor axis. On the pocket the band `B < 0` already gives
  `|A| < 1`, and the bound on `|s|` is an **upper** bound that follows from the energy cap on the
  inner semimajor axis. That is why the pocket version does not need the low-spin hit theorem.
* The exact identities of section B are algebra; they are expanded there and checked on a planar
  model by the companion program.
* The Kepler relations used in section D are the standard exact facts of the two-body problem with
  inner gravitational parameter one: `a = -1/(2 eps)` for `eps < 0`, and `|s|^2 = a(1 - e^2)`.
  They are stated in section A and are part of the analysis base, not a join to another leaf.
* The pocket hypotheses (P1)-(P3) are the consumer's setting, stated exactly. This file does not
  assert that an arbitrary safe prefix satisfies them. Its claim is the implication from them.

## A. Standard analysis base (stated, not read)

**A1 (convexity of the reciprocal distance).** On `R^3 \ {0}` the map `x -> 1/|x|` is convex.
Proof: it is the composition of the convex norm with the convex decreasing map `t -> 1/t` on
`(0, infinity)`; equivalently its Hessian `(3 xx^T - |x|^2 I)/|x|^5` is positive semidefinite.
Hence for `Y = alpha(Y + beta q) + beta(Y - alpha q)` with `alpha + beta = 1`,
`alpha/|Y + beta q| + beta/|Y - alpha q| >= 1/|Y| = 1/R`, so `Psi >= 0`.

**A2 (second-order Taylor remainder for the tide).** Put
`F(t) = alpha/|Y + beta t q| + beta/|Y - alpha t q|` for `t` between `0` and `1`. Then
`F(0) = 1/R`. If `R >= 2 r`, every `|Y + t v|` in the two denominators is at least `R/2`, and
differentiating twice gives `|F''(t)| <= C_T r^2/R^3` with `C_T` a fixed multiple of
`alpha beta lambda` (the first derivative is `O(r/R^2)` and its weighted linear part cancels
because `alpha(-beta) + beta(alpha) = 0`; the second is `O(r^2/R^3)`). Taylor's formula with
remainder gives

    |Psi| = lambda |F(1) - F(0)| <= lambda sup_{0<=t<=1} |F''(t)| / 2 <= C_Psi r^2/R^3.

The constants `C_T`, `C_Psi` depend only on the fixed mass data.

**A3 (Kepler relations of the inner pair).** For `eps = |u|^2/2 - 1/r < 0`, the inner orbit is the
Kepler ellipse with semimajor axis `a = -1/(2 eps)` and eccentricity vector `e = u x s - q/r`; its
specific angular momentum obeys `|s|^2 = a(1 - |e|^2)`. In particular `0 <= |e| <= 1` and
`|s|^2 <= a`. These are the exact two-body identities in the units of note 95.

**A4 (elementary inequalities and limits).** We use the reverse triangle inequality,
`0 <= |V|^2`, the monotonicity of `p -> p^-2`, and the standard `O(.)` bookkeeping: for fixed
constants, `O(p^2) + O(p^3) = O(p^2)`, and a fixed constant times `p^-1` dominates a constant for
small `p`. No limit is taken along a sequence of states; every inequality is pointwise with an
explicit smallness threshold `p_0`.

## B. The two exact outer identities

Let `h = Y x V`, `N = Y/R`, `A = V x h/K - N`, `B = |V|^2/2 - K/R`. Since `V` is perpendicular to
`h`, `|V x h|^2 = |V|^2 |h|^2`. Also `(V x h) . Y = h . (Y x V) = |h|^2`, so
`(V x h) . N = |h|^2/R`. Therefore

    A . N = (V x h) . N / K - 1 = |h|^2/(K R) - 1,
    K (1 + A . N) / |h|^2 = 1/R.                                             (1)

and

    |A|^2 = |V x h|^2/K^2 - 2 (V x h) . N / K + 1
          = |V|^2 |h|^2/K^2 - 2 |h|^2/(K R) + 1
          = 1 + (2 |h|^2/K^2) (|V|^2/2 - K/R)
          = 1 + 2 B |h|^2/K^2.                                                (2)

Both are exact algebra. Identity (2) with `B < 0` and `|h| > 0` gives `|A|^2 < 1`, so in particular

    1 + A . N <= 1 + |A| < 2.                                                 (3)

(`1 + A . N > 0` because it equals `|h|^2/(KR) > 0` by (1).) The companion program checks (1), (2)
and (3) in the planar scalar model.

## C. The tide, the speeds, and a first radius bound

**C.1 (tide sign and crude size).** By A1, `Psi >= 0`. By (P3), `|Y + beta q| >= r` and
`|Y - alpha q| >= r`, so

    0 <= Psi <= lambda (alpha + beta)/r = lambda/r <= lambda.                  (4)

**C.2 (a fixed upper bound on the inner radius).** Let
`T = |u|^2/2 + rho |V|^2/2`. By the definitions,
`T = E + 1/r + rho K/R + Psi`. From (P3), `r >= 1`, and
`Y = (Y + beta q) - beta q` gives `R = |Y| >= |Y + beta q| - beta r >= alpha r >= alpha`.
Hence `1/r <= 1`, `rho K/R <= rho K/alpha`, and by (4) `Psi <= lambda`, so

    T <= E + 1 + rho K/alpha + lambda =: T_max.

After shrinking `p_0` we have `E <= 0`, so `T_max` is a fixed finite constant. Therefore

    |u|^2 <= 2 T_max =: C_u^2,      rho |V|^2 <= 2 T_max =: rho C_V^2.       (5)

**C.3 (the inner radius is bounded).** Shrink `p_0` so that `E <= -3/8`. Suppose
`r > max(8, 8 lambda)`. Then `1/r < 1/8` and, by (4), `Psi <= lambda/r < 1/8`. Since `T >= 0`,

    1/r + rho K/R + Psi = T - E >= -E >= 3/8,

so `rho K/R >= 3/8 - 1/8 - 1/8 = 1/8`, hence `R <= 8 rho K`. But `R >= alpha r`, so
`r <= 8 rho K/alpha`. Therefore

    r <= C_r := max(8, 8 lambda, 8 rho K/alpha).                              (6)

**C.4 (the inner spin is bounded).** Since `s = q x u`, `|s| <= r |u| <= C_r C_u =: C_s`.       (7)

**C.5 (a first radius bound, `R >= const/p`).** By (P1) applied to `|L|`,
`|L| = rho sqrt(K)/p`. Also `L = s + rho h`, so `|L| <= |s| + rho |h| <= C_s + rho R |V|`.
Using (5),

    R >= (rho sqrt(K)/p - C_s)/(rho C_V).

Shrinking `p_0` so that `C_s <= rho sqrt(K)/(2p)` gives `R >= sqrt(K)/(2 C_V) / p`. This is the
starting point `R >= const/p` of note 185 section 2. It also makes `R >= 2r` for small `p`,
because `r <= C_r`.

**C.6 (the tide is small).** With `R >= 2r`, A2 applies:

    |Psi| <= C_Psi r^2/R^3 <= C_Psi C_r^2 c^{-3} p^3,                          (8)

where `c := sqrt(K)/(2 C_V)`. So `Psi = O(p^3)`.

## D. The inner semimajor axis and the spin, sharply

By the definitions and (8),

    eps = E - rho B + Psi = (-1/2 + O(p^2)) + rho(-B) + O(p^3).

By (P2), `0 < -B <= b_1 p^2`, so `rho(-B) = O(p^2)`. Hence

    eps = -1/2 + O(p^2).                                                       (9)

Shrinking `p_0` once more, `eps <= -1/4 < 0`, so the inner orbit is elliptic and A3 applies:
`a = -1/(2 eps) <= 2`. Then A3 gives

    |s|^2 = a(1 - |e|^2) <= a <= 2,      so |s| <= sqrt(2).                    (10)

This sharpens (7) for the final step.

## E. The radius floor `p^-2` and the cap on xi

By `L = s + rho h` and (10),

    |L| <= |s| + rho H  =>  H >= (rho sqrt(K)/p - sqrt(2))/rho = sqrt(K)/p - sqrt(2)/rho.

Shrinking `p_0` so that `sqrt(K)/p >= 2 sqrt(2)/rho` gives

    H >= sqrt(K)/(2p),      H^2 >= K/(4p^2).                                   (11)

By (2) and `B < 0`, `|A| < 1`. By (1),

    R = H^2/(K (1 + A . N)) >= H^2/(2 K) >= (K/(4p^2))/(2K) = 1/(8 p^2).       (12)

Therefore `R >= c p^-2` with `c = 1/8`, and

    xi = 1/(p^2 R) <= 8 =: X.                                                  (13)

Together with (6), `r <= C_r = O(1)`. All of `C_r`, `c = 1/8` and `X = 8` are fixed by the mass
data, `b_1`, `eta` and the floor; none contains `d`. This proves the shared statement.

## F. What is proved, and the exact residual

* **Proved, every step shown modulo A1-A4:** (i) the exact identities (1), (2); (ii) the sign and
  size of the tide; (iii) the bound `r <= C_r`; (iv) the first radius bound `R >= const/p`; (v)
  `eps = -1/2 + O(p^2)`, `|s| <= sqrt(2)`; (vi) `H >= sqrt(K)/(2p)` and the radius floor
  `R >= p^-2/8`; (vii) `xi <= 8`. No case is dropped: `p` is an arbitrary point of the pocket, `r`
  may be anywhere in `[1, C_r]`, and `-B/p^2` may be anywhere in `(0, b_1]`.
* **No `sorry`.** The companion program lists none.
* **No new join made by reading.** Note 89 (3) is not used; the pocket hypotheses are stated and
  are the consumer's own setting.
* **No open reduction.** Nothing is reduced to another open obligation.
* **The exact residual to `strict_closed`:** the analysis base A1-A4. Convexity, the Taylor
  remainder A2, the Kepler relations A3 and the elementary limits A4 are analytic and algebraic
  facts chemlean cannot check. This is the same bar [H-CLOSURE](H-CLOSURE.md) applies to the other
  shared-join files and to the consumer's own hand proof. The absence of an independent second-agent
  check is a second, tree-wide reason. No chemlean rule is needed.
* **What is not claimed:** note 185 section 2's blanket statement for a safe prefix with no band on
  `B`. That statement uses note 89 (3) and is not reproved here. The consumer does not use it.

## G. The companion program, and the checks run

The program [h6-shared-join-15-h-xi-max-bound.chem.py](h6-shared-join-15-h-xi-max-bound.chem.py)
checks only finite exact algebra:

* the conic identity (2) and the radial identity (1) in a planar symbolic model, and `B < 0` with
  (2) gives `|A|^2 < 1`;
* the cancellation of the linear tide term and the value `alpha beta` of the quadrupole coefficient,
  and the angular factor bound `|3c^2 - 1| <= 4`;
* `|s| <= r |u| <= C_r C_u`; `|s|^2 = a(1 - |e|^2) <= a` with `a <= 2`;
* `L = s + rho h` gives the first radius bound; the upper band caps `-rho B`;
* `H >= sqrt(K)/(2p)` from `H >= sqrt(K)/p - C` and `sqrt(K)/p >= 2C`;
* `R >= H^2/(2K)` and `H^2 >= K/(4p^2)` give `R >= 1/(8p^2)` and `xi <= 8`.

It checks no convexity statement, no Taylor remainder, no Kepler relation and no limit; those are
the hand proof above. It uses no float, and it names no `sorry`.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py

Results:

    three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py: ok (14 theorems; resting 14 on assumptions)
    three_bodies/leaves/h6-shared-join-15-h-xi-max-bound.chem.py: ok (14 theorems; resting 14 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists no
`sorry`. The 14 theorems "rest on assumptions" because each states its hypotheses (the givens of the
scalar claim), not because of an unproven step. `ruff check` and `ruff format --check` both pass on
the program. No other file was edited; no commit is made; `general_theorem.chem.py` imports no file
here, so its `--sorries` check is unaffected.
