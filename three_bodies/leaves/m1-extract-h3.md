# m1-extract-h3: mechanical micro-ledger for child H3 under parent H

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close H3 and claims no strict closure.

Scope. Child **H3** of parent **H** in [`LEAF_B.md`](../../LEAF_B.md): "Force a long safe crossing
into the local neighborhood". Its carrying leaves are
[h314](h314-slow-drift-per-revolution.md) (H31), [h321](h321-secular-alignment-algebra.md),
[h322](h322-limit-secular-equations.md), [h323](h323-diagonal-neighborhood.md) (H32), and
[h331](h331-spin-mismatch-vanishes.md), [h332](h332-section-rates.md) (H33). The only dependency
ledger opened, besides the index, is the H3 row of [H-CLOSURE.md](H-CLOSURE.md) and
[CORE-H-k4-cnew.md](CORE-H-k4-cnew.md), which names H3's blockers: `S_avg`, `S-freeze`, `S-c`,
`S-j2`, and the open reduction `J-conj`. No paper was read.

## H3's exact remaining claim

The leaves assemble into the closing lemma of
[h323](h323-diagonal-neighborhood.md) section 1, fed by three earlier claims.

> **H3.** Fix the masses, `b0`, and the diagonal traverse hypotheses of note 184 section 1 (safe
> prefixes with `p -> 0`, `zeta -> 0`, and, for each fixed small `d`, a stretch where the scaled
> binding `-rho B/p^2 = f` runs from `6d` down to `d`). For every `r` in `(0,1]` let
> `d_U = min(r/200, rho K/30, d0)`. For every `d` in `(0,d_U]` there is `p*(d,r) > 0` such that,
> for every wide traverse with `p < p*` and `|zeta| < d/16`:
> 1. the central portion `n1 < n < n2` (defined by `t` crossing `5d` down to `2d`) is nonempty and
>    has at least `3d/(C1 p^7) - 1` sections;
> 2. both buffers have at least `0.7 d/(C1 p^7)` sections, more than twice any window;
> 3. every central section lies in `U(r) = {|u1|,|u2| < r, |v| < r, dist(phi, pi Z) < r}`;
> 4. all central sections lie in the same one of `U0(r)` and `Upi(r)`.

The three inputs, stated exactly in the leaves, are:

> **H31.** On the states `Omega_d`, for every integer `N >= 1` there are `p0` and `C(d,N)` with
> `|t'(s') - t'(s)| <= C p^N (s' - s)` and `|df/dtime| <= C p^7`; hence the band is frozen over
> every fixed polynomial window and a crossing of width `w` lasts at least `w/(C p^N)`.
>
> **H32.** (i) For the frozen alignment model with `A.m = 0`, `|A| = alpha > 0`, `k` a unit
> vector, `c = k.m`, `k' = c k x m`, `F = (1-5c^2)/4`, `G = (11-15c^2)/4`, the residual
> `R = k x [F A + (5/2)(k.A)(k - c m)]` satisfies `S^2 >= kappa(T) d^2`. (ii) On the central
> band the scaled equations have the limit `c -> 0`, `k` near the line of `A`, and `W -> 0`.
> (iii) The central traverse stays in `U(r)`, in one component, with the lengths of clause 1-2.
>
> **H33.** With `D0` the per-section increment divided by `Delta = 2 pi a0 p^3`,
> `|D0 C| <= M1 p^4` and `|D0 phi - (C - sigma p)| <= M2 p^3`, with no bound on
> `v = (C - sigma p)/p^2`; and `v^2 <= 8 M eps + 2 M c1 lambda p` on a window of `s = p^2 tau`
> length at least `lambda`.

## Rule used

Eligible: one self-contained implication over real scalars with exact antecedents and **one**
proof step: a polynomial identity, a substitution, a rearrangement, a sign division, an addition
of two inequalities, or a quotient/remainder identity. A geometric or scalar fact is admitted
only as an exact antecedent, never as a conclusion. Dropped: anything needing `A06` (FTC2),
`A15` (symbolic trigonometry or a trigonometric atom), wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence. No
desired conclusion is placed among a row's hypotheses.

Legend. **CHECKED** = the leaf's own program proves the row in this exact form (variable names
may differ). **CHECKED(split)** = the program proves it as two adjacent theorems combined by one
substitution. Every row is real algebra; no row uses a float, a trig atom, or an integral.

## Eligible micro-obligations

### (A) H31: drift, band freezing, crossing time (leaf h314)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-A1 | `rho>0, K>0, d>0, p2>0, h2>0, f>=d, rho*B = -f*p2, 2*h2*B = K^2*(A2-1), 2*h2*p2 >= K` | `rho*K*(1-A2) >= d` | substitute `B` and multiply the two lower bounds | H31 compact set, `|A|` off the parabola | CHECKED |
| H3-A2 | `rho>0, K>0, d>0, p2>0, R>0, f>=d, rho*B = -f*p2, R*B >= -K, V2*R = 2*(B*R+K), V2>=0, 4*p2*R >= 1, B<=0` | `V2 <= 8*K*p2` | `V2 = 2(B+K/R) <= 2K/R <= 8K p2` | H31 scaled speed bound | CHECKED |
| H3-A3 | `K>0, c>0, rm>0, q>0, rho>0, V2>=0, G2>=0, Rinv>0, Rinv<=4q, V2<=8Kq, G2<=c^2*rm^4*Rinv^8, rho^2*Bdot2 <= V2*G2, fdot2*q^2 = rho^2*Bdot2` | `fdot2 <= 8*65536*K*c^2*rm^4*q^7` | substitute and bound `Rinv^8 <= (4q)^8` | H31 binding rate `O(p^7)` | CHECKED |
| H3-A4 | `n` an integer, `9 <= n <= 200` | `6+3*S >= n` and `S >= 1` and (`n = 9` or `6+3*(S-1) < n`) for `S = ceil((n-6)/3)` | division with remainder of `n-6` by `3` | H31 weight gain `3` per step | CHECKED |
| H3-A5 | `p>0`, `n` an integer, `n >= 2` | `p^n/p^2 = p^(n-2)`; and if `n = N+2` then `(n-2) = N` | exponent law and substitution `n = N+2` | H31 action drift rate | CHECKED |
| H3-A6 | `w>0, rate>0, T>=0, change>=w, change<=rate*T` | `T >= w/rate` | divide the upper bound by `rate > 0` | H31 crossing lasts a long time | CHECKED |
| H3-A7 | `d>0, kap0>=0, kap0<d, -kap0<=k<=kap0, f = t+k, 2d<=t<=5d` | `d < f < 6d` | add `k` to the two bounds on `t` | H31 band in `f` matches band in `t` | CHECKED |

### (B) H32 alignment algebra (leaf h321)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-B1 | `m = e3`, `A = (alpha,0,0)`, `k = (x,y,c)`, `F = (1-5c^2)/4`, `beta = 5/2`, `W = F*A + beta*(k.A)*(k - c*m)`, `R = k x W` | `R = alpha*(-beta*c*x*y, c*(F+beta*x^2), -F*y)` | expand the cross product and substitute `k.A = alpha*x`, `k - c*m = (x,y,0)` | H32 residual components | CHECKED |
| H3-B2 | `x2 = (1-c^2)*(1-s)`, `y2 = (1-c^2)*s`, `F = (1-5c^2)/4`, `G = (11-15c^2)/4`, `beta = 5/2` | `beta^2*c^2*x2*y2 + c^2*(F+beta*x2)^2 + F^2*y2 = F^2*s + c^2*G^2*(1-s)` | substitute `x2`, `y2`, `G = F+beta*(1-c^2)` and expand | H32 squared residual `Q` | CHECKED |
| H3-B3 | `F = (1-5c^2)/4`, `G = (11-15c^2)/4` | `16*(F^2+c^2*G^2) = 1 + c^2*(111-305*c^2+225*c^4)`; and `225*x^2-305*x+111 > 0` for every real `x`; hence `F^2+c^2*G^2 >= 1/16` | expand, then use discriminant `305^2-4*225*111 = -6875 < 0` and `225 > 0`, then divide by `16` | H32 multiplier floor | CHECKED(split) |
| H3-B4 | `c^2 <= 1/10`, `0 <= s <= 1`, `F = (1-5c^2)/4`, `G = (11-15c^2)/4` | `F >= 1/8`, `G >= 1/8`, and `F^2*s + c^2*G^2*(1-s) >= (c^2+(1-c^2)*s)/64` | evaluate `F,G` at `c^2 = 1/10` and add `F^2*s >= s/64`, `c^2*G^2*(1-s) >= c^2*(1-s)/64` | H32 Case A (`c^2 <= 1/10`) | CHECKED |
| H3-B5 | `y^2 = (1-c^2)*s`, `k = (x,y,c)`, `a = e1`, `m = e3` | `|k x a|^2 = c^2+y^2 = c^2+(1-c^2)*s` | compute `k x e1 = (0,c,-y)` and substitute `y^2` | H32 distance `d^2` to the line of `A` | CHECKED |
| H3-B6 | `f2>=0, p>=0, 0<=g<=1, 1-g <= s1+s2 <= 1+g`, `Q_i = f2*s_i + p*(1-s_i)` | `Q1+Q2 >= (1-g)*(f2+p)` | `Q1+Q2` is affine in `u = s1+s2`; use the smaller endpoint `u = 1-g` and `f2,p >= 0` | H32 Case B two-time bound (algebra half) | CHECKED |

### (C) H32 secular equations (leaf h322)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-C1 | `m = e3`, `A = (a1,a2,0)`, `k = (x,y,c)`, `l2 = x^2+y^2 = 1-c^2`, `F = (1-5c^2)/4`, `P = x*a1+y*a2`, `Q = x*a2-y*a1`, `G = F+(5/2)*l2`, `W = k x (F*A+(5/2)*(k.A)*(k-c*m))` | `l2*W0 = c*(-F*Q*x - G*P*y)`, `l2*W1 = c*(-F*Q*y + G*P*x)`, `l2*W2 = l2*F*Q` | expand the cross product in the `m` frame | H32 residual in the frame of `m` | CHECKED |
| H3-C2 | `c^2 < 1`, `F = (1-5c^2)/4` | `F+(5/2)*(1-c^2) = (11-15c^2)/4` and `(11-15c^2)/4 - F = (5/2)*(1-c^2) > 0` | expand and use `c^2 < 1` | H32 `F` and `G` never both vanish | CHECKED |
| H3-C3 | `c != 0, l2 > 0, l2*F*Q = 0, c*(-F*Q) = 0, c*G*P = 0` | `F*Q = 0` and `G*P = 0` | divide the first by `l2 > 0` and the second by `c != 0` | H32 `0 < |c| < 1` branch | CHECKED |
| H3-C4 | `c = 1`, `k = (0,0,1)`, `A = (a1,a2,0)`, `F = (1-5)/4`, `W = k x (F*A)` | `F = -1` and `|W|^2 = a1^2+a2^2` | expand `k x A = (a2,-a1,0)` | H32 pole case `|c| = 1` | CHECKED |
| H3-C5 | `c = 0`, `k = (x,y,0)`, `A = (a1,a2,0)`, `X = A/4+(5/2)*(k.A)*k`, `W = k x X` | `W = (1/4)*(k x A)` | use `k x k = 0` and expand | H32 branch `c = 0` | CHECKED |
| H3-C6 | `mu>0, L>0, Dl>0, e1>0, mu > 4*L*Dl`, `lam = mu/(2L)`, `mu*(lam-Dl)/2 <= e1` | `mu^2 <= 8*L*e1` | `lam-Dl >= lam/2`, so `e1 >= mu*lam/4` | H32 Lemma A window arithmetic | CHECKED |
| H3-C7 | `L>0, T>0, Dl>0, Dl<=T/2, mu>=2*L*T, mu*(T-Dl)/2 <= e1` | `e1 >= L*T^2/2` | `T-Dl >= T/2` and substitute `mu >= 2LT` | H32 long subwindow ruled out | CHECKED |
| H3-C8 | `t>=0, t<=1, t^2+x^2 = 1` | `2-2*t <= 2*x^2` | `2x^2 = 2(1-t)(1+t)` and `1 <= 1+t` | H32 unit vector near a signed line | CHECKED |
| H3-C9 | `p>0, M>0, C>0, c0 >= M*p` | `2*C*p^2/c0 <= (2*C/M^2)*c0` | `p^2 <= c0^2/M^2`, then divide by `c0 > 0` | H32 Lemma C relative change of `c` | CHECKED |

### (D) H32 closing: lengths, membership, same component (leaf h323)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-D1 | `p>0, K>0, C>0, D>0, 2*K*C*p^2 <= D` | `2*K/p^5 <= D/(C*p^7)` | multiply `2KCp^2 <= D` by `p^5 > 0` | H3 clauses 1-2 buffers | CHECKED |
| H3-D2 | `g>0, D>0, m*g >= D` | `m >= D/g` | divide by `g > 0` | H3 clause 1 section count | CHECKED |
| H3-D3 | `0 < l <= 1`, `x = y*l` | `x^2 <= y^2` and `1-y^2 <= 1-x^2` | multiply `l^2 <= 1` by `y^2` | H3 clause 3 angle comparison | CHECKED |
| H3-D4 | `p>0`, `bi = p^2*u1`, `bg = p^2*u2` | `bi^2+bg^2 = p^4*(u1^2+u2^2)` | expand the squares | H3 clause 3 `|u| = |b|/p^2` | CHECKED |
| H3-D5 | `l>0, l^2 = 1-c^2`, `m.k = c`, `i = (m-c*k)/l` | `|m-c*k|^2 = l^2` and `|i|^2 = 1` | expand `1-2c(m.k)+c^2` and substitute `m.k = c` | H3 clause 3 frame `i,g` | CHECKED |
| H3-D6 | `PI>0, r>=0, -r<=e1<=r, -r<=e2<=r, dphi = k*PI+e2-e1`, `|dphi| < PI-2r` | `|k*PI| < PI` | `k*PI = dphi-(e2-e1)` and `|e2-e1| <= 2r` | H3 clause 4 gap between components | CHECKED |
| H3-D7 | `PI>=3, a0>0, 0<p<=1, c3>=0, 0<=v<=1, 0<=r<=1, 2*PI*a0*(1+c3)*p^3 <= 1` | `2*PI*a0*p^3*(p^2*v+c3*p^3) <= 1` and `1 <= PI-2r` | bound `p^2*v+c3*p^3 <= (1+c3)p^2` and `PI-2r >= 1` | H3 clause 4 step below the gap | CHECKED |
| H3-D8 | `r>0, d>0, 200d <= r, 0<=e, 4e<=r, 0<=ub, ub <= 50d+e` | `ub < r` | `50d <= r/4` and `e <= r/4` | H3 clause 3 `|u| < r` | CHECKED |
| H3-D9 | `M>0, eps>=0, c1>=0, lam>0, p>0, r>0, v2>=0, 16*M*eps < r^2, 4*M*c1*lam*p <= r^2, v2 <= 8*M*eps+2*M*c1*lam*p` | `v2 < r^2` | add the two half-bounds | H3 clause 3 `|v| < r` | CHECKED |
| H3-D10 | `PI>0, s>=0, r>0, PI*s < 2r, a <= PI*s/2` | `a < r` | divide `PI*s/2 < r` | H3 clause 3 angle-to-distance scalar | CHECKED |
| H3-D11 | `a1,a2,a3,a4,a5 > 0` | `min(a1,...,a5) > 0`, `min <= a1`, `min <= a5` | finite minimum of positive numbers | H3 quantifier order `U, d, p` | CHECKED |

### (E) H33 spin mismatch (leaf h331)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-E1 | `V>0, M>0, V<=M`, `l = V/(2M)` | `l <= 1/2`, `V-M*l = V/2`, `l*(V/2) = V^2/(4M)` | substitute `l` | H33 Case A travel | CHECKED |
| H3-E2 | `V>0, M>0, V>=M` | `V-M/2 >= V/2` and `V/4 > 0` | `M <= V` | H33 large-mismatch half-window | CHECKED |
| H3-E3 | `V>=M, M>0, eps>=0, cp>=0, V/4-cp <= 2*eps` | `M <= 8*eps+4*cp` | substitute `M <= V` and multiply by `4` | H33 Case B excluded | CHECKED |
| H3-E4 | `M>0, V>=0, eps>=0, cp>=0, V^2-4*M*cp <= 8*M*eps` | `V^2 <= 8*M*eps+4*M*cp` | move `4*M*cp` to the right | H33 quadratic mismatch bound | CHECKED |
| H3-E5 | `V>0, M>0, lam>0, eps>=0, q>=0, V<=2*M*lam`, `l = V/(2M)`, `l*V/2-q*lam <= 2*eps` | `V^2 <= 8*M*eps+4*M*q*lam` | `l <= lam`, `l*V/2 = V^2/(4M)`, multiply by `4M` | H33 Case A general window | CHECKED |
| H3-E6 | `M>0, lam>0, eps>=0, q>=0, V > 2*M*lam, lam*V/2-q*lam <= 2*eps` | `V-M*lam >= V/2` and `M*lam^2 < 2*eps+q*lam` | `lam*V/2 > M*lam^2` and rearrange | H33 Case B general window | CHECKED |

### (F) H33 section-rate algebra (leaf h332)

| id | exact hypotheses | exact conclusion | one proof step | supplies | status |
|---|---|---|---|---|---|
| H3-F1 | `rho>0, H>0, C = (L-1-rho^2*H^2)/(2*rho*H)`, `dC/dH = -(L-1)/(2*rho*H^2) - rho/2` | `dC/dH = -(rho+C/H)` | substitute `C` and clear denominators | H33 `D0 C` structure | CHECKED |
| H3-F2 | `rho>0, H>0, Lsq = S^2+2*rho*H*c*S+rho^2*H^2`, `C = (Lsq-1-rho^2*H^2)/(2*rho*H)` | `C = c*S + (S^2-1)/(2*rho*H)` | substitute `Lsq` and cancel | H33 `C = c + O(p^2 c) + O(p^3)` | CHECKED |
| H3-F3 | `g>0, s>0, p>0, eta>0`, `H = s/(p*eta)`, `a0 = 3*g/(4*s)` | `(3*g/2)*s^2/H^3 = 2*a0*p^3*eta^3` | substitute `H` and `a0` and cancel `s` | H33 prefactor has no `v` | CHECKED |
| H3-F4 | `g>0, n>0, s>0`, `a0 = 3*g/(4*s)`, `sigma = n*s/(2*g)` | `a0*sigma = 3*n/8` and `2*a0*sigma = 3*n/4` | substitute and cancel `g,s` | H33 mean alignment rate | CHECKED |
| H3-F5 | `M>0, B>0, p>0, 7*B*p^2 <= M` | `M*p+7*B*p^3 <= 2*M*p` | multiply `7Bp^2 <= M` by `p > 0` | H33 `|c| <= 2Mp` bootstrap | CHECKED |
| H3-F6 | `a0>0, p>0, pi_>0`, `dev = (2*K1+K*K2)*p^7` | `2*pi_*dev/(2*pi_*a0*p^3) = ((2*K1+K*K2)/a0)*p^4` | cancel `2*pi_` and use `p^7/p^3 = p^4` | H33 `|D0 C| <= M1 p^4` | CHECKED |
| H3-F7 | `p>0, p<=1` | `p^8/p^3 = p^5`, `p^5 <= p^4`, `p^6/p^3 = p^3`, `p^9/p^3 = p^6`, `p^5 <= p^3` | exponent law and monotonicity on `(0,1]` | H33 remainder negligible | CHECKED |
| H3-F8 | `p>0, p<=1` | `p^6/p^3 = p^3` and `p^8/p^3 = p^5` and `p^5 <= p^3` | exponent law and monotonicity on `(0,1]` | H33 `D0 phi` error is `p^3` | CHECKED |

## Coverage of H3's claim

| Case of H3 | Eligible rows | Dropped pieces |
| --- | --- | --- |
| H31 action drift and frozen band | A4, A5, A6, A7 | D01-D09 |
| H31 binding rate and compact set | A1, A2, A3 | D03-D10 |
| H32 residual components and norm | B1, B2, B5 | D12-D14 |
| H32 multiplier floor, Cases A and B | B3, B4, B6 | D14, D15 (trig and concavity) |
| H32 limit equations, branches `|c|=1`, `c=0`, `0<|c|<1` | C1, C3, C4, C5, C6, C7, C8 | D17-D25 |
| H32 `F,G` never both vanish; relative change of `c` | C2, C9 | D17-D22 |
| H3 central length and buffers | D1, D2 | D26-D27 |
| H3 membership in `U(r)` (`u`, `v`, `phi`) | D3, D4, D5, D8, D9, D10 | D26-D29 |
| H3 same component (gap and step) | D6, D7 | D28-D29 (induction, sine) |
| H3 quantifier order `U, d, p` | D11 | D26 |
| H33 `|D0 C|`, `|D0 phi-(C-sigma p)|` | F1, F2, F3, F4, F6, F7, F8 | D30-D34 |
| H33 spin mismatch `v^2` bound and its cases | E1-E6 | D29-D33 |

Every clause of H3 is either an eligible row or a named dropped piece. No clause is unaccounted
for.

## DROPPED (ineligible, with reason)

**D01 h314 J2, the one-step estimate of note 52.** Average and primitive lose no width; the
time-one pullback costs one inverse width. Reason: a cited source (note 52) and external
analysis (Cauchy estimates on nested complex tubes). No row may assume it.

**D02 h314 J3, the band fits the tubes.** `m(rho B) <= b1 p^3`, `||U|| <= d1 p^6` on `Kd`.
Reason: read-only join from notes 183/184, external size analysis.

**D03 h314 J4, commutations and `dI` bound.** Reason: read-only join, analytic derivative bound.

**D04 h314 J5, rotation invariance of the generators.** Reason: read-only join from note 52.

**D05 h314 J6, the tide derivative `dPsi/dY = O(r^2/R^4)`.** Reason: hand Taylor/Cauchy analysis
in the leaf, external analysis, not a scalar implication.

**D06 h314 J7, the displacement bound.** Reason: note 52 (2), read-only join.

**D07 h314 J8, the floor facts (`R >= 1/(4p^2)`, `R >= 2r`).** Reason: quoted from note 184 and
leaf h313, read join.

**D08 h314 J9, the complex flow for bounded time.** Reason: external analysis (analytic
continuation of a flow).

**D09 h314 sections 4-6: the `S`-step iteration, the normal-form map `P`, `H o P = Hi+rho B+Z+D`,
`E = H o P`, `L o P = L`, and `|I-I'| <= C p^6`.** Reason: induction over `S` steps plus the
normal-form construction, both external analysis; the arbitrary-`S` geometric decay is an
induction schema, not a one-step algebraic implication.

**D10 h314 sections 7-8: the full binding law and the osculating-vs-new action comparison.**
Reason: dynamics (Hamilton equations, `dB/dtime = V.(dPsi/dY)/rho`), and the hand remark that
the osculating `t` oscillates at order `p^4`.

**D11 h314 section 9: the exponential Nekhoroshev bound of note 52.** Reason: cited source,
external analysis.

**D12 h321 join 1: the frozen limit model from note 100 section 3.** Reason: read-only join and
a cited source; not re-derived.

**D13 h321 join 2: the residual formula from note 184 section 2.** Reason: read-only join.

**D14 h321 joins 3-4 and section 4: the two-point trigonometric identity, concavity of sine, and
`sin(Delta/2) >= Delta/pi`.** Reason: `A15` symbolic trigonometry and external analysis. The
pure-algebra part of the two-point bound survives as B6; the sin/cos steps do not.

**D15 h321 section 6: the real-orbit stability estimate.** Reason: unwritten external analysis
(polynomial Lipschitz bound on the frozen residual).

**D16 h321 section 6: the float sanity check (ratio `S^2/(kappa d^2) > 3.6`).** Reason:
numerical evidence; no row uses it.

**D17 h322 J1, the circuit laws (a)-(e).** Reason: read-only join from notes 95, 100, 183.

**D18 h322 J2, a forward window after every central circuit.** Reason: read-only join from note
184 and the drift of note 183 (1).

**D19 h322 J3, `|b| <= C d p^2`.** Reason: read-only join; note 89 (3) is quoted.

**D20 h322 H1, Arzela-Ascoli and the Riemann-sum limit.** Reason: external analysis
(compactness, uniform convergence).

**D21 h322 H2, the rotating pair `(P,Q)`.** Reason: hand ODE analysis; the rotation of `(a_e,a_g)`
at speed `c` is dynamics.

**D22 h322 H3, Gronwall comparison of `k_j` with the rotation about `m_0`.** Reason: external
analysis.

**D23 h322 `the_chord_of_one_radian`.** Reason: it evaluates `sin(1/2)` against decimals
`0.958`, `0.959`; `A15` trigonometric atom plus numerical evidence.

**D24 h322 `the_budget_of_the_divergence_contradiction`.** Reason: its constant `2.83` stands
for `2*sqrt(2)` and is only meaningful through D23's chord bound; numerical evidence supporting a
dropped step. No eligible row rests on it.

**D25 h322 section 5: the divergence-contradiction assembly (items 1 and 3).** Reason: depends on
D20-D24 and on the limit model, so the conclusion `c = O(p)` is not a scalar implication.

**D26 h323 joins J1-J9.** Reason: every one is a read-only join (notes 95, 183, 184, 185, leaves
h311, h313, h321, h331, and the uniformity of J8). No program checks them.

**D27 h323 section 3: the induction over the central portion.** Reason: induction over a variable
number of sections, not a one-step algebraic implication.

**D28 h323 `the_sine_inequality_is_by_hand`.** Reason: `A15` symbolic trigonometry and external
analysis (concavity of sine).

**D29 h323 section 7: the diagonal sequence and the H4 inputs.** Reason: dynamics and the
existence of the traverse (read from note 184 and leaf h313), not algebra.

**D30 h331 J1, the two rate laws `D0 C = O(p^4)` and `D0 phi = C-sigma p+O(p^3)`.** Reason:
read-only join from note 183 section 2; the leaf's own F rows only check the scalar algebra.

**D31 h331 J2, `c = O(p)` and the orientation `c -> 0`.** Reason: read-only join from note 184.
(The scalars of the divergence argument are D25.)

**D32 h331 J3, the alignment `phi -> pi Z` on the window.** Reason: read-only join from note 184
section 2.

**D33 h331 sections 3-4: the lift, the slope chain (b),(c),(d), and the two-case window
argument.** Reason: the continuity/lift and the summed increment inequality are analytic
dynamics; only the final scalar implications survive as E1-E6.

**D34 h332 J1-J5: the normal-form remainder, `dH/dt`, the in-plane rates, the size setting, and
the outer force.** Reason: read-only joins from notes 183/184 and leaves h22/h23.

**D35 h332 section 2 moment identities: `mean(xyW)=0`, `mean(W x^2)=1/2`,
`mean(F_I)=3Y1/8`, `mean(G_I)=-3X/8`.** Reason: wave-integral composition over the inner phase
and `A15` trigonometric atoms; the mean is computed by a Python polynomial helper, not by
chemlean's proof rules. This is an unproved read-only join.

**D36 h332 sections 3-5: the C1 and C2 derivations, the bootstrap over a circuit, and the
`Lambda` variation.** Reason: dynamics plus the dropped moment identities; no eligible row
states the rate bounds themselves.

**D37 h332 section 1: `Setting S(M)` with constants depending on `d`, and the dropped
`d`-uniformity.** Reason: an external dynamical framework and read size hypotheses; the review
already removed the `d`-uniform claim.

**D38 `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition.** No row imports an
integral, a derivative through the fundamental theorem, a trigonometric atom, or a phase
average. Every place H3 would need one is D14, D23, D28, or D35.

**D39 Numerical evidence.** The float run of h321 (D16) and the decimal chord/budget constants of
h322 (D23, D24). No row uses a float or a decimal surrogate for an irrational.

## What this does not do

The ledger splits H3 into 47 self-contained real-algebra implications. It proves none of them
here and writes no program. H3 stays open: the blockers named in
[CORE-H-k4-cnew.md](CORE-H-k4-cnew.md) remain the quoted `S_avg`, `S-freeze`, `S-c`, `S-j2`, and
the open reduction `J-conj`, and every dynamical join D01-D39 is untouched. No claim of strict
closure is made.
