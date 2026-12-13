# b6-focus-p-p3-a1: an independent attempt on child P3

Status: **stuck**, with a precise blocker. The exact child is not provable as a no-sorry theorem.
One part of it is a genuine existence obstruction, not a missing lemma: the limiting-periapse
equality face is a comparison of a computable real with a fixed value, decidable by a robust method
exactly when a computable separation exists, and no uniform separation exists. The other part is a
list of analytic inputs that no exact-algebra proof can supply. This file proves, self-contained and
with no `sorry`, the exact algebra and the exhaustive case split of the reduction, and states the
two blockers precisely. It does not weaken the child, does not widen a bound, and does not add an
axiom.

Program: [b6-focus-p-p3-a1.chem.py](b6-focus-p-p3-a1.chem.py). It has 13 theorems, 0 on `sorry`,
13 on assumptions (the `given` hypotheses of the scalar lemmas).

The child, as assigned: *Given the zero-speed departure (H1 to H5), prove the floor on the whole
tail including equality at the limiting periapse.* The residuals named with it are: close the limit
binary, strict tail clearance, effective limiting-spin estimates, certified prefix, degenerate
coefficients / drift, circular forced eccentricity, and computable separation on the equality face.

## Joins made by reading (no program checks these)

- **J-1.** *Limit binary.* Under H1 to H5 the inner elements `eps, s, A` converge with the
  `R^(-3/2)` rate and `R' -> 0`; the inner pair is bound for all `t >= t0` with `r <= 2 a_max`.
  This is the hand proof of `p3-limit-binary-exists` Steps 1 to 5. Its Step 2 is a genuine
  bootstrap (`r <= R/4` is open and closed), so it does not assume the pair is bound. It is a hand
  proof, not machine-checked. Taken as the input here, not re-proved.
- **J-2.** *The floor is the limit periapse.* At a strict minimum of `r` one has `r(t_k) = rho(t_k)`
  (the smaller root of the radial quadratic), and at every time `r(t) >= rho(t)` (the osculating
  periapse is below the true radius). With `rho(t) -> rho_inf` this gives `liminf r = rho_inf`.
  Hand, from J-1; the periapse identity is `p3-limit-periapse-equality` Lemma 1.
- **J-3.** *The leading drift.* The averaged periapse drift has leading coefficient
  `G = C e_inf sqrt(1-e_inf^2) n_x n_y`, `C = (15/2) m3 a_inf^(5/2) m^(-1/2) > 0`, with `n_x, n_y`
  the components of the limit outer direction `N_inf` in the apse frame
  (`p3-limit-periapse-equality` section 5). Used here only as the model `C n_x n_y`, `C > 0`.
- **J-4.** *The next orders.* If `G = 0` the next averaged coefficient is `D` (order `R^-2`, from
  the change of `N`), then the octupole (order `R^(-5/2)`). These are stated, not derived for an
  escape, and not checked (`p3-limit-periapse-equality` section 9).
- **J-5.** *Theorem S.* For a computable real `f` on a decidable domain, the zero set `{f = 0}` is
  decidable by a robust method iff a computable separation `phi > 0` with `f != 0 => |f| >= phi`
  exists (`b4-a-admission-p2-separation-certificate`, Theorem S). Quoted from a file read in full;
  its arithmetic is checked there.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `b4-a-admission-p3-limit-clearance-total.md`, `b4-a-admission-p2-separation-certificate.md`, `b4-x-integration-p-node.md`, `b4-x-integration-fix-poq-assembly.md` | **read in full** |
| `b4-a-admission-p3-limit-clearance-total.chem.py` | **read in full** |
| `p3-limit-binary-exists.md` | **read** sections 1 to 7 (hypotheses, theorem, proof, what is not shown) |
| `p3-limit-periapse-equality.md` | **read** the outline, sections 8 and 9; sections 1 to 7 only outlined |
| `p3-strict-limit-clearance.md`, `p1-certified-prefix.md` | **read** the header and hypotheses only |
| `LEAF_B.md` | **read** the P subtree and the P3 row |
| notes 15, 16, 101, 108, 141 | **not read**; used only as the parent files quote them |
| any paper (Chazy, McGehee, BFM, GMPS) | **not read (quoted)**; nothing here rests on one |

No float is used as proof. Every check below is exact rational or symbolic.

## 1. The setting, and the exact reduction

Bodies 1, 2 form the inner pair, body 3 escapes. `m = m1+m2`, `M_in = m1m2/m`, `K = m+m3`,
`M_out = m m3/K`. Inner relative variables: `q = x2 - x1`, `u = q'`, `r = |q|`, spin `s = q x u`,
`eps = |u|^2/2 - m/r`, `a = m/(2|eps|)`, `e = |A|`, `rho = a(1-e)`. Outer: `Y = x3 - (m1 x1 +
m2 x2)/m`, `R = |Y|`, `N = Y/R`. The hypotheses are H1 to H5 of `p3-limit-binary-exists`: `E < 0`;
`R >= S0`, `R -> infinity`, `R' -> 0`; `r(t_c) <= R(t_c)/4`; `|s(t_c)| >= sigma > 0`; a classical
solution.

The program checks, with no `sorry`:

- **T1 (limit periapse).** `|s_inf|^2 = m a_inf(1-e_inf^2)` and `rho_inf = |s_inf|^2/(m(1+e_inf))`
  give `rho_inf = a_inf(1-e_inf)`.
  (`the_limiting_periapse_is_the_semi_major_axis_times_one_minus_eccentricity`)
- **T2 (enclosure).** `rho_inf = a(1-e)` with `a > 0` is monotone in `e`, and the two enclosure
  endpoints `w_lo^2/(m(1+e_hi))`, `w_hi^2/(m(1+e_lo))` are exactly `a(1-e_hi)`, `a(1-e_lo)`.
  (`the_limit_periapse_increases_with_the_limit_spin`,
  `the_enclosure_endpoints_are_the_eccentricity_extremes`)
- **T3 (equality face).** `rho_inf = d`, `d < a_inf`, give `e_inf = 1 - d/a_inf` and
  `|s_inf|^2 = m d(2 - d/a_inf)`. With `a_inf = m1m2/(2|E|)` this is `2 m d - 2 m d^2 |E|/(m1m2)`:
  an algebraic threshold fixed by the data, with no flow limit left.
  (`the_equality_fixes_the_limit_spin_square`,
  `the_equality_threshold_is_fixed_by_the_masses_d_and_the_energy`)
- **T4 (circular).** `e_inf = 1 - 2 d |E|/(m1m2)`, so `e_inf = 0` exactly when `2 d |E| = m1 m2`.
  Circularity is a data equality, never a flow limit.
  (`the_circular_limit_is_the_data_equality`)
- **T5 (sign rules).** With `gap_k = -G x_k + err`, `x_k > 0`, `|err| <= eta x_k`, `eta < |G|`:
  `G > 0` gives `gap_k < 0` (a hit, the floor fails); `G < 0` gives `gap_k > 0` (grazing clearance,
  infimum `d` not attained).
  (`a_positive_leading_drift_forces_a_hit`, `a_negative_leading_drift_gives_a_grazing_floor`)
- **T6 (reflection oddness).** `G = C n_x n_y`, `C > 0`, changes sign when one transverse
  component of `N_inf` is reversed (`n_y -> -n_y`, a reflection in the plane through the periapse
  line). So the hit / grazing verdict at the face is odd under a symmetry of the equations that
  fixes H1 to H5.
  (`the_leading_coefficient_is_odd_in_the_transverse_direction`)
- **T7 (tail arithmetic).** `delta = rho_inf - d > 0` clears against any tail error `eta x < delta`;
  `t >= 2K/delta` gives `K/t <= delta/2`; and `R^(-2) < R^(-1)` for `R > 1` orders the tail.
  (`a_positive_limit_clearance_clears_the_floor_against_any_tail_error`,
  `the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta`,
  `the_higher_orders_are_smaller_in_the_tail`)
- **T8 (no uniform separation).** The nonzero values `|rho_inf - d|` accumulate at `0`: modelled by
  `1/n`, for every rational `phi > 0` there is `n` with `1/n < phi`.
  (`no_uniform_separation_exists_at_the_equality_face`)

These eight facts, taken with J-1 and J-2, give the exhaustive split of the tail:

> **(S)** For a zero-speed departure, `liminf_{t >= T} r(t) = rho_inf`, so the floor of the tail gap
> is `rho_inf - d`.
> (i) If `rho_inf > d`, the tail clears `d` for all large `t`.
> (ii) If `rho_inf < d`, some passage has `r(t_k) < d`, a hit.
> (iii) If `rho_inf = d`, the floor is `d`; the gap is `> d` at every finite time iff the first
> nonvanishing averaged drift is negative (grazing), and some passage has `r < d` iff it is
> positive (hit).

The cases (i) to (iii) cover every input. This is the exact content of the child *away from the
boundary decision*. It is the same split as `b4-a-admission-p3-limit-clearance-total` Part V; here
it is re-derived in a fresh leaf, and only the algebra is machine-checked.

## 2. Blocker B1: the equality face is a separability obstruction

This is the first reason the child is not provable as stated.

**B1.1 (what the face is).** By T3 the face `rho_inf = d` is the scalar equation
`S_inf := |s_inf|^2 = S*^2 := m d(2 - d/a_inf)`. The left side is the limit of the flow, a
computable real with the explicit `R^(-3/2)` modulus of J-1. The right side is fixed by the
algebraic data. So the face asks whether two computable reals agree. Off the face the strict cases
(i) and (ii) are decidable by any enclosure that misses `d`.

**B1.2 (what a robust decision needs).** By J-5, deciding `S_inf = S*^2` by a sound method that
works from a finite enclosure (a *robust* method) is equivalent to a computable (pointwise)
separation `phi > 0` with `rho_inf != d => |rho_inf - d| >= phi`. No such `phi` is constructed here;
it is exactly the P2-core existence question (`c3-p2-s2-l1`). T8 shows the stronger *uniform* form is
impossible: no positive constant bounds the nonzero gap on the closure of the family, because the
values `|rho_inf - d|` accumulate at `0`. So the face cannot be decided by any enclosure that misses
`d`, and deciding it robustly is exactly the existence of `phi`, which is open. This is a theorem
about what a decision needs, not a gap in the case analysis.

**B1.3 (H1 to H5 do not decide the sign).** By T6 the leading coefficient `G` is odd under the
reflection in the plane through the periapse line, which reverses one transverse component of
`N_inf`, a symmetry of the equations of motion that preserves H1 to H5 (all are reflection-invariant:
energy, radius, spin magnitude, angular momentum magnitude). So the two verdicts at the face — hit
(T5, `G > 0`) and grazing clearance (T5, `G < 0`) — are carried by orbits with the same H1 to H5
content. An argument from H1 to H5 alone that proved the floor would, applied to the reflected orbit,
prove the floor there too, where the sign is opposite and the floor fails. Therefore:

> **B1.4.** The child, read as "the floor holds on the whole tail including equality" for every
> zero-speed departure, is **false**: at the face with `G > 0` the floor is violated at a passage.
> Read as "a finite decision of the floor on the whole tail", it is **blocked** at the face by B1.2:
> a robust decision is equivalent to a computable separation, none is available, and the uniform
> form is impossible (T8). It is not a missing lemma; it is a resolution: the face is decidable by a
> robust method iff a computable separation exists, and that existence is the open P2-core input.

This is the exact analogue of the P2 obstruction (`c3-p2-s2-l1`, Theorem S) transferred to the scalar
`S_inf` by T3. The referee's note: `G != 0` *is* certifiable when an enclosure of `n_x n_y` excludes
`0`, so on the open stratum where the first coefficient is certified nonzero the face *is* decided.
The obstruction is the stratum where every computable averaged coefficient vanishes or straddles
`0`.

## 3. Blocker B2: the analytic inputs are absent

The second reason is that the reduction consumes hand proofs and unchecked derivations. None is an
exact-algebra fact, so no chemlean proof can produce it here.

1. **Limit binary (J-1).** `p3-limit-binary-exists` is `proved-conditional`. Its convergence of
   `eps, s, A` is a hand proof (its Step 2 bootstrap, its Step 4 rate `R^(-3/2)`). Its only `sorry`
   stands for that hand proof. The bound on the pair, `r <= 2 a_max`, is used by J-2 and is part of
   that hand proof.
2. **Remainder H_avg.** The oscillating part of the periapse drift, and the octupole and `a`-drift
   parts, are estimated by orders only; the constants are not written
   (`p3-limit-periapse-equality` section 5). This is the `sorry` `h_avg_remainder_estimate` of the
   parent program.
3. **Degenerate coefficients `D` and the octupole.** Stated in section 9 of
   `p3-limit-periapse-equality`, not derived for an escape, not integrated against a flow. This is
   the residual "degenerate coefficients / drift".
4. **Circular forced eccentricity.** The case `e_inf = 0` (`d = a_inf`) is a competition between
   `a - a_inf = O(R^-3)` and the forced eccentricity `e ~ R^(-5/2)` of `r6`. It is explicitly *not
   worked* (section 9). This is the residual "circular forced eccentricity".
5. **Certified prefix.** `p1-certified-prefix` has status **gap**: soundness is conditional on
   textbook theorems and a directed-rounding implementation, and completeness of `CERT` is a hand
   sketch. The finite-prefix floor `H_prefix` is a hypothesis, not a result.

So the residuals named with the child are exactly these five inputs plus B1. Closing them is not a
matter of a longer algebra proof: (3) and (4) are derivations that are not present anywhere in the
repository, and (5) is an external leaf at status gap.

## 4. What is closed here, and what would close the child

**Closed, checked, no `sorry`.** The exact algebra of the reduction: the limit periapse is a fixed
ellipse (T1); the enclosure and its endpoints (T2); the equality is one scalar equation with an
explicit algebraic threshold (T3); circularity is a data equality (T4); the sign rules (T5); the
reflection oddness (T6); the tail timing and order comparison (T7); and the absence of a uniform
separation (T8). Together with J-1 and J-2 this yields the exhaustive split (S).

**What would close the child.**

- *The boundary.* Either (a) a computable (pointwise) separation `phi` on the family, with
  `rho_inf != d => |rho_inf - d| >= phi`, that is computable from the data; or (b) an exact closed
  condition that lands a rational start on the face and on the grazing side of P3. (a) is the
  P2-core existence question (`c3-p2-s2-l1`); its uniform form is impossible (T8). (b) is the third
  route listed in `b4-x-integration-p-node` section 4. Neither is supplied, and B1.2 shows a robust
  method is equivalent to (a) or (b).
- *The analytic inputs.* J-1 is a hand proof under H1 to H5; H_avg (2), the coefficients (3), the
  circular case (4) and the certified prefix (5) are the separate obligations listed in section 3.

**The counterexample-shaped statement, for the record.** If "the floor on the whole tail including
equality" is read as *universal clearance*, it is refuted at the face with `G > 0`: T5 gives
`gap_k < 0`, a hit. The hypotheses do not exclude this sign (T6). So the literal universal reading
is false; only the decision reading is intended, and it is blocked by B1.

## 5. Checks

Run on this worktree, on the owned program only:

```text
uv run chemlean three_bodies/leaves/b6-focus-p-p3-a1.chem.py
  -> ok (13 theorems; resting 13 on assumptions)          exit 0
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p3-a1.chem.py
  -> ok (13 theorems; resting 13 on assumptions)          no sorry listed
uv run ruff check three_bodies/leaves/b6-focus-p-p3-a1.chem.py
  -> All checks passed!
uv run ruff format --check three_bodies/leaves/b6-focus-p-p3-a1.chem.py
  -> 1 file already formatted
```

The 13 "on assumptions" are the `given` hypotheses of the scalar lemmas (inequalities on symbols);
none is a mathematical premise about the three-body problem. No float is used. No program edits
another leaf and no `sorry` is added. `general_theorem.chem.py` is unchanged, so its existing
`sorry` (`what_is_left_is_open`) is untouched; its own `--sorries` check is the final judge's and
was not relied on here.

## 6. What this file does not claim

- It does not prove the child. It proves the algebra and the exhaustive split, and states the two
  blockers. Status **stuck**, not **proved**.
- It does not weaken the child, widen a bound, drop a case, add an axiom, or use a float as proof.
- It does not edit any existing proof; where a sibling is sharper, it is cited.
- It does not claim a zero-speed departure exists, nor that any rational start lies on the face.
  B1.4 is a statement about what H1 to H5 imply, not an existence claim.
