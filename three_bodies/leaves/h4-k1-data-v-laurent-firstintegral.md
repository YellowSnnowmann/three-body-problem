# H4 k1-data: the reduced action `v`, the two-power loss, and the actual weight-six generator

Lemma `h4-k1-data-v-laurent-firstintegral`. Program:
[h4-k1-data-v-laurent-firstintegral.chem.py](h4-k1-data-v-laurent-firstintegral.chem.py).

**Status: the literal lemma is proved; the *rescue* it was meant to support is refuted, and
the refutation is carried through to the parent contract. Node H is not closed.** The program
checks, in exact rationals, the Laurent form, the valuation law, the exact multipole expansion
of the interaction, and the two-power loss for the **actual** generator. It rests on one named
sorry, `H21-NORMAL-FORM`. Every join that no program checks is listed in §9.

---

## 0. What this leaf settles

The predecessor proved the literal lemma

> `v = A(Λ) p⁻³ + B(Λ) p⁻¹`, with `A, B` rational functions of `Λ = p H` alone,

and **refuted** the inference drawn from it ("Strategy A": *because the coefficients are first
integrals of the fast flow, the two powers of `p` that `v` carries never appear in the actual
H21 normal form, so the contract's `p^(n−3)` and `p^6` powers hold*).

This version goes further in three ways.

1. It **derives** the actual weight-six interaction term (the quadrupole, the leading term of the
   weight-six remainder `Z_6`) from the explicit interaction `Ψ` of note 95, instead of reading it:
   the dipole cancels and the quadrupole is
   `ψ_6 = γ (3(N·q)² − |q|²) / (2|Y'|³)`.  (§5.)
2. It states the rescue as an **equivalence**: the success criterion holds *iff* the `Λ`-row of
   the generator vanishes to two extra orders — and shows this failure for the actual generator,
   not only for a countermodel.  (§6, §7.)
3. It fixes the **sharp obstruction** and its consequence: the only repair is the reindex
   `n → n+5`, and the `d`-ledger `β0 = 9, β1 = 0, b0 = 36` is untouched.  (§8.)

Nothing is weakened. The rescue is not rescued.

---

## 1. Sources

Read in full for this leaf:

- `three_bodies/notes/183-b-polar-torque.md` — the contract reduced action `v`, the constants
  `ρ, ν, γ, σ`, the H21 normal form `E = −1/(2I²) + ρB − ⟨Ψ⟩ + p¹²D + O(p^n)`, the family
  invariant `Λ = pH`, the reduced pair `φ′=v, v′=Λ_inst X Y_1`, `Λ_inst > 0`.
- `three_bodies/notes/95-b-forced-pair.md` — the explicit interaction
  `Ψ = λ[α/|Y+βq| + β/|Y−αq| − 1/R]`, `λ = γ/ν`, `ν = αβ`, and the scalings `Y' = p²Y`.
- `three_bodies/leaves/h21-equivariant-normal-form.md` — the invariant
  `E_s = H0 + ρB − Ψ̄ + M_s + Z_s`, `Z_6 = −(Ψ − Ψ̄)`, `G_s = χ(Z_s)`,
  `Z_{s+1} = {ρB, G_s} + (rest − A rest)` at weight `s+3`, **and the fact that the mean part is
  retained** in the normal form.
- `three_bodies/leaves/h4-k1-data-angle-s4a.md` — the exact scaling
  `v = ρ(K−Λ²)/(2Λ) p⁻³ − (1/(2ρΛ)+σ) p⁻¹`, `dv/dΛ` leading coefficient non-zero, the countermodel
  `F_a`, and the open obligation **S4a-RESCUE**.
- `three_bodies/leaves/h4-k1-data-cart-s4a.md` — the refutation of the contract's S4a; the
  physical/clocked row table (the `v,u,t_I` rows lose two powers); the arc-point computation
  `dΛ/dt = 3γ/(4ρ) p⁷`, `Δv = 3γC_H/(8ρ) p⁴`.
- `three_bodies/leaves/h4-k1-data-quadrupole-v-coeff.md` — `ψ_6 = γ(3(N·q)² − q·q)/(2|Y'|³)`,
  `ψ̃ = 3γ cos²β cos(2s)/(4|Y'|³)`, `Δv = (3γC_H/(8ρ)) sin(2β) sin(2s) p⁴ + O(p⁶)`; the refutation
  of `‖Φ̃−id‖ ≤ C p⁶ d⁻⁹`.
- `three_bodies/leaves/h4-k1-data-no-weaker-theorem.md` — the dichotomy (Strategy A vs C), the
  valuation law `val({v,F}_p) = m−3`, and that no relabelling removes the deficit.
- `three_bodies/leaves/r2-g2-corrected-interface-contract.md` — the statement H41′, S4a,
  `W = C_W p⁻³d⁻³`, `n = N+27`, `b0 = β0 + 27β1 + 27 = 36`.
- `three_bodies/leaves/h41-section-chart-uniform.md` — the reduced chart `z = (u₁,u₂,φ,v)`, the
  chart bracket, and `dC/dH ≤ −ρ/2`.
- `three_bodies/leaves/h4-k1-data-beta0-ledger-reconcile.md`, `…-reindex-n5.md`,
  `…-contract-correct.md` — the `d`-ledger `β0 = 9, β1 = 0, b0 = 36` and the sibling consequences
  (reindex, corrected contract).

Quoted only (nothing here rests on them):

- `LEAF_B.md` node H tree; `H-README.md`, `H-ROUND2.md`, `H-ROUND3.md` syntheses (the "core k1"
  verdict table: *10 leaves, 9 conditional, 1 refuted*).

No external paper is used. No source is marked read that was not opened.

---

## 2. Setup

The fast family is frozen. Let `p` be the family parameter (a positive rational in the checks)
and let the mass constants be `ρ, ν, γ > 0`, `σ`, with `K > 0` the family constant entering the
total spin `|L| = ρ√K / p`. Write

```
C = (|L|² − 1 − ρ²H²)/(2ρH),    Λ = pH,     v = (C − σp)/p².
```

`Λ` is the outer Kepler invariant `|Y' × V'|`; `v` is the reduced action conjugate to the slow
angle `φ` (note 183). Because `|L|² = ρ²K p⁻²` and `H = Λ/p`,

```
2ρH     = 2ρΛ p⁻¹,
|L|² −1 = ρ²K p⁻² − 1,
C       = (ρ²(K−Λ²) p⁻² − 1) · p/(2ρΛ).
```

Substituting and multiplying by `p⁻²` gives the exact Laurent form.

---

## 3. The exact Laurent form (literal lemma — proved)

```
C = ρ(K−Λ²)/(2Λ) · p⁻¹  − p/(2ρΛ),
v = C p⁻² − σ p⁻¹
  = ρ(K−Λ²)/(2Λ) p⁻³ − (1/(2ρΛ) + σ) p⁻¹.
```

So with

```
A(Λ) = ρ(K−Λ²)/(2Λ),      B(Λ) = −(1/(2ρΛ) + σ),
```

`v = A(Λ) p⁻³ + B(Λ) p⁻¹`, supported on exactly the powers `−3` and `−1`. The two coefficients are
rational functions of `Λ` alone: `2Λ A = ρ(K−Λ²)` and `2ρΛ (B + σ) = −1` are polynomial identities
in `Λ`, and the definition of `v` uses no `q`, no fast angle, and no `φ`. This is exactly the
literal lemma. Checked (`the_exact_laurent_form_holds…`, `v_is_supported_on_exactly_the_powers…`,
`each_laurent_coefficient_is_a_rational_function…`).

The derivatives are

```
A′(Λ) = −ρ(K + Λ²)/(2Λ²) < 0,       B′(Λ) = 1/(2ρΛ²).
```

`A′` never vanishes for `Λ > 0`: `K + Λ² > 0` and `ρ > 0`. At the zero `Λ² = K` of `A` itself,
`A′ = −ρ ≠ 0`. Hence

```
dv/dΛ = A′(Λ) p⁻³ + B′(Λ) p⁻¹
```

has a **non-zero** leading coefficient `A′(Λ)` at the `p⁻³` order. This is the crux of the whole
leaf: at the very place where `A` vanishes, `A′` does not. Checked
(`the_derivative_of_the_leading_coefficient_never_vanishes`).

---

## 4. The valuation law (sharp — proved)

In the corrected contract chart the Poisson bracket is the outer bracket scaled by `p/ρ`
(the chart transfer; see §9, join `J-CHART`). Since `p` is a fixed family parameter,
`{p, F}_p = 0`, and `v` depends only on `Λ` (given the family), the chain rule is exact:

```
{v, F}_p = (dv/dΛ) {Λ, F}_p = (A′(Λ) p⁻³ + B′(Λ) p⁻¹) {Λ, F}_p.        (★)
```

Let `F` be a generator of weight `s` whose `Λ`-row has leading exponent `m` and leading
coefficient `c_m(Λ) ≠ 0`. Its `Λ`-bracket `{Λ, F}_p` has leading exponent `m` and leading
coefficient `a_m(Λ)` (a non-zero function of `Λ`; for the weight-`s` apsis model,
`{Λ, F_a}_p = −(1/ρ) p^{a+1} r⁻³`, so `m = s+1`). By (★) the v-bracket is

```
{v, F}_p = A′(Λ) a_m(Λ) p^{m−3} + O(p^{m−1}),
```

with `A′(Λ) a_m(Λ) ≠ 0`. Therefore

> **Valuation law.** `val({v, F}_p) = val({Λ, F}_p) − 3` **exactly**, the leading exponent of the
> `v`-row sits **two powers below the weight** `s` (since `m = s+1`, `m−3 = s−2`), and the
> leading coefficient is non-zero.

Checked (`the_valuation_law_lowers_the_lambda_row_by_exactly_three`,
`the_v_bracket_keeps_two_fewer_powers_than_the_lambda_bracket`): for orders `a = 6,7,9,13,30`,
the `Λ`-row sits at `a+1` and the `v`-row at `{a−2, a}`, with positive `p^{a−2}` coefficient
`(K+Λ²)/(2Λ² r³)`.

This is the fact the contract's S4a (H41′) contradicts: it assigns the reduced-action rows the
same powers as the `Λ,Y` rows, losing these two powers. That loss is a `p`-effect only; it carries
no `d`-power. (The `d`-ledger is §8.)

---

## 5. The actual weight-six interaction term, derived (new)

The predecessor took the identity of the actual weight-six interaction term with the quadrupole as
a read join (`ACTUAL-NF-ORDER-SIX`). It need not be read: the interaction of note 95 determines it.
(The quadrupole is the leading term of the weight-six **remainder** `Z_6 = −(Ψ − Ψ̄)`; the
normal-form **generator** is its primitive `G_6 = χ(Z_6)`, treated in §6.)

Note 95 gives, in the two-body-relative variables (`q = pos₂−pos₁`, `Y` the third body relative to
the pair centre, `R = |Y|`, `ν = αβ`, `λ = γ/ν`),

```
Ψ = λ [ α/|Y + βq| + β/|Y − αq| − 1/R ].
```

Expand one inverse distance in a formal parameter `ε` along a fixed direction `d`:

```
1/|Y + ε d| = (1/R) [ 1 − (d·Y)ε/R² + (3(d·Y)² − |d|²R²) ε²/(2R⁴) + O(ε³) ],   R² = |Y|².
```

The program checks this **without a square root**: with `S = Y·Y`, the squared truncation
`(Σ w_k ε^k)²` equals the coefficient series of `|Y+εd|⁻²` to order `ε²`, both sides carrying the
same rational `S` (`the_interaction_truncation_is_exact_to_the_quadrupole`). Applying it to the two
directions `βq` and `−αq` and recombining with weights `α, β`:

- the `ε¹` coefficient is `α·(−β(q·Y)/R²) + β·(+α(q·Y)/R²) = 0` — the **dipole cancels** (this is
  the centre-of-mass cancellation of note 95); and
- the `ε²` coefficient is `ν (3(N·q)² − |q|²)/(2R²)`, with `N = Y/R`, `ν = αβ`.

Checked (`the_dipole_of_the_interaction_cancels`,
`the_quadrupole_of_the_interaction_is_the_expected_monomial`). Multiplying the quadrupole by
`λ/R` and using `λν = γ`, `1/(R²·R) = 1/R³`,

```
Ψ = γ (3(N·q)² − |q|²)/(2R³) · ε² + O(ε⁴),       i.e.  ψ_6 = γ (3(N·q)² − |q|²)/(2|Y'|³),
```

the quadrupole of `h4-k1-data-quadrupole-v-coeff`, here derived rather than read. This removes
the read join for the *shape* of the weight-six interaction term. On the circular orbit `q(s) = (cos s, sin s, 0)`,
`Y' = N(β)` with `|Y'| = 1`, its zero-mean part is

```
ψ̃_6 = 3 γ cos²(β) cos(2s)/4,        ∂_β ψ̃_6 = −3 γ sin(2β) cos(2s)/4,       (†)
```

checked at exact rational points of the unit circle
(`the_sharp_quadrupole_gives_the_circular_oscillation`).

What remains joined by reading: the **power** `p⁶` (the scaling `Y' = p²Y` that places the
quadrupole at order `p⁶`, join `J-PSCALE`) and the normal-form realisation `Z_6 = −p⁶ψ̃_6 + O(p⁸)`
(the sorry `H21-NORMAL-FORM`). The functional form `ψ_6`, the dipole cancellation, and the
circular oscillation (†) are shown.

---

## 6. The two-power loss, for the actual construction (new)

The weight-six step of the normal-form recursion of `h21-equivariant-normal-form` has **remainder**
`Z_6 = −(Ψ − Ψ̄) = −p⁶ ψ̃_6 + O(p⁸)` (`Ψ̄ = ⟨Ψ⟩` the fast average) and **generator**
`G_6 = χ(Z_6) = −p⁶ U + O(p⁸)`, with `U = χ(ψ̃_6)`. The near-identity map `Φ̃_n` is the composite
of the time-one maps of the generators, so its first factor is `Φ_{G_6}` and the weight-six
`v`-displacement is `{v, G_6}_p`, not `{v, Z_6}_p`. Both objects have a non-zero `Λ`-row, but with
**different trigonometric factors**, so their evaluation points differ. On the circular arc
`ψ̃_6 ∝ cos(2s)` is **not** a first integral of the fast flow, and its outer `Λ`-bracket is non-zero.
Using (†) and the outer
bracket `{Λ, ψ̃_6}_outer = ∂_β ψ̃_6` (the conjugate-pair relation, derived from the outer Kepler
chart in `h4-k1-data-quadrupole-v-coeff` §3.1, eq. 12),

```
{Λ, Z_6}_p = −p⁶ {Λ, ψ̃_6}_p = −p⁶ (p/ρ) ∂_β ψ̃_6 = (3 γ sin(2β) cos(2s)/(4ρ)) p⁷,
```

which is non-zero at `β = π/4, s = 0` (there `sin(2β) cos(2s) = 1`), so `val({Λ, Z_6}_p) = 7`
there. (At `β = s = π/4` this coefficient is `0`, since `cos(2s) = 0`; the earlier draft wrongly
located the value `3γ/(4ρ)` there.)

**The generator.** On the circular arc `|Y'| = 1`, `U = χ(ψ̃_6) = 3γ cos²(β) sin(2s)/8` (the
primitive of `ψ̃_6`, checked in `h4-k1-data-quadrupole-v-coeff`), so
`∂_β U = −3γ sin(2β) sin(2s)/8` and

```
{Λ, G_6}_p = −p⁶ {Λ, U}_p = −p⁶ (p/ρ) ∂_β U = (3 γ sin(2β) sin(2s)/(8ρ)) p⁷,
```

non-zero at `β = s = π/4`, with `val({Λ, G_6}_p) = 7`. This is the `Λ`-row of the actual first
near-identity factor; it agrees with `h4-k1-data-cart-s4a` (`ΔΛ = 3γ/(8ρ) p⁷` at `β = s = π/4`) and
`h4-k1-data-quadrupole-v-coeff`. Applying the valuation law (★) to the generator,

```
{v, G_6}_p = (A′(Λ) p⁻³ + B′(Λ) p⁻¹) · (3γ sin(2β) sin(2s)/(8ρ)) p⁷ + O(p⁹)
           = (3γ/(8ρ)) A′(Λ) sin(2β) sin(2s) p⁴ + O(p⁶),
```

with `A′(Λ) ≠ 0`. The remainder's own bracket is of the same order,
`{v, Z_6}_p = (3γ/(4ρ)) A′(Λ) sin(2β) cos(2s) p⁴ + O(p⁶)`. Hence

> **The actual weight-six `v`-displacement is `O(p⁴)`**, not `O(p⁶)`, and its `p⁴` coefficient is
> non-zero.

Checked (`the_actual_order_six_v_displacement_is_p_to_the_fourth`): the generator's `Λ`-row sits at
`p⁷` and the `v`-row at exactly `{4, 6}`, with `p⁴` coefficient `A′(Λ)·c ≠ 0` for
`c = 3γ sin(2β) sin(2s)/(8ρ)`. This is the same `p⁴` as the predecessor's
`Δv = (3γC_H/(8ρ)) sin(2β)sin(2s) p⁴` path — now obtained for the actual generator by the chain
rule, not by a separate computation.

---

## 7. The rescue is equivalent to a two-order vanishing, and it fails

The rescue (Strategy A) claims the contract's powers hold because the coefficients are first
integrals. Stated sharply, it needs the `v`-row of a weight-`s` generator to sit at `p^s`, i.e.

```
{v, Z_s}_p = O(p^s)   ⇔   {Λ, Z_s}_p = O(p^{s+3})     (by (★), m − 3 ≥ s),
```

a vanishing of the `Λ`-row to **two** extra orders. This is the dichotomy of
`h4-k1-data-no-weaker-theorem`, and the equivalence is checked
(`the_rescue_is_equivalent_to_a_two_order_vanishing_of_the_lambda_row`).

For the **actual** construction, §6 gives `{Λ, G_6}_p = O(p⁷)` (the generator; the remainder
`Z_6` has the same order), whereas the rescue needs
`O(p⁹) = O(p^{6+3})`. The condition fails by exactly the two powers.

The deeper reason the rescue cannot succeed, and the reason it is not merely a bookkeeping slip:

> `ker{H0, ·}` — the first integrals of the fast flow — are the **fixed points** of the fast
> averaging `⟨·⟩`, and the H21 normal form **retains** its mean part. A term with zero fast-mean is
> the one the normal form *kills*; an invariant is precisely the part that **survives**. So
> "the coefficients are first integrals" is the **cause** of the two-power loss, not its cure:
> the surviving mean part is exactly what drags the `v`-row down by the two powers of `p`.

Checked (`an_invariant_of_the_fast_flow_is_a_fixed_point_of_averaging_not_killed`): a
`Λ`-only term is a fixed point of the fast average (`⟨c⟩ = c`), while a zero-mean term averages to
zero. The rescue inverts the logic; **it is refuted.**

A separate rescue (Strategy B — pass to a *different* reduced action chart and prove the whole
downstream contract applies to it) is a different statement. It is **not** refuted here and **not**
established; it is open (§8) and is not what this leaf claims.

---

## 8. Consequences for the parent (the refutation carried through)

The parent is the corrected-interface contract H41′ (`r2-g2-corrected-interface-contract`), whose
S4a asks, at each order `n`, for `‖Z‖_{C⁹} ≤ C_n d^(−(β0+β1 n)) p^n`. The transfer
`r3-k1-data-s4a-chart-transfer` proves the equivalent `p^(n−3)` at its order `n` and reindexes
`n → n+3` to reach `p^n`; quoted in that transfer form, S4a reads

```
‖Z_n‖_{C⁹} ≤ C_n d^(−(β0+β1 n)) p^(n−3),      ‖Φ̃_n − id‖ ≤ C p⁶ d^…   (contract in the transfer's p^(n−3) form)
```

The reduced-action rows, by §4–§6, lose two powers of `p` relative to the `Λ, Y, V` rows:

```
correct, in place:   ‖Z_n‖ ≤ C_n d^(−(β0+β1 n)) p^(n−5),   ‖Φ̃_n − id‖ ≤ C p⁴ d^…      (S4a′)
near-identity:       the p⁶ clause of the contract is FALSE; the true near-identity is p⁴.
```

Both deficits are `−2` and move together, so the *form* of S4a is recovered by the reindex
`n → n+5`: `‖Z_{N+5}‖ ≤ C_N d^(−…) p^N`. This is the repair of `h4-k1-data-reindex-n5`; it is
**not** unconditionally established here (it needs the constant collection of the other k1-data
leaves), but the two-power shift it rests on is.

The `d`-ledger is untouched. With `W = C_W p⁻³d⁻³`, `n = N+27`, and the contract normalisation
`β0 = 9, β1 = 0`,

```
b0 = β0 + 27 β1 + 27 = 9 + 0 + 27 = 36,      b1 = β1 = 0,
```

checked (`the_d_ledger_survives_the_reindex`, `the_contract_powers_are_off_by_exactly_two`). The
deficit is purely in `p`; no `d`-power changes, so `b0 = 36` (and the `KAPPA_o1`/`REM_C8` `d`-slopes
of `h4-k1-data-contract-correct`) survive the reindex. This agrees with
`h4-k1-data-beta0-ledger-reconcile`.

**Net effect on node H.** The literal lemma stands, but the two-power claim the contract needs is
**false as written**; S4a is **open** in its corrected form S4a′ (reindex plus constant
collection), and the near-identity `p⁶` clause is struck. Node H is **not** closed by this leaf.

---

## 9. Joins made only by reading, and the remaining sorry

Joins — asserted here from reading, not checked by the program:

- **`J-CHART`.** The corrected-chart bracket equals `(p/ρ)×` the outer bracket on the physical
  variables, so `{Λ, F_a}_p = −(1/ρ) p^{a+1} r⁻³`. Read from `h41-section-chart-uniform` and note
  183. The valuation law uses only that the bracket scales the `Λ`-row by *some* `p`-power and a
  `Λ`-dependent factor; the *exponent* `a+1` is the joined part. The outer bracket's action on a
  function of the arc angle, `{Λ, F}_outer = ∂_β F`, is read from `h4-k1-data-quadrupole-v-coeff`
  §3.1 (eq. 12); §6 uses it, the program does not check it.
- **`J-PSCALE`.** The scaling `Y' = p²Y` that places the interaction quadrupole at order `p⁶`
  (equivalently `ε² ~ p⁶`). Read from note 95 / `h4-k1-data-cart-s4a`.
- **`J-CLOCK`.** The passage from the unclocked `v`-row exponent `s−2` to the clocked `s−5` via the
  normal-form clock `χ`, and that the downstream contract inequality is evaluated in the clocked
  variable. Read from `h4-k1-data-cart-s4a` and `r3-k1-data-s4a-chart-transfer`. The **two-power
  deficit** itself is shown (§4–§6); only the single extra `−3` of the *clocking* is read.
- **`J-SIGN`.** That the weight-six remainder is `Z_6 = −(Ψ − Ψ̄)` with the sign of the `h21`
  recursion, that its single weight-six source is the interaction quadrupole, and that the
  generator is its primitive `G_6 = χ(Z_6)` with `{H0, G_6} = −Z_6`. Read from
  `h21-equivariant-normal-form` (the invariant and step `s`). §5–§6 use the sign and the
  remainder/generator distinction; the program does not check them.
- **`J-LEDGER-VALUES`.** The contract normalisation `β0 = 9`, `β1 = 0` (read from
  `r2-g2-corrected-interface-contract`); the arithmetic `b0 = 36` is shown.
- **`J-CONSTANTS`.** `K > 0`, `ρ > 0`, `γ > 0`, `ν = αβ`, `λν = γ`, `σ` the family shear — from
  notes 183 and 95.

Named sorry (one), in the program:

- **`H21-NORMAL-FORM`.** That the H21 normal-form construction of `h21-equivariant-normal-form`
  realises `Z_6 = −(Ψ − ⟨Ψ⟩) = −p⁶ ψ̃_6 + O(p⁸)` on the real arc tube (its estimates J4–J6 and the
  tube J2/J3) is inherited and not re-derived here. §5 derives `ψ_6` itself from note 95; only the
  normal-form *construction* is taken from `h21`.

So the chain `v`-form → valuation law → actual weight-six term → two-power loss is shown, with the
weight-six interaction term's *shape* derived (and the generator taken as its primitive `χ`), and
the *weight-6 realisation* (the normal form) taken on the sorry.

---

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h4-k1-data-v-laurent-firstintegral.chem.py
  exact Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
  v bracket at order 6: {4: Fraction(3, 16), 6: Fraction(-1, 16)}
  quadrupole coefficient (unnormalised): -52/225
  invariant fixed by averaging, not killed; the two powers are retained
  …: not finished (17 theorems; resting 1 on sorry)

uv run chemlean --sorries …   →  H21-NORMAL-FORM  (one sorry, named above)

uv run ruff check …           →  All checks passed!
uv run ruff format --check …  →  1 file already formatted
```

All 17 theorems check; exactly one rests on a named sorry. No float appears in the program — every
quantity is an exact `Fraction`. The `-52/225` printed is the quadrupole coefficient at one test
vector (`Y' = (2,1,0)`, `q = (1,−1,3)`, `α = 1/3, β = 2/3`), exact.
