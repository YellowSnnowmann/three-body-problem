# h4-k4-cnew-cstar-section-increment

Round: h-polar. Serves the core **k4-cnew** (move H3/H4 to `C_new` after the physical-`C`
refutation). Kind: computation. Fifth attempt (continuation after an interrupted escalation).
Program: [h4-k4-cnew-cstar-section-increment.chem.py](h4-k4-cnew-cstar-section-increment.chem.py).
`uv run chemlean` on it says "not finished (20 theorems; resting 3 on sorry, 9 on assumptions)".
`--sorries` lists exactly `S_avg_row`, `J_discrep`, `J_phase`. The 9 "on assumptions" are the
`given(...)` side conditions of the symbolic identities.

## Verdict

**proved-conditional. Strictly closed = false.** This leaf does **not** close k4 and no node is
strictly closed. It attacks the lemma itself and records the exact residue.

The lemma asks for S7a directly for `C*`: (a) `C*` has no `lam`-dependence, so `D0 C*` loses no
fast-angle derivative; (b) `D0 C* = p^4[T + O(p)]` with no derivative of `R`; (c) the true-vs-averaged
crossing shift is `O(p^12)` in `C*`; (d) the `C^j` bounds at the sections. All four are proved or
sharpened here (sections 3 to 7); the one dynamical input is the averaged row for the scalar `H`,
and section 9 shows it is **not** a black-box theorem but the finite multipole computation of note
183 sections 3 to 4, reducing to the pointwise first-order flow `B1`-`B5` (read) plus the
machine-checked means plus the bounded tail. So the residue is reads, not a `.chem.py` `sorry`
standing for "the hard part".

Nothing is weakened: the identity, the sign, the `O(p^12)` quadratic term, the `O(p^6)`
discrepancy and the exact `lam`-freeness are stated exactly, and no bound is widened.

## What this attempt changes, beyond the fourth

| | fourth attempt | this leaf |
|---|---|---|
| `D0 C*` `lam`-dependence | exact `lam`-freeness (Lemma 3) | kept; proof re-read and kept |
| analytic radius of the slow map | `J-map` discharged (Lemma 4) | kept; but `J-map` is **reduced to the read `J-analytic`**, not discharged outright (section 5) |
| `C^j` bound | via Lemma 4 + Cauchy (Lemma 5) | kept; the "no loss" reason isolated |
| discrepancy / crossing shift | `O(p^6)`, no `J-shift` (Lemma 6) | kept; `O(p^12)` crossing piece located |
| residue | "`S_avg_row`, the single irreducible dynamical input" | **sharpened (section 9): `S_avg_row` reduces to the checked means + the read flow `B1`-`B5` + the bounded tail; it is not a black-box sorry** |
| obstruction | frozen integral vanishes; row is the `H` row | kept, with the reason corrected: the frozen integrand's leading term is `∝ Wxy`, whose circle mean vanishes (`mean(Wxy)=0`), not because it is a total derivative (section 9); reconciled with the sibling `rows34` (O1: frozen-mean deficit exactly `5νXY1/16`) |
| `C_new` contrast | `p^{9-3j}` loss, fails at `j = 2` | kept |

The fourth attempt's framing "single irreducible dynamical input" and the sibling
[h4-k4-cnew-cstar-rows34](h4-k4-cnew-cstar-rows34.md)'s "S_avg_row is not independent" are both
right at their level; section 9 reconciles them: `S_avg_row` is irreducible as a *dynamical
estimate* (no algebra of `C*`, no frozen mean, no conservation law supplies it), but it is *not* a
black-box theorem — it is a finite computation from `⟨Ψ⟩` that reduces to the read flow `B1`-`B5`.

### Second repair round

This round applies the independent verdict's repairs to the same claim, without weakening it:

1. **Obstruction derivation corrected (section 9(b), program theorem renamed
   `the_frozen_integrand_has_zero_circle_mean`).** The frozen integrand's leading term is
   `∝ Wxy`, and it vanishes by the harmonic mean `mean(Wxy)=0` (note 183 section 3), **not** by
   being a total `θ`-derivative: `dt/dθ` depends on `θ` through `Ω`, so the old factorization
   `(dt/dθ)|_0 ∮ d_theta⟨Ψ⟩dθ` was invalid. The conclusion (the frozen `p⁴` signal is zero at
   leading order) is unchanged; only the reason is corrected.
2. **Order fixed and `J-map` re-stated (section 5).** `dH/dθ = Δ·D0 H = O(p⁷)`, not `O(p⁵)`
   (`d(X,Y1)/dθ = O(p⁴)` because `D0(X,Y1)=O(p)`); `sup|W| = O(p³)` is still set by `du/dθ`, so
   the radius bound stands. `J-map` is now stated as **reduced to the read `J-analytic`**, not
   discharged outright; the analyticity with a `p`-independent radius is stronger than note 183
   section 1's literal `C^k` statement, and is recorded as an honest extra read.
3. **Cauchy sup taken on the complex polydisc (section 6).** The sup is taken on the concentric
   complex polydisc of radius `ρ1 < ρ0` (not merely on the real `D_k`), and the extension of the
   real-domain row bound to that polydisc is part of the `J-Cauchy` read.

The remaining residue is unchanged: `S_avg_row`, `J_discrep`, `J_phase` (reads), and the joins
`J-lamfree`, `J-analytic`, `J-L`, `J-C*`, `J-Cauchy`, `J-compose`. The leaf stays
**proved-conditional**; it is not strictly closed.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full, this session.**
  Taken from it: the normal form (1) `E = −1/(2I²)+ρB−⟨Ψ⟩+p¹²D+O(pⁿ)` with `D` free of the inner
  mean longitude; `L = s+ρh`, `p = ρ√K/|L|`, `a0 = 3γ/(4√K)`, `ρ = γ/(Kν)`, `σ = ν√K/(2γ)`, `w = 5δ/4`;
  the band `0 < b0 ≤ −B/p² ≤ b1 < K/2`; `H = |h| = √K/p + O(1)`; `{H,F} = −d_theta F/ρ`; the section
  `θ = 0`; `D0` the increment between sections divided by `Δ = 2π a0 p³`; "a revolution takes
  `O(p⁻³)` time"; `dH/dt = ∂_θ⟨Ψ⟩/ρ`; `dC = −(ρ + C/H) dH`; `dC/dθ = −2 a0 p³ W x y + O(p⁵)`;
  `Ω = −2 a0 p³ c W x² + O(p⁶)`; `dθ/dχ = 1 − Ω`, `R = Q/W`, `W = 1+Xx+Y₁y`; ("the frozen mean of
  `x y W` is zero", the within-circuit integration by parts with primitives `−x³/3, y³/3`, and the
  three means of section 4, giving `T = Λ X Y₁`).
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 5. **Read.** `Q1` to `Q7`,
  `J-rate`; Step 1 `|D0 C|_N ≤ Γ p⁶`; Step 2 the trajectory term `O(p⁹)`; Step 4 the section shift
  `O(p¹⁰)`. This is `J_discrep`'s source.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 3, 6. **Read.** S7a and the row
  `D0 C = p⁴[T + O(p)]` for `C` in the coordinates of (1); `E1`, `E2`; the physical-`C` refutation.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 8 (iv). **Read.** The exact differential
  `dC* = −(ρ + C*/H) dH`, the loss `O(p^{9−3j})` of the task's `C_new`, "no derivative loss comes from
  the function" for `C*`.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 3 to 5. **Read.** `dC_new/dθ =
  O(p⁵)` at `y = 0`; the physical `C_old` refuted; the crossing shift `O(p¹²)`.
- [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md). **Read.** `S-lie`, `S-H`, and
  `‖R‖_{k,D_k} ≤ K_R p¹²`. Not used here (no derivative of `R` appears).
- [h4-k4-cnew-cstar-rows34](h4-k4-cnew-cstar-rows34.md) sections 3, 8, 9, 10. **Read.** Rows 3 and 4
  for `C*`; its O1/O2 obstructions; its residue ledger; its `S_disc` is this leaf's `J_discrep`;
  its claim that `S_avg_row` reduces to the means + `S1_tail` + `S3/S4/S5`.
- [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) sections 2 to 5. **Read.**
  The scalar normal form; `D0 C*` draws only on the slow return map; `S-ecc`, `S-D0` not needed.
- [r2-g5-xy-drift-remainder](r2-g5-xy-drift-remainder.md) (header + sections 1, 5 to 8). **Read.**
  The pointwise first-order flow `B1` to `B5`; the `O(p⁶)` remainder `E'`; the `O(p⁵)` visible `v` term.
- Newtonian quadrupole `γ a² P2(q.N)/R³`. **From memory**, used only as a check of `P0`, never a
  premise.
- No outside paper. No float is used as proof.

## Joins made by reading (no program checks them)

1. **J-lamfree.** In the coordinates (1) the normal-form energy `E` is free of the inner mean
   longitude `lam`: `⟨Ψ⟩` is the `lam`-mean, `D` is `lam`-free (note 183 section 1), and `H0`, `ρB`
   are `lam`-free. **Essential** (Lemma 3).
2. **J-analytic.** `E` is analytic on the band with a radius `δ > 0` independent of `p`, and the
   section `θ = 0` is transverse (`dθ/dt` bounded below). Read from note 183 section 1 ("on a
   smaller domain, with any preassigned finite number of derivatives"). **Essential** (Lemma 4).
   The complex-analytic form with a `p`-independent radius is **stronger** than note 183's
   literal `C^k` statement; it is an honest extra read, and `J-map` is displaced onto it, not
   proved.
3. **J-L.** `|L|` is exact under `Φ` (every generator is rotation invariant; note 183 section 1).
   Already `S-lie` of the sh-remainder leaf.
4. **J-C\*.** `C* = f(H)` with `f` analytic in `H` on the band with a `p`-independent radius (`f`'s
   pole is at `H = 0`, distance `~1/p`). Elementary, checked in the program's order arithmetic.
5. **J-Cauchy, J-compose** (section 5). Cauchy's inequality on a polydisc, and the composition of
   analytic maps, are textbook; not proved by a program.
6. **S_avg_row, J_discrep, J_phase** — the three named `sorry`, section 10. Section 9 reduces
   `S_avg_row` further to the reads `B1`-`B5` + the checked means + the tail.

## 1. The statement, precise

**Objects.** In the coordinates (1) of note 183:

    C*(z) = (|L|² − 1 − ρ² H(z)²)/(2 ρ H(z)),      H = |h|,

with `L = s + ρh`. `C*` is the formula `C` of note 183 section 2, which is the ledger's `C_new`
(the function `C` in the coordinates of (1)). The task's `C_new := C_old ∘ Φ − {C,G}` is `C* + R`,
`R` of weight 12 (definition leaf (4.1)).

**Domain `D_k`.** The band of note 183 section 1, `0 < b0 ≤ −B/p² ≤ b1 < K/2`, inner near circular,
`|A| ≤ A1 < 1`, shrunk so that the first `k` derivatives and the analyticity radius are controlled.

**Section map.** `P`: the first return map to `θ = 0` forward. `Δ = 2π a0 p³`,
`D0 f = [f(Pz) − f(z)]/Δ`.

**Size conventions.** `ρ, a0, γ, ν, K` are fixed positive mass-ratio quantities (`O(1)`); only
`p → 0`. So `Δ = O(p³)`, `H = √K/p + O(p)`, `M = |L|² − 1 = ρ²K/p² − 1`, `ρ + C*/H = ρ(1 + O(p²))`,
`C* = O(p)`.

**Statement (K4-cstar-increment).** On `D_k`:

  (i) `D0 C* = −(ρ + C*/H) D0 H + Q`, `|Q| ≤ C p¹²` (exact reduction, Lemma 1);
  (ii) `D0 H = −p⁴[T/ρ + O(p)]` on the graph (the averaged row, `S_avg_row`), hence
       `D0 C* = p⁴[T(z) + O(p)]` with note 183's `T = Λ X Y1` (Lemma 7, given `S_avg_row` and
       `J_discrep`);
  (iii) `D0 C*` is exactly `lam`-free, and `‖D0 C* − p⁴T‖_{C^j(D_k)} ≤ C_j p⁵`,
        `‖D0 C*‖_{C^j(D_k)} ≤ C_j′ p⁴` for each fixed `j`: **no fast-angle derivative loss**
        (Lemmas 3, 4, 5);
  (iv) the true-vs-averaged discrepancy of `D0 C*` is `O(p⁶) ≤ p⁵`, inherited from `H` through the
       smooth factor; the crossing-shift piece is `O(p¹²)`; **no separate section-shift input**
       (Lemma 6).

`O(p^j)` means a quantity bounded by `C(d, V, j) p^j`.

## 2. Lemma 1: the exact reduction to the one scalar `H`, and the sign

Fix `|L|`; put `M = |L|² − 1`. `C*(z) = C(H(z))` with `C(H) = (M − ρ²H²)/(2ρH)`.

**Lemma 1.** For every `M > 0`, `ρ > 0`, `H > 0`, `H' > 0`,

    C(H') − C(H) = −(ρ + C(H)/H)(H' − H) + (H' − H)² M / (2 ρ H² H').                (2.1)

*Proof.* `C(H) = M/(2ρH) − ρH/2`, so `C(H') − C(H) = (H' − H)[−M/(2ρHH') − ρ/2]`. Also
`ρ + C(H)/H = ρ/2 + M/(2ρH²)`, so `−ρ/2 − M/(2ρH²) + (H' − H)M/(2ρH²H') = −ρ/2 − M/(2ρHH')`,
which is the bracket. QED. Checked symbolically for all `M, ρ, H, H'` (program section A). The case
`H' = H + dH` gives the exact differential `dC* = −(ρ + C*/H) dH` at fixed `|L|`.

With `H' = H ∘ P` at fixed `|L|`, (2.1) is exactly

    D0 C* = −(ρ + C*/H) D0 H + Q,   Q = Δ (D0 H)² M/(2 ρ H² H'),  H' = H ∘ P.           (2.2)

This is **exact for any flow** (true or averaged): an algebraic identity in `H, H'`, with `|L|`
conserved (J-L). No derivative of a fast function appears.

**Sign.** `ρ + C*/H = ρ/2 + M/(2ρH²) > 0`, so `dC*/dH = −(ρ + C*/H) < 0`. Hence if
`D0 C* = p⁴ T` with `T > 0` (note 183's row on the barrier region), then `D0 H < 0`:

    D0 H = −p⁴[T/ρ + O(p)].                                                             (2.3)

The third attempt's intermediate `+p⁴T/ρ` would give `D0 C* = −p⁴T(1 + O(p²))`, the wrong sign
(program: `the_slow_increment_has_the_opposite_sign_of_the_C_increment`).

**The quadratic term.** `M/(2ρH²H') = O(p)`: with `H = κ/p + O(p)` (`κ² = K`), `M = ρ²K/p² − 1`, the
factor is `p` times a smooth bounded quantity. `D0 H = O(p⁴)`, `Δ = O(p³)`, so `|Q| = O(p^(2·4+3+1)) =
O(p¹²)` (program section B). The linear factor `ρ + C*/H = ρ(1 + O(p²))` is smooth and bounded.

## 3. Lemma 2: the scalar identity `dH/dt = d_theta⟨Ψ⟩/ρ + O(p¹²)` along the true flow

**Lemma 2.** In the coordinates (1), along the true flow, `dH/dt = d_theta⟨Ψ⟩/ρ + O(p¹²)`. Hence

    D0 H = (1/(ρ Δ)) ∮ d_theta⟨Ψ⟩ dt + O(p⁶).                                           (3.1)

*Proof.* `E = H0 + ρB − ⟨Ψ⟩ + N` with `N = p¹²D + O(pⁿ)` of weight `≥ 12`. So
`dH/dt = {H,E} = {H,H0} + ρ{H,B} − {H,⟨Ψ⟩} + {H,N}`. `H0 = −1/(2I²)` depends on `I` alone and
`{H,I} = 0` (`H` generates the outer rotation, which fixes the inner binary; J-hbracket of the
sh-remainder leaf), so `{H,H0} = 0`. `B` is the outer binding, a function of the outer Kepler
invariants, all invariant under the rotation generated by `H`, so `{H,B} = 0`. `{H,⟨Ψ⟩} =
−d_theta⟨Ψ⟩/ρ` (note 183 section 3, ledger E1), so `−{H,⟨Ψ⟩} = d_theta⟨Ψ⟩/ρ`. `{H,N} = −d_theta N/ρ =
O(p¹²)`. Integrating over one circuit (time `O(p⁻³)`) and dividing by `Δ = O(p³)` gives the error
`O(p¹²·p⁻³)/O(p³) = O(p⁶)`. QED. (`{H,I} = 0` and `B` invariant are the joins J-hbracket; the
program checks the exponent arithmetic `12 − 3 = 9`, `9 − 3 = 6`.)

Lemma 2 is why the row is a statement about the averaged potential `⟨Ψ⟩` and not about the weight-12
remainder: the remainder enters `D0 H` only at `O(p⁶)`. It also isolates the **one** dynamical
input: the circuit integral of `d_theta⟨Ψ⟩`.

## 4. Lemma 3: `D0 C*` is exactly `lam`-free in the coordinates (1)

**Lemma 3.** `C*` depends on `z` only through `H`, which is a function of the slow entries and is
invariant under both rotations; it is independent of `θ, lam`. In the coordinates (1), the `θ`-flow
is `lam`-free in every coordinate except `lam` itself; the return map `P`'s non-`lam` components are
`lam`-free; hence `D0 C*` is `lam`-free (modulo the `O(pⁿ)` truncation of the normal form, with `n`
chosen so `p^{n−3} ≤ p⁵`).

*Proof.* `H = |h|` is invariant under both rotations (about `m` and about `k`), so `H`, hence `C*`,
is `lam`- and `θ`-free. By J-lamfree the field `X_E` is `lam`-free: every component except
`dlam/dt = {lam,E} = ∂E/∂I` is `lam`-free, and `∂E/∂I` is `lam`-free. So the flow satisfies
`Φ^t(lam, w) = (lam + ω(w)t, Φ^t_slow(w))` with `Φ^t_slow` `lam`-free. The return map `P` is that
flow stopped at `θ = 0`, so its non-`lam` components are `lam`-free and `lam(Pz) = lam(z) +
ω(z)Δ`. Therefore `D0 C*(z) = [f(H(Pz)) − f(H(z))]/Δ` involves `z` only through the non-`lam`
entries. QED.

**Consequence (the whole content of "no derivative loss from the function").** The `C^j` norm of
`D0 C*` over the full chart equals its `C^j` norm over the **slow** entries: every derivative in
`lam` of `D0 C*` is `0`. So no fast-angle derivative can ever lose a power of `p`. This is a
strengthening of the lemma's own wording ("`lam` enters only through the slow return map"): `lam`
does not enter at all. For the task's `C_new = C* + R` the `lam`-dependent `R` does lose powers
(Lemma 9); for `C*` it cannot.

## 5. Lemma 4: the slow return map is analytic with a `p`-independent radius (J-map reduced to J-analytic)

**Lemma 4.** On `D_k` the slow part of `P` is analytic in the scaled slow entries with a radius
bounded below by `δ/2` (a constant independent of `p`), and its derivatives are `O(1)`, **given
J-analytic**.

*Proof.* Parametrize the flow by `θ` itself: `P` is the `θ`-advance by `2π`, i.e. the time-`2π` map
of the field `W = d/dθ = X_E/(dθ/dt)` restricted to the slow entries. By J-analytic, `E` — hence
`X_E` — is analytic on the band with radius `δ > 0`, and `dθ/dt` is bounded below, so `W` is
analytic with radius `δ`. Writing the circuit slope as `df/dθ = Δ·D0 f/(2π)`, the slow components
of `W` are `du/dθ = O(p³)` (the rows (2) give increments `Δ·D0 u = O(p³)` per circuit of `Δθ = 2π`),
`d(X,Y1)/dθ = Δ·D0(X,Y1) = O(p⁴)` (since `D0(X,Y1) = O(p)`), `dφ/dθ, dv/dθ = O(p⁵)`, and
`dH/dθ = Δ·D0 H = O(p⁷)` (since `D0 H = O(p⁴)`), `dI/dθ = O(p^{11})`, so `sup|W| = O(p³)` (set by
`du/dθ`). The time-`2π` map of an analytic field of sup `M` and radius `δ` is analytic on radius
`δ − 2πM = δ(1 − O(p³))`; for `p ≤ p0`, `2πM ≤ δ/2`, so the radius is `≥ δ/2`.
QED (program: `the_return_map_radius_is_the_band_radius_up_to_the_slow_field`).

So `J-map` is **not discharged outright**: it is **displaced onto** J-analytic. Given J-analytic
(`E` complex-analytic on the band with radius `δ > 0` independent of `p`, and the section `θ = 0`
transverse) and the slow field `O(p³)`, the radius is `δ(1 − O(p³)) ≥ δ/2`. The step is a read, not
a program check, and J-analytic's complex-analyticity with a `p`-independent radius is **stronger**
than the literal `C^k` statement of note 183 section 1 ("any preassigned finite number of
derivatives on a smaller domain"); that strengthening is an honest extra read. The radius bound is
`p`-independent either way.

## 6. Lemma 5: the `C^j` bounds for `C*`

**Lemma 5** (given `S_avg_row` and `J_discrep`). For each fixed `j` there is `C_j`, depending on
`(d, V, b0, b1, K, ν, γ)` and the radius `δ`, and not on `p`, with

    ‖D0 C* − p⁴T‖_{C^j(D_k)} ≤ C_j p⁵,        ‖D0 C*‖_{C^j(D_k)} ≤ C_j′ p⁴.

*Proof.* `C* = f(H)`, `|L|` constant, `H` slow, and `D0 C*` is `lam`-free (Lemma 3). So
`G(z) := C*(Pz) − C*(z) = Δ D0 C*` depends on `z` only through the slow part of `P` and through
`H(z)`. That slow part is analytic with radius `δ/2` and derivatives `O(1)` (Lemma 4); `H` is
analytic with radius `O(1)`; `f` is analytic in `H` with radius `~1/p ≫ O(1)` (J-C\*). Hence `G`
is analytic on a slow polydisc of radius `ρ0 := δ/2`. The row bounds `sup_{D_k}|G| = Δ sup|D0 C*| =
O(p³) O(p⁴) = O(p⁷)` on the real domain `D_k`.

Cauchy's inequality needs `sup|G|` on a **complex** polydisc, not merely on the real `D_k`: the
bound is taken on the concentric polydisc of radius `ρ1 < ρ0` (say `ρ1 = 3ρ0/4`) that contains `D_k`
in its interior, and extending the real-domain bound to that polydisc is part of the **J-Cauchy**
read (the extension holds with a `p`-independent constant because the radius `ρ0` is `p`-independent).
Cauchy gives `‖G‖_{C^j} ≤ (j!/ρ1^j) sup_{B_{ρ1}}|G| ≤ C_j p⁷` on the concentric smaller polydisc
that contains `D_k` (J-Cauchy). Dividing by `Δ`:

    ‖D0 C*‖_{C^j} = ‖G‖_{C^j}/Δ ≤ (j!/ρ1^j) sup |D0 C*| ≤ C_j′ p⁴.                       (6.1)

`C_j′` is free of `Δ` and of `a0` (program: `the_C_j_bound_is_independent_of_Delta`). No `p^{−3}`
per derivative appears, because `D0 C*` is `lam`-free (Lemma 3) and the polydisc radius is
`p`-independent: this is exactly the "no derivative loss" of the lemma.

**Sharper error.** `E = D0 C* − p⁴T` is `lam`-free, analytic on the same polydisc (it is `G/Δ`
minus the polynomial `p⁴T`), with `sup|E| ≤ K_0 p⁵` by the row, extended to the same complex polydisc
(J-Cauchy). Cauchy directly:

    ‖E‖_{C^j} ≤ (j!/ρ1^j) sup|E| ≤ C_j p⁵.                                               (6.2)

This is what H4 needs when it differentiates `D0` twice (program:
`the_error_of_the_row_keeps_its_order_under_differentiation`).

## 7. Lemma 6: the discrepancy and the crossing shift, without a section-shift input

The third attempt bounded the true-vs-averaged difference of `D0 C*` by splitting off a `J-shift`
input (`O(p¹⁰)` section shift). It is not needed.

**Lemma 6** (given `J_discrep`). `D0_true C* − D0_avg C* = O(p⁶)`, and the crossing-shift piece is
`O(p¹²)`.

*Proof.* By (2.2) with the **same** factor `−(ρ + C*/H)(z)` at the base point,

    D0_true C* − D0_avg C* = −(ρ + C*/H)(D0_true H − D0_avg H) + O(p¹²).                 (7.1)

The factor is `ρ(1 + O(p²)) = O(1)`. For the `H`-difference, `Δ(D0_true H − D0_avg H) =
H_true(T_true) − H_avg(T_avg)`, the start being common. Write it as

    [H_true(T_true) − H_avg(T_true)] + [H_avg(T_true) − H_avg(T_avg)].

The first bracket: along the true and averaged flows `dH/dt` differs by `{H,N} = O(p¹²)`, so
`|H_true − H_avg| = O(p¹²·p⁻³) = O(p⁹)` at equal times (J_discrep; the Lipschitz term of
`{H,E0} = d_theta⟨Ψ⟩/ρ = O(p⁶)` against `|w_true − w_avg| = O(p⁹)` is `O(p¹⁵)`, negligible). The
second bracket: `|∇H_avg| = O(1)` and `|T_true − T_avg| = O(p¹⁰)`, so it is `O(p¹⁰)`. Hence
`Δ(D0_true H − D0_avg H) = O(p⁹)`, and `D0_true H − D0_avg H = O(p⁹)/Δ = O(p⁹)/O(p³) = O(p⁶)`.
Through (7.1), `D0_true C* − D0_avg C* = O(p⁶) ≤ p⁵`. QED (program:
`the_discrepancy_is_O_p_six_without_a_section_shift_input`).

**The crossing shift is a sub-piece, not an obligation.** The `O(p¹²)` term in (7.1) is the
quadratic term of (2.1); it is inherited from `H` through the smooth factor, exactly as in the third
attempt's Lemma 5, but here it is not needed for the bound. At the section `dC*/dθ = O(p⁵)` (the
leading `−2a0 p³Wxy` vanishes at `y = 0`, so the crossing-shift contribution is
`O(p⁵)·O(p¹⁰)/Δ = O(p¹²)`, well inside `O(p⁶)` and matching the definition/section-shift leaves'.

## 8. Lemma 7: the row for `C*`, given `S_avg_row` and `J_discrep`

**Lemma 7** (given `S_avg_row` and `J_discrep`). On the barrier graph, `D0 C* = p⁴[T + O(p)]`,
`T = Λ X Y1`, `Λ = (15 − 35ν + w²)/32 > 0`.

*Proof.* `S_avg_row` gives `D0_avg H = −p⁴[T/ρ + O(p)]` for the flow of `E0`; Lemma 6 gives
`D0 H = D0_avg H + O(p⁶) = −p⁴[T/ρ + O(p)]` (the `O(p⁶)` is below the `O(p⁵)`). By (2.2),

    D0 C* = −(ρ + C*/H)(−p⁴[T/ρ + O(p)]) + O(p¹²) = p⁴(1 + O(p²))[T + ρO(p)] + O(p¹²)
          = p⁴[T + O(p)].                                                               (8.1)

Nothing is weakened: the error is `O(p)` as stated. QED.

This lemma records that restricting note 183's row to the scalar `H` and squaring with the exact
identity (2.2) reproduces it, and that the true-vs-averaged discrepancy is inside the remainder.

## 9. Lemma 8: the obstruction, and why `S_avg_row` is a read and not a black box

**(a) The `C*` row is the `H` row (kept from the fourth attempt).** (2.2) is invertible:
`D0 H = (Q − D0 C*)/(ρ + C*/H)` with `ρ + C*/H = ρ(1 + O(p²))`, `1/ρ = O(1)`, `Q = O(p¹²)`. So
`D0 C* = p⁴[T + O(p)] ⟺ D0 H = −p⁴[T/ρ + O(p)]`. No proof can close S7a for `C*` from the exact
algebra of `C*`, the torque identity, or the multipole means alone (program:
`the_row_for_C_star_is_equivalent_to_the_row_for_H`).

**(b) The frozen within-circuit integral vanishes at leading order.** The row's leading term comes
from the circle integral `(1/(ρΔ)) ∮ d_theta⟨Ψ⟩ (dt/dθ) dθ` (Lemma 2). **With the slow state frozen**
at its section value, glue the exact `dC* = −(ρ + C*/H) dH` to `dH/dt = d_theta⟨Ψ⟩/ρ` and to
`dC/dθ = −2 a0 p³ W x y + O(p⁵)` (note 183 section 2). Since `(ρ + C*/H)/ρ = 1 + O(p²)`,

    d_theta⟨Ψ⟩ (dt/dθ) = (1 + O(p²)) (2 a0 p³ W x y + O(p⁵)) = 2 a0 p³ W x y + O(p⁵).

Its circle mean vanishes because every monomial of `W x y` is odd in `x` or in `y`:
`mean(Wxy) = 0` (`W = 1 + Xx + Y₁y`). This is the **harmonic vanishing** of note 183 section 3
("the frozen mean of `x y W` is zero"), **not** a total-derivative identity: `dt/dθ` depends on `θ`
through `Ω = −2a0 p³ c W x² + O(p⁶)`, so the integrand is not `d/dθ` of anything. The frozen
approximation therefore gives **zero at leading order**, not `T`. So the `p⁴` signal is **not** a
property of the frozen averaged dynamics, of any conservation law, or of the exact algebra of `C*`:
it is a **first-order-in-the-drift** effect. The frozen torque `dC/dθ = −2a0 p³Wxy` is `O(p³)` with
zero θ-mean, so the increment `Δ·D0 C*` of the row is `O(p⁷) = O(p³·p⁴)` (program:
`the_row_increment_is_order_p_to_the_seven_and_needs_the_drift`), and that `p⁷` must come from the
within-circuit **drift** of the slow state and of `dt/dθ`. The program checks `mean(Wxy)=0`
(`the_frozen_integrand_has_zero_circle_mean`) and a second, explicit circle cancellation
`−5 mean(x⁴y²) + mean(x⁶) = 0` (`the_explicit_low_order_circle_cancellation`).

**(c) The frozen-mean deficit is exactly `5νXY1/16` (O1 of the sibling rows34).** The frozen
multipole means give `T_frozen = 15(1−3ν)XY1/32 − wXu2/4`, and `T = T_frozen + 5νXY1/16`; on the
graph `Λ_frozen = (15 − 45ν + w²)/32`, so `Λ − Λ_frozen = 5ν/16`, and at `ν = 1/4` the frozen
constant is `15/128 < 25/128`. So no computation on the frozen means alone can reach the row.

**(d) But `S_avg_row` is not a black box: it reduces to reads.** The missing `5νXY1/16` and the
whole `T` are the within-circuit integration by parts of note 183 eq. (4), which is a finite
computation from `⟨Ψ⟩`: the three multipole means (machine-checked in the program and in the sibling
[rows34](h4-k4-cnew-cstar-rows34.md) and [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md)),
the primitives `−x³/3, y³/3`, and the pointwise first-order flow `d(X,Y1)/dθ = ν p⁴(F,G) + O(p⁵)`,
`dH/dθ = 3ν p⁴Wxy/2 + O(p⁶)` — the `B1`-`B5` of
[r2-g5-xy-drift-remainder](r2-g5-xy-drift-remainder.md), **read from note 183 section 2**. The
multipole tail `n ≥ 5` is `O(p⁶)` by the geometric tail bound (bounded, not open). Hence

    S_avg_row  =  (checked three means)  +  (read pointwise flow B1-B5)  +  (bounded tail).

It is irreducible as a *dynamical estimate* (nothing algebraic or frozen supplies it, by (a)-(c)),
but it is **not** an independent black-box theorem: it reduces to the read flow `B1`-`B5`. This
reconciles the fourth attempt's "single irreducible dynamical input" with the sibling rows34's
"S_avg_row is not independent" — both are correct at their level.

This is sharper than (a): it shows **why** the row is irreducible and **what** would close it, and it
makes precise the strategy's phrase "deriving rows 3 and 4 for `C*` directly from the averaged
potential": that derivation must carry the within-circuit drift to one order, a finite computation
from `⟨Ψ⟩` (the multipole means and the integration by parts of note 183 sections 3-4), not a
black-box theorem.

## 10. Lemma 9: the `C_new` contrast (the task's function)

Why `C*` is special. Let `R` be a `lam`-oscillating function of weight `w`: `R(z) = Σ_n e^{i n lam}
a_n(slow(z))`, `|a_n| = O(p^w)`.

**Lemma 9** (given `J_phase`). For each fixed `j`, `‖D0 R‖_{C^j} ≤ K_j p^{w−3−3j}`. For the task's
`C_new`, `w = 12`: `p^{9−3j}`; at `j = 2` it is `p³ > p⁵`, so the row fails for `C_new` at two
derivatives. This is why H4 must use `C*`, not `C_new`, when it differentiates `D0` twice.

*Proof.* `R(Pz) = Σ_n e^{i n(lam + n0 T(z))} a_n(slow(Pz))` (J_phase). On the disc of radius
`ρ = c p³` the phase `e^{i n n0 T}` has modulus `e^{O(c)} = O(1)` (T real, `|d_z T| = O(p⁻³)`, so
`|Im T| ≤ c`), while each `z`-derivative of the phase brings `n0 d_z T = O(p⁻³)`. Cauchy on the
radius-`c p³` disc gives `‖D0 R‖_{C^j} ≤ K_j p^{w−3−3j}` (program:
`the_fast_oscillation_loses_three_powers_per_derivative`,
`the_fast_phase_stays_bounded_on_a_disc_of_radius_p_cubed`). For `C*`, `d_lam C* = 0` (Lemma 3), so
the phase is absent and the radius is `O(1)`. QED.

## 11. What is proved, what is not

Proved and checked (program, exact):

- (2.1) and the differential `dC* = −(ρ + C*/H) dH`; the sign; `ρ + C*/H > 0`;
- the reduction (2.2) with quadratic remainder `O(p¹²)`; the exponent counts;
- Lemma 2's identity and the `O(p⁶)` error (given J-lamfree, J-analytic);
- Lemma 3 (exact `lam`-freeness of `D0 C*`);
- Lemma 4 (given the read J-analytic; `J-map` reduced to a read, not discharged): radius `δ/2`,
  p-independent;
- Lemma 5: `‖D0 C*‖_{C^j} ≤ C_j′ p⁴`, `‖E‖_{C^j} ≤ C_j p⁵`, `Δ` cancelling, no `p^{−3}` per
  derivative, `sup` on the complex polydisc (J-Cauchy);
- Lemma 6: the discrepancy `O(p⁶) ≤ p⁵`, no `J-shift`; crossing piece `O(p¹²)`;
- Lemma 8(b)(c): the frozen integrand's leading term `∝ Wxy` has zero circle mean (`mean(Wxy)=0`),
  the drift count `p⁶·p⁻¹·p² = p⁷ → p⁴`, the explicit cancellation `−5 mean(x⁴y²) + mean(x⁶) = 0`,
  and `Λ − Λ_frozen = 5ν/16`;
- Lemma 9's exponents (`9, 6, 3`, and `3 < 5`).

By hand, given the joins: Lemmas 2, 5, 6, 7, 9.

Not proved:

- **`S_avg_row`**: the averaged row `D0 H = −p⁴[T/ρ + O(p)]` for the `E0` flow (note 183 sections
  3, 4). By section 9 it **reduces to** the checked means + the read pointwise flow `B1`-`B5` + the
  bounded tail; it is not a black-box theorem, but it is the one dynamical estimate this leaf does
  not re-derive. **The single irreducible dynamical input.**
- **`J_discrep`**: the trajectory discrepancy `O(p⁹)` (r2-g5 section 5, Step 2), given its `Q1`–`Q7`
  and `J-rate`.
- **`J_phase`**: the `lam`-advance `O(p⁻³)`; needed only for the `C_new` contrast.
- **J-lamfree, J-analytic**: the normal form of note 183 section 1 and its domain.
- No second agent has checked this leaf; no leaf of k4 is strictly closed.

## 12. Named `sorry`

| Name | Stands for |
|---|---|
| `S_avg_row` | for the `E0` flow, `D0 H = −p⁴[T/ρ + O(p)]`, `T = 5νXY1/16 + 15(1−3ν)XY1/32 − wXu2/4 = ΛXY1` on the graph (note 183 sections 3, 4). **Reduces to the checked means + the read flow `B1`-`B5` + the bounded tail (section 9).** Essential. |
| `J_discrep` | the true-vs-`E0` trajectory difference is `O(p⁹)` on the circuit (r2-g5 section 5, Step 2, given `Q1`–`Q7`, `J-rate`). Read. Essential. |
| `J_phase` | the `lam`-row `lam(Pz) = lam + n0 T(z)`, `T = O(p⁻³)`, `d_z T = O(p⁻³)` (note 183 sections 1, 2). Read. Needed only for the `C_new` contrast. |

Joins no program checks: `S_avg_row`, `J_discrep`, `J_phase`, `J-lamfree`, `J-analytic`, `J-L`,
`J-C*`, `J-Cauchy`, `J-compose` (top of file).

## 13. Program checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-cstar-section-increment.chem.py` prints
"D0 C* = -(rho + C*/H) D0 H + O(p^12); the C* row = p^4 [T + O(p)] is lam-free;" and
"residue = S_avg_row + J_discrep; the frozen integral's leading term vanishes (obstruction)", and
reports
"not finished (20 theorems; resting 3 on sorry, 9 on assumptions)", exit 0, no false theorem.
`--sorries` lists exactly `S_avg_row`, `J_discrep`, `J_phase`. `uv run ruff check` reports
"All checks passed!"; `uv run ruff format --check` reports "1 file already formatted". The program
is exact rational/symbolic; no floats. Full-repo `ruff`/`pytest` and `--sorries` on
`general_theorem.chem.py` were **not** run (this leaf edits no imported file; full-repo checks belong
to the final judge). Markdown is under 500 lines.

## 14. What this does for H3 and H4

- The barrier function is `C*`. Its section increment is the increment of the one scalar `H` times
  the smooth negative factor `−(ρ + C*/H)`, plus an explicit `O(p¹²)`; the exact differential
  `dC* = −(ρ + C*/H) dH` integrates along any circuit with no error.
- `D0 C*` is exactly `lam`-free (Lemma 3), so the row `D0 C* = p⁴[T + O(p)]` survives `C^j`
  differentiation with no fast-angle loss (Lemma 5). The task's `C_new` loses `p³` per derivative
  and fails at `j = 2` (Lemma 9). This is what H4 needs when it differentiates `D0` twice.
- The residue is `S_avg_row` + `J_discrep`. `S_avg_row` is not a black box: it is the finite
  multipole computation of note 183 sections 3-4, reducing to the read pointwise flow `B1`-`B5`
  plus machine-checked means and a bounded tail (section 9). `J_discrep` is the Gronwall estimate of
  r2-g5 section 5. The row itself is the same estimate as the `H` row (Lemma 8a), and its leading
  term is a within-circuit-drift effect that the frozen dynamics cancels (Lemma 8b).
