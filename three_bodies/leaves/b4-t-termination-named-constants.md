# b4-t-termination-named-constants

Serves group `t-termination` (node T of [LEAF_B.md](../../LEAF_B.md): T1, T2, T3, and the c4-t3
specialization). Kind: computation, tractability 2 of 5. Inventory residual **t-termination-r22**
([B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10). Program:
[b4-t-termination-named-constants.totum.py](b4-t-termination-named-constants.totum.py). **Second
pass.**

This lemma discharges the three **named-constant** obligations that
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) section 8 states and
leaves open:

- **L2.** Theorem 2 constants in the three-body lift: uniform `M, C, D` on the tube `K`.
- **L6.** Uniform estimates as `b -> 0` for the O-format family (O1 and O3).
- **L7.** Whether the repository integrator is an instance of the validated Taylor scheme of
  t2 section 1.

**L3** (a barrier or closed graph of the formats exists for the sets S, R, M) is exactly
**T3 existence**. It is **not** treated here and is **not** silently absorbed: section 5 delegates
it. `Q_P/Q_T` and `H_O` are the named sorries of the P and O leaves and are not touched.

## Status

**proved-conditional for L2; refuted as an independent obligation for L6; refuted as stated (with
the corrected statement proved) for L7. `strict_closed = false`.** The first pass called this leaf
"reduced" and left four of the five t2 named steps as sorries, resting L2 on a cited general-degree
interval-width fact. This pass **discharges or reduces three** of them and **removes** a fourth's
independence, which is why it does not repeat the first pass's reduction.

| Obligation | Verdict | What is new this pass |
| --- | --- | --- |
| L2 (uniform `M, C, D`) | **proved-conditional** | the general-degree interval width bound and the width-of-a-sum bound are now machine-checked by induction (`repeats`), not cited; the width recursion of t2 Theorem 2 is machine-checked; the lift J1 is reduced to a checked Darboux identity |
| L7 (repo integrator is the validated scheme) | **refuted as stated**; corrected statement **proved-conditional** | unchanged in substance: the repo's *coefficients* are the section-1 coefficients (checked); its *checker* is a different, sibling scheme |
| L6 (uniform O estimates as `b -> 0`) | **not an independent obligation** | shown to be either V's finite Sturm check (t2 Theorem 6) or the O half of L3 / T3; kept as a pointer sorry, but no new obligation |
| L3 (coverage) | **not claimed** | delegated |

Sorries that this pass **removed** from the program: `the_interval_extension_width_lemma` (the
general-`d` product-of-intervals width fact — now a machine-checked induction) and
`the_flow_enclosure_exists_with_width_to_zero` (its discrete width recursion is now machine-checked;
only the tube geometry remains, as `the_flow_enclosure_geometry`). The lift sorry
`the_lift_is_the_three_body_field` is replaced by `the_picard_lindelof_flow_uniqueness`, because the
substitution/chain-rule content is now a checked Darboux identity plus ODE uniqueness.

`strict_closed = false`, because L2 still rests on the cited t2 dependencies
(`the_taylor_coefficient_recurrence_gives_a_polynomial` = t2 Claim 1.1 and
`the_picard_lindelof_flow_uniqueness` = t2 J3), because L6/L3 are open, and because a second-agent
sound check has not been run on this file. **No node is closed and no rational start is decided.**

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md) (nodes T, T1 to T3), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10 (the r1-r64 index) | **read.** Old status headers not trusted; the T rows re-checked against the leaves. |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) and its `.totum.py` | **read in full.** The source of L2, L6, L7; sections 1, 2, 3 (D2, D3, D4, D4'), 4 (F_O), 6 (Theorem 6), 8. |
| [three_body_fates.totum.py](../three_body_fates.totum.py) (the repo integrator) | **read** (classes `_Series`, `_Factor`, `_Pull`, `_Run`; `_series`, `_plan`, `_grow`, `_shorten`, `step`). The L7 audit is by reading these, plus the program's machine checks. |
| [examples/bounces_add_up.totum.py](../../../totum/examples/bounces_add_up.totum.py), `every-case.md` | **read.** The `repeats` induction form used for the width and recursion lemmas. |
| [r2-g10-textbook-validated-enclosure-width.md](r2-g10-textbook-validated-enclosure-width.md) | **read.** Its `guarded_gronwall_up_to_n` is the same induction pattern as this leaf's width recursion; it also refutes a naive width bound, which this leaf does not use. |
| [r2-g8-o-finite-cycle-rule.md](r2-g8-o-finite-cycle-rule.md), [b4-o-oscillatory-a2-invariant-rule.md](b4-o-oscillatory-a2-invariant-rule.md) | **read (the rule, Theorem 1, section 6; the L6-relevant parts).** These supply the O inputs for L6 (the binding contraction `lam = 3 mu/4`, and Theorem Z which forbids a semialgebraic family at a Zariski-dense section point). |
| [notes/3-what-it-costs.md](../notes/3-what-it-costs.md) | **read** (the `0.307`-bit step cost). Used only as the cost remark t2 section 2 already quotes. |
| [a7-section-propagation.md](a7-section-propagation.md), [s2-transversal-exit-section.md](s2-transversal-exit-section.md), [b4-o-oscillatory-cycle-drift.md](b4-o-oscillatory-cycle-drift.md), [b4-o-oscillatory-cycle-calculus.md](b4-o-oscillatory-cycle-calculus.md), [r2-g8-o-finite-cycle-rule.md](r2-g8-o-finite-cycle-rule.md) | **headers and cited sections read.** Used as leads/interfaces; nothing here rests on them beyond what is stated. |
| Moore, Neumaier (interval analysis); Picard-Lindelof; McGehee, Robinson, Moeckel, Guardia-Martin-Paradela-Seara, Herman, Lohner, Tucker, Rogers | **quoted, not read.** The interval facts used are now proved in the program or held as a named sorry. |

No float run supports any claim. Every number in the program is an exact `Fraction`. The `repeats`
lemmas are checked by the prover (`prover.py`/`joins.py`), which the totum spec lists as trusted.

## Joins made by reading (no program checks them)

- **J1 (now reduced, see section 2).** The planar (and spatial) three-body field becomes the
  polynomial system of `_field` under `s_ij = 1/r_ij`. The program now checks the *polynomiality*
  (the components are polynomials by construction) and the *Darboux identity* of the pair
  constraint; what is still read is t2's J1 identification of the lift with the three-body field,
  now reduced to the Darboux argument of t2 D2 plus ODE uniqueness (J3).
- **J2.** `a_k` is a polynomial in the start (t2 Claim 1.1). The program checks the `C_1` instance
  and a concrete box; the polynomial-ness for all `k <= N` is the t2 join, held as the named sorry
  `the_taylor_coefficient_recurrence_gives_a_polynomial`.
- **J3.** The three-body field's flow has a unique maximal solution (Picard-Lindelof), also used for
  the Darboux conclusion. Textbook; t2 J3; held as the named sorry
  `the_picard_lindelof_flow_uniqueness`.
- **J4.** Beware: the width bound the first pass cited (*"width of a product of intervals is at most
  the sum over factors"*) is now **proved** (section 1.2), so J4 is discharged to a *definitional*
  join only: `width(A) = sup A - inf A`, and `width(F(Y)) <= sup over evaluation pairs`.
- **J5.** The O-format family `Z(b)` of t2 D4' is a parametric box family whose bounds are rational
  in `b`; that its existence is L3 / T3 (and not something L6 may assume) is read from LEAF_B.md's
  T3 row and t2 section 0. This is the *reason* L6 is not independent (section 4).
- **J6.** The identification of the residual row `r22` with `{Q_P/Q_T, H_O, L3, L2, L6, L7}` is read
  from B-NONH-AUDIT section 10; the split of that row among leaves is a reading.

## 1. L2: uniform `M, C, D` in the three-body lift

### 1.1 The object

The lifted field of t2 section 1 on the planar three-body problem is the polynomial system

    q_i' = v_i,    v_i' = sum_{j != i} m_j s_ij^3 (q_j - q_i),    s_ij' = - s_ij^3 (q_j - q_i).(v_j - v_i),

with `s_ij = 1/|q_i - q_j|` its own variable. Its components have degree at most `p = 5` in the
`n = 15` variables (spatial: `n = 21`). Let `K` be the compact tube of t2 Theorem 2: every
coordinate obeys `|y| <= B` and every gap obeys `r_ij >= q > 0`, so `0 < s_ij <= 1/q`. The program
works on the concrete box `BOX0` (places, speeds in `[-2,2]`, `s` in `[1/3,1]`, so `B = 2`).

### 1.2 The product-of-intervals width lemma, for every degree (new)

**Proposition (L2.1).** Let `A_1, ..., A_d` be real intervals inside `[-B, B]`, `B > 0`, of width at
most `w >= 0`. Then `width(A_1 ... A_d) <= d B^(d-1) w`.

*Proof.* Any `p, q` in the product are `p = x_1...x_d`, `q = y_1...y_d` with `x_i, y_i in A_i`, so
`|x_i - y_i| <= w` and `|x_i|, |y_i| <= B`. The induction keeps `|X - Y| <= S`, `|X|, |Y| <= P` with
`P = B^d`, and `S B <= d P w`; one step is the two-factor identity
`x X - y Y = X (x - y) + (X - Y) y <= P w + S B`, and `P B <= (d+1) P B w` follows from `S B <= d P w`
after multiplying by `B`. This is machine-checked over all `d` by `repeats`:
`the_product_of_intervals_gains_width_at_this_rate`. The two-factor case is also a plain inequality
(`a_product_of_intervals_gains_width_at_this_rate_up`). The sup/inf step
`width = sup_{x,y} |x - y|` is the only join (**J4**), and it is definitional. *QED.*

This **discharges** the first pass's `the_interval_extension_width_lemma` (which checked `d = 2, 3`
and cited general `d`) for the product case. The previous hand join J3 (the three telescoping terms
add to `3 B^2 w`) is subsumed: the induction carries every degree at once.

### 1.3 The width-of-a-sum bound (new)

**Proposition (L2.2).** Folding intervals, `width(sum) <= sum of widths`. *Proof.* The induction
`|T| <= W` adding a term of width `qw` to `W` is machine-checked
(`the_width_of_a_sum_of_intervals_is_at_most_the_sum_of_its_widths`). *QED.*

### 1.4 The constants `M`, `C`, `D`

For a polynomial `f` with monomials `c_alpha y^alpha` and a box `Y` inside `K` of width
`w = max_i width(Y_i)`:

    width(F(Y)) <= Lambda_f w,     Lambda_f = sum_alpha |c_alpha| |alpha| B^{|alpha| - 1},   (L2.3)

where `F` is the natural interval extension. *Proof.* By L2.1 each monomial gains at most
`|c_alpha| |alpha| B^{|alpha|-1} w`; by L2.2 the sum of intervals gains at most the sum of widths.
*QED.* Now `a_k` is a polynomial (**J2**), so `Lambda_{a_k}` is finite. Take

    C = max_{k <= N} Lambda_{a_k},     D = Lambda_{a_{N+1}} . rho,

with `rho` the tube width. These are **explicit rationals in the data** `(m_i, G, B, q, N, rho)`:
no step depends on the state, so `M, C, D` are uniform over the whole tube and all steps.

**Proposition (L2.4, the concrete box).** On `BOX0` (`m_i = 1`, `B = 2`), the value bound is
`M = 256` and the `C_1` constant is `Lambda_1 = 640`. *Machine check.*
`the_value_bound_M_holds_on_the_concrete_box` (the exact interval value of every component inside
`[-M, M]`) and `the_lipschitz_constant_bounds_the_interval_width_on_a_sampled_sub_box` (the exact
interval width of every component on a sixteenth-width sub-box is at most `Lambda` times the box
width). The cube-times-value bound `s^3 q` is the prover theorem
`a_cube_times_a_value_is_bounded_by_the_product_of_the_bounds`.

### 1.5 The width recursion of t2 Theorem 2 (new)

t2 Theorem 2 needs `w_{i+1} <= (1 + C h) w_i + D h^(N+1)`, and then
`w_i <= e^{CT}(w_0 + D T h^N + n 2^-B)`. The discrete recursion is machine-checked
(`the_width_recursion_stays_below_the_geometric_bound`): the induction keeps
`w_k <= (1 + C h)^k (w_0 + k b)` with `b = D h^(N+1)`. So only the *tube and box geometry* that
realizes the recursion is left, as `the_flow_enclosure_geometry` (t2's own hand proof). The
`(1+Ch)^n -> e^{CT}` step is the textbook `exp` fact that r2-g10 holds as `exp_facts` and is cited,
not claimed.

### 1.6 What L2 supplies, and the joins it still rests on

L2 supplies exactly the three constants t2 Theorem 2 names, as rationals, uniform over `K` and the
step index, with the interval-width theory now machine-checked. The joins it still rests on are
**J2** (t2 Claim 1.1, `a_k` a polynomial) and **J3** (Picard-Lindelof), plus the definitional
sup/inf join **J4**. Both `J2` and `J3` are t2's **own** named sorries; L2 does not re-derive them.
So **L2 is proved-conditional on t2's own dependencies, not on any new one.**

## 2. J1, reduced to a checked Darboux identity

The first pass held J1 as a read join ("the `s_ij = 1/r_ij` substitution makes the field
polynomial"). Two parts are separable. The lift's right-hand side is a polynomial in
`(q, v, s)` **by construction** (the program's `_field`), so the "polynomial" part is trivial. The
"it is the three-body field" part is usually proved by the chain rule for `1/|q|`, which is
calculus. That chain rule can be replaced by algebra:

**Proposition (J1').** For one pair, put `s = s_ij`, `sx = x_i - x_j`, `sy = y_i - y_j`,
`vx = u_i - u_j`, `vy = w_i - w_j`. The lift gives `sx' = vx`, `sy' = vy`,
`s' = -s^3 (sx vx + sy vy)`, and never involves the third body. Then
`g = s^2 (sx^2 + sy^2) - 1` obeys the Darboux identity

    L g = -2 s^2 (sx vx + sy vy) g,     (checked)

so by t2 D2 (`g = 0` at the start stays `0`) and `s_ij >= 0`, the constraint `s_ij^2 |q_ij|^2 = 1`
holds for all time, i.e. `s_ij = 1/|q_ij|`. Then `v_i' = sum_j m_j s_ij^3 q_ij = sum_j m_j q_ij/|q_ij|^3`
is the original field. *QED, given **J3** (ODE uniqueness for the Darboux conclusion).*

Machine check: `the_distance_constraint_is_a_darboux_polynomial`. So J1 no longer needs a square-root
chain rule; it reduces to **J3** (Picard-Lindelof) and the trivial `s^3 = 1/|q|^3` rewriting.

## 3. L7: the repository integrator

The repository integrator is [three_body_fates.totum.py](../three_body_fates.totum.py). Reading it:
`_series` divides the `n`-th coefficient by `n+1` (`speed.numbers[n]*step // ((n+1)<<shift)`), the
t2 divisor rule; `_Pull._later` computes the coefficient of `1/length^3` by `2 s w' = -3 s' w`
with `w = s^{-3/2}`, whose integer factors are `[-(2k+i)]`.

**L7.1 (proved-conditional).** The integrator computes the **same Taylor coefficients** `a_k` as the
section-1 recurrence. *Machine check.* `the_repo_divisor_is_the_taylor_divisor`;
`the_repo_pull_recurrence_reproduces_the_inverse_cube` (the repo recurrence equals the binomial
expansion of `(1 + sigma)^{-3/2}` to order 6);
`the_repo_scheme_reproduces_the_circular_orbit_coefficients` (the cosine/sine series to order 8).

**Correction (refuted as stated).** Section 1 checks rational interval boxes with a **Lagrange
remainder** (t2 Theorem 1). The repo validates by per-coefficient **error balls** (`_Series.errors`),
the Cauchy drift bound `_grow`, and `_shorten`. These are two different sound schemes, not one
instance of the other. So "the repository integrator is an instance of the validated Taylor scheme"
is **false as literally stated**; the corrected statement (2.1) says it is a **sibling** Taylor
integrator and a sound **finder**, whose output must still be re-checked by the section-1
`verify_step`.

**Consequence.** L7 is not load-bearing: t2 section 1 already says only `verify_step` is trusted, and
V's soundness (t2 Theorem 1) and totality (t2 Theorem 6) rest on the section-1 checker. The `0.307`
bit count is a cost remark, not a proof input. So discharging L7 negatively removes it as an
obligation of T2.

## 4. L6: not an independent obligation

The first pass treated L6 as an open "interval-uniformity as `b -> 0`" step, independent of L3, and
named the sorry `the_o_family_estimates_are_uniform_as_b_goes_to_zero`. That attribution is wrong,
and this pass corrects it (a rigorous alternative to the previous reduction).

Read the O format of t2 section 3 (D4') literally: for O a witness **is** "a family `Z(b)`,
`0 < b <= b_0`, of boxes with rational-function bounds in `b`, a validated chain whose estimates are
**polynomial in `b` with exact coefficients**, and one univariate polynomial inequality on
`(0, b_0]` (decided exactly by Sturm sequences) that gives `Pi(Z(b))` in `Z(phi(b))` with
`phi(b) <= lambda b`, `lambda < 1`." So the uniform estimate is **data the witness presents**, and:

- **(a) the checking half.** Given the witness, V checks each chain step (t2 Theorem 1) and the
  univariate inequality (Sturm) in finitely many operations. The uniformity is then a finite check,
  part of V's totality (t2 Theorem 6), **not** a separate deduction.
- **(b) the existence half.** Whether a witness with such `b`-uniform estimates exists for the O
  start is the **O part of L3 / T3**: the existence of the O-format family. This is the next sorry.

There is no third content. In particular the first pass's specific step ("the section coordinates of
the O orbit on `Z(b)` are rational functions of `b` with numerator coefficients bounded as
`b -> 0`") is neither needed — V accepts any witness that presents the estimates — nor established;
it is an artifact of trying to build the witness by hand instead of giving it as data. So **L6 adds
no obligation beyond the O half of L3**, which is delegated.

The checkable sound **core** of the O rule is kept because it is machine-checkable: the
binding-contraction to peak-growth step `binding_contraction_gives_peak_growth`
(`b_1 M_1 <= 1`, `4 b_2 M_2 >= 3`, `mu b_2 <= b_1` give `M_2 >= (3 mu/4) M_1`), the exact threshold
`the_contraction_threshold_is_exactly_four_thirds` (`lam = 3 mu/4 > 1` iff `mu > 4/3`), and the
contracting toy rule with its peak divergence (`the_toy_rule_contracts_the_binding_for_ten_steps`).
These are the arithmetic of r2-g8-o section 6, not the uniformity; they do not discharge L6, and the
leaf does not claim they do.

The O leaves sharpen the (b) content further: per
[b4-o-oscillatory-a2-invariant-rule](b4-o-oscillatory-a2-invariant-rule.md) Theorem Z, at a
Zariski-dense section point **no semialgebraic family** exists, so the O half of L3 is not merely
open but *impossible in the semialgebraic class* there. Chasing L6 as a dynamical uniformity theorem
is chasing that open core. Nothing here claims L6 is proved; the claim is that it is not a separate
step.

## 5. Not claimed

- **L3 / T3 (coverage).** The existence of a barrier or closed graph of the formats for the sets S, R,
  M, equivalently the O family `Z(b)`. Delegated to the coverage leaf (`b4-t-termination-b4-exact-*`,
  `r2-g9-t3-*`). Recorded only as the named sorry `the_o_rule_family_exists_for_some_rational_start`.
- **`Q_P`, `Q_T`.** The parabolic-infinity theorems (t2 J8, quoted, not read). The named sorries of
  the P leaf; not touched.
- **`H_O`** (empty interior of `A_O`, t2 section 5.2). Not touched.
- **The tube geometry** of t2 Theorem 2 (1.5). Not re-proved; the recursion is checked, the geometry
  is cited.

## 6. How L2, L6, L7 are used by the parent

- **L2** feeds t2 Theorem 2 (existence of tight chains), which feeds T2's `verify_step` cost. Its
  constants are explicit; its interval theory is now machine-checked; it rests only on t2's own
  Claim 1.1 and J3.
- **L7** is consumed **negatively**: the section-1 checker is the trusted half and does not need the
  repo integrator.
- **L6** is consumed as the D4' format's finite Sturm check; its existence half is folded into the
  L3 / T3 row, so the T2/O accounting should cite L3 once, not twice.

## 7. Checks

`uv run totum three_bodies/leaves/b4-t-termination-named-constants.totum.py` and the same with
`--sorries` were run. The program prints:

    L2 concrete box: M = 256 Lambda = 640
    L2 value bound holds: True
    L2 width bound holds on a sixteenth sub-box: True (15 components)
    L7 repo inverse-cube = binomial to order 6: True
    L7 repo circular coefficients to order 8: True
    L6 lam = 3 mu / 4 exact/above/below 4/3: True
    L6 toy rule contracts, peak passes 10^6: True

and reports `not finished (21 theorems; resting 5 on sorry, 7 on assumptions)`. `--sorries` lists
exactly the five named steps: `the_taylor_coefficient_recurrence_gives_a_polynomial` (t2 Claim 1.1),
`the_picard_lindelof_flow_uniqueness` (t2 J3), `the_flow_enclosure_geometry` (t2 Theorem 2 geometry),
`the_o_family_estimates_are_uniform_as_b_goes_to_zero` (L6, = the O half of L3, pointer),
`the_o_rule_family_exists_for_some_rational_start` (L3, delegated). The first pass's
`the_interval_extension_width_lemma`, `the_lift_is_the_three_body_field` and
`the_flow_enclosure_exists_with_width_to_zero` are **no longer** sorries. Ruff, pytest and the
`general_theorem.totum.py` sorry check belong to the final judge and were not run here.
