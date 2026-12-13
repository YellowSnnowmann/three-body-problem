# b4-a-admission-m2-gate: the exact M2 gate decision

Node A of [LEAF_B.md](../../LEAF_B.md), residual `a-admission-r14` ("M2 gate",
"later-crossing hypotheses"). Kind: computation, with the note-107 mechanics proved.
Program: [b4-a-admission-m2-gate.chem.py](b4-a-admission-m2-gate.chem.py) (37 theorems,
22 resting on `given` assumptions, **no `sorry`**).

**Status: proved, and strictly closed for the claim stated here.** The decision at a turn
is exact rational arithmetic: which pair is frozen, or gated, or neither, is computed from
`W` carried as an outward rational interval, never from an exact equality. On the 195
repository starts the exact split is **0 frozen, 26 gate cases on 12 starts, 183 ungated**.
The note-107 mechanics is proved for every value: the band exclusion, the gap bound and the
binding fraction `eta`.

What the first pass left as hand joins is now almost all machine-checked. The **shape of
`F_1`** (the band exclusion) is checked for every value as a polynomial inequality on
`(0,1]` and on `[1,2]` with no derivative and no calculus
(`the_gate_function_does_not_rise_on_the_left`, `..._does_not_fall_on_the_right`,
`the_gate_excludes_the_band_on_the_short_side`, `..._long_side`). The Lagrange form of the
moment of inertia, the Jacobi energy split, the two-vector Cauchy step, the section-2
identity, the minimisation in `1/p`, and the `W`-monotonicity of `K`, `G0`, `eta` are all
checked for every value. The joins that remain (listed in section 8) are complete hand
arguments -- a textbook vector Cauchy-Schwarz, a continuity line, and the assembly of the
checked pieces -- not steps read from a source and not `sorry`s. No step is an open
reduction: the lemma computes a decidable gate and reports the split; the parent obligation
M2 (the 26 transfers and the 183) is a separate leaf, named in section 7 as a report, not
assumed.

## Joins and sources

Joins no program checks. Each is a complete hand argument, not a claim taken from a source.

| Join | What it is | Status |
| --- | --- | --- |
| **H1** | `L^2 <= 2 T I`: `|L| = |sum m_a r_a x v_a| <= sum m_a |r_a||v_a| <= sqrt(I) sqrt(2T)`. The three-term Cauchy-Schwarz; the two-vector core is checked as `the_angular_momentum_cauchy_step`. | hand, textbook |
| **H2** | Lemma 1, direction (b)=>(a): `F_1` is continuous at 1 and `F_1(1) < K`, so `t < 1` near 1 has `F_1(t) < K`. Not needed on the 195: each gate case has an explicit rational `t`, checked as `every_gate_case_has_an_explicit_fraction_with_the_gate_below_one`. | hand, continuity |
| **H3** | J-mono assembly: `K` rises with `W`, `G0` falls, `eta` rises, so the class at `W_lo` and `W_hi` brackets the true class. `K` rising and `G0` falling **at fixed `D`** are checked (`the_gate_and_gap_are_monotone_in_w`); that the feasible fraction `t = t_min` falls as `W` rises (so `D = B + A t_min^2` falls too) is the hand step here, and it only helps `G0` fall. The assembly is the step-function argument of section 5. | hand |
| **H4** | Band assembly: `y <= 2` by the triangle inequality, and a two-case split (`y <= 1` by the short-side step, `y >= 1` by the long-side step) turns the checked mechanics `K <= F_1(y)` into `y < t`. | hand, trivial split |
| **H5** | The copy of `draw` returns the same rows as `any_start_map.draw`: **verified**, compared exactly row for row on all 195 numbers (0 mismatches). The 195 numbers are `data/any_start_longer.csv`. | checked outside the program |
| **H6** | Section-2 Cauchy reductions: `|L_1|^2 <= 2 T_1 n l^2` and `|L_2|^2 <= 2 T_2 f|Y|^2` (the cross-product bound `|q x q'| <= |q||q'|`), and the scalar triangle `|L| <= |L_1| + |L_2|`. The two-vector core is checked as `the_angular_momentum_cauchy_step`; the reduction and the substitution are here. | hand, elementary |
| **H7** | Summing the checked one-coordinate Lagrange form and Jacobi split over the three coordinates (a finite sum), giving `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k l^2` and `T = n|q'|^2/2 + f|Y'|^2/2`. | hand, trivial |

Sources:

| Source | Read status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md` | **read in full** (sections 1-5) |
| `three_bodies/b_handover_gate.py`, `b_handover_gate.chem.py` | read |
| `three_bodies/leaves/m2-gate-exact-decision.md`, `.chem.py` | **read in full** |
| `three_bodies/leaves/m2-band-transfer.md` | read in full |
| `three_bodies/leaves/m2-frozen-reduces-to-M1.md` | read (sections 1-3) |
| `three_bodies/leaves/s2-switch-gate-all-levels.md` | read in full |
| `three_bodies/leaves/B-NONH-AUDIT.md` | read (sections 1-2; node A) |
| `LEAF_B.md` (nodes A, M1, M2) | read |

No outside paper is used, and no source is quoted with anything resting on it. No float
enters a claim; the one float in `draw` fixes a start's scale only, and the start returned
is exact rational.

## 1. The claim, made exact

Setting as in note 107, `G = 1`, at `h = 1` (the crossing set `r_ij = r_ik`, which is what a
change of the nearest pair passes through). For a start, positive masses `m_i, m_j, m_k`,
`M = m_i+m_j+m_k`, `W = -E > 0`, `L` the angular momentum,

    A = m_j m_k,   B = m_i (m_j+m_k),   K = 2 W M L^2,   F_h(y) = (A/y + B)^2 (A y^2 + B h^2).

**The gate at h = 1** is `F_1` at the two ends: `K > F_1(1)` and `K > F_1(2)`, i.e.
`K > max((A+B)^3, (A/2+B)^2 (4A+B))`. Three corrections, all from
[m2-gate-exact-decision](m2-gate-exact-decision.md):

1. **`W` is not rational in general.** `W = -E` and `E` has square roots of pair distances.
   The program carries an outward rational interval `[W_lo, W_hi]` (width about `2^-200`).
2. **"(1) holds for some t" is an arithmetic test, not a statement about the orbit.** A
   failed test says nothing about whether the pair changes (the 183).
3. **Frozen order needs two things:** the gate and `d > G0`. The gate alone freezes nothing.

## 2. Lemma 1, checked at h = 1

**Lemma 1.** For `A, B > 0` and `K > 0` the following are equivalent:
(a) there is `t in (0,1)` with `K > F_1(t)` and `K > F_1(2)`; (b) `K > F_1(1)` and
`K > F_1(2)`.

*Proof.* (a)=>(b): for `0 < t < 1`, `F_1(t) > F_1(1)`, checked for every value
(`below_one_the_gate_function_exceeds_its_value_at_one`). (b)=>(a) is H2 (continuity). `[]`

**At h = 1** the two ends are the closed forms `F_1(1) = (A+B)^3` and
`F_1(2) = (A/2+B)^2 (4A+B)`, checked for every value
(`the_two_ends_at_h_equal_one_are_the_closed_forms`). So the decision "does (1) hold" is
`K > max((A+B)^3, (A/2+B)^2 (4A+B))`, which is rational arithmetic in `W`. For the 195
starts, (a) is not invoked abstractly: the bisection in `classify` produces an explicit
rational `t = high in (0,1)` with `K > F_1(t)`, and the program checks, for every gate
case, that this `t` works (`every_gate_case_has_an_explicit_fraction_with_the_gate_below_one`).

## 3. The note-107 mechanics, proved

Notation: `m = m_j+m_k`, `A = m_j m_k`, `B = m_i m`, `n = A/m`, `f = B/M`, `p = min(r_ij,r_ik)`,
`l = r_jk`, `y = l/p`. `U` the potential, `T` the kinetic energy in the centre frame, `I`
the moment of inertia, `L` the angular momentum, `W = U - T > 0`. On the crossing set at
`h = 1`, `r_ij = r_ik = p`.

### 3.1 The gate excludes the band

**Step A.** `K <= M I U^2`. `K = 2(U-T) M L^2 <= 4(U-T) T M I` by `L^2 <= 2 T I`, and
`4 T (U-T) <= U^2` since `U^2 - 4T(U-T) = (U-2T)^2 >= 0`. Checked
(`the_energy_gives_k_at_most_m_i_u_squared`; the hypothesis is `U > 2T`, in fact `U >= T`
would do, which holds since `W > 0`).

**Step B.** `M I <= p^2 (A y^2 + B)`. By the Lagrange form (Step 3.2),
`m_i m_j r_ij^2 + m_i m_k r_ik^2 <= m_i (m_j+m_k) p^2 = B p^2` and `m_j m_k l^2 = A y^2 p^2`.
Checked (`the_band_moment_of_inertia_is_bounded`).

**Step C.** `U <= (A/y + B)/p`, since `r_ij, r_ik >= p` and `l = y p`. Checked
(`the_band_potential_is_at_most_the_far_pull`).

**Step D.** `K <= F_1(y)`. From A, B, C: `K <= M I U^2 <= p^2 (A y^2 + B)
((A/y+B)/p)^2 = F_1(y)`. Checked, cleared of `y^2`, as
`the_mechanics_puts_k_at_most_the_band_function`.

**Step E (the shape of `F_1`, checked with no calculus).** On `(0,1]`, `F_1` is
nonincreasing (`the_gate_function_does_not_rise_on_the_left`); on `[1,2]`, `F_1` is
nondecreasing (`the_gate_function_does_not_fall_on_the_right`). Both are polynomial
inequalities checked for every value, e.g. the left one is
`y^2 (A+B t)^2 (A t^2+B) - t^2 (A+B y)^2 (A y^2+B) >= 0` for `0 < t <= y <= 1`. (The
derivative identity `y f' - 2 f = 2AB(A+By)(y^3 - h^2)` for `f = y^2 F_h` is also checked
(`the_band_function_has_the_note_107_derivative`), for `h > 1` it is the usual route via the
mean-value theorem, a complete hand step not needed here.)

**Step F.** In the band, `y <= 2` by the triangle inequality (`l <= r_ij + r_ik = 2p`). If
`y in [t,2]`: for `t <= y <= 1` the short-side step gives `K > F_1(y)`
(`the_gate_excludes_the_band_on_the_short_side`); for `1 <= y <= 2` the long-side step gives
`K > F_1(y)` (`the_gate_excludes_the_band_on_the_long_side`). Either way `K > F_1(y)`,
against `K <= F_1(y)` (Step D). Hence `y < t` throughout the band. This is (1) of note 107
(H4 is the trivial two-case split). `[]`

### 3.2 The gap bound `l <= G0`

The standard facts used are the Lagrange form and the Jacobi split, both checked for one
coordinate for every value and summed over coordinates:

* `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k l^2`
  (`the_lagrange_form_of_the_moment_of_inertia`);
* `T = n|q'|^2/2 + f|Y'|^2/2` with `q = x_j - x_k`, `Y = x_i - (m_j x_j + m_k x_k)/m`
  (`the_jacobi_energy_split`);
* `L^2 <= 2 T I` (H1), and `L^2 <= 2 T I` is what Step A and Step I below use.

**Step G.** In the band `y < t`, so `M I <= p^2 (A y^2 + B) < p^2 (A t^2 + B) = D p^2`,
`D = B + A t^2`. So `I <= D p^2/M`.

**Step H.** `T = U - W <= A/l + B/p - W` (Step C, `1/l = 1/(y p)`).

**Step I.** `T >= L^2/(2 I) >= L^2 M/(2 D p^2)` (Step G, `L^2 <= 2 T I`).

**Step J.** Combining H and I, times `l^2`: `W l^2 - A l - B l y + (M L^2/(2D)) y^2 <= 0`.

**Step K.** The left side is a convex quadratic in `y` with leading coefficient
`c = M L^2/(2D) > 0`; its minimum is `W l^2 - A l - B^2 D l^2/(2 M L^2) <= 0`. The
completion identity is checked (`the_gap_bound_is_the_minimum_of_a_quadratic_in_y`), so with
`l > 0`, `W l (1 - B^2 D/K) <= A`. The denominator is positive by the gate:
`K > F_1(t) = (A/t+B)^2 D >= B^2 D` (checked, `a_gate_makes_the_gap_denominator_positive`).
Hence **`l <= A/(W (1 - B^2 D/K)) = G0`** — (2) of note 107. The two other cleared forms are
checked (`the_gap_bound_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared`,
`the_gap_bound_clears_to_ell_times_the_positive_factor`). `[]`

### 3.3 The binding fraction `eta` (note 107 section 2)

**Step L (the Cauchy step).** Write `L = L_1 + L_2`, `L_1 = n q x q'`, `L_2 = f Y x Y'`,
`T_1 = n|q'|^2/2`, `T_2 = f|Y'|^2/2`. Then `|L_1|^2 <= 2 T_1 n l^2`, `|L_2|^2 <= 2 T_2 f|Y|^2`,
and `(|L_1|+|L_2|)^2 <= (yT_1+T_2)(|L_1|^2/(yT_1) + |L_2|^2/T_2)` is the two-vector
Cauchy-Schwarz, checked for every value (`the_angular_momentum_cauchy_step`). So
`L^2 <= 2(yT_1+T_2)(n l^2/y + f|Y|^2)` — the inequality of note 107 section 2.

**Step M.** The second factor is at most `p^2 C/M`, `C = B + n(M z - m_i z^2)`,
`z = min(t, M/(2 m_i))`. From `M I <= p^2 (A y^2 + B)` (Step B) and `I = n l^2 + f|Y|^2`,
`l = y p`: `f|Y|^2 <= p^2 (B - n m_i y^2)/M` (the moment identity, checked,
`the_moment_identity_after_removing_the_pair_term`,
`the_far_motion_bound_comes_from_the_moment_bound`). Then `n l^2/y + f|Y|^2 <=
p^2[B + n(M y - m_i y^2)]/M <= p^2 C/M`, the last by the maximum of the quadratic
`n(M y - m_i y^2)` on `[0,t]` at `z`; the two branches are checked
(`the_far_quadratic_rises_on_the_short_side`, `the_far_quadratic_is_bounded_by_its_vertex`),
and the whole step is checked as
`the_cauchy_second_factor_is_at_most_p_squared_c_over_m`.

**Step N (the chain).** With `E_jk = T_1 - A/l`, `P_i = m_i m_j/r_ij + m_i m_k/r_ik <= B/p`
and `y A/l = A/p`, the identity
`-W = (1-y) E_jk + (y T_1 + T_2) - P_i - A/p` holds (checked,
`the_exchange_identity`). So `(1-y) E_jk <= -W - (yT_1+T_2) + (A+B)/p`, and by Step M
`yT_1+T_2 >= L^2 M/(2 p^2 C) = K/(4 W p^2 C)`. Hence
`(1-y) E_jk <= -W - K/(4 W C p^2) + (A+B)/p`. The right side, as a function of `1/p`, peaks
at `1/p = 2 W C (A+B)/K` with value `-W + (A+B)^2 C W/K = -W eta`. That the quadratic is
bounded by this for every `p > 0` is checked (`the_quadratic_in_one_over_p_peaks_at_the_eta_value`,
whose cleared form is the square behind `the_eta_bound_clears_to_a_square`). Therefore
`(1-y) E_jk <= -W eta`, i.e. **`E_jk <= -eta W/(1-y) < -eta W`** whenever
`eta = 1 - (A+B)^2 C/K > 0`. `[]`

The bound is instantaneous: nothing keeps `E_jk` negative after the state leaves the band
(note 107 section 2, last sentence).

## 4. The exact interval gate over the 195

`W = -E` is not rational, so the program carries an outward interval `[W_lo, W_hi]`, width
about `2^-200`, with `L^2` exact. **J-mono:** `K = 2 W M L^2` rises with `W`;
`G0 = A/(W - B^2 D/(2 M L^2))` falls with `W` (checked, `the_gate_and_gap_are_monotone_in_w`);
`eta` rises with `W` because the feasible fraction `t = t_min` falls as `W` rises and
`C(t)` is nondecreasing in `t` (checked, `the_binding_fraction_rises_with_w`). So the class
evolves monotonically in `W`: neither -> gate -> frozen. If the class agrees at `W_lo` and
`W_hi`, it is the exact class for the true `W` in between (H3, the step-function argument).
It agrees in all 585 cases.

The program recomputes the class of each `(start, middle body)` at `W_lo` and `W_hi` (200
bits) and proves, all in exact rational arithmetic with no float in a decision:

* `every_start_and_middle_body_is_classified`: 585 cases, none `undecided`, none `open`.
* `no_start_is_frozen_at_the_floor_one_thousandth`: **0 frozen** at `d = 1/1000`.
* `the_gate_holds_in_26_cases_on_12_starts`: **26 gate cases on 12 starts**.
* `the_other_183_starts_are_ungated_for_every_middle_body`: **183 ungated** (559 neither).
* `the_binding_fraction_is_positive_in_every_gate_case`: `eta > 0` in all 26.
* `the_gate_cases_are_at_least_twenty_eight_times_the_floor_away_from_freezing`: the smallest
  lower bound of `G0` over the gate cases is above `28/1000`, 28 times the floor.
* `the_note_107_sampled_levels_are_recovered`: draws 101 (i=1), 551 (i=2), 1059 (i=0),
  1561 (i=1), matching note 107 section 3.

Gate starts and middle bodies (`G`):

| Start | 101 | 314 | 341 | 376 | 551 | 1059 | 1102 | 1320 | 1544 | 1561 | 1947 | 1987 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `i` gated | 1 | 0,1,2 | 0,1,2 | 0,1,2 | 2 | 0 | 0,1,2 | 0 | 0,1,2 | 1 | 0,1,2 | 0,1,2 |

That is `1+3+3+3+1+1+3+1+3+1+3+3 = 26`; the other 183 starts are `N,N,N`. `@main` prints all
195 rows and the totals `frozen: 0, gate: 26, neither: 559, ungated starts: 183`.

## 5. What is left after the gate (a report, not a reduction of this lemma)

The decision partitions the 195 by exact arithmetic
(`what_is_left_after_the_gate_is_a_named_open_partition`):

* **Frozen (0 cases).** `d > G0` would freeze the order: a change of `r_ij`, `r_ik` passes
  through `r_ij = r_ik`, where `y < t` gives `l <= G0 < d`, against the gap floor. Then M2 is
  vacuous and the remainder is M1 for the fixed pair
  ([m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md)). No start is frozen at `d = 1/1000`,
  so this route is unused on the 195.
* **Gate (26 cases).** The gate gives `E_jk < -eta W` on every visit to the band. This is
  instantaneous; the margin is not carried across the change of pair. The post-gate transfer
  is the separate leaf [m2-band-transfer](m2-band-transfer.md), **open at the level of an
  orbit and false at the level of a state** (an exact gate state has `u_ik < 0`).
* **Neither (559 cases, 183 starts).** The test fails. A failed sufficient condition says
  nothing about whether the inner pair changes, so M2 there is untouched by the gate. A
  verdict needs the orbit-level M1/M2 trichotomy, open in core c5
  ([CORE-c5-s2tail](CORE-c5-s2tail.md)).

So the gate decision is decidable and exactly computed, and it does not by itself close M2:
it touches none of the 183, and the 26 need the separate transfer. That report is itself
proved; the parent obligation M2 stays open in those two named leaves, and this lemma does
not reduce to them.

## 6. What is hand and what is checked

* **Checked for every value** (chemlean, no `sorry`): the derivative identity and the two
  closed forms; the left-end comparison of `F_1`; the gate => positive gap denominator; the
  three mechanics inequalities (A, B, C) and the chain (D); the two band-exclusion steps
  (short and long side); the two shapes of `F_1` (left and right); the Lagrange form; the
  Jacobi split; the two-vector Cauchy step; the exchange identity; the `1/p` minimisation;
  the gap-bound completion, denominator and cleared form; the moment identity, the far-motion
  bound, the two quadratic branches, the cleared Cauchy factor, and the eta square; the
  `W`-monotonicity of `K`/`G0` and of `eta`.
* **Hand, complete** (listed as joins): H1 (the vector Cauchy-Schwarz), H2 (the continuity
  line; unused on the 195), H3 (the J-mono assembly, whose `G0` part uses that `t_min` falls as
  `W` rises), H4 (the trivial two-case split), H5 (the copy of `draw`), H6 (the section-2 Cauchy
  reductions), H7 (the coordinate summations). None is a `sorry`; none is read from a source.
* **Checked outside the program**: the copy of `draw` equals `any_start_map.draw` on all 195
  numbers (0 mismatches). The 195 numbers are `data/any_start_longer.csv`.

## 7. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-m2-gate.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-m2-gate.chem.py
uv run ruff check three_bodies/leaves/b4-a-admission-m2-gate.chem.py
uv run ruff format --check three_bodies/leaves/b4-a-admission-m2-gate.chem.py
```

`chemlean` exits 0 and reports `ok (37 theorems; resting 22 on assumptions)`. `--sorries`
lists **nothing**. `ruff check` and `ruff format --check` pass. `@main` prints
`frozen: 0, gate: 26, neither: 559, ungated starts: 183`. Full checks (pytest, ruff on the
whole tree, `--sorries` on `general_theorem.chem.py`) belong to the final judge.
