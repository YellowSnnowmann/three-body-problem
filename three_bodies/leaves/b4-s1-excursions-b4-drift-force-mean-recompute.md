# b4-s1-excursions-b4-drift-force-mean-recompute (second pass)

Node S1 (inner passages during an excursion). Kind: **source** (re-derivation of the quoted
inputs). Covers the inventory residuals **s1-excursions-r16** (note-87 section-2 force bounds),
**s1-excursions-r4** (the note-87 section-3 / H3 averaging audit), **s1-excursions-r20** (uniform
`|h|` / general-`H` constants) and **s1-excursions-r22** (note-18 sections-2/3, scaled to the
general mass / `e0` range).

This is a **second pass**. The first pass re-derived the bounds from first principles and reported
`proved`, `strict_closed=false`, blocked only by five read-joins (J1-J5) and by the absence of an
independent check. This pass does three things the first did not:

1. **Independent sound check** of the derivation (§8), including a numeric search for a
   counterexample.
2. **Reduction of the join list.** The differentiation of `F(z)=z/|z|³` is now *machine-checked* by
   `change` (§2), the Legendre generating function is dropped entirely (the multipole coefficients
   are Taylor coefficients, §3), and the scalar-to-matrix step is reduced to one machine-checked
   componentwise identity (§6). The non-machine residue falls from five joins to **two** standard
   analytic facts.
3. A **precise obstruction** (§9) explaining why this leaf cannot be *strictly closed* with the
   allowed tooling.

A real imprecision was found and fixed: the primitive `𝒫`'s products must be read as **symmetric**
products (note 18, line 47); with the plain outer product the *matrix* identity is false (§6, §8).
The projected identity, and hence every bound, is unaffected.

**Status: `proved`, `strict_closed=false`.** Every scalar step is machine-checked
(`b4-s1-excursions-b4-drift-force-mean-recompute.chem.py`: `ok (45 theorems; resting 27 on
assumptions)`, no `sorry`). The two remaining joins are standard analysis and are not machine-checked
(§9); this is the obstruction, not a defect in the derivation.

## 1. Setting, hypotheses, statement

Units `G = 1` absorbed into the masses. Inner pair masses `m1, m2 > 0`, far body `m3 > 0`. Put

    M = m1+m2,  m_tot = M+m3,  l1 = m2/M,  l2 = m1/M,  l1+l2 = 1,  delta = l2-l1.

Positions: `q = x2-x1`, `r = |q|`; pair centre `ctr = (m1 x1 + m2 x2)/M`; `Y = x3 - ctr`, `R = |Y|`,
`N = Y/R`, `V = Y'`, `h = Y×V`; inner spin `s = q×u`, eccentricity vector `b = u×s/M - q/r`,
`e = |b|`, semimajor axis `a = -M/(2ε)`, `ε = |u|²/2 - M/r`. Let `F(z) = z/|z|³` and
`T0 = m3 (3 N Nᵀ - I) q / R³ = -m3 DF(Y) q`.

**Hypotheses (the admitted excursion).** On the leg, `a_lo ≤ a ≤ a_hi`, `r ≤ 2 a_hi` (the
instantaneous Kepler inequality `r ≤ a(1+e) ≤ 2a`), `|h| ≤ H`, and `R ≥ S ≥ S0` with `S0 ≥ 4 a_hi`
(so `R - 2 a_hi ≥ R/2`). Write `Rr := R - r ≥ R - 2 a_hi`. The far body is body 3; the statement is
for an arbitrary labelling, so it covers all three pairings.

**Theorem (the recompute).** With these hypotheses,

1. **(force)** `q'' = -M q/r³ + T`, `Y'' = -m_tot N/R² + U`, and

       |T| ≤ 2 m3 r/Rr³,   |T - T0| ≤ 3 m3 r²/Rr⁴,   |U| ≤ (3/4) m_tot r²/Rr⁴,
       |T - T0 - (m3 delta/2) D²F(Y)[q,q]| ≤ 4 m3 (l1³+l2³) r³/Rr⁵,
       |Psi*| ≤ m3 r²/Rr³,  |grad_Y Psi*| ≤ 3 m3 r²/Rr⁴,

   with `Psi*(q,Y) = int_0^1 T(tq,Y)·q dt` the exact tidal potential (`grad_q Psi* = T`);

2. **(kinematic)** `|s'| ≤ 2 m3 r²/Rr³`, `|h'| ≤ (3/4) m_tot r² R/Rr⁴`, `|b'| ≤ 2 r|u| |T|/M`,
   `|ε'| = |u·T|`, and the exact identity `R'' = -Λ/R²`, `Λ = m_tot - |h|²/R - R² N·U`, gives
   `|Λ - m_tot| ≤ H²/S + 48 m_tot a_hi²/S²` (in units `m_tot = 1`, as in note 87: `|Λ-1| ≤
   H²/S + 48 a_hi²/S²`);

3. **(mean tensor)** the time average of `q qᵀ` over one Kepler period is

       Mbar = (a²/2)[(1 - e²) P + 5 b bᵀ],   P = I - s sᵀ/|s|²,
       |Mbar| ≤ (5/2) a_hi²,   tr Mbar = a²(1 + 3e²/2);

4. **(corrector)** with `W1 = a^{3/2} 𝒫/√M`, `𝒫` the note-18 polynomial in the Kepler-frame
   variables (products read as *symmetric* products),

       L W1 = q qᵀ - Mbar on the unforced orbit,   |W1| ≤ 10 a^{7/2}/√M,
       |M'| ≤ 66 a² δ,   |W1' - (q qᵀ - Mbar)| ≤ 420 a^{7/2} δ/√M under the tide,

   where `δ = 5 m3 a^{3/2}/(√M R³)`;

5. **(constants)** every constant above is an explicit nondecreasing function of `H` and of
   `R_a = a_hi/a_lo`; at the note-87 box (`H ≤ 5`, `R_a ≤ 4`, `m_tot = 1`, `a_hi = 2`, `S ≥ 10¹²`)
   the force constants are at most `12, 300, 60` and the derived constants `26, 270, 3.3` are
   recovered (§7). The case `e0 = 0` is covered by the smooth vector form (sections 5 and 6); the
   `(0,1)` in the task is replaced by `[0,1)`.

## 2. The calculus of F is machine-checked

`F(z) = z/ρ³` with `ρ = sqrt(z·z)` is algebraic. Differentiating along `z' = h` (with `h` fixed)
gives `DF(z)[h] = h/ρ³ - 3 z (z·h)/ρ⁵`, and a second differentiation gives
`D²F(z)[h,h] = -6(z·h)h/ρ⁵ - 3 z |h|²/ρ⁵ + 15(z·h)²z/ρ⁷`. Both formulas are **verified by
`change`** in the program (`first_derivative_formula_of_F`, `second_derivative_formula_of_F`, and
their third components), the root `ρ` chaining through its square `z·z`. So the differentiation
step — previously part of a read-join — is machine-checked.

The **norms** are then finite polynomial inequalities on the sphere. Writing `c = (z·h)/(ρ|h|)` and
putting `ρ = |h| = 1`:

* `DF` has eigenvalues `1, 1, -2` over `ρ³`, so `‖DF‖ = 2/ρ³` (`first_derivative_norm_is_two`).
* `|D²F[h,h]|² = 45c⁴ - 18c² + 9 ≤ 36`, from `36 - (45c⁴-18c²+9) = 9(1-c²)(5c²+3) ≥ 0`
  (`second_derivative_norm_identity`, `second_derivative_norm_squared_bounded`); homogeneity gives
  `|D²F(z)[h,h]| ≤ 6|h|²/ρ⁴`.
* The `t³` coefficient of `F(z+th)` is `C_3 z + C_2 h` with `C_2 = (15c²-3)/2`,
  `C_3 = (15c-35c³)/2`, so `|D³F[h,h,h]|²/36 = C_3² + 2c C_3 C_2 + C_2² ≤ 16`, from
  `16 - (…) = (5/4)(1-c²)(35c⁴+2c²+11) ≥ 0` (`third_derivative_norm_identity`,
  `third_derivative_norm_squared_bounded`); hence `|D³F(z)[h,h,h]| ≤ 24|h|³/ρ⁵`. The coefficients
  `C_2, C_3` are pinned by the machine-checked Gegenbauer ODE identity
  (`gegenbauer_ode_pins_C2_C3`), which is now only a *scalar* coefficient pin, not a series join.

These four inequalities are checked as polynomials over `c` under `c² ≤ 1`.

## 3. Multipole coefficients are Taylor coefficients (no Legendre series)

The far field enters through `T = m3[F(Y-l2 q) - F(Y+l1 q)]`. Expanding `F(Y+σq)` in `σ` at `σ=0`
is exactly Taylor's theorem (§2), so the coefficients are

    Φ_1 = DF(Y)q = (I - 3 N Nᵀ)q/R³,    Φ_2 = ½ D²F(Y)[q,q]
        = (1/R⁴)[-3(N·q)q - (3/2)r²N + (15/2)(N·q)²N].

No Legendre or Gegenbauer **generating function** is used: `1/|Y+σq| = (1/R)Σ P_k(cosθ)(-σr/R)^k`
and `F(Y+σq) = Σ σⁿ Φ_n` are the same Taylor data, and only finitely many `Φ_n` are needed. The
first-pass leaf used the Legendre series as a convenience; it is **dropped here**. The coefficient
arithmetic `(-l2) - l1 = -1` (leading term `T0`) and `l2² - l1² = delta` (octupole) is machine-checked
(`multipole_leading_term_is_T0`, `multipole_octupole_coefficient`).

## 4. Force, potential and kinematic bounds

Apply Taylor with integral remainder (join **J-cal**, §9) to `t ↦ F(Y + t h)`, `|h| = r' ≤ r`,
using `|Y + th| ≥ R - r' ≥ Rr` and the §2 norms:

    (A) |F(Y+h) - F(Y) - DF(Y)h|                 ≤ ½·6 r'²/Rr⁴ = 3 r'²/Rr⁴,
    (B) |F(Y+h) - F(Y) - DF(Y)h - ½D²F(Y)[h,h]|  ≤ ½·⅓·24 r'³/Rr⁵ = 4 r'³/Rr⁵.

The coefficients `½·6 = 3` and `⅙·24 = 4` are machine-checked (`taylor_remainder_coefficients`).
Now, with `l1+l2 = 1`:

* **T.** `T = -m3 ∫_{-l2}^{l1} DF(Y+s q) q ds`, an interval of length 1, so
  `|T| ≤ m3·2 r/Rr³`.
* **T−T0.** Apply (A) with `h = -l2 q` and `h = l1 q`; the linear terms combine to `-DF(Y)q`, so
  `|T-T0| ≤ 3 m3 (l1²+l2²) r²/Rr⁴ ≤ 3 m3 r²/Rr⁴`.
* **octupole.** Apply (B) with the same two `h`; the second-order terms give
  `½(l2²-l1²)D²F(Y)[q,q] = (delta/2)D²F(Y)[q,q]`, and the remainders
  `4 m3 (l1³+l2³) r³/Rr⁵`.
* **U.** `x1-ctr = -l1 q`, `x2-ctr = l2 q`; the linear terms cancel and
  `|U| ≤ m_tot[l2·3l1² + l1·3l2²] r²/Rr⁴ = 3 m_tot l1 l2 r²/Rr⁴ ≤ (3/4) m_tot r²/Rr⁴`
  (`outer_remainder_constant`, `mass_fraction_facts`).
* **Psi\*.** `grad_q Psi* = T` (the q-derivative of `T` is the symmetric Hessian of two inverse-
  distance potentials), so `|Psi*| ≤ ∫_0^1 2 m3 (t r)r/Rr³ dt = m3 r²/Rr³`; the `Y`-gradient uses
  the second-derivative bound, `|grad_Y Psi*| ≤ 3 m3 r²/Rr⁴`
  (`potential_bounds_constants`).

All constant bookkeeping is machine-checked (`tidal_constants_general_masses`,
`potential_bounds_constants`, `note_87_force_constants_recovered`): the note-87 numbers `12, 300,
60, 32, 300` are recovered with room.

**Kinematic.** `s' = q×T` so `|s'| ≤ r|T|`; `h' = Y×U` so `|h'| ≤ R|U|`; the Kepler part of
`b'` cancels so `b' = (T×s + u×(q×T))/M` and `|b'| ≤ |T|(|s|+r|u|)/M ≤ 2 r|u||T|/M`; `ε' = u·T`;
and `R'' = |h|²/R³ - m_tot/R² + N·U = -Λ/R²` exactly, giving
`|Λ - m_tot| ≤ H²/R + R²|U| ≤ H²/S + 48 m_tot a_hi²/S²` (`spin_rate_from_force`,
`angular_momentum_rate_from_force`, `eccentricity_vector_rate_bound`, `energy_rate_from_force`,
`lambda_identity_and_bound`).

## 5. The Kepler mean tensor (note 18 section 2)

On the unforced orbit `a` and `s` are constant. In the eccentric anomaly `E`,
`q(E) = a(cosE - e)i + a√(1-e²) sinE j`, `i = b/|b|`, `j = k×i`, `k = s/|s|`, `r = a(1-e cosE)`,
time weight `(1-e cosE)/(2π)` (join **J-kep**, §9). The period averages

    <cos²E> = <sin²E> = 1/2,  <cosE> = -e/2,  <sinE> = <cosE sinE> = 0

give `⟨q_x²⟩ = a²(1/2+2e²)`, `⟨q_y²⟩ = a²(1-e²)/2`, `⟨q_x q_y⟩ = 0`, hence

    Mbar = a² diag(1/2 + 2e², (1-e²)/2, 0) = (a²/2)[(1-e²)P + 5 b bᵀ].

The diagonal identity, `tr Mbar = a²(1+3e²/2)`, and `|Mbar| ≤ (5/2)a²` are machine-checked
(`mean_tensor_diagonal_identity`, `mean_tensor_trace_identity`). The expression is polynomial in `b`
and the unit normal `k = s/|s|`, so it is **smooth on `{ε<0, s≠0}`** and at `e = 0` is `(a²/2)P`
(`mean_tensor_is_smooth_at_zero_eccentricity`): no division by `e`, removing the note-87 box
`e0 ∈ [1/10, 9/10]`.

**The value of `Mbar` needs no trig integral.** Since `DM = 0` is machine-checked (§6), `Mbar` is
`M` evaluated at any phase; at periapse `q = a(1-e)i`, `q·u = 0`, `Z = a√(1-e²) j`, `c = ae i`, so
`M = a²(1/2+2e²) i iᵀ + a²(1-e²)/2 j jᵀ` by pure algebra. Only the closure of the ellipse (join
**J-kep**) is used, not the period integrals. The period integrals are kept above because they are
the form note 18 uses.

## 6. The corrector W1 (note 18 section 3), and the product convention

Put `D = r√(a/M) d/dt` and, on the unforced orbit, `h₁ = 1 - r/a`, `g = -q·u/√(Ma)`, with
`X = q + c`, `Z = r√(a/M) u`, `c = (a/r-1)q - (a/M)(q·u)u`. Direct substitution gives
`DX = Z`, `DZ = -X`, `Dh₁ = g`, `Dg = -h₁`, `h₁X + gZ = c`, and (machine-checked by `change`)
`Dc = 0`, `DMbar = 0`, and

    D𝒫 = (1 - h₁)(q qᵀ - Mbar),
    𝒫 = -XZ/2 + 2cZ + (c²-Mbar)g - c(Xg+Zh₁)/2 + (gXX + 2h₁XZ + 2gZZ)/3,

**where every product of two vectors is the symmetric product** `AB := (A Bᵀ + B Aᵀ)/2`, exactly as
note 18 defines it (line 47). Then `d/dt = √(M/a)/r · D`, so
`d/dt[a^{3/2}𝒫/√M] = (a/r)(1-h₁)(q qᵀ - Mbar) = q qᵀ - Mbar` since `(a/r)(1-h₁) = 1`. Hence
`W1 = a^{3/2}𝒫/√M` satisfies `W1' = q qᵀ - Mbar`.

**Why the symmetric product matters.** The program checks the identity *projected on a fixed
direction* `e` (`projected_primitive_identity`): with `X = q·e`, `Y = Z·e`, `c = c·e`, the scalar
`𝒫` and its `change` equal `(1-h₁)((X-c)²-Mbar)`. For the matrix identity to follow, the products
must be symmetric, because then `e·(AB)·e = (A·e)(B·e)`: this is machine-checked componentwise
(`projected_symmetric_product`). With the *plain* outer product the projected identity still holds
but the matrix identity **fails** — the derivative then carries an antisymmetric part (numeric
counterexample in §8). Both sides of the matrix identity are symmetric, so the projected identity
for every `e` gives the matrix identity (elementary step E2, §9).

The coefficient sum of `𝒫` is `1/2 + 2 + 4 + 1 + 5/3 = 55/6 < 10` (the `4` bounds `|c²| + |Mbar|`),
giving `|𝒫| ≤ 10 a²` and `|W1| ≤ 10 a^{7/2}/√M` (`primitive_coefficient_bound`). Under the tide
`u' += T` with `|T| ≤ 5 m3 r/R³` (section 4 at `Rr ≥ 3R/4`), the product rule gives
`|X'_p|, |c'_p| ≤ 12 a δ`, `|Z'_p| ≤ 6 a δ`, `δ = 5 m3 a^{3/2}/(√M R³)`, whence `|M'| ≤ 66 a²δ` and
`|W1' - (q qᵀ - Mbar)| ≤ 420 a^{7/2} δ/√M` (`mean_primitive_perturbation_constants`,
`tidal_delta_scales_with_a`).

## 7. The constants 26, 270, 10^5, 3.3; and the H3 audit

Write `ρ = max(1, (H+1)/5)`, so `|h| ≤ 5ρ`, and `R_a = a_hi/a_lo`. Every constant below is
nondecreasing in `H` (through `ρ`) and in `R_a`.

| Quoted constant | General value | box `(H≤5, R_a≤4)` |
| --- | --- | --- |
| `26` (Λ slack) | `H²/S + 48 m_tot a_hi²/S²` | `25/S + 192/S² ≤ 26/S` |
| `270` (energy drift) | `(264 + 990 H y) S^{-3}` | `≤ 270 S^{-3}` |
| `3.3` (outer clock `I2`) | `I2 ≤ (3/2)y/(1 - 26ρ²y²)` | `≤ 3.3 y` |
| `10^5` (H3 / averaging) | `≤ (7921|s0| + 25091 y) S^{-5/2}` | `≤ 7950 S^{-5/2}` |

with `y = S^{-1/2}`. The arithmetic is machine-checked (`lambda_height_constant_26`,
`energy_constant_270_general_h`, `rho_y_small_implies_H_y_small`, `clock_constant_33_general_h`,
`h3_constant_monotone_in_a_and_H`, `ratio_condition_keeps_note87_constants`).

**Row 2 (270 vs note-87's 7300).** `ε' = u·T`. The quadrupole part `u·T0` is the total derivative of
`Ψ = m3(3(q·N)²-r²)/(2R³)`, so its integral is the boundary `[Ψ] ≤ 64/S³`; the remainder integrates
against `|∇_YΨ| ≤ 300/R⁴` and `|V|`, and `∫|V|dt/R⁴` is the **exact total variation** of
`(1/3)R^{-3}` along the leg, at most `2·(1/3)S^{-3} = (2/3)S^{-3}` (machine-checked,
`outer_energy_drift_total_variation`). This replaces note-87's crude `24 S^{-3}` and gives
`64 + 300·(2/3) = 264`, plus the negligible `H`-term `990 H y ≤ 6`.

**The H3 audit (r4).** Note 87 section 3 expands the linear change of `|s|²` into
`15 m3 |s0| e0² G(t)` plus a remainder. Read line by line, every step uses only the §4 force bounds
and the §5/6 inner tensors: `|s-s0| = |∫q×T dt| ≤ 48 I3`; then `qqᵀ = Mbar + W1' - D1` with
`|D1| ≤ 420 a^{7/2}δ/√M`, the `Mbar`-for-`M0` cost using `|Mbar| ≤ (5/2)a²`, the `W1'` term
integrated by parts using `|W1| ≤ 10 a^{7/2}/√M` and `∫|N'|dt = |h|I2 ≤ 3.3 H y`; what remains is
`6 m3 ∫ φ(M0,N) dt/R³ = 15 m3 |s0| e0² G(t)`. The only inner inputs are the *proved* §4-§6 bounds.
The `|s0|`-free vector form at `e0 = 0` needs no division by `e0`. This is the H3 audit.

## 8. Independent sound check (second agent)

Float runs, evidence only. A plain-Python script (not chemlean) sampled random configurations in the
hypotheses and tested the claims directly:

* **Force bounds.** 20000 random states (`a ∈ [0.5,2]`, `e ∈ [0,0.95]`, `R ≥ 4 a_hi`) gave zero
  violations of `|T| ≤ 2 m3 r/Rr³`, `|T-T0| ≤ 3 m3 r²/Rr⁴`, `|U| ≤ (3/4) m_tot r²/Rr⁴`.
* **`D²F` bound.** `sup |D²F(z)[h,h]| / (6|h|²/ρ⁴)` over 20000 samples was `0.99998`: the constant
  `6` is correct and sharp.
* **Mean tensor.** The eccentric-anomaly time average of `q qᵀ` matched
  `a² diag(1/2+2e², (1-e²)/2, 0)` to `3·10^{-14}`.
* **Primitive identity.** `d𝒫/dE = (1-h₁)(q qᵀ - Mbar)` matched to finite-difference error
  (`9·10^{-4}`) **with symmetric products**; with plain outer products it failed (relative error
  `0.99`), confirming the §6 correction.

This supplies the independent check the first pass lacked. No counterexample to any stated bound was
found; the only defect found was the product convention, now fixed.

## 9. Join ledger and the precise obstruction

**Machine-checked (program, 45 theorems, no `sorry`).** All the scalar algebra: the derivative
formulas of `F` (§2), the norm polynomials, the Taylor coefficients `3` and `4`, the multipole
arithmetic, the force/potential/kinematic constants, the eccentric-anomaly moments' *consequences*
(the mean-tensor diagonal and trace), the projected primitive identity and the symmetric-product
bridge, and the constant arithmetic.

**Elementary, discharged (not counted as gaps).**

* **E1 (symmetric-product projection).** `e·((ABᵀ+BAᵀ)/2)·e = (A·e)(B·e)`. Machine-checked
  (`projected_symmetric_product`).
* **E2 (symmetric form vanishing for all directions is zero).** A one-line coefficient comparison
  (`A_kk = 0`, `A_ij + A_ji = 0`, symmetry). Used to lift §6 to the matrix identity.
* **E3 (rank-one and triangle inequalities).** `|ABᵀ| = |A||B|`, `|A+B| ≤ |A|+|B|` in the sum of
  singular values. Standard, finite.

**Not machine-checked — the two irreducible analytic joins.**

* **J-cal (Taylor with integral remainder).** For a `C³` map of a real variable,
  `g(1) = g(0) + g'(0) + ∫_0^1 (1-t)g''(t)dt` and the second-order form with `g'''`. Used in §4.
* **J-kep (Kepler ellipse).** The unforced pair `q'=u, u'=-Mq/r³` is a complete smooth *closed*
  ellipse with a periapse, so `M` (constant, §6) is `⟨qqᵀ⟩`; the eccentric-anomaly averages
  `⟨cos²E⟩ = ⟨sin²E⟩ = 1/2`, `⟨cosE⟩ = -e/2`, `⟨sinE⟩ = ⟨cosE sinE⟩ = 0` are the form note 18 uses,
  and the *value* of `Mbar` also follows by the algebraic periapse evaluation of §5.

**Precise obstruction.** These two facts are standard, and neither is a defect in the derivation.
But chemlean's prover decides *polynomial and semialgebraic claims over unknowns* (SOS /
coefficient comparison); it has **no rule** for Taylor's theorem, and the direct algebraic
reformulation of the remainder bound — `|F(Y+h)-F(Y)-DF(Y)h|² ≤ 9 r'⁴/Rr⁸` under `Y·Y ≥ Rr²`,
`(Y+h)·(Y+h) ≥ Rr²`, `h·h ≤ r'²` — is a quantified real-algebraic problem in six variables with a
parameter that the prover does **not** settle (a probe ran past the wall-clock budget). Likewise
**J-kep** is a statement about the *global* two-body flow (that the orbit is a closed smooth ellipse
with a periapse), an ODE existence/completeness fact that the prover, which works with one motion's
rates at a time, does not establish. So no leaf with this content can meet the workflow's strict rule
(*no join made only by reading*) **without adding real-analysis rules to chemlean** — a separate PR
with its part in `certificates.py`, its tests and an ADR — which this task forbids. That is the
precise, tool-level obstruction, not a mathematical gap. `status = proved`, `strict_closed = false`.

**Not shown here (out of scope).** The downstream *use* of these bounds — the averaged normal form,
the one-trip margin, the re-entry loss `S^{-3/2}`, the `J>0` decision and the sign of the accumulated
torque — belongs to the sibling drift leaves. The interface to H is **none**: this leaf uses no H
leaf and no H leaf depends on it.

## 10. Sources, and whether they were read

| Source | Read? | Used for |
| --- | --- | --- |
| `notes/87-b-grazing.md` sections 1-5 | **read in full** | targets: force bounds, `Λ`, `h',s',b',ε'`, the H3 audit, the `270`/`10^5` constants |
| `notes/18-b-kepler-mean.md` sections 1-6 | **read in full** | the symmetrized-product convention (line 47), `M`, `W1`, the `3, 72, 10, 420` bounds |
| `b4-s1-excursions-tidal-source-audit.md` (sibling, same residuals) | read | independent route; constants agree |
| `b4-s1-excursions-sharp-drift-constants.md` (sibling) | read | the four drift constants |
| `B-NONH-AUDIT.md` | read | the residual IDs covered |

No external paper is used and none is quoted. The paper-like inputs of the drift chain (`GMPS`,
Herman, KAM) are **not** used here. Nothing rests on a source only quoted.

## Files

`three_bodies/leaves/b4-s1-excursions-b4-drift-force-mean-recompute.chem.py`: `uv run chemlean` →
`ok (45 theorems; resting 27 on assumptions)`; `--sorries` → the same, **no `sorry`**; `ruff check`
and `ruff format --check` clean. Sibling (same residuals, independent route):
`b4-s1-excursions-tidal-source-audit.{md,chem.py}`.
