# b4-a-admission-p3-limit-clearance-total: the whole P3 clearance verdict

Status: **proved-conditional**. The case analysis is complete and covers every input of the lemma:
strict clearance above the floor, a finite hit below it, the grazing floor, the equality face, and
the non-bound-pair case. Seven steps are named `sorry`s: the P3a limits with their effective
constants, the remainder estimate H_avg, the prefix certificate, the two degenerate tail
coefficients, the circular-case forced eccentricity, and the computable-separation statement at the
equality face. The exact rational arithmetic of the reduction (the limit binary fixed by the energy,
the turning-point equation, the monotonicity of `rho_inf` in the limit spin, the separation tests,
the sign rules, the order comparison) is checked in
`b4-a-admission-p3-limit-clearance-total.chem.py` (23 theorems, 6 on `sorry`, 17 on assumptions).
This file supersedes the statements of `p3-strict-limit-clearance` and `p3-limit-periapse-equality`
by joining them; it does not edit them.

Residual covered: `a-admission-r36` ("P3 rational condition"), the total form. Node A's admission
reading: the P3 clearance verdict is the admission predicate "is every gap `> d`", and this file
gives the exact condition (the sign of a computed scalar) and its decidability.

## Joins made by reading (no program checks these)

- **J-A.** The P3a limits and constants. Under H1 to H5 of `p3-limit-binary-exists`: `R' > 0`,
  `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`, and for `X` in `{eps, s, A}`,
  `|X(t) - X_inf| <= c_X (2/(3 sqrt K)) R(t)^(-3/2)`, `|N(t) - N_inf| <= 2 H K^(-1/2) R(t)^(-1/2)`.
  The `O`-constant in `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))` is computable from the display
  in P3a Step 3 but is not written out. P3a proves all of this by hand, itself conditional on H1-H5.
- **J-B.** The Jacobi split of the total energy,
  `E = M_in eps + (M_out/2)|Y'|^2 - m3 (m1/rho1 + m2/rho2)`. Textbook; checked at rational samples
  in `p3-limit-binary-rational-condition`. Used here only for the sign of `eps_inf`.
- **J-C.** The remainder estimate H_avg of `p3-limit-periapse-equality` section 5: the oscillating
  part of `rho'` integrates to `O(R^-3)`, the octupole and the `a`-drift to `O(R^(-5/2))` and below.
  Argued by orders there; constants not written.
- **J-D.** The prefix certificate `H_prefix = p1-certified-prefix`: a floor `> d` on the finite
  interval `[0, T_tail]`. Itself conditional (four `sorry`s).
- **J-E.** The `R^-2` coefficient `D` (drift of `N`, proportional to `h_inf`) and the `R^(-5/2)`
  octupole coefficient of the escape. Stated in `p3-limit-periapse-equality` section 9, not derived
  for an escape.
- **J-F.** The circular case `e_inf = 0` is controlled by the forced eccentricity of `r6`
  (`O(R^(-5/2))`). Not worked there.
- **J-G.** At the equality face, `|s_inf|^2 = m d (2 - d/a_inf)` is one scalar equation on a
  computable real. By the same argument as `c3-p2-s2-l1` for P2, the verdict is decidable there iff
  a computable separation exists. This is a reduction, not a resolution.

## Sources and read status

- `p3-limit-binary-exists.md`, `p3-strict-limit-clearance.md`, `p3-limit-periapse-equality.md`,
  `p3-limit-binary-rational-condition.md`, `CORE-c3-p2.md`, `B-NONH-AUDIT.md`, `LEAF_B.md`,
  `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` (P and g5-p2 sections): **read**.
- `p1-certified-prefix.md`: **read at header level**; used only through `H_prefix`.
- Notes 101, 132, 16: **not read here**. Their load-bearing claims are named as `sorry`s in the
  files that own them.
- No external paper. No float run is used as proof.

## 0. The claim, and the corrections

The lemma asks: on a P-certified orbit, prove outer-radius growth and convergence of the bound
osculating elements with explicit rational error bounds; compute `rho_inf` as a computable real;
decide `rho_inf > d` and `rho_inf < d` by separation; at closed equality, decide membership by the
global P2 arithmetic, then compute the first nonzero averaged drift among `G`, `D`, the octupole and
higher terms, including `e_inf = 0` and `G = D = 0`; prove eventual one-sided clearance, a finite
hit, or an exact grazing certificate; join the finite prefix to the tail; and handle the non-bound
pair case.

Five corrections.

1. **The `R^-3` error is wrong.** The element rate is `R^(-3/2)`, the tail sum of the leading
   quadrupole drift. The `R^-3` figure is only the oscillating part. Taken from
   `p3-limit-periapse-equality` (5.2) and `p3-limit-binary-exists` section 6.
2. **`rho_inf` is not a rational function of the data.** `a_inf = m1 m2/(2|E|)` is fixed by the
   energy (algebraic, degree at most 8 for a rational start), but `rho_inf = a_inf(1 - e_inf)`
   depends on the limit spin `|s_inf|`, which is a flow limit. It is a **computable real**, not
   rational. The "rational condition" of the residual ID is only reached under the equality, and
   even then it is algebraic, not rational (section 3).
3. **The equality is not certifiable by an enclosure.** `rho_inf = d` is one scalar equation; no
   finite enclosure decides it (section 5). So the "decide `rho_inf > d` and `rho_inf < d` by
   separation" request is exactly a computable-separation problem, and its negative outcome is a
   resolution, not a failure.
4. **The non-bound-pair case cannot occur on the tail.** Under `E < 0` and `R' -> 0`, the inner
   energy limit is `E/M_in < 0`, so the pair is bound for all large `t`. The unbound case is
   confined to a finite prefix (section 4). This is a proof, not an assumption.
5. **The half-open verdict set.** The set of orbits with "clearance" is
   `{rho_inf > d} ∪ {rho_inf = d, G < 0}`; it is closed on one side only, so it is not
   semi-decidable from the inside at its boundary face (section 5). This matches P2.

## 1. Setting

`G = 1`. Bodies 1, 2 form the inner pair, body 3 is the third. `m = m1 + m2`, `M_in = m1 m2/m`,
`M_out = m m3/K`, `K = m + m3`, `nu = m1 m2/m^2`. The relative inner variables are `q = x2 - x1`,
`u = q'`, `r = |q|`, `eps = |u|^2/2 - m/r`, `s = q x u`, `A = u x s/m - q/r`, `a = m/(2|eps|)`,
`e = |A|`, `rho = a(1 - e)`. The outer variables are `Y = x3 - (m1 x1 + m2 x2)/m`, `R = |Y|`,
`N = Y/R`, `h = Y x Y'`. Total energy `E` and angular momentum `L = M_in s + M_out h` are conserved.

Hypotheses (the zero-speed escape from crossing time `t_c`, H1 to H5 of P3a):

- **H1.** `E < 0`.
- **H2.** `R(t) >= S0` for all `t >= t_c`, `R(t) -> infinity`, `R'(t) -> 0`.
- **H3.** `r(t_c) <= R(t_c)/4`.
- **H4.** `|s(t_c)| >= sigma > 0`.
- **H5.** The motion is a classical solution on `[t_c, inf)`.

Constants, computable from `(m1, m2, m3, E, |L|, sigma)` by the P3a formulas:
`a_max = m1 m2/|E|`, `H = (|L| + 2 M_in sqrt(m a_max))/M_out`, `c_eps = 10 m3 sqrt(m a_max)`,
`c_s = 19 m3 a_max^2`, `c_A = 38 m3 a_max^(3/2)/sqrt(m)`,
`S0 >= max{16 a_max, (8/3) m3 m/|E|, 8 H^2/K, (4 c_s/(3 sigma sqrt K))^(2/3)}`. Put
`a_hi = a_max`.

## 2. Part I. Effective limits and the limit binary (J-A)

**I.1 (P3a (b), (c)).** `R' > 0` and `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`, so
`R(t) = (9K/2)^(1/3) t^(2/3)(1 + O(t^(-2/3)))`. The constant is computable from the display in
P3a Step 3.

**I.2 (P3a (d), (f)).** The elements converge with the explicit rates of J-A:
`||s(t)| - |s_inf|| <= c_s (2/(3 sqrt K)) R(t)^(-3/2) =: E_s(t)`, and likewise for `eps`, `A`; and
`|N(t) - N_inf| <= 2 H K^(-1/2) R(t)^(-1/2) =: E_N(t)`. So `|s_inf|` is enclosed to any accuracy
by evaluating at a large `t`; the enclosure is effective once the P3a constant is written down.

**I.3 (new, checked).** `eps_inf = E/M_in`, hence `a_inf = m/(2|eps_inf|) = m1 m2/(2|E|)`. This is
`p3-limit-binary-rational-condition` A1; the algebra `a_inf = m1 m2/(2|E|)` is checked
(`the_limit_semi_major_axis_is_fixed_by_the_total_energy`). For a rational start, `E` lies in a
multiquadratic field of degree at most `2^3 = 8` over `Q`, so `a_inf` is a fixed algebraic number
of degree at most 8, computable to any accuracy. **`a_inf` does not depend on `|s_inf|`.**

**I.4 (new, checked).** With `S_inf = |s_inf|^2`,
`e_inf = sqrt(1 - S_inf/(m a_inf))` and `rho_inf = a_inf(1 - e_inf) = S_inf/(m(1 + e_inf))`
(P3a (e)). By H4/P3a (e), `e_inf >= e_min := sqrt(|E| sigma^2/(4 M_in m^2)) > 0`. On
`0 < e_inf <= 1` the map `w -> rho_inf(w) = a_inf(1 - sqrt(1 - w^2/(m a_inf)))` is monotone
increasing in `w = |s_inf|`; the two monotonicity steps (`w1^2 < w2^2` from `e1 > e2`, and
`a(1-e1) < a(1-e2)` from `e1 > e2`) are checked
(`the_limit_periapse_increases_with_the_limit_spin`, `the_periapse_falls_as_the_eccentricity_rises`).
The derivative identity is `d rho_inf/d(w^2) = 1/(2 m e_inf) > 0`.

**I.5 (new).** Explicit enclosure of `rho_inf`. Given rationals `w_lo <= |s_inf| <= w_hi` from
I.2, put `e_hi = sqrt(1 - w_lo^2/(m a_inf))`, `e_lo = sqrt(1 - w_hi^2/(m a_inf))`. Then
`rho_inf` lies in `[rho_lo, rho_hi] := [w_lo^2/(m(1 + e_hi)), w_hi^2/(m(1 + e_lo))]`. The Lipschitz
bound is `|rho_inf(w) - rho_inf(w')| <= (w + w')|w - w'| / (2 m e_min)`, so the enclosure has the
explicit rational width `<= (w_lo + w_hi) E_s(t) / (m e_min)`. **`rho_inf` is a computable real
with an explicit rational modulus.**

## 3. Part II. The separation decision (new)

**II.1.** Let `[rho_lo, rho_hi]` be the enclosure of I.5, `d > 0` rational.

- **Clearance.** If `rho_lo > d` then `rho_inf > d`. Take `delta = rho_lo - d > 0`; then
  `delta <= rho_inf - d`, and Part V runs the tail arithmetic. Checked
  (`separation_decides_the_clearance_case`).
- **Hit.** If `rho_hi < d` then `rho_inf < d`. Since `rho(t_k) -> rho_inf < d` along the periapse
  passages `t_k`, some passage has `rho(t_k) < d`; at that passage the true inner distance is
  `r(t_k) = rho(t_k) < d` (the apse identity of `p3-limit-periapse-equality` Lemma 1). This is a
  finite hit. Checked (`separation_decides_the_hit_case`).
- **Face.** If `rho_lo <= d <= rho_hi`, the enclosure does not decide the verdict. This is the
  equality face of Part III.

**II.2.** The three branches are decidable by rational comparison of `rho_lo`, `rho_hi`, `d`. The
only non-decidable input is the choice of `t` large enough that the enclosure misses `d` — and that
choice exists iff `rho_inf != d`.

## 4. Part III. The equality face (global arithmetic)

**III.1 (checked).** `rho_inf = d` iff `eps_inf d^2 + m d - S_inf/2 = 0` and `d < a_inf`
(`p3-limit-periapse-equality` (4.2)). Equivalently `S_inf = 2 m d + 2 eps_inf d^2 = 2 m d - 2|eps_inf| d^2`.

**III.2 (new, checked).** Under `rho_inf = d`: `e_inf = 1 - d/a_inf` and
`S_inf = m a_inf(1 - e_inf^2) = m d (2 - d/a_inf)`
(`the_equality_fixes_the_limit_spin`). So the equality is the **single scalar equation**
`|s_inf|^2 = S*^2 := m d (2 - d/a_inf)` on the computable real `|s_inf|`, with `S*^2` fixed by the
algebraic data `(d, a_inf)`. Circular is decided by the data alone: `e_inf = 0` iff `d = a_inf`
(`the_limit_is_circular_exactly_when_d_equals_the_semi_major_axis`,
`the_other_side_of_the_circular_test`).

**III.2b (the P2 interface).** That the orbit is a zero-speed departure at all — membership in the
set `W` of node P2, equivalently `Delta = 0` on the section family of note 16 — is the P2 question,
and is left to the P2 fleet (`c3-p2-s2-l1`, note 16 H16). This file takes H1-H5 as the P2
conclusion and states only its exact interface: given H1-H5, the P3 face is the second, independent
condition `|s_inf|^2 = m d (2 - d/a_inf)` of III.2. The two conditions are independent: III.2 uses
none of the P2 algebra, and P2 uses none of the P3 tail arithmetic.

**III.3.** On the face, the verdict is set by the first non-vanishing averaged drift of `rho` in the
tail. By `p3-limit-periapse-equality` sections 5 to 9, with the limit angles
`n_x = N_inf . e_hat`, `n_y = N_inf . y_hat`:

1. **Order `R^-3`.** `G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y`. If
   `G != 0`, then `rho(t) - d = -G (2/(3 sqrt(2K))) R(t)^(-3/2) (1 + o(1))`, uniformly in `t`.
   `G > 0`: `rho(t) < d` eventually, so the first later passage is a **hit**. `G < 0`:
   `rho(t) > d` for all large `t` and `rho -> d`: a **grazing floor**, strict for every `t`, infimum
   `d` not attained. The two sign rules are checked
   (`a_positive_leading_coefficient_forces_a_hit`, `a_negative_leading_coefficient_gives_a_grazing_floor`).
2. **Order `R^-2`.** `G = 0` iff `e_inf = 0` or `n_x = 0` or `n_y = 0` (J-E, section 9 of
   `p3-limit-periapse-equality`): the coefficient `D = (w . e_hat) n_y + n_x (w . y_hat)`,
   `w = h_inf x N_inf`. If `D != 0`, the same sign rule with `D` in place of `G`.
3. **Order `R^(-5/2)`.** If `G = D = 0`, the octupole and the next forcing. The coefficient is not
   derived for an escape (J-E). The order comparison `R^(-5/2) < R^(-2) < R^(-3/2)` for `R > 1` is
   checked (`the_higher_orders_are_smaller_in_the_tail`), so the first nonzero averaged term
   dominates the tail.
4. **`e_inf = 0` (J-F).** Here `d = a_inf`, `a` has no `R^-3` drift, and the periapse tail is a
   competition between `a - a_inf = O(R^-3)` and the forced eccentricity `e ~ R^(-5/2)` of `r6`.
   Not worked.

**III.4 (certifiability, new).** `G != 0` is decidable: by J-A an enclosure of `n_x n_y` (from an
enclosure of `N_inf` and of the apse direction `e_hat`, itself from `A_inf`) excludes `0`. `G = 0`
is a disjunction of equalities: `e_inf = 0` is decidable from the data (`d = a_inf`); `n_x = 0`,
`n_y = 0` are equalities on computable reals, decidable by separation when an enclosure excludes `0`,
undecided otherwise. So the verdict is decidable at the face **whenever the first non-vanishing
averaged coefficient is certified nonzero**, and it is not decidable from a finite enclosure when the
leading data straddle `0`.

**III.5 (the calibrated obstruction, J-G).** No finite enclosure decides `rho_inf = d`. Two orbits
with the same rational data and the same enclosure `[rho_lo, rho_hi] ∋ d` can have `rho_inf` on
opposite sides of `d`, and the two verdicts differ. Hence any **robust** (enclosure) method that is
sound and halts on every input must have a computable separation: a computable `phi` with
`|rho_inf - d| >= phi` whenever `rho_inf != d`. This is exactly `c3-p2-s2-l1` for the P2 threshold,
transferred to the scalar `S_inf` by III.2. With a separation the face is decidable (test
`|S_inf - S*^2| >= phi'`); without one it is not. **The P3 clearance verdict is decidable by a
robust method iff a computable separation exists.**

## 5. Part IV. The non-bound-pair case (new, proved)

**IV.1.** Under H1, H2, H5 the inner pair is **bound on the tail**. By the Jacobi split (J-B),

    M_in eps(t) = E - (M_out/2)|Y'(t)|^2 + m3 (m1/rho1(t) + m2/rho2(t)).

As `t -> infinity`, `|Y'| -> 0` (H2 with `|h| <= H`, `|Y'|^2 = R'^2 + |h|^2/R^2`) and
`rho_i >= R - r -> infinity`, so `M_in eps(t) -> E`. Since `E < 0` there is a finite `T0` with
`eps(t) <= -|E|/(2 M_in) < 0` for all `t >= T0`. Then `a(t) = m/(2|eps(t)|) <= a_max`
(`a_negative_inner_energy_gives_a_positive_semi_major_axis`), and
`e(t)^2 = 1 + 2 eps |s|^2/m^2 <= 1 - |E| sigma^2/(4 M_in m^2) < 1` (P3a (e)). So the pair is bound
for `t >= T0`. The sign `E/M_in < 0` is checked
(`the_total_energy_forces_a_bound_inner_pair_on_the_tail`).

**IV.2.** Hence the **non-bound-pair case cannot occur on the infinite tail**: `eps(t) < 0` for all
`t >= T0`. If `eps(t) >= 0` at some time it is only on the finite prefix `[t_c, T0]`. On that
compact arc the classical solution (H5) has no collision, so `min{r(t) : t in [t_c, T0]}` exists, and
whether it exceeds `d` is a finite check — supplied by `H_prefix`. **So the lemma's "non-bound-pair
case" is absorbed by the finite prefix, and the tail is always a bound-pair tail.** This also
discharges `H_conv`'s "the pair stays bound" clause of `p3-strict-limit-clearance` and `H_R` (= H2).

## 6. Part V. Assembly: the total clearance theorem

Recall `a_hi = a_max` and `S0 >= d + 2 a_hi` after raising `S0` (H2 allows it). Let
`T_tail = max(T0, 2K/delta)`.

**V.1 (clearance, `rho_inf > d`).** With `delta = rho_lo - d > 0` from II.1:

- For `t >= 2K/delta`, `K/t <= delta/2` (`the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta`).
- The osculating orbit passes through the true position, so `r(t) >= rho(t)` at every `t`; and
  `rho(t) >= rho_inf - K/t >= d + delta/2 > d` for `t >= T_tail`. This is
  `p3-strict-limit-clearance` steps 1 to 3, with `H_conv` now supplied by IV.1.
- The third body: `|x_k - x_i| >= R - r > S0 - 2 a_hi >= d` (`the_far_body_is_at_least_d_from_each_member`,
  using `R >= S0` and `r < 2a <= 2 a_hi`).
- With `H_prefix` on `[0, T_tail]`, every gap is `> d` on `[0, infinity)`
  (`the_levels_chain_into_one_floor`). Verdict: **CLEARANCE**, strict.

**V.2 (hit, `rho_inf < d`).** From II.1 some passage has `r(t_k) < d`. Verdict: **HIT**, at a finite
time. (The prefix is not needed; a single passage is a witness.)

**V.3 (equality, `rho_inf = d`, certified `G != 0`).**

- `G > 0`: `rho(t) < d` for all `t >= T0'`, so the first passage after `T0'` is a hit. Verdict:
  **HIT**.
- `G < 0`: `rho(t) > d` for all `t >= T0'` and `rho(t) -> d`; with `r(t) >= rho(t)` and `H_prefix`,
  every gap is `> d`, the infimum is `d`, and it is not attained. Verdict: **CLEARANCE (grazing,
  simple)** — the floor is met in the strict reading; a rule demanding `gap > d` uniformly is met,
  and the bound is sharp (never `gap >= d + eps`).

**V.4 (equality, `G = 0`).** Recompute at order `R^-2` (`D`), then `R^(-5/2)` (octupole); if the
first nonzero one is certified, V.3 applies with it; if `e_inf = 0`, J-F (r6) applies. If no
separation is available (III.5), the verdict is **not decidable** by a robust method. This is the
residual, not a gap in the case analysis: every input falls in exactly one of V.1 to V.4.

**V.5 (coverage).** V.1 covers `rho_inf > d`; V.2 covers `rho_inf < d`; V.3 and V.4 cover
`rho_inf = d`, split by the first non-vanishing coefficient. So the four cases cover every input, and
the verdict in each is a computed scalar (a sign) plus the prefix certificate and the far-gap
inequality. Non-bound pairs on the tail are excluded by IV.

## 7. The dichotomy

For a P-certified orbit the P3 clearance verdict is a function of the single computable real
`S_inf = |s_inf|^2` (all other quantities fixed by the data):

- `S_inf > S*^2` (`rho_inf > d`): clearance.
- `S_inf < S*^2`: hit.
- `S_inf = S*^2`: hit if the first certified averaged coefficient is positive, grazing clearance if
  it is negative, not decidable by a robust method if none can be separated.

**Positive half.** If a computable separation `phi` exists for `S_inf` against `S*^2`, the verdict is
decidable everywhere, and the cases above compute it.

**Negative half.** Without such a `phi`, no sound robust method decides the face (III.5). This is a
resolution of the "decide by separation" request: the request is exactly the existence of `phi`, and
the boundary face `S_inf = S*^2` is the obstruction. The same statement holds for P2 (`c3-p2-s2-l1`,
`c3-p2-s2-l6` Theorem R); P3 inherits it through the scalar `S_inf`.

## 8. Checks

`uv run chemlean three_bodies/leaves/b4-a-admission-p3-limit-clearance-total.chem.py` → ok (23
theorems; resting 6 on sorry, 17 on assumptions). `--sorries` lists exactly the six named steps: the
P3a limits and constants, H_avg, the prefix certificate, the two degenerate coefficients, the
circular-case forced eccentricity, and the computable-separation statement. No float run. The
dynamical limits (J-A), the remainder estimate (J-C), and the higher-order coefficients (J-E, J-F)
are not checked by the program; they are the `sorry`s.

## 9. What is not claimed

- No claim that a P-certified orbit exists for any rational start (P2 open). This file is
  conditional on H1-H5, i.e. on a zero-speed departure.
- No claim that `G != 0` holds for any start; only that it is decidable when it holds.
- No resolution of the equality face beyond the reduction to a computable separation (J-G).
- No new proof of H1-H5, H_avg, H_prefix, `D`, the octupole, or the forced eccentricity. Those are
  the seven `sorry`s.
- The `R^-3` element-error claim of the original task is corrected to `R^(-3/2)` (section 0.1).
