# m1-extract-b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes: mechanical micro-ledger

Workflow extract step for the child `b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes`
under parent `M1` in [`LEAF_B.md`](../../LEAF_B.md) (group `m1-margin`). Read-only: no existing
leaf, program or ledger is edited, and no proof program is written. This file only splits the
child's remaining claim into elementary obligations and names what is ineligible. Nothing here
closes `M1`, node `D`, or the child; `strict_closed = false`, and no row is a self-declared
strict closure.

Sources read for this extraction: the target leaf
[`b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md`](b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md)
and its program `b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.chem.py` (both in full);
the directly linked dependency [`m1o-reentry-same-pair-gap-floor.md`](m1o-reentry-same-pair-gap-floor.md)
sections 1 to 7 (setting, Theorem A, Lemma L, Lemma AV, Theorem B; read for the exact constants
and joins). Sources quoted inside those files (K1, K4, L4, local-05/06, positive-08, s1-far-gaps,
Chenciner-Montgomery, Simo, GMPS 2207.14351, Herman, KAM) were **not read** here; nothing below
rests on them.

## The exact remaining claim of the child

The leaf carries three residuals of `B-NONH-AUDIT.md` section 6 under group `m1-margin`:
**r20** (next-launch / re-entry), **r24** (per-trip energy loss), **r27** (pair changes). Its own
status is **reduced, not closed**: the excursion bootstrap is a hand join (J-A), the energy
exponent difference is located at a barrier, and the pair identity is reduced to two floors. The
exact claim to decompose is therefore the conjunction of:

> **(r24)** Over an admitted excursion of an inner pair, the slow elements drift by the explicit
> constants `DI = O(S^-3)` and `De = O(S^-3/2)`, uniformly in the turn radius and trip index; the
> crude boundary/integral split has constants `256 < 2048`, so it proves neither the exponent-3
> lower bound nor that the boundary term leads; and the per-trip bound is a constant in the trip
> index whose sum diverges.
>
> **(r20)** Given the compact-phase inner floor `r <= r_max` and the angular-momentum floor
> `h^2 >= 2 M0 R_c`, the launch pair `L` is strictly nearest at every compact-phase time and at the
> next launch; the compact-phase map is `C^k`; the slow part of the excursion map is polynomial in
> `S`; the fast phase's uniform polynomial bound is open.
>
> **(r27)** On the 195 levels (188 = 195 minus 7 fully gated), the nearest-pair changes obey a
> computable-but-`T`-linear dwell count, a fixed `O(1)` jump at a change, and a turn-margin floor
> from a diameter bound; a universal computable change bound is false; per-level finiteness `F` is
> open.

The mechanical part of that sentence is: the exact rational constants, the triangle-inequality and
`O(S^-3)` upper-bound algebra, the reverse-triangle carry chain, the Kepler pericentre-floor
inequality, the even-trajectory substitution, the three elementary reflection facts, the counting
bound, the jump order step, the level arithmetic, and the `1/R` monotonicity of the diameter floor.
Everything that derives a drift, a floor, an existence, a `C^k` map, or a finite switch count from a
flow, an integral, a cited theorem, or a read join is dropped with its reason.

## Eligibility rule used

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar, vector-component or finite-count hypotheses and whose single step is finite algebra, order,
substitution, or quotient/remainder that current chemlean can check. No row uses `A06` (FTC2),
`A15` (symbolic trigonometry), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. No desired conclusion is placed among a
row's hypotheses: the analytic inputs of the leaf appear only as *scalar bounds* (for example the
two crude bounds `abs(W2) <= B0`, `|int grad W2 . Y'| <= R0`, the far-gap inequality's vectors, the
pinch bound `(2/21)c_min/R_n`) and each row concludes only the elementary consequence. The
Kepler-floor rows use `sqrt` only through the explicit antecedent `e = sqrt(1-x)` and the exact
polynomial identity `(1-x/2)^2-(1-x) = x^2/4`.

## Notation

- `Q` = rationals; all arithmetic rows are exact rational identities (`Fraction`). A **numerical
  evidence** drop applies only to float or sampled runs, never to an exact rational evaluation.
- `a0 = kappa/(2abs(I0))`, `r+ = 4 a0`, `theta = 1/2` (condition (a)), `M0 = kappa + mu`,
  `alpha = m_j/kappa`, `beta = m_i/kappa`, `c = max(m_i,m_j)/kappa`.
- `DI = mu a0^2 S^-3 (2304 + 16384 H_B M0^{-1/2} S^{-1/2})`,
  `De = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^{-1/2} S^{-3/2}`.
- Status: **CHECKED-P** = a theorem of the child's program already checks the row in this exact
  form; **CHECKABLE** = no separate theorem, but the row follows by the stated one step from its
  antecedents with current chemlean constructs.

## Eligible obligations, dependency order

### A. Per-trip constants and the `O(S^-3)` upper bound (r24, Part A)

| id | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- |
| M1C-01 | `theta = 1/2`, `r+ = 4`, `a0 = 1` | per-end coefficient `8*r+^2 = 128`; two-ended boundary coefficient `2*128 = 256` | substitute `r+^2 = 16`; multiply and double | CHECKED-P (`the_energy_boundary_term_is_256`) |
| M1C-02 | `theta = 1/2`, `r+ = 4` | `12*r+^2*theta^-4*(2/3) = 2048` | substitute `r+^2=16`, `theta^-4=16`; `12*16*16*2/3 = 2048` | CHECKED-P (`the_energy_integral_term_is_2048`) |
| M1C-03 | none | `256 + 2048 = 2304` | add the two rationals | CHECKED-P (`the_energy_drift_constant_is_2304`) |
| M1C-04 | none | `256 < 2048` and `2048 = 8*256` | compare and multiply | CHECKED-P (`the_crude_bounds_do_not_make_the_boundary_lead`) |
| M1C-05 | `r+ = 4`, `theta = 1/2`, `kappa = 1`; `sqrt2` kept symbolic | the rational factor of `De`'s coefficient is `4*8*8*(16/3) = 4096/3` | `8*8=64`, `4*64=256`, `256*16/3=4096/3` | CHECKED-P (`the_eccentricity_drift_constant_is_4096_thirds`) |
| M1C-06 | none | `2*2304 = 4608`, `2*16384 = 32768`, `2*(4096/3) = 8192/3` | double each rational | CHECKED-P (`two_arbitrary_times_double_the_constants`) |
| M1C-07 | `M0 > 0` | `(128/9)/(M0/2) = 256/(9 M0)` | divide fractions: `(128/9)*(2/M0)` | CHECKED-P (`the_radial_time_integral_is_16_over_3_sqrt_M0`) |
| M1C-08 | none | `2/8 = 1/4` and `(1/4)^2/2 = 1/32` | reduce and square | CHECKED-P (`the_sharpness_coefficient_is_independent_of_the_turn_radius`) |
| M1C-09 | real `y` with `0 < y < 1` | `y^3 > y^4`; at `y = 1/2`, `y^3 = 1/8 > 1/16 = y^4` | `y^3 - y^4 = y^3(1-y) > 0` | CHECKED-P (`the_spin_exponent_three_halves_beats_every_square`) |
| M1C-10 | `Delta I = b - r`; `abs(b) <= B0`; `abs(r) <= R0`; `B0 = 256*mu*a0^2*S^-3`; `R0 = 2048*mu*a0^2*S^-3`; `mu,a0,S > 0` | `abs(Delta I) <= 2304*mu*a0^2*S^-3` | `abs(b-r) <= abs(b)+abs(r) <= B0+R0 = 2304*mu*a0^2*S^-3` | CHECKABLE |
| M1C-11 | `B0 > 0`, `R0 > 0`; `abs(b) <= B0`, `abs(r) <= R0`; `Delta I = b - r` | the two crude bounds alone do not entail `abs(Delta I) >= c*S^-3` for any `c>0`: `b = r = 0` meets both | exhibit the witness `b=r=0` inside both intervals, giving `Delta I = 0` | CHECKABLE |
| M1C-12 | `D0 > 0`, `S > 0`, `u0 > 0` | there is an integer `N >= 1` with `2*N*D0*S^-3 > u0` | Archimedean: `N > u0*S^3/(2 D0)`; take the ceiling | CHECKABLE |
| M1C-13 | `S = 30`, `u0 = 1`, `DI = S^-3` (`mu*a0^2 = 1`) | the least `N >= 1` with `2*N*S^-3 > u0` is `13501` | `2N > 30^3 = 27000`, so `N > 13500` | CHECKED-P (`a_constant_per_trip_bound_has_a_divergent_sum`) |

### B. Symmetric-excursion elementary core (r24 witness, Part B)

| id | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- |
| M1C-14 | `w in R^2 \ {0}`; `Sigma = diag(1,-1)`; `g(w) = w/abs(w)^3` | `g(Sigma w) = Sigma g(w)` | `abs(Sigma w) = abs(w)` and `Sigma(c w) = c Sigma w`; substitute | CHECKABLE |
| M1C-15 | accelerations `a_1,a_2,a_3` of section 1 built from `g`; `Sigma` flips the second coordinate; `g` commutes (M1C-14); each squared norm `abs(q)^2, abs(Y+alpha q)^2, abs(Y-beta q)^2` is `Sigma`-invariant | `a(Sigma x) = Sigma a(x)` componentwise | substitute `Sigma x` term by term: norms unchanged, each unit vector and hence each second component negated | CHECKED-P (`the_force_law_commutes_with_the_reflection`) |
| M1C-16 | a trajectory even about `t_a`: `x(t_a-h) = Sigma x(t_a+h)`; each of `I, abs(s), abs(A), R` is invariant under `(x,v) -> (Sigma x, -Sigma v)` | `I(t_a-h) = I(t_a+h)`, `abs(s)`, `abs(A)`, `R` equal at mirror times | substitute the evenness relation into each invariant scalar | CHECKABLE |
| M1C-17 | reversal `rho(x,v) = (Sigma x, -Sigma v)`; `q=(q1,0)`, `u=(0,u2)`, `Y=(R,0)`, `V=(0,Vy)` | `rho(q,u) = (q,u)` and `rho(Y,V) = (Y,V)` | componentwise: `Sigma(q1,0)=(q1,0)`, `-Sigma(0,u2)=(0,u2)`; same for `Y,V` | CHECKED-P (`the_apocentre_state_is_a_fixed_point_of_reversal`) |
| M1C-18 | `kappa=3`, `a0=4`, `e0=1/2`; `q1=a0(1+e0)`; `u2^2 = kappa(1-e0)/(a0(1+e0))`; `I0 = u2^2/2 - kappa/q1` | `q1 = 6`, `u2^2 = 1/4`, `I0 = -3/8 = -kappa/(2 a0)` | exact rational substitution | CHECKED-P (`the_apocentre_state_is_a_fixed_point_of_reversal`) |
| M1C-19 | `R,M0,a0 > 0`; centrifugal term `<= M0/(16 R^2)`; `N.Y'' <= -M0/R^2 + 32*M0*a0/R^3` | `R'' <= -(15/16)M0/R^2 + 32*M0*a0/R^3`, and this is `< 0` whenever `R > 512 a0/15` | add the two bounds; multiply `<0` by `R^3>0`: `32 a0 < (15/16) R` | CHECKED-P (`the_outer_radial_acceleration_is_negative_above_the_section`) |
| M1C-20 | `R=100`, `a0=1`, `M0=1` | `-M0/R^2 + 32*M0*a0/R^3 = -68/10^6 < 0` | exact fraction: `-1/10^4 + 32/10^6 = (-100+32)/10^6` | CHECKED-P (`the_outer_radial_acceleration_is_negative_above_the_section`) |
| M1C-21 | `0<e0<1`, `a0,kappa>0`, `abs(I0)=kappa/(2a0)`; `2*De <= (1-e0)/2`; `2*DI <= abs(I0)/2`; `abs(e-e0) <= De`; `abs(I) >= abs(I0)/2`; `r <= kappa(1+e)/(2abs(I))` | `e <= (1+e0)/2`, `abs(I) >= abs(I0)/2`, `r <= (3+e0)a0 < 4a0` | `e <= e0+De <= (1+e0)/2`; `r <= kappa(1+e)/(2abs(I)) <= kappa(3+e0)/(2abs(I0)) = (3+e0)a0 < 4a0` | CHECKED-P (`the_reversed_time_bootstrap_closes`) |
| M1C-22 | `A,q in R^2`; `e=abs(A)`; `r=abs(q)>0`; `kappa>0`; `sigma = kappa(r + A.q)` | `kappa r(1-e) <= sigma <= kappa r(1+e)` | Cauchy-Schwarz `-e r <= A.q <= e r`; add `r`; multiply `kappa>0` | CHECKED-P (`the_osculating_bracket_gives_the_gap_floor`) |
| M1C-23 | `e0 = 1/2`, `a0 = 2` | `a0(1-e0)/2 = 1/2 > 0` | substitute | CHECKED-P (`the_osculating_bracket_gives_the_gap_floor`) |

### C. Pair carry and Kepler pericentre floor (r20, Part C)

| id | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- |
| M1C-24 | `Y,q in R^2`; `r_ik=abs(Y+alpha q)`, `r_jk=abs(Y-beta q)`; `R=abs(Y)`, `r=abs(q)`; `0 <= alpha,beta <= c = max(alpha,beta)` | `r_ik >= R - c r` and `r_jk >= R - c r` | reverse triangle inequality `abs(Y+alpha q) >= abs(Y)-alphaabs(q) >= R-c r`; same with `beta` | CHECKABLE |
| M1C-25 | `m_i,m_j>0`; `kappa = m_i+m_j`; `c = max(m_i,m_j)/kappa` | `0 < c < 1` | `0 < max(m_i,m_j) < kappa`; divide by `kappa>0` | CHECKABLE |
| M1C-26 | `r_ik,r_jk >= R - c r`; `R >= R_c`; `r <= r_max`; `r_ij = r`; `R_c - c r_max > r_max` | `r_ik, r_jk > r_max >= r = r_ij`, so `L={i,j}` is strictly nearest | chain `r_ik >= R-c r >= R_c-c r_max > r_max >= r` | CHECKED-P (`the_pair_carry_triangle_inequality`) |
| M1C-27 | `m_i=1`, `m_j=3/5`, `kappa=8/5`, `r_max=4`, `R_c=7` | `c = 5/8`; `R_c - c r_max = 9/2 > 4` | `c=1/(8/5)=5/8`; `7-(5/8)*4 = 7-5/2 = 9/2` | CHECKED-P (`the_pair_carry_triangle_inequality`) |
| M1C-28 | `0 <= x <= 1`; `e = sqrt(1-x)` | `1 - e >= x/2` | `(1-x/2)^2-(1-x) = x^2/4 >= 0` and `1-x/2 >= 0`, so `1-x/2 >= sqrt(1-x)` | CHECKED-P (`the_kepler_pericenter_floor`) |
| M1C-29 | `M0>0`, `E3<0`; `h` real; `a=M0/(2*abs(E3))`; `x = 2*abs(E3)*h^2/M0^2 in [0,1]`; `e=sqrt(1-x)`; `R_min = a(1-e)` | `R_min >= h^2/(2 M0)` | `R_min >= a(x/2)` (M1C-28); substitute `a` and `x`: `(M0/(2*abs(E3)))*(2*abs(E3)*h^2/M0^2)/2 = h^2/(2M0)` | CHECKED-P (`the_kepler_pericenter_floor`) |
| M1C-30 | `R_min >= h^2/(2M0)`; `h^2 >= 2*M0*R_c`; `M0>0` | `R_min >= R_c` | `h^2/(2M0) >= (2 M0 R_c)/(2 M0) = R_c`; transitivity | CHECKED-P (`the_non_plunge_threshold`) |
| M1C-31 | `M0=1`, `R_c=7` | `2*M0*R_c = 14`; `h^2=14` meets the threshold (`14>=14`) and `h^2=13` does not (`13<14`) | exact arithmetic | CHECKED-P (`the_non_plunge_threshold`) |
| M1C-32 | `v_min = 1/100` | `1/v_min = 100 > 0` and `1 + 100 > 1` | invert the positive rational; add | CHECKED-P (`the_implicit_function_derivative_of_the_launch_map`) |

### D. Pair-change arithmetic (r27, Part D)

| id | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- |
| M1C-33 | switch times `t_n` with `t_n >= (n-1)tau`; `tau>0`; `T>0` | every `n` with `t_n <= T` satisfies `n <= 1 + T/tau`; hence `N_ch(T) <= 1 + T/tau` | `(n-1)tau <= t_n <= T`; divide by `tau>0`; count integers `n=1..floor(1+T/tau)` | CHECKED-P (`the_dwell_count_is_computable_but_grows_with_T`) |
| M1C-34 | `V=1`, `h=2`, `d=1/10`, `T=100`; `tau=(h-1)d/(2V)` | `1 + T/tau = 1 + 2VT/((h-1)d) = 2001` | `tau=1/20`, `T/tau=2000` | CHECKED-P (`the_dwell_count_is_computable_but_grows_with_T`) |
| M1C-35 | real `a,b`; `S,d>0`; `abs(a) < S/d`, `abs(b) < S/d` | `abs(a-b) < 2S/d` | `abs(a-b) <= abs(a)+abs(b) < 2S/d` | CHECKED-P (`a_change_jump_is_not_small`) |
| M1C-36 | `S=15`, `d=1/10` | `2S/d = 300 > 0` | exact arithmetic | CHECKED-P (`a_change_jump_is_not_small`) |
| M1C-37 | counts `7` fully gated, `5` one-gated, `183` ungated | `7+5+183 = 195` and `195-7 = 188` | exact arithmetic | CHECKED-P (`the_level_count_is_195`) |
| M1C-38 | `c_min>0`, `D>0`; for all `n`, `0 < R_n <= D` and `u_n >= (2/21)c_min/R_n` | for all `n`, `u_n >= (2/21)c_min/D > 0` | `1/R_n >= 1/D > 0`; multiply by `(2/21)c_min > 0` | CHECKED-P (`a_diameter_bound_gives_a_margin_floor`) |
| M1C-39 | `D=7`, `c_min=1` | `(2/21)/7 = 2/147 > 0` | exact arithmetic | CHECKED-P (`a_diameter_bound_gives_a_margin_floor`) |

## Coverage of every case of the child's claim

| Case of the child's claim | Eligible rows | What is dropped |
| --- | --- | --- |
| r24: bootstrap on `r<=r+`, `abs(I)>=abs(I0)/2`, `e<=(1+e0)/2` | M1C-21 (closing arithmetic) | the bootstrap derivation itself (D1, D2) |
| r24: explicit constants `DI`, `De` | M1C-01 to M1C-08 | the derivation from J-force/J-osc (D2) |
| r24: two-arbitrary-times doubling | M1C-06 | none |
| r24: `abs(Delta I) = O(S^-3)` upper bound | M1C-10, M1C-03 | the bound facts and the exact identity (D2, D3) |
| r24: crude barrier `256 < 2048`; no lower bound from crude bounds | M1C-04, M1C-11 | the averaged remainder / Lemma AV (D3) |
| r24: exponent `3/2` beats `2`; coefficient independent of turn radius | M1C-09, M1C-08 | the `abs(Delta s)` lower bound and `L>0` (D6, D7) |
| r24: non-summability and the `13501` first excess | M1C-12, M1C-13 | the constancy of the per-trip bound (D9) |
| r24 witness: symmetric excursion zero drift | M1C-14 to M1C-16 | existence / uniqueness of the even solution (D10, D12) |
| r24 witness: apocentre state and exact data | M1C-17, M1C-18 | the outer-arc existence construction (D12) |
| r24 witness: outer radial acceleration sign | M1C-19, M1C-20 | the Taylor bound (E) derivation (D13) |
| r24 witness: reversed bootstrap closing and gaps | M1C-21, M1C-22, M1C-23 | the J-NP / pericentre corrections (D14) |
| r20: carry lemma | M1C-24 to M1C-27 | the far-gap read attribution (not needed; derived) |
| r20: Kepler pericentre floor and non-plunge threshold | M1C-28 to M1C-31 | the true-arc correction J-NP (D15) |
| r20: compact-phase pair identity `S2` | M1C-30, M1C-31 (threshold only) | the `h` floor and `r_max` floor (D16) |
| r20: launch-map `C^k` formula | M1C-32 (scalar `1/v_min` only) | IFT, smooth flow, variational recursion (D17) |
| r20: slow part of `Phi_exc` polynomial | M1C-06, M1C-10 (bounds only) | the analytic transfer bounds (D19) |
| r20: fast-phase uniform polynomial bound | none | open named `sorry` (D18) |
| r27: dwell count computable but `T`-linear | M1C-33, M1C-34 | the hysteresis derivation of `t_n>=(n-1)tau` (D21) |
| r27: fixed jump at a change | M1C-35, M1C-36 | the `(-S/d,S/d)` energy-box derivation (D22) |
| r27: level count `195` / `188` | M1C-37 | none |
| r27: turn-margin floor from a diameter bound | M1C-38, M1C-39 | the J-pinch bound origin (D26) |
| r27: universal computable bound false | none | figure-eight cited source (D20) |
| r27: `F` on the 188 levels and B6 | none | open named `sorry`; retired via positive-08 (D23, D24) |
| assembly / status of the three residuals | M1C-10, M1C-26, M1C-30 (conditional cores only) | status claims and named `sorry`s (D33, D34) |

Every case of the child's three residuals appears above; the eligible rows are the mechanical part
of each case, and every other part is named in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

- **D1 -- the excursion bootstrap J-A as a proof.** The monotone-primitive argument `R'' <=
  -gamma/R^2`, the single peak `M`, `|R'| >= sqrt(2 gamma(1/R-1/M))`, and `L_T <=
  (16/(3 sqrt M0)) S^-3/2`. Hand calculus and real analysis; the constant row M1C-07 survives, the
  derivation does not.
- **D2 -- derivation of the drift bounds `DI, De`.** The `|A(t)-A0|` and `|I(t)-I0|` estimates from
  J-force, J-osc and the exact identity `I' = d/dt W2 - grad_Y W2 . Y'`. Hand calculus plus a
  read-only identity join; only the arithmetic (M1C-01 to M1C-08) and the conditional triangle
  bound (M1C-10) survive.
- **D3 -- energy-sharpness lower bound `abs(Delta I) >= c S^-3`.** Needs the averaged remainder (Lemma
  AV, J-AV) to drop below the boundary term; a named `sorry`, and it is FTC2/integral averaging
  (`A06`) plus external analysis. Ineligible.
- **D4 -- no uniform lower bound via the symmetric excursion attaining `Delta I = 0`.** Rests on the
  existence of an exact admitted even solution (D10, D12); the conditional evenness row M1C-16
  survives but the existence does not.
- **D5 -- sharpness coefficient `c_* = (9 sqrt2/20) mu a0^2 e0^2/sqrt(Gamma)` and `abs(Delta s) >=
  c_* S^-3/2`.** Uses m1o Theorem B step 4 (quoted) and the integral `L = int R^-3 dt`; cited source
  plus integral/external analysis. Ineligible.
- **D6 -- Lemma L, `L >= S^-3/2/(4 sqrt(2 Gamma))`.** The `[S,2S]` time integral and radial-energy
  argument; external analysis. Only the rational part M1C-08 survives.
- **D7 -- Proposition A5 that the spin exponent `3/2` is attained, and that `abs(Delta p) <= C S^-2` is
  false.** Cited m1o Theorem B, an integral bound, and a quoted family; ineligible.
- **D8 -- the divergence conclusion as applied to the actual per-trip bound.** That the true
  per-trip bound is constant in the trip index needs Theorem A (D1, D2). Only the conditional
  arithmetic M1C-12, M1C-13 survives.
- **D9 -- "the exponent-3 energy loss is sharp" as a statement.** Open; the barrier only shows the
  crude bounds insufficient (M1C-11). Ineligible as an obligation.
- **D10 -- parity passage to the flow (J-even).** That `x~(t) = (Sigma x(-t), -Sigma v(-t))` solves
  and `x~ = x` by uniqueness. ODE uniqueness and flow existence; external analysis. Only the
  pointwise reflection algebra (M1C-14, M1C-15) and the conditional evenness consequence (M1C-16)
  survive.
- **D11 -- universal force-law equivariance as a flow statement.** The row M1C-15 is the pointwise
  position-level identity; passing it to the flow (equivariance of `phi_t`) is external.
- **D12 -- existence of an admitted symmetric excursion (B2).** The outer arc falls, `R_a = 2S` is
  the unique peak, `[-T,T]` is the excursion, and `S >= S_1` admits it. Uses J-A (D1), ODE existence
  and the outer-arc construction; external analysis. Only M1C-17, M1C-18, M1C-19, M1C-21 survive.
- **D13 -- Taylor bound (E) and `N.Y'' <= -M0/R^2 + 32 M0 a0/R^3`.** Hand calculus from J-force;
  the combined sign step M1C-19 takes it as a scalar antecedent.
- **D14 -- true-arc pericentre correction J-NP `O(a0/R_c)`.** Hand join from m1o (E); the pure
  Kepler floor M1C-28 to M1C-31 is the eligible core, the correction is dropped.
- **D15 -- the true-arc non-plunge threshold `h^2 >= 2 M0 (R_c + O(a0))`.** Contains the dropped
  correction D14; ineligible.
- **D16 -- the compact-phase pair identity `S2` and its two floors.** A lower bound on the compact
  phase `h` (polar / subtree-H interface) and the inner floor `r <= r_max` are both open; named
  `sorry` `the_compact_phase_pair_identity`. Ineligible.
- **D17 -- the launch-map `C^k` theorem.** Smooth flow on the gap-bounded region, the
  implicit-function theorem at a transversal crossing, and the `k`-th variational recursion.
  Standard ODE joins, external analysis; only the arithmetic `1/v_min` (M1C-32) survives.
- **D18 -- the fast-phase uniform polynomial bound.** Named `sorry`
  `launch_map_uniform_polynomial_bound`; a Kepler-shear bound with `exp(Lam T)`, external analysis.
- **D19 -- the slow part of `Phi_exc` being polynomial.** Rests on J-A's transfer bounds (D1, D2)
  and exponent bookkeeping; ineligible as stated. Only the underlying constant rows survive.
- **D20 -- the refutation of a universal computable change bound.** The figure-eight of Chenciner
  and Montgomery (quoted from K4, not read), with its six changes per period. Cited source and
  numerical/quoted evidence; ineligible.
- **D21 -- the hysteresis dwell time `t_n >= (n-1)tau`, `tau=(h-1)d/(2V)`.** Read from K4 section 2;
  an unproved read-only join. Only the counting consequence M1C-33 survives, conditional on
  `t_n >= (n-1)tau`.
- **D22 -- each pair energy lies in `(-S/d, S/d)` and hence `abs(J_i) < 2S/d`.** The energy-box
  derivation is read from K4 section 5 and depends on NOHIT; only the order step M1C-35, conditional
  on `abs(a),abs(b) < S/d`, survives.
- **D23 -- per-level finiteness `F` on the 188 ungated levels.** Named `sorry`
  `finite_changes_on_ungated_levels`; open. Ineligible.
- **D24 -- the summable-loss obligation B6 and its retirement.** Open, and the retirement rests on
  the positive-08 global-turn theorem, a cited source. Ineligible.
- **D25 -- the positive-08 global-turn equivalence (margin iff bounded radius iff bounded
  diameter).** Cited source, read only through the target leaf; ineligible.
- **D26 -- the J-pinch bound `(2/21)c_min/R_n <= u_n <= (6/5)c_max/R_n`.** Read from positive-08;
  an unproved read-only join. Only the `1/R` monotonicity consequence M1C-38 survives, conditional
  on `u_n >= (2/21)c_min/R_n`.
- **D27 -- `A06` (FTC2).** Any derivation of an energy or spin drift by a definite integral, and the
  averaged-remainder identity. Explicitly ineligible by the round rule; no eligible row uses an
  integral.
- **D28 -- `A15` (symbolic trigonometry).** The Kepler second moments by exact quadrature, the
  secular spin-rate projection `(5/2) a^2 e^2 (N.P)(N.Q)`, and any angle parametrisation. Explicitly
  ineligible; no eligible row uses a trigonometric atom.
- **D29 -- wave-integral composition.** The averaged torque / corollary C of subtree H, the averaged
  remainder, and any H-subtree input. Explicitly ineligible; subtree H is not read and not used.
- **D30 -- numerical evidence.** The m1o DOP853 float run, its `Delta p * S^1.5` values, the quoted
  six-changes-per-period count, and any grid, seed or CSV computation. Decides nothing; the exact
  rational evaluations M1C-01 to M1C-39 are arithmetic, not numerical evidence.
- **D31 -- cited sources.** m1o, K1, K4, L4, local-05/06, positive-08, s1-far-gaps,
  Chenciner-Montgomery, Simo, GMPS 2207.14351, Herman, KAM, and the chemlean specs. Quoted or read,
  not derived here; nothing eligible rests on them.
- **D32 -- unproved read-only joins.** J-eq, J-osc, J-force, J-A, J-even, J-AV, J-NP, J-pinch, and
  the "C3 standard ODE joins" (smooth flow, IFT, variational recursion). Each is a hand join or a
  cited fact; only the elementary consequences with the join's output as an explicit scalar
  antecedent survive.
- **D33 -- residual status and assembly claims.** The section-2 table ("r24 proved, r20 reduced,
  r27 open"), the "retired, not solved" claims, and the leaf's blanket "proved" statuses. Status
  statements, not obligations; no row above is a closure claim.
- **D34 -- the four named `sorry`s as closure.** `the_compact_phase_pair_identity`,
  `energy_exponent_three_sharpness_needs_the_averaged_remainder`,
  `launch_map_uniform_polynomial_bound`, `finite_changes_on_ungated_levels`. Each is an open named
  step; ineligible.
- **D35 -- the "exponent 3 is sharp" and "exponent 3/2 is attained" conclusions.** Open or cited
  (D5, D9); the eligible rows give only the upper bound and the barrier.

## Boundary

This is a mechanical decomposition, not a proof of the child or of `M1`. It does not prove the
next-launch pair identity, the exponent-3 energy sharpness, the fast-phase launch-map bound, or
per-level finiteness. Every eligible row is one exact finite implication or rational identity; every
piece that needs a hand join, a cited source, an unproved read-only join, external analysis,
`A06`/`A15`/wave-integral composition, or numerical evidence is named in DROPPED with its reason.
No row assumes its own conclusion: the analytic inputs appear only as scalar bounds or identities,
and the Kepler-floor rows use `sqrt` only through the explicit `e = sqrt(1-x)` and the exact
polynomial `(1-x/2)^2-(1-x) = x^2/4`. No node closes; `strict_closed = false`.
