# b4-s1-excursions-repair-outer-clock-and-taylor: the tidal Taylor remainder and the outer clock

Node S1 of `LEAF_B.md` (group `s1-excursions`). Inventory residuals covered:
**s1-excursions-r8** (the tidal Taylor remainder) and **s1-excursions-r21** (the
Beta integral / outer clock). Kind: computation.

**Status: proved-conditional.** The hand proof is complete, but it rests on six named
read-only joins J1-J6 (section 7): Taylor with integral remainder, the vector-integral
norm inequality, the reverse triangle inequality, the Gegenbauer coefficient identity,
the fundamental theorem of calculus with monotone integrals, and the integration of the
radial equation. chemlean has no reals-as-complete, no integrals, no vectors and no
calculus, so these cannot be made into finite rational claims; a proof rule for any of
them belongs in chemlean as a pull request (`CLAUDE.md`), not here. So the leaf is
**not strictly closed**, and section 7 states the exact obstruction. Every scalar and
rational crux is mechanised in `b4-s1-excursions-repair-outer-clock-and-taylor.chem.py`
(`uv run chemlean`: `ok (23 theorems; resting 18 on assumptions)`; `--sorries`: the same,
with **no `sorry`**).

**One correction to the earlier write-up of this leaf.** Part (b) earlier wrote
`R'' = -Lambda/R^2` and quoted `W <= 3.2 S^(-1/2)`, `I_k <= 3.3 S^(-(2k-1)/2)` as free of
the mass. That is only correct in units where `G m_tot = 1` (the note-87 / `s1-spin`
normalisation), because the outer radial coefficient is `Lambda_g = m_tot Lambda`, not
`Lambda`. Part (b) below keeps `m_tot` explicit: in general masses the bound on the speed
drop carries `sqrt(m_tot)` and the bounds on `I_k` carry `1/sqrt(m_tot)`. The program now
checks the general-mass squared forms, so no unit is assumed. Nothing is weakened: at
`m_tot = 1` the numbers are the earlier ones.

## 0. What this leaf does

* **Part (a) (residual r8).**  The tidal Taylor remainder for `F(z) = z/|z|^3` on the
  segment `Y + s q`, from the norms `||D^2F|| <= 6/rho^4` and `||D^3F|| <= 24/rho^5`,
  with explicit constants at `theta = 1/2`: `C1 = 16 m3`, `C2 <= 48 m3`, `C2' <= 128 m3`,
  `C3 <= 12 m_tot`.  This is the named `sorry` `taylor_remainder_and_segment_steps` of
  [`s1-tidal-force-and-potential-bounds-general`](s1-tidal-force-and-potential-bounds-general.md),
  turned into a proved hand lemma with the scalar arithmetic checked.
* **Part (b) (residual r21).**  The outer clock for any excursion beyond `R = S` with
  `v0 >= 0` and any outer energy: the speed drop `W = v0 - v(t)`, the integrals
  `I2, I3, I4, I5 = int dt/R^k`, the total variation of `R^{-3}`, and the Beta bound.
  This is the named `sorry` `leg_time_integral` of
  [`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md) and Lemma I of
  [`s1-spin-and-energy-drift-whole-excursion`](s1-spin-and-energy-drift-whole-excursion.md),
  with its constants free of the apogee `B`, of `v0` and of the outer energy.  It removes
  the normalised-range condition `v0 <= 2/sqrt(S)` (sections 2 and 5 of the `s1-spin` leaf).
* The two parts are linked: part (a)'s `C3` bounds the outer remainder `U`, hence
  `|Lambda - 1|`, which is the single outer-motion input of part (b).
* The `I_k` and `TV(R^{-3})` are the outer inputs of the averaging remainder H3
  ([`r2-g1-drift-averaging-remainder-h3`](r2-g1-drift-averaging-remainder-h3.md)) and of
  DR ([`s1-escape-and-return-endpoint-hypotheses`](s1-escape-and-return-endpoint-hypotheses.md)).

## 1. Sources, with read status

| Source | Status |
| --- | --- |
| [`s1-tidal-force-and-potential-bounds-general`](s1-tidal-force-and-potential-bounds-general.md) | **read in full.** Its sections 3-4 are the statement of part (a); the constants agree. |
| [`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md) | **read in full.** Sec 4 step 3 is the Beta bound; sec 3 gives `R'' = -(mt/R^2) Lambda` and `Lambda >= 1/2`, hence `S_geo`. |
| [`s1-spin-and-energy-drift-whole-excursion`](s1-spin-and-energy-drift-whole-excursion.md) sec 2 (Lemma I) | **read in full.** Lemma I is the model for part (b), in units `G m_tot = 1`. |
| [`r2-g1-drift-averaging-remainder-h3`](r2-g1-drift-averaging-remainder-h3.md) sec 2 | **read.** Lemma I re-derived with the constant 2.9; the same three-case structure. |
| [`b4-s1-excursions-beta-bootstrap`](b4-s1-excursions-beta-bootstrap.md) | **read in full.** The Beta bound; this leaf reproves it in its own file. |
| [`b4-s1-excursions-tidal-source-audit`](b4-s1-excursions-tidal-source-audit.md) | **read in full.** The same part-(a) re-derivation; this leaf re-checks it and adds part (b). |
| `LEAF_B.md` (node S1), `leaves/README.md`, `leaves/ROUND2.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` sec 3 | **read.** Node, status words, and the residuals r8 ("tidal Taylor remainder") and r21 ("Beta integral"). |
| `CORE-c1-drift.md` | **read.** Confirms the one-excursion floors come from the tidal theorem plus DR, and that the per-trip margin is a different node. |
| `notes/87`, `notes/18`, `notes/41`, `notes/108`, `notes/89` | **not read here.** Nothing below rests on them; the note-87 box for `|Lambda - 1| <= 26/S` is re-derived in section 6 from part (a). |

No paper is used and none is quoted. No float run supports any claim. A float quadrature
of `sup x0^(3/2) int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx ~ 0.9425` (`2 sqrt2 / 3`) is evidence
only; it is not used and the bound proved is `9`.

## 2. Setting, notation, units

`G` is absorbed into the masses. Masses `m1, m2, m3 > 0`. The pair `(1,2)` is the inner
pair, body 3 the far body; the statement is for an arbitrary labelling, so it covers all
three far-body choices. Put

    M1 = m1 + m2,  m_tot = M1 + m3,  l1 = m2/M1,  l2 = m1/M1,  l1 + l2 = 1,
    delta = l2 - l1 = (m1 - m2)/M1,  |delta| < 1.

Positions: `q = x2 - x1`, `r = |q|`; the pair centre `ctr = (m1 x1 + m2 x2)/M1`;
`Y = x3 - ctr`, `R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x Y'`. Then `x3 - x1 = Y + l1 q`,
`x3 - x2 = Y - l2 q`. Let `F(z) = z/|z|^3 = -grad(1/|z|)`. The equations of motion are

    q'' = -M1 q/r^3 + T,   T = m3 [ F(Y - l2 q) - F(Y + l1 q) ],
    Y'' = -m_tot [ l2 F(Y + l1 q) + l1 F(Y - l2 q) ] = -m_tot N/R^2 + U,

with `U := Y'' + m_tot N/R^2`. Fix `0 < theta < 1` and let `q, Y` satisfy `r <= theta R`.
Write `T0 = m3 (3 N N^T - Id) q / R^3 = -m3 DF(Y) q`. Part (a) is stated and proved for all
masses. Part (b) is stated with `m_tot` explicit; nothing is normalised.

## 3. Part (a): the segment Taylor remainders

### 3.1 Norms of the derivatives (program: `second_derivative_norm_squared_bounded`, `third_derivative_norm_squared_bounded`, and the two identity theorems)

`DF(z) = (Id - 3 n n^T)/rho^3` has eigenvalues `1, 1, -2` over `rho^3`, so
`||DF(z)|| = 2/rho^3`. With `rho = 1`, `|h| = 1`, `c = z.h`, write `h = c z + w`,
`w ⟂ z`. Direct differentiation gives

    D^2F(z)[h,h] = (9c^2 - 3) z - 6 c w,   |D^2F[h,h]|^2 = 45c^4 - 18c^2 + 9,
    36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5c^2 + 3) >= 0 on |c| <= 1,

so `|D^2F(z)[h,h]| <= 6 |h|^2/rho^4` (equality iff `h || z`). By the Gegenbauer
generating function of `(1 + 2ct + t^2)^{-3/2} = p^{-3/2}`, `p = |z + th|^2`, with
`C2 = (15c^2 - 3)/2`, `C3 = (15c - 35c^3)/2`, the `t^3` coefficient of `F(z + th)` is
`C3 z + C2 h`, so `D^3F[h,h,h] = 6(C3 z + C2 h)` and

    |D^3F[h,h,h]/6|^2 = C3^2 + 2c C3 C2 + C2^2,
    16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1 - c^2)(35c^4 + 2c^2 + 11) >= 0,

so `|D^3F(z)[h,h,h]| <= 24 |h|^3/rho^5` (equality iff `h || z`). Both slacks are checked
as exact polynomial identities. Homogeneity of `F` (degree `-2`) gives the general `rho`
(the join J4). The two identities were re-verified with exact rational arithmetic at
several `c in [-1,1]` outside chemlean; that check is corroborating evidence, not a proof.

### 3.2 Taylor on the segment (program: `taylor_remainder_coefficients`)

On the segment `|Y + u q| >= R - r >= (1 - theta) R = sR` for `u in [0,1]` (join J3), so
`F` is smooth there. Put `g(u) = F(Y + u h)` with `|h| = r' <= r` (the points used are
`Y + s q`, `s in [-l2, l1]`, `|s| < 1`). Taylor's theorem with integral remainder, then
the norm of a vector integral (join J2), give

    F(Y + h) - F(Y) - DF(Y) h = int_0^1 (1 - u) D^2F(Y + uh)[h,h] du,
    F(Y + h) - F(Y) - DF(Y) h - (1/2) D^2F(Y)[h,h]
        = (1/2) int_0^1 (1 - u)^2 D^3F(Y + uh)[h,h,h] du,

and, taking norms, with `int_0^1 (1-u) du = 1/2`, `int_0^1 (1-u)^2/2 du = 1/6`
(`taylor_remainder_coefficients`) and `|D^kF|` evaluated at the point of smallest
`rho >= sR`:

    (A)  |F(Y+h) - F(Y) - DF(Y)h| <= (1/2)(6 r'^2/(sR)^4) = 3 r'^2/(sR)^4,
    (B)  |F(Y+h) - F(Y) - DF(Y)h - (1/2)D^2F(Y)[h,h]| <= (1/6)(24 r'^3/(sR)^5) = 4 r'^3/(sR)^5.

The coefficient bookkeeping `(1/2)*6 = 3`, `(1/6)*24 = 4` is checked. J1, J2, J3 of
section 7 are the joins here.

### 3.3 The tidal bounds (program: `mass_fraction_facts`, `octupole_second_order_coefficient`, `tidal_constants_theta_half`)

Only the segment geometry of section 3.2 is used.

1. `|T| <= 2 m3 r/(sR)^3`. Indeed `T = -m3 int_{-l2}^{l1} DF(Y + s q) q ds` over an
   interval of length `l1 + l2 = 1`, and `||DF|| = 2/rho^3 <= 2/(sR)^3`.
2. `|T - T0| <= 3 m3 (l1^2 + l2^2) r^2/(sR)^4`. Apply (A) with `h = -l2 q` and `h = l1 q`:
   the linear terms combine to `-DF(Y) q` because `-l2 - l1 = -1`, and
   `|E| <= 3(l1^2 + l2^2) r^2/(sR)^4`. Then `l1^2 + l2^2 <= 1` (`mass_fraction_facts`).
2'. `|T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= 4 m3 (l1^3 + l2^3) r^3/(sR)^5`. Apply (B) with
   the same two `h`: the second-order terms are `(1/2)(l2^2 - l1^2) D^2F(Y)[q,q]` and
   `(1/2)(l2^2 - l1^2) = delta/2` (`octupole_second_order_coefficient`, since `l1 + l2 = 1`),
   and the remainders give `4 (l1^3 + l2^3) r^3/(sR)^5 <= 4 r^3/(sR)^5`.
3. `|Y'' + m_tot N/R^2| <= 3 m_tot l1 l2 r^2/(sR)^4`. Since `l1 + l2 = 1`,
   `Y'' + m_tot N/R^2 = -m_tot [ l2 (F(Y + l1 q) - F(Y)) + l1 (F(Y - l2 q) - F(Y)) ]`;
   the linear terms cancel (`l2 l1 - l1 l2 = 0`), and (A) twice gives
   `|.| <= m_tot (l2*3l1^2 + l1*3l2^2) r^2/(sR)^4 = 3 m_tot l1 l2 r^2/(sR)^4`.
   `l1 l2 <= 1/4` (`mass_fraction_facts`).

Multiplying out `R^{-3}, R^{-4}, R^{-5}`, the constants are
`C1 = 2 m3/s^3`, `C2 = 3 m3(l1^2 + l2^2)/s^4 <= 3 m3/s^4`,
`C2' = 4 m3(l1^3 + l2^3)/s^5 <= 4 m3/s^5`, `C3 = 3 m_tot l1 l2/s^4 <= (3/4) m_tot/s^4`.

### 3.4 At theta = 1/2 (program: `tidal_constants_theta_half`)

`(1 - theta)^{-k} = 2^k`, so `C1 = 2*2^3 = 16 m3`, `C2 = 3*2^4 = 48 m3` (uses
`l1^2 + l2^2 <= 1`), `C2' = 4*2^5 = 128 m3` (uses `l1^3 + l2^3 <= 1`), and
`C3 <= (3/4)*2^4 = 12 m_tot`. The program checks `2*2^3 = 16`, `3*2^4 = 48`,
`4*2^5 = 128`, `(3/4)*2^4 = 12`. All constants are symmetric under `1 <-> 2`.
**This is the whole of part (a): the named Taylor `sorry` is removed.**

## 4. Part (b): the outer clock, with m_tot explicit

### 4.1 Hypotheses and the single outer input

Fix `h_max > 0`, `a_hi > 0`, and let `S_geo = max(14 a_hi, 16 h_max^2/m_tot)`. Let
`S >= S_geo`. Let `[t0, t1]` (`t1` finite or `+infinity`) be an excursion of the outer
body: `R(t) >= S` there, `R(t0) = S`, `v(t0) = v0 >= 0`; the inner pair is admitted
(`a in [a_lo, a_hi]`, hence `r <= 2 a_hi`, section 6), the spin obeys `|h| <= h_max`, and
the arc is one turn (with `v` changing sign once) or a genuine final leg `R(t) -> infinity`.
Section 3 gives `|U| <= C3 r^2/R^4` with `C3 = 12 m_tot` at `theta = 1/2`. From
`R'' = |h|^2/R^3 - m_tot/R^2 + N.U` (join J6, the radial identity) define

    Lambda_g := m_tot - |h|^2/R - R^2 (N.U),    so    R'' = -Lambda_g/R^2,

and, with `|h| <= h_max`, `r <= 2 a_hi`, `R >= S`, `C3 = 12 m_tot` (section 6),

    Lambda_g = m_tot (1 + lambda),   |lambda| <= h_max^2/(m_tot S) + 48 a_hi^2/S^2
             <= 1/16 + 48/196 < 1      (using S >= S_geo = max(14 a_hi, 16 h_max^2/m_tot);
                                        later <= 26/S in the note-87 box).
    Put `y = S^{-1/2}`, `rho = 1/R`, `I_k = int_{t0}^{t} dt/R^k`, `W = v0 - v(t)`.

`Lambda_g > 0` makes `v' = -Lambda_g/R^2 < 0`, so `v` strictly decreases from `v0 >= 0` and
changes sign at most once: there is at most one turn. This is join J6. (The earlier
write-up used `Lambda` in place of `Lambda_g` and dropped the factor `m_tot`; the
program now carries `m_tot` throughout.)

### 4.2 The exact identity and the speed drop (program: `escape_leg_speed_drop`, `turn_launch_speed`, `return_speed_drop`)

Since `v' = -Lambda_g/R^2` and `rho' = -v/R^2`, `v v' = -Lambda_g v/R^2 = Lambda_g rho'`, i.e.

    d(v^2/2) = Lambda_g d(1/R).                                         (J6b)

Write `Lambda_g = m_tot(1 + lambda)`, `|lambda| <= 26/S` in the note-87 box. Integrating
over `[0,t]` and bounding `int lambda d(1/R)` by `(26/S) TV_{[0,t]}(1/R)`,

    v(t)^2 - v0^2 = 2 m_tot (1/R(t) - 1/S) + err,   |err| <= (52 m_tot/S) TV_{[0,t]}(1/R).

On a monotone leg `1/R` moves by at most `1/S` (`TV <= 1/S`), so `|err| <= 52 m_tot y^4`;
over the whole excursion `TV(1/R) <= 2/S`, so `|err| <= 104 m_tot y^4`. This integrated
form needs **no** hypothesis on `v0` and none on the sign of the outer energy. Three cases
cover every `t` on the arc.

* **No turn** (`v >= 0` throughout, `R -> infinity` allowed, every `v0 >= 0`).  The
  outward leg is monotone, so `|err| <= 52 m_tot y^4`; at the end `1/R -> 0` gives
  `v_inf^2 >= v0^2 - 2 m_tot y^2 - 52 m_tot y^4`, so `W (v0 + v_inf) = v0^2 - v_inf^2
  <= 2 m_tot y^2 + 52 m_tot y^4`.  Hence `W v0 <= 2 m_tot y^2 + 52 m_tot y^4` and
  `W^2 <= W v0`, so `W^2 <= (3 y / 2)^2 m_tot`.  This holds **for every `v0 >= 0`**: a fast
  launch makes `W` small, a slow one has `W <= v0` small.
* **A turn, then return to `R = S`.**  The turn needs `v = 0` and lies on the outward
  (monotone) leg, so the identity with `|err| <= 52 m_tot y^4` gives
  `v0^2 <= 2 m_tot y^2 + 52 m_tot y^4`, hence `v0^2 <= (3 y / 2)^2 m_tot`.  At the return
  the whole excursion has `TV(1/R) <= 2/S`, so `v_r^2 <= v0^2 + 104 m_tot y^4`.  Since
  `2 a b <= a^2 + b^2` for `a, b >= 0`, `(v0 + v_r)^2 <= 2(v0^2 + v_r^2) <= 9 m_tot y^2 +
  208 m_tot y^4 <= (16/5)^2 m_tot y^2`.  So `W^2 <= (16/5)^2 m_tot y^2`.
* **A turn, read before the return.**  Then `v(t) >= -v_r(t)` with the same bounds, so the
  same `(16/5)^2 m_tot y^2` holds.

So in every case `W <= (16/5) sqrt(m_tot) y = 3.2 sqrt(m_tot) S^(-1/2)`, free of `B`, `v0`,
`v_inf` and the energy. At `m_tot = 1` this is `W <= 3.2 S^(-1/2)`.

### 4.3 The clock and the integrals (program: `clock_bound_from_speed_drop`, `power_clock_bounds`)

The total increase of `w := v0 - v` is `W`, and `w' = Lambda_g/R^2 > 0`, so `w` is the
clock: `dw = -dv = Lambda_g dt/R^2`, i.e. `dt/R^2 = dw/Lambda_g` (join J6b). Since
`Lambda_g = m_tot(1 + lambda) >= m_tot (1 - 26/S) > 0` pointwise, `1/Lambda_g <=
1/(m_tot (1 - 26/S))`, so

    I2 m_tot (1 - 26/S) <= W,   i.e.   I2 <= W/(m_tot (1 - 26/S)).

With `W^2 <= (16/5)^2 m_tot y^2` this gives `I2^2 m_tot <= (33/10)^2 y^2`, i.e.
`I2 <= (33/10) y/sqrt(m_tot)`. For `k >= 2`, `R >= S` gives `I_k <= S^{-(k-2)} I2`. With
`S = 1/y^2`:

    I3^2 m_tot <= (33/10)^2 y^6,  I4^2 m_tot <= (33/10)^2 y^10,  I5^2 m_tot <= (33/10)^2 y^14,

i.e. `I_k <= (33/10) y^{2k-1}/sqrt(m_tot)`. None depends on the apogee or the duration.
This is the point where note 87 needed `v0 <= 2/sqrt(S)`; it is not needed.

### 4.4 The variation of `R^{-3}` (program: `total_variation_bound`)

`R^{-3}` is monotone on each monotone leg of `R`. A full excursion out to `B = max R >= S`
and back gives `TV(R^{-3}) = 2 (S^{-3} - B^{-3}) <= 2 S^{-3}`; a monotone final leg gives
`<= S^{-3} <= 2 S^{-3}`. (Used as the `TV(R^{-3})` input of H3.) Along the way
`int |v| dt/R^4 = (1/3) int |d R^{-3}| <= (2/3) S^{-3}`. No mass factor enters.

## 5. The Beta bound

**Claim.**  For `0 < x0 <= 1`, `F(x0) := int_{x0}^1 x^{-5/2}(1-x)^{-1/2} dx <= 9 x0^{-3/2}`.

*Case A, `0 < x0 <= 1/2`.*  Split at `1/2`.  On `[x0, 1/2]`, `(1-x)^{-1/2} <= sqrt2`, so by
monotone integration and FTC (J5) `T1 <= sqrt2 (2/3)(x0^{-3/2} - 2^{3/2}) =
(2 sqrt2/3) x0^{-3/2} - 8/3`.  On `[1/2, 1]`, `x^{-5/2} <= 2^{5/2}`, so
`T2 <= 2^{5/2} * 2/sqrt2 = 8`.  Adding, `F <= (2 sqrt2/3) x0^{-3/2} + 16/3`.  With
`z = x0^{-3/2} >= 1`, `cc = 2 sqrt2/3 <= 1` (since `8 <= 9`) and `16/3 <= 8 <= 8 z`, this
is `F <= cc z + 16/3 <= z + 8 z = 9 z`.

*Case B, `1/2 < x0 <= 1`.*  `x^{-5/2} <= x0^{-5/2}` and `int_{x0}^1 (1-x)^{-1/2} dx =
2(1-x0)^{1/2}`, so `F <= x0^{-5/2} * 2(1-x0)^{1/2} <= (z/x0) * sqrt2 < 2 sqrt2 z = dd z
<= 9 z`, since `dd = 2 sqrt2 <= 3 <= 9`.

Both cases give the claim. The only irrational constant ever needing a check is `2 sqrt2`
and `2 sqrt2/3`, and each reduces to the single rational fact `8 <= 9`. The program checks
`sqrt2^2 = 2` exactly via `turn`, `2 sqrt2 <= 3`, `16/3 <= 8`, `z >= 1`, and the two case
closures (`sqrt2_is_exact`, `two_sqrt2_le_three`, `sixteen_over_three_le_eight`,
`beta_z_is_at_least_one`, `beta_case_hi_closure`, `beta_case_lo_closure`). Inserting the
bound into the leg integral of the bootstrap gives `int_leg R^{-3} dt <= 9 S^{-3/2}/sqrt(m_tot)`,
and two legs `18 S^{-3/2}/sqrt(m_tot)` (`two_legs_constant`), independent of `B`.

## 6. The linkage: part (a) feeds part (b)

`Lambda_g = m_tot - |h|^2/R - R^2(N.U)` and `R'' = -Lambda_g/R^2`. Part (a) gives
`|U| <= C3 r^2/R^4` with `C3 = 12 m_tot`, so `R^2 |N.U| = R^2|U| <= C3 r^2/R^2`; with
`r <= 2 a_hi`, `R >= S`,

    R^2 |N.U| <= 4 C3 a_hi^2 / S^2,
    |Lambda_g - m_tot| <= m_tot |h|^2/(m_tot R) + 4 C3 a_hi^2/S^2
                       <= (h_max^2 + 4 C3 a_hi^2/S)/S.

In the note-87 box (normalised `m_tot = 1`, `|h| <= 5`, `C3 <= 12`, `a_hi <= 2`,
`S >= 192`) this is `|Lambda_g - 1| = |lambda| <= 25/S + 192/S^2 <= 26/S`
(`outer_remainder_feeds_lambda` checks the `R^2|N.U| <= 4 C3 a_hi^2/S^2` step;
`lambda_note87_box` checks `25/S + 192/S^2 <= 26/S`). So the single outer input of part (b)
is derived from part (a), not quoted. (Join J7 of the earlier write-up is now a mechanised
theorem, so it is no longer a join.)

## 7. Joins no program checks, and the obstruction to strict closure

1. **J1 (Taylor with integral remainder).**  For a `C^3` map `g: [0,1] -> R^3`,
   `g(1) - g(0) - g'(0) - g''(0)/2 = (1/2) int_0^1 (1-u)^2 g'''(u) du` and the lower
   version. Standard real analysis; chemlean has no calculus. Used in section 3.2.
2. **J2 (vector-integral norm).**  `|int_0^1 w(u) du| <= int_0^1 |w(u)| du`. Standard
   (pair with the unit vector along the integral). Used in section 3.2.
3. **J3 (reverse triangle inequality).**  `|Y + u h| >= R - |h| >= (1 - theta) R` for
   `u in [0,1]`, `|h| <= theta R`. Standard. Used in sections 3.1-3.2.
4. **J4 (Gegenbauer coefficient identity and homogeneity).**  `p^{-3/2}` with
   `p = 1 + 2ct + t^2` has `t^2, t^3` coefficients `C2 = (15c^2-3)/2`, `C3 = (15c-35c^3)/2`,
   so `D^2F[h,h] = (9c^2-3) z - 6 c w` and `D^3F[h,h,h] = 6(C3 z + C2 h)`; and `F` has
   degree `-2`, giving the general `rho`. Used in section 3.1. (Only the resulting
   polynomial slacks are mechanised.)
5. **J5 (FTC and integral monotonicity).**  `d/dx(-(2/3) x^{-3/2}) = x^{-5/2}`,
   `d/dx(-2(1-x)^{1/2}) = (1-x)^{-1/2}`, and `0 <= f <= g` on `[a,b]` gives
   `int f <= int g`. Used in section 5.
6. **J6 (the radial identity, its integration, and the clock).**  `R'' = -Lambda_g/R^2`
   with `Lambda_g = m_tot - |h|^2/R - R^2(N.U)`; the one-line consequence
   `d(v^2/2) = Lambda_g d(1/R)`; the clock `dt/R^2 = dw/Lambda_g` from `dw = -dv =
   Lambda_g dt/R^2`; and `Lambda_g > 0` so `v` turns at most once. Used in sections 4.1-4.3.

**Obstruction to strict closure.**  J1-J5 are statements about continuous functions on a
segment: a C^3 map's Taylor remainder and the Riemann integral of powers. Chemlean's
terms are exact rationals, fractions and amplitudes, with `unknown/given/show` doing
polynomial algebra over them; it has no `R` as a complete ordered field, no limits, no
integration, no vectors or norms, and no differentiation. So none of J1-J5 can be written
as a finite rational claim in that language, and no amount of scalar bookkeeping replaces
them. J6 is an ODE-integration statement of the same kind. A proof rule covering any of
them would have to be added to chemlean with its part in `certificates.py`, its tests and
an ADR, through a separate chemlean pull request (the rule is that the checker must never
be made laxer to pass a proof here). Therefore this leaf cannot be strictly closed by
editing only its two owned files; what can be mechanised has been. The leaf is
**proved-conditional** on J1-J6, with no `sorry` and no open reduction.

## 8. Program and exact results

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-outer-clock-and-taylor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-outer-clock-and-taylor.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-repair-outer-clock-and-taylor.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-repair-outer-clock-and-taylor.chem.py
```

`uv run chemlean` prints `ok (23 theorems; resting 18 on assumptions)`; `--sorries` prints
the same and lists **no `sorry`**. The 18 "assumptions" are the `given(...)` hypotheses of
the individual scalar steps (e.g. `|c| <= 1`, `y <= 10^{-6}`, `m_tot > 0`), not unproved
mathematics. `ruff check` reports `All checks passed!` and `ruff format --check` reports
`1 file already formatted`.

Negative controls (perturbed copies of the program, run outside the worktree) confirm the
checks bite:

* D3 norm bound `<= 16` changed to `<= 15` fails: `... >= 0 does not hold in every case: it
  fails for c = -1` (`third_derivative_norm_squared_bounded`).
* `2 sqrt2 <= 3` changed to `2 sqrt2 <= 2` fails: `theorem 'two_sqrt2_le_three' is false`.
* the lambda box `<= 26/S` changed to `<= 25/S` fails: `(-192)/S^2 >= 0 ... fails for
  S = 1000`.
* the no-turn drop `(3 y/2)^2 m_tot` changed to `y^2 m_tot` fails to close.
* the clock `(33/10)^2 y^2` changed to `3^2 y^2` fails to close (the `m_tot`-carrying
  clock check is not vacuous).

## 9. What is shown, what is left

**Shown (hand, all steps; scalar and rational content mechanised).**

1. Part (a): `|T| <= 16 m3 r/R^3`, `|T - T0| <= 48 m3 r^2/R^4`,
   `|T - T0 - (m3 delta/2) D^2F[q,q]| <= 128 m3 r^3/R^5`,
   `|Y'' + m_tot N/R^2| <= 12 m_tot r^2/R^4`, for every mass triple, every far-body
   labelling, and every `r <= R/2`.
2. Part (b): `W <= 3.2 sqrt(m_tot) S^{-1/2}`, `I2 <= 3.3 S^{-1/2}/sqrt(m_tot)`,
   `I3 <= 3.3 S^{-3/2}/sqrt(m_tot)`, `I4 <= 3.3 S^{-5/2}/sqrt(m_tot)`,
   `I5 <= 3.3 S^{-7/2}/sqrt(m_tot)`, `TV(R^{-3}) <= 2 S^{-3}`, for any excursion under the
   outer box, with `v0 >= 0` and any outer energy, free of `B`, `v0` and the energy sign.
3. The Beta bound `int_{x0}^1 x^{-5/2}(1-x)^{-1/2} dx <= 9 x0^{-3/2}` for `0 < x0 <= 1`.
4. The linkage `C3 -> |Lambda_g - m_tot| <= h_max^2/S + 4 C3 a_hi^2/S^2`, i.e.
   `|Lambda_g - 1| <= 26/S` in the note-87 box.

**Left open (outside this leaf; none is part of the two residuals).**

* The six read-only joins J1-J6 (a proof rule for them would belong in chemlean, not here).
* The multi-trip common margin (M1): the per-trip loss is `O(S^{-3/2})` and does not shrink
  with the trip index; a common margin for all trips is a different node.
* The `J = 0` equality at periapse (P2/P3) and the final-leg TAIL.
* The consistency bootstrap (that the outer box and the pair-nearest fact persist over the
  excursion) - supplied by the sibling leaves, not re-derived here.

## 10. Interface to H and to the rest of S1

* **To H.**  None.  This leaf uses no H result and no H leaf depends on it.
* **To S1/S2.**  This leaf supplies part of S1: the tidal Taylor constants (used by any
  tidal estimate) and the outer clock `I2, I3, I4, I5, TV(R^{-3})` (used by H3-typed
  averaging remainders and by DR).  It does not close S1.
* **To H3 and DR.**  The constants above replace the Lemma I constants of
  [`r2-g1-drift-averaging-remainder-h3`](r2-g1-drift-averaging-remainder-h3.md) and the
  bootstrap constant of [`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md);
  nothing there changes except the numeric values (and the explicit `m_tot` factors).
* **Supersedes.**  This leaf reproves and re-checks the content of
  [`b4-s1-excursions-tidal-source-audit`](b4-s1-excursions-tidal-source-audit.md) (sections
  2-4) and [`b4-s1-excursions-beta-bootstrap`](b4-s1-excursions-beta-bootstrap.md) for
  residuals r8 and r21 in one place; those leaves remain valid and are not edited.
