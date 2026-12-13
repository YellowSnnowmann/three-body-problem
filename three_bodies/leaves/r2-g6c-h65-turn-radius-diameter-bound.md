# r2-g6c-h65-turn-radius-diameter-bound

Leaf for H65 (round 2). Program: [chem.py](r2-g6c-h65-turn-radius-diameter-bound.chem.py).

**Status: proved-conditional.** Every step is shown, given two inputs that are
not proved here: equation (2) of H61 and the crossing exclusion of H64. Both
are hand proposals in note 185. Nothing here is stronger than they are.

## Joins by reading, and sources

- J1. Equation (2) of [note 185](../notes/185-b-shrinking-band.md) section 2
  is used as given. Note 185 read in full for sections 1, 2, 5, 6, 7.
- J2. The exclusion in note 185 section 1 and section 5 (H64) is used as given.
  Read, not re-proved.
- J3. The radial equation `R'' = H^2/R^3 - K/R^2 + a`, with `a = O(R^-4)`.
  This is calculus plus the vanishing dipole in the barycentre frame.
  Textbook; I did not look up a reference. The `O(R^-4)` is the quadrupole
  force at bounded binary size. Read as true, not checked by a program.
- J4. `t` is continuous along the prefix, so the intermediate value step is
  valid. By reading.
- J5. Uniform bound `R >= c/p^2` on a safe prefix (note 95 section 2, quoted
  through note 185 section 2). Quoted, not re-read here.
- J6. Every point of the prefix has 40 units of safe time in at least one
  direction (note 185 section 1 convention). A prefix of length 80 gives
  this; length 40 does not (see section 1, item 1).
- J7. Chemlean checks only the scalar steps in section 3. The link from each
  scalar step to the orbit is by reading.

No float is used. Nothing here is a numerical run.

## 1. Statement, made precise

Notation of note 185. `h* = exp(-a/p^3)`. `t` is the centered action
coordinate, `xi_ph = 1/(p^2 R_ph)`, `B_ph` the physical outer Kepler energy
`V^2/2 - K/R`.

The original statement leaves out four things. This leaf adds them.

1. Every point of the prefix, the turn included, needs 40 units of safe time
   in at least one direction. H61 (2) and H64 are stated only for such points
   (note 185 section 1). A prefix of length 40 is not enough: its midpoint
   has only 20 each way. Length 80 is enough, since each point then has
   at least 40 on one side. On a safe future this holds automatically.
   Fixed in this leaf (an earlier draft said "length 40").
2. `p < p0` and `|E + 1/2| <= eta p^2`, the hypotheses of H64.
3. `M >= M0` for a fixed `M0`. This is automatic from `M >= c/p^2` with
   `p` small.
4. `C` depends only on the constants of H61, H64 and the radial estimate. It
   does not depend on the prefix length or on the number of other returns.

**Lemma (conditional on H61 (2) and H64).** There are `p0, C > 0` such that,
for `0 < p < p0`, `|E+1/2| <= eta p^2`, on a safe prefix of length at least 80
(or a safe future) containing a physical radial maximum of radius `M` with
`1/(p^2 M) >= C h*`: every point of the prefix has `R <= C M`, and the
diameter of the configuration is at most `C M`. If the safe future is
infinite and has such a maximum, the same holds on all of it.

The statement as given is well posed once these are added. It is not false.

## 2. Proof

Write `y = 1/(p^2 M)`, `xi = xi_ph` at the turn, so `xi = y`.

**Step A. Upper bound on t everywhere.** By (2),
`D(t) = -rho B_ph/p^2 + O(p^4 xi^3)`. Since `B_ph >= -K/R`, we get
`-B_ph <= K/R`, so `D(t) <= rho K xi_ph + O(p^4 xi^3)`. With `xi` bounded
(J5) and `D(t) = t (I+I_inf)/(2 I^2 I_inf^2)`, whose factor is bounded above
and below near `I = I_inf = 1`, this gives `t <= C1 xi_ph` at every point.

**Step B. Binding energy at the turn.** At a radial maximum `R' = 0` and
`R'' <= 0`. The radial equation gives
`H^2/M^3 - K/M^2 <= O(M^-4)`, so `H^2 <= K M (1 + e)` with `|e| <= c M^-2`.
For `M >= M0` we have `e <= 1/3`. At the turn
`B_ph = H^2/(2 M^2) - K/M`. So with `Q = H^2/(2M)`, `-B_ph M = K - Q`, and
`2Q = K(1+e)`. Then `K - Q = K(1-e)/2 >= K/3`.
Chemlean: `binding_energy_at_a_radial_maximum`.
So `-B_ph >= K/(3M)` at the turn. Note that `H` here is the instantaneous
outer angular momentum `|R x V|`. The radial equation holds at each time for
it. Nothing is assumed conserved.

**Step C. t at the turn.** By (2) at the turn,
`t_turn = D = rho(-B_ph)/p^2 - err >= rho K y/3 - err`, with
`err <= c0 p^4 xi^3`. Because `xi` is bounded (J5) and `p` is small,
`c0 p^4 xi^2 <= rho K/18`, so `err <= rho K y/18`. This is the scalar
`error_term_is_small_relative_to_xi`. The turn value then satisfies
`t_turn >= c1 y` with `c1 = rho K/6` after absorbing the factor
`(I+I_inf)/(2 I^2 I_inf^2)` (bounded away from zero) into `c1`.
Chemlean: `turn_value_of_t_is_at_least_a_fixed_multiple`.

**Step D. Choice of d.** Put `d = min(d0, t_turn/5)`. Then:

- `d <= d0` and, if `d = t_turn/5`, then `5d = t_turn`.
- `d >= h*`. If `d = d0` use `h* <= d0` for small `p`. If `d = t_turn/5`, then
  `d >= c1 y/5 >= c1 C h*/5 >= h*` when `C c1 >= 5`.
  Chemlean: `d_is_at_least_the_cutoff`.
- `d >= k y` with `k = min(d0 c, c1/5)`, where `c y <= 1` is J5 (`R >= c/p^2`
  at the turn gives `M >= c/p^2`, so `y <= 1/c`). Chemlean:
  `d_is_at_least_a_multiple_of_y`, `second_case_of_d`.

So `h* <= d <= d0`, which is the range of H64.

**Step E. t stays above 2d.** Suppose some point `P` of the prefix has
`t(P) < 2d`. Take the segment from the turn to `P`. At the turn
`t >= 5d`. By continuity (J4) there is a subsegment from a point with
`t = 5d` to a point with `t = 2d`. Take the first time after the turn that
`t = 2d`, and the last time before it that `t = 5d`. This subsegment is in a
safe prefix on which every point has 40 units of safe time one way, so every point has the short binary test
in one direction. That is exactly what H64 forbids. So `t >= 2d` at every
point of the prefix, on both sides of the turn. The same argument works to
the future.

**Step F. Radius bound.** From Step A at any point, `2d <= t <= C1 xi_ph`.
With `d >= k y` this gives `C1 xi_ph >= 2 k y`
(`tail_of_the_lower_bound_gives_the_constant`). With
`u = p^2 R`, `w = p^2 M`, `xi_ph = 1/u`, `y = 1/w`, this is
`k' u <= w` for `k' = 2k/C1` (`positive_scale_step_bounds_the_radius`).
So `R <= (C1/(2k)) M` at every point of the prefix.

**Step G. Diameter.** The binary diameter is `O(1)` (note 185 section 2:
`r, |s| = O(1)`), and `M >= c/p^2 >= 1`. So the diameter is at most
`R + O(1) <= (C1/(2k) + O(1)) M`. Take `C` to be the largest of this
constant, `5/c1`, and the constants above. Done.

For an infinite safe future: every finite prefix of the future that contains
the maximum satisfies the bound with the same `C`.
The constants do not depend on the prefix. Take the union.

## 3. What was checked by program

`uv run chemlean` on the chem file: 9 theorems, no failed proof. The scalar
steps are `binding_energy_at_a_radial_maximum`,
`turn_value_of_t_is_at_least_a_fixed_multiple`,
`error_term_is_small_relative_to_xi`, `d_is_at_least_the_cutoff`,
`d_is_at_least_a_multiple_of_y`, `second_case_of_d`,
`tail_of_the_lower_bound_gives_the_constant`,
`positive_scale_step_bounds_the_radius`. The last theorem holds two named
`sorry`:

1. H61 (2) at every point having 40 units of safe time in one direction.
2. The H64 crossing exclusion.

`--sorries` lists exactly these two. They stand for general statements, not
for a few cases.

## 4. Comments on the proof in note 185

- Note 185 says "bounds the diameter of the entire safe prefix". The proof
  needs the two stated hypotheses `p < p0` and the 40 units of safe time at each point (not just length 40).
  Both are implicit there.
- "d at least c2/(p^2 M) by uniform boundedness of xi_ph" is right. It is the
  `k` of Step D. It uses `R >= c/p^2` from note 95 (J5).
- The step "by section 5 and continuity t stays above 2d" is the one that
  needs Step E. In particular `t_turn >= 5d` holds with equality or strictly,
  and the case `d = d0` (turn far from the cutoff) is not special.
- The error in (2) is `O(p^4 xi^3)` in the changed coordinates. The turn is
  a physical one. The two `xi` differ by `O(p^7 xi^4)` relative
  (note 185 section 2), which the constants absorb. Read, not re-derived.

## 5. What is left

Nothing in this leaf is open except its two inputs. The inputs are H61 (2)
(note 185 section 2, hand) and H64 (note 185 section 5, hand). If either
fails, the lemma has no proof. If the constant `M0` in Step B is not uniform
(the `O(M^-4)` term has a constant that depends on the mass ratios only), the
lemma still holds with `C` depending on the mass ratios.

H66 and H76 use this lemma only through its conclusion `R <= C M`. They do
not need anything stronger.
