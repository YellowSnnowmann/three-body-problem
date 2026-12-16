# m1-extract-h314: mechanical micro-ledger for h314-slow-drift-per-revolution under parent H3

Date: 2026-12-14. Read-only extraction. This file writes no proof program and edits no existing
file. It splits the exact remaining claim of child `h314-slow-drift-per-revolution` under parent
**H3** (the H3/H31 row of `H-README.md`, "Force a long safe crossing into the local neighborhood")
into elementary obligations with one proof step each, and names every piece that is not eligible
and why. It claims no strict closure, closes no node, and does not change the child's
`proved-conditional` verdict.

## Sources read

- [`h314-slow-drift-per-revolution.md`](h314-slow-drift-per-revolution.md) and
  [`h314-slow-drift-per-revolution.totum.py`](h314-slow-drift-per-revolution.totum.py), the whole
  child, both read.
- The directly linked dependency needed for the child's floor: [`h313-traverse-extraction.md`](h313-traverse-extraction.md),
  [`h313-traverse-extraction.totum.py`](h313-traverse-extraction.totum.py), and the existing
  [`m1-extract-h313-traverse-extraction.md`](m1-extract-h313-traverse-extraction.md), read for the
  exact J8 floor facts the child quotes.
- `H-README.md` H3/H31 table row for `h314` and the H3 correction note, read. `LEAF_B.md` H3 tree
  lines, read.
- The child names notes 52, 183, 184, 95 and leaf h21 as sources and says it read them. They are
  **not** opened here; nothing in the eligible rows rests on them. They enter only through the
  joins J1–J9, which are dropped below.
- No outside paper. No float run is used; nothing here is numerical.

The child's program has ten scalar `@theorem`s plus the assembly theorem, and seven `sorry` (J2,
J3, J4, J5, J6, J7, J9). The eligible rows below are the scalar skeleton those theorems check,
made smaller, plus the arithmetic the child performs in prose.

## The exact remaining claim

With `f = -rho B/p^2`, `p = rho sqrt(K)/|L|`, `t = (I-1)/p^2`, `t' = (I'-1)/p^2`, fixed masses,
`d > 0` with `6d < b0` and `12d < rho K`, and integer `N >= 1`, the theorem asserts that for small
`p` there are `p0 > 0`, `C` and an analytic symplectic `P` (independent of the orbit) with:

- (a) `H o P = Hi + rho B + Z + D`, `{Hi, Z} = 0`, `||D|| <= C p^(N+2)` on `T1`, and every
  derivative of order at most a fixed `m` of `D` on `T_(1/2)` at most `C_m p^(N+2)`;
- (b) `L o P = L` and `E = H o P` exactly;
- (c) `|t'(s') - t'(s)| <= C p^N (s'-s)` on every segment inside `Omega_d`;
- (d) `|I - I'| <= C p^6` and `|t - t'| <= C p^4`;
- (e) `|df/dtime| <= C p^7` in the original coordinates, with no normal form;
- (f) `f = t' - (E+1/2)/p^2 + kappa` with `|kappa| <= C p^2`,

where `Omega_d` is the set with pair 12 closest, all gaps at least one, `E + 1/2 = o(p^2)`,
`d <= f <= 6d`, safe-prefix floor (J8) and near-circular inner ellipse (J3).

Sections 2–8 of the child prove this from the joins J1–J9. Only the scalar and order content of
sections 2, 3, 4, 5, 7 and 8 is eligible here. Section 6 (exact `E` and `L`), the analytic
one-step estimate, the complex-tube Cauchy estimates, the displacement and the time integration are
dropped with the exact reason given below.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no cited source, no unproved read-only join, no external analysis, no
numerical evidence, and no use of `A06`, `A15` or wave-integral composition. A desired conclusion
is never written as a hypothesis: where the child's prose needs a join or an analytic estimate,
that estimate appears only as an explicit antecedent of a *different* arithmetic implication, and
the join itself is in DROPPED. The square steps are finite algebra on nonnegative quantities
(`y - x` times `y + x`); no row evaluates an irrational number.

## Notation

`p2 = p^2`, `p3 = p^3`, `p6 = p^6`, `p9 = p^9`; `q = p2`; `A2 = |A|^2`; `h2 = |h|^2`;
`V2 = |V|^2`; `R = |Y|`; `B` the outer energy; `f = -rho B/p2`; `I = 1 + p2 t`,
`I' = 1 + p2 t'`. Step data: `b = m(rho B)`, `d1 p6 >= ||U||`, `Ma = M_a`, `Ks = K_*`,
`delta` the width loss, `mu`, `mu1`, `S` the number of steps. `E04`/`E05` fix the exact algebraic
identity behind `1/2 - 1/(2 I^2)`. Rows are in dependency order.

## Case coverage of every case of the child's claim

| case | exact case | rows |
| --- | --- | --- |
| C01 | definitions `I = 1+p2 t`, `I' = 1+p2 t'`; `B < 0` from `f >= d > 0` | E01–E03 |
| C02 | `1 - A2 >= d/(rho K) > 0` (outer ellipse off the parabola) | E06–E16 |
| C03 | `R p2 <= rho K/d` (scaled apocentre) | E17–E21 |
| C04 | `V2 <= 8 K p2` and `p2 R >= 1/4` (scaled speed and pericentre) | E22–E27 |
| C05 | bracket collection `mu = Ks Ma (b+(2+3Ma)d)`, `mu <= mu1 p3` | E28–E33 |
| C06 | the width budget `1/2 + (S-1)delta = 1` | E34 |
| C07 | step 1: `D1 <= 2 mu d <= 2 mu1 d1 p9`, weight 6 to 9 | E35–E37 |
| C08 | further-step factor `2(S-1)mu <= 1/2` and flow condition `mu <= delta/2` | E38–E42 |
| C09 | induction `D_S <= D1 theta^(S-1)` and the product form `C_S p^(6+3S)` | E43, E44 |
| C10 | the count `S = ceil((n-6)/3)` and `S = max(1,ceil((N-4)/3))` | E45, E46 |
| C11 | (a) `D_S <= C p^(N+2)` and `||D|| <= C p^(N+2)` | E47–E48, E79 |
| C12 | pointwise drift `|dI'/dt| <= C p^(N+2)` and `|dt'/dt| <= C p^N` | E49, E50 |
| C13 | (c) on an arbitrary segment, one revolution `T <= 7`, window `M p^-3` | E52–E53, E80, E54 |
| C14 | (d) `|t - t'| <= C p^4` from `|I - I'| <= C p^6` | E51 |
| C15 | (e) the `p^7` binding rate with constants | E56–E61 |
| C16 | (f) the exact identity and the `kappa` bound | E04–E05, E62–E69 |
| C17 | band comparison `2d <= t' <= 5d` maps into `d < f < 6d` | E70 |
| C18 | buffer endpoint width and time from a change | E71–E74, E76 |
| C19 | weaker buffer from (e) and the exponent `3-N` | E75, E77, E78 |
| C20 | (a) derivative bounds, (b) exact `E,L`, the revolution time `<= 7` | dropped (D-CAUCHY, D-SYMPLECTIC, D-REVOLUTION) |
| C21 | joins J1–J9 and the existence of `P`, `p0` | dropped (D-JOIN, D-ESTIMATE, D-QUANT) |
| C22 | section 8 correction remarks, osculating `t`, uniformity in `d` | dropped (D-REMARK, D-SCOPE) |
| C23 | section 9 finer count and note 52 exponential bound | dropped (D-FINER) |
| C24 | any route through A06, A15, wave-integral composition, or numerical evidence | excluded (D-ROUTE, D-FLOAT) |

Every case of the theorem's claim, including its dropped parts, is assigned above. No case is
omitted.

## Eligible obligations (H314-E01 to H314-E80)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H314-E01 | `p2 = p^2`, `p2 > 0`, `t = (I - 1)/p2` | `I = 1 + p2*t` | multiply the definition by `p2 > 0` and add `1` |
| H314-E02 | `p2 > 0`, `t' = (I' - 1)/p2` | `I' = 1 + p2*t'` | multiply the definition by `p2 > 0` and add `1` |
| H314-E03 | `p2 > 0`, `rho > 0`, `f >= d`, `d > 0`, `rho*B = -f*p2` | `B < 0` | substitute `B = -f*p2/rho`; a negative over a positive |
| H314-E04 | `p2 > 0`, `I = 1 + p2*t`, `I > 0` | `1/2 - 1/(2*I**2) = p2*t*(2 + p2*t)/(2*I**2)` | `I**2 - 1 = (I-1)(I+1) = p2*t*(2+p2*t)`, over `2*I**2` |
| H314-E05 | `p2 > 0`, H314-E04 | `(1/2 - 1/(2*I**2))/p2 = t*(1 + p2*t/2)/I**2` | divide by `p2 > 0`; cancel `p2` |
| H314-E06 | `2*h2*B = K**2*(A2 - 1)` | `K**2*(1 - A2) = -2*h2*B` | multiply the identity by `-1` |
| H314-E07 | `rho > 0`, `rho*B = -f*p2` | `B = -f*p2/rho` | divide by `rho > 0` |
| H314-E08 | H314-E07, `h2 > 0` | `-2*h2*B = 2*f*p2*h2/rho` | multiply H314-E07 by `-2*h2` |
| H314-E09 | H314-E06, H314-E08 | `K**2*(1 - A2) = 2*f*p2*h2/rho` | substitute the equal right side of H314-E08 into H314-E06 |
| H314-E10 | `K > 0`, H314-E09 | `1 - A2 = 2*f*p2*h2/(rho*K**2)` | divide by `K**2 > 0` |
| H314-E11 | `2*h2*p2 >= K`, `f > 0` | `2*f*p2*h2 >= f*K` | multiply the floor by `f > 0` |
| H314-E12 | `f >= d`, `K > 0` | `f*K >= d*K` | multiply by `K > 0` |
| H314-E13 | H314-E11, H314-E12 | `2*f*p2*h2 >= d*K` | transitivity of `>=` |
| H314-E14 | `rho > 0`, `K > 0`, `d > 0` | `d*K/(rho*K**2) = d/(rho*K)` | cancel one factor `K` |
| H314-E15 | H314-E10, H314-E13, H314-E14, `rho > 0`, `K > 0` | `1 - A2 >= d/(rho*K)` | divide H314-E13 by `rho*K**2 > 0`, substitute H314-E10 and H314-E14 |
| H314-E16 | H314-E15, `d > 0`, `rho > 0`, `K > 0` | `1 - A2 > 0` | `d/(rho*K) > 0`, then transitivity |
| H314-E17 | `R > 0`, `rho > 0`, `rho*B = -f*p2` | `R*B = -f*p2*R/rho` | multiply H314-E07 by `R > 0` |
| H314-E18 | `R*B >= -K`, H314-E17 | `f*p2*R <= rho*K` | multiply H314-E17's inequality by `-1` and clear `rho > 0` |
| H314-E19 | `f >= d`, `d > 0`, `p2 > 0`, `R > 0`, H314-E18 | `d*p2*R <= rho*K` | `d <= f`, multiply by `p2*R > 0`, transitivity |
| H314-E20 | H314-E18, `f > 0` | `R*p2 <= rho*K/f` | divide by `f > 0` |
| H314-E21 | H314-E20, `f >= d`, `d > 0` | `R*p2 <= rho*K/d` | `rho*K/f <= rho*K/d`, transitivity |
| H314-E22 | `R > 0`, `B <= 0` | `R*B <= 0` | product of a positive and a nonpositive |
| H314-E23 | `V2*R = 2*(B*R + K)`, H314-E22 | `V2*R <= 2*K` | substitute `B*R <= 0` and add `K` |
| H314-E24 | `V2 >= 0`, `R > 0`, H314-E23 | `V2 <= 2*K/R` | divide `V2*R <= 2*K` by `R > 0` |
| H314-E25 | `4*p2*R >= 1`, `p2 > 0`, `R > 0` | `1/R <= 4*p2` | divide by `p2*R > 0` |
| H314-E26 | H314-E24, H314-E25, `K > 0` | `V2 <= 8*K*p2` | `2*K/R <= 2*K*4*p2 = 8*K*p2` |
| H314-E27 | `4*p2*R >= 1` | `p2*R >= 1/4` | divide by `4 > 0` |
| H314-E28 | `b`, `d`, `Ma` scalars | `b + 2*Ma*d + d + (1+Ma)*d = b + (2+3*Ma)*d` | collect `d`: `2*Ma + 1 + 1 + Ma = 3*Ma + 2` |
| H314-E29 | `mu = Ks*Ma*(b + (2+3*Ma)*d)`, `Ks > 0`, `Ma > 0`, `b >= 0`, `d >= 0` | `mu >= 0` | product of nonnegatives |
| H314-E30 | `Dn <= (Ks*Ma*r/delta)*(b + (2+3*Ma)*d)`, `mu = Ks*Ma*(b+(2+3*Ma)*d)`, `delta > 0` | `Dn <= (mu/delta)*r` | substitute `mu`, commutativity of the product |
| H314-E31 | `b <= b1*p3`, `d <= d1*p3`, `Ma >= 0`, `p3 >= 0` | `b + (2+3*Ma)*d <= (b1 + (2+3*Ma)*d1)*p3` | add the multiples; factor `p3` |
| H314-E32 | `mu = Ks*Ma*(b+(2+3*Ma)*d)`, `mu1 = Ks*Ma*(b1+(2+3*Ma)*d1)`, H314-E31, `Ks >= 0`, `Ma >= 0` | `mu <= mu1*p3` | multiply H314-E31 by `Ks*Ma >= 0`, substitute |
| H314-E33 | `d <= d1*p6`, `0 < p3 <= 1`, `d1 >= 0` | `d <= d1*p3` | `p6 = p3*p3 <= p3`; transitivity |
| H314-E34 | `S > 1`, `delta = 1/(2*(S-1))` | `1/2 + (S-1)*delta = 1`, `delta > 0` | `(S-1)*delta = 1/2`; add; a positive quotient |
| H314-E35 | `delta = 1/2`, `mu >= 0` | `mu/delta = 2*mu` | substitute `delta = 1/2`; divide by `1/2` |
| H314-E36 | `D1 <= (mu/delta)*r`, `r = d`, H314-E35 | `D1 <= 2*mu*d` | substitute `r = d` and `mu/delta = 2*mu` |
| H314-E37 | H314-E36, `mu <= mu1*p3`, `d <= d1*p6`, `mu1 >= 0`, `d1 >= 0`, `p3 > 0` | `D1 <= 2*mu1*d1*p9` | multiply the two bounds, `p3*p6 = p9`, transitivity |
| H314-E38 | `S > 1`, `delta = 1/(2*(S-1))`, `mu >= 0` | `mu/delta = 2*(S-1)*mu` | invert `delta`; multiply by `mu` |
| H314-E39 | H314-E38, `mu <= mu1*p3`, `S > 1` | `2*(S-1)*mu <= 2*(S-1)*mu1*p3` | multiply `mu <= mu1*p3` by `2*(S-1) > 0` |
| H314-E40 | `p3 <= 1/(4*(S-1)*mu1)`, `mu1 > 0`, `S > 1` | `2*(S-1)*mu1*p3 <= 1/2` | multiply by `2*(S-1)*mu1 > 0` |
| H314-E41 | H314-E39, H314-E40 | `2*(S-1)*mu <= 1/2` | transitivity of `<=` |
| H314-E42 | H314-E41, `S > 1`, `delta = 1/(2*(S-1))` | `mu <= delta/2` | divide H314-E41 by `2*(S-1) > 0`; substitute `delta` |
| H314-E43 | `D(k+1) <= theta*D(k)`, `theta = 2*(S-1)*mu`, H314-E41, `D1 <= 2*mu1*d1*p9`, `D(k) >= 0` | `D_S <= 2*mu1*d1*p9*theta**(S-1)` | finite induction over the `S-1` further steps |
| H314-E44 | H314-E43, `theta <= 2*(S-1)*mu1*p3` | `D_S <= C_S*p**(6+3*S)`, `C_S = 2*mu1*d1*(2*(S-1)*mu1)**(S-1)` | raise the bound to `S-1`; `9 + 3*(S-1) = 6 + 3*S` |
| H314-E45 | integer `n`, integer `S`, `S-1 < (n-6)/3 <= S` | `6 + 3*S >= n` | multiply by `3`; add `6` |
| H314-E46 | integer `N >= 1`, `S = max(1, ceil((N-4)/3))` | `6 + 3*S >= N + 2` | case split: `N <= 4` gives `S = 1` and `9 >= N+2`; `N > 4` gives `3*S >= N-4` |
| H314-E47 | H314-E44, `6+3*S >= N+2`, `0 < p <= 1` | `D_S <= C_S*p**(N+2)` | `p**(6+3S) = p**(N+2)*p**(6+3S-(N+2)) <= p**(N+2)` |
| H314-E48 | H314-E47 | `D_S <= C*p**(N+2)` with `C = C_S` | name the constant |
| H314-E49 | `|dI| <= c1` on the tube, `m(D) <= cD*p**(N+2)`, `m(D) = sup|X_D|` | `|dI(X_D)| <= c1*cD*p**(N+2)` | bound a pointwise product by the product of suprema |
| H314-E50 | `|dI'/dt| <= C1*p**(N+2)`, `t' = (I'-1)/p2`, `p2 > 0` | `|dt'/dt| <= C1*p**N` | `dt'/dt = (1/p2)*dI'/dt`; `p**(N+2)/p2 = p**N` |
| H314-E51 | `|I - I'| <= C1*p**6`, `t - t' = (I - I')/p2`, `p2 > 0` | `|t - t'| <= C1*p**4` | divide by `p2 > 0`; `p**6/p2 = p**4` |
| H314-E52 | `|dt'/dt| <= C*p**N`, `change <= |dt'/dt|*T`, `T <= 7` | `change <= 7*C*p**N` | substitute the rate bound; `T <= 7` |
| H314-E53 | `|dt'/dt| <= C*p**N`, `change <= |dt'/dt|*T` | `change <= C*p**N*T` | substitute the rate bound |
| H314-E54 | `|dt'/dt| <= C*p**N`, `change <= |dt'/dt|*T`, `T = M*p**(-3)` | `change <= C*M*p**(N-3)` | multiply and add exponents: `N + (-3) = N - 3` |
| H314-E55 | `|df/dt| <= C*p**7`, `changef <= |df/dt|*T`, `T = M*p**(-3)` | `changef <= C*M*p**4` | multiply and add exponents: `7 + (-3) = 4` |
| H314-E56 | `Rinv <= 4*q`, `Rinv >= 0`, `q > 0` | `Rinv**8 <= 65536*q**8` | raise to the eighth power; `4**8 = 65536` |
| H314-E57 | `G2 <= c**2*rm**4*Rinv**8`, H314-E56, `c >= 0`, `rm >= 0` | `G2 <= 65536*c**2*rm**4*q**8` | multiply H314-E56 by `c**2*rm**4 >= 0`; transitivity |
| H314-E58 | `rho**2*Bdot2 <= V2*G2`, `V2 <= 8*K*q`, H314-E57, `rho > 0`, `K >= 0`, `q >= 0` | `rho**2*Bdot2 <= 524288*K*c**2*rm**4*q**9` | multiply the two bounds; `8*65536 = 524288`; `q*q**8 = q**9` |
| H314-E59 | `fdot2*q**2 = rho**2*Bdot2`, H314-E58 | `fdot2*q**2 <= 524288*K*c**2*rm**4*q**9` | substitute the equal left side |
| H314-E60 | H314-E59, `q > 0` | `fdot2 <= 524288*K*c**2*rm**4*q**7` | divide by `q**2 > 0`; `q**9/q**2 = q**7` |
| H314-E61 | `fdot2 = |fdot|**2`, `fdot2 <= Cc**2*q**7`, `Cc > 0`, `q = p2` | `|fdot| <= Cc*p**7` | `(Cc*p**7 - |fdot|)(Cc*p**7 + |fdot|) = Cc**2*p**14 - fdot2 >= 0`; the sum is positive |
| H314-E62 | `E = -1/(2*I**2) + rho*B - Psi`, `f = -rho*B/p2`, `p2 > 0` | `f = -(E + 1/2)/p2 + (1/2 - 1/(2*I**2))/p2 - Psi/p2` | solve the energy identity for `rho*B` and substitute |
| H314-E63 | H314-E62, H314-E05 | `f = -(E + 1/2)/p2 + t*(1 + p2*t/2)/I**2 - Psi/p2` | substitute H314-E05 |
| H314-E64 | H314-E63, `t = t' + (t - t')` | `f = t' - (E + 1/2)/p2 + kappa`, `kappa = (t - t') + t*p2*t/(2*I**2) - Psi/p2` | split `t` and collect the remainder |
| H314-E65 | `|t - t'| <= C1*p**4`, `0 < p <= 1` | `|t - t'| <= C1*p**2` | `p**4 = p**2*p**2 <= p**2` |
| H314-E66 | `|t| <= Ct`, `I**2 >= 1/2`, `p2 > 0` | `|t*p2*t/(2*I**2)| <= Ct**2*p2` | `2*I**2 >= 1`; `|t|**2 <= Ct**2` |
| H314-E67 | `|Psi|/p2 <= C3*p**4`, `0 < p <= 1` | `|Psi|/p2 <= C3*p**2` | `p**4 <= p**2` |
| H314-E68 | H314-E64, H314-E65, H314-E66, H314-E67 | `|kappa| <= (C1 + Ct**2 + C3)*p**2` | triangle inequality; collect the common factor `p**2` |
| H314-E69 | H314-E68 | `|kappa| <= Ck*p**2` with `Ck = C1 + Ct**2 + C3` | name the constant |
| H314-E70 | `f = t' + k`, `|k| <= kap0`, `kap0 < d`, `2*d <= t' <= 5*d`, `d > 0` | `d < f < 6*d` | `f = t' + k >= 2d - kap0 > d`, `f <= 5d + kap0 < 6d` |
| H314-E71 | `t' = f + e0 - kappa`, `|e0| <= e0max`, `|kappa| <= kap`, `e0max + kap <= d/2`, `f0 = 6*d`, `f1 = d` | `t'(0) - t'(1) >= 4*d` | at `f0`: `t' >= 6d - (e0max+kap) >= 11d/2`; at `f1`: `t' <= d + (e0max+kap) <= 3d/2` |
| H314-E72 | `change >= w`, `w >= 3*d`, `d > 0` | `change >= 3*d` | transitivity of `>=` |
| H314-E73 | `change >= w`, `change <= rate*T`, `rate > 0` | `T >= w/rate` | divide `change <= rate*T` by `rate > 0` |
| H314-E74 | H314-E73, `rate = C*p**N`, `C > 0`, `p > 0` | `T >= (w/C)*p**(-N)` | substitute `rate`; divide by `C*p**N` |
| H314-E75 | H314-E73, `rate = C*p**7`, `C > 0`, `p > 0` | `T >= (w/C)*p**(-7)` | substitute `rate`; divide by `C*p**7` |
| H314-E76 | `T >= (d/C)*p**(-N)`, `tau0 > 0`, one outer period `= tau0*p**(-3)` | `T/(tau0*p**(-3)) >= (d/(C*tau0))*p**(3-N)` | divide; exponent `-N - (-3) = 3 - N` |
| H314-E77 | `T >= (d/C)*p**(-7)`, `tau0 > 0`, one outer period `= tau0*p**(-3)` | `T/(tau0*p**(-3)) >= (d/(C*tau0))*p**(-4)` | divide; exponent `-7 - (-3) = -4` |
| H314-E78 | integer `N > 3` | `3 - N < 0` | subtract `3`; an integer above `3` |
| H314-E79 | `||D|| = max(sup|D|, m(D))`, `sup|D| <= C*p**(N+2)`, `m(D) <= C*p**(N+2)` | `||D|| <= C*p**(N+2)` | a maximum of two numbers each `<=` the bound |
| H314-E80 | `change = |t'(s') - t'(s)|`, `T = s' - s`, H314-E53 | `|t'(s') - t'(s)| <= C*p**N*(s'-s)` | substitute the two definitions |

Rows E11–E16, E19–E26, E28–E33, E43–E48 and E56–E69 are the exact scalar consequences the child's
ten program theorems check (`outer_ellipse_stays_off_the_parabola`,
`scaled_outer_radius_and_speed_are_bounded`, `binding_rate_is_p_to_the_seventh`,
`weight_count_of_the_iteration`, `action_drift_exponent`, `geometric_decay_of_the_remainder`,
`step_condition_is_met_for_small_p`, `crossing_a_band_in_t_takes_a_long_time`,
`crossing_time_in_outer_periods_grows_like_p_to_the_3_minus_N`,
`band_in_f_and_band_in_t_differ_by_a_small_constant`), split into single steps. Rows E15, E26,
E48, E50, E61, E79 are the only places a constant is named; each names a bound already produced by
the preceding row, never a desired conclusion.

## DROPPED (ineligible), with the exact reason

- **D-JOIN — the joins J1 to J9.** J1 (the Hamiltonian `H = eps + rho B - Psi`, canonical pairs and
  the circle action), J2 (the one-step estimate of note 52 section 2), J3 (the band fits the tubes
  and the sizes `m(rho B) <= b1 p3`, `||U|| <= d1 p6`), J4 (the commutations `{I,Hi} = {I,rho B} =
  {I,Z} = 0` and the bound on `dI`), J5 (rotation invariance of the generators, `L o P = L`), J6
  (`dPsi/dY = O(r^2/R^4)`), J7 (the displacement `O(p^6)` from note 52 (2)), J8 (the safe-prefix
  floor quoted from h313), J9 (the bounded-time complex flow stays in a tube). Reason: unproved
  read-only joins and cited sources (notes 52, 95, 183, 184, leaf h313). Their conclusions appear
  only as explicit antecedents of arithmetic rows (`2*h2*p2 >= K`, `4*p2*R >= 1`, `2*h2*B =
  K**2*(A2-1)`, `V2*R = 2*(B*R+K)`, the `mu` estimate, `|dI|` and `m(D)` bounds, `|t| <= Ct`,
  `|Psi|/p2 <= C3*p**4`). No row derives them.
- **D-ESTIMATE — the analytic engine of sections 3 and 4.** The average and primitive of note 52
  section 2 with no width loss, the pullback bound `||P_v G - G|| <= (K_*/delta)||chi|| m(G)`, the
  exact remainder formula `(P-1)(F+Z) + (P-1)D - integral...`, and the choice of the analytic tube
  of width `2`. Reason: cited source (note 52) and external analysis (Cauchy estimates on nested
  complex tubes, an atlas of the direction sphere). E28–E33 keep only the arithmetic of `mu`;
  E43–E44 keep only the induction the estimate feeds.
- **D-INTEGRATE — every time integration (A06).** `|dt'/dt| <= C p^N` to `|Delta t'| <= C p^N T`
  by integrating the derivative, the window bound `M p^-3`, the revolution total, and the buffer
  time `w/(C p^N)`. Reason: definite integral / FTC2 (`A06`), an excluded rule. E52–E55, E73–E77
  keep only the conditional arithmetic `change <= rate*T`, which takes the comparison of a change
  with `rate times length` as an explicit antecedent; the integration itself is not claimed.
- **D-REVOLUTION — the revolution time `<= 7`.** The inner angle moves at `omega(I') + O(p^6)`,
  `omega = I'^{-3} = 1 + O(p^2)`, and `2*pi*(1+O(p^2)) <= 7`. Reason: `A15` (trigonometry, `pi`)
  and an asymptotic expansion. E52 consumes only the scalar antecedent `T <= 7`.
- **D-CAUCHY — the derivative bounds.** `C_m p^(N+2)` for `m` derivatives of `D` on
  `T_(1/2)`, and the derivatives of the return increment `Delta` on `T_(1/2)`. Reason: Cauchy's
  estimate on complex tubes, external analysis. E79 keeps only the function-and-field norm `||D||`.
- **D-SYMPLECTIC — section 6, exact `E` and `L`.** `P` is a composition of time-one flows of
  Hamiltonians, is symplectic, `{L_i, chi} = 0`, `L o P = L`, and `E = H o P` exactly. Reason: a
  flow/symmetry argument and an unproved read-only join (J5), not a self-contained scalar
  implication. Part (b) has no eligible row.
- **D-DISPLACEMENT — `|I - I'| <= C p^6`.** The normal form moves points by `2 M_a d = O(p^6)` and
  `dI` is bounded (J7, note 52 (2)). Reason: cited source and external analysis. E51 keeps only
  the arithmetic `t - t' = (I - I')/p2`; it does not produce the `p^6` displacement.
- **D-DERIVE — the pointwise bracket identities.** `dI'/dt = {I,D}` from `{I,Hi} = {I,rho B} =
  {I,Z} = 0`, `dB/dt = V.(dPsi/dY)/rho` from Hamilton's equations, and `fdot2*q**2 =
  rho**2*Bdot2`. Reason: Poisson-bracket and Hamiltonian-vector-field computations that need the
  setting (J1, J4), not scalar algebra. E49 and E62–E64 take the resulting identities as
  antecedents; E58 takes Cauchy–Schwarz as an antecedent.
- **D-CS — the vector Cauchy–Schwarz step.** `(V . dPsi/dY)**2 <= V2*G2`. Reason: a vector
  inequality external to the scalar fragment; it is the exact antecedent of E58 and is not
  derived there.
- **D-OUTERID — the outer Kepler identities.** `B = K**2*(|A|**2 - 1)/(2*|h|**2)`,
  `1/R = K*(1 + A.N)/|h|**2`, `B >= -K/R`. Reason: read-only joins quoted from note 95 section 2.
  E06 and E22 take them as explicit antecedents.
- **D-QUANT — the existential packaging.** The existence of `p0 > 0` and `C` from a finite list of
  smallness conditions, the analytic symplectic `P` on a neighbourhood of `Kd`, and the
  independence of the orbit. Reason: finite-choice packaging over constants that themselves come
  from the dropped estimates (D-ESTIMATE), plus the analytic construction; not a single scalar
  implication. E41 and E47 use the individual smallness conditions as antecedents.
- **D-TAYLOR — the `O(p^2)` expansion language.** "`(1/2 - 1/(2 I**2))/p2 = t(1 + O(p**2))`" and
  "`Psi/p2 = O(p**4)`" as asymptotic expansions. Reason: Taylor/asymptotic analysis. E04–E05
  replace the first by an exact identity, and E67 uses an explicit bound as antecedent.
- **D-REMARK — section 8's corrections and hand remarks.** The osculating `t` oscillates by order
  `p^4` within a revolution; the quadrupole longitude dependence `(1/2)(a**2+b**2) cos
  2(lambda - lambda0)`; `a**2+b**2 = 1 - (Rhat.khat)**2 != 0`. Reason: hand remark, symbolic
  trigonometry and geometry, explicitly "not needed anywhere". No row uses it.
- **D-SCOPE — uniformity in `d` and the diagonal limit.** `p0` and `C` depend on `d`, nothing is
  uniform as `d -> 0`, and the diagonal `d -> 0`. Reason: a scope statement, not an implication;
  E01–E80 hold for each fixed `d > 0`.
- **D-FINER — section 9.** The finer count `p^12 D` of note 183 and the exponential bound
  `C p^6 exp(-c/p^3)` of note 52. Reason: cited sources, and both are explicitly not used by this
  child. No row needs them.
- **D-SOURCE — notes 52, 95, 183, 184 and leaf h21.** Reason: cited mathematical sources; not
  read in this extraction, and nothing in the eligible rows rests on their unquoted content.
- **D-A06 — `A06` (FTC2 / definite integrals).** Excluded by the round rule; no eligible row uses
  an integral. See D-INTEGRATE.
- **D-A15 — `A15` (symbolic trigonometry, `pi`, angles).** Excluded by the round rule; no eligible
  row uses an angle. See D-REVOLUTION and D-REMARK.
- **D-WAVE — wave-integral composition or phase averaging.** Excluded by the round rule; no
  eligible row composes a wave or averages the fast phase. The circle-action average is inside
  D-JOIN.
- **D-FLOAT — numerical evidence.** The child uses no float run and says so. Numerical evidence
  would be ineligible in any case.

## What this does and does not do

This is a mechanical decomposition, not a proof of `h314` and not a proof of `H3`. It isolates 80
eligible algebra, order, substitution and quotient/remainder obligations. It covers the scalar
content of (a), (c), (d), (e) and (f), the compact-set algebra of section 2, the `mu` bracket and
the iteration exponent of sections 3 and 4, and the buffer exponent arithmetic of section 8. It
does **not** prove (b); it does not produce the normal form `P`, the one-step analytic estimate,
the derivative bounds, the displacement or any time integral; and the joins J1–J9 remain open.
The child's `proved-conditional` verdict stands, its seven `sorry` are exactly the dropped
analytic pieces, and no strict closure is asserted. No existing file was edited, and no totum
program was written for this extraction; `--sorries` on `general_theorem.totum.py` is unchanged.
