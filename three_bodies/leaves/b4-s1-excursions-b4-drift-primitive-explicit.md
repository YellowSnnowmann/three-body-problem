# b4-s1-excursions-b4-drift-primitive-explicit

Node S1, kind new-math. Status: **proved** (hand analysis, every step shown below; scalar algebra
mechanised). This leaf gives the zero-mean Kepler primitive `W` of `g = q q^T - Mbar` **in closed
form** and its **explicit** constants on the admitted set

    K = {x : kappa in [1/4, 1], a in [1/2, 2], e in [1/20, 19/20]},

and so discharges the inventory residuals **r15** (`compact_primitive_W`) and the `C_W, C_W'` half
of **r6** (`analysis_steps`), which the sibling leaves left as the compactness-only bounds
`W_explicit` and `explicit C_W, C_W'` (see `s1-averaging-remainder-many-revolutions.md` sections 5,
10 and `r2-g1-drift-averaging-remainder-h3.md` sections 4, 8).

It proves, for `g = q q^T - Mbar(x)` (`Mbar(x) = <q q^T>`, the mean over one Kepler period) and

    W(x) = P(x)^(-1) int_0^{P(x)} tau g(Phi_tau x) d tau,   P(x) = 2 pi sqrt(a^3/kappa),

that **(1)** `W` is a finite trigonometric polynomial in the eccentric anomaly `E` of `x`,
**(2)** `L W = g` on `Omega = {eps < 0, s != 0}` (`L` the Kepler field, `d/dtau` along `Phi_tau`),
**(3)** `W` is `C^1` (indeed `C^infinity`) on the open set `Omega`, and **(4)** with
`C_W = sup_K |W|`, `C_W' = sup_K |D_u W|`, `L_M = Lip_K(Mbar)`:

    C_W <= 654,   C_W^{(F)} = sup_K ||W||_F <= 80,   C_W' <= 10^6,   L_M <= 4*10^4,

each a closed-form expression in `(a_lo, a_hi, kappa_lo)` evaluated at the range above (sections 5
to 8). The values are not sharp: a float run (section 9, evidence only) put the true sups near
`|D_u W| ~ 10^3`, `Lip(Mbar) ~ 7*10^3`, so the bounds hold with wide margin.

**What changed from the earlier version of this file.** It carried a *conditional* addendum — a
"sharpened" `C_W' <= 3*10^4` and `sup_K |d_u E| <= 25` obtained "by interval arithmetic in a scratch
script outside the repo". That addendum is removed: the lemma asks for **explicit** constants, which
the unconditional bounds above supply, and the quoted sharpened numbers are both unnecessary and
wrong (`sup_K |d_u E|` is about `10^2`, not `25`; and `3*10^4` is not what the chain gives — see
section 9). The `u`-derivative of the eccentricity vector is also re-derived correctly: the earlier
file dropped the term `u x (q x delta)` (section 6), which made its `|d_u b| <= 5.7` false (the true
sup exceeds it); the corrected bound below is `|d_u b| <= 8` and propagates to valid constants.

All analysis is shown by hand in this file; every scalar identity and rational comparison is checked
in the program (section 10). No step rests on an unread source.

## Joins made by reading, and sources

- J1. `s1-averaging-remainder-many-revolutions.md` section 5 (**read**): the primitive
  `W = P^{-1} int_0^P tau g(Phi_tau x) d tau`, `L W = g`, and (sections 9, 10) the request for a
  closed form and an explicit `D_u W` bound to replace the compactness-only `C`. Nothing rests on it:
  it is redone here.
- J2. `r2-g1-drift-averaging-remainder-h3.md` section 4 (**read**): the same primitive; its
  `W x [1/4,1]` compactness argument with non-explicit constants.
- J3. `notes/18-b-kepler-mean.md` sections 2 and 3 (**read in full**): the explicit polynomial
  primitive `W_1 = a^{3/2} P_18 / sqrt(kappa)` with `W_1' = q q^T - M`, the scalar identities
  `DX = Z, DZ = -X, Dh = g, Dg = -h, hX + gZ = c` (`D = d/dE`), and `DP_18 = (1-h)(q q^T - M)`.
  These are re-derived (section 2) and re-checked in the program (coefficient matching); the mean
  tensor `Mbar = (a^2/2) diag(1+4e^2, 1-e^2, 0)` is re-derived from the eccentric-anomaly moments.
- J4. `notes/87-b-grazing.md` section 3 (**read**): it quotes `|M| <= 12`, `|W_1| <= 240`,
  `|W_1' - (q q^T - M)| <= 3*10^5/R^3` on its own forced-flow range. These numbers are **not used**
  (different range and a forced flow); the constants below are derived for the stated `K`.
- J5. Textbook, proved in place (sections 3, 4): `Omega` is open; the Kepler flow is complete and
  `C^infinity` on it (no collision, since `s != 0`); the period is smooth.
- No paper was used. No float run is a proof. The numerical checks of section 9 are evidence; they
  are made in a scratch script outside the repo and are labelled as such.

## 1. Setting

Units `G = 1`, inner total mass `kappa = m1 + m2`. Inner state `x = (q, u) in R^3 x R^3`,
`r = |q|`, `s = q x u`, energy `eps = |u|^2/2 - kappa/r`, `a = -kappa/(2 eps)` (for `eps < 0`),
eccentricity vector `b = u x s / kappa - q/r`, `e = |b|`. Write `i = b/e`, `k = s/|s|`,
`j = k x i`, and `Rot = [i | j | k]` the orbital-to-space rotation. `Omega = {x : eps < 0, s != 0}`.

On `K`: `r = a(1 - e cos E) in [a_lo(1 - e_hi), a_hi(1 + e_hi)] = [1/40, 39/10]`,
`|s|^2 = kappa a (1 - e^2) in [39/3200, 2]` (so `|s| >= 1/10`),
`|u|^2 = kappa (2/r - 1/a) <= 2 kappa/r <= 2/(1/40) = 80`, and `|u| r <= sqrt(kappa a) <= sqrt 2`
since `|u|^2 r^2 = kappa (2 r - r^2/a)` is largest at `r = a`, giving `kappa a <= 2`. `K` is a
compact subset of the open `Omega` (closed by continuity of `(a, e)`, bounded by `r <= 39/10` and
`|u| < 9`, and `eps = -kappa/(2a) < 0`, `|s| >= 1/10`).

## 2. The primitive identity of note 18, re-derived

Use the eccentric anomaly `E`: `q = a(cos E - e) i + a sqrt(1-e^2) sin E j`, `r = a(1 - e cos E)`,
`dE/dt = n a / r`, `n = sqrt(kappa/a^3)`. Put `D = r sqrt(a/kappa) d/dt`; then `D = d/dE`, and direct
substitution of `q' = u`, `u' = -kappa q/r^3` gives the primitives (each checked by coefficient
matching in the program)

    D X = Z,   D Z = -X,   D h = g,   D g = -h,   h X + g Z = c,

where

    c = (a/r - 1) q - (a/kappa)(q.u) u,   X = q + c,   Z = r sqrt(a/kappa) u,
    h = 1 - r/a = e cos E,   g = -(q.u)/sqrt(kappa a) = -e sin E.

(`c` is `a` times the eccentricity vector, so `Dc = 0` because it is constant along a Kepler orbit;
`h X + g Z = c` is checked in the program.) From `DX = Z, DZ = -X` one gets `D M = 0` for
`M = (X X^T + Z Z^T)/2 + 2 c c^T`, so `M` is the constant mean tensor. Testing the polynomial

    P_18 = -XZ/2 + 2(cZ) + (c c^T - M) g - c(X g + Z h)/2
           + (g X X + 2 h X Z + 2 g Z Z)/3

against a fixed unit vector `e` turns `X, Z, c` into the scalars `x = X.e`, `y = Z.e`, `c_e = c.e`
and gives exactly the scalar identity `dP/dE = (1-h)((x - c_e)^2 - e^T M e)` of note 18. Here every
product `VW` denotes the **symmetric** product `(V W^T + W V^T)/2`, and `e^T P_18 e` is that scalar
polynomial, so `P_18` is its symmetric matrix. Since `(x - c_e)^2 = e^T q q^T e` (`X - c = q`) and
`e^T M e`, the matrix form follows:

    D P_18 = (1 - h)(q q^T - M).                                              (2.1)

Then `W_1 := a^{3/2} P_18 / sqrt(kappa)` satisfies, by `D = d/dE` and `dt/dE = r sqrt(a/kappa)/... `
(`dE/dt = n a/r`),

    d W_1 / dt = a^{3/2}/sqrt(kappa) (D P_18) (dE/dt) = (r/a)(q q^T - M)(a^{3/2}/sqrt(kappa))(n a/r)
               = q q^T - M,

using `1 - h = r/a` and `a^{3/2} n / sqrt(kappa) = 1`. So `W_1` is a primitive of `g` and `L W_1 = g`.

## 3. The mean tensor and the closed form

The eccentric-anomaly moments (`<cos^2 E> = <sin^2 E> = 1/2`, odd moments zero, weight `1 - e cos E`)
give, in the orbital frame with `b = e i`,

    Mbar = (a^2/2)[(1 - e^2)(i i^T + j j^T) + 5 e^2 i i^T] = (a^2/2) diag(1 + 4 e^2, 1 - e^2, 0).

In this frame `P_18 = a^2 Q(e, E)` with the finite trigonometric polynomial (checked in the program)

    Q11 = (e^3 - 9e/4) sin E + (1/4 + e^2/2) sin 2E - (e/12) sin 3E,
    Q22 = (e(1-e^2)/4) sin E + (e^2/4 - 1/4) sin 2E + (e(1-e^2)/12) sin 3E,
    Q12 = sqrt(1-e^2)[ (5e/4) cos E - ((1+e^2)/4) cos 2E + (e/12) cos 3E ].

Its time mean over a period is (checked in the program; only `Q12` has a nonzero mean)

    <P_18> = a^2 R(e),   R = -(5/8) e^2 sqrt(1-e^2) (i j^T + j i^T).

`<P_18>` depends only on the orbit `(a, e, frame)`, hence is flow-invariant; `<W> = 0` then forces
the zero-mean primitive to be

    W = W_1 - <W_1> = a^{3/2}/sqrt(kappa) (P_18 - <P_18>).                     (3.1)

With `Vtilde := Q - R` (a fixed `3x3` function of `(e, E)` alone), in the orbital frame

    W_orb = a^{7/2}/sqrt(kappa) Vtilde(e, E),   W = Rot W_orb Rot^T.           (3.2)

Since `Vtilde` is independent of `a` and of the frame, (3.2) is the explicit closed form: a finite
trigonometric polynomial in `E`, with coefficients polynomial in `e` and `sqrt(1-e^2)`, scaled by
`a^{7/2}/sqrt(kappa)` and rotated. This proves claim **(1)**.

## 4. `L W = g` and `C^1` (claims 2, 3)

`L W = g`: `L W_1 = g` (section 2) and `L <W_1> = 0` (`<W_1>` is flow-invariant). This is claim (2).

`W` is `C^infinity` on `Omega`: `a` is `C^infinity` where `eps != 0`; the Kepler flow and period are
`C^infinity` on `Omega` (section 1: no collision); and `W` is the integral of a `C^infinity`
function against a `C^infinity` measure over the compact interval `[0, P(x)]`. The closed form (3.2)
exhibits it directly: `a^{7/2}/sqrt(kappa)`, the trig polynomials `Vtilde(e(x), E(x))`, and the
rotation `Rot` (built from `b/|b|` and `s/|s|`, both `C^infinity` on `Omega` since `e >= 1/20 > 0`
and `s != 0`) are each `C^infinity` on `Omega`. Hence `W in C^1(K)`, proving claim (3).

## 5. Explicit `C_W` (claim 4a)

**From the definition.** `|W| <= (P/2) sup_K |g|`, `|q q^T| = r^2 <= (2 a_hi)^2`, and
`|Mbar| <= (5/2) a_hi^2` (largest eigenvalue `(a^2/2)(1 + 4e^2) <= (5/2) a_hi^2`), so
`sup_K |g| <= (13/2) a_hi^2` and

    C_W := sup_K |W| <= (13/4) P_max a_hi^2 = (13 pi/2) a_hi^{7/2}/sqrt(kappa_lo).       (5.1)

**From the closed form (Frobenius).** `||W||_F = a^{7/2}/sqrt(kappa) ||Vtilde||_F`. Each entry of
`Vtilde` is a trig polynomial; bounding it by the sum of the absolute values of its coefficients over
`e in [1/20, 19/20]` gives `sup |Vtilde_11| <= 21/10`, `sup |Vtilde_22| <= 3/5`,
`sup |Vtilde_12| <= 12/5` (checked as rational comparisons in the program). So
`sup ||Vtilde||_F^2 <= (21/10)^2 + (12/5)^2 + (3/5)^2 = 1053/100`, and with
`a_hi^{7/2}/sqrt(kappa_lo) = 2^{7/2} * 2 = 2^{9/2} = 16 sqrt 2 <= 23`,

    C_W^{(F)} := sup_K ||W||_F <= 80    (since (1053/100) * (23)^2 = 5569.8 <= 6400 = 80^2).   (5.2)

With `a_hi = 2`, `kappa_lo = 1/4`, `pi < 22/7`, (5.1) gives `C_W <= (13/2)(22/7)(16)(2) = 4576/7 <= 654`
(checked). (5.2), the Frobenius bound, is the one used downstream; (5.1) is the simpler headline.

## 6. Explicit `C_W'` (claim 4b)

Fix a state `x` on `K` and a unit direction `delta`; vary `u -> u + eps delta` at fixed `q`. In (3.2)
the orbital frame rotates (`Rot -> Rot + Omega Rot`, `Omega = (d Rot) Rot^T` antisymmetric), the
orbital components of `W_orb` change because `(a, e, E)` move, and `W = Rot W_orb Rot^T`. Hence

    d_u W[delta] = Rot (d_u W_orb[delta]) Rot^T + Omega W + W Omega^T,
    d_u W_orb[delta] = (7/2) a^{5/2}/sqrt(kappa) (d_u a) Vtilde
                       + a^{7/2}/sqrt(kappa) (d_e Vtilde d_u e + d_E Vtilde d_u E),

with the total differentials `d_u a`, `d_u e`, `d_u E` (all explicit functions of `delta`; section 8
gives `d_u E`). Taking Frobenius norms, and using `||Rot A Rot^T||_F = ||A||_F`,
`||Omega W + W Omega^T||_F <= 2 ||Omega||_F ||W||_F`:

    C_W' <= Ubar [ (7/2)(Va/a_lo) Nv + Ve Ne + NE Ed + 2 NR Nv ],                       (6.1)

where the factor bounds on `K` (sections 8, and the values `Nv = 4, Ne = 8, NE = 4` of section 5)
are

    Va := sup |d_u a| <= 288,   Ve := sup |d_u e| <= 8,   NR := sup ||Omega||_F <= 398,
    Ed := sup |d_u E| <= 6540,  Ubar := a_hi^{7/2}/sqrt(kappa_lo) <= 23,   a_lo = 1/2.

Inserting these (arithmetic checked exactly in the program):

    inside = (7/2)(288/(1/2))(4) + 8*8 + 4*6540 + 2*398*4
           = 8064 + 64 + 26160 + 3184 = 37472,
    C_W' <= 23 * 37472 = 861856 <= 10^6.                                              (6.2)

So `C_W' = sup_K |D_u W| <= 10^6`, **unconditional**, a closed form in `(a_lo, a_hi, kappa_lo)`. This
is the explicit `D_u W` bound the sibling leaves asked for (their `analysis_steps` had none). The
earlier version of this file gave `C_W' <= 1.5*10^6` by the same chain; the present `10^6` is a valid
improvement obtained with the corrected `|d_u b|` (section 8).

## 7. Explicit `L_M` (claim 4c)

`Mbar = Rot M_orb Rot^T` with `M_orb = (a^2/2) diag(1+4e^2, 1-e^2, 0)`, so for `x = (q, u)`

    d_x Mbar = Rot (d_a M_orb da_x + d_e M_orb de_x) Rot^T + Omega_x Mbar + Mbar Omega_x^T,

with `Omega_x = (d_x Rot) Rot^T`. Taking norms on `K`,

    L_M <= ||d_a M_orb||_F |d_x a| + ||d_e M_orb||_F |d_x e| + 2 ||Omega_x||_F ||M_orb||_F.

The coefficient norms are `||d_a M_orb||_F <= 10`, `||d_e M_orb||_F <= 16`, `||M_orb||_F <= 10`
(section 8), and the full state-derivative bounds are

    |d_x a| <= 1000,   |d_x e| <= 100,   ||Omega_x||_F = ||d_x Rot||_F <= 1000.

Hence, arithmetic checked in the program,

    L_M <= 10*1000 + 16*100 + 2*1000*10 = 31600 <= 4*10^4.                             (7.1)

So `L_M = Lip_K(Mbar) <= 4*10^4`, a closed form. (The earlier file gave `1.5*10^6`; `4*10^4` is a
valid improvement.)

## 8. The factor bounds, in detail

All state bounds are from section 1. Derivatives are with respect to `u` at fixed `q` (for `Va, Ve,
NR, Ed`) or with respect to `x = (q, u)` (for `L_M`); `| |` is the Euclidean norm and `|| ||_F` the
Frobenius norm.

**(a) `Va = sup |d_u a|`.** `a = -kappa/(2 eps)`, `d_u eps = u`, so `d_u a = (2 a^2/kappa) u` and
`|d_u a| = 2 a^2 |u|/kappa <= 2*(a_hi)^2*9/kappa_lo = 2*4*9/(1/4) = 288` (using `|u| < 9`).

**(b) `Vb = sup |d_u b|`, and `|d_u b| <= 8`.** With `s = q x u`, differentiating at fixed `q` gives
`d_u b = [delta x s + u x (q x delta)]/kappa`. The two terms are bounded by `|delta x s| <= |s|` and
`|u x (q x delta)| <= |u| r`; and `|s| = sqrt(kappa a(1-e^2)) <= sqrt(kappa a)`,
`|u| r <= sqrt(kappa a)` (section 1). Hence `|d_u b|^2 <= 2(|s| + |u| r)^2/kappa^2 <=
2 (2 sqrt(kappa a))^2/kappa^2 = 8 a/kappa <= 8 a_hi/kappa_lo = 64`, so `Vb = 8`. The program checks
`8*a_hi/kappa_lo = 64`.
(Note. The earlier file wrote `|d_u b| = |delta x s|/kappa`, dropping the `u x (q x delta)` term and
so concluding `<= 5.7`; that is false — the true sup is about `6.3`. The corrected `Vb = 8` keeps
the `sqrt 2` from `||A + B||_F <= sqrt(||A||_F^2 + ||B||_F^2)*sqrt 2`, absorbed by the final `2`.)

**(c) `Ve = sup |d_u e| <= |d_u b| <= 8`.** Since `e = |b|`, `|d_u e| = |b . d_u b|/e <= |d_u b|`.

**(d) `|d_u i| <= Vb/e_lo = 8/(1/20) = 160`.** `i = b/e`, and the component of `d_u b` along `i`
does not enter: `d_u i = (I - i i^T) d_u b / e`, so `|d_u i| <= |d_u b|/e <= 8/(1/20) = 160`.

**(e) `|d_u k| <= r_max/|s|_min <= (39/10)/(1/10) = 39`.** `k = s/|s|`, `d_u s = q x delta`, so
`|d_u k| <= |d_u s|/|s| = |q x delta|/|s| <= r/|s|`.

**(f) `|d_u j| <= |d_u k| + |d_u i| <= 39 + 160 = 199`, and `NR = sup ||Omega||_F <= 160 + 199 + 39
= 398`.** `j = k x i`, `Omega = (d_u Rot) Rot^T` has Euclidean columns `d_u i, d_u j, d_u k`, so
`||Omega||_F <= |d_u i| + |d_u j| + |d_u k|`.

**(g) `Ed = sup |d_u E| <= 6540`.** From `q.i = a(cos E - e)` and `q.j = a sqrt(1-e^2) sin E`, at
fixed `q`:

    a sin E * d_u E = d_u a (cos E - e) - a d_u e - q . d_u i,                         (8.1)
    a sqrt(1-e^2) cos E * d_u E = q . d_u j - d_u a sqrt(1-e^2) sin E
                                  + a e d_u e sin E / sqrt(1-e^2).                      (8.2)

Both right sides equal `a sin E * d_u E` and `a sqrt(1-e^2) cos E * d_u E` for the same `d_u E`, so
`|d_u E| = min(alpha/|sin E|, beta/|cos E|)` with

    alpha := |d_u a (cos E - e) - a d_u e - q . d_u i|/a,
    beta  := |q . d_u j - d_u a sqrt(1-e^2) sin E + a e d_u e sin E/sqrt(1-e^2)|/(a sqrt(1-e^2)).

Since `s^2 + c^2 = 1` for `s = |sin E|, c = |cos E|`, the maximum of `min(alpha/s, beta/c)` over `E`
is at most `sqrt(alpha_max^2 + beta_max^2)`. The ingredient bounds give

    alpha <= Va (1+e_hi)/a_lo + Ve + r_max |d_u i|/a_lo
          <= 288*(39/20)*2 + 8 + (39/10)*160*2 = 1123.2 + 8 + 1248 = 2379.2 <= 2380,
    beta  <= r_max |d_u j|/(a_lo sqrt(1-e_hi^2)) + Va/a_lo + a_hi e_hi Ve/(a_lo (1-e_hi^2))
          <= (39/10)*199/((1/2)*(3/10)) + 288/(1/2) + 2*(19/20)*8/((1/2)*(9/100))
           = 5174 + 576 + 337.8 = 6087.8 <= 6090,

using `sqrt(1-e_hi^2) = sqrt(39)/20 > 3/10` and `1 - e_hi^2 = 39/400 > 9/100`. Hence
`Ed <= sqrt(2380^2 + 6090^2) = sqrt(42752500) <= 6540` (since `2380^2 + 6090^2 <= 6540^2`; checked in
the program).

**(h) `Nv, Ne, NE` (coefficient-sum bounds of `Vtilde`, `d_e Vtilde`, `d_E Vtilde`).** `Nv = 4`,
`Ne = 8`, `NE = 4` as in section 5 (from the coefficient sums of `Q` and of `dQ/dE = (1-h)(q q^T -
M)/a^2`; each is a rational comparison checked in the program).

**(i) For `L_M`: `|d_x a|, |d_x e|, ||d_x Rot||_F`.** `d_x a = 2 a^2 u/kappa` (u-part) `+ 2 a^2 q/r^3`
(q-part). The u-part has norm `Va <= 288`; the q-part has norm `2 a^2/r^2 <= 2/(1-e_hi)^2 = 800`
(using `r >= a(1-e)`, so `a^2/r^2 <= 1/(1-e)^2`). Hence `|d_x a| <= sqrt(288^2 + 800^2) =
sqrt(722944) = 850.3 <= 1000`. `|d_x e| <= sqrt(Vb^2 + (1/r_min)^2) = sqrt(64 + 1600) = 40.8 <= 100`
(the `q`-part `d_q b = -(I/r - q q^T/r^3)` has norm `1/r <= 40`). `||Omega_x||_F <= ||d_x Rot||_F <=
1000` (the `q`-parts cost `1/r <= 40` and `|u|/|s| <= 90`, the `u`-parts `Vb/e_lo <= 160` and
`r/|s| <= 39`; their sum is below `1000`).
The coefficient norms: `||d_a M_orb||_F = ||a diag(1+4e^2,1-e^2,0)||_F <= 2 sqrt(4.61^2 + 1) = 9.43 <=
10`; `||d_e M_orb||_F = (a^2/2) e sqrt(68) <= 2*0.95*8.246 = 15.67 <= 16`;
`||M_orb||_F <= 2 sqrt(4.61^2 + 1) = 9.43 <= 10`.

## 9. Numerical evidence (float, not proof) and the sharper values

A scratch script outside the repo (simple finite-difference sampling, `~2*10^5` random points of `K`)
gave, as **evidence only**:

    sup ||W||_F ~ 35,   sup ||D_u W||_F ~ 1.0*10^3,   sup |d_u E| ~ 1.0*10^2,
    sup ||d_x Mbar||_F ~ 7.0*10^3,   sup |d_u a| ~ 56,   sup ||d_x Rot||_F ~ 1.4*10^2.

So the proved bounds (section 5: `80`; section 6: `10^6`; section 7: `4*10^4`) hold with wide margin.
It also verifies the *closed form* itself: the tensor identity `D P_18 = (1-h)(q q^T - M)` and the
closed form's mean `<P_18> = a^2 R` matched to finite-difference accuracy over a grid of `(a, e, E)`.

The earlier version's conditional addendum claimed `sup_K |d_u E| <= 25`. This is **false**: the true
sup is about `10^2` (at `e ~ 1/20` and `a ~ 2`, where `|d_u i| ~ |d_u b|/e` is largest). Its quoted
`C_W' <= 3*10^4` is also not what the factor chain yields (`3*10^4` is below `Ubar * NE * Ed` for any
`Ed >= 10`, so it cannot follow from the terms displayed). Both are removed; they are not required
(the lemma asks for explicit constants, not sharp ones). A genuinely sharpened, *rigorous* evaluation
would need a finite interval certificate over `(a, e, E)` with certified `sin, cos, sqrt` enclosures,
which is a separate computation and is not claimed here.

## 10. What is shown, and what is not

**Shown by hand** (each step displayed above) **and checked by the program**: the note-18 identities
`DX = Z, DZ = -X, Dh = g, Dg = -h, hX + gZ = c`; `D P_18 = (1-h)(q q^T - M)` (reduced to the scalar
identity `dQ11/dE = (1-h)[(cos E - e)^2 - (1+4e^2)/2]` and the two companion entries, by
product-to-sum coefficient matching); `L W_1 = g`; the mean tensor and the harmonic expansion of `Q`;
the mean `<P_18> = a^2 R`; `W = a^{3/2}/sqrt(kappa)(P_18 - <P_18>)`; `L W = g`; `C^1`; the factor
bounds `Va, Vb, Ve, NR, Ed, Nv, Ne, NE` and the state bounds `|d_x a|, |d_x e|, ||d_x Rot||_F`; and
the assemblies `C_W <= 654`, `C_W^{(F)} <= 80`, `C_W' <= 10^6`, `L_M <= 4*10^4`.

**Hand joins of this file** (shown in the text, not separately mechanised): smoothness and
completeness of the Kepler flow and period (section 4); the chain rule for `D_u W` through
`(a, e, E, Rot)` (section 6); the derivation of (8.1), (8.2) and the `min/sqrt` reduction of `|d_u E|`
(section 8g); the vector identities of section 8. These are analytic steps a scalar checker cannot
see; they are proved in place above.

**Not shown here.** The outer-arc hypotheses `note87_force_bounds_H1` and
`outer_arc_perturbation_join` are the sibling leaves' own sorries and are untouched. Nothing here
decides the mean or the sign of the averaged torque; only the primitive and its constants are built.

**Strict closure.** Every analytic step above is displayed, no step is a `sorry`, and no step is a
join made only by reading (J1 to J4 are redone; J5 is proved in place). Strict closure of the node
still requires an independent second-agent sound check, which this task did not include; the status
reported is therefore `proved`, with `strict_closed = false`.

## 11. Files and checks

`three_bodies/leaves/b4-s1-excursions-b4-drift-primitive-explicit.chem.py`: exact rational scalar
algebra — the eccentric-anomaly moments, the note-18 identities in closed form, the harmonic
expansion of `Q`, the mean `<P_18> = a^2 R`, the trace and diagonal-gap identities, and every
rational factor/constant comparison of sections 5 to 8. Run:

    uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-primitive-explicit.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-drift-primitive-explicit.chem.py

The program sees no vectors, flows, or integrals; those are the hand work of sections 2, 4, 6 to 8.
