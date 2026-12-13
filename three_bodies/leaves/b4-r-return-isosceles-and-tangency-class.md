# b4-r-return-isosceles-and-tangency-class

Serves node R (and M0) of [LEAF_B.md](../../LEAF_B.md), residual ids `r-return-r25` (the isosceles
strategy) and `r-return-r26` (the tangency class `T_d`). Files: this note and
[`b4-r-return-isosceles-and-tangency-class.chem.py`](b4-r-return-isosceles-and-tangency-class.chem.py)
(`uv run chemlean`: `not finished (12 theorems; resting 3 on sorry)`).

**What changed since the previous attempt.** The earlier file left two items "open": whether `T_d`
contains a rational start, and whether `U` contains a rational start. **Both are now answered: YES,
by explicit exact rational isosceles starts.** No reduction that was open is merely restated —
these are new constructions. The earlier Part 2 (`T_d ∩ M1 != ∅`) is kept and its sorry base is
unchanged.

**Status: proved-conditional, and two open items now closed modulo J5.** Parts 2a, 3, 4 are new
theorems with explicit rational witnesses and no new `sorry`; Parts 3 and 4 use the read join J5
(uniqueness of the flow). Part 2b (the non-vacuous `M1` reading) still rests on the three named
joins J1, J2, J3.

## Joins made by reading, and sources

Joins that no program checks (the `.chem.py` checks the exact algebra named in each):

* **J1 (scaling law).** `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)`, `s_lam(q, v) = (lam q,
  lam^(-1/2) v)`, and `mu(s_lam x) = lam mu(x)`. Hand: chain rule on `y(t) = lam q(lam^(-3/2) t)`
  with the force homogeneity of degree `-2` (checked), plus uniqueness of the collision-free flow.
  [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md) section 2.
* **J2 (isosceles reduction, floor, global existence).** The `m1 = m2` Routh reduction to
  `(rho, zeta)` with integrals `E, L`; the pair threshold `E* = -G^2 m^5/(4 L^2)`; the all-time
  floor `mu >= A/B`; global existence. [c1-b6](c1-b6-isosceles-coverage-limits.md) sections 1, 3.
* **J3 (recurrence at height).** A bounded case-H isosceles orbit reaches every height below its
  amplitude infinitely often (Poincare recurrence on the finite-measure energy slice). Textbook.
* **J4 (nearest pair on an excursion).** On an excursion the inner pair `{1,2}` is the unique
  nearest pair (the algebra `3 rho^2 < zeta^2 <=> (2 rho)^2 < rho^2 + zeta^2` is checked;
  routing `S1 >= 8 a` gives `R >= 8 r`). [c1-a3](c1-a3-failure-set-is-O-P-or-tangency.md) section 1.
* **J5 (uniqueness / disjoint orbits).** Two solutions from the same start coincide, so distinct
  orbits are disjoint in phase space. Textbook. Used by Part 3 (to identify the rigid rotation
  `r_i(t) = R(t) r_i(0)` as the actual solution) and by Part 4 (the disjointness step). Only
  Part 4's scalar sign fragment is machine-checked; the disjointness itself is this hand step.
* **J-def.** The readings of `HIT`, `NO`, `B_strict`, `T_d`, `mu`, `S`, `g`, `M1`, `S1`, and the
  four isosceles sets `H, A, X, U` ([c1-a3](c1-a3-failure-set-is-O-P-or-tangency.md) section 1,
  [c1-b6](c1-b6-isosceles-coverage-limits.md) section 4).

Sources, with read status (all in this worktree, read by me here):

| Source | Status |
| --- | --- |
| [c1-a4-tangency-class-has-no-open-certificate](c1-a4-tangency-class-has-no-open-certificate.md) (all) | **read** |
| [c1-a3-failure-set-is-O-P-or-tangency](c1-a3-failure-set-is-O-P-or-tangency.md) (all) | **read** |
| [c1-b6-isosceles-coverage-limits](c1-b6-isosceles-coverage-limits.md) (all) | **read** |
| [b4-r-return-boundary-families](b4-r-return-boundary-families.md) (all) | **read** |
| [b4-s1-excursions-rational-tangency-decision](b4-s1-excursions-rational-tangency-decision.md) (all) | **read** |
| `LEAF_B.md`, `CONTINUE.md`, chemlean `docs/specs/language.md` | **read** |
| Poincare recurrence, Routh reduction, uniqueness of the flow | textbook, used by name |
| Chazy, GMPS, Alekseev, Moeckel, Chenciner-Montgomery, KAM/Herman, Pila-Wilkie | **quoted, not read.** Nothing here rests on them |

No float run is used. Every number in the program is a `Fraction`; the square roots used are of
perfect rational squares (`rsqrt` refuses otherwise).

## 0. The readings, fixed

* `HIT(x): mu(x) < d`; `B_strict(x)`: global, bounded, `mu(x) > d`; **`T_d`: global, bounded,
  `mu(x) = d`** (the `c1-a4` reading, under which `int T_d = empty`, non-emptiness and the scaling
  classification are all stated). Under the stricter `c1-a3` reading (`g > d` always, the infimum
  not attained) the two readings differ only on the attained-in-minimum locus; Part 3 flags this.
* Isosceles family `(m, m, M)`: the pair at `(+- rho cos th, +- rho sin th, h)`, the third body on
  the axis at height `z3`; reduced to `(rho, zeta)`, `zeta = z3 - h`, with integrals `E, L` (J2).
  `H` (`E < E*(L)`), `A` (certified-circle swept regions), `X` (escape test), `U = N' \ (H∪A∪X)`.
* `E*(-)`: the pair threshold. `A/B = L^2/(G m^2 (2m + 8M))` is the all-time gap floor.

## 1. Part 1: the coverage synthesis (kept, checked)

For `E*(L) < E < 0`, `H` is empty on `N'`; `A` and `X` are open ([c1-b6] section 4); so
`U = N' \ (A ∪ X)` is **closed** and non-empty (its `∂X ∩ N'` is non-empty). The failure set of the
floor-augmented margin `UM` is `O ∪ P ∪ T_d` ([c1-a3] Theorem 1); `int T_d = empty` ([c1-a4]
Corollary 2, the scaling transverality). The task text's "open" is **not** correct: `U` is closed
([c1-b6] already records the correction). Nothing here is new.

## 2. Part 2: `T_d ∩ M1`

**2a (unconditional, new).** For the *vacuous* reading of `M1` (no excursion above `S1`: `Smax <=
S1`), `T_d ∩ M1 != empty` follows from Part 3 alone with no join: the rational relative equilibrium
below has `mu = d` and `Smax = 2d`, so for any `S1 >= 2d` (which is also `> mu = d`) there is no
excursion and `M1` is satisfied vacuously. The orbit is global and bounded (checked). This needs
neither J2 nor J3.

**2b (non-vacuous reading, conditional on J1, J2, J3).** The earlier construction is kept. A
case-H start `x0 = (rho*, 0, Z0, 0)` (`Z0 > S1` large, `E -> E*`) is global, bounded, has the floor
`mu(x0) = d0 > 0` (J2) and, by recurrence (J3), infinitely many excursions reaching `S1`, on each of
which the inner pair is nearest (J4), so `x0 in M1`. Scaling by `lam = d/d0` gives `mu = d` and
preserves globalness, boundedness and the nearest pair (J1), so `s_lam x0 in T_d ∩ M1`. This proves
`T_d ∩ M1 != empty` for the non-vacuous reading, conditional on J1 to J4. (The previous file's
explanation — that the boundary-families Lemma 3 exclusion does not survive the scaling, since the
floor `lam A/B` and the least gap `lam mu` scale together — is correct and kept.)

`T_d ∩ M1 != empty` therefore holds under **both** readings; the point of Part 3 is that a rational
witness is available outright, so 2a does not need any of Part 2b's machinery.

## 3. Part 3: `T_d` contains a rational start — PROVED (new)

Two prior leaves called this open ([c1-a4] section 5: "not decided"; [b4-r-return-boundary-families]
section 3: "whether `T_d` contains a rational start is not decided here"). It is decided **yes**.

**The collinear isosceles relative equilibrium.** Take `G = m = 1`, third mass `M = 3/4`, pair at
`(+-1, 0, 0)`, third body at the origin `(0, 0, 0)`, velocities `(0, +-1, 0)` and `(0, 0, 0)`. All
data are **exact rationals; no square root appears** (this is why it beats the equilateral Lagrange
example of [c1-a4], whose positions need `sqrt 3`).

*Proof.* At `t = 0` the acceleration of body 1 is `G M (r3 - r1)/|r3 - r1|^3 + G m (r2 - r1) /|r2 -
r1|^3 = (3/4)(-1, 0, 0)/1 + 1(-2, 0, 0)/8 = (-1, 0, 0) = -r1`; of body 2, by symmetry, `+r2`; of
body 3, `(1, 0, 0) + (-1, 0, 0) = 0`, so it stays at the origin. The program checks exactly this
`t = 0` acceleration identity (`a_i = -r_i`, body 3 at rest:
`the_collinear_relative_equilibrium_is_a_solution`); it does not itself check the global solution.
Since `a_i = -r_i` is a rigid rotation of angular speed `omega = 1`, rotational symmetry gives
`a_i(t) = -r_i(t)` along the rigid motion, so `r_i(t) = R(t) r_i(0)` with `R` the rotation by `t`
satisfies the equations for all `t`; uniqueness of the flow (J5) makes it the exact global
periodic solution of period `2 pi`. Gaps are constant: pair `{1,2} = 2`, third gaps `{1,3} = {2,3} = 1`; least gap `1`, so
`mu = 1`: the program checks the three gaps at the start
(`the_relative_equilibrium_has_mu_equal_to_one`); a rigid rotation preserves all distances, so
they are constant in time. The orbit is global, bounded,
`mu = 1 =: d`: so it lies in `T_1`, and the start is rational. QED

**Every rational `d`.** Re-choosing the third mass `M = d^3 s^2 - 1/4` for rational `d, s > 0`
with `M > 0` (attainable for every rational `d > 0` by taking `s` large) gives a relative
equilibrium with the pair at radius `d` and angular speed
`s`, hence `mu = d`; its reduced energy is `E = -d^2 s^2 < 0` and `E < E* = -1/(16 d^4 s^2)`
exactly when `M > 0`. Here the program is no longer a sample: the theorem
`rechoosing_the_third_mass_gives_mu_d_for_every_rational_d` takes `d > 0` and `s > 0` as
unknowns and proves symbolically, on both case paths `M > 0` and `M <= 0`, the pair force balance
`1/(4 d^2) + M/d^2 = d s^2 = omega^2 rho`, the identity `E = -d^2 s^2`, `E < 0`, and the
equivalence `E < E* <=> M > 0` (`--evidence` lists both paths, `M > 0` and `M <= 0`, under the
theorem's "rests on nothing but its own numbers"). So for **every rational `d > 0`, `T_d ∩ X_Q != empty`**, with an explicit rational
start. (That the rigid rotation is the actual solution of the ODE still uses uniqueness, J5.) QED

**The `mu = d` reading is used.** The witnesses have `g = d` constantly (the infimum is attained at
every time), so under `c1-a3`'s strict reading (`g > d` always, non-attained infimum) they are
excluded. That strict version remains **open**: it needs a bounded orbit whose least gap approaches
`d` without ever reaching it (a rational start on the stable manifold of a grazing orbit). What the
construction does show is that the earlier "open" verdict was a property of the *reading*, not of
`T_d`: under `c1-a4`'s `mu = d` reading (the one in which `int T_d = empty` and the Lagrange
examples are stated; `c1-a3` uses the strict reading), `T_d` is non-empty, rational, and still has
empty interior.

## 4. Part 4: `U` contains a rational start — PROVED (new)

[b4-r-return-boundary-families] section 8c: "No rational point of `U` is exhibited." One is.

**The reason it is subtle, and why it is still true.** `U = N' \ (H ∪ A ∪ X)`. `A` is a union of
**full orbits** (each is the flow-swept region of a certified section disc, `c1-b6` section 4). Two
distinct orbits are disjoint (J5). The witness below has `zeta'(t) = 0` for all `t`, while every
orbit through a point of the section `{zeta = 0, zeta' > 0}` has `zeta' != 0` there; so the witness
orbit is in **no** swept region: `witness ∉ A`. **What the program checks, and what it does not.**
The theorem is now named `the_plane_orbit_has_zero_zeta_derivative_against_the_positive_section`,
and its docstring says so: it checks only the scalar sign fragment (the plane orbit has
`zeta' = 0`, the section needs `zeta' > 0`). It does **not** check that the witness lies in no
swept region, and reading it as a proof of `witness ∉ A` would be wrong; that step is the hand
argument of J5 (disjointness of distinct orbits, with `A` a union of full orbits). This is the
step the earlier leaves left implicit and got stuck on ("a certified disc might enclose it").

**Witness.** `G = m = 1`, `M = 3/4`, `L = 1`, `rho = 8`, `rho' = 1/10`, `zeta = zeta' = 0` (the
invariant plane `{zeta = 0}`: the vertical equation is `zeta'' = -kappa zeta/g^3`, zero at
`zeta = 0`). Rational data. Its reduced energy is `E = m rho'^2 + L^2/(4m rho^2) - G m^2/(2rho) -
2 G m M/rho = 1/100 - 63/256`, with `E*(L) = -1/4` and `V(8, 0) = -63/256 < E`; so `E*(L) < E < 0`
(checked: `a_rational_plane_orbit_has_energy_between_e_star_and_zero`). Then:

* `E > E*(L)`: the start is **not** in `H`.
* the effective potential `V(rho, 0) = L^2/(4rho^2) - 2/rho` has a minimum `-4` at `rho = 1/4` and
  tends to `0^-`, so `E in (-4, 0)` gives a **bounded** oscillation in `rho`; with `zeta ≡ 0` the
  orbit never escapes, so it is **not** in `X` (the escape test needs `zeta' > 0` then `e > 0`).
* `witness ∉ A` (above).

So `witness in U`, and it is rational: **`U ∩ X_Q != empty`** for `E*(L) < E < 0`. The lemma's own
claim ("not shown whether `U` ... contains a rational start") is thus **resolved: it does**. What
stays open is only whether `int U != empty` (i.e. whether `A ∪ X` is not dense in `N'`), which is
Part 1 and unchanged.

## 5. Part 5: the program, its sorries, and the checks

```
uv run chemlean three_bodies/leaves/b4-r-return-isosceles-and-tangency-class.chem.py
  -> isosceles and tangency class: rational starts explicitly in T_d and in U (three named sorries)
     ... : not finished (12 theorems; resting 3 on sorry)
uv run chemlean --sorries ...
  -> lists exactly three: the_flow_scales_with_the_start (J1),
     the_isosceles_reduction_and_case_H_floor (J2),
     a_bounded_case_H_orbit_reaches_arbitrary_height_infinitely_often (J3)
```

The nine checked theorems rest on no `sorry`: the collinear relative-equilibrium force balance
(`a_i = -r_i`, body 3 at rest); its gaps `{2,1,1}` and `mu = 1`; its energy `E = -1 < 0 < ... `,
`E < E* = -1/16`; the re-chosen-mass family `M = d^3 s^2 - 1/4`, `E = -d^2 s^2`, case H `<=> M > 0`,
now proved symbolically for all `d, s > 0` on both case paths (force balance included), not
sampled; the plane-orbit energy `1/100 - 63/256 in (E*, 0)` with `V < E`; the plane-orbit sign
fragment, named `the_plane_orbit_has_zero_zeta_derivative_against_the_positive_section` to say it
is only `zeta' = 0` against the section's `zeta' > 0` (the disjointness from `A` is the hand join
J5, not this theorem); the square-scale rationality `lam = a^2`; the scaling landing `lam d0 = d`;
the one-dimensional force homogeneity of degree `-2`. No float is used.

`ruff check`: All checks passed. `ruff format --check`: already formatted.
`uv run chemlean --sorries three_bodies/general_theorem.chem.py`: not run (no file there changed;
the full checks belong to the final judge).

## 6. What moved, and strict closure

* **Moved (Parts 3, 4).** `T_d ∩ X_Q != empty` for every rational `d`, and `U ∩ X_Q != empty` for
  `E*(L) < E < 0`, both by **explicit exact rational starts** and neither resting on a `sorry`.
  Each still uses the join J5 (uniqueness of the flow): Part 3 to identify the rigid rotation as
  the solution, Part 4 for the disjointness from `A`. These correct two prior leaves that called
  the questions open, and they show the "open" verdict was about the readings (attained vs
  non-attained infimum; the enclosure question for `A`), not about emptiness.
* **Kept (Part 2b).** The non-vacuous `T_d ∩ M1 != empty` on J1 to J4; Part 2a gives the vacuous
  reading from Part 3 with no join.
* **Open.** `int U != empty` (equivalently `A ∪ X` dense or not, Part 1); the strict-reading `T_d`
  rational start (non-attained infimum, Part 3); every entry of 2b's non-vacuous form beyond J1-J3.

**Strict closure.** `strict_closed` is **false**: the three `sorry`s J1 to J3 remain for Part 2b,
and `int U` and the strict-reading rational start remain open. Parts 3 and 4 are new lemmas with no
`sorry` and explicit witnesses, but each uses the textbook uniqueness of the flow (J5, the same
fact as J1's uniqueness step), so neither is join-free. Part 3's algebra is now machine-checked
symbolically for every `d, s > 0`, not sampled; Part 4's non-membership in `A` is **not**
machine-checked (only its scalar `zeta'` sign fragment is). The leaf as a whole is
`proved-conditional`, and it cannot close until J5 (and J1 to J3 for Part 2b) is read or proved.
No node closes: R and M0 stay open.
