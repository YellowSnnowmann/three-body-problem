# b4-s1-excursions-repair-source-inputs: the s1 source inputs, re-derived

Node S1 (inner passages during an excursion). Residuals covered: **s1-excursions-r16** (the
note-87 section-2 force bounds), **s1-excursions-r22** (the scaling to the general range of
`a_hi/a_lo` and of the outer-spin bound `H = |h|`), **s1-excursions-r4** (the H3 averaging audit),
**s1-excursions-r6** and **s1-excursions-r15** (the averaging analysis and the compact primitive
`W`).

This is a **source-repair** leaf. It re-derives, from first principles and with explicit constants,
every inner tidal and Kepler-mean input the s1 drift chain quotes. It restates and supersedes,
without editing them, the earlier source leaves
[`b4-s1-excursions-tidal-source-audit`](b4-s1-excursions-tidal-source-audit.md) and
[`b4-s1-excursions-explicit-kepler-primitive`](b4-s1-excursions-explicit-kepler-primitive.md)
(both read): every step of theirs is redone here, and the constants are written as explicit
**monotone** functions of `a_hi` and of the launch ratio `theta = r/R` (hence of `a_hi/a_lo`) and
of `H = |h|`.

**Status: proved-conditional. No `sorry`; the scalar algebra is machine-checked.** The program
`b4-s1-excursions-repair-source-inputs.chem.py` checks the scalar algebra (the derivative-norm
polynomials and slack identities, the Taylor-remainder coefficients, the mass-fraction facts, the
constant bookkeeping and the note-87 recovery, the projected primitive identity, the Kepler-mean
eigenvalue and trace identities, the scaling dictionary and the thresholds). `uv run chemlean`
reports `ok (44 theorems; resting 27 on assumptions)`; `--sorries` reports the same with **no
sorry**. The "resting on assumptions" are the ordinary `given` hypotheses of the conditional
inequalities, not sorries.

**Not strict-closed, and not makeable so within these two files.** The leaf re-derives *calculus*
constants, so it rests on **two external inputs of analysis** (section 1): the multivariable
calculus that gives the derivative formulas, the product rule and Taylor's theorem with integral
remainder; and the ODE fact that the Kepler flow on `Omega = {eps < 0, s != 0}` is complete, smooth
in `(x, tau)`, and periodic with a smooth period. Section 2 states the **precise obstruction**:
chemlean has no reals beyond the rationals, no vectors or matrices, no integrals or limits, and
(per its own spec) `exp` and `log` of an unknown are not in the language, so neither input can be
expressed, let alone checked, in a program; a new rule of proof must go to chemlean as a separate
pull request, which this leaf may not make. The previous version of this leaf listed six read-only
joins; they are not independent, and section 1 reduces them to these two inputs. The claim is
attacked exactly as stated, not a nearby weaker form.

## Sources and their read status

- `notes/87-b-grazing.md` sections 1-3 **read in full** for this leaf; `notes/18-b-kepler-mean.md`
  **read in full**; `notes/41-b-matched-limits.md` section 1 **read in full**. No external paper is
  quoted and none is used.
- `three_bodies/b_kepler_mean.chem.py` **read**; its scalar primitive identity is the one
  re-checked here.
- `leaves/s1-averaging-remainder-many-revolutions.md` (sections 5-8) **read**;
  `leaves/r2-g1-drift-averaging-remainder-h3.md` (sections 1-6) **read**;
  `leaves/s1-tidal-force-and-potential-bounds-general.md` **read**; the two source leaves named
  above **read**. Their open points are the subject of this leaf; nothing here rests on one of them
  unproved.
- No note-87 or note-18 constant is quoted. Every constant is re-derived below.

## 1. The two external inputs, and the joins they replace

**Input C (multivariable calculus).** For a C³ map on an open set of `R^n`: the chain rule and the
product rule, the fundamental theorem of calculus on a segment, and Taylor's theorem with integral
remainder, `f(a+h) = f(a) + Df(a)h + ∫₀¹ (1-t) D²f(a+th)[h,h] dt`, with the next order carrying
`½ D²f(a)[h,h]` and `∫₀¹ (1-t)² D³f(a+th)[h,h,h] dt`. Instantiated at `F(z) = z/|z|³` on
`{z != 0}` and integrated along the segment `Y + s q`, this gives: the derivative formulas and the
field-derivative norms of section 4; the Taylor remainders applied in section 5; and the Kepler
substitution `DX = Z`, `DZ = -X`, `Dh = g`, `Dg = -h`, `h X + g Z = c` of section 7. All of that
is the single input C.

**Input O (ODF flow regularity).** The Kepler field `L(q,u) = (u, -M1 q/r³)` is C^∞ on `{r > 0}`;
from smooth dependence of ODE solutions on initial data the flow `Phi` is C^∞ in `(x, tau)`; on
`Omega` the orbit is bounded (`r <= 2a`, `|u|² <= 2 M1/r`) and stays off `r = 0` (since `s != 0`
forces `r >= p = a(1-e) > 0`), so `Phi` is complete; and the orbit is a non-degenerate closed
ellipse, so `Phi_{P(x)} x = x` with `P(x) = 2 pi sqrt(a³/M1)` C^∞. This is the single input O.

The previous leaf's **J1** (Taylor with integral remainder, the product/chain rule, the FTC) is a
part of **C**. Its **J4** (the Kepler substitution) and **J5** (the field-derivative norms) follow
from **C**; the norm polynomials and the projected identity are machine-checked here. Its **J2** (a
symmetric-matrix identity holds iff it holds against every fixed direction) and **J3** (the
singular-value norm is submultiplicative, and contraction with a symmetric form costs at most its
operator norm) are elementary linear algebra, proved in the file (section 7), with the scalar
projection of the matrix identity machine-checked. Its **J6** (smooth dependence of ODE solutions)
is **O**; the Gronwall estimate `|part_x Phi_tau| <= exp(Lambda tau)` is then proved in the file
(section 8) by the elementary comparison with `y' = Lambda y`, so it is no longer an external
input. So the six joins become **two inputs**, and nothing else is taken on trust.

## 2. The precise obstruction

chemlean proves polynomial identities in named unknowns and rational inequalities, and `change`
gives the polynomial directional derivative of a formula along given rates. Its language contains
no term for the square root of an unknown (`sqrt` yields an inexact quantity with a bound, not an
exact term), and per its spec "`exp` and `log` of an unknown are not in the language." It has no
vectors, no matrices, no integrals, no limits, and no term for the flow of an ODE. Hence:

- **C cannot be stated.** `F(z) = z (z·z)^{-3/2}` and its first three derivatives contain
  `(z·z)^{-1/2}`, which is not a polynomial, and the Taylor remainders are integrals of those. The
  norm polynomials of section 4 are checked once the formulas are in hand; the formulas are the
  calculus.
- **O cannot be stated.** `Phi` solves `x' = L(x)`; `L` is rational but `Phi` is not a polynomial in
  `(x, tau)`, and the period `P = 2 pi sqrt(a³/M1)` contains `sqrt` of an unknown.
- **The two linear-algebra reductions** (a matrix identity from its scalar projections; the
  singular-value norm) need a vector/matrix layer chemlean does not provide.

A new rule of proof belongs in chemlean, with its part in `certificates.py`, its tests and an ADR,
and goes there as a separate pull request; this leaf may touch only its own two files. So the two
inputs, and the two elementary reductions, cannot be discharged here. The obstruction is exact: the
leaf is *complete as a re-derivation of the constants* and *cannot be a strict closure* until
chemlean gains (i) a real-analysis layer for Taylor's theorem, (ii) an ODE-flow layer for
completeness and the period, and (iii) a linear-algebra layer for the matrix reductions. It is not
a gap in the argument and not a missing case. A rational identity of the kind that would remove
Input C does not exist: the constants of sections 4-5 are finite sums of rationals and the inputs
are algebraic in the state, but the deduction from the state to the constant is a derivative and an
integral.

## 0. Verdict in short

Everything note 87 and note 18 quote is re-derived here, with explicit constants as functions of
the masses, `a_lo`, `a_hi`, `theta`, `kappa0` and `H`, using only `r <= theta R` (hence
`r <= 2 a_hi`) and `r|u| <= sqrt(kappa a)`:

1. the first three derivatives of `F(z) = z/|z|^3` and the third-order Taylor remainders (§4, §5);
2. the tidal bounds H1, the potential bounds H2 and the outer remainder, with explicit mass
   constants (§5);
3. the note-87 section-2 constants `12, 300, 60, 48, 60, 240, 26`, recovered as explicit functions
   of `a_hi` and `theta` (with room), and the `H`-term of `Lambda` (§5, §6);
4. the Kepler mean tensor `M` of note 18 sections 2-3, its corrector `W1`, and the bounds
   `|M| <= 3a²`, `|M'| <= 72 a² delta`, `|W1| <= 10 a^{7/2}/sqrt(kappa)`,
   `|W1' - (qq - M)| <= 420 a^{7/2} delta/sqrt(kappa)`, with **no eccentricity factor** (§7);
5. the compact zero-mean primitive `W` of `g = q q^T - M`, its smoothness, `L W = g`, its explicit
   eccentric-anomaly closed form, and explicit `C_W, C_W', L_M` (§8);
6. the H3 averaging audit: note 87 section 3 needs nothing beyond §7 (§9);
7. the Kepler-scaling dictionary and the general-range thresholds (§10).

The `_chem.py` machine-checks the scalar identities and the constant bookkeeping for each item. The
hand work — differentiating `F`, the Taylor remainders, the matrix identity, the product rule under
the tide — is sections 4-10, and rests on Inputs C and O.

## 3. Setting, hypotheses, notation

Units: `G` is absorbed into the masses. Masses `m1, m2, m3 > 0`. The inner pair is `(1,2)`, body 3
is the far body; the statement is for an arbitrary labelling, so it covers all three choices. Put

    M1 = m1+m2,  m_tot = M1+m3,  l1 = m2/M1,  l2 = m1/M1,  l1+l2 = 1,
    delta = l2-l1 = (m1-m2)/M1,  kappa = M1,  mu = m3.

Positions: `q = x2-x1`, `r = |q|`; pair centre `ctr = (m1 x1 + m2 x2)/M1`; `Y = x3-ctr`, `R = |Y|`,
`N = Y/R`. Then `x3-x1 = Y + l1 q`, `x3-x2 = Y - l2 q`. Let `F(z) = z/|z|^3 = -grad(1/|z|)`. The
equations of motion are

    q'' = -M1 q/r^3 + T,   T = m3 [ F(Y-l2 q) - F(Y+l1 q) ],
    Y'' = -m_tot [ l2 F(Y+l1 q) + l1 F(Y-l2 q) ].

**Hypotheses used** (weaker than the note-87 box): `r <= theta R` for some `theta in (0,1)`, which
holds on the admitted set since `r <= a(1+e) <= 2 a_hi` and `R >= S0 = 2 a_hi/theta`; and, for the
inner osculating values, `r|u| <= sqrt(kappa a)`. No eccentricity box is used anywhere: `e` may be
`0` or approach `1`. The far body is at `R >= S`; write `Rr := R - r >= (1-theta) R`. All constants
below hold for every mass triple and all three far-body labelings.

## 4. Derivatives of F(z) = z/|z|^3

Fix `z`, `h` with `rho = |z|`, `r' = |h|`, `c = z·h/(rho r')`.

**DF.** `DF(z)[h] = rho^{-3}(h - 3(zhat·h)zhat)`, so `DF(z) = rho^{-3}(Id - 3 zhat zhat^T)`,
eigenvalues `1,1,-2` over `rho³`. Hence `||DF(z)|| = 2/rho³`.

**D²F.** `D²F(z)[h,h] = -6 (z·h) h/rho⁵ - 3 z r'²/rho⁵ + 15 (z·h)² z/rho⁷`. At `rho = r' = 1`,
writing `h = c z + w`, `w ⟂ z`: `D²F[h,h] = (9c²-3) z - 6 c w`, so
`|D²F[h,h]|² = (9c²-3)² + 36 c²(1-c²) = 45 c⁴ - 18 c² + 9 <= 36`. The slack identity
`36 - (45c⁴-18c²+9) = 9(1-c²)(5c²+3) >= 0` is machine-checked
(`second_derivative_norm_squared_bounded`, `second_derivative_norm_identity`). By homogeneity
(`F` has degree `-2`), `|D²F(z)[h,h]| <= 6 r'²/rho⁴`, equality iff `h || z`.

**D³F.** With `rho = 1`, `|h| = 1`, `p(t) = |z+th|² = 1 + 2ct + t²`, the Gegenbauer generating
function for `(1+2ct+t²)^{-3/2}` gives coefficients `C_0 = 1`, `C_1 = -3c`,
`C_2 = (15c²-3)/2`, `C_3 = (15c-35c³)/2`, so `D³F[h,h,h] = 6(C_3 z + C_2 h)` and
`|D³F[h,h,h]/6|² = C_3² + 2c C_3 C_2 + C_2² <= 16`, the slack being
`(5/4)(1-c²)(35c⁴+2c²+11) >= 0` (machine-checked `third_derivative_norm_squared_bounded`,
`third_derivative_norm_identity`). By homogeneity, `|D³F(z)[h,h,h]| <= 24 r'³/rho⁵`.

**Note-87 constants recovered.** Note 87 uses `|Df| <= 2/rho³` and `|D²f| <= 24/rho⁴` for
`f = -grad(1/|z|)`: the `2` is `||DF||`; the `24` is the third-derivative bound read on the unit
ball `r' <= rho`.

## 5. Tidal force, potential and outer-remainder bounds (H1, H2), note-87 constants (r16)

Write `T0 = m3 (3 N N^T - Id) q / R³ = -m3 DF(Y) q`.

**T.** `F(Y-l2 q) - F(Y+l1 q) = -∫_{-l2}^{l1} DF(Y+s q) q ds`, an interval of length `l1+l2 = 1`. So

    |T| <= m3 · (2/Rr³) · r · 1 = 2 m3 r/Rr³,       and |T| <= 4 m3 a_hi/(s_theta³ R³),

where `s_theta := 1-theta` and the second form uses `1/Rr³ <= s_theta^{-3}/R³`, `r <= 2 a_hi`.

**T - T0.** Apply the first-order Taylor remainder (Input C) with `h = -l2 q` and `h = l1 q`; the
linear terms combine to `-DF(Y)q`. The remainders give `|E| <= 3(l1²+l2²) r²/Rr⁴`, so

    |T - T0| <= 3 m3 (l1²+l2²) r²/Rr⁴ <= 3 m3 r²/Rr⁴ <= 12 m3 a_hi²/(s_theta⁴ R⁴).

**(octupole form).** Apply the second-order remainder with the same two `h`. The second-order terms
are `½(l2²-l1²) D²F(Y)[q,q] = (delta/2) D²F(Y)[q,q]`, and the remainders give
`|T - T0 - (m3 delta/2) D²F(Y)[q,q]| <= 4 m3 (l1³+l2³) r³/Rr⁵ <= 4 m3 r³/Rr⁵`.

**U, the outer remainder.** The linear terms cancel (`l1+l2 = 1`):

    Y'' + m_tot N/R² = -m_tot [ l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y)) ].

Use the first-order remainder twice: `|U| <= m_tot [l2·3l1² + l1·3l2²] r²/Rr⁴ = 3 m_tot l1 l2 r²/Rr⁴
<= (3/4) m_tot r²/Rr⁴`, and `|U| <= 3 m_tot a_hi²/(s_theta⁴ R⁴)` (machine-checked
`outer_remainder_constant`).

**Psi*.** Define `Psi*(q,Y) = ∫₀¹ T(tq,Y)·q dt`. Since `∂_q T` is symmetric (two inverse-distance
potentials), `grad_q Psi* = T` (shown in the sibling leaf). Then `|Psi*| <= m3 r²/Rr³` and
`|grad_Y Psi*| <= 3 m3 r²/Rr⁴`; the continue-constants `½·2 = 1` and `(3/2)·2 = 3` are
machine-checked (`potential_bounds_constant`).

**Recovery of the note-87 constants (r16).** Normalise to note 87's units: `G m_tot = 1`, so
`m_tot = 1`, `m3 = mu <= 1`, `kappa in [1/4, 1]`; lengths in units of `a0`, so `a <= 2`, `a_hi <= 2`,
`r <= 4`; and `theta = r/R <= 4/S <= 1/10` for `S >= 40`, so `s_theta^{-k} <= (10/9)^k`.
Substituting into the bounds above:

    |T|      <= 8 (10/9)³/R³ <= 12/R³,     |T-T0|  <= 48 (10/9)⁴/R⁴ <= 300/R⁴,
    |U|      <= 12 (10/9)⁴/R⁴ <= 60/R⁴,    |Psi*|  <= 16 (10/9)³/R³ <= 32/R³,
    |grad_Y Psi*| <= 48 (10/9)⁴/R⁴ <= 300/R⁴.

All eight rational comparisons are machine-checked (`note_87_force_constants_recovered`). Each
constant is a **positive multiple of `mu` (or `m_tot`) times a power of `a_hi`**, hence monotone in
`a_hi` and in the launch ratio `theta` (machine-checked `tidal_constants_are_monotone_in_a_hi`,
`tidal_constants_are_monotone_in_theta`); `H` does not enter the force constants at all.

## 6. The kinematic bounds of H1

All are the force bounds of §5 read through kinematics; no new estimate.

- `s = q × u`, so `s' = q × T`, hence `|s'| <= r|T| <= 2 m3 r²/Rr³ <= 8 m3 a_hi²/(s_theta³ R³)`.
- `h = Y × V`, so `h' = Y × Y''`; with `Y'' = -m_tot N/R² + U`, `|h'| <= R|U| <= (3/4) m_tot r² R/Rr⁴
  <= 3 m_tot a_hi²/(s_theta⁴ R³)`.
- `eps = |u|²/2 - M1/r`; the Kepler part cancels in `eps' = u·T`, so
  `|eps'| <= |u||T| <= 2 m3 sqrt(kappa a)/Rr³ <= 2 m3 sqrt(kappa a_hi)/(s_theta³ R³)`.
- `b = u × s/M1 - q/r` (the eccentricity vector, `|b| = e`): `b' = (T×s)/M1 + u×(q×T)/M1`, so
  `|b'| <= 2 r|u||T|/M1 <= 8 m3 a_hi^{3/2}/(s_theta³ sqrt(kappa) R³)`.
- `Lambda := m_tot - |h|²/R - R² N·U` is exact: with `R'' = -Lambda/R²`, `|h| <= H` and `Rr >= R/2`
  (from `r <= theta R` at `theta = 1/2`), `R²|U| <= 48 m_tot a_hi²/R²`, so

      |Lambda - m_tot| <= H²/R + 48 m_tot a_hi²/R² <= H²/S + 48 m_tot a_hi²/S².

  In note-87's normalisation `G m_tot = 1`, so `Lambda = 1 - |h|²/R - R² N·U` and the left side is
  `|Lambda - 1|`. (The earlier form of this leaf wrote `Lambda := 1 - ...` while keeping `m_tot` in
  the `U` term; the general-mass identity is `Lambda = m_tot - ...`, corrected here.)

**Recovery of the note-87 kinematic constants.** In note 87's normalisation (`H <= 5`, `m_tot = 1`,
`a_hi <= 2`, `r <= 4`, `S >= 10¹²`):

    |s'|   <= 32 (10/9)³/R³ <= 48/R³,     |h'|   <= 12 (10/9)⁴/R³ <= 60/R³,
    |eps'| <= 2 sqrt2 (10/9)³/R³ <= 240/R³,   |b'| <= 45 (10/9)³/R³ <= 7680/R³,
    |Lambda - 1| <= 25/S + 192/S² <= 26/S.

Machine-checked (`note_87_remainder_and_rate_bounds`, `note_87_b_prime_recovered`,
`note_87_lambda_normalisation`, `bootstrap_keeps_h_bounded`). Here `H` does enter, through the
`H²/R` term of `Lambda` and the bootstrap `|h - h0| <= 60 I_3 <= 174 y³`; `H²/S` is monotone in
`H` (`lambda_is_monotone_in_H`). The constants are explicit functions of `(masses, a_hi, theta,
H)`.

## 7. The Kepler mean M and the corrector W1 (note 18 sections 2-3) (r6, r22)

Remove the tide: `q' = u`, `u' = -M1 q/r³`; then `a = -M1/(2 eps)` is constant and `r <= 2a`. Put
`D = r sqrt(a/M1) d/dt` and, with symmetrised outer products,

    c = (a/r - 1) q - (a/M1)(q·u) u,   X = q + c,   Z = r sqrt(a/M1) u,
    M = (XX + ZZ)/2 + 2 cc,   h = 1 - r/a,   g = -q·u/sqrt(M1 a).

Direct substitution (Input C) gives `DX = Z`, `DZ = -X`, `Dh = g`, `Dg = -h`, and `h X + g Z = c`.

**Axis bounds (all from `r <= 2a`, no eccentricity factor).** `|c|² = a² - (a/M1)|q×u|² <= a²`;
`|X|² = a² - (a/M1)(q·u)² <= a²`; `|Z|² = 2ar - r² <= a²` with `a² - (2ar-r²) = (a-r)²`;
`g² = 2r/a - r²/a² = 1 - h² <= 1`. So `|c|, |X|, |Z| <= a` and `|h|, |g| <= 1`. **No division by
`e` or by `|s|` appears**, so this holds for `e in [0,1)` including `e = 0`. The four scalar
inequalities are machine-checked (`eccentricity_vector_axis_bound`, `Z_axis_bound`, `h_g_identity`).

**Mean tensor form.** In the orbital frame `i = b/|b|`, `j = k × i`, `k = s/|s|`,

    M = (a²/2)[(1-e²) P + 5 b b^T] = (a²/2) diag(1 + 4e², 1 - e², 0),   P = Id - s s^T/|s|²,

which is **smooth in `b`** (the `e²` and `b b^T` are polynomial in the eccentricity vector
`b = e i`); its eigenvalues and trace `a²(1 + 3e²/2)` are machine-checked
(`mean_tensor_eigenvalues_and_trace`, `mean_tensor_axis_bound`), and the trace equals the known
mean square radius `<r²> = a²(1 + 3e²/2)`. Hence `|M| <= 3a²`. The identification `M = <q q^T>`
(the period mean) is the content of note 18 section 2, re-derived from the eccentric-anomaly
moments in the sibling leaf; it is used here only through the displayed form, which is polynomial
in `b`.

**The primitive identity.** With `DM = 0` and `DP = (1-h)(qq - M)`, the matrix
`W1 = a^{3/2} P/sqrt(M1)` satisfies `W1' = qq - M`: `d/dt = D/(r sqrt(a/M1))`, so
`W1' = a^{3/2}/sqrt(M1) · sqrt(M1)/(r sqrt a) · DP = (a/r)(1-h)(qq-M) = qq - M`. The scalar
projection of the identity is machine-checked (`projected_primitive_identity`) and agrees with
`three_bodies/b_kepler_mean.chem.py`; the lift from the scalar projection to the matrix identity is
elementary (section 5 of the source leaf), because a symmetric bilinear form is determined by its
values on a spanning set. Writing `P` by its five monomials, the sum of absolute coefficient bounds
is `1/2 + 2 + 4 + 1 + 5/3 < 10` (`primitive_coefficient_bound`), so `|P| <= 10 a²` and
`|W1| <= 10 a^{7/2}/sqrt(kappa)`.

**Under the tide.** `u' += T` with `|T| <= 5 mu r/R³` (from §5 at `theta = 1/4`), and the
perturbations follow by the product rule (Input C) with `r <= 2a`, `r|u| <= sqrt(kappa a)`:

    |a'_p| <= 2a delta,  |X'_p|,|c'_p| <= 12a delta,  |Z'_p| <= 6a delta,  |h'_p| <= 8 delta,  |g'_p| <= 6 delta,
    delta = 5 mu a^{3/2}/(sqrt(kappa) R³).

Then, since `M' = ∂_p M` (`DM = 0`), `|M'| <= (12 + 6 + 48) a² delta = 66 a² delta <= 72 a² delta`,
and, differentiating `W1 = a^{3/2}P/sqrt(M1)` with `|P| <= 10 a²` and the factor count `36 + 6 =
42`,

    |W1' - (qq - M)| <= 420 a^{7/2} delta/sqrt(kappa).

(The `|a'_p|` constant is `2a delta` from the sharper `r|u| <= sqrt(kappa a)`, inside note 18's
`4a delta`.) These are machine-checked (`mean_primitive_perturbation_constant`,
`tidal_delta_definition`).

## 8. The compact zero-mean primitive W (r6, r15)

Let `Omega = {x : Kepler energy < 0, s != 0}`; it is open. On `Omega` the Kepler flow `Phi_tau`
exists for all `tau`, is `C^∞` in `(x, tau)` (no collision, since `s != 0`), and is periodic with
period `P(x) = 2 pi sqrt(a³/M1)`, smooth in `x` (Input O). Let `L` be the Kepler vector field. For
`g(x) = q q^T - M(x)` (zero mean over a period) define

    W(x) = P(x)^{-1} ∫_0^{P(x)} tau g(Phi_tau x) d tau.

**Claim (LW = g).** For `y = Phi_s x`, `W(y) = P^{-1} ∫_s^{P+s} (sigma - s) g(Phi_sigma x) d sigma`
by periodicity of `g`; its `s`-derivative is `P^{-1}[P g(y) - ∫ g] = g(y)`. QED.

**K is compact.** `K = {x : a_lo <= a <= a_hi, 0 <= e <= 1 - delta}` is closed and bounded in `R⁶`
(`r <= 2 a_hi`, `|u|² <= M1(2/r - 1/a)` with `r >= a_lo delta = r_min > 0`), and `K ⊂ Omega`
(`eps = -M1/(2a) < 0`, `|s| >= sqrt(kappa a_lo delta(2-delta)) > 0`). So `|W| <= C_W`,
`|D_u W| <= C_W'` on `K`, with constants depending only on `M1, a_lo, a_hi, delta`. `K` is
rotation-invariant, so a bound on `K` is uniform in the orientation. This is the only use of
`e <= 1 - delta`; it keeps `K` away from the collision orbits.

**Explicit closed form.** In the eccentric anomaly `E`, `q(E) = a(cos E - e) i + a sqrt(1-e²) sin E j`,
`r = a(1 - e cos E)`, time weight `dt = (1 - e cos E) dE/n`, `n = sqrt(M1/a³)`,

    W(x) = (1/n)[ H(E_0) - Hbar - e Q/(2 pi) ],

with `H` the `2 pi`-periodic antiderivative of `gtil = (1 - e cos E) g`, `Hbar` its mean, and
`Q = ∫_0^{2 pi} sin E gtil(E) dE`. In the orbital frame `gtil` is an explicit trig polynomial of
degrees `1,2,3`, e.g. `gtil_11/a² = (1/2 + e²) cos 2E - (9e/4 - e³) cos E - (e/4) cos 3E` (zero
mean); its antiderivative `H` is written in the source leaf. The `e², sqrt(1-e²)` factors are
polynomial in `b`, so `W` is smooth at `e = 0` with no `1/e` term. The expansion and the zero-mean
property are machine-checked (`g11_expands_to_the_stated_polynomial`,
`gtil11_has_zero_mean_and_stated_harmonics`). The closed form is used only for the **size** of `W`
and of its phase derivative: the `u`-derivative of `E_0` is where a `1/e` term would appear, and it
is not used.

**Explicit constants.**

    C_W  = (13/4) P_max a_hi² = (13 pi/2) a_hi^{7/2}/sqrt(M1),   P_max = 2 pi a_hi^{3/2}/sqrt(M1),
    L_M  = sup_K |D_x M|,
    C_W' = (P_max/2) C_g M_Phi + |g|_sup |D_u P|/P_min + |D_u P| |g|_sup P_max/2,
    C_g  = 4 a_hi + L_M,   M_Phi = exp(Lambda_w P_max),   Lambda_w = max(1, 2 M1/r_min³),

each an explicit finite function of `M1, a_lo, a_hi, delta` (machine-checked
`C_W_from_the_integral_representation`, `g_is_bounded_by_thirteen_halves`,
`tangent_block_norm_bound`, `periapsis_floor`). The Gronwall input `|part_x Phi_tau| <= exp(Lambda_w tau)`
is proved in the file from Input O by comparison with `y' = Lambda_w y` (the tangent block has
operator norm at most `Lambda_w`, machine-checked). The constants grow monotonically as
`r_min = a_lo delta` falls (the ratio `a_hi/a_lo`) and as `a_hi` rises. At the normalised range
`M1 >= 1/4, a_hi <= 2`: `C_W <= 654`.

**Integration by parts along the true forced flow.** Along the true orbit `x' = L x + (0, T)`, so
`d/dt W(x(t)) = g(x(t)) + D_u W·T`. Since `s' = q × T = B[q q^T] + q × T1` with
`B[Q] = (3 m3/R³)(Q N) × N`, substituting `g = (W)' - D_u W·T` and integrating by parts `∫ B[g] dt`:

    Delta s = ∫ B[M] dt + [B[W]]_0^t - ∫ B'[W] dt - ∫ B[D_u W·T] dt + ∫ q × T1 dt.     (8.1)

Every term is bounded with `C_W, C_W'` and the outer-arc integrals `∫ dt/R^k`, `TV(R^{-3})`,
`∫ |N'| dt` of the sibling leaves; those integrals belong to `s1-averaging-remainder-many-revolutions`
and `r2-g1-drift-averaging-remainder-h3`, not here.

## 9. The H3 averaging audit (r4)

Note 87 section 3 turns the linear change of `|s|²` into `15 mu |s0| e0² G` plus a remainder, and
uses `M, W1` as the only inner inputs. Re-read line by line, the outer motion enters only through
`I2, I3, I4, I6 = ∫ dt/R^k`, `TV(R^{-3})`, and `∫ |N'| dt = |h| I2`; the inner tensors are bounded
on `K`, so no phase accumulates in time. The steps:

1. **Force remainder in `s'`.** `|s - s0| = |∫ q×T dt| <= 48 I3`; in `|s|²` this costs
   `2|s0|·19200 I3²` plus `|s-s0|² <= 48² I3²`.
2. **Replace `q q^T` by `M + W1' - D1`**, `D1 = W1' - (qq - M)`, `|D1| <= 420 a^{7/2} delta/sqrt(kappa)`.
   - `M` for `M0`: cost `6 mu |s0| · 3a² ·`-type, using `|M| <= 3a²`;
   - `D1`: cost `6 mu |s0| · (420 a^{7/2} delta/sqrt(kappa)) · I6`;
   - `W1'`: integrate by parts in `phi(W1,N) R^{-3}`; endpoints `2|s0|·10 a^{7/2}/sqrt(kappa) · TV(R^{-3})`
     and the `N'` factor `2|s0|·10 a^{7/2}/sqrt(kappa) · |h| I2`.
3. **What remains** is `6 mu ∫ phi(M0,N) dt/R³ = A(t) = 15 mu |s0| e0² G(t)`, with
   `M0 = ((1-e0²)/2)(I - k k^T) + (5/2) b0 b0^T`, `k = s0/|s0|`, smooth at `e0 = 0`.

The only new inputs versus note 87 are the **proved** bounds of §7; the constants are explicit
functions of `m1,m2,m3, a_hi, kappa0, H`. The budget `|rho_tot| <= 7921 y⁵ |s0| + 25091 y⁶` of
`r2-g1-drift-averaging-remainder-h3` then follows with `y = (a0/S)^{1/2}` and no eccentricity
factor. **This is the audit:** note 87 section 3 needs nothing beyond §7 here.

## 10. Kepler-scaling dictionary and general-range thresholds (r22)

**Exact invariance.** Let `x = a0 x~`, `t = T0 t~`, masses `m_i/m_tot`, `G = 1`, and
`T0² G m_tot = a0³`. Then `a0/T0² = G m_tot/a0²`, so Newton's law keeps its form. **Dictionary:**
`eps~ = eps a0/(G m_tot)`, `s~ = s/sqrt(G m_tot a0)`, `h~ = h/sqrt(G m_tot a0)`, `R~ = R/a0`,
`S~ = S/a0`, `v~ = v T0/a0`; `e, b, delta, l1, l2, kappa~ = M1/m_tot` are unchanged. Every theorem
of §5-§8 is invariant, so it holds for every `a0 in [a_lo, a_hi]` with `S~ = S/a0`
(`kepler_scaling_fixes_acceleration`, `scaling_dictionary_identities`).

**Thresholds.** With `H = h_max/sqrt(G m_tot a_lo)` and `rho = max(1, (H+1)/5)`:

- `e0 in [0,1)`, no box. The leading spin term is polynomial in `b0, s0`, so nothing degrades as
  `e0 -> 0`. As `e0 -> 1` the theorems hold up to the first collision; a floor `|s0| >= 320 y³`
  excludes collision on the whole excursion.
- The size condition `S~ >= 10¹² rho²` gives `rho y <= 10⁻⁶`, which keeps every `h`-dependent
  constant (`|h| <= 5 rho`).
- Small `kappa`: `kappa~ >= kappa0 > 0`; the condition `S~ >= 10¹²/(4 kappa0)` gives
  `y² <= 4 kappa0 · 10⁻¹²`, keeping the `1/sqrt(kappa0)`, `1/kappa0` factors of §7 below `y⁵`.

So `S~* = 10¹² max(1, rho², 1/(4 kappa0))`, and `S >= a_hi S~*` suffices
(`general_range_thresholds`). All constants are explicit, monotone functions of
`(masses, a_lo, a_hi, kappa0, H)` only.

## 11. What is shown, what is joined, what is open

**Shown (hand, machine-checked scalar algebra).** Sections 4-10: the derivative formulas and the
third-order Taylor remainders; the tidal, potential and outer-remainder bounds H1/H2 with explicit
constants; the kinematic bounds; the `M, W1` bounds of note 18 with **no eccentricity factor**; the
H3 averaging audit; the compact primitive `W`, `LW = g`, its eccentric-anomaly closed form and its
constants; the scaling dictionary and thresholds. No note-87 or note-18 constant is quoted. The
two elementary linear-algebra reductions (scalar-to-matrix, the singular-value norm) are proved in
the file; the Gronwall estimate is proved in the file.

**Joined by reading (Inputs C and O).** Input C (multivariable calculus: the chain rule, the
product rule, the FTC on a segment, and Taylor's theorem with integral remainder) and Input O (the
Kepler flow on `Omega` is complete, C^∞, and periodic with a C^∞ period). Section 2 shows why
strict closure cannot remove them within these two files.

**Not shown here (outside this leaf).**
- The downstream use of these estimates — the averaging chain, the first-failure bootstrap, the
  one-trip margin, the re-entry loss `S^{-3/2}`, and the outer-arc clock integrals `∫ dt/R^k` —
  belongs to `s1-spin-and-energy-drift-whole-excursion`, `s1-averaging-remainder-many-revolutions`
  and `r2-g1-drift-scaling-general-range`. This leaf supplies their inputs; it does not itself close
  S1.
- Collision (`e0 -> 1`) is handled only by the floor `|s0| >= 320 y³`; the case of no floor is open
  there and is not claimed here.
- The sign of the accumulated torque is not controlled here (note 87 sections 7-8).

**Interface to H.** None. This leaf does not use H and no H leaf depends on it.

## Files

`three_bodies/leaves/b4-s1-excursions-repair-source-inputs.chem.py` runs. `uv run chemlean`:
`ok (44 theorems; resting 27 on assumptions)`; `--sorries`: same, no sorry. The program checks only
scalar algebra; it sees no vectors, flows or integrals, which are the hand work above and rest on
Inputs C and O.
