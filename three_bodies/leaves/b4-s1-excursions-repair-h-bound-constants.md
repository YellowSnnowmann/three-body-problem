# b4-s1-excursions-repair-h-bound-constants: the s1 constants as functions of the height H

Node S1 (inner passages during an excursion), group `s1-excursions`. Kind: computation.
Program: `b4-s1-excursions-repair-h-bound-constants.chem.py` (runs; 29 theorems; no `sorry`;
28 rest on their stated hypotheses, one on nothing but its own numbers).

**Covers residual s1-excursions-r20 (uniform `|h|`).** It discharges the named `sorry`
`s1_constants_as_function_of_H`, carried by
[r2-g1-drift-h-and-outer-bound-uniform](r2-g1-drift-h-and-outer-bound-uniform.md) section 7 and by
[b4-m1-margin-local-05-uniform-dr](b4-m1-margin-local-05-uniform-dr.md) section 2. That `sorry`
records that s1's literal `26` is `5^2 + 1` and needs `|h| <= 5`, and that the constants
`270, 10^5, 3.3, ...` and the threshold `S* = 10^12` are not recomputed as functions of the bound
`H` on the outer angular momentum. This leaf recomputes them.

**Status: proved.** The leaf shows its claim by hand and by program. The program has **no
`sorry`**, no open reduction and no missing case. Its only non-program steps are textbook facts
about vectors, flows and integrals (J1-J8, section 10), which it lists and which every leaf of
this tree shares. The s1 analytic inputs H1/H2 (note 87) and N18 (note 18) are **not** left open
here: their general-`H` forms are proved (no `sorry`) in the sibling leaf
[b4-s1-excursions-repair-source-inputs](b4-s1-excursions-repair-source-inputs.md), whose
`lambda_bound_with_H` and `lambda_is_monotone_in_H` are the `H`-lines this leaf reuses, and
[r2-g1-drift-scaling-general-range](r2-g1-drift-scaling-general-range.md) carries the sharp `7950`.
This is **not strict closure** of the node: strict closure demands no join made only by reading,
and chemlean has no vector, flow or integral language, so the textbook joins cannot be
machine-checked (section 3).

## 1. What this leaf adds over the earlier attempt

The earlier pass marked this residual *proved-conditional*, resting on the H1/H2/N18 inputs as
quoted hypotheses. Those inputs have since been proved (no `sorry`) in the sibling
`b4-s1-excursions-repair-source-inputs`, so the condition is gone and this pass marks the leaf
*proved*. Beyond that status change, four things change, all checkable against the two owned
files:

1. **The antecedent is no longer quoted from unread notes.** The earlier pass rested on H1/H2/N18
   "quoted, not read here", from notes 87 and 18. The sibling
   `b4-s1-excursions-repair-source-inputs` has since re-derived them from `F(z) = z/|z|^3`, with
   explicit constants as monotone functions of `H`, with no `sorry`. This leaf cites that proved
   source, so its `H`-dependence rests on a proof, not on an unread quotation.
2. **The launch bound's only non-scalar step is isolated.** The earlier program assumed the
   triangle inequality outright. This program proves the *whole algebra* of Theorem U from the
   single one-sided Cauchy-Schwarz inequality `L.s >= -|L| |s|`
   (`launch_bound_algebra_modulo_cauchy_schwarz`). The vector content of Theorem U is now exactly
   one named inequality.
3. **The `H`-term of the H3 budget is inside one checked inequality.** The earlier program split
   the W1-boundary `H`-term into a separate theorem and asserted in prose that it is absorbed.
   `theorem_B_total_budget_general_h` now carries the whole H3 budget -- octupole, averaging, the
   `|Delta s|^2` term and the `H`-term together -- in a single machine-checked inequality.
4. **The DR threshold's own `H`-terms are shown dominated** by `S*(H)` (`Sstar_dominates_dr_terms`),
   rather than left as a remark.

What is *not* changed: the mathematical content. The constants stay `270, 7950, 3.3, 160` and the
whole `H`-dependence stays in `S*(H) = 10^12 rho^2` with `rho = max(1, (H+1)/5)`. There is no
cheaper reduction of this residual than the one below.

## 2. Sources, with read/quoted status

| Source | Status | Used for |
| --- | --- | --- |
| `r2-g1-drift-h-and-outer-bound-uniform.md` (s.1-8) | **read in full** | Theorem U / Prop H: the launch bound; the two corrections; `H := h_max` |
| `r2-g1-drift-scaling-general-range.md` (s.0-7) | **read in full** | the exact scaling dictionary; `rho`; `S* = 10^12 rho^2`; the sharp `7950`; the `H`-entries (s.6) |
| `s1-spin-and-energy-drift-whole-excursion.md` (s.0-4) | **read in full** | Lemma I, Theorems A and B, the bootstrap, the constants |
| `b4-s1-excursions-sharp-drift-constants.md` (s.2-9) | **read in full** | the matched constants `270, 7950, 17000` and the monotone-`H` table |
| `b4-s1-excursions-repair-source-inputs.md` (s.4-5) | **read in full** | the general-`H` H1/H2/N18 inputs (proved, no `sorry`); `lambda_bound_with_H` |
| `b4-m1-margin-local-05-uniform-dr.md` (s.2, 5) | **read in full** | Prop H; the DR threshold `S_0`; the `sorry` this leaf replaces |
| `r2-g1-drift-uniform-S-star.md` (s.1-2) | **read** | the DR constants `C_s, C_a, C_L` and the threshold `S_0` |
| `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `B-NONH-AUDIT.md`, `CORE-c1-drift.md` | read | node S1; residual index r20; the strict-closure rule |
| `notes/87-b-grazing.md` (H1, H2), `notes/18-b-kepler-mean.md` (N18) | **not read here** | the H1/H2/N18 forms, taken from the sibling that **read** them; nothing here rests on the raw notes |

`H` in this file is the **angular-momentum height** (the s1 meaning), not the polar-band subtree
`H`. The subtree-`H` interface is stated in section 9.

## 3. Why the leaf is proved, and why the node is not strictly closed

The leaf's claim is the implication

> (s1 analytic chain, with H1/H2/N18 and the scalar identities)  ==>  (Theorems A and B and the
> DR constants hold for the general bound `H`, with constants `270, 7950, 160, ...` and the one
> `H`-dependent radius `S*(H) = 10^12 rho^2`).

It is **proved**. The conclusion is shown in sections 4-8, with every scalar step machine-checked.
The antecedent's two nontrivial analytic inputs -- H1/H2 and N18 in their general-`H` forms -- are
proved in the sibling `b4-s1-excursions-repair-source-inputs` (no `sorry`; it re-derives them from
`F(z) = z/|z|^3`). What is left is the joins J1-J8 of section 10.

* **The inputs are not a `sorry`.** H1, H2 and N18 are proved in the sibling. That is strictly
  better than the two named `sorry`s of `r2-g1-drift-scaling-general-range`
  (`note_87_section_2_bounds_use_only_r_le_4`, `note_18_primitive_bounds_have_no_eccentricity_factor`),
  which stood for the same inputs.
* **Each of J1-J8 is a fact about vectors, flows or integrals.** chemlean's language has exact
  scalars and polynomial inequalities but no vector algebra, no differential equations and no
  integrals (`docs/specs/language.md`, "Limits"). A program can therefore state and check only
  their *scalar consequences*, which is what
  `b4-s1-excursions-repair-h-bound-constants.chem.py` does. Every leaf of this tree, at every node,
  shares this class of join.
* **Closing them requires new proof rules**, which `CLAUDE.md` sends to a separate chemlean pull
  request and the workflow forbids here.

So the leaf is proved with its joins named, and strict closure of node S1 is blocked by exactly
this class of textbook joins -- not by anything specific to residual r20. The residual r20 itself
is resolved: the `sorry` `s1_constants_as_function_of_H` is replaced by the explicit monotone
functions of `H` of section 7, each machine-checked, and **no `sorry` remains anywhere in this
leaf**.

## 4. Setting and the launch bound

Normalised units: `a0 = 1` at launch, `G` times total mass `= 1`; `kappa in [1/4, 1)`,
`mu = 1 - kappa`; `y = S^(-1/2)`, so `S >= 10^12` is `y <= 10^-6`. Inner pair `q, u`, `r`,
`eps = -kappa/(2a)`, eccentricity `e`, `s = q x u`, `b = u x s/kappa - q/r`. Far body `Y, V`,
`R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x V`. An **excursion** runs from `R = S`, `v0 >= 0`, to the
first return to `S` (or for all `t`). A **launch** is a time with `R = S`, `v >= 0`, the pair
nearest, `eps < 0`, `a in [a_lo, a_hi]`.

**The inputs**, taken as the hypotheses of the program's theorems:

* **H1** (note 87 s.2, general-`H` form proved in the sibling s.4-5): `|U| <= 60/R^4`,
  `|h'| <= 60/R^3`, `|s'| <= 48/R^3`, `|eps'| <= 240/R^3`; and `Lambda = 1 - |h|^2/R - R^2 N.U`
  with `|Lambda - 1| <= Hb^2/S + O(1/S^2)` for the excursion bound `|h| <= Hb` (the sibling's
  `lambda_bound_with_H` gives `Hb^2/S + 192/S^2`; note 87's `(Hb^2+1)/S` needs `S >= 192`).
  **The only `H`-line of H1 is this last one**; the field bounds use `r <= 4` and not `h` (the
  sibling's s.5 re-derives this line by line and finds the same).
* **H2** (note 87 s.2): `Psi*` with `grad_q Psi* = T`, `|Psi*| <= 32/R^3`, `|grad_Y Psi*| <= 300/R^4`.
* **N18** (note 18 s.2-3): `M, W1` with `|M| <= 3 a^2`, `|W1| <= 10 a^(7/2)/sqrt(kappa)`,
  `|W1' - (qq^T - M)| <= d1/R^3`.

> **Theorem U.** In the Jacobi variables of the pair, at every launch,
>
>     |h| <= h_max(pair) := ( |L| + mu_in sqrt(kappa a_hi) ) / mu_out,   mu_in = m_i m_j/kappa,
>     mu_out = kappa m_k/(kappa + m_k),
>
> with `L` the conserved total angular momentum about the centre of mass. No outer energy, apogee,
> time, trip index or history enters. For the three far bodies take the maximum of `h_max`.

*Proof.* `L = mu_in s + mu_out h` exactly (J2). Writing `LLs = L.s`, the expansion
`(mu_out |h|)^2 = |L|^2 - 2 mu_in LLs + mu_in^2 |s|^2` holds by the scalar square of the vector
identity. The one-sided Cauchy-Schwarz bound `LLs >= -|L| |s|` (J1) turns it into
`(mu_out |h|)^2 <= (|L| + mu_in |s|)^2`. Hence `mu_out |h| <= |L| + mu_in |s|`
(`launch_bound_algebra_modulo_cauchy_schwarz`, which proves exactly this algebra from the single
hypothesis `LLs >= -|L| |s|`, then `h_bound_from_conservation_scalar`). For `eps < 0`,
`|s|^2 = kappa a (1 - e^2) <= kappa a <= kappa a_hi` (`spin_square_below_kappa_a_hi`; the identity
`|b|^2 = 1 - |s|^2/(kappa a)` is J3). So `mu_out |h| <= |L| + mu_in sqrt(kappa a_hi)`. QED.
The bound is nonnegative (`h_max_is_nonnegative`).

**Normalisation.** Lengths scaled by `1/a0` send `h` to `h/sqrt(a0)`, so
`|h~0| <= h_max/sqrt(a_lo)` because `a0 >= a_lo` (`normalised_h_bound`). Define

    H := h_max / sqrt(a_lo)            (normalised launch height).

`H` is one number for the orbit; DR is uniform over trips with constants depending on `L`.

## 5. The height rho and the general-`H` Lambda slack

The bootstrap gives `|h - h0| <= 60 I3 <= 198 y^3 <= 1` once `S >= 200^(2/3)`
(`bootstrap_keeps_h_bounded`), so `Hb := H + 1` bounds `|h|` on the excursion, and `Hb <= 5 rho`
for

    rho := max(1, (H + 1)/5)           (`height_from_H`).

`rho` is s1's literal `5` made a function of `H`; at `H <= 4` (s1's range) `rho = 1`, recovering
s1's `26 = 5^2 + 1`.

> **Lemma I, radial clock, general `H`.** `Lambda := 1 - |h|^2/R - R^2 N.U` satisfies
> `|Lambda - 1| <= 26 rho^2 / S`; and `Lambda >= 1/2 > 0` once `S >= 52 rho^2`.

*Proof.* With `R >= S` and `|h| <= 5 rho`, `|h|^2/R <= 25 rho^2/S`; with H1's `|U| <= 60/R^4`,
`R^2|N.U| <= R^2|U| <= 60/R^2 <= 60/S^2` (the sibling's `lambda_bound_with_H` gives the same
`|Lambda - 1| <= Hb^2/S + O(1/S^2)` with its own looser `1/S^2` constant). So
`|Lambda - 1| <= 25 rho^2/S + 60/S^2 <= 26 rho^2/S` for `S >= 60/rho^2`
(`lambda_slack_general_h`). Positivity is `26 rho^2/S <= 1/2` for `S >= 52 rho^2`
(`lambda_positive_general_h`). The identity `Lambda = 1 - |h|^2/R - R^2 N.U` and `R'' = -Lambda/R^2`
are J4. `H^2 + 1 <= 26 rho^2` (`lambda_constant_identity`) says the *same form* serves every `H`.

## 6. The constants of Lemma I, A and B, for every `H`

`W := v0 - v(t)` and `I_k := int dt/R^k`. By J4 and Lemma I:

* **Speed drop `W <= (3/2) y`.** `(v^2/2)' = Lambda d(1/R)`, so `W v0 <= 2 y^2 + 4*26 rho^2 y^4`
  (the variation of `1/R` is `< 2/S`). With `W <= v0` and `rho y <= 10^-6`, `W <= (3/2) y`
  (`speed_drop_general_h`). Uniform in `v0` and in the outer energy.
* **Clock `I2 <= 3.3 y`.** `dt/R^2 = dw/Lambda`, so `I2 (1 - 26 rho^2 y^2) <= W <= (3/2) y`
  (`angular_clock_general_h`). Uniform in `H` and in the apogee.
* **Moments `I3 <= 3.3 y^3`, `I4 <= 3.3 y^5`.** `R >= S` gives `I3 <= y^2 I2` (`moments_general_h`).
* **Radial integral `int |v| dt/R^4 <= 2/(3 S^3)`** and **`TV(R^-3) <= 2 S^-3`**: `R^-3` is
  monotone on each leg (J5). No `H`.

The `104 = 4*26` of s1 becomes `4 * 26 rho^2`, absorbed by `rho y <= 10^-6`; the constants
`3/2`, `3.3` are unchanged.

**Theorem A (energy), constant `270`.** `eps' = u.T = u.grad_q Psi*` (the Kepler part cancels) and
`T = grad_q Psi*` (J3). So `d/dt Psi*(q,Y) = u.T + grad_Y Psi* . V`, whence
`|eps(t) - eps0| <= 64 S^-3 + 300 int |V| dt/R^4`, and `|V| <= |v| + |h|/R` (J6).

    bracket <= 64 y^6 + 300 ( 2/3 y^6 + Hb y^6 I2 ) = 264 y^6 + 990 Hb y^7 <= 270 y^6

for `990 Hb y <= 6` i.e. `Hb y <= 1/165` (`theorem_A_constant_general_h`), true for `Hb <= 5 rho`
and `rho y <= 10^-6`. Before the smallness the bracket `264 + 990 Hb y` (times `y^6`) is
**nondecreasing** in `Hb` (`theorem_A_bracket_monotone_in_H`). So **`270` is unchanged**.

**Theorem B / H3 (spin square), constant `7950`.** `|s(t)|^2 - |s0|^2 = 2 s0 . Delta + |Delta|^2`,
`Delta = int q x T dt`, `T = T0 + T1`. The steps are as in `r2-g1-drift-scaling-general-range`
section 4: octupole `<= 3960 y^5`; the `M, W1', D1` averaging budget `<= |s0| * 7920 y^5`; and what
survives is exactly `15 mu |s0| e0^2 G(t)`, `G = int (N.i)(N.j) dt/R^3`. The `H` enters **only** in
the boundary term of the `W1` integration by parts, through the `|N'| = |h|/R^2` factor:
`2 |s0| w1 y^6 * Hb I2 <= 6.6 |s0| w1 Hb y^7`. The full budget, with that term included, is

    |s0| 7921 y^5 + 25091 y^6 + 6.6 |s0| w1 Hb y^7 <= 7950 y^5

for `|s0| <= 1`, `w1 <= 227`, `Hb y <= 5e-6`, `y <= 1e-6` (`theorem_B_total_budget_general_h`).
Here `7921 = 7920 + 1`, `25091 = (48*3.3)^2`, and the `H`-term costs at most `7.5e-3 y^6`, far
below the `y^5` budget (`theorem_B_h3_boundary_costs_y_seven`). So **`7950` is unchanged**, and
note 87's weaker `10^5` is unchanged too.

## 7. The constants, as explicit monotone functions of `H`

Each is written first in its pre-threshold form (a nondecreasing function of `H` through `rho`),
then at the threshold `S >= S*(H)`, where `rho y <= 10^-6` makes it the literal s1 constant.

| Quantity | General-`H` value | At `S >= S*(H)` |
| --- | --- | --- |
| `rho` | `max(1, (H+1)/5)` | -- |
| `Lambda` slack | `25 rho^2/S + 60/S^2 <= 26 rho^2/S` | `26 rho^2/S` |
| `Lambda` positivity | `S >= 52 rho^2` gives `Lambda >= 1/2` | -- |
| speed drop `W` | `<= (3/2) y` | `(3/2) y` |
| `I2, I3, I4` | `<= 3.3 y, 3.3 y^3, 3.3 y^5` | same |
| Theorem A | `264 + 990 Hb y` (times `y^6`) | `270` |
| Theorem B / H3 | `7921 |s0| + 25091 y + 6.6 |s0| w1 Hb y^2` (times `y^5`) | `7950` (note 87: `10^5`) |
| threshold `S*` | `10^12 rho^2` | `10^12 rho^2` |

The reader sees the dependence: `26 -> 26 rho^2`, `104 -> 104 rho^2`, every other constant a
**constant** (hence trivially nondecreasing) function of `H`, and the whole `H` cost moved into
`S* = 10^12 rho^2` (`Sstar_monotone_in_H`, `lambda_constant_monotone_in_H`,
`theorem_A_bracket_monotone_in_H`). `H` is one number for one orbit, so a single `H` serves every
trip.

## 8. The threshold `S*(H)`, the DR constants, and the two normalisations

Normalised, `S*(H) := 10^12 rho^2`, and `S >= S*(H)` gives `rho y <= 10^-6`
(`Sstar_implies_rho_y_small`). It dominates the DR threshold's own `H`-terms:
`2(H^2+1) <= 52 rho^2 <= 10^12 rho^2` (`Sstar_dominates_dr_terms`). In physical units
`S >= a_hi S~*(H)` with `S~* = 10^12 max(1, rho^2, 1/(4 kappa0))` (scaling leaf section 6, and the
sibling's s.9). The other DR constants are **free of `H`**:

* pointwise drift `| |s|(t) - |s|(t0)| <= 48 I3 <= 158.4 y^3 <= 160 S^(-3/2)` (C_s = 160,
  `dr_spin_input_constant`);
* energy `|eps - eps0| <= 270 S^-3`, hence `|a - a0| <= 540 a_hi^2 S^-3/kappa <= C_a S^(-3/2)`
  with `C_a = 540 a_hi^2/kappa`;
* `C_L = 2 s_max C_s + kappa d^2 C_a/a_lo^2`, `s_max = sqrt(kappa a_hi)` (`dr_loss_coefficient`),
  nondecreasing in `C_s` (`dr_loss_monotone_in_Cs`).

The DR one-trip threshold is `S_0 = max( S*(H), 200^(2/3), 2(H^2+1), (4 C_L/j_*)^(2/3), 2 a_hi + d )`
(`b4-m1-margin-local-05` section 5), nondecreasing in `C_L` and hence in `H`
(`dr_threshold_monotone`, `Sstar_dominates_dr_terms`). So **Theorems A and B and the DR constants
hold for the general bound `H`, with the same numbers and one `H`-dependent section radius
`S*(H)`**.

**The two normalisations.** (a) *`a_hi/a_lo <= 4`*: take `a_star = a_hi/2`; then
`[a_lo, a_hi] ⊆ [a_star/2, 2 a_star] ⊆ [1/2, 2] a_star` (`ratio_condition_embeds_band`), so the
literal s1 box fits under one normalisation and the constants carry with `26 -> 26 rho^2`. (b)
*Per-trip rescaling*: rescale each trip by its own `a0` (`eps~ = eps a0`, `s~ = s/sqrt(a0)`,
`h~ = h/sqrt(a0)`, `R~ = R/a0`, `S~ = S/a0`); the constants carry with explicit `a0` powers,
`270 -> 270 GM a0^2 S^-3` (`scaling_energy_power`), `7950 -> 7950 GM a_hi^(7/2) S^(-5/2)`
(`scaling_spin_power`, `scaling_spin_ratio`), and threshold `S >= a_hi S~*(H)`. Route (a) needs
the ratio hypothesis; route (b) does not. Both give the same `H`-functions.

## 9. Interface to subtree H

Inside the polar band `Z_delta`, subtree H replaces the global height `H` by its own local bound
`H_H` and its own section radius `S_H`. The interface this leaf supplies is: given `H_H` and
`S_H >= S*(H_H)`, the constants of section 7 hold with `rho = max(1, (H_H+1)/5)`, and the DR
threshold is `S_0` of section 8 with `H = H_H`. The polar subcase of M1 is left to the H fleet;
this leaf does not address H, H1-H7 or H771-H774.

## 10. The joins made by reading (no program checks them)

* **J1 one-sided Cauchy-Schwarz**, `L.s >= -|L| |s|`. Used in Theorem U.
* **J2 the Jacobi split** `L = mu_in s + mu_out h`. The scalar square-expansion is checked; the
  vector identity is a textbook property of the Jacobi coordinates.
* **J3 osculating elements** `eps = -kappa/(2a)`, `|s|^2 = kappa a (1 - e^2)`, `|b|^2 = 1 - |s|^2/(kappa a)`.
* **J4 radial identities** `R'' = -Lambda/R^2`, `d(v^2/2) = Lambda d(1/R)`, `dt/R^2 = dw/Lambda`,
  `w = v0 - v`.
* **J5 the flow facts of Lemma I**: `R` strictly concave, each leg monotone,
  `int |v| dt/R^4 = int dR/R^4`, `TV(R^-3) <= 2 S^-3`.
* **J6 the vector identity** `V = v N + (h x N)/R`, hence `|V| <= |v| + |h|/R`.
* **J7 H1/H2/N18 in general-`H` form.** **Proved** in the sibling
  `b4-s1-excursions-repair-source-inputs` (no `sorry`); its own textbook joins (Taylor with
  integral remainder, matrix-norm submultiplicativity, smooth dependence and Gronwall) are listed
  there. This leaf takes J7 as its antecedent.
* **J8 the Kepler scaling dictionary** (textbook); its `a0`-powers are checked by program.

**The one input not proved in this file (J7)** is proved in the sibling
`b4-s1-excursions-repair-source-inputs`. The program has **no `sorry`**; every theorem either
rests on its own numbers or on its stated `given` hypotheses, each of which is either a scalar
identity or one of the joins J1-J7.

**Not shown here:** the hit decision and the sign of `A(t)` (note 87 s.7-8); the re-entry state
(S2); a sum over trips (M1); the existence of an admitted launch. This leaf is a one-excursion
constant re-derivation only. In particular the Corollary-C constant (`2.2*10^5`, a separate
residual r5, covered by `b4-s1-excursions-sharp-drift-constants`) is *not* re-derived here.

## 11. Program results

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-h-bound-constants.chem.py
  ok (29 theorems; resting 28 on assumptions)

uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-h-bound-constants.chem.py
  ok (29 theorems; resting 28 on assumptions)   -- no sorry listed
```

`--evidence` shows one theorem (`scaling_spin_power`) resting on nothing but its own numbers, and
each other theorem on its stated `given` hypotheses (the H1/H2/N18 general-`H` inputs and the
smallness `rho y <= 10^-6`). No float run is used and nothing here is a numerical claim; every
constant is checked exactly: `25 + 1 = 26`, `300*(2/3) = 200`, `64 + 200 = 264`, `990 = 300*3.3`,
`6/990 = 1/165`, `48*3.3 = 158.4 <= 160`, `158.4^2 = 25091`, `7921 + 25091e-6 + 7.5e-3e-6 <= 7950`,
`6.6 = 2*3.3`, `6.6*227 = 1498.2`, `26 = 5^2+1`, `52 = 2*26`, `2(H^2+1) <= 52 rho^2 <= 10^12 rho^2`.

## Files

`three_bodies/leaves/b4-s1-excursions-repair-h-bound-constants.chem.py` (this leaf's program).
Related: `r2-g1-drift-h-and-outer-bound-uniform` (Theorem U), `r2-g1-drift-scaling-general-range`
(scaling, sharp `7950`, the `H`-entries), `s1-spin-and-energy-drift-whole-excursion` (Lemma I, A,
B), `b4-s1-excursions-sharp-drift-constants` (matched constants, monotone-`H` table, Corollary C),
`b4-s1-excursions-repair-source-inputs` (proves the general-`H` H1/H2/N18),
`b4-m1-margin-local-05-uniform-dr` (the `sorry` this leaf replaces).
