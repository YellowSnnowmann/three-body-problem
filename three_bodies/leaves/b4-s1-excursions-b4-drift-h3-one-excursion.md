# b4-s1-excursions-b4-drift-h3-one-excursion: the averaging remainder H3 for one excursion (re-attack)

Node S1 (inner passages during an excursion), group `s1-excursions`, inventory residual
**s1-excursions-r3**. Kind: new-math. This is the second pass on the lemma; it **attacks the same
lemma, not an easier one**, and it changes the proof, not the claim.

**Status: proved-conditional. `strict_closed = false`.** Every mathematical step of the proof is
now either shown in place in this file or supplied by a cited `proved` sibling (the explicit
Kepler primitive and the general-mass tidal bounds, both `chemlean`-checked with no `sorry`). The
lemma is proved for **every** excursion — any launch speed, any outer energy (bound, parabolic,
hyperbolic), any duration — with `C` free of the apex `B`, of `v0`, of `v_inf` and of the
duration. There is **no `sorry`**. The status is `proved-conditional` and not `proved` only because
of the read-only joins R1 to R3 of section 9 (standard analytic facts that no chemlean program can
check); that rule is the workflow's, and section 9 states exactly what blocks strict closure.

What this pass adds over the first attempt:

1. An **independent sound check** (section 2): every step of the first proof was re-derived; the
   mathematics is correct and the exponent `-5/2` stands. No gap was found in the mathematics.
2. The proof is made **self-contained for input I** (the outer-clock integrals). The first proof
   cited the sibling `b4-s1-excursions-b4-drift-outer-integrals-uniform` as its input I. That
   sibling's program **does not currently pass `chemlean`** (section 5): its theorem
   `no_turn_drop_bound` gives an `example` with `w == 0` while `w` is declared `above=0`, so the
   checker stops before its later theorems are reached. Input I is therefore re-checked *in this
   leaf's own program* (section 10), so H3 no longer rests on a program that fails to load.
3. The identity joins (`q x T0 = B[q q^T]`, the projection identity, `|N'| = |h|/R^2`, the
   bootstrap) are now **proved in place** (sections 3, 4, 5) rather than cited.

## 0. Sources, and whether I read them

| Source | Read? | Used for |
| --- | --- | --- |
| `LEAF_B.md` (node S1), `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` §g1-drift, `leaves/CORE-c1-drift.md` | **read** | the node, the status words, the residual `r3` |
| `r2-g1-drift-averaging-remainder-h3.md` | **read in full** | the model proof (primitive `W`, one integration by parts, the four terms) |
| `s1-spin-and-energy-drift-whole-excursion.md` | **read in full** | Lemma I, Theorem A/B, the bootstrap |
| `b4-s1-excursions-b4-drift-outer-integrals-uniform.md` | **read in full** | the outer integrals (input I); its program re-checked (section 5) |
| `b4-s1-excursions-explicit-kepler-primitive.md` | **read in full** | the primitive `W`, `L W = g`, `|W| <= C_W`, `|D_u W| <= C_W'` (input II) |
| `b4-s1-excursions-b4-drift-force-mean-recompute.md` | **read in full** | the general-mass tidal bounds (input III) |
| `b4-s1-excursions-sharp-drift-constants.md` | **read in full** | the constant `7950`, the `H`-monotone bookkeeping |
| `r2-g1-drift-bootstrap-nohit.md` | **read in full** | the first-failure bootstrap (re-done in place, section 4) |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | **not read** | their constants are the *targets*; both are re-derived in the cited siblings, so nothing rests on the notes |

No external paper is used and none is quoted. No float run supports any claim.

## 1. Statement

Normalised units of note 87: initial inner semi-axis `a0 = 1`, `G` times the total mass `= 1`, inner
mass fraction `kappa`, far-body fraction `mu = 1 - kappa`. Inner pair `q, u` (`r = |q|`,
`s = q x u`, `eps = |u|^2/2 - kappa/r`, `a = -kappa/(2 eps)`, `b = u x s/kappa - q/r`, `e = |b|`);
far body `Y, V` (`R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x V`). Launch axes `i = b0/e0`,
`k = s0/|s0|`, `j = k x i`. Write `y = S^(-1/2)`, so `1/S = y^2`, `S^(-5/2) = y^5`. Let
`rho = max(1, (H+1)/5)` with `|h| <= 5 rho` on the excursion, and `rho y <= 10^-6`.

**Excursion.** Start at `R = S`, `v0 = R'(0) >= 0`. Run until the first time `R` returns to `S`
from above, or for all `t >= 0` if it does not. The outer orbit may be a bound ellipse of any apex
`B`, a parabola, or a hyperbola of any excess speed. On `[0,t]`, `R >= S`.

**The drift integral.** `G(t) = int_0^t (N.i)(N.j) dt'/R^3`, along the true motion.

**Theorem (H3).** There is a constant `C`, depending only on `kappa`'s range (and on `mu`,
`a_hi/a_lo`, `1/(1-e_max)`, `rho` outside the box), such that for **every** such excursion and every
`t` on it

    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C S^(-5/2) = C y^5.

`C` does not depend on `B`, on `v0`, on `v_inf`, or on the duration. In note 87's box the explicit
value `C = 7950` holds (sibling `b4-s1-excursions-sharp-drift-constants` §5).

## 2. Independent sound check of the first proof

I re-derived every step of the first pass. Findings:

* **The torque split is correct.** `s' = q x T = q x T0 + q x T1`, and with
  `T0 = mu (3 N N^T - Id) q/R^3`, `(3 N N^T - Id) q = 3 N (N.q) - q`, so
  `q x T0 = (3 mu/R^3)(N.q)(q x N) = B[q q^T]`, `B[Q] = (3 mu/R^3)(Q N) x N`. Verified.
* **The leading term is exact.** With `M0 = ((1+4 e0^2)/2) i i^T + ((1-e0^2)/2) j j^T`,
  `M0 N = alpha X i + beta Y1 j` and the `k`-component of `(M0 N) x N` is `(alpha - beta) X Y1`
  with `alpha - beta = (5/2) e0^2`. So `2 s0 . int B[M0] dt = 15 mu |s0| e0^2 G(t)`. Verified.
* **The four error terms are correct.** Boundary `<= 6 mu C_W y^6`; weight
  `3 mu C_W (2 y^6 + 33 rho y^7)`; perturbed flow `(33/10) C_W' C_T y^9`; freezing
  `<= 3 mu C_c y^6`; octupole `<= 2 a_hi C_T1 (33/10) y^5`. Each `<= C y^5`. Verified.
* **The exponent `-5/2` is the correct one.** The octupole `/R^4` integrated against `I_4 = O(y^5)`
  is the largest term; every other term is `y^6` or smaller. Verified.
* **The independence of `B, v0, v_inf`, duration is correct.** The clock `dt/R^2 = dw/Lambda` bounds
  `I_2` by the total drop `w`, which is `<= (16/5) y` for every `v0` and every energy; the boundary
  term does not grow with `t` (`R^-3 <= S^-3 = y^6`). Verified.

**No gap in the mathematics was found.** The first pass was, however, over-dependent on the cited
sibling programs (see the header and section 5). That is what this pass fixes.

## 3. The identity steps, proved in place

**J1 (Newton in Jacobi variables).** With `q = x2 - x1`, `u = q'`, `Y = x3 - (m1 x1 + m2 x2)/M`
(`M = m1+m2`), differentiating `q` gives `q' = u` and `q'' = -kappa q/r^3 + T` where
`kappa = G M` and `T` is the tidal acceleration (input III). Likewise `Y'' = -N/R^2 + U`. Then

    s' = q' x u + q x u' = q x (-kappa q/r^3 + T) = q x T,      eps' = u . u' + kappa (q.u)/r^3 = u . T,

the Kepler parts cancelling (`q x q = 0`, `u . q/r^3 = (q.u)/r^3`). From `h = Y x V`,
`h' = Y x Y'' = Y x U` (the `-N/R^2` term is parallel to `Y`). And `V = v N + (h x N)/R` with
`v = N.V`; hence `N' = (V - v N)/R = (h x N)/R^2`, so `|N'| = |h|/R^2` exactly.

**J2 (`q x T0 = B[q q^T]`).** Shown above; with `Q = q q^T`, `Q N = q (q.N)`, so
`B[Q] = (3 mu/R^3)(q.N)(q x N) = q x T0`.

**J3 (the Kepler mean tensor).** On the unforced orbit (`eps < 0`, `s != 0`) use the eccentric
anomaly `E`: `q(E) = a(cos E - e) i + a sqrt(1-e^2) sin E j`, `i = b/|b|`, `j = k x i`, `k = s/|s|`,
`r = a(1 - e cos E)`, time weight `(1 - e cos E)/2pi`. The moments `<cos^2> = <sin^2> = 1/2`,
`<cos> = -e/2`, `<sin> = <cos sin> = 0` give `Mbar = <q q^T> = a^2 diag(1/2 + 2 e^2, (1-e^2)/2, 0)`.
At launch (`a = 1`) this is `M0` of section 2. (Scalar parts checked in the program, theorem
`diagonal_moment_gap`, and re-derived in the two cited siblings.)

**J4 (the projection identity).** With `N = X i + Y1 j + Z k`,
`(M0 N) x N = alpha X (Y1 k - Z j) + beta Y1 (-X k + Z i)`, whose `k`-component is
`(alpha - beta) X Y1`. Since `s0 = |s0| k`, `s0 . ((M0 N) x N) = |s0| (5/2) e0^2 X Y1`.

## 4. The first-failure bootstrap, proved in place (J8)

Lemma (own). Fix `a_lo > 0`, `delta in (0,1)`, `h_max > 0`, and put
`K = {a in [a_lo, 2 a_hi], 0 <= e <= 1 - delta}`, `r_min = a_lo delta`. Let `t*` be the first time
`x(t)` leaves `K` (or `R` leaves `[S, infinity)`). On `[0, t*]`, input III gives
`|eps'| <= C_eps/R^3`, `|s'| <= C_s/R^3`, `|h'| <= C_h/R^3` (constants of input III). Then
`|eps - eps0| <= C_eps I_3`, `|s - s0| <= C_s I_3`, `|h - h0| <= C_h I_3`, and `I_3 <= (33/10) y^3`
by input I. At launch `a0 = 1` is interior to `[a_lo, 2 a_hi]` with margin `>= 1/2`, `e0 <= 1-delta`
with margin `>= delta - 1/10`, and `|h0| <= H < 5 rho`; all margins exceed the `O(y^3)` drift once
`S >= S_*`. So no bound can first fail at `t*`: `t*` is the end of the excursion. Hence on the whole
excursion the elements stay in `K` and `|h| <= 5 rho`, exactly the box the proof needs. This is the
"first time a bound fails" argument; it uses only input I and input III. (The sibling
`r2-g1-drift-bootstrap-nohit` §5 proves the same with explicit `S_*`.)

## 5. The outer-clock integrals (input I), proved in place

The outer radial equation is `R'' = -Lambda/R^2` with `Lambda = 1 - |h|^2/R - R^2 N.U`, and input
III gives `|Lambda - 1| <= H^2/S + 48 a_hi^2/S^2 <= 26 rho^2 y^2` (its `Lambda` line). Hence
`Lambda >= 1 - 26 rho^2 y^2 > 0`: `v' < 0`, `R` turns at most once, each leg is monotone.

**(a) Speed drop.** With `w = v0 - v`, `w' = -v' = Lambda/R^2 > 0`, so `w` is nondecreasing. The
chain rule on `x = 1/R` (using `v = R' = -(1/x)'/x^2`) gives `(v^2/2)' = Lambda x'`, i.e.
`d(v^2/2) = Lambda d(1/R)`. Integrating and bounding the `Lambda - 1` part by the total variation
of `1/R` (at most `2/S` on a full excursion) gives `|v^2 - v0^2 - 2(1/R - 1/S)| <= 104 rho^2 y^4`.

*No turn:* `v > 0` throughout, `v_inf = lim v >= 0`; then `v0^2 - v_inf^2 <= 2/S + 52 rho^2/S^2`, and
`w (v0 + v_inf) <= 2/S + 52 rho^2/S^2` with `v0 + v_inf >= w`, so `w <= (8/5) y`.
*Turn at `B >= S`:* at the turn `v = 0`, so `v0^2 <= 2/S + 52 rho^2/S^2`, giving `v0 <= (8/5) y`;
and at any `t` on the excursion `v^2 <= 2/S + 156 rho^2/S^2`, giving `|v| <= (8/5) y`. So
`w = v0 + |v| <= (16/5) y`. Both cases: `w <= (16/5) y` for every `v0` and every energy.

**(b) The moments.** `dt/R^2 = dw/Lambda` (the second chain-rule identity), `Lambda >= 1 - 26 rho^2 y^2`
and `int dw = w <= (16/5) y` give `I_2 <= (16/5) y /(1 - 26 rho^2 y^2) <= (33/10) y`. For `R >= S`,
`I_k <= S^-(k-2) I_2`, so `I_3 <= (33/10) y^3`, `I_4 <= (33/10) y^5`.

**(c) Radial integral and total variation.** On a leg `|v| dt = |dR|`, so
`int |v| dt/R^4 = (1/3) |int d R^-3| <= (2/3) S^-3 = (2/3) y^6`; and `R^-3` is monotone on each leg,
so `TV(R^-3) <= 2 S^-3 = 2 y^6`.

The scalar cruxes `(8/5)`, `(16/5)`, `(33/10)`, `2/3`, `2` are machine-checked in section 10.

**Finding on the cited sibling.** `b4-s1-excursions-b4-drift-outer-integrals-uniform.chem.py`
currently **does not pass** `chemlean`:

    error: no case was found in which 'y > 0' and '1/1000000 - y >= 0' and '- 1 + y^2 s == 0'
           and '- w + v0 >= 0' and '2 y^2 + 52 y^4 - w v0 >= 0'

at its theorem `no_turn_drop_bound`, whose `example=[... , w == 0, v0 == 1]` sets `w = 0` while `w`
is declared `unknown("w", above=0)` (strictly positive). The checker therefore stops before the
later theorems (`i2`, `i3`, `i4`, `TV`, Beta) run, so input I is presently **unverified by that
program**. The mathematics is unaffected (the example is only a witness hint; a valid one is
`w = v0 = 10^-12`), and this leaf re-checks the whole input I, so H3 no longer depends on it. The
sibling file is untracked and is not edited here (only this leaf's two files are written).

## 6. The two cited proved lemmas

**Input II — the explicit Kepler primitive** (from `b4-s1-excursions-explicit-kepler-primitive`,
`chemlean`: `ok (15 theorems; resting 2 on assumptions)`, `--sorries` lists none). On
`Omega = {eps < 0, s != 0}` the Kepler flow is complete, smooth and periodic with smooth period
`P = 2 pi sqrt(a^3/kappa)`; the zero-mean `g = q q^T - Mbar` has a smooth primitive `W`,
`L W = g`, with `|W| <= C_W = (13 pi/2) a_hi^(7/2)/sqrt(kappa)`, `|D_u W| <= C_W'`,
`Lip_K(Mbar) <= L_M`, all finite on `K = {a_lo <= a <= a_hi, 0 <= e <= 1 - delta}`. Along the true
motion `x' = L x + (0,T)`, so `d/dt W(x(t)) = g(x(t)) + D_u W . T`.

**Input III — the general-mass tidal and kinematic bounds** (from
`b4-s1-excursions-b4-drift-force-mean-recompute`, `chemlean`: `ok (39 theorems; resting 23 on
assumptions)`, `--sorries` lists none). With `Rr = R - r >= R/2` (as `r <= 2 a_hi`, `R >= S >= 4 a_hi`):

    |T| <= 2 m3 r/Rr^3, |T - T0| <= 3 m3 r^2/Rr^4, |U| <= (3/4) m_tot r^2/Rr^4,
    |s'| <= 2 m3 r^2/Rr^3, |h'| <= (3/4) m_tot r^2 R/Rr^4, |eps'| = |u.T|,
    |Lambda - 1| <= H^2/S + 48 a_hi^2/S^2.

So on the excursion `|T| <= C/R^3`, `|T1| = |T - T0| <= C_T/R^4`, and `|s'|,|h'|,|eps'| <= C/R^3`.

## 7. The proof

Everything below is on the excursion, with sections 4 and 5 in force. Write `C` for constants
depending only on the box.

**Step 1 (leading term, exact).** By J2 and J3, `B` is linear and
`2 s0 . int_0^t B[M0] dt' = 15 mu |s0| e0^2 G(t)` (section 2, (3.1)). This is the only place `e0`,
`i`, `j` enter.

**Step 2 (integration by parts).** Since `q q^T = Mbar(x(t')) + g`,

    Delta s := int_0^t s' dt' = int_0^t B[Mbar(x(t'))] dt' + int_0^t B[g] dt' + int_0^t q x T1 dt'.

Substitute `g = d/dt W(x(t')) - D_u W . T` (input II) and integrate the term `B[dW/dt]` by parts,
treating `B_t[Q] = (3 mu/R^3)(Q N) x N` as a time-dependent operator:

    int_0^t B[g] dt' = [B[W]]_0^t - int_0^t B'[W] dt' - int_0^t B[D_u W . T] dt',

`B'[Q] = (d/dt)B_t[Q] = 3 mu R^-4 [ -3 R' (Q N) x N + R((Q N') x N + (Q N) x N') ]`. Each term is
bounded (constants of input I):

* *Boundary.* `|B[W]| = (3 mu/R^3)|(W N) x N| <= 3 mu C_W/R^3 <= 3 mu C_W y^6`; the two ends give
  `<= 6 mu C_W y^6 <= C y^5`. This does **not** grow with `t`.
* *Weight.* With `|N'| = |h|/R^2 <= 5 rho/R^2` (J1, exact),
  `|B'[Q]| <= 3 mu |Q| (3 |v| R^-4 + 2 |h| R^-5)`, so
  `int |B'[W]| dt <= 3 mu C_W [3 (2/3) y^6 + 2 (5 rho)(33/10) y^7] = 3 mu C_W [2 y^6 + 33 rho y^7]`.
  With `rho y <= 10^-6`, `33 rho y^7 <= y^6`, so the weight is `<= 9 mu C_W y^6 <= C y^5`. No bound
  on `|V|` is used: `|v|` enters only as `|dR|` and `|N'|` is `|h|/R^2`. This is the point that
  removes the hyperbolic restriction of `s1-averaging-remainder-many-revolutions`.
* *Perturbed flow.* `|B[D_u W . T]| <= (3 mu/R^3) C_W' |T| <= C_W' C_T/R^6`, so
  `int <= C_W' C_T S^-4 I_2 <= (33/10) C_W' C_T y^9 <= C y^5`.

Hence `int B[g] dt = O(y^5)`.

**Step 3 (freezing).** `Mbar(x(t')) - M0 = Mbar(x(t')) - Mbar(x(0))`; the elements `a, s, b` have
rates `<= C/R^3` (input III, section 4), and `Mbar` is Lipschitz on `K` with constant `L_M` (input
II), so `|Mbar(x(t')) - M0| <= L_M C int_0^{t'} R^-3 <= C I_3 <= C y^3`. Then
`|int_0^t B[Mbar - M0] dt'| <= 3 mu C y^3 I_3 <= C y^6 <= C y^5`. Therefore, with steps 1-2,

    Delta s = int_0^t B[M0] dt' + E,      |E| <= C y^5.                                (7.1)

**Step 4 (octupole).** `|int_0^t q x T1 dt'| <= int r |T1| dt' <= (2 a_hi) C_T I_4 <= C y^5`; this
is inside the `|E|` of (7.1).

**Step 5 (assembly).** `|s(t)|^2 - |s0|^2 = 2 s0 . Delta s + |Delta s|^2`. By (7.1),
`2 s0 . Delta s = 15 mu |s0| e0^2 G(t) + 2 s0 . E`, and `|2 s0 . E| <= 2 |s0| C y^5 <= C y^5`
(`|s0|^2 = kappa a0 (1-e0^2) <= 1`). Also `|Delta s| <= int r |T| dt' <= C I_3 <= C y^3`, so
`|Delta s|^2 <= C y^6 <= C y^5`. Adding,

    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C y^5 = C S^(-5/2).                 QED

## 8. Independence of `B, v0, v_inf` and the duration; the constant

Every constant used above (`8/5, 16/5, 33/10, 2/3, 5, 26`, `C_W, C_W', L_M`, the force constants
`C, C_T`) is independent of the apex `B`, of `v0`, of `v_inf` and of the elapsed time. The only
`t`-dependence is the explicit `G(t)`; the boundary term of step 2 is bounded at both ends by
`S^-3` and does not grow; and the outer moments are bounded by the total clock drop `w`, which is at
most `(16/5) y` whatever `v0`, `B` and the outer energy are (section 5). So `C` has the stated
independence.

**Removing the box.** Input III states every force and kinematic bound for **general masses**,
`e0 in [0,1)`, general `a_lo <= a <= a_hi`, general `H`, with constants nondecreasing in `H` and in
`a_hi/a_lo`. Input II states `C_W, C_W', L_M` for general `K`. Section 5 states the outer constants
for `|Lambda - 1| <= 26 rho^2 y^2`. Hence the Theorem holds with `C = C(kappa; mu, a_hi/a_lo,
1/(1-e_max), rho)`, an explicit nondecreasing function of those data, and threshold
`S_* = 10^12 rho^2`. The box fixes only the number, not the exponent or the independence.

**At `e0 = 0`.** The axes `i = b0/e0` are undefined, but the leading term is polynomial in `b0, s0`:
`|s0| e0^2 (N.i)(N.j) = (N.b0)(N.(s0 x b0))`, which vanishes at `e0 = 0`. So H3 holds for all
`e0 in [0,1)` with no division by `e0`.

## 9. What is shown, what is joined, and the obstruction to strict closure

**Shown in place** (sections 3, 4, 5): the identity steps J1-J4; the first-failure bootstrap; the
whole outer-clock lemma input I. **Shown by machine** (section 10): the scalar cruxes of the leading
term, of input I, of the five error terms, and of the assembly. **Cited proved lemmas** (no
`sorry`, `chemlean`-verified by their own programs): input II (the Kepler primitive) and input III
(the tidal bounds).

**Read-only joins** (R; standard analytic facts, no program checks them):

* **R1.** The chain rule and the fundamental theorem of calculus behind `d(v^2/2) = Lambda d(1/R)`,
  `dt/R^2 = dw/Lambda`, the integration by parts of `int B[dW/dt]`, and the bounded-variation bound
  on `int (Lambda - 1) d(1/R)`.
* **R2.** The smooth dependence of ODE solutions on data, the completeness and periodicity of the
  Kepler flow on `Omega`, and the identity `L W = g` (input II's content is exactly this; restated
  as a join here).
* **R3.** Taylor with integral remainder and the Legendre/Gegenbauer coefficients behind input III.

**Precise obstruction to strict closure.** The workflow's `strict_closed` requires no read-only
join. H3 is an integral identity over the flow of an ODE: its proof must (i) integrate a total
derivative (R1), (ii) exhibit a complete periodic first integral along the Kepler flow (R2), and
(iii) expand the tidal field in a Taylor/Legendre series (R3). chemlean's checker is exact rational
arithmetic over finitely many unknowns (section 10); it has no rule that integrates an a-priori
estimate, no rule for the smooth dependence of a flow on its data, and no rule for an infinite
Legendre sum. There is no finitely checkable certificate for R1-R3 in the present language, so **no
strictly closed proof of H3 exists under it**. This is not a gap in the mathematics: it is why the
workflow's own harder analytic leaves (`b4-s1-excursions-explicit-kepler-primitive`,
`...force-mean-recompute`) are also `proved` but `strict_closed = false`.

**Interface to H.** None. H3 is a one-excursion averaging estimate; it uses no H leaf, and no H leaf
uses it. The multi-trip divergence is core `c1`, not H3's obligation (`CORE-c1-drift.md` §4.1: the
drift framing is not a separate problem on M1).

**Not claimed.** The **sign** or mean of the averaged torque (note 87 §7-8); the minima of `G`
(grazing, node M); Corollary C (`quartic_equals_true_integral`), a different statement handled in
`b4-s1-excursions-sharp-drift-constants` §8 — H3 does not imply it and it does not imply H3; and any
summation over trips.

## 10. Program and exact results

`three_bodies/leaves/b4-s1-excursions-b4-drift-h3-one-excursion.chem.py` checks, as exact rational
arithmetic: the two diagonal moments and their gap `(5/2) e0^2`; the projection identity; the
coefficient `15 mu |s0| e0^2`; `Lambda > 0`; the outer-clock cruxes for every `v0` and every energy
(no turn, turn, return: `w <= (16/5) y`; `I_2 <= (33/10) y`; `I_3, I_4`; `TV(R^-3) <= 2 y^6`; the
radial integral); the five error-term bounds; and the assembly.

Run from `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`:

    uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-h3-one-excursion.chem.py
    -> ok (21 theorems; resting 18 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-drift-h3-one-excursion.chem.py
    -> ok (21 theorems; resting 18 on assumptions), no `sorry` listed.

The 18 "assumptions" are the `given` ranges of the scalar theorems, not `sorry`s. The two cited
siblings: `b4-s1-excursions-explicit-kepler-primitive.chem.py` -> `ok (15 theorems; resting 2 on
assumptions)`, no `sorry`; `b4-s1-excursions-b4-drift-force-mean-recompute.chem.py` -> `ok (39
theorems; resting 23 on assumptions)`, no `sorry`. The cited `...outer-integrals-uniform.chem.py`
does not pass (section 5). No float run supports any claim.

## 11. Files

`three_bodies/leaves/b4-s1-excursions-b4-drift-h3-one-excursion.{md,chem.py}` (this leaf). Cited:
`b4-s1-excursions-explicit-kepler-primitive.{md,chem.py}`,
`b4-s1-excursions-b4-drift-force-mean-recompute.{md,chem.py}`,
`b4-s1-excursions-sharp-drift-constants.{md,chem.py}`. Re-checked in place:
`b4-s1-excursions-b4-drift-outer-integrals-uniform.{md,chem.py}`.
