# h4-k4-cnew-cstar-section-increment

Round: h-polar. Serves the core **k4-cnew** (move H3/H4 to `C_new` after the physical-`C`
refutation). Kind: computation. Fourth attempt (escalation, new attack).
Program: [h4-k4-cnew-cstar-section-increment.chem.py](h4-k4-cnew-cstar-section-increment.chem.py).
`uv run chemlean` on it says "not finished (19 theorems; resting 3 on sorry, 8 on assumptions)".
`--sorries` lists exactly `S_avg_row`, `J_discrep`, `J_phase`. The 8 "on assumptions" are the
`given(...)` side conditions of the symbolic identities.

## Verdict

**proved-conditional. Strictly closed = false.** This leaf does **not** close k4 and no node is
strictly closed. It attacks the lemma itself and narrows the residue.

The third attempt reduced S7a-for-`C*` to `S-avg` (the whole first-order averaging bridge) plus
`J-map` (an analyticity-radius input). This attempt shows those were **two inputs, not one**, and
that **`J-map` is not an input at all**: it is a consequence of the normal form. The residue is now
**one averaged row** (`S_avg_row`) plus **one trajectory discrepancy** (`J_discrep`), with the
`C^j` structure, the crossing shift and the derivative-loss dichotomy all proved.

It also establishes a **new precise obstruction** (section 9): with the slow state frozen, the
within-circuit integral that produces the row **vanishes identically**. So the `p^4` signal is not a
property of the frozen averaged dynamics, of any conservation law, or of the exact algebra of `C*`;
it is a genuine first-order-in-the-drift effect of order `p^6 · p^-1 · p^2 = p^7 → p^4`. This is
sharper than the third attempt's Lemma 6 (the `C*` row IS the `H` row) and it is checked.

## What this attempt changes, beyond the third attempt

| | third attempt | this leaf |
|---|---|---|
| exact reduction `C*(H') − C*(H)` | proved, checked | kept, checked |
| sign of `D0 H` | `−p^4 T/rho` (correct) | kept; the wrong-sign consequence shown |
| `lam`-dependence of `D0 C*` | "no derivative loss from the function" | **exact: `D0 C*` is `lam`-free**, because the normal-form energy `E` is `lam`-free (Lemma 3) |
| analyticity radius of the slow map | `J-map`, a read sorry | **`J-map` discharged** (Lemma 4): it follows from `E` analytic + the slow field `O(p^2)` |
| `C^j` bound | via `J-map` | proved from Lemma 3 + Lemma 4 |
| crossing shift / discrepancy | `O(p^12)` piece + `J-shift` sorry | `O(p^6)` discrepancy from the exact identity + `J_discrep`, **no `J-shift`** (Lemma 6) |
| essential inputs | `S-avg`, `J-map` | **`S_avg_row`, `J_discrep`**; `J-phase` only for the `C_new` contrast |
| obstruction | Lemma 6 (equivalence to the `H` row) | **plus**: the frozen within-circuit integral vanishes, so the row needs the drift (section 9) |

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full, this session.**
  Taken from it: the normal form (1) `E = −1/(2I²) + ρB − ⟨Ψ⟩ + p¹²D + O(pⁿ)` with `D` free of the
  inner mean longitude; `L = s + ρh`, `p = ρ√K/|L|`, `a0 = 3γ/(4√K)`, `ρ = γ/(Kν)`; the band
  `0 < b0 ≤ −B/p² ≤ b1 < K/2`; `H = |h| = √K/p + O(1)`; `{H,F} = −d_theta F/ρ`; the section `θ = 0`;
  `D0` the increment between sections divided by `Δ = 2π a0 p³`; "a revolution takes `O(p⁻³)` time";
  `dH/dt = ∂_θ⟨Ψ⟩/ρ`; `dC = −(ρ + C/H) dH`; `dC/dθ = −2 a0 p³ W x y + O(p⁵)`; `Ω = −2 a0 p³ c W x² +
  O(p⁶)`; `dθ/dχ = 1 − Ω`, `dχ/dt = H/R²`, `R² = H²/(K W²)`; rows (2) and the leading `T = Λ X Y1`;
  "the frozen mean of `x y W` is zero" and the within-circuit integration by parts with primitives
  `−x³/3, y³/3`; the three means of section 4.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 5. **Read.** `Q1` to `Q7`,
  `J-rate`; Step 1 `|D0 C|_N ≤ Γ p⁶`; Step 2 the trajectory term `O(p⁹)`; Step 4 the `O(p¹⁰)`
  section shift. This is `J_discrep`'s source.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 3, 6. **Read.** S7a and the row
  `D0 C = p⁴[T + O(p)]` for `C` in the coordinates of (1); `E1`, `E2`; the physical-`C` refutation.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 8 (iv). **Read.** The exact differential
  `dC* = −(ρ + C*/H) dH`, the loss `O(p^{9−3j})` of the task's `C_new`, "no derivative loss comes from
  the function" for `C*`.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 3 to 5. **Read.** `dC_new/dθ =
  O(p⁵)` at `y = 0`; the physical `C_old` refuted; the crossing shift `O(p¹²)`.
- [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md). **Read.** `S-lie`, `S-H`, and
  `‖R‖_{k,D_k} ≤ K_R p¹²`. Not used here (no derivative of `R` appears).
- [h4-k4-cnew-cstar-rows34](h4-k4-cnew-cstar-rows34.md) sections 3, 8, 9. **Read.** Rows 3 and 4 for
  `C*`; its residue ledger; its `S_disc` is this leaf's `J_discrep`.
- [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) sections 2 to 5. **Read.**
  The scalar normal form; `D0 C*` draws only on the slow return map; `S-ecc`, `S-D0` not needed.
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
3. **J-L.** `|L|` is exact under `Φ` (every generator is rotation invariant; note 183 section 1).
   Already `S-lie` of the sh-remainder leaf.
4. **J-C\*.** `C* = f(H)` with `f` analytic in `H` on the band with a `p`-independent radius (`f`'s
   pole is at `H = 0`, distance `~1/p`). Elementary, checked in the program's order arithmetic.
5. **J-Cauchy, J-compose** (section 6). Cauchy's inequality on a polydisc, and the composition of
   analytic maps, are textbook; not proved by a program.
6. **S_avg_row, J_discrep, J_phase** — the three named `sorry`, section 11.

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
  (ii) `D0 H = −p⁴[T/ρ + O(p)]` on the graph, hence `D0 C* = p⁴[T(z) + O(p)]` with note 183's
       `T = Λ X Y1` (Lemma 7, given `S_avg_row` and `J_discrep`);
  (iii) `D0 C*` is exactly `lam`-free, and `‖D0 C* − p⁴T‖_{C^j(D_k)} ≤ C_j p⁵`,
        `‖D0 C*‖_{C^j(D_k)} ≤ C_j′ p⁴` for each fixed `j`: **no fast-angle derivative loss**
        (Lemmas 3, 4, 5);
  (iv) the true-vs-averaged discrepancy of `D0 C*` is `O(p⁶) ≤ p⁵`, inherited from `H` through the
       smooth factor; **no separate section-shift input** (Lemma 6).

`O(p^j)` means a quantity bounded by `C(d, V, j) p^j`.

## 2. Lemma 1: the exact reduction to the one scalar `H`, and the sign

Fix `|L|`; put `M = |L|² − 1`. `C*(z) = C(H(z))` with `C(H) = (M − ρ²H²)/(2ρH)`.

**Lemma 1.** For every `M > 0`, `ρ > 0`, `H > 0`, `H' > 0`,

    C(H') − C(H) = −(ρ + C(H)/H)(H' − H) + (H' − H)² M / (2 ρ H² H').                (2.1)

*Proof.* `C(H) = M/(2ρH) − ρH/2`, so `C(H') − C(H) = −(H' − H)[M/(2ρHH') + ρ/2]`, and
`ρ + C(H)/H = ρ/2 + M/(2ρH²)`. Substituting, (2.1) is `(H' − H)/(HH') = (H' − H)/H² − (H' − H)²/(H²H')`,
which holds. QED. Checked symbolically for all `M, ρ, H, H'` (program section A). The case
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
`{H,I} = 0` (`H` generates the outer rotation, which fixes the inner binary), so `{H,H0} = 0`. `B`
is the outer binding, a function of the outer Kepler invariants, all invariant under the rotation
generated by `H`, so `{H,B} = 0`. `{H,⟨Ψ⟩} = −d_theta⟨Ψ⟩/ρ` (note 183 section 3, ledger E1), so
`−{H,⟨Ψ⟩} = d_theta⟨Ψ⟩/ρ`. `{H,N} = −d_theta N/ρ = O(p¹²)`. This proves the identity. Integrating
over one circuit (time `O(p⁻³)`) and dividing by `Δ = O(p³)` gives the error
`O(p¹²·p⁻³)/O(p³) = O(p⁶)`. QED. (`{H, I} = 0` and `B` invariant are the joins; the program checks
the exponent arithmetic `12 − 3 = 9`, `9 − 3 = 6`.)

Lemma 2 is the reason the row is a statement about the **averaged potential** `⟨Ψ⟩` and not about the
weight-12 remainder: the remainder enters `D0 H` only at `O(p⁶)`.

## 4. Lemma 3: `D0 C*` is exactly `lam`-free in the coordinates (1)

**Lemma 3.** `C*` depends on `z` only through the slow entries (`|A|, v, u1, u2, I, φ`, the frame),
not on the angles `θ, lam`. In the coordinates (1), the `θ`-flow is `lam`-free in every coordinate
except `lam` itself; the return map `P`'s non-`lam` components are `lam`-free; hence `D0 C*` is
`lam`-free (modulo the `O(pⁿ)` truncation of the normal form, with `n` chosen so `p^{n−3} ≤ p⁵`).

*Proof.* `H = |h|` is invariant under both rotations (about `m` and about `k`), so `H`, hence `C*`,
is `lam`- and `θ`-free. By J-lamfree the field `X_E` is `lam`-free: every component except
`dlam/dt = {lam,E} = ∂E/∂I` is `lam`-free, and `∂E/∂I` is `lam`-free. So the flow satisfies
`Φ^t(lam, w) = (lam + ω(w)t, Φ^t_slow(w))` with `Φ^t_slow` `lam`-free. The return map `P` is that
flow stopped at `θ = 0`, so its non-`lam` components are `lam`-free and `lam(Pz) = lam(z) +
ω(z)Δ`. Therefore `D0 C*(z) = [f(H(Pz)) − f(H(z))]/Δ` involves `z` only through the non-`lam`
entries. QED.

**Consequence (the whole content of "no derivative loss from the function").** The `C^j` norm of
`D0 C*` over the full chart equals its `C^j` norm over the **slow** entries: every derivative in
`lam` of `D0 C*` is `0`. So no fast-angle derivative can ever lose a power of `p`. This is
**stronger** than the third attempt's "lam enters `D0 C*` only through the slow return map": `lam`
does not enter at all. For the task's `C_new = C* + R` the `lam`-dependent `R` does lose powers
(Lemma 8); for `C*` it cannot.

## 5. Lemma 4: the slow return map is analytic with a `p`-independent radius (J-map discharged)

**Lemma 4.** On `D_k` the slow part of `P` is analytic in the scaled slow entries with a radius
bounded below by `δ/2` (a constant independent of `p`), and its derivatives are `O(1)`.

*Proof.* Parametrize the flow by `θ` itself: `P` is the `θ`-advance by `2π`, i.e. the time-`2π` map
of the field `W = d/dθ = X_E/(dθ/dt)` restricted to the slow entries. By J-analytic, `E` — hence
`X_E` — is analytic on the band with radius `δ > 0`, and `dθ/dt` is bounded below, so `W` is
analytic with radius `δ`. The slow components of `W` are `du/dθ = O(p³)` (the rows (2) give
increments `Δ·D0 u = O(p³)` per circuit of `Δθ = 2π`), `d(X,Y1)/dθ = O(p⁴)` (note 183 section 3),
`dφ/dθ, dv/dθ, dH/dθ = O(p⁵)`, `dI/dθ = O(p^{11})`, so `sup|W| = O(p³)`. The time-`2π` map of an
analytic field of sup `M` and radius `δ` is analytic on radius `δ − 2πM = δ(1 − O(p³))`; for
`p ≤ p0`, `2πM ≤ δ/2`, so the radius is `≥ δ/2`.
QED (program: `the_return_map_radius_is_the_band_radius_up_to_the_slow_field`).

So `J-map` is **not** a read input: it follows from the normal-form energy being analytic and the
slow field being `O(p²)`. The only read behind it is J-analytic (the normal form of note 183
section 1).

## 6. Lemma 5: the `C^j` bounds for `C*`

**Lemma 5** (given `S_avg_row` and `J_discrep`). For each fixed `j` there is `C_j`, depending on
`(d, V, b0, b1, K, ν, γ)` and the radius `δ`, and not on `p`, with

    ‖D0 C* − p⁴T‖_{C^j(D_k)} ≤ C_j p⁵,        ‖D0 C*‖_{C^j(D_k)} ≤ C_j′ p⁴.

*Proof.* `C* = f(H)`, `|L|` constant, `H` slow, and `D0 C*` is `lam`-free (Lemma 3). So
`G(z) := C*(Pz) − C*(z) = Δ D0 C*` depends on `z` only through the slow part of `P` and through
`H(z)`. That slow part is analytic with radius `δ/2` and derivatives `O(1)` (Lemma 4); `H` is
analytic with radius `O(1)`; `f` is analytic in `H` with radius `~1/p ≫ O(1)` (J-C\*). Hence `G` is
analytic on a slow polydisc of radius `ρ0 := δ/2`, and by Lemma 7 (the row) and (2.2),

    sup_{D_k} |G| = Δ sup |D0 C*| = O(p³) O(p⁴) = O(p⁷).

Cauchy's inequality on the polydisc of radius `ρ0` gives `‖G‖_{C^j} ≤ (j!/ρ0^j) sup|G| ≤ C_j p⁷`
(J-Cauchy). Dividing by `Δ`, the factor cancels:

    ‖D0 C*‖_{C^j} = ‖G‖_{C^j}/Δ ≤ (j!/ρ0^j) sup |D0 C*| ≤ C_j′ p⁴.                       (6.1)

`C_j′` is free of `Δ` and of `a0` (program: `the_C_j_bound_is_independent_of_Delta`). No `p^{−3}` per
derivative appears, because `D0 C*` is `lam`-free (Lemma 3).

**Sharper error.** `E = D0 C* − p⁴T` is `lam`-free, analytic on the same polydisc (it is `G/Δ` minus
the polynomial `p⁴T`), with `sup|E| ≤ K_0 p⁵` by the row. Cauchy directly:

    ‖E‖_{C^j} ≤ (j!/ρ0^j) sup|E| ≤ C_j p⁵.                                               (6.2)

This is what H4 needs when it differentiates `D0` twice (program:
`the_error_of_the_row_keeps_its_order_under_differentiation`).

## 7. Lemma 6: the discrepancy and the crossing shift, without a section-shift input

The third attempt bounded the true-vs-averaged difference of `D0 C*` by splitting off a `J-shift`
input (`O(p¹⁰)` section shift). It is not needed.

**Lemma 6** (given `J_discrep`). `D0_true C* − D0_avg C* = O(p⁶)`.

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
leading `−2a0 p³Wxy` vanishes at `y = 0`), so the crossing-shift contribution is `O(p⁵)·O(p¹⁰)/Δ =
O(p¹²)`, well inside `O(p⁶)`.

## 8. Lemma 7: the row for `C*`, given `S_avg_row` and `J_discrep`

**Lemma 7** (given `S_avg_row` and `J_discrep`). On the barrier graph, `D0 C* = p⁴[T + O(p)]`,
`T = Λ X Y1`, `Λ = (15 − 35ν + w²)/32 > 0`.

*Proof.* `S_avg_row` gives `D0_avg H = −p⁴[T/ρ + O(p)]` for the flow of `E0`; Lemma 6 gives
`D0 H = D0_avg H + O(p⁶) = −p⁴[T/ρ + O(p)]` (the `O(p⁶)` is below the `O(p⁵)`). By (2.2),

    D0 C* = −(ρ + C*/H)(−p⁴[T/ρ + O(p)]) + O(p¹²) = p⁴(1 + O(p²))[T + ρO(p)] + O(p¹²)
          = p⁴[T + O(p)].                                                               (8.1)

Nothing is weakened: the error is `O(p)` as stated. QED.

The row is note 183's; this lemma records that restricting it to the scalar `H` and squaring with the
exact identity (2.2) reproduces it, and that the true-vs-averaged discrepancy is inside the remainder.

## 9. Lemma 8: the precise obstruction (new)

Two statements, one old and one new.

**(a) The `C*` row is the `H` row (third attempt's Lemma 6, kept).** (2.2) is invertible:
`D0 H = (Q − D0 C*)/(ρ + C*/H)` with `ρ + C*/H = ρ(1 + O(p²))`, `1/ρ = O(1)`, `Q = O(p¹²)`. So
`D0 C* = p⁴[T + O(p)] ⟺ D0 H = −p⁴[T/ρ + O(p)]`. No proof can close S7a for `C*` from the exact
algebra of `C*`, the torque identity, or the multipole means alone (program:
`the_row_for_C_star_is_equivalent_to_the_row_for_H`).

**(b) The frozen within-circuit integral vanishes (new).** The row's leading term comes from the
circle integral `(1/(ρΔ)) ∮ d_theta⟨Ψ⟩ (dt/dθ) dθ` (Lemma 2). **With the slow state frozen** at its
section value, `⟨Ψ⟩` and `dt/dθ` are, apart from the explicit `x = cos θ, y = sin θ`, constants of
`θ`, so

    ∮ d_theta⟨Ψ⟩ (dt/dθ) dθ = (dt/dθ)|_0 ∮ d_theta⟨Ψ⟩ dθ = (dt/dθ)|_0 [⟨Ψ⟩]_0^{2π} = 0.

The frozen approximation therefore gives **zero**, not `T`. So the `p⁴` signal is **not** a property
of the frozen averaged dynamics, of any conservation law, or of the exact algebra of `C*`: it is a
**first-order-in-the-drift** effect. The frozen torque `dC/dθ = −2a0 p³Wxy` is `O(p³)` with zero
θ-mean, so the increment `Δ·D0 C*` is `O(p⁷) = O(p³·p⁴)` (program:
`the_row_increment_is_order_p_to_the_seven_and_needs_the_drift`), and that `p⁷` must come from the within-circuit **drift** of the
slow state and of `dt/dθ` — the "changes within a circuit" of note 183 section 3. The program also
checks a second, explicit circle cancellation `−5 mean(x⁴y²) + mean(x⁶) = 0`
(`the_explicit_low_order_circle_cancellation`): the low-order moments of the scalar row are not
generic, so the frozen-then-corrected expansion cancels further than a single term and the leading
coefficient is not visible at the first orders.

This is sharper than (a): it shows **why** the row is irreducible — the signal is a next-order
effect that the frozen (leading) dynamics cancels — and it makes precise the strategy's phrase
"deriving rows 3 and 4 for `C*` directly from the averaged potential": that derivation must carry the
within-circuit drift to one order, and it is a finite computation from `⟨Ψ⟩` (the multipole means
and the integration by parts of note 183 sections 3–4), not a black-box theorem.

## 10. Lemma 9: the `C_new` contrast (the task's function)

Why `C*` is special. Let `R` be a `lam`-oscillating function of weight `w`: `R(z) = Σ_n e^{i n lam}
a_n(slow(z))`, `|a_n| = O(p^w)`.

**Lemma 9** (given `J_phase`). For each fixed `j`, `‖D0 R‖_{C^j} ≤ K_j p^{w−3−3j}`. For the task's
`C_new`, `w = 12`: `p^{9−3j}`; at `j = 2` it is `p³ > p⁵`, so the row fails for `C_new` at two
derivatives.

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
- Lemma 4 (`J-map` discharged): radius `δ/2`, p-independent;
- Lemma 5: `‖D0 C*‖_{C^j} ≤ C_j′ p⁴`, `‖E‖_{C^j} ≤ C_j p⁵`, `Δ` cancelling;
- Lemma 6: the discrepancy `O(p⁶) ≤ p⁵`, no `J-shift`;
- Lemma 8(b): the frozen integral vanishes, the drift count `p⁶·p⁻¹·p² = p⁷ → p⁴`, and the explicit
  cancellation `−5 mean(x⁴y²) + mean(x⁶) = 0`;
- Lemma 9's exponents (`9, 6, 3`, and `3 < 5`).

By hand, given the joins: Lemmas 2, 5, 6, 7, 9.

Not proved:

- **`S_avg_row`**: the averaged row `D0 H = −p⁴[T/ρ + O(p)]` for the `E0` flow (note 183 sections
  3, 4). Read, not re-derived. **The single irreducible dynamical input.**
- **`J_discrep`**: the trajectory discrepancy `O(p⁹)` (r2-g5 section 5, Step 2), given its `Q1`–`Q7`
  and `J-rate`.
- **`J_phase`**: the `lam`-advance `O(p⁻³)`; needed only for the `C_new` contrast.
- **J-lamfree, J-analytic**: the normal form of note 183 section 1 and its domain.
- No second agent has checked this leaf; no leaf of k4 is strictly closed.

## 12. Named `sorry`

| Name | Stands for |
|---|---|
| `S_avg_row` | for the `E0` flow, `D0 H = −p⁴[T/ρ + O(p)]`, `T = 5νXY1/16 + 15(1−3ν)XY1/32 − wXu2/4 = ΛXY1` on the graph (note 183 sections 3, 4). Read. **Essential.** |
| `J_discrep` | the true-vs-`E0` trajectory difference is `O(p⁹)` on the circuit (r2-g5 section 5, Step 2, given `Q1`–`Q7`, `J-rate`). Read. **Essential.** |
| `J_phase` | the `lam`-row `lam(Pz) = lam + n0 T(z)`, `T = O(p⁻³)`, `d_z T = O(p⁻³)` (note 183 sections 1, 2). Read. Needed only for the `C_new` contrast. |

Joins no program checks: `S_avg_row`, `J_discrep`, `J_phase`, `J-lamfree`, `J-analytic`, `J-L`,
`J-C*`, `J-Cauchy`, `J-compose` (top of file).

## 13. Program checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-cstar-section-increment.chem.py` prints
"D0 C* = -(rho + C*/H) D0 H + O(p^12); the C* row = p^4 [T + O(p)] is lam-free;" and
"residue = S_avg_row + J_discrep; the frozen integral vanishes (obstruction)", and reports
"not finished (19 theorems; resting 3 on sorry, 8 on assumptions)", exit 0, no false theorem.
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
- The residue is now two named, thinner inputs: the averaged row `S_avg_row` (a finite computation
  from `⟨Ψ⟩`, not a black-box theorem) and the discrepancy `J_discrep` (a Gronwall estimate). The
  third attempt's `J-map` and `J-shift` are gone. The row itself remains open: by Lemma 8 it is the
  same estimate as the `H` row, and its leading term is a within-circuit-drift effect that the
  frozen dynamics cancels.
