# m1-extract-r1-parabolic-asymptotics: mechanical micro-ledger for child r1-parabolic-asymptotics under parent R

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`r1-parabolic-asymptotics` of parent `R` (`LEAF_B.md` row `R`, line 109: "A launch reached by
the same orbit, at any trip index -- Force a return or already have a global radius bound. Note
180 controls one outward leg with extra height and eccentricity hypotheses. These hypotheses are
missing at later crossings."). It is read-only: no existing leaf, program or ledger is edited,
and no proof program is written. Nothing here closes `R` or `R1`, and no row is a self-declared
strict closure.

## Sources, and read status

- Read in full: [`r1-parabolic-asymptotics.md`](r1-parabolic-asymptotics.md) (312 lines) and
  [`r1-parabolic-asymptotics.chem.py`](r1-parabolic-asymptotics.chem.py) (180 lines).
- Read as the directly linked dependency ledger, to place the child under `R`:
  [`b4-x-integration-r-node.md`](b4-x-integration-r-node.md), sections 1-2 (node R made exact,
  the J-list), 6 (Claim (W)), and 8-9 (assembly and the three sorries). Its use of `r1` is
  **J5**: `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`. That use is a read
  join and is dropped here (D14).
- `LEAF_B.md` row `R` (line 109) was read.
- **Not read, not used:** notes 16, 41, 132; Chazy 1922; Alekseev; Marchal-Saari; any other
  paper. The leaf itself marks them "not read" or "quoted only"; nothing below rests on them.
- Checked by running, not by editing:
  `uv run chemlean three_bodies/leaves/r1-parabolic-asymptotics.chem.py` prints
  `ok (14 theorems; resting 13 on assumptions)`; `--sorries` lists none.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no `A06`, no `A15`, no wave-integral composition, no
cited source, no unproved read-only join, no external analysis, and no numerical evidence. A
desired conclusion is never written as a hypothesis. A scalar or geometric antecedent that
comes from a dropped analytic argument is allowed only when it is the exact antecedent of the
elementary implication (for example the spin floor in E33); supplying that antecedent is what
the dropped piece would do, and it is not asserted as proved.

## The exact remaining claim of the child

The leaf's corrected claim (section 0), with `G = 1`, masses `m1,m2,m3 > 0`, `E < 0`,
`K = m1+m2+m3`, `m = m1+m2 = kappa`, `n = m1 m2 / m`, `f = m m3 / K`,
`P = m1 m2 + m1 m3 + m2 m3`, `a = P/|E|`, `V0^2 = 2P/(d min(n,f))`, `h = Y x Y'`,
`s = q x u`, `A = u x s - kappa q / r`, and constants `H, C_W, c2 = H^2 + C_W`:

> **(a)** For `R >= S` the speed obeys `R' > 0` and `|R R'^2 - 2K| <= c2/R`, hence
> `R(t) = (9K/2)^(1/3) t^(2/3) + O(1)`.
> **(b)** The outer Kepler energy `eps = |Y'|^2/2 - K/R` is `O(R^-2)`; the inner energy obeys
> `|E_in - E| <= c3 R^-2`; `s` and `A` converge at rate `R^-3/2`; `s_inf != 0` with
> `s_inf^2 >= kappa d^3 / a^2`; the limit is an ellipse with `a_inf = m1 m2/(2|E|)` and
> `e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m) < 1`; `h` converges and `L = n s_inf + f h_inf`.
> **(c)** `|e(t) - e_inf| <= c4 R(t)^(-3/2)`, `|R R'^2 - 2K| <= c2/R`, `w = sqrt(R) R' -> sqrt(2K)`,
> `sqrt(R)|Y'_perp| = |h|/sqrt(R) <= H/sqrt(R)`, and `|Y'|^2/2 - K/R = O(R^-2)`.

Three corrections are part of the claim. (1) The outer tide is `O(R^-4)`, not `O(R^-3)`, and
the radial `O(R^-3)` term is the centrifugal one. (2) `omega` need not converge; only `A`
does, and `omega` converges when `e_inf > 0`. (3) The limit is never a collision orbit:
`s_inf != 0` and `e_inf < 1`. The leaf also marks as **not claimed**: sharpness of `R^-3/2`,
the inner phase, positive-speed escapes, and existence of such orbits.

### Case coverage

| Case of the child's claim | How covered | Rows / dropped |
| --- | --- | --- |
| Splitting into `q, Y, u, V`; kinetic and angular momentum split | exact algebra | E01, E02 |
| `T <= P/d`; speed bound `V0` | finite sums and order | E04 to E06 |
| `r < a` from `E < 0` and nearest pair | order | E05, E07, E08 |
| Spin bound `|s| <= a V0`; outer spin `|h| <= H` | order from identities | E03, E09, E10 |
| Outer tide `O(R^-4)` (correction 1) | dipole cancellation only | E11; the `O(R^-4)` remainder is **D1** |
| Inner tide `|U| <= 16 m3 a/R^3` | -- | **D2** |
| Interaction potential `|Phi| <= 8 m m3 a^2/R^3` | -- | **D3** |
| Exact energy split `E = E_in + f eps - Phi` | substitution | E11, E12 |
| Radial equation `R'' = -K/R^2 + h^2/R^3 + e.W` | rearrangement only | E18; derivation **D4** |
| `R'' <= -K/(2R^2)` and `R' > 0` on the tail | pointwise bound only | E19; monotonicity **D5** |
| First integral `v^2 = 2K/R + theta`, `|theta| <= c2/R^2` | sharpening only | E21; integral **D6** |
| `v^2` sandwich; reciprocal bounds on `1/v^2` | order, reciprocal | E22, E27 |
| Time law (a), including `O(t^{-2/3})` and real powers | constants and `g'^2` only | E23 to E26; integration, roots, `O(.)` **D6, D11** |
| Outer `eps = O(R^-2)` | exact identity and finite bound | E28, E29 |
| `|E_in - E| <= c3/R^2` | order from bounds | E30 |
| `a_inf = m1 m2/(2|E|)` | substitution | E31; limit input **D11** |
| `s, A` converge at rate `R^-3/2` | rate algebra only | E36; integrals and Cauchy **D7** |
| `s_inf != 0` and `s_inf^2 >= kappa d^3/a^2` | -- | **D8** |
| `e_inf^2` identity and `e_inf < 1` | substitution, order (floor as antecedent) | E32, E33 |
| Circular case `e = 0` iff `s^2 = kappa a_inf` | exact algebra | E34 |
| `h` converges, `L = n s_inf + f h_inf` | linear relation only | E35; limit **D7** |
| `|e - e_inf| <= c4 R^-3/2` (c) | rate algebra | E36 |
| `w^2 -> 2K` and `sqrt(R)|Y'_perp| <= H/sqrt(R)` (c) | squared form only | E37, E38 |
| `omega` converges when `e_inf > 0` (correction 2) | -- | **D9** (A15); `e_inf = 0` branch not claimed (D18) |
| Limit not a collision (correction 3) | scalar `e_inf < 1` only | E33; orbit reading **D13, D20** |
| Extension from the plane to space (J4) | -- | **D10** |
| Positive-speed escape | outside the claim | **D17** |
| Sharpness, inner phase, existence | not claimed | **D15, D16, D19** |

## Eligible obligations

Each row is one self-contained implication with one step. "Route" names the existing checked
theorem where the exact step is already in the program; `show` alone means the same construct
would check the row, but it was not written here (the task forbids writing a proof program).
All inequalities are over the reals; `abs(.)` is absolute value or Euclidean norm.

### 1. Splitting, floor and basic bounds

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R1-E01 | `m1,m2,m3>0`; `m=m1+m2`, `K=m+m3`, `n=m1m2/m`, `f=m m3/K`; `v3=-(m1v1+m2v2)/m3`, `V=v3-(m1v1+m2v2)/m` | `m1 v1^2+m2 v2^2+m3 v3^2 = n(v2-v1)^2+f V^2` | substitute `v3,V,n,f`, expand, collect squares | `the_kinetic_energy_splits_in_the_centre_frame` |
| R1-E02 | as E01 for two planar coordinates, plus `sum m_i x_i = 0`, `sum m_i v_i = 0`; `q=x2-x1`, `Y=x3-(m1x1+m2x2)/m` | `sum m_i (x_i w_i - y_i v_i) = n(q_x u_y-q_y u_x)+f(Y_x V_y-Y_y V_x)` | substitute the centre-frame constraints and `q,Y`, expand | `the_angular_momentum_splits_in_the_centre_frame` |
| R1-E03 | real `q1,q2,u1,u2`; `s=q1u2-q2u1`, `r^2=q1^2+q2^2` | `s^2+(q1u1+q2u2)^2 = r^2(u1^2+u2^2)` | expand both sides; the cross terms cancel | `the_spin_obeys_the_lagrange_identity` |
| R1-E04 | `d>0`; `U=m1m2/r12+m1m3/r13+m2m3/r23`; each `r_ij>=d`; `P=m1m2+m1m3+m2m3` | `U <= P/d` | replace each `1/r_ij` by `<=1/d` and sum | `show` |
| R1-E05 | `E=T-U`, `E<0`, `T>=0` | `U > abs(E)` | `U = T-E >= -E = abs(E)`, strictly since `E<0` | `show` |
| R1-E06 | `T=n abs(u)^2/2+f abs(V)^2/2`, `n,f>0`, `T<P/d`, `V0^2=2P/(d min(n,f))` | `abs(u)^2<=V0^2` and `abs(V)^2<=V0^2` | divide by `n` or `f`; use `min(n,f)` | `show` with case split on `n<=f` |
| R1-E07 | `U=m1m2/r12+m1m3/r13+m2m3/r23`; pair `{1,2}` nearest with `r=r12`, so `r<=r_ij` for every pair; `P` as above | `U <= P/r` | replace each `1/r_ij` by `<=1/r` and sum | `show` |
| R1-E08 | `abs(E)>0`, `r>0`, `P>0`; `U>abs(E)`, `U<=P/r`; `a=P/abs(E)` | `r < a` | from `P/r >= U > abs(E)`, multiply by `r/abs(E)>0` | `show` |
| R1-E09 | `s^2+(q.u)^2=r^2 abs(u)^2`; `0<=r<=a`, `abs(u)^2<=V0^2` | `s^2 <= a^2 V0^2` | `s^2 = r^2 abs(u)^2-(q.u)^2 <= r^2 abs(u)^2 <= a^2 V0^2` | `show` |
| R1-E10 | `L=n s+f h` in the plane; `abs(s)<=a V0`; `f>0` | `abs(h) <= (abs(L)+n a V0)/f` | `h=(L-ns)/f`; triangle inequality, then `abs(s)<=aV0` | `show` |

### 2. Tidal algebra and the exact energy split

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R1-E11 | `m1,m2,m3>0`; `m=m1+m2`, `K=m+m3`, `f=m m3/K` | `m1(m2/m)-m2(m1/m)=0` and `f K=m m3` | cancel the first; substitute `f,m,K` in the second | `the_dipole_terms_of_the_tidal_expansion_cancel` |
| R1-E12 | `E=T-U`; `T=n abs(u)^2/2+f abs(V)^2/2`; `U=m1m2/r+m3(m1/rho13+m2/rho23)`; `eps=abs(V)^2/2-K/R`; `Phi=m3(m1/rho13+m2/rho23)-m3 m/R`; `E_in=n abs(u)^2/2-m1m2/r`; `fK=m m3` | `E = E_in + f eps - Phi` | substitute `T,U`, regroup, replace `fK` by `m m3` | `show` |
| R1-E13 | `r>0`, `r^2=q1^2+q2^2`; `s=q1u2-q2u1`; `A=(u2 s-k q1/r, -u1 s-k q2/r)` | `A.q = s^2-k r` | substitute `A`, clear `r`, use `r^2=q1^2+q2^2` | `the_laplace_vector_dotted_with_q_is_spin_squared_minus_kappa_r` |
| R1-E14 | `r>0`, `r^2=q1^2+q2^2`; `s=q1u2-q2u1`; `A` as E13 | `abs(A)^2 = k^2+2 s^2((u1^2+u2^2)/2-k/r)` | substitute `A`, expand, use `r^2=q1^2+q2^2` | `the_laplace_vector_has_length_given_by_the_inner_energy` |
| R1-E15 | `r>0`, `r^2=q1^2+q2^2`; `s,qu` as above | `(-k q2/r^3) s - k(u1/r-q1 qu/r^3) = 0` | clear `r^3`, expand, use `s=q1u2-q2u1` | `the_kepler_force_does_not_change_the_laplace_vector_first_component` |
| R1-E16 | as E15 | `(k q1/r^3) s - k(u2/r-q2 qu/r^3) = 0` | clear `r^3`, expand | `the_kepler_force_does_not_change_the_laplace_vector_second_component` |

### 3. Radial algebra and the constant bounds

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R1-E17 | `r>0`, `r^2=q1^2+q2^2`; `s=q1u2-q2u1`, `qu=q1u1+q2u2`, `rdot=qu/r` | `((u1^2+u2^2)-rdot^2)/r = s^2/r^3` | substitute `rdot`, clear `r^3`, use E03 | `the_radial_acceleration_has_the_centrifugal_and_kepler_terms` |
| R1-E18 | `R>0`; `R''-R abs(e')^2 = e.Y''`; `abs(e')^2=h^2/R^4`; `e.Y''=-K/R+e.W` | `R'' = -K/R^2+h^2/R^3+e.W` | substitute the two identities and move `h^2/R^3` | `show` |
| R1-E19 | `K>0`, `H2>=0`, `C_W>=0`, `R>=1`, `R K>=2(H2+C_W)` | `H2/R^3+C_W/R^4 <= K/(2R^2)` | multiply by `2R^4/K>0`; both terms reduce to `R K>=2(H2+C_W)` | `the_radial_error_terms_are_below_half_the_kepler_term` |
| R1-E20 | `K>0`, `c>0`, `R>0`, `R K>=2c` | `c/R <= K/2` | multiply by `K/R>0`, then divide by `2` | `the_ratio_c_over_r_is_at_most_half_k` |
| R1-E21 | `H2>=0`, `C_W>=0`, `R>=1`; `abs(theta)<=H2/R^2+2C_W/(3R^3)`; `c2=H2+C_W` | `abs(theta) <= c2/R^2` | `2/(3R^3)<=1/R^2` for `R>=1`; add | `show` |
| R1-E22 | `K>0`, `R>0`, `c2/R<=K/2`; `v^2=2K/R+theta`, `abs(theta)<=c2/R^2` | `3K/(2R) <= v^2 <= 5K/(2R)` | `-c2/R^2 >= -K/(2R)` and `c2/R^2 <= K/(2R)`; add `2K/R` | `show` |
| R1-E23 | `K>0`; `w>0`, `w^2=2K`; `A0=(3/2)w` | `A0^2=9K/2` | square `A0`; replace `w^2` by `2K` | `the_time_law_constant_is_nine_halves_k` |
| R1-E24 | `K>0`, `x>0`, `w>0`, `w^2=2K`, `x<=K/2`; `A0=(3/2)w` | `(3/2)x/w <= A0/4` | `(3/2)x/w <= (3/2)(K/2)/w = 3K/(4w) = 3w/8 = A0/4` | `the_speed_factor_loses_exactly_a_quarter_of_the_constant` |
| R1-E25 | `R>0`, `v^2=2K/R+theta`; `g=R^(3/2)`, `g'=(3/2)sqrt(R)v` | `g'^2 = (9/4)(2K+R theta)` | square `g'`; `R v^2 = 2K+R theta` | `show` |
| R1-E26 | `A0>0`, `abs(g'-A0)<=A0/4` | `g' >= 3A0/4` | `g' >= A0-abs(g'-A0) >= A0-A0/4` | `show` |
| R1-E27 | `K>0`, `R>0`, `v^2>0`; `3K/(2R)<=v^2<=5K/(2R)` | `2R/(5K) <= 1/v^2 <= 2R/(3K)` | take reciprocals of the three positive quantities and reverse | `show` |

### 4. Outer and inner energy bounds and the eccentricity

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R1-E28 | `R>0`; `eps=(v^2+h^2/R^2)/2-K/R`; `v^2=2K/R+theta` | `eps = theta/2+h^2/(2R^2)` | substitute `v^2` and cancel `K/R` | `show` |
| R1-E29 | `R>0`; `abs(theta)<=c2/R^2`, `h^2<=H^2`; `eps=theta/2+h^2/(2R^2)` | `abs(eps) <= (c2+H^2)/(2R^2)` | triangle inequality, then the two bounds | `show` |
| R1-E30 | `f>0`, `R>=1`; `abs(eps)<=(c2+H2)/(2R^2)`, `abs(Phi)<=8mm3a^2/R^3`; `c3=f(c2+H2)/2+8mm3a^2`; `abs(E_in-E)=abs(f eps-Phi)` | `abs(E_in-E) <= c3/R^2` | `abs(f eps-Phi)<=f abs(eps)+abs(Phi)`, then `1/R^3<=1/R^2` | `show` |
| R1-E31 | `m1>0`, `m2>0`, `abs(E)>0`; `E_in=-m1m2/(2a_inf)`, `E_in=-abs(E)` | `a_inf = m1m2/(2abs(E))` | equate and solve for `a_inf` | `show` |
| R1-E32 | `e_inf=abs(A_inf)/kappa`, `kappa=m1+m2=m`; `abs(A_inf)^2=kappa^2+2(E/n)s_inf^2`; `E=-abs(E)`; `m1m2=n kappa` | `e_inf^2 = 1-2abs(E)s_inf^2/(m1m2m)` | divide the length identity by `kappa^2`; substitute `E` and `m1m2=n kappa` | `show` |
| R1-E33 | `a>0`, `d>0`, `kappa>0`, `abs(E)>0`, `m1m2m>0`; `s_inf^2>=kappa d^3/a^2`; `e_inf^2=1-2abs(E)s_inf^2/(m1m2m)` | `e_inf^2 <= 1-2abs(E)kappa d^3/(a^2 m1m2m) < 1` | multiply the floor by `-2abs(E)/(m1m2m)<0` (order reverses); the floor is `>0` | `show` |
| R1-E34 | `m1,m2,ae>0`; `m=m1+m2`, `n=m1m2/m`, `kappa=m`; `s2=m1m2m/(2ae)`; `e2=1-2ae s2/(m1m2m)` | `e2=0`, `s2=kappa(m1m2/(2ae))`, `n kappa^2=m1m2m` | substitute `s2`; expand `m kappa` and `n kappa^2` | `the_circular_inner_orbit_has_spin_squared_kappa_a` |

### 5. Convergence algebra and part (c) rates

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R1-E35 | `f>0`; `L=n s+f h`, `h_inf=(L-n s_inf)/f` | `abs(h-h_inf) = (n/f)abs(s-s_inf)` | subtract the two formulas; factor `-n/f` | `show` |
| R1-E36 | `kappa>0`; `e=abs(A)/kappa`, `e_inf=abs(A_inf)/kappa`; `abs(abs(A)-abs(A_inf))<=abs(A-A_inf)<=C R^(-3/2)` | `abs(e-e_inf) <= (C/kappa)R^(-3/2)` | divide the reverse-triangle bound by `kappa>0` | `show` |
| R1-E37 | `w^2=R v^2`; `abs(R v^2-2K)<=c2/R` | `abs(w^2-2K) <= c2/R` | substitute `w^2` | `show` |
| R1-E38 | `R>0`; `abs(V_perp)=abs(h)/R`; `h^2<=H^2` | `R abs(V_perp)^2 <= H^2/R` | square the first identity; replace `h^2` | `show` |

## Why these rows are eligible

Every row is one of: a polynomial or rational identity in finitely many scalar unknowns
(E01 to E03, E11 to E18, E23, E25, E28, E31, E32, E34, E37); a finite-sum comparison with
explicit floor or nearest-pair hypotheses (E04, E07); an order, division or sign step with
explicit real antecedents (E05, E06, E08 to E10, E19 to E22, E24, E26, E27, E29, E30, E33,
E36, E38); or a substitution (E12, E28, E35, E37, E38). The 14 theorems already in the
program check E01 to E03, E11 to E17, E19, E20, E23, E24 and E34; the rest use the same
`show`/`given` construct and were not written here.

No row needs `A06`, `A15`, a wave-integral composition, a cited source, an unproved read-only
join, external analysis, or numerical evidence. Physical inputs enter only as the exact scalar
antecedents of a self-contained implication: the pairwise floor (E04), the nearest-pair order
(E07), the split identities (E01, E02), the tidal algebra (E11), and the spin floor in E33.
Supplying those antecedents from the orbit is exactly what the dropped pieces would do.

## Dropped pieces, with reasons

- **D1. The outer Taylor/norm bound (join J1, correction 1).** `||D^2 F(x)||<=6/|x|^4`, the
  remainder `48 a^2/R^4`, `C_W=48Ka^2`, and `|W|<=C_W/R^4`; hence the `O(R^-4)` tide. Needs
  operator norms, a second-order Taylor remainder and a hand derivative bound: external
  analysis. Only the dipole cancellation E11 is eligible.
- **D2. The inner tidal bound.** `||DF(x)||=2/|x|^3`, segment length `<=a`, and
  `|U|<=16 m3 a/R^3`. Mean-value/triangle estimate: external analysis.
- **D3. The interaction-potential bound.** `|Phi|<=8 m m3 a^2/R^3` from `||D^2(1/|x|)||=2/|x|^3`
  and weighted Taylor cancellation: external analysis.
- **D4. The radial equation's geometric derivation.** `abs(e')=abs(h)/R^2`,
  `e.Y''=R''-R abs(e')^2`, and Newton `Y''=-KY/R^3+W` giving `e.Y''=-K/R+e.W`. A geometric
  read join plus calculus; only the final rearrangement E18 is eligible.
- **D5. The sign of `R''` on the tail and `R'>0` (part (a), start).** `R''<=-K/(2R^2)<0`,
  `R'` strictly decreasing to `0`, so `R'>0` on `[t1,infinity)`. Needs monotonicity and a limit
  argument: external analysis. E19 gives only the pointwise bound.
- **D6. The first integral in `R` and the time law (join J2, part (a) and (c)).**
  `v^2=-integral_R^inf 2R''`; `theta` as an improper integral; `|sqrt(x+delta)-sqrt(x)|`; the
  integral of `g'`; `R=g^(2/3)`; the `O(t^{-2/3})` and `O(t^(1/3))` terms; the clock-`R`
  integral bounds `1/v`. Needs `A06` (FTC/improper integrals), real square/cube roots, and
  asymptotic analysis. Ineligible. E23 to E27 preserve only the constants and order steps.
- **D7. Convergence of `s`, `A`, `h` and the rate integrals (part (b), start of (c)).**
  `s'=q x U`, `A'=U x s+u x (q x U)` as product-rule steps; the Kepler-cancellation is
  eligible as E15/E16, but identifying `A'` with the non-Kepler force is a read join; the
  integral `integral_t^inf dt'/R^3 <= c_J R^(-3/2)` and the Cauchy criterion are `A06` plus
  external analysis. E35 and E36 keep only the linear relation and the rate multiplication.
- **D8. `s_inf != 0` (join J3, correction 3).** The radial identity
  `r''=s^2/r^3-kappa/r^2+q.U/r`, the supposition `s_inf^2<kappa d^3/a^2`, `r''<=-c<0`, the
  linear growth of `r'` and the contradiction with `r>=d`. Needs the concavity/continuity
  argument, `|U|->0`, and limits: external analysis. Only its scalar consequence E33 is
  eligible, and it takes the floor `s_inf^2>=kappa d^3/a^2` as an explicit antecedent.
- **D9. The angle `omega` (correction 2).** `omega=arg A` and
  `|omega-omega_inf|<=(pi/2)|A-A_inf|/|A_inf|` when `|A-A_inf|<=|A_inf|/2`. Uses `arg`
  (trigonometry, `A15`) and a limit. Ineligible. The `e_inf=0` branch is not a claim (D18).
- **D10. Extension from the plane to space (join J4).** The vector identities in `R^3`, the
  three-dimensional cross products, and "replace `omega` by the direction of `A`". The program
  checks planar components only; this is a read join. Ineligible.
- **D11. The asymptotic and limit statements as such.** "`s` and `A` converge", "`E_in -> E`",
  "`eps=O(R^-2)`", "`R(t)=(9K/2)^(1/3)t^(2/3)+O(1)`", "`w->sqrt(2K)`". Each is a convergence,
  Landau or asymptotic statement requiring external analysis. The rows supply only finite
  inequalities and identities. E31 and E32 take the limit values as explicit antecedents.
- **D12. Cited sources.** Chazy 1922, Alekseev, Marchal-Saari, note 41 and note 132 were not
  read here; the leaf marks them "not read" or "quoted only". Any obligation resting on them
  is ineligible as a cited source. Nothing above rests on them.
- **D13. The Kepler/osculating reading.** That `A` is the Laplace-Runge-Lenz vector, that
  `e=abs(A)/kappa` is the eccentricity, that `a_inf` is a semi-major axis, that `s_inf` is a
  spin, and that the limit is an ellipse. The algebraic identities are eligible (E13, E14,
  E32, E34); the orbital interpretation is a textbook read join and is dropped.
- **D14. Instantiation and composition.** Identifying the abstract `q,Y,u,V,s,h,A,R,t` with the
  actual orbit functions, reading `X(R)=Gamma(M(R))+O(R^-1/2)` (the r-node ledger's J5), and
  composing rows into one statement about a single orbit. Chemlean does not link unknowns
  across theorems; the rows are conditional implications, not an assembled proof. Read join.
- **D15. Sharpness of `R^-3/2`.** Explicitly not claimed by the leaf; no lower bound is
  proved. No obligation.
- **D16. The inner phase / mean anomaly.** Explicitly not claimed; it is not in `Z` and does
  not converge. No obligation.
- **D17. Positive-speed escapes (`R'->v_inf>0`).** Explicitly outside the claim: the first
  integral changes and the leaf says the integral is easier but the first integral differs.
  No obligation. Existence of such orbits is Chazy's class, not read (D12).
- **D18. The case `e_inf=0` / `s_inf=0`.** The leaf says the proof gives nothing about
  `omega` when `e_inf=0`. It is not a claim; there is no obligation to cover it beyond E33's
  conditional strict inequality (which rules out the collision-only reading, not the case).
- **D19. Numerical or float evidence.** None is used ("No float run was used"). Any float
  run would be a guess, not a proof, and is ineligible.
- **D20. The "proved" status and the three corrections as whole statements.** A status label
  is not a mathematical obligation, and a correction stated as prose (for example "the outer
  tide is `O(R^-4)`") is a claim needing D1. Only the mechanical residues listed above are
  eligible.

## What the eligible rows give, and what they do not

- They give the **algebraic skeleton**: the Jacobi split (E01, E02), the floor and speed
  bounds (E04 to E10), the dipole cancellation and exact energy split (E11, E12), the
  Laplace-vector identities (E13 to E16), the radial rearrangement and constants (E17 to
  E27), the outer and inner energy inequalities (E28 to E30), the eccentricity algebra
  (E31 to E34), and the rate algebra (E35 to E38).
- They do **not** prove the child's claim. Missing are exactly D1 to D11: the two Taylor
  bounds, the two integrations, the monotonicity/concavity arguments, the limits, the space
  extension and the `omega` step. The leaf's own "proved by hand" status rests on those hand
  joins, not on any program.
- No row is a self-declared strict closure. `R` and `R1` remain as the leaf states them; this
  file records only what a reviewer can check mechanically.
- `strict_closed` is not asserted. The eligible rows are a conditional skeleton, not an
  assembled proof, because of D14.

## Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves"
uv run chemlean three_bodies/leaves/r1-parabolic-asymptotics.chem.py
uv run chemlean --sorries three_bodies/leaves/r1-parabolic-asymptotics.chem.py
```

Recorded: `ok (14 theorems; resting 13 on assumptions)`; `--sorries` lists none. No proof
program was written for the new rows, and no existing file was edited.
