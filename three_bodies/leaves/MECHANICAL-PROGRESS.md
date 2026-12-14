# MECHANICAL-PROGRESS: K7 / K3 / K4 school, coordinator report

Status date 2026-12-13. Scope: the mechanical (calculus, derivative, rational) steps of the K7
direct clock, K3 margin and K4 dwell. The proof authoring beyond the four programs listed below
is left to the separate workflow; this file is the dependency-ordered handoff and audit record.
The four coordinator programs do not close K3, K4 or K7. A later Sonnet workflow independently
checked its exact micro-obligations: **12 strict micro-lemmas closed and 33 were parked after two
attempts**. A subsequent targeted Sonnet proof and independent review closed the unsquared K3
distance extraction, and the exact reciprocal-rate rewrite. Seven further shared-join
arithmetic/induction obligations passed independent review and fresh checks, bringing the mechanical
total to **21 strict micro-lemmas**. All 21 are listed
in `H-README.md`; their closure does not close a parent. The tool blockers named below are real,
and no conditional or reduced row is counted as strict.

## 1. New programs and their exact check results

All four run from `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/<file>
uv run chemlean --sorries three_bodies/leaves/<file>
uv run ruff check   three_bodies/leaves/<file>
uv run ruff format --check three_bodies/leaves/<file>
```

| program | chemlean | --sorries | ruff | format |
|---|---|---|---|---|
| `h5-k7-direct-derivative-identities.chem.py` | ok (16 theorems; 11 on assumptions) | ok, none | pass | pass |
| `h5-k7-correlation-bound.chem.py` | ok (7 theorems) | ok, none | pass | pass |
| `h5-k3-turn-margin.chem.py` | ok (7 theorems; 6 on assumptions) | ok, none | pass | pass |
| `h5-k4-dwell-and-count.chem.py` | ok (8 theorems; 8 on assumptions) | ok, none | pass | pass |

"On assumptions" means the theorem used `given(...)`; for the derivative file those givens are
the declared physical rates and the definitions the leaves already use. It does not mean an
unproved step was hidden.

## 2. The key reclassification

`change(formula, rates)` in `src/chemlean/prover.py` is an exact chain rule for a formula in
unknowns: a sum over names of the partial derivative times the declared rate, with the root rule
`(sqrt u)' = u'/(2 sqrt u)`. `show(change(f, rates) == displayed)` therefore checks a derivative
identity as a rational identity. The K7-MICRO-LEDGER marked the derivative rows BLOCKER because
it read `change` as only propagating a rate. It does check the identity; what it cannot supply is
that the declared rates are the *physical* rates. That is Newton's law H3', which the leaves
assume. So:

- K7-D01, D02, D03, D04, D05, D06, D07, the numerator of D09 and the D10 constants are checked
  as exact identities.
- K7-D08's derivative `E' = 0` is checked; "zero derivative on an interval is constant", and
  `E(0) = 0 => E = 0`, remain the mean-value/uniqueness join.
- K7-D09's `theta' = (X Z' - Z X')/e^2` and `theta' >= 0.478` still need the atan/trig
  derivative; the numerator and the rational lower bound are checked.
- K7-T02's Lagrange identity is checked; the mean-value step along the segment is not.

K3 and K4 have the same split, recorded in `K3-K4-MICRO-LEDGER.md`.

## 3. K7 dependency order (what is checked, and what each result feeds)

Dependencies flow down; each row is one micro-statement.

### 3.1 Newton's law and the safe-prefix rates (checked, conditional on H3')

| step | exact statement | checked by | feeds |
|---|---|---|---|
| D01 | `rho = 2/r - |u|^2`, `q'=u`, `u'=-q/r^3+T` => `rho' = -2 u.T` | `d01_rho_rate_is_minus_two_u_dot_T` | `rho'` bound 2.016 lambda; D09 |
| D02 | `y=q.u`, same rates => `y' = |u|^2 - 1/r + B`, `B=q.T` | `d02_y_rate_is_u_squared_minus_one_over_r_plus_B` | D05, D06 |
| D03 | `eps = |u|^2/2 - 1/r` => `eps' = u.T` | `d03_eps_rate_is_u_dot_T` | global-floor drift |
| D04 | `s=q x u`, `b=u x s - q/r` => `b' = T x s + u x (q x T)` | `d04_eccentricity_vector_rate` | D10 |
| A09 | `(fg)' = f'g+fg'`, `(f/g)' = (f'g-fg')/g^2` | `a09_product_and_quotient_rule` | D01-D07 |

Remaining join: `q'' = -q/r^3 + T` and `u = q'` are declared, not derived. That is the leaf's
H3' and the input-packet derivation, not a calculus gap.

### 3.2 Sundman clock (checked, conditional on dt/dtau = r)

| step | exact statement | checked by | feeds |
|---|---|---|---|
| D05 | `dt/dtau = r`, `r_t = y/r` => `r_tau = y` | `d05_sundman_radial_rate_is_y` | D06 |
| D06 | `r_tautau + r = 1 + f`, `f = (1-rho)r + rB`, from `rho r = 2 - U r` | `d06_regularised_oscillator` | direct oscillator |

Remaining join: the clock `dt/dtau = r` and its invertibility (K7-A14, IFT). The IFT is a
missing certificate; the algebra above does not need it.

### 3.3 Outer radius and angle (partly checked)

| step | exact statement | checked by | remaining |
|---|---|---|---|
| D07 | `R=|Y|`, `V=Y'`, `A=Y''` => `R'' = (|V|^2-R'^2)/R + Y.A/R` | `d07_radial_acceleration_identity`; the Cauchy consequence `R'' >= -|Y''|` is strict in `h5-mech-k7-d07b` | Integrating twice is A06 |
| T02 | `(W.V)^2 <= |W|^2|V|^2` (plane and space) | `t02_lagrange_identity_plane`, `t02_lagrange_identity_space` | the MVT along the segment is A13 |
| D08 | `w''+w=0`, `E=(w')^2+w^2` => `E'=0` | `d08_oscillator_energy_has_zero_derivative` | constant/zero needs A11,A12 |
| D09 | `X=1-rho r`, `Z=l y`, `l'=rho'/(2l)`, `rho r=2-Ur` => `X Z'-Z X' = l e^2/r + X l B + X l' y + Z rho' r` | `d09_angle_numerator_identity` | `theta' = (XZ'-ZX')/e^2` needs the atan/trig derivative (A15) |
| D09b | `l >= 9929/10000`, `0<r<=2.04`, `|rem|<=8 lambda` => `theta' >= 0.478` | `d09_theta_rate_is_above_478` with `l_lower_bound_from_rho` | `|rem|<=8 lambda` is checked in lifted-hit |
| N01b | `(1-x)^{3/2} >= 1 - 3x/2` on `[0,1]` | `a_max_convexity_bound` | the `a = 1-rho^{3/2} <= A_MAX` step |
| D10 | `2*2.04*1.008 <= 4.113`, `4.113*7 = 28.791` | `d10_eccentricity_drift_constants` | the norm bound behind `|b'|` is A13 |

### 3.4 The correlation bound and the eight integral sorries

`h5-k7-correlation-bound.chem.py`, 7 theorems, **no assumptions**. Exact check output:
`t_m <= 6.5275 < 6.53 (exact 6.52749455), 6.5170 stale`.

| step | exact statement | checked by |
|---|---|---|
| N04a | `j_s <= 4.5145`, `j_t <= 6.3652`, `j_v <= 18.058` | `sharp_symbol_bounds` |
| N04b | `I = c1 j_s + c2 j_t + c3 j_v <= 4.6717`, `|M1| = 4.113 I lambda <= 19.22 lambda` | `correlation_bound_is_sharp` |
| N05a | `t_m < 6.5275` | `turn_time_is_below_6_5275` |
| N05b | `t_m < 6.53` | `turn_time_is_below_6_53` |
| N05c | `t_m > 6.5274` (digits pinned) | `turn_time_is_above_6_5274` |
| N05d | `t_m > 6.5170`, so the task's value is stale, not a bound | `stale_6_5170_is_not_an_upper_bound` |
| N05e | the product of suprema `4.113*(2.077206*4) = 0.03417` exceeds `0.01922`, so the correlation is needed | `product_of_suprema_is_too_loose` |

**The eight integral sorries (and the other three) are not closed.** They are, exactly:

| id | statement | source |
|---|---|---|
| I06 | `int_0^{2pi} (1-e cos t) dt = 2 pi` | lifted-hit `sorry_integral_of_u_over_a_turn` |
| I07 | `int_0^{2pi} (1-e cos t)^2 dt = pi(2+e^2)` | `..._u_squared_...` |
| I08 | `int_0^{2pi} (1-e cos t)^3 dt = pi(2+3e^2)` | `..._u_cubed_...` |
| I02 | `int_0^{2pi} |sin t| dt = 4`, and `<= 4` on a subinterval | `..._abs_sin_...` |
| I03 | `int_0^{2pi} |cos t| dt = 4`, `int_0^{2pi} cos t dt = 0` | `..._abs_cos_...` |
| I09 | `int_W cos t |sin t| dt = -(1/2) sin(theta0)|sin(theta0)|` | `..._cos_times_abs_sin` |
| I10 | `int_0^{2pi} cos^2 t |sin t| dt = 4/3` | `..._cos_squared_times_abs_sin` |
| I11 | `int_W cos^2 t dt <= pi + 1/4` for `|W| < 2pi` | `..._cos_squared_over_a_period` |
| I14 | `int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt` (by parts, zero boundary) | `sorry_integration_by_parts_for_M1` |
| I13 | substitution `t <-> theta` and periodicity of the majorant | `sorry_change_of_variables_angle_time` |
| A17 | a continuous lift of the angle of a nonvanishing continuous vector | `sorry_lifted_angle_is_globally_defined` |

The smallest missing rule for all of them is one **definite-integral certificate**: a term
former `int_a^b f`, with the fundamental theorem in both directions, named bounds, integration
by parts, substitution, periodicity and the trig derivative. chemlean provably has none
(`no-integral-rule`), so these stay open at the tool boundary. The correlation arithmetic above
is the exact statement that these eleven facts suffice for `t_m <= 6.5275 < 6.53`.

### 3.5 Other K7 rows

- T06 (the logical repair) is structural and already machine-checked: the `tau1 = min(T*, 2pi)`
  device in `direct-sundman-oscillator` s.9 and `clock_must_reach_a_full_turn`. No new work.
- A01-A04, A05-A08, A11-A20 remain the analysis base: EVT/IVT/continuity, FTC/Leibniz/Fubini,
  MVT, IFT, trig circle, `pi < 3.1416`, ODE existence. Each is a named missing certificate, not
  a gap found in the three-body argument.

## 4. K3 dependency order (summary; full table in K3-K4-MICRO-LEDGER.md)

Checked in `h5-k3-turn-margin.chem.py`:

| step | exact statement | checked by |
|---|---|---|
| F1 | `E = E_pair + (f/2)|Y'|^2 - W`, `u = E_pair - E` => `u = W - (f/2)|Y'|^2` | `f1_jacobi_margin_split` |
| F2a | `R^2=|Y|^2`, `r^2=|q|^2`, `|Y.q|<=Rr`, `|alpha|<=1` => `|Y+alpha q|^2 <= (R+r)^2` | `f2_distance_upper_squared` |
| F5 | `d_i,d_j <= R+r`, positive masses => `m_i/d_i+m_j/d_j >= (m_i+m_j)/(R+r)` | `f5_potential_lower_bound` |
| K | `f h^2/R^3 <= B/(R-r)^2` => `f h^2/(2R^2) <= B R/(2(R-r)^2)` | `k_turn_kinetic_upper_bound` |
| A | `8/9 - 32/49 = 104/441` | `a3_margin_constant_is_104_over_441` |
| turn | `R'=0`, `h=R|V|` => `R'' = h^2/R^3 + Yhat.Y''/R` | `radial_acceleration_at_a_turn` |
| B | `u(R-r)<=B`, `u>=u*>0`, `R>r` => `R-r <= B/u*` | `direction_b_radius_excess` |

Remaining joins: the centre-frame split (F1's derivation), confinement `r <= P/e` (read from m0),
the turn convention, and H. Both squared sides and the unsquared extraction are strict in
`h5-mech-k3-f2-lower` and `h5-mech-k3-f2-unsquared`.

## 5. K4 dependency order (summary; full table in K3-K4-MICRO-LEDGER.md)

Checked in `h5-k4-dwell-and-count.chem.py`:

| step | exact statement | checked by |
|---|---|---|
| dwell | `f2-f1 <= 2V(t2-t1)` (MVT, given), `f2-f1 >= (h-1)d` => `t2-t1 >= (h-1)d/(2V)` | `dwell_from_mean_value` |
| tau | `2V tau = (h-1)d`, `V>0` => `tau = (h-1)d/(2V)` | `tau_is_the_dwell_time` |
| speed | `mu v^2/2 <= T`, `Td<S`, `V^2 mu d=2S` => `v^2<V^2` | `gap_speed_is_below_V` |
| count | `t_1>=0`, `t_{n+1}=t_n+tau`, `tau>=0` => `(n-1)tau <= t_n`, every n | `nth_change_is_after_n_minus_one_dwells` (`repeats`) |
| count' | `t >= t1+(k-1)tau`, `t1>=0` => `(k-1)tau <= t` | `..._explicit` |
| count'' | `(N-1)tau <= T`, `tau>0` => `N <= 1+T/tau` | `count_bound_is_one_plus_T_over_tau` |
| B3 | `u'=u-eps`, `s'=s+eps`, `eps>=0`, partial sums `<=S`, `u0>S` => `u>=u0-s>0`, every n | `summable_loss_keeps_the_margin_for_every_number_of_changes` (`repeats`) |
| B3' | `u>=u0-s`, `s<=S`, `u0>S` => `u>0` | `summable_loss_leaves_a_positive_margin` |

Remaining: the mean-value inequality (the one missing analytic rule for the dwell), the kinetic
Lagrange split (read), the switch-condition bookkeeping, and the open case (A) on 183 ungated
levels / one-gated levels and case (B) at B5/B6.

## 6. Isolated certificate blockers (not proposed as rules)

1. **Definite-integral certificate** (FTC both ways, named bounds, by parts, substitution,
   periodicity, trig derivative). Covers K7-A05-A08, I01-I18, T01, T05, and the eleven
   lifted-hit sorries. This is the sole blocker for the lifted branch beyond its checked
   arithmetic.
2. **Mean-value / mean-value-inequality certificate** (scalar and vector). Covers K7-A11-A13,
   K7-D07's inequality, K7-T02's segment step, K4-05, and the Lipschitz steps K4-02/K4-04.
3. **Norm/square-root extraction: RESOLVED without a new certificate.**
   `h5-mech-k3-f2-unsquared` proves `R-r <= d <= R+r` directly from the squared coordinate identity
   and nonnegativity. Independent review returned sound and strict; no square-root rule is needed.
4. **IFT / monotone-inverse certificate** for the Sundman clock. Covers K7-A14, D05's
   invertibility, T06.
5. **Continuity/EVT/IVT certificate.** Covers K7-A01-A04, T01, T05.
6. **Trig-circle certificate** (derivatives, Pythagoras, addition, period, every unit vector is
   `(cos,sin)`, `pi < 3.1416`). Covers K7-A15-A19, D09's atan step, T03, N08.
7. **ODE existence/uniqueness certificate (H3).** Covers K7-A20, D08's constant/zero step, I15,
   T04.
8. **Gate H1 and level table H2** for K4-08. Read, not derived; K4's open cases do not depend on
   closing them.

## 7. Workflow result and parked rows

The completed Sonnet workflow closed 12 exact obligations with independent rechecks. The targeted
unsquared K3 proof adds a thirteenth and the exact reciprocal-rate rewrite adds a fourteenth. All
14 mechanical rows are in `H-README.md`; do not recount author-only `strict_closed` claims.

After a proof, an independent check, and where needed one repair and recheck, 32 rows remained
non-strict and are **parked**, not open invitations for another identical extraction round. The
former `return-inv` row is no longer parked: `h6-rewrite-k3-k7-return-inv` proves its exact
pointwise consumer statement with the parent's own bounds, and independent review returned
`strict_closed=true`.

- K7: `i06a`, `i07a`, `i08a`, `i02a`, `i03a`, `i09a`, `i10a`, `i11a`, `i01a`, `a05`, `a06`,
  `a07`, `a11`, `a15`, `d08u`, `i12`, `i13`, `i14`.
- K3/K7: `d08-uniq`, `i06`, `i02-i12`, `i18`, `i14`, `i13`.
- K4: `lc-01`, `lc-02`, `lc-03`, `sa-01`, `sa-03`, `sa-04`, `lc-04`.

Their verdicts identify the missing analytic rule or remaining mathematical dependency. In
particular, do not generate more definite-integral/FTC leaves: that blocker belongs in a chemlean
pull request with certificates, tests and an ADR. Reopen a parked row only with a genuinely new
proof route or a newly available sound rule.

### Nearest-parent ranking

A separate read-only Sonnet audit ranked every finite-child H parent it could justify. The five
nearest clean parents are `i01a`, `i06a`, `i07a`, `i08a` and `i11a`; each needs exactly the same
two non-strict children, **A06 (FTC2)** and **A15 (symbolic trigonometry)**. Their explicit
antiderivative and endpoint arithmetic is already checked. No broad H core has a comparably short
complete child set without hiding further structural inputs. Therefore these five are gated on
the rule-avoidance screen of A06/A15, not on another indiscriminate proof fleet. Only an exact
flagged route earns several focused attempts and a parent assembly review.

The rule-avoidance screen returned **flagged=false for both A06 and A15**. A06 needs a genuine
definite-integral/FTC2 rule (or an equally missing mean-value theorem); antiderivative arithmetic
does not discharge it. A15 needs exact symbolic-angle/trigonometric objects that the current
language cannot express; declared abstract rates or finite rational `turn` cases are not the
claim. Thus a chemlean PR with certificates, tests and an ADR is the only remaining route to the
five parents. No local axiom or weakened restatement is permitted. The separate `return-inv` row
was proved by the flagged positive-algebra route and independently rechecked as strict. It does
not unblock A06, A15 or the downstream integral change of variables.

## 8. Integration review (high level)

- The four programs are independent of the six direct leaves and of each other except by the
  shared constants and definitions; they import nothing. This is deliberate: each can be
  reviewed and run alone.
- No old leaf, the general theorem, or any other worktree was edited. The only files touched are
  the four new `h5-*` programs, `K7-MICRO-LEDGER.md`, `K3-K4-MICRO-LEDGER.md`, and this report.
- No `sorry` was removed or added; `--sorries` is empty on all four programs because they close
  what they claim and take the physical law as an explicit `given`. The eleven lifted-hit
  sorries remain in `h4-k7-clock-lifted-hit.chem.py`, untouched.
- Strict closure is **not** claimed. The derivative identities are conditional on the declared
  rates, the correlation arithmetic is unconditional only given the eleven integral facts, and
  none of the four programs is a closure of K7, K3 or K4. Independent review of these four files
  is the next step before any row is marked closed.
