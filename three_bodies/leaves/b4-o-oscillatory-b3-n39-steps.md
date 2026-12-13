# b4-o-oscillatory-b3-n39-steps: the eight note-39 steps, one at a time

Serves `r2-g8-o` (node **O3**). Covers the inventory residual **o-oscillatory-r30** (the eight n39
steps). Program: `b4-o-oscillatory-b3-n39-steps.chem.py`.

The sibling leaf [r2-g8-o-n39-explicit-const](r2-g8-o-n39-explicit-const.md) proves the note-39
estimate-1 constant `C` and leaves **eight named `sorry`s**. This leaf takes those eight, one at a
time. It is the "close the eight n39 steps" deliverable of group `o-oscillatory`, not a new route
to `C`.

Status: **proved-conditional.** Against the previous attempt this leaf **fully closes two of the
eight steps, closes the hard half of a third, and cuts the named `sorry`s from the sibling's eight
to six**:

| step | previous attempt | this leaf |
| --- | --- | --- |
| (S5) two-by-two Gronwall comparison | scalar reduction closed, comparison principle a `sorry` | **CLOSED by chemlean's own `gronwall` rule** on the actual system |
| (S2) Kepler flow derivative constants | value unshown, one `sorry` (`kepler_flow_derivative_constants`) | **CLOSED modulo J-E**, with explicit rationals `10^700, 110, 10^1400, 10^703, 9` |
| (S1) leg a priori bounds | continuity bootstrap a `sorry` | h/g circle **CLOSED by angular-momentum conservation**; time tail reduces to *(S6)*, confinement to *(S3)*, and the elementary hand steps (a3), (a4) stay hand analysis |
| (S6) `pi/2` integral | `sorry` | obstruction named (no integration rule) |
| (S7) `Psi*` energy identity | `sorry` | obstruction named (no integration rule) |
| (S8) time reversal | `sorry` | obstruction named (no flow-symmetry rule) |
| (S3) inner-leg confinement | `sorry` | genuine analysis gap (sharpened: (S1) now reduces to it) |
| (S4) `beta` is `C^1` across zero | `sorry` | genuine analysis gap |

No step is weakened, no case is dropped, no refuted claim is treated as closed. Three closed steps
rest on standard joins only; six `sorry`s name exactly what is still missing.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| [r2-g8-o-n39-explicit-const](r2-g8-o-n39-explicit-const.md) | **read** in full. Its eight `sorry`s are the objects of this leaf; its numbering (S1..S8) is reused. |
| [b4-o-oscillatory-cycle-n39](b4-o-oscillatory-cycle-n39.md) | **read** in full. Its variable-coefficient replacement of `2^171` is reused; its (S5)/(S8) reductions are superseded here. |
| [a5-kepler-state-table](a5-kepler-state-table.md) | **read** (section 2). Theorem 1 checks `L = n (q x u) + f (Y x V)` exactly; that is the conservation law (S1) now uses. |
| `notes/39-b-reentry.md` | **read** (sections 1, 2, the two estimates (1)). The statement of estimate 1. |
| `notes/38-b-critical-time.md` | **read** (sections 1 to 4). (S4) is note 38 section 4; the leg bounds of (S1) are note 38 section 2. |
| [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) | **read** (sections 1, 2, 5, 6). `grad_q Psi* = T`, the split potential, the tidal norms. |
| [r2-g8-o-lam-boxes](r2-g8-o-lam-boxes.md) | **read** (sections 0, 1, interface note). The consumer of `C`. |
| Moore, *Interval Analysis*; Hartman / Coddington–Levinson | **quoted**, not opened. Only interval arithmetic and C^1 dependence on initial data are used, both below as joins. Nothing rests on a page of either. |

Hand joins (no program checks them; `[name]` is the program theorem that checks the surrounding
scalar algebra):

* **J-A.** The chain rule on the split potential: `grad_q Psi* = T`, `[tidal_matches_the_gradient_scalar_factors]`.
* **J-B.** Angular-momentum conservation `f (Y x V) = L - n (q x u)` (checked in a5 theorem 1) and
  the triangle inequality `|L - n s| <= |L| + n|s|`, `[h_closes_by_angular_momentum_conservation]`.
* **J-C.** Reversibility is the time-reversal symmetry of a second-order ODE whose forces depend on
  positions only (an elementary one-line argument), `[time_reversal_of_the_leg]`.
* **J-D.** Interval / validated arithmetic is sound; the program uses exact fractions and chemlean's
  own bounded `exp`, `sqrt`, `pi` only.
* **J-E.** C^1 dependence of the Kepler flow on the initial state: `D_y Phi_t` is the fundamental
  matrix of `Y' = DF(Phi) Y`, and `D_y^2 Phi` is the second variation `Z' = DF(Phi) Z + D^2F[Y,Y]`,
  bounded by the Duhamel / variation-of-constants formula `|Z(t)| <= int_0^t e^(L(t-s)) ||D^2F||
  e^(2Ls) ds`. Standard ODE differentiability. (The first variation is chemlean-proved in
  `[variational_gronwall_bound]`; only the identity and the second-variation Duhamel step are joins.)
* **J-F.** Kepler's third law: the period `P(I) = 2 pi kappa / (2|I|)^(3/2)`, and `|omega'(I)| =
  3 (2|I|)^(1/2)/kappa`.

No float run is used anywhere. No chemlean rule was changed. Nothing rests on a paper.

## 0. Setting

Units `G m_tot = 1`; masses `m1, m2, m3`; `mu = m3`, `kappa = m1 + m2 = 1 - mu`; inner specific
energy `I = |u|^2/2 - kappa/|q| < 0`; outer section at `R = S`; `Y = S xi`, `V = zeta/sqrt(S)`,
`h = xi ^ zeta`, `b = |Y x V|`. The sibling's outer angular momentum is `b`, its inner spin is
`s = q ^ u`, and the total is `L = n s + f b` in the vector form of a5 theorem 1. The sibling
r2-g8-o-n39-explicit-const leaves eight named `sorry`s (S1..S8), the eight steps taken below.

## 1. (S5) The two-by-two Gronwall comparison — CLOSED

**Claim.** For `u' = w`, `w' <= a u + c` with `a = lam^2`, `c >= 0`, and `u, w >= 0`, the solution is
dominated by the linear solution: `u <= U`, `w <= W`.

**Closed.** The comparison is chemlean's own `gronwall` rule, applied to the **actual** system.
Put `G = lam u + w` and let `wd` be the real `w'`. Then the program's rate list is
`(u, w), (w, wd), (t, 1)`, and the inequality `wd <= lam^2 u + c` is carried as `throughout`. So

    G' = lam w + wd <= lam w + lam^2 u + c = lam (lam u + w) + c = lam G + c,

and `[gronwall_comparison_two_by_two]` certifies `G < G0 E + W`, `E' = lam E`, `W' = c E`. Then
`[comparison_gives_u_and_w_bounds]` gives `u < (G0 E + W)/lam` and `w < G0 E + W`, because
`u, w >= 0` makes `lam u <= G` and `w <= G`. Both theorems are proved by exact algebra and
chemlean's `gronwall` rule; **no extra assumption is made and no textbook comparison principle is
quoted.** The one `given` is the comparison's own hypothesis `wd <= lam^2 u + c`; it is counted among
the nine theorems resting on assumptions in section 10.

**Why this is different from the previous attempt.** The previous program applied `gronwall` to the
*dominating equality system* `w' = lam^2 u + c` and left "the actual `<=`-system is dominated" as the
`sorry` `gronwall_comparison_two_by_two`. Here the `gronwall` call itself takes the real `w'` as an
unknown and the domination as its hypothesis, so the domination is **proved**, not assumed. The
step is now fully inside chemlean.

`[comparison_dominating_solution_is_cosh]` also checks the closed-form dominating solution
`U = U0 cosh(lam s) + (W0/lam) sinh(lam s) + (c/lam^2)(cosh(lam s) - 1)` by its two algebraic
cancellations `lam^2 (c/lam^2) = c`, `lam^2 (W0/lam) = lam W0`.

## 2. (S2) The Kepler flow derivative constants — CLOSED modulo J-E, with explicit rationals

**Claim.** On the compact set `K = { y : I in [I_lo, I_hi], I_hi < 0, pericentre >= d/2 }`, the
unforced Kepler flow `Phi(theta, y)` through a fraction `theta` of the period has finite
`kappa_0 >= ||D_y Phi||`, `kappa_1 >= |d_theta Phi|`, `kappa_2 >= ||D_y^2 Phi||`,
`kappa_3 >= ||d_theta D_y Phi||`, `omega_1 >= |omega'(I)|`.

**Closed modulo J-E.** For the explicit instance

    kappa = 1/2,   I in [-1, -1/2]  (so |I| in [1/2, 1]),   d = 1/4,

the program proves the following exact rational bounds:

| constant | bound | how |
| --- | --- | --- |
| `L >= ||DF||` | `512` | `max(1, 16 kappa/d^3)`; on `K`, `|q| >= d/2` gives `||DF|| = 2 kappa/|q|^3 <= 16 kappa/d^3` |
| `P_max` | `<= 22/7` | `2 pi kappa/(2|I_hi|)^(3/2)` with `pi < 22/7`: `[kappa0...]` uses pi's own bound; J-F |
| `||D^2F||` | `<= 36864` | `18 kappa/(d/2)^4` (the operator norm of `D^2(q/|q|^3)` scaled by `kappa`) |
| `kappa_0` | `<= 10^700` | `e^(P_max L) <= e^(11264/7) < 10^700`, `[kappa0_is_below_ten_to_700]` |
| `kappa_1` | `<= 110` | `|F|_max P_max <= (2 sqrt 2 + 32)(22/7) < 110`, `[kappa1_is_below_110]` |
| `kappa_2` | `<= 10^1400` | `(36864/512) e^(2 P_max L) = 72 e^(22528/7) < 10^1400`, `[kappa2_is_below_ten_to_1400]` |
| `kappa_3` | `<= 10^703` | `P_max L e^(P_max L) = (11264/7) e^(11264/7) < 10^703`, `[kappa3_is_below_ten_to_703]` |
| `omega_1` | `<= 9` | `6 sqrt 2 < 9`, `[omega1_is_below_nine]` |

**The variational Gronwall is itself chemlean's `gronwall` rule.** `[variational_gronwall_bound]`
applies it to the scalar `V = |Y|^2`: with the real derivative `dV <= 2 L V` carried as
`throughout`, chemlean certifies `V < V0 e^(2 L t)`, i.e. `|Y(t)| < e^(L t) |Y(0)|`. This is exactly
the previous attempt's J-E join, now a proved theorem. What remains is only the identification
`D_y Phi_t = Y(t)` (C^1 dependence on the initial state), which is J-E. `[kepler_flow_derivative_constants]`
records the reduction; `[kepler_instance_scale_constants]` checks `L = 512`, `||D^2F||` coefficient
`36864`, the `kappa_2` prefactor `72`, and the exponents `11264/7`, `22528/7`.

**Why this is different.** The sibling's `kepler_flow_derivative_constants` was a single `sorry`
("explicit bounds for the derivatives of the unforced Kepler flow through a fraction theta of the
period on K"). Here the evaluation is done with chemlean's own `exp`, and the Gronwall underneath is
proved, so only the definitional identification remains.

## 3. (S1) The leg a priori bounds — h/g circle CLOSED; time tail reduces to (S6)

**Claim (sibling section 4).** On the leg `[0, T]` of an admitted state with `S >= S_*`,

    r >= 1,  |h| <= h_hi,  |g - 1| <= gamma <= 1/25,  2(1-gamma)(1/r - 1/M) <= p^2 <= 2(1+gamma)(1/r - 1/M),

with `h_hi = (b_hi + 1) S^(-1/2)`, `gamma = h_hi^2 + 12 rho_q^2 S^-2`, and the tail integrals
`int r^(-j) dtau <= I_j = (3/4)/(j - 3/2) + (6/5) 16^j`.

**The h/g circle is CLOSED by conservation.** The previous attempt (and the sibling) closed `|h|`
by a continuity bootstrap: `|h(t)| <= |h_0| + int r|W|`. That bootstrap is unnecessary. Angular
momentum is exactly conserved, `f (Y x V) = L - n (q x u)` (a5 theorem 1, re-read), so by the
triangle inequality

    |Y x V| <= (|L| + n s_hi)/f =: b_hi,   and then   |h| = |Y x V|/sqrt(S) <= b_hi/sqrt(S) <= h_hi,

for **every** time on the leg at once — no integral, no continuity, no growth term.
`[h_closes_by_angular_momentum_conservation]` proves the scalar step; the two inputs are the
conservation law (J-B) and the spin floor `s = |q x u| <= rho_q u_hi =: s_hi`, itself exact from
`|q| <= rho_q` and `|u| < sqrt(2 kappa/d)` (`[spin_is_below_s_hi]`, `[speed_is_below_the_energy_ceiling]`).
So the circle `(a2) <-> (a9)` of the sibling **does not close by continuity — it is broken by
conservation.** The only input it now needs beyond conservation is `|q| <= rho_q`, i.e. **(S3)**.

**What remains of (S1).** The scalar content is closed: `[radial_speed_floor_on_the_inner_region]`
(`2*(24/25)*(15/16) = 9/5`), `[barrier_inequality_at_nine_quarters]` (`538/800 > 0`), and
`[integral_constants]` (the four exact `I_j`). Two of the sibling's steps are not scalar algebra but
elementary hand analysis and stay hand analysis: **(a3)** `p^2/2 = int_r^M g(s)/s^2 ds`, which is an
ODE integration of `d(p^2/2) = -g dr/r^2`, and **(a4)** `|zeta|^2 = p^2 + |h|^2/r^2 <= (9/4)/r`. The
one remaining `sorry`, `[leg_tail_integrals_need_the_radial_clock]`, is the bound
`int r^(-j) dtau <= I_j` and the duration `tau(r) <= 77 r^(3/2)`. Both rest on `int dr/p` with
`p^2 = 2(1/r - 1/M)`, i.e. the substitution `r = M sigma` and
`int_{1/16}^1 sqrt(sigma/(1-sigma)) dsigma` — **the same improper integral as (S6).** So (S1)
reduces to **(S6)** for its time tail, to **(S3)** for its confinement input, and to these
elementary hand steps; it is not a new gap.

## 4. (S6) The `pi/2` integral — obstruction named

**Claim.** `int_0^1 sqrt(s/(1-s)) ds = pi/2`.

The substitution `s = u^2/(1+u^2)` gives `ds = 2u/(1+u^2)^2 du` and `sqrt(s/(1-s)) = u`, and the
integrand identity `2u^2/(1+u^2)^2 = 1/(1+u^2) - (1-u^2)/(1+u^2)^2` reduces to
`2u^2 = (1+u^2) - (1-u^2)`, all exact (`[kepler_clock_integrand_substitution]`). The antiderivative
pieces `d/du[u/(1+u^2)] = (1-u^2)/(1+u^2)^2` are exact, and chemlean bounds `157/100 < pi/2 < 22/7`
(`[kepler_clock_antiderivative_pieces]`).

**Obstruction (precise).** `[beta_integral_is_half_pi]` is the improper-integral / FTC step and
`lim arctan u = pi/2`. Chemlean has **no integration or limit rule**, and the exact value `pi/2` is
transcendental, so **no algebraic identity can replace this step** — only a new rule could. The
smallest such rule would be a `derivative_integral` step (`int_a^b F' = F(b) - F(a)` on a smooth
segment). This is the same obstruction as (S7).

## 5. (S7) The `Psi*` energy identity — obstruction named

**Claim.** With `Phi(q,Y) = m3 [ phi(Y - l2 q)/l2 + phi(Y + l1 q)/l1 ]`, `phi(z) = 1/|z|`,
`grad_q Phi = T`, and `Psi*(q,Y) = int_0^1 T(t q, Y) . q dt = Phi(q,Y) - Phi(0,Y)`, giving
`E = n (I - Psi*) + f B_phys`.

The gradient identity is the chain rule with `grad phi = -F`: the mass factors cancel exactly
(`[tidal_matches_the_gradient_scalar_factors]`), and the two chain-rule coefficients are `-1` and
`+1` (`[psi_star_integrand_is_a_full_derivative]`). So the integrand of `Psi*` is a **full
derivative** in `t`.

**Obstruction (precise).** `[psi_star_energy_identity]` is the FTC on the smooth segment
`t -> Phi(t q, Y)`: `int_0^1 (d/dt) Phi(t q, Y) dt = Phi(q,Y) - Phi(0,Y)`. Chemlean has no
integration rule, so there is nothing to apply. Same missing rule as (S6).

## 6. (S8) Time reversal — obstruction named

**Claim.** The incoming leg of the section is the outgoing leg of the time-reversed flow
`(q,u,Y,V) -> (q,-u,Y,-V)`, and `1 - x^2/2` and `beta = -F` are unchanged.

The scalar invariance `1 - (-x)^2/2 = 1 - x^2/2` is exact (`[reversal_keeps_the_binding]`).

**Obstruction (precise).** `[time_reversal_of_the_leg]` is the structural statement. If
`q'' = F(q)` with `F` position-only, then `r(t) = q(-t)` satisfies `r''(t) = F(r(t))`, so `r` solves
the same equation — a one-line hand argument. Chemlean has **no rule for the ODE flow**, so it
cannot even state this. This is a genuine read-join (J-C), not a gap in the mathematics.

## 7. (S3) Inner-leg confinement — genuine analysis gap (sharpened)

**Claim.** On the whole leg `|q| <= rho_q = kappa/|I|_min` and `y(t) in K`; and gaps `>= d` over a
leg of many periods give an osculating pericentre `>= d/2`.

**Gap (precise).** Two parts: (i) the two-body apoapsis bound `|q| <= kappa/|I|` for the *perturbed*
pair (the osculating elements stay in `K`); (ii) the uniform gap-floor-to-pericentre implication
over a long excursion (an osculating pericentre below `d/2` would bring the pair within `d/2 < d`).
Both are genuine ODE/dynamical statements, not scalar. `[inner_leg_stays_in_the_kepler_set]`.

**Sharpened role.** With section 3, `(S1)`'s h-closure now **reduces to (S3)**: it needs only
`|q| <= rho_q`. So (S3) is the last obstacle beneath the leg bounds.

## 8. (S4) `beta` is `C^1` across `beta = 0` — genuine analysis gap

**Claim (note 38 section 4).** The smooth-cutoff work integral is `C^1` locally at every input, so
the map `(E, x, w, theta) -> (E, beta, Z, theta)` extends `C^1` to `beta = 0` and the covector
there is the limit of the estimate at `beta > 0`.

**Gap (precise).** `[beta_is_C1_across_zero]`: the uniform `C^1` convergence in the state, uniform
in `S`. This is the hand analysis of note 38 section 4 (read). Chemlean has no differentiation or
limit rule. Genuine analysis gap.

## 9. The explicit constant `C`, and the assembly

Keeping the sibling's assembly with the b3 replacement of `2^171`
(`[variable_coefficient_exponent_bound]`, `[exponents_of_the_five_terms]`,
`[the_five_terms_sum_to_C_over_root_S]`):

    C(E, L, d) = b_hi + 12 rho_q^2 K_zeta I_{13/4} + 72 rho_q K_xi I_{9/4} + 2808 rho_q K_y I_3
                 + (25/2) rho_q^2 (b_hi + 1) (K_zeta + K_xi (b_hi + 1)),

with `b_hi = (|L| + n s_hi)/f`, `rho_q = kappa/|I|_min`, `K_y = 2[2 kappa_0 + omega_1 (iota+1)(kappa_1 + kappa_3)]`,
`iota = u_hi + kappa/d^2`. **With the (S2) numbers of section 2 (`kappa_0 = 10^700`,
`kappa_1 = 110`, `kappa_2 = 10^1400`, `kappa_3 = 10^703`, `omega_1 = 9`), every symbol in `C` is
an explicit rational except `b_hi = (|L| + n s_hi)/f`, which stays a function of the free `|L|`** for
the instance `kappa = 1/2, I in [-1,-1/2], d = 1/4`. So `C` is a rational-valued function of
`(E, L, d)` — a checked rational once `|L|` is fixed — not a single rational. The value is
astronomically large but it is a checked expression, not a computability witness. `S_0 = S_*` is the
least `S` satisfying (H4), (S-g), (S-d), (S-f), (S-I), (S-y) of the sibling; every condition is
monotone in `S`, so `S_*` and the admitted box `D` are explicit rationals once the (S2) numbers are
fixed.

## 10. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-b3-n39-steps.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b3-n39-steps.chem.py
```

Exact results: `not finished (31 theorems; resting 6 on sorry, 9 on assumptions)`, exit 0. The six
named `sorry`s are

    beta_integral_is_half_pi            (S6)
    time_reversal_of_the_leg            (S8)
    psi_star_energy_identity            (S7)
    beta_is_C1_across_zero              (S4)
    inner_leg_stays_in_the_kepler_set   (S3)
    leg_tail_integrals_need_the_radial_clock (S1, reduces to S6)

The nine resting on assumptions are the `given` hypotheses of the conditional theorems
(`gronwall_comparison_two_by_two`, `comparison_gives_u_and_w_bounds`, `variational_gronwall_bound`,
`tidal_matches_the_gradient_scalar_factors`, `psi_star_integrand_is_a_full_derivative`,
`speed_is_below_the_energy_ceiling`, `spin_is_below_s_hi`,
`h_closes_by_angular_momentum_conservation`, `the_five_terms_sum_to_C_over_root_S`). `uv run ruff
check` and `uv run ruff format --check` pass. No floats.

## 11. Verdict, and what remains

* **Closed (new, against the previous attempt):** the two-by-two Gronwall comparison (S5), proved by
  chemlean's own `gronwall` rule on the actual system; the Kepler constants (S2) modulo the
  definitional join J-E, with explicit rationals; and the h/g circle of (S1), broken by
  angular-momentum conservation.
* **Closed by exact computation (unchanged):** the scalar leg floors and tail values (S1), the mean
  motion and its derivative (S2), the `pi/2` integrand and antiderivative algebra (S6), the `Psi*`
  gradient identity and mass factors (S7), the reversal invariance (S8), the five-term assembly and
  the b3 replacement of `2^171`.
* **Named obstructions (no new rule in chemlean):** (S6), (S7) need an integration / FTC rule and
  cannot be replaced by an algebraic identity (the values are transcendental); (S8) needs a flow rule
  and is an elementary read-join (J-C).
* **Genuine analysis gaps:** (S3) the perturbed-pair confinement and pericentre floor; (S4) the
  uniform `C^1` extension of `beta` across zero. (S1)'s time tail reduces to (S6).
* **Not addressed here:** whether the prescribed rational start lies on the certificate (node A / o7,
  `b4-a-admission-oscillatory-rational-certificate`); the passage through a change of pair (note 39
  sections 4 to 6, node O1/O2).

`status = proved-conditional`, `strict_closed = false`: six steps keep a `sorry`, so this is
conditional progress. It is strictly stronger than the previous attempt — (S5) and (S2) are now
closed (the latter modulo one standard join) and the h/g half of (S1) is closed, while the sibling's
eight `sorry`s are down to six, each naming the exact missing statement.
