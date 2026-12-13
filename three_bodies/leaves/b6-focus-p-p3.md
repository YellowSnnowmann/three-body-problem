# b6-focus-p-p3: P3, the tail floor -- verdict, strongest route, blockers

Serves the exact child **P3** of node **P** in [LEAF_B.md](../../LEAF_B.md): *given the
departure, prove the full tail gap floor on the whole tail, including equality at the limiting
periapse.* The residuals named with the task are: close the limit binary, strict tail clearance,
effective limiting-spin estimates, the certified prefix, the degenerate coefficients/drift, the
circular forced eccentricity, and computable separation on the equality face.

**Status: reduced, not closed. `strict_closed = false`.** This leaf judges the three attempts
`b6-focus-p-p3-a1`, `-a2`, `-a3` and keeps the strongest sound content: the exact reduction of
the floor to one scalar comparison, the strict half assembled from the limit binary, an explicit
spin certificate, the two sign conditions at the equality face, and the exact obstruction there.
The child is **neither proved nor refuted**, and no attempt closes it. Nothing below weakens the
claim, widens a bound, or drops a case.

Program: [the checks](b6-focus-p-p3.chem.py). It has 36 theorems: 24 rest on scalar `given`
hypotheses, and six are the named open inputs, written as `sorry`. It proves no dynamical
statement.
`uv run chemlean three_bodies/leaves/b6-focus-p-p3.chem.py` prints
`b6-focus-p-p3: P3 is NOT closed. ... 6 named sorries.` and
`not finished (36 theorems; resting 6 on sorry, 24 on assumptions)`.

## 0. The exact child, made precise

Fix positive rational masses, `G = 1`, a rational floor `d > 0`, an energy `E < 0`, and a far
body `k` receding with `R = R_k -> infinity`, `R' -> 0`, while the other pair `p` stays bound
with `r = r_p <= a_hi`. These are H1 to H5 of
[p3-limit-binary-exists](p3-limit-binary-exists.md). Write `m = m1 + m2`, `a_inf = m/(2|eps_inf|)`,
`e_inf = |A_inf|`, `rho_inf = a_inf(1 - e_inf)`, and `S_inf = |s_inf|^2 = m a_inf(1 - e_inf^2)`.

**Two readings must not be mixed.**

- **(U) Universal reading.** *H1 to H5 alone imply every tail gap is at least `d`.* This is
  **false as a consequence of H1 to H5**: those hypotheses never mention `d`, and a limit binary
  with `|s_inf| = sigma` and `sigma^2 < m d` has `rho_inf < d` (checked:
  `the_departure_bounds_do_not_force_the_floor`). No three-body orbit is exhibited, so this is
  not a refutation of existence; it says the departure data do not force the floor.
- **(V) Verifier reading.** *Given the departure, decide the tail floor.* This is the parent's
  P3. It returns CLEARANCE when every gap `> d`, HIT when a passage below `d` is certified, and
  is blocked at the equality face. Under the parent's ambient `NOHIT` the floor already holds on
  the branch, so P3 is a **certificate/decision** problem, not a consistency problem; but `NOHIT`
  is the branch conclusion, not a hypothesis P3 may assume.

The three tail rows are exactly exhaustive (checked: `the_three_tail_cases_are_exhaustive`):

| row | condition | verdict |
| --- | --- | --- |
| strict | `rho_inf > d` | clearance on the tail, given the prefix |
| hit | `rho_inf < d` | a passage `r(t_k) < d`, a finite hit |
| equality | `rho_inf = d` | hit if the first nonvanishing averaged drift is positive, grazing clearance if negative, otherwise the unseparated face |

## 1. Judgment of the three attempts

| Attempt | Strongest sound content | Limit found |
| --- | --- | --- |
| **a1** (`stuck`) | The exact algebra T1 to T8: the limit periapse is the fixed ellipse `a_inf(1-e_inf)`; the enclosure; the equality is one algebraic equation; circularity is the data equality `2d|E| = m1m2`; the sign rules; the reflection oddness of `G`; the tail timing; the `1/n` no-uniform-separation model. It frames the obstruction correctly. | It does not assemble the strict row from the limits and the prefix. Its "universal reading is false" is a conditional consistency statement, not an orbit. Its no-uniform-separation claim is a model, not a theorem about the family. No program checks the dynamics. |
| **a2** (`reduced`, zero `sorry`) | The sharpest exact repackaging: the single threshold `S_inf` against `S*^2 = m d(2 - d/a_inf)`, with the factorisation `S - S*^2 = (m/a)(a(1-e)-d)(a(1+e)-d)` and both directions and equality. The small-spin consistency statement, the oddness of `G`, the `d > a_inf` hit, and the witness that `G = 0` does not force `D = 0`. | It proves only algebra. It does not close the strict branch (no assembly from J-1/J-2/prefix) and does not touch the analytic inputs. Its "refutation" is of (U), not of the existence of a kind-P orbit. |
| **a3** (`reduced`, six named `sorry`s) | The strongest route and the base kept here: the verifier is a function of `S_inf` against `S*^2`; the strict half is assembled from J-1, J-2 and the prefix; the explicit spin certificate `d < sigma_lo^2/(8m)`; the enclosure of `rho_inf`; and the correction that the p3a pointwise bound integrates to `R^(-3/2)`, the leading term's exponent, so H_avg is load-bearing. | It does not close the child. Its status table overstates two checked items: the program checks only the exponent arithmetic and the constant ratio, not that the sign of `G` is undecidable from the proven estimates (that is a hand argument), and the `R = 10^4` circular comparison is a model, not a proof of the order of `a - a_inf`. It also inherits, without proof, that `S_inf` is a computable real (needs the effective flow/prefix). |

**Verdict on the three.** a3 is the strongest and is the base; a2 supplies the factorisation and
the small-spin consistency statement; a1 supplies the clean obstruction framing and the
reflection oddness. No attempt contains an error that would close or refute the child, and none
proves it. The overstatements above are corrected here rather than inherited.

## 2. The strongest sound route

### Step 1. The floor is one scalar comparison

With `a = a_inf`, `e = e_inf`, `S = S_inf` and `Sstar = m d (2 - d/a)`,

    S - Sstar = (m/a) (a(1-e) - d) (a(1+e) - d).

For `d <= a` the second factor is nonnegative, so `a(1-e) >= d` iff `S >= Sstar`, and equality
holds iff `S = Sstar` (checked: `the_spin_threshold_factorisation`,
`the_data_threshold_gives_strict_clearance`, `strict_clearance_forces_the_data_threshold`,
`the_equality_face_is_one_scalar_test_on_the_limit_spin`,
`the_data_threshold_at_equality_gives_the_limiting_periapse`). If `d > a_inf` then
`rho_inf <= a_inf < d`, a hit (checked: `no_strict_clearance_when_the_floor_exceeds_the_semi_major_axis`);
at `d = a_inf`, equality holds exactly when `e_inf = 0` (checked:
`circular_equality_at_the_semi_major_axis`). So the strict row and the equality face are the two
sides of one comparison of the computable real `S_inf` with fixed algebraic data.

### Step 2. The strict row, assembled

Let `[rho_lo, rho_hi]` be the enclosure of `rho_inf` from J-1, `delta = rho_lo - d > 0`, and
`T_tail = max(T0, 2K/delta)`. For `t >= T_tail`,

    rho(t) >= rho_inf - K/t >= rho_lo - K/t >= d + delta/2 > d,

and `r(t) >= rho(t)` at every time (J-2). For the two far gaps, `|x_k - x_i| >= R - r > S0 - 2 a_hi >= d`
once `S0 >= d + 2 a_hi` and `e_inf < 1`. With `H_prefix` on `[0, T_tail]`, every gap exceeds `d`
on `[0, infinity)`. The scalar steps are checked (`the_inner_gap_clears_from_the_enclosure`,
`the_far_body_clears_once_the_pair_is_inside_its_bound`, `the_tail_time_makes_the_rate_half_the_gap`,
`the_levels_chain`). This closes the strict row **conditional on J-1, J-2 and the prefix**, and
uses no equality analysis and no H_avg.

### Step 3. An explicit spin certificate

Take rational `sigma_lo > 0` with `sigma_lo <= |s(t_c)|`. By J-1, `|s_inf| >= sigma_lo/2`, hence
`S_inf >= sigma_lo^2/4` and

    rho_inf = S_inf / (m(1+e_inf)) >= sigma_lo^2/(8m).

Therefore `d < sigma_lo^2/(8m)` forces strict clearance, with no enclosure, no equality analysis
and no H_avg (checked: `the_sufficient_spin_certificate`,
`the_sufficient_spin_certificate_clears_the_floor`). The test is one-sided: failure says nothing.
With the enclosure endpoints `rho_lo = a_inf(1-e_hi)`, `rho_hi = a_inf(1-e_lo)` and the
monotonicity of `rho_inf` in the limit spin, `rho_inf` is a computable real with an explicit
rational modulus (checked: `the_enclosure_endpoints_are_the_eccentricity_extremes`,
`the_enclosure_is_monotone_in_the_limit_spin`) — conditional on the effective limit binary.

### Step 4. The equality face: two independent conditions

**(a) Being on the face is a zero test.** `rho_inf = d` is the single scalar equation
`S_inf = Sstar` on a computable real. A finite enclosure that straddles `d` cannot decide it.
By Theorem S ([b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md),
read in full), a robust method decides the face **iff** a computable separation `phi > 0` exists
with `S_inf != Sstar => |S_inf - Sstar| >= phi`. The uniform form is impossible on any family
whose nonzero gaps accumulate at `0` (the `1/n` model, checked:
`no_uniform_separation_at_the_equality_face`), but that accumulation is **not established for the
actual three-body family**; a pointwise computable separation is the open existence question, not
a consequence of any enclosure. This is the same barrier as P2's `Delta = 0`, inherited through
`S_inf`.

**(b) At the face the verdict is a drift sign.** The gap at passage `k` is
`delta_k = -G (2/(3 sqrt(2K))) R_k^(-3/2)(1 + o(1))` when `G != 0`, with
`G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1-e_inf^2) n_x n_y`. `G > 0` gives a hit;
`G < 0` gives grazing clearance, the infimum `d` not attained (checked:
`a_positive_leading_drift_crosses_the_floor`, `a_grazing_floor_is_strict_at_every_finite_time`).
`G = 0` iff `e_inf = 0`, `n_x = 0` or `n_y = 0` (checked:
`the_leading_coefficient_vanishes_iff`); then `D` at order `R^-2`, then the octupole at
`R^(-5/2)`, must be used.

**The sign is not in H1 to H5.** `G` is odd under the reflection through the periapse line that
reverses one transverse component of `N_inf` while preserving energy, radius, spin magnitude and
angular-momentum magnitude, hence H1 to H5 (checked:
`the_leading_drift_is_odd_in_the_transverse_direction`). So the two verdicts at the face are
carried by orbits with the same departure data. At the face, `S = Sstar` **and** `G <= 0` are
needed; the departure gives neither.

**H_avg is load-bearing.** The proven p3a bound is only `|rho'| <= C R^-3` pointwise; its tail
integral has exponent `3/2 - 3 = -3/2`, exactly the leading term's exponent. The leading averaged
term is itself part of `rho'`, so a bound of this form that covers it has `C` at least `|G|` up to
the lower-order corrections, and the crude integral's constant exceeds the leading term's. The
mean-zero refinement H_avg (oscillating part `O(R^-3)`, octupole and `a`-drift `O(R^(-5/2))`)
gains the factor `R^(3/2)` and is what makes the sign decidable. This is a hand argument; the
program checks only the exponent identity and the constant ratio
(`the_crude_oscillation_bound_has_the_leading_exponent`, `the_drift_ratio_can_exceed_one`).

**The circular face.** At `e_inf = 0`, `d = a_inf` and `rho - d = (a - a_inf) - a e`. The note
asserts `a - a_inf = O(R^-3)`; p3a proves only `O(R^(-3/2))`. The forced eccentricity is
`O(R^(-5/2))` (r6, cited and unread). At `R = 10^4` the two orders give opposite signs of the gap
(checked in exact fractions: `the_circular_face_flips_sign_with_the_semi_major_axis_exponent`).
So the circular verdict is not determined by the proven estimates; the stronger order of
`a - a_inf` is an assertion, not a result, and its sign is open.

### Step 5. The prefix and the effective limits

The finite interval `[0, T_tail]` is `H_prefix = p1-certified-prefix`, status **gap** (soundness
conditional on textbook theorems and correct directed rounding; completeness a hand sketch). P3
consumes it; it does not prove it. The limit binary J-1 is a hand proof under H1 to H5. In
particular, even the statement "`S_inf` is a computable real with a modulus" inherits the effective
flow and the prefix; it is not independently established here.

## 3. The exact blockers, one per assigned residual

| Residual | Status in this leaf | Exact missing input |
| --- | --- | --- |
| close limit binary | J-1, a hand proof under H1 to H5 | machine-checked convergence of `eps, s, A, N` with the `R^(-3/2)`, `R^(-1/2)` rates and constants; `r <= 2a_max`, `e_inf < 1`, `|s_inf| >= sigma/2` |
| strict tail clearance | assembled and proved conditional on J-1, J-2, H_prefix | the three inputs above; no equality or H_avg is used |
| effective limiting-spin estimates | `S/(2m) <= rho_inf <= S/m`, the enclosure endpoints, monotonicity, and the spin certificate are checked | the J-1 constants are computable but unwritten; computing `S_inf` needs the effective flow/prefix |
| certified prefix | OPEN: `p1-certified-prefix` status gap | one validated enclosure of `[0, T_tail]` with every gap `> d`, and its completeness |
| degenerate coefficients/drift | OPEN | H_avg with constants; the derived `D` at `R^-2` and the octupole at `R^(-5/2)` for an escape, with signs. `G = 0` does not force `D = 0` (checked: `the_next_coefficient_can_be_nonzero_when_the_leading_one_vanishes`) |
| circular forced eccentricity | OPEN | the forced eccentricity `O(R^(-5/2))` from r6, and the oscillating part of `a - a_inf` at passage times with its sign; the note's `O(R^-3)` is not justified by p3a |
| computable separation on the equality face | OPEN; the same barrier as P2 | a computable `phi > 0` with `S_inf != Sstar => |S_inf - Sstar| >= phi`. The face is decidable by a robust method iff `phi` exists (Theorem S); no uniform `phi` on an accumulating family; existence is open |

**What is not a blocker, but is a correction.** The literal universal reading (U) is false as a
statement about H1 to H5: the small-spin limit binary gives `rho_inf < d`. This is not a
counterexample to the existence of a kind-P orbit (none is exhibited), and it does not close P3;
it says the floor is an extra scalar condition. Under the parent's ambient `NOHIT` the floor is
true, so P3 is a certificate problem: what blocks it is the equality face, not consistency.

## 4. Why no route in the corpus closes it

A proof must supply one of:

1. **A computable separation** `phi` on the whole family, against `Sstar`. Then the face is
   decidable; `G != 0` finishes the verdict, and `G = 0` still needs the derived coefficients.
2. **The derived coefficients**: H_avg with constants, `D`, the octupole, and the circular forced
   eccentricity plus the oscillating part of `a - a_inf`, all with signs. Then the degenerate
   face is decided at a finite order (but the face's zero test still needs (1) or an exact
   condition).
3. **Emptiness of the unresolved face**: prove that no zero-speed departure attains
   `S_inf = Sstar` with the unresolved degeneracy. This is an existence statement, not a search.

None is reached in the corpus read here. The three routes are the same shape as P2's: a
separation, an exact point, or emptiness. The equality face is P3's second equality obstruction,
independent of P2's `Delta = 0`.

## 5. What this leaf does not claim

- It does not prove the child, and it does not refute it. `strict_closed = false`.
- It does not claim H1 to H5 imply the floor; they do not (Section 0).
- It does not claim a kind-P start exists, nor that any rational start reaches `rho_inf = d`.
- It does not establish H_avg, `D`, the octupole, the forced eccentricity, the certified prefix,
  the computable separation, or the correct order of `a - a_inf`.
- It does not use a float as proof. The `R = 10^4` comparison is exact rational arithmetic.

## 6. Checks run

On 2026-12-13, in this worktree:

```text
uv run chemlean three_bodies/leaves/b6-focus-p-p3.chem.py
  -> b6-focus-p-p3: P3 is NOT closed. ... 6 named sorries.
     not finished (36 theorems; resting 6 on sorry, 24 on assumptions)     exit 0
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p3.chem.py
  -> lists exactly: the limit binary and element convergence, H_avg, D and the octupole,
     the circular forced eccentricity, the certified prefix, the computable separation
uv run ruff check three_bodies/leaves/b6-focus-p-p3.chem.py        -> All checks passed!
uv run ruff format --check three_bodies/leaves/b6-focus-p-p3.chem.py -> 1 file already formatted
```

The three attempts were re-run: a1 `ok (13 theorems; resting 13 on assumptions)`, no sorry;
a2 `ok (21 theorems; resting 20 on assumptions)`, no sorry; a3 `not finished (32 theorems;
resting 6 on sorry, 21 on assumptions)`. Ruff and format pass on all three. The canonical
program re-checks the a2 and a3 algebra and adds the factorisation, the small-spin consistency
statement, and the oddness witness; its 24 "on assumptions" are the `given` hypotheses of the
scalar lemmas, not premises about the three-body problem. `general_theorem.chem.py` was not
changed, so its `--sorries` was not run.

## 7. Sources, read status, and joins

| Source | Read status |
| --- | --- |
| `b6-focus-p-p3-a1`, `-a2`, `-a3` | markdown read in full; all three programs re-run (a2 read in full, a3 in part) |
| `p3-limit-binary-exists`, `p3-strict-limit-clearance`, `p3-limit-periapse-equality` | read in full |
| `b4-a-admission-p3-limit-clearance-total` | read the status, Parts II to V, and the checks |
| `b4-a-admission-p2-separation-certificate` | read the status and Theorem S; the rest not read here |
| `b4-x-integration-p-node` | read sections 0, 1, 2, 5, 7 |
| `b4-x-integration-fix-poq-assembly` | **not read here**; cited by the attempts as part of the node |
| `LEAF_B.md` (P and P3 rows), `p1-certified-prefix` | read in full |
| notes 15, 16, 101, 108, 132; r6 (forced eccentricity) | **not read**; used only as the cited leaves state them |
| Chazy, McGehee, BFM, GMPS, Pila-Wilkie, van der Hoeven | **quoted, not read**; nothing here rests on them |

**Joins made by reading; no program checks them.** J-1 (the limit binary and element convergence
under H1 to H5, with its tide bounds J1, J2); J-2 (the apse identity `r(t_k) = rho(t_k)`, and
`r >= rho` at every time); J-3 (the leading drift `G R^-3` and its coefficient); J-4 (`D` at
`R^-2` and the octupole at `R^(-5/2)`, stated not derived); J-5 (Theorem S, read in full); J-6
(the prefix `H_prefix`, status gap). The circular forced eccentricity and note 101 enter only as
cited.

## 8. Verdict

- The exact child P3 is **not proved and not refuted**. No attempt closes it.
- The strongest sound route is a3's verifier reduction, with a2's threshold factorisation and
  oddness and a1's obstruction framing: the floor is one comparison of `S_inf` with `Sstar`; the
  strict row is assembled from J-1, J-2 and the prefix; the spin certificate decides a computable
  subset; the equality face is the two conditions `S_inf = Sstar` and `G <= 0`, the first a zero
  test equivalent to a computable separation and the second a drift sign.
- The exact blockers are the six named sorries above, plus the two independent conditions at the
  face: separation on `S_inf`, H_avg and the higher coefficients, the circular case, the prefix,
  and the hand limit binary. `strict_closed = false`.
- No sibling leaf and no existing proof was edited; nothing was committed.
