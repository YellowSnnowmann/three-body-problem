# b4-r-return-radial-circular-p

Node R (also M0). Residuals `r-return-r2` (statement P) and `r-return-r4` (circular limit).
Kind: new math. Program: [b4-r-return-radial-circular-p.chem.py](b4-r-return-radial-circular-p.chem.py)
(`uv run chemlean FILE` prints `not finished (22 theorems; resting 7 on sorry, 2 on assumptions)`;
`--sorries` lists the 7 named in section 8).

**Status: reduced.** The circular endpoint is **not** decided. What this file settles, and what
it leaves open:

* **Settled.** (1) r5's `L` and `Q` are supplied by
  [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) (its `(T4)`), and r5's `A/B` are the
  interface of [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) — section 2.
  (2) The exact radial degeneracy (Proposition D of
  [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md))
  and the first correction `D'` — section 3, machine-checked. (3) A **complete dichotomy on exactly
  P's family** — the outer-energy sign test with an explicit boundary layer — which is the
  replacement the task asks for when P itself cannot be proved — section 5. (4) The exact reduction
  of P, P-eq and the obstruction `O` to one nonvanishing statement — sections 4 and 6.
* **Open.** Statement P and P-eq (section 4), the flat complement (section 4.3), the obstruction
  `O` (section 6), and the transfer (section 6). All are named `sorry`s.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`, no
read-only join and no open reduction. That is false here.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R/M0 rows and tree), `CONTINUE.md`, `leaves/README.md` R rows, `leaves/ROUND2.md` R rows | read |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | read in full |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) | read in full |
| [r5-circular-limit](r5-circular-limit.md) | read in full |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) | read in full (supplies `L`, `Q`) |
| [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) | read (header, sections 1-2, 7) |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md), [r4-exponent-comparison](r4-exponent-comparison.md), [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md), [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md), [CORE-c3-p2](CORE-c3-p2.md) | read |
| notes 129, 130, 181, 182 | read in full in this pass |
| note 180 | read (opening) |
| notes 41, 122, 125, 126, 127, 128, 131, 132, 177, 178, 179, 183, 184 | **not read.** Used only as quoted inside 129/130/181/182, r5 and r6. Nothing here rests on their content beyond what those files say. |
| Any paper outside the repo (Kozai, Lidov, Naoz, Chazy, McGehee, Marchal-Saari, BFM, GMPS, Pila-Wilkie) | **none read.** None used. |

Joins made by reading, checked by no program:

* **J1.** The statements of notes 129, 130, 181, 182 as read — in particular that their tilt
  conditions hold "for some `beta > 0`" with the proof taking `beta -> 0`.
* **J2.** The structure of note 129's descent (its `(3)`, `(4)`, `(5)`), read, not re-derived.
* **J3.** On a zero-speed departure the outer angular momentum `h = Y x V` is bounded (r1 (T4)),
  so `|e x z|^2 = |h|^2/R` with `z = V/s`, `s = R^(-1/2)` — this is note 132 §1 as quoted in r2.
* **J4.** `B = R'^2/2 - K/R + h^2/(2R^2)` has total variation `int |e.W| dR = O(R^-3)` (the tail
  calculus (T2), (T3), re-derived there).
* **J5.** The true orbit satisfies the Jacobi equations of r1 §0 (the model, not a claim here).
* No float run is used as proof.

## 0. The claim

**Setting.** `G = 1`, masses `m1, m2, m3 > 0`, total energy `E < 0`, NOHIT(floor `d`) for all
`t >= t0`, a fixed nearest pair, Jacobi variables `q, u` (inner) and `Y, V` (outer), `R = |Y|`,
`R' = v`. A **zero-speed departure** is `R -> infinity`, `v -> 0`. **Circular limit** is
`e_inf = 0`, i.e. `|A_inf| = 0`, equivalently `|L_in_inf| = L_circ(E)` (r5 Fact 1.3).

**Statement P** (r2 §5; the open core). Unequal inner masses, a compact family with spin slack, the
velocity box of note 125, polynomial input height, outer data radial at leading order
(`|e x z|^2 = O(1/R)`, and in space `|Proj e| >= eta`, `e3 != 0`), and **no** lower bound on the
inner angular momentum `H`. Then one fixed clock order separates permanent fast escape from a turn
and re-entry for all large `R`.

**Statement P-eq.** P with `alpha = gamma` (equal masses).

The task also asks for: the discharge of r5's `L, Q, A/B`; the obstruction `O` or its exact
counterexample; and the note-182 §1-2 join or its refutation. Sections 2, 6 handle these.

## 1. What "decide the circular endpoint" costs

On a zero-speed departure `h = Y x V` is bounded (J3), so `|e x z| = |h|/R^(1/2) = O(R^(-1/2))`:
the outer motion is **radial to leading order**. That kills the *only* nonvanishing source the notes
use: notes 129, 130, 181 need `|e x z|^2 >= R^(-beta)` with `beta > 0`, which is now replaced by
`O(1/R)`, i.e. `beta = 1`. Whether `beta >= 1` is allowed is the named `sorry` of r2 and is **not**
in the notes. Note 182 covers the radial case but only for `H >= s^(1+gamma)`; P allows `H >= 0`.
The uncovered strip is `0 <= H < s^(1+gamma)`. This file is about exactly that strip.

## 2. Discharge of r5's `L, Q, A/B`

r5 §6 reduces the circular-limit exclusion to four statements. Two are already supplied:

* **L, Q.** [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) proves, on any zero-speed
  NOHIT departure with a fixed nearest pair, the limits `E_in -> E`, `s -> s_inf`, `A -> A_inf`,
  `h -> h_inf` and the rates
  `|s - s_inf| <= c_s R^(-3/2)`, `|A - A_inf| <= c_A R^(-3/2)`, `|E_in - E| <= c3 R^(-2)`,
  with explicit `c_s = 16 m3 a^2 c_J`, `c_A = 32 m3 a^2 V0 c_J`, `c3 = f(c2+H^2)/2 + 8 m m3 a^2`,
  `c_J = (2/3) sqrt(2/(3K))`. These are r5's `L` and `Q`. The program records the arithmetic
  `c_J^2 = 8/(27K)` (`r5_L_and_Q_are_supplied_by_the_tail_calculus`).
* **A, B.** The order `e(R) = C (a/R)^(5/2) (1 + O(R^(-1/2)))` for `d != 0` is r6's, with its
  three `sorry`s; the spatial form, the remainder constant, the Gronwall closure and the
  equal-mass case are the interface of
  [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) (its sections 2-7,
  conditional on its `S-sp`/`S-sub`). This file uses only the **order**, not the coefficient, and
  states it as an interface, not as proved here.

So r5's four pieces reduce to: `L, Q` (proved), `A, B` (interface of r6/forced-eccentricity), and
`O` (section 6). r5 §6 also needs the join of note 182 §1-2 at the circular crossing, which is
section 6.

## 3. The exact radial algebra

**Proposition D (radial degeneracy; r2 §4, exact, machine-checked).** On a radial outer orbit
`Y = R e` with `e` constant, `Y3 = R e3`, so

    Y3^2 / R^5 = e3^2 / R^3.

The circular descent of note 129 ends at order `N` with the two pole functions `C_sigma/R^3` and
`D Y3^2/R^5` (`D = 3 c alpha gamma (alpha^2 - gamma^2)/4 != 0` for unequal masses). On a radial
orbit the second **coincides** with the first, so the descent's contradiction (a fifth-order pole
that a third-order pole cannot cancel) does not arise. Program:
`radial_third_component_scales_as_e3_over_R`.

**Proposition D' (first correction; exact to order `x^3`).** On an outer Kepler parabola with
semi-latus rectum `p`, true anomaly `f`, and `n = (n1, n2)` the projection of the inner normal on
the outer plane, with `x = pi - f`,

    R^3 (Y3^2 / R^5) = (n2 sin x - n1 cos x)^2,   x = sqrt(2p/R) (1 + O(p/R)).

Expanding: `n1^2 - 2 n1 n2 x + (n2^2 - n1^2) x^2 + (4/3) n1 n2 x^3 + ...`. On a radial orbit
`p = 0` and the correction vanishes; the two pole functions separate only one power of `s = R^(-1/2)`
later, with leading coefficient `-2 n1 n2 sqrt(2p)`. Program:
`dee_prime_constant_term_is_n1_squared`, `dee_prime_first_coefficient_is_minus_two_n1_n2`,
`dee_prime_second_and_third_coefficients`, `semi_latus_rectum_gives_x_squared_equal_two_p_over_R`.

**The outer-energy Riccati identity (exact).** With `B = R'^2/2 - K/R + h^2/(2R^2)` and the radial
equation `R'' = -K/R^2 + h^2/R^3 + e.W` (`|W| <= C_W/R^4`),

    dB/dR = e.W = O(R^-4),     R'^2 = 2B + 2K/R - h^2/R^2.

So `B` is essentially constant on the leg, with total variation `O(R^-3)`. Program:
`dB_dR_equals_e_dot_W`, `impact_speed_squared_is_two_B_plus_the_barrier`.

## 4. Reduction of P to one nonvanishing statement

### 4.1 What the notes prove and what P adds

Notes 129/130/181 prove a fixed-order separation **only** under the tilt `|e x z|^2 >= R^(-beta)`
with some `beta > 0` (J1). Note 182 proves it for radial data **but** only under `H >= s^(1+gamma)`
(J1). P is the union claim: separation for radial data with **no** lower bound on `H`, i.e. on the
strip `0 <= H < s^(1+gamma)`. The order bookkeeping (r2 §4, program section of r2) shows that in
this strip the note-182 target degree `b N_j + 3 nu` collapses onto the circular regime, where the
tilt source is gone and the only surviving function `C_sigma/R^3` degenerates (Proposition D). So
**P is neither the tilt theorem nor the note-182 theorem; it is the missing diagonal case.**

### 4.2 The reduction

Let `B(R) = R'^2/2 - K/R + h^2/(2R^2)` and `s = R^(-1/2)`. By §3, `B(s) = sum_{k>=6} b_k s^k` (the
leading R^(-2) terms cancel; `B = O(R^-3)`). Then:

* **If there is a first nonzero coefficient `b_{k0}` at an order `k0` bounded by the family data**,
  then for large `R` the sign of `B(R)` is the sign of `b_{k0}`
  (`first_nonzero_coefficient_decides_the_sign_of_a_laurent_series`), and §5 turns that sign into
  escape or return. **This is P.**
* **If `B` is flat (`b_k = 0` for every `k`)**, no fixed clock order separates the outcomes.
  This is the complement of P and the named `sorry` `flat_clock_functional_beyond_all_orders`.

So P and its flat complement exhaust the family. The reduction is exact; what is missing is the
proof that `k0` is bounded on the radial-circular family.

### 4.3 The candidate counterexample and the parabolic witness

The flat case is genuinely possible for a *formal arc*: at equal masses the descent supplies no
`H`-independent term at all (r2 §4; r6 §6.1: the mean of `E` is zero to all orders), so no known
term forces `b_{k0} != 0`. r2 §4 says P-eq "may be false as a statement about formal arcs". If a
rigorous formal arc both satisfies P's launch hypotheses and is flat, then P-eq is **false as
stated about arcs**; its replacement is the dichotomy of §5 (which needs no nonvanishing at fixed
order: it decides by the sign of `B` itself, with the flat case routed to the exact rational
parabolic witness). Producing such an arc, or producing the rational witness
(`exact_rational_parabolic_witness`), are both open. The task's alternative — "an explicit exact
rational parabolic witness routed to P" — is exactly the flat case's escape side.

## 5. The replacement dichotomy (proved)

This is the complete dichotomy on exactly P's family that the task asks for. It needs no fixed
nonvanishing order; it uses only the sign of `B`, which is a computable function of the section
state. Let `B_s = B(R_section)`, treated as constant on the leg (`O(R^-3)` variation, §3).

**Theorem (outer-energy dichotomy).** At an outward section `R_section` with `R' > 0`:

1. `B_s > 0`: the leg **escapes** — `R'^2 = 2B_s + 2K/R - h^2/R^2 -> 2B_s > 0`.
2. `B_s = 0`: **parabolic escape** — `R'^2 = 2K/R - h^2/R^2 >= 0` for `R >= h^2/(2K)`.
3. `B_s < 0` and `|B_s| <= K^2/(2 h^2)`: the leg **turns** (RETURN) at the larger Kepler root
   `R_+ = (K + sqrt(K^2 - 2|B_s| h^2))/(2|B_s|)`.
4. `B_s < 0` and `|B_s| > K^2/(2 h^2)`: `R'^2 < 0` at the section — not an admissible outward
   launch (this is the case where the section is already past the aphelion).

Program: `negative_constant_outer_energy_turns_at_the_larger_kepler_root`,
`nonnegative_constant_outer_energy_escapes_past_the_barrier`.

**The boundary layer.** The tidal variation of `B` is `O(R^-3)`. So the sign of `B_s` is decided
at the leading order unless `|B_s| <= O(R^-3)`; beyond an explicit
`R1 = max(1, h^2/K, 2C/K)` the barrier dominates and there is **no turn**
(`boundary_layer_is_dominated_by_the_angular_barrier_for_large_R`, `no_turn_beyond_R1_for_a_bounded_energy`).
On a zero-speed departure `B_s = O(R^-3) -> 0` (`departure_energy_vanishes_like_R_to_the_minus_three`),
so **the departure lies exactly in the boundary layer**: the leading-order sign test degenerates and
one needs the first nonzero `b_{k0}` — P again. This is why the dichotomy is complete for every
state *except* the boundary layer, and why the boundary layer is the whole content of P.

**How this is used for node R.** Cases 1-3 decide the *first-leg* fate from finitely many values
(the sign of `B_s` and, in case 3, the root `R_+`). Case 3 is the RETURN side of node R for that
leg; cases 1-2 are the escape side, which P (or the rational witness) must exclude or route to a
genuine parabolic departure. The global assembly (M0 boundedness, no-return legs) is in
[b4-r-return-return-induction-interface](b4-r-return-return-induction-interface.chem.py) and
[b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md); this file only supplies the first-leg
dichotomy and does not close R or M0.

## 6. `O`, the transfer, and the note-182 join

* **`O` (r5 §5; open).** A version of the notes 132/178/182 obstruction whose constant `C` stays
  finite as the eccentricity lower bound `eta -> 0` like `R^(-5/2)`, or a proof that none exists.
  By §4.2, `O` reduces to the nonvanishing of `b_{k0}`: if `k0` is bounded, the fixed-order test
  gives the obstruction with `C = p + 4` (`p = k0`-dependent); if `B` is flat, r5 §5's self-refuting
  argument applies and no obstruction of that form holds. The reduction is exact; the case is open
  (`the_diophantine_obstruction_O`).
* **Transfer (r5 §6.6; open).** Note 132 §3 with P in place of the eccentric first-leg theorem:
  reconstruct `V2, V1`, compare `|J_p| > 2 error_p`, choose `C > p + 3` (plane) / `p + 4` (space).
  Uses the rational-to-algebraic extension of the descent (r2-g6-r-note179-sec5) and the spin slack
  of r2-g6-r-spin-slack-one-sided-leg. Named `transfer_of_the_first_leg_to_records`. Note the
  ceiling: even a full extension gives `C > 2H + 5` (r2-g6-r-ch-exponent-chain), so it never
  contradicts grid approximations (r4).
* **Note 182 §1-2 join.** r5 §6 needs the join of note 182 §1 (the first-leg statement with
  `H >= s^(1+gamma)`) to §2 (the cubic coefficient and its independence). Note 181 §2 and note 130
  §3 supply the analogous join for the tilt range; for the radial range P replaces it. Since P is
  open, the note-182 §1-2 join is **neither supplied nor refuted** here; the replacement is the §5
  dichotomy, which is what feeds the transfer in the radial range.

## 7. Equal masses (P-eq)

At `alpha = gamma`, `d = 0`, so every even-degree multipole term vanishes and every odd degree has
zero mean at `e = 0` (r6 §2, §4.3); the descent of note 129 has **no** `H`-independent term, and
only terms linear in the eccentricity of order `s^5` or `s^6` survive, sitting at difference 7 or 8,
beyond the difference 6 where the descent closes (r2 §4). The osculating eccentricity is the
oscillation `(3/2) mu3 (a/R)^3 <= e(R) <= 3 mu3 (a/R)^3` (r6 §6.1, needs r6's `sorry C`), never
zero at finite `R`. So P-eq is at least as hard as P and its descent-based proof does not exist.
The §5 dichotomy applies at equal masses verbatim (it never used `d != 0`); the flat case at equal
masses is the harder sub-case. Program: `statement_P_eq_equal_masses` (open).

## 8. What is shown, what is not; the sorries

**Shown by the program, exactly (Fractions, no floats):** the Kepler eccentricity identity; the
radial degeneracy `Y3^2/R^5 = e3^2/R^3`; the parabola series to `x^3`; the Riccati identity
`dB/dR = e.W` and the speed identity; the dichotomy arithmetic (turn root, escape, boundary layer,
no-turn beyond `R1`); the departure scaling `B = O(R^-3)`; `c_J^2 = 8/(27K)`.

**Shown by hand here:** the reduction of P/P-eq/`O` to the nonvanishing of `b_{k0}` (§4, §6); the
use of r5's `L/Q/A/B` (§2).

**Not shown (7 named `sorry`s; `--sorries` lists them):** `statement_P_radial_circular`,
`statement_P_eq_equal_masses`, `flat_clock_functional_beyond_all_orders`,
`exact_rational_parabolic_witness`, `the_diophantine_obstruction_O`,
`transfer_of_the_first_leg_to_records`, `clock_order_is_existential`.

**Not claimed:** that P or P-eq is true or false for the true orbit; that `O` holds or fails; that a
zero-speed parabolic departure occurs from any rational start; that notes 129/130/181/182 are true;
that the §5 dichotomy closes node R or M0 (it closes only the first leg, modulo the boundary layer).

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-radial-circular-p.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-radial-circular-p.chem.py
```

Recorded exactly: `not finished (22 theorems; resting 7 on sorry, 2 on assumptions)` for both;
the 7 sorries above; the 2 "assumptions" are the `given(...)` hypotheses of
`semi_latus_rectum_gives_x_squared_equal_two_p_over_R` and
`first_nonzero_coefficient_decides_the_sign_of_a_laurent_series`. No float run. The general-theorem
check `--sorries three_bodies/general_theorem.chem.py` was not run: no file there was changed. No
node closes.
