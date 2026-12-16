# b6-focus-p-p3-a3. P3 child, attempt 3: the tail-floor verifier, the strict half, and the exact blocker

Serves child **p3** of the parent **P** of [LEAF_B.md](../../LEAF_B.md): *given the final
zero-speed escape, verify the floor on the whole tail including equality at the limiting
periapse.* The assigned residuals are: close limit binary, strict tail clearance, effective
limiting-spin estimates, certified prefix, degenerate coefficients/drift, circular forced
eccentricity, computable separation on the equality face.

**Status: reduced. Not closed, not refuted.** The child is not a clearance claim that follows
from the departure: the departure does not fix `rho_inf` against the floor `d`. The right object
is the parent's P3 **verifier**, and this leaf proves it is a function of one computable real
against a data threshold, assembles the strict half, adds an explicit spin certificate that
decides a computable subset with no equality analysis, and reduces the equality face to five
named inputs. One correction is new and load-bearing: the p3a pointwise bound has the *same* tail
exponent as the leading averaged term, so the sign of the leading drift is not a consequence of
the proven estimates, and the mean-zero estimate **H_avg** is essential rather than cosmetic.

Program: [the checks](b6-focus-p-p3-a3.totum.py) (32 theorems; 6 named sorries, 21 on
assumptions). `strict_closed = false`.

## Joins made by reading (no program checks these)

- **J-1. The limit binary.** Under H1 to H5 of `p3-limit-binary-exists`, the elements `eps, s,
  A` and the direction `N` converge, with `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)` and
  `|N - N_inf| <= 2 H K^(-1/2) R^(-1/2)`; `e_inf < 1` and `|s_inf| >= sigma/2`. This is a hand
  proof (its own J1, J2 are the tide bounds). Used, not re-proved. This is the child's "close
  limit binary".
- **J-2. The apse identity.** At a passage `r(t_k) = rho(t_k)`, and `r(t) >= rho(t)` at every
  `t` (`p3-limit-periapse-equality` Lemma 1, `p3-strict-limit-clearance` Step 1). Hand.
- **J-3. The leading drift.** The per-orbit mean of `rho'` is `G R^(-3)` with
  `G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y`
  (`p3-limit-periapse-equality` section 5; checked there at four rational samples). Used as the
  model, not re-derived.
- **J-4. The higher coefficients.** `D` at order `R^-2` and the octupole at order `R^(-5/2)`
  are stated, not derived, for an escape (`p3-limit-periapse-equality` section 9). Named sorry.
- **J-5. Theorem S.** For a computable real function on a decidable domain, the zero set is
  decidable iff a computable separation exists
  ([b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md),
  **read in full**; its threshold arithmetic is checked there). Hand, arithmetic checked there.
- **J-6. The prefix.** `H_prefix` is one certified floor on `[0, T_tail]`
  ([p1-certified-prefix](p1-certified-prefix.md), header and role as `p3-strict-limit-clearance`
  states it; status gap). Used as a named input.

## Sources, and whether read

| Source | Status |
| --- | --- |
| `p3-limit-binary-exists`, `p3-strict-limit-clearance`, `p3-limit-periapse-equality` | **read in full** |
| `b4-a-admission-p3-limit-clearance-total`, `b4-a-admission-p2-separation-certificate` | **read in full** |
| `b4-x-integration-p-node`, `b4-x-integration-fix-poq-assembly` | **read in full** |
| `LEAF_B.md`; `b6-focus-p-p2-a3.md`, `b6-focus-p-p1-a2.md`; `b6-focus-p-p3-a1.totum.py` | **read** |
| `p1-certified-prefix` | **read at header level**; used only through `H_prefix` |
| notes 16, 15, 101, 108; `r6` (forced eccentricity) | **not read**; used only as the cited leaves state them |
| Chazy, McGehee, GMPS, BFM, Herman, van der Hoeven | **quoted, not read**; nothing here rests on them |

No external paper is leaned on. No float run is used as proof; the `R = 10000` comparison in the
program is exact rational arithmetic.

## 1. The child, made exact

Fix positive rational masses, `G = 1`, `E < 0`, NOHIT with floor `d`, and a zero-speed departure:
the far body `k` recedes with `R = R_k -> infinity`, `R' -> 0`, while the inner pair `p` stays
bound with `r_p <= a_hi` (H1 to H5, given by the departure). Let `rho = a(1-e)` be the osculating
periapse of the pair, `rho_inf` its limit, `a_inf = m/(2|eps_inf|)`, `S_inf = |s_inf|^2`.

**Two readings must be kept apart.**

- **(C) Clearance claim.** "The departure implies every gap `> d` on the tail." This is **not
  available as a consequence of H1-H5**: those hypotheses constrain `rho_inf` only from below
  (`rho_inf >= sigma^2/(8m)` by J-1) and never mention `d`. So `rho_inf < d` is not excluded by
  the departure, and `rho_inf < d` alone gives a hit with no further analysis. A clearance proof
  needs an extra input. No orbit with `rho_inf < d` is exhibited, so this leaf does not refute
  existence either; it shows the implication is not a theorem.
- **(V) Verifier.** "Given the departure, decide the tail floor." This is the parent's P3. It
  returns CLEARANCE when every gap `> d`, HIT when a passage below `d` is certified, and is stuck
  at the equality face. It is the object proved reducible below.

The three tail rows are exhaustive (program `the_three_tail_cases_are_exhaustive`):

| row | condition | verdict |
| --- | --- | --- |
| strict | `rho_inf > d` | clearance on the tail, given the prefix |
| hit | `rho_inf < d` | a passage `r(t_k) < d`, a finite hit |
| equality | `rho_inf = d` | hit if the first nonvanishing averaged drift is positive, grazing clearance if negative, otherwise reduced (needs B2 to B4, B6) |

## 2. The strict row is a function of `S_inf` against a data threshold

Write `S*^2 = m d (2 - d/a_inf)`. The following are checked exactly.

**Theorem 1 (the data criterion).** With `|s_inf|^2 = m a_inf (1 - e_inf^2)`,
`rho_inf = |s_inf|^2/(m(1+e_inf)) = a_inf(1 - e_inf)`, and `0 <= e_inf < 1`:

- if `d < a_inf` then `rho_inf > d` iff `S_inf > S*^2` (program
  `the_data_threshold_gives_strict_clearance`, `strict_clearance_forces_the_data_threshold`);
- if `d >= a_inf` then `rho_inf <= d`, so strict clearance is impossible (program
  `no_strict_clearance_when_the_floor_exceeds_the_semi_major_axis`); at `d = a_inf` equality
  holds exactly when `e_inf = 0` (program `circular_equality_at_the_semi_major_axis`);
- `rho_inf = d` iff `S_inf = S*^2` and `d <= a_inf` (program
  `the_equality_face_is_one_scalar_test_on_the_limit_spin`,
  `the_data_threshold_at_equality_gives_the_limiting_periapse`).

So the strict verdict is an exact equivalence, not a sufficient test, and it carries a decidable
data screen: `a_inf = m1 m2/(2|E|)` is algebraic from the rational data, so `d < a_inf` is
settled without any flow information.

**Theorem 2 (strict assembly; uses J-1, J-2, J-6).** Let `[rho_lo, rho_hi]` be the enclosure of
`rho_inf` from J-1, `delta = rho_lo - d > 0`, `T_tail = max(T0, 2K/delta)`. For `t >= T_tail`,

    rho(t) >= rho_inf - K/t >= rho_lo - K/t >= d + delta/2 > d,

and `r(t) >= rho(t)`. For the far gaps, `|x_k - x_i| >= R - r > S0 - 2 a_hi >= d` once
`S0 >= d + 2 a_hi` and `r < 2a <= 2 a_hi` (`e_inf < 1`). With `H_prefix` on `[0, T_tail]`, every
gap exceeds `d` on `[0, infinity)`. The scalar steps are checked
(`the_inner_gap_clears_from_the_enclosure`, `the_far_body_clears_once_the_pair_is_inside_its_bound`,
`the_tail_time_makes_the_rate_half_the_gap`, `the_levels_chain`). So the strict row is complete
conditional on J-1, J-2 and J-6. **No equality analysis and no H_avg is used.**

**Theorem 3 (an explicit sufficient certificate; NEW).** Take `sigma_lo > 0` rational with
`sigma_lo <= |s(t_c)|`. By J-1, `|s_inf| >= sigma_lo/2`, hence `S_inf >= sigma_lo^2/4` and

    rho_inf = S_inf/(m(1+e_inf)) >= sigma_lo^2/(8m).

So `d < sigma_lo^2/(8m)` forces `rho_inf > d` and, by Theorem 2, strict clearance (program
`the_sufficient_spin_certificate`, `the_sufficient_spin_certificate_clears_the_floor`). This is a
genuine, checkable certificate from the crossing's angular momentum; it decides the strict row on
a computable subset without the enclosure, the equality face, or H_avg. It is one-sided: failure
of the test says nothing.

**Theorem 4 (the enclosure; effective spin estimates).** J-1 gives `|s_inf|` to any rational
accuracy. With `w_lo <= |s_inf| <= w_hi`, `e_hi = sqrt(1 - w_lo^2/(m a_inf))`,
`e_lo = sqrt(1 - w_hi^2/(m a_inf))`, the endpoints `rho_lo = w_lo^2/(m(1+e_hi)) = a_inf(1-e_hi)`
and `rho_hi = a_inf(1-e_lo)` enclose `rho_inf` (program
`the_enclosure_endpoints_are_the_eccentricity_extremes`), and `rho_inf` is monotone in the limit
spin (program `the_enclosure_is_monotone_in_the_limit_spin`). So `rho_inf` is a computable real
with an explicit rational modulus.

## 3. The equality face: the sign, and why H_avg is load-bearing

At `rho_inf = d`, the gap at passage `k` is `delta_k = rho(t_k) - d = -sum_{j>=k} c_j`, and the
tail sign is the sign of the first nonzero averaged coefficient. The tail integrals of `R^-p`
have exponent `3/2 - p`, so the hierarchy of tails is (program `the_tail_exponent_hierarchy`)

    G: R^(-3/2)  >  D: R^(-2)  >  octupole: R^(-5/2)  >  element/oscillation: R^(-3).

- **Order `R^(-3/2)`.** `G = C e_inf sqrt(1-e_inf^2) n_x n_y` with `C > 0`. `G = 0` iff
  `e_inf = 0` or `n_x = 0` or `n_y = 0` (program `the_leading_coefficient_vanishes_iff`).
  `G > 0` gives `delta_k < 0` for large `k`: a hit (program
  `a_positive_leading_drift_crosses_the_floor`). `G < 0` gives `delta_k > 0`, tending to `0`:
  grazing clearance, infimum `d` unattained (program `a_grazing_floor_is_strict_at_every_finite_time`).
- **Order `R^-2`.** `D = (w.e_hat) n_y + n_x (w.y_hat)`, `w = h_inf x N_inf`. It is the
  `N - N_inf = O(R^(-1/2))` correction to the quadrupole term. `n_x = n_y = 0` gives `D = 0`
  (program `the_transverse_drift_vanishes_when_both_projections_do`); otherwise `D` may be
  nonzero and the same sign rule applies.
- **Order `R^(-5/2)`.** The octupole. Then the element-correction and oscillating parts at
  `R^-3`.

**The correction (new, and the reason the face is not near).** The p3a estimate is
`|rho'| <= C R^-3` *pointwise*. Its tail integral is `C (2/(3 sqrt K)) R^(-3/2)` — exponent
`3/2 - 3 = -3/2`, exactly the exponent of the leading term `G R^-3` (program
`the_crude_oscillation_bound_has_the_leading_exponent`). The constants do not compare: their
squared ratio is `2 C^2/G^2`, which is `2` at `C = G = 1` (program
`the_drift_ratio_can_exceed_one`). So **the sign of `G` is not a consequence of the proven
estimates.** It requires the mean-zero refinement H_avg, which makes the oscillating tail
`O(R^-3)` and so gains the factor `R^(3/2)` (program
`the_crude_oscillation_bound_has_the_leading_exponent`). H_avg is therefore load-bearing for the
whole equality face, not a bookkeeping convenience. It is not proved in
`p3-limit-periapse-equality` (it is argued by orders there, without constants). This is blocker
**B2**.

**The degenerate coefficients.** `D` (order `R^-2`) and the octupole (order `R^(-5/2)`) are
*stated*, not derived, for an escape (`p3-limit-periapse-equality` section 9: "hand, from the
change of `N`, unchecked"; "not computed with a program or integrated against a flow"). Blocker
**B3**.

**The circular face `e_inf = 0`.** Here `d = a_inf` and `rho - d = (a - a_inf) - a e`. The forced
eccentricity is `O(R^(-5/2))` (r6, cited and unread). The note says `a - a_inf = O(R^-3)`
(secular `a`-drift zero); p3a proves only `|a - a_inf| = O(R^(-3/2))`. The two give opposite
readings of the same gap:

- with `a - a_inf` of order `R^-3` (positive), the `-a e` term dominates and the gap is negative
  — a hit;
- with `a - a_inf` of order `R^(-3/2)` (positive), the gap is positive — clearance.

The program checks both at `R = 10000` in exact fractions
(`the_circular_face_flips_sign_with_the_semi_major_axis_exponent`). So the verdict is not
determined by the proven estimates, and the note's `R^-3` assertion is not justified by p3a. This
This is blocker **B4**. It also corrects the reading that the circular face is a competition of
two established orders: only the weaker order of `a - a_inf` is proved, and the stronger one is an
assertion.

## 4. The certified prefix, and the computable separation

**B5 (prefix).** The strict assembly needs `min gap > d` on `[0, T_tail]`. `p1-certified-prefix`
supplies it and is itself status gap (soundness conditional, completeness a sketch). P3 consumes
it; it does not prove it. This is the child's "certified prefix" residual and belongs to P1.

**B6 (separation).** At `rho_inf = d` the face is one scalar equation on the computable real
`S_inf`. By Theorem S (J-5), the face is decidable by a robust method iff a computable
`phi > 0` exists with `|S_inf - S*^2| >= phi` off the face. No uniform `phi` can exist: nonzero
gaps accumulate at `0` (program `no_uniform_separation_at_the_equality_face`). So the P3 core is
the **existence** of a separation, not a better enclosure. Even with a separation, the verdict at
the face still needs the sign of the first nonzero coefficient, i.e. B2 to B4; the two inputs are
independent, exactly as the P2 face and the P3 face are independent.

## 5. The precise blocker, and the case coverage

P3 is the following verifier. Run the three rows by dovetailing the two semi-decisions and the
face procedure.

1. Produce the enclosure of `rho_inf` (J-1, Theorem 4). If `rho_lo > d`, run Theorem 2: CLEARANCE.
   If `rho_hi < d`, a passage below `d` follows: HIT. Otherwise go to 2. (A rational lower bound
   `sigma_lo` with `d < sigma_lo^2/(8m)` short-circuits to CLEARANCE by Theorem 3.)
2. At the face `rho_inf = d`: use a separation on `S_inf` (B6) to certify the equality is exact
   or is not; if the equality is certified, use H_avg (B2), then `D` (B3) or the octupole (B3),
   then the circular case (B4) to get the sign. Positive: HIT. Negative: grazing CLEARANCE.
3. The floor on `[0, T_tail]` is B5.

Every input falls in exactly one row (Theorem 1 and the trichotomy), so this covers the child.
**The child follows from B1 (the p3a limit binary, the hand theorem that turns the departure into
the limit elements) and B2 to B6.** That is the reduction. It is not a proof: B2, B3, B4 are
underived analytic coefficients, B5 is P1's open prefix, and B6 is an existence question with no
uniform answer.

**What would close P3.** Any of: (i) prove H_avg with constants and derive `D` and the octupole
(then the degenerate face is decided by signs, and only the circular case remains); (ii) derive
the circular forced eccentricity *and* the oscillating part of `a - a_inf` at passage times with
their signs; (iii) prove a computable separation on `S_inf` and close (i), (ii); (iv) prove the
face empty (no zero-speed departure attains `rho_inf = d`). None is reached.

**What P3 does not need.** It does not need P2's `Delta = 0` algebra (the departure is the
child's hypothesis), the ladder, or a normal form. It needs the tail's averaged dynamics and the
prefix.

## 6. Status table

| Claim | Status |
| --- | --- |
| `rho_inf = a_inf(1-e_inf)`; the tail verdict is `S_inf` vs `S*^2` | **Proved** (checked) |
| Strict row ⟺ `d < a_inf` and `S_inf > S*^2` | **Proved** (checked both ways) |
| `d >= a_inf` excludes strict clearance; `d = a_inf` equality iff `e_inf = 0` | **Proved** (checked) |
| Strict tail assembly (given J-1, J-2, prefix) | **Proved** (checked scalar steps) |
| Explicit spin certificate `d < sigma_lo^2/(8m)` ⟹ clearance | **Proved, new** (checked) |
| `rho_inf` is a computable real with effective enclosure | **Proved** on J-1 (checked endpoints/monotonicity) |
| `G = 0` iff `e_inf = 0` or `n_x = 0` or `n_y = 0` | **Proved** (checked) |
| Tail hierarchy `G > D > octupole > oscillating` | **Proved** (checked exponents) |
| The proven p3a bound cannot fix the sign of `G` (needs H_avg) | **Proved, new** (checked) |
| Circular face sign not determined by the proven estimates | **Proved, new** (checked at `R = 10^4`) |
| The two sign rules at `rho_inf = d` | **Proved** (checked) |
| Limit binary and element convergence | J-1 hand proof, named sorry |
| H_avg with constants | **Open** (B2) |
| `D` and the octupole coefficient | **Open** (B3) |
| Circular forced eccentricity and `a - a_inf` oscillation | **Open** (B4) |
| Certified prefix on `[0, T_tail]` | **Open**, P1 (B5) |
| Computable separation at the face | **Open** (B6) |
| The child, read as a clearance claim | **Not a consequence of H1-H5** |
| The child, read as the verifier | **Reduced to B1 to B6** |

## 7. What the program checks, and the exact results

`uv run totum three_bodies/leaves/b6-focus-p-p3-a3.totum.py`:

```
b6-focus-p-p3-a3: P3 tail-floor verifier reduced; strict half and spin certificate checked;
equality face is the separation/coefficient core. 6 named sorries.
three_bodies/leaves/b6-focus-p-p3-a3.totum.py: not finished (32 theorems; resting 6 on sorry, 21 on assumptions)
```

`--sorries` lists exactly the six named inputs: the limit binary and element convergence (J-1),
H_avg, the degenerate `D`/octupole coefficients, the circular forced eccentricity, the certified
prefix, and the computable separation. The 26 other theorems rest on no `sorry`; the 21 "on
assumptions" are the `given` hypotheses of the scalar lemmas. `ruff check` passes and
`ruff format --check` reports the file already formatted. No float is used.

## 8. What is not claimed

- The child is **not proved**. The equality face is open on B2 to B6.
- No rational start is shown to escape at zero speed, and none is excluded.
- No claim that the departure implies the tail floor. The hypotheses leave `rho_inf` free above
  `sigma^2/(8m)` and never involve `d`; `rho_inf < d` already gives a hit. No orbit is exhibited,
  so this is not a refutation of existence.
- The circular face's `R^-3` semi-major-axis drift is **not** established; p3a gives only
  `R^(-3/2)`, and this leaf proves the sign depends on which is true.
- H_avg, `D`, the octupole, the forced eccentricity and the separation are **not** proved; they
  are named.
- No sibling leaf and no existing proof is edited; where a sibling is sharper it is cited, not
  repeated. `LEAF_B.md` is not edited.
- Nothing here rests on a paper that was only quoted. Notes 16, 15, 101, 108 and r6 are used only
  as the cited leaves state them and are marked unread.
