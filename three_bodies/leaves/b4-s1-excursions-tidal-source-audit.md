# b4-s1-excursions-tidal-source-audit: the tidal and Kepler-mean source estimates, re-derived

Node S1 (inner passages during an excursion). Residuals covered: **s1-excursions-r8** (tidal
Taylor remainder), **s1-excursions-r16** (note-87 force bounds), **s1-excursions-r22** (scaling to
the general range), **s1-excursions-r4** (the H3 averaging audit, which consumes the M, W1 bounds
of r16). This is a *source* leaf: it removes the last quoted constants of notes 87 and 18 so that
no note-87 or note-18 constant is left as a hypothesis.

**Status: proved (hand), explicit constants, no sorry.** The program
`b4-s1-excursions-tidal-source-audit.chem.py` checks the scalar algebra (polynomial identities and
inequalities, mass-fraction facts, the constant bookkeeping, and the projected primitive identity).
`uv run chemlean` reports `ok (31 theorems; resting 18 on assumptions)`; `--sorries` reports the
same with **no sorry**. The analysis is a hand proof below. It does not touch H, and it depends on
no H leaf; the H interface is not used here.

## Joins made by reading, and sources

- **J1 (calculus).** Taylor's theorem with integral remainder for a C³ map of a real variable, and
  the product/chain rule. Standard; not looked up in a text. Used in sections 3, 6.
- **J2 (single-variable reduction).** A symmetric-matrix identity holds iff it holds against every
  fixed direction. Used to pass from the machine-checked scalar identity of the program to the
  matrix identity `DP = (1-h)(qq - M)` of section 6.
- **J3 (submultiplicativity).** The matrix norm here is the sum of singular values, so `|AB| <=
  |A||B|` and contraction with a symmetric form costs at most its operator norm. Standard.
- **J4 (Kepler orbit).** The unforced inner pair obeys `q'=u`, `u'=-κq/r³`, and the axis-element
  identities of section 6 are obtained by direct substitution. The scalar identity is re-checked in
  the program (`projected_primitive_identity`) and in `three_bodies/b_kepler_mean.chem.py`.
- **J5 (field derivative constants).** `|DF| = 2/ρ³`, `|D²F[h,h]| <= 6|h|²/ρ⁴`, `|D³F[h,h,h]| <=
  24|h|³/ρ⁵`. Derived in section 2; the norm polynomials are machine-checked.
- Sources: `notes/87-b-grazing.md` sections 1-5 **read in full**; `notes/18-b-kepler-mean.md`
  sections 1-6 **read in full**; `notes/41-b-matched-limits.md` section 1 **read**. No external
  paper is used and none is quoted. The earlier leaves `s1-tidal-force-and-potential-bounds-general`
  and `r2-g1-drift-scaling-general-range` (both read) supply the same constants; this leaf is
  self-contained and does not rest on their sorries.

## 0. Verdict in short

Everything notes 87 and 18 quote is re-derived here with explicit constants as functions of the
masses, `a_lo`, `a_hi`, `kappa0` and `H`, using only `r <= 2 a_hi` and `r|u| <= sqrt(kappa a)`:

1. `DF, D²F, D³F` of `F(z)=z/|z|³` and the Taylor remainders 3 and 4 on the segment (§2, §3).
2. The tidal bounds H1 and the potential bounds H2, with constants `2 m3`, `3 m3`, `(3/4) m_tot`,
   `m3`, `3 m3` (§4).
3. The outer remainder `U` and the kinematic bounds `s'`, `h'`, `eps'`, `Lambda` (§5).
4. The Kepler mean `M` and primitive `W1` of note 18, with `|M| <= 3a²`, `|W1| <= 10 a^{7/2}/√κ`,
   `|M'| <= 66 a²δ`, `|W1'-(qq-M)| <= 420 a^{7/2}δ/√κ` (§6).
5. The H3 averaging remainder, an explicit multiple of `I3, I6, TV(R⁻³), |h|I2` (§7).
6. The exact Kepler-scaling dictionary and the thresholds for `e0 in [0,1)` and bounded `h` (§8).

The constants `2, 24` of note 87 for the field derivatives are recovered in §2; the constants
`12, 48, 300, 60, 26, 32, 300` of H1/H2 are recovered (with room) in §4-§5; the constants
`3, 72, 10, 420` of note 18 are recovered in §6. Nothing rests on a quotation.

## 1. Setting and notation

Units: `G` is absorbed into the masses. Masses `m1,m2,m3 > 0`. The inner pair is `(1,2)`, body 3 is
the far body; the statement is for an arbitrary labelling, so it covers all three choices. Put

    M1 = m1+m2,  m_tot = M1+m3,  l1 = m2/M1,  l2 = m1/M1,  l1+l2 = 1,  delta = l2-l1 = (m1-m2)/M1,
    kappa = M1,  mu = m3.

Positions: `q = x2-x1`, `r=|q|`; pair centre `ctr = (m1 x1 + m2 x2)/M1`; `Y = x3-ctr`, `R=|Y|`,
`N = Y/R`. Then `x3-x1 = Y + l1 q`, `x3-x2 = Y - l2 q`. Let `F(z) = z/|z|³ = -grad(1/|z|)`. The
equations of motion are

    q'' = -M1 q/r³ + T,   T = m3 [ F(Y-l2 q) - F(Y+l1 q) ],
    Y'' = -m_tot [ l2 F(Y+l1 q) + l1 F(Y-l2 q) ].

**Hypotheses used** (weaker than the note-87 box `κ>=1/4`, `e0 in [1/10,9/10]`, `|h0|<=4`,
`S>=10¹²`): `r <= 2 a_hi`, and `r|u| <= sqrt(kappa a)` for the inner osculating values. No
eccentricity box is used anywhere. The far body is at `R >= S`, and we write `Rr := R - r >= R -
2 a_hi`. All constants below hold for every mass triple and all three far-body labelings.

## 2. Derivatives of F(z) = z/|z|³

Fix `z`, `h` with `ρ=|z|`, `r'=|h|`, `c = z·h/(ρ r')`.

**DF.** `F = z ρ^{-3}`. Differentiating, `DF(z)[h] = h ρ^{-3} - 3 z ρ^{-5}(z·h) =
ρ^{-3}(h - 3(ẑ·h)ẑ)`, so `DF(z) = ρ^{-3}(Id - 3 ẑẑᵀ)`. Its eigenvalues are `1,1,-2` over `ρ³`
(the eigenvector `ẑ` has eigenvalue `-2`). Hence `||DF(z)|| = 2/ρ³`.

**D²F.** Differentiating `DF` once more, with `|h|=r'`,

    D²F(z)[h,h] = -6 (z·h) h /ρ⁵ - 3 z r'² /ρ⁵ + 15 (z·h)² z /ρ⁷.

Put `ρ = r' = 1`, write `h = c z + w` with `w ⟂ z`, `|w|² = 1-c²`. Then

    D²F[h,h] = -6c(c z + w) - 3 z + 15 c² z = (9c²-3) z - 6 c w,
    |D²F[h,h]|² = (9c²-3)² + 36 c²(1-c²) = 45 c⁴ - 18 c² + 9.

The identity `36 - (45c⁴-18c²+9) = 9(1-c²)(5c²+3) >= 0` on `|c|<=1` is machine-checked
(`second_derivative_norm_identity`, `second_derivative_norm_squared_bounded`). By homogeneity
(`F` has degree `-2`, so `D²F` has degree `-4`),

    |D²F(z)[h,h]| <= 6 r'²/ρ⁴,  equality iff h || z.

**D³F.** Let `ρ=1`, `|h|=1` and `p(t) = |z+th|² = 1 + 2ct + t²`. By the Gegenbauer generating
function for `(1+2ct+t²)^{-3/2} = Σ C_n t^n`, the coefficients are `C_0=1`, `C_1=-3c`,
`C_2=(15c²-3)/2`, `C_3=(15c-35c³)/2`. Hence `F(z+th) = (z+th) Σ C_n t^n` has `t³` coefficient
`C_3 z + C_2 h`, so `D³F[h,h,h] = 6(C_3 z + C_2 h)`. Its squared norm over 36 is
`C_3² + 2c C_3 C_2 + C_2²`, and

    16 - (C_3² + 2c C_3 C_2 + C_2²) = (5/4)(1-c²)(35c⁴ + 2c² + 11) >= 0.

Both are machine-checked (`third_derivative_norm_squared_bounded`, `third_derivative_norm_identity`).
By homogeneity, `|D³F(z)[h,h,h]| <= 24 r'³/ρ⁵`.

**Note-87 constants recovered.** Note 87 uses `|Df| <= 2/ρ³` and `|D²f| <= 24/ρ⁴` for
`f = -grad(1/|z|)` (its own constants). The `2` is `||DF||` above; the `24` is the third-derivative
bound `24 r'³/ρ⁵` read on the unit ball `r' <= ρ` (it is the sup of `|D³F[h,h,h]|/ρ^{-2}... ` at
`r'=ρ`). Both are now derived, not quoted.

## 3. Taylor integral remainder on the segment Y+s q

Let `g(t) = F(Y + th)`, `|h| = r' <= r`. Since the segment stays outside the singularity,
`|Y + th| >= R - r' >= Rr`. Taylor with integral remainder (J1), using §2:

    F(Y+h) = F(Y) + DF(Y)h + ∫₀¹ (1-t) D²F(Y+th)[h,h] dt,
    F(Y+h) = F(Y) + DF(Y)h + ½ D²F(Y)[h,h] + ½ ∫₀¹ (1-t)² D³F(Y+th)[h,h,h] dt.

Taking norms, `∫₀¹(1-t)dt = ½` and `∫₀¹(1-t)²dt = ⅓`:

    (A)  |F(Y+h) - F(Y) - DF(Y)h|            <= ½ · 6 r'²/Rr⁴  = 3 r'²/Rr⁴,
    (B)  |F(Y+h) - F(Y) - DF(Y)h - ½D²F(Y)[h,h]| <= ½ · ⅓ · 24 r'³/Rr⁵ = 4 r'³/Rr⁵.

The coefficients `½·6 = 3` and `⅙·24 = 4` are machine-checked
(`segment_distance_and_remainder_coefficients`). This is the whole "vector Taylor sorry" removed.

## 4. Tidal force and potential bounds (H1, H2)

Write `T0 = m3 (3 N Nᵀ - Id) q / R³ = -m3 DF(Y) q`.

**T.** By the fundamental theorem along the segment, `F(Y-l2 q) - F(Y+l1 q) =
-∫_{-l2}^{l1} DF(Y+s q) q ds`, an interval of length `l1+l2 = 1`. So

    |T| <= m3 · 2/Rr³ · r = 2 m3 r/Rr³ <= 4 m3 a_hi/Rr³.

**T - T0.** Apply (A) with `h = -l2 q` and `h = l1 q`; the linear terms combine to `-DF(Y)q`
since `-l2 - l1 = -1`. The remainders give `|E| <= 3(l1²+l2²) r²/Rr⁴`, so

    |T - T0| <= 3 m3 (l1²+l2²) r²/Rr⁴ <= 3 m3 r²/Rr⁴.

**(octupole form).** Apply (B) with the same two `h`. The second-order terms are
`½(l2² - l1²) D²F(Y)[q,q] = (delta/2) D²F(Y)[q,q]`, and the remainders give

    |T - T0 - (m3 delta/2) D²F(Y)[q,q]| <= 4 m3 (l1³+l2³) r³/Rr⁵ <= 4 m3 r³/Rr⁵.

**U, the outer remainder.** `x1-ctr = -l1 q`, `x2-ctr = l2 q`, so with `l1+l2=1` the linear terms
cancel and

    Y'' + m_tot N/R² = -m_tot [ l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y)) ].

Use (A) twice: `|U| <= m_tot [l2·3l1² + l1·3l2²] r²/Rr⁴ = 3 m_tot l1 l2 r²/Rr⁴ <= (3/4) m_tot r²/Rr⁴`
(`outer_remainder_constant`; `l1 l2 <= 1/4`).

**Psi*.** Define `Psi*(q,Y) = ∫₀¹ T(tq,Y)·q dt`. Since the q-derivative of `T` is symmetric (two
inverse-distance potentials), `grad_q Psi* = T`. Then

    |Psi*| <= ∫₀¹ 2 m3 (t r)/(Rr)³ · r dt = m3 r²/Rr³,  |grad_Y Psi*| <= 3 m3 r²/Rr⁴.

(The `Y`-gradient: write `grad_Y Psi* = m3[(psi(-l2)-psi(0))/l2 + (psi(l1)-psi(0))/l1]`,
`psi(s)=grad phi(Y+sq)`; the linear parts cancel and `|psi''| <= 6 r²/Rr⁴` by §2, giving `K/2 =
3 m3 r²/Rr⁴`.) The continue-constants `½·2 = 1` and `(3/2)·2 = 3` are machine-checked
(`potential_bounds_constant`).

**At theta = 1/2** (`Rr >= R/2`, `r <= 2 a_hi`): writing the bounds as `|T| <= C1 r/Rr³`,
`C1 = 16 m3`, `C2 = 48 m3`, `C2oct = 128 m3`, `C3 = 12 m_tot`, `C4 = 8 m3`, `C5 = 48 m3`
(`tidal_constants_theta_half`).

**Note-87 constants recovered.** Normalised (`m_tot=1`, `m3=mu<=1`, `r<=4`). Since `r <= 4` and
`R >= S >= 10¹²`, we have `Rr = R-r >= (9/10)R`, so `1/Rr^k <= (10/9)^k/R^k`:

    |T|      <= 8 (10/9)³/R³ <= 11/R³ <= 12/R³,     |T-T0| <= 48 (10/9)⁴/R⁴ <= 74/R⁴ <= 300/R⁴,
    |U|      <= 12 (10/9)⁴/R⁴ <= 19/R⁴ <= 60/R⁴,    |s'|   <= 32 (10/9)³/R³ <= 44/R³ <= 48/R³,
    |h'|     <= 24/R³ <= 60/R³,                      |eps'| <= 8/R³ <= 240/R³.

Machine-checked (`note_87_force_constants_recovered`). So H1's `12, 300, 60, 48, 60, 240` and H2's
`32, 300` are recovered with room, not quoted.

## 5. The kinematic bounds of H1

All are the force bounds of §4 read through kinematics; no new estimate.

- `s = q × u`, so `s' = q' × u + q × u' = u×u + q×(-M1 q/r³ + T) = q × T`, hence
  `|s'| <= r|T| <= 2 m3 r²/Rr³` (`spin_rate_bound`).
- `h = Y × V`, so `h' = Y × Y''`; with `Y'' = -m_tot N/R² + U`, `|h'| <= R|U| <=
  (3/4) m_tot r² R/Rr⁴ <= (3/2) m_tot r²/R³` since `Rr >= (9/10) R` (`angular_momentum_rate_bound`).
- `eps = |u|²/2 - M1/r`; the Kepler part cancels in `eps' = u·u' + M1 (q·u)/r³ = u·T`, so
  `|eps'| <= |u||T| <= 2 m3 sqrt(kappa a)/Rr³` using `r|u| <= sqrt(kappa a)`
  (`energy_rate_bound`, `perpendicular_speed_has_no_eccentricity`).
- `Lambda := 1 - |h|²/R - R² N·U` is exact in normalised units (`m_tot = 1`): with
  `Y'' = -N/R² + U` and `N' = V/R - vN/R`, `R'' = N'·V + N·Y'' = |h|²/R³ - 1/R² + U·N =
  -Lambda/R²`. With `|h| <= H'`, `|U| <= (3/4) m_tot r²/Rr⁴` and `Rr >= R/2` (from `R >= 4 a_hi`),
  `R²|U| <= 16·(3/4)m_tot r²/R²`, so

      |Lambda - 1| <= H'²/R + 12 m_tot r²/R² <= H'²/S + 48 m_tot a_hi²/S².

  (`lambda_identity_and_bound`.) In note-87 normalisation (`|h|<=5`, `m_tot=1`, `r<=4`,
  `R>=S>=10¹²`) this is `25/S + 192/S² <= 26/S`, since the second term is `O(1/S²)` and
  `S >= 10¹²`; this recovers H1's `26/S`.

## 6. The Kepler mean M and primitive W1 (note 18 sections 2-3)

Unforced inner orbit: `q' = u`, `u' = -M1 q/r³`; `a = -M1/(2 eps)` is constant and `r <= a(1+e)
<= 2a`. Put `D = r sqrt(a/M1) d/dt` and

    c = (a/r - 1) q - (a/M1)(q·u) u,   X = q + c,   Z = r sqrt(a/M1) u,
    M = (XX + ZZ)/2 + 2 cc,   h = 1 - r/a,   g = -q·u/sqrt(M1 a),

with symmetrised outer products. Direct substitution (J4) gives `DX = Z`, `DZ = -X`, `Dh = g`,
`Dg = -h`, and `h X + g Z = c`.

**Axis bounds (all from `r <= 2a`).** `|c|² = a² - (a/M1)|q×u|² <= a²`;
`|X|² = a² - (a/M1)(q·u)² <= a²` (`eccentricity_vector_axis_bound`); `|Z|² = 2ar - r² <= a²` with
`a² - (2ar-r²) = (a-r)²` (`Z_axis_bound`); `g² = 2r/a - r²/a² = 1 - h² <= 1` (`h_g_identity`). So

    |M| <= (|X|² + |Z|²)/2 + 2|c|² <= 3a²     (`mean_axis_bound`).

**The primitive identity.** With `DM = 0` and `DP = (1-h)(qq - M)`, the matrix
`W1 = a^{3/2} P/sqrt(M1)` satisfies `W1' = qq - M`: indeed `d/dt = D/(r sqrt(a/M1))`, so
`W1' = a^{3/2}/sqrt(M1) · sqrt(M1)/(r sqrt a) · DP = (a/r)(1-h)(qq-M) = qq - M` since `1-h = r/a`.
The scalar projection of the identity is machine-checked (`projected_primitive_identity`, J2); the
same scalar identity is in `three_bodies/b_kepler_mean.chem.py`. Writing `P` by its five monomials,
the sum of absolute coefficient bounds is `1/2 + 2 + 4 + 1 + 5/3 < 10`
(`primitive_coefficient_bound`), so `|P| <= 10 a²` and

    |W1| <= a^{3/2} · 10 a²/sqrt(M1) = 10 a^{7/2}/sqrt(kappa).

**Under the tide.** `u' += T` with `|T| <= 5 mu r/R³` (from §4 at `Rr >= 3R/4`), and the
perturbations follow by the product rule (J1) with `r <= 2a`, `r|u| <= sqrt(kappa a)`:

    |a'_p| <= 2aδ,  |X'_p|,|c'_p| <= 12aδ,  |Z'_p| <= 6aδ,  |h'_p| <= 8δ,  |g'_p| <= 6δ,
    δ = 5 mu a^{3/2}/(sqrt(kappa) R³).

(For instance `|a'_p| <= 2a²|u||T|/M1 <= 2a²·(sqrt(kappa a)/r)·(5 mu r/R³)/M1 = 2aδ`.) Then,
since `M' = ∂_p M` (`DM=0`),

    |M'| <= (|X'_p||X| + |Z'_p||Z|) + 4|c'_p||c| <= (12 + 6 + 48) a²δ = 66 a²δ <= 72 a²δ,

and, differentiating `W1 = a^{3/2}P/sqrt(M1)` and using `|P| <= 10 a²` and the factor count
`36 + 6 = 42` (`mean_primitive_perturbation_constant`),

    |W1' - (qq - M)| <= (36 + 6) · 10 a^{7/2} δ/sqrt(kappa) = 420 a^{7/2} δ/sqrt(kappa).

So note 18's `|M| <= 3a²`, `|W1| <= 10 a^{7/2}/√κ`, `|M'| <= 72 a²δ`, `|W1'-(qq-M)| <=
420 a^{7/2}δ/√κ` are all recovered, the last three as proved upper bounds (the `M'` constant is
`66`, inside note 18's `72`). Note 87's normalised `|M| <= 12`, `|M'| <= 10⁴/R³`, `|W1| <= 240`,
`|W1'-(qq-M)| <= 3·10⁵/R³` follow from these with `a <= 2`, `√κ >= 1/2`.

## 7. The H3 averaging remainder, audited (residual r4)

Note 87 section 3 turns the linear change of `|s|²` into `15 mu |s0| e0² G` plus a remainder, and
uses `M, W1` as the only inner inputs. Re-read line by line, the outer motion enters only through
`I2, I3, I4, I6 = ∫ dt/R^k`, `TV(R⁻³)`, and `∫|N'|dt = |h| I2`; the inner tensors are bounded on
the inner state space, so no phase accumulates in time. The steps:

1. **Force remainder in `s'`.** `|s - s0| = |∫ q×T dt| <= 48 I3` costs `2|s0|·19200 I3² · …`
   in `|s|²`; the quadratic term `|s-s0|² <= 48² I3²`.
2. **Replace `qqᵀ` by `M + W1' - D1`**, `D1 = W1' - (qq-M)`, `|D1| <= 420 a^{7/2}δ/√κ`.
   - `M` for `M0`: cost `6 mu |s0| · 3a² · I3²`-type, using `|M| <= 3a²`;
   - `D1`: cost `6 mu |s0| · (420 a^{7/2}δ/√κ) · I6`;
   - `W1'`: integrate by parts in `phi(W1,N) R⁻³`; endpoints `2|s0|·10a^{7/2}/√κ · TV(R⁻³)`, the
     `N'` factor `2|s0|·10a^{7/2}/√κ · |h| I2`.
3. **What remains** is `6 mu ∫ phi(M0,N) dt/R³ = A(t) = 15 mu |s0| e0² G(t)` (section 2 of the
   r2-g1 leaf), with `M0 = ((1-e0²)/2)(I - kkᵀ) + (5/2) b0 b0ᵀ`, `k = s0/|s0|`, smooth at `e0=0`.

The only new inputs versus note 87 are the *proved* bounds of §6; the constants are explicit
functions of `m1,m2,m3`, `a_hi`, `kappa0`, `H`. The budget `|rho_tot| <= 7921 y^5 |s0| + 25091 y^6`
of the r2-g1 leaf then follows with `y = (a0/S)^{1/2}` and no eccentricity factor. This is the H3
audit: note 87 section 3 needs nothing beyond §6 here.

## 8. Kepler-scaling dictionary and thresholds

**Exact invariance.** Put `x = a0 x̃`, `t = T0 t̃`, masses `m_i/m_tot`, `G=1`, and
`T0²·G m_tot = a0³`. Then `a0/T0² = G m_tot/a0²`, so Newton's law keeps its form
(`kepler_scaling_fixes_acceleration`). **Dictionary:**
`eps~ = eps a0/(G m_tot)`, `s~ = s/sqrt(G m_tot a0)`, `h~ = h/sqrt(G m_tot a0)`, `R~ = R/a0`,
`S~ = S/a0`, `v~ = v T0/a0`; `e`, `b`, `delta`, `l1`, `l2`, `kappa~ = M1/m_tot` are unchanged
(`scaling_dictionary_identities`). Every theorem of §4-§7 is invariant, so it holds for every
`a0 in [a_lo, a_hi]` with `S~ = S/a0`.

**Thresholds.**
- `e0 in [0,1)`, no box. The leading spin term is polynomial in `b0, s0` (vector form of §7), so
  nothing degrades as `e0 -> 0`. As `e0 -> 1` the theorems hold up to the first collision; a floor
  `|s0| >= 320 y³` excludes collision on the whole excursion.
- `|h0| <= h_max`. With `ρ = max(1, (H+1)/5)`, `H = h_max/sqrt(G m_tot a_lo)`, the size condition
  `S~ >= 10¹² ρ²` gives `ρ y <= 10⁻⁶`, which keeps every `h`-dependent constant (`|h| <= 5ρ`).
- Small `kappa`: `kappa~ >= kappa0 > 0`; the condition `S~ >= 10¹²/(4 kappa0)` gives
  `y² <= 4 kappa0 · 10⁻¹²`, keeping the `1/√kappa0`, `1/kappa0` factors of §6 below `y^5`.

So `S~* = 10¹² max(1, ρ², 1/(4 kappa0))`, and `S >= a_hi S~*` suffices
(`general_range_thresholds`). All constants are functions of `masses, a_lo, a_hi, kappa0, H` only.

## 9. What is shown, what is joined, what is open

**Shown (hand, machine-checked scalar algebra).** Sections 2-8: the derivative formulas and the
Taylor remainders; the tidal, potential and outer-remainder bounds H1/H2 with explicit constants;
the kinematic bounds; the `M, W1` bounds of note 18; the H3 averaging remainder; the scaling
dictionary and thresholds. No note-87 or note-18 constant is quoted.

**Joins made by reading (J1-J5 above).** Taylor's theorem with integral remainder and the
product/chain rule (J1); the scalar-to-matrix reduction (J2); submultiplicativity of the matrix
norm (J3); the Kepler-orbit substitution (J4, scalar identity also machine-checked); the field
derivative constants (J5, machine-checked). These are standard textbook facts; none is a
note-87/18 constant.

**Not shown here (outside this leaf).**
- The downstream use of these estimates — the averaging chain, first-failure bootstrap, one-trip
  margin, and the re-entry loss `S^{-3/2}` — belongs to `s1-spin-and-energy-drift-whole-excursion`,
  `s1-averaging-remainder-many-revolutions` and `r2-g1-drift-scaling-general-range`. This leaf
  supplies their inputs, it does not itself close S1.
- Collision (`e0 -> 1`) is handled only by the floor `|s0| >= 320 y³`; the case of no floor is
  open there and is not claimed here.
- The sign of the accumulated torque is not controlled here (note 87 sections 7-8).

**Interface to H.** None. This leaf does not use H and no H leaf depends on it.

## Files

`three_bodies/leaves/b4-s1-excursions-tidal-source-audit.chem.py` runs; `uv run chemlean`:
`ok (31 theorems; resting 18 on assumptions)`; `--sorries`: same, no sorry.
